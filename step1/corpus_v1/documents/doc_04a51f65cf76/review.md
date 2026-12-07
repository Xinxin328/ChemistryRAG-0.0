# doc_04a51f65cf76

> 自动解析稿；未完成领域专家审核。PDF页序从1开始，文本块不是Step 2检索切块。


## PDF第1页 · article


<!-- doc_04a51f65cf76:p001:b000 | body_candidate | candidate_not_approved -->

Article
https://doi.org/10.1038/s41467-025-56572-9
AlphaFold prediction of structural
ensembles of disordered proteins


<!-- doc_04a51f65cf76:p001:b001 | body_candidate | candidate_not_approved -->

Z. Faidon Brotzakis
1,2,3, Shengyu Zhang1,3, Mhd Hussein Murtada
1,3 &
Michele Vendruscolo
1


<!-- doc_04a51f65cf76:p001:b005 | body_candidate | candidate_not_approved -->

Received: 6 March 2023


<!-- doc_04a51f65cf76:p001:b006 | body_candidate | candidate_not_approved -->

Accepted: 23 January 2025


<!-- doc_04a51f65cf76:p001:b002 | body_candidate | candidate_not_approved -->

Deep learning methods of predicting protein structures have reached an
accuracy comparable to that of high-resolution experimental methods. It is
thus possible to generate accurate models of the native states of hundreds of
millions of proteins. An open question, however, concerns whether these
advances can be translated to disordered proteins, which should be repre-
sented as structural ensembles because of their heterogeneous and dynamical
nature. To address this problem, we introduce the AlphaFold-Metainference
method to use AlphaFold-derived distances as structural restraints in mole-
cular dynamics simulations to construct structural ensembles of ordered and
disordered proteins. The results obtained using AlphaFold-Metainference
illustrate the possibility of making predictions of the conformational proper-
ties of disordered proteins using deep learning methods trained on the large
structural databases available for folded proteins.


<!-- doc_04a51f65cf76:p001:b007 | body_candidate | candidate_not_approved -->

Check for updates


<!-- doc_04a51f65cf76:p001:b003 | body_candidate | candidate_not_approved -->

The application of deep learning methods to the protein folding pro-
blem has transformed our ability to generate accurate models of the
native states of proteins from the knowledge of their amino acid
sequences1–5. The initial predictions of the native structures of proteins
have also been recently extended to protein complexes5–7.
These advances have prompted the question of whether it is
possible to use this type of approach for the prediction of the con-
formational fluctuations of the native states of folded proteins8–16, and
more generally for the characterisation of the structural properties of
the native states of disordered proteins17–20. Support for this idea
comes from the observation that AlphaFold performs as well as cur-
rent state-of-the-art predictors of protein disorder21,22. It has also been
reported that the predicted aligned error (PAE) maps from AlphaFold
are correlated with the distance variation matrices from molecular
dynamics simulations9, suggesting that AlphaFold provides informa-
tion about the dynamics of proteins in addition to their structures.
Since the native states of disordered proteins can be represented in
terms of ensembles of conformations with statistical weights obeying
the Boltzmann distribution17,19,23,24, a relevant goal is to extend AlphaFold
to predict structural ensembles. In this work, we propose an approach to
perform this task. We base this approach on the observation that


<!-- doc_04a51f65cf76:p001:b004 | body_candidate | candidate_not_approved -->

AlphaFold can predict inter-residue distances even for disordered pro-
teins, despite having been trained on folded proteins.
The possibility of performing predictions about disordered pro-
teins based on the information available for ordered proteins is
important. This is because it enables the transfer to disordered pro-
teins of inter-residue distance information derived from folded pro-
teins. For the training of deep learning methods, large numbers of
high-resolution structures of folded proteins are available in the Pro-
tein Data Bank (PDB)25. By contrast structural ensembles of disordered
proteins have been determined in much lower numbers and with less
accuracy23, making it challenging to use them to train deep learning
methods. As an alternative, training on model structural ensembles
derived from molecular simulations has been reported26,27.
In the AlphaFold pipeline, the predicted inter-residue distances
are provided in the form of a distance map (or distogram), from which
the structure of a protein can be constructed1. Currently, however,
structure predictions by AlphaFold for disordered proteins are not
fully consistent with small-angle X-ray scattering (SAXS) data18. This is
because, for a disordered protein, the prediction problem consists in
the translation of the predicted distance map into a structural
ensemble, rather than a single structure. There are many well-


<!-- doc_04a51f65cf76:p001:b008 | body_candidate | candidate_not_approved -->

1Centre for Misfolding Diseases, Yusuf Hamied Department of Chemistry, University of Cambridge, Cambridge, UK. 2Institute for Bioinnovation, Biomedical
Sciences Research Center “Alexander Fleming”, 16672 Vari, Greece. 3These authors contributed equally: Z. Faidon Brotzakis, Shengyu Zhang, Mhd Hussein
Murtada.
e-mail: mv245@cam.ac.uk


## PDF第2页 · article


<!-- doc_04a51f65cf76:p002:b006 | caption_candidate | candidate_not_approved -->

Fig. 1 | Comparison of inter-residue distance distributions obtained by SAXS
and predicted by AlphaFold for highly disordered proteins. A–K Results for a
set of 11 highly disordered proteins for which both SAXS and NMR diffusion mea-
surements are available36. SAXS-derived inter-residue distance distributions are
shown in black, and AlphaFold-predicted average inter-residue distance distribu-
tions are shown in blue. The cut-off distance in the AlphaFold predictions is 21.84 Å,


<!-- doc_04a51f65cf76:p002:b000 | body_candidate | candidate_not_approved -->

established ways to reconstruct a structural ensemble from a dis-
tance map.
Here we show that it is possible to use the predicted distances as
structural restraints in molecular dynamics simulations, so that the
resulting structural ensembles are consistent with the predicted
distances24,28,29. Since our aim is to generate structural ensembles of
proteins that contain disordered regions, we implemented the struc-
tural restraints according to the maximum entropy principle within the
metainference approach28. We illustrate the resulting AlphaFold-
Metainference approach for a set of well-studied highly disordered
proteins30 as well as for proteins that include both ordered and dis-
ordered domains, including TAR DNA-binding protein 43 (TDP-43),
which is associated in amytrophic lateral sclerosis (ALS)31, ataxin-3,
which is linked with Machado–Joseph disease (also known as spino-
cerebellar ataxia type 3)32, and the human prion protein33, which causes
Creutzfeldt–Jakob disease and related prion diseases34.


<!-- doc_04a51f65cf76:p002:b001 | body_candidate | candidate_not_approved -->

Results
AlphaFold predicts accurate inter-residue distances
The AlphaFold-Metainference method that we report in this work is
based on the observation that AlphaFold can predict the average
values of inter-residue distances for disordered proteins (Fig. 1 and
Supplementary Fig. 1). This feature may have not been evident so far
likely because the reconstruction of individual structures from dis-
tance maps currently provided by AlphaFold is tailored toward the
prediction of structured native states1.


<!-- doc_04a51f65cf76:p002:b002 | body_candidate | candidate_not_approved -->

SAXS-derived distance distributions. Since obtaining experimental
information about inter-residue distances for disordered proteins is
challenging24, comparing predicted and measured inter-residue dis-
tances requires some considerations. In techniques that exploit
labels, such as fluorescence resonance energy transfer (FRET) and


<!-- doc_04a51f65cf76:p002:b007 | body_candidate | candidate_not_approved -->

so the blue lines stop at this value. For comparison, we report the Kullback–Leibler
divergence (DKL) between SAXS and AlphaFold-predicted average inter-residue
distance distributions The proteins shown are: ANAC046 (A), A1 (B), ProTα (C),
GHR-IDC (D), tau (E), Sic1 (F), DSS1 (G), NHE6cmdd (H), RS (I), Hst5 (J), and α-
synuclein (K). L For comparison, we show the results for a folded protein
(ubiquitin).


<!-- doc_04a51f65cf76:p002:b003 | body_candidate | candidate_not_approved -->

paramagnetic relaxation enhancement (PRE) in nuclear magnetic
resonance (NMR) spectroscopy, the presence of the labels themselves
could affect the properties of the conformational ensembles35–37. Here,
we used small-angle X-ray scattering (SAXS) data and NMR diffusion
measurements, which offer label-free information about inter-residue
distance distributions in disordered states of proteins. Our results
show that there is a good agreement between the AlphaFold predic-
tions of distance distributions and the SAXS-derived ones for a set of 11
proteins for which both SAXS measurements NMR diffusion mea-
surements are available, and add a folded protein (ubiquitin,
PDB:1UBQ [https://doi.org/10.2210/pdb1UBQ/pdb]) as control (Fig. 1
and Supplementary Fig. 2). Since AlphaFold predicts distances up to
about 22 Å (see Methods), the AlphaFold-predicted distance distribu-
tions do not cover the entire SAXS-derived distributions. To obtain the
SAXS-derived distance distributions from the SAXS profiles, we used a
method described previously38 (see Methods). The AlphaFold-derived
distance distributions (distograms) are shown in Supplementary Fig. 3.
We found a comparable value of DKL (0.037) for ubiquitin with respect
to the 11 highly disordered proteins (DKL range: 0.008–0.096) (Fig. 1),
further indicating that AlphaFold predicts inter-residue distances with
comparable accuracy for ordered and disordered proteins.


<!-- doc_04a51f65cf76:p002:b004 | body_candidate | candidate_not_approved -->

Distance maps derived from molecular simulations. For further
validation, we analysed recently reported structural ensembles of Aβ39


<!-- doc_04a51f65cf76:p002:b005 | body_candidate | candidate_not_approved -->

and α-synuclein40 obtained using all-atom molecular dynamics (MD)
simulations, and coarse-grained simulations using CALVADOS-2 (C2),
which are in good agreement with experimental data. The distances
predicted by AlphaFold are in good agreement with those back-
calculated from the MD ensembles of Aβ and α-synuclein (Supple-
mentary Fig. 1A, B) and from the CALVADOS-2 ensembles (Supple-
mentary Fig. 1C–M). Since AlphaFold predicts distances up to about
22 Å, this correlation stops at around this value.


## PDF第3页 · article


<!-- doc_04a51f65cf76:p003:b003 | caption_candidate | candidate_not_approved -->

Fig. 2 | Comparison of pairwise distance distributions for highly disordered
proteins from SAXS data and from structural ensembles obtained by mole-
cular simulations. A–K Experimental pairwise distance distributions obtained by
SAXS (SAXS, black lines) are compared with those directly calculated from the
AlphaFold single-structure predictions (AF, purple lines), and the AlphaFold-
Metainference structural ensembles (AF-MI, green lines). For comparison, the


<!-- doc_04a51f65cf76:p003:b000 | body_candidate | candidate_not_approved -->

SAXS validation of highly disordered structural ensembles
As mentioned above, the use of SAXS measurements enables the cal-
culation of pairwise distance distributions (Fig. 2A–K, black curves).
We compared these experimentally-derived distance distributions
with those obtained from structural ensembles determined from the
AlphaFold-Metainference simulations (Fig. 2A–K, green curves) (see
Methods) for the 11 highly disordered proteins described above. We
chose this set of proteins because of the availability of SAXS data, and
the range of length (24–414 residues) and scaling exponent ν
(0.49–0.62) (see Methods and Supplementary Fig. 4). For comparison,
we also show the distance distributions obtained using CALVADOS-2
(Fig. 2A–K, orange curves) and directly from the AlphaFold-derived
distance distributions generated from individual AlphaFold structures
(Fig. 2A–K, purple curves). To provide a quantitative comparison, we
show that AlphaFold-Metainference and CALVADOS-2 provide struc-
tural ensembles in better agreement with SAXS data compared to
individual AlphaFold-derived structures (Fig. 2L). Together with the
comparison of the radius of gyration (Rg) values from AlphaFold-
Metainference and AlphaFold with experimental SAXS values (Sup-
plementary Fig. 4), these results indicate that individual AlphaFold
structures of are not in good agreement with experimental SAXS data.
We further compared the structural ensembles using NMR che-
mical shifts, which were back-calculated at each time step using
CamShift41,42 (Supplementary Fig. 5). Although the structure-based
predictions of chemical shifts can be made only with considerable
errors41,42 (Supplementary Fig. 5, grey bars), as an illustration we found
that the HN chemical shifts for Sic1, from AlphaFold-Metainference are
marginally more accurate than those from CALVADOS-2, while in all
other cases we could not reliably rank the performances of the two
approaches (Supplementary Fig. 5).
We further show how the highly disordered proteins described
above span values for the scaling exponent ν that deviate from the
Flory value for random coils (ν = 0.5) (Supplementary Fig. 4B). For


<!-- doc_04a51f65cf76:p003:b004 | body_candidate | candidate_not_approved -->

pairwise distance distributions obtained using CALVADOS-2 are also shown (C2,
orange lines). The proteins are the same shown in Fig. 1A–K. L Quantitative
assessment using the Kullback–Leibler divergence of the agreement between
experimental and calculated distance probability distributions between SAXS and
AlphaFold single-structure (purple), CALVADOS-2 (orange), and AlphaFold-
Metainference (green).


<!-- doc_04a51f65cf76:p003:b001 | body_candidate | candidate_not_approved -->

these highly disordered proteins, AlphaFold-Metainference generates
structural ensembles in better agreement with the Rg values derived
from SAXS experiments. These results further illustrate how, when
AlphaFold-predicted distances are applied as structural restraints in
molecular
simulations
through
the
AlphaFold-Metainference
approach, they generate accurate distance distributions (Fig. 2).
We also show the sequence separation of the AlphaFold-predicted
distances that are used as restraints in AlphaFold-Metainference after
introducing a filtering criterion described (see Methods, Supplemen-
tary Fig. 6). For these proteins, AlphaFold-Metainference tends to
improve the agreement with the experimental SAXS data compared to
CALVADOS-2, as measured using the Kullback–Leibler distance (see
Methods) (Fig. 2L). This finding can be attributed to the introduction of
short-range distances restraints (Supplementary Fig. 6).


<!-- doc_04a51f65cf76:p003:b002 | body_candidate | candidate_not_approved -->

SAXS validation of partially disordered structural ensembles
To illustrate the application of AlphaFold-Metainference to partially
disordered proteins, we considered a set of 6 proteins that contain both
ordered and disordered domains, spanning a range sequence lengths,
and for which SAXS data are available for validation (see Methods).
We first present the results for TDP-43, a multifunctional RNA-
binding protein with a modular structure that allows it to engage in
various cellular processes, including transcription, pre-mRNA splicing,
and mRNA stability31. TDP-43 is also associated with ALS and other
neurodegenerative diseases31. The sequence of TDP-43 comprises 414
amino acids, which form different domains (Fig. 3). These domains
include a folded N-terminal domain (residues 1–76), a disordered
region (residues 77–105), a folded RNA recognition motif (residues
106–176), a second disordered region (residues 177–190), another
folded RNA recognition motif (residues 191–259), and an long dis-
ordered C-terminal domain (residues 274–414), which contains a
glycine-rich region, is involved in protein-protein interactions, and
harbors most of the mutations associated with ALS43. Because of the


## PDF第4页 · article


<!-- doc_04a51f65cf76:p004:b004 | caption_candidate | candidate_not_approved -->

Fig. 3 | Structural ensemble of TDP-43 predicted using AlphaFold-
Metainference. A An individual structure of TDP-43 predicted by AlphaFold46. The
colors correspond to the predicted local distance difference test (pLDDT) score of
AlphaFold, which is used to evaluate the accuracy of the predicted structure. The
presence of long regions of low pLDDT score (red) indicates that the disordered


<!-- doc_04a51f65cf76:p004:b000 | body_candidate | candidate_not_approved -->

presence of three disordered regions, the direct use of AlphaFold from
the AlphaFold Protein Structure Database44 results in a predicted
structure spanning high accuracy regions with high Predicted Local
distance difference test (pLDDT) confidence score at the N-terminal
domain and RNA recognition motifs (pLDDT > 90) and low pLDDT
confidence score for disordered regions (pLDDT < 50) (Fig. 3A) leading
to an overall low agreement with the SAXS data (Fig. 3C and Fig. 6D),
with a high DKL value (0.582). However, when applied our filtering
criteria (see Methods) to select AlphaFold-predicted distances, fol-
lowed by applying AlphaFold-Metainference with these distance
restraints, we obtained a structural ensemble (Fig. 3B), which is in
better agreement with the SAXS data, as measured by a DKL value of
0.018 (Fig. 3C and Fig. 6D).
To
explore
further
the
possibility
of
using
AlphaFold-
Metainference to predict structural ensembles of partially dis-
ordered proteins, we then analysed ataxin-3. The structure of this
protein consists of an N-terminal Josephin domain (residues 1–182),
and a long, disordered C-terminal domain that hosts the poly-Q tract32


<!-- doc_04a51f65cf76:p004:b001 | body_candidate | candidate_not_approved -->

(Fig. 4). Again, because of the presence of long disordered regions, the
use of AlphaFold from the AlphaFold Protein Structure Database
resulted in a predicted structure (Fig. 4A) not in good agreement with
the SAXS data (Fig. 4C and Fig. 6D), with DKL value of 0.653. However,
when applied our filtering criteria to select AlphaFold-predicted dis-
tances for the AlphaFold-Metainference simulations, we obtained a
structural ensemble (Fig. 4B) in better agreement with the SAXS data,
as quantified by a DKL value of 0.020 (Fig. 4C and Fig. 6D).
Next, we report the results that we obtained using AlphaFold-
Metainference for human prion protein, which has been intensively
studied because of its role in Creutzfeldt–Jakob disease and related
prion
diseases34.
This
protein
comprises
a
highly
disordered
N-terminal region that contains a series of octapeptide repeats
involved in binding metal ions, and a folded C-terminal region that
consists of three α-helices and two short β-strands (Fig. 5). The long,
disordered N-terminal region makes it challenging to use AlphaFold
directly from the AlphaFold Protein Structure Database. The structure
predicted in this way (Fig. 5A) is not in good agreement with the SAXS
data (Fig. 5C), with a DKL value of 0.1. However, when applied our
filtering criteria, we obtained a structural ensemble (Fig. 5B) in better
agreement with the SAXS data, as quantified by a DKL value of 0.053
(Fig. 5C and Fig. 6D).
Other 3 proteins (CbpD, H16, and PC) that we studied are shown in
Fig. 6A–C. Overall, these results show that in all cases the agreement
between experimental and back-calculated inter-residue distance dis-
tributions is very good, and much improved with respect to AlphaFold
individual structures from the AlphaFold Protein Structure Data-
base (Fig. 6D).


<!-- doc_04a51f65cf76:p004:b005 | body_candidate | candidate_not_approved -->

regions are not well predicted. B Structural ensemble of TDP-43 predicted by
AlphaFold-Metainference. C Comparison between the pairwise distance distribu-
tions obtained by SAXS (black) with those predicted by AlphaFold single structure
(purple) and by AlphaFold-Metainference (green).


<!-- doc_04a51f65cf76:p004:b002 | body_candidate | candidate_not_approved -->

To compare the structural ensembles generated by using
AlphaFold-predicted distances as structural restraints within the
AlphaFold-Metainference approach and those generated using CAL-
VADOS-2, where only the folded domains were restrained (RMSD-C2),
we calculated the respective DKL values (Fig. 6D). We found that for
four (ataxin-3, CbpD, H16, and PC) of the six proteins analyzed,
AlphaFold-Metainference performs better than RMSD-C2, while for the
remaining two (TDP-43 and human prion protein) the two methods
produce comparable structural ensembles, a result that can be
attributed by the relatively low number of long-range restraints from
the AlphaFold predictions (Supplementary Fig. 6).


<!-- doc_04a51f65cf76:p004:b003 | body_candidate | candidate_not_approved -->

Discussion
We described the AlphaFold-Metainference method of generating
structural ensembles representing the native states of disordered
proteins and of proteins containing disordered regions. The method is
based on the observation that the inter-residue distances predicted by
AlphaFold are relatively accurate even for disordered proteins
(Figs. 1 and 2 and Supplementary Fig. 1), so that they can be used as
structural restraints in molecular dynamics simulations within the
metainference framework (Figs. 3–6).
The finding that AlphaFold can predict inter-residue contacts for
disordered proteins, despite the absence of disordered proteins in the
AlphaFold training dataset, may perhaps seem surprising. Since deep
learning methods are known for not being able to readily generalise to
cases not encountered during training, this result may indicate that the
types of interactions between residues that stabilise the native states of
disordered proteins do not fundamentally differ from those that sta-
bilise the native states of folded proteins, but they may just be collec-
tively less stable. This possibility is also consistent with previous studies
that reported that proteins in unfolded states sample preferentially
intermolecular contacts present also in their native states45–49.
To
generate
structural ensembles,
AlphaFold-Metainference
translates the AlphaFold distograms into structural ensembles using
the predicted distances as structural restraints in molecular dynamics
simulations24,28,30. We also showed previously that the predicted dis-
tance maps can be employed in a reweighting approach, where one
can use as starting point structural ensembles obtained by molecular
dynamics simulations50.
Overall, the results that we presented illustrate the use of deep
learning methods originally developed for predicting the native states of
folded proteins to generate structural ensembles representing the
native states of disordered proteins. The scope of protein structure
predictions based on deep learning can thus be considerably extended.
We note that the use of all-atom force fields could increase the accuracy
of the resulting structural ensembles, although at the price of longer


## PDF第5页 · article


<!-- doc_04a51f65cf76:p005:b016 | caption_candidate | candidate_not_approved -->

Fig. 4 | Structural ensemble of ataxin-3 predicted using AlphaFold-
Metainference. A An individual structure of ataxin-3 predicted by AlphaFold46. The
colors correspond to the predicted local distance difference test (pLDDT) score of
AlphaFold. The presence of long regions of low pLDDT score (red) indicates that


<!-- doc_04a51f65cf76:p005:b014 | caption_candidate | candidate_not_approved -->

Fig. 5 | Structural ensemble of human prion protein predicted using AlphaFold-
Metainference. A An individual structure predicted by AlphaFold46. The colors
correspond to the predicted local distance difference test (pLDDT) score of
AlphaFold. The presence of long regions of low pLDDT score (red) indicates that


<!-- doc_04a51f65cf76:p005:b000 | body_candidate | candidate_not_approved -->

simulation times, and that combining AlphaFold-predicted distances
with experimental data, including NMR spectroscopy, SAXS, and cryo-
electron microscopy (cryo-EM), would also be possible using the
metainference framework.


<!-- doc_04a51f65cf76:p005:b001 | body_candidate | candidate_not_approved -->

Methods
AlphaFold-predicted distances
Average inter-residue distances were predicted through the distogram
head of AlphaFold1. These distances are defined between the β carbon
atom positions for all amino acid types except glycine, for which the α
carbon atom positions were instead used. The multiple sequence
alignment (MSA) was conducted by MMseqs251 (default setting) on
BFD/MGnify3 and Uniclust3052. Model 1.1.1 of AlphaFold (default
setting)1 was used for the predictions, with no structural templates.
AlphaFold provides distributions of inter-residue distances into 64
bins of equal width, covering the range from 2.15625 to 21.84375 Å,
with the last bin also including distances longer than 21.84375 Å. For
each pair of residues (i and j), AlphaFold predicts the probability pb
ij
that their distance is within bin b. The predicted distance ^dij and the
standard deviation σij of the predicted distribution of the distances
between residue i and j are calculated by


<!-- doc_04a51f65cf76:p005:b002 | body_candidate | candidate_not_approved -->

^dij =
X
64


<!-- doc_04a51f65cf76:p005:b003 | body_candidate | candidate_not_approved -->

b = 1
dbpb
ij
ð1Þ


<!-- doc_04a51f65cf76:p005:b007 | body_candidate | hold -->

v
u
u
t
ð2Þ


<!-- doc_04a51f65cf76:p005:b005 | body_candidate | candidate_not_approved -->

ffiffiffiffiffiffiffiffiffiffiffiffiffiffiffiffiffiffiffiffiffiffiffiffiffiffiffiffiffiffiffiffiffiffiffiffiffi
X
64


<!-- doc_04a51f65cf76:p005:b006 | body_candidate | hold -->

b = 1
db  ^dij

2
pb
ij


<!-- doc_04a51f65cf76:p005:b004 | body_candidate | candidate_not_approved -->

σij =


<!-- doc_04a51f65cf76:p005:b017 | body_candidate | candidate_not_approved -->

the disordered regions are not well predicted. B Structural ensemble of ataxin-3
predicted by AlphaFold-Metainference. C Comparison between the pairwise dis-
tance distributions obtained by SAXS (black) with those predicted by AlphaFold
single structure (purple) and by AlphaFold-Metainference (green).


<!-- doc_04a51f65cf76:p005:b015 | body_candidate | candidate_not_approved -->

the disordered regions are not well predicted. B Structural ensemble predicted by
AlphaFold-Metainference. C Comparison between the pairwise distance distribu-
tions obtained by SAXS (black) with those predicted by AlphaFold single structure
(purple) and by AlphaFold-Metainference (green).


<!-- doc_04a51f65cf76:p005:b008 | body_candidate | candidate_not_approved -->

where db represents the central value of bin b.


<!-- doc_04a51f65cf76:p005:b009 | body_candidate | hold -->

Metainference
Metainference is a Bayesian inference method that enables the deter-
mination of structural ensembles by combining prior information and
experimental data according to the maximum entropy principle28. In
this work, we implemented this method by using the distogram (or
distance map) dAF predicted by AlphaFold as pseudo-experimental
data. By design, metainference can disentangle structural hetero-
geneity from systematic errors, such as force field or forward
model inaccuracies, random errors in the data, and errors due to the
limited sample size of the ensemble28. The molecular simulations are
carried
out
according
to
the
metainference
energy
function,
E =  kBT log pMI


, where kB is the Boltzmann constant, T is the
temperature, and pMI is the metainference, maximum-entropy-com-
patible, posterior probability


<!-- doc_04a51f65cf76:p005:b010 | body_candidate | hold -->

pMI X, σSEM, σBjD


=
Y
NR


<!-- doc_04a51f65cf76:p005:b011 | body_candidate | hold -->

r = 1
p Xr

 Y
ND


<!-- doc_04a51f65cf76:p005:b012 | body_candidate | hold -->

i = 1
pðDj X, σSEM
i
, σB
r, iÞpðσr, iÞ
ð3Þ


<!-- doc_04a51f65cf76:p005:b013 | body_candidate | candidate_not_approved -->

In this formula, X denotes the vector comprising the atomic
coordinates of the structural ensemble, consisting of individual repli-
cas Xr (NR in total), σSEM the error associated to the limited number of
replicas in the ensemble, σB the random and systematic errors in the
prior molecular dynamics force field as well as in the forward model
and the data, and dAF the AlphaFold distogram. Note that σSEM is cal-
culated for each data point (σi
SEM), while σB is computed for each data
point i and replica r as σr,i
B. The functional form of the likelihood


## PDF第6页 · article


<!-- doc_04a51f65cf76:p006:b019 | caption_candidate | candidate_not_approved -->

Fig. 6 | Comparison of SAXS-derived and AlphaFold-predicted pairwise dis-
tance distributions for partially disordered proteins. A–C Experimental pairwise
distance distributions obtained by SAXS are shown in black, by AlphaFold indivi-
dual structures (AF) in purple, and by AlphaFold-Metainference structural ensem-
bles (AF-MI) in green. The proteins shown are CbpD (A), H16 (B), and PC (C).


<!-- doc_04a51f65cf76:p006:b000 | body_candidate | candidate_not_approved -->

p(dAF | X, σi
SEM, σr,i
B) is a Gaussian function


<!-- doc_04a51f65cf76:p006:b006 | body_candidate | candidate_not_approved -->

3


<!-- doc_04a51f65cf76:p006:b004 | body_candidate | candidate_not_approved -->

2


<!-- doc_04a51f65cf76:p006:b002 | body_candidate | hold -->

dAF
i, j  dijðXÞ
2


<!-- doc_04a51f65cf76:p006:b001 | body_candidate | hold -->

p dAFjX, σSEM
i
, σB
r, i


=
1
ffiffiffiffiffiffi
2π
p
ffiffiffiffiffiffiffiffiffiffiffiffiffiffiffiffiffiffiffiffiffiffiffiffiffiffiffiffiffiffiffiffi
ðσB
r, iÞ
2 + ðσSEM
i
Þ
2
q
exp  1
2


<!-- doc_04a51f65cf76:p006:b007 | body_candidate | candidate_not_approved -->

777
ð4Þ


<!-- doc_04a51f65cf76:p006:b005 | body_candidate | candidate_not_approved -->

666


<!-- doc_04a51f65cf76:p006:b003 | body_candidate | hold -->

ðσB
r, iÞ
2 + ðσSEM
i
Þ
2


<!-- doc_04a51f65cf76:p006:b008 | body_candidate | candidate_not_approved -->

where di,j(X) represents the forward model for data point i,j, namely the
i,j distance calculated in the structural ensemble. For multiple replicas,
the metainference energy function is


<!-- doc_04a51f65cf76:p006:b012 | body_candidate | hold -->

di  f i Xr



2


<!-- doc_04a51f65cf76:p006:b010 | body_candidate | candidate_not_approved -->

X
NR, ND


<!-- doc_04a51f65cf76:p006:b009 | body_candidate | hold -->

EMI X, σ
ð
Þ = EMD X
ð Þ + kBT
2


<!-- doc_04a51f65cf76:p006:b013 | body_candidate | hold -->

σB
r, i

2
+ σSEM
i

2 + Eσ
ð5Þ


<!-- doc_04a51f65cf76:p006:b011 | body_candidate | candidate_not_approved -->

r, i


<!-- doc_04a51f65cf76:p006:b014 | body_candidate | candidate_not_approved -->

where Eσ corresponds to the energy term associated with the errors


<!-- doc_04a51f65cf76:p006:b015 | body_candidate | candidate_not_approved -->

Eσ = kBT
X
NR, ND


<!-- doc_04a51f65cf76:p006:b016 | body_candidate | hold -->

r, i
 log σB
r, i


+ 1
2 log
σB
r, i

2 + σSEM
i

2
h
i
ð6Þ


<!-- doc_04a51f65cf76:p006:b017 | body_candidate | candidate_not_approved -->

Finally, EMD corresponds to the potential energy function of the
molecular dynamics force field, which in this case is the CALVADOS-2
force field53. While the space of conformations Xr is sampled through
multi-replica simulations (in this study we used six replicas) the error
parameters for each datapoint σr,i
B are sampled through a Gibbs
sampling scheme at each time step28. The range of the error sampling
was [0.0001,10] and the associated trial move error perturbation of the
Gibbs sampling was 0.1. The error parameter due to the limited num-
ber of replicas used to estimate the forward model (σSEM) was calcu-
lated on the fly by window averaging every 200 steps of molecular
dynamics.


<!-- doc_04a51f65cf76:p006:b020 | body_candidate | candidate_not_approved -->

D Comparison of the Kullback–Leibler distances between AlphaFold individual
structures (AF) and SAXS (purple), CALVADOS-2 with RMSD restraints (RMSD-C2)
and SAXS (blue), and AlphaFold-Metainference (AF-MI) and SAXS (green) for the 6
partially disordered proteins shown in Figs. 3–6.


<!-- doc_04a51f65cf76:p006:b018 | body_candidate | hold -->

Selection of AlphaFold-predicted distance restraints
The AlphaFold-predicted distance maps corresponding to the pro-
teins presented in the main text are shown in Supplementary Fig. 3.
Since AlphaFold is not trained to predict distances above 21.84 Å, we
excluded distances with pi, j r ≥21:84 Å


>0:02. For the selected dis-
tances, there is a good correlation between the AlphaFold-predicted
distances with those back-calculated from molecular dynamics
simulations and from CALVADOS-2 (Supplementary Fig. 1). In addi-
tion, we further selected the distances using the predicted alignment
error (PAE) of AlphaFold, which provides a metric of accuracy for
predicted distances (Supplementary Fig. 8). For this purpose, we used
as benchmarking comparison a subset of 6 proteins for which
CALVADOS-2 results in relatively large deviations from the experi-
mental Rg values54 (Supplementary Fig. 7). This approach led us to
define the following distance selection criterion. For hydrophilic
proteins (as measured by a Kyte–Doolittle hydropathy score ←1.4),
which tend to be more disordered, with at least a 5-residue stretch
with a predicted local distance difference test (pLDDT) score > 75,
AlphaFold-predicted distances with PAE < 10 are selected. Otherwise,
distances with PAE < 5 are selected. Furthermore, as the CALVADOS-2
coarse-grained model used in the AlphaFold-Metainference simula-
tions does not maintain the secondary structure, we employed the
pLDDT score to select the inter-residue distances corresponding to
structured regions. Sequence regions of at least two consecutive
residues with a pLDDT score > 0.75 were considered structured
regions, and restrained to the AlphaFold-predicted structure by using
an upper root mean square distance (RMSD) wall. The residue dis-
tances corresponding to these structured regions were excluded
from the distance restraints set. This selection may not be necessary if
one uses all-atom force fields that are able to maintain the protein
secondary structure.


## PDF第7页 · article


<!-- doc_04a51f65cf76:p007:b000 | body_candidate | candidate_not_approved -->

Generation of the structural ensembles
To sample efficiently the conformational space of disordered proteins
using average inter-residue distances predicted by AlphaFold as struc-
tural restraints, in this work we implemented AlphaFold-Metainference
with coarse-grained simulations within the metainference framework
(the use of all-atom simulations is also possible, although more com-
putationally expensive). To carry out this procedure, we implemented
the CALVADOS-2 force field53 into OpenMM55, thereby enabling the use
of PLUMED56, where corresponding code is available in GitHub (https://
github.com/vendruscolo-lab/OpenMM-Plumed-MPI). After generating
the CALVADOS-2 force field for each protein sequence by using a pre-
viously reported procedure53, we performed a short energy minimiza-
tion of 100 steps. Then, all molecular dynamics simulations started from
the structures predicted by AlphaFold. The simulations were performed
in the NVT ensemble with 106 steps per replica (six replicas in this study),
starting with different initial positions obtained from the energy mini-
mization step, with parameters (temperature, pH and ionic strength)
reported in Table S1. We used the Langevin integrator with a time step of
5 fs and friction coefficient of 0.01 ps−1. The Cα-based model was
implemented using the CALVADOS 2 parameters and functional forms53.
For the highly disordered proteins and partially disordered proteins
considered in this work, we then used PULCHRA57 to generate all atom
representations of all the structures in the coarse-grained ensembles,
followed by an energy minimization using GROMACS58. PULCHRA is a
fast and robust method for the reconstruction of full-atom structures
that starts from a reduced protein representations such as CA atoms and
applies molecular a mechanics force field and a subsequent backbone
and side chain optimization to generate full atom representations47. This
procedure is available at https://github.com/vendruscolo-lab/AlphaFold-
IDP/blob/main/backmap/backmap_abeta_c2/script.sh.
We implemented the parallel bias metadynamics59 the since the
timespan of conformational transitions of disordered proteins exceed
the μs timescale. The biasing collective variables (CVs) and metady-
namics parameters are reported in Table S1. To generate the final
unbiased structural ensembles while taking into consideration the
parallel
bias
metadynamics
weights,
we
adopted
a
previous
protocol60,61. First, the replicas (six per simulation in this study) were
concatenated into a single trajectory followed by generation of the
final metadynamics bias per frame by increasing the bias deposition
pace. Secondly, we generated the Torrie Valleau weights for each
frame of the single trajectory employing the per-frame-bias value. The
final structural ensembles were generated by resampling the con-
catenated trajectory by these Torrie Valleau weights. For the con-
vergence analysis, we divided the per-replica trajectories into five
segments of increasing coverage and used the respective Torrie Val-
leau weights to plot time five time-dependent free energy projection
estimates along the biased CVs (Supplementary Fig. 9), after removing
the first 10% of the trajectory per-replica as equilibration. The combi-
nation of metadynamics with the CALVADOS-2 coarse-grained model
enables the rapid convergence of the structural ensembles.


<!-- doc_04a51f65cf76:p007:b001 | body_candidate | candidate_not_approved -->

Pairwise distance distribution functions
The pairwise distance distribution functions in Figs. 2–6 were con-
structed for AlphaFold-Metainference, CALVADOS-2 and AlphaFold as
follows. For AlphaFold-Metainference and CALVADOS-2, we calculated
for each conformation in the structural ensemble the inter-residue
distances and binned them in a normalized histogram, respectively
into the green curves (AF-MI) or the orange curves (CALVADOS-2). For
the individual structures from the AlphaFold Protein Structure Data-
base (purple curves), we calculated the inter-residue distances and
binned them in a normalized histogram.


<!-- doc_04a51f65cf76:p007:b002 | body_candidate | candidate_not_approved -->

Comparison of SAXS distributions
The agreement between SAXS-derived (P rð Þ) and simulated (Q rð Þ) pair-
wise distance distributions were calculated using the Kullback–Leibler


<!-- doc_04a51f65cf76:p007:b003 | body_candidate | candidate_not_approved -->

distance


<!-- doc_04a51f65cf76:p007:b005 | body_candidate | hold -->

i = 1
P ri
 
log P ri
 


<!-- doc_04a51f65cf76:p007:b004 | body_candidate | hold -->

DKL P rð Þ, j, Q rð Þ
ð
Þ =
X
N


<!-- doc_04a51f65cf76:p007:b006 | body_candidate | hold -->

Q ri
 
ð7Þ


<!-- doc_04a51f65cf76:p007:b007 | body_candidate | candidate_not_approved -->

Proteins simulated with AlphaFold-Metainference
For the study of highly disordered proteins, we used a previously
reported set of 11 proteins for which SAXS measurements are available
(Fig. 1A–L). For the study of partially disordered proteins, we used a set
of 6 proteins of varying sequence length (L), radius of gyration (Rg), and
for which SAXS measurements are available (Figs. 3–6): TDP-4362, an
ataxin-3 variant containing a 16-residue-long poly-Q tract (ataxin-3,
SASDJ47)32, human prion protein (prion, SASDNB8 [https://www.sasbdb.
org/data/SASDNB8/])33, chitin-binding protein D (CbpD, SASDK42)63,
exon1 of a non-pathogenic form of huntingtin containing a 16-residue-
long poly-Q tract (H16, SASDQR8)64, and human vitamin K-dependent
protein C (PC, SASDJC6)65. The SAXS profiles for these proteins show a
characteristic partially disordered protein profile, that is a combination
of a bell-shape and a plateau that slowly decays to zero (Figs. 3–6).


<!-- doc_04a51f65cf76:p007:b008 | body_candidate | candidate_not_approved -->

Reporting summary
Further information on research design is available in the Nature
Portfolio Reporting Summary linked to this article.


<!-- doc_04a51f65cf76:p007:b009 | body_candidate | candidate_not_approved -->

Data availability
All the data from the MD simulations, including the coordinate file of
the final output for each MD simulation, as well as the PLUMED input,
output and analysis files, are available at https://doi.org/10.5281/
zenodo.14712644. SASBDB codes of previously published small angle
scattering data used in this study are SASDJ47, SASDNB8, SASDK42,
SASDQR8 and SASDJC6. The PDB code of the previously published
structure used in this study is 1UBQ. Source Data are provided as a
Source Data file. Source data are provided with this paper.


<!-- doc_04a51f65cf76:p007:b010 | body_candidate | candidate_not_approved -->

Code availability
The code to prepare an AlphaFold-Metainference simulation can be
found at https://github.com/vendruscolo-lab/AlphaFold-IDP. A tutorial
for running AlphaFold-Metainference simulations is available at https://
github.com/vendruscolo-lab/AlphaFold-MetaInference-Tutorial/tree/
main
and
https://www.plumed-tutorials.org/lessons/24/014/data/
NAVIGATION.html66.


<!-- doc_04a51f65cf76:p007:b011 | references_candidate | hold -->

References
1.
Jumper, J. et al. Highly accurate protein structure prediction with
AlphaFold. Nature 596, 583–589 (2021).
2.
Baek, M. et al. Accurate prediction of protein structures and inter-
actions using a three-track neural network. Science 373,
871–876 (2021).
3.
Mirdita, M. et al. ColabFold: Making protein folding accessible to all.
Nat. Methods 19, 679–682 (2022).
4.
Ahdritz, G. et al. Openfold: Retraining AlphaFold2 yields new
insights into its learning mechanisms and capacity for general-
ization. Nat. Methods 21, 1514–1524 (2024).
5.
Abramson, J. et al. Accurate structure prediction of biomolecular
interactions with AlphaFold 3. Nature 630, 493–500 (2024).
6.
Evans, R. et al. Protein complex prediction with AlphaFold-multimer.
bioRxiv https://doi.org/10.1101/2021.10.04.463034 (2022).
7.
Bryant, P., Pozzati, G. & Elofsson, A. Improved prediction of protein-
protein interactions using AlphaFold2. Nat. Commun. 13,
1265 (2022).
8.
Lane, T. J. Protein structure prediction has reached the single-
structure frontier. Nat. Methods 20, 170–173 (2023).
9.
Guo, H.-B. et al. AlphaFold2 models indicate that protein sequence
determines both structure and dynamics. Sci. Rep. 12, 10696 (2022).


## PDF第8页 · article


<!-- doc_04a51f65cf76:p008:b000 | references_candidate | hold -->

10.
Heo, L. & Feig, M. Multi‐state modeling of G‐protein coupled
receptors at experimental accuracy. Proteins 90, 1873–1885
(2022).
11.
Robertson, A. J., Courtney, J. M., Shen, Y., Ying, J. & Bax, A. Con-
cordance of X-ray and AlphaFold2 models of SARS-CoV-2 main
protease with residual dipolar couplings measured in solution. J.
Am. Chem. Soc. 143, 19306–19310 (2021).
12.
Del Alamo, D., Sala, D., Mchaourab, H. S. & Meiler, J. Sampling
alternative conformational states of transporters and receptors with
AlphaFold2. eLife 11, e75751 (2022).
13.
Stein, R. A. & Mchaourab, H. S. SPEACH_AF: sampling protein
ensembles and conformational heterogeneity with alphafold2.
PLoS Comp. Biol. 18, e1010483 (2022).
14.
Vani, B. P., Aranganathan, A., Wang, D. & Tiwary, P. Alphafold2-
RAVE: from sequence to boltzmann ranking. J. Chem. Theory
Comput. 19, 4351–4354 (2023).
15.
Sala, D., Engelberger, F., Mchaourab, H. & Meiler, J. Modeling
conformational states of proteins with AlphaFold. Curr. Opin.
Struct. Biol. 81, 102645 (2023).
16.
Ramelot, T. A., Tejero, R. & Montelione, G. T. Representing struc-
tures of the multiple conformational states of proteins. Curr. Opin.
Struct. Biol. 83, 102703 (2023).
17.
Lindorff-Larsen, K. & Kragelund, B. B. On the potential of machine
learning to examine the relationship between sequence, structure,
dynamics and function of intrinsically disordered proteins. J. Mol.
Biol. 433, 167196 (2021).
18.
Ruff, K. M. & Pappu, R. V. AlphaFold and implications for intrinsically
disordered proteins. J. Mol. Biol. 433, 167208 (2021).
19.
Pietrek, L. M., Stelzl, L. S. & Hummer, G. Structural ensembles of
disordered proteins from hierarchical chain growth and simulation.
Curr. Opin. Struct. Biol. 78, 102501 (2023).
20. Jing, B., Berger, B. & Jaakkola, T. AlphaFold meets flow matching for
generating protein ensembles. Proc. Mach. Learn. Res. 25,
22277–22303 (2024).
21.
He, J., Turzo, S. B. A., Seffernick, J. T., Kim, S. S. & Lindert, S. Pre-
diction of intrinsic disorder using Rosetta ResidueDisorder and
AlphaFold2. J. Phys. Chem. B 126, 8439–8446 (2022).
22. Alderson, T. R., Pritišanac, I., Kolarić, Đ., Moses, A. M. & Forman-Kay,
J. D. Systematic identification of conditionally folded intrinsically
disordered regions by AlphaFold2. Proc. Natl Acad. Sci. USA 120,
e2304302120 (2023).
23. Lazar, T. et al. PED in 2021: a major update of the protein ensemble
database for intrinsically disordered proteins. Nucleic Acids Res.
49, D404–D411 (2021).
24. Bonomi, M., Heller, G. T., Camilloni, C. & Vendruscolo, M. Principles
of protein structural ensemble determination. Curr. Opin. Struct.
Biol. 42, 106–116 (2017).
25. Burley, S. K. et al. RCSB protein data bank (rcsb.org): delivery of
experimentally-determined pdb structures alongside one million
computed structure models of proteins from artificial intelligence/
machine learning. Nucleic Acids Res. 51, D488–D508 (2023).
26. Janson, G., Valdes-Garcia, G., Heo, L. & Feig, M. Direct generation of
protein conformational ensembles via machine learning. Nat.
Commun. 14, 774 (2023).
27.
Wu, K. E. et al. Protein structure generation via folding diffusion. Nat.
Commun. 14, 1059 (2022).
28. Bonomi, M., Camilloni, C., Cavalli, A. & Vendruscolo, M. Metainfer-
ence: a Bayesian inference method for heterogeneous systems. Sci.
Adv. 2, e1501177 (2016).
29. Bottaro, S. & Lindorff-Larsen, K. Biophysical experiments and bio-
molecular simulations: a perfect match? Science 361, 355–360
(2018).
30. Pesce, F. et al. Assessment of models for calculating the hydro-
dynamic radius of intrinsically disordered proteins. Biophys. J. 122,
310–321 (2023).


<!-- doc_04a51f65cf76:p008:b001 | references_candidate | hold -->

31.
Neumann, M. et al. Ubiquitinated TDP-43 in frontotemporal lobar
degeneration and amyotrophic lateral sclerosis. Science 314,
130–133 (2006).
32. Sicorello, A., Różycki, B., Konarev, P. V., Svergun, D. I. & Pastore, A.
Capturing the conformational ensemble of the mixed folded poly-
glutamine protein ataxin-3. Structure 29, 70–81.e5 (2021).
33. Masone, A. et al. A tetracationic porphyrin with dual anti-prion
activity. iScience 26, 107480 (2023).
34. Prusiner, S. B. Prions. Proc. Natl. Acad. Sci. USA 95, 13363–13383 (1998).
35. Newby, F. N. et al. Structure-free validation of residual dipolar
coupling and paramagnetic relaxation enhancement measure-
ments of disordered proteins. Biochemistry 54, 6876–6886 (2015).
36. Zheng, W. et al. Inferring properties of disordered chains from fret
transfer efficiencies. Biophys. J. 114, 367a (2018).
37. Riback, J. A. et al. Commonly used fret fluorophores promote col-
lapse of an otherwise disordered protein. Proc. Natl Acad. Sci. USA
116, 8889–8894 (2019).
38. Da Vela, S. & Svergun, D. I. Methods, development and applications
of small-angle X-ray scattering to characterize biological macro-
molecules in solution. Curr. Res. Struct. Biol. 2, 164–170 (2020).
39. Löhr, T., Kohlhoff, K., Heller, G. T., Camilloni, C. & Vendruscolo, M. A
kinetic ensemble of the Alzheimer’s Aβ peptide. Nat. Comput. Sci. 1,
71–78 (2021).
40. Robustelli, P. et al. Molecular basis of small-molecule binding to α-
synuclein. J. Am. Chem. Soc. 144, 2501–2510 (2022).
41.
Kohlhoff, K. J., Robustelli, P., Cavalli, A., Salvatella, X. & Ven-
druscolo, M. Fast and accurate predictions of protein NMR chemical
shifts from interatomic distances. J. Am. Chem. Soc. 131,
13894–13895 (2009).
42. Robustelli, P., Kohlhoff, K., Cavalli, A. & Vendruscolo, M. Using NMR
chemical shifts as structural restraints in molecular dynamics
simulations of proteins. Structure 18, 923–933 (2010).
43. De Boer, E. M. J. et al. TDP-43 proteinopathies: A new wave of
neurodegenerative diseases. J. Neurol. Neurosurg. Psychiatry 92,
86–95 (2021).
44. Varadi, M. et al. AlphaFold protein structure database: massively
expanding the structural coverage of protein-sequence space with
high-accuracy models. Nucleic Acids Res. 50, D439–D444 (2022).
45. Klein-Seetharaman, J. et al. Long-range interactions within a non-
native protein. Science 295, 1719–1722 (2002).
46. Francis, C. J., Lindorff‐Larsen, K., Best, R. B. & Vendruscolo, M.
Characterization of the residual structure in the unfolded state of
the Δ131Δ fragment of staphylococcal nuclease. Proteins 65,
145–152 (2006).
47. Lindorff-Larsen, K., Trbovic, N., Maragakis, P., Piana, S. & Shaw, D. E.
Structure and dynamics of an unfolded protein examined by mole-
cular dynamics simulation. J. Am. Chem. Soc. 134, 3787–3791 (2012).
48. Camilloni, C. & Vendruscolo, M. Statistical mechanics of the
denatured state of a protein using replica-averaged metadynamics.
J. Am. Chem. Soc. 136, 8982–8991 (2014).
49. Kukic, P. et al. Structural characterization of the early events in the
nucleation–condensation mechanism in a protein folding process.
J. Am. Chem. Soc. 139, 6899–6910 (2017).
50. Brotzakis, Z. F., Zhang, S. & Vendruscolo, M. AlphaFold prediction of
structural ensembles of disordered proteins. bioRxiv 2023.01.
19.524720 (2023).
51.
Steinegger, M. & Söding, J. MMseqs2 enables sensitive protein
sequence searching for the analysis of massive data sets. Nat.
Biotechnol. 35, 1026–1028 (2017).
52. Suzek, B. E. et al. UniRef clusters: a comprehensive and scalable
alternative for improving sequence similarity searches. Bioinfor-
matics 31, 926–932 (2015).
53. Tesei, G. & Lindorff-Larsen, K. Improved predictions of phase
behaviour of intrinsically disordered proteins by tuning the inter-
action range. Open Res. Europe 2, 94 (2022).


## PDF第9页 · article


<!-- doc_04a51f65cf76:p009:b000 | references_candidate | hold -->

54. Tesei, G. et al. Conformational ensembles of the human intrinsically
disordered proteome. Nature 626, 897–904 (2024).
55. Eastman, P. et al. OpenMM 7: rapid development of high perfor-
mance algorithms for molecular dynamics. PLoS Comput. Biol. 13,
e1005659 (2017).
56. Tribello, G. A., Bonomi, M., Branduardi, D., Camilloni, C. & Bussi, G.
Plumed 2: new feathers for an old bird. Comp. Phys. Commun. 185,
604–613 (2014).
57. Rotkiewicz, P. & Skolnick, J. Fast procedure for reconstruction of
full‐atom protein models from reduced representations. J. Comput.
Chem. 29, 1460–1465 (2008).
58. Pronk, S. et al. Gromacs 4.5: A high-throughput and highly parallel
open source molecular simulation toolkit. Bioinformatics 29,
845–854 (2013).
59. Pfaendtner, J. & Bonomi, M. Efficient sampling of high-dimensional
free-energy landscapes with parallel bias metadynamics. J. Chem.
Theory Comput. 11, 5062–5067 (2015).
60. Löhr, T., Camilloni, C., Bonomi, M. & Vendruscolo, M. A practical
guide to the simultaneous determination of protein structure and
dynamics using metainference. Methods Mol Biol. 2022, 313–340
(2019).
61.
Faidon Brotzakis, Z. et al. Determination of the structure and
dynamics of the fuzzy coat of an amyloid fibril of iapp using cryo-
electron microscopy. Biochemistry 62, 2407–2416 (2023).
62. Wright, G. S. et al. Purification and structural characterization of
aggregation-prone human TDP-43 involved in neurodegenerative
diseases. iScience 23, 101159 (2020).
63. Askarian, F. et al. The lytic polysaccharide monooxygenase cbpd
promotes pseudomonas aeruginosa virulence in systemic infec-
tion. Nat. Commun. 12, 1230 (2021).
64. Elena-Real, C. A. et al. The structure of pathogenic huntingtin exon 1
defines the bases of its aggregation propensity. Nat. Stuct. Mol. Biol.
30, 309–320 (2023).
65. Stojanovski, B. M., Pelc, L. A., Zuo, X. & Di Cera, E. Zymogen and
activated protein c have similar structural architecture. J. Biol.
Chem. 295, 15236–15244 (2020).
66. Tribello, G. A. et al. PLUMED tutorials: A collaborative, community-
driven learning ecosystem. arXiv:2412.03595 (2024).


<!-- doc_04a51f65cf76:p009:b001 | back_matter_candidate | hold -->

Acknowledgements
We would like to acknowledge funding from UKRI (10059436 and
10061100). Z.F.B. would like to acknowledge funding from the Horizon
Europe Programme under the Widening Participation & Spreading
Excellence component (call Twinning HORIZON-WIDERA-2022-
TALENTS-01-01–ERA Chairs), Project “Boost4Bio” (Grant Agreement No.


<!-- doc_04a51f65cf76:p009:b002 | back_matter_candidate | hold -->

101087471), and the Bodossaki Foundation postdoctoral research
fellowship.


<!-- doc_04a51f65cf76:p009:b003 | back_matter_candidate | hold -->

Author contributions
Z.F.B., S.Z., and M.V. conceived the project. Z.F.B, S.Z., and M.H.M.
performed experiments. All authors analyzed data and wrote the article.


<!-- doc_04a51f65cf76:p009:b004 | back_matter_candidate | hold -->

Competing interests
The authors declare no competing interests.


<!-- doc_04a51f65cf76:p009:b005 | back_matter_candidate | hold -->

Additional information
Supplementary information The online version contains
supplementary material available at
https://doi.org/10.1038/s41467-025-56572-9.


<!-- doc_04a51f65cf76:p009:b006 | back_matter_candidate | hold -->

Correspondence and requests for materials should be addressed to
Michele Vendruscolo.


<!-- doc_04a51f65cf76:p009:b007 | back_matter_candidate | hold -->

Peer review information Nature Communications thanks the anon-
ymous reviewers for their contribution to the peer review of this work. A
peer review file is available.


<!-- doc_04a51f65cf76:p009:b008 | back_matter_candidate | hold -->

Reprints and permissions information is available at
http://www.nature.com/reprints


<!-- doc_04a51f65cf76:p009:b009 | back_matter_candidate | hold -->

Publisher’s note Springer Nature remains neutral with regard to jur-
isdictional claims in published maps and institutional affiliations.


<!-- doc_04a51f65cf76:p009:b010 | back_matter_candidate | hold -->

Open Access This article is licensed under a Creative Commons
Attribution 4.0 International License, which permits use, sharing,
adaptation, distribution and reproduction in any medium or format, as
long as you give appropriate credit to the original author(s) and the
source, provide a link to the Creative Commons licence, and indicate if
changes were made. The images or other third party material in this
article are included in the article’s Creative Commons licence, unless
indicated otherwise in a credit line to the material. If material is not
included in the article’s Creative Commons licence and your intended
use is not permitted by statutory regulation or exceeds the permitted
use, you will need to obtain permission directly from the copyright
holder. To view a copy of this licence, visit http://creativecommons.org/
licenses/by/4.0/.


<!-- doc_04a51f65cf76:p009:b011 | back_matter_candidate | hold -->

© The Author(s) 2025
