# Claude Code 权限控制工具箱

一键开启自动确认，一键还原。附带傻瓜式手动教程。

---

## 快速开始

**开启自动确认（跳过所有 y/n 弹窗）：**

```bash
python enable.py
```

**还原为默认模式（恢复弹窗确认）：**

```bash
python revert.py
```

重启 Claude Code 即可生效。

---

## 手动操作教程

如果你想手动改，或者想理解原理，继续往下看。

### 第一步：找到配置文件

Claude Code 的配置存在 `settings.json` 里。

| 你的系统 | 路径 |
|---|---|
| Windows | `C:\Users\你的用户名\.claude\settings.json` |
| Mac | `/Users/你的用户名/.claude/settings.json` |
| Linux | `~/.claude/settings.json` |

> 如果某个项目想单独配置，在项目根目录下创建 `.claude\settings.json` 即可。

### 第二步：修改配置

#### 开启自动确认

在 `settings.json` 中添加 `permissions` 段：

```json
{
  "模型配置": "...",

  "permissions": {
    "defaultMode": "bypassPermissions"
  }
}
```

#### 还原为默认

删掉 `permissions` 段，或者把 `defaultMode` 改为 `"default"`：

```json
{
  "permissions": {
    "defaultMode": "default"
  }
}
```

### 第三步：重启

关掉 Claude Code 重开，或者在运行中的 Claude Code 里输入 `/clear`。

---

## 完整配置参考

开启自动确认后的完整 `settings.json` 示例：

```json
{
  "env": {
    "ANTHROPIC_AUTH_TOKEN": "sk-你的API-Key",
    "ANTHROPIC_BASE_URL": "https://api.deepseek.com/anthropic",
    "ANTHROPIC_MODEL": "deepseek-v4-pro",
    "CLAUDE_CODE_DISABLE_AUTOUPDATER": "1"
  },
  "model": "deepseek-v4-pro",
  "effortLevel": "xhigh",
  "permissions": {
    "defaultMode": "bypassPermissions"
  }
}
```

---

## 三种模式说明

| 模式 | 效果 | 推荐场景 |
|---|---|---|
| `bypassPermissions` | 不弹窗，全部自动执行 | 个人项目、隔离环境 |
| `acceptEdits` | 改文件自动通过，运行命令仍需确认 | 团队协作 |
| `default` | 每个操作首次使用时弹窗确认 | 默认行为 |

---

## 高级：只跳过特定命令

不想全跳，只让 `npm`、`git` 自动通过？

```json
{
  "permissions": {
    "allow": [
      "Bash(npm *)",
      "Bash(git *)",
      "Bash(pip *)",
      "Edit",
      "Read"
    ],
    "deny": [
      "Bash(rm *)",
      "Bash(curl *)"
    ]
  }
}
```

`npm install` 自动过，`rm -rf node_modules` 还是会问你。

---

## 安全提示

- `rm -rf /` 和 `rm -rf ~` 无论什么模式都会拦截
- 用了 Git 的项目放心开，改坏了能 `git checkout` 回来
- 生产服务器别用 `bypassPermissions`

---

## 常见问题

**Q: enable.py 改了哪个文件？**
A: 优先项目根目录的 `.claude/settings.json`，没有就改全局的 `~/.claude/settings.json`。

**Q: 我想改全局的，但脚本改了项目的？**
A: 把项目目录下的 `.claude/settings.json` 删掉，再跑 `enable.py`。

**Q: JSON 格式报错？**
A: 原文件会被自动备份为 `.json.bak`，然后重建。不放心的话先手动备份。

**Q: 怎么确认改好了？**
A: 在 Claude Code 里输入 `/permissions`，看到 `defaultMode: bypassPermissions` 就对了。
