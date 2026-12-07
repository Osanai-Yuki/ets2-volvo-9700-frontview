# 技术调查记录

## 2026-12-06：环境与官方文档

### 本机环境

- 找到 Steam 版 ETS2，可执行文件产品版本为 `1.62.3.3`；游戏目录中存在 `def.scs`、`base_vehicle.scs` 和 `dlc_bus.scs`。档案存在不单独证明 DLC 已在当前账号启用，也不证明目标车辆配置可用。
- Git、Python、PowerShell 可用；找到 SCS Workshop Uploader，但尚未启动验证。Blender、SCS 提取和打包工具未在 PATH 和所检查的常见安装位置找到，不排除其他位置已有便携版。
- 从 SCS 官方页面下载 1.55+ 版 extractor，解压到被忽略的 `reference/tools/`，其可执行文件 Windows 数字签名状态为 `Valid`。已成功将 `dlc_bus.scs` 和 `def.scs` 分别提取到 `reference/extracted/dlc_bus/` 和 `reference/extracted/def/`，工具退出码均为 0；游戏安装文件保持原样。

### 车辆资源对照

以下路径为所提取的游戏档案内路径，观察结果对应本机 `1.62.3.3`；其他游戏版本可能不同。

- Volvo 车辆定义位于 `def/vehicle/bus/volvo.9700_23/`，模型及纹理位于 `vehicle/bus/volvo_9700_23/`。
- Volvo 原厂电子镜的 `accessory/mirror/camera_plastic.sii` 通过 `overrides` 关联 `accessory/int_display/digital.sii`。该显示配件以 `accessory_addon_int_ui_data` 指定 `ui/dashboard/volvo_9700_23_cam_mirrors.sii` 和可绘制纹理；UI 使用 `1620`，组合左右主镜与近侧画面。
- 同一 DLC 的 MAN Lion's Coach 提供前视镜对照：`def/vehicle/bus/man.lions_24/accessory/f_mirror/camera_plastic.sii` 是独立的 UI 配件，指定内外模型、前镜 UI 和可绘制纹理，并用 `suitable_for` 关联该车电子镜选项；其 `ui/dashboard/man_lions_24_front_cam_mirror.sii` 使用 `1640` 并引用前镜画面材质。
- 在已提取的 Volvo 配件定义目录中未发现 `f_mirror` 目录或对应的前镜 UI；在此次检查的基础与客车 DLC 的 camera 定义文本中也未检索到明确命名的前镜 camera unit。这些均是限定范围的负面结果，不能证明 Volvo 模型中没有定位点，也不能证明引擎不支持该功能。
- 进一步使用本机已有的第三方 ConverterPIX 对提取副本做静态转换，结果仅存于被忽略的 `reference/converted/`。Volvo 的 `cabin/cab_143d6` 车厢和 `interior/model/standard_143d6_int` 内饰的转换结果中均有 `mirror`、`rv_mirror`、`int_display` 定位点，均未见名为 `f_mirror` 的定位点；车厢中还出现 `cam_park360` 和 `cam_parkbck`。
- 对照转换中，MAN 的 `cabin/cab_139h6` 含 `f_mirror` 定位点；其 `accessory/f_mirror/camera_plastic` 含 `cam_m_f` 和 `cam_f`。Volvo 的 `accessory/mirror/camera_plastic` 则含 `cam_d`、`cam_ps`、`cam_ds`、`cam_p`。名称为静态观察，具体作用和方向尚未在游戏中验证。
- 五次转换进程退出码均为 0；但转换时只挂载了 DLC 解包副本，缺少公共资源，出现材质或贴图警告；转换工具是未签名的第三方软件，结果未交叉验证。上述负面结果只适用于检查过的模型及名称，不能证明 Volvo 完全没有其他可用的挂载方式，也不能证明摄像头可正常工作。
- 下一步应验证是否可在不大范围覆盖原厂模型的条件下提供前镜挂载点，并建立隔离的最小游戏内实验，检查前镜画面及原厂电子镜的独立性。不能直接把 MAN 的模型或 UI 当作本项目可分发资源。

转换命令形式（仅供复现本次静态调查，需自行提供 ConverterPIX）：

```text
converter_pix.exe -b <项目>/reference/extracted/dlc_bus -e <项目>/reference/converted/<volvo或man> -m /vehicle/bus/<车型>/<模型路径无后缀>
```

### 官方机制与工具

- [车内动画及 UI ID 文档](https://modding.scssoft.com/wiki/Documentation/Engine/Truck_Interior_Animations_and_IDs)：`1620`、`1630`、`1640`、`1650` 分别与数字主镜、侧镜、前镜和引擎盖镜的检测状态相关。`1640` 是可显示或隐藏的 UI 元素标识，并非图像流接口。车辆是否可用及镜头是否独立仍待实验。
- [配件定义](https://modding.scssoft.com/wiki/Documentation/Engine/Units/accessory_addon_data)：对于模型引用镜面反射纹理的配件，必须通过 `hide_in` 使其在镜面视图中不可见。后续如果显示屏模型符合该条件，需按实际配件和视图验证其设置。
- [Game Archive Extractor](https://modding.scssoft.com/wiki/Documentation/Tools/Game_Archive_Extractor)：官方提供 1.55+ 的 64 位版本，可用 `scs_extractor archive.scs [output_path]` 将资源提取到独立目录。
- [Game Archive Packer](https://modding.scssoft.com/wiki/Documentation/Tools/Game_Archive_Packer)：支持提取 HashFS v1/v2 和创建 v2；包含纹理时需要同时提供 `.tobj` 及其引用的 `.dds`。本项目尚未建立或验证打包流程。

以上文档描述引擎机制及工具，不能替代对目标车辆资源的检查和游戏内实测。

## 原厂前镜画面采样

- 已从本机 `base.scs` 和 `base_share.scs` 的合并视图核实 `front_1x1_ui.mat` 可读取，对应 `front_1x1.tobj`。标记引用的 `/material/ui/white.mat` 也可读取。
- 在 ConverterPIX 中补挂 `base.scs`、`base_share.scs` 和 `base_vehicle.scs` 后，重跑了上述五个模型，并检查 Volvo 底盘、外视内饰模型，以及 Volvo 主电子镜和 MAN 前镜的内视配件模型。九次转换均退出为 0，未检出前次的材质缺失警告。本次结果存于 `reference/converted/front-feed-check/`。
- Volvo 的车厢、内饰、外视内饰及底盘模型中均未找到 `f_mirror`。对照中，MAN 的前镜相机定位点位于前镜外视配件模型，内视配件模型没有定位点。Volvo 的主电子镜相机定位点也位于外视配件模型。若前镜采样失败，下一轮可优先验证能否从单独的外视配件提供前镜定位点，以及引擎是否要求 `f_mirror` 槽位。当前转换证据尚不能确定引擎的挂载规则。
- 创建了单独的 Volvo 显示器诊断包，ZIP 内只有项目编写的清单和测试 UI。测试 UI 通过游戏内路径引用现有材质，分别检测覆盖是否加载、前镜画面是否刷新以及 `1640` 是否点亮。见 [实验步骤](experiment-plan.md)。
- 直接启动游戏返回退出码 `53`，项目测试目录未生成日志。随后确认桌面上已经有普通 ETS2 会话，运行游戏的命令行未带隔离目录参数。车辆内验证暂待该会话关闭后进行。
- 用户报告游戏内未看到诊断包时，日志确认该会话通过 Steam 默认方式启动。已将诊断 ZIP 复制到该会话使用的游戏用户目录 `mod/`，目标文件的 SHA-256 与项目构建一致。等待测试档通过 MOD 管理器启用并记录车内结果。
- 后续日志确认 `v9700fv_stock_feed_probe` 已激活并挂载，车辆随后完成载入。用户截图中，调整菜单的左右前侧镜项为灰色，右侧电子镜未见第一版青色加载条。游戏日志只确认包已挂载，截图尚无法确认诊断 UI 已绘制，前镜采样结果不确定。
- 第二版 **Screen Check** 通过 Volvo 电子镜配件定义指定独立 UI 路径，左右屏均有紫红加载块。已检查归档内容、路径和 UI 父子关系，复制到游戏 MOD 目录待复测。[第二版复测步骤](experiment-plan.md)
- 第二次实机反馈中，日志确认 **Screen Check** 激活后随存档挂载，驾驶室截图仍只有原厂右镜画面。前两版均没有新增配件单位，改装菜单无新选项符合其包内容。截图未验证诊断 UI 绘制及前镜图像来源。
- 第三版增加正式的配件条目和原创车内横屏。模型已通过官方转换工具构建，并用 ConverterPIX 回读确认 28 个顶点、14 个三角形、两种材质和两个候选镜头定位点。车辆安装与镜头激活单独验证。[原型及复测步骤](mount-prototype.md)

## 2026-12-06：四路电子镜与新屏同时黑屏

### 现象

用户在正常游戏会话（`game.log.txt` 起始 23:46:50，ETS2 1.62.3.3）中安装当时的构建后，原厂四路电子镜和新屏全部黑屏。截图中原厂右电子镜与新横屏都在位、外壳和材质正常，仅两块屏幕没有画面；顶部车内后视镜是普通反射镜，不属于四路摄像头通道，仍正常。

### 当时实际运行的包

游戏用户目录 `mod/` 中的 `v9700fv_mount_prototype.zip` 为 22:35 的 11 条目构建（日志 `Created, 11 entries`），与 `dist/` 中 23:45 的 15 条目构建不同。该构建只有一个单元：

```text
accessory_addon_int_ui_data : v9700fv.volvo.9700_23.mirror
	exterior_model:  .../accessory/mirror/camera_plastic.pmd
	interior_model:  /vehicle/bus/v9700fv/display.pmd
	overrides[]:     /def/vehicle/bus/volvo.9700_23/accessory/int_display/digital.sii
	ui_path:         /ui/dashboard/v9700fv/frontview.sii
```

即：把一个 `accessory_addon_int_ui_data` 放进了 `mirror` 槽，替换掉原厂 `cam_pla.volvo.9700_23.mirror`。

### 证据与排除项

- 静态排除：日志中没有与本 MOD 相关的资源、材质或 UI 报错；模型与外壳正常渲染，说明挂载和材质没有问题，只是可绘制纹理没有被绘制。
- 可绘制纹理格式与原厂一致：MOD 的 `frontview.dds` 与原厂 `cam_mirrors_ui.dds`、`front_cam_mirrors_ui.dds`、`tpanel_ui.dds` 同为 DXGI 72（BC1）加 mip；原厂可绘制纹理本身只是 4×4 占位图，实际渲染尺寸由 `ui_drawable_size` 决定。
- 「两个室内 UI 可绘制纹理会互相破坏」不成立：官方 MAN Lion's Coach 同时安装 `int_display/digital`、`f_mirror/camera_plastic` 和 `tpanel/temperature` 三个 `accessory_addon_int_ui_data`，其中前视镜同样是 512×1024 可绘制纹理加 `front_1x1_ui.mat`。
- 「缺少前视摄像头定位点会破坏其他通道」不成立：第二版 Screen Check 只覆盖 `int_display`，保留 `mirror` 槽原厂配件，其 UI 同样引用了 `front_1x1_ui.mat` 且车头没有 `cam_f` 定位点，原厂四路画面仍然正常。
- `mirror_data.sii` 显示引擎有固定的 7 类镜面通道（close、close small、far、far small、side、front、hood），`front_1x1_ui.mat` 对应 front 通道；Volvo 的 `cam_d`、`cam_ps`、`cam_ds`、`cam_p` 位于原厂 `mirror` 配件的外视模型上。

### 结论（静态推断，未经游戏复测）

唯一同时解释「四路原厂画面与新屏全部黑屏」的结构差异，是 MOD 单元占用了 `mirror` 槽并替换了原厂 `accessory_addon_data` 镜像配件。四路摄像头绑定在 `mirror` 配件上，配件被替换后摄像头未注册，原厂屏幕与新屏都拿不到画面。官方 MAN 的做法是把前视镜放进独立的 `f_mirror` 槽，`mirror` 槽始终保持 `accessory_addon_data`。

### 已采取的修改

- 移除 `mirror` 槽与 `set_glass` 槽的 MOD 定义（原文件保留在本地 `reference/removed-definitions/`，不提交）。
- 改为单一配件 `v9700fv.volvo.9700_23.flag_r`（`accessory_addon_int_ui_data`），挂载在车厢 `flag_r` 定位点（右前顶角），外视为原创摄像头外壳并带 `cam_m_f`、`cam_f` 定位点，内视为原创横屏；用 `suitable_for[]: "cam_pla.volvo.9700_23.mirror"` 限定只在原厂电子镜配置下出现。
- 原厂 `mirror` 槽与 `int_display` 槽不再被覆盖。
- 显示屏几何从 `set_glass` 定位点换算到 `flag_r` 定位点，换算后外壳中心在车厢坐标系中仍为 (0.9000, 1.7861, -6.6242)，与此前实机截图确认的位置一致；摄像头定位点旋转补偿了 `flag_r` 约 6.16° 的滚转，往返误差 5e-09。
- UI 单元改用 `_nameless.fv_*` 命名，诊断标记缩小到左上角两块 18×6 像素。

### 实机复测（v0.0.4，`flag_r` 方案）

原厂四路画面恢复正常，根因判断成立。但新屏完全没有出现，配件条目可安装且已安装。

日志确认 MOD 已挂载（`Active local mod v9700fv_mount_prototype (name: Volvo 9700 DD FrontView, version: 0.0.4)`），无相关报错。

### 内饰视图使用独立定位点

`standard_143d6.sii` 中 `model` 指向 `standard_143d6_int.pmd`（内饰视图），`ext_model` 指向 `standard_143d6.pmd`（外视）。两者各有自己的定位点集合：

- 车厢 `cab_143d6.pmd`：54 个，含 `flag_l`、`flag_r`、`mirror`、`int_display`、`cup_holder` 等。
- 内饰 `standard_143d6_int.pmd`：33 个，含 `mirror`、`int_display`、`set_glass`、`cup_holder`、`rv_mirror` 等，**没有 `flag_l` / `flag_r`**。
- 内饰模型与车厢模型之间是纯平移，偏移 (0.68698, -2.00000, 5.70000)，由两者共有的 `int_display`、`mirror`、`rv_mirror`、`cup_holder` 定位点一致验证。

原厂配件全部遵守同一规律：`exterior_model` 挂在车厢模型存在的定位点上，`interior_model` 挂在内饰模型存在的定位点上。例如 `warnsticker`、`bus_panel` 只有 `exterior_model` 且定位点只在车厢模型中；`intlight_bgr` 两者都有，定位点在两套模型中都存在。

因此 `flag_r` 方案的外视摄像头可以定位，内视显示屏在内饰模型中找不到定位点，不会被绘制。这解释了「配件已安装但屏幕不出现」。

### 改用 `cup_holder`（v0.0.5，实机未通过）

`cup_holder` 是唯一在两套模型中都存在、且没有原厂配件占用的定位点，因此改为单一配件 `v9700fv.volvo.9700_23.cup_holder`：

- 外视 `camera.pmd`：在车厢坐标系中把摄像头外壳与 `cam_m_f` / `cam_f` 定位点放在右前顶角 (1.2536, 2.8066, -6.5845)，再换算进车厢模型的 `cup_holder` 定位点。
- 内视 `display.pmd`：在车厢坐标系中保持已实测的屏幕位置 (0.8938, 1.7861, -6.615)，换算进内饰模型的 `cup_holder` 定位点。
- `cup_holder` 定位点带约 239.5° 的 Y 轴旋转，两个模型的旋转相同；摄像头定位点旋转已做逆补偿，换算回车厢坐标系后与官方 MAN 前视镜的取值完全一致。

实机结果：MOD 加载正常、无报错，但改装菜单里**没有出现该配件条目**，屏幕也没有出现。

排查：`cup_holder` 在 `def.scs` 与 `dlc_bus.scs` 的全部车辆中都不是已存在的配件槽位；只有 `set_cuphold` 存在。相比之下 `flag_r` 槽位在 v0.0.4 中确实出现在菜单里并可安装。结论是不要依赖未被原厂使用过的槽位名。

### 改用「`flag_r` 摄像头 + `set_glass` 显示屏」（v0.0.6）

两个配件各自使用确定可用的槽位：

- `v9700fv.volvo.9700_23.flag_r`（`accessory_addon_data`）：只带外视 `camera.pmd`，挂载在车厢模型 `flag_r`；用 `overrides[]` 强制安装显示屏，并用 `suitable_for[]` 限定只在原厂电子镜配置下出现。该槽位在 v0.0.4 实机中确认可以出现在菜单并安装。
- `v9700fv.volvo.9700_23.set_glass`（`accessory_addon_int_ui_data`）：只带内视 `display.pmd` 与 UI。`set_glass` 是本车原厂槽位，定位点存在于内饰模型 `standard_143d6_int.pmd`。

代价：安装显示屏会占用 `set_glass` 槽位，替换掉原厂装饰玻璃件（`set_glass_jewel` 等）。

几何经数值校验：屏幕四角在车厢坐标系中仍为 (0.8159–0.9718, 1.7431–1.8291, −6.6676–−6.5625)，摄像头定位点在 (1.2536, 2.8066, −6.5845)，朝向换算回车厢坐标系后与官方 MAN 前视镜取值完全一致。

### 实机复测（v0.0.6）：外壳挂载但 UI 完全不绘制

原厂四路正常，新横屏外壳已出现在原厂右电子镜正下方，但整屏纯黑，截图中看不到左上角的青色诊断块。当时优先检查可绘制纹理，后来发现屏幕几何也会产生相同现象。

与原厂可绘制纹理配置逐项比对后发现两处偏离：

1. **UI 单元命名**。全部原厂 UI 脚本的根窗口都是 `_nameless.wnd`，子单元都是 `_nameless._.<name>`（含 GPS 脚本的 `_nameless.063ae3791` 根）。本项目此前用 `_nameless.fv_root` 与 `_nameless.fv_feed` 两段式命名。第一版诊断包直接覆盖原厂 `volvo_9700_23_cam_mirrors.sii` 时用的也是这套命名，同样没有画出诊断块。
2. **可绘制纹理的采样配置**。原厂屏幕材质 `automat/ec/ec3617250f888029.mat` 的纹理块只有 `source` 与 `sampler : default`；本项目生成的材质写的是 `u_address : clamp` / `v_address : clamp`。对应的二进制 `.tobj` 头部也与原厂不同：地址模式字节为 `03 03 03`（clamp），原厂为 `01 01 01`（repeat），其后还有两个字节为 `01 01` 而原厂为 `00 00`。

v0.1.0 调整了这两处：UI 改用 `_nameless.wnd` 根与 `_nameless._.<name>` 子单元；纹理 `.tobj` 改用 `addr repeat repeat` 加 `trilinear`，重新生成后 `.tobj` 头部前 40 字节与原厂 `cam_mirrors_ui.tobj` 完全相同。随后实机仍报告黑屏。

## 2026-12-07 新屏几何与前镜通道诊断

- `01:08:34` 会话为 ETS2 `1.62.3.3s`，存档加载了 `v9700fv_mount_prototype` `0.1.0`（14 个条目）。检查时游戏 MOD 目录中的构建与当时 `dist/` 的 SHA-256 相同，安装包中的 UI 与提交 `32711c4` 的版本一致。日志未出现明确指向这套资源的加载错误。该会话还有其他启用的内容，截图确认原厂右镜有画面和新屏外壳在位。
- 原厂 Volvo 右主镜通过 `far_1x2_ui.mat` 取画面。当前新屏材质与 `set_glass` 配件都指向同一个原创 `frontview.tobj`，包内也包含对应的 `.dds`、UI 和模型。路径检查只验证文件之间的引用关系，屏幕这次能否取到动态纹理仍须观察。
- 找到可静态复验的几何缺陷。用 `dot(cross(B − A, C − A), normal)` 检查 `v0.1.0` 两个屏幕三角形，归一化结果均约 `+1`。同版本 DLC 的 MAN 前镜屏幕材质面片两块三角形均约 `−1`。[SCS Blender Tools 的 PIM 导出代码](https://github.com/SCSSoftware/BlenderTools/blob/master/addon/io_scs_tools/exp/pim/exporter.py)也对常规面反转顶点顺序。新屏是贴在盒形外壳上的单面四边形，旧绕序会使朝向驾驶员的一面进入背面剔除，盒形外壳仍可呈现轮廓。该缺陷足以遮住实时图像及任何 UI 色块，无法由旧截图单独判定 UI 是否有输出。
- `v0.1.1` 修正了原创两个模型的绕序。使用官方 Conversion Tools 2.21 重新转换，再用 ConverterPIX 回读，屏幕 2 个、显示器外壳 12 个、摄像头外壳 12 个三角形均约 `−1`。新增青色静态条、橙色 `1640` 状态条以及来自 `far_1x2` 和 `front_1x1` 的并排采样。[判读表](mount-prototype.md#如何判读)
- 前镜激活是独立的待测项。MAN 原厂使用 `cam_pla.man.lions_24.f_mirror`，将镜头定位点与屏幕归于同一 `f_mirror` 配件。本车现有原型把定位点放在 `v9700fv.volvo.9700_23.flag_r`，屏幕挂 `set_glass`。SCS [UI ID 文档](https://modding.scssoft.com/wiki/Documentation/Engine/Truck_Interior_Animations_and_IDs#Dashboards_IDs)将 `1640` 定义为由数字前镜检测控制的显示状态，且提到配件名称前缀。已有证据只确认 `flag_r` 可安装、模型包含定位点，前镜通道是否注册及其对槽位的要求待实机对照。

### 实车复测（v0.1.1）与解析修正（v0.1.2）

- ETS2 1.62.3.3 的日志确认已挂载并启用 `v0.1.1`。实测新屏显示有波动的色块，日志反复报告 `frontview.sii` 的 `_nameless._.front_detect_marker` 单元名格式错误，随后记录 UI 加载失败。色块的波动无法判断两路纹理是否刷新。
- `v0.1.2` 将报错单元的声明和子节点引用一起缩短为 `_nameless._.front_mark`，采用同版本 MAN 原厂前镜 UI 中短命名段的格式。复测时先确认解析错误消失及青色条可见，再检查其余区域。

### 前视出画与取景调整（v0.1.2 至 v0.1.3）

- ETS2 1.62.3.3 的日志确认启用了 `v0.1.2`。用户反馈和截图确认，新屏右侧正常视角可显示前方场景，左侧为后视对照，放大时右侧出现 `1x1 FRONT OR R HOOD` 占位画面。实测还报告了画面颠倒、左右镜像和车身残缺。
- `v0.1.3` 移除后视对照，采用与同版本 MAN 原厂前镜一致的 `cam_pla` 前缀和 `1640` 显示组。该组反映数字前镜检测状态，放大时的实时纹理可用性仍待复测。[SCS UI ID 文档](https://modding.scssoft.com/wiki/Documentation/Engine/Truck_Interior_Animations_and_IDs)
- 旧数字镜头的姿态换算到车厢框架后，局部上轴的垂直分量约为 −0.62。新版重建为水平无滚转的光学姿态，将镜头从车壳边缘再向前、向外移出。是否还有引擎层左右翻转或近处裁切，须用前车和路缘分别复测。

### 全屏黑屏回归（v0.1.3）

- ETS2 1.62.3.3 的日志确认启用了 `v0.1.3`，未见该项目的 UI 加载错误。实测原厂右镜正常，新横屏持续黑屏。`1640` 在此配件位置未证实能控制前视画面，该版同时更改了摄像头单元名和镜头几何，无法从该次观测单独确认黑屏成因。
- `v0.1.4` 恢复 `v0.1.2` 的配件单元名和已出画的根窗口直挂采样，保留全屏布局和新版镜头几何。先复测常规视角出画，再验证放大时的占位图和镜头方向。

### 中键放大与左右镜像（v0.1.4 至 v0.1.5）

- 游戏 `mod/` 中的 ZIP 与 `v0.1.4` 构建包哈希一致。用户实测常规视角有全屏前视，画面左右镜像。鼠标中键放大时，新屏出现 `1x1 FRONT OR R HOOD`，原厂右电子镜同帧仍有画面。
- 本机 ETS2 1.62.3.3 的 `base_share.scs` 中，`front_1x1_ui.mat` 使用 `ui.rfx` 并引用随游戏提供的 `front_1x1.tobj`。截图中的文字来自前镜通道的占位图。普通视角出画和放大时回落为占位图符合随视野变化停止渲染的现象，具体判定条件仍待复测。
- `v0.1.5` 仅水平翻转原创显示面片的纹理坐标。把独立配件内的 `cam_m_f` 从车外摄像头移到屏幕平面，检验镜面定位与屏幕可见性对齐后的放大行为。`cam_f` 保留原坐标、方向及配件定义。仍由根窗口直接采样原厂材质。

### 改用模型前镜材质（v0.1.5 至 v0.1.6）

- 游戏 `mod/` 中的 ZIP 与 `v0.1.5` 构建一致。用户实测按住绑定为「放大/缩小车内视角」的鼠标中键时，占位字样仍出现且左右翻转。移动镜面定位点并未解决原 UI 路径的临时放大问题。
- 本机 ETS2 1.62.3.3 的 MAN Lion’s Coach 与 Scania Touring 普通前镜内饰模型均引用 `eut2.dif.lum.rfx` 材质，其纹理源为 `/material/environment/mirror/front_2x1.tobj`。新版在原创面片上使用同类材质和该游戏内纹理路径。屏幕配件在镜面反射视图中隐藏，以避免反射时再次读取镜面画面。[SCS 配件定义](https://modding.scssoft.com/wiki/Documentation/Engine/Units/accessory_addon_data)
- 镜头位置保持在外壳前方，回转向车身 38° 并下俯 55°。按 2:1 画幅、0.15 m 近裁面，分别假设水平视场 68°、84° 和 100°，投影同版本 Volvo 车身三角网格，自车约占 29.1%、31.1% 和 30.2%。实际引擎视场、遮挡、放大时是否续画以及通电状态均待实测。

### 直连材质回归（v0.1.6 至 v0.1.7）

- 本机游戏日志确认 ETS2 1.62.3.3 启用了 `v0.1.6`，游戏 `mod/` 中的 ZIP 与构建包哈希相同。用户实测新屏在启动前后均显示倒置的 `2x1 FRONT OR R HOOD`，启动后原厂右电子镜正常。日志未报告对应材质缺失。
- `v0.1.7` 恢复 `v0.1.5` 的整个显示链路，包括独立 UI、可绘制纹理、原有显示配件类型和供电配置。保留 `v0.1.6` 的摄像头取景模型。此轮复测重点是断电时的黑底与通电后的常规前视，中键临时放大的前镜刷新问题仍待验证其他机制。

### 车头构图与镜头位置调整（v0.1.7 至 v0.1.8）

- 游戏目录中的包与 `v0.1.7` 构建一致。用户实测常规驾驶视角可用，中键放大时仍退到镜像的 `1x1 FRONT OR R HOOD` 占位纹理。
- 按涂鸦将自车轮廓放在画面下方。取景点下移 72 cm、内移 45 cm、前移 32 cm，车厢坐标约为 (0.894, 2.091, −7.099) m。按 2:1 画幅、0.15 m 近裁面及假设水平视场 68°、84°、100° 投影原厂 Volvo 车身网格，自车约占画面 30%–33%，上三分之一被车体覆盖约 0%–1%。
- 镜头与显示屏的高度差缩小，供复测取景点更接近放大视野时能否维持前镜渲染。前镜可见性取决于哪一定位点仍未知。继续使用已实测可出画的仪表 UI 和供电配置。

### 外置壳体上移（v0.2.1）

- 游戏目录中的包与 `v0.1.8` 构建一致，用户确认功能正常，反馈外置壳体在车外视角突兀。按截图标注和实车照片的比例，改为右前挡风玻璃侧缘的短支臂和倒角壳体。可见壳体比上一版高约 60 cm。
- 在同版本 Volvo 车身网格上，对底座中心和四个采样点投射，车身外表面约在底座内端外 8–14 mm，落在底座包围范围内。新壳体使用原创网格，两个前镜定位点沿用 `v0.1.8` 的数值。游戏内阴影、贴合与渲染回归待复测。

### 屏幕边框与广角变形（v0.2.2）

- `v0.2.1` 实测截图显示，新屏边框会在阳光照射条件下变为亮色。该边框使用与外置壳体共用的 `eut2.dif.rfx` 材质。ETS2 1.62.3.3 的原厂右电子镜内侧模型使用粗纹塑料、对应法线贴图和 `interior_reflection_blurry3` 内饰反射。[SCS 材质文档](https://modding.scssoft.com/wiki/Documentation/Tools/SCS_Blender_Tools/Supported_shaders)
- 新版为边框生成独立材质，通过已安装游戏的路径引用相同贴图。保留原厂底色和塑料的 Fresnel 参数，降低高光及环境反射系数。包内仅有生成的材质定义，实车明暗变化待复测。
- 显示面划分为 16 × 8 网格，由纹理坐标做轻度桶形变形。四条边保留完整原始画幅，供电、取景定位及原生前镜视场继续采用现有配置。该变形调整画面呈现，实际可见范围仍由游戏引擎的前镜渲染决定。

### 边框顶点切线（v0.2.3）

- 本机 ETS2 1.62.3.3 在启用 `v0.2.2` 后反复记录 DX11 `Unable to map attribute (tangent)`。对应边框的法线贴图着色器要求切线，之前转换出的网格缺少该顶点属性。用户截图中实时画面可见，边框消失。
- 生成边框网格时沿纹理 U 轴写入每个顶点的切线，并按 SCS 约定设置方向符号。读回转换后的 PMG，确认边框的 24 个顶点均包含切线，显示面网格、内饰材质与 UI 保持原有版本。游戏内边框亮度待复测。[SCS PIM 导出代码](https://github.com/SCSSoftware/BlenderTools/blob/master/addon/io_scs_tools/exp/pim/exporter.py)

### 前视屏边缘采样和朝向（v0.2.4，2026-12-07）

- 用户报告新屏左缘持续闪烁绿线。`v0.2.3` 的前镜 UI 采样覆盖整个 `front_1x1` 输入，模型 UV 触及可绘制纹理边界且启用了重复寻址。作为采样串色修复，新版横向各避开原生画面的 1%，模型 UV 在 512 × 256 的可绘制纹理四边各内收 2 个像素。转换后的屏幕材质在 U、V 两轴均使用边缘钳制。绿线是否消失待车内复测。
- 从本机 ETS2 1.62.3.3 Coaches DLC 的 `accessory/int_display/digital_int.pmg` 提取原厂右屏显示面的四点，取其平均横轴与几何法线。`int_display` 在左舵内饰模型中的定位点为单位旋转。新屏法线朝驾驶位，偏航约 60.82°、向下约 2.64°，横边倾斜约 0.37°。新屏保留先前的安装中心，`cam_m_f` 与显示面共用朝向，取景点 `cam_f` 使用原参数。
- 按相同版本的 `standard_143d6_int` 和 `digital_int` 网格检查，新屏外壳包围盒与这两处内饰网格无相交。已通过 SCS Conversion Tools 构建及 ZIP 校验。在游戏标题界面替换了同名测试包，安装文件与构建包的 SHA-256 一致。驾驶位观感和渲染待复测。

### Steam 创意工坊首发（v0.2.4，2026-12-07）

- SCS Workshop Uploader 1.62.1 初次校验发现版本索引需要通用包，并且声明 `dlc_bus` 依赖时不能同时使用同名子目录。改用带 `dlc_dependencies` 的 `base/` 布局，并添加仅显示兼容范围的通用信息包。使用安装的 ETS2 1.62.3.3 资源重新校验通过。工坊包与本地 ZIP 的 14 项游戏资源逐一一致。
- 公开条目采用双语标题、640 × 360 JPG 封面和两张原始实机图，驾驶室截图在画廊首位。Steam 查询返回公开状态，页面描述与发布文案一致。[工坊页面](https://steamcommunity.com/sharedfiles/filedetails/?id=3852224944)

