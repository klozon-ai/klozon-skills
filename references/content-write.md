# 内容清洗与写入命令集

## 契约与校验

```bash
klz schema show --type <type> --format json
klz content validate --type <type> --file ./draft.json --format json
```

`validate`、`create` 接收单个 JSON 对象；`batch` 接收 JSON 数组。Schema 扩展字段位于输入对象顶层，由存储层拆入 `payload`，无需手工嵌套 `payload`。

## 单条与批量建稿

```bash
klz content create --site <site> --type <type> --file ./draft.json --dry-run --format json
klz content create --site <site> --type <type> --file ./draft.json --format json
klz content batch --site <site> --type <type> --file ./drafts.json --dry-run --format json
klz content batch --site <site> --type <type> --file ./drafts.json --format json
```

批量写入是原子操作；先确保数组每项 slug 在站点及类型内唯一、状态均为 `draft`。重复执行前应查询现有 slug，避免把导入命令当作自动 upsert。

局部修正使用 patch JSON：

```bash
klz content update --site <site> --type <type> --slug <slug> --file ./patch.json --dry-run --format json
klz content update --site <site> --type <type> --slug <slug> --file ./patch.json --format json
klz content get --site <site> --type <type> --slug <slug> --format json
```

## 媒体资产上传（需 `media:upload` 权限）

内容中的媒体字段仅保存相对路径 `key`。通过 Agent Bearer Token 调用 `klz serve` 媒体接口上传后，将返回的 `key` 写入内容字段：

- **通用直传（`local` / `s3` 均适用，默认上限 10MB）**：`POST /api/v1/media/upload`（`multipart/form-data`，字段 `file`、`site`，可选 `?webp=true|false` 覆盖服务 `--media-webp` 开关）。
- **大文件对象存储直传（仅 `s3` 模式）**：先调用 `POST /api/v1/media/presign`（`{"site","filename","contentType"}`）获取 SigV4 预签名 `PUT` URL 直传对象存储，再调用 `POST /api/v1/media/confirm`（`{"assetId","sizeBytes","width","height"}`）将资产状态置为 `ready`。
