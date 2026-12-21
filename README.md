<div align="center">

# ElmasCore - Data Science & Quantitative Intelligence Hub
### Banque, Marchés, Assurance, Santé, Industrie, Environnement, Client et Data Engineering

<br/>

![Python](https://img.shields.io/badge/Python-3.10+-3776AB?style=flat-square&logo=python&logoColor=white)
![Git Submodules](https://img.shields.io/badge/Git-68%20Submodules%20Hub-F05032?style=flat-square&logo=git&logoColor=white)
![Architectural Charter](https://img.shields.io/badge/Architecture-ElmasCore%20Charter-blue?style=flat-square)
![Status](https://img.shields.io/badge/Status-68%20Active%20Systems-6366F1?style=flat-square)
![License](https://img.shields.io/badge/License-MIT-22C55E?style=flat-square)

<br/>

**"From Data to Systems"**  
Un hub de **68 systèmes** de data science appliquée et d'ingénierie de données, chacun dans son propre dépôt Git (sous-module), avec ses tests, son notebook de reproduction et ses figures. Les projets sont rangés en neuf domaines : banque et conformité, marchés et macroéconomie, assurance, santé, industrie et énergie, environnement et mobilité, client et société, data engineering, et data science sur les entrepôts construits par le hub.

</div>

<br/>

<table align="center">
<tr>
<td align="center"><h2>68</h2><sub>systèmes, 9 domaines</sub></td>
<td align="center"><h2>40,000,000+</h2><sub>observations auditées</sub></td>
<td align="center"><h2>0.95331</h2><sub>PCCF, Kaggle public (#26, top 2 %)</sub></td>
<td align="center"><h2>99.89 %</h2><sub>ATMLO, disponibilité de 111 DAB</sub></td>
<td align="center"><h2>137.8 %</h2><sub>MTPLP, S/P de l'assureur GLM antisélectionné</sub></td>
</tr>
<tr>
<td align="center"><h2>85.3 → 52.4 %</h2><sub>OBSYN, exactitude toutes lignes vs lignes réelles</sub></td>
<td align="center"><h2>119 vs 121</h2><sub>CRVAN, assurés trouvés vs gagnant de 2000</sub></td>
<td align="center"><h2>+28 %</h2><sub>HHPWR, gain sur « comme la semaine dernière »</sub></td>
<td align="center"><h2>0.738 = 0.738</h2><sub>NWSPP, AUC aléatoire vs chronologique</sub></td>
<td align="center"><h2>0.028 pp</h2><sub>EUSTX, écart UE27 reconstruite vs publiée</sub></td>
</tr>
</table>

---

## Table des Matières

1. [Vue d'Ensemble & Vision Architecturale](#vue-densemble--vision-architecturale)
2. [Catalogue par Domaine](#catalogue-par-domaine)
3. [Cartographie du Hub](#cartographie-du-hub)
4. [Monographies par Domaine](#monographies-par-domaine)
   - [Banque, Crédit & Conformité (1-12)](#banque-crédit--conformité-1-12)
   - [Marchés, ALM & Macroéconomie (13-22)](#marchés-alm--macroéconomie-13-22)
   - [Assurance & Actuariat (23-26)](#assurance--actuariat-23-26)
   - [Santé & Capteurs Humains (27-33)](#santé--capteurs-humains-27-33)
   - [Industrie, Énergie & Matériaux (34-43)](#industrie-énergie--matériaux-34-43)
   - [Environnement, Territoire & Mobilité (44-48)](#environnement-territoire--mobilité-44-48)
   - [Client, Commerce & Société (49-58)](#client-commerce--société-49-58)
   - [Business Intelligence & Data Engineering (59-65)](#business-intelligence--data-engineering-59-65)
   - [De l'Entrepôt au Modèle : Data Science sur les Produits BI (66-68)](#de-lentrepôt-au-modèle--data-science-sur-les-produits-bi-66-68)
5. [Protocole de Gouvernance & Synchronisation Multi-Dépôts](#protocole-de-gouvernance--synchronisation-multi-dépôts)
6. [Clonage & Reproduction Intégrale](#clonage--reproduction-intégrale)
7. [La Charte de Développement ElmasCore](#la-charte-de-développement-elmascore)
8. [Auteur & Contact](#auteur--contact)

---

## Vue d'Ensemble & Vision Architecturale

Le dépôt `DataScience/` n'est pas un catalogue hétérogène de scripts expérimentaux. Il s'agit d'un **hub industriel de sous-modules Git**, conçu pour prouver qu'une ingénierie de données rigoureuse dépasse systématiquement l'empilement aveugle de modèles :

- **Chaque sous-système est un dépôt autonome et indépendant** : disposant de sa propre suite de tests automatisée (`pytest`), de sa monographie interactive Jupyter (`notebooks/`), de figures haute résolution (300 DPI) et de dashboards HTML5 Plotly autonomes sans dépendance serveur.
- **Rigueur méthodologique non négociable ([ELMAS.md](./ELMAS.md))** : fonctions pures déterministes, zéro variable globale mutable, clauses de garde limitées à 3 niveaux d'indentation, dataclasses immuables et zéro fuite de données (*zero data leakage*).
- **Conclusions scientifiques explicites et quantifiées** : chaque étude ne se contente pas d'aligner des scores algorithmiques ; elle commence par une problématique théorique ou opérationnelle précise et aboutit à une **conclusion scientifique formelle** démontrée par les données.

---

## Catalogue par Domaine

Les 68 systèmes sont rangés en neuf domaines. Chaque ligne renvoie à sa monographie dans ce document et à son dépôt.

### Banque, Crédit & Conformité

Octroi, défaut, recouvrement, fraude, lutte anti-blanchiment, rétention, ventes croisées et trésorerie.

| # | Projet | Domaine d'application | Données | Modèles / Outils | Résultat clé | Conclusion |
|---:|---|---|---|---|---|---|
| 1 | [**CCARP**](#1-ccarp---credit-card-approval-risk--expected-profit-optimization) | Scoring Crédit | 17 220 dossiers (multi-tables) | CatBoost + Platt + GroupKFold | **0.9267 AUC · 2.94 M€ Profit** | Le fenêtrage `t_obs = -12` et le groupement multi-ID éliminent la fuite (0.9988 → 0.9267) et optimisent le profit net. |
| 2 | [**CRDPD**](#2-crdpd---probability-of-default-scorecard--ifrs-9-staging-home-credit-307k-applicants) | Risque Crédit / IFRS 9 | 307 511 dossiers + 17.0M lignes | Scorecard WoE + LightGBM isotone | **0.518 Gini · Stage 2 ×2.29** | La scorecard explicable ne cède que 0.04 de Gini au ML ; le Stage 2 concentre un risque ×2.29 mais ne signale que 10.7 % des défauts futurs. |
| 3 | [**LGDIF**](#3-lgdif---loss-given-default--ifrs-9-recovery-intelligence-lendingclub) | Risque Crédit / IFRS 9 | 5 627 prêts en défaut (LC) | ZOIB + Two-Stage Hurdle + Vasicek | **0.0649 MAE · +77.0% ECL Shock** | ZOIB capture le pic bimodal à LGD=1 (39.99 % vs 0.06 % OLS) ; un choc récessif +450 bps accroît les provisions IFRS 9 de +77 %. |
| 4 | [**CBKEW**](#4-cbkew---corporate-bankruptcy-early-warning-altman-z-vs-ml-1-5-years-ahead-polish-companies-43k) | Risque Crédit Entreprises | 43 004 bilans × 64 ratios (5 horizons) | Altman Z' vs Logistique vs LightGBM + hot-deck | **0.961 AUC 1 an · 86 % vs 46 % captés** | LightGBM double la capture de la zone de détresse d'Altman ; à 5 ans, une part du signal vient des ratios non déclarés (PR-AUC 0.77 → 0.53 sans eux). |
| 5 | [**PCCF**](#5-pccf---predicting-credit-card-fraud-kaggle-s6e11) | Détection de Fraude | 1 000 000 transactions | Spline-GLM + GBDT + Nelder-Mead | **0.95331 ROC-AUC** (#26 Top 2.0%) | Les générateurs CTGAN laissent une empreinte décimale exploitable ; l'assemblage multi-familles bat tout modèle unitaire. |
| 6 | [**CRDFX**](#6-crdfx---card-fraud-sequences-leakage-audit--cost-sensitive-alerting-ieee-cis-590k) | Fraude Carte / Alerting | 590 540 transactions (IEEE-CIS) | LightGBM OOT + rejeu live | **0.537 PR-AUC · 72.7% $ stoppés** | Les agrégats « full-history » gagnants de Kaggle perdent leur avantage une fois rejoués en temps réel ; le seuil économique stoppe 72.7 % des montants fraudés. |
| 7 | [**AMLGM**](#7-amlgm---anti-money-laundering-graph--motif-intelligence-ibm-aml-hi-small) | Conformité LCB-FT / AML | 5 078 345 virements (IBM AML) | GraphSAGE Causal + Motifs | **0.7848 Circuit PR-AUC · -92.0% FAR** | Les motifs topologiques causaux et GraphSAGE réduisent jusqu'à 92 % les fausses alertes conformité sur circuits complets hors-temps. |
| 8 | [**BCCRI**](#8-bccri---bank-customer-churn--retention-roi-intelligence) | Rétention & CLV | 10 000 clients bancaires | CatBoost + SHAP + Net EV | **0.8694 AUC · +460 k€ (342% ROI)** | Purger `Complain` (r=0.9957) et cibler par Net EV surpasse le classement par risque brut de +19 929 €. |
| 9 | [**BNBOR**](#9-bnbor---banking-next-best-offer--cross-sell-ranking-santander-24-products) | Retail / Cross-Sell | 13 647 309 lignes (Santander) | LambdaRank + Markov + ALS | **0.8309 MAP@7 · +66.2 K€ Swing** | LambdaRank hybride surclasse ALS pur (0.8309 vs 0.1186) ; le cap anti-spam Top 10 % double la conversion et rend la campagne rentable. |
| 10 | [**BKMTL**](#10-bkmtl---bank-telemarketing-call-duration-leakage-time-drift-and-campaign-economics-uci-bank-marketing-2008-2010) | Marketing Bancaire | 41 176 appels (UCI Bank Marketing 2008-2010) | Logistique vs LightGBM, CV mélangée vs réestimation mensuelle | **AUC 0.95 avec fuite → 0.74 en temps réel** | La durée d'appel et le mélange des mois gonflent les scores ; le modèle honnête rapporte moins (160 782 €) qu'appeler tout le monde (166 536 €) quand la conversion est forte. |
| 11 | [**TLMKT**](#11-tlmkt---bank-telemarketing-call-duration-leakage-the-2009-market-shift-and-who-to-call-next-41-188-calls) | Marketing Bancaire | 41 188 appels (2008-2010) | Logistique vs LightGBM, 3 jeux de variables | **AUC 0.951 → 0.722** | La durée d'appel n'existe qu'après l'appel et 2009 change le marché ; avant l'appel, le top 20 % touche 41 % des souscripteurs (1.9 appel par souscription). |
| 12 | [**ATMLO**](#12-atmlo---atm-cash-liquidity--replenishment-optimization-nn5-111-uk-atms) | Trésorerie / Réseau DAB | 111 DAB × 791 jours (NN5 UK) | MinT-Shrink / Bottom-Up + (s, S) | **18.52% wMAPE · 99.89% SLA** | La réconciliation exacte (0.0000) + Newsvendor (s, S) divise par deux le coût d'immobilisation de cash (-50.7 %) à 99.89 % de disponibilité. |

### Marchés, ALM & Macroéconomie

Risque de marché, taux, dépôts, stress-tests bancaires, portefeuilles et prévision macroéconomique.

| # | Projet | Domaine d'application | Données | Modèles / Outils | Résultat clé | Conclusion |
|---:|---|---|---|---|---|---|
| 13 | [**MRVAR**](#13-mrvar---market-risk-vares--basel-frtb-backtesting-multi-asset-book-2003-2025) | Risque de Marché / FRTB | 5 748 jours × 8 actifs | HS, BRW, EWMA, GARCH-t, FHS | **0% zone rouge · -10.1% capital** | Pondérer les jours récents (BRW) évite la zone rouge Bâle et réduit le capital de 10.1 % ; aucun modèle ne passe le test d'indépendance des exceptions. |
| 14 | [**YCFMD**](#14-ycfmd---yield-curve-factor-modelling-forecasting--irrbb-gap-analysis-us-treasury-2001-2025) | Taux & IRRBB | 293 courbes × 11 maturités | NSS + Diebold-Li / VAR(1) + BCBS 368 | **3.3 bps NSS · -19.9% vs -14.3% T1** | La marche aléatoire bat Diebold-Li ; à bilan identique, +200 bps franchit le seuil de 15 % du Tier 1 à taux nuls (2021) mais pas en 2025. |
| 15 | [**DEPRN**](#15-deprn---deposit-runoff--non-maturity-deposit-behavioural-modelling-fdic-4912-banks--fred) | ALM / Dépôts NMD | 109 127 bilans (4 912 banques) | Bêtas de cycle + LightGBM OOT | **β 0.441 · Fuite ×3.1 (2023)** | Les banques n'ont reversé que 44 % des hausses de la Fed ; les déposants non assurés ont triplé le taux de fuite en 2023Q1. |
| 16 | [**BSSTE**](#16-bsste---banking-systemic-stress-testing--insolvency-early-warning-fdic--fred) | ALM & Risque Systémique | 5 284 Call Reports + 588 faillites | VAR(4) IRF + CAMELS + IRRBB | **0.8603 EWS AUC · SVB -0.81% T1** | Le stress-test +300 bps sur bilans 2022Q4 chiffre $573.9B de pertes MTM et identifie l'insolvabilité de SVB un trimestre avant sa chute. |
| 17 | [**PTFOS**](#17-ptfos---out-of-sample-portfolio-construction-optimizers-vs-1n-49-us-industries-1969-2026) | Gestion de Portefeuille | 49 secteurs × 687 mois (Ken French) | 1/N, GMV Ledoit-Wolf, ERC, HRP | **Sharpe 0.590 vs 0.544 (p = 0.60)** | Aucun optimiseur ne bat 1/N de façon significative après coûts ; la variance minimale long-only réduit le drawdown de 14 points par simple exposition factorielle. |
| 18 | [**EQPRD**](#18-eqprd---predicting-the-us-equity-premium-out-of-sample-goyal-welch-predictors-combinations-and-machine-learning-1965-2023) | Allocation d'Actifs | 11 prédicteurs × 706 mois (1965-2023) | OLS univariées, combinaison, ridge, forêt aléatoire | **R² 0.60 % (Clark-West p = 0.005) · +94 bps/an** | Goyal-Welch tiennent : la flexibilité dégrade (régression complète -4.77 %) ; la moyenne des prévisions bat la référence et la prévisibilité vit dans les récessions. |
| 19 | [**INFMD**](#19-infmd---us-inflation-forecasting-random-forest-vs-shrinkage-vs-random-walk-fred-md-1959-2025) | Prévision Macroéconomique | 126 séries FRED-MD × 1959-2025 (1 694 prévisions) | Marche aléatoire vs AR, facteurs, Ridge, LASSO, forêt aléatoire | **RMSE 0.84 × marche aléatoire à 12 mois (p = 0.044)** | Seule la forêt bat la règle naïve à tous les horizons ; aucun modèle n'a anticipé le choc 2021-2022 (1.4 à 2.1 points sous l'inflation réalisée). |
| 20 | [**RCPRB**](#20-rcprb---us-recession-probabilities-in-pseudo-real-time-yield-curve-probit-vs-logit-and-lightgbm-1980-2026) | Cycle Économique | 9 séries FRED × 800 mois (562 prévisions) | Probit courbe des taux, probit financier, logit, LightGBM | **AUC 0.92 à 3 mois · 0.78 à 12 mois** | Le modèle riche gagne à court terme, la courbe des taux à 12 mois ; son signal le plus fort (73 % en 2023) a été sa seule fausse alerte. |
| 21 | [**GCMDL**](#21-gcmdl---global-crypto-market-dynamics--liquidity-2026) | Microstructure Crypto | 1 000 crypto-actifs | Soft-Voting GBDT + Youden | **0.847 Tail-Risk AUC** | La moitié des 1 000 actifs a perdu plus de 85 % depuis son sommet ; sans les variables qui définissent les cibles, la liquidité reste difficile à prédire. |
| 22 | [**FINSG**](#22-finsg---financial-narrative--systemic-graph-intelligence) | NLP & Risque Systémique | 501j · 240 dépêches · 12 titres | Scorer Lexical + Graphe Temporel | **0.6250 ROC-AUC · 0.6571 Macro-F1** | La propagation sur graphe pré-cutoff capture la contagion sectorielle sans fuite temporelle. |

### Assurance & Actuariat

Tarification, provisionnement et assurance paramétrique.

| # | Projet | Domaine d'application | Données | Modèles / Outils | Résultat clé | Conclusion |
|---:|---|---|---|---|---|---|
| 23 | [**MTPLP**](#23-mtplp---motor-tpl-pricing-glm-vs-lightgbm-tariffs--adverse-selection-fremtpl2-678k-policies) | Tarification Assurance Auto | 668 896 polices (freMTPL2) | GLM Poisson/Gamma vs LightGBM + Tweedie | **Gini 0.296 → 0.328 · S/P 137.8 %** | Le risque se lit dans la fréquence, pas le montant ; face à un tarif LightGBM, l'assureur GLM attire les risques sous-tarifés et finit à 137.8 % de S/P. |
| 24 | [**LRSCP**](#24-lrscp---loss-reserving-on-cas-schedule-p-chain-ladder-mack-odp-bootstrap-and-lightgbm-vs-booked-reserves-374-triangles) | Provisionnement IARD | 374 triangles Schedule P × 6 branches (779 compagnies) | Chain-ladder, Cape Cod, Mack, bootstrap ODP, LightGBM mutualisé | **21.6 % erreur médiane · 66.8 % couverture à 90 %** | Les charges déclarées battent les paiements (57.8 % des triangles) ; les fourchettes Mack et ODP sont trop étroites et les provisions de 1997 redondantes de +8.7 %. |
| 25 | [**AGCRS**](#25-agcrs---global-agricultural-yield-climate-shocks--parametric-crop-insurance) | Agronomie & Climat | 13 130 panel unique (101 pays) | Ridge FE + Conformal Adaptatif | **0.9658 R² · 89.77% PICP** | Dédupliquer -53.51 % révèle la vraie résilience ; Sorgho & Maïs subissent le choc sécheresse (-6.3 % à -7.4 %) et l'Afrique un risque FN de 7.80 %. |
| 26 | [**CRVAN**](#26-crvan---coil-2000-caravan-insurance-challenge-replayed-with-bootstrap-intervals-5-822--4-000-customers) | Marketing Assurance / Ciblage | 5 822 + 4 000 clients (CoIL 2000) | Règle à 2 variables, Bayes naïf, logistique, LightGBM, bootstrap | **119 assurés sur 800 (gagnant : 121)** | Un modèle moderne atterrit au niveau du gagnant de 2000 ; l'écart entre bons modèles reste dans le bruit (90 % : 104 à 138). |

### Santé & Capteurs Humains

Imagerie, épidémiologie, réadmissions, télésurveillance et capteurs portés.

| # | Projet | Domaine d'application | Données | Modèles / Outils | Résultat clé | Conclusion |
|---:|---|---|---|---|---|---|
| 27 | [**Pneumonia**](#27-pneumonia---pediatric-chest-radiography-deep-diagnostic-system) | IA Clinique Pédiatrique | 5 856 radiographies | ResNet-18 + Tête MLP + Youden | **99.23% Sensibilité** (390 cas) | La perte asymétrique garantit zéro omission virale (100%) ; Grad-CAM valide les foyers de condensation anatomiques. |
| 28 | [**CHDCF**](#28-chdcf---clinical-heart-disease-calibration--fairness-cdc-brfss-2022) | Épidémiologie Cardiaque | 246 022 adultes (BRFSS) | LightGBM + Isotonic + SHAP | **0.8861 AUC · 0.00017 ECE** | La calibration isotonique au seuil 0.0909 triple la sensibilité clinique (68.60 %) tout en auditant les proxys et l'équité. |
| 29 | [**HREOP**](#29-hreop---hospital-30-day-readmission--clinical-triage-optimization-130-us-hospitals) | Clinique & Triage HRRP | 99 343 séjours (69 990 patients) | LightGBM Patient GroupKFold | **0.6787 AUC · +$4.42M HRRP** | Purger décès/hospice et grouper par patient élimine 41.57 % de fuite ; le Top 15 % maximise l'économie nette. |
| 30 | [**PKTLM**](#30-pktlm---parkinsons-telemonitoring-patient-leakage-unseen-patient-error-and-within-patient-tracking-5-875-recordings) | Santé Connectée / Neurologie | 5 875 enregistrements (42 patients) | Moyenne, ridge, LightGBM, CV par patient | **R² 0.89 → -0.57** | Le score publié reconnaît le patient ; sur un patient inédit, la voix ne bat pas la moyenne et ne suit pas son évolution (r 0.02). |
| 31 | [**HARSM**](#31-harsm---smartphone-activity-recognition-shuffled-windows-vs-people-the-model-has-never-seen-10-299-windows-30-volunteers) | Santé connectée / Capteurs portés | 10 299 fenêtres (30 volontaires) | Logistique vs LightGBM, CV par personne | **Exactitude 99.2 % → 95.4 %** | Mélanger les fenêtres cache 5/6 des erreurs ; sur une personne inédite la logistique gagne, et assis/debout reste la faiblesse. |
| 32 | [**ISML**](#32-isml---impact-of-social-media-on-life-architecture-tri-cohortes--6-532-sujets-sur-113-pays) | Chronobiologie & Dépression | 6 532 sujets (113 pays) | GBDT Pondéré + Youden + OLS | **0.9962 Dépression AUC / 98.69% Acc** (données simulées) | Les étiquettes suivent quelques seuils : le stress perçu seul donne 92 % d'exactitude. Les scores mesurent la règle qui a généré les données. |
| 33 | [**OBSYN**](#33-obsyn---obesity-levels-survey-separating-515-real-answers-from-1-596-synthetic-rows-uci-544) | Santé publique / Données synthétiques | 2 111 lignes, dont 515 réelles (24.4 %) | Logistique vs LightGBM, 4 validations, détecteur de lignes synthétiques | **Exactitude 85.3 % → 52.4 %** | 76 % des lignes sont générées par SMOTE ; sur les seules lignes réelles, les habitudes de vie battent à peine la classe majoritaire (55.7 %). |

### Industrie, Énergie & Matériaux

Maintenance, émissions, prix de l'électricité, bâtiments, matériaux, qualité et cybersécurité industrielle.

| # | Projet | Domaine d'application | Données | Modèles / Outils | Résultat clé | Conclusion |
|---:|---|---|---|---|---|---|
| 34 | [**CBMX**](#34-cbmx---condition-based-maintenance--survival-intelligence) | Survie & Maintenance | 200 moteurs (NASA FD001) | LightGBM GroupKFold + KM | **18.31 RMSE · 10.05 NASA Score** | La maintenance optimisée au seuil 0.90 réduit le coût attendu à 810 €/unité. |
| 35 | [**GTNOX**](#35-gtnox---a-nox-soft-sensor-for-a-gas-turbine-tested-on-later-years-36-733-hours-2011-2015) | Industrie / Émissions | 36 733 heures (turbine à gaz, 2011-2015) | Ridge vs LightGBM, recalibrage hebdomadaire | **MAE NOx 2.97 → 9.16 → 4.90 mg/m³** | Le mélange des heures flatte le modèle par trois ; l'usine change en 2014, et seul un recalage régulier sur une mesure réelle tient la précision. |
| 36 | [**ERGF**](#36-ergf---european-renewable-grid--price-forecasting) | Énergie & Prix Spot | 8 784 heures (DE-LU 2024) | DML Merit-Order + Conformal | **`-3.176 €/GW` · 90.88% PICP** | Chaque GW renouvelable comprime causalement le prix spot ; 457 h de prix négatifs observées. |
| 37 | [**ENAPL**](#37-enapl---appliance-energy-random-vs-forward-split-a-built-in-random-feature-and-skill-over-persistence-19-735-readings) | Énergie / Bâtiment | 19 735 relevés de 10 min (137 jours) | Persistance, veille, LightGBM capteurs vs historique | **+17 % sur la persistance à 1 h (chronologique)** | Les capteurs seuls passent de +40 % à -34 % quand on teste dans le futur ; la colonne aléatoire finit dernière, seul l'historique de charge prévoit. |
| 38 | [**OCCDT**](#38-occdt---room-occupancy-the-light-sensor-week-to-week-drift-and-why-shuffled-folds-lie-20-560-minutes) | Bâtiment Intelligent | 20 560 minutes (3 périodes) | Règle de lumière, logistique, LightGBM | **98.6 % pour un seuil de lumière** | Sans lumière, LightGBM passe de 98.7 % (mélangé) à 29.9 % la semaine suivante : la pièce vide dérive vers les niveaux d'une pièce occupée. |
| 39 | [**CNCST**](#39-cncst---concrete-strength-mix-grouped-validation-monotone-gradient-boosting-and-age-extrapolation-1-030-specimens) | Génie Civil / Matériaux | 1 030 éprouvettes (428 formulations) | Loi d'Abrams, ridge, LightGBM, LightGBM monotone | **RMSE 5.16 MPa · R² 0.90 sur formulations inédites** | Le K-fold mélangé flatte LightGBM de 26 % ; la contrainte monotone supprime les incohérences d'âge, mais aucun modèle n'extrapole à 90 jours (biais -13 MPa). |
| 40 | [**SPCTC**](#40-spctc---superconductor-critical-temperature-repeated-materials-grouped-folds-and-undiscovered-families-21-263-records) | Matériaux / Supraconducteurs | 21 263 mesures (15 542 formules) | LightGBM, 3 K-fold, une famille retirée | **RMSE 9.26 → 12.83 K · fer : 21.5 vs 4.7 K** | Le score habituel mesure les variantes de composés connus ; une famille inconnue est prédite comme un matériau ordinaire. |
| 41 | [**WNQLT**](#41-wnqlt---wine-quality-duplicate-audit-ordinal-grade-models-and-colour-transfer-6-497-wines) | Agroalimentaire / Qualité | 6 497 vins (5 320 distincts) | Ridge arrondie, logit ordinal, LightGBM | **Kappa 0.548 groupé · 0.628 mélangé** | Un tiers des lignes sont des copies exactes ; seul LightGBM en profite (0.79 contre 0.55 sur les copies) et un modèle entraîné sur le blanc ne note pas le rouge (0.18). |
| 42 | [**NIDSZ**](#42-nidsz---network-intrusion-detection--zero-day-generalization-unsw-nb15) | Cybersécurité Zero-Day | 257 673 flux (UNSW-NB15) | LightGBM Platt + LOAO | **80.77% @ 0.1% FPR · 143k/s** | L'ablation des raccourcis lab accélère le débit (+42 %) et renforce le zero-day `Exploits`/`Worms`, mais `Shellcode` reste fragile. |
| 43 | [**HHPWR**](#43-hhpwr---day-ahead-hourly-forecast-of-one-households-electricity-use-2-075-259-minutes-2006-2010) | Énergie / Prévision de Charge | 2 075 259 minutes → 34 589 heures (1 foyer) | Bases naïves vs LightGBM point et quantiles | **MAE 0.577 → 0.417 kWh (+28 %)** | Prévoir à minuit l'heure par heure d'un foyer : la moyenne de 4 semaines gagne 15 %, LightGBM 28 %, et l'intervalle 10-90 % couvre 80.0 % des heures. |

### Environnement, Territoire & Mobilité

Qualité de l'air, couverture forestière, trafic et vélos en libre-service.

| # | Projet | Domaine d'application | Données | Modèles / Outils | Résultat clé | Conclusion |
|---:|---|---|---|---|---|---|
| 44 | [**AQPMB**](#44-aqpmb---beijing-pm25-gap-audit-1-24-h-forecasts-exceedance-alerts-and-wind-cleaning-43-824-hours) | Environnement / Qualité de l'Air | 43 824 heures (Ambassade US Pékin 2010-2014) | Persistance, climatologie, ridge, LightGBM | **Gain -1 % / 6 % / 11 % sur la persistance à 1 / 6 / 24 h** | Sans prévision météo, PM2.5 reste quasi imprévisible à 24 h (AUC d'alerte 0.68) ; le vent du nord fait tomber la médiane de 97 à 15 µg/m³. |
| 45 | [**AIRQL**](#45-airql---low-cost-gas-sensors-missing-codes-a-computed-reference-and-calibration-drift-9-357-hours) | Environnement / Capteurs | 9 357 heures (6 941 complètes) | Linéaire vs LightGBM, calibration unique vs hebdomadaire | **MAE CO 0.62 → 0.38 mg/m³** | Les capteurs dérivent avec la saison ; le benzène « de référence » est calculé depuis un capteur ; recalibrer chaque semaine prime sur le modèle. |
| 46 | [**CVTYP**](#46-cvtyp---forest-cover-type-random-splits-neighbouring-cells-and-a-wilderness-area-never-seen-581-012-cells) | Environnement / Cartographie forestière | 581 012 parcelles de 30 m (4 zones) | LightGBM, plus proche voisin, une zone retirée | **Exactitude 87.6 % → 40.6-57.7 %** | Le découpage aléatoire mesure le voisinage (le plus proche voisin fait 91.4 %) ; sur une zone jamais vue, le modèle ne bat pas toujours la classe majoritaire. |
| 47 | [**BKSHR**](#47-bkshr---bike-sharing-demand-hourly-audit-day-ahead-forecasts-and-weather-response-17-379-hours) | Mobilité Urbaine | 17 379 heures (Capital Bikeshare 2011-2012) | Naïf saisonnier, GLM de Poisson, LightGBM Poisson | **RMSLE 0.346 en réestimation mensuelle** | Le K-fold mélangé sous-estime l'erreur de 15 % ; séparer abonnés et occasionnels améliore la prévision, le froid retire 3/4 des occasionnels mais 1/4 des abonnés. |
| 48 | [**MTTRF**](#48-mttrf---interstate-traffic-repeated-hours-a-midnight-only-holiday-flag-and-day-ahead-forecasts-48-204-rows) | Mobilité / Trafic Routier | 48 204 lignes sur 52 551 heures (I-94, 2012-2018) | Semaine précédente vs LightGBM J+1 | **MAE 215 véh./h (-37 % vs naïf)** | Une ligne par heure et un jour férié sur toute la journée valent plus que la météo (2 %) ; le K-fold mélangé flatte de 11 %. |

### Client, Commerce & Société

Valeur client, conversion, satisfaction, logistique, immobilier, éducation, équité et économétrie sociale.

| # | Projet | Domaine d'application | Données | Modèles / Outils | Résultat clé | Conclusion |
|---:|---|---|---|---|---|---|
| 49 | [**CLVBG**](#49-clvbg---customer-lifetime-value-bgnbd--gamma-gamma-vs-lightgbm-and-the-seasonality-trap-online-retail-ii-107m-lines) | Valeur Client E-commerce | 1 067 371 lignes → 4 936 clients (Online Retail II) | BG/NBD + Gamma-Gamma vs 3 designs LightGBM | **Achats prévus / observés 0.98 · top 20 % = 76 % du CA** | Le modèle probabiliste de 2005 bat LightGBM ; classer les clients est facile, mais LightGBM recopie le niveau de sa saison d'entraînement (0.48× à 1.54× le CA réel). |
| 50 | [**OSPIN**](#50-ospin---online-shoppers-page-value-leakage-holiday-shift-and-buyer-targeting-12-330-sessions) | E-Commerce / Conversion | 12 330 sessions (10 mois) | Logistique vs LightGBM, avec/sans PageValues | **AUC 0.912 → 0.683** | `PageValues` vient des achats eux-mêmes ; sans elle et testé sur les fêtes, le modèle capte 18 % des acheteurs dans son top 10 % et sous-estime novembre de moitié. |
| 51 | [**SCLDO**](#51-scldo---supply-chain-late-delivery--sla-risk-intelligence-olist-9-tables) | Supply Chain & SLA | 96 470 commandes (Olist 9 tables) | LightGBM OOT + Causal IPW | **0.7346 AUC · +46.2 pp (4-7j)** | La falaise causale `1★` s'ouvre dès J+4 (+46.2 pp) ; l'alerte SLA 8:1 économise 2 477 R$ / 10k commandes. |
| 52 | [**HTLBK**](#52-htlbk---hotel-cancellations-check-in-leaks-duplicate-bookings-and-an-honest-2017-test-119-390-bookings) | Hôtellerie / Revenue Management | 119 390 réservations (2 hôtels, 2015-2017) | Logistique vs LightGBM, 3 jeux de variables | **AUC 0.957 → 0.834** | Colonnes d'arrivée et doublons gonflent le score ; avant l'arrivée, le top 20 % est annulé à 85 %, mais 2017 annule plus que prévu. |
| 53 | [**APSAT**](#53-apsat---airline-passenger-satisfaction-data-audit-survey-vs-booking-predictors-and-service-priorities-103-905-answers) | Expérience Client Aérienne | 103 905 réponses → 103 893 nettoyées | Logistique vs LightGBM, 3 jeux de variables, leviers par segment | **AUC 0.996 avec notes · 0.868 sans questionnaire** | Une ligne piégée met toutes les corrélations à 1.00 ; 38 % des passagers ont une réponse quasi fixée par le segment et la note wifi, signe d'un jeu probablement synthétique. |
| 54 | [**HPAVM**](#54-hpavm---automated-valuation-of-king-county-homes-validation-protocols-conformal-intervals-and-lending-risk-2014-2015) | Immobilier & Crédit Hypothécaire | 21 612 ventes (King County 2014-2015) | Hédonique, ventes comparables, 2 LightGBM + intervalles conformes | **7.9 % → 10.3 % MdAPE · LTV > 90 % : 12.7 % → 3.0 %** | Le code postal en catégorie échoue hors des zones vues (+24.7 % de biais) ; prêter sur la borne basse conforme divise par quatre les prêts à LTV réelle excessive. |
| 55 | [**STDPF**](#55-stdpf---student-performance-zero-grade-audit-staged-early-warning-and-tutoring-capacity-1-044-enrolments) | Éducation / Alerte Précoce | 1 044 inscriptions (662 élèves, 2 matières) | Logistique vs LightGBM par étape, CV groupée par élève | **AUC 0.77 → 0.93 → 0.96** | Les notes de période font tout le travail ; à l'inscription, tutorer 20 % des élèves n'atteint que 45 % des futurs échecs, contre 66 % après la période 1. |
| 56 | [**ADLTF**](#56-adltf---adult-income-fairness-audit-blind-features-proxies-and-threshold-policies-48-842-records) | Équité Algorithmique | 48 842 personnes (recensement 1994) | Logistique vs LightGBM, 3 variantes, seuils par sexe | **AUC 0.927 · proxy du sexe 0.93** | Retirer le sexe ne change rien, retirer ses proxys dérègle la calibration des femmes ; un seuil par sexe égalise le TPR (0.66) sans perte d'exactitude. |
| 57 | [**GGVCF**](#57-ggvcf---global-gun-violence--civilian-firearms-2000-2024) | Économétrie Causale | 95 pays (3 120 obs) | Two-Way FE PanelOLS + RF | **$\rho = -0.0026$** ($p = 0.980$) | La saturation en armes civiles n'explique pas le taux d'homicides ; l'inégalité de Gini ($59.8\%$) est le moteur déterminant. |
| 58 | [**NWSPP**](#58-nwspp---online-news-popularity-random-vs-forward-split-label-age-and-an-editors-view-39-644-articles) | Médias / Popularité d'Articles | 39 644 articles (Mashable 2013-2014) | Logistique vs LightGBM, découpage chronologique, ablation | **AUC 0.738 aléatoire = 0.738 futur** | Le score publié tient dans le temps ; mais l'étiquette dépend de l'âge de l'article à la collecte, et le modèle classe sans prédire les partages (R² 0.15). |

### Business Intelligence & Data Engineering

| # | Projet | Domaine d'application | Données | Modèles / Outils | Résultat clé | Conclusion |
|---:|---|---|---|---|---|---|
| 59 | [**NYTLC**](#59-nytlc---nyc-yellow-taxi-etl-idempotent-landing-quality-quarantine-a-dbt-star-schema-and-a-revenue-report-955-m-trips) | Fichiers mensuels TLC (Parquet) | 9 554 778 courses | Schéma en étoile, 9 modèles | 18 dbt + 9 pytest | Les remboursements se compensent, ils ne se suppriment pas : 2.99 M$ d'écart sur le trimestre. |
| 60 | [**UKPPD**](#60-ukppd---england--wales-house-prices-price-paid-etl-update-records-category-b-and-a-mix-adjusted-market-report-179-m-sales) | Land Registry Price Paid (CSV) | 1 794 981 ventes | 6 modèles | 15 dbt + 10 pytest | La catégorie B (17.9 % des ventes) fausse la moyenne ; prix et évolutions sur ventes standard. |
| 61 | [**WBDEV**](#61-wbdev---world-bank-api-etl-paginated-snapshots-aggregates-mixed-with-countries-coverage-and-a-country-scorecard-217-economies) | API Banque mondiale (JSON paginé) | 296 entités x 4 indicateurs x 25 ans | 8 modèles | 13 dbt + 10 pytest | 79 agrégats mêlés aux pays : sans filtre, la population mondiale est comptée dix fois. |
| 62 | [**DVBKE**](#62-dvbke---divvy-bike-share-etl-month-by-month-loads-an-incremental-fact-an-scd2-station-snapshot-and-a-monthly-report-222-m-rides) | Trajets Divvy mensuels (ZIP/CSV) | 2 215 322 trajets | Fait incrémental + snapshot SCD2, 9 modèles | 13 dbt + 9 pytest | Les identifiants de station ne sont pas des clés : 5 ont été réattribués à 10-29 km d'un mois sur l'autre. |
| 63 | [**CIGBR**](#63-cigbr---great-britain-grid-carbon-intensity-etl-14-day-api-windows-overlaps-clock-changes-and-a-grid-report-17-568-half-hours) | API Carbon Intensity (JSON, fenêtres de 14 jours) | 17 568 demi-heures | Grille UTC + heure locale, 7 modèles | 11 dbt + 10 pytest | Fenêtres qui se chevauchent, demi-heures manquantes, jours de 46 et 50 demi-heures ; lire l'UTC comme heure locale fausse l'été de 20 g. |
| 64 | [**USGEQ**](#64-usgeq---usgs-earthquake-catalogue-etl-month-windows-under-an-api-limit-non-earthquakes-twelve-magnitude-scales-and-network-completeness-155-899-events) | Data Engineering / Sismologie | 155 899 événements (12 fenêtres API) | ETL DuckDB + dbt, complétude par réseau | **M1.1 vs M4.6 · 3 716 non-séismes** | Fenêtrer sous la limite de l'API, séparer types d'événements, échelles et réseaux avant de compter quoi que ce soit. |
| 65 | [**EUSTX**](#65-eustx---eurostat-monthly-unemployment-etl-rebuilding-the-eu27-rate-trend-posing-as-seasonal-adjustment-and-uneven-coverage-67-028-observations) | Data Engineering / Statistique Publique | 67 028 observations (Eurostat une_rt_m, 38 zones) | ETL DuckDB + dbt, UE27 reconstruite | **Écart UE27 0.028 pp · 3 pays SA = tendance** | Le chiffre européen se reconstruit à partir des 27 pays, mais il paraît avant que tous aient publié, et « corrigé des variations saisonnières » n'a pas le même sens partout. |

### De l'Entrepôt au Modèle : Data Science sur les Produits BI

| # | Projet | Domaine d'application | Données | Modèles / Outils | Résultat clé | Conclusion |
|---:|---|---|---|---|---|---|
| 66 | [**CIFCT**](#66-cifct---forecasting-great-britains-carbon-intensity-from-the-cigbr-warehouse-six-horizons-17-568-half-hours) | Énergie / Prévision Carbone | 17 568 demi-heures (entrepôt CIGBR) | LightGBM par échéance, cible en variation | **MAE 6.0 g à 1 h (officiel 9.7 g)** | L'historique suffit à 1 h ; au-delà il faut la météo, et le mix de la demi-heure visée est une fuite. |
| 67 | [**DVDMD**](#67-dvdmd---next-day-demand-at-100-divvy-stations-from-the-dvbke-warehouse-weather-as-the-missing-input) | Mobilité / Vélos en Libre-Service | 9 200 stations-jours (entrepôt DVBKE) | LightGBM Poisson ± météo | **MAE 16.78 → 15.19 départs** | Sans météo, pas mieux qu'une moyenne ; la pluie explique les jours manqués. |
| 68 | [**WBLEX**](#68-wblex---life-expectancy-from-the-wbdev-warehouse-three-ways-to-validate-a-country-model-212-countries) | Développement / Santé Publique | 5 195 pays-années (entrepôt WBDEV) | LightGBM vs linéaire, 3 validations | **MAE 1.52 → 2.80 ans** | Mélanger les années d'un pays flatte le score ; sur pays inédits, une droite vaut le boosting. |

---

## Cartographie du Hub

```mermaid
flowchart LR
    ROOT["DataScience Hub, elm-as/DataScience"]
    ROOT --> WF["WORKFLOW.md"]
    ROOT --> CH["ELMAS.md"]
    ROOT --> BANQUE["Banque, Crédit & Conformité (12)"]
    BANQUE --> BANQUE_P["CCARP · CRDPD · LGDIF · CBKEW · PCCF · CRDFX · AMLGM · BCCRI · BNBOR · BKMTL · TLMKT · ATMLO"]
    ROOT --> MARCHES["Marchés, ALM & Macroéconomie (10)"]
    MARCHES --> MARCHES_P["MRVAR · YCFMD · DEPRN · BSSTE · PTFOS · EQPRD · INFMD · RCPRB · GCMDL · FINSG"]
    ROOT --> ASSURANCE["Assurance & Actuariat (4)"]
    ASSURANCE --> ASSURANCE_P["MTPLP · LRSCP · AGCRS · CRVAN"]
    ROOT --> SANTE["Santé & Capteurs Humains (7)"]
    SANTE --> SANTE_P["Pneumonia · CHDCF · HREOP · PKTLM · HARSM · ISML · OBSYN"]
    ROOT --> INDUSTRIE["Industrie, Énergie & Matériaux (10)"]
    INDUSTRIE --> INDUSTRIE_P["CBMX · GTNOX · ERGF · ENAPL · OCCDT · CNCST · SPCTC · WNQLT · NIDSZ · HHPWR"]
    ROOT --> ENVIRONNEMENT["Environnement, Territoire & Mobilité (5)"]
    ENVIRONNEMENT --> ENVIRONNEMENT_P["AQPMB · AIRQL · CVTYP · BKSHR · MTTRF"]
    ROOT --> CLIENT["Client, Commerce & Société (10)"]
    CLIENT --> CLIENT_P["CLVBG · OSPIN · SCLDO · HTLBK · APSAT · HPAVM · STDPF · ADLTF · GGVCF · NWSPP"]
    ROOT --> BI["Business Intelligence & Data Engineering (7)"]
    BI --> BI_P["NYTLC · UKPPD · WBDEV · DVBKE · CIGBR · USGEQ · EUSTX"]
    ROOT --> ENTREPOT["De l'Entrepôt au Modèle: Data Science sur les Produits BI (3)"]
    ENTREPOT --> ENTREPOT_P["CIFCT · DVDMD · WBLEX"]
    BI_P -. "CIGBR, DVBKE, WBDEV" .-> ENTREPOT_P
    style ROOT fill:#EEF2FF,stroke:#6366F1,color:#1e1b4b
    style BANQUE fill:#EFF6FF,stroke:#1D4ED8
    style BANQUE_P fill:#FFFFFF,stroke:#1D4ED8
    style MARCHES fill:#F5F3FF,stroke:#7C3AED
    style MARCHES_P fill:#FFFFFF,stroke:#7C3AED
    style ASSURANCE fill:#FFF7ED,stroke:#C2410C
    style ASSURANCE_P fill:#FFFFFF,stroke:#C2410C
    style SANTE fill:#FFF1F2,stroke:#BE123C
    style SANTE_P fill:#FFFFFF,stroke:#BE123C
    style INDUSTRIE fill:#F0FDF4,stroke:#15803D
    style INDUSTRIE_P fill:#FFFFFF,stroke:#15803D
    style ENVIRONNEMENT fill:#ECFEFF,stroke:#0E7490
    style ENVIRONNEMENT_P fill:#FFFFFF,stroke:#0E7490
    style CLIENT fill:#FFFBEB,stroke:#B45309
    style CLIENT_P fill:#FFFFFF,stroke:#B45309
    style BI fill:#F1F5F9,stroke:#334155
    style BI_P fill:#FFFFFF,stroke:#334155
    style ENTREPOT fill:#ECFDF5,stroke:#047857
    style ENTREPOT_P fill:#FFFFFF,stroke:#047857
```

La flèche pointillée relie les entrepôts BI (CIGBR, DVBKE, WBDEV) aux projets de Data Science qui les lisent (CIFCT, DVDMD, WBLEX).

---

## Monographies par Domaine

## Banque, Crédit & Conformité (1-12)

### 1. [CCARP - Credit Card Approval Risk & Expected Profit Optimization](https://github.com/elm-as/CCARP)
> **Dépôt officiel** : [`elm-as/CCARP`](https://github.com/elm-as/CCARP) &bull; **Dashboard** : [`artifacts/dashboard.html`](https://github.com/elm-as/CCARP/blob/main/artifacts/dashboard.html) &bull; **Cible** : `Scoring de Crédit Multi-Tables, Zéro Fuite Temporelle & Profit Net`

#### A. Problématique & Piège de la Fuite Temporelle Multi-Tables
Sur le jeu multi-tables `rikdifos/credit-card-approval-prediction` (`438 557` dossiers × `1 048 575` mois d'historique), la majorité des notebooks publics souffrent de deux fuites majeures : agrégation de l'historique futur dans les features (`AUC = 0.9988` illusoire) et présence de **`82.35 %` de clients dans des clusters démographiques multi-ID** (`6 943` groupes pour `17 220` dossiers).

#### B. Démarche & Validation `StratifiedGroupKFold` Sans Fuite
1. **Fenêtrage Temporel Strict (`t_obs = -12`)** : Séparation nette entre fenêtre d'observation ($\le -12$ mois) et fenêtre de performance ($[-11, 0]$), produisant une cohorte propre de `17 220` demandeurs (`156` défauts, `0.906 %`).
2. **Audit de Duplication & Ablation (`StratifiedGroupKFold`)** : Regroupement strict par empreinte démographique pour bloquer la mémorisation inter-plis.
3. **Optimisation du Profit Portefeuille** : Calibration *Platt* sur `CatBoost` et calcul de la courbe d'espérance de profit net par taux d'acceptation.

<p align="center">
  <img src="images/ccarp_temporal_window_leakage.png" alt="CCARP Temporal Leakage" width="88%" /><br/>
  <sub><b>Figure 1. Ablation Temporelle & Multi-ID.</b> Écart entre protocole sans fuite (0.9267) et naïf (0.9988).</sub>
</p>

#### C. Résultats Métriques Clés
- **Leak-Free `StratifiedGroupKFold(5)`** : **`0.9267` ROC-AUC**, **`0.4081` PR-AUC**, **`0.0065` Brier Score**, **`0.0016` ECE-10**, **`0.6784` KS** (vs `0.9988` naïf avec fuite).
- **Politique de Profit Optimal (`CatBoost + Platt`)** : Seuil optimal **`0.070`** (`98.55 %` d'acceptation, taux de défaut approuvé divisé par 2 à **`0.418 %`**), générant **`2 935 320 €`** de profit portefeuille (**`170.46 €/demandeur`**).

<p align="center">
  <img src="images/ccarp_expected_profit_curve.png" alt="CCARP Expected Profit" width="88%" /><br/>
  <sub><b>Figure 2. Courbe de Profit Net.</b> Optimum portefeuille à 2.94 M€ (170.46 €/demandeur).</sub>
</p>

#### D. Conclusion en Clair
> [!IMPORTANT]
> **Ce que montre l'étude concrètement** :
> 1. **Pour gagner plus, une banque n'a pas besoin de refuser tout le monde** : En refusant seulement les **1.45 %** de demandes de crédit les plus risquées (et en acceptant 98.55 % des clients), la banque divise par deux son taux d'impayés et maximise son gain total (**2.94 millions d'euros**).
> 2. **Beaucoup de modèles affichent 99 % par erreur** : Si l'on mélange l'historique futur du client ou les dossiers en double d'un même foyer dans l'entraînement, le modèle a l'air parfait sur le papier mais se trompe en agence. Un test propre montre sa vraie fiabilité.

---

### 2. [CRDPD - Probability of Default Scorecard & IFRS 9 Staging (Home Credit 307k Applicants)](https://github.com/elm-as/CRDPD)
> **Dépôt officiel** : [`elm-as/CRDPD`](https://github.com/elm-as/CRDPD) &bull; **Dashboard** : [`artifacts/dashboard.html`](https://github.com/elm-as/CRDPD/blob/main/artifacts/dashboard.html) &bull; **Cible** : `Risque de Crédit, Scorecard WoE, IFRS 9 SICR & Capital IRB`

#### A. Problématique Scoring Réglementaire & Provisionnement IFRS 9
Une banque doit estimer la probabilité de défaut (PD) de chaque emprunteur avec un modèle **explicable** (scorecard à points validable par le régulateur), puis classer ses prêts en stages IFRS 9 : Stage 1 (provision à 12 mois), Stage 2 (dégradation significative du risque, provision sur toute la durée de vie) et Stage 3 (défaut). Un modèle explicable perd-il beaucoup face au machine learning, et la règle de dégradation repère-t-elle vraiment les futurs défauts ?

#### B. Démarche : Scorecard WoE/IV, Challenger LightGBM & Moteur de Staging IFRS 9
1. **Données Multi-Tables (`home_credit_loader.py`)** : **`307 511`** demandes Home Credit (taux de défaut `8.07 %`) enrichies de `~17.0M` lignes auxiliaires (bureau de crédit, demandes précédentes, historique d'échéances).
2. **Scorecards Explicables (`woe_scorecard.py`)** : binning monotone Weight-of-Evidence, sélection par Information Value, régression logistique convertie en points (PDO), version « octroi » et version « comportementale ».
3. **Challenger & Calibration (`pd_model_suite.py`)** : LightGBM calibré par régression isotone, contrôle de stabilité PSI.
4. **IFRS 9 & Bâle (`ifrs9_staging_ecl.py`)** : dégradation significative (SICR) par déciles de PD et filet de sécurité 30 jours de retard, ECL 12 mois vs durée de vie, capital IRB retail.

#### C. Résultats Métriques Clés
- **Discrimination (Gini / KS)** : scorecard octroi **`0.497 / 0.371`**, scorecard comportementale **`0.518 / 0.390`**, LightGBM isotone **`0.558 / 0.416`** ; calibration ECE `< 0.0033` pour les trois, PSI `0.00016`.
- **Bandes de Score** : le taux de défaut passe de **`26.9 %`** (pire bande) à **`1.3 %`** (meilleure bande).
- **Staging IFRS 9** : Stage 2 = `4.73 %` des prêts avec un taux de défaut de **`17.41 %`** (**×2.29** vs Stage 1 à `7.60 %`) ; l'ECL passe de `1 237.8M` (12 mois) à **`1 392.2M`** en staging complet (**`+12.5 %`**). Capital IRB `2 006.4M` pour `25 079.5M` de RWA.

<p align="center">
  <img src="images/crdpd_roc_calibration.png" alt="CRDPD ROC and Calibration" width="88%" /><br/>
  <sub><b>Figure 1. Discrimination & Calibration.</b> Scorecards explicables vs challenger LightGBM isotone.</sub>
</p>

#### D. Conclusion en Clair
> [!IMPORTANT]
> **Ce que montre l'étude concrètement** :
> 1. **Un modèle explicable reste compétitif** : La scorecard à points, lisible ligne par ligne par un auditeur, ne cède que `0.04` point de Gini au LightGBM. Pour un modèle réglementaire, cet écart justifie rarement de sacrifier la transparence.
> 2. **La règle de dégradation IFRS 9 fait son travail, mais seulement en partie** : Les prêts basculés en Stage 2 font défaut `2.3` fois plus que les autres et la provision augmente de `12.5 %`. Pourtant, seuls `10.7 %` des défauts futurs sont signalés à l'avance en Stage 2 ou 3 : l'essentiel des défauts vient de prêts qui semblaient sains.

<p align="center">
  <img src="images/crdpd_ifrs9_staging_ecl.png" alt="CRDPD IFRS 9 Staging and ECL" width="88%" /><br/>
  <sub><b>Figure 2. Staging IFRS 9 & Pertes Attendues.</b> Taux de défaut par stage et ECL 12 mois vs durée de vie.</sub>
</p>

---

### 3. [LGDIF - Loss Given Default & IFRS 9 Recovery Intelligence (LendingClub)](https://github.com/elm-as/LGDIF)
> **Dépôt officiel** : [`elm-as/LGDIF`](https://github.com/elm-as/LGDIF) &bull; **Dashboard** : [`artifacts/dashboard.html`](https://github.com/elm-as/LGDIF/blob/main/artifacts/dashboard.html) &bull; **Cible** : `Risque Crédit Post-Défaut, Régression Bimodale ZOIB & IFRS 9`

#### A. Problématique Post-Défaut & Provisionnement IFRS 9
Une fois qu'un emprunteur est déjà en défaut (`Charged Off`), quelle part de l'exposition (`EAD`) la banque va-t-elle réellement perdre ? Sur les **5 627 prêts en défaut** de `LendingClub (2007–2011)`, la **LGD** (*Loss Given Default*) est bornée sur $[0, 1]$ avec un fort pic de perte totale (`34.71 %` à $\text{LGD} = 1$, moyenne `92.16 %`). Les régressions classiques ignorent ces masses aux bornes et de nombreuses études fuient involontairement les montants déjà remboursés après défaut (`total_pymnt`, `recoveries`).

#### B. Démarche : Purge Post-Défaut, Modèles Bimodaux & Stress-Test IFRS 9
1. **Purge Stricte & Découpage Hors-Temps (`origination_feature_builder.py`)** : Liste noire automatisée des 14 variables post-défaut, imputation strictement intra-train et découpage chronologique `2007–2010` (`2 371` défauts incluant la crise 2008–2009) → test hors-temps `2011` (`3 256` défauts, `$28.19M` d'EAD).
2. **Benchmark Distributionnel Bimodal (`zoib_hurdle_models.py`)** : Comparaison `Clipped OLS` vs `Single-Stage LightGBM` vs `Two-Stage Hurdle (LGBM + Beta)` vs **`Zero-One Inflated Beta (ZOIB)`** évalués par **CRPS**, **Pinball Loss (`q10/q50/q90`)**, **1-Wasserstein** et calibration de la masse $P(\text{LGD}=1)$.
3. **Provisionnement Downturn LGD & Recouvrement (`ifrs9_downturn_ecl.py`)** : Projection **Frye-Jacobs / Vasicek** sous chocs de chômage (`+100 / +200 / +450 bps`) pour calculer l'ECL IFRS 9, et classement des dossiers par récupération nette attendue après `$150` de frais d'agence.

#### C. Résultats Métriques Clés
- **Calibration Bimodale Hors-Temps (`2011`)** : **`ZOIB`** obtient la meilleure **MAE (`0.0649`)**, le meilleur **Pinball q10 (`0.0262`)** et reproduit le pic à 1 (`39.99 %` prédit vs `31.79 %` observé, contre `0.06 %` pour OLS et `0.49 %` pour LightGBM simple) ; `Clipped OLS` obtient **`0.0507` CRPS** et **`0.0208` 1-Wasserstein**.
- **Stress-Test IFRS 9 (Choc Récessif `+450 bps` UNRATE)** : La LGD moyenne passe de `92.02 % → 99.37 %` et les provisions **ECL** bondissent de **`+76.96 %`** (`$5.45M → $9.65M`, soit `+$4.20M` de provisions additionnelles).
- **Priorisation du Recouvrement (Top 20 %)** : **`$969 694`** de recouvrement net réalisé vs `$342 999` en aléatoire (**`+182.71 %` de lift**).

<p align="center">
  <img src="images/lgdif_bimodal_distribution.png" alt="LGDIF Bimodal Distribution" width="88%" /><br/>
  <sub><b>Figure 1. Distribution Bimodale [0, 1] & Calibration QQ.</b> Capture du pic de perte totale par ZOIB vs régression linéaire.</sub>
</p>

#### D. Conclusion en Clair
> [!IMPORTANT]
> **Ce que montre l'étude concrètement** :
> 1. **Un modèle standard oublie qu'un défaut sur trois ne rapporte rien** : Les régressions classiques prédisent presque toujours une perte moyenne autour de 92 % et ratent le pic à 100 % de perte. Les modèles bimodaux (`ZOIB`, `Two-Stage Hurdle`) modélisent explicitement cette réalité comptable.
> 2. **En récession, les provisions bancaires explosent presque du simple au double** : Sous un choc sévère de chômage (`+450 bps`), le montant que la banque doit mettre de côté en provisions IFRS 9 augmente de **+77 %** (`+$4.20M` sur le portefeuille test), tandis qu'un ciblage intelligent du recouvrement multiplie presque par 3 les sommes récupérées (`+182.7 %`).

<p align="center">
  <img src="images/lgdif_ifrs9_stress_ecl.png" alt="LGDIF IFRS 9 Downturn ECL" width="88%" /><br/>
  <sub><b>Figure 2. Stress-Test IFRS 9 & Downturn LGD.</b> Escalade des provisions ECL sous chocs macroéconomiques Bâle III.</sub>
</p>

---

### 4. [CBKEW - Corporate Bankruptcy Early Warning: Altman Z' vs ML, 1-5 Years Ahead (Polish Companies 43k)](https://github.com/elm-as/CBKEW)
> **Dépôt officiel** : [`elm-as/CBKEW`](https://github.com/elm-as/CBKEW) &bull; **Dashboard** : [`artifacts/dashboard.html`](https://github.com/elm-as/CBKEW/blob/main/artifacts/dashboard.html) &bull; **Cible** : `Risque de Crédit Entreprises, Altman Z', Horizons 1-5 ans & Signal des Valeurs Manquantes`

#### A. Problématique Alerte Précoce & Score de Référence
Banques, assureurs-crédit et fournisseurs doivent repérer assez tôt les entreprises qui vont faire faillite. L'outil de référence reste le Z' d'Altman (1983), un score linéaire de cinq ratios. De combien le machine learning fait-il mieux, jusqu'à quel horizon l'alerte fonctionne-t-elle, et quelle part du signal vient de ce que les entreprises ne déclarent pas ?

#### B. Démarche : Cinq Horizons, Validation Croisée Répétée & Ablation des Valeurs Manquantes
1. **Données Réelles Dédoublonnées (`polish_bankruptcy_loader.py`)** : jeu UCI Polish Companies, `64` ratios financiers d'entreprises manufacturières observées **1 à 5 ans** avant leur statut ; **`401`** doublons exacts retirés, soit **`43 004`** observations dont `2 083` faillites (taux de `3.9 %` à `7.0 %` selon l'horizon).
2. **Cinq Scores (`bankruptcy_classifiers.py`)** : Z' d'Altman avec ses coefficients publiés, logistique ré-estimée sur les cinq ratios d'Altman, logistique sur les 64 ratios avec indicateurs de valeurs manquantes, LightGBM ; prétraitements (winsorisation 1 % / 99 %, médianes, échelle) ajustés sur les plis d'entraînement uniquement.
3. **Ablation des Valeurs Manquantes (`financial_ratio_preprocessing.py`)** : second LightGBM après imputation *hot-deck* aléatoire, qui remplace chaque trou par une valeur tirée chez des entreprises observées. Une imputation par la médiane ne suffit pas : un arbre isole la valeur médiane exacte.
4. **Évaluation (`horizon_cross_validation.py`, `early_warning_evaluation.py`)** : validation croisée stratifiée 5 plis répétée deux fois par horizon, matrice de transfert entre horizons, liste de surveillance LightGBM de même taille que la zone de détresse d'Altman (`Z' < 1.23`).

#### C. Résultats Métriques Clés
- **ROC-AUC à 1 an** : Z' d'Altman **`0.706`**, logistique Altman `0.794`, logistique 64 ratios `0.917`, **LightGBM `0.961`** (PR-AUC `0.257` contre `0.802`).
- **Liste de surveillance** : la zone de détresse d'Altman signale `14.6 %` des entreprises et capte **`46.3 %`** des faillites ; LightGBM, avec le même nombre d'alertes, en capte **`85.8 %`**.
- **Horizon** : Altman passe de `0.706` à `0.633` entre 1 et 5 ans ; LightGBM reste entre `0.933` et `0.961` et se transfère d'un horizon à l'autre entre `0.82` et `0.98`.
- **Valeurs manquantes** : à 5 ans, **`44.3 %`** des futures faillites n'ont pas de ratio de couverture des frais financiers (`Attr27`) contre **`2.8 %`** des entreprises saines ; détruire ce signal fait passer LightGBM de `0.955` à **`0.898`** d'AUC et de `0.771` à **`0.529`** de PR-AUC.

<p align="center">
  <img src="images/cbkew_horizon_decay.png" alt="CBKEW AUC by Horizon" width="88%" /><br/>
  <sub><b>Figure 1. Performance par Horizon.</b> ROC-AUC et PR-AUC des cinq scores de 1 à 5 ans avant le statut.</sub>
</p>

#### D. Conclusion en Clair
> [!IMPORTANT]
> **Ce que montre l'étude concrètement** :
> 1. **Le score d'Altman est un filtre faible, les 64 ratios un filtre fort** : En surveillant autant d'entreprises que la zone de détresse d'Altman, le modèle repère 86 % des faillites au lieu de 46 %. Les ratios décisifs (couverture des frais financiers, croissance des ventes) ne font pas partie des cinq d'Altman.
> 2. **Ce qu'une entreprise ne déclare pas en dit long, peut-être trop** : Cinq ans avant la faillite, les entreprises qui vont tomber laissent bien plus souvent des cases vides. C'est un vrai signal d'alerte, mais le motif est suspect : les faillites ont été collectées sur 2000-2012 et les entreprises saines sur 2007-2013. Les scores à long horizon doivent donc être lus comme une borne haute.

<p align="center">
  <img src="images/cbkew_missingness_transfer.png" alt="CBKEW Missingness and Transfer" width="88%" /><br/>
  <sub><b>Figure 2. Valeurs Manquantes & Transfert.</b> Part des entreprises sans ratio de couverture, et AUC d'un modèle appliqué à un autre horizon.</sub>
</p>

---

### 5. [PCCF - Predicting Credit Card Fraud (Kaggle S6E11)](https://github.com/elm-as/PCCF)
> **Dépôt officiel** : [`elm-as/PCCF`](https://github.com/elm-as/PCCF) &bull; **Kaggle Standing** : **`Rank #26 / 1 294 (Top 2.01%)`** &bull; **Score Public** : **`0.95331 ROC-AUC`**

#### A. Problématique & Enjeux Fondamentaux
Dans les flux de transactions financières bancaires à très fort déséquilibre de classe (~1 transaction frauduleuse pour 175 régulières sur 1 000 000 d'enregistrements), comment détecter la fraude sans dégrader l'expérience des flux légitimes ? L'enjeu critique réside dans l'exploitation des données tabulaires synthétiques issues de générateurs profonds (CTGAN / Copules) : ces générateurs laissent-ils des traces spectrales exploitables dans les décimales des montants et la distribution des chiffres qui permettent de surpasser les approches classiques ?

#### B. Démarche & Innovations Méthodologiques
1. **Extraction de signatures spectrales de générateurs synthétiques** : Décomposition des décimales via `cents_key`, `tenth_key` et application de la distribution du premier chiffre de Benford sur les montants de transaction.
2. **Target Encoding Bayésien imbriqué sans fuite** : Lissage par estimateur $m$ ($m=20.0$) cross-fitté sur 5 plis internes dans chaque pli d'entraînement.
3. **Consensus multi-architectures par optimisation Nelder-Mead** : Combinaison de modèles Spline-GLM additifs, LightGBM peu profonds (8 feuilles), CatBoost avec régularisation L2 renforcée (12.0) et prior networks.

#### C. Résultats Métriques Clés
- **Score Public Kaggle** : **`0.95331` ROC-AUC** (**Rang #26 mondial**, à 2.7 points de base du #1 mondial).
- Gain de performance : **+0.00496** par rapport à la baseline locale (0.94835).
- Progression : Ascension de **598 places** au leaderboard mondial en 24 heures.

<p align="center">
  <img src="images/model_benchmark_auc.png" alt="PCCF Model Benchmark" width="88%" /><br/>
  <sub><b>Progression des Architectures.</b> Gain systématique de l'assemblage Rank-Logit vers le podium Kaggle.</sub>
</p>

#### D. Conclusion en Clair
> [!IMPORTANT]
> **Ce que montre l'étude concrètement** :
> 1. **Les petits détails des montants trahissent les fraudes** : Regarder simplement les centimes et les premiers chiffres des paiements (loi de Benford) donne plus d'indices de fraude que des centaines de calculs complexes. Sur un million de paiements, ces détails suffisent à repérer des anomalies invisibles à l'oeil nu.
> 2. **Plusieurs regards différents valent mieux qu'un seul super-modèle** : Combiner des modèles simples et des arbres de décision différents réduit fortement les erreurs, car ils ne se trompent pas sur les mêmes transactions.

---

### 6. [CRDFX - Card Fraud Sequences, Leakage Audit & Cost-Sensitive Alerting (IEEE-CIS 590k)](https://github.com/elm-as/CRDFX)
> **Dépôt officiel** : [`elm-as/CRDFX`](https://github.com/elm-as/CRDFX) &bull; **Dashboard** : [`artifacts/dashboard.html`](https://github.com/elm-as/CRDFX/blob/main/artifacts/dashboard.html) &bull; **Cible** : `Fraude Carte E-Commerce, Séquences Porteur, Audit de Fuite & Seuil Économique`

#### A. Problématique Fraude Carte & Illusion des Scores Hors-Ligne
Une transaction carte en ligne doit être acceptée, refusée ou envoyée en revue en quelques millisecondes. Les modèles gagnants de la compétition IEEE-CIS reposaient sur des « agrégats porteur » (montant moyen, nombre de transactions, nombre d'e-mails par client) calculés sur **tout** le fichier, y compris les transactions postérieures. Ces gains tiennent-ils en production, où seul le passé est connu ? Et combien d'alertes une équipe fraude doit-elle traiter, sachant qu'une revue et un faux refus ont un coût ?

#### B. Démarche : Reconstruction Porteur, Features Causales & Rejeu Temps Réel
1. **Données Réelles (`ieee_cis_loader.py`)** : **`590 540`** transactions Vesta sur `182` jours (`3.50 %` de fraude), jointes aux attributs d'identité et d'appareil.
2. **Reconstruction Porteur & Séquences Causales (`card_sequence_features.py`)** : identifiant `card1 + addr1 + (jour − D1)` (**`217 850`** porteurs), vélocité 1 h / 24 h / 7 j, délai depuis la transaction précédente, écart au montant moyen passé, calculés par recherche dichotomique vectorisée sans aucune information future.
3. **Trois LightGBM Hors-Temps (`fraud_gbdt_models.py`)** : transaction seule, + séquences causales, + agrégats « full-history » ; entraînement jours `0–119`, arrêt précoce `120–144`, une semaine d'écart, test `152–182`. Le modèle full-history est ensuite **rejoué en temps réel** avec les agrégats tels qu'ils étaient connus à l'instant de chaque transaction.
4. **Politique d'Alerte Économique (`cost_sensitive_policy.py`)** : seuil maximisant l'économie nette sur la validation (montant fraudé stoppé − `$4` par revue − `$6` de friction par fausse alerte), comparé à des budgets fixes de `0.5 %` à `5 %` d'alertes.

#### C. Résultats Métriques Clés
- **Détection Hors-Temps (PR-AUC / ROC-AUC)** : transaction seule **`0.537 / 0.908`**, + séquences causales `0.526 / 0.904`, + full-history hors-ligne `0.556 / 0.917`, **même modèle rejoué en temps réel `0.531 / 0.910`**.
- **Fuite Mesurée** : le rejeu temps réel coûte `0.011` (validation) et `0.007` (test) de ROC-AUC au modèle full-history, qui repasse sous le modèle transactionnel en PR-AUC.
- **Seuil Économique `0.025`** : `12.2 %` des transactions revues, **`72.7 %`** des montants fraudés stoppés (`74.0 %` des fraudes), économie nette **`$251 893`** sur 31 jours (`$477.4k` de fraude). Le budget `5 %` conserve `88 %` de cette économie avec `59 %` de revues en moins ; le budget `1 %` atteint `86.9 %` de précision mais ne stoppe que `15.1 %` des montants.

<p align="center">
  <img src="images/crdfx_pr_curves_leakage.png" alt="CRDFX PR Curves and Leakage" width="88%" /><br/>
  <sub><b>Figure 1. Courbes Précision-Rappel Hors-Temps.</b> Le gain des agrégats full-history disparaît une fois rejoué en temps réel.</sub>
</p>

#### D. Conclusion en Clair
> [!IMPORTANT]
> **Ce que montre l'étude concrètement** :
> 1. **Les « features magiques » de Kaggle trichaient en partie sur le futur** : Résumer tout l'historique d'un client améliore le score hors-ligne, mais une banque ne connaît pas les achats que le client fera demain. Rejoué avec ce qu'un système réel aurait su, le modèle fait moins bien que le modèle simple basé sur la transaction seule.
> 2. **L'historique du porteur est déjà dans les données** : Construire honnêtement la vélocité et les écarts de montant n'apporte rien de plus, car les colonnes de comptage et de délais fournies par Vesta résument déjà l'historique de chaque carte.
> 3. **Le bon nombre d'alertes se décide en dollars, pas en précision** : Revoir 12 % des paiements stoppe près des trois quarts de l'argent fraudé ; se limiter à 1 % donne des alertes presque toujours justes mais laisse passer 85 % des montants.

<p align="center">
  <img src="images/crdfx_alert_economics.png" alt="CRDFX Alert Economics" width="88%" /><br/>
  <sub><b>Figure 2. Économie des Alertes.</b> Courbe d'économie nette en validation et bilan de chaque politique sur le mois de test.</sub>
</p>

---

### 7. [AMLGM - Anti-Money Laundering Graph & Motif Intelligence (IBM AML HI-Small)](https://github.com/elm-as/AMLGM)
> **Dépôt officiel** : [`elm-as/AMLGM`](https://github.com/elm-as/AMLGM) &bull; **Dashboard** : [`artifacts/dashboard.html`](https://github.com/elm-as/AMLGM/blob/main/artifacts/dashboard.html) &bull; **Cible** : `Conformité LCB-FT, Graphes Dirigés Temporels & GraphSAGE`

#### A. Problématique & Enjeux LCB-FT
Sur **5 078 345 virements inter-comptes** (`IBM AML HI-Small`, `518 581` comptes, `5 177` transactions illicites et `370` circuits de blanchiment documentés), les règles seuils classiques déclenchent un taux de faux positifs massif (`60.02 %` de FPR) qui submerge les équipes conformité. Comment détecter les circuits multi-sauts (*smurfing*, *fan-in/fan-out*, *scatter-gather*, *cycles de layering*) en garantissant l'absence de fuite temporelle, la résolution des collisions de numéros de compte inter-banques et l'isolation de la queue synthétique `09/11–09/18` ?

#### B. Démarche : Graphe Dirigé Temporel, Motifs Causaux & GraphSAGE
1. **Audit & Échantillonnage Fermé (`ibm_aml_loader.py`, `pattern_circuit_parser.py`)** : Résolution des `8` collisions inter-banques par clé composite `(Bank ID, Account Number)`, exclusion du raccourci générateur `is_cross_currency`, normalisation en USD sur 15 devises et préservation intégrale des `370/370` circuits (`3 209` arêtes).
2. **Extraction de Motifs Causaux (`aml_motif_extractor.py`)** : Calcul strictement causal (`t' ≤ t`, invariance vérifiée à `atol = 0`) du *smurfing* 24h, de la vélocité de transit, des cycles courts 2–4 sauts et des structures *scatter-gather* sur 96h.
3. **Ablation 4 Niveaux & Évaluation Circuits Complets (`ablation_trainer.py`, `circuit_metrics.py`)** : Comparaison `Règles Seuils` → `Raw Edge MLP` → `Topological Motif MLP` → `Directed GraphSAGE + Motifs` évalués sur `88` circuits complets strictement dans la fenêtre dense `[09/06, 09/11)` face à `440` sous-graphes négatifs construits par BFS bidirectionnelle.

#### C. Résultats Métriques Clés
- **Circuits Complets Hors-Temps (`88` circuits vs `440` sous-graphes négatifs)** : **`0.7848` PR-AUC (mean)** et **`0.7592` PR-AUC (max)** pour `Directed GraphSAGE + Motifs` (vs `0.5294` / `0.4473` pour les règles seuils).
- **Performance Arête & Topologies (ratio 1:5)** : `Topological Motif MLP` atteint **`0.2761` Edge PR-AUC** et **`0.9266` ROC-AUC** ; par topologie, `GraphSAGE` atteint `0.8032` sur `CYCLE`, `0.9139` sur `BIPARTITE`, `0.8692` sur `FAN-OUT` et `0.8520` sur `FAN-IN`.
- **Réduction des Fausses Alertes (@ 65 % Rappel)** : **`-87.8 %`** (`GraphSAGE`, précision ×7.0) jusqu'à **`-92.0 %`** (`Topological Motif MLP`, précision ×9.9 : `2.28 % → 22.56 %`).

<p align="center">
  <img src="images/amlgm_ablation_pr_curves.png" alt="AMLGM Ablation PR Curves" width="88%" /><br/>
  <sub><b>Figure 1. Ablation Graphe & Motifs AML.</b> Gain net des motifs causaux et de GraphSAGE sur les circuits complets.</sub>
</p>

#### D. Conclusion en Clair
> [!IMPORTANT]
> **Ce que montre l'étude concrètement** :
> 1. **Regarder le parcours de l'argent repère le blanchiment que les seuils ratent** : Au lieu d'alerter sur chaque gros virement isolé, suivre les allers-retours en boucle (*cycles*) et l'éclatement rapide des fonds (*fan-out / scatter-gather*) permet d'identifier des réseaux complets de blanchiment.
> 2. **Jusqu'à 9 fausses alertes sur 10 supprimées pour les analystes** : À niveau de détection identique (65 % des opérations suspectes interceptées), le système réduit de **87.8 % à 92.0 %** le volume de faux positifs par rapport aux règles bancaires classiques.

<p align="center">
  <img src="images/amlgm_false_alert_reduction.png" alt="AMLGM False Alert Reduction" width="88%" /><br/>
  <sub><b>Figure 2. Réduction des Fausses Alertes Conformité.</b> Frontière de charge analyste à rappel équivalent.</sub>
</p>

---

### 8. [BCCRI - Bank Customer Churn & Retention ROI Intelligence](https://github.com/elm-as/BCCRI)
> **Dépôt officiel** : [`elm-as/BCCRI`](https://github.com/elm-as/BCCRI) &bull; **Dashboard** : [`artifacts/dashboard.html`](https://github.com/elm-as/BCCRI/blob/main/artifacts/dashboard.html) &bull; **Cible** : `Attrition Bancaire, Audit de Fuite Post-Événement & ROI de Rétention`

#### A. Problématique & Détection de Fuite Post-Événement
Sur `radheshyamkollipara/bank-customer-churn` (`10 000` clients bancaires, taux d'attrition `20.38 %`), une variable piège - **`Complain`** - affiche une corrélation de **`r = 0.9957`** (`AUC univariée = 0.9984`) car la réclamation est enregistrée *au moment du départ*. L'objectif est d'auditer et purger cette fuite, isoler les leviers d'action réels via SHAP et maximiser le ROI net de rétention.

#### B. Démarche & Simulation Unit-Economics CLV
1. **Audit de Fuite Automatisé (`leakage_auditor.py`)** : Exclusion obligatoire de `Complain` (`MANDATORY_EXCLUDE_POST_EVENT_LEAKAGE`) et ablation auditée de `Satisfaction Score` (`r = -0.0058`).
2. **Benchmark Calibré & Partition SHAP (`stratified_benchmark.py`, `shap_lever_segmenter.py`)** : Validation croisée stratifiée 5-folds (`CatBoost`, `LightGBM`, etc.) et séparation du signal SHAP entre leviers actionnables (`52.2 %` : `NumOfProducts`, `IsActiveMember`, `Balance`) et contexte structurel.
3. **Simulation ROI de Rétention (`retention_roi_simulator.py`)** : Priorisation par espérance de valeur nette (`Net EV = p_cal * save_rate * CLV - cost`) comparée au classement par risque brut et au tirage aléatoire.

<p align="center">
  <img src="images/bccri_leakage_audit_shap.png" alt="BCCRI Leakage Audit SHAP" width="88%" /><br/>
  <sub><b>Figure 1. Audit de Fuite & Partition SHAP.</b> Purge de Complain (r=0.9957) et 52.2 % de leviers actionnables.</sub>
</p>

#### C. Résultats Métriques Clés
- **Modèle Purgé de Fuite (`CatBoost`, 5-Fold OOF)** : **`0.8694` ROC-AUC**, **`0.7126` PR-AUC**, **`0.6359` F1 optimal** (seuil `0.31`), **`0.09997` Brier Score**, **`0.0068` ECE**.
- **Simulation ROI Rétention (`EV / Lever-Targeted`)** : Optimum à **`25 %`** du portefeuille (`2 500` clients ciblés, `179.9` clients sauvés), générant **`+460 015 €` de gain net (`342.2 %` ROI)** - soit **`+19 929 €`** au-dessus d'un ciblage par risque pur.

<p align="center">
  <img src="images/bccri_retention_roi_simulation.png" alt="BCCRI Retention ROI" width="88%" /><br/>
  <sub><b>Figure 2. Frontière ROI de Rétention.</b> Gain net de +460 015 € (342.2 % ROI) à 25 % de ciblage.</sub>
</p>

#### D. Conclusion en Clair
> [!IMPORTANT]
> **Ce que montre l'étude concrètement** :
> 1. **Attendre qu'un client se plaigne, c'est déjà trop tard** : Les plaintes en banque arrivent au moment où le client ferme son compte. Pour agir avant son départ, les vrais signaux utiles sont son inactivité, le nombre de produits qu'il détient et l'évolution de son solde.
> 2. **Offrir un geste commercial au bon client rapporte gros** : En contactant uniquement les **25 %** de clients à la fois à risque et récupérables (au lieu d'arroser tout le monde), la banque sauve environ 180 clients et gagne **+460 000 EUR nets** (plus de 3 fois la mise).

---

### 9. [BNBOR - Banking Next-Best-Offer & Cross-Sell Ranking (Santander 24 Products)](https://github.com/elm-as/BNBOR)
> **Dépôt officiel** : [`elm-as/BNBOR`](https://github.com/elm-as/BNBOR) &bull; **Dashboard** : [`artifacts/dashboard.html`](https://github.com/elm-as/BNBOR/blob/main/artifacts/dashboard.html) &bull; **Cible** : `Recommandation Multi-Produits, Learning-to-Rank & Anti-Spam`

#### A. Problématique Cross-Sell Bancaire & Pression Commerciale
Sur **13 647 309 lignes mensuelles** de la banque Santander (`24` produits bancaires : comptes, épargne, cartes, crédits, fonds, pensions), comment recommander chaque mois le prochain produit **non encore détenu** par le client sans détruire la marge ni irriter la clientèle par des campagnes de masse (*mass blast*) ?

#### B. Démarche : Transition Markov, ALS Implicite, LambdaRank & Politique Anti-Spam
1. **Panel Chronologique Sans Fuite (`adoption_panel_builder.py`)** : Échantillonnage non biaisé par hachage déterministe client (`ncodpers % 8 == 0`), entraînement strict sur `2016-03 → 2016-04` (`115 388` clients, `3 372` adopteurs) et test hors-temps sur `2016-04 → 2016-05` (`115 806` clients, `3 505` adopteurs), avec masquage systématique (`-1e9`) des produits déjà détenus.
2. **Benchmark 4 Familles de Recommandation (`collaborative_als_and_markov.py`, `lambdarank_cross_sell.py`)** : `Popularity Prior` → `Markov Transition Matrix` $P(j \mid i)$ → `Implicit ALS` (factorisation matricielle latente) → **`LightGBM LambdaRank`** combinant profil client, transitions Markov et affinité ALS.
3. **Simulation Commerciale Anti-Spam (`ranking_and_antispam_metrics.py`)** : Évaluation de 4 plafonds de contact (`100 %`, `40 %`, `20 %`, `10 %`) sous économie unitaire réelle (`45 €` de marge / conversion vs `1.50 €` / contact).

#### C. Résultats Métriques Clés
- **Benchmark Ranking Hors-Temps (Mai 2016)** : **`LightGBM LambdaRank`** domine avec **`0.8309` MAP@7**, **`0.8731` NDCG@7**, **`91.28 %` Recall@3** et **`72.15 %` HitRate@1** (vs `0.7054` Markov, `0.6435` Popularité et `0.1186` ALS pur).
- **Simulation Anti-Spam** : Le `Mass Blast (100 %)` convertit à `2.18 %` pour une perte nette de **`-59 904 €`** ; le cap **`VIP Precision (Top 10 %)`** double la conversion à **`4.54 %`** (`526` conversions pour `11 581` envois) et génère **`+6 298.50 €`** de marge nette (**`+66 202 €`** d'amélioration).

<p align="center">
  <img src="images/bnbor_ranking_benchmark.png" alt="BNBOR Ranking Benchmark" width="88%" /><br/>
  <sub><b>Figure 1. Benchmark Learning-to-Rank (24 Produits).</b> Domination de LightGBM LambdaRank sur MAP@7 (0.8309) et NDCG@7 (0.8731).</sub>
</p>

#### D. Conclusion en Clair
> [!IMPORTANT]
> **Ce que montre l'étude concrètement** :
> 1. **En banque de détail, la trajectoire d'équipement bat le filtrage collaboratif pur** : Savoir quels produits le client détient déjà (transitions Markov) combiné à son profil dans un classeur `LambdaRank` prédit le bon prochain produit dans le Top 3 dans **91.3 %** des cas, là où l'ALS pur échoue sur un catalogue de 24 produits (`0.1186` MAP@7).
> 2. **Contacter 10 fois moins de clients fait passer la campagne de déficitaire à rentable** : Arroser toute la base fait perdre **59 904 €** en frais de contact ; ne cibler que les **10 %** les plus réceptifs supprime **90 % du spam**, double le taux d'achat (**4.54 %**) et dégage un bénéfice net de **+6 298 €**.

<p align="center">
  <img src="images/bnbor_antispam_conversion_frontier.png" alt="BNBOR Anti-Spam Frontier" width="88%" /><br/>
  <sub><b>Figure 2. Frontière Anti-Spam & Marge Commerciale.</b> Retournement de +66.2 K€ en plafonnant la pression commerciale.</sub>
</p>

---

### 10. [BKMTL - Bank Telemarketing: Call-Duration Leakage, Time Drift and Campaign Economics (UCI Bank Marketing 2008-2010)](https://github.com/elm-as/BKMTL)
> **Dépôt officiel** : [`elm-as/BKMTL`](https://github.com/elm-as/BKMTL) &bull; **Dashboard** : [`artifacts/dashboard.html`](https://github.com/elm-as/BKMTL/blob/main/artifacts/dashboard.html) &bull; **Cible** : `Souscription d'un Dépôt à Terme après Appel, Validation Temporelle & Rentabilité de la Campagne`

#### A. Problématique Marketing Bancaire
Une banque de détail appelle ses clients pour leur vendre un dépôt à terme. Le score qui désigne les clients à appeler doit être construit avec ce que l'on sait avant de composer le numéro, et continuer à fonctionner les mois suivants. Le jeu UCI Bank Marketing, l'un des plus utilisés en classification, viole ces deux conditions s'il est utilisé naïvement : il contient la durée de l'appel, et il couvre la crise de 2008-2010, pendant laquelle le taux de conversion est passé de 3 % à plus de 50 %.

#### B. Démarche : Calendrier Reconstruit, Trois Protocoles & Politiques d'Appel Chiffrées
1. **Données Réelles (`bank_marketing_loader.py`)** : `41 188` appels d'une banque portugaise (mai 2008 à novembre 2010), `12` doublons retirés ; l'année, absente du fichier, est reconstruite à partir de l'ordre des lignes et vérifiée sur la trajectoire de l'Euribor.
2. **Trois Jeux de Variables (`call_features.py`)** : avec durée d'appel (fuite), avant appel, avant appel sans variables macro ; la valeur sentinelle `pdays = 999` est remplacée par un indicateur.
3. **Trois Protocoles (`validation_protocols.py`)** : validation croisée mélangée à 5 plis, les mêmes prédictions restreintes aux appels du test temporel, et réestimation mensuelle qui prédit chaque mois à partir des seuls mois précédents (19 mois, `13 494` appels) ; régression logistique et LightGBM.
4. **Économie de la Campagne (`campaign_evaluation.py`)** : 6 € par appel et 75 € de marge par dépôt (hypothèses), seuil de rentabilité p ≥ 0.08 ; appeler tout le monde, appeler au-dessus du seuil, appeler les 30 % meilleurs scores du mois.

#### C. Résultats Métriques Clés
- **Fuite de la durée** : LightGBM passe de `0.80` à **`0.95`** d'AUC avec la durée ; la durée seule donne `0.82` (presque aucune souscription sous une minute, `49 %` au-delà de dix minutes).
- **Fuite du mélange des mois** : sur les mêmes appels, le LightGBM avant appel obtient `0.81` en validation mélangée et **`0.74`** en test temporel ; sans variables macro, l'écart tombe de `0.064` à `0.026`.
- **Calibration** : conversion observée `24.5 %` sur la période de test, probabilité moyenne prédite `19.3 %` ; en mars 2009 (`44.7 %` observé), tous les modèles prédisent moins de `7 %`.
- **Rentabilité** : appeler au-dessus du seuil rapporte **`160 782 €`** contre **`166 536 €`** en appelant tout le monde ; le modèle ne gagne qu'un mois sur 19 (mai 2009, conversion `9 %`).

<p align="center">
  <img src="images/bkmtl_leakage_protocols.png" alt="BKMTL Leakage and Protocols" width="88%" /><br/>
  <sub><b>Figure 1. Deux Fuites.</b> AUC de chaque modèle selon le protocole, et conversion par durée d'appel.</sub>
</p>

#### D. Conclusion en Clair
> [!IMPORTANT]
> **Ce que montre l'étude concrètement** :
> 1. **Les scores publiés sur ce jeu sont inatteignables en pratique** : la durée d'appel n'est connue qu'après l'appel, et la validation mélangée laisse les variables macro, constantes dans un mois, révéler le taux de conversion du mois.
> 2. **Bien classer ne suffit pas à gagner de l'argent** : avec une conversion proche de 25 %, presque tous les clients dépassent le seuil de rentabilité, et sauter les scores faibles fait perdre plus de dépôts que d'appels économisés.
> 3. **Quand déployer le score** : lorsque la conversion est faible ou que la capacité d'appel est fixée ; les 30 % meilleurs scores du mois apportent `41 %` des dépôts.

<p align="center">
  <img src="images/bkmtl_campaign_economics.png" alt="BKMTL Campaign Economics" width="88%" /><br/>
  <sub><b>Figure 2. Rentabilité par Politique.</b> Profit de chaque politique d'appel sur les mois de test, et écart mensuel avec « appeler tout le monde ».</sub>
</p>

---

### 11. [TLMKT - Bank Telemarketing: Call-Duration Leakage, the 2009 Market Shift and Who to Call Next (41 188 Calls)](https://github.com/elm-as/TLMKT)
> **Dépôt officiel** : [`elm-as/TLMKT`](https://github.com/elm-as/TLMKT) &bull; **Cible** : `Souscription d'un Dépôt à Terme, Prédite Avant l'Appel`

#### A. Problématique Marketing Bancaire
Une banque portugaise appelle ses clients pour placer un dépôt à terme. Qui appeler en priorité ? Données : UCI Bank Marketing (Moro et al., 2014), 41 188 appels de mai 2008 à novembre 2010, dans l'ordre chronologique, 11.3 % de souscriptions.

#### B. Démarche : Fuite par la Durée, Rupture de 2009 & Deux Protocoles
1. **Audit (`call_loader.py`)** : la durée d'appel n'est connue qu'après l'appel (médiane **`449`** s pour les souscripteurs contre **`164`** s) ; le taux de souscription passe de **`6.4 %`** à **`25.8 %`** entre les 75 % premiers et les 25 % derniers appels, quand l'Euribor s'effondre.
2. **Variables (`call_features.py`)** : avec la durée, avant l'appel, avant l'appel sans indicateurs macro.
3. **Modèles (`subscription_models.py`)** : logistique et LightGBM ; K-fold stratifié contre apprentissage sur le passé et test sur le dernier trimestre d'appels.

#### C. Résultats Métriques Clés
- **AUC LightGBM** : **`0.951`** dans le cadre habituel, **`0.800`** sans la durée, **`0.722`** sans la durée et testé dans le futur.
- **Ciblage** : appeler les 20 % de clients les mieux notés touche **`41 %`** des souscripteurs du trimestre suivant, soit une souscription tous les **`1.9`** appels (3.9 au hasard).

<p align="center">
  <img src="images/tlmkt_auc_by_setting.png" alt="TLMKT AUC by Setting" width="85%" /><br/>
  <sub><b>Figure 1. D'où Vient le Score.</b> AUC selon le jeu de variables et le protocole.</sub>
</p>

#### D. Conclusion en Clair
> [!IMPORTANT]
> **Ce que montre l'étude concrètement** :
> 1. **La durée d'appel fait l'essentiel du score publié** : elle n'existe pas au moment de décider qui appeler.
> 2. **Le marché de 2010 n'est pas celui de 2008** : il faut valider dans l'ordre du temps et réentraîner souvent.
> 3. **Le modèle reste rentable** : il divise par deux le nombre d'appels par souscription.

<p align="center">
  <img src="images/tlmkt_rate_over_time.png" alt="TLMKT Rate over Time" width="80%" /><br/>
  <sub><b>Figure 2. Rupture de 2009.</b> Taux de souscription par bloc de 1 000 appels.</sub>
</p>

---

### 12. [ATMLO - ATM Cash Liquidity & Replenishment Optimization (NN5 111 UK ATMs)](https://github.com/elm-as/ATMLO)
> **Dépôt officiel** : [`elm-as/ATMLO`](https://github.com/elm-as/ATMLO) &bull; **Dashboard** : [`artifacts/dashboard.html`](https://github.com/elm-as/ATMLO/blob/main/artifacts/dashboard.html) &bull; **Cible** : `Séries Hiérarchiques (MinT / Bottom-Up) & Optimisation CIT (s, S)`

#### A. Problématique Trésorerie DAB & Logistique Convoyeurs (CIT)
Sur les **111 distributeurs automatiques britanniques réels** du benchmark `NN5` (`791` jours consécutifs), la banque doit résoudre deux problèmes couplés : produire des prévisions de retraits **strictement cohérentes** du DAB individuel jusqu'au coffre national, et décider quand envoyer un fourgon blindé (`£180/passage`) en arbitrant entre le coût d'immobilisation du cash (`5.5 %/an`) et les pénalités de rupture de billets (`£250/£1K` + `£350` SLA).

#### B. Démarche : Hiérarchie 3 Niveaux, Réconciliation MinT & Politique `(s, S)`
1. **Hiérarchie Bancaire 118 Nœuds (`nn5_atm_loader.py`)** : Construction de la matrice de sommation $S \in \mathbb{R}^{118 \times 111}$ (`1` réseau national → `6` dépôts régionaux CIT → `111` DAB) avec découpage strict `679` j train / `56` j validation covariance / **`56` j test hors-temps**.
2. **Réconciliation Hiérarchique (`hierarchical_mint_forecaster.py`)** : Prévisions causales saisonnières (lags `1, 7, 14, 21, 28`, moyennes glissantes, sin/cos calendrier) réconciliées par `Bottom-Up`, `OLS` et **`MinT-Shrink`** (covariance rétrécie de Wickramasuriya estimée sur les résidus pré-test).
3. **Optimisation Stochastique d'Inventaire (`cit_inventory_optimizer.py`)** : Simulation sur `6 216` DAB-jours comparant calendrier hebdomadaire fixe, seuil réactif et politique dynamique **Newsvendor `(s, S)`** avec export du calendrier optimal des tournées CIT (`cit_optimal_schedule.csv`).

#### C. Résultats Métriques Clés
- **Réconciliation Hiérarchique (`56` jours OOT)** : Erreur de cohérence réduite de `£358.9K/j` (base incohérente) à **`0.00000000` exact** (`Bottom-Up`, `OLS`, `MinT-Shrink`), avec **`18.52 %` wMAPE** bas-niveau et RMSE réseau abaissée de `386.27 → 372.88`.
- **Économie de Gestion de Cash (`6 216` DAB-jours)** : La politique **Newsvendor `(s, S)`** abaisse le coût d'immobilisation de **`-50.7 %`** (`£114 057 → £56 206`), coupe les pénalités de rupture de **`-61.8 %`** (`£15 603 → £5 955`) et obtient le coût total minimal (**`£265 021`** vs `£269 520` fixe et `£413 759` réactif) à **`99.89 %` de disponibilité DAB**.

<p align="center">
  <img src="images/atmlo_hierarchical_forecast.png" alt="ATMLO Hierarchical Forecast" width="88%" /><br/>
  <sub><b>Figure 1. Prévision Hiérarchique 56 Jours (111 DAB).</b> Cohérence exacte 0.0000 sur les 118 nœuds du réseau.</sub>
</p>

#### D. Conclusion en Clair
> [!IMPORTANT]
> **Ce que montre l'étude concrètement** :
> 1. **Prévoir chaque DAB séparément crée des écarts de trésorerie de £359 000 par jour** : Sans réconciliation hiérarchique, la somme des prévisions individuelles ne correspond jamais au besoin du coffre national. La réconciliation garantit un équilibre exact au centime près tout en améliorant la précision globale.
> 2. **Charger au bon moment divise par deux l'argent qui dort dans les machines** : Remplacer les tournées hebdomadaires rigides par une politique Newsvendor `(s, S)` pilotée par la prévision réduit de **50.7 %** le cash immobilisé et de **61.8 %** les pénalités de rupture, tout en gardant les distributeurs disponibles **99.89 %** du temps.

<p align="center">
  <img src="images/atmlo_cit_cost_optimization.png" alt="ATMLO CIT Cost Optimization" width="88%" /><br/>
  <sub><b>Figure 2. Optimisation des Coûts CIT & SLA DAB.</b> -50.7 % de coût d'immobilisation à 99.89 % de disponibilité.</sub>
</p>

---

## Marchés, ALM & Macroéconomie (13-22)

### 13. [MRVAR - Market Risk VaR/ES & Basel FRTB Backtesting (Multi-Asset Book 2003-2025)](https://github.com/elm-as/MRVAR)
> **Dépôt officiel** : [`elm-as/MRVAR`](https://github.com/elm-as/MRVAR) &bull; **Dashboard** : [`artifacts/dashboard.html`](https://github.com/elm-as/MRVAR/blob/main/artifacts/dashboard.html) &bull; **Cible** : `Risque de Marché, VaR/ES, Backtesting Bâle & Capital FRTB`

#### A. Problématique Risque de Marché & Capital Réglementaire
Une salle de marché doit chaque jour annoncer une perte maximale probable (VaR 99 %) et, depuis la FRTB, une perte moyenne au-delà de ce seuil (Expected Shortfall 97.5 %). Le régulateur vérifie ensuite le nombre de jours où la perte réelle a dépassé la VaR : trop d'exceptions et le multiplicateur de capital augmente (zone jaune/rouge). Quel modèle de VaR choisir sur un portefeuille multi-actifs de `$100M` pour être juste en crise sans immobiliser trop de capital ?

#### B. Démarche : 5 Modèles de VaR, Backtesting Statistique & Capital Bâle 2.5 / FRTB
1. **Portefeuille Multi-Actifs Réel (`yahoo_market_loader.py`)** : `8` instruments Yahoo Finance (actions US/Europe/émergents, Treasuries 7–10 ans et 20 ans+, crédit IG, or, EUR/USD) de `2003` à `2025`, soit **`5 748` jours de P&L**.
2. **Cinq Modèles Concurrents (`var_es_forecasters.py`)** : Historique 250 j, *Age-Weighted* BRW (`λ = 0.98`), EWMA Normal RiskMetrics, `GARCH(1,1)`-Student t (fenêtre 750 j, ré-estimé tous les 21 j) et *Filtered Historical Simulation*.
3. **Backtesting Hors-Échantillon `2008–2025` (`basel_backtesting.py`)** : `4 683` jours, tests de Kupiec (couverture) et Christoffersen (indépendance), feux tricolores Bâle sur fenêtre glissante de 250 j, test ES d'Acerbi-Székely `Z2`, puis capital Bâle 2.5 (`VaR + sVaR`) et FRTB (`ES` √10).

#### C. Résultats Métriques Clés
- **Modèle Retenu : BRW Age-Weighted** : `61` exceptions (`1.30 %` vs `1 %` attendu, Kupiec `p = 0.047`), **`0 %` de jours en zone rouge**, capital Bâle 2.5 **`$14.31M`** soit **`-10.1 %`** vs l'historique simple (`$15.93M`).
- **EWMA Normal sous-estime les queues** : `85` exceptions (`1.82 %`), `3.68 %` des jours en zone rouge et pire test ES (`Z2 = -0.569`).
- **Crises** : sur GFC / Euro / COVID / 2022, l'historique simple accumule `8 / 7 / 8 / 8` exceptions contre `3 / 3 / 5 / 6` pour BRW et `4 / 5 / 4 / 3` pour FHS ; pire perte journalière **`$5.48M`** (COVID).

<p align="center">
  <img src="images/mrvar_pnl_var_exceptions.png" alt="MRVAR P&L, VaR and Exceptions" width="88%" /><br/>
  <sub><b>Figure 1. P&L Quotidien vs VaR 99 % (2008–2025).</b> Exceptions par modèle concentrées sur GFC, COVID et 2022.</sub>
</p>

#### D. Conclusion en Clair
> [!IMPORTANT]
> **Ce que montre l'étude concrètement** :
> 1. **Aucun modèle n'est parfait, mais certains réagissent mieux aux crises** : Tous les modèles dépassent légèrement le taux d'exceptions attendu et regroupent leurs erreurs en période de stress (aucun ne passe le test d'indépendance). Pondérer davantage les jours récents (BRW) suffit pourtant à ne jamais passer en zone rouge Bâle.
> 2. **Mieux modéliser coûte moins cher en capital** : Le modèle BRW réduit le capital de marché de `10.1 %` par rapport à l'historique simple tout en faisant moins d'erreurs, alors que la loi normale (EWMA) semble économe mais se fait pénaliser en zone rouge `3.7 %` du temps.

<p align="center">
  <img src="images/mrvar_basel_traffic_light.png" alt="MRVAR Basel Traffic Light" width="88%" /><br/>
  <sub><b>Figure 2. Feux Tricolores Bâle sur 250 Jours Glissants.</b> BRW et FHS ne touchent jamais la zone rouge.</sub>
</p>

---

### 14. [YCFMD - Yield-Curve Factor Modelling, Forecasting & IRRBB Gap Analysis (US Treasury 2001-2025)](https://github.com/elm-as/YCFMD)
> **Dépôt officiel** : [`elm-as/YCFMD`](https://github.com/elm-as/YCFMD) &bull; **Dashboard** : [`artifacts/dashboard.html`](https://github.com/elm-as/YCFMD/blob/main/artifacts/dashboard.html) &bull; **Cible** : `Taux d'Intérêt, Nelson-Siegel-Svensson, Diebold-Li & Scénarios IRRBB BCBS 368`

#### A. Problématique Courbe des Taux & Risque de Taux du Banking Book
Trésoriers et équipes ALM utilisent la courbe des taux pour trois choses : actualiser les flux (il faut une courbe lisse), prévoir les taux (budget, couverture) et stress-tester la valeur économique des fonds propres (EVE) face aux six chocs réglementaires de Bâle. Peut-on prévoir la courbe mieux que « rien ne bouge » ? Et la sensibilité d'une banque dépend-elle du niveau de départ des taux ?

#### B. Démarche : Ajustements Mensuels, Tournoi de Prévision & Six Chocs BCBS 368
1. **Courbes Réelles (`fred_treasury_loader.py`)** : **`293`** courbes de fin de mois du Trésor américain (`11` maturités, 1 mois à 30 ans, `2001–2025`, FRED).
2. **Modèles de Courbe (`nelson_siegel_models.py`)** : Nelson-Siegel à la Diebold-Li (`λ = 0.7308`/an) par MCO, Svensson par moindres carrés non linéaires bornés, ACP des variations mensuelles.
3. **Tournoi de Prévision sans Fuite (`diebold_li_forecaster.py`)** : fenêtre croissante depuis décembre 2010, horizons `1 / 6 / 12` mois, AR(1) par facteur et VAR(1) joint contre la marche aléatoire.
4. **IRRBB (`irrbb_gap_scenarios.py`)** : banque stylisée (dépôts cœur de bêta `0.33` repris de DEPRN), gap de refixation, six scénarios BCBS 368 avec plancher post-choc, ΔEVE et ΔNII à décembre 2021 (taux quasi nuls) et décembre 2025.

#### C. Résultats Métriques Clés
- **Ajustement** : erreur médiane **`9.5 bps`** en Nelson-Siegel, **`3.3 bps`** en Svensson ; trois facteurs expliquent **`96.3 %`** des variations (`69.9 / 20.5 / 5.8 %`).
- **Prévision (RMSE moyen, bps)** : à 12 mois, marche aléatoire `108.7`, Diebold-Li `114.8`, **VAR(1) `104.5`** ; à 1 mois la marche aléatoire gagne (`20.9` vs `23.6`). Le gain du VAR se concentre sur le court terme (1 mois à 12 mois : `106` vs `134` bps).
- **ΔEVE / Tier 1 sous `+200 bps`** : **`-19.9 %`** sur la courbe de décembre 2021 (au-delà du seuil de surveillance de `15 %`) contre **`-14.3 %`** sur celle de décembre 2025, pour un bilan identique ; ΔNII seulement `-5 bps` d'actifs.

<p align="center">
  <img src="images/ycfmd_curve_factors.png" alt="YCFMD Curve Surface and Factors" width="88%" /><br/>
  <sub><b>Figure 1. Surface des Taux US 2001–2025.</b> Facteurs niveau / pente / courbure et erreur d'ajustement NS vs Svensson.</sub>
</p>

#### D. Conclusion en Clair
> [!IMPORTANT]
> **Ce que montre l'étude concrètement** :
> 1. **« Les taux ne bougeront pas » reste une prévision redoutable** : Le modèle de Diebold-Li, référence académique, fait moins bien que la simple reconduction des taux actuels à tous les horizons sur 2011–2025, une période dominée par les changements de régime de la Fed. Seul le VAR joint gagne un peu, et seulement sur les taux courts à 6–12 mois.
> 2. **La même banque passe ou échoue le test réglementaire selon le niveau des taux** : Avec un bilan identique, une hausse de `+200 bps` détruit `19.9 %` des fonds propres quand les taux partent de zéro (fin 2021) mais `14.3 %` quand ils partent de 4 % (fin 2025). Les banques qui ont allongé leur duration à taux nuls étaient les plus exposées précisément au moment où la Fed a monté ses taux.

<p align="center">
  <img src="images/ycfmd_irrbb_scenarios.png" alt="YCFMD IRRBB Scenarios" width="88%" /><br/>
  <sub><b>Figure 2. Scénarios IRRBB BCBS 368.</b> Courbes choquées, gap de refixation et ΔEVE à taux bas (2021) vs taux normaux (2025).</sub>
</p>

---

### 15. [DEPRN - Deposit Runoff & Non-Maturity Deposit Behavioural Modelling (FDIC 4,912 Banks + FRED)](https://github.com/elm-as/DEPRN)
> **Dépôt officiel** : [`elm-as/DEPRN`](https://github.com/elm-as/DEPRN) &bull; **Dashboard** : [`artifacts/dashboard.html`](https://github.com/elm-as/DEPRN/blob/main/artifacts/dashboard.html) &bull; **Cible** : `ALM, Bêtas de Dépôts, Fuite de Dépôts 2023 & NMD Bâle (BCBS 368)`

#### A. Problématique ALM : Que Valent Vraiment les Dépôts à Vue ?
Les dépôts sans échéance (comptes courants, épargne) financent l'essentiel des banques. Leur comportement détermine la marge d'intérêt (quelle part des hausses de taux faut-il reverser aux déposants ?) et le risque de liquidité (combien peuvent partir en un trimestre, comme en mars 2023 ?). Les régulateurs (BCBS 368) imposent de découper ces dépôts en une part stable « cœur » et une part volatile. Comment mesurer ces comportements sur données réelles, banque par banque ?

#### B. Démarche : Panel FDIC 2019–2025, Bêtas de Cycle & Alerte de Fuite Hors-Temps
1. **Panel Réglementaire (`fdic_fred_deposit_loader.py`)** : API FDIC BankFind, **`109 127`** bilans trimestriels de **`4 912`** banques (`2019Q4–2025Q4`) : dépôts non assurés, à vue, MMDA, épargne, à terme, titres, fonds propres ; croisés avec FRED (Fed Funds, taux d'épargne et CD nationaux).
2. **Bêtas de Dépôts (`deposit_beta_models.py`)** : bêta de cycle `2022–2023` (Fed Funds `+5.25 pts`) par banque, bêtas cumulés à retards distribués et régression pondérée des déterminants.
3. **Alerte de Fuite (`deposit_runoff_models.py`)** : prédiction d'une fuite de dépôts `> 5 %` en un trimestre, entraînement 2021–2022 puis test hors-temps 2023–2025 (logistique vs LightGBM).
4. **NMD Bâle (`nmd_irrbb_evaluation.py`)** : segmentation retail / mixte / wholesale, part cœur plafonnée BCBS 368, maturité comportementale et sensibilité EVE à `+200 bps`.

#### C. Résultats Métriques Clés
- **Bêtas de Cycle** : secteur **`0.441`**, médiane bancaire **`0.325`** (taux d'épargne national seulement `0.074`) ; la part de dépôts à terme (`+0.477`) et la part non assurée (`+0.189`) font monter le bêta, les titres le font baisser (`-0.315`) ; `R² = 0.41`.
- **Alerte Hors-Temps** : LightGBM **`0.658` AUC** et **`24.1 %`** des fuites captées dans le Top décile (logistique `0.661` AUC, naïf `0.607`).
- **Choc 2023Q1** : le taux de fuite passe de **`5.9 %`** (banques les moins exposées aux non-assurés) à **`18.3 %`** (les plus exposées), soit **×3.1**.
- **EVE `+200 bps`** : `$591.3B` au total ; le segment wholesale (`$14.9T`) n'a que `50 %` de dépôts cœur.

<p align="center">
  <img src="images/deprn_deposit_beta_cycle.png" alt="DEPRN Deposit Beta Cycle" width="88%" /><br/>
  <sub><b>Figure 1. Bêtas de Dépôts sur le Cycle 2022–2023.</b> Transmission partielle et différée des hausses de la Fed.</sub>
</p>

#### D. Conclusion en Clair
> [!IMPORTANT]
> **Ce que montre l'étude concrètement** :
> 1. **Les banques ont reversé moins de la moitié des hausses de taux** : Quand la Fed a monté ses taux de `5.25` points, le coût moyen des dépôts n'a suivi qu'à `44 %`, et à peine `7 %` pour un livret d'épargne type. C'est cette inertie qui fait la valeur des dépôts pour une banque, mais elle s'érode quand la clientèle est professionnelle ou non assurée.
> 2. **Les dépôts non assurés sont le carburant des paniques bancaires** : Au premier trimestre 2023, les banques les plus dépendantes des dépôts non assurés ont subi trois fois plus de fuites que les autres. Un modèle simple entraîné avant 2023 repère un quart des fuites en surveillant seulement 10 % des banques.

<p align="center">
  <img src="images/deprn_runoff_2023.png" alt="DEPRN Deposit Runoff 2023" width="88%" /><br/>
  <sub><b>Figure 2. Fuite des Dépôts 2023.</b> Incidence par quintile de dépôts non assurés et performance hors-temps.</sub>
</p>

---

### 16. [BSSTE - Banking Systemic Stress-Testing & Insolvency Early Warning (FDIC + FRED)](https://github.com/elm-as/BSSTE)
> **Dépôt officiel** : [`elm-as/BSSTE`](https://github.com/elm-as/BSSTE) &bull; **Dashboard** : [`artifacts/dashboard.html`](https://github.com/elm-as/BSSTE/blob/main/artifacts/dashboard.html) &bull; **Cible** : `Supervision Bancaire, VAR/IRF, CAMELS 4–8Q & Stress-Test IRRBB`

#### A. Problématique ALM & Risque Systémique (Scénario SVB 2023)
La faillite éclair de *Silicon Valley Bank*, *Signature Bank* et *First Republic* en 2023 a révélé la vulnérabilité des bilans bancaires à la conjonction d'une hausse rapide des taux d'intérêt (moins-values latentes sur obligations longues/MBS) et d'une forte part de dépôts non assurés. Comment quantifier la transmission macro-financière des taux, détecter les banques en détresse **4 à 8 trimestres avant faillite** et stress-tester les fonds propres Tier 1 du secteur ?

#### B. Démarche : Données Réglementaires FDIC + FRED, VAR/IRF & Chocs IRRBB
1. **Collecte Réglementaire Directe (`fdic_fred_loader.py`)** : Ingestion en direct via l'API publique **FDIC BankFind** (`588` faillites 2000–2024, `5 284` bilans trimestriels Call Reports incluant SVB `CERT 24735`) croisée avec `119` trimestres **FRED** (`FEDFUNDS`, `DGS10`, `DGS2`, `UNRATE`).
2. **Économétrie Macro `VAR(4)` & Alerte Avancée 4–8Q (`macro_var_and_ews.py`)** : Estimation d'un `VAR(4)` avec fonctions de réponse impulsionnelle orthogonales (`12` trimestres) et benchmark hors-temps (`2008–2014` train → `2015–2024` test, purge stricte des trimestres post-faillite) entre `Banking Z-Score`, `Logistic CAMELS` et `LightGBM CAMELS+IRRBB`.
3. **Stress-Test Bilan IRRBB (`balance_sheet_stress_test.py`)** : Réévaluation *mark-to-market* des portefeuilles obligataires `2022Q4` (duration modifiée `5.5` ans MBS / `4.0` ans autres titres) sous chocs parallèles de **`+100 / +200 / +300 bps`**.

#### C. Résultats Métriques Clés
- **Alerte Avancée 4–8 Trimestres (OOT `2015–2024`)** : `Banking Z-Score` atteint **`0.8603` ROC-AUC**, `Logistic CAMELS` obtient la meilleure **PR-AUC (`0.6777`)**, et `LightGBM CAMELS+IRRBB` capture **`53.92 %`** des faillites dans le Top décile.
- **Stress-Test Bilan `2022Q4` (`+100 / +200 / +300 bps`)** :
  - `+100 bps` : `$191.3B` de pertes MTM, `12` banques `< 4 %` Tier 1, SVB Tier 1 `7.96 % → 5.21 %`.
  - `+200 bps` : `$382.6B` de pertes MTM, `23` banques `< 4 %` Tier 1, SVB passe sous le seuil réglementaire (`2.29 %`).
  - **`+300 bps`** : **`$573.9B`** de pertes MTM, **`40` banques sous 4 % Tier 1 (`$2.59T` d'actifs)**, et **Silicon Valley Bank tombe à `-0.81 %` (techniquement insolvable)**.

<p align="center">
  <img src="images/bsste_tier1_rate_shock_stress.png" alt="BSSTE Tier 1 Rate Shock Stress" width="88%" /><br/>
  <sub><b>Figure 1. Stress-Test Taux (+100/+200/+300 bps).</b> $573.9B de pertes MTM sectorielles et insolvabilité de SVB (-0.81 % Tier 1).</sub>
</p>

#### D. Conclusion en Clair
> [!IMPORTANT]
> **Ce que montre l'étude concrètement** :
> 1. **La faillite de Silicon Valley Bank était lisible dans son bilan un trimestre avant la crise** : Dès fin décembre 2022, appliquer un choc de taux de `+300 bps` sur son portefeuille d'obligations efface l'intégralité de ses fonds propres (`-0.81 %` de Tier 1), alors que **86.4 %** de ses dépôts n'étaient pas assurés.
> 2. **Les ratios prudentiels simples restent un radar fiable d'une crise à l'autre** : Entraînés uniquement avant 2015, le Z-Score bancaire (`0.860` AUC) et les modèles CAMELS (`53.9 %` des faillites captées dans le Top 10 %) repèrent efficacement les établissements fragiles 1 à 2 ans avant leur chute.

<p align="center">
  <img src="images/bsste_sector_fragility_map.png" alt="BSSTE 2022Q4 Sector Fragility Map" width="88%" /><br/>
  <sub><b>Figure 2. Carte de Fragilité Bancaire US (2022Q4).</b> SVB, Signature et First Republic isolées dans la zone de danger pré-crise.</sub>
</p>

---

### 17. [PTFOS - Out-of-Sample Portfolio Construction: Optimizers vs 1/N (49 US Industries 1969-2026)](https://github.com/elm-as/PTFOS)
> **Dépôt officiel** : [`elm-as/PTFOS`](https://github.com/elm-as/PTFOS) &bull; **Dashboard** : [`artifacts/dashboard.html`](https://github.com/elm-as/PTFOS/blob/main/artifacts/dashboard.html) &bull; **Cible** : `Allocation d'Actifs, Shrinkage Ledoit-Wolf, Parité de Risque, HRP & Coûts de Transaction`

#### A. Problématique Gestion de Portefeuille & Erreur d'Estimation
L'optimisation moyenne-variance est optimale si l'on connaît les rendements espérés et les covariances. En pratique on les estime, et l'erreur d'estimation peut suffire à ce qu'une simple répartition égale (1/N) fasse aussi bien (DeMiguel, Garlappi & Uppal, 2009). Shrinkage, contraintes, parité de risque et clustering hiérarchique ont été proposés comme remèdes. Lequel bat vraiment 1/N, une fois les transactions payées ?

#### B. Démarche : Backtest Glissant, Huit Règles d'Allocation & Tests Statistiques
1. **Données Réelles (`ken_french_loader.py`)** : **`49`** portefeuilles sectoriels américains pondérés par la capitalisation, mensuels de juillet 1969 à septembre 2026 (**`687`** mois), cinq facteurs Fama-French, momentum et taux sans risque (Ken French Data Library).
2. **Backtest Hors-Échantillon (`rolling_backtest.py`)** : chaque mois, ré-estimation sur les `120` mois précédents uniquement, poids tenus le mois suivant, **`567`** mois hors-échantillon (1979-07 à 2026-09) ; rotation mesurée après dérive des poids et facturée **`50 bps`**.
3. **Huit Règles (`portfolio_weight_rules.py`, `hierarchical_risk_parity.py`)** : 1/N, inverse volatilité, moyenne-variance long-only, variance minimale (covariance empirique, Ledoit-Wolf, long-only), parité de risque ERC (Spinu), HRP (López de Prado).
4. **Évaluation (`performance_statistics.py`, `factor_attribution.py`)** : Sharpe net, test de Jobson-Korkie corrigé par Memmel contre 1/N, équivalent certain, drawdown maximal, régression sur 5 facteurs + momentum avec erreurs Newey-West.

#### C. Résultats Métriques Clés
- **Sharpe net de coûts** : 1/N **`0.544`**, marché `0.570`, meilleure règle **variance minimale long-only (Ledoit-Wolf) `0.590`**, non significativement différente de 1/N (**`p = 0.60`**) ; la parité de risque fait `0.568` (`p = 0.042`, séries corrélées à `99.7 %`).
- **Coût de la rotation** : la variance minimale empirique passe de **`0.487`** brut à **`0.133`** net, avec `83 %` du portefeuille renouvelé chaque mois ; le shrinkage ramène la rotation à `38 %`, la contrainte long-only à `7 %`.
- **Risque** : drawdown maximal **`-38.8 %`** pour la variance minimale long-only contre **`-52.8 %`** pour 1/N, volatilité `12.2 %` contre `16.5 %`, meilleur équivalent certain (`3.48 %` contre `2.18 %`).
- **Attribution** : aucune règle n'a d'alpha positif sur 6 facteurs ; la variance minimale long-only s'explique par un bêta de `0.72` et des expositions rentabilité (RMW `0.19`) et investissement conservateur (CMA `0.27`).

<p align="center">
  <img src="images/ptfos_sharpe_turnover_costs.png" alt="PTFOS Sharpe and Turnover" width="88%" /><br/>
  <sub><b>Figure 1. Sharpe Avant et Après Coûts.</b> Plus une règle fait tourner le portefeuille, plus les coûts effacent son avantage.</sub>
</p>

#### D. Conclusion en Clair
> [!IMPORTANT]
> **Ce que montre l'étude concrètement** :
> 1. **Répartir également reste très difficile à battre** : Sur 47 ans testés sans regarder le futur, aucun optimiseur ne fait mieux que 1/N de façon convaincante. Les optimiseurs les plus « intelligents » réagissent au bruit des données passées, changent de portefeuille chaque mois et paient ces transactions.
> 2. **Ce que l'optimisation apporte, c'est moins de pertes, pas plus de rendement** : Le portefeuille de variance minimale sans vente à découvert a perdu au pire `39 %` contre `53 %` pour 1/N. Mais ce n'est pas un talent caché : il penche vers les secteurs peu volatils, rentables et prudents, une exposition que l'on peut acheter directement.

<p align="center">
  <img src="images/ptfos_wealth_drawdowns.png" alt="PTFOS Wealth and Drawdowns" width="88%" /><br/>
  <sub><b>Figure 2. Richesse et Drawdowns Hors-Échantillon.</b> 1 $ investi en juillet 1979, net de coûts.</sub>
</p>

---

### 18. [EQPRD - Predicting the US Equity Premium Out of Sample: Goyal-Welch Predictors, Combinations and Machine Learning (1965-2023)](https://github.com/elm-as/EQPRD)
> **Dépôt officiel** : [`elm-as/EQPRD`](https://github.com/elm-as/EQPRD) &bull; **Dashboard** : [`artifacts/dashboard.html`](https://github.com/elm-as/EQPRD/blob/main/artifacts/dashboard.html) &bull; **Cible** : `Rendement Excédentaire Mensuel du Marché Américain, 706 Prévisions Hors-Échantillon & Utilité Investisseur`

#### A. Problématique Allocation d'Actifs
Les gérants et les fonds de pension fixent leur exposition aux actions en partie à partir d'une prévision des rendements futurs. Des dizaines d'articles trouvent que les ratios de valorisation ou les taux prédisent la prime de risque dans l'échantillon. Goyal et Welch (2008) ont montré que presque aucun n'aurait aidé un investisseur en temps réel ; Campbell et Thompson (2008) puis Rapach, Strauss et Zhou (2010) ont répondu que des restrictions simples et des combinaisons de prévisions y parviennent.

#### B. Démarche : Prédicteurs Décalés, Réestimation Annuelle & Test de Clark-West
1. **Données Réelles (`market_data_loader.py`)** : fichier de Shiller, facteurs Fama-French et séries FRED (taux à 3 mois, spreads BAA et AAA, récessions NBER).
2. **Onze Prédicteurs avec Délais de Publication (`predictor_panel.py`)** : dividendes et bénéfices décalés de 3 mois, inflation de 1 mois ; dividend-price, earnings-price, CAPE, taux court, écart de terme, spread de défaut et autres.
3. **Prévisions Hors-Échantillon (`expanding_forecasts.py`)** : fenêtre croissante depuis 1934, réestimation chaque janvier ; 11 régressions univariées, régression complète, moyenne des prévisions (avec et sans troncature de Campbell-Thompson), ridge et forêt aléatoire. Référence : moyenne historique.
4. **Évaluation (`forecast_evaluation.py`)** : R² hors-échantillon, test de Clark-West, sous-périodes, mois de récession et d'expansion, rendement équivalent certain d'un investisseur moyenne-variance (gamma = 3) net de coûts.

#### C. Résultats Métriques Clés
- **Prédicteurs seuls** : 3 sur 11 seulement battent la moyenne historique (taux court `0.24 %`, écart de terme `0.16 %`, spread de défaut `0.06 %`).
- **Combinaison** : **`0.60 %`** de R² avec troncature (Clark-West **`p = 0.005`**), `0.57 %` sans.
- **Flexibilité** : régression complète **`-4.77 %`**, ridge `-1.48 %`, forêt aléatoire `-1.39 %`.
- **Récessions** : dividend-price `2.16 %`, écart de terme `2.93 %`, taux court `1.89 %` de R² pendant les mois de récession NBER.
- **Investisseur** : gain net de coûts de **`+212 bps`** par an avec l'écart de terme, `+94 bps` avec la combinaison ; `-85 bps` avec dividend-price et `-121 bps` avec le CAPE.

<p align="center">
  <img src="images/eqprd_r2_oos_regimes.png" alt="EQPRD R2 OOS and Regimes" width="88%" /><br/>
  <sub><b>Figure 1. R² Hors-Échantillon.</b> Chaque prédicteur et modèle contre la moyenne historique, et R² en récession et en expansion.</sub>
</p>

#### D. Conclusion en Clair
> [!IMPORTANT]
> **Ce que montre l'étude concrètement** :
> 1. **Goyal et Welch ont toujours raison** : sur 59 ans de prévisions en temps réel, les ratios de valorisation célèbres ne battent pas la moyenne historique, et ajouter de la flexibilité (régression complète, ridge, forêt) aggrave les choses.
> 2. **Faire la moyenne est la réponse robuste** : elle rétrécit chaque signal vers la moyenne et bat la référence dans les deux sous-périodes. La prévisibilité se concentre dans les récessions.
> 3. **Un R² minuscule peut valoir beaucoup** : quelques dixièmes de pour cent de R² suffisent à rapporter 1 à 2 points de rendement par an à un investisseur qui ajuste son exposition.

<p align="center">
  <img src="images/eqprd_investor_value.png" alt="EQPRD Investor Value" width="88%" /><br/>
  <sub><b>Figure 2. Valeur pour l'Investisseur.</b> Gain en rendement équivalent certain net de coûts, et poids actions choisi selon chaque prévision.</sub>
</p>

---

### 19. [INFMD - US Inflation Forecasting: Random Forest vs Shrinkage vs Random Walk (FRED-MD 1959-2025)](https://github.com/elm-as/INFMD)
> **Dépôt officiel** : [`elm-as/INFMD`](https://github.com/elm-as/INFMD) &bull; **Dashboard** : [`artifacts/dashboard.html`](https://github.com/elm-as/INFMD/blob/main/artifacts/dashboard.html) &bull; **Cible** : `Inflation CPI Américaine à 1, 3, 6 et 12 Mois, Hors-Échantillon 1990-2025 & Choc 2021-2022`

#### A. Problématique Prévision d'Inflation & Référence Naïve
Banques centrales, desks obligataires et fonds de pension ont besoin de prévoir l'inflation, et la barre est haute : depuis Atkeson et Ohanian (2001), on sait que la règle « l'inflation de l'an prochain sera celle de l'an passé » bat la plupart des modèles. Le machine learning fait-il mieux sur la base macroéconomique FRED-MD, à quels horizons, dans quelles décennies, et qu'a-t-il vu venir en 2021 ?

#### B. Démarche : Panel FRED-MD Stationnarisé & Ré-estimation Annuelle Sans Regard vers l'Avenir
1. **Données Réelles (`fred_md_loader.py`, `stationary_transforms.py`)** : base FRED-MD de la Fed de Saint-Louis, `126` séries mensuelles de 1959 à septembre 2025 ; chaque série est rendue stationnaire par son code McCracken-Ng, `5` séries lacunaires sont retirées, soit **`121` prédicteurs** plus `12` retards d'inflation et `8` facteurs ACP.
2. **Six Modèles (`inflation_forecasters.py`)** : marche aléatoire d'Atkeson-Ohanian (moyenne des 12 derniers mois), AR direct à retards choisis par BIC, modèle à facteurs de Stock-Watson, ridge, LASSO et forêt aléatoire (Medeiros et al., 2021).
3. **Hors-Échantillon Strict (`pseudo_out_of_sample.py`)** : chaque mois de janvier depuis 1990, les modèles sont ré-estimés sur les seuls mois dont la cible est déjà connue ; standardisation et facteurs ACP sont recalculés sur ces mois uniquement, puis les 12 mois suivants sont prévus. Au total **`1 694`** prévisions.
4. **Évaluation (`forecast_evaluation.py`)** : RMSE relatif à la marche aléatoire sur 1990-2025 et trois sous-périodes, tests de Diebold-Mariano (variance de Newey-West, correction petits échantillons), gains cumulés, biais pendant le choc 2021-2022.

#### C. Résultats Métriques Clés
- **Forêt aléatoire** : seul modèle qui bat la marche aléatoire à **tous** les horizons, RMSE relatif `0.90` à 1 mois et **`0.84`** à 12 mois (Diebold-Mariano p = `0.0003` à `0.044`).
- **Ridge & LASSO** : les meilleurs à 1 mois (`0.88`), mais **moins bons que la marche aléatoire à 12 mois** (`1.08` et `1.07`) ; le modèle à facteurs aussi (`1.04`).
- **Selon la décennie** : à 12 mois, rien ne bat la marche aléatoire sur 1990-2007 (forêt `0.97`, p = `0.80`) ; fin 2008, ridge, LASSO et facteurs prévoyaient **3 à 7 % de déflation** alors que l'inflation réalisée a été de +1 à +2.6 %.
- **Choc 2021-2022** : pour les prévisions faites entre mi-2020 et mi-2022, tous les modèles sous-estiment l'inflation de **`1.4` à `2.1` points** en moyenne ; la forêt plafonne à `7.2 %` contre un pic réalisé de `8.6 %`.

<p align="center">
  <img src="images/infmd_relative_rmse.png" alt="INFMD Relative RMSE" width="88%" /><br/>
  <sub><b>Figure 1. Erreur Relative à la Marche Aléatoire.</b> RMSE relatif de chaque modèle par horizon (1990-2025) et, à 12 mois, par période.</sub>
</p>

#### D. Conclusion en Clair
> [!IMPORTANT]
> **Ce que montre l'étude concrètement** :
> 1. **La forêt aléatoire est le seul modèle qui bat durablement la règle naïve** : elle réduit l'erreur à un an de 16 %, surtout parce qu'elle ne s'est pas emballée en 2008-2009. Une forêt fait la moyenne d'inflations déjà observées et ne peut pas extrapoler au-delà, là où les modèles linéaires ont transformé la chute du pétrole en déflation.
> 2. **Aucun modèle n'a vu venir 2021-2022** : tous ont suivi l'inflation avec environ un an de retard. La moitié de ce qu'utilise la forêt à un an, ce sont les derniers mois d'inflation eux-mêmes ; un tel modèle suit un choc d'offre, il ne l'anticipe pas.

<p align="center">
  <img src="images/infmd_surge_cumulative.png" alt="INFMD Surge and Cumulative Gains" width="88%" /><br/>
  <sub><b>Figure 2. Choc 2021-2022 & Gains Cumulés.</b> Prévisions à 12 mois contre l'inflation réalisée depuis 2015, et gain cumulé de chaque modèle face à la marche aléatoire.</sub>
</p>

---

### 20. [RCPRB - US Recession Probabilities in Pseudo Real Time: Yield-Curve Probit vs Logit and LightGBM (1980-2026)](https://github.com/elm-as/RCPRB)
> **Dépôt officiel** : [`elm-as/RCPRB`](https://github.com/elm-as/RCPRB) &bull; **Dashboard** : [`artifacts/dashboard.html`](https://github.com/elm-as/RCPRB/blob/main/artifacts/dashboard.html) &bull; **Cible** : `Probabilité de Récession NBER à 3, 6 et 12 Mois, Délais d'Alerte & Fausses Alertes`

#### A. Problématique Scénarios Macroéconomiques
Les banques pondèrent leurs scénarios IFRS 9, les trésoriers leurs couvertures et les banques centrales leur politique en partie selon la probabilité d'une récession. La Fed de New York publie une telle probabilité à partir de la seule courbe des taux. De 2022 à 2024, la courbe est restée inversée pendant deux ans et aucune récession n'est venue.

#### B. Démarche : Indicateurs Décalés, Délai d'Annonce NBER & Quatre Modèles
1. **Données Réelles (`fred_macro_loader.py`)** : 9 séries FRED (taux, spreads, chômage, emploi, production, mises en chantier, indicateur NBER) et le rendement du marché Fama-French ; le chômage d'octobre 2025, jamais publié (shutdown), est reporté du mois précédent.
2. **Huit Indicateurs (`recession_features.py`)** : écart de terme, spread de crédit, variation des fed funds, rendement boursier, écart de Sahm, emploi, production, mises en chantier ; données macro décalées d'un mois.
3. **Pseudo Temps Réel (`pseudo_real_time.py`, `recession_classifiers.py`)** : réestimation chaque janvier depuis 1980 sur les seules étiquettes que le NBER aurait déjà annoncées (délai de 12 mois) ; probit sur l'écart de terme, probit financier, logit et LightGBM sur tout.
4. **Évaluation (`recession_evaluation.py`)** : AUC, score de Brier, délai d'alerte aux seuils 30 % et 50 % avant chaque récession, mois de fausse alerte, déclenchement de la règle de Sahm.

#### C. Résultats Métriques Clés
- **À 3 mois** : LightGBM **`0.92`** d'AUC (Brier skill `+40 %`) ; le probit sur la courbe seule `0.50`.
- **À 12 mois** : le probit sur la courbe des taux a la meilleure AUC (**`0.78`**) et le seul Brier skill nettement positif (`+4.2 %`).
- **Alertes à 30 %, 12 mois avant** : la courbe prévient 8 à 18 mois avant 4 des 5 récessions (manque 1990) ; elle ne dépasse jamais 50 % avant 1990, 2001, 2008 et 2020 (pics de `26 %` à `45 %`).
- **Fausse alerte 2022-2024** : probabilité de **`73 %`** en 2023, la plus haute depuis 1982, sans récession ; LightGBM alerte avant les 5 récessions mais aussi pendant `52` mois sans récession.
- **Règle de Sahm** : se déclenche `1` à `8` mois après le début de chaque récession depuis 1970 (`3.3` en moyenne), jamais avant.

<p align="center">
  <img src="images/rcprb_probability_timeline.png" alt="RCPRB Probability Timeline" width="88%" /><br/>
  <sub><b>Figure 1. Probabilités à 12 Mois.</b> Probabilités de chaque modèle à la date visée, récessions NBER en gris et écart de terme.</sub>
</p>

#### D. Conclusion en Clair
> [!IMPORTANT]
> **Ce que montre l'étude concrètement** :
> 1. **Le bon modèle dépend de l'horizon** : à 3 mois, les modèles qui lisent l'emploi, la production et la bourse voient venir le retournement ; à 12 mois, la courbe des taux classe le mieux les mois.
> 2. **La courbe classe bien mais parle bas** : avant les vraies récessions elle restait sous 50 %, et son signal le plus fort (2023) a été sa seule fausse alerte.
> 3. **La règle de Sahm confirme, elle ne prévoit pas** : elle signale une récession environ trois mois après son début.

<p align="center">
  <img src="images/rcprb_warnings_false_alarms.png" alt="RCPRB Warnings and False Alarms" width="88%" /><br/>
  <sub><b>Figure 2. Alertes & Fausses Alertes.</b> Mois d'avance au seuil de 30 % pour chaque récession, et mois de fausse alerte par modèle.</sub>
</p>

---

### 21. [GCMDL - Global Crypto Market Dynamics & Liquidity 2026](https://github.com/elm-as/GCMDL)
> **Dépôt officiel** : [`elm-as/GCMDL`](https://github.com/elm-as/GCMDL) &bull; **Dashboard** : [`artifacts/dashboard.html`](https://github.com/elm-as/GCMDL/blob/main/artifacts/dashboard.html) &bull; **Cible** : `Microstructure Financière & Risque Extrême`

#### A. Problématique & Enjeux Fondamentaux
Le marché mondial des crypto-actifs ($2.84 Trillions USD de capitalisation, 57.72% de dominance Bitcoin) est caractérisé par une concentration extrême du capital et des asymétries de liquidité massives. De nombreux actifs affichent des valorisations entièrement diluées (FDV) artificiellement gonflées masquant des carnets d'ordres désertiques, où les déblocages de tokens déclenchent des chutes brutales. Comment classifier les régimes réels de rotation de liquidité et modéliser le risque extrême d'effondrement cyclique (>85% du pic historique) ?

#### B. Démarche & Innovations Méthodologiques
1. **Recensement exhaustif des 1 000 premiers actifs** : Données récoltées depuis l'API CoinGecko avec pipeline d'annotation cognitive bi-niveaux (*Cohen's Kappa $\kappa = 0.9407$*) débruité par *Cleanlab Confident Learning*.
2. **Ingénierie de microstructure financière** : Calcul de la vitesse de turnover $V = \text{Volume}_{24h} / \text{MCap}$, proxy d'illiquidité d'Amihud, estimateur de spread de volatilité de Corwin-Schultz et coefficient de dilution FDV.
3. **Ensemble multi-classes soft-voting 5-folds** : Combinaison LightGBM et CatBoost pour les 4 régimes de turnover.
4. **Prédicteur de risque extrême (Tail-Risk >85%)** : Modélisation non-linéaire avec optimisation de seuil décisionnel via Youden $J$.

<p align="center">
  <img src="images/gcmdl_liquidity_map.png" alt="GCMDL Microstructure Map" width="88%" /><br/>
  <sub><b>Cartographie de Microstructure.</b> Distribution multidimensionnelle des 1 000 actifs crypto selon leur liquidité réelle.</sub>
</p>

#### C. Résultats Métriques Clés
- **Correction de fuite (décembre 2026)** : une version précédente annonçait un F1 macro de 0,996 et une ROC-AUC de 0,9996. Ces scores étaient circulaires, car chaque cible était construite à partir d'une variable donnée en entrée au modèle. Ces variables sont désormais exclues de la tâche correspondante, et un test le vérifie.
- **Classification du Turnover (Tâche 1)**, sans aucune variable de volume : **`0.398` Macro F1**, `39.1%` d'exactitude équilibrée (hasard : 25 %).
- **Risque Extrême >85% (Tâche 2)**, sans la profondeur de baisse : **`0.847` ROC-AUC**, `0.849` PR-AUC, `84.7%` de sensibilité, `69.6%` de spécificité.
- Les variables les plus utiles sont l'écart au plus bas historique et la capitalisation.

#### D. Conclusion en Clair
> [!IMPORTANT]
> **Ce que montre l'étude concrètement** :
> 1. **Une grosse valorisation crypto peut cacher un marché vide** : Plus de 40 % des 1 000 plus grosses cryptomonnaies manquent en réalité d'acheteurs. Dès que quelques gros porteurs vendent, le prix s'effondre instantanément.
> 2. **Sans le volume, la liquidité se devine mal** : la taille, l'offre en circulation et l'historique de prix ne séparent que les actifs les plus illiquides. La moitié des actifs a perdu plus de 85 % depuis son sommet, surtout les petits projets qui ne se sont jamais éloignés de leur plus bas. Ce recensement à une seule date décrit le marché ; il ne prévoit pas les baisses à venir.

---

### 22. [FINSG - Financial Narrative & Systemic Graph Intelligence](https://github.com/elm-as/FINSG)
> **Dépôt officiel** : [`elm-as/FINSG`](https://github.com/elm-as/FINSG) &bull; **Dashboard** : [`artifacts/dashboard.html`](https://github.com/elm-as/FINSG/blob/main/artifacts/dashboard.html) &bull; **Cible** : `NLP Financier & Graphes Temporels de Contagion`

#### A. Problématique & Contagion Systémique
Dans l'écosystème semi-conducteurs et cloud (`NVDA`, `AMD`, `INTC`, `TSM`, `ASML`, `MSFT`, `AAPL`, `GOOGL`, `AMZN`, `META`, `AVGO`, `QCOM`), un choc sur un maillon critique se propage rapidement le long des interdépendances sectorielles. Les signaux sémantiques extraits des dépêches financières, combinés à un graphe de corrélation historique construit sans fuite future, permettent-ils d'anticiper les régimes de haute volatilité ?

#### B. Démarche & Architecture Sans Fuite (*Zero Look-Ahead*)
1. **Collecte Multi-Sources (`download_market_news.py`)** : Téléchargement de **501 jours de cotation** (`yfinance`, 2 ans) et de **240 dépêches financières réelles** (`Google News RSS`, 20 titres par valeur).
2. **Scoring Sémantique (`sentiment_scorer.py`)** : Extraction de polarité financière `[-1, 1]` et du ratio d'incertitude lexicale agrégés par émetteur.
3. **Graphe Temporel & Message Passing (`temporal_graph.py` & `graph_propagation.py`)** : Construction des arêtes ($r \ge 0.35$, **`53` arêtes**) uniquement sur les **75 % premiers jours** (`cutoff`), puis propagation 1-hop ($\alpha = 0.40$) évaluée sur le tercile de volatilité réalisée des **25 % jours finaux**.

<p align="center">
  <img src="images/finsg_systemic_graph.png" alt="FINSG Systemic Graph" width="88%" /><br/>
  <sub><b>Figure 1. Graphe Temporel (12 Tickers, 53 Arêtes).</b> Propagation du stress narratif pré-cutoff.</sub>
</p>

#### C. Résultats Métriques Clés
- **Topologie pré-cutoff** : **`53` arêtes** actives reliant les 12 valeurs semi-conducteurs et Big Tech.
- **Détection de régime haute volatilité (Walk-Forward)** : **`0.6250` ROC-AUC** (Mann-Whitney exact), **`0.6571` Macro-F1**.

<p align="center">
  <img src="images/finsg_ablation_roc_pr.png" alt="FINSG ROC PR" width="88%" /><br/>
  <sub><b>Figure 2. Courbes ROC & PR.</b> Détection hors-échantillon du régime de volatilité haute.</sub>
</p>

#### D. Conclusion en Clair
> [!IMPORTANT]
> **Ce que montre l'étude concrètement** :
> 1. **Dans la tech et les puces, quand un géant tousse, ses voisins s'enrhument** : Les mauvaises nouvelles qui touchent un fabricant de puces (`TSM`, `ASML`) ou un concepteur (`NVDA`, `AMD`) se répercutent très vite sur la nervosité boursière des géants du cloud (`MSFT`, `META`, `AMZN`).
> 2. **En bourse, il faut rester réaliste et ne jamais tricher avec le futur** : Quand on teste honnêtement le modèle sans jamais regarder les nouvelles du lendemain, la prédiction de forte agitation reste modeste mais réelle (`0.625` AUC) : un bon signal d'alerte, pas une boule de cristal.

---

## Assurance & Actuariat (23-26)

### 23. [MTPLP - Motor TPL Pricing, GLM vs LightGBM Tariffs & Adverse Selection (freMTPL2 678k Policies)](https://github.com/elm-as/MTPLP)
> **Dépôt officiel** : [`elm-as/MTPLP`](https://github.com/elm-as/MTPLP) &bull; **Dashboard** : [`artifacts/dashboard.html`](https://github.com/elm-as/MTPLP/blob/main/artifacts/dashboard.html) &bull; **Cible** : `Tarification Assurance Auto, Fréquence x Sévérité, Gini / Double Lift & Antisélection`

#### A. Problématique Tarification Actuarielle & Concurrence
Un assureur auto fixe chaque prime comme fréquence attendue de sinistres multipliée par coût moyen attendu. Le standard du marché est un couple de GLM (Poisson pour le nombre, Gamma pour le montant) sur des facteurs de tarification découpés en classes. Le gradient boosting améliore un peu l'ajustement statistique : ce petit gain vaut-il un tarif moins lisible ? Et que se passe-t-il quand un concurrent l'adopte et que les clients choisissent le devis le moins cher ?

#### B. Démarche : Réconciliation des Sinistres, Validation Groupée & Marché à Deux Assureurs
1. **Données Réelles Réconciliées (`portfolio_reconciliation.py`)** : **`678 013`** polices françaises de RC auto et `26 639` paiements (OpenML freMTPL2). `195` paiements orphelins et **`9 117`** polices déclarant des sinistres sans aucun paiement sont retirés ; nombres de sinistres plafonnés à 4 et expositions à 1 an. Reste **`668 896`** polices et `26 404` sinistres.
2. **Validation Sans Conducteur Dupliqué** : **`37.9 %`** des polices partagent exactement leur profil de tarification avec une autre (souvent le même conducteur dont le contrat est découpé). Le découpage train / validation / test (`65 / 15 / 20 %`) garde chaque profil d'un seul côté ; un split aléatoire naïf est mené en parallèle.
3. **Modèles (`claim_frequency_models.py`, `pure_premium_models.py`)** : GLM Poisson et Gamma sur classes actuarielles (Noll, Salzmann & Wüthrich), LightGBM Poisson x Gamma et LightGBM Tweedie direct ; sinistres écrêtés au quantile `99.5 %` d'entraînement (`35 379 €`) avec chargement `1.413` pour redistribuer l'excédent ; chaque tarif équilibré sur la validation.
4. **Évaluation (`tariff_evaluation.py`)** : courbes de Lorenz ordonnées et Gini, double lift, puis marché simulé où chaque assuré achète le moins cher de deux tarifs équilibrés.

#### C. Résultats Métriques Clés
- **Fréquence (déviance Poisson expliquée, test groupé)** : GLM **`4.65 %`**, LightGBM **`6.65 %`** ; même écart en split aléatoire (`4.40 %` vs `6.46 %`), mais l'arrêt précoce y garde `51 %` d'arbres en plus (`455` vs `301`).
- **Sévérité** : aucun modèle ne bat la moyenne d'entraînement sur les sinistres de test (déviance Gamma `1.1251` pour la moyenne, `1.1346` GLM, `1.1505` LightGBM).
- **Prime pure (Gini)** : GLM **`0.296`**, LightGBM fréquence x sévérité **`0.328`**, Tweedie direct `0.331`.
- **Marché GLM vs LightGBM** : l'assureur GLM garde **`41.4 %`** du marché avec un ratio sinistres / primes de **`137.8 %`**, contre **`106.9 %`** pour l'assureur LightGBM (portefeuille complet `104.9 %`).

<p align="center">
  <img src="images/mtplp_lorenz_double_lift.png" alt="MTPLP Lorenz and Double Lift" width="88%" /><br/>
  <sub><b>Figure 1. Lorenz Ordonnées & Double Lift.</b> Le tarif LightGBM suit les sinistres observés là où il s'écarte du GLM.</sub>
</p>

#### D. Conclusion en Clair
> [!IMPORTANT]
> **Ce que montre l'étude concrètement** :
> 1. **Le risque auto se lit dans la fréquence, pas dans le montant** : Âge du conducteur, bonus-malus ou région prédisent combien de sinistres un assuré aura, mais pas combien ils coûteront. Sur ce portefeuille, deviner le coût d'un sinistre n'est pas mieux que prendre la moyenne.
> 2. **Un petit gain de précision devient une grosse perte face à un concurrent** : Le tarif LightGBM ne classe les risques que légèrement mieux (Gini `0.328` contre `0.296`). Mais quand chaque client choisit le devis le moins cher, l'assureur resté au GLM attire exactement les conducteurs qu'il sous-tarifie : il paie `1.38 €` de sinistres pour `1 €` de prime, contre `1.07 €` pour son concurrent.

<p align="center">
  <img src="images/mtplp_market_adverse_selection.png" alt="MTPLP Market Adverse Selection" width="88%" /><br/>
  <sub><b>Figure 2. Marché à Deux Assureurs.</b> Ratio sinistres / primes et part de marché quand chaque assuré achète le tarif le moins cher.</sub>
</p>

---

### 24. [LRSCP - Loss Reserving on CAS Schedule P: Chain-Ladder, Mack, ODP Bootstrap and LightGBM vs Booked Reserves (374 Triangles)](https://github.com/elm-as/LRSCP)
> **Dépôt officiel** : [`elm-as/LRSCP`](https://github.com/elm-as/LRSCP) &bull; **Dashboard** : [`artifacts/dashboard.html`](https://github.com/elm-as/LRSCP/blob/main/artifacts/dashboard.html) &bull; **Cible** : `Provision pour Sinistres à Payer Estimée Fin 1997, Comparée à la Réalisation 10 Ans Plus Tard`

#### A. Problématique Provisionnement IARD & Solvabilité
Un assureur dommages doit mettre de côté de quoi payer tous les sinistres déjà survenus mais pas encore réglés. Cette provision est souvent le premier poste de son bilan, et c'est une estimation. Les actuaires la calculent avec des méthodes de développement (chain-ladder et variantes) et Solvabilité II demande aussi une fourchette (Mack, bootstrap ODP). Ces estimations sont-elles justes, et les fourchettes sont-elles honnêtes ?

#### B. Démarche : Triangles Réels, Date d'Évaluation Unique & Sept Méthodes
1. **Données Réelles (`schedule_p_loader.py`)** : base CAS Loss Reserving (Meyers et Shi, 2011), déclarations NAIC Schedule P des assureurs américains pour les années de survenance 1988 à 1997, avec dix ans de développement chacune, sur 6 branches.
2. **Sélection Auditée (`triangle_builder.py`)** : `779` couples compagnie × branche, `405` exclus pour une raison tracée (prime nette nulle ou négative une année, aucun paiement au développement 10, triangle connu incohérent, aucune réserve réalisée sur une des trois bases) ; **`374` triangles** et `199.6 Md$` de primes nettes retenus. Seules les cellules connues au 31/12/1997 sont visibles.
3. **Sept Méthodes (`chain_ladder_methods.py`, `odp_bootstrap.py`, `pooled_development_model.py`)** : provision comptabilisée par la compagnie, chain-ladder payé et incurred, Cape Cod, LightGBM entraîné sur toutes les compagnies de la branche, Mack et bootstrap ODP (England-Verrall) avec intervalles à 90 %. Le Mack est validé sur le triangle Taylor-Ashe.
4. **Évaluation (`reserve_evaluation.py`)** : chaque méthode est comparée à la quantité qu'elle prévoit au développement 10 (années calendaires 1998 à 2006), erreurs relatives, test de Wilcoxon apparié, couverture des intervalles.

#### C. Résultats Métriques Clés
- **Erreur médiane** : chain-ladder incurred **`21.6 %`**, chain-ladder payé `26.6 %`, LightGBM mutualisé `27.2 %`, provision comptabilisée `26.8 %`.
- **Incurred contre payé** : l'incurred est plus proche sur **`57.8 %`** des triangles (Wilcoxon `p = 0.00002`) ; erreur agrégée `+1.2 %` contre `+13.1 %`.
- **Fourchettes** : les intervalles nominaux à 90 % couvrent la réalisation pour **`66.8 %`** (Mack) et `71.4 %` (ODP) des triangles ; `20.3 %` des réalisations tombent sous le 5e centile ODP.
- **Provisions comptabilisées** : supérieures de **`+8.7 %`** en agrégé (médiane `+19.6 %`) à l'estimation de la compagnie elle-même dix ans plus tard ; insuffisantes en responsabilité produits (`-11.2 %`).

<p align="center">
  <img src="images/lrscp_error_by_line.png" alt="LRSCP Error by Line" width="88%" /><br/>
  <sub><b>Figure 1. Erreur par Branche.</b> Distribution des erreurs relatives de chaque méthode dans les six branches.</sub>
</p>

#### D. Conclusion en Clair
> [!IMPORTANT]
> **Ce que montre l'étude concrètement** :
> 1. **Les provisions dossier par dossier contiennent de l'information** : le chain-ladder sur les charges déclarées bat celui sur les paiements, surtout en auto (`11.6 %` contre `20.8 %`) et en accidents du travail. Le LightGBM entraîné sur toute l'industrie ne bat pas le triangle propre de chaque compagnie.
> 2. **Les fourchettes sont trop étroites** : un intervalle annoncé à 90 % ne contient la réalisation qu'environ deux fois sur trois. Meyers (2015) relie ce biais à l'accélération des règlements, que le chain-ladder ne voit pas.
> 3. **Les compagnies ont provisionné plus que nécessaire** fin 1997, sauf en responsabilité produits.

<p align="center">
  <img src="images/lrscp_interval_calibration.png" alt="LRSCP Interval Calibration" width="88%" /><br/>
  <sub><b>Figure 2. Calibration des Fourchettes.</b> Rang de la réalisation dans la distribution Mack et ODP, et couverture par branche.</sub>
</p>

---

### 25. [AGCRS - Global Agricultural Yield, Climate Shocks & Parametric Crop Insurance](https://github.com/elm-as/AGCRS)
> **Dépôt officiel** : [`elm-as/AGCRS`](https://github.com/elm-as/AGCRS) &bull; **Dashboard** : [`artifacts/dashboard.html`](https://github.com/elm-as/AGCRS/blob/main/artifacts/dashboard.html) &bull; **Cible** : `Sécurité Alimentaire, Stress-Test Climatique & Assurance Agricole Paramétrique Conforme`

#### A. Problématique Agronomique & Bug Caché de Duplication Multi-Stations
Sur le panel FAO/Banque Mondiale (`patelris/crop-yield-prediction-dataset`, `28 242` lignes brutes sur `101` pays et `10` cultures vivrières majeures - dont `Maize`, `Cassava`, `Sorghum`, `Yams`, `Plantains`, `Rice, paddy`), un piège caché corrompt l'écrasante majorité des études publiques : une jointure multi-stations duplique jusqu'à **`22×`** le même `(Pays, Culture, Année)` (Inde `22×`, Brésil `11×`), gonflant le jeu de **`+115 %`** et créant une fuite triviale en validation croisée.

#### B. Démarche : Déduplication Stricte, Économétrie Climatique & Prédiction Conforme
1. **Audit & Purge du Panel** : Réduction de `28 242` → **`13 130` observations uniques `(Area, Item, Year)`** (**`-53.51 %`** de lignes redondantes supprimées) et détection de l'invariance temporelle de la pluie annuelle moyenne FAO.
2. **Validation Out-of-Time (`2011-2013`) & Spatiale *Leave-One-Region-Out* (6 régions FAO)** : `Ridge Fixed-Effects (α=50)` vs `HistGradientBoosting` vs `LightGBM` sur lags strictement passés, puis **Split-Conformal Adaptatif 90 %**.
3. **Stress-Test `+2 °C` / `-20 %` Sécheresse & Assurance Paramétrique** : Modèle semi-log quadratique à effets fixes et simulation d'une assurance indicielle déclenchée sous `80 %` du rendement local historique.

#### C. Résultats Métriques Clés
- **Prévision Hors-Temps `2011-2013` (`Ridge Fixed-Effects`)** : **`R² = 0.9658`**, **`RMSE = 16 314.7 hg/ha`**, **`MAE = 7 722.8`**, **`MAPE = 15.02 %`** ; **LORO 6 régions** : `R² moyen = 0.9536` (`Afrique subsaharienne` 26 pays : `R² = 0.9256`).
- **Intervalles Conformes Adaptatifs 90 %** : Couverture empirique **`89.77 %`** avec largeur médiane réduite de **`-33.7 %`** (`24 959 hg/ha`) et stabilité par culture (`Cassava 90.24 %`, `Maize 89.45 %`, `Yams 90.32 %`).
- **Vulnérabilité Climatique & Assurance Paramétrique** : Le **Sorgho** (`-4.82 %` à `+2 °C`, `-6.29 %` en sécheresse `-20 %`) et le **Maïs** (`-7.39 %` en sécheresse) sont les céréales vivrières les plus exposées ; l'**Afrique subsaharienne** affiche le plus haut taux de sinistre (`11.43 %`, prime pure `3.83 %`, risque de base FN `7.80 %`).

<p align="center">
  <img src="images/agcrs_temporal_benchmark_conformal.png" alt="AGCRS Temporal Benchmark and Conformal Intervals" width="88%" /><br/>
  <sub><b>Figure 1. Prévision Hors-Temps & Conformal Adaptatif.</b> R² = 0.9658 et couverture 89.77 % (-33.7 % de largeur).</sub>
</p>

#### D. Conclusion en Clair
> [!IMPORTANT]
> **Ce que montre l'étude concrètement** :
> 1. **La sécheresse frappe d'abord le maïs et le sorgho, surtout en Afrique subsaharienne** : Quand la pluie baisse de 20 %, les récoltes de maïs chutent en moyenne de **7.4 %** et celles de sorgho de **6.3 %**. L'Afrique subsaharienne subit le plus haut taux de mauvaises récoltes sévères (**11.4 %** des saisons).
> 2. **Une assurance météo basée seulement sur la moyenne de l'année ne protège pas assez les agriculteurs** : Elle laisse passer près de **8 %** de vraies mauvaises récoltes sans indemnisation en Afrique. Pour qu'une assurance agricole soit juste, il faut suivre la pluie mois par mois pendant la saison de pousse, pas uniquement le cumul annuel.

<p align="center">
  <img src="images/agcrs_climate_shock_stress_test.png" alt="AGCRS Climate Shock Stress Test" width="88%" /><br/>
  <sub><b>Figure 2. Stress-Test Climatique (+2 °C / -20 % Pluie).</b> Sensibilité des cultures vivrières africaines et mondiales.</sub>
</p>

---

### 26. [CRVAN - CoIL 2000 Caravan Insurance Challenge Replayed with Bootstrap Intervals (5 822 + 4 000 Customers)](https://github.com/elm-as/CRVAN)
> **Dépôt officiel** : [`elm-as/CRVAN`](https://github.com/elm-as/CRVAN) &bull; **Données** : UCI 125, *Insurance Company Benchmark (CoIL 2000)*, téléchargées à l'exécution (usage non commercial)

#### A. Problématique
Concours de 2000 : choisir les 800 clients sur 4 000 les plus susceptibles d'avoir une assurance caravane. Le test contient 238 assurés ; un envoi au hasard en trouve 47.6, le gagnant 121. Avec les outils d'aujourd'hui, fait-on mieux, et quelle part d'un classement relève de la chance ?

#### B. Démarche
1. **Quatre classeurs** : une règle à deux variables sans apprentissage (cotisation auto puis pouvoir d'achat), Bayes naïf catégoriel, logistique L2, LightGBM peu profond.
2. **Test officiel** : nombre d'assurés parmi les 800 premiers, avec **2 000 rééchantillonnages bootstrap** communs à tous les modèles.
3. **Validation croisée** 5 × 5 sur l'entraînement, ramenée à 800 envois sur 4 000.

#### C. Résultats Clés
- **LightGBM `119`**, logistique `117`, Bayes naïf `102`, règle `96` ; le gagnant de 2000 en trouvait `121`.
- **Bruit** : LightGBM bat la logistique dans `70 %` des rééchantillonnages seulement ; d'un pli à l'autre, de `106` à `155` assurés pour 800.
- **Une variable** : le niveau 6 de cotisation auto regroupe `40 %` des clients mais `75 %` des assurés.

<p align="center">
  <img src="images/crvan_official_hits.png" alt="CRVAN Official Hits" width="75%" /><br/>
  <sub><b>Figure 1. Assurés trouvés sur 800 envois.</b> Intervalles bootstrap à 90 %, gagnant de 2000 et envoi au hasard.</sub>
</p>

---

## Santé & Capteurs Humains (27-33)

### 27. [Pneumonia - Pediatric Chest Radiography Deep Diagnostic System](https://github.com/elm-as/Pneumonia)
> **Dépôt officiel** : [`elm-as/Pneumonia`](https://github.com/elm-as/Pneumonia) &bull; **Benchmark Clinique** : `Cell 2018 (Kermany et al.)` &bull; **Cible** : `Imagerie Médicale & Explicabilité`

#### A. Problématique & Enjeux Fondamentaux
La pneumonie pédiatrique constitue la première cause infectieuse de mortalité chez les enfants de moins de 5 ans dans le monde. Dans les centres de triage hospitaliers sous tension, les radiographies thoraciques antéro-postérieures présentent un risque majeur : un faux négatif (enfant malade renvoyé à domicile) peut s'avérer fatal. Comment concevoir un modèle de vision par ordinateur garantissant une sensibilité clinique quasi absolue tout en distinguant les étiologies bactériennes des virales pour prévenir l'antibiorésistance ?

#### B. Démarche & Innovations Méthodologiques
1. **Restructuration de cohorte étanche** : Création d'un ensemble de validation stratifié à 10% tout en sanctuarisant le jeu de test holdout officiel de 624 patients (234 sains, 242 bactériens, 148 viraux) issu du benchmark *Cell 2018*.
2. **Transfer Learning ResNet-18 & Tête MLP clinique** : Projection dense 256-d avec régularisation par Dropout (30%) et Batch Normalization, optimisée par une perte d'entropie croisée inversement pondérée pour contrer le déséquilibre de classe ~2.9:1.
3. **Calibrage du seuil de décision par l'indice de Youden** : Maximisation de $J = \text{Sensibilité} + \text{Spécificité} - 1$ ($\tau = 0.4480$).
4. **Moteur d'explicabilité Grad-CAM** : Cartographie d'activation thermique sur les convolutions finales (`layer4.conv2`).

#### C. Résultats Métriques Clés
- **Sensibilité Clinique Globale** : **`99.23%`** (seuls **3 faux négatifs sur 390 pneumonies réelles**).
- **Détection des Pneumonies Virales** : **`100.0%` (148/148)** sans aucune omission.
- **Détection des Pneumonies Bactériennes** : **`98.76%` (239/242)**.
- **Discrimination Globale** : **`0.9415` ROC-AUC** et **`0.9632` PR-AUC** sur les 624 patients test.
- **Spécificité** : **`33.3%`** (78 enfants sains sur 234) : le modèle signale deux enfants sains sur trois. Le seuil, pas le réseau, est à revoir.

<p align="center">
  <img src="images/pneumonia_gradcam_panel.png" alt="Pneumonia Grad-CAM Panel" width="88%" /><br/>
  <sub><b>Explicabilité Clinique Grad-CAM.</b> Localisation rigoureuse des consolidations et infiltrats parenchymateux.</sub>
</p>

#### D. Conclusion en Clair
> [!IMPORTANT]
> **Ce que montre l'étude concrètement** :
> 1. **Ne presque jamais renvoyer un enfant malade chez lui** : En pénalisant beaucoup plus fort l'erreur qui consiste à rater une pneumonie, le système repère **99.23 %** des enfants malades (387 sur 390, et 100 % des formes virales), ce qui en fait un vrai filet de sécurité aux urgences pédiatriques.
> 2. **L'IA regarde bien les poumons, pas les bords de la radio** : Les cartes de chaleur montrent que le modèle pointe exactement les taches infectieuses dans les poumons (et aide à distinguer virus et bactérie pour éviter de donner des antibiotiques inutilement).

---

### 28. [CHDCF - Clinical Heart Disease Calibration & Fairness (CDC BRFSS 2022)](https://github.com/elm-as/CHDCF)
> **Dépôt officiel** : [`elm-as/CHDCF`](https://github.com/elm-as/CHDCF) &bull; **Dashboard** : [`artifacts/dashboard.html`](https://github.com/elm-as/CHDCF/blob/main/artifacts/dashboard.html) &bull; **Cible** : `Épidémiologie Cardiovasculaire, Calibration Clinique & Équité`

#### A. Problématique Clinique & Enjeux Épidémiologiques
Sur la cohorte populationnelle américaine **CDC BRFSS 2022** (`246 022` adultes, prévalence d'infarctus `5.46 %`), la prédiction du risque cardiovasculaire se heurte à trois défis critiques : l'effet trompeur des proxys cliniques post-événement (`HadAngina`, `ChestScan`), la sous-détection catastrophique au seuil par défaut `0.50` (`20.39 %` de sensibilité) et le risque de disparités de calibration entre groupes démographiques.

#### B. Démarche & Architecture Calibration / Équité
1. **Ingestion Kaggle (`brfss_downloader.py`)** : Téléchargement et audit d'intégrité de `kamilpytlak/personal-key-indicators-of-heart-disease` (`246 022 × 40`, prétraitement strictement intra-pli).
2. **Calibration Imbriquée & Ablation des Proxys (`oof_calibrator.py`, `proxy_ablation_runner.py`)** : Comparaison `Full (39 vars)` (`LightGBM + Isotonic`) vs `Non-Proxy` (`LogisticRegression + Platt`) avec attribution SHAP.
3. **Audit d'Équité & Seuil Clinique `10:1` (`subgroup_fairness.py`, `threshold_optimizer.py`)** : Audit par `Sex`, `AgeCategory`, `RaceEthnicityCategory` et optimisation du seuil décisionnel sous coût asymétrique `10:1`.

<p align="center">
  <img src="images/chdcf_calibration_reliability.png" alt="CHDCF Calibration" width="88%" /><br/>
  <sub><b>Figure 1. Fiabilité & Calibration (246 022 Adultes).</b> ECE-10 abaissée à 0.00017.</sub>
</p>

#### C. Résultats Métriques Clés
- **Modèle Complet (`LightGBM + Isotonic`)** : **`0.8861` ROC-AUC**, **`0.4113` PR-AUC**, **`0.0391` Brier Score**, **`0.00017` ECE-10**.
- **Modèle Prévention Primaire sans Proxys (`LogReg + Platt`)** : **`0.8372` ROC-AUC**, **`0.2500` PR-AUC**, **`0.00268` ECE-10**.
- **Seuil Clinique Optimal (`0.0909`, coût `10:1`)** : **`68.60%` Sensibilité**, **`89.26%` Spécificité**, coût clinique réduit de `0.4423` à **`0.2730`**.

<p align="center">
  <img src="images/chdcf_threshold_clinical_impact.png" alt="CHDCF Clinical Threshold" width="88%" /><br/>
  <sub><b>Figure 2. Optimisation Clinique (10:1).</b> Sensibilité de 68.60 % au seuil 0.0909.</sub>
</p>

#### D. Conclusion en Clair
> [!IMPORTANT]
> **Ce que montre l'étude concrètement** :
> 1. **Un réglage standard rate 4 infarctus sur 5** : Avec un seuil classique à 50 %, l'algorithme ne détecte que 20 % des personnes à haut risque cardiaque. En abaissant le seuil au bon niveau de prudence (`9 %`), on repère **68.6 %** des cas à risque tout en gardant des examens complémentaires raisonnables.
> 2. **Prévenir avant les symptômes reste possible** : Même si on retire les signes déjà évidents (douleurs thoraciques, scanner déjà passé), l'âge, l'état de santé général, le diabète, le tabac et le sommeil permettent déjà d'identifier très efficacement les personnes à dépister tôt.

---

### 29. [HREOP - Hospital 30-Day Readmission & Clinical Triage Optimization (130 US Hospitals)](https://github.com/elm-as/HREOP)
> **Dépôt officiel** : [`elm-as/HREOP`](https://github.com/elm-as/HREOP) &bull; **Dashboard** : [`artifacts/dashboard.html`](https://github.com/elm-as/HREOP/blob/main/artifacts/dashboard.html) &bull; **Cible** : `Réadmission Hospitalière à 30 Jours, GroupKFold Patient & Capacité Infirmière HRRP`

#### A. Problématique Clinique & Double Piège Méthodologique
Sur les `101 766` séjours hospitaliers réels de 130 hôpitaux américains (`brandao/diabetes`, `71 518` patients uniques), deux biais invalident la majorité des modèles publiés : la **censure de mortalité** (inclure les patients décédés ou transférés en soins palliatifs, impossibles à réadmettre) et la **fuite d'identité patient** (`46.0 %` des séjours proviennent de `16 341` patients récurrents qui se retrouvent à la fois en train et en validation sous split aléatoire).

#### B. Démarche & Optimisation Capacitaire HRRP
1. **Purge de Mortalité/Hospice & Mapping ICD-9** : Exclusion stricte de **`2 423` séjours** (`discharge_disposition_id ∈ {11,13,14,19,20,21}`), cohorte survivante de **`99 343` séjours / `69 990` patients** (`11.39 %` réadmis `<30j`), mapping ICD-9 en groupes cliniques CCS.
2. **Audit de Fuite `StratifiedGroupKFold` vs `StratifiedKFold` Naïf** : **`0.00 %`** de chevauchement patient contre **`41.57 %`** (`14 214` patients partagés) en split naïf, avec calibration imbriquée `5×3` Platt & Isotonic.
3. **Politique Infirmière de Transition & Équité** : Optimisation sous contrainte de capacité hospitalière (Top `5 %`-`20 %`, réadmission `$12 000` vs suivi `$600`, efficacité `30 %`) et audit d'équité (`gender`, `race`, `age`).

<p align="center">
  <img src="images/hreop_leakage_and_calibration.png" alt="HREOP Patient Leakage and Calibration" width="88%" /><br/>
  <sub><b>Figure 1. Audit de Fuite Patient & Calibration.</b> 0.00 % de chevauchement en GroupKFold vs 41.57 % en split naïf.</sub>
</p>

#### C. Résultats Métriques Clés
- **Meilleur Modèle Sans Fuite (`LightGBM`, Patient `GroupKFold`)** : **`0.6787` ROC-AUC**, **`0.2365` PR-AUC**, **`0.09549` Brier**, **`0.00236` ECE-10** (`HistGradientBoosting + Isotonic` atteint `0.00048` ECE-10) ; fuite naïve quantifiée jusqu'à **`+0.00431` PR-AUC**.
- **Optimum Capacitaire HRRP (Top `15 %`, `τ = 0.1745`)** : **`14 902`** sorties suivies, **`32.81 %`** de sensibilité, **`24.91 %` PPV (`2.19×` lift)**, **`1 114`** réadmissions évitées, **`+$4 422 000` d'économie nette (`ROI +0.49×`)** - tandis que Top `5 %` culmine à `ROI +1.08×` (`PPV 34.60 %`, `3.04×` lift).

<p align="center">
  <img src="images/hreop_triage_capacity_economics.png" alt="HREOP HRRP Triage Capacity Economics" width="88%" /><br/>
  <sub><b>Figure 2. Économie Capacitaire HRRP.</b> Pic d'économie nette à +$4.42M au Top 15 % des sorties.</sub>
</p>

#### D. Conclusion en Clair
> [!IMPORTANT]
> **Ce que montre l'étude concrètement** :
> 1. **Un patient qui a déjà enchaîné les séjours à l'hôpital a 3 à 4 fois plus de risque d'y revenir dans le mois** : Le taux de retour rapide passe de **8.2 %** chez un patient sans séjour récent à **28.1 %** dès 3 hospitalisations antérieures. Le mode de sortie et les ajustements d'insuline sont aussi des signaux forts.
> 2. **Mieux vaut bien suivre les 15 % les plus fragiles que vouloir appeler tout le monde** : En concentrant les appels infirmiers après la sortie sur les **15 %** de patients les plus à risque, l'hôpital évite **1 114 réadmissions** et économise **4.42 millions de dollars nets**, alors qu'un suivi massif sans ciblage ferait perdre de l'argent.

---

### 30. [PKTLM - Parkinson's Telemonitoring: Patient Leakage, Unseen-Patient Error and Within-Patient Tracking (5 875 Recordings)](https://github.com/elm-as/PKTLM)
> **Dépôt officiel** : [`elm-as/PKTLM`](https://github.com/elm-as/PKTLM) &bull; **Cible** : `Score Moteur UPDRS à Partir de la Voix, pour un Patient Jamais Vu`

#### A. Problématique Santé Connectée
Un enregistrement de voix à domicile peut-il mesurer la sévérité de la maladie de Parkinson ? Données : UCI Parkinsons Telemonitoring (Tsanas et al., 2010), 5 875 enregistrements de 42 patients sur six mois.

#### B. Démarche : Audit Patient, Deux Protocoles & Suivi Intra-Patient
1. **Audit (`recording_loader.py`)** : **`92 %`** de la variance du score vient du niveau propre à chaque patient ; l'âge et le sexe identifient seuls la moitié des patients.
2. **Modèles (`updrs_models.py`)** : moyenne d'apprentissage, ridge, LightGBM ; voix + âge + sexe ou voix seule.
3. **Protocoles** : K-fold sur les enregistrements contre K-fold par patient ; corrélation des variations prédites et observées autour de la moyenne de chaque patient.

#### C. Résultats Métriques Clés
- **R² LightGBM** : **`0.89`** en mélangeant les enregistrements, **`-0.57`** sur des patients inédits.
- **Voix seule, patient inédit** : MAE **`7.58`** contre **`7.20`** pour la simple moyenne.
- **Suivi** : corrélation intra-patient médiane **`0.02`**.

<p align="center">
  <img src="images/pktlm_mae_by_setting.png" alt="PKTLM MAE by Setting" width="82%" /><br/>
  <sub><b>Figure 1. Fuite par Patient.</b> MAE selon les variables et le protocole.</sub>
</p>

#### D. Conclusion en Clair
> [!IMPORTANT]
> **Ce que montre l'étude concrètement** :
> 1. **Le score « quasi parfait » est de la reconnaissance de patient** : le même patient est des deux côtés du découpage.
> 2. **Pour un nouveau patient, la voix ne fait pas mieux que la moyenne.**
> 3. **Une piste réaliste** : calibrer sur les visites cliniques de chaque patient avant de suivre son évolution.

<p align="center">
  <img src="images/pktlm_patient_predictions.png" alt="PKTLM Patient Predictions" width="60%" /><br/>
  <sub><b>Figure 2. Patients Inédits.</b> Prédiction moyenne contre score moyen observé, par patient.</sub>
</p>

---

### 31. [HARSM - Smartphone Activity Recognition: Shuffled Windows vs People the Model Has Never Seen (10 299 Windows, 30 Volunteers)](https://github.com/elm-as/HARSM)
> **Dépôt officiel** : [`elm-as/HARSM`](https://github.com/elm-as/HARSM) &bull; **Données** : UCI 240, *Human Activity Recognition Using Smartphones*

#### A. Problématique
Un traqueur d'activité est entraîné sur un panel de volontaires puis utilisé par tout le monde. Le score utile est celui obtenu sur une personne absente de l'apprentissage.

#### B. Démarche
1. **Audit** : `10 299` fenêtres de 2.56 s qui se chevauchent de moitié, 561 variables dont 84 noms répétés (renommés avant modélisation).
2. **Trois validations** : fenêtres mélangées, K-fold groupé par personne, découpage officiel (21 personnes / 9 personnes).
3. **Régression logistique contre LightGBM**, exactitude par personne, matrice de confusion, puis ajout des premières fenêtres étiquetées du nouvel utilisateur.

#### C. Résultats Clés
- **Mélangé** : LightGBM à **`99.2 %`** ; **personnes inédites** : **`95.4 %`**, six fois plus d'erreurs. La logistique passe devant (`95.8 %`).
- **Par personne** : de `86.4 %` à `99.5 %` ; assis contre debout fait `55 %` des erreurs.
- **Résultat négatif** : jusqu'à 27 s de données étiquetées du nouvel utilisateur laissent l'exactitude à `94 %`, même pondérées.

<p align="center">
  <img src="images/harsm_validation_schemes.png" alt="HARSM Validation Schemes" width="75%" /><br/>
  <sub><b>Figure 1. Taux d'erreur selon la validation.</b> Le classement des modèles s'inverse sur les personnes inédites.</sub>
</p>

---

### 32. [ISML - Impact of Social Media on Life (Architecture Tri-Cohortes : 6 532 Sujets sur 113 Pays)](https://github.com/elm-as/ISML)
> **Dépôt officiel** : [`elm-as/ISML`](https://github.com/elm-as/ISML) &bull; **Dashboard** : [`artifacts/dashboard.html`](https://github.com/elm-as/ISML/blob/main/artifacts/dashboard.html) &bull; **Cible** : `Psychométrie, Chronobiologie & Dépression Adolescente`

#### A. Problématique & Enjeux Fondamentaux
L'expansion des plateformes sociales algorithmiques (TikTok, Instagram, YouTube) pose une question de santé publique globale : à partir de quel seuil d'exposition numérique bascule-t-on dans la rupture chronobiologique, la dégradation du sommeil, la détresse psychologique et l'effondrement académique ? Cette dynamique est-elle universelle à travers les cultures et les systèmes éducatifs internationaux ? Quels sont les facteurs protecteurs concrets capables de mitiger le risque de dépression clinique chez les adolescents ?

#### B. Démarche & Architecture Tri-Cohortes (6 532 Sujets)
Pour éliminer les biais d'échantillonnage géographique et démographique, ISML unifie **trois cohortes indépendantes** :
1. **Cohorte 1 (Étudiants, N = 4 500, Âges 15-26)** : Lycée au troisième cycle universitaire. Mesure de 16 indicateurs psychométriques (échelle PSS, indice de santé mentale, GPA, types d'appareils, usage post-minuit). Modélisation de l'impact global (3 classes) et régression sans fuite du stress continu ($R^2 = 0.6332$).
2. **Cohorte 2 (Atlas Global, N = 832, 113 Nations)** : Enquête internationale standardisée analysant l'addiction numérique, la fréquence des conflits interpersonnels et la dégradation de la santé mentale à travers 113 pays.
3. **Cohorte 3 (Dépression Clinique Adolescente, N = 1 200, Âges 13-19)** : Télémétrie sur le temps d'écran nocturne, l'activité physique et la détection du statut dépressif clinique ($2.58\%$ de prévalence, 31 cas réels).

<p align="center">
  <img src="images/isml_behavioral_quadrant.png" alt="ISML Behavioral Quadrant" width="88%" /><br/>
  <sub><b>Figure 1. Quadrant Écran vs Sommeil (4 500 Étudiants).</b> Rupture chronobiologique nette.</sub>
</p>

#### C. Résultats Métriques Clés
- **Avertissement (décembre 2026)** : ces jeux ont les marques de données simulées. Un arbre de profondeur 3 sur le seul stress perçu atteint 92,1 % (classe majoritaire : 81,8 %), et 4 variables suffisent pour une AUC de 0,98 chez les adolescents. Les scores ci-dessous mesurent la règle de génération, pas un phénomène clinique.
- **Cohorte 1 (Impact Global 3 Classes)** : **`98.69%` Précision**, **`0.9654` Macro F1**, **`0.9461` F1** sur la classe rare critique `Négatif`.
- **Cohorte 1 (Stress Psychométrique PSS)** : **`0.6332` $R^2$**, **$\rho = 0.7500$ ($p < 10^{-15}$)** de corrélation de rang de Spearman.
- **Cohorte 2 (Atlas 113 Nations)** : **$r = -0.6668$** entre addiction et santé mentale ; **$r = +0.6642$** entre addiction et conflits ; **$61.42\%$** des étudiants rapportent un impact négatif sévère sur leurs études.
- **Cohorte 3 (Dépression Adolescente)** : **`0.9962` ROC-AUC**, **`0.9558` PR-AUC**, **`93.55%` Sensibilité Clinique** (29/31 cas détectés), **`100.00%` Spécificité**, **`0.9355` Youden $J$** au seuil optimal $\tau^* = 0.220$.

<p align="center">
  <img src="images/isml_teen_depression_clinical_curves.png" alt="ISML Teen Depression Curves" width="88%" /><br/>
  <sub><b>Figure 2. Courbes ROC & PR Dépression Adolescente.</b> Sensibilité clinique de 93.55% à AUC = 0.9962.</sub>
</p>

#### D. Conclusion en Clair
> [!IMPORTANT]
> **Conclusion de l'étude** :
> 1. **La rupture chronobiologique du ratio écran/sommeil (> 1.0)** : Dès que le temps d'écran quotidien dépasse la durée de sommeil nocturne avec un usage post-minuit avéré, le score de stress perçu bondit de **+179%** (11.16 à 31.12/40) et le GPA s'effondre de **-1.01 point** (3.55 à 2.54/4.00). La privation de sommeil est le médiateur causal direct de cette rupture.
> 2. **Universalité transculturelle de la friction sociale ($r = +0.6642$)** : À travers 113 nations, l'addiction numérique dégrade invariablement la santé mentale ($r = -0.6668$) en multipliant les conflits interpersonnels familiaux et amicaux.
> 3. **L'activité physique comme bouclier protecteur clinique (-84% de risque)** : Chez les adolescents, le manque de sommeil est le principal facteur de vulnérabilité ($r = -0.1906$), mais la pratique sportive régulière neutralise significativement l'impact des écrans, réduisant la probabilité de dépression clinique de **84%**, même à temps d'écran élevé.

---

### 33. [OBSYN - Obesity Levels Survey: Separating 515 Real Answers from 1 596 Synthetic Rows (UCI 544)](https://github.com/elm-as/OBSYN)
> **Dépôt officiel** : [`elm-as/OBSYN`](https://github.com/elm-as/OBSYN) &bull; **Données** : UCI 544, *Estimation of Obesity Levels Based on Eating Habits and Physical Condition*

#### A. Problématique
Le jeu de données mélange un questionnaire réel (Mexique, Pérou, Colombie) et des lignes générées par SMOTE pour équilibrer les classes. Les scores publiés sont calculés sur l'ensemble, donc en grande partie sur des lignes inventées.

#### B. Démarche
1. **Retrouver les lignes réelles** : les réponses ordinales et l'âge sont des entiers dans le questionnaire, pas dans les lignes générées ; `515` lignes réelles (`24.4 %`), `24` doublons, et seulement `3` cas réels d'obésité de type III contre `321` synthétiques.
2. **Quatre validations** : aléatoire sur tout, aléatoire noté sur le réel, réel tenu à l'écart avec synthétique à l'entraînement, réel seul ; avec et sans taille et poids.
3. **Détecteur** : un modèle distingue-t-il les lignes synthétiques une fois les valeurs arrondies ?

#### C. Résultats Clés
- **Habitudes seules** : LightGBM passe de **`85.3 %`** (aléatoire, toutes lignes) à **`52.4 %`** sur les lignes réelles, sous la classe majoritaire (`55.7 %`).
- **Avec taille et poids**, `97.4 %` : l'étiquette est l'IMC, elle ne correspond à sa propre classe que pour `96.9 %` des lignes réelles.
- **Détecteur** : AUC **`0.955`** même après arrondi ; les lignes générées restent reconnaissables.

<p align="center">
  <img src="images/obsyn_validation_schemes.png" alt="OBSYN Validation Schemes" width="75%" /><br/>
  <sub><b>Figure 1. Exactitude selon la validation.</b> Le score chute dès qu'on ne note que des lignes réelles.</sub>
</p>

---

## Industrie, Énergie & Matériaux (34-43)

### 34. [CBMX - Condition-Based Maintenance & Survival Intelligence](https://github.com/elm-as/CBMX)
> **Dépôt officiel** : [`elm-as/CBMX`](https://github.com/elm-as/CBMX) &bull; **Dashboard** : [`artifacts/dashboard.html`](https://github.com/elm-as/CBMX/blob/main/artifacts/dashboard.html) &bull; **Cible** : `Analyse de Survie Censurée à Droite & Politique RUL`

#### A. Problématique Industrielle & Asymétrie du Risque
En maintenance aéronautique, prédire la durée de vie résiduelle (*Remaining Useful Life - RUL*) d'un turboréacteur impose deux contraintes critiques : gérer la **censure à droite** des moteurs encore en service et refléter la forte **asymétrie économique** entre un remplacement prématuré (`1 500 EUR/unité`) et une panne non planifiée (`12 000 EUR/unité`).

#### B. Démarche & Pipeline NASA C-MAPSS FD001
1. **Données officielles (`download_cmapss.py`)** : Téléchargement des fichiers NASA C-MAPSS `FD001` (`100` moteurs d'entraînement / `20 631` cycles, `100` moteurs de test censurés à droite, `RUL_FD001.txt`).
2. **Features Causales & Validation `GroupKFold`** : Moyennes glissantes sur 5 cycles des `14` capteurs actifs (`groupby("unit_id")`), entraînement `LightGBM Regressor` sous **`GroupKFold` 5-folds par `unit_id`** (zéro fuite inter-moteurs).
3. **Survie & Politique Décisionnelle (`kaplan_meier.py` & `maintenance_policy.py`)** : Courbe de Kaplan-Meier sur les 200 moteurs (`66` paliers) et sélection du seuil d'intervention minimisant le coût total attendu.

<p align="center">
  <img src="images/cbmx_kaplan_meier_survival.png" alt="CBMX Kaplan Meier" width="88%" /><br/>
  <sub><b>Figure 1. Survie Kaplan-Meier (FD001).</b> Stratification par tercile de dégradation sous censure à droite.</sub>
</p>

#### C. Résultats Métriques Clés
- **Prédiction RUL (`100` moteurs `test_FD001`)** : **`18.31` cycles RMSE**, **`13.37` cycles MAE**, **`10.05` Score Asymétrique NASA**.
- **Analyse de Survie & Décision** : **`0.6057` Harrell's C-index**, **`66` paliers Kaplan-Meier**, coût optimal **`810.00 EUR/unité`** au seuil **`0.90`**.

<p align="center">
  <img src="images/cbmx_rul_prediction_asymmetric.png" alt="CBMX RUL Predictions" width="88%" /><br/>
  <sub><b>Figure 2. Prédictions RUL (100 Moteurs Test).</b> Parité & distribution des erreurs asymétriques NASA.</sub>
</p>

#### D. Conclusion en Clair
> [!IMPORTANT]
> **Ce que montre l'étude concrètement** :
> 1. **Réparer un moteur juste avant la panne coûte beaucoup moins cher que d'attendre qu'il casse** : Une panne d'avion non planifiée coûte 8 fois plus cher (`12 000 EUR`) qu'une maintenance anticipée (`1 500 EUR`). Les capteurs permettent d'estimer combien de vols il reste à un moteur inconnu à 18 cycles près.
> 2. **Le bon moment pour intervenir fait tomber la facture** : En déclenchant la révision au bon seuil de risque, le coût moyen par moteur redescend à **810 EUR**, sans immobiliser les appareils trop tôt ni prendre le risque d'une casse en vol.

---

### 35. [GTNOX - A NOx Soft Sensor for a Gas Turbine, Tested on Later Years (36 733 Hours, 2011-2015)](https://github.com/elm-as/GTNOX)
> **Dépôt officiel** : [`elm-as/GTNOX`](https://github.com/elm-as/GTNOX) &bull; **Données** : UCI 551, *Gas Turbine CO and NOx Emission*

#### A. Problématique
Un capteur logiciel (PEMS) estime les NOx d'une turbine à partir de ses capteurs de procédé quand l'analyseur tombe en panne. Il est entraîné une fois puis utilisé pendant des mois : sa précision doit se mesurer sur l'avenir.

#### B. Démarche
1. **Audit** : 5 fichiers annuels sans horodatage ; une autocorrélation de `0.87` d'une heure à l'autre (contre `0.00` après mélange) montre que les lignes sont dans l'ordre du temps.
2. **Trois validations** : K-fold mélangé, protocole des auteurs (2011-2013 → 2014-2015), années suivantes (toutes les années passées → 2013, 2014, 2015).
3. **Ridge contre LightGBM**, puis **recalibrage hebdomadaire** : on retranche l'erreur moyenne de la semaine précédente.

#### C. Résultats Clés
- **Mélangé** : LightGBM à **`2.97 mg/m³`** d'erreur absolue moyenne. **Sur 2015** : **`9.16`**, la ridge **`7.64`**.
- **Dérive** : les NOx baissent de `10 mg/m³` à partir de 2014 à production égale ; LightGBM surestime de `8.3` en moyenne.
- **Recalibrage hebdomadaire** : **`4.90`** sur 2015.

<p align="center">
  <img src="images/gtnox_validation_schemes.png" alt="GTNOX Validation Schemes" width="75%" /><br/>
  <sub><b>Figure 1. Erreur selon la validation.</b> Le meilleur modèle en mélangé est le pire sur les années suivantes.</sub>
</p>

---

### 36. [ERGF - European Renewable Grid & Price Forecasting](https://github.com/elm-as/ERGF)
> **Dépôt officiel** : [`elm-as/ERGF`](https://github.com/elm-as/ERGF) &bull; **Dashboard** : [`artifacts/dashboard.html`](https://github.com/elm-as/ERGF/blob/main/artifacts/dashboard.html) &bull; **Cible** : `Séries Temporelles Probabilistes, Énergie & Inférence Causale`

#### A. Problématique & Enjeux Énergétiques
L'essor massif du solaire et de l'éolien sur le réseau électrique européen transforme la formation des prix spot *day-ahead* : à demande égale, l'injection renouvelable à coût marginal quasi nul évince les centrales thermiques et multiplie les épisodes de prix négatifs. Comment isoler **causalement** cet effet *merit-order* sans biais de confusion lié à la demande, et produire des intervalles de prévision probabilistes calibrés sans fuite temporelle ?

#### B. Démarche & Architecture Empirique (8 784 Heures DE-LU 2024)
1. **Ingestion & Alignement UTC (`download_energy_charts.py`)** : Téléchargement de l'intégralité de l'année 2024 sur la zone germano-luxembourgeoise (`DE-LU`, Fraunhofer ISE Energy-Charts API) : prix spot horaires, charge réseau, solaire et éolien (onshore + offshore) rééchantillonnés à 1h (`8 784` observations).
2. **Inférence Causale Double ML (`merit_order_dml.py`)** : Orthogonalisation de Frisch-Waugh-Lovell du traitement renouvelable (GW) et du prix spot par rapport à la charge électrique.
3. **Prévision Conforme Glissante (`quantile_conformal.py` & `rolling_backtest.py`)** : Features strictement causales (lags `t`, `t-24`) évaluées sur **6 folds *rolling-origin*** avec fenêtre d'**embargo de 24h** et calibration conformale sur 20 % disjoints.

<p align="center">
  <img src="images/ergf_merit_order_causal.png" alt="ERGF Merit Order" width="88%" /><br/>
  <sub><b>Figure 1. Effet Merit-Order (DE-LU 2024).</b> Compression des prix spot par les renouvelables et 457 h négatives.</sub>
</p>

#### C. Résultats Métriques Clés
- **Effet Causal *Merit-Order* (DML)** : **`-3.1763 EUR/MWh/GW`** ($\text{SE} = 0.0283$).
- **Prévision Probabiliste (6 Folds)** : **`90.88%` PICP** (couverture empirique pour une cible à 90 %), **`17.37%` wMAPE**, **`7.5233 EUR/MWh`** Pinball Loss médiane (`q50`).
- **Régime extrême** : **`457` heures à prix négatifs** (5.20 % de l'année 2024) identifiées et modélisées.

<p align="center">
  <img src="images/ergf_conformal_forecast.png" alt="ERGF Conformal Forecast" width="88%" /><br/>
  <sub><b>Figure 2. Prévision Conforme 168h.</b> Couverture empirique de 90.88 % sur le fold final.</sub>
</p>

#### D. Conclusion en Clair
> [!IMPORTANT]
> **Ce que montre l'étude concrètement** :
> 1. **Plus il y a de soleil et de vent, moins l'électricité coûte cher** : En Allemagne et au Luxembourg en 2024, chaque gigawatt d'électricité solaire ou éolienne injecté sur le réseau fait baisser directement le prix du courant de **3.18 EUR/MWh**. Pendant 457 heures de l'année, le prix est même devenu négatif (les producteurs payaient pour écouler le surplus).
> 2. **On peut prévoir les prix avec une vraie marge d'erreur fiable** : Au lieu de donner un seul chiffre souvent faux, le système donne une fourchette qui encadre correctement le vrai prix du lendemain dans **90.88 %** des cas.

---

### 37. [ENAPL - Appliance Energy: Random vs Forward Split, a Built-In Random Feature and Skill over Persistence (19 735 Readings)](https://github.com/elm-as/ENAPL)
> **Dépôt officiel** : [`elm-as/ENAPL`](https://github.com/elm-as/ENAPL) &bull; **Cible** : `Consommation des Appareils à 10 min et 1 h`

#### A. Problématique Énergie
Les capteurs de température et d'humidité d'une maison peuvent-ils prévoir la consommation de ses appareils ? Données : UCI Appliances Energy Prediction (Candanedo et al., 2017), une maison belge relevée toutes les 10 minutes pendant 137 jours, avec deux colonnes aléatoires ajoutées par les auteurs.

#### B. Démarche : Persistance, Découpage dans le Temps & Colonne Aléatoire
1. **Audit (`energy_loader.py`)** : grille de 10 min sans trou ; `rv1` = `rv2` sur 100 % des lignes ; **`37 %`** de l'énergie tient dans 10 % des relevés.
2. **Prévisions (`load_models.py`)** : persistance, même heure la veille, LightGBM capteurs seuls (configuration publiée), LightGBM historique + calendrier + capteurs.
3. **Protocoles** : découpage aléatoire 75/25 contre découpage chronologique (25 % finaux en test).
4. **Contrôle** : importance par permutation, colonne aléatoire comprise.

#### C. Résultats Métriques Clés
- **Capteurs seuls à 1 h** : **`+40 %`** sur la persistance en découpage aléatoire, **`-34 %`** en découpage chronologique.
- **Historique de charge** : seul modèle utile dans le temps, **`+7 %`** à 10 min et **`+17 %`** à 1 h.
- **Colonne aléatoire** : classée **dernière sur 27** ; l'information des capteurs est réelle mais locale dans le temps.

<p align="center">
  <img src="images/enapl_mae_by_protocol.png" alt="ENAPL MAE by Protocol" width="80%" /><br/>
  <sub><b>Figure 1. Aléatoire vs Chronologique.</b> MAE à 1 h par modèle et par protocole.</sub>
</p>

#### D. Conclusion en Clair
> [!IMPORTANT]
> **Ce que montre l'étude concrètement** :
> 1. **Un découpage aléatoire mesure de l'interpolation** : les capteurs datent la mesure, ils ne prévoient pas.
> 2. **Toujours se comparer à la persistance** : sinon un modèle pire que « rien ne change » semble bon.
> 3. **Les pics restent imprévisibles** : les démarrages d'appareils font l'essentiel de l'erreur.

<p align="center">
  <img src="images/enapl_forecast_trace.png" alt="ENAPL Forecast Trace" width="85%" /><br/>
  <sub><b>Figure 2. Trois Jours de Prévision.</b> Charge observée et prévisions à 1 h, découpage chronologique.</sub>
</p>

---

### 38. [OCCDT - Room Occupancy: the Light Sensor, Week-to-Week Drift and Why Shuffled Folds Lie (20 560 Minutes)](https://github.com/elm-as/OCCDT)
> **Dépôt officiel** : [`elm-as/OCCDT`](https://github.com/elm-as/OCCDT) &bull; **Cible** : `Présence dans un Bureau, Minute par Minute`

#### A. Problématique Bâtiment Intelligent
Détecter la présence dans un bureau pour piloter chauffage et éclairage. Données : UCI Occupancy Detection (Candanedo & Feldheim, 2016), un bureau relevé chaque minute en février 2015, en trois fichiers officiels : apprentissage (4-10 février), test avant (2-4) et test après (11-18).

#### B. Démarche : Règle de Lumière, Ablation & Périodes Officielles
1. **Audit (`room_loader.py`)** : un seul seuil « lumière > 300 lux » atteint **`97.1`** à **`98.6 %`** d'exactitude selon la période.
2. **Modèles (`occupancy_models.py`)** : règle de lumière, logistique, LightGBM ; tous capteurs, sans lumière, CO2 et sa variation.
3. **Protocoles** : K-fold mélangé dans la semaine d'apprentissage contre les deux périodes de test ; niveaux médians des capteurs par période.

#### C. Résultats Métriques Clés
- **Règle de lumière** : **`98.6 %`** sur la semaine suivante, autant que le meilleur modèle.
- **LightGBM sans lumière** : **`98.7 %`** en K-fold mélangé, **`29.9 %`** la semaine suivante, pire que répondre toujours « vide » (79 %).
- **Dérive** : CO2 médian de la pièce vide **`446`** ppm à l'apprentissage, **`588`** ppm la semaine suivante.

<p align="center">
  <img src="images/occdt_accuracy_by_period.png" alt="OCCDT Accuracy by Period" width="82%" /><br/>
  <sub><b>Figure 1. Exactitude par Période.</b> LightGBM selon les capteurs, et règle de lumière.</sub>
</p>

#### D. Conclusion en Clair
> [!IMPORTANT]
> **Ce que montre l'étude concrètement** :
> 1. **Un seuil bat l'apprentissage automatique** quand un capteur dit presque tout.
> 2. **Des minutes voisines sont presque identiques** : le K-fold mélangé mesure la mémoire, pas la détection.
> 3. **Sans lumière, il faut des variables relatives** au niveau récent de la pièce et une validation sur des semaines inédites.

<p align="center">
  <img src="images/occdt_sensor_shift.png" alt="OCCDT Sensor Shift" width="85%" /><br/>
  <sub><b>Figure 2. Dérive des Capteurs.</b> CO2 et humidité médians par période, pièce vide vs occupée.</sub>
</p>

---

### 39. [CNCST - Concrete Strength: Mix-Grouped Validation, Monotone Gradient Boosting and Age Extrapolation (1 030 Specimens)](https://github.com/elm-as/CNCST)
> **Dépôt officiel** : [`elm-as/CNCST`](https://github.com/elm-as/CNCST) &bull; **Cible** : `Résistance à la Compression (MPa) d'une Formulation Jamais Vue`

#### A. Problématique Génie Civil
Un laboratoire veut estimer la résistance d'une nouvelle formulation de béton avant de couler les éprouvettes. Données : UCI Concrete Compressive Strength (Yeh, 1998), 1 030 éprouvettes décrites par sept dosages (kg/m³), l'âge au test (1 à 365 jours) et la résistance mesurée.

#### B. Démarche : Audit des Formulations, Quatre Modèles & Deux Protocoles
1. **Audit (`concrete_loader.py`)** : les 1 030 lignes ne viennent que de **`428`** formulations ; **`784`** éprouvettes partagent leur formulation avec une autre ligne, **`182`** formulations sont testées à plusieurs âges.
2. **Variables d'ingénieur (`mix_features.py`)** : rapports eau/ciment et eau/liant, liant total, log de l'âge.
3. **Modèles (`strength_models.py`)** : loi d'Abrams, ridge, LightGBM et LightGBM monotone (plus de ciment et plus d'âge ne peuvent pas affaiblir le béton, plus d'eau ne peut pas le renforcer).
4. **Protocoles** : K-fold mélangé sur les éprouvettes contre K-fold groupé par formulation (5 × 5) ; apprentissage jusqu'à 28 jours et test à 56-365 jours.

#### C. Résultats Métriques Clés
- **RMSE LightGBM** : **`4.10`** MPa en K-fold mélangé, **`5.16`** MPa sur des formulations inédites (R² **`0.90`**) ; la ridge ne bouge que de 0.1 MPa.
- **Monotonie** : le modèle libre fait baisser la résistance avec l'âge à 4 endroits de la courbe ; le modèle contraint jamais, pour **0.16 MPa** de RMSE.
- **Extrapolation en âge** : biais de **`-13`** MPa pour les arbres, **`+27`** MPa pour la loi d'Abrams.

<p align="center">
  <img src="images/cncst_rmse_by_protocol.png" alt="CNCST RMSE by Protocol" width="80%" /><br/>
  <sub><b>Figure 1. Écart de Validation.</b> RMSE par modèle, K-fold mélangé vs groupé par formulation.</sub>
</p>

#### D. Conclusion en Clair
> [!IMPORTANT]
> **Ce que montre l'étude concrètement** :
> 1. **Grouper par formulation** : le K-fold mélangé laisse LightGBM reconnaître des recettes déjà vues et flatte son erreur de 26 %.
> 2. **Imposer la physique coûte presque rien** : la contrainte monotone supprime les incohérences d'âge.
> 3. **Garder les essais tardifs** : aucun modèle entraîné sur 28 jours ne prédit correctement la résistance à 90 jours.

<p align="center">
  <img src="images/cncst_late_age_error.png" alt="CNCST Late Age Error" width="80%" /><br/>
  <sub><b>Figure 2. Extrapolation en Âge.</b> RMSE et biais à 56-365 jours pour des modèles appris jusqu'à 28 jours.</sub>
</p>

---

### 40. [SPCTC - Superconductor Critical Temperature: Repeated Materials, Grouped Folds and Undiscovered Families (21 263 Records)](https://github.com/elm-as/SPCTC)
> **Dépôt officiel** : [`elm-as/SPCTC`](https://github.com/elm-as/SPCTC) &bull; **Données** : UCI 464, Hamidieh (2018), base SuperCon

#### A. Problématique
Un modèle qui prédit la température critique (Tc) d'un supraconducteur sert à trier de nouveaux matériaux. Le découpage aléatoire habituel le teste sur des variantes de composés déjà vus.

#### B. Démarche
1. **Audit** : `21 263` mesures pour `15 542` formules et `3 365` ensembles d'éléments ; `8 511` lignes ont des variables identiques à une autre, avec un écart médian de `2.5 K` sur la cible.
2. **Trois K-fold** pour LightGBM : mélangé, groupé par formule, groupé par ensemble d'éléments (`YBa2Cu3O7` et `YBa2Cu3O6.5` ensemble).
3. **Une famille retirée** à chaque fois (cuprates, à base de fer, type MgB2), comme si elle n'était pas encore découverte.

#### C. Résultats Clés
- **RMSE** : **`9.26 K`** mélangé, `9.51 K` par formule, **`12.83 K`** par ensemble d'éléments (+39 %).
- **Famille inconnue** : les supraconducteurs au fer (Tc moyenne `21.5 K`) sont prédits à **`4.7 K`**, aucun au-dessus de 30 K.
- **Conclusion** : le modèle reconnaît les variantes, il ne découvre pas de famille.

<p align="center">
  <img src="images/spctc_family_holdout.png" alt="SPCTC Family Holdout" width="70%" /><br/>
  <sub><b>Figure 1. Famille retirée de l'apprentissage.</b> Tc mesurée contre Tc prédite.</sub>
</p>

---

### 41. [WNQLT - Wine Quality: Duplicate Audit, Ordinal Grade Models and Colour Transfer (6 497 Wines)](https://github.com/elm-as/WNQLT)
> **Dépôt officiel** : [`elm-as/WNQLT`](https://github.com/elm-as/WNQLT) &bull; **Cible** : `Note Sensorielle (3 à 9) à partir de 11 Mesures de Laboratoire`

#### A. Problématique Qualité Agroalimentaire
Les mesures de laboratoire suffisent-elles à prédire la note des dégustateurs ? Le jeu UCI Wine Quality (1 599 vins rouges, 4 898 blancs, Vinho Verde) est l'un des plus utilisés en enseignement, presque toujours avec un découpage aléatoire.

#### B. Démarche : Groupes de Doublons, Modèles Ordinaux & Transfert
1. **Audit (`wine_loader.py`)** : **`240`** rouges et **`937`** blancs répètent exactement une ligne précédente, note comprise ; aucun groupe de doublons n'a deux notes différentes. Les 6 497 lignes sont 5 320 vins distincts.
2. **Deux protocoles (`quality_models.py`)** : K-fold mélangé (les copies tombent des deux côtés) contre K-fold groupé (toutes les copies d'un vin dans le même pli), toutes les lignes notées dans les deux cas.
3. **Modèles ordonnés** : classe majoritaire, ridge arrondie, logit ordinal à cotes proportionnelles, LightGBM arrondi ; métrique principale le kappa pondéré quadratique.
4. **Transfert & leviers** : entraînement sur une couleur, notation de l'autre ; coefficients du logit ordinal par couleur.

#### C. Résultats Métriques Clés
- **LightGBM groupé** : kappa **`0.548`**, `56.9 %` de notes exactes, **`96.5 %`** à un point près (ridge et logit ordinal : `0.42`).
- **Fuite** : en mélangé, LightGBM passe à `0.628` sur tous les vins et **`0.792`** sur les vins dupliqués (contre `0.555` groupé) ; les modèles linéaires ne bougent pas.
- **Transfert** : LightGBM entraîné sur le blanc ne note pas le rouge (kappa **`0.18`**) ; les leviers diffèrent (alcool, acidité volatile, sulfates pour le rouge ; alcool, densité, sucre pour le blanc).

<p align="center">
  <img src="images/wnqlt_protocol_gap.png" alt="WNQLT Protocol Gap" width="88%" /><br/>
  <sub><b>Figure 1. Écart de Protocole.</b> Kappa par modèle, K-fold mélangé vs groupé, sur tous les vins et sur les vins dupliqués.</sub>
</p>

#### D. Conclusion en Clair
> [!IMPORTANT]
> **Ce que montre l'étude concrètement** :
> 1. **Chercher les doublons avant de découper** : un tiers du fichier est copié et le modèle flexible les mémorise.
> 2. **La chimie prédit la note de façon modérée** : presque toutes les erreurs sont à un point, mais les notes extrêmes sont ramenées vers le milieu.
> 3. **Un modèle par couleur** : la relation chimie-note ne se transpose pas du blanc au rouge.

<p align="center">
  <img src="images/wnqlt_chemical_drivers.png" alt="WNQLT Chemical Drivers" width="75%" /><br/>
  <sub><b>Figure 2. Leviers Chimiques.</b> Log-cotes d'une meilleure note par écart-type, rouge vs blanc.</sub>
</p>

---

### 42. [NIDSZ - Network Intrusion Detection & Zero-Day Generalization (UNSW-NB15)](https://github.com/elm-as/NIDSZ)
> **Dépôt officiel** : [`elm-as/NIDSZ`](https://github.com/elm-as/NIDSZ) &bull; **Dashboard** : [`artifacts/dashboard.html`](https://github.com/elm-as/NIDSZ/blob/main/artifacts/dashboard.html) &bull; **Cible** : `Cybersécurité Réseau, Généralisation Zero-Day (LOAO) & Contrainte Anti-Fatigue SOC`

#### A. Problématique Cybersécurité & Illusion des Scores Globaux
Sur le benchmark réseau réel `UNSW-NB15` (**`257 673` flux** : `175 341` train officiel / `82 332` holdout test officiel, 9 familles d'attaques), un `ROC-AUC` global de `0.98+` masque deux réalités critiques d'un vrai SOC : la **fatigue d'alerte** (un FPR de `5 %` inonde les analystes de milliers de fausses alertes/heure) et l'effondrement sur les **familles d'attaques jamais vues (*zero-day*)**.

#### B. Démarche : Ablation Raccourcis Lab, LOAO Zero-Day & Budget FPR `0.1 %`
1. **Partition Officielle & Audit d'Ablation (`Full-34` vs `Behavioral-24`)** : Zéro mélange train/test (`25.33 %` de chevauchement exact inter-splits audité) et retrait de `10` raccourcis d'en-têtes/tables du banc d'essai (`state`, `swin`, `ct_dst_sport_ltm`… représentant `13.11 %` du SHAP global).
2. **Protocole *Leave-One-Attack-Family-Out* (LOAO)** : Entraînement en retirant *intégralement* chacune des 7 familles majeures (`Backdoor`, `DoS`, `Worms`, `Exploits`, `Reconnaissance`, `Fuzzers`, `Shellcode`) pour mesurer le vrai rappel *zero-day* face aux `37 000` flux `Normal` du test.
3. **Points de Fonctionnement SOC & Latence** : Évaluation stricte à **`FPR ≤ 0.1 %`**, `0.5 %`, `1.0 %` + benchmark débit temps réel (`flux/sec`, `µs/flux`).

#### C. Résultats Métriques Clés
- **Holdout Officiel (`82 332` flux, `LightGBM + Platt OOF`)** : **`0.9810` ROC-AUC**, **`0.9864` PR-AUC**, **`80.77 %` Recall @ FPR ≤ 0.1 %**, **`86.43 %` @ 1.0 %**, **`100 688` flux/sec (`9.93 µs/flux`)**.
- **Modèle Comportemental Pur (`Behavioral-24`)** : **`0.9809` ROC-AUC**, **`85.08 %` @ 0.5 % FPR**, **`142 948` flux/sec (`7.00 µs/flux`)**, et **améliore la détection zero-day** sur `Exploits` (`+3.33 pp` @ 0.1 % FPR), `Worms` (`+2.27 pp`) et `Fuzzers` (`+0.0256` AUC).
- **Hétérogénéité Zero-Day LOAO (@ 1.0 % FPR)** : `Backdoor` **`96.40 %`**, `DoS` **`90.93 %`**, `Worms` **`79.55 %`**, mais chute sévère sur `Shellcode` (**`27.25 %`**, `5.03 %` @ 0.1 % FPR) et `Fuzzers` (`24.17 %`) ; `IsolationForest` non supervisé plafonne à `< 7 %`.

<p align="center">
  <img src="images/nidsz_soc_roc_low_fpr.png" alt="NIDSZ Low-FPR SOC ROC" width="88%" /><br/>
  <sub><b>Figure 1. Frontière Anti-Fatigue SOC.</b> 80.77 % de rappel à FPR ≤ 0.1 % avec calibration Platt OOF.</sub>
</p>

#### D. Conclusion en Clair
> [!IMPORTANT]
> **Ce que montre l'étude concrètement** :
> 1. **On peut bloquer 8 attaques sur 10 sans saturer l'équipe de sécurité** : Le détecteur arrête **80.8 %** des intrusions tout en gardant moins d'une fausse alerte pour 1 000 connexions normales, et analyse jusqu'à **143 000 connexions par seconde**.
> 2. **Aucune IA réseau seule n'arrête toutes les attaques inédites** : Face à une famille d'attaque jamais rencontrée avant, le modèle repère très bien les portes dérobées (`96 %`) et saturations DoS (`91 %`), mais rate la majorité des attaques discrètes de type `Shellcode` ou `Fuzzers`. En cybersécurité, il faut toujours plusieurs barrières complémentaires.

<p align="center">
  <img src="images/nidsz_zero_day_loao_recall.png" alt="NIDSZ Zero-Day LOAO Recall" width="88%" /><br/>
  <sub><b>Figure 2. Généralisation Zero-Day (LOAO).</b> Rappel sur familles d'attaques jamais vues et gain d'ablation comportementale.</sub>
</p>

---

### 43. [HHPWR - Day-Ahead Hourly Forecast of One Household's Electricity Use (2 075 259 Minutes, 2006-2010)](https://github.com/elm-as/HHPWR)
> **Dépôt officiel** : [`elm-as/HHPWR`](https://github.com/elm-as/HHPWR) &bull; **Données** : UCI 235, *Individual Household Electric Power Consumption*

#### A. Problématique
À minuit, prévoir la consommation de chacune des 24 heures suivantes d'une maison de Sceaux, comme le ferait un fournisseur ou une batterie domestique. Combien gagne-t-on sur « comme la semaine dernière » ?

#### B. Démarche
1. **Audit** : `1.25 %` de minutes manquantes, surtout en neuf trous de plus d'une heure (le plus long dure cinq jours) ; une heure à moins de 45 minutes valides est laissée manquante (`438` heures).
2. **Aucune information du jour visé** : veille, semaine précédente, moyenne de 4 semaines à la même heure, totaux de la veille, calendrier ; un test vérifie l'absence de fuite.
3. **Entraînement 2007-2009, test 2010** : trois bases naïves, LightGBM en erreur absolue et deux modèles quantiles (10 % et 90 %).

#### C. Résultats Clés
- **MAE** : semaine précédente `0.577`, veille `0.556`, moyenne de 4 semaines `0.491`, **LightGBM `0.417` kWh** (**`+28 %`**).
- **Intervalle 10-90 %** : couvre **`80.0 %`** des heures de 2010, comme prévu.
- **L'erreur est le soir** : `0.15` kWh la nuit, `0.64` kWh à 21 h ; la forme de la journée est juste, les pics d'appareils ne se placent pas à l'heure près.

<p align="center">
  <img src="images/hhpwr_model_scores.png" alt="HHPWR Model Scores" width="75%" /><br/>
  <sub><b>Figure 1. Erreur horaire en 2010.</b> Trois bases naïves et LightGBM.</sub>
</p>

---

## Environnement, Territoire & Mobilité (44-48)

### 44. [AQPMB - Beijing PM2.5: Gap Audit, 1-24 h Forecasts, Exceedance Alerts and Wind Cleaning (43 824 Hours)](https://github.com/elm-as/AQPMB)
> **Dépôt officiel** : [`elm-as/AQPMB`](https://github.com/elm-as/AQPMB) &bull; **Cible** : `Concentration PM2.5 à 1, 6 et 24 h & Alerte au-delà de 75 µg/m³`

#### A. Problématique Qualité de l'Air
Une alerte sanitaire ou une restriction de circulation se décide plusieurs heures à l'avance. Données : UCI Beijing PM2.5 (capteur de l'ambassade des États-Unis et météo de l'aéroport, 2010-2014). La concentration dépasse 75 µg/m³ pendant **48.5 %** des heures.

#### B. Démarche : Trous, Information Disponible & Persistance
1. **Audit (`air_loader.py`)** : `2 067` valeurs manquantes ; `176` dans des trous de 3 h ou moins (interpolées et marquées), `1 891` laissées manquantes, plus long trou **`155 h`** (septembre 2010).
2. **Variables à l'instant d'émission (`air_features.py`)** : PM2.5 actuel et passé, météo actuelle, variations de pression et de point de rosée, direction et vent cumulé, calendrier ; aucune météo future.
3. **Modèles (`pm_models.py`)** : persistance, climatologie mois × heure, ridge et LightGBM sur le log, réestimés fin 2012 pour tester 2013 et fin 2013 pour tester 2014.
4. **Alertes (`pm_evaluation.py`)** : AUC, rappel, précision et fausses alertes au seuil de 75 µg/m³.

#### C. Résultats Métriques Clés
- **Gain sur la persistance (RMSE)** : **`-1 %`** à 1 h, **`6 %`** à 6 h, **`11 %`** à 24 h ; ridge et LightGBM à égalité.
- **Alertes LightGBM** : AUC **`0.98`** à 1 h, **`0.89`** à 6 h, **`0.68`** à 24 h (rappel `56 %`, fausses alertes `32 %`).
- **Vent** : médiane **`15 µg/m³`** sous vent de nord-ouest soutenu contre **`97 µg/m³`** par vent de sud-est faible.

<p align="center">
  <img src="images/aqpmb_horizon_errors.png" alt="AQPMB Horizon Errors" width="88%" /><br/>
  <sub><b>Figure 1. Erreur par Horizon.</b> RMSE et AUC d'alerte des quatre modèles à 1, 6 et 24 h.</sub>
</p>

#### D. Conclusion en Clair
> [!IMPORTANT]
> **Ce que montre l'étude concrètement** :
> 1. **À une heure, la persistance est le modèle** : aucun apprentissage ne la bat.
> 2. **À 24 h, l'état actuel ne suffit pas** : les épisodes se terminent à l'arrivée d'un vent du nord, que seul un modèle météo peut annoncer.
> 3. **Un système utile à J+1 doit intégrer des prévisions de vent** comme variables d'entrée.

<p align="center">
  <img src="images/aqpmb_wind_cleaning.png" alt="AQPMB Wind Cleaning" width="75%" /><br/>
  <sub><b>Figure 2. Nettoyage par le Vent.</b> PM2.5 médian selon la direction et le vent cumulé.</sub>
</p>

---

### 45. [AIRQL - Low-Cost Gas Sensors: Missing Codes, a Computed Reference and Calibration Drift (9 357 Hours)](https://github.com/elm-as/AIRQL)
> **Dépôt officiel** : [`elm-as/AIRQL`](https://github.com/elm-as/AIRQL) &bull; **Cible** : `CO de Référence à partir de Capteurs Bon Marché`

#### A. Problématique Environnement
Remplacer un analyseur certifié par cinq capteurs à oxyde métallique. Données : UCI Air Quality (De Vito et al., 2008), relevés horaires de mars 2004 à avril 2005 dans une ville italienne.

#### B. Démarche : Audit, Calibration Unique & Recalibration Hebdomadaire
1. **Audit (`air_loader.py`)** : code `-200` pour les valeurs manquantes (18 % du CO, 90 % des NMHC) ; le benzène « de référence » est une courbe du capteur PT08.S2 (**R² `0.99998`**).
2. **Modèles (`calibration_models.py`)** : régression linéaire et LightGBM ; capteurs seuls, avec météo, avec NOx/NO2 de référence.
3. **Protocoles** : K-fold mélangé sur l'année, calibration une fois sur les 4 premières semaines, recalibration chaque semaine sur les 4 précédentes.

#### C. Résultats Métriques Clés
- **MAE linéaire** : **`0.33`** mg/m³ (mélangé), **`0.62`** (calibré une fois), **`0.38`** (chaque semaine).
- **Biais de la calibration de mars** : **`-0.94`** mg/m³ en décembre.
- **Recalibré chaque semaine**, le modèle linéaire vaut LightGBM (`0.376` contre `0.382`).

<p align="center">
  <img src="images/airql_mae_by_setting.png" alt="AIRQL MAE by Setting" width="88%" /><br/>
  <sub><b>Figure 1. Erreur par Protocole.</b> Trois jeux de variables, deux modèles, trois validations.</sub>
</p>

#### D. Conclusion en Clair
> [!IMPORTANT]
> **Ce que montre l'étude concrètement** :
> 1. **Le K-fold mélangé cache la dérive** des capteurs en mettant l'hiver dans l'apprentissage.
> 2. **Une calibration unique lit trop bas dès novembre.**
> 3. **Recalibrer chaque semaine compte plus que le choix du modèle.**

<p align="center">
  <img src="images/airql_monthly_drift.png" alt="AIRQL Monthly Drift" width="80%" /><br/>
  <sub><b>Figure 2. Biais Mensuel.</b> Calibration de mars contre recalibration hebdomadaire.</sub>
</p>

---

### 46. [CVTYP - Forest Cover Type: Random Splits, Neighbouring Cells and a Wilderness Area Never Seen (581 012 Cells)](https://github.com/elm-as/CVTYP)
> **Dépôt officiel** : [`elm-as/CVTYP`](https://github.com/elm-as/CVTYP) &bull; **Données** : UCI 31, *Covertype* (forêt nationale de Roosevelt, Colorado)

#### A. Problématique
Prédire l'essence dominante d'une parcelle de 30 m à partir du relief et du sol sert à cartographier des terrains non inventoriés. Un découpage aléatoire teste surtout des parcelles voisines de celles de l'apprentissage.

#### B. Démarche
1. **Audit** : `581 012` parcelles, 4 zones sauvages aux forêts très différentes ; le saule et peuplier (Cottonwood/Willow) ne pousse que dans une zone.
2. **LightGBM sous trois découpages** : aléatoire 80/20, benchmark d'origine (15 120 premières parcelles), une zone entière retirée.
3. **Sonde du plus proche voisin** : recopier l'essence de la parcelle d'apprentissage la plus semblable.

#### C. Résultats Clés
- **Aléatoire** : **`87.6 %`** ; **zone jamais vue** : **`40.6 %` à `57.7 %`**.
- **Le plus proche voisin bat le modèle** en aléatoire (**`91.4 %`**) : le test est fait de quasi-jumelles des parcelles apprises.
- **Sur 2 zones sur 4**, LightGBM fait moins bien que la réponse « essence principale de la zone ».

<p align="center">
  <img src="images/cvtyp_split_accuracy.png" alt="CVTYP Split Accuracy" width="75%" /><br/>
  <sub><b>Figure 1. Exactitude selon le découpage.</b> En rouge, chaque zone retirée de l'apprentissage.</sub>
</p>

---

### 47. [BKSHR - Bike Sharing Demand: Hourly Audit, Day-Ahead Forecasts and Weather Response (17 379 Hours)](https://github.com/elm-as/BKSHR)
> **Dépôt officiel** : [`elm-as/BKSHR`](https://github.com/elm-as/BKSHR) &bull; **Cible** : `Locations Horaires à J+1, Occasionnels vs Abonnés`

#### A. Problématique Mobilité Urbaine
Un opérateur de vélos en libre-service rééquilibre ses stations et planifie ses équipes la veille. Il lui faut une prévision heure par heure pour le lendemain et une idée de l'effet de la météo. Données : UCI Bike Sharing (Capital Bikeshare, Washington D.C., 2011-2012), locations horaires séparées entre occasionnels et abonnés.

#### B. Démarche : Grille Horaire, Trois Modèles & Deux Protocoles
1. **Audit (`rental_loader.py`)** : occasionnels + abonnés = total sur toutes les lignes ; la grille horaire complète révèle **`165`** heures absentes (8 jours de panne de 6 h ou plus) ; `22` relevés d'humidité à 0 % (un capteur bloqué une journée) passent en valeur manquante.
2. **Retards sans erreur de décalage (`demand_features.py`)** : demande 24 h et 168 h plus tôt, lue sur la grille et non sur l'ordre des lignes.
3. **Modèles (`demand_models.py`)** : même heure la semaine passée, GLM de Poisson (heure × jour ouvré), LightGBM Poisson, pour les occasionnels, les abonnés et le total.
4. **Protocoles** : réestimation mensuelle de juillet à décembre 2012 contre K-fold mélangé, notés sur les mêmes `4 337` heures ; scénarios météo appliqués à toutes les heures.

#### C. Résultats Métriques Clés
- **RMSLE sur le total** : naïf **`0.559`**, GLM **`0.379`**, LightGBM **`0.355`**, somme LightGBM occasionnels + abonnés **`0.346`**.
- **Protocole** : le K-fold mélangé annonce **`0.301`** pour LightGBM, une erreur sous-estimée de **15 %** ; le GLM n'y gagne que 3 %.
- **Météo** : à 6 °C, les occasionnels tombent à **`27 %`** de leur pic contre **`74 %`** pour les abonnés ; la pluie légère retire **`34 %`** et **`31 %`** des locations.

<p align="center">
  <img src="images/bkshr_validation_gap.png" alt="BKSHR Validation Gap" width="80%" /><br/>
  <sub><b>Figure 1. Écart de Validation.</b> RMSLE par modèle, K-fold mélangé vs réestimation mensuelle, sur les mêmes heures.</sub>
</p>

#### D. Conclusion en Clair
> [!IMPORTANT]
> **Ce que montre l'étude concrètement** :
> 1. **Valider dans l'ordre du temps** : le K-fold mélangé ignore la croissance de 2012 et flatte le meilleur modèle de 15 %.
> 2. **Modéliser séparément les deux clientèles** : leurs profils horaires et leur sensibilité au temps n'ont rien à voir.
> 3. **Les effets météo sont une borne haute** : ils utilisent la météo observée comme si c'était une prévision parfaite.

<p align="center">
  <img src="images/bkshr_weather_response.png" alt="BKSHR Weather Response" width="88%" /><br/>
  <sub><b>Figure 2. Réponse à la Météo.</b> Demande simulée selon la température et le type de temps, occasionnels vs abonnés.</sub>
</p>

---

### 48. [MTTRF - Interstate Traffic: Repeated Hours, a Midnight-Only Holiday Flag and Day-Ahead Forecasts (48 204 Rows)](https://github.com/elm-as/MTTRF)
> **Dépôt officiel** : [`elm-as/MTTRF`](https://github.com/elm-as/MTTRF) &bull; **Cible** : `Véhicules par Heure, Prévision à J+1`

#### A. Problématique Mobilité
Prévoir le trafic horaire du lendemain sur l'I-94 (Minneapolis-St Paul). Données : UCI Metro Interstate Traffic Volume (Hogue, 2019), octobre 2012 à septembre 2018, avec météo et jours fériés.

#### B. Démarche : Réparation de la Grille, Jours Fériés & Dernière Année
1. **Audit (`traffic_loader.py`)** : **`7 629`** heures répétées, **`11 976`** heures manquantes (59 % de 2015), températures à 0 K, jour férié noté seulement sur la ligne de minuit (61 lignes).
2. **Modèles (`traffic_models.py`)** : même heure la semaine précédente contre LightGBM (calendrier, décalages 24 h et 168 h, jour férié ; météo observée en option).
3. **Protocoles** : K-fold mélangé sur lignes brutes, sur heures uniques, puis test sur la dernière année.

#### C. Résultats Métriques Clés
- **MAE LightGBM** : **`193`** (mélangé, lignes brutes), `202` (heures uniques), **`215`** véhicules/h sur la dernière année, contre `343` pour la référence naïve.
- **Jours fériés** : erreur **`403`** avec le drapeau brut, **`347`** avec la journée entière.
- **Météo observée** : seulement `-1.9 %` d'erreur, alors qu'elle n'est pas connue la veille.

<p align="center">
  <img src="images/mttrf_error_by_setting.png" alt="MTTRF Error by Setting" width="90%" /><br/>
  <sub><b>Figure 1. Erreur par Protocole.</b> Même modèle, trois validations ; jours fériés contre autres jours.</sub>
</p>

#### D. Conclusion en Clair
> [!IMPORTANT]
> **Ce que montre l'étude concrètement** :
> 1. **Le trafic, c'est surtout le calendrier et la semaine précédente** : LightGBM bat la règle naïve de 37 %.
> 2. **Le gain vient de la réparation des données** : une ligne par heure et un jour férié sur toute la journée.
> 3. **La météo vaut 2 % au mieux.**

<p align="center">
  <img src="images/mttrf_thanksgiving_week.png" alt="MTTRF Thanksgiving Week" width="85%" /><br/>
  <sub><b>Figure 2. Semaine de Thanksgiving 2017.</b> La règle naïve place une heure de pointe sur le jour férié.</sub>
</p>

---

## Client, Commerce & Société (49-58)

### 49. [CLVBG - Customer Lifetime Value: BG/NBD + Gamma-Gamma vs LightGBM and the Seasonality Trap (Online Retail II 1.07M Lines)](https://github.com/elm-as/CLVBG)
> **Dépôt officiel** : [`elm-as/CLVBG`](https://github.com/elm-as/CLVBG) &bull; **Dashboard** : [`artifacts/dashboard.html`](https://github.com/elm-as/CLVBG/blob/main/artifacts/dashboard.html) &bull; **Cible** : `Valeur Client, Achats et Chiffre d'Affaires du Semestre Suivant, P(alive) & Ciblage`

#### A. Problématique Valeur Client & Budget Marketing
Une équipe marketing fixe ses budgets de fidélisation et choisit ses cibles à partir d'une prévision de la valeur future de chaque client. Deux familles s'affrontent : les modèles probabilistes « buy till you die » (BG/NBD pour le nombre d'achats, Gamma-Gamma pour leur montant), qui résument chaque client en quatre chiffres, et le machine learning (LightGBM), qui peut tout utiliser mais apprend sur une fenêtre passée qui ne ressemble pas forcément au futur.

#### B. Démarche : Nettoyage Audité, Coupure Calendaire & Trois Façons d'Entraîner LightGBM
1. **Données Réelles Nettoyées (`transaction_cleaning.py`)** : `1 067 371` lignes de ventes (UCI Online Retail II, déc. 2009 à déc. 2011) ; retrait des doublons (`34 335`), des lignes sans client (`235 151`), des frais de port et ajustements ; **annulations rapprochées en deux passes** (retour complet, puis retour partiel déduit de l'achat d'origine). Résultat : `5 839` clients et `32 716` journées d'achat pour `16.4 M£` nets.
2. **Coupure Calendaire (`rfm_summary.py`)** : les modèles voient les achats jusqu'au **10 juin 2011** et prédisent, pour les `4 936` clients déjà acquis, les journées d'achat et le chiffre d'affaires des 26 semaines suivantes, qui contiennent le pic de Noël.
3. **Cinq Modèles (`buy_till_you_die.py`, `clv_forecasters.py`)** : extrapolation naïve, BG/NBD + Gamma-Gamma (maximum de vraisemblance codé à la main), et LightGBM entraîné sur la dernière fenêtre (déc.-juin), sur la même saison un an plus tôt, ou sur 10 fenêtres empilées. Toutes les fenêtres cibles se terminent avant la coupure.
4. **Évaluation (`clv_evaluation.py`)** : erreurs par client, biais du total, part du chiffre d'affaires captée par les meilleurs clients prédits, calibration par décile, P(alive) contre rachat observé, bootstrap apparié.

#### C. Résultats Métriques Clés
- **Volume** : BG/NBD prédit **`0.98`** fois le nombre réel de journées d'achat du semestre ; LightGBM entre `0.66` et `1.76` selon sa fenêtre d'entraînement.
- **Chiffre d'affaires total** : BG/NBD **`0.83`** ; LightGBM **`0.48`** (fenêtre déc.-juin), **`1.54`** (même saison l'an passé), `0.61` (10 fenêtres empilées).
- **Erreur par client** : BG/NBD a la plus faible (`559 £` contre `610 £` à `827 £`) ; le bootstrap place l'écart avec le meilleur LightGBM à **`-51 £`** (IC 95 % `-95` à `-13`).
- **Ciblage** : les 20 % de clients jugés les plus précieux concentrent `74 %` à **`76 %`** du chiffre d'affaires suivant pour tous les modèles, y compris l'extrapolation naïve.
- **P(alive)** : les `1 609` clients n'ayant acheté qu'une fois sont « vivants » à 100 % pour BG/NBD ; seuls **`27 %`** rachètent.

<p align="center">
  <img src="images/clvbg_season_bias.png" alt="CLVBG Seasonality and Bias" width="88%" /><br/>
  <sub><b>Figure 1. Saisonnalité & Biais du Total.</b> Chiffre d'affaires mensuel avec les fenêtres d'entraînement de LightGBM, et total prédit sur total observé par modèle.</sub>
</p>

#### D. Conclusion en Clair
> [!IMPORTANT]
> **Ce que montre l'étude concrètement** :
> 1. **Un modèle de 2005 à quatre paramètres bat le gradient boosting** : BG/NBD tombe presque pile sur le nombre d'achats du semestre suivant et fait les plus petites erreurs par client. LightGBM, avec 14 variables et 33 000 lignes d'entraînement, ne classe pas mieux les clients.
> 2. **Classer les clients est facile, prévoir le bon niveau ne l'est pas** : 10 % des clients font 71 % du chiffre d'affaires et leur passé les trahit, donc tous les modèles les trouvent. En revanche, LightGBM recopie le niveau de la saison sur laquelle il a appris : il divise le budget par deux ou le gonfle de moitié selon la fenêtre choisie.

<p align="center">
  <img src="images/clvbg_alive_frequency.png" alt="CLVBG P(alive) and Frequency" width="88%" /><br/>
  <sub><b>Figure 2. Diagnostics BG/NBD.</b> Achats du semestre selon le nombre d'achats passés, et P(alive) contre rachat observé.</sub>
</p>

---

### 50. [OSPIN - Online Shoppers: Page-Value Leakage, Holiday Shift and Buyer Targeting (12 330 Sessions)](https://github.com/elm-as/OSPIN)
> **Dépôt officiel** : [`elm-as/OSPIN`](https://github.com/elm-as/OSPIN) &bull; **Cible** : `Achat dans la Session, Prédit sans Information Postérieure`

#### A. Problématique E-Commerce
Une boutique en ligne veut repérer les visiteurs prêts à acheter. Données : UCI Online Shoppers Purchasing Intention (Sakar et al., 2019), 12 330 sessions sur dix mois, 15.5 % d'achats.

#### B. Démarche : Audit de Fuite, Deux Jeux de Variables & Deux Protocoles
1. **Audit (`session_loader.py`)** : `PageValues` (Google Analytics) est calculée à partir des transactions réalisées ; le taux d'achat passe de **`3.9 %`** quand elle vaut 0 à **`56.3 %`** quand elle est positive.
2. **Variables (`session_features.py`)** : avec et sans `PageValues` ; le mois n'est jamais une variable.
3. **Modèles (`purchase_models.py`)** : régression logistique et LightGBM.
4. **Protocoles** : K-fold stratifié sur tous les mois contre apprentissage de février à octobre et test sur novembre-décembre.

#### C. Résultats Métriques Clés
- **AUC LightGBM** : **`0.912`** dans le cadre habituel, **`0.759`** sans `PageValues`, **`0.683`** sans `PageValues` et testé sur les fêtes.
- **Ciblage** : les 10 % de sessions les mieux notées contiennent **`18 %`** des acheteurs des fêtes (**`37 %`** avec `PageValues`).
- **Saisonnalité** : en novembre, **`25.4 %`** des sessions achètent, le modèle en attend **`13.7 %`**.

<p align="center">
  <img src="images/ospin_auc_by_setting.png" alt="OSPIN AUC by Setting" width="82%" /><br/>
  <sub><b>Figure 1. D'où Vient le Score.</b> AUC selon le jeu de variables et le protocole.</sub>
</p>

#### D. Conclusion en Clair
> [!IMPORTANT]
> **Ce que montre l'étude concrètement** :
> 1. **`PageValues` fait l'essentiel du score publié** : elle est construite à partir de l'achat lui-même.
> 2. **Les fêtes sont un autre marché** : un modèle qui n'a jamais vu novembre sous-estime ses acheteurs de moitié.
> 3. **Un outil de tri modeste** : utile pour prioriser, à recalibrer avec des données récentes avant le pic.

<p align="center">
  <img src="images/ospin_monthly_calibration.png" alt="OSPIN Monthly Calibration" width="80%" /><br/>
  <sub><b>Figure 2. Calibration Mensuelle.</b> Taux d'achat observé et prédit par mois.</sub>
</p>

---

### 51. [SCLDO - Supply Chain Late-Delivery & SLA Risk Intelligence (Olist 9 Tables)](https://github.com/elm-as/SCLDO)
> **Dépôt officiel** : [`elm-as/SCLDO`](https://github.com/elm-as/SCLDO) &bull; **Dashboard** : [`artifacts/dashboard.html`](https://github.com/elm-as/SCLDO/blob/main/artifacts/dashboard.html) &bull; **Cible** : `Supply Chain E-Commerce, Risque de Retard Pré-Expédition & Politique SLA`

#### A. Problématique & Enjeux Opérationnels
Sur le jeu relationnel réel `olistbr/brazilian-ecommerce` (**9 tables**, `99 441` commandes brutes → **`96 470` commandes livrées valides**, taux de retard `8.11 %`), comment anticiper les retards *avant expédition* sans fuite de dates transporteur (`order_delivered_carrier_date`), quantifier l'effet causal réel du retard sur la satisfaction client (`note 1★`), et optimiser les interventions SLA proactives sous coût asymétrique ?

#### B. Démarche & Validation Chronologique Sans Fuite
1. **Jointure 9 Tables & Historique Vendeur Passé Pur** : Distance géodésique Haversine (`99.51 %` de couverture sur `19 010` codes postaux géolocalisés), ratio fret/prix, délai promis et taux de retard vendeur strictement antérieur (`shift(1)` chronologique).
2. **Split Out-of-Time Strict & Ablation Fuite Transporteur** : Entraînement `≤ 2018-04-30` (`71 118` commandes, `8.79 %` retards), test hors-temps `2018-05 → 2018-08` (`25 352` commandes, `6.21 %`), CV temporelle expansive 5 plis et calibration isotonique imbriquée.
3. **Économétrie Causale Retard → Note `1★` & Politique SLA `8:1`** : Standardisation sur 9 groupes de confondants + contre-vérification IPW (120 réplications bootstrap, `n = 95 824`) et optimisation de seuil (`C_proactive = 10 R$` vs `C_loss = 80 R$`).

#### C. Résultats Métriques Clés
- **Modèle Pré-Expédition Propre (`LightGBM` OOT)** : **`0.7346` ROC-AUC**, **`0.1291` PR-AUC**, **`0.0574` Brier**, **`0.0093` ECE-10** (vs **`0.8456` ROC-AUC / `+0.1110` illusoire** lorsque `order_delivered_carrier_date` fuit).
- **Falaise Causale Note `1★`** : **`6.59 %`** à l'heure → **`14.37 %`** (`+7.78 pp`) à `1-3j` → **`52.74 %`** (**`+46.15 pp`**) à `4-7j` → **`66.72 %`** (**`+60.13 pp`**) au-delà de `7j`.
- **Politique SLA Optimale (`τ* = 0.130`)** : **`48.00 %`** de rappel (`21.38 %` ciblées), économisant **`2 477 R$` / 10 000 commandes** (vs `0.00 %` de rappel au seuil `0.50`).

<p align="center">
  <img src="images/scldo_causal_delay_reviews.png" alt="SCLDO Causal Delay to 1-Star Reviews" width="88%" /><br/>
  <sub><b>Figure 1. Effet Causal Retard → Note 1★.</b> Basculement brutal à +46.2 pp (4-7j) et +60.1 pp (>7j).</sub>
</p>

#### D. Conclusion en Clair
> [!IMPORTANT]
> **Ce que montre l'étude concrètement** :
> 1. **Jusqu'à 3 jours de retard, le client pardonne encore ; à partir du 4e jour, il sanctionne** : Un colis arrivé à l'heure reçoit 6.6 % de notes 1 étoile. Entre 1 et 3 jours de retard, on monte à 14.4 %. Mais dès **4 à 7 jours de retard**, plus d'un client sur deux (**52.7 %**) met 1 étoile, et **2 clients sur 3 (66.7 %)** au-delà d'une semaine.
> 2. **Prévenir le client avant qu'il ne s'énerve rapporte de l'argent** : On peut repérer les commandes à risque dès l'achat (selon le délai promis, la distance et l'historique du vendeur). Envoyer un message proactif ou un geste sur les 21 % de commandes les plus fragiles fait économiser **2 477 R$ par tranche de 10 000 commandes**.

<p align="center">
  <img src="images/scldo_sla_policy_economics.png" alt="SCLDO SLA Policy Economics" width="88%" /><br/>
  <sub><b>Figure 2. Optimisation SLA 8:1.</b> Économie nette de 2 477 R$ / 10 000 commandes au seuil τ* = 0.130.</sub>
</p>

---

### 52. [HTLBK - Hotel Cancellations: Check-in Leaks, Duplicate Bookings and an Honest 2017 Test (119 390 Bookings)](https://github.com/elm-as/HTLBK)
> **Dépôt officiel** : [`elm-as/HTLBK`](https://github.com/elm-as/HTLBK) &bull; **Cible** : `Annulation d'une Réservation d'Hôtel`

#### A. Problématique Hôtellerie
Prévoir les annulations pour piloter la surréservation. Données : Hotel Booking Demand (Antonio, Almeida & Nunes, 2019), 119 390 réservations d'un hôtel urbain et d'un hôtel balnéaire au Portugal, arrivées de juillet 2015 à août 2017, 37.0 % d'annulations.

#### B. Démarche : Audit des Fuites, Trois Jeux de Variables & Test 2017
1. **Audit (`booking_loader.py`)** : `reservation_status` recopie la cible ; **`31 994`** lignes en double ; colonnes remplies à l'arrivée (chambre attribuée, parking, modifications, pays).
2. **Modèles (`cancellation_models.py`)** : logistique et LightGBM sur toutes les colonnes, sans colonnes d'arrivée, puis colonnes connues à la réservation seulement.
3. **Protocoles** : K-fold mélangé sur toutes les années contre apprentissage 2015-2016 et test sur les arrivées 2017.

#### C. Résultats Métriques Clés
- **AUC** : **`0.957`** (toutes colonnes, mélangé) contre **`0.834`** (colonnes de réservation, 2017).
- **Parking demandé** : **`0 %`** d'annulation ; chambre changée : `5.4 %` ; pays Portugal : `56.6 %` contre `23.6 %`.
- **Top 20 % des réservations 2017** : **`85.4 %`** annulées, contre `38.7 %` en moyenne.

<p align="center">
  <img src="images/htlbk_auc_by_setting.png" alt="HTLBK AUC by Setting" width="82%" /><br/>
  <sub><b>Figure 1. AUC par Protocole.</b> Colonnes d'arrivée et K-fold mélangé gonflent le score.</sub>
</p>

#### D. Conclusion en Clair
> [!IMPORTANT]
> **Ce que montre l'étude concrètement** :
> 1. **Un modèle d'annulation ne peut utiliser que ce qui est connu à la réservation** : le reste décrit les clients venus.
> 2. **Les doublons et le mélange des années ajoutent 0.08 d'AUC.**
> 3. **2017 annule plus** : tous les modèles sous-estiment le taux de 4 à 7 points, il faut recalibrer avant de surréserver.

<p align="center">
  <img src="images/htlbk_checkin_signals.png" alt="HTLBK Check-in Signals" width="90%" /><br/>
  <sub><b>Figure 2. Signaux d'Arrivée.</b> Taux d'annulation par mois et selon les colonnes remplies à l'arrivée.</sub>
</p>

---

### 53. [APSAT - Airline Passenger Satisfaction: Data Audit, Survey vs Booking Predictors and Service Priorities (103 905 Answers)](https://github.com/elm-as/APSAT)
> **Dépôt officiel** : [`elm-as/APSAT`](https://github.com/elm-as/APSAT) &bull; **Dashboard** : [`artifacts/dashboard.html`](https://github.com/elm-as/APSAT/blob/main/artifacts/dashboard.html) &bull; **Cible** : `Satisfaction Globale du Passager, Leviers de Service par Segment & Effet des Retards`

#### A. Problématique Expérience Client Aérienne
Une compagnie aérienne demande à ses passagers de noter 14 services de 1 à 5 et s'ils sont satisfaits. Deux questions suivent : quels services font la satisfaction, et peut-on la prédire ? Les données (enquête « Airline Passenger Satisfaction » publiée sur Kaggle) proviennent ici d'une copie pédagogique dans laquelle des erreurs ont été volontairement introduites.

#### B. Démarche : Audit, Trois Jeux de Variables & Leviers par Segment
1. **Audit des Anomalies (`survey_loader.py`)** : `103 905` réponses ; `6` lignes aux valeurs impossibles (sentinelle `100 000 000`, « MMMMM », « XXXXXXXX ») et `6` lignes incomplètes retirées, `310` retards à l'arrivée complétés par le retard au départ ; la note 0 signifie « non applicable » (`15 930` réponses) et devient une valeur manquante.
2. **Variables & Segments (`survey_features.py`)** : indicateurs de profil, retards en log, trois segments (voyage d'affaires en classe Affaires, voyage d'affaires en économique, voyage personnel).
3. **Prédiction (`satisfaction_models.py`)** : régression logistique et LightGBM en validation croisée stratifiée à 5 plis, avec les notes du questionnaire ou avec les seules données de réservation et de vol.
4. **Leviers & Contrôle de Cohérence (`driver_analysis.py`, `satisfaction_evaluation.py`)** : effet de chaque note par segment, gain simulé d'un point de note, taux de satisfaction par niveau de note et par tranche de retard.

#### C. Résultats Métriques Clés
- **Audit** : une seule ligne piégée fait passer les 91 corrélations entre notes à **`1.00`** ; une fois nettoyées, elles vont de `-0.04` à `0.69` (moyenne `0.20`).
- **Prédiction** : AUC **`0.996`** avec les notes du questionnaire ; **`0.868`** avec les seules données de réservation et de vol (motif du voyage, classe, fidélité, retards).
- **Motif trop régulier** : aucun des `25 181` voyageurs personnels ayant noté le wifi 1 à 3 n'est satisfait, et presque tous ceux qui l'ont noté 5 ou « non applicable » le sont ; **`38 %`** des passagers sont dans une case segment × note wifi satisfaite à 1 % au plus ou 99 % au moins.
- **Leviers** : un point de wifi en plus vaudrait `+14.8` points de satisfaction en économique (voyage d'affaires) et `+18.2` en voyage personnel ; en classe Affaires, l'embarquement en ligne passe en tête (`+5.3`).
- **Retards** : `47.3 %` de satisfaits à l'heure contre `35.5 %` entre 16 et 60 minutes de retard, sans baisse supplémentaire au-delà.

<p align="center">
  <img src="images/apsat_audit_predictability.png" alt="APSAT Audit and Predictability" width="88%" /><br/>
  <sub><b>Figure 1. Audit & Prédictibilité.</b> Corrélations entre notes sur le fichier brut et nettoyé, et AUC par jeu de variables.</sub>
</p>

#### D. Conclusion en Clair
> [!IMPORTANT]
> **Ce que montre l'étude concrètement** :
> 1. **Nettoyer avant tout calcul** : une ligne piégée suffit à fausser toute la matrice de corrélation, les VIF et les transformations.
> 2. **Prédire la satisfaction à partir du même questionnaire est facile et peu utile** : le modèle sans les notes, qui s'applique à tous les passagers, garde une AUC de 0.87 grâce au motif du voyage et à la classe.
> 3. **Ces données ne se comportent pas comme une vraie enquête** : des groupes entiers de dizaines de milliers de passagers sont tous satisfaits ou tous insatisfaits selon la note wifi. Le jeu est probablement synthétique, et les leviers décrivent ce jeu plus que de vrais passagers.

<p align="center">
  <img src="images/apsat_wifi_rule_delays.png" alt="APSAT Wifi Pattern and Delays" width="88%" /><br/>
  <sub><b>Figure 2. Motif Wifi & Retards.</b> Taux de satisfaits par note wifi et par segment, et selon le retard à l'arrivée.</sub>
</p>

---

### 54. [HPAVM - Automated Valuation of King County Homes: Validation Protocols, Conformal Intervals and Lending Risk (2014-2015)](https://github.com/elm-as/HPAVM)
> **Dépôt officiel** : [`elm-as/HPAVM`](https://github.com/elm-as/HPAVM) &bull; **Dashboard** : [`artifacts/dashboard.html`](https://github.com/elm-as/HPAVM/blob/main/artifacts/dashboard.html) &bull; **Cible** : `Prix de Vente des Logements, Intervalles Conformes & LTV Réelle d'un Refinancement`

#### A. Problématique Évaluation Immobilière & Crédit Hypothécaire
Un modèle d'évaluation automatisée (AVM) donne un prix à un logement sans expert. Les prêteurs s'en servent pour dimensionner les refinancements et les prêts sur valeur domiciliaire. Si l'AVM surévalue, le ratio prêt/valeur (LTV) réel dépasse la cible et la perte en cas de défaut augmente. Deux questions comptent plus que le score en validation croisée : la précision sur des quartiers et des mois non vus, et la marge à prendre sur la valeur estimée.

#### B. Démarche : Quatre Modèles, Trois Protocoles & Intervalles Conformes
1. **Données Réelles (`house_sales_loader.py`)** : `21 613` ventes du comté de King (Seattle, mai 2014 à mai 2015, OpenML 42092) ; une ligne aberrante retirée (33 chambres sur 151 m²), `177` reventes d'un même logement.
2. **Quatre Modèles (`valuation_models.py`)** : régression hédonique avec effets code postal, ventes comparables (prix au pied carré médian des 10 ventes les plus proches), LightGBM avec le code postal en catégorie, LightGBM sur coordonnées.
3. **Trois Protocoles (`validation_protocols.py`)** : validation croisée par logement, validation en excluant des codes postaux entiers, et test temporel (apprentissage jusqu'en janvier 2015, calibration sur février, test de mars à mai, `4 752` ventes).
4. **Intervalles & Crédit (`conformal_intervals.py`, `valuation_evaluation.py`)** : intervalles conformes à 80 % et 90 %, globaux ou par tranche de prix prédit ; refinancement à 80 % de la valeur retenue et part des prêts dont la LTV réelle dépasse 90 % et 100 %.

#### C. Résultats Métriques Clés
- **Erreur médiane** : LightGBM sur coordonnées **`7.9 %`** en validation croisée, `9.1 %` au printemps 2015, **`10.3 %`** sur des codes postaux jamais vus.
- **Piège des catégories** : sur des codes postaux jamais vus, le modèle hédonique monte à `25.2 %` et le LightGBM avec code postal à **`29.6 %`** avec un biais de **`+24.7 %`**.
- **Dérive du marché** : entraînés jusqu'en janvier, tous les modèles sous-évaluent le printemps (`-2.6 %` en mars à `-6.0 %` en mai pour le meilleur).
- **Intervalles** : couverture `79.7 %` et `90.9 %` aux niveaux 80 % et 90 %, mais seulement `74.5 %` pour le cinquième le moins cher ; une largeur par tranche corrige cette tranche (`82.6 %`).
- **Crédit** : prêter 80 % de la valeur ponctuelle laisse **`12.7 %`** des prêts au-delà de 90 % de LTV réelle et `5.5 %` au-delà de 100 % ; prêter sur la borne basse à 80 % les ramène à **`3.0 %`** et `1.5 %`, pour `18 %` de volume de prêt en moins.

<p align="center">
  <img src="images/hpavm_accuracy_protocols.png" alt="HPAVM Accuracy by Protocol" width="88%" /><br/>
  <sub><b>Figure 1. Erreur par Protocole.</b> Erreur médiane de chaque modèle selon le protocole, et biais mensuel au printemps 2015.</sub>
</p>

#### D. Conclusion en Clair
> [!IMPORTANT]
> **Ce que montre l'étude concrètement** :
> 1. **La validation croisée aléatoire est le cas optimiste** : elle mesure la capacité à combler les trous entre des ventes déjà vues, aux prix de la même période.
> 2. **La localisation doit être codée de façon à s'étendre** : un code postal absent de l'apprentissage fait échouer les modèles qui en dépendent, alors que les coordonnées empruntent aux quartiers voisins.
> 3. **La valeur ponctuelle n'est pas une valeur de garantie** : un prêt sur huit dépasserait 90 % de LTV réelle ; la borne basse de l'intervalle conforme réduit ce risque par quatre.

<p align="center">
  <img src="images/hpavm_error_map_lending.png" alt="HPAVM Error Map and Lending" width="88%" /><br/>
  <sub><b>Figure 2. Carte des Erreurs & Risque de Crédit.</b> Surévaluations et sous-évaluations sur les ventes de test, et prêts au-delà de 90 % ou 100 % de LTV réelle selon la valeur retenue.</sub>
</p>

---

### 55. [STDPF - Student Performance: Zero-Grade Audit, Staged Early Warning and Tutoring Capacity (1 044 Enrolments)](https://github.com/elm-as/STDPF)
> **Dépôt officiel** : [`elm-as/STDPF`](https://github.com/elm-as/STDPF) &bull; **Cible** : `Échec de l'Année (note finale < 10/20), Prédit à l'Inscription puis après Chaque Période`

#### A. Problématique Éducation
Quels élèves vont échouer, et à quel moment l'établissement peut-il le savoir ? Données : UCI Student Performance (deux lycées portugais, mathématiques et portugais, 1 044 inscriptions). Les modèles publiés utilisent souvent les notes de période et annoncent des scores presque parfaits.

#### B. Démarche : Audit, Trois Étapes & Validation Groupée
1. **Audit (`student_loader.py`)** : les **`53`** notes finales à 0 ont toutes 0 absence et 33 avaient une note de période 2 positive : ce sont des examens non passés. **`744`** inscriptions appartiennent à **`366`** élèves présents dans les deux matières.
2. **Trois étapes (`student_features.py`)** : à l'inscription (profil seul), après la période 1 (+ G1 et absences), après la période 2 (+ G1, G2 et absences).
3. **Modèles (`failure_models.py`)** : régression logistique et LightGBM, validation stratifiée sur les lignes ou groupée par élève, 5 répétitions.
4. **Capacité (`failure_evaluation.py`)** : part des futurs échecs atteinte en accompagnant les x % d'élèves les plus à risque.

#### C. Résultats Métriques Clés
- **AUC groupée** : **`0.77`** à l'inscription, **`0.93`** après la période 1, **`0.96`** après la période 2 ; logistique et LightGBM à égalité.
- **Fuite entre matières** : faible ici (LightGBM `0.783` → `0.771`).
- **Capacité 20 %** : **`45 %`** des futurs échecs atteints à l'inscription, **`66 %`** après la période 1.
- **Facteurs à l'inscription** : les mathématiques, les échecs passés, le petit lycée MS, ne pas viser le supérieur, sortir souvent.

<p align="center">
  <img src="images/stdpf_auc_by_stage.png" alt="STDPF AUC by Stage" width="75%" /><br/>
  <sub><b>Figure 1. AUC par Étape.</b> Ce que l'établissement sait décide du moment où il peut alerter.</sub>
</p>

#### D. Conclusion en Clair
> [!IMPORTANT]
> **Ce que montre l'étude concrètement** :
> 1. **Les notes de période font tout le travail** : un score « avec G1 et G2 » décrit un détecteur tardif, pas une alerte précoce.
> 2. **Une note de 0 n'est pas une note** : c'est un examen manqué, à traiter comme un résultat à part.
> 3. **La période 1 est le bon moment** : deux tiers des futurs échecs repérés avec un budget de 20 %, et deux tiers de l'année devant soi.

<p align="center">
  <img src="images/stdpf_recall_at_capacity.png" alt="STDPF Recall at Capacity" width="75%" /><br/>
  <sub><b>Figure 2. Rappel à Capacité Limitée.</b> Part des futurs échecs atteinte selon le budget d'accompagnement.</sub>
</p>

---

### 56. [ADLTF - Adult Income: Fairness Audit, Blind Features, Proxies and Threshold Policies (48 842 Records)](https://github.com/elm-as/ADLTF)
> **Dépôt officiel** : [`elm-as/ADLTF`](https://github.com/elm-as/ADLTF) &bull; **Cible** : `Revenu > 50K $, Taux par Sexe et par Origine`

#### A. Problématique Équité Algorithmique
Un modèle de revenu sert de filtre. Traite-t-il les femmes et les hommes de la même façon, et suffit-il de supprimer la colonne « sexe » ? Données : UCI Adult (recensement américain de 1994), 32 561 personnes en apprentissage et 16 281 en test.

#### B. Démarche : Variantes « Aveugles », Proxys & Seuils
1. **Audit (`census_loader.py`)** : 30.4 % des hommes contre 10.9 % des femmes au-dessus de 50K ; `relationship` (« Husband »/« Wife ») code le sexe à **100 %**.
2. **Variantes (`census_features.py`)** : toutes les variables, sans le sexe, sans le sexe ni ses proxys (relationship, statut marital).
3. **Modèles (`income_models.py`)** : logistique et LightGBM sur le test officiel, plus un modèle qui prédit le sexe à partir des autres colonnes.
4. **Évaluation (`fairness_evaluation.py`)** : taux de sélection, TPR, FPR, précision et calibration par groupe ; seuil unique contre seuils par sexe à TPR égal.

#### C. Résultats Métriques Clés
- **Proxy** : les autres colonnes prédisent le sexe avec une AUC de **`0.93`** ; retirer le sexe laisse l'AUC à **`0.927`**.
- **Sans les proxys** : AUC **`0.886`**, et seuls **`59 %`** des femmes sélectionnées dépassent vraiment 50K (contre 81 % des hommes).
- **Seuils** : TPR femmes **`0.61`** contre hommes **`0.67`** au seuil unique ; égalisés à **`0.66`** sans perte d'exactitude mesurable.

<p align="center">
  <img src="images/adltf_rates_by_sex.png" alt="ADLTF Rates by Sex" width="80%" /><br/>
  <sub><b>Figure 1. Ratios Femmes / Hommes.</b> Sélection, TPR et FPR selon la variante.</sub>
</p>

#### D. Conclusion en Clair
> [!IMPORTANT]
> **Ce que montre l'étude concrètement** :
> 1. **L'aveuglement est cosmétique** : l'information sur le sexe reste dans les autres colonnes.
> 2. **Supprimer les proxys fait du tort** : le modèle perd en exactitude et surestime les femmes.
> 3. **L'équité se règle au seuil, en clair** : un seuil par sexe égalise les chances de détection à coût quasi nul.

<p align="center">
  <img src="images/adltf_threshold_policies.png" alt="ADLTF Threshold Policies" width="80%" /><br/>
  <sub><b>Figure 2. Politiques de Seuil.</b> TPR, sélection et exactitude, seuil unique vs seuils par sexe.</sub>
</p>

---

### 57. [GGVCF - Global Gun Violence & Civilian Firearms (2000-2024)](https://github.com/elm-as/GGVCF)
> **Dépôt officiel** : [`elm-as/GGVCF`](https://github.com/elm-as/GGVCF) &bull; **Dashboard** : [`artifacts/dashboard.html`](https://github.com/elm-as/GGVCF/blob/main/artifacts/dashboard.html) &bull; **Cible** : `Économétrie Causale & Criminologie`

#### A. Problématique & Enjeux Fondamentaux
Dans le débat international sur les politiques publiques de sécurité, une assertion intuitive prévaut : *plus une société civile est saturée en armes à feu, plus son taux d'homicide par arme à feu serait élevé*. Cette relation est-elle confirmée empiriquement à l'échelle mondiale, ou s'agit-il d'une illusion écologique masquant des facteurs macroéconomiques et institutionnels profonds ?

#### B. Démarche & Innovations Méthodologiques
1. **Harmonisation multi-sources** : Croisement des séries temporelles de l'ONUDC, des inventaires du *Small Arms Survey (2018)* et des indicateurs de la Banque Mondiale (WDI) sur 95 nations (217 profilées, 3 120 observations pays-années).
2. **Identification causale à Deux Effets Fixes (`Two-Way FE PanelOLS`)** : Modèle $\ln(\text{Homicides}_{it}) = \beta_1 \ln(\text{PIB}_{it}) + \beta_2 \text{Gini}_{it} + \alpha_i + \gamma_t + \varepsilon_{it}$ neutralisant l'hétérogénéité institutionnelle inobservable des pays et les chocs macroéconomiques annuels.
3. **Segmentation non supervisée (PCA + K-Means)** : Identification de 4 archétypes structurels mondiaux.

#### C. Résultats Métriques Clés
- **Corrélation non paramétrique de Spearman** : $\rho = -0.0026$ ($p = 0.9804$), nulle et statistiquement insignifiante.
- **Validité des Effets Fixes** : Test de pooling $F = 162.45$ ($p < 0.0001$), confirmant le rôle décisif des institutions nationales.
- **Poids de l'inégalité (Gini)** : **$59.8\%$** de la variance expliquée (Random Forest).
- **Élasticité protectrice du PIB** : $\beta = -0.3491$ ($p = 0.084$), attestant qu'une croissance économique de 10% diminue les homicides de ~3.5%.

<p align="center">
  <img src="images/quadrant_scatter.png" alt="GGVCF Quadrant Scatter" width="88%" /><br/>
  <sub><b>Le Paradoxe Empirique.</b> Découplage total entre densité d'armes civiles et taux d'homicide par arme.</sub>
</p>

#### D. Conclusion en Clair
> [!IMPORTANT]
> **Ce que montre l'étude concrètement** :
> 1. **Avoir plus d'armes dans un pays ne veut pas dire plus d'homicides** : À l'échelle mondiale, il n'y a aucun lien direct entre le nombre d'armes détenues par des civils et le taux de meurtres. La Suisse et la Serbie comptent beaucoup d'armes mais très peu d'homicides (< 0.5 pour 100 000 habitants), alors que le Salvador ou la Jamaïque subissent une violence extrême avec peu d'armes civiles.
> 2. **Ce qui fait exploser la violence, c'est la pauvreté et les inégalités** : Les écarts de richesse (indice de Gini) et la faiblesse de la justice expliquent l'essentiel des homicides. Réduire la violence passe d'abord par réduire les inégalités et renforcer les institutions, pas seulement par compter les armes.

---

### 58. [NWSPP - Online News Popularity: Random vs Forward Split, Label Age and an Editor's View (39 644 Articles)](https://github.com/elm-as/NWSPP)
> **Dépôt officiel** : [`elm-as/NWSPP`](https://github.com/elm-as/NWSPP) &bull; **Données** : UCI 332, *Online News Popularity*

#### A. Problématique
L'article d'origine prédit si un article de Mashable sera populaire (au moins 1 400 partages) par validation croisée aléatoire. Le résultat tient-il quand on entraîne sur le passé et teste sur le futur, et qu'apporte-t-il à une rédaction ?

#### B. Démarche
1. **Dates** tirées des URL ; `timedelta` place tous les articles dans la même semaine de collecte (début janvier 2015).
2. **Validations** : aléatoire 5 plis, découpage au 1er juillet 2014, test mois par mois sur 2014 ; ablation des groupes de variables suspects (`kw_*`, `self_reference_*`).
3. **Vue rédaction** : mettre en avant les 10 % d'articles aux partages prédits les plus élevés.

#### C. Résultats Clés
- **AUC `0.738`** en aléatoire comme en chronologique ; de `0.69` à `0.78` selon le mois, sans dérive.
- **Pas de raccourci caché** : retirer les statistiques de mots-clés coûte `0.013` d'AUC, les partages des articles cités `0.006`.
- **Âge de l'étiquette** : les articles de moins de 90 jours à la collecte sont populaires à `47-49 %`, contre `54-56 %` pour les plus anciens.
- **Rédaction** : le top 10 % capte `2.4 fois` plus d'articles viraux que le hasard, mais le modèle n'explique que `15 %` de la variance des partages.

<p align="center">
  <img src="images/nwspp_validation_schemes.png" alt="NWSPP Validation Schemes" width="75%" /><br/>
  <sub><b>Figure 1. Validation aléatoire contre chronologique, et ablation.</b></sub>
</p>

---

## Business Intelligence & Data Engineering (59-65)

Sept systèmes de données de bout en bout, sans modèle prédictif : extraction, chargement idempotent, entrepôt **DuckDB**, transformations et tests **dbt**, rapport HTML autonome. Chaque dépôt suit la même charte `ELMAS.md` (couches `core`, `ingestion`, `transformation`, `reporting`).

| Projet | Source | Volume | Entrepôt | Tests | Point clé |
|---|---|---|---|---|---|
| **NYTLC** | Fichiers mensuels TLC (Parquet) | 9 554 778 courses | Schéma en étoile, 9 modèles | 18 dbt + 9 pytest | Les remboursements se compensent, ils ne se suppriment pas : 2.99 M$ d'écart sur le trimestre. |
| **UKPPD** | Land Registry Price Paid (CSV) | 1 794 981 ventes | 6 modèles | 15 dbt + 10 pytest | La catégorie B (17.9 % des ventes) fausse la moyenne ; prix et évolutions sur ventes standard. |
| **WBDEV** | API Banque mondiale (JSON paginé) | 296 entités x 4 indicateurs x 25 ans | 8 modèles | 13 dbt + 10 pytest | 79 agrégats mêlés aux pays : sans filtre, la population mondiale est comptée dix fois. |
| **DVBKE** | Trajets Divvy mensuels (ZIP/CSV) | 2 215 322 trajets | Fait incrémental + snapshot SCD2, 9 modèles | 13 dbt + 9 pytest | Les identifiants de station ne sont pas des clés : 5 ont été réattribués à 10-29 km d'un mois sur l'autre. |
| **CIGBR** | API Carbon Intensity (JSON, fenêtres de 14 jours) | 17 568 demi-heures | Grille UTC + heure locale, 7 modèles | 11 dbt + 10 pytest | Fenêtres qui se chevauchent, demi-heures manquantes, jours de 46 et 50 demi-heures ; lire l'UTC comme heure locale fausse l'été de 20 g. |
| **USGEQ** | API FDSN de l'USGS (CSV, fenêtres mensuelles) | 155 899 événements | Fait par événement + 8 marts, 10 modèles | 10 dbt + 12 pytest | Limite de 20 000 lignes par requête, 3 716 non-séismes, 12 échelles de magnitude, un identifiant qui change en 30 min ; un comptage brut est une carte des sismomètres. |
| **EUSTX** | API Eurostat (JSON-stat, 6 requêtes) | 67 028 observations | Fait pays-mois + 6 marts, 8 modèles | 10 dbt + 10 pytest | L'UE27 se reconstruit à 0.028 pp près, mais paraît avant que tous les pays aient publié ; trois pays publient leur tendance comme série corrigée. |

### 59. [NYTLC - NYC Yellow Taxi ETL: Idempotent Landing, Quality Quarantine, a dbt Star Schema and a Revenue Report (9.55 M Trips)](https://github.com/elm-as/NYTLC)
> **Dépôt officiel** : [`elm-as/NYTLC`](https://github.com/elm-as/NYTLC) &bull; **Livrable** : `Rapport Mensuel Qualité & Chiffre d'Affaires`

#### A. Problématique
Combien la flotte de taxis jaunes a-t-elle encaissé au premier trimestre 2024 ? Les fichiers bruts contiennent des remboursements écrits comme des copies négatives, des distances nulles et des horodatages hors du mois.

#### B. Démarche ETL
1. **Chargement (`landing_loader.py`)** : chaque fichier est haché (SHA-256) et inscrit dans un manifeste ; une seconde exécution ne recharge rien, un fichier modifié bloque la chaîne.
2. **Transformation (dbt)** : `stg_yellow_trips` ajoute une colonne booléenne par règle de qualité ; `fct_trips` garde toutes les lignes avec `is_clean` ; dimensions zone, paiement, date ; quatre marts.
3. **Tests** : clés, relations, valeurs admises, une ligne de fait par ligne brute, chiffre d'affaires réconcilié au centime.

#### C. Résultats Clés
- **`95.6 %`** des lignes passent toutes les règles ; **`215 764`** distances nulles, **`115 895`** remboursements appariés à **`100 247`** courses d'origine.
- **Chiffre d'affaires net `256.7 M$`** ; supprimer les lignes négatives le surestime de **`2.99 M$`**.
- **Pourboire** : `22.5 %` du tarif par carte contre `18.1 %` en moyenne tous paiements confondus, car les pourboires en espèces ne sont pas saisis.

<p align="center">
  <img src="images/nytlc_revenue_reconciliation.png" alt="NYTLC Revenue Reconciliation" width="75%" /><br/>
  <sub><b>Figure 1. Trois Façons de Compter le Chiffre d'Affaires.</b> Compensé, lignes négatives supprimées, courses propres.</sub>
</p>

---

### 60. [UKPPD - England & Wales House Prices: Price Paid ETL, Update Records, Category B and a Mix-Adjusted Market Report (1.79 M Sales)](https://github.com/elm-as/UKPPD)
> **Dépôt officiel** : [`elm-as/UKPPD`](https://github.com/elm-as/UKPPD) &bull; **Livrable** : `Rapport Marché Immobilier Angleterre & Pays de Galles`

#### A. Problématique
Le registre foncier publie toutes les ventes résidentielles, mais mélange ventes standard (A) et autres (B : saisies, achats par des sociétés, transferts de portefeuille), et diffuse ses corrections comme des enregistrements de mise à jour.

#### B. Démarche ETL
1. **Chargement typé** : les 16 colonnes reçoivent un type explicite (DuckDB lirait la tenure `F` comme un booléen) ; manifeste haché et idempotence.
2. **Staging** : la dernière version de chaque transaction l'emporte, les suppressions (`D`) disparaissent.
3. **Marts** : effet de catégorie, marché mensuel, évolution ajustée du mix de biens, évolution par comté.

#### C. Résultats Clés
- **Catégorie B** : `17.9 %` des ventes, moyenne **`563 731 £`** contre `368 948 £` en A, et **`79 %`** des ventes au-delà de 5 M£.
- **Médiane 2024** : **`+1.57 %`** brute, `+1.58 %` à mix constant (le mix n'a presque pas bougé).
- **Le Nord progresse plus vite** : Merseyside `+6.2 %`, Grand Manchester `+5.6 %`, Londres `+1.0 %`.

<p align="center">
  <img src="images/ukppd_category_effect.png" alt="UKPPD Category Effect" width="75%" /><br/>
  <sub><b>Figure 1. Effet de Catégorie.</b> Médiane et moyenne par catégorie et par année.</sub>
</p>

---

### 61. [WBDEV - World Bank API ETL: Paginated Snapshots, Aggregates Mixed with Countries, Coverage and a Country Scorecard (217 Economies)](https://github.com/elm-as/WBDEV)
> **Dépôt officiel** : [`elm-as/WBDEV`](https://github.com/elm-as/WBDEV) &bull; **Livrable** : `Tableau de Bord Pays (Dernière Valeur Disponible)`

#### A. Problématique
L'API de la Banque mondiale renvoie pays et agrégats (régions, groupes de revenu, « World ») dans la même liste, et les dernières années sont incomplètes.

#### B. Démarche ETL
1. **Extraction (`api_extractor.py`)** : pagination, trois tentatives par appel, instantané écrit dans un dossier temporaire puis renommé ; instantané daté versionné pour reproduire sans réseau.
2. **Staging** : drapeau `is_aggregate` depuis `/country` ; seuls les 217 pays entrent dans les faits.
3. **Tests** : la somme des pays doit égaler la ligne « World » officielle à 0.5 % près chaque année.

#### C. Résultats Clés
- **Population 2023** : **`79.5`** milliards en sommant tout, **`8.06`** officiellement.
- **PIB par habitant 2023** : **`22 296 $`** en moyenne des pays, **`13 424 $`** pondéré par la population.
- **Couverture** : `92.2 %` des pays publient le PIB par habitant 2024 ; dernière valeur en 2011 pour l'Érythrée.

<p align="center">
  <img src="images/wbdev_world_population_check.png" alt="WBDEV World Population Check" width="75%" /><br/>
  <sub><b>Figure 1. Agrégats.</b> Population mondiale selon trois méthodes.</sub>
</p>

---

### 62. [DVBKE - Divvy Bike Share ETL: Month-by-Month Loads, an Incremental Fact, an SCD2 Station Snapshot and a Monthly Report (2.22 M Rides)](https://github.com/elm-as/DVBKE)
> **Dépôt officiel** : [`elm-as/DVBKE`](https://github.com/elm-as/DVBKE) &bull; **Livrable** : `Rapport Mensuel Vélos en Libre-Service`

#### A. Problématique
Divvy (Chicago) publie un fichier de trajets par mois. Les stations changent de nom, et certains identifiants sont réutilisés pour un autre lieu.

#### B. Démarche ETL
1. **Chargement mois par mois** : manifeste haché, archive ZIP contrôlée, types explicites ; `dbt build` après chaque mois.
2. **Fait incrémental** : `fct_rides` n'insère que les trajets des fichiers nouveaux.
3. **Historique des stations (SCD2)** : snapshot dbt du nom dominant de chaque identifiant, daté par mois de données.

#### C. Résultats Clés
- **`97.5 %`** de trajets propres ; **`19.0 %`** partent sans station (vélos électriques en libre stationnement).
- **8 identifiants renommés** entre juin et août : 3 corrections d'orthographe, **5 réattribués à 10-29 km**.
- **Jointure sur l'identifiant seul** : 390 trajets reçoivent un autre nom, 13 sont placés à plus de 1 km de leur départ.

<p align="center">
  <img src="images/dvbke_station_history.png" alt="DVBKE Station History" width="55%" /><br/>
  <sub><b>Figure 1. Historique SCD2.</b> Positions successives des identifiants renommés.</sub>
</p>

---

### 63. [CIGBR - Great Britain Grid Carbon Intensity ETL: 14-Day API Windows, Overlaps, Clock Changes and a Grid Report (17 568 Half-Hours)](https://github.com/elm-as/CIGBR)
> **Dépôt officiel** : [`elm-as/CIGBR`](https://github.com/elm-as/CIGBR) &bull; **Livrable** : `Rapport Carbone du Réseau Britannique`

#### A. Problématique
Mesurer, demi-heure par demi-heure, le CO2 de l'électricité britannique en 2024. L'API limite chaque requête à 14 jours, travaille en UTC, et le Royaume-Uni change d'heure deux fois par an.

#### B. Démarche ETL
1. **Extraction par fenêtres** : 27 fenêtres de 14 jours par point d'accès, fichiers écrits de façon atomique et versionnés.
2. **Nettoyage** : **`26`** doublons dus au chevauchement des fenêtres supprimés ; grille complète de **`17 568`** demi-heures, **`31`** manquantes signalées.
3. **Deux horloges** : chaque demi-heure en UTC et en heure britannique ; un test exige un jour de 46 et un jour de 50 demi-heures.

#### C. Résultats Clés
- **Intensité moyenne `125.1 g/kWh`** ; de `83.9` g en août à `171.4` g en novembre, au rythme de la part du gaz (17.5 % contre 38 %).
- **Prévision** : erreur absolue moyenne de **`10.2 g`**.
- **Fuseau horaire** : en été, lire l'UTC comme heure locale décale le pic du soir d'une heure, jusqu'à **`19.9 g`** d'erreur à 22 h.

<p align="center">
  <img src="images/cigbr_local_vs_utc.png" alt="CIGBR Local vs UTC" width="75%" /><br/>
  <sub><b>Figure 1. Heure Locale contre UTC.</b> Profil horaire d'été de l'intensité carbone.</sub>
</p>

---

### 64. [USGEQ - USGS Earthquake Catalogue ETL: Month Windows under an API Limit, Non-Earthquakes, Twelve Magnitude Scales and Network Completeness (155 899 Events)](https://github.com/elm-as/USGEQ)
> **Dépôt officiel** : [`elm-as/USGEQ`](https://github.com/elm-as/USGEQ) &bull; **Source** : API FDSN de l'USGS (catalogue ComCat)

#### A. Problématique
« Combien de séismes en 2024, et où ? » L'API refuse plus de 20 000 lignes par requête, et le catalogue mélange réseaux, échelles de magnitude et événements qui ne sont pas des séismes.

#### B. Démarche
1. **Extraction** : 12 fenêtres mensuelles, chacune comptée d'abord (`/count`) pour échouer plutôt que tronquer ; écriture via fichier `.partial`.
2. **Chargement idempotent** dans DuckDB (colonnes en texte, manifeste SHA-256), puis **dbt** : `stg_events`, `fct_events` (une ligne par événement, dernière version), 8 marts, tests sur les clés, les 12 mois et la limite de l'API.
3. **Semaine récente ré-extraite** à chaque exécution pour mesurer les révisions.

#### C. Résultats Clés
- **`155 899`** événements, dont **`3 716`** qui ne sont pas des séismes : `98.9 %` des tirs de carrière ont lieu entre 8 h et 18 h solaires, contre `39.2 %` des séismes.
- **12 échelles de magnitude** ; **`87.2 %`** des séismes viennent des réseaux régionaux américains, complets dès **M1.1** en Californie du Sud contre **M4.6** pour le réseau mondial.
- **Révisions** : un séisme publié 9 s après la secousse par l'alerte précoce (`ew1797598180`, M4.2, automatique) disparaît 30 min plus tard et revient sous `nc75480136` (M3.92, revu) : l'identifiant d'un événement récent n'est pas une clé stable ; `73.7 %` des événements de moins de 6 h sont encore automatiques.

<p align="center">
  <img src="images/usgeq_network_completeness.png" alt="USGEQ Network Completeness" width="75%" /><br/>
  <sub><b>Figure 1. Complétude par réseau.</b> Une carte des comptages est une carte des sismomètres.</sub>
</p>

---

### 65. [EUSTX - Eurostat Monthly Unemployment ETL: Rebuilding the EU27 Rate, Trend Posing as Seasonal Adjustment and Uneven Coverage (67 028 Observations)](https://github.com/elm-as/EUSTX)
> **Dépôt officiel** : [`elm-as/EUSTX`](https://github.com/elm-as/EUSTX) &bull; **Source** : API de diffusion d'Eurostat, jeu `une_rt_m` (CC BY 4.0)

#### A. Problématique
Le taux de chômage européen publié chaque mois peut-il être reconstruit à partir des pays membres, et que cache la série (trous, signalements, méthodes d'ajustement) ?

#### B. Démarche
1. **Extraction** : six requêtes JSON-stat (taux et nombre × brut, corrigé des variations saisonnières, tendance), structure et filtres vérifiés, écriture via fichier `.partial`, un instantané par jour.
2. **Chargement idempotent** dans DuckDB : cellules JSON-stat aplaties en lignes, drapeaux de statut conservés, manifeste SHA-256.
3. **dbt** (19 nœuds) : `stg_observations`, `fct_unemployment`, 6 marts, liste des 27 membres en seed, tests dont `assert_eu_recompute_close` (écart UE27 au plus 0.1 pp).

#### C. Résultats Clés
- **UE27 reconstruite** à **`0.028 pp`** en moyenne (`0.075` au plus) sur 320 mois : la population active est déduite de taux publiés à une décimale.
- **Publié avant tous les pays** : en octobre 2026 Malte n'a pas publié, mais le total européen dépasse de 11 000 la somme des 26 autres.
- **Allemagne, Pays-Bas et Islande** : la série « corrigée des variations saisonnières » est identique à la tendance chaque mois ; ailleurs l'écart va jusqu'à 8.2 pp (Macédoine du Nord, avril 2013).
- **Couverture** : Malte, Suisse, Türkiye et Bosnie-Herzégovine ont deux mois de retard ; les États-Unis n'ont pas d'octobre 2025.

<p align="center">
  <img src="images/eustx_eu_recompute.png" alt="EUSTX EU Recompute" width="75%" /><br/>
  <sub><b>Figure 1. Taux UE27 reconstruit moins taux publié.</b> En rouge, un mois où un membre manque.</sub>
</p>

---

## De l'Entrepôt au Modèle : Data Science sur les Produits BI (66-68)

Trois projets de Data Science qui partent des entrepôts construits plus haut au lieu de fichiers bruts. Chacun lit une table testée par dbt (ou la copie Parquet versionnée dans son dépôt), puis suit la structure habituelle des projets de modélisation (`core`, `ingestion`, `features`, `modeling`, `evaluation`, `visualization`).

| Projet | Entrepôt source | Table lue | Question | Tests | Point clé |
|---|---|---|---|---|---|
| **CIFCT** | CIGBR | `fct_half_hours` | Prévoir l'intensité carbone de 30 min à 24 h | 10 pytest | L'historique seul bat la prévision officielle jusqu'à 1 h ; à 24 h il ne fait pas mieux que la veille. |
| **DVDMD** | DVBKE | `fct_rides` + `mart_station_history` | Prévoir les départs du lendemain par station | 11 pytest | Sans météo, le modèle égale une moyenne par station et jour ; avec météo, l'erreur des jours de pluie est presque divisée par deux. |
| **WBLEX** | WBDEV | `fct_indicator_values` + `dim_country` | Expliquer l'espérance de vie d'un pays | 11 pytest | Mélanger les années d'un pays divise l'erreur apparente par deux ; sur des pays inédits, une droite vaut le boosting. |

### 66. [CIFCT - Forecasting Great Britain's Carbon Intensity from the CIGBR Warehouse (Six Horizons, 17 568 Half-Hours)](https://github.com/elm-as/CIFCT)
> **Dépôt officiel** : [`elm-as/CIFCT`](https://github.com/elm-as/CIFCT) &bull; **Source** : [`CIGBR`](https://github.com/elm-as/CIGBR) `marts.fct_half_hours`

#### A. Problématique
Jusqu'à quelle échéance l'historique de l'intensité carbone suffit-il pour la prévoir, comparé à la prévision officielle ?

#### B. Démarche
1. **Entrée** : la grille complète de `17 568` demi-heures construite et testée par CIGBR (chevauchements supprimés, heure britannique).
2. **Découpage temporel** : apprentissage janvier-septembre 2024, test octobre-décembre ; six échéances de 30 min à 24 h.
3. **Cible en variation** : le modèle prédit l'écart à la dernière valeur connue ; une variante ajoute le mix de production de la demi-heure visée (fuite).

#### C. Résultats Clés
- **À 1 h** : erreur absolue moyenne de **`6.0 g`** contre **`9.7 g`** pour la prévision officielle.
- **À 24 h** : **`44.5 g`**, comme la valeur de la veille (`44.7 g`) ; il manque la météo.
- **Fuite** : avec le mix de la demi-heure visée, le modèle « bat » la prévision officielle (`9.3 g`) en lisant presque la réponse.

<p align="center">
  <img src="images/cifct_mae_by_horizon.png" alt="CIFCT MAE by Horizon" width="75%" /><br/>
  <sub><b>Figure 1. Erreur par échéance.</b> Le modèle passe au-dessus de la prévision officielle à partir de 2 h.</sub>
</p>

---

### 67. [DVDMD - Next-Day Demand at 100 Divvy Stations from the DVBKE Warehouse (Weather as the Missing Input)](https://github.com/elm-as/DVDMD)
> **Dépôt officiel** : [`elm-as/DVDMD`](https://github.com/elm-as/DVDMD) &bull; **Source** : [`DVBKE`](https://github.com/elm-as/DVBKE) `marts.fct_rides`

#### A. Problématique
Prévoir la veille le nombre de départs de chaque station, pour redistribuer les vélos la nuit.

#### B. Démarche
1. **Entrée** : trajets propres de `fct_rides` pour les 100 stations les plus actives, **hors des 8 identifiants renommés** relevés par le snapshot SCD2 de DVBKE ; `850 223` trajets sur 92 jours.
2. **Variables connues la veille** : jour, jours fériés, départs à J-1, J-7, J-14, moyenne sur 7 jours ; puis météo du jour (Open-Meteo).
3. **Découpage** : apprentissage juin-juillet, test août 2024 ; LightGBM Poisson contre deux références simples.

#### C. Résultats Clés
- **Sans météo** : `16.78` départs d'erreur par station-jour, pas mieux que la moyenne par station et jour de semaine (`16.70`).
- **Avec météo** : **`15.19`** ; les jours de pluie passent de `28.3` à **`15.4`**, l'erreur sur le total du réseau de `10.6 %` à **`7.3 %`**.
- **Limite** : la météo utilisée est celle observée ; en production ce serait une prévision.

<p align="center">
  <img src="images/dvdmd_august_network.png" alt="DVDMD August Network" width="75%" /><br/>
  <sub><b>Figure 1. Août 2024.</b> Départs réels et prévus, avec la pluie en journée.</sub>
</p>

---

### 68. [WBLEX - Life Expectancy from the WBDEV Warehouse: Three Ways to Validate a Country Model (212 Countries)](https://github.com/elm-as/WBLEX)
> **Dépôt officiel** : [`elm-as/WBLEX`](https://github.com/elm-as/WBLEX) &bull; **Source** : [`WBDEV`](https://github.com/elm-as/WBDEV) `marts.fct_indicator_values`

#### A. Problématique
Le PIB par habitant, l'accès à l'électricité, la population et la région expliquent-ils l'espérance de vie d'un pays, et comment le mesurer honnêtement ?

#### B. Démarche
1. **Entrée** : le panel pays de WBDEV ; le chargement refuse toute ligne sans région, donc **aucun agrégat** ; `5 195` pays-années complètes, 212 pays.
2. **Trois validations** : pays-années mélangées, pays inédits (groupé par pays), années futures (apprentissage jusqu'à 2018).
3. **Référence linéaire** et résidus par pays sur 2015-2024.

#### C. Résultats Clés
- **Validation** : **`1.52`** an d'erreur en mélangé contre **`2.80`** sur des pays inédits ; une régression linéaire fait `2.84`.
- **COVID** : appris jusqu'en 2018, le modèle surestime 2021 de **`1.15`** an en moyenne.
- **Résidus** : la Centrafrique (`-14.4` ans) et le Soudan du Sud (`-13.4`) vivent bien moins longtemps que prévu ; le Burundi (`+10.9`) et l'Éthiopie (`+8.1`) bien plus.

<p align="center">
  <img src="images/wblex_validation_schemes.png" alt="WBLEX Validation Schemes" width="75%" /><br/>
  <sub><b>Figure 1. Trois validations.</b> Le même modèle, trois erreurs différentes.</sub>
</p>

---

## Protocole de Gouvernance & Synchronisation Multi-Dépôts

L'orchestration des dépôts satellites et la cohérence de livraison entre le hub maître et les sous-modules sont régies par le protocole strict défini dans **[`WORKFLOW.md`](./WORKFLOW.md)** :

1. **Synchronisation ascendante obligatoire** : Tout entraînement, correction de code ou ajout d'artefact dans un sous-projet déclenche obligatoirement :
   - La validation de la suite de tests unitaires locale (`pytest`).
   - Le rafraîchissement des graphiques 300 DPI dans `images/`.
   - La synchronisation du pointeur de commit Git dans le hub parent `DataScience/`.
   - La mise à jour du tableau de bord et des conclusions dans ce `README.md`.
2. **Standard de publication complet** : Tout projet comporte un en-tête métrique, des diagrammes Mermaid sans balises HTML conflictuelles, des figures graphiques nettes et un notebook Jupyter autonome de reproduction.

---

## Clonage & Reproduction Intégrale

Pour cloner l'ensemble du hub et l'intégralité de ses 68 sous-modules en une seule commande :

```bash
git clone --recurse-submodules https://github.com/elm-as/DataScience.git
cd DataScience
```

Si le dépôt principal est déjà cloné localement :
```bash
git submodule update --init --recursive
```

---

## La Charte de Développement ElmasCore

Consultez **[`ELMAS.md`](./ELMAS.md)** pour le manifeste complet des règles de développement d'ElmasCore :
- Limite stricte de **350 lignes maximum par fichier** dans les modules applicatifs. Faites pas chier avec vos fichiers à +1000 lignes
- Fonctions pures, déterministes et sans effets de bord.
- Découpage par domaine métier et typage statique systématique.

---

## Auteur & Contact

| | |
|---|---|
| **Auteur** | Elmas Tresor Oulobo, ElmasCore Research & Engineering |
| **GitHub** | [@elm-as](https://github.com/elm-as) |
| **Dépôt parent (hub)** | [`elm-as/DataScience`](https://github.com/elm-as/DataScience) : point d'entrée unique qui référence les 68 systèmes sous forme de sous-modules Git |
| **Sous-dépôts** | `https://github.com/elm-as/<CODE>` (ex. [`elm-as/HPAVM`](https://github.com/elm-as/HPAVM), [`elm-as/RCPRB`](https://github.com/elm-as/RCPRB)) |

Questions, retours ou propositions de collaboration : ouvrez une *issue* sur le dépôt parent [`elm-as/DataScience`](https://github.com/elm-as/DataScience/issues) ou sur le sous-dépôt concerné.

---

<div align="center">
<sub>Hub souverain développé par <b>ElmasCore Research & Engineering</b> - "From Data to Systems"</sub><br/>
<sub>Auteur : <b>Elmas Tresor Oulobo</b> (<a href="https://github.com/elm-as">@elm-as</a>) &bull; Dépôt parent : <a href="https://github.com/elm-as/DataScience">elm-as/DataScience</a></sub>
</div>
