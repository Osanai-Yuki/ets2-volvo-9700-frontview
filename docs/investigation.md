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

原厂四路正常，新横屏外壳已出现在原厂右电子镜正下方，但整屏纯黑，连左上角的青色诊断块都没有。诊断块缺失说明 UI 根本没有被画进可绘制纹理，问题不在摄像头通道。

与原厂可绘制纹理配置逐项比对后发现两处偏离：

1. **UI 单元命名**。全部原厂 UI 脚本的根窗口都是 `_nameless.wnd`，子单元都是 `_nameless._.<name>`（含 GPS 脚本的 `_nameless.063ae3791` 根）。本项目此前用 `_nameless.fv_root` 与 `_nameless.fv_feed` 两段式命名。第一版诊断包直接覆盖原厂 `volvo_9700_23_cam_mirrors.sii` 时用的也是这套命名，同样没有画出诊断块。
2. **可绘制纹理的采样配置**。原厂屏幕材质 `automat/ec/ec3617250f888029.mat` 的纹理块只有 `source` 与 `sampler : default`；本项目生成的材质写的是 `u_address : clamp` / `v_address : clamp`。对应的二进制 `.tobj` 头部也与原厂不同：地址模式字节为 `03 03 03`（clamp），原厂为 `01 01 01`（repeat），其后还有两个字节为 `01 01` 而原厂为 `00 00`。

v0.1.0 起两处都改为与原厂一致：UI 改用 `_nameless.wnd` 根与 `_nameless._.<name>` 子单元；纹理 `.tobj` 改用 `addr repeat repeat` 加 `trilinear`，重新生成后 `.tobj` 头部前 40 字节与原厂 `cam_mirrors_ui.tobj` 完全相同。尚未在游戏内确认。

