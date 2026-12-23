# x-ai-sponsorship-ops

> **X（Twitter）中文区 & YouTube AI 赛道商单尽调与飞书组局分单一条龙 Agent Skill + 日式极简交互 SOP 工作台**

以后收到任何品牌方或中介的商单 Brief（微信消息、邮件、截图、PDF 或产品官网），直接丢给 AI Agent，一键跑完：**联网防灰产/套壳尽调 → 缺项追问甲方话术 → 飞书 14+8 字段建表 CSV → 3 套社群群发招募话术**。

---

## 核心痛点解决

X 和 YouTube 的 AI 赛道商单鱼龙混杂：
- 大量**套壳跑路站 / 乱扣费订阅陷阱 / 灰产换脸 / 币圈盘 / `.zip` 木马盗号邮件**；
- 甲方首轮沟通经常只丢一句“怎么报价”，漏掉**测试号、账号黑白名单（如排除 Web3/币圈）、国内灵工平台（如京灵）实名与 T+7 工作日结算**等关键条件；
- 收到批量单想在圈子里用**飞书报名链接组局（抽佣盈利 or 0 抽佣公益）**时，每次重新建表、防跳单、写群发公告都很耗时。

---

## 一条龙 5 步能力

| 步骤 | 能力模块 | 核心产出 |
| :--- | :--- | :--- |
| **Step 0** | Brief 自动解析 | 从文字/截图/邮件/PDF 自动抽取品牌、官网、排期、黑白名单与结算条件 |
| **Step 1** | **AI 联网防灰产尽调** | 联网核查公司主体、域名真实性、Reddit/Trustpilot/X 口碑、灰产与木马红线；输出 **🟢绿灯 / 🟡黄灯 / 🔴红灯** 报告（**红灯自动熔断，绝不推给群友**） |
| **Step 2** | **甲方信息补全清单** | 对照 6 大类 16 项自动找缺口，生成可直接复制的中/英文追问话术（或红灯礼貌拒单话术） |
| **Step 3** | **飞书多维表格一键建表** | 运行 `scripts/generate_feishu_csv.py` 生成 UTF-8 BOM CSV（含 Web3 黑白名单、京灵等灵工平台支持、裂变推荐人、防跳单隐藏列） |
| **Step 4** | **3 套群发招募话术** | 按「盈利抽佣 10%–20%」或「0 抽佣公益互助」口径，同时生成大群公告 / 极简快讯 / 头部 1v1 私聊 |
| **附赠** | **离线交互 SOP 工作台** | `docs/index.html`：纯本地单文件日式和色纯色极简工作台（风控雷达、动态缺项追问、微信气泡实时预览、抽佣滑块速算） |

---

## 快速安装（支持 Antigravity / Claude Code / Codex / Cursor 等）

### 方式一：Git Clone 安装到全局 Skills 目录（推荐）

```bash
git clone https://github.com/modengsir/x-ai-sponsorship-ops.git ~/.agents/skills/x-ai-sponsorship-ops
```

### 方式二：直接把仓库下载到本地使用交互 SOP 手册

双击打开 [`docs/index.html`](./docs/index.html) 即可离线使用完整的日式极简交互工作台（支持生成和纸 / 抹茶竹青 / 樱纸薄红 / 墨染深色 4 套纯色和风皮肤）。

---

## 日常怎么用（丢 Brief 直接尽调）

安装完成后，以后收到任何商单 Brief，直接发给你的 AI 助手：

```text
用 x-ai-sponsorship-ops 帮我尽调一下这个商单 Brief：
[直接粘贴品牌方/中介发的邮件、微信文字、产品官网，或直接拖入 Brief 截图/PDF]
```

如果你还想顺手在圈子里组局分单，补一句模式即可：

```text
用 x-ai-sponsorship-ops 一条龙处理这个商单（盈利统筹抽佣 15% / 或 0 抽佣公益撮合），顺便帮我导出飞书建表 CSV 和 3 套群发招募话术：
[粘贴 Brief]
```

完整输入输出范例见：[`examples/brief-intake-example.md`](./examples/brief-intake-example.md)

---

## 仓库目录结构

```text
x-ai-sponsorship-ops/
├── SKILL.md                             # Skill 核心指令（Brief → 联网尽调 → 追问甲方 → 飞书组局）
├── README.md                            # 使用说明与快速上手
├── LICENSE                              # MIT License
├── docs/
│   └── index.html                       # 日式极简纯色交互 SOP 工作台（离线可用 / 支持 GitHub Pages）
├── examples/
│   └── brief-intake-example.md          # 实战 Brief 一条龙处理示例
├── references/
│   ├── brand-intake-templates.md        # 品牌方 6 大类 16 项核对清单 & 中英追问/拒单话术
│   ├── feishu-setup-guide.md            # 飞书多维表格 14+8 字段 & 防跳单视图指南
│   └── group-broadcast-templates.md     # 3 套群发招募话术模板（含裂变转介绍）
└── scripts/
    └── generate_feishu_csv.py           # 一键生成 UTF-8 BOM 飞书建表 CSV 脚本
```

---

## 手动运行飞书建表 CSV 脚本示例

```bash
python3 scripts/generate_feishu_csv.py \
  --campaign "AI视频工具商单" \
  --mode profit \
  --margin 15 \
  --currency RMB \
  --output ./飞书报名表.csv
```

参数说明：
- `--campaign`：商单项目名称
- `--mode`：`profit`（盈利统筹抽佣）或 `nonprofit`（0 抽佣公益撮合）
- `--margin`：盈利模式加价比例（如 `15` 表示 15%）
- `--currency`：默认币种（`RMB` / `USD` / `USDT`）

---

## License

[MIT](./LICENSE)
