# test_chattool_remaining_top_level_help_basic

校对其余一级入口的 `--help`，确保顶层描述和一级 short help 风格一致，不再出现明显的中英混搭。

## 元信息

- 命令：`chattool <command> --help`
- 目的：覆盖 `cc` 等剩余一级入口的 help 一致性，并确认已迁移能力不再出现在顶层入口。
- 标签：`cli`、`mock`
- 前置条件：无外部服务依赖。
- 环境准备：使用 `CliRunner` 调用统一入口 `chattool`。
- 回滚：无。

## 用例 1：`dns` 已迁移

预期过程和结果：
1. 执行 `chattool dns --help`。
2. 应返回 `No such command 'dns'`，DNS 记录管理与 DDNS 已迁移到独立 `chatdns` CLI。

## 用例 2：`pypi` 已迁移

预期过程和结果：
1. 执行 `chattool pypi --help`。
2. 应返回 `No such command 'pypi'`，Python package lifecycle 能力由独立 `chatpypi` CLI 提供。

## 用例 3：`lark` 已迁移

预期过程和结果：
1. 执行 `chattool lark --help`。
2. 应返回 `No such command 'lark'`，Lark bot helper 能力由独立 `chatlark` CLI 提供。

## 用例 4：TP-LINK 管理已迁移到 ChatNet

预期过程和结果：
1. 执行 `chattool tplogin --help`。
2. 返回非零退出码并提示 `No such command`。顶层帮助和命令树不再展示 `tplogin`，导入 ChatTool 不注册 TPLink 配置或导出 TPLogin。
3. 对照 `pyproject.toml`，确认可选的 `network` 和 `arch` 会安装包含该能力的 ChatNet，基础安装无需网络工具依赖。实际设备和离线映射测试在 ChatNet 中维护。

```sh
chattool --tree
chattool tplogin --help  # 预期退出码非零
```

## 用例 5：`cc --help`

预期过程和结果：
1. 执行 `chattool cc --help`。
2. 顶层描述和子命令 short help 当前可保留中文，但必须结构完整、信息充足。

## 清理 / 回滚

- 无需额外操作。
