"""一键还原 Claude Code 为默认确认模式"""
import json
from pathlib import Path

def find_settings():
    cwd = Path.cwd()
    paths = [
        cwd / ".claude" / "settings.json",
        cwd / ".claude" / "settings.local.json",
        Path.home() / ".claude" / "settings.json",
    ]
    for p in paths:
        if p.exists():
            return p
    print("找不到 settings.json，无需还原")
    return None

def revert(path):
    if not path:
        return
    data = json.loads(path.read_text("utf-8"))
    if "permissions" in data:
        del data["permissions"]
    path.write_text(json.dumps(data, indent=2, ensure_ascii=False) + "\n", "utf-8")
    print(f"已还原: {path}")
    print("重启 Claude Code 生效")

if __name__ == "__main__":
    revert(find_settings())
