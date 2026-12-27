# 字段与采集方法

## 一条记录代表什么

以建成或投入使用的综合医院、大学附属综合医院、承担多科住院职能的地区医院，或其可明确识别的建设工程为单位。亦收录已有综合医院的主要病房楼、门急诊医技楼和分期工程。独立专科、独立门诊、只有竞赛方案且尚未建成的项目不在本版范围。部分混合院区同时包含妇幼、康复或其他专科，汇总口径见项目备注。

知名度采用可查证的替代线索，如获奖、设计机构或专业媒体报道、国家级转诊与教学职能、区域公共建设项目的代表性。此为按公开资料选取的案例集。各地披露差异明显，适合查找设计先例，并不支持医院质量排名或地理代表性推断。

1. 按国家、城市、医院和设计单位，在多个语种下检索公开项目资料、公共工程文件、医院年报及专业媒体。
2. 以医院、地点、建设阶段和事件年份区分同名院区或不同工程。保留来源的数值和口径，另行撰写设计摘要。对已知差异使用备注或扩展记录。
3. 从项目资料提取建筑师、实施机构、设计容量、服务数据等可定位字段。每条扩展记录指向原始网页或含页码的 PDF。
4. 对有明确公开图库的部分建筑报道提取图集页地址，按链接或文件名识别图纸类别。未标明类型的入口使用 gallery。未对自动初分的单图逐张审核。
5. 离线构建时检查主键、表间关系、枚举、数字范围、来源关联、完全重复行和数据库完整性。网络连通性检查与事实核验分开处理。搜索结果摘要、来源页和第三方汇编的证据强度各异。

## 主表 projects.csv

| 字段 | 含义 |
|---|---|
| project_id | 不透明的稳定项目编号。前缀表示地理代码，后段用于区分记录。改名时保留编号。 |
| continent | 六洲归类。中美洲和加勒比计入北美洲。俄罗斯计欧洲，土耳其、塞浦路斯及南高加索计亚洲。 |
| iso2, country_en, country_zh | ISO 3166-1 两字母地域码及中英文检索名称。只用于地理检索与去重计数。 |
| city | 当地城市、区县或项目所在地。部分农村项目使用地区名。 |
| hospital_name_zh | 中文医院或主体名称，部分为检索用译名。联合项目取主医院。 |
| component_zh | 能从项目识别的具体建筑、扩建范围或分期，部分为描述性简称。 |
| project_name, project_name_zh | 原文或英语工程名及中文检索名，包含必要的分期限定。译名未必为院方注册名称。 |
| scope | hospital 表示整院或院区，phase 表示单体、工程包或分期。 |
| architect_firm | 来源列明的方案、建筑设计或顾问团队。角色有差异，见设计表和原文。未将所有施工方当作建筑师。 |
| year, year_type | 四位年和对应事件。completed 竣工或移交，opened 启用，project_year 项目页标年，established 机构成立。设计年单列在 design。 |
| beds | 首选项目对应容量，部分为规划、开院时或院方现况、约数。不能统一解读为当年可用病床。 |
| floor_area_m2 | 工程公开的建筑或楼面面积，平方米。可能含车库、后勤、研究等。资料未明确统一面积标准。用地与基底面积单列。 |
| design_tags | 编辑标注的英文检索词，逗号分隔。不同地区可能出现近义词。 |
| design_summary_zh | 根据文献提炼的空间、交通、功能、构造或工程特征。未实测设计绩效。 |
| notes_zh | 范围、近似性、统计差异、换算或其他限制。 |
| source_url, secondary_url | 主来源与可选补充来源。主表采用项目级出处，扩展表使用逐条出处。 |

## 四张扩展表

[design](data/design.csv)、[governance](data/governance.csv)、[facilities](data/facilities.csv)、[operations](data/operations.csv) 使用相同的长表结构。

| 字段 | 含义 |
|---|---|
| project_id | 对应主表项目。 |
| field | 指标或属性代码。[完整中译表](data/labels.json) 也在 SQLite 的 labels 表中提供。 |
| value | 数字或文本。容量范围、原币种、机构名称等保留文本。SQLite 该列使用无类型亲和性的 BLOB 声明，实际值以整数、实数或文本存储。 |
| unit | 规范化单位。为空时参照字段和原始资料，例如 operating_rooms 以间计，ct_scanners 以台计。百分比 89.1 表示 89.1%。 |
| period | 统计期、数据对应年份或阶段，FY 为来源采用的财年。未标年份的记录不能假设为采集当年。 |
| notes_zh | 指标范围、单科室、院区、集团、规划值、近似值、上下限或原文表格位置等。 |
| source_url | 该项直接出处。在可能时保留 PDF 页码锚点，浏览器页码和文档印刷页码可能不同。 |

同一项目同年同名字段可能分属不同科室、设备、病区或合同。用 project_id、field、period、notes_zh 和 source_url 一起判断，不能直接相加。annual_inpatients 依原资料住院量，annual_admissions 为入院量，inpatient_days 为累计床日。年度手术与手术加操作、实际业务与计划容量分列。一个运营机构的设备清单可能覆盖整个医院，单体项目下的院级记录见备注。staff 与年度指标不得视为逐时排班。

平方米换算按每平方英尺 0.09290304 平方米、每英亩约 4046.8564 平方米、每公顷 10000 平方米、每亩约 666.67 平方米。换算通常取整，原始精度以来源为准。不公开推算单位床均建筑面积或疗效。

## equipment_schedule.csv

原设计设备明细。适用于[汤加维奥拉医院的报告](https://openjicareport.jica.go.jp/pdf/11766912_02.pdf#page=8)第 8–11 页与[图瓦卢玛格丽特公主医院的报告](https://openjicareport.jica.go.jp/pdf/11657764_05.pdf#page=16)第 16–17 页。按 `project_id`、`period`、`item_code` 定位项目、设计年份和条目。`equipment` 为器材名称，保留报告中的原文缩写及部分拼写。`new_qty` 是拟新增数量，`transfer_qty` 是拟迁入数量，`planned_total` 是计划配置总量。未拆分的数量留空，原表明确为零时保留 0。数量沿用条目单位，可包括件、套、设备或家具。资料不反映当前在用库存，部分指标另在 facilities 表归纳。

## media.csv

- media_type 包括 plan、site_plan、section、elevation、render、photo、diagram、detail、drawing、equipment_layout、model、gallery、wayfinding（导览）及 directory（科室索引）。
- label 是图题、材料说明或原站图集序号。locator 区分项目页 project_page、文档 document、单图页 gallery_item 及直达文件 asset。
- basis 为 editorial 时采用编辑标引，为 url_metadata 时按 URL 或文件名初分。普通图集项可能为其他图种，概念图也可能使用照片路径。
- media_url 定位资料入口，source_url 指向父项目页或证据文档。period、notes_zh 保留时期与定位说明。
- `floor` 保留资料中的层号或类型，多个楼层可用逗号分开。G 为地面层，B 为地下层，First、Second、L00 等按原地区标记保留，不跨地区平移。`page` 是从 1 起算的 PDF 文件页码，可能不同于页脚页码。`plan` 包含局部平面或屋面平面，`site_plan` 单列总图。配套设施与概念阶段均需查看标题和备注。
- `download_status` 取 open（发布包含开放原件）、local_only（仅维护者本地查阅，公开链接与元数据）或 link_only（仅外链）。`archive_path` 为研究档案内相对路径，`public_path` 为开放照片压缩包内路径。第三方原作逐件适用 `credit`、`license` 和 `license_url`，留空不授予再发布权。
- `sha256`、`file_size`（字节）、`width` 和 `height`（像素）描述 archive_path 对应的文件。对于 PDF 单页，它们描述渲染后的 PNG。PDF 原件、CAD 及 BIM 模型不在公开发行包中。散列只消除字节完全一致的重复，不能识别所有缩放版本。
- `dist/project_coverage.csv` 按项目统计索引条数（`*_refs`）和去重的本地图像或图页数（`*_files`）。`file_count` 是跨图种去重数。`*_levels` 仅来自本地记录，留空也可能表示暂未识别层号。`*_rows` 指各表行数。`open_photos` 给出单独影像包中的照片数。

## sources.csv

项目与文献为多对多关系。source_role 表示 primary、secondary、additional 或 supplement（后续补充）。domain 仅显示站点。checked_on 为本次连通性检查日期，非资料发布日期。link_check 为 ok 时收到成功响应且未触发复查规则。review 表示疑似跳转首页或需要人工确认。http_XXX 为服务器响应码，unconfirmed 表示未能取得可识别的响应。成功响应不保证内容正确，访问失败也可能因限流、超时或站点策略引起。单图链接采用父页出处，不对每个单图重复发起检查。

## 维护与许可

UTF-8，CSV 使用标准双引号转义，空单元格对应 JSON null。全部计数可从 CSV 和 dist/coverage.json 复核。只包含公开建筑和机构级汇总信息。未采集患者级数据。数据说明与原创标注适用 [CC BY 4.0](LICENSE)，任何第三方材料均沿用原许可。
