# Agent 与 Token 命令集

## 注册与授权

```bash
klz agent list --format json
klz agent register --name <agent_name> --role <role> --sites <site> --types <type1,type2> --emit-token --ttl 24h --format json
klz agent grant --name <agent_name> --perm <permission> --format json
klz agent revoke-perm --name <agent_name> --perm <permission> --format json
klz token create --agent <agent_name> --ttl 24h --format json
klz token revoke --id <token_id_or_prefix> --format json
```

`--sites`、`--types` 省略时默认为 `*`，因此生产 Agent 应显式限定。原始 Token 仅在创建响应中出现；写入 `.env` 或密钥管理器时避免 shell 回显、补丁和公共日志泄露。

## 声明式同步

维护 `agents.yaml` 中每项的 `name`、`role`、`allowedSites`、`allowedTypes`、`extraPermissions`、`deniedPermissions`。

```bash
klz agents sync --file agents.yaml --dry-run --format json
klz agents sync --file agents.yaml --format json
```

同步会挂起配置外实例；审阅 Diff 时必须检查这一项，确认后再执行。

## 应急与退出

```bash
klz agent suspend --name <agent_name> --reason "<reason>" --format json
klz agent activate --name <agent_name> --format json
klz agent uninstall --name <agent_name> --purge-tokens --format json
```

挂起冻结其所有 Token；卸载保留审计历史并吊销未过期 Token。恢复前确认异常来源已经消除。

首次部署时先在空数据库中登记一次性引导密钥，再消费该密钥创建唯一首个管理员 Token：

```bash
umask 077
openssl rand -hex 32 > ./bootstrap.secret
chmod 600 ./bootstrap.secret
klz token bootstrap-secret --secret-file ./bootstrap.secret --format json
klz token init --secret-file ./bootstrap.secret --format json
```

`bootstrap-secret` 仅能在尚无 Agent、Token 或引导状态的数据库登记一次；`token init` 成功后该密钥永久作废，不依赖 TTY。妥善保管并在安全策略允许时删除引导密钥文件；登记和消费的成功、失败均写入 `audit_logs`。
