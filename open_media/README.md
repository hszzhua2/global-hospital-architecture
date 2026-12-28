# 开放影像 / Open photographs

108 张原图覆盖 90 个项目，含 106 张实景照片和 2 张实体模型照片。按项目编号分目录，保留原件字节。查阅[署名、出处和逐件许可](ATTRIBUTION.csv)或按[项目编号与文件路径](PACKAGES.csv)查找所在压缩包。

## 分批下载

首次下载可取 [v1.2.0 合集，100 张](https://github.com/hszzhua2/global-hospital-architecture/releases/download/v1.2.0/open-media-all-v1.2.0.zip)及下表最后一个包。已有 v1.2.0 合集的用户只需新增 8 张。每个包都可独立解压。合并时请保留各医院的相对路径，并使用本目录内的完整署名表。各分包中的同名署名表只列出该包所含原件。

| 影像包 | 收录项目举例 | 原图数 | 下载大小 |
|---|---|---:|---:|
| [open-media-v1.1.0.zip](https://github.com/hszzhua2/global-hospital-architecture/releases/download/v1.1.0/open-media-v1.1.0.zip) | v1.1.0 基础包 | 60 | 211.8 MB |
| [open-media-A-v1.2.0.zip](https://github.com/hszzhua2/global-hospital-architecture/releases/download/v1.2.0/open-media-A-v1.2.0.zip) | 京都大学医院、克利夫兰诊所 | 8 | 27.6 MB |
| [open-media-B-v1.2.0.zip](https://github.com/hszzhua2/global-hospital-architecture/releases/download/v1.2.0/open-media-B-v1.2.0.zip) | 柏林夏里特、香港玛丽医院、圣保罗新医院 | 11 | 24.8 MB |
| [open-media-C-v1.2.0.zip](https://github.com/hszzhua2/global-hospital-architecture/releases/download/v1.2.0/open-media-C-v1.2.0.zip) | 东京大学医院、圣托马斯医院、北里大学医院 | 13 | 24.2 MB |
| [open-media-D-v1.2.0.zip](https://github.com/hszzhua2/global-hospital-architecture/releases/download/v1.2.0/open-media-D-v1.2.0.zip) | 斯坦福新医院、瑙鲁共和国医院、迈普埃尔卡门医院 | 5 | 32.6 MB |
| [open-media-oceania-v1.2.0.zip](https://github.com/hszzhua2/global-hospital-architecture/releases/download/v1.2.0/open-media-oceania-v1.2.0.zip) | 墨尔本帕克维尔院区与奥克兰市医院补充照片 | 3 | 15.4 MB |
| [open-media-new-v1.3.0.zip](https://github.com/hszzhua2/global-hospital-architecture/releases/download/v1.3.0/open-media-new-v1.3.0.zip) | 帝力、列支敦士登、莫斯科、圣马力诺等 | 8 | 34.3 MB |

## 按项目下载与校验

在仓库根目录用 Python 3.10 或更高版本执行。第一条命令只取东京大学医院，第二条获取全部开放原图，第三条只检查本地内容。脚本会保留已经下载且通过校验的文件。原站如果更新了文件导致散列变化，脚本会报告错误，旧版可从上方存档获取。

```sh
python tools/fetch_open_media.py collection --project JP-66604EFD
python tools/fetch_open_media.py collection
python tools/fetch_open_media.py collection --verify-only
```

每件作品独立授权。再利用时请保留作品名、作者、来源与许可链接，注明改动并遵守适用的相同方式共享要求。项目数据库 CC BY 4.0 的许可不覆盖第三方照片。照片可能反映早期状态或同院区的其他楼栋。

The seven archives in the table contain 108 images in total. The last archive adds eight photographs to the v1.2.0 collection. For attribution use the [full credits table](ATTRIBUTION.csv) when merging folders. Files are unmodified and renamed for indexing. Respect the license for each individual file, indicate changes and comply with applicable ShareAlike terms. Use Python 3.10+ to download a project or verify all archived originals offline.
