# 全球综合医院建筑案例库
**Global Hospital Architecture** · v1.0.0 · 2026-12-27

把综合医院的建筑方案、建设模式和真实运营指标关联到具体项目，方便建筑师、医疗工艺设计师和研究人员对照查阅。本版包含 **259 个建筑项目**，覆盖 **6 大洲、197 个国家和地区代码**，其中 184 个为整院或院区，75 个为单体或分期。

[下载离线浏览器](https://github.com/hszzhua2/global-hospital-architecture/releases/latest/download/atlas.html) · [中文 Excel 工作簿](https://github.com/hszzhua2/global-hospital-architecture/releases/latest/download/hospitals.xlsx) · [下载完整数据包](https://github.com/hszzhua2/global-hospital-architecture/releases/latest/download/global-hospital-architecture-v1.0.0.zip) · [浏览项目主表](data/projects.csv) · [字段与方法](DATA_DICTIONARY.md)

**English** · This open collection connects hospital architecture with project delivery, institutional roles, clinical facilities, operations and visual references. The main table includes English or local project names and Chinese labels. Summaries, notes and the offline interface are in Chinese. Download the HTML file and open it locally. Source images and drawings stay on their original sites. [English guide](#english-guide)

![案例界面，展示日本神户市立医疗中心中央市民医院的可检索记录](docs/preview.png)

## 从一个设计问题开始

- **急救功能怎么组织？** 在离线页面检索“急诊”或“adjacency”，对比播磨姬路综合医疗中心的急救、影像与直升机转运，以及沃克拉医院同层集中诊疗的方式。
- **怎么找平面图？** 勾选“有图纸”，打开“图纸影像”，选择平面或剖面，再点击资料链接。例见[萨德基拉友谊医院](https://www.archdaily.com/926305/friendship-hospital-satkhira-kashef-chowdhury-urbana)与[杭州市第一人民医院桐庐医院](https://www.archdaily.com/zh/1033504/hang-zhou-shi-di-ren-min-yi-yuan-tong-lu-yi-yuan-uadzhe-da-she-ji)。
- **怎么把空间和运营联系起来？** 搜索神户。先看[日建设计项目页](https://www.nikken.co.jp/en/projects/healthcare/kobe_city_medical_center_general_hospital.html)，再查[院方临床指标](https://chuo.kcho.jp/about/clinical.html)和[放射诊断科设备清单](https://chuo.kcho.jp/department/radiology.html)。建筑完工、设备清单和财年统计的时间口径各自保留。
- **怎么研究委托管理？** 搜索“交钥匙”“NHS”“PFI”或“同质化管理”。在“归属与交付”区分业主、出资人、运营方和教学关系。

## 本版覆盖

| 大洲 | 国家和地区代码 | 建筑项目 |
|---|---:|---:|
| 亚洲 | 51 | 73 |
| 欧洲 | 43 | 50 |
| 非洲 | 54 | 60 |
| 北美洲，含中美洲及加勒比 | 23 | 37 |
| 南美洲 | 12 | 18 |
| 大洋洲 | 14 | 21 |
| 合计 | 197 | 259 |

采用地域代码计数，香港、澳门、台湾分别保留检索码。项目数不等于独立医疗机构数。收录依据包含建筑专业报道、设计奖项、教学与转诊职能、国家或地区代表性工程。未设置全球知名度排名，也未尝试估算全球医院总量。

| 数据 | 行数 | 涉及项目 | 主要内容 |
|---|---:|---:|---|
| [项目](data/projects.csv) | 259 | 259 | 医院、建筑或工程名称，城市、项目范围、团队、规模和设计要点 |
| [设计与规模](data/design.csv) | 298 | 166 | 设计师、设计年、用地、楼层、面积分项、获奖情况 |
| [归属与交付](data/governance.csv) | 453 | 232 | 机构关系、建设与管理、交付、资金、实施团队 |
| [设施与设备](data/facilities.csv) | 412 | 166 | 手术室、床位构成、CT、磁共振、透析、停车和配套 |
| [运营](data/operations.csv) | 328 | 86 | 门急诊、住院、床位使用率、手术、人员及其他统计 |
| [视觉资料索引](data/media.csv) | 1,301 | 124 | 网页、图册、PDF 页或单图入口 |
| [来源核查](data/sources.csv) | 702 | 259 | 项目与来源之间的关系，去重后为 691 个 URL |

主表有 250 个项目记录年份，179 个有床位数，156 个有楼面面积，159 个有设计团队。**86 个项目**同时具备团队、年份、床位和楼面面积。可先用这组资料做规模筛选，再逐项检查统计范围。[完整统计](dist/coverage.json)

视觉索引中有 146 条平面图、27 条总平面图、34 条立面图、53 条剖面图、15 条效果图及 743 条实景照片标引。1,121 条单图记录通过原站链接或文件名初分，其余由编辑标引。一个入口可能代表整套资料，不能据此推算独立图纸张数。图纸、照片和效果图均为外链。

## 如何使用

1. 日常查阅可下载 [HTML](dist/atlas.html) 后双击打开。本地搜索和筛选无需联网，打开第三方图纸、原文时需要联网。手机上可切换列表与详情。
2. 在 [工作簿](dist/hospitals.xlsx) 第一张表找到项目编号，再按相同编号筛选其他表。源站链接放在记录旁。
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
- 自动访问检查中，691 个不同来源地址有 556 个返回成功且未触发复查规则，135 个受到访问限制、超时、重定向或其他问题影响。其中 19 个项目没有通过自动连通性检查的原页。资料由公开检索和页面内容整理，尚未对全部字段逐项独立复核。
- 纠错和新增项目请按 [贡献说明](CONTRIBUTING.md) 提供可公开查阅的直接证据。欢迎补充项目级设备台数、统计年度和图纸页码。

## English guide

Use `project_id` to join the seven CSV tables. Each JSON line contains a project and the six sets of related records. Empty cells are unknown. The project year can indicate completion, opening, a published project year or the institution's founding. Beds can refer to design, licensed or operating capacity. Review the Chinese notes and source pages for scope, especially for expansions, phased construction, multi-hospital campuses and hospital-wide activity. Coverage is purposive and uneven. The collection does not rank clinical quality or architectural merit.

To validate the snapshot and regenerate JSONL, SQLite, coverage and the offline app, use Python 3.10+ with no additional packages.

```sh
python tools/build.py
```

The Excel workbook is a separately prepared snapshot. The build script does not modify it. The visual index includes machine-classified gallery entries and editorial links. External assets are not bundled.

## 开放许可与引用

本项目对原创数据编排、标注、说明及可许可的数据库权利采用 [CC BY 4.0](LICENSE)，程序和页面模板采用 [MIT](tools/LICENSE)。第三方图纸、摄影、网页、商标及链接目标保留各自权利，引用或再利用原作时应另行核对授权。

建议引用 **Global Hospital Architecture contributors (2026). Global Hospital Architecture, v1.0.0.** [GitHub](https://github.com/hszzhua2/global-hospital-architecture) · [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/)。使用具体数据时请保留对应来源，改编时注明变化。
