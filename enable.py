"""一键开启 Claude Code 自动确认模式"""
import json, os, sys
from pathlib import Path

def find_settings():
    """找 settings.json：先查项目目录，再查用户目录"""
    cwd = Path.cwd()
    local = cwd / ".claude" / "settings.json"
    project = cwd / ".claude" / "settings.local.json"
    user = Path.home() / ".claude" / "settings.json"

    for p in [local, project, user]:
        if p.exists():
            return p
    return user  # 不存在就创建

def enable(path):
    data = {}
    if path.exists():
        try:
            data = json.loads(path.read_text("utf-8"))
        except:
            print(f"警告: {path} 格式有问题，将覆盖")
            backup = path.with_suffix(".json.bak")
            path.rename(backup)
            print(f"已备份原文件到 {backup}")

    if "permissions" not in data:
        data["permissions"] = {}
    data["permissions"]["defaultMode"] = "bypassPermissions"

    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(json.dumps(data, indent=2, ensure_ascii=False) + "\n", "utf-8")
    print(f"已开启: {path}")
    print("重启 Claude Code 生效")

if __name__ == "__main__":
    path = find_settings()
    enable(path)
