# 非单星、光谱与天体物理参数

来源为 Gaia DR4 预发布数据模型草案。下文的节号与页码对应 PDF，产品入口按各小节的 TAP/DataLink 标签，完整字段定义见 `schema_index.json`。

## 致密伴星与黑洞候选

1. 已有源编号时，从 `gaia_source` 与 `nss_two_body_orbit` 按 DR4 `source_id` 关联。草案明确指出同一源可返回独立的测天、光谱或测光轨道。保留各行的 `solution_type`，核对 `subtype`、`bit_index` 与 `correlations`，明确哪些参数实际参与拟合。`Orbital` 是测天双星轨道，`AstroSpectroSB1` 结合测天与单线光谱轨道，`SB1` 是单线光谱轨道。比较 `period`（天）、`eccentricity`、`inclination`（度）和适用的速度或角尺度字段。对测天轨道，注意 `semi_major_axis` 描述的是光心或变动分量的角半长轴（mas）。[§10.8，PDF 811–814、823–830 页]
2. 按 `source_id` 检索 `nss_masses` 的质量证据，并以 `combination_method`、`m1_ref` 与 `flag` 核对对应方法和输入。`m2`、`m2_lower`、`m2_upper` 的单位为太阳质量。`SB1_M1` 只给出假设 `sin i = 1` 时的次级质量下限（第 16 百分位）。`ORBITAL_M1` 在两个测试光通量比边界不同的情况下只给上下限。草案按方法描述轨道来源，未给出质量行与轨道行的一对一外键。将质量约束、光通量比和光谱证据作为候选筛查依据，并保留其假设和警告。[§10.3，PDF 744–749 页]
3. 复核轨道时，按源取回 `epoch_astrometry`（`EPOCH_ASTROMETRY`）和适用的 RVS 历元速度或测光。需要了解哪些观测参与 NSS 拟合时，取 `nss_epoch_flags`（`EPOCH_FLAGS_NSS`），使用 `source_id`、`transit_id` 对齐观测，保留 `solution_type` 与已解析双星的 `source_id_secondary`。用 `al_used`、`rv_used`、`g_used`、`bp_used`、`rp_used` 等字段检查各类观测的拟合使用情况。草案明确建议和历元数据配合使用。同一观测在不同模型中的标记需按模型保留。[§3.1，PDF 176 页。§10.2，PDF 741–743 页。§11.1，PDF 853 页]
4. 如果只有非线性运动或速度趋势，查看 `nss_acceleration_astro` 或 `nss_non_linear_spectro` 提供的模型。怀疑多重系统时看 `nss_multiple_orbits`。需要 LIA 辅助速度解时查 `rvs_two_body_orbit`，它以初步 NSS 测天双星轨道为输入，草案注明其中一部分未获最终 NSS 流程确认。应用 §17.6 对 `all_source_rvs.radial_velocity_single_is_valid` 的有效性要求。[§10.1，PDF 725 页。§10.4，PDF 750 页。§10.6，PDF 777 页。§17.6，PDF 1012 页]

## XP、RVS 和参数取数

| 需要的数据 | 入口和核对项 | 原稿 |
| --- | --- | --- |
| 平均 BP/RP 光谱 | 先用 TAP 的 `xp_summary` 查看均谱辅助指标。用 `source_id` 连接到 `all_source_flags` 检查 `has_xp`，再按源下载 `xp_continuous_mean_spectrum`（`MEAN_SPECTRUM_XP`）。原始表示是基函数系数，如 `bp_coefficients` 和 `rp_coefficients`。 | §2.2，PDF 94 页。§17.7，PDF 1016–1021 页。§17.10，PDF 1036 页 |
| 单次 BP/RP 采样光谱 | 以 `all_source_flags.has_epoch_xp` 筛源，下载 `xp_epoch_spectrum`（`EPOCH_SPECTRUM_XP`）。非太阳系源按 `source_id` 与 `transit_id` 对齐历元。若 BP/RP 对应 CCD 处理标志的第 13 位指示拥挤信息，再查 `xp_epoch_crowding`（`EPOCH_SPECTRUM_XP_CROWDING`）。 | §2.2，PDF 95 页。§17.8–17.9，PDF 1022–1028、1033–1034 页 |
| 平均 RVS 光谱 | 以 `all_source_flags.has_rvs` 的编码筛选，下载 `rvs_mean_spectrum`（`MEAN_SPECTRUM_RVS`）。846–870 nm，0.025 nm 步长，961 点，通量归一化。多数为静止系，部分发射线源为太阳系质心系。草案列明假定 SB2、仅一个有效过境与 `fraction_emission_lines = 0.4` 等均谱缺失情形。 | §2.2，PDF 94–95 页。§17.4，PDF 998 页 |
| 单次 RVS 光谱 | 根据 `all_source_flags.has_epoch_rvs` 的 byte 编码筛选，下载 `rvs_epoch_spectrum`（`EPOCH_SPECTRUM_RVS`）。过境内合并 CCD 光谱，使用同一固定波长网格，太阳系质心系、通量归一化。CCD 的处理、无效原因和观测时间查 TAP 的 `rvs_transit_description`，使用 `source_id` 和 `transit_id` 对齐过境，保留其 CCD 数组。 | §2.2，PDF 96 页。§17.3，PDF 992–995 页。§17.5，PDF 1004–1011 页 |
| RVS 历元速度 | 单线用 `rvs_epoch_parameters_single`（`EPOCH_PARAMETERS_RVS_SINGLE`），查 `rv_validity_flag` 与 `rv_invalid_reason`。双线用 `rvs_epoch_parameters_double`（`EPOCH_PARAMETERS_RVS_DOUBLE`），查主、次分量有效标志与 `is_reordered`。TAP 的 `all_source_rvs.fraction_double_lined` 提供双线检测线索。双线过境可能受背景污染，单线产品也可能有历元光谱而无可靠速度。 | §2.5，PDF 134 页。§17.1，PDF 961–964 页。§17.2，PDF 973–975 页 |
| 恒星派生参数和化学丰度 | 均值 XP 参数看 `ap_xp`，GSP-Phot 各光谱库结果看 `ap_xp_supp`，用 `ap_xp.libname_gspphot` 识别入选光谱库。均值 RVS 参数看 `ap_rvs`，GSP-Spec 元素丰度看 `ap_chem`。这些源级 TAP 表通常以 `source_id` 关联。热星需要时看 `ap_hot`，XP 结合可用的 RVS 光谱。 | §4.1、§4.5–4.6、§4.8、§4.10，PDF 219、292、300、366、399 页 |
| Apsis 历元派生参数与后验 | `ap_xp_epoch` 是超冷矮星的历元 RP 参数，`ap_rvs_epoch` 是 RR Lyrae 和造父变星的历元 RVS 参数及部分丰度，两者均为 TAP，可按 `source_id`、`transit_id` 对齐相应历元产品。GSP-Phot 后验取 `mcmc_samples_gsp_phot`（`MCMC_GSP_PHOT`），可通过 `all_source_flags.has_mcmc_gspphot` 找源。 | §4.7、§4.9、§4.13，PDF 330、396、460–461 页 |

**连接与质量。** `source_id` 对应 DR4 源，`transit_id` 对应一次探测过境。按这两个共同字段对齐已下载的光谱、速度与 CCD 元数据时，应按各产品保留分量、CCD 数组或模型维度。草案描述 `solution_id` 为处理版本和输入数据的溯源编号。仅在有专门依据时将其用作跨产品连接条件。[§10.2、§17.1–17.5、§17.8–17.9]

**草案差异。** §17.2 和 §17.3 示例用 `has_epoch_rvs = 'true'`。§2.2 PDF 96 页给出 `all_source_flags.has_epoch_rvs` 为带编码的 byte，§2.5 的 `all_source_rvs` 字段表未列出此列。写具体查询时以字段定义为准。§17.5 的 `ccd_invalid_reason` 字段类型为每过境三个 CCD 槽位的数组，PDF 1005 页说明末句写成每过境只给一个码。保留数组形状，每一槽位按单一原因码解释。§10.8 PDF 830 页的 Thiele–Innes 参数说明提及部分未在 PDF 812 页 `solution_type` 清单中列出的标签。以该字段的正式清单为分类依据，并保留该处草案差异。

## 非单星其余入口

| TAP 表 | 粒度和用途 | 原稿 |
| --- | --- | --- |
| `nss_acceleration_astro` | 源的测天加速度模型。按 `source_id` 查源，再按 `solution_type` 解释参数。 | §10.1，PDF 725 页 |
| `nss_multiple_orbits` | 源的多体轨道模型。留存模型类型与拟合位掩码。 | §10.4，PDF 750 页 |
| `nss_multiplicity` | 每个源参与的已解析配对，`related_sources` 是关联源编号数组。 | §10.5，PDF 776 页 |
| `nss_non_linear_spectro` | 光谱双星的速度趋势模型。查阅 `solution_type` 区分所用模型。 | §10.6，PDF 777 页 |
| `nss_resolved_pair` | 物理束缚的已解析配对，`source_id` 和 `source_id_secondary` 分别指第一和第二分量。 | §10.7，PDF 788 页 |
| `nss_vim_fl` | 变光诱发位置移动（VIM）解，包含固定构型 `VIMF`。 | §10.9，PDF 843 页 |
| `optical_pair` | 视线偶合的配对，按两个分量编号回查 `gaia_source` 测天解。 | §10.10，PDF 851 页 |

## Apsis 其余入口

以下均为 TAP。对于源、神经元、体素和天区像元，按表自身的粒度连接。

| 表 | 粒度和用途 | 原稿 |
| --- | --- | --- |
| `ap_class`、`ap_class_ir` | 源级分类概率和参数。后者把红外测光加入 DSC 分类。 | §4.2–4.3，PDF 261、270 页 |
| `ap_emission` | 源级发射线、色球活动、吸积前主序星分类及物理量。 | §4.4，PDF 277 页 |
| `interstellar_medium_params`、`interstellar_medium_spectra` | DIB 参数及堆叠 RVS 光谱，按第 6 级 `healpix` 和中心日心距离 `dc` 标识 3D 体素。 | §4.11–4.12，PDF 450、458 页 |
| `oa_neuron_information`、`oa_neuron_xp_spectra` | OA 自组织图的神经元及逐波长原型光谱。按 `som_id` 与 `neuron_id` 对齐，光谱行保留波长。 | §4.14–4.15，PDF 467、482–483 页 |
| `total_galactic_extinction_map`、`total_galactic_extinction_map_opt` | 适用于河外源的银河系总消光。全地图按 `healpix_id` 与 `healpix_level` 理解像元，优化表是第 9 级地图，按该级解释其 `healpix_id`。 | §4.16–4.17，PDF 484–487 页 |
| `training_sources_dsc`、`training_sources_uca_oa` | DSC 的有监督分类参考源，以及训练 UCA 分类图、生成 OA 模板所用的参考源。两表均给出 `source_id`。 | §4.18–4.19，PDF 490、492 页 |
| `uca_neuron_information`、`uca_neuron_xp_spectra` | UCA 预训练自组织图的神经元及逐波长原型光谱。按 `som_id` 与 `neuron_id` 对齐，光谱行保留波长。 | §4.20–4.21，PDF 493、499–500 页 |

For XP atmospheric-parameter coverage, `all_source_flags.in_ap_xp` is the documented indicator for `ap_xp` (§2.2, p. 96).
For mean RVS atmospheric parameters, check for a source row and a usable value in `ap_rvs` (§4.6).
In §2.2 p. 97 the descriptions of both `in_ap_rvs` and `in_ap_rvs_epoch` point to `ap_rvs_epoch`. The draft leaves the former flag's relation to `ap_rvs` ambiguous.

In `nss_multiple_orbits`, the outer-orbit argument of periastron fields `arg_periastron2` and `arg_periastron2_error` carry a printed velocity unit (§10.4, p. 768). Treat the unit as unresolved when interpreting either field.
