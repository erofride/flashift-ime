# FLASHIFT · 搜狗输入法皮肤

小闪的猫耳状态栏、荧光色候选框，还有蓝色系的 Ero 系列。每款都包含横排、竖排候选框和状态栏图案。

[下载 8 款皮肤](https://github.com/erofride/flashift-ime/releases/latest) · 设计 **ero fride**

![各系列原始候选框与状态栏底图](preview.png)

## 挑一款安装

在装有搜狗拼音输入法的 Windows 电脑上，下载需要的单个 .ssf 文件并双击。如果没有文件关联，从输入法皮肤管理界面选择本地皮肤。换回原皮肤也在同一处操作。

| 文件 | 样式 | 适合 |
| --- | --- | --- |
| Flashift-Flash.ssf | 小闪 · 疾电 | 常规桌面 |
| Flashift-Flash-Mini.ssf | 小闪 · 疾电小号 | 窗口比较紧凑时 |
| Ero-Tide.ssf | 潮汐 | 常规尺寸 |
| Ero-Tide-Fit.ssf | 潮汐 · 原尺寸 | 偏好原版布局 |
| Ero-Tide-Mini.ssf | 潮汐 · 小号 | 需要留出更多屏幕空间时 |
| Ero-Tide-HD.ssf | 潮汐 · 高清 | 150% 缩放 |
| Ero-Blue-Cut.ssf | 蓝黑切角 | 喜欢简洁、高对比的候选框 |
| Ero-Six-Star.ssf | 六星 | 喜欢带人物插画的候选框 |

预览展示底图，候选文字与状态按钮由输入法绘制。实际大小还会受输入法版本、字体和系统缩放影响。

## 自己改颜色或图案

每款的源文件在 skins 目录。UTF-8 编码的 .ini 记录主题名称、字体颜色、分区拉伸和按钮位置。同名 .art.zip 里是原始尺寸的 PNG 或 BMP 素材。解压编辑后，按原文件名放回 ZIP 根目录即可。

在仓库根目录运行 `python build.py`（Python 3.9 或更新版本）。脚本会检查图片引用，将布局转换为 UTF-16 LE，并把可直接安装的皮肤写到 dist 目录。只使用 Python 标准库。

本项目仅提供皮肤资源，不包含输入法程序、词库、输入历史或个人配置。与搜狗官方无隶属关系。
