# 新手从零安装与独立建站引导

本指南面向**独立站点工作区**（不依赖 Klozon 源码仓库），全部操作直接调用 `PATH` 中的独立 `klz` 命令。

## 1. 检查 `klz` CLI

```bash
klz version
```

若提示 `command not found`，先引导用户安装独立的 `klz` 二进制到 `PATH`（如 `/usr/local/bin/klz`），或使用 `klz upgrade` 更新至最新版本。

## 2. 初始化独立站点工作区

在用户的目标站点目录（如 `./my-site`）执行：

```bash
# 1) 释放默认脚手架（schemas/、views/、presets/、template 等）
klz init --format json

# 2) 登记一次性引导密钥并签发首个管理员 Token
#    提示：引导密钥文件权限必须收紧为 0600，避免同组/其他用户可读
klz token bootstrap-secret --secret-file ./bootstrap.secret --format json
klz token init --secret-file ./bootstrap.secret --format json

# 3) 执行数据库迁移并导出结构快照（db/schema.snapshot.sql）
export KLZ_TOKEN="<上一步返回的管理员Token>"
klz db migrate --format json

# 4) 按站点类型初始化（corporate-showcase | commerce-store | member-portal）
klz site init --site my-site --preset corporate-showcase --brand "My Brand" --title "My Official Site" --with-default-agents --format json
```

## 3. 验证本地服务与 MCP

```bash
# 启动后端 API 服务
klz serve --host 127.0.0.1 --port 8080

# 或为外部 AI 客户端注册 MCP 专用 Agent（推荐 publisher 或 drafter）
klz agent register --name mcp-editor --role publisher --sites my-site --emit-token --format json
```

拿到 `mcp-editor` Token 后，按 [mcp.md](mcp.md) 生成客户端配置并验证连通。
