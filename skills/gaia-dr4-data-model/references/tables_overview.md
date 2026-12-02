# Gaia DR4 草案全表与产品总览

覆盖 PDF 正文中的 141 个条目（120 张 TAP 表、21 个 DataLink 产品）。§ 为正文节号，p. 为物理 PDF 页。
粒度描述科学记录层级，关联或定位字段来自对应节的字段定义。处理多个流水线、解、候选或历元时，请核验关联语义和实际基数。
`gaia_source.source_id` 在本发布版内标识源（§1.1，p. 12）。草案明确给出 `epoch_astrometry`, `epoch_image`, `bright_source_epoch_astrometry`, `crowded_field_epoch_astrometry` 的每源每过境行粒度（§§3.1–3.2、6.2、8.2）。
草案未为全部条目声明数据库主键。`solution_id` 表示处理溯源。主键、外键和在线可用性可在实际归档中进一步验证。DataLink 的取数与序列化说明见 [datalink.md](datalink.md)。
§15.2 原文按波长描述行，字段却声明为数组。按实际返回结构核实光谱展开方式。§18.19 和 §18.20 页码采用正文和书签。

## 1. 主源星表

| 表或产品 | 接入 | 正文 | 粒度 | 关联或定位字段 | 用途 |
|---|---|---|---|---|---|
| `gaia_source` | TAP | §1.1, p. 11 | 源 | `source_id` | 整合适用流水线的高质量天体测量、测光和其他源结果 |
| `spurious_signal` | TAP | §1.2, p. 56 | 源 | `source_id` | 扫描方向相关伪信号的统计量和模型 |

## 2. 全源星表

| 表或产品 | 接入 | 正文 | 粒度 | 关联或定位字段 | 用途 |
|---|---|---|---|---|---|
| `all_source_astrometry` | TAP | §2.1, p. 64 | 源 | `source_id` | 主天体测量流水线参数及可用的后备解 |
| `all_source_flags` | TAP | §2.2, p. 91 | 源 | `source_id` | 源级产品可用性和目录成员标志 |
| `all_source_match` | TAP | §2.3, p. 98 | 跨流水线候选匹配 | `source_id`, `sea_source_id`, `cf_source_id` | 主源与 SEA 或拥挤场源之间的匹配 |
| `all_source_photometry` | TAP | §2.4, p. 102 | 源 | `source_id` | PhotPipe 的 G、BP 和 RP 测光 |
| `all_source_rvs` | TAP | §2.5, p. 128 | 源 | `source_id` | RVS 径向速度、谱线展宽、星等和有效性 |
| `crowded_field_source_environment_match` | TAP | §2.6, p. 173 | SEA/拥挤场候选匹配 | `sea_source_id`, `cf_source_id` | 拥挤场与源环境流水线之间的候选匹配 |

## 3. 历元天体测量

| 表或产品 | 接入 | 正文 | 粒度 | 关联或定位字段 | 用途 |
|---|---|---|---|---|---|
| `epoch_astrometry` | DataLink | §3.1, p. 176 | 源×过境 | `source_id`, `transit_id` | 主流水线的逐历元天体测量 |
| `epoch_image` | DataLink | §3.2, p. 197 | 源×过境 | `source_id`, `transit_id` | 校准后的 SM/AF 图像样本、投影与标志 |

## 4. 天体物理参数

| 表或产品 | 接入 | 正文 | 粒度 | 关联或定位字段 | 用途 |
|---|---|---|---|---|---|
| `ap_chem` | TAP | §4.1, p. 219 | 源 | `source_id` | 平均 RVS 光谱推得的 GSP-Spec 化学丰度 |
| `ap_class` | TAP | §4.2, p. 261 | 源 | `source_id` | DSC、OA 和 UCA 分类结果 |
| `ap_class_ir` | TAP | §4.3, p. 270 | 源 | `source_id` | 结合外部红外测光的 DSC 分类结果 |
| `ap_emission` | TAP | §4.4, p. 277 | 源 | `source_id` | 发射线、恒星活动和吸积参数 |
| `ap_hot` | TAP | §4.5, p. 292 | 源 | `source_id` | ESP-HS 的热星参数 |
| `ap_rvs` | TAP | §4.6, p. 300 | 源 | `source_id` | 平均 RVS 光谱的 GSP-Spec 和 FLAME 参数 |
| `ap_rvs_epoch` | TAP | §4.7, p. 330 | 源×过境 | `source_id`, `transit_id` | RR Lyrae 和造父变星的逐历元 RVS 参数 |
| `ap_xp` | TAP | §4.8, p. 366 | 源 | `source_id` | 由平均 XP 光谱推得的恒星参数 |
| `ap_xp_epoch` | TAP | §4.9, p. 396 | 源×过境 | `source_id`, `transit_id` | 超冷矮星的逐历元 RP 派生参数 |
| `ap_xp_supp` | TAP | §4.10, p. 399 | 源 | `source_id` | GSP-Phot 不同恒星库的补充结果 |
| `interstellar_medium_params` | TAP | §4.11, p. 450 | 三维空间箱 | `healpix`, `lc`, `bc`, `dc` | 从叠加 RVS 光谱推得的弥散星际带参数 |
| `interstellar_medium_spectra` | TAP | §4.12, p. 458 | 三维空间箱×波长 | `healpix`, `lc`, `bc`, `dc`, `lambda` | 叠加的星际介质 RVS 光谱 |
| `mcmc_samples_gsp_phot` | DataLink | §4.13, p. 460 | 源，后验样本数组 | `source_id` | GSP-Phot 后验 MCMC 样本 |
| `oa_neuron_information` | TAP | §4.14, p. 467 | 自组织映射神经元 | `som_id`, `neuron_id` | OA 异常源自组织映射的神经元信息 |
| `oa_neuron_xp_spectra` | TAP | §4.15, p. 482 | 神经元×波长 | `som_id`, `neuron_id` | OA 神经元原型与模板 XP 光谱 |
| `total_galactic_extinction_map` | TAP | §4.16, p. 484 | HEALPix 单元 | `healpix_level`, `healpix_id` | 分层 HEALPix 银河系总消光图 |
| `total_galactic_extinction_map_opt` | TAP | §4.17, p. 487 | 选定层级的 HEALPix 单元 | `optimum_hpx_level`, `healpix_id` | 优化采样的银河系总消光图 |
| `training_sources_dsc` | TAP | §4.18, p. 490 | 源 | `source_id` | DSC 训练源及类别 |
| `training_sources_uca_oa` | TAP | §4.19, p. 492 | 源 | `source_id` | UCA 训练和 OA 模板参考源 |
| `uca_neuron_information` | TAP | §4.20, p. 493 | 自组织映射神经元 | `som_id`, `neuron_id` | UCA 自组织映射神经元信息 |
| `uca_neuron_xp_spectra` | TAP | §4.21, p. 499 | 神经元×波长 | `som_id`, `neuron_id` | UCA 神经元的原型 XP 光谱 |

## 5. 辅助观测与遥测

| 表或产品 | 接入 | 正文 | 粒度 | 关联或定位字段 | 用途 |
|---|---|---|---|---|---|
| `bam_observation` | TAP | §5.1, p. 501 | BAM 检测 | `bam_id`, `acq_time` | 基本角监测仪干涉图样与时间 |
| `commanded_scan_law` | TAP | §5.2, p. 504 | 指令扫描时刻 | `jd_time`, `obmt_time` | 两个视场的指令扫描几何 |
| `gaia_gap` | TAP | §5.3, p. 508 | 受影响的时间区间 | `start_time`, `end_time`, `processing_module` | 流水线排除的观测时段 |
| `gbot_observation` | TAP | §5.4, p. 512 | 地面观测 | `obs_time_jd`, `observatory_code`, `instrument` | 用于 Gaia 航天器轨道重建的地面观测 |
| `onboard_detection_af_xp` | TAP | §5.5, p. 515 | 星载检测 | `transit_id` | AF/XP 星载探测日志 |
| `onboard_detection_rvs` | TAP | §5.6, p. 521 | 星载观测 | `transit_id` | RVS 星载观测日志 |

## 6. 极亮星

| 表或产品 | 接入 | 正文 | 粒度 | 关联或定位字段 | 用途 |
|---|---|---|---|---|---|
| `bright_source_astrometry` | TAP | §6.1, p. 526 | 极亮源 | `source_id`, `matched_source_id` | 专用观测模式的极亮星天体测量解 |
| `bright_source_epoch_astrometry` | DataLink | §6.2, p. 542 | 源×过境 | `source_id`, `transit_id` | 极亮星的逐历元天体测量 |

## 7. 交叉匹配

| 表或产品 | 接入 | 正文 | 粒度 | 关联或定位字段 | 用途 |
|---|---|---|---|---|---|
| `catwise2020_best_neighbour` | TAP | §7.1, p. 563 | 最佳匹配 | `source_id`, `original_ext_source_id` | CatWISE2020 最佳对应 |
| `catwise2020_neighbourhood` | TAP | §7.2, p. 566 | 候选匹配 | `source_id`, `original_ext_source_id` | CatWISE2020 合格近邻 |
| `dr3_neighbourhood` | TAP | §7.3, p. 568 | 跨版本候选匹配 | `source_id`, `dr3_source_id` | E/DR3 与 DR4 候选对应 |
| `gaia_eso_survey_best_neighbour` | TAP | §7.4, p. 571 | 最佳匹配 | `source_id`, `original_ext_source_id`, `gaia_eso_survey_oid` | Gaia-ESO Survey 最佳对应 |
| `gaia_eso_survey_join` | TAP | §7.5, p. 573 | 外部源编号映射 | `original_ext_source_id`, `gaia_eso_survey_oid` | Gaia-ESO 外部原始与内部编号映射 |
| `gaia_eso_survey_neighbourhood` | TAP | §7.6, p. 574 | 候选匹配 | `source_id`, `original_ext_source_id`, `gaia_eso_survey_oid` | Gaia-ESO Survey 合格近邻 |
| `hipparcos2_best_neighbour` | TAP | §7.7, p. 576 | 最佳匹配 | `source_id`, `original_ext_source_id` | Hipparcos2 最佳对应 |
| `hipparcos2_neighbourhood` | TAP | §7.8, p. 578 | 候选匹配 | `source_id`, `original_ext_source_id` | Hipparcos2 合格近邻 |
| `panstarrs1_best_neighbour` | TAP | §7.9, p. 580 | 最佳匹配 | `source_id`, `clean_panstarrs1_oid`, `original_ext_source_id` | Pan-STARRS1 最佳对应 |
| `panstarrs1_join` | TAP | §7.10, p. 583 | 外部源编号映射 | `original_ext_source_id`, `clean_panstarrs1_oid` | Pan-STARRS1 原始与清理后编号映射 |
| `panstarrs1_neighbourhood` | TAP | §7.11, p. 584 | 候选匹配 | `source_id`, `clean_panstarrs1_oid`, `original_ext_source_id` | Pan-STARRS1 合格近邻 |
| `ravedr6_best_neighbour` | TAP | §7.12, p. 586 | 最佳匹配 | `source_id`, `original_ext_source_id`, `ravedr6_oid` | RAVE DR6 最佳对应 |
| `ravedr6_join` | TAP | §7.13, p. 588 | 外部源编号映射 | `original_ext_source_id`, `ravedr6_oid` | RAVE DR6 外部原始与内部编号映射 |
| `ravedr6_neighbourhood` | TAP | §7.14, p. 589 | 候选匹配 | `source_id`, `original_ext_source_id`, `ravedr6_oid` | RAVE DR6 合格近邻 |
| `sdssdr13_best_neighbour` | TAP | §7.15, p. 591 | 最佳匹配 | `source_id`, `clean_sdssdr13_oid`, `original_ext_source_id` | SDSS DR13 最佳对应 |
| `sdssdr13_join` | TAP | §7.16, p. 594 | 外部源编号映射 | `original_ext_source_id`, `clean_sdssdr13_oid` | SDSS DR13 原始与清理后编号映射 |
| `sdssdr13_neighbourhood` | TAP | §7.17, p. 595 | 候选匹配 | `source_id`, `clean_sdssdr13_oid`, `original_ext_source_id` | SDSS DR13 合格近邻 |
| `skymapperdr2_best_neighbour` | TAP | §7.18, p. 597 | 最佳匹配 | `source_id`, `original_ext_source_id` | SkyMapper DR2 最佳对应 |
| `skymapperdr2_join` | TAP | §7.19, p. 599 | 外部源编号映射 | `original_ext_source_id` | SkyMapper DR2 外部编号辅助表 |
| `skymapperdr2_neighbourhood` | TAP | §7.20, p. 600 | 候选匹配 | `source_id`, `original_ext_source_id` | SkyMapper DR2 合格近邻 |
| `tmass_psc_xsc_best_neighbour` | TAP | §7.21, p. 602 | 最佳匹配 | `source_id`, `original_ext_source_id`, `clean_tmass_psc_xsc_oid` | 2MASS PSC/XSC 最佳对应 |
| `tmass_psc_xsc_join` | TAP | §7.22, p. 605 | 外部编号映射 | `clean_tmass_psc_xsc_oid`, `original_psc_source_id`, `original_xsc_source_id` | 2MASS PSC/XSC 原始与清理后编号映射 |
| `tmass_psc_xsc_neighbourhood` | TAP | §7.23, p. 606 | 候选匹配 | `source_id`, `original_ext_source_id`, `clean_tmass_psc_xsc_oid` | 2MASS PSC/XSC 合格近邻 |
| `tycho2tdsc_merge_best_neighbour` | TAP | §7.24, p. 608 | 最佳匹配 | `source_id`, `original_ext_source_id`, `tycho2tdsc_merge_oid` | Tycho2/TDSC 合并表最佳对应 |
| `tycho2tdsc_merge_neighbourhood` | TAP | §7.25, p. 610 | 候选匹配 | `source_id`, `original_ext_source_id`, `tycho2tdsc_merge_oid` | Tycho2/TDSC 合并表合格近邻 |

## 8. 拥挤场

| 表或产品 | 接入 | 正文 | 粒度 | 关联或定位字段 | 用途 |
|---|---|---|---|---|---|
| `crowded_field_coverage_map` | TAP | §8.1, p. 612 | 区域×HEALPix 单元 | `region_name`, `healpix_level`, `healpix_id` | 拥挤场图像覆盖和扫描次数 |
| `crowded_field_epoch_astrometry` | DataLink | §8.2, p. 614 | 拥挤场源×过境 | `source_id`, `transit_id` | 拥挤场逐历元天体测量 |
| `crowded_field_epoch_photometry` | DataLink | §8.3, p. 630 | 拥挤场源×过境 | `source_id`, `transit_id` | 拥挤场 SM 的 G 波段光变曲线 |
| `crowded_field_image` | DataLink | §8.4, p. 634 | 图像 | `image_id`, `region_name` | 校准后的拥挤场图像 |
| `crowded_field_image_summary` | TAP | §8.5, p. 640 | 图像 | `image_id`, `region_name` | 拥挤场图像元数据与边界 |
| `crowded_field_source` | TAP | §8.6, p. 644 | 拥挤场源 | `source_id`, `region_name` | 专门的拥挤场图像流水线源目录 |

## 9. 河外源与引力透镜

| 表或产品 | 接入 | 正文 | 粒度 | 关联或定位字段 | 用途 |
|---|---|---|---|---|---|
| `galaxy_candidates` | TAP | §9.1, p. 663 | 源 | `source_id` | 星系候选的分类、形态与相关属性 |
| `galaxy_morphology_input_list` | TAP | §9.2, p. 677 | 源 | `source_id` | 星系形态分析的输入源 |
| `grav_lens_combination` | TAP | §9.3, p. 678 | 透镜系统×组合 | `lens_source_id` | 透镜多重系统的候选分量组合 |
| `grav_lens_component` | TAP | §9.4, p. 681 | 透镜分量 | `lens_source_id`, `source_id`, `component_id` | 透镜候选的各分量 |
| `grav_lens_input_list` | TAP | §9.5, p. 687 | 源×输入目录 | `source_id`, `catalogue_id` | 引力透镜筛选用输入目录关联 |
| `grav_lens_observation` | TAP | §9.6, p. 689 | 透镜分量观测 | `lens_source_id`, `source_id`, `transit_id`, `component_id`, `observation_id` | 分配给透镜分量的单次观测 |
| `grav_lens_outlier` | TAP | §9.7, p. 693 | 未分配透镜观测 | `lens_source_id`, `transit_id`, `outlier_id` | 引力透镜分析排除的观测 |
| `grav_lens_redshift` | TAP | §9.8, p. 696 | 输入源或透镜分量 | `source_id` | 透镜相关类星体与星系红移 |
| `grav_lens_xp_mean_spectrum` | DataLink | §9.9, p. 702 | 透镜分量 | `source_id` | 透镜分量的连续平均 XP 光谱 |
| `qso_candidates` | TAP | §9.10, p. 708 | 源 | `source_id` | 类星体候选与参考系来源 |
| `qso_morphology_input_list` | TAP | §9.11, p. 723 | 源×输入目录 | `source_id`, `catalogue_id` | 类星体形态分析的输入目录关联 |

## 10. 非单星

| 表或产品 | 接入 | 正文 | 粒度 | 关联或定位字段 | 用途 |
|---|---|---|---|---|---|
| `nss_acceleration_astro` | TAP | §10.1, p. 725 | 源×解类型 | `source_id`, `solution_type` | 非线性自行的天体测量加速度解 |
| `nss_epoch_flags` | DataLink | §10.2, p. 741 | 源×过境×解类型 | `source_id`, `transit_id`, `solution_type`, `source_id_secondary` | 非单星处理使用的历元观测标志 |
| `nss_masses` | TAP | §10.3, p. 744 | 源×质量估算 | `source_id`, `combination_method` | 非单星轨道推得的质量和约束 |
| `nss_multiple_orbits` | TAP | §10.4, p. 750 | 源×模型解 | `source_id`, `solution_type`, `subtype` | 多天体轨道模型 |
| `nss_multiplicity` | TAP | §10.5, p. 776 | 源，邻接列表 | `source_id` | 一个源参与的分辨双星对 |
| `nss_non_linear_spectro` | TAP | §10.6, p. 777 | 源×模型解 | `source_id`, `solution_type`, `subtype` | 有趋势项的分光双星模型 |
| `nss_resolved_pair` | TAP | §10.7, p. 788 | 源对×模型解 | `source_id`, `source_id_secondary`, `solution_type` | 物理束缚的分辨源对模型 |
| `nss_two_body_orbit` | TAP | §10.8, p. 811 | 源×模型解 | `source_id`, `solution_type`, `subtype` | 天体测量、分光、食双星及适用的联合两体轨道解 |
| `nss_vim_fl` | TAP | §10.9, p. 843 | 源×解类型 | `source_id`, `solution_type` | 变光诱发移动模型 |
| `optical_pair` | TAP | §10.10, p. 851 | 源对 | `source_id`, `source_id_secondary` | 最佳解为偶然视向重合的分辨源对 |

## 11. 测光

| 表或产品 | 接入 | 正文 | 粒度 | 关联或定位字段 | 用途 |
|---|---|---|---|---|---|
| `epoch_photometry` | DataLink | §11.1, p. 853 | 源×过境 | `source_id`, `transit_id` | G、BP、RP 的逐历元视场测光 |
| `epoch_photometry_ccd` | DataLink | §11.2, p. 863 | 源×过境，逐 CCD 数组 | `source_id`, `transit_id` | G 波段 SM 与 AF 的逐 CCD 测光 |
| `synthetic_photometry_gspc` | TAP | §11.3, p. 876 | 源 | `source_id` | 平均 BP/RP 光谱合成的测光 |

## 12. 参考系

| 表或产品 | 接入 | 正文 | 粒度 | 关联或定位字段 | 用途 |
|---|---|---|---|---|---|
| `frame_rotator_source` | TAP | §12.1, p. 886 | 源 | `source_id` | 参考系方向和自转拟合用源 |
| `gaia_crf4` | TAP | §12.2, p. 888 | 候选源 | `source_id`, `source_id_dr3` | Gaia-CRF4 成员与类别 |
| `gaia_crf4_external_names` | TAP | §12.3, p. 890 | 源×外部目录 | `source_id`, `catalogue_id`, `source_name_in_catalogue` | Gaia-CRF4 源的外部目录名称 |

## 13. 科学警报

| 表或产品 | 接入 | 正文 | 粒度 | 关联或定位字段 | 用途 |
|---|---|---|---|---|---|
| `alerts_mixedin_sourceids` | TAP | §13.1, p. 891 | 主源×混入源 | `alert_source_id`, `mixed_in_source_id` | 混合形成同一光度警报的源编号 |
| `science_alerts` | TAP | §13.2, p. 892 | 光度科学警报 | `source_id`, `transit_id`, `name` | DR4 时间段的光度科学警报 |
| `sso_alerts` | TAP | §13.3, p. 894 | 小天体警报×过境 | `alert_id`, `transit_id` | 已发布小天体警报的相关过境 |

## 14. 模拟

| 表或产品 | 接入 | 正文 | 粒度 | 关联或定位字段 | 用途 |
|---|---|---|---|---|---|
| `gaia_source_simulation` | TAP | §14.1, p. 896 | GOG 模拟源 | `source_id` | GOG 模拟观测及其误差 |
| `gum_galaxy` | TAP | §14.2, p. 902 | GUMS 模拟源 | `source_id`, `source_extended_id` | GUMS 未分辨星系模拟真值 |
| `gum_mw` | TAP | §14.3, p. 906 | GUMS 模拟源 | `source_id`, `source_extended_id` | GUMS 银河系恒星模拟真值 |
| `gum_qso` | TAP | §14.4, p. 913 | GUMS 模拟源 | `source_id`, `source_extended_id` | GUMS 类星体模拟真值 |
| `gum_sn` | TAP | §14.5, p. 917 | GUMS 模拟源 | `source_id`, `source_extended_id` | GUMS 超新星模拟真值 |

## 15. 太阳系

| 表或产品 | 接入 | 正文 | 粒度 | 关联或定位字段 | 用途 |
|---|---|---|---|---|---|
| `sso_observation` | TAP | §15.1, p. 921 | 小天体×过境×CCD 观测 | `source_id`, `transit_id`, `observation_id` | 小天体逐 CCD 观测 |
| `sso_reflectance_spectrum` | TAP | §15.2, p. 933 | 小天体光谱，波长粒度见 §15.2 | `source_id`, `wavelength` | 小行星平均 BP/RP 反射光谱 |
| `sso_source` | TAP | §15.3, p. 935 | 太阳系小天体 | `source_id`, `number_mp` | 小天体标识、轨道及属性 |
| `sso_xp_epoch_spectrum` | DataLink | §15.4, p. 943 | 小天体×过境 | `source_id`, `transit_id` | 小天体逐过境 BP/RP 光谱 |

## 16. 源环境

| 表或产品 | 接入 | 正文 | 粒度 | 关联或定位字段 | 用途 |
|---|---|---|---|---|---|
| `gaia_source_environment` | TAP | §16.1, p. 952 | 中央源附近的环境分量 | `source_id`, `parent_source_id` | 中央源附近的 SEA 检测及其测量 |
| `residual_image` | DataLink | §16.2, p. 958 | 中央源残差图像 | `source_id` | 扣除中央源后的重建图像与掩码 |

## 17. 光谱学

| 表或产品 | 接入 | 正文 | 粒度 | 关联或定位字段 | 用途 |
|---|---|---|---|---|---|
| `rvs_epoch_parameters_double` | DataLink | §17.1, p. 961 | 源×双线过境 | `source_id`, `transit_id` | 双线过境的 RV、展宽和 RVS 星等 |
| `rvs_epoch_parameters_single` | DataLink | §17.2, p. 973 | 源×单线过境 | `source_id`, `transit_id` | 单线过境的 RV、展宽和 RVS 星等 |
| `rvs_epoch_spectrum` | DataLink | §17.3, p. 992 | 源×过境 | `source_id`, `transit_id` | 按过境合成的 RVS 光谱 |
| `rvs_mean_spectrum` | DataLink | §17.4, p. 998 | 源 | `source_id` | 平均采样 RVS 光谱 |
| `rvs_transit_description` | TAP | §17.5, p. 1004 | 源×过境，逐 CCD 数组 | `source_id`, `transit_id` | RVS 逐 CCD 处理状态与时间 |
| `rvs_two_body_orbit` | TAP | §17.6, p. 1012 | 源×轨道解 | `source_id` | RVS LIA 的双星轨道解 |
| `xp_continuous_mean_spectrum` | DataLink | §17.7, p. 1016 | 源 | `source_id` | 基函数形式的平均 BP/RP 光谱 |
| `xp_epoch_crowding` | DataLink | §17.8, p. 1022 | 源×过境 | `source_id`, `transit_id` | 逐过境的 XP 拥挤与混叠信息 |
| `xp_epoch_spectrum` | DataLink | §17.9, p. 1027 | 源×过境 | `source_id`, `transit_id` | 非小天体源的逐历元 BP/RP 光谱 |
| `xp_summary` | TAP | §17.10, p. 1036 | 源 | `source_id` | 平均 BP/RP 光谱的样本筛选与辅助统计 |

## 18. 变源

| 表或产品 | 接入 | 正文 | 粒度 | 关联或定位字段 | 用途 |
|---|---|---|---|---|---|
| `vari_agn` | TAP | §18.1, p. 1041 | 源 | `source_id` | 活动星系核变源属性 |
| `vari_cepheid` | TAP | §18.2, p. 1046 | 源 | `source_id` | 造父变星周期与光变属性 |
| `vari_classifier_feature` | TAP | §18.3, p. 1069 | 源 | `source_id` | 监督分类用环境与周期特征 |
| `vari_classifier_result` | TAP | §18.4, p. 1074 | 变源×分类器 | `source_id`, `classifier_name` | 监督分类类别与概率 |
| `vari_compact_companion` | TAP | §18.5, p. 1080 | 源 | `source_id` | 光度分析的致密伴星候选 |
| `vari_eclipsing_binary` | TAP | §18.6, p. 1086 | 源 | `source_id` | 食双星光变模型 |
| `vari_epoch_flags` | DataLink | §18.7, p. 1098 | 源×过境 | `source_id`, `transit_id` | 变源分析使用各类观测的标志 |
| `vari_flaring_star` | TAP | §18.8, p. 1101 | 源 | `source_id` | 耀发星参数与光变分段 |
| `vari_gvd_classifier_feature` | TAP | §18.9, p. 1109 | 源 | `source_id` | 一般变源检测分类器的特征 |
| `vari_long_period_variable` | TAP | §18.10, p. 1114 | 源 | `source_id` | 长周期变星属性 |
| `vari_microlensing` | TAP | §18.11, p. 1122 | 源或微透镜事件 | `source_id` | 微引力透镜事件与光变模型 |
| `vari_planetary_transit` | TAP | §18.12, p. 1132 | 候选事件 | `source_id` | 行星凌星候选事件 |
| `vari_pms_oscillator` | TAP | §18.13, p. 1134 | 源 | `source_id` | 主序前振荡的频率、振幅和相位 |
| `vari_rad_vel_statistics` | TAP | §18.14, p. 1137 | 源 | `source_id` | 径向速度时间序列统计 |
| `vari_rotation_modulation` | TAP | §18.15, p. 1144 | 源 | `source_id` | 类太阳星的自转调制 |
| `vari_rrlyrae` | TAP | §18.16, p. 1159 | 源 | `source_id` | RR Lyrae 周期与光变属性 |
| `vari_short_timescale` | TAP | §18.17, p. 1180 | 源 | `source_id` | 短时标变源振幅和变差函数 |
| `vari_summary` | TAP | §18.18, p. 1182 | 源 | `source_id` | 变源历元统计及所属专类表 |
| `vari_unsupervised` | TAP | §18.19, p. 1223 | 变源×模型 | `source_id`, `model_name` | 无监督变源分类和聚类输出 |
| `vari_yso` | TAP | §18.20, p. 1225 | 源 | `source_id` | 年轻恒星体的变源属性 |
