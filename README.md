# 🚗 小米汽车销售工作台（Local AI Sales CRM）

一套面向一线汽车销售顾问的**本地优先（Local-First）客户管理与 AI 跟进参谋系统**。

无需购买云服务器、无复杂前端构建步骤，基于 **本地 SQLite + 零依赖可视化 Web 工作台 + 无状态双子代理（归档 & 参谋）**，自动从日常沟通记录中提炼结构化购车档案、深度用户画像、双向待履行承诺与每日跟进话术，并支持一键建表同步至 **飞书多维表格（Bitable）** 或 **Notion**，实现“工位电脑高效处理，展厅手机随时查阅”。

> *注：本项目为个人开源效率工具，非小米官方产品。公开仓库采用本地文件/收件箱导入模式，不包含任何第三方客户端逆向或凭据读取模块；文档截图与示例均为程序生成的虚构演示数据。*

![今日工作台桌面预览](docs/preview/desktop.png)

<p align="center">
  <a href="docs/preview/customers.png">📊 查看客户档案库截图</a> ·
  <a href="docs/preview/mobile.png">📱 查看分屏/窄屏模式截图</a> ·
  <a href="AGENTS.md">🤖 智能体自动部署与定时手册</a> ·
  <a href="skills/xiaomi-crm-daily/SKILL.md">⚙️ 本地每日工作流</a> ·
  <a href="skills/muse-cloud-followup/SKILL.md">📱 Muse 云端盯盘技能</a> ·
  <a href="skills/xiaomi-crm-daily/references/schema.md">📋 完整字段字典</a>
</p>

---

## ✨ 核心功能亮点

- **🎯 今日跟进工作台 & 双向承诺追踪**
  - 按「今日待办 / 已逾期 / 暂缓 / 已完成」清晰分层，内置可直接复制微调的微信参考话术。
  - 自动从对话原话中识别双方明确承诺（例如*“明早十点前给您发月供对比”*），生成带原话依据与截止时间的待履行清单，任务完成状态双向联动。
- **🧠 20+ 项购车档案 + 朋友圈与长期记录立体画像**
  - 自动归档意向车型（SU7 / YU7 系列）、配色、预算、置换/金融需求、竞品对比、决策人与核心卡点。
  - 结合长期聊天活跃统计与朋友圈点赞评论互动，持续沉淀客户的**人物标签、人际关系与社交圈（配偶/父母共同拍板、老车主熟人转介绍链路）、兴趣喜好、朋友圈生活轨迹、高频回复时段与决策风格**。
  - **人工修改保护锁**：销售在网页上手动改过的字段自动加锁（带锁标提示），后续 AI 归档不会覆盖人工修正结果。
- **🗂️ 待分类联系人分拣窗（防干扰、省算力）**
  - 新导入或身份不明确的联系人默认进入「待分类」收件箱；一键标记为「同事」或「非客户排除」后，后续导入与 AI 分析自动跳过，不浪费模型算力、不污染客户库。
- **🤖 通用 Agent Skill 与无状态双子代理架构**
  - 遵循通用 `SKILL.md` 规范，兼容 **WorkBuddy / CodeBuddy、Claude Code、Antigravity、Cursor、Codex** 等本地智能体。
  - 拆分为 `crm-archiver`（增量归档专员）与 `crm-advisor`（销售跟进参谋）两个无状态子代理：每批次独立上下文、带乐观锁校验、**单次任务完成后即刻销毁会话**，杜绝长期运行后不同客户记忆串台。
- **☁️ 飞书多维表格 & Notion 一键建表同步**
  - 在网页设置中填入应用凭据即可**一键自动创建云端标准表结构**，无需手动逐列配置。
  - 支持飞书单向增量推送，以及 Notion 增量推送 + 手机端「已完成」状态回拉 + 可选的受管「CRM 自动更新」页面摘要块（不覆盖销售手写的个人笔记）。

---

## 🚀 快速开始

**环境要求**：Python `3.10+`（无需额外安装第三方 Web 框架）。

### 1. 零配置体验独立演示模式
想直接看界面交互效果，Windows 下双击 **`start_demo.cmd`**，或在终端运行：

```powershell
python skills/xiaomi-crm-daily/scripts/web_server.py --demo --open
```
> 演示模式运行在独立的临时内存/文件库上，预置了完整的模拟购车客户、承诺与跟进任务，关闭即自动清理，不会触碰正式数据库。

### 2. 启动正式本地工作台
日常正式使用双击 **`start_dashboard.cmd`**，或运行：

```powershell
python skills/xiaomi-crm-daily/scripts/web_server.py --open
```
默认仅监听本机回环地址 `http://127.0.0.1:8799`（若端口被占用会自动顺延）。正式数据库默认保存在用户主目录 `~/.xiaomi-crm/crm.db`（可通过环境变量 `XIAOMI_CRM_HOME` 或 `XIAOMI_CRM_DB` 自定义）。

---

## 🤖 让 AI 智能体一键部署与配置定时任务

本仓库内置了面向本地智能体的标准部署手册 **[AGENTS.md](AGENTS.md)**。如果你使用 **WorkBuddy、Claude Code、Antigravity 或 Cursor**，直接把下面这段提示词发给它即可完成安装与早/午/晚定时调度配置：

```text
请阅读本仓库根目录的 AGENTS.md，帮我将 skills/xiaomi-crm-daily 和 agents/ 安装到当前智能体环境中，初始化本地 CRM 数据库并启动可视化工作台；验证通过后，如果当前环境支持定时任务，请按 AGENTS.md 中的早、午、晚模板询问我期望的时间并配置每日自动跟进流程。
```

也可以通过命令行手动安装技能到本机智能体目录：

```powershell
# 自动检测本机已有的智能体目录（WorkBuddy / Claude Code / Antigravity / .agents）并安装
python install_skill.py --crm-only

# 若导入数据中包含 .silk 格式语音，附加 --with-voice 自动准备独立语音转码环境 (silk-python)
python install_skill.py --crm-only --with-voice
```

---

## 📥 数据导入与每日自动化流程

系统通过**本地收件箱（`~/.xiaomi-crm/inbox/`）**接收已获授权的业务沟通导出文件（支持 UTF-8 `JSON`、`JSONL`、`CSV`，以及关联的 `.wav` / `.silk` 语音文件），按文件哈希与消息 ID 自动幂等去重。

### 标准单条记录格式示例（`examples/sales.jsonl`）
```json
{"contact_id":"C001","contact_name":"陈先生","message_id":"m1001","timestamp":"2026-12-14 15:30:00","sender":"sales","content":"我明天下午三点前给您发月供方案。"}
```
- `sender` 取值为 `sales`（销售本人）或 `customer`（客户）；如需关联语音转写，可附带 `"msg_type":"voice","voice_path":"audio/m1001.silk"`（相对于 `inbox/` 目录）。
- 也支持在 JSON/JSONL 中一并导入客户朋友圈动态与点赞评论（`record_type:"moment"` 或 `moments:[...]` 数组，支持 `location`、`likes`、`comments`），用于提炼生活喜好与熟人互动圈。

### 常用命令行操作
```powershell
# 导入单个示例文件并查看数据库状态
python skills/xiaomi-crm-daily/scripts/crm_db.py import-file --file "./examples/sales.jsonl"
python skills/xiaomi-crm-daily/scripts/crm_db.py status

# 扫描并导入默认收件箱 (~/.xiaomi-crm/inbox/) 中的新增文件与语音
python skills/xiaomi-crm-daily/scripts/sync_wechat.py
```

导入完成后，在装好技能的本地智能体中触发 **`/xiaomi-crm-daily`**（或由定时任务自动触发），智能体会依次执行：`run-start`（自动备份近 7 日数据库）→ 待办语音转文字 → 分批唤起无状态归档子代理 → 分页唤起无状态参谋子代理 → `run-finish`（生成 `reports/YYYY-MM-DD_跟进简报.md` 并按配置同步云端）。

---

## ☁️ 飞书多维表格与 Notion 同步说明

点击工作台右上角 **「同步设置（⚙️）」** 即可绑定云端表格：
- **默认最小化同步**：默认仅同步已确认客户（`role=customer`）的业务属性列与跟进任务，并使用随机生成的 `XM-…` 客户编号代替原始账号标识；待分类、同事与演示数据绝不上传。
- **可选扩展内容**：如需在 Notion 客户页内同步「深度用户画像」或「最近 12 条对话与 5 条朋友圈摘录」，可在设置中单独勾选对应开关——开启后系统仅维护页面内的 **「CRM 自动更新」专属段落**，不会覆盖销售在页面其他位置手写的笔记。

---

## 📱 配合 Muse AI 开启云端错峰盯盘与展厅查档

仓库额外提供了一枚轻量云端技能 **[skills/muse-cloud-followup/SKILL.md](skills/muse-cloud-followup/SKILL.md)**，专供已连接 Notion 或飞书多维表格的 **Muse AI**（或云端随身助手）使用：
- **职责清晰不打架**：数据清洗与建档已在本地完成，Muse 侧**对 `客户资料库` 严格只读**（仅在 Notion 下支持口头把已完成任务核销为 `已完成` 并由本地自动回拉）。
- **错峰半小时定时提醒**：本地设在 `08:30` / `13:30` / `21:30` 同步上云；Muse 设在 **`09:00`（推送今日试驾 + 逾期/高优待办与复制话术）** 和 **`19:30`（晚间黄金档补漏催办 + 提醒适合晚间联系的客户）**，具体定时任务 Prompt 模板直接从 [muse-cloud-followup/SKILL.md](skills/muse-cloud-followup/SKILL.md) 复制即可。

---

## 🧪 测试与开发验证

仓库包含 60+ 项离线回归测试（覆盖归档状态机、长期统计与画像迁移、承诺联动、收件箱路径安全、Windows 文件句柄释放与云同步冲突保护，全程使用临时 SQLite 与 Mock HTTP）：

```powershell
python -B -m unittest discover -s tests -v
```

## 📄 开源许可

[MIT License](LICENSE)
