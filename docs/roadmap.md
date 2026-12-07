# 里程碑与当前任务

| 阶段 | 结果 |
| --- | --- |
| 技术调查 | 检查原厂镜头、定位点和可选配件槽，记录在 [调查记录](investigation.md)。 |
| 独立补盲屏 | 常规驾驶视角有实时前视画面。摄像头与横屏分别挂载在两个原有配件槽。 |
| `v0.2.4` | 已通过官方校验并公开发布到 [创意工坊](https://steamcommunity.com/sharedfiles/filedetails/?id=3852224944)。边缘采样调整及新屏朝向仍需车内复测。 |
| 后续验证 | 复测放大、图形设置、性能、日志、存档和卸载。按 [测试与验收](testing.md) 记录结果。 |

构建与提交格式见 [工坊准备与上传](../workshop/README.md)。

## 工具准备

- SCS Game Archive Extractor：本地检查原厂资源；SCS Game Archive Packer：准备正式打包流程。
- 按需准备 Blender、SCS Blender Tools 和 SCS Conversion Tools；Python 3、PowerShell 与 Git 可用于辅助分析和开发。
- 发布阶段准备 SCS Workshop Uploader。具体版本与操作以 [SCS Modding Wiki 工具文档](https://modding.scssoft.com/wiki/Documentation/Tools) 和实际安装环境为准。
