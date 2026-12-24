# 比较法入口采集脚本（200 个）

每个入口一个薄脚本，全部调用同一个引擎 `lawlit.collect.run_cli()`。
由 `scripts/gen_collectors.py` 生成，别手改；改引擎去 `lawlit/collect.py` / `lawlit/fetcher.py`。

| 脚本 | 名称 | 状态 | 入口 |
| --- | --- | --- | --- |
| `worldlii_org.py` | WorldLII | 反爬 | https://www.worldlii.org |
| `commonlii_org.py` | CommonLII | 反爬 | https://www.commonlii.org |
| `asianlii_org.py` | AsianLII | 反爬 | https://www.asianlii.org |
| `loc_gov.py` | LOC · Guide to Law Online | 反爬 | https://www.loc.gov/law/help/guide/ |
| `nyulawglobal_org.py` | NYU GlobaLex | 可用 | https://nyulawglobal.org |
| `ials_sas_ac_uk.py` | IALS LibGuides | 反爬 | https://www.ials.sas.ac.uk |
| `app_regnet_pro.py` | Regnet（原 Global-Regulation） | 可用 | https://app.regnet.pro |
| `hudoc_echr_coe_int.py` | ECHR HUDOC | 可用 | https://hudoc.echr.coe.int |
| `courtlistener_com.py` | CourtListener | 可用 | https://www.courtlistener.com |
| `courtlistener_com_2.py` | RECAP Archive | 可用 | https://www.courtlistener.com/recap/ |
| `case_law.py` | Caselaw Access Project | 可用 | https://case.law |
| `static_case_law.py` | CAP 静态数据 | 可用 | https://static.case.law/ |
| `free_law.py` | Free Law Project | 可用 | https://free.law |
| `elegislation_gov_hk.py` | 香港电子法例 | 可用 | https://www.elegislation.gov.hk |
| `judiciary_hk.py` | 香港司法机构 · 判案书 | 需代理 | https://www.judiciary.hk/zh/judgments_legal_reference/index.html |
| `legalref_judiciary_hk.py` | 香港判例检索 | 可用 | https://legalref.judiciary.hk |
| `hklii_hk.py` | 港大 HKLII | 可用 | https://www.hklii.hk |
| `icris_cr_gov_hk.py` | 香港公司注册处查册 | 可用 | https://www.icris.cr.gov.hk |
| `io_gov_mo.py` | 澳门印务局 | 需代理 | https://www.io.gov.mo |
| `bo_dsaj_gov_mo.py` | 澳门公报 | 需代理 | https://www.bo.dsaj.gov.mo |
| `dsaj_gov_mo.py` | 澳门法务局 | 可用 | https://www.dsaj.gov.mo |
| `search_bo_dsaj_gov_mo.py` | 澳门搜法易 | 反爬 | https://search.bo.dsaj.gov.mo |
| `court_gov_mo.py` | 澳门法院 | 可用 | https://www.court.gov.mo |
| `macaolaw_gov_mo.py` | 澳门法律网 | 需代理 | https://www.macaolaw.gov.mo |
| `law_moj_gov_tw.py` | 台湾全国法规数据库 | 需代理 | https://law.moj.gov.tw |
| `law_judicial_gov_tw.py` | 台湾司法院法学资料检索 | 需代理 | https://law.judicial.gov.tw/FJUD/default.aspx |
| `lis_ly_gov_tw.py` | 台湾立法院法律系统 | 需代理 | https://lis.ly.gov.tw/lglawc/lglawc |
| `mojlaw_moj_gov_tw.py` | 台湾法务部主管法规 | 需代理 | https://mojlaw.moj.gov.tw |
| `ppg_ly_gov_tw.py` | 台湾立法院议事公报 | 需代理 | https://ppg.ly.gov.tw |
| `lawbank_com_tw.py` | 法源法律网 | 可用 | https://www.lawbank.com.tw |
| `lawplayer_com.py` | 法律人 LawPlayer | 可用 | https://lawplayer.com |
| `elaws_e_gov_go_jp.py` | e-Gov 法令检索 | 可用 | https://elaws.e-gov.go.jp/ |
| `hourei_ndl_go_jp.py` | 国立国会图书馆 法令检索 | 需代理 | https://hourei.ndl.go.jp |
| `kanpou_npb_go_jp.py` | 官报 | 可用 | https://kanpou.npb.go.jp |
| `search_npb_go_jp.py` | 官报全文检索 | 需代理 | https://search.npb.go.jp |
| `courts_go_jp.py` | 裁判所 判例检索（简易） | 可用 | https://www.courts.go.jp/app/hanrei_jp/search1 |
| `courts_go_jp_2.py` | 裁判所 判例检索（详细） | 可用 | https://www.courts.go.jp/app/hanrei_jp/search2 |
| `japaneselawtranslation_go_jp.py` | 法令英译 JLT | 可用 | https://www.japaneselawtranslation.go.jp |
| `houko_com.py` | 法库 houko.com | 需代理 | https://www.houko.com |
| `law_go_kr.py` | 国家法令信息中心 | 可用 | https://www.law.go.kr |
| `law_go_kr_2.py` | 法令英文版 | 可用 | https://www.law.go.kr/LSW/eng/engMain.do |
| `glaw_scourt_go_kr.py` | 大法院综合法律信息 | 需代理 | https://glaw.scourt.go.kr |
| `ccourt_go_kr.py` | 宪法法院 | 可用 | https://www.ccourt.go.kr |
| `eng_scourt_go_kr.py` | 法院英文判例 | 可用 | https://eng.scourt.go.kr |
| `elaw_klri_re_kr.py` | 法制处英译法规 | 可用 | https://elaw.klri.re.kr/eng_service/main.do |
| `gwanbo_go_kr.py` | 官报 | 可用 | https://gwanbo.go.kr |
| `likms_assembly_go_kr.py` | 国会议案情报 | 需代理 | https://likms.assembly.go.kr |
| `sso_agc_gov_sg.py` | Singapore Statutes Online | 可用 | https://sso.agc.gov.sg |
| `judiciary_gov_sg.py` | 司法机构 | 可用 | https://www.judiciary.gov.sg |
| `singaporelawwatch_sg.py` | Singapore Law Watch | 可用 | https://www.singaporelawwatch.sg |
| `sicc_gov_sg.py` | 国际商事法庭 SICC | 可用 | https://www.sicc.gov.sg |
| `lawnet_sg.py` | LawNet | 可用 | https://www.lawnet.sg |
| `lom_agc_gov_my.py` | Laws of Malaysia | 可用 | https://lom.agc.gov.my |
| `judgments_my.py` | 判决门户 | 可用 | https://www.judgments.my |
| `kehakiman_gov_my.py` | 法院 | 可用 | https://www.kehakiman.gov.my |
| `ejudgment_kehakiman_gov_my.py` | e-Judgment | 可用 | https://ejudgment.kehakiman.gov.my |
| `esyariah_gov_my.py` | 伊斯兰法院 | 需代理 | https://www.esyariah.gov.my |
| `malaysianbar_org_my.py` | 律师公会 | 反爬 | https://www.malaysianbar.org.my |
| `lawnet_com_my.py` | LawNet 马来西亚 | 可用 | https://www.lawnet.com.my |
| `gov_il.py` | 以色列司法部法律信息 | 反爬 | https://www.gov.il/he/departments/legal-info |
| `knesset_gov_il.py` | 以色列议会 | 需代理 | https://www.knesset.gov.il |
| `courts_gov_il.py` | 以色列法院系统 | 需代理 | https://www.courts.gov.il |
| `supremecourt_gov_il.py` | 以色列最高法院 | 需代理 | https://www.supremecourt.gov.il |
| `versa_cardozo_yu_edu.py` | VERSA 英译判决 | 可用 | https://versa.cardozo.yu.edu |
| `nevo_co_il.py` | Nevo | 可用 | https://www.nevo.co.il |
| `takdin_co_il.py` | Takdin | 反爬 | https://www.takdin.co.il |
| `mevzuat_gov_tr.py` | 土耳其 Mevzuat | 可用 | https://www.mevzuat.gov.tr |
| `anayasa_gov_tr.py` | 土耳其宪法法院 | 需代理 | https://www.anayasa.gov.tr |
| `eur_lex_europa_eu.py` | EUR-Lex | 可用 | https://eur-lex.europa.eu |
| `curia_europa_eu.py` | CURIA | 可用 | https://curia.europa.eu |
| `infocuria_curia_europa_eu.py` | INFO CURIA | 可用 | https://infocuria.curia.europa.eu |
| `e_justice_europa_eu.py` | 欧洲司法门户 e-Justice | 反爬 | https://www.e-justice.europa.eu |
| `n_lex_europa_eu.py` | N-Lex | 可用 | https://n-lex.europa.eu/n-lex/index?lang=en |
| `legislation_gov_uk.py` | legislation.gov.uk | 需代理 | https://www.legislation.gov.uk |
| `bailii_org.py` | BAILII | 可用 | https://www.bailii.org |
| `caselaw_nationalarchives_gov_uk.py` | Find Case Law | 可用 | https://caselaw.nationalarchives.gov.uk |
| `supremecourt_uk.py` | 英国最高法院 | 可用 | https://www.supremecourt.uk |
| `judiciary_uk.py` | 英国司法系统 | 可用 | https://www.judiciary.uk |
| `courts_ie.py` | 爱尔兰法院 | 可用 | https://www.courts.ie |
| `irishstatutebook_ie.py` | 爱尔兰法令书 | 需代理 | https://www.irishstatutebook.ie |
| `gesetze_im_internet_de.py` | 联邦法 gesetze-im-internet | 可用 | https://www.gesetze-im-internet.de |
| `dejure_org.py` | dejure.org | 需代理 | https://www.dejure.org |
| `openjur_de.py` | openjur.de | 可用 | https://www.openjur.de |
| `bundesverfassungsgericht_de.py` | 联邦宪法法院 | 可用 | https://www.bundesverfassungsgericht.de |
| `bundesgerichtshof_de.py` | 联邦最高法院 | 需代理 | https://www.bundesgerichtshof.de |
| `rechtsprechung_im_internet_de.py` | 各联邦法院判例平台 | 可用 | https://www.rechtsprechung-im-internet.de |
| `landesrecht_bw_de.py` | 巴登-符腾堡州法 | 可用 | https://www.landesrecht-bw.de |
| `gesetze_bayern_de.py` | 巴伐利亚州法 | 可用 | https://www.gesetze-bayern.de |
| `recht_nrw_de.py` | 北威州法 | 需代理 | https://recht.nrw.de |
| `ris_bka_gv_at.py` | 奥地利法律信息系统 RIS | 需代理 | https://www.ris.bka.gv.at |
| `fedlex_admin_ch.py` | 瑞士 FedLex | 可用 | https://www.fedlex.admin.ch |
| `bger_ch.py` | 瑞士联邦最高法院 | 可用 | https://www.bger.ch |
| `bvger_ch.py` | 瑞士联邦行政法院 | 需代理 | https://www.bvger.ch |
| `bpatger_ch.py` | 瑞士联邦专利法院 | 需代理 | https://www.bpatger.ch |
| `legifrance_gouv_fr.py` | Légifrance | 反爬 | https://www.legifrance.gouv.fr |
| `conseil_constitutionnel_fr.py` | 宪法委员会 | 可用 | https://www.conseil-constitutionnel.fr |
| `conseil_etat_fr.py` | 最高行政法院 | 可用 | https://www.conseil-etat.fr |
| `courdecassation_fr.py` | 最高法院 | 可用 | https://www.courdecassation.fr |
| `juricaf_org.py` | Juricaf | 可用 | https://juricaf.org |
| `doctrine_fr.py` | Doctrine.fr | 反爬 | https://www.doctrine.fr |
| `normattiva_it.py` | Normattiva | 可用 | https://www.normattiva.it |
| `gazzettaufficiale_it.py` | 公报 Gazzetta Ufficiale | 可用 | https://www.gazzettaufficiale.it |
| `parlamento_it.py` | 议会 | 可用 | https://www.parlamento.it |
| `cortecostituzionale_it.py` | 宪法法院 | 反爬 | https://www.cortecostituzionale.it |
| `giurcost_org.py` | giurcost.org | 可用 | https://www.giurcost.org |
| `cortedicassazione_it.py` | 最高法院 | 需代理 | https://www.cortedicassazione.it |
| `italgiure_giustizia_it.py` | Italgiure | 需代理 | https://italgiure.giustizia.it |
| `infoleges_it.py` | InfoLeges | 可用 | https://www.infoleges.it |
| `boe_es.py` | 西班牙 BOE | 可用 | https://www.boe.es |
| `poderjudicial_es.py` | 西班牙 CENDOJ 判例检索 | 可用 | https://www.poderjudicial.es/search/ |
| `tribunalconstitucional_es.py` | 西班牙宪法法院 | 需代理 | https://www.tribunalconstitucional.es |
| `diariodarepublica_pt.py` | 葡萄牙共和国公报 | 反爬 | https://diariodarepublica.pt |
| `dgsi_pt.py` | 葡萄牙 DGSI | 需代理 | https://www.dgsi.pt |
| `jurisprudencia_csm_org_pt.py` | 葡萄牙 CSM 判例 | 需代理 | https://jurisprudencia.csm.org.pt |
| `tribunalconstitucional_pt.py` | 葡萄牙宪法法院 | 可用 | https://www.tribunalconstitucional.pt |
| `wetten_overheid_nl.py` | 荷兰 Wetten | 可用 | https://wetten.overheid.nl |
| `rechtspraak_nl.py` | 荷兰 Rechtspraak | 可用 | https://www.rechtspraak.nl |
| `uitspraken_rechtspraak_nl.py` | 荷兰判决检索 | 可用 | https://uitspraken.rechtspraak.nl |
| `data_rechtspraak_nl.py` | 荷兰开放数据 | 可用 | https://data.rechtspraak.nl |
| `ejustice_just_fgov_be.py` | 比利时公报与立法 | 需代理 | https://www.ejustice.just.fgov.be |
| `juportal_be.py` | 比利时 Juportal | 需代理 | https://www.juportal.be |
| `const_court_be.py` | 比利时宪法法院 | 需代理 | https://www.const-court.be |
| `raadvst_consetat_be.py` | 比利时国务委员会 | 可用 | https://www.raadvst-consetat.be |
| `riksdagen_se.py` | 瑞典议会 | 已迁移 | https://www.riksdagen.se |
| `regeringen_se.py` | 瑞典政府 | 可用 | https://www.regeringen.se |
| `domstolsverket_se.py` | 瑞典法院管理局 | 可用 | https://www.domstolsverket.se |
| `hogstadomstolen_se.py` | 瑞典最高法院 | 可用 | https://www.hogstadomstolen.se |
| `lagradet_se.py` | 瑞典法律委员会 | 可用 | https://www.lagradet.se |
| `lovdata_no.py` | 挪威 Lovdata | 可用 | https://www.lovdata.no |
| `domstol_no.py` | 挪威法院 | 需代理 | https://www.domstol.no |
| `hoyesterett_no.py` | 挪威最高法院 | 需代理 | https://www.hoyesterett.no |
| `finlex_fi.py` | 芬兰 Finlex | 可用 | https://www.finlex.fi |
| `eduskunta_fi.py` | 芬兰议会 | 可用 | https://www.eduskunta.fi |
| `korkeinoikeus_fi.py` | 芬兰最高法院 | 可用 | https://korkeinoikeus.fi |
| `retsinformation_dk.py` | 丹麦法律公报 | 反爬 | https://www.retsinformation.dk |
| `uscode_house_gov.py` | 美国法典 | 可用 | https://uscode.house.gov/browse.html |
| `congress_gov.py` | 国会立法 | 反爬 | https://www.congress.gov |
| `ecfr_gov.py` | 联邦法规汇编 eCFR | 可用 | https://www.ecfr.gov |
| `govinfo_gov.py` | 政府出版局 | 可用 | https://www.govinfo.gov |
| `supremecourt_gov.py` | 最高法院意见 | 反爬 | https://www.supremecourt.gov/opinions/slipopinion |
| `uscourts_gov.py` | 联邦法院系统 | 可用 | https://www.uscourts.gov |
| `pacer_uscourts_gov.py` | PACER | 可用 | https://pacer.uscourts.gov |
| `courtlistener_com_3.py` | CourtListener | 可用 | https://www.courtlistener.com |
| `law_cornell_edu.py` | Cornell LII | 可用 | https://www.law.cornell.edu |
| `law_justia_com.py` | Justia 判例 | 反爬 | https://law.justia.com/cases/ |
| `caselaw_findlaw_com.py` | FindLaw Caselaw | 反爬 | https://caselaw.findlaw.com |
| `openstates_org.py` | Open States | 可用 | https://openstates.org |
| `legiscan_com.py` | LegiScan | 反爬 | https://legiscan.com |
| `judyrecords_com.py` | judyrecords | 可用 | https://www.judyrecords.com |
| `leginfo_legislature_ca_gov.py` | 加州立法 | 反爬 | https://leginfo.legislature.ca.gov |
| `nysenate_gov.py` | 纽约州立法 | 反爬 | https://www.nysenate.gov/legislation |
| `capitol_texas_gov.py` | 德州立法 | 可用 | https://capitol.texas.gov |
| `delcode_delaware_gov.py` | 特拉华州法 | 可用 | https://delcode.delaware.gov |
| `leg_state_fl_us.py` | 佛罗里达州立法 | 需代理 | https://www.leg.state.fl.us |
| `courts_ca_gov.py` | 加州法院意见 | 反爬 | https://www.courts.ca.gov/opinions.htm |
| `ww2_nycourts_gov.py` | 纽约法院 | 需代理 | https://ww2.nycourts.gov/ |
| `courts_delaware_gov.py` | 特拉华法院意见 | 可用 | https://courts.delaware.gov/opinions |
| `ncsl_org.py` | NCSL | 反爬 | https://www.ncsl.org |
| `scholar_google_com.py` | Google Scholar 判例 | 需代理 | https://scholar.google.com/scholar?as_sdt=4 |
| `casetext_com.py` | Casetext | 反爬 | https://casetext.com |
| `laws_lois_justice_gc_ca.py` | 联邦法 Justice Laws | 需代理 | https://laws-lois.justice.gc.ca |
| `canlii_org.py` | CanLII | 反爬 | https://www.canlii.org |
| `canlii_net.py` | CanLII 备用域 | 反爬 | https://www.canlii.net |
| `scc_csc_ca.py` | 最高法院 | 可用 | https://www.scc-csc.ca |
| `scc_csc_lexum_com.py` | 最高法院判例库 | 可用 | https://scc-csc.lexum.com |
| `ontario_ca.py` | 安大略法 | 需代理 | https://www.ontario.ca/laws |
| `bclaws_gov_bc_ca.py` | 不列颠哥伦比亚法 | 可用 | https://www.bclaws.gov.bc.ca |
| `diputados_gob_mx.py` | 众议院 立法 | 需代理 | https://www.diputados.gob.mx |
| `scjn_gob_mx.py` | 最高法院 SCJN | 反爬 | https://www.scjn.gob.mx |
| `portal_stf_jus_br.py` | 联邦最高法院 STF | 反爬 | https://portal.stf.jus.br |
| `stj_jus_br.py` | 高等法院 STJ | 反爬 | https://www.stj.jus.br |
| `planalto_gov_br.py` | 立法门户 Planalto | 可用 | https://www.planalto.gov.br |
| `lexml_gov_br.py` | LexML | 需代理 | https://www.lexml.gov.br |
| `saij_gob_ar.py` | SAIJ 法律信息系统 | 需代理 | https://www.saij.gob.ar |
| `servicios_infoleg_gob_ar.py` | InfoLEG | 反爬 | https://servicios.infoleg.gob.ar |
| `csjn_gov_ar.py` | 最高法院 | 需代理 | https://www.csjn.gov.ar |
| `bcn_cl.py` | BCN 国家法律库 | 需代理 | https://www.bcn.cl/leychile/ |
| `poderjudicial_cl.py` | 司法机构 | 需代理 | https://www.poderjudicial.cl |
| `corteconstitucional_gov_co.py` | 哥伦比亚宪法法院 | 反爬 | https://www.corteconstitucional.gov.co |
| `spij_minjus_gob_pe.py` | 秘鲁 SPIJ | 需代理 | https://spij.minjus.gob.pe |
| `legislation_gov_au.py` | 联邦法 legislation.gov.au | 可用 | https://www.legislation.gov.au |
| `austlii_edu_au.py` | AustLII | 反爬 | https://www.austlii.edu.au |
| `www5_austlii_edu_au.py` | AustLII 镜像 | 反爬 | https://www5.austlii.edu.au |
| `hcourt_gov_au.py` | 高等法院 | 需代理 | https://www.hcourt.gov.au |
| `legislation_nsw_gov_au.py` | 新南威尔士立法 | 反爬 | https://legislation.nsw.gov.au |
| `legislation_vic_gov_au.py` | 维多利亚立法 | 可用 | https://www.legislation.vic.gov.au |
| `legislation_govt_nz.py` | 立法 legislation.govt.nz | 可用 | https://www.legislation.govt.nz |
| `nzlii_org.py` | NZLII | 反爬 | https://www.nzlii.org |
| `courtsofnz_govt_nz.py` | 法院 | 可用 | https://www.courtsofnz.govt.nz/ |
| `lawreports_nz.py` | NZ Law Reports | 可用 | https://www.lawreports.nz |
| `courtsofnz_govt_nz_2.py` | 最高法院 | 可用 | https://www.courtsofnz.govt.nz/ |
| `saflii_org.py` | SAFLII | 反爬 | https://www.saflii.org |
| `concourt_org_za.py` | 宪法法院 | 可用 | https://www.concourt.org.za |
| `judiciary_org_za.py` | 最高法院上诉庭 | 可用 | https://www.judiciary.org.za |
| `kenyalaw_org.py` | 肯尼亚 Kenya Law | 可用 | https://kenyalaw.org |
| `judiciary_go_ke.py` | 肯尼亚司法机构 | 可用 | https://www.judiciary.go.ke |
| `nigerialii_org.py` | 尼日利亚 NigeriaLII | 可用 | https://nigerialii.org |
| `ghalii_org.py` | 加纳 GhaLII | 可用 | https://ghalii.org |
| `au_int.py` | 非洲联盟 | 可用 | https://au.int |
| `african_court_org.py` | 非洲人权法院 | 可用 | https://www.african-court.org |
