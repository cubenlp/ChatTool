# TP-LINK 路由器管理迁移到 ChatNet

路由器管理由 ChatNet 0.2.7 起提供。可安装 `chattool[network]`、`chattool[arch]` 或单独安装 `ChatNet>=0.2.7,<0.3.0`。

| 原入口 | 当前入口 |
| --- | --- |
| `chattool tplogin info` | `chatnet tplogin info` |
| `chattool tplogin ufw` | `chatnet tplogin ufw` |
| `from chattool.tools import TPLogin` | `from chatnet import TPLogin` |
| `from chattool.config import TPLinkConfig` | `from chatnet.config import TPLinkConfig` |

已有 ChatEnv 的 `TPLink` 目录、`tplink` 和 `tplogin` 别名、`TPLOGIN_URL` 和 `TPLOGIN_AUTH_PASSWORD` 均可沿用。原有映射备份可交给 `chatnet tplogin ufw load` 读取。

## 检查现有规则

```sh
chatnet tplogin wan --json
chatnet tplogin ufw status
chatnet tplogin ufw update 8022:192.168.1.20:22 --name redirect_1 --proto tcp --dry-run
```

用实际规则名和目标地址替换示例。预览不会写入路由器。移除 `--dry-run` 后会修改指定映射并回读确认。更多说明见 [ChatNet 路由器管理](https://github.com/ChatArch/ChatNet)。
