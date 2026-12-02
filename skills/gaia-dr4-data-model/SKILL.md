---
name: gaia-dr4-data-model
description: Gaia DR4 data model (tables, columns, units, flags, DataLink). Use when explaining DR4 fields, recommending tables/epoch/spectra/DataLink downloads or ADQL joins, or migrating from DR3.
---

# Gaia DR4 数据模型

依据 Gaia DPAC《Gaia DR4: preliminary catalogue data model》草案 D/0（2026-05-20），内置原件见 [gaia-dr4-prerelease-draft-data-model.pdf](resources/gaia-dr4-prerelease-draft-data-model.pdf)（许可与引用说明见 [readme.txt](resources/readme.txt)）。`p.` 为 1 起算的物理 PDF 页，`§` 为正文节号。

## 工作流与完成标准

1. **定粒度**：先明确对象与记录层级（源、过境、CCD、成分、轨道解或候选匹配）。
2. **查实据**：通过下方导航读对应领域参考，或运行 `query_schema.py` 核实。**每个引用的表名、列名、类型、单位、标志位和枚举值都必须直接取自参考文档或脚本输出**（即便是熟悉的 DR3 字段名也须查 DR4 索引核实）。
3. **写清答案（完成标准）**：
   - 解释字段：给出 `表.字段`、类型、单位、标志/枚举含义及 PDF 页码；区分可用性标志、NULL 值与流水线有效性标志。
   - 推荐取数：给出首选 TAP 表、值得补取的 DataLink 产品、筛选条件、连接键、记录粒度及节页；把草案明示事实与科研筛选建议分开写。
   - 涉及多解、候选匹配、NULL 扩行或草案自相矛盾时，明确说明影响并保留原页码。
   - 涉及线上生产取数时，标明草案依据与待核实的生产 Archive 元数据（TAP schema、DataLink 序列化与可用性）。

## 领域导航

| 问题领域 | 草案章节 | 按需阅读 |
|---|---|---|
| 在全部 141 个条目中找表、产品、粒度、连接键或出处 | §§1–18 | [全表与产品总览](references/tables_overview.md) |
| 主目录、全源、天体测量、极亮星、交叉匹配、参考系、源环境、遥测 | §§1–3、5–7、12、16 | [天体测量与目录](references/astrometry_catalogues.md) |
| Apsis 天体物理参数、星际介质/消光、非单星（NSS）、XP/RVS 光谱 | §§4、10、17 | [恒星、非单星与光谱](references/stellar_spectroscopy.md) |
| 测光、变源、历元光变和科学警报 | §§11、13、18 | [测光、变源与警报](references/epoch_variability.md) |
| 拥挤场、河外源、引力透镜、模拟、太阳系小天体 | §§8、9、14、15 | [专项目录](references/special_catalogues.md) |
| 21 个 DataLink 产品的检索类型、序列化与可用性标志 | DataLink | [DataLink 产品与检索类型](references/datalink.md) |

## 科学问题到推荐数据

| 科学问题 | TAP 起点与关联 | 值得补取的 DataLink 数据 |
|---|---|---|
| 位置、视差、自行与测光取哪个解 | 从 `gaia_source` 开始；核对原始流水线时用 `source_id` 查 `all_source_astrometry`、`all_source_photometry`、`all_source_flags`。主表选用其他流水线时查 `*_origin` 与 `winning_source_id_astro` / `winning_source_id_phot`（§1.1，pp. 11–16）。 | 用 `has_epoch_astrometry` 筛选后取 `epoch_astrometry`；极亮星或拥挤场使用对应专项目录编号（§§3.1、6.2、8.2）。 |
| 高速星的速度是否稳健 | 在 `gaia_source` 查参考历元、视差/自行误差、相关系数与解来源；按 `source_id` 查 `all_source_rvs` 单星 RV 及有效性；双星查系统速度与轨道解（§§1.1、2.1、2.5、17.6）。 | 需单历元复核时取 `epoch_astrometry` 或 RVS 逐历元参数，并检查共同过境。 |
| 致密伴星或黑洞候选有哪些支持 | 按 `source_id` 查 `nss_two_body_orbit` 和 `nss_masses`，核对 `solution_type`、`subtype` 与 `combination_method`；可用 `vari_compact_companion` 查光度筛选线索（§§10.3、10.8、18.5）。 | 取 `nss_epoch_flags` 及支持该解的天体测量、测光或 RVS 历元数据；按 `(source_id, transit_id)` 对齐并保留解类型与次源信息（§10.2）。 |
| RR Lyrae、造父变星或食双星光变 | 用 `vari_summary` 定位专类表，按 `source_id` 查 `vari_rrlyrae`、`vari_cepheid` 或 `vari_eclipsing_binary`（§§18.2、18.6、18.16、18.18）。 | 取 `epoch_photometry`（FoV 级 G/BP/RP）或 `epoch_photometry_ccd`（G 的 CCD 级）；用 `vari_epoch_flags` 查变源流水线所用历元（§§11.1–11.2、18.7）。 |
| XP/RVS 光谱与恒星参数 | 用 `xp_summary` 选 XP 样本，查 `ap_xp`；平均 RVS 参数查 `ap_rvs`（覆盖直接按 `source_id` 核对），丰度查 `ap_chem`，逐历元参数查 `ap_xp_epoch` / `ap_rvs_epoch`（§§4.1、4.6–4.9、17.10）。 | XP 取 `xp_continuous_mean_spectrum` / `xp_epoch_spectrum`；RVS 取 `rvs_mean_spectrum` / `rvs_epoch_spectrum`；可用性标志差异见 [datalink.md](references/datalink.md)（§§2.2、17.3–17.9）。 |
| 太阳系小天体的轨道和光谱 | 以 `sso_source` 识别小天体，按 SSO 编号体系 `source_id` 关联 `sso_observation`（含 `transit_id`、`observation_id`）和 `sso_reflectance_spectrum`（§15）。 | 需逐过境 XP 时取 `sso_xp_epoch_spectrum`；平均反射光谱的行粒度与数组定义存在草案冲突，按实测核对。 |
| 拥挤场或引力透镜系统与成分 | 拥挤场查 `crowded_field_source` / `crowded_field_image_summary`；透镜查 `grav_lens_combination` 和 `grav_lens_component`，保留 `lens_source_id`、分量 `source_id` 及 `component_id`（§§8、9）。 | 拥挤场历元用专项目录 `source_id`，图像用 `image_id`；透镜分量平均 XP 用分量 `source_id`（§§8.2–8.4、9.9）。 |
| 同一对象从 E/DR3 迁移到 DR4 | 查 `dr3_neighbourhood`，用 `dr3_source_id` 对接 E/DR3 并保留候选 DR4 `source_id`，比较分离角、星等差、自行传播与可能匹配标志（§7.3）。 | 确认 DR4 候选后，用其 DR4 编号及对应目录取后续产品。 |

## 精确查询 CLI

调用本技能目录下的 `scripts/query_schema.py`（仅需 Python 3 标准库，参数见 `--help`；将 `<skill-dir>` 替换为本技能实际安装目录）：

```bash
python3 "<skill-dir>/scripts/query_schema.py" --list-tables
python3 "<skill-dir>/scripts/query_schema.py" --table gaia_source
python3 "<skill-dir>/scripts/query_schema.py" --table gaia_source --column parallax
python3 "<skill-dir>/scripts/query_schema.py" --search 'has_epoch_rvs' --limit 10
```

- 跨表同名字段须分别核查；草案仅提供标题而无扩展说明时，按标题说明范围（`unit: null` 表示草案未标注单位）。
- 机器批量检索可直接读 [schema_index.json](references/schema_index.json)；交互定位优先用 CLI 以节省上下文。

## 跨领域通用规则

- **身份与命名空间**：`source_id` 按发布版独立定义（跨版走 `dr3_neighbourhood`）；DR4 内部先区分主目录、极亮星、拥挤场、源环境、SSO 与模拟的 ID 命名空间，再用正式映射列关联。`solution_id` 仅作处理溯源，不作源/过境连接键（细节见 [astrometry_catalogues.md](references/astrometry_catalogues.md)）。
- **多行与时间尺度**：按 `(source_id, transit_id)` 对齐历元数据并核查多解/多分量/多 CCD 扩行；比较不同产品的时间列前先核对时间尺度、零点与测量粒度。
- **TAP 与 DataLink 分工**：按正文 `[TAP]` / `[DataLink]` 标记区分接入方式；产品级检索类型、可用性标志陷阱（如 `has_epoch_rv` vs `has_epoch_rvs`）和 `DATAMODEL_GAIA` / `DATAMODEL_STANDARD` 差异统一查 [datalink.md](references/datalink.md)。
- **DR3 迁移核对**：DR4 一侧用本技能确认，DR3 一侧须以有出处的 DR3 文档或用户提供的 schema 核实后再陈述变化；旧经验阈值先核对 DR4 当前定义再迁移。
- **何时回看内置 PDF**：当 CLI 输出 `Check equations, glyphs, or layout against PDF pp. ...`，或需要核对复杂数学公式、位掩码表及草案自相矛盾处时，直接查阅 [gaia-dr4-prerelease-draft-data-model.pdf](resources/gaia-dr4-prerelease-draft-data-model.pdf) 对应物理页并并列指出出处；完整异常清单与索引重建命令见 [parse_qa_report.md](parse_qa_report.md)。
