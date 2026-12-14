#!/usr/bin/env python3
"""
跨智能体通用一键安装脚本 (支持 WorkBuddy / CodeBuddy / Claude Code / Antigravity / 通用 .agents)

用法：
  python install_skill.py                  # 自动检测本机已安装的智能体目录并部署（默认至少安装到 ~/.agents 与 ~/.workbuddy）
  python install_skill.py --target claude  # 指定安装到 ~/.claude
  python install_skill.py --target all     # 安装到全部主流智能体用户级目录
"""
from __future__ import annotations

import argparse
import pathlib
import shutil
import subprocess
import sys

if hasattr(sys.stdout, "reconfigure"):
    try:
        sys.stdout.reconfigure(encoding="utf-8")
    except Exception:
        pass

REPO_ROOT = pathlib.Path(__file__).resolve().parent
SKILL_SRC = REPO_ROOT / "skills" / "xiaomi-crm-daily"
AGENTS_SRC = REPO_ROOT / "agents"

HOME = pathlib.Path.home()
TARGETS = {
    "workbuddy": {"skills": HOME / ".workbuddy" / "skills", "agents": HOME / ".workbuddy" / "agents"},
    "codebuddy": {"skills": HOME / ".codebuddy" / "skills", "agents": HOME / ".codebuddy" / "agents"},
    "claude": {"skills": HOME / ".claude" / "skills", "agents": HOME / ".claude" / "agents"},
    "agents": {"skills": HOME / ".agents" / "skills", "agents": HOME / ".agents" / "agents"},
    "antigravity": {"skills": HOME / ".gemini" / "config" / "skills", "agents": None},
}


def install_to(name: str) -> None:
    spec = TARGETS[name]
    dst_skill = spec["skills"] / "xiaomi-crm-daily"
    dst_skill.parent.mkdir(parents=True, exist_ok=True)
    shutil.copytree(SKILL_SRC, dst_skill, dirs_exist_ok=True, ignore=shutil.ignore_patterns('__pycache__', '*.pyc'))
    # 同步把子代理提示词也放进 skill/references/ 下，确保不原生支持 agents/ 目录的平台也能直接读取
    for md in AGENTS_SRC.glob("*.md"):
        shutil.copy2(md, dst_skill / "references" / md.name)
    print(f"  ✓ [{name}] Skill 已安装 -> {dst_skill}")

    if spec["agents"] is not None:
        spec["agents"].mkdir(parents=True, exist_ok=True)
        for md in AGENTS_SRC.glob("*.md"):
            shutil.copy2(md, spec["agents"] / md.name)
        print(f"  ✓ [{name}] Subagents 已安装 -> {spec['agents']}")


def main() -> None:
    p = argparse.ArgumentParser(description="安装小米汽车微信销售 CRM 通用 Skill")
    p.add_argument("--target", default="auto", choices=["auto", "all", *TARGETS.keys()])
    p.add_argument('--crm-only', action='store_true', help='只部署 CRM 和子代理，不改动外部数据源环境')
    args = p.parse_args()

    if args.target == "all":
        chosen = list(TARGETS.keys())
    elif args.target == "auto":
        chosen = [k for k, v in TARGETS.items() if v["skills"].parent.exists()]
        if "workbuddy" not in chosen:
            chosen.append("workbuddy")
        if "agents" not in chosen:
            chosen.append("agents")
    else:
        chosen = [args.target]

    for t in chosen:
        install_to(t)

    # 初始化本地 SQLite 数据库
    crm_script = SKILL_SRC / "scripts" / "crm_db.py"
    subprocess.run([sys.executable, str(crm_script), "init"], check=True)
    print("\n🎉 部署完成！可运行 start_dashboard.cmd（或 python skills/xiaomi-crm-daily/scripts/web_server.py --open）打开可视化面板。")


if __name__ == "__main__":
    main()
