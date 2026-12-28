# 全球综合医院建筑案例库
**Global Hospital Architecture** · v1.5.0 · 2026-12-28

把综合医院的建筑方案、建设模式和真实运营指标关联到具体项目，方便建筑师、医疗工艺设计师和研究人员对照查阅。本版包含 **293 个建筑项目**，覆盖 **6 大洲、197 个国家和地区代码**，其中 208 个为整院或院区，85 个为单体或分期。

[下载离线浏览器](https://github.com/hszzhua2/global-hospital-architecture/releases/latest/download/atlas.html) · [中文 Excel 工作簿](https://github.com/hszzhua2/global-hospital-architecture/releases/latest/download/hospitals.xlsx) · [下载代码及数据包](https://github.com/hszzhua2/global-hospital-architecture/releases/latest/download/global-hospital-architecture-v1.5.0.zip) · [分批下载开放影像](open_media/README.md) · [项目覆盖表](dist/project_coverage.csv) · [浏览项目主表](data/projects.csv) · [字段与方法](DATA_DICTIONARY.md)

**English** · This open collection connects hospital architecture with project delivery, institutional roles, clinical facilities, operations and visual references. The main table includes English or local project names and Chinese labels. Summaries, notes and the offline interface are in Chinese. Download the HTML file and open it locally. The [open photographs](open_media/README.md) include 108 original files with individual credits. Other visuals are referenced by URL and excluded from the public files. [English guide](#english-guide)

![通过图纸类型与楼层筛选芬兰中部诺瓦医院](docs/preview.png)

## 本次新增

[65 个项目逐院核查](docs/v1.5-65.csv) · [新增图纸和影像](docs/v1.5-media.csv) · [新增设施、运营与设计指标](docs/v1.5-fields.csv) · [按楼层查图](dist/floor_index.csv) · [上一版核查表](docs/v1.4-74.csv)

**原缺平面的 65 个项目均未取得新的整层图。** 吉布提佩尔捷综合医院此前收录的两页设备图，经复核可辨房间、门洞和尺寸，增列局部平面索引，沿用已有文件。其余 64 个项目仍缺对应建筑的可核实平面。重点名单内有 21 个项目新增设施设备记录、19 个项目新增运营数据。

**其他既有项目中有 18 个首次归档建筑平面。** 另为圣乔治综合医院旧 CID 楼、姆巴巴内政府医院一站式服务中心和安托法加斯塔地区医院老院区分别建立项目。这些资料不计入原分期的平面覆盖。

| 项目 | 新增资料及使用范围 |
|---|---|
| 上海东方医院西侧扩建楼 | 地上 1 至 24 层共 9 张平面，其中 2、3 层及 9 至 23 层分别共用一张图。另有两向立面与两张剖面 |
| 肯雅塔大学教学转诊与研究医院 | 分子影像中心 3 张、肿瘤中心拟扩建 5 张平面，另有 2 张立面和 1 张剖面。按招标与方案阶段使用 |
| 尼日尔综合医院 | 急诊、门诊、医技楼、病房楼四个单体的一层平面。其余图纸未标明层号的保留空值 |
| 挪威阿克什胡斯大学医院 | 一、二、五层，楼层按图签核实 |
| 澳大利亚北部海滩医院 | 主楼 Level 00、01、05，区别于此前的配套停车楼 |
| 智利安托法加斯塔地区医院老院区 | 地下层、地上一至七层，三四层合图。2011 年资料含疏散路线叠线 |

输入“东方医院 18F”“北部海滩 5F”或“阿克什胡斯 2F”试查。全库新增 354 条视觉索引，按文件内容去重后新归档 349 份图片或图页，其中 115 份含建筑平面。立面和剖面分别新增 27、24 条本地索引。共用图纸可能对应多条记录。**本地归档统计与 GitHub 公开文件范围不同**，未经授权的原作仅提供来源、页码、楼层和校验信息。

## 从一个设计问题开始

- **急救功能怎么组织？** 在离线页面检索“急诊”或“adjacency”，对比播磨姬路综合医疗中心的急救、影像与直升机转运，以及沃克拉医院同层集中诊疗的方式。
- **怎么找平面图？** 勾选“有图纸”，打开“图纸影像”，选择平面或剖面，再点击资料链接。例见[萨德基拉友谊医院](https://www.archdaily.com/926305/friendship-hospital-satkhira-kashef-chowdhury-urbana)与[杭州市第一人民医院桐庐医院](https://www.archdaily.com/zh/1033504/hang-zhou-shi-di-ren-min-yi-yuan-tong-lu-yi-yuan-uadzhe-da-she-ji)。
- **怎么把空间和运营联系起来？** 搜索神户。先看[日建设计项目页](https://www.nikken.co.jp/en/projects/healthcare/kobe_city_medical_center_general_hospital.html)，再查[院方临床指标](https://chuo.kcho.jp/about/clinical.html)和[放射诊断科设备清单](https://chuo.kcho.jp/department/radiology.html)。建筑完工、设备清单和财年统计的时间口径各自保留。
- **怎么研究委托管理？** 搜索“交钥匙”“NHS”“PFI”或“同质化管理”。在“归属与交付”区分业主、出资人、运营方和教学关系。

## 本版覆盖

| 大洲 | 国家和地区代码 | 建筑项目 |
|---|---:|---:|
| 亚洲 | 51 | 89 |
| 欧洲 | 43 | 61 |
| 非洲 | 54 | 62 |
| 北美洲，含中美洲及加勒比 | 23 | 39 |
| 南美洲 | 12 | 19 |
| 大洋洲 | 14 | 23 |
| 合计 | 197 | 293 |

采用地域代码计数，香港、澳门、台湾分别保留检索码。项目数不等于独立医疗机构数。收录依据包含建筑专业报道、设计奖项、教学与转诊职能、国家或地区代表性工程。未设置全球知名度排名，也未尝试估算全球医院总量。

| 数据 | 行数 | 涉及项目 | 主要内容 |
|---|---:|---:|---|
| [项目](data/projects.csv) | 293 | 293 | 医院、建筑或工程名称，城市、项目范围、团队、规模和设计要点 |
| [设计与规模](data/design.csv) | 401 | 189 | 设计师、设计年、用地、楼层、面积分项、获奖情况 |
| [归属与交付](data/governance.csv) | 473 | 248 | 机构关系、建设与管理、交付、资金、实施团队 |
| [设施与设备](data/facilities.csv) | 1,285 | 233 | 手术室、床位构成、CT、磁共振、透析、停车和配套 |
| [设备规划清单](data/equipment_schedule.csv) | 262 | 2 | 按原报告编号保留计划总数与已知新增、移设数量 |
| [运营](data/operations.csv) | 1,717 | 206 | 门急诊、住院、床位使用率、手术、人员及其他统计 |
| [视觉资料索引](data/media.csv) | 3,539 | 293 | 网页、图册、PDF 页或单图入口 |
| [来源核查](data/sources.csv) | 2,333 | 293 | 项目与来源之间的关系，去重后为 2,317 个 URL |

主表有 263 个项目记录年份，194 个有床位数，160 个有楼面面积，167 个有设计团队。**88 个项目**同时具备团队、年份、床位和楼面面积。可先用这组资料做规模筛选，再逐项检查统计范围。[完整统计](dist/coverage.json)

## 图纸与影像

检索“芬兰中部诺瓦医院”，选择“图纸影像”和 2F，可以分别查看[设计方的平面图](https://jkmm.fi/work/hospital-nova/)和医院导览图。也可以查阅[达累斯萨拉姆阿迦汗医院二期](https://marcararc.co/portfolio/akh-dar-phase2/)，对照地面层至五层的医疗功能布置。输入“本迪戈”可查看室内街平面、剖面、立面与吊顶详图。

| 资料类别 | 索引记录 | 关联项目 | 已取得文件的索引 | 本地覆盖项目 |
|---|---:|---:|---:|---:|
| 建筑平面图 | 480 | 87 | 353 | 85 |
| 立面图 | 118 | 39 | 92 | 39 |
| 剖面图 | 159 | 58 | 114 | 58 |
| 效果图 | 110 | 52 | 100 | 47 |
| 实景照片 | 1,891 | 268 | 1156 | 261 |
| 总平面图 | 110 | 75 | 78 | 59 |
| 院方导览图 | 200 | 71 | 155 | 52 |

**公开下载**　[开放影像](open_media/README.md) 按项目编号分目录，含 90 个项目的 108 张原图（其中含 2 张实体模型照片）。请配合[逐件许可与作者表](open_media/ATTRIBUTION.csv)使用。其余媒体在公共版本中以链接、图题和定位信息提供。公开数据与代码 ZIP 不含影像包。也可用 [下载工具](tools/fetch_open_media.py) 按项目编号获取开放原图并校验文件。

**采集口径**　293 个项目取得本地文件。2,236 条本地标引对应 2,176 份按 SHA-256 去重的图片或图页，另有 1,303 条仅保留外链。本地研究副本未随仓库公开。文件数包含从公开 PDF 按页导出的图像。同一页可以同时标注平面与剖面，多个来源也可能发表同一底图。单个图集链接可以容纳多张图纸。原站链接或文件名初分的资料标有 `url_metadata`。

**覆盖缺口**　[按项目列出的覆盖表](dist/project_coverage.csv) 同时列出线索、取得文件数、已识别楼层以及设备和运营行数。有 66 个项目的已存建筑平面记录带楼层或标准层等标识。仅有局部或分期图纸的项目也纳入统计，尚未核实各院全楼层完整性。院区地图、楼层导览、科室目录各有独立分类。导览图不能用于测量。

## 设备与运营

与 v1.4.0 相比，新增 61 条设施与设备记录、171 条运营记录。设备区分招标、捐赠、在用及现场调查可用数。黑山巴尔综合医院 2026 年 1 月 1 日至 6 月 17 日的五类影像检查合计 17,115 次，保留总量和分项。另有汤加维奥拉医院与图瓦卢玛格丽特公主医院的 262 行历史设计清单。规划总数包含已明确的既有设备迁入。设备规划表和设施表可能描述同一台设备，不能直接相加。运营量应按年份、院区或集团范围及科室口径比较，具体限制见每项备注。

## 如何使用

1. 日常查阅可下载 [HTML](dist/atlas.html) 后双击打开。本地搜索和筛选无需联网，打开第三方图纸、原文时需要联网。手机上可切换列表与详情。
2. 在 [工作簿](dist/hospitals.xlsx) 第一张表找到项目编号，第二张“图纸覆盖”汇总每个项目已取得的文件和层号。再按相同编号筛选其他表。源站链接放在记录旁。
3. 程序可直接使用 [JSONL](dist/hospitals.jsonl) 或 [SQLite](dist/hospitals.sqlite)。CSV 是维护源。字段标签见 [labels.json](data/labels.json)。

### 示例查询

选取有平面图和运营记录的项目。使用 EXISTS 可避免多张图纸与多个财年相乘产生重复行。

```sql
SELECT p.project_id, p.project_name_zh, p.country_zh, p.scope
FROM projects AS p
WHERE EXISTS (
  SELECT 1 FROM media AS m
  WHERE m.project_id = p.project_id AND m.media_type = 'plan'
)
AND EXISTS (
  SELECT 1 FROM operations AS o WHERE o.project_id = p.project_id
)
ORDER BY p.iso2, p.project_name;
```

## 数据边界与更新

- 本版检索涵盖中文、英文、日文、西班牙文、法文及其他本地语言的设计事务所、专业媒体、院方年报、政府和国际合作机构资料。公开展示和信息披露水平影响样本分布。
- 空值代表本版未取得可用数据。先核对项目范围、床位类型、指标年份及备注。不能直接用不同范围或年份的面积和床位求单床面积。
- 本版记录了 2,333 条项目与来源的关系，其中 2,060 条标为可访问，其余存在限流、链接失效、跳转或未确认等情况。单图入口通常以父页为证据。连通性检查不能代替逐条事实复核。
- 纠错和新增项目请按 [贡献说明](CONTRIBUTING.md) 提供可公开查阅的直接证据。欢迎补充项目级设备台数、统计年度和图纸页码。

## English guide

The [review of 65 projects](docs/v1.5-65.csv) found two existing sheets with partial room layouts at one hospital. The remaining 64 still lack archived plans for the target building. Outside this group, 18 existing projects gained their first locally archived plans. Browse the [floor index](dist/floor_index.csv) and [new media records](docs/v1.5-media.csv). Third-party originals are excluded unless individually licensed.

Use `project_id` to join the eight CSV tables. Each JSON line contains a project and the seven sets of related records. Empty cells are unknown. The project year can indicate completion, opening, a published project year or the institution's founding. Beds can refer to design, licensed or operating capacity. Review the Chinese notes and source pages for scope, especially for expansions, phased construction, multi-hospital campuses and hospital-wide activity. Coverage is purposive and uneven. The collection does not rank clinical quality or architectural merit.

To validate the snapshot and regenerate JSONL, SQLite, coverage tables and the offline app, use Python 3.10+ with no additional packages.

```sh
python tools/build.py
```

The Excel workbook is a separately prepared snapshot. The build script does not modify it. The visual index includes machine-classified gallery entries and editorial links. External assets are not bundled.

## 开放许可与引用

本项目对原创数据编排、标注、说明及可许可的数据库权利采用 [CC BY 4.0](LICENSE)，程序和页面模板采用 [MIT](tools/LICENSE)。第三方图纸、摄影、网页、商标及链接目标保留各自权利，引用或再利用原作时应另行核对授权。

建议引用 **Global Hospital Architecture contributors (2026). Global Hospital Architecture, v1.5.0.** [GitHub](https://github.com/hszzhua2/global-hospital-architecture) · [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/)。使用具体数据时请保留对应来源，改编时注明变化。
