"""Stage the local FrontView build for the official SCS Workshop Uploader."""

from pathlib import Path
import re
import shutil
import subprocess
import tempfile
from zipfile import ZipFile


ROOT = Path(__file__).resolve().parents[1]
ARCHIVE = ROOT / 'dist/v9700fv_mount_prototype.zip'
WORKSHOP = ROOT / 'workshop'


def export_jpeg(ffmpeg, source, output, width, height):
    resize = f'scale={width}:{height}:force_original_aspect_ratio=increase:flags=lanczos'
    subprocess.run([
        ffmpeg, '-v', 'error', '-i', str(source), '-vf', f'{resize},crop={width}:{height},setsar=1',
        '-frames:v', '1', '-q:v', '3', '-update', '1', str(output),
    ], check=True)
    if output.stat().st_size > 1_000_000:
        raise ValueError(f'{output.name} exceeds 1 MB.')


def main():
    ffmpeg = shutil.which('ffmpeg')
    if not ffmpeg:
        raise FileNotFoundError('FFmpeg is required to export the Workshop artwork.')

    with ZipFile(ARCHIVE) as local:
        corrupt_file = local.testzip()
        if corrupt_file:
            raise ValueError(f'The local MOD archive failed verification at {corrupt_file}.')
        manifest = local.read('manifest.sii').decode('utf-8').replace('\r\n', '\n')
        if manifest != (ROOT / 'src/manifest.sii').read_text(encoding='utf-8'):
            raise ValueError('Build the local MOD archive from the current sources first.')
        version, = re.findall(r'^\s*package_version:\s*"([0-9.]+)"$', manifest, re.MULTILINE)
        title, = re.findall(r'^\s*display_name:\s*"([^"]+)"$', manifest, re.MULTILINE)
        compatibility, = re.findall(r'^\s*compatible_versions\[\]:\s*"([0-9.*]+)"$', manifest, re.MULTILINE)
        if title != (WORKSHOP / 'title.txt').read_text(encoding='utf-8').strip():
            raise ValueError('The local and Workshop titles must match.')

        stage = Path(tempfile.mkdtemp(prefix=f'workshop-v{version}-', dir=ARCHIVE.parent))
        upload = stage / 'upload'
        package = upload / ARCHIVE.stem
        resources = package / 'base'
        resources.mkdir(parents=True)
        for name in local.namelist():
            if name == 'manifest.sii':
                continue
            if not name.startswith(('def/vehicle/bus/volvo.9700_23/', 'ui/dashboard/v9700fv/',
                                    'vehicle/bus/v9700fv/', 'automat/')):
                raise ValueError(f'Unexpected asset in the local MOD archive: {name}')
            if any(part in ('.', '..', '') for part in name.split('/')) or '\\' in name or ':' in name:
                raise ValueError(f'Invalid archive path: {name}')
            target = resources / name
            target.parent.mkdir(parents=True, exist_ok=True)
            target.write_bytes(local.read(name))

    (upload / 'versions.sii').write_text(f'''SiiNunit
{{
package_version_info : .v9700fv
{{
 package_name: "{ARCHIVE.stem}"
 compatible_versions[]: "{compatibility}"
}}

package_version_info : .info
{{
 package_name: "information"
 informational: true
}}
}}
''', encoding='utf-8')

    workshop_manifest = re.sub(r'^\s*(display_name|compatible_versions\[\]):[^\n]*\n', '',
                               manifest, flags=re.MULTILINE)
    workshop_manifest = workshop_manifest.replace(
        f' package_version: "{version}"',
        f' package_version: "{version}"\n icon: "mod_icon.jpg"\n description_file: "mod_description.txt"',
    )
    (package / 'manifest.sii').write_text(workshop_manifest, encoding='utf-8')
    (package / 'mod_description.txt').write_text(
        'Volvo 9700 DD 右前补盲 / FrontView\n'
        'ETS2 1.62 · Coaches DLC · 官方左舵 Volvo 9700 DD 原厂电子镜 / LHD with Factory Camera Mirrors\n'
        '在车辆改装中选择 / Install in the upgrade shop: FrontView Right-Front Camera\n',
        encoding='utf-8',
    )
    cover = WORKSHOP / 'media/cover.png'
    export_jpeg(ffmpeg, cover, stage / 'preview.jpg', 640, 360)
    export_jpeg(ffmpeg, cover, package / 'mod_icon.jpg', 276, 162)

    information = upload / 'information'
    information.mkdir()
    (information / 'manifest.sii').write_text(
        re.sub(r'^\s*dlc_dependencies\[\]:[^\n]*\n', '', workshop_manifest, flags=re.MULTILINE),
        encoding='utf-8',
    )
    (information / 'mod_description.txt').write_text(
        f'本版本适用于 ETS2 {compatibility} 和 Coaches DLC。\n'
        f'This version requires ETS2 {compatibility} and the Coaches DLC.\n', encoding='utf-8',
    )
    shutil.copyfile(package / 'mod_icon.jpg', information / 'mod_icon.jpg')
    print(f'Workshop mod data: {upload}\nWorkshop preview: {stage / "preview.jpg"}')


if __name__ == '__main__':
    main()
