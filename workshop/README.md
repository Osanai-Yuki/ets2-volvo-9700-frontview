# Steam 创意工坊

当前发布版为 `v0.2.5`。SCS Workshop Uploader 1.62.1 校验通过，工坊标记了 Coaches DLC 依赖。[公开条目](https://steamcommunity.com/sharedfiles/filedetails/?id=3852224944)

- 标题采用 [title.txt](title.txt)，中文在前，英文在后。
- 创意工坊页面采用 [description.txt](description.txt)。[初稿与订阅者视角审读](listing-review.md)
- [封面原图](media/cover.png) 由图二重制。首张画廊图为 `media/01-cockpit.png`，展示新增横屏。第二张为 `media/02-exterior.png`，展示车辆外观。两张实机截图随工坊页面使用。

## 打包与上传

先按 [构建说明](../scripts/README.md) 生成本地 ZIP，再运行工坊打包脚本。上传器的 Mod data 选择输出的 `upload/`，Preview image 选择同级 `preview.jpg`。工坊封面为 640 × 360 JPG，游戏内图标为 276 × 162 JPG。[SCS 上传说明](https://modding.scssoft.com/wiki/Tutorials/SCS_Workshop_Uploader/How_to_upload_new_mod%3F)

本地 ZIP 和工坊版本目录使用同一包名 `v9700fv_mount_prototype` 和同一版本号，支持范围为 ETS2 1.62.*。工坊包在 `manifest.sii` 声明 Coaches DLC 依赖，面向其他游戏版本的信息包只提示兼容范围。首页标题由上传器设置。[SCS 工坊包结构](https://modding.scssoft.com/wiki/Documentation/Tools/SCS_Workshop_Uploader/Workshop_mod_structure)
