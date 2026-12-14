# 本地销售工作台 · 公开版部署说明

公开版面向已获准使用的业务导出文件。开发和演示不需要真实客户、登录凭据或外部客户端。不要将 CRM 运行目录、用户的导入文件或备份放在仓库内。

1. Python 3.10+。只预览时双击 `start_demo.cmd`，或运行 `python skills/xiaomi-crm-daily/scripts/web_server.py --demo --open`。演示使用独立的临时数据库。
2. 正式运行使用 `start_dashboard.cmd`。配置云同步之前先确认数据范围。密钥由用户在本机面板填写，不要发在聊天或提交到 Git。测试数据、代码审查、预览场景不要配置正式同步。
3. 需要本地助手时，使用 `python install_skill.py --target workbuddy --crm-only` 安装技能和两个子代理。其他宿主可参考 `install_skill.py --help`。更新技能后新开助手会话。模型调用是否离开设备取决于宿主设置。
4. 使用 `python skills/xiaomi-crm-daily/scripts/crm_db.py import-file --file examples/sales.jsonl` 验证导入。示例不是真实客户；建议先用临时目录设置 `XIAOMI_CRM_HOME` 并确认未设置 `XIAOMI_CRM_DB`。同一联系人和消息 ID 应保持稳定。
5. 日常按 `skills/xiaomi-crm-daily/SKILL.md` 运行。先 `run-start`，再按约定读取业务数据，逐批归档、逐页分析，最后 `run-finish`。每批使用独立上下文，不得跨客户复用证据。若未确认本次数据交接完整，报告部分完成。只有经用户确认时间、范围且宿主支持时才开启定时任务。
6. 测试用 `python -B -m unittest discover -s tests -v`。发布前检查所有待提交文件，截图只允许使用独立演示库生成的图片。
