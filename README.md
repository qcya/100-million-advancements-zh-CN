<!-- 制作：ChatGPT（Codex）｜任务：一亿进度社区简体中文发行说明 -->
# 一亿进度 · 简体中文汉化版

Minecraft Java 26.4.1 的非官方中文移植，基于 [KentBrought 的 100 Million Advancements](https://github.com/KentBrought/100-million-advancements)。感谢原作者的创意与实现。这里单独发布中文模组，未获官方背书。

**[下载简中模组 JAR](https://github.com/qcya/100-million-advancements-zh-CN/releases/download/zh-CN-1.0.1/100M-26.4.1-zhCN-1.0.1.jar)**　·　[版本说明及校验文件](https://github.com/qcya/100-million-advancements-zh-CN/releases/tag/zh-CN-1.0.1)　·　[原版发布页](https://github.com/KentBrought/100-million-advancements/releases/tag/v1.21.0-preview.13)

## 1.0.1 更新

- 优化 1,107 条配方进度的名称及描述，区分合成、切石、熔炉、高炉、烟熏和锻造。
- 修复组合搜索漏项、误匹配与筛选串类的问题；支持 `主手:钻石 副手:石头`、`脚下:石头 正东:工作台 副手:钻石`，以及全角符号和带千位分隔符的编号。
- 保留原有条件、编号、排序及存档映射。关闭游戏后替换旧 JAR 即可；已有世界建议先备份。旧版仍可从 [1.0.0 发布页](https://github.com/qcya/100-million-advancements-zh-CN/releases/tag/zh-CN-1.0.0) 下载。

## 安装

1. 准备独立的 Minecraft Java **26.4.1** 实例，使用 Java 25。推荐使用 Fabric Loader 0.20.1。1.0.1 已通过离线校验，尚未在游戏中复测。原作者另支持 Forge 和 NeoForge，本中文版本尚未在这两个加载器上验证。
2. 从上面的下载链接取得一个 JAR，放到该实例的 `mods` 文件夹。不要解压。同一实例只能保留一份 `fieldnotes` 模组。中文版已包含原版功能及内置规则，请勿叠加原版 JAR 或独立数据包。
3. 选择简体中文，新建单人生存世界，耐心等待第一次加载。按 **L** 打开进度页，选择「全部」，滚动缩小或点击「全览」。勾选「已完成」查看实际所得，输入 `#100000000` 可定位最后一项。
4. 需要体验限时挑战时，在主菜单点「进度竞速」。第一次建议用新存档，已有世界请先备份。回到英文版时关闭游戏并换回原版 JAR。

## 这个版本翻译了什么

简中界面、搜索和筛选提示、分类、竞速与段位、基础进度、组合条件和聊天查询。原版大量使用英文谐音和笑话，本版采用简短的条件描述，优先讲清楚怎么达成，省略了部分玩笑和别名。显示文字固定为中文，切换游戏语言不会完整恢复英文。汉化使用 AI 辅助，欢迎在 [Issues](https://github.com/qcya/100-million-advancements-zh-CN/issues) 反馈。请附实际 JAR 文件名、进度编号或搜索词、实际结果和预期结果；有截图更好。

上游的一亿项由 32 万个独立进度、6000 万种双手组合、3968 万种方块与副手组合组成。组合在运行时生成，可单独计数。这里保留了进度编号和原有排序。没有逐一手动体验一亿种组合。

## 校验和来源

中文发行版 1.0.1 对应上游 `v1.21.0-preview.13`，游戏内的模组版本号沿用上游。文件大小 160,535,862 字节。可运行 `python verify.py 100M-26.4.1-zhCN-1.0.1.jar` 检查文件、内置规则和索引。仅依赖 Python 3.10 以上标准库。

- 模组原作与代码版权归 KentBrought，参见 [LICENSE](LICENSE) 和 [NOTICE.txt](NOTICE.txt)。原作美术、标识及品牌不在 MIT 授权内。未包含作者的演示片、宣传图或游戏本体。
- 本仓库仅提供非官方简中发行文件、说明和校验脚本。技术问题请先排除其他模组干扰，汉化反馈请留在本仓库。
- Minecraft 属于 Mojang 与 Microsoft。本项目与 Mojang、Microsoft 无隶属关系。
