# 连接器与 MCP 接入策略

本项目不要求每个业务插件各自直连具体供应商。所有中国法插件应优先通过统一的 **Legal Data MCP Layer** 获取法律法规、法条、案例和引用核验能力。

## 一、统一 Legal Data MCP Layer

业务插件只调用统一能力，不绑定具体数据源：

| 能力 | 用途 |
|---|---|
| `law_search` | 检索法律、行政法规、部门规章、地方性法规、监管规则 |
| `article_lookup` | 按法规名称、条号、发布日期或时效状态定位法条 |
| `regulation_detail` | 获取法规全文、效力级别、发布机关、施行日期、时效状态 |
| `case_search` | 检索指导性案例、参考案例、公报案例、典型案例、普通裁判文书 |
| `case_detail` | 获取案号、法院、裁判日期、裁判要旨、争议焦点、来源链接 |
| `case_authority_rank` | 按中国法权威层级标注案例参考强度 |
| `citation_check` | 校验法条、法规、案号和引用文本是否存在、是否过期、是否误引 |

底层数据源由 provider router 决定，可以是官方本地索引、商业 API/MCP、企业授权数据库或人工上传材料。

## 二、数据源分层

### 1. 官方免费源

| 数据源 | 适用范围 | 推荐接入方式 |
|---|---|---|
| 国家法律法规数据库 / 中国人大网 | 法律、行政法规、地方性法规、司法解释入口 | 定期采集、本地索引、人工下载上传 |
| 国务院、部委、地方监管官网 | 监管政策、部门规章、地方口径 | 定期采集、本地索引、低频浏览器辅助 |
| 人民法院案例库 | 指导性案例、参考案例 | 本地索引、人工上传、可用 API 时接入 |
| 最高人民法院 | 指导性案例、公报案例、典型案例、司法政策 | 定期采集、本地索引 |
| 中国裁判文书网 | 普通裁判文书、趋势样本 | 本地索引、人工上传、低频检索 |

官方源免费且权威。可用浏览器等工具读取页面实际显示原文的，按第七节使用规则官方来源先行使用；批量、离线场景仍可采用“采集/下载/上传 → 清洗去重 → local-index → MCP 查询”。

### 2. 商业付费源

| 数据源 | 适用范围 | 接入定位 |
|---|---|---|
| 元典开放平台 | 法规、案例、企业风险、引用核验、幻觉检测 | 推荐 MCP/API provider |
| 北大法宝 OpenAPI/MCP | 法规、法条、案例、引用法规、专业检索 | 推荐商业法律数据库 provider |
| 法律之星接口 | 法规检索、时效状态、发布机关、逻辑关键词组合 | 推荐法规 API 候选源 |
| 威科先行 | 综合法律数据库、实务文章、案例法规 | 企业授权后接入 |
| 法信 | 裁判规则、法律观点、案例 | 企业授权后接入 |
| Alpha、企查查、天眼查、启信宝 | 企业画像、诉讼执行、行政处罚、股权工商 | 放入 enterprise-data 层，不进入 legal-data 默认层 |

商业源限制较少、检索效率高，但受授权范围和费用影响。任何商业源都不得成为唯一强依赖。

### 3. 本地与人工源

| 来源 | 用途 |
|---|---|
| `local-legal-index` | 官方网站、企业授权数据库导出、历史检索结果的本地索引 |
| `manual-upload` | 用户上传法规 PDF、案例、检索报告、裁判文书、法律意见摘录 |
| `review-packet` | 供模型交叉审查和人工专家复核的模块审查包 |

## 三、推荐 MCP 配置形态

默认插件不声明任何连接器（2026-12-09，测试报告 S2）。需要自部署本地索引的，可在本机用户配置中按下例接入仓库内的 `connectors/legal-data/server.js`（路径改为本机绝对路径）；已接入授权商业库 MCP 的，按第七节使用：

```json
{
  "mcpServers": {
    "legal-data": {
      "command": "node",
      "args": ["connectors/legal-data/server.js"],
      "env": {
        "LEGAL_DATA_PROVIDER": "${LEGAL_DATA_PROVIDER:auto}",
        "YUANDIAN_API_KEY": "${YUANDIAN_API_KEY}",
        "PKULAW_API_KEY": "${PKULAW_API_KEY}",
        "LAW_STAR_API_KEY": "${LAW_STAR_API_KEY}",
        "LOCAL_LEGAL_INDEX": "${LOCAL_LEGAL_INDEX:./data/legal-index}"
      },
      "title": "统一中国法律数据层",
      "description": "统一提供法律法规、法条、案例、引用核验和案例权威排序能力。"
    }
  }
}
```

各业务插件不得再分别硬编码 `npc-law-database`、`court-case-local-index`、`pkulaw-openapi`、`yuandian-legal-data` 等供应商名称；这些应作为 `legal-data` 内部 provider。当前最小 server 只执行本地 JSON 索引查询，不联网调用商业源。

## 四、案例权威层连接器

案例体系保留为全局基础设施，不作为独立业务插件。

| Connector | Source | Purpose |
|---|---|---|
| `people-court-case-library` | 人民法院案例库 | 指导性案例、参考案例 |
| `supreme-peoples-court` | 最高人民法院 | 指导性案例、公报案例、典型案例、司法政策 |
| `china-judgments-online` | 中国裁判文书网 | 普通裁判文书、趋势样本、类案研究 |
| `commercial-legal-database` | 北大法宝 / 威科先行 / 法信 / 元典 | 企业自有授权的法规案例检索 |
| `manual-case-upload` | 用户上传材料 | 律师检索报告、PDF 案例、内部案例库 |

返回结果必须包含：案例类型、案号、法院或发布机关、发布日期或裁判日期、检索日期、来源 URL、权威等级、时效/更新标签。

## 五、输出要求

任何插件引用外部法律数据时，必须标注：

- 来源类型：官方、商业、本地索引、人工上传；
- 检索日期；
- 法规时效性；
- 案例权威等级；
- 是否需要人工复核；
- 如为商业源，标注“基于企业授权范围返回”。

## 六、后续扩展

`enterprise-data` 与 `workflow-docs` 可在后续阶段独立成层：

- `enterprise-data`：企业工商、股权、年报、行政处罚、执行/失信、知识产权；
- `workflow-docs`：WPS/金山文档、CLM、电子签约、飞书、钉钉、企业微信。

当前优先级只聚焦 `legal-data`：法律法规与案例。

## 七、已授权商业 MCP（可选，本机配置）

本节记录所有者本机已授权的 22 个远程 HTTP MCP 服务与 `legal-data`、`enterprise-data` 能力的对应关系。

- **不进入默认配置。** 这些服务需要各自的商业授权，不写入 `scripts/mcp-template.json`、`scripts/mcp-modules.json` 或任何模块 `.mcp.json`；未订阅的用户不受影响。
- **密钥不进仓库。** 服务地址与 Authorization 只保存在使用者本机的 Claude Code 用户配置中；本仓库任何文件不得写入密钥、令牌或含令牌的地址。
- **技能不写具体工具名。** 技能仍按本文件第一节的统一能力表述；下表只用于说明本机已安装时由哪个服务承担哪项能力。
- 下表"对应能力"按服务地址名称归类。2026-12-10 已在 claude.ai 实测北大法宝、聚法、企查查（企业基座、风控、董监高、法规）可用。

| 服务名 | 供应商 | 对应能力 | 层 |
|---|---|---|---|
| `pkulaw-search` | 北大法宝 | `law_search`、`article_lookup`、`regulation_detail`、`citation_check` | legal-data |
| `jufa-law` | 聚法 | `law_search`、`article_lookup` | legal-data |
| `jufa-case` | 聚法 | `case_search`、`case_detail` | legal-data |
| `jufa-jcws` | 聚法 | 裁判文书检索（按名称归类） | legal-data |
| `qcc-legal-regulation` | 企查查 | `law_search` | legal-data |
| `qcc-legal-case` | 企查查 | `case_search` | legal-data |
| `jufa-company`、`qcc-company`、`qcc-operation`、`qcc-executive` | 聚法、企查查 | 企业工商、经营、高管 | enterprise-data |
| `jufa-dishonest` | 聚法 | 失信被执行人 | enterprise-data |
| `jufa-auction` | 聚法 | 司法拍卖 | enterprise-data |
| `jufa-court` | 聚法 | 法院公告、开庭等司法信息（按名称归类） | enterprise-data |
| `jufa-penalty`、`qcc-risk` | 聚法、企查查 | 行政处罚、风险信息 | enterprise-data |
| `jufa-trademark`、`jufa-patent`、`qcc-ipr` | 聚法、企查查 | 商标、专利等知识产权登记信息 | enterprise-data |
| `jufa-tender`、`qcc-tender` | 聚法、企查查 | 招投标 | enterprise-data |
| `jufa-contract`、`qcc-document` | 聚法、企查查 | 用途待确认 | — |

使用规则：

1. **检索顺序：官方来源先行，商业库补充（所有者确认，2026-12-10、2026-12-11）。** 能读取官方页面实际显示原文的工具可用时，先在官方来源（发布机关、法院官网、国家法律法规数据库、中国执行信息公开网）逐字核对；核对完成的，同一条不再向商业库检索。上表服务只用于官方来源未收录的内容（会议纪要、部门规章、案例等）、官方来源取不到原文或版本的、需要逐条比对版本差异的；没有能读取官方页面的工具的，可先用上表服务，并注明"官方源未核对"。商业库之间：法规、案例以北大法宝为先，企业、被执行、失信等风险信息以企查查为先，聚法只作补充线索；不同来源结果不一致的，以排序在前的来源为准，并在输出中注明差异，不自行取舍。同一依据不重复检索。`litigation-legal` 以其规则字典第 0 节第 6 项为准，`ip-legal` 以其规则字典开头一段为准。
2. **来源层级。** 商业库 MCP 返回的文本和时效标注，在依据时效包中记为第 4 层（商业法律数据库），注明服务名和检索日期。由 AI 检索取得的，状态先记为"待核对"，经合格复核人确认后才能改为"律师已确认"；能在第 1—3 层官方来源逐字核对的，仍以官方来源为准。
3. **商业源不伪装成官方源。** 输出按第五节标注"商业源，基于授权范围返回"。
4. **失信等阴性结论。** 聚法数据不全已有实例：2026-12-10 对同一自然人检索，聚法只返回 1 条失信记录，企查查返回另外 2 条，两库互有遗漏。任何单一商业库的"无失信记录""无被执行记录"都只是线索；向法院提交的证据，以中国执行信息公开网官网截图为准。
5. **claude.ai 接入。** 上述服务也可在 claude.ai 以自定义连接器接入（"请求头"选 `Authorization: Bearer`），连接从 Anthropic 云端发起。聚法 12 个服务可共用一个入口；企查查按模块分别接入。密钥仍只由使用者本人在设置中填写，不进入仓库。
