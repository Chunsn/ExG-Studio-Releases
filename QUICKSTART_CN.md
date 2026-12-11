# ExG Studio Windows 试用版

本版面向 ExG8 RevB 0001（RB64）与 Hub 0001，Windows 10/11 x64。试用项目是八路共参考采集、保存、回放和基础信号分析。样例是数学合成信号，适合先熟悉流程。

## 第一次使用

1. 运行下载的安装程序，使用当前 Windows 用户安装。启动桌面上的 **ExG Studio 试用版**。软件可离线运行。
2. 无设备时，打开回放，选择安装目录中的 `Example` 文件夹。应看到 5 秒、500 SPS、2,500 帧，CH1～CH8 的主频依次为 5～12 Hz。
3. 使用实板时，先完成安装，打开 RevB，Hub 通过 USB-C 数据线接电脑。在 Studio 右侧选择 **Hub USB-C**，读取设备身份。
4. 选择八路外部共参考、2 kSPS、×1，先记录 5 秒。期望 10,000 帧，停采确认后可回放。一次仅运行一个采集任务。
5. Hub 记录默认在 `%LOCALAPPDATA%\ExG Studio Pilot\Hub\sessions`。保留会话整个文件夹，包括清单、原始包、HDF5、质量和事件文件。USB 意外中断后的有效前缀标记为 incomplete，恢复后需显式开始新记录。

## 基础分析

双击安装目录的 **ANALYZE-SAMPLE.cmd** 可验证并分析样例。结果位于 `%LOCALAPPDATA%\ExG Studio Pilot\Analysis` 的新目录，含八通道 CSV 与 JSON。字段包括原码平均值、去均值 RMS、峰峰值、1 Hz 以上 Welch 功率谱主峰与名义输入电压 RMS。名义电压使用记录中的增益和参考电压。结果用于观察波形与设备性能，未做外部幅度校准。

分析其他记录时，在安装目录执行：

```bat
runtime\python.exe pilot_tools.py analyze "D:\MyRecord"
```

SDK 和 Agent 设置见同目录 AGENT_CN.md。现场记录始终保存在电脑上。对本发行版，已验证的接收基线为 Hub A105。

## 离线交付

先从独立安装 U 盘运行安装包，安装后拔出 U 盘，再接 Hub。不需要系统 Python 或网络。数据保存在电脑用户目录。版本选择与归档请访问 https://github.com/Chunsn/ExG-Studio-Releases。
