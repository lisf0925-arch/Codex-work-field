Article

# Isotope-dependent Tafel analysis probes proton transfer kinetics during electrocatalytic water splitting

Received: 4 April 2024

Accepted: 1 August 2025

Published online: 9 September 2025

Check for updates

Jinzhen Huang  1,2,3, Ran Wang  1 , Hongyuan Sheng  2,4 , Xiaorong Zhu5,6, R. Dominic Ross  2 , Daxing Hua7 , Lei Lin7 , Yafei Li  5 , Qinghua Zhang  8 , Lin Gu  8 , Xianjie Wang7 , Ping Xu  9 , Jun Lu  10, Sida Jiang11, Jiecai Han  1 , Bo Song  1,7,12 & Song Jin  2

Proton transfer plays an important role in both hydrogen and oxygen evolution reactions during electrocatalytic water splitting to produce green hydrogen. However, directly adapting the conventional proton/ deuterium kinetic isotope efect to study proton transfer in heterogeneous electrocatalytic processes is challenging. Here we propose using the shift in the Tafel slope between protic and deuteric electrolytes, or the Tafel slope isotope efect, as an efective probe of proton transfer characteristics. Comparison of the Tafel slope isotope efect for diverse hydrogen and oxygen evolution reaction electrocatalysts in diferent pH environments reveals that proton transfer is both pH and structure dependent. Using ruthenium oxide as an example, we show that local structure modifcation can change the rate-determining step from an electrochemical, concerted proton–electron transfer step to a chemical step and improve the oxygen evolution activity in acid. The isotope-dependent Tafel analysis will facilitate a better understanding of the proton transfer behaviours during electrocatalytic processes and provide guidance for designing efcient electrocatalysts.

Hydrogen is a promising energy vector for future sustainable energy systems1 . Efficient electrocatalytic water splitting is crucial for implementing a green hydrogen energy technology driven by renewable energy sources2 . Both the cathodic hydrogen evolution reaction (HER) and the anodic oxygen evolution reaction (OER) during electrocatalytic water splitting3– 5 are proton-coupled electron transfer processes6,7 , where proton transfer is involved in the formation of surface species, either via protonation and deprotonation or during water dissociation8,9 . Despite advances in direct observation of proton transfer processes in homogeneous solutions10, monitoring proton transfer during heterogeneous electrocatalytic processes is still challenging9 , due to the complexity of surface species11 and the interference from bulk water12. Isotope substitution from hydrogen (H) to deuterium (D)

could reveal new mechanistic insights at the molecular level13,14. In conventional chemical reactions, the H/D kinetic isotope effect (KIE) is defined as the ratio of reaction rates before and after H/D isotope substitution. This effect arises from differences in the zero-point energies (ZPE) of the reactants and transition states13.

However, it is difficult to directly adapt the conventional KIE to electrocatalytic studies. Because the electrocatalytic current density (J) is correlated with the reaction rate15,16, KIE is determined using the ratio of reaction current densities at the same driving force, that is, the same electrochemical overpotential (η) after iR correction. This procedure is complex and problematic due to (1) the difficulty in accurately determining the exact value of η, which is affected by thermodynamic differences arising from H/D isotope substitution15–17 (see Supplementary Note 1 for more mathematical details), and (2) the complicated correlation between the applied potential and reaction current5 . Therefore, comparing reaction rates at the exact same driving force to determine the KIE is difficult for electrocatalytic processes. The potential dependence of KIE observed experimentally15,16 and the interference from the equilibrium isotope effect17 make the results less comparable.

a  
<!-- image-->  
c

b  
d  
<!-- image-->

<!-- image-->

<!-- image-->  
Fig. 1 | Study of HER kinetics and TSs before and after H/D isotope substitution (TafIE). a, A schematic illustration showing the possible change of the reaction kinetics (and, thus, the TSs) due to the different activation barriers in H and D electrolytes $( \Delta G _ { \mathrm { H / D } } ^ { \ddagger } )$ during alkaline HER via the Volmer–Heyrovsky pathway or Volmer–Tafel pathway. b, iR-corrected HER polarization curves of polycrystalline Pt disk in alkaline H and D electrolytes, collected with three replicates. The potential is measured versus the SHE or SDE. c, Tafel plots derived from the HER polarization curves in b. d, TSs and transfer coefficients α plotted against log(J)

The Tafel slope (TS) is commonly used to describe the reaction kinetics of electrocatalytic processes and is experimentally determined by linear fitting of the Tafel plot over a wide range of the logarithm of current density [log( J)]. According to the simplified Butler–Volmer equation, TS is the first derivative of applied potential (E) against log( J):

$$
\mathsf { T S } = \frac { \mathsf { d } ( E ) } { \mathsf { d } [ \log ( J ) ] } = \frac { 2 . 3 0 3 R T } { \alpha F } ,\tag{1}
$$

where R is the ideal gas constant, F is the Faraday constant, T is the absolute temperature and α is the charge transfer coefficient18. The charge transfer coefficient (α) of a multistep process with a single rate-determining step (RDS) is influenced by the symmetry factor (β) that reflects the fraction of total energy input needed to surmount the barrier of an elementary charge transfer step19,20:

$$
\alpha = n _ { 1 } + n _ { 2 } \beta ,\tag{2}
$$

where $n _ { 1 }$ and $n _ { 2 }$ are the electron transfer numbers before and during the RDS, respectively21,22. For electrocatalytic HER and OER, the RDS is unlikely to be a pure electron transfer step5,23. If the RDS is a concerted proton–electron transfer (CPET) step, then $n _ { 2 } = 1$ (ref. 22), and the proton donor would affect both α and TS, because β shows strong dependence on the proton donor23. Otherwise, if the RDS is a chemical step that does not involve electron transfer, then $n _ { 2 } = 0$ (ref. 22), and the proton donor would not affect α or TS. The shift of TS is easy to observe after H/D substitution24–26. However, the utility and importance of the isotope-dependent Tafel analysis are underappreciated. As discussed earlier, conventional KIE15–17,25,26 can lead to erroneous conclusions without rigorous treatment to determine the overpotential. However, plotting TS against log(J) can avoid the interference from applied potential for electrocatalytic processes. Noting whether there is a TS shift in the HER or OER caused by H/D isotope substitution can reveal whether the RDS is a CPET step or a chemical step.

<!-- image-->  
derived from the HER polarization curves in b. The coloured error bands in c and d represent the s.d. from the average of three replicates (n = 3). Data are presented as mean values ± s.d. e, Comparisons of the TSs for HER on polycrystalline Pt disk before and after H/D isotope substitution in acidic, neutral and alkaline electrolytes at different current densities (see Supplementary Figs. 8–10 for details). The inset shows the data points in the acidic environments. The s.d. in e are obtained from the average of three replicates (n = 3). Data are presented as mean values ± s.d.

To distinguish from the conventional KIE, we refer to the TS shift caused by H/D isotope substitution as the TS isotope effect (TafIE). Here, we show that this simple yet previously unexplored TafIE can differentiate the nature of the RDS during electrocatalytic water splitting. We first use the simpler HER as the model reaction to confirm the existence of TafIE when the RDS is a CPET step. Applying the same analysis to diverse classes of OER catalysts reveals that the RDS can proceed either electrochemically or chemically, depending sensitively on the local structure of the electrocatalyst and the electrolyte pH. Furthermore, we show that modification of local structure in ruthenium-oxide-based electrocatalysts can change the RDS from an electrochemical CPET step with TafIE to a chemical step without TafIE and improve the electrocatalytic activity for acidic OER.

## Results and discussion TafIE in HER

HER is a 2e− /2H+ process with well-studied reaction pathways1 (Fig. 1a), making it an ideal platform for studying the H/D isotope effect on reaction kinetics. H/D isotope substitution can change the binding energies of HER intermediates and, according to the Brønsted–Evans–Polanyi relation27, modify the activation barriers $( \Delta G _ { \mathrm { H / D } } ^ { \ddagger } )$ for elementary steps such as water dissociation or protonation and deprotonation, consequently changing the reaction rate $( k _ { \mathrm { H / D } } )$ and, thus, the reaction kinetics and the TS. For example, the alkaline HER polarization curves of polycrystalline Pt disk show a delayed catalytic onset in deuteric (D) electrolyte compared with protic (H) electrolyte when measured against the standard hydrogen electrode (SHE) or standard deuterium electrode (SDE) reference scales (Fig. 1b). The TSs from linear fitting are different in these two electrolytes (Fig. 1c). Note that the purities of H and D electrolytes are crucial to rigorous analysis of TafIE, especially for HER on Pt (see Methods and Supplementary Note 2 for more details). To reveal the evolution of reaction kinetics with the current density, Fig. 1d displays the TS extracted according to equation (1) and the corresponding α as a function of log(J). At the same log(J), the TS in D electrolyte is larger than that in H electrolyte. We caution that convolution by non-kinetic effects could cause TSs to be dependent on the potential or current28,29. Therefore, the comparison is made at the same current density to guarantee similar surface species coverage and polarization state, and also at low current densities (J ≤ 10 mA cm−2) to reduce the non-kinetic effects of mass transport (that is, the change in diffusion coefficient after isotope substitution) and gas bubbles29.

a  
<!-- image-->

d  
<!-- image-->  
Fig. 2 | Study on the pH-dependent reaction barrier and isotope-dependent kinetics in OER. a, $\mathbf { \nabla } _ { \cdot } \log ( A _ { \mathsf { a p p } } )$ plotted agains $: E _ { \mathsf { a p p } }$ derived from the Arrhenius equation for RuO2 and IrO2. The data points are selected from Supplementary Fig. 20 at log(J) = 0 (that is, J = 1 mA cm−2) in acidic, neutral and alkaline electrolytes. The inset shows the pH dependence of $E _ { \mathsf { a p p } }$ for RuO2 and IrO2. The error bars are derived from the fitting. b, OER polarization curves of RuO2 recorded in acidic H and D electrolytes, collected from three different electrodes.

Similar TafIE analyses have also been performed on polycrystalline Pt disk in acidic and neutral electrolytes (Supplementary Figs. 8–10) and summarized in Fig. 1e, suggesting pH-dependent behaviours. The TafIE analysis results can be classified into two groups: (1) data points showing obvious TS shift (solid data points that do not fall on the diagonal line in Fig. 1e) that is, TafIE is observed and the RDS is an electrochemical CPET step; (2) data points showing no obvious TS shift (hollow data points that fall on the diagonal line in Fig. 1e), that is, no TafIE. The HER overpotential can be partitioned into a chemical overpotential, which is not influenced by the reaction environments, and a charge transfer overpotential; the latter component is minor in acidic media, where CPET is rapid, but it can dominate in alkaline media30. Therefore, the observation of TafIE is due to the kinetic effect of D- substitution on CPET steps. For acidic HER on polycrystalline Pt disk, the TS at log(J) = 0 barely changes after D substitution (\~30 mV dec−1; Fig. 1e, inset), suggesting a Volmer–Tafel reaction pathway with chemical Tafel step being rate limiting and therefore without TafIE. However, at higher current density, for example, log(J) = 1, the existence of TafIE can be due to the shift in the dominant reaction pathway or the influence from other non-kinetic factors. More importantly, the TS shift caused by D substitution is more persistent and pronounced in alkaline and neutral electrolytes (Fig. 1e, brown and blue data points, respectively), where water dissociation is needed during HER and CPET becomes sluggish and rate determining. The pH-dependent TafIE analyses of HER on polycrystalline Pt disk are consistent with the generally acknowledged HER mechanisms on Pt surfaces31. A series of control experiments confirm that the purity of the ${ \sf D } _ { 2 } { \sf O }$ reagent used in this work meets the criteria for reliable H/D KIE studies (see details in Supplementary Note 2). TafIE analyses were further performed on another five different HER catalysts (see Supplementary Note 3 and Supplementary Figs. 11–16 for more details), showing that TafIE is generally more pronounced in alkaline and neutral environments.

b  
<!-- image-->

c  
<!-- image-->  
c, TSs plotted against log(J) derived from the OER polarization curves in b, and the coloured bands represent the s.d. obtained from the average of three replicates (n = 3). Data are presented as mean values ± s.d. d, Comparison of the TSs for OER on RuO and IrO before and after H/D isotope substitution in acidic, neutral and alkaline electrolytes. The data points are selected from c and Supplementary Figs. 28–30 at log(J) = 0. The s.d. of the TSs are obtained from the average of three electrodes $\left( n = 3 \right)$ . Data are presented as mean values ± s.d.

## pH dependence of TafIE in OER

OER is a 4e− /4H+ process involving more complicated reaction intermediates and pathways than HER18, specifically regarding O–O bond formation5,32,33. The proton concentration affects both the kinetics and thermodynamics of OER. Taking RuO2 and IrO2 catalysts as examples, the apparent activation energy $( E _ { \mathrm { a p p } } ,$ related to the enthalpy of activation) and the logarithm of the apparent preexponential factor $( \log ( A _ { \mathrm { a p p } } )$ , related to the entropy of activation) of OER are derived from the Arrhenius equation34,35. These two terms are linearly correlated due to the compensation effect35 (Fig. 2a), also suggesting the reaction is controlled by kinetics in the low-OER-current region. In addition, both terms decrease with higher η (Supplementary Figs. 17–20), consistent with the theoretical results5 . The $E _ { \mathrm { a p p } }$ term decreases when protons become more concentrated (that is, at lower pH; Fig. 2a, inset). Proton concentration can also affect proton transfer at electrocatalyst surfaces. For example, when the pH value is far from the point of zero charge of pH \~4.8 in RuO2 (Supplementary Figs. 21 and 22), the surface is more polarized with a larger double-layer capacitance $( C _ { \mathrm { d l } } )$ in alkaline and acidic electrolytes (Supplementary Figs. 23–26). The surface of ${ \mathrm { R u O } } _ { 2 }$ is also more protonated in acidic and neutral electrolytes compared with alkaline electrolytes (Supplementary Fig. 27).

<!-- image-->  
Fig. 3 | Kinetics study and isotope-dependent Tafel analysis on many OER electrocatalysts in acidic electrolyte. a, Comparison of the TSs in acidic H and D electrolytes for 21 OER electrocatalysts. The inset shows an enlarged view of the lower TS range (<100 mV dec−1). The TS is selected at log(J) = 0 for all electrocatalysts, except for Co3O4 at log(J) = 0.5 (full details shown in Supplementary Figs. 28–30 and 34–41). The s.d. of the TSs are obtained from

We further study the H/D isotope effects and their pH dependence during OER (Fig. 2b,c and Supplementary Figs. 28–30). There is no TafIE observed for IrO and RuO catalysts in alkaline electrolytes (Fig. 2d, triangular data points). By contrast, TafIE is observed for IrO2 and RuO2 catalysts in neutral and acidic electrolytes (Fig. 2d, diamond and circular data points, respectively), suggesting that proton transfer on electrocatalyst surfaces via deprotonation or nucleophilic water attack is involved in the CPET RDS. In addition, TafIE is also observed for some common metal (Ni, Co and Fe) hydroxide OER catalysts (Supplementary Figs. 31–33), suggesting that deprotonation is involved in the CPET RDS for these catalysts. Note that TafIE analysis of OER in Fig. 2 is also performed in the low-current-density region to focus on kinetics change and exclude the influences from thermodynamics (that is, equilibrium isotope effect)15,17, potential-dependent mechanism change24,36, mass transfer and gas bubbles37 in the high-current region.

## TafIE reveals electrochemical and chemical RDS during acidic OER

Shedding light on the role of proton transfer is crucial for acidic OER catalysts that need substantial improvements in both intrinsic activity and stability, as well as reduced cost, to meet the demands of practical electrolysers38–41. Therefore, we investigate the impact of H/D isotope substitution and performed isotope-dependent Tafel analysis on 21 different OER electrocatalysts in acidic electrolyte (Fig. 3a; detailed in Supplementary Figs. 28–30 and 34–41).

This master plot of many OER catalysts (Fig. 3a) reveals that there is a differentiation between the OER electrocatalysts without TafIE (Fig. 3a, hollow data points on the diagonal line) and with TafIE (Fig. 3a, solid data points off the diagonal line). This classification is unaffected regardless of whether the RDS is the deprotonation step or the first or second nucleophilic water attack across different electrocatalysts during acidic OER. For the conventional adsorbate evolution mechanism42 on a coordination unsaturated site (CUS) with oxygen intermediates adsorbed $( ^ { * } 0 _ { \mathrm { c u s } } \mathsf { H } , { ^ { * } } 0 _ { \mathrm { c u s } }$ and $^ * 0 _ { \mathrm { c u s } } 0$ group), proton transfer is coupled with electron transfer during each electrochemical step (that is, CPET step) in the acidic OER cycles (Fig. 3b); therefore, H/D isotope substitution should result in the observation of TafIE. When the RDS is a chemical step that does not involve electron transfer (Fig. 3c,d), proton and electron transfer are decoupled, and protons adsorb onto the bridging oxygen $( 0 _ { \mathrm { { b } } } )$ during water dissociation43–45: from equation (2), $n _ { 2 } = 0$ for a chemical RDS; thus, $\mathbf { \nabla } \cdot \beta$ (which is correlated with proton donor properties) would not affect both α and TS, and there would be no TafIE after H/D isotope substitution (more details in Supplementary Note 4). Despite the varied OER performance displayed by these electrocatalysts of diverse compositions and structures (detailed in Supplementary Fig. 42), the electrochemical or chemical nature of RDS can be readily differentiated by this TafIE analysis (Fig. 3a). This approach helps determine the reaction pathway and elucidate the reaction mechanisms at the molecular level.

<!-- image-->  
the average of three electrodes or replicates (n = 3). Data are presented as mean values ± s.d. b–d, Schematic illustrations of OER pathways in acidic environment with electrochemical CPET steps as RDS with TafIE (b) or chemical steps as RDS without TafIE (c and d representing two types of chemical steps, see details in Supplementary Note 4).

## Structure dependence of TafIE

We compare the noble metal oxide (RuO2 and IrO2) electrocatalysts with similar active sites but different structural features as representative case studies to reveal the structure dependence of TafIE. Unmodified ${ \mathrm { R u O } } _ { 2 }$ with a well-defined crystalline rutile structure (Fig. 4a) shows TafIE in acidic electrolyte (Fig. 2c), indicating an electrochemical CPET RDS with proton transfer involved. However, when the structure of ${ \mathrm { R u O } } _ { 2 }$ is modified with more defects and local lattice distortion (Fig. 4b) (denoted as m-RuO2), TafIE is absent for acidic OER, suggesting a change in the dominant reaction mechanism. Similarly, the RuO2 sample prepared under a lower temperature $( 3 0 0 ^ { \circ } \mathbf { C } )$ with lower crystallinity and more defects (Supplementary Fig. 43) also shows no TafIE (Supplementary Fig. 34e,f), further suggesting the important role of defects and structural disorder in modifying proton transfer characteristics during acidic OER. By comparison, doping \~5 at.% Co into RuO (denoted as Co–RuO ) maintains the existence of TafIE (Supplementary Fig. 34a,b), even though Co has been theoretically proposed to introduce proton acceptor sites and change proton transfer properties44. The impact of local conductivity can also be excluded, as there is still TafIE after depositing Au onto ${ \mathrm { R u O } } _ { 2 }$ to improve local electron transfer (Supplementary Fig. 34c,d). Notably, among various ruthenium-based oxides, m-RuO2 and RuO2 prepared at 300 °C that show no TafIE (that is, with a chemical RDS) exhibit better catalytic performances for acidic OER (Fig. 4c). The absence of TafIE reveals the decoupling of proton and electron transfer in OER, therefore breaking the linear scaling relation limitations and lowering $\eta \operatorname { f o r } { \mathrm { O E R } ^ { 4 4 , 4 6 } }$ . Moreover, $\scriptstyle m \cdot { \mathsf { R u O } } _ { 2 }$ also shows better OER stability in acid with a slower decay in η and suppressed dissolution of Ru under constant current operation (Supplementary Fig. 44). It has a higher stability number (S-number)47, thus mitigating the activity–stability trade-off. We also observed similar changes in TafIE and the acidic OER mechanism for structurally modified m-Ir ${ \bf \ddot { O } } _ { 2 }$ compared with unmodified IrO2 (Supplementary Figs. 28 and 35).

a  
<!-- image-->

c  
<!-- image-->

b  
<!-- image-->

d  
<!-- image-->

e  
<!-- image-->

<!-- image-->  
Fig. 4 | Correlations between local structure, TafIE and OER catalytic activity of ruthenium oxides. a,b, STEM images of crystalline $\mathrm { R u O } _ { 2 } ( \mathbf { a } ) \mathbf { a n d } m { \cdot } \mathrm { R u O } _ { 2 }$ (b). The defects in m- ${ \bf \cdot R u O } _ { 2 }$ are highlighted by the red circles. c, Comparison of the overpotential (η) needed to achieve a geometric current density of 1 mA cm−2 among various ruthenium oxide-based electrocatalysts. The s.d. of the overpotentials are obtained from the average of three electrodes (n = 3). Data are presented as mean values ± s.d. d, Improvement of η (denoted as ∆η) at 1 mA $\mathbf { c m } ^ { - 2 } \mathbf { f o r O E R o n } m \mathbf { \cdot R u O } _ { 2 }$ relative to RuO2 in different pH environments. e,f, XAS characterization of Ru K edge (e) and the corresponding k3 -weighted  
i

The changes in local bonding structure of these catalysts were further confirmed by X-ray absorption spectroscopy (XAS) characterization. $m { \cdot } \mathrm { R u O } _ { 2 }$ exhibits a slightly lower Ru oxidation state (Fig. 4e), and shorter Ru–O bond lengths (Fig. 4f) compared with RuO2, consistent with the X-ray total scattering results (Supplementary Fig. 45). The changes in local bonding structure also modify the surface properties (Supplementary Figs. 46 and 47), leading to a shift in the point of zero charge (Supplementary Fig. 22) and a larger $C _ { \mathrm { d l } }$ for m-RuO2 (Supplementary Fig. 23). Theoretical calculations show that m-RuO with more defects and shorter Ru–O bonds (Supplementary Fig. 48) exhibits more favourable adsorption energetics of oxygenate intermediates for

g  
h  
<!-- image-->

<!-- image-->

<!-- image-->  
Fourier transform (FT) of extended X-ray absorption fine structure (EXAFS) spectra of m-RuO2 and RuO2 (f). g, In situ Raman spectra of RuO2 in acidic H electrolyte at different potentials. h, The $E _ { \mathrm { g } }$ peak positions are plotted as a function of potentials in acidic H and D electrolytes for both m-RuO and ${ \mathrm { R u O } } _ { 2 } .$ . The error bars are obtained from the fitting. Additional Raman spectra and analysis are shown in Supplementary Figs. 51 and 52. i, In situ FT-IR spectra show the evolution of oxide and superoxide species at 1.0–1.8 V versus RHE/RDE (without iR correction) on ${ \mathrm { R u O } } _ { 2 }$ (top) and m-RuO2 (bottom) in acidic H electrolyte (left) or D electrolyte (right). Full FT-IR spectra are shown in Supplementary Fig. 53.

OER (Supplementary Fig. 49): the formation of O–O bond with a lower energy barrier reduces the catalytic η of the electrocatalyst, consistent with the literature43. Given the absence of TafIE, we propose that acidic OER on m- ${ \bf R u O } _ { 2 }$ mainly follows an Eley–Rideal-type mechanism22, with a chemical RDS (chemical step II in Fig. 3d) where proton is adsorbed onto ${ } ^ { * } \mathbf { O } _ { \mathrm { t } }$ during the second ${ \sf H } _ { 2 } { \sf O }$ dissociation and the formation of $^ { * } \mathrm { O } _ { \mathrm { c u s } } \mathrm { - } \mathrm { O }$ group. By contrast, because TafIE is present for crystalline RuO , acidic OER proceeds via an electrochemical CPET RDS where the direct release of proton into the electrolyte is coupled with one electron transfer (Fig. 3b).

## Evolution of surface-adsorbed species

The pH-universal OER performance improvement of m-RuO2 (Fig. 4d) should result from both the surface state (that is, coverage of active sites) and kinetic activation barrier (that is, $E _ { \mathrm { a p p } } )$ (Supplementary Fig. 20). Charge accumulation behaviours (Supplementary Figs. 24–26) and surface protonation state analysis (Supplementary Fig. 27) show that the electrocatalyst–electrolyte interface is both pH and structure dependent. The modification of local bonding environments reduces the catalytic η more substantially in acidic electrolyte than in neutral and alkaline electrolytes (Fig. 4d). More importantly, the nature of RDS for acidic OER on crystalline ${ \mathrm { R u O } } _ { 2 }$ (electrochemical CPET) and m-RuO2 (chemical) is different.

Furthermore, in situ Raman spectroscopy (Fig. 4g,h and Supplementary Figs. 50–52) reveals that RuO2 is stable with no notable bulk structure change in both acidic H and D electrolytes, but surface rearrangement, as indicated by a peak shift, occurs as soon as contact with the electrolyte. A blue shift in Raman peaks is seen in m-RuO2 (Fig. 4h), consistent with the shorter Ru–O bonds revealed by XAS results (Fig. 4f). At low applied potential (<1.6 V versus reversible hydrogen electrode, RHE), less local strain is generated on the surface of both electrocatalysts in D electrolyte than in H electrolyte. In situ Fourier transform infrared (FT-IR) spectroscopy (Fig. 4i and Supplementary Figs. 53 and 54) further reveals that H/D isotope substitution affects the adsorbed species at the electrocatalyst–electrolyte interface: the O–D vibration peak is red-shifted compared with the O–H peak. During the OER process, three peaks emerging in the range of 1,000–1,250 cm−1 can be attributed to the oxide and superoxide species48–50 generated at the catalyst surface. It is suggested that the \*OH species on the surface of RuO2 are deprotonated to form \*O species at \~1.3 V versus RHE8 , and a redox pair is also observed in the cyclic voltammetries (Supplementary Fig. 55). The peak around $\mathbf { \tilde { \Sigma } ^ { 1 , 1 2 0 c m ^ { - 1 } } }$ appearing at low potential could be attributed to the $^ * \mathrm { O } _ { \mathrm { c u s } }$ groups, and its peak intensity gradually decreases when the potential increases beyond 1.4 V versus RHE/ reversible deuterium electrode (RDE), accompanied with two other emerging peaks attributed to the ${ } ^ { * } 0 _ { \mathrm { c u s } } 0 / { } ^ { * } 0 _ { \mathrm { c u s } } 0 \mathrm { r }$ H groups50,51. In H electrolyte, the peak intensity of the $^ { * } \mathbf { O _ { \mathrm { c u s } } O H }$ group (at \~1,050 cm−1) is higher than that of \*O (at \~1,120 cm−1) when the potential is above \~1.5 V versus RHE for both RuO2 and m-RuO2. However, in D electrolyte, the peak intensity of the $^ { * } \mathrm { O } _ { \mathrm { c u s } }$ group in RuO2 is still much higher than that of the $^ { * } \mathbf { O } _ { \mathrm { c u s } } \mathbf { O H }$ group (Supplementary Fig. 54), indicating that the transition from \*O to \*OOH is affected by D substitution, yet the \*OOH group is dominant in m- ${ \mathrm { R u O } } _ { 2 }$ even in D electrolyte. As the TS is sensitive to the potential dependence of \*O coverage52, TafIE is observed in RuO2 but not in m-RuO2. These results reveal that the evolution of surface-adsorbed species after H/D isotope substitution is structure dependent, and that changes in surface species—and consequently the reaction mechanism— can be readily revealed through isotope-dependent Tafel analysis.

## Conclusion and outlook

Uncovering the kinetics of proton transfer is key to understanding the reaction mechanisms for HER and OER. The isotope-dependent Tafel analysis introduced herein can help to reveal proton transfer characteristics at the molecular level and enable general classification of reaction pathways for diverse catalysts and pH conditions. The TafIE analyses presented in this study are performed on powder or polycrystalline catalysts with various crystallographic facets, making it challenging to directly correlate the presence or absence of TafIE with the exact active site structures8 , which can be better elucidated in future studies using single-crystal electrodes14,53. Newer generations of density functional theory (DFT) calculations correlating both the overpotential and the reaction kinetics with the intermediate adsorption thermodynamics54 can shed light into the origin of the experimental TafIE analysis results. Furthermore, depending on the electrocatalytic reactions and catalyst materials, the purities of the deuterium-substituted reagents used for electrolytes should also be carefully examined for rigorous TafIE analysis.

The absence of TafIE that accompanies the improved acidic OER activity on m-RuO2 reveals the simplicity and utility of assigning mechanistic reasoning for improving catalytic activity. This case study correlating the proton transfer characteristics with the catalyst structure modifications highlights the importance of such mechanistic understanding to designing efficient electrocatalysts at the atomic scale. The isotope-dependent Tafel analysis and the findings presented here elucidate the impact of pH and catalyst structure on proton transfer behaviours at the electrocatalyst–electrolyte interface during water splitting and other heterogeneous electrocatalytic processes. This deepens the understanding of electrocatalytic mechanisms and can guide the improved design of new catalysts.

## Online content

Any methods, additional references, Nature Portfolio reporting summaries, source data, extended data, supplementary information, acknowledgements, peer review information; details of author contributions and competing interests; and statements of data and code availability are available at https://doi.org/10.1038/s41557-025-01934-5.

## References

1. Seh, Z. W. et al. Combining theory and experiment in electrocatalysis: insights into materials design. Science 355, eaad4998 (2017).

2. Kibsgaard, J. & Chorkendorf, I. Considerations for the scaling-up of water splitting catalysts. Nat. Energy 4, 430–433 (2019).

3. Subbaraman, R. et al. Enhancing hydrogen evolution activity in water splitting by tailoring Li+ –Ni(OH)2–Pt interfaces. Science 334, 1256–1260 (2011).

4. Oener, S. Z., Foster, M. J. & Boettcher, S. W. Accelerating water dissociation in bipolar membranes and for electrocatalysis. Science 369, 1099–1103 (2020).

5. Nong, H. N. et al. Key role of chemistry versus bias in electrocatalytic oxygen evolution. Nature 587, 408–413 (2020).

6. Kessinger, M. et al. Reorganization energies for interfacial proton-coupled electron transfer to a water oxidation catalyst. J. Am. Chem. Soc. 144, 20514–20524 (2022).

7. Surendranath, Y., Kanan, M. W. & Nocera, D. G. Mechanistic studies of the oxygen evolution reaction by a cobalt–phosphate catalyst at neutral pH. J. Am. Chem. Soc. 132, 16501–16509 (2010).

8. Rao, R. R. et al. Operando identification of site-dependent water oxidation activity on ruthenium dioxide single-crystal surfaces. Nat. Catal. 3, 516–525 (2020).

9. Wang, Y.-H. et al. In situ Raman spectroscopy reveals the structure and dissociation of interfacial water. Nature 600, 81–85 (2021).

10. Lin, M. F. et al. Imaging the short-lived hydroxyl–hydronium pair in ionized liquid water. Science 374, 92–95 (2021).

11. Sivanantham, A., Ganesan, P., Vinu, A. & Shanmugam, S. Surface activation and reconstruction of non-oxide-based catalysts through in situ electrochemical tuning for oxygen evolution reactions in alkaline media. ACS Catal. 10, 463–493 (2020).

12. Velasco-Velez, J.-J. et al. The structure of interfacial water on gold electrodes studied by X-ray absorption spectroscopy. Science 346, 831–834 (2014).

13. Lin, Y. et al. Quantitative isotope measurements in heterogeneous photocatalysis and electrocatalysis. Energy Environ. Sci. 13, 2602–2617 (2020).

14. Yang, Y. et al. Inverse kinetic isotope efects in the oxygen reduction reaction at platinum single crystals. Nat. Chem. 15, 271–277 (2023).

15. Bai, L., Hsu, C.-S., Alexander, D. T. L., Chen, H. M. & Hu, X. Double-atom catalysts as a molecular platform for heterogeneous oxygen evolution electrocatalysis. Nat. Energy 6, 1054–1066 (2021).

16. Li, W. et al. A bio-inspired coordination polymer as outstanding water oxidation catalyst via second coordination sphere engineering. Nat. Commun. 10, 5074 (2019).

17. Pasquini, C. et al. H/D isotope efects reveal factors controlling catalytic activity in Co-based oxides for water oxidation. J. Am. Chem. Soc. 141, 2938–2948 (2019).

18. Suen, N.-T. et al. Electrocatalysis for the oxygen evolution reaction: recent development and future perspectives. Chem. Soc. Rev. 46, 337–365 (2017).

19. Björketun, M. E., Tripkovic, V., Skúlason, E. & Rossmeisl, J. Modeling of the symmetry factor of electrochemical proton discharge via the Volmer reaction. Catal. Today 202, 168–174 (2013).

20. Bockris, J. O. M. & Nagy, Z. Symmetry factor and transfer coeficient. A source of confusion in electrode kinetics. J. Chem. Educ. 50, 839 (1973).

21. Fletcher, S. Tafel slopes from first principles. J. Solid State Electrochem. 13, 537–549 (2009).

22. Over, H. Fundamental studies of planar single-crystalline oxide model electrodes $( \mathsf { R u O } _ { 2 } , \mathsf { I r O } _ { 2 } )$ for acidic water splitting. ACS Catal. 11, 8848–8871 (2021).

23. Jackson, M. N. & Surendranath, Y. Donor-dependent kinetics of interfacial proton-coupled electron transfer. J. Am. Chem. Soc. 138, 3228–3234 (2016).

24. Goldsmith, Z. K., Lam, Y. C., Soudackov, A. V. & Hammes-Schifer, S. Proton discharge on a gold electrode from triethylammonium in acetonitrile: theoretical modeling of potential-dependent kinetic isotope efects. J. Am. Chem. Soc. 141, 1084–1090 (2019).

25. Nishimoto, T., Shinagawa, T., Naito, T. & Takanabe, K. Microkinetic assessment of electrocatalytic oxygen evolution reaction over iridium oxide in unbufered conditions. J. Catal. 391, 435–445 (2020).

26. Hao, Y. et al. Recognition of surface oxygen intermediates on NiFe oxyhydroxide oxygen-evolving catalysts by homogeneous oxidation reactivity. J. Am. Chem. Soc. 143, 1493–1502 (2021).

27. van Santen, R. A., Neurock, M. & Shetty, S. G. Reactivity theory of transition-metal surfaces: a Brønsted–Evans–Polanyi linear activation energy–free-energy analysis. Chem. Rev. 110, 2005–2048 (2010).

28. van der Heijden, O., Park, S., Vos, R. E., Eggebeen, J. J. J. & Koper, M. T. M. Tafel slope plot as a tool to analyze electrocatalytic reactions. ACS Energy Lett. 9, 1871–1879 (2024).

29. van der Heijden, O., Park, S., Eggebeen, J. J. J. & Koper, M. T. M. Non-kinetic efects convolute activity and Tafel analysis for the alkaline oxygen evolution reaction on NiFeOOH electrocatalysts. Angew. Chem. Int. Ed. 62, e202216477 (2023).

30. Tang, B. Y., Bisbey, R. P., Lodaya, K. M., Toh, W. L. & Surendranath, Y. Reaction environment impacts charge transfer but not chemical reaction steps in hydrogen evolution catalysis. Nat. Catal. 6, 339–350 (2023).

31. Shah, A. H., Wan, C., Huang, Y. & Duan, X. Toward molecular level understandings of hydrogen evolution reaction on platinum surface. J. Phys. Chem. C 127, 12841–12848 (2023).

32. Wang, X. et al. Pivotal role of reversible NiO6 geometric conversion in oxygen evolution. Nature 611, 702–708 (2022).

33. Bergmann, A. et al. Unified structural motifs of the catalytically active state of Co(oxyhydr)oxides during the electrochemical oxygen evolution reaction. Nat. Catal. 1, 711–719 (2018).

34. Anderson, A. B. et al. Activation energies for oxygen reduction on platinum alloys: theory and experiment. J. Phys. Chem. B 109, 1198–1203 (2005).

35. Duan, Y. et al. Revealing the impact of electrolyte composition for Co-based water oxidation catalysts by the study of reaction kinetics parameters. ACS Catal. 10, 4160–4170 (2020).

36. Lang, C. et al. Observation of a potential-dependent switch of water-oxidation mechanism on Co-oxide-based catalysts. Chem 7, 2101–2117 (2021).

37. Park, S. et al. Solutal Marangoni efect determines bubble dynamics during electrocatalytic hydrogen evolution. Nat. Chem. 15, 1532–1540 (2023).

38. Hao, S. et al. Torsion strained iridium oxide for eficient acidic water oxidation in proton exchange membrane electrolyzers. Nat. Nanotechnol. 16, 1371–1377 (2021).

39. Reier, T., Nong, H. N., Teschner, D., Schlögl, R. & Strasser, P. Electrocatalytic oxygen evolution reaction in acidic environments—reaction mechanisms and catalysts. Adv. Energy Mater. 7, 1601275 (2017).

40. Chong, L. et al. La- and Mn-doped cobalt spinel oxygen evolution catalyst for proton exchange membrane electrolysis. Science 380, 609–616 (2023).

41. Seitz, L. C. et al. A highly active and stable IrOx/SrIrO3 catalyst for the oxygen evolution reaction. Science 353, 1011–1014 (2016).

42. Rossmeisl, J., Qu, Z. W., Zhu, H., Kroes, G. J. & Nørskov, J. K. Electrolysis of water on oxide surfaces. J. Electroanal. Chem. 607, 83–89 (2007).

43. Fang, Y. H. & Liu, Z. P. Mechanism and Tafel lines of electro-oxidation of water to oxygen on RuO2(110). J. Am. Chem. Soc. 132, 18214–18222 (2010).

44. Halck, N. B., Petrykin, V., Krtil, P. & Rossmeisl, J. Beyond the volcano limitations in electrocatalysis—oxygen evolution reaction. Phys. Chem. Chem. Phys. 16, 13682–13688 (2014).

45. Boettcher, S. W. & Surendranath, Y. Heterogeneous electrocatalysis goes chemical. Nat. Catal. 4, 4–5 (2021).

46. Huang, Z.-F. et al. Strategies to break the scaling relation toward enhanced oxygen electrocatalysis. Matter 1, 1494–1518 (2019).

47. Geiger, S. et al. The stability number as a metric for electrocatalyst stability benchmarking. Nat. Catal. 1, 508–515 (2018).

48. Vivek, J. P., Berry, N. G., Zou, J., Nichols, R. J. & Hardwick, L. J. In situ surface-enhanced infrared spectroscopy to identify oxygen reduction products in nonaqueous metal–oxygen batteries. J. Phys. Chem. C 121, 19657–19667 (2017).

49. Xue, Y. et al. Sulfate-functionalized RuFeOx as highly eficient oxygen evolution reaction electrocatalyst in acid. Adv. Funct. Mater. 31, 2101405 (2021).

50. Wang, B. et al. In situ structural evolution of the multi-site alloy electrocatalyst to manipulate the intermediate for enhanced water oxidation reaction. Energy Environ. Sci. 13, 2200–2208 (2020).

51. Cheng, W. et al. Lattice-strained metal–organic-framework arrays for bifunctional oxygen electrocatalysis. Nat. Energy 4, 115–122 (2019).

52. Liang, C. et al. Role of electrolyte pH on water oxidation for iridium oxides. J. Am. Chem. Soc. 146, 8928–8938 (2024).

53. Rebollar, L., Intikhab, S., Snyder, J. D. & Tang, M. H. Kinetic isotope efects quantify pH-sensitive water dynamics at the Pt electrode interface. J. Phys. Chem. Lett. 11, 2308–2313 (2020).

54. Exner, K. S. Four generations of volcano plots for the oxygen evolution reaction: beyond proton-coupled electron transfer steps? Acc. Chem. Res. 57, 1336–1345 (2024).

Publisher’s note Springer Nature remains neutral with regard to jurisdictional claims in published maps and institutional afiliations.

Open Access This article is licensed under a Creative Commons Attribution-NonCommercial-NoDerivatives 4.0 International License, which permits any non-commercial use, sharing, distribution and reproduction in any medium or format, as long as you give appropriate credit to the original author(s) and the source, provide a link to the Creative Commons licence, and indicate if you modified the licensed material. You do not have permission under this licence to share adapted material derived from this article or parts of it. The images or other third party material in this article are included in the article’s Creative Commons licence, unless indicated otherwise in a credit line to the material. If material is not included in the article’s Creative Commons licence and your intended use is not permitted by statutory regulation or exceeds the permitted use, you will need to obtain permission directly from the copyright holder. To view a copy of this licence, visit http://creativecommons.org/licenses/by-nc-nd/4.0/.

© The Author(s) 2025, corrected publication 2025

1 Center for Composite Materials and Structures, Harbin Institute of Technology, Harbin, China. 2 Department of Chemistry, University of Wisconsin-Madison, Madison, WI, USA. 3 PSI Center for Energy and Environmental Sciences, Villigen, Switzerland. 4 Department of Chemistry, State Key Laboratory of Porous Materials for Separation and Conversion, Fudan University, Shanghai, China. 5 Jiangsu Collaborative Innovation Centre of Biomedical Functional Materials, School of Chemistry and Materials Science, Nanjing Normal University, Nanjing, China. 6 School of Chemistry and Chemical Engineering, Nantong University, Nantong, China. 7 School of Physics, Harbin Institute of Technology, Harbin, China. 8 Institute of Physics, Chinese Academy of Science, Beijing, China. 9 School of Chemistry and Chemical Engineering, Harbin Institute of Technology, Harbin, China. 10College of Chemical and Biological Engineering, Zhejiang University, Hangzhou, China. 11School of Materials Science and Engineering, Harbin Institute of Technology, Harbin, China. 12Zhengzhou Research Institute, Harbin Institute of Technology, Zhengzhou, China.  e-mail: hysheng@fudan.edu.cn; hanjc@hit.edu.cn; songbo@hit.edu.cn; jin@chem.wisc.edu

## Methods

## Materials

${ \bf D } _ { 2 } { \bf O }$ (for NMR, 99.9 at.% D), ${ \sf D } _ { 2 } { \sf S } { \sf O } _ { 4 }$ (99.5 at.% D, 98 wt.% in ${ \bf D } _ { 2 } { \bf O } )$ , KOD (98 at.% D, 40 wt.% in D O), KOH (99.99% metals basis), RuCl (37– 40 wt.% Ru), IrCl3 (50–56 wt.% Ir) and Pt/C (20 wt.% Pt) were purchased from Inno-chem.com.cn. H2SO4 (95–98 wt.%) was purchased from Hushi, Shanghai. NaCl (99.99% metals basis) was purchased from Alfa Aesar. The ultrapure deionized water (18.25 MΩ cm) used for experiments was obtained from a purification system (WP-UP-YJ-40) manufactured by Water Purifier (https://sc-woter.com/).

## Synthesis of Ru-based and Ir-based oxides on FTO substrate

Typically, RuO2 was synthesized by drop-casting 35 μl of aqueous RuCl3 solution (20 mmo $\mathsf { I } ^ { - 1 } )$ onto fluorine-doped tin oxide (FTO) substrate with an area of 1 × 1 cm2 heated at $7 0 ^ { \circ } \mathrm { C }$ on a hot plate. After the solution was dried, the FTO substrate coated with $\mathsf { R u C l } _ { 3 }$ was moved into a muffle furnace and annealed at $5 0 0 ^ { \circ } \mathrm { C }$ for 2 h. For the modified RuO with ${ { \bf \Lambda } { \bf \Lambda } \bf N } { \bf a } ^ { + }$ (denoted as $\scriptstyle m \cdot { \mathsf { R u O } } _ { 2 } )$ , the same concentration of $\mathtt { R u C l } _ { 3 }$ was used, but a certain amount of NaCl was added. After optimization, the sample synthesized with a molar ratio of Ru:Na = 1:3 displayed the best electrocatalytic performance. Thus, all the m-RuO2 catalysts studied in this work were prepared under the optimized condition. The Co-doped ${ \mathrm { R u O } } _ { 2 }$ (denoted as ${ \mathsf { C o } } { \mathsf { - R u O } } _ { 2 } )$ was also synthesized using the same concentration of RuCl and a molar ratio of $\mathrm { \sf R u } \mathrm { \cdot } \mathrm { C o } = 2 0 \mathrm { : 1 }$ . For a better comparison, ${ \mathrm { R u O } } _ { 2 }$ sample with lower crystallinity and more defects was also synthesized at $3 0 0 ^ { \circ } \mathrm { C }$ , denoted as ${ \mathsf { R u O } } _ { 2 } ( 3 0 0 ^ { \circ } { \mathsf { C } } )$ . Au was deposited onto $\mathtt { R u O } _ { 2 }$ 2 to yield ${ \sf A u / R u O } _ { \mathrm { \Omega } } ;$ 2 using magnetic sputtering (temperature was set at $1 0 0 ^ { \circ } \mathrm { C }$ for 1 min). Note that the amount of Ru for all the Ru-based oxides was the same because the same volume and concentration of RuCl3 precursor solution were used, which is equivalent to $_ { 0 . 7 0 }$ μmol or 71 $\mu \mathrm { g } _ { \mathrm { R u } } .$ For the Ir oxide-based catalysts $( \mathrm { I r } 0 _ { 2 } , m { \cdot } \mathrm { I r } 0 _ { 2 }$ and Co-IrO ), the synthesis conditions were similar, but $\mathtt { R u C l } _ { 3 }$ was replaced by $\mathrm { I r C l } _ { 3 } ( 2 0$ mmol l−1 aqueous $\mathrm { I r C l } _ { 3 }$ solution, 35 μl).

## Synthesis of $\mathbf { \hat { T i O } } _ { 2 } , \mathbf { F e } _ { 3 } \mathbf { O } _ { 4 } , \mathbf { W O } _ { 3 }$ and $\mathbf { S r l r } \mathbf { O } _ { 3 }$ on FTO

These oxides were synthesized on FTO using pulsed laser deposition (PLD). Detailed parameter settings for PLD are summarized in Supplementary Table 1.

## Synthesis of metal hydroxide catalysts on carbon paper for alkaline OER

The metal hydroxides used to study the OER reaction kinetics in alkaline medium were synthesized by electrochemical deposition. Co, CoFe and CoNi hydroxides were synthesized by following the procedure described in our recent work55, except that the solutions for CoFe and CoNi were changed to those with 10 at.% of Fe and 25 at.% of Ni, respectively. Ni and NiFe hydroxides were synthesized by anodic electrochemical deposition according to the paper by Trotochaud et al $\cdot ^ { 5 6 }$ The NiFe hydroxide was synthesized in the solution with 10 at.% of Fe.

## Electrochemical measurements

The electrochemical measurements were conducted in an undivided three-electrode set-up. A graphitic rod was used as the counter electrode for OER measurements, whereas Pt foil was used for HER measurements. Ag/AgCl (saturated KCl in ${ \sf H } _ { 2 } ( 0 )$ was used as the reference electrode for the acidic and neutral electrolytes, whereas Hg/HgO (1 M KOH in ${ \sf H } _ { 2 } ( 0 )$ was used for the alkaline electrolytes. For OER measurements, 0.5 M $\mathsf { H } _ { 2 } \mathsf { S } \mathsf { O } _ { 4 } \mathsf { i n } \mathsf { H } _ { 2 } \mathsf { O }$ (or $0 . 5 \mathsf { M D } _ { 2 } \mathsf { S O } _ { 4 }$ in D2O), 1 M ${ \tt N a } _ { 2 } S { \tt O } _ { 4 }$ (≥99% purity) $\mathrm { i n H } _ { 2 } 0$ (or i $\mathsf { n D } _ { 2 } \mathsf { O } )$ and 1 M KOH in ${ \sf H } _ { 2 } { \sf O }$ (or 1 M KOD in $\mathsf { D } _ { 2 } \boldsymbol { 0 } )$ were used as the acidic, neutral and alkaline electrolytes, respectively, unless otherwise noted. In addition, the D-substituted electrolyte is kept in the clean centrifuge tubes sealed with Parafilm. For HER measurements, Pt is very sensitive to the impurities in the electrolytes. Therefore, the alkaline and neutral electrolytes for HER measurements shown in Fig. 1 are prepared by adding 1 M KOH (99.99% metals basis) or 0.1 M ${ \sf K } _ { 2 } { \sf S } { \sf O } _ { 4 }$ (99.99% metals basis)

in ${ \sf H } _ { 2 } { \sf O }$ or ${ \sf D } _ { 2 } { \sf O } ,$ , respectively. During electrochemical measurements, the set-up was also sealed with Parafilm to prevent the evaporation of the electrolyte and the absorption of ambient ${ \sf H } _ { 2 } { \sf O }$ into D electrolyte. The working electrodes for OER were catalysts directly synthesized on the FTO/carbon paper. All catalysts were first activated by running cyclic voltammetry for at least ten cycles to reach a quasi-steady state before running linear sweep voltammetry. The linear sweep voltammetry curves were collected at a scan rate of $5 \mathsf { m } \mathsf { V } \mathsf { s } ^ { - 1 }$ with iR correction.

## Structural characterizations

Scanning transmission electron microscopy (STEM) images were collected using an ARM-200F electron microscope ( JEOL) operated at 200 kV. Transmission electron spectroscopy images were collected using a JEM-2100F microscope with an accelerating voltage of 200 kV. X-ray photoelectron spectroscopy (XPS) was performed on a Thermo Scientific K-Alpha XPS system with an Al Kα X-ray source. The ex situ Raman spectra were collected using a Thermo Fisher Scientific DXRxi Raman imaging microscope with a 532-nm laser. The FT-IR spectra were collected using a Nicolet 6700 FT-IR spectrometer. The zeta potential was measured using a Zetasizer Nano ZS90 analyser. Inductively coupled plasma optical emission spectroscopy analysis was carried out on an Agilent ICPOES730 spectrometer. XAS performed in the transmission mode at Beamline 10-BM-B of the Advanced Photon Source at the Argonne National Laboratory.

## In situ Raman spectroscopy

The in situ Raman characterizations were performed using a Thermo Fisher Scientific DXRxi Raman imaging microscope using a 532-nm laser. A home-made cell with $\mathbf { A g / A g C l }$ (saturated KCl) and Pt foil as the reference and counter electrodes, respectively, was used for measurements. Catalysts deposited on FTO substrates were directly used as the working electrodes. The electrolytes were $0 . 5 \mathsf { M H } _ { 2 } \mathsf { S O } _ { 4 }$ in ${ \sf H } _ { 2 } { \sf O }$ and 0.5 M ${ \sf D } _ { 2 } { \sf S } { \sf O } _ { 4 }$ in ${ \bf D } _ { 2 } { \bf O } .$

## In situ FT-IR spectroscopy

The in situ FT-IR characterizations were performed using a Nicolet 6700 FT-IR spectrometer with an MCT detector. A home-made cell with Ag/AgCl (saturated KCl) and Pt wire as the reference and counter electrodes, respectively, was used for data collection. The catalysts were dispersed on the working electrode, which was prepared on a ZnSe crystal coated with a thin layer of Au to improve the conductivity. During the measurement, the incident angle was kept at ${ 6 0 ^ { \circ } }$ . The FT-IR spectra under the open circuit potential were first collected as the background, and then the FT-IR spectra at each potential were collected 32 times continuously with a resolution of 4 cm−1 for averaging into the final spectra. The electrolytes were 0.5 M H2SO4 in H2O and 0.5 M D2SO4 in D2O.

## Tafel slope

According to the Tafel equation, the relationship between the current density (J) and overpotential (η) can be expressed as

$$
J = J _ { 0 } \times \exp \left( \frac { \alpha F \eta } { R T } \right) ,\tag{3}
$$

where $J _ { \mathrm { o } }$ is the exchange current density, R is the ideal gas constant, F is the Faraday constant, T is the absolute temperature and α is the charge transfer coefficient18. As such, $\mathrm { T S } \left( \mathrm { T S } = 2 . 3 0 3 R T / \alpha F \right)$ is dependent on the charge transfer coefficient α. During electrocatalytic water splitting, the applied potential can drive the reactants (for example, $\mathsf { H } _ { 2 } \mathsf { O } , \mathsf { H } ^ { + }$ , OH− and so on) to overcome the reaction barrier and make the catalytic turnover happen. The applied potential generates an interfacial electric field, so the electrostatic work is done on the reactants to overcome the energy barrier of the reaction. The transfer coefficient (α) is the parameter that describes the efficiency of interfacial electric field generated by the applied potential for activating the reactants to overcome the energy barrier.

## Apparent activation energy $( E _ { \mathrm { a p p } } )$

For heterogeneous electrocatalytic reactions, the current density can be described by the apparent activation energy $( E _ { \mathrm { a p p } } )$ in the Arrhenius equation34,35

$$
J = A _ { \mathrm { a p p } } \exp \left( - \frac { E _ { \mathrm { a p p } } } { R T } \right) ,\tag{4}
$$

where $A _ { \mathsf { a p p } }$ is the apparent preexponential factor, R is the ideal gas constant and T is the absolute temperature.

## RHE and RDE

In acidic environment, the pD value (which is the negative logarithm of D+ activity) of the deuteric solution was determined by 0.41 plus the measured pH value using a glass membrane pH electrode connected to a pH meter; the value of 0.44 was used for the neutral and alkaline pH range (pH >5)57. The potential on the RDE scale was calculated using equation (5):

$$
E ( { \mathrm { V v s . R D E } } ) = E _ { \mathrm { a p p l i e d } } + 0 . 0 5 9 { \mathrm { p D } } + E _ { \mathrm { o } } + 0 . 0 1 3\tag{5}
$$

where $E _ { \mathrm { a p p l i e d } }$ is the applied potential, and $E _ { \mathrm { o } }$ is the standard potential of the reference electrode on the SHE scale (for example, 0.197 V and 0.098 V for Ag/AgCl and Hg/HgO, respectively). The term of +0.013 V originates from the difference in the standard equilibrium potentials of the deuterium couple $( \mathsf { D } _ { 2 } / \mathsf { D } ^ { + } )$ ) and the proton couple $( \mathsf { H } _ { 2 } / \mathsf { H } ^ { + } ) ^ { 5 8 }$

## DFT calculations

All spin-polarized DFT calculations were performed using the VASP code59. The exchange–correlation interactions were described by the Perdew–Burke–Ernzerhof function60, and the projector augmented wave61 pseudo-potentials were applied to treat the core–electron interactions. Electronic energies were computed with a tolerance of $1 \times 1 0 ^ { - 5 } \mathrm { e V } ,$ and total forces were converged to less than 0.01 eV Å−1. A gamma k-point net of 5 × 3 × 1 was used to sample the Brillouin zone with an energy cut-off of 460 eV. We constructed the defective RuO2 (110) slab model consisting of four atomic layers from bulk RuO , with the bottom two layers fixed while the top two layers free to relax during the geometry optimization process. A vacuum region of 20 Å was used to separate adjacent slabs.

The Gibbs free energy change (ΔG) for each elemental step was calculated by

$$
\Delta G = \Delta E + \Delta E _ { \mathrm { Z P E } } - T \Delta S ,\tag{6}
$$

where ΔE is the energy difference between the products and reactants; $\Delta E _ { \mathrm { z P E } }$ and ΔS are the changes in ZPE and entropy, respectively, which are obtained from the vibrational frequency calculations; and the temperature is T = 298.15 K. For each elementary electrochemical step, we use the free energy of $\mathbf { \widetilde { \Gamma } } _ { 1 / 2 } \mathbf { H } _ { 2 }$ to represent that of $( \mathsf { H } ^ { + } + \mathsf { e } ^ { - } )$ by referencing the potential to the normal hydrogen electrode, following the computational hydrogen electrode model proposed by Nørskov62.

## Data availability

The raw data files in another format and additional data presented in Supplementary Information are available from the corresponding authors upon reasonable request. Source data are provided with this paper.

## References

55. Huang, J. et al. Modifying redox properties and local bonding of $\mathsf { C o } _ { 3 } \mathsf { O } _ { 4 }$ by CeO2 enhances oxygen evolution catalysis in acid. Nat. Commun. 12, 3036 (2021).

56. Trotochaud, L., Young, S. L., Ranney, J. K. & Boettcher, S. W. Nickel–iron oxyhydroxide oxygen-evolution electrocatalysts: the role of intentional and incidental iron incorporation. J. Am. Chem. Soc. 136, 6744–6753 (2014).

57. Covington, A. K., Paabo, M., Robinson, R. A. & Bates, R. G. Use of the glass electrode in deuterium oxide and the relation between the standardized pD (paD) scale and the operational pH in heavy water. Anal. Chem. 40, 700–706 (1968).

58. Malko, D. & Kucernak, A. Kinetic isotope efect in the oxygen reduction reaction (ORR) over Fe-N/C catalysts under acidic and alkaline conditions. Electrochem. Commun. 83, 67–71 (2017).

59. Kresse, G. & Furthmüller, J. Eficient iterative schemes for ab initio total-energy calculations using a plane-wave basis set. Phys. Rev. B 54, 11169–11186 (1996).

60. Perdew, J. P., Burke, K. & Ernzerhof, M. Generalized gradient approximation made simple. Phys. Rev. Lett. 77, 3865–3868 (1996).

61. Blöchl, P. E. Projector augmented-wave method. Phys. Rev. B 50, 17953–17979 (1994).

62. Nørskov, J. K. et al. Origin of the overpotential for oxygen reduction at a fuel-cell cathode. J. Phys. Chem. B 108, 17886–17892 (2004).

## Acknowledgements

B.S. thanks the National Science Fund for Distinguished Young Scholars (no. 52225201) Natural Science Foundation of China (NSFC) grant no. 52072085 and National Key Laboratory of Laser Spatial Information Foundation (LSI2024JCKY01) for support. J. Huang and B.S. acknowledge financial support by the Heilongjiang Touyan Innovation Team Program. J. Huang thanks the China Scholarship Council (CSC) for supporting his visit. H.S., R.D.R. and S. Jin thank the support from the National Science Foundation (NSF) CHE-2247519. H.S. thanks the Natural Science Foundation of Shanghai grant no. 25ZR1402022 for support. S. Jiang thanks the NSFC grant no. 52271028 for support. This research used resources of the Advanced Photon Source (APS), a US Department of Energy (DOE) Ofice of Science User Facility operated for the DOE Ofice of Science by Argonne National Laboratory under contract no. DE-AC02-06CH11357. We acknowledge use of facilities and instrumentation at the UW-Madison Wisconsin Centers for Nanoscale Technology partially supported by the NSF through the University of Wisconsin Materials Research Science and Engineering Center (DMR-2309000).

## Author contributions

J. Huang, H.S., J. Han, B.S. and S. Jin designed the experiments. J. Huang carried out the synthesis of catalysts, structural characterizations and electrochemical measurements. R.W. and D.H. assisted with electrochemical measurements. X.Z. and Y.L. carried out DFT calculations. H.S. collected XPS spectra. L.L. helped to synthesize samples with PLD. J. Huang, H.S. and R.D.R. collected ex situ XAS data at the Advanced Photon Source. Q.Z. and L.G. collected STEM images. J.L. collected X-ray total scattering patterns. J. Huang, H.S., B.S. and S. Jin wrote the paper. H.S., R.D.R., X.W., S. Jiang, P.X. and J. Han performed analyses and revised the paper.

## Competing interests

The authors declare no competing interests.

## Additional information

Supplementary information The online version contains supplementary material available at https://doi.org/10.1038/s41557-025-01934-5.

Correspondence and requests for materials should be addressed to Hongyuan Sheng, Jiecai Han, Bo Song or Song Jin.

Peer review information Nature Chemistry thanks William Chueh, Evan Carlson and the other, anonymous, reviewer(s) for their contribution to the peer review of this work.

Reprints and permissions information is available at www.nature.com/reprints.