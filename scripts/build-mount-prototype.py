"""Build the original FrontView camera and screen with SCS Conversion Tools."""

import argparse
import math
from pathlib import Path
import shutil
import struct
import subprocess
import tempfile
import zipfile


ROOT = Path(__file__).resolve().parents[1]
MODEL_PATH = Path('vehicle/bus/v9700fv')
EFFECTS = ('eut2.dif', 'eut2.dif.lum')
ALIASES = ('housing', 'screen')

# Locators the two accessories are mounted on. Rotations are stored as (w, x, y, z).
# The exterior camera uses flag_r, which only exists in the cabin model; the
# interior screen uses set_glass of the interior model, because accessory interior
# models are positioned by the interior model, not the cabin model.
FLAG_R_POS = (1.253600001335144, 2.8345611095428467, -6.5644659996032715)
FLAG_R_ROT = (0.9985559582710266, 0.0, 0.0, -0.05372153967618942)
INT_SET_GLASS_POS = (0.6869797706604004, 0.029369717463850975, -1.3499566316604614)
INT_SET_GLASS_ROT = (6.123234262925839e-17, 0.0, 1.0, 0.0)
# The interior model is the cabin frame translated by this offset, taken from the
# int_display locator that both models share.
CAB_TO_INT = (0.6869797706604004, -2.0000039711594582, 5.7000017166137695)
# The screen placement was confirmed in game while it was still authored on the
# exterior set_glass locator, so it is still authored there and converted.
SET_GLASS_POS = (0.0, 2.029369831085205, -7.049956798553467)
SET_GLASS_ROT = (6.123234262925839e-17, 0.0, 1.0, 0.0)


def pix_vector(values):
    return '( ' + ' '.join('&' + struct.pack('>f', value).hex() for value in values) + ' )'


def quat_matrix(q):
    w, x, y, z = q
    return ((1 - 2 * (y * y + z * z), 2 * (x * y - z * w), 2 * (x * z + y * w)),
            (2 * (x * y + z * w), 1 - 2 * (x * x + z * z), 2 * (y * z - x * w)),
            (2 * (x * z - y * w), 2 * (y * z + x * w), 1 - 2 * (x * x + y * y)))


def quat_mul(a, b):
    aw, ax, ay, az = a
    bw, bx, by, bz = b
    return (aw * bw - ax * bx - ay * by - az * bz,
            aw * bx + ax * bw + ay * bz - az * by,
            aw * by - ax * bz + ay * bw + az * bx,
            aw * bz + ax * by - ay * bx + az * bw)


def quat_conj(q):
    return (q[0], -q[1], -q[2], -q[3])


def apply(matrix, vector):
    return tuple(sum(matrix[i][j] * vector[j] for j in range(3)) for i in range(3))


def transpose(matrix):
    return tuple(tuple(matrix[j][i] for j in range(3)) for i in range(3))


SET_GLASS_MATRIX = quat_matrix(SET_GLASS_ROT)


def to_cab(point, direction):
    """Convert a point and a direction from the set_glass frame to the cabin frame."""
    point = apply(SET_GLASS_MATRIX, point)
    return (tuple(SET_GLASS_POS[i] + point[i] for i in range(3)),
            apply(SET_GLASS_MATRIX, direction))


def to_local(pos, rot, point, direction):
    """Convert a point and a direction from a vehicle frame into a locator frame."""
    inverse = transpose(quat_matrix(rot))
    point = tuple(point[i] - pos[i] for i in range(3))
    return apply(inverse, point), apply(inverse, direction)


def exterior_point(point, direction):
    """Cabin frame to the flag_r locator of the cabin model."""
    return to_local(FLAG_R_POS, FLAG_R_ROT, point, direction)


def interior_point(point, direction):
    """Cabin frame to the set_glass locator of the interior model."""
    point = tuple(point[i] + CAB_TO_INT[i] for i in range(3))
    return to_local(INT_SET_GLASS_POS, INT_SET_GLASS_ROT, point, direction)


def model_piece(index, faces):
    streams = (('FLOAT3', '_POSITION'), ('FLOAT3', '_NORMAL'),
               ('FLOAT2', '_UV0'), ('FLOAT4', '_RGBA'))
    vertices = [vertex for face in faces for vertex in face]
    lines = ['Piece {', f' Index: {index}', f' Material: {index}',
             f' VertexCount: {len(vertices)}', f' TriangleCount: {len(faces) * 2}',
             f' StreamCount: {len(streams)}']
    for column, (format_name, tag) in enumerate(streams):
        lines.extend([' Stream {', f'  Format: {format_name}', f'  Tag: "{tag}"'])
        if tag == '_UV0':
            lines.append('  AliasCount: 1')
            lines.append('  Aliases: "_TEXCOORD0"')
        lines.extend(f'  {i} {pix_vector(v[column])}' for i, v in enumerate(vertices))
        lines.append(' }')
    lines.append(' Triangles {')
    for index in range(len(faces)):
        a = index * 4
        lines.extend([f'  {index * 2} ( {a} {a+1} {a+2} )',
                      f'  {index * 2 + 1} ( {a} {a+2} {a+3} )'])
    lines.extend([' }', '}'])
    return '\n'.join(lines)


def display_model():
    # The screen keeps its confirmed cab position below the factory right camera
    # mirror; the accessory itself is mounted on the cup_holder locator.
    center = (-0.90, -0.2433, -0.4258)
    yaw = math.radians(34 + 180)
    cosine, sine = math.cos(yaw), math.sin(yaw)

    def rotate(x, y, z):
        return (x * cosine - z * sine, y, x * sine + z * cosine)

    def face(points, normal):
        uv = ((0, 1), (1, 1), (1, 0), (0, 0))
        vertices = []
        for point, texture_coord in zip(points, uv):
            position = tuple(a + b for a, b in zip(rotate(*point), center))
            position, direction = to_cab(position, rotate(*normal))
            vertices.append((*interior_point(position, direction), texture_coord, (1, 1, 1, 1)))
        return vertices

    x, y, z = 0.101, 0.050, 0.010
    housing = [
        face([(-x,-y,z), (x,-y,z), (x,y,z), (-x,y,z)], (0,0,1)),
        face([(x,-y,-z), (-x,-y,-z), (-x,y,-z), (x,y,-z)], (0,0,-1)),
        face([(x,-y,z), (x,-y,-z), (x,y,-z), (x,y,z)], (1,0,0)),
        face([(-x,-y,-z), (-x,-y,z), (-x,y,z), (-x,y,-z)], (-1,0,0)),
        face([(-x,y,z), (x,y,z), (x,y,-z), (-x,y,-z)], (0,1,0)),
        face([(-x,-y,-z), (x,-y,-z), (x,-y,z), (-x,-y,z)], (0,-1,0)),
    ]
    x, y, z = 0.094, 0.043, 0.011
    screen = face([(-x,-y,z), (x,-y,z), (x,y,z), (-x,y,z)], (0,0,1))
    materials = '\n'.join(f'Material {{\n Alias: "{alias}"\n Effect: "{effect}"\n}}'
                          for alias, effect in zip(ALIASES, EFFECTS))
    return '\n'.join([
        'Header {\n FormatVersion: 5\n Source: "Volvo FrontView"\n Type: "Model"\n Name: "display"\n}',
        'Global {\n VertexCount: 28\n TriangleCount: 14\n MaterialCount: 2\n'
        ' PieceCount: 2\n PartCount: 1\n BoneCount: 0\n LocatorCount: 0\n Skeleton: "display.pis"\n}',
        materials, model_piece(0, housing), model_piece(1, [screen]),
        'Part {\n Name: "defaultpart"\n PieceCount: 2\n LocatorCount: 0\n Pieces: 0 1\n Locators: \n}', '',
    ])


def camera_model():
    # Small original exterior camera pod on the right-front roof corner with
    # forward-downward cam_m_f / cam_f locators, authored in the cabin frame and
    # converted into the flag_r frame the model is mounted on.
    def face(points, normal):
        uv = ((0, 1), (1, 1), (1, 0), (0, 0))
        vertices = []
        for point, texture_coord in zip(points, uv):
            position = tuple(FLAG_R_POS[i] + point[i] for i in range(3))
            vertices.append((*exterior_point(position, normal), texture_coord, (1, 1, 1, 1)))
        return vertices

    x, y, z = 0.028, 0.024, 0.038
    pod = [
        face([(-x,-y,z), (x,-y,z), (x,y,z), (-x,y,z)], (0,0,1)),
        face([(x,-y,-z), (-x,-y,-z), (-x,y,-z), (x,y,-z)], (0,0,-1)),
        face([(x,-y,z), (x,-y,-z), (x,y,-z), (x,y,z)], (1,0,0)),
        face([(-x,-y,-z), (-x,-y,z), (-x,y,z), (-x,y,-z)], (-1,0,0)),
        face([(-x,y,z), (x,y,z), (x,y,-z), (-x,y,-z)], (0,1,0)),
        face([(-x,-y,-z), (x,-y,-z), (x,-y,z), (-x,-y,z)], (0,-1,0)),
    ]
    # Forward-downward orientation of the stock front mirror cameras, converted
    # from the cabin frame into the rolled flag_r frame.
    cam_rot_m_f = quat_mul(quat_conj(FLAG_R_ROT), (0.0251, 0.1527, -0.4346, -0.8872))
    cam_rot_f = quat_mul(quat_conj(FLAG_R_ROT), (0.0711, 0.0526, 0.4293, 0.8988))
    cam_pos, _ = exterior_point((FLAG_R_POS[0], FLAG_R_POS[1] - 0.028, FLAG_R_POS[2] - 0.02), (0, 0, 1))
    locators = '\n'.join([
        f'Locator {{\n Name: "cam_m_f"\n Index: 0\n'
        f' Position: {pix_vector(cam_pos)}\n'
        f' Rotation: {pix_vector(cam_rot_m_f)}\n Scale: {pix_vector((1,1,1))}\n}}',
        f'Locator {{\n Name: "cam_f"\n Index: 1\n'
        f' Position: {pix_vector(cam_pos)}\n'
        f' Rotation: {pix_vector(cam_rot_f)}\n Scale: {pix_vector((1,1,1))}\n}}',
    ])
    return '\n'.join([
        'Header {\n FormatVersion: 5\n Source: "Volvo FrontView"\n Type: "Model"\n Name: "camera"\n}',
        'Global {\n VertexCount: 24\n TriangleCount: 12\n MaterialCount: 1\n'
        ' PieceCount: 1\n PartCount: 1\n BoneCount: 0\n LocatorCount: 2\n Skeleton: "camera.pis"\n}',
        'Material {\n Alias: "housing"\n Effect: "eut2.dif"\n}',
        model_piece(0, pod),
        'Part {\n Name: "defaultpart"\n PieceCount: 1\n LocatorCount: 2\n Pieces: 0\n Locators: 0 1\n}',
        locators, '',
    ])


def display_traits():
    materials = []
    for alias, effect, texture in zip(ALIASES, EFFECTS, ('housing', 'frontview')):
        extra_attrs = ''
        attr_count = 3
        if effect == 'eut2.dif.lum':
            attr_count = 6
            extra_attrs = '''
  Attribute {
   Format: FLOAT2
   Tag: "aux[5]"
   Value: ( 2000.0 10.0 )
  }
  Attribute {
   Format: FLOAT
   Tag: "shininess"
   Value: ( 40.0 )
  }
  Attribute {
   Format: FLOAT3
   Tag: "specular"
   Value: ( 0.1 0.1 0.1 )
  }'''
        materials.append(f''' Material {{
  Alias: "{alias}"
  Effect: "{effect}"
  Flags: 0
  AttributeCount: {attr_count}
  TextureCount: 1
  Attribute {{
   Format: FLOAT3
   Tag: "diffuse"
   Value: ( 1.0 1.0 1.0 )
  }}
  Attribute {{
   Format: FLOAT
   Tag: "add_ambient"
   Value: ( 0.0 )
  }}
  Attribute {{
   Format: FLOAT
   Tag: "reflection"
   Value: ( 0.0 )
  }}{extra_attrs}
  Texture {{
   Tag: "texture[0]:texture_base"
   Value: "/{MODEL_PATH.as_posix()}/{texture}"
  }}
 }}''')
    return '\n'.join([
        'Header {\n FormatVersion: 1\n Source: "Volvo FrontView"\n Type: "Trait"\n Name: "display"\n}',
        'Global {\n LookCount: 1\n VariantCount: 1\n PartCount: 1\n MaterialCount: 2\n}',
        'Look {\n Name: "default"', *materials, '}',
        'Variant {\n Name: "default"\n Part {\n  Name: "defaultpart"\n  AttributeCount: 1\n'
        '  Attribute {\n   Format: INT\n   Tag: "visible"\n   Value: ( 1 )\n  }\n }\n}', '',
    ])


def camera_traits():
    return '\n'.join([
        'Header {\n FormatVersion: 1\n Source: "Volvo FrontView"\n Type: "Trait"\n Name: "camera"\n}',
        'Global {\n LookCount: 1\n VariantCount: 1\n PartCount: 1\n MaterialCount: 1\n}',
        f'''Look {{
 Name: "default"
 Material {{
  Alias: "housing"
  Effect: "eut2.dif"
  Flags: 0
  AttributeCount: 3
  TextureCount: 1
  Attribute {{
   Format: FLOAT3
   Tag: "diffuse"
   Value: ( 1.0 1.0 1.0 )
  }}
  Attribute {{
   Format: FLOAT
   Tag: "add_ambient"
   Value: ( 0.0 )
  }}
  Attribute {{
   Format: FLOAT
   Tag: "reflection"
   Value: ( 0.0 )
  }}
  Texture {{
   Tag: "texture[0]:texture_base"
   Value: "/{MODEL_PATH.as_posix()}/housing"
  }}
 }}
}}''',
        'Variant {\n Name: "default"\n Part {\n  Name: "defaultpart"\n  AttributeCount: 1\n'
        '  Attribute {\n   Format: INT\n   Tag: "visible"\n   Value: ( 1 )\n  }\n }\n}', '',
    ])


def write_texture(model_dir, name, width, height, color):
    header = struct.pack('<BBBHHBHHHHBB', 0, 0, 2, 0, 0, 0, 0, 0, width, height, 24, 32)
    (model_dir / f'{name}.tga').write_bytes(header + bytes(reversed(color)) * (width * height))
    (model_dir / f'{name}.tobj').write_text(
        f'map 2d\n /{MODEL_PATH.as_posix()}/{name}.tga\naddr\n repeat\n repeat\ntrilinear\n',
        encoding='ascii',
    )


def build(conversion_tools):
    if not (conversion_tools / 'bin/win_x64/tools/resconvert.exe').is_file():
        raise FileNotFoundError('Select an extracted SCS Conversion Tools directory.')

    builds = ROOT / 'reference' / 'prototype-builds'
    builds.mkdir(parents=True, exist_ok=True)
    job = Path(tempfile.mkdtemp(prefix='mount-', dir=builds))
    for folder in ('base', 'bin'):
        shutil.copytree(conversion_tools / folder, job / folder,
                        ignore=shutil.ignore_patterns('.work', '*.log'))

    model_dir = job / 'base' / MODEL_PATH
    model_dir.mkdir(parents=True, exist_ok=True)
    (model_dir / 'display.pim').write_text(display_model(), encoding='ascii')
    (model_dir / 'display.pit').write_text(display_traits(), encoding='ascii')
    (model_dir / 'camera.pim').write_text(camera_model(), encoding='ascii')
    (model_dir / 'camera.pit').write_text(camera_traits(), encoding='ascii')
    write_texture(model_dir, 'housing', 16, 16, (28, 30, 33))
    write_texture(model_dir, 'frontview', 512, 256, (22, 33, 43))

    tools = job / 'bin/win_x64/tools'
    subprocess.run([str(tools / 'resconvert.exe'), '-update', '-root', 'base'],
                   cwd=tools, check=True)

    cache = job / 'rsrc/base/@cache'
    model_output = cache / MODEL_PATH
    required = ('display.pmd', 'display.pmg', 'camera.pmd', 'camera.pmg',
                'frontview.tobj', 'frontview.dds', 'housing.tobj', 'housing.dds')
    for name in required:
        if not (model_output / name).is_file():
            raise FileNotFoundError(model_output / name)
    materials = sorted((cache / 'automat').rglob('*.mat'))
    if len(materials) != len(ALIASES):
        raise ValueError(f'Expected two generated materials, found {len(materials)} under {cache}.')

    archive = ROOT / 'dist' / 'v9700fv_mount_prototype.zip'
    with zipfile.ZipFile(archive, 'w', compression=zipfile.ZIP_DEFLATED) as out:
        for path in sorted((ROOT / 'src').rglob('*.sii')):
            out.write(path, path.relative_to(ROOT / 'src').as_posix())
        for path in [*(model_output / name for name in required), *materials]:
            out.write(path, path.relative_to(cache).as_posix())
    print(f'Built {archive}\nConversion workspace: {job}')


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('conversion_tools', type=Path, help='Path to SCS Conversion Tools 2.21')
    build(parser.parse_args().conversion_tools.resolve())
