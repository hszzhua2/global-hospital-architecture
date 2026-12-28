# 全球综合医院建筑案例库
**Global Hospital Architecture** · v1.3.0 · 2026-12-28

把综合医院的建筑方案、建设模式和真实运营指标关联到具体项目，方便建筑师、医疗工艺设计师和研究人员对照查阅。本版包含 **287 个建筑项目**，覆盖 **6 大洲、197 个国家和地区代码**，其中 208 个为整院或院区，79 个为单体或分期。

[下载离线浏览器](https://github.com/hszzhua2/global-hospital-architecture/releases/latest/download/atlas.html) · [中文 Excel 工作簿](https://github.com/hszzhua2/global-hospital-architecture/releases/latest/download/hospitals.xlsx) · [下载代码及数据包](https://github.com/hszzhua2/global-hospital-architecture/releases/latest/download/global-hospital-architecture-v1.3.0.zip) · [分批下载开放影像](open_media/README.md) · [项目覆盖表](dist/project_coverage.csv) · [浏览项目主表](data/projects.csv) · [字段与方法](DATA_DICTIONARY.md)

**English** · This open collection connects hospital architecture with project delivery, institutional roles, clinical facilities, operations and visual references. The main table includes English or local project names and Chinese labels. Summaries, notes and the offline interface are in Chinese. Download the HTML file and open it locally. The [open photographs](open_media/README.md) include 108 original files with individual credits. Other visuals are referenced by URL and excluded from the public files. [English guide](#english-guide)

![通过图纸类型与楼层筛选芬兰中部诺瓦医院](docs/preview.png)

## 本次新增

上版尚无本地文件的 **82 个项目**均已补入资料，增加 416 条图纸与影像记录，对应 384 份不同的图像或图页。[逐院核查表](docs/v1.3-82.csv)列出每个项目已取得的图种、层号、缺项、可继续查找的外链及运营记录数。其中 80 个项目有实景照片，8 个有建筑平面，4 个有立面，9 个有剖面，6 个有效果图。各类有重叠，完整逐层图纸仍有缺口。

- 在离线版输入 `孔敬 8F` 查看拉差帕医院 6 至 11 层共用的标准层图。资料覆盖 1 至 14 层。[首层图](https://www.archdaily.com/1012241/ratchaphruek-hospital-arsomsilp-community-and-environmental-architect/65a6d37f99363f3089802b59-ratchaphruek-hospital-arsomsilp-community-and-environmental-architect-plan-basement)的网页地址与图签不一致，按图签记为 1F。
- 同时取得平面、立面和剖面的项目还包括巴西罗西奥医院、厄瓜多尔马查拉综合医院和基里巴斯通加鲁中央医院。[通加鲁 1988 年图册](https://openjicareport.jica.go.jp/pdf/10753929_02.pdf#page=84)按科室、病区分别编目。
- 新增东帝汶[帝力国家医院新医疗楼](https://openjicareport.jica.go.jp/pdf/12376653.pdf#page=62)和巴基斯坦[伊斯兰堡妇幼医疗新楼](https://openjicareport.jica.go.jp/pdf/12334009.pdf#page=162)。输入 `帝力 3F` 即可查第三层，另有屋面、立面、剖面与透视图。
- 全库新增 440 条图纸及影像索引、243 条设施设备记录和 324 条运营记录。新楼设备规划值、实际交付、在用数量及全院业务量按原始统计范围分别保留。

## 从一个设计问题开始

- **急救功能怎么组织？** 在离线页面检索“急诊”或“adjacency”，对比播磨姬路综合医疗中心的急救、影像与直升机转运，以及沃克拉医院同层集中诊疗的方式。
- **怎么找平面图？** 勾选“有图纸”，打开“图纸影像”，选择平面或剖面，再点击资料链接。例见[萨德基拉友谊医院](https://www.archdaily.com/926305/friendship-hospital-satkhira-kashef-chowdhury-urbana)与[杭州市第一人民医院桐庐医院](https://www.archdaily.com/zh/1033504/hang-zhou-shi-di-ren-min-yi-yuan-tong-lu-yi-yuan-uadzhe-da-she-ji)。
- **怎么把空间和运营联系起来？** 搜索神户。先看[日建设计项目页](https://www.nikken.co.jp/en/projects/healthcare/kobe_city_medical_center_general_hospital.html)，再查[院方临床指标](https://chuo.kcho.jp/about/clinical.html)和[放射诊断科设备清单](https://chuo.kcho.jp/department/radiology.html)。建筑完工、设备清单和财年统计的时间口径各自保留。
- **怎么研究委托管理？** 搜索“交钥匙”“NHS”“PFI”或“同质化管理”。在“归属与交付”区分业主、出资人、运营方和教学关系。

## 本版覆盖

| 大洲 | 国家和地区代码 | 建筑项目 |
|---|---:|---:|
| 亚洲 | 51 | 88 |
| 欧洲 | 43 | 59 |
| 非洲 | 54 | 61 |
| 北美洲，含中美洲及加勒比 | 23 | 38 |
| 南美洲 | 12 | 18 |
| 大洋洲 | 14 | 23 |
| 合计 | 197 | 287 |

采用地域代码计数，香港、澳门、台湾分别保留检索码。项目数不等于独立医疗机构数。收录依据包含建筑专业报道、设计奖项、教学与转诊职能、国家或地区代表性工程。未设置全球知名度排名，也未尝试估算全球医院总量。

| 数据 | 行数 | 涉及项目 | 主要内容 |
|---|---:|---:|---|
| [项目](data/projects.csv) | 287 | 287 | 医院、建筑或工程名称，城市、项目范围、团队、规模和设计要点 |
| [设计与规模](data/design.csv) | 369 | 184 | 设计师、设计年、用地、楼层、面积分项、获奖情况 |
| [归属与交付](data/governance.csv) | 472 | 247 | 机构关系、建设与管理、交付、资金、实施团队 |
| [设施与设备](data/facilities.csv) | 1,045 | 228 | 手术室、床位构成、CT、磁共振、透析、停车和配套 |
| [设备规划清单](data/equipment_schedule.csv) | 262 | 2 | 按原报告编号保留计划总数与已知新增、移设数量 |
| [运营](data/operations.csv) | 1,353 | 193 | 门急诊、住院、床位使用率、手术、人员及其他统计 |
| [视觉资料索引](data/media.csv) | 3,064 | 287 | 网页、图册、PDF 页或单图入口 |
| [来源核查](data/sources.csv) | 1,750 | 287 | 项目与来源之间的关系，去重后为 1,734 个 URL |

主表有 257 个项目记录年份，194 个有床位数，159 个有楼面面积，164 个有设计团队。**88 个项目**同时具备团队、年份、床位和楼面面积。可先用这组资料做规模筛选，再逐项检查统计范围。[完整统计](dist/coverage.json)

## 图纸与影像

检索“芬兰中部诺瓦医院”，选择“图纸影像”和 2F，可以分别查看[设计方的平面图](https://jkmm.fi/work/hospital-nova/)和医院导览图。也可以查阅[达累斯萨拉姆阿迦汗医院二期](https://marcararc.co/portfolio/akh-dar-phase2/)，对照地面层至五层的医疗功能布置。输入“本迪戈”可查看室内街平面、剖面、立面与吊顶详图。

| 资料类别 | 索引记录 | 关联项目 | 已取得文件的索引 | 本地覆盖项目 |
|---|---:|---:|---:|---:|
| 建筑平面图 | 316 | 64 | 191 | 51 |
| 立面图 | 85 | 31 | 59 | 23 |
| 剖面图 | 130 | 51 | 85 | 43 |
| 效果图 | 93 | 43 | 83 | 37 |
| 实景照片 | 1,733 | 263 | 998 | 256 |
| 总平面图 | 92 | 66 | 61 | 49 |
| 院方导览图 | 197 | 68 | 152 | 49 |

**公开下载**　[开放影像](open_media/README.md) 按项目编号分目录，含 90 个项目的 108 张原图（其中含 2 张实体模型照片）。请配合[逐件许可与作者表](open_media/ATTRIBUTION.csv)使用。其余媒体在公共版本中以链接、图题和定位信息提供。公开数据与代码 ZIP 不含影像包。也可用 [下载工具](tools/fetch_open_media.py) 按项目编号获取开放原图并校验文件。

**采集口径**　287 个项目取得本地文件。1,764 条本地标引对应 1,716 份按 SHA-256 去重的图片或图页，另有 1,300 条仅保留外链。本地研究副本未随仓库公开。文件数包含从公开 PDF 按页导出的图像。同一页可以同时标注平面与剖面，多个来源也可能发表同一底图。单个图集链接可以容纳多张图纸。原站链接或文件名初分的资料标有 `url_metadata`。

**覆盖缺口**　[按项目列出的覆盖表](dist/project_coverage.csv) 同时列出线索、取得文件数、已识别楼层以及设备和运营行数。有 39 个项目的已存建筑平面记录带楼层或标准层等标识。仅有局部或分期图纸的项目也纳入统计，尚未核实各院全楼层完整性。院区地图、楼层导览、科室目录各有独立分类。导览图不能用于测量。

## 设备与运营

与 v1.1.0 相比，新增 157 条设施与设备记录、325 条运营记录。另有汤加维奥拉医院与图瓦卢玛格丽特公主医院的 262 行历史设计清单。规划总数包含已明确的既有设备迁入。设备规划表和设施表可能描述同一台设备，不能直接相加。运营量应按年份、院区或集团范围及科室口径比较，具体限制见每项备注。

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
- 本版记录了 1,750 条项目与来源的关系，其中 1,493 条标为可访问，其余存在限流、链接失效、跳转或未确认等情况。单图入口通常以父页为证据。连通性检查不能代替逐条事实复核。
- 纠错和新增项目请按 [贡献说明](CONTRIBUTING.md) 提供可公开查阅的直接证据。欢迎补充项目级设备台数、统计年度和图纸页码。

## English guide

Use `project_id` to join the eight CSV tables. Each JSON line contains a project and the seven sets of related records. Empty cells are unknown. The project year can indicate completion, opening, a published project year or the institution's founding. Beds can refer to design, licensed or operating capacity. Review the Chinese notes and source pages for scope, especially for expansions, phased construction, multi-hospital campuses and hospital-wide activity. Coverage is purposive and uneven. The collection does not rank clinical quality or architectural merit.

To validate the snapshot and regenerate JSONL, SQLite, coverage tables and the offline app, use Python 3.10+ with no additional packages.

```sh
python tools/build.py
```

The Excel workbook is a separately prepared snapshot. The build script does not modify it. The visual index includes machine-classified gallery entries and editorial links. External assets are not bundled.

## 开放许可与引用

本项目对原创数据编排、标注、说明及可许可的数据库权利采用 [CC BY 4.0](LICENSE)，程序和页面模板采用 [MIT](tools/LICENSE)。第三方图纸、摄影、网页、商标及链接目标保留各自权利，引用或再利用原作时应另行核对授权。

建议引用 **Global Hospital Architecture contributors (2026). Global Hospital Architecture, v1.3.0.** [GitHub](https://github.com/hszzhua2/global-hospital-architecture) · [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/)。使用具体数据时请保留对应来源，改编时注明变化。
