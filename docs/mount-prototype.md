# 右前补盲独立屏原型

实机反馈的目标位置是原厂右电子镜正下方的红框。原型使用独立黑色横屏，给原厂右电子镜保留完整显示面积。屏幕位置沿用此前实机截图确认的坐标，主要覆盖右前方近地和路缘。

## 安装与观察

1. 在测试存档的 MOD 管理器停用 **Stock Feed Probe** 和 **Screen Check**，将 **Volvo 9700 DD FrontView** 放到最高优先级。
2. 确认车辆使用官方 Volvo 9700 DD 左舵和原厂 **Mirrors → Factory Camera Mirrors**。本 MOD 的配件只在已安装该原厂电子镜时出现。
3. 在配件改装中找到新的 **FrontView Right-Front Camera** 条目并应用配置。它不会出现在 Mirrors 改装点里，也不会替换原厂电子镜选项。上一版装过的 `cup_holder` 槽配件需要先移除。安装摄像头会通过 `overrides[]` 自动装上显示屏，显示屏占用 `set_glass` 槽位。
4. 回到驾驶室加电。在原厂右电子镜下方确认新横屏位置和间隙，检查原厂四路电子镜及导航是否正常。
5. 新屏左上角的青色小块表示测试 UI 已绘制；橙色小块对应前视电子镜检测（`1640`）。请以采样区是否实时刷新，以及画面中车身右前缘和近地盲区的位置判断视野。
6. 验证结束后，在原测试档移除该配件并保存，再禁用 MOD。

## 实现状态

两个配件，各自使用确定可用的槽位：

- `v9700fv.volvo.9700_23.flag_r`（`accessory_addon_data`）：只带外视 `/vehicle/bus/v9700fv/camera.pmd`，挂载在车厢模型 `flag_r`（右前顶角）。带 `cam_m_f` 与 `cam_f` 定位点，方向取自官方 MAN 前视镜并补偿了 `flag_r` 约 6.16° 的滚转。`overrides[]` 强制安装显示屏，`suitable_for[]: "cam_pla.volvo.9700_23.mirror"` 限定只在原厂电子镜配置下出现。
- `v9700fv.volvo.9700_23.set_glass`（`accessory_addon_int_ui_data`）：内视 `/vehicle/bus/v9700fv/display.pmd`，位于原厂右电子镜正下方，外壳约 20 × 10 cm，屏幕材质使用 `eut2.dif.lum` 与 `aux[5] = (2000.0, 10.0)` 自发光参数。UI 为 `/ui/dashboard/v9700fv/frontview.sii`，整屏引用 `front_1x1_ui.mat`；可绘制纹理为 `/vehicle/bus/v9700fv/frontview.tobj`，尺寸 (512, 256)。

关键约束：配件的 `interior_model` 由**内饰模型** `standard_143d6_int.pmd` 的定位点决定，`exterior_model` 由车厢模型 `cab_143d6.pmd` 的定位点决定。因此不能用只存在于车厢模型的 `flag_r` 挂内视屏（v0.0.4 失败原因），也不要用从未被原厂使用过的槽位名（v0.0.5 的 `cup_holder` 在菜单里不出现）。

原厂 `mirror` 槽和 `int_display` 槽不被覆盖。代价是显示屏占用 `set_glass` 槽位，会替换原厂装饰玻璃件。四路画面黑屏的原因见 [调查记录](investigation.md)。

摄像头通道是否被引擎识别和实时前视画面仍待游戏内实测。若屏幕出现但画面为黑，先看左上角青色诊断块：出现表示 UI 已绘制、问题在摄像头通道；不出现表示 UI 或挂载仍有问题。

## 构建

运行 `python scripts/build-mount-prototype.py <SCS Conversion Tools 2.21目录>` 生成 `dist/v9700fv_mount_prototype.zip`。构建在项目的 `reference/prototype-builds/` 内创建转换目录，仅归档原创定义、模型、材质和纹理。构建依赖 [SCS Conversion Tools](https://modding.scssoft.com/wiki/Documentation/Tools/Conversion_Tools)。
