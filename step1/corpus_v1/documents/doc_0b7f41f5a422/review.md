# doc_0b7f41f5a422

> 自动解析稿；未完成领域专家审核。PDF页序从1开始，文本块不是Step 2检索切块。


## PDF第1页 · article


<!-- doc_0b7f41f5a422:p001:b000 | body_candidate | candidate_not_approved -->

Article
https://doi.org/10.1038/s41467-024-50647-9
Rescaling protein-protein interactions
improves Martini 3 for flexible proteins in
solution


<!-- doc_0b7f41f5a422:p001:b001 | body_candidate | candidate_not_approved -->

F. Emil Thomasen
1,4
, Tórur Skaalum1,4, Ashutosh Kumar
2,3,
Sriraksha Srinivasan2, Stefano Vanni
2,3
& Kresten Lindorff-Larsen
1


<!-- doc_0b7f41f5a422:p001:b005 | body_candidate | candidate_not_approved -->

Received: 29 May 2023


<!-- doc_0b7f41f5a422:p001:b006 | body_candidate | candidate_not_approved -->

Accepted: 15 July 2024


<!-- doc_0b7f41f5a422:p001:b002 | body_candidate | candidate_not_approved -->

Multidomain proteins with flexible linkers and disordered regions play
important roles in many cellular processes, but characterizing their con-
formational ensembles is difficult. We have previously shown that the coarse-
grained model, Martini 3, produces too compact ensembles in solution, that
may in part be remedied by strengthening protein–water interactions. Here,
we show that decreasing the strength of protein–protein interactions leads to
improved agreement with experimental data on a wide set of systems. We
show that the ‘symmetry’ between rescaling protein–water and
protein–protein interactions breaks down when studying interactions with or
within membranes; rescaling protein-protein interactions better preserves the
binding specificity of proteins with lipid membranes, whereas rescaling
protein-water interactions preserves oligomerization of transmembrane heli-
ces. We conclude that decreasing the strength of protein–protein interactions
improves the accuracy of Martini 3 for IDPs and multidomain proteins, both in
solution and in the presence of a lipid membrane.


<!-- doc_0b7f41f5a422:p001:b007 | body_candidate | candidate_not_approved -->

Check for updates


<!-- doc_0b7f41f5a422:p001:b003 | body_candidate | candidate_not_approved -->

Intrinsically disordered proteins (IDPs), folded proteins with long
disordered tails, and multidomain proteins with folded domains con-
nected by flexible linkers, are characterized by their high level of
conformational dynamics. Molecular dynamics (MD) simulations pro-
vide a valuable tool for studying IDPs and multidomain proteins, as
they can be used to determine full conformational ensembles at
atomic resolution1. However, there are two central challenges that
must be overcome for MD simulations to provide a useful description
of such systems: the force field describing all the bonded and non-
bonded interactions between atoms in the system must be sufficiently
accurate and the conformational space of the protein must be suffi-
ciently sampled2.
One way to address the challenge of sufficient sampling is to use
coarse-grained (CG) MD simulations in which groups of atoms are
represented as single beads3. Martini is a widely used CG model in


<!-- doc_0b7f41f5a422:p001:b004 | body_candidate | candidate_not_approved -->

which 2–4 non-hydrogen atoms are represented by a single bead4,5. An
attractive aspect of Martini is its modular structure and high degree of
transferability, which allows the simulation of complex systems con-
taining several different classes of biomolecules. The current version
of Martini, Martini 3, shows improvements over previous versions in
areas such as molecular packing, transmembrane helix interactions,
protein aggregation, and DNA base pairing6.
We have previously shown that Martini 3 simulations of IDPs
produce overly compact conformational ensembles, resulting in poor
agreement with small-angle X-ray scattering (SAXS) and paramagnetic
relaxation enhancement (PRE) experiments7. Using an approach
inspired by previous work on assessing and rebalancing non-bonded
interactions in Martini8–17 and atomistic force fields18, we found that
agreement with SAXS and PRE data could be significantly improved by
uniformly increasing the strength of non-bonded Lennard-Jones


<!-- doc_0b7f41f5a422:p001:b008 | body_candidate | candidate_not_approved -->

1Linderstrøm-Lang Centre for Protein Science, Department of Biology, University of Copenhagen, DK-2200 Copenhagen N, Denmark. 2Department of Biology,
University of Fribourg, Fribourg, Switzerland. 3Swiss National Center for Competence in Research (NCCR) Bio-inspired Materials, University of Fribourg,
Chemin des Verdiers 4, CH-1700 Fribourg, Switzerland. 4These authors contributed equally: F. Emil Thomasen, Tórur Skaalum.


<!-- doc_0b7f41f5a422:p001:b009 | body_candidate | candidate_not_approved -->

e-mail: fe.thomasen@bio.ku.dk; stefano.vanni@unifr.ch; lindorff@bio.ku.dk


## PDF第2页 · article


<!-- doc_0b7f41f5a422:p002:b000 | body_candidate | candidate_not_approved -->

interactions between protein and water beads by ~ 10%7. This was also
shown to be the case for three multidomain proteins, hnRNPA1, his-
SUMO-hnRNPA1, and TIA1; however, due to the small sample size and
the similarity between these three proteins, it remains an open ques-
tion whether the approach generalizes to other multidomain proteins.
Our previous work was concerned with the properties of proteins
in aqueous solution in the absence of other classes of biomolecules.
Intuitively, increasing the strength of protein-water interactions
should affect the affinity between proteins and other biomolecules. As
a prototypical example, one would expect that increasing protein-
water interactions would decrease the affinity of proteins for lipid
membranes, since the interaction is tuned by the relative affinity of
proteins for water versus the membrane environment. The extent
to
which
our
previously
described
force
field
modification
affects protein-membrane interactions, however, remains unclear.
There is increasing evidence that IDPs and intrinsically disordered
regions
(IDRs)
play
important
physiological
roles
at
lipid
membranes19–23, and so it is important to better understand how force
field changes that improve the description of IDPs in solution affect
their interactions with membranes. In this context, it is important to
note that unmodified Martini 3 has been quite successful at reprodu-
cing the specific membrane interactions for peripheral membrane
proteins, as we have previously shown24,25.
For previous versions of Martini, problems with overestimated
protein-protein interactions have been corrected either by increasing
the strength of interactions between protein and water beads10,11,13,17 or
by decreasing the strength of interactions between protein beads8,9,14.
We hypothesize that for proteins in solution, the two force field cor-
rections likely have similar effects, simply rebalancing the relative
energies associated with hydration versus self-interaction. However, in
the case of mixed systems, for example with proteins, water, and
membranes, we might expect clearer differences between these
approaches. For example, decreasing the strength of protein-protein
interactions may better retain the affinity between proteins and other
molecules as originally parameterized, while increased protein-water
interactions may lower this affinity (Fig. 1). It remains an open question
whether specificity in protein-membrane interactions is retained when
protein-water interactions are increased, and whether rescaling
protein-protein interactions provides equivalent or improved agree-
ment with experimental observations, both in comparison with
unmodified Martini 3 and Martini 3 with rescaled protein-water inter-
actions. We note that Martini 3 has already been shown to provide
good agreement with free energies of dimerization for transmembrane
proteins6, so the major focus of this work is to rebalance the interac-
tions of proteins in solution to improve the agreement with
experiments.
Here, we expand upon our previous work to address these ques-
tions. First, we have expanded the set of multidomain proteins to


<!-- doc_0b7f41f5a422:p002:b001 | body_candidate | candidate_not_approved -->

include 15 proteins for which SAXS data have previously been collected
(Fig. 2). Using this five-times larger set of proteins, we show that, as was
the case for IDPs, increasing the strength of protein-water interactions
by 10% improves the agreement with SAXS data. We further show that
decreasing the strength of non-bonded interactions between protein
beads by 12% leads to a comparable improvement in agreement with
SAXS and PRE data for IDPs and multidomain proteins in solution,
while better preserving the specificity of protein-membrane interac-
tions for peripheral membrane proteins. In contrast, we find that
rescaling protein-protein interactions decreases the propensity of
transmembrane helices to dimerize, whereas this propensity is mostly
unchanged when rescaling protein-water interactions.


<!-- doc_0b7f41f5a422:p002:b002 | body_candidate | candidate_not_approved -->

Results
Analysis of an expanded set of multidomain proteins
Previously, we tested Martini 3 using a set of three multidomain pro-
teins, TIA1, hnRNPA1, and hisSUMO-hnRNPA1, for which SAXS data
have been measured17,26. Given the similarity of the three proteins (all
three are RNA-binding proteins, and two of them differ only by a his-
SUMO-tag), we wished to expand the set of proteins with mixed
regions of order and disorder to include a wider range of sizes and
domain architectures. We searched the literature for such proteins
with reported SAXS data and identified 12 proteins that we added to
our set (Fig. 2): the tri-helix bundle of the m-domain and the C2 domain
of myosin-binding protein C (MyBP-CMTHB-C2)27; the C5, C6, and C7
domains of myosin-binding protein C (MyBP-CC5-C6-C7)28; linear di-, tri-,
and tetraubiquitin (Ubq2, Ubq3, Ubq4)29; the two fluorescent proteins
mTurquoise2 and mNeonGreen connected by a linker region with the
insertion of 0, 8, 16, 24, 32, or 48 GS repeats (mTurq-GSX-mNeon)30;
and Galectin-3 (Gal-3)31. Apart from Gal-3, these proteins all contain at
least two distinct folded domains, connected by linkers of different
lengths and composition; three proteins (Gal-3, hnRNPA1, and his-
SUMO-hnRNPA1) also contain an IDR attached to a folded domain.
Collectively, we will refer to this set as multidomain proteins, though
we note that Gal-3 only contains a single folded domain.
We have previously shown that Martini 3 produces conforma-
tionalensembles that are more compact than found experimentally for
a set of 12 IDPs and for the three multidomain proteins TIA1, hnRNPA1,
and hisSUMO-hnRNPA1, and that rescaling ϵ in the Lennard-Jones
potential between all protein and water beads by a factor λPW = 1.10
resulted in more expanded ensembles that substantially improved the
agreement with SAXS data7. Using our much larger set of multidomain
proteins, we examined whether Martini 3 generally produces too
compact conformational ensembles of multidomain proteins, and
whether our modified force field with rescaled protein-water interac-
tions would generalize to the expanded set of proteins. We ran Martini
3 simulations of the 12 new multidomain proteins with unmodified
Martini 3 and with λPW = 1.10 and calculated SAXS intensities from


<!-- doc_0b7f41f5a422:p002:b005 | body_candidate | candidate_not_approved -->

Protein-water interactions


<!-- doc_0b7f41f5a422:p002:b011 | body_candidate | candidate_not_approved -->

Unmodified Martini 3


<!-- doc_0b7f41f5a422:p002:b008 | body_candidate | candidate_not_approved -->

Protein-protein interactions


<!-- doc_0b7f41f5a422:p002:b004 | body_candidate | candidate_not_approved -->

Solution


<!-- doc_0b7f41f5a422:p002:b010 | body_candidate | candidate_not_approved -->

Solution


<!-- doc_0b7f41f5a422:p002:b007 | body_candidate | candidate_not_approved -->

Solution


<!-- doc_0b7f41f5a422:p002:b003 | body_candidate | candidate_not_approved -->

Membrane


<!-- doc_0b7f41f5a422:p002:b009 | body_candidate | candidate_not_approved -->

Membrane


<!-- doc_0b7f41f5a422:p002:b006 | body_candidate | candidate_not_approved -->

Membrane


<!-- doc_0b7f41f5a422:p002:b013 | body_candidate | candidate_not_approved -->

Multidomain proteins and IDPs expand
Improved agreement with SAXS and PREs
Lowered affinity for membranes


<!-- doc_0b7f41f5a422:p002:b012 | body_candidate | candidate_not_approved -->

Multidomain proteins and IDPs too compact
Poor agreement with SAXS and PREs
Proteins bind specifically to membrane


<!-- doc_0b7f41f5a422:p002:b015 | caption_candidate | candidate_not_approved -->

Fig. 1 | Expected effects of proposed force field modifications. Schematic over-
view showing the expected effects of rescaling protein-water and protein-protein
interactions in Martini 3. Overestimated compactness of soluble IDPs and


<!-- doc_0b7f41f5a422:p002:b014 | body_candidate | candidate_not_approved -->

Multidomain proteins and IDPs expand
Improved agreement with SAXS and PREs
Retained affinity for membranes


<!-- doc_0b7f41f5a422:p002:b016 | body_candidate | candidate_not_approved -->

multidomain proteins and specific membrane interactions for peripheral mem-
brane proteins have previously been reported7,24.


## PDF第3页 · article


<!-- doc_0b7f41f5a422:p003:b007 | body_candidate | candidate_not_approved -->

mTurq-GS₈-mNeon


<!-- doc_0b7f41f5a422:p003:b004 | body_candidate | candidate_not_approved -->

TIA1


<!-- doc_0b7f41f5a422:p003:b018 | body_candidate | candidate_not_approved -->

MyBP-C (MTHB-C2)


<!-- doc_0b7f41f5a422:p003:b010 | body_candidate | candidate_not_approved -->

mTurq-GS₃₂-mNeon


<!-- doc_0b7f41f5a422:p003:b013 | body_candidate | candidate_not_approved -->

Ubq₃


<!-- doc_0b7f41f5a422:p003:b008 | body_candidate | candidate_not_approved -->

mTurq-GS₁₆-mNeon


<!-- doc_0b7f41f5a422:p003:b005 | body_candidate | candidate_not_approved -->

Gal-3


<!-- doc_0b7f41f5a422:p003:b016 | body_candidate | candidate_not_approved -->

hnRNPA1


<!-- doc_0b7f41f5a422:p003:b011 | body_candidate | candidate_not_approved -->

mTurq-GS₄₈-mNeon


<!-- doc_0b7f41f5a422:p003:b014 | body_candidate | candidate_not_approved -->

Ubq₄


<!-- doc_0b7f41f5a422:p003:b009 | body_candidate | candidate_not_approved -->

mTurq-GS₂₄-mNeon


<!-- doc_0b7f41f5a422:p003:b006 | body_candidate | candidate_not_approved -->

mTurq-mNeon


<!-- doc_0b7f41f5a422:p003:b017 | body_candidate | candidate_not_approved -->

hisSUMO-hnRNPA1


<!-- doc_0b7f41f5a422:p003:b015 | body_candidate | candidate_not_approved -->

MyBP-C (C5-C6-C7)


<!-- doc_0b7f41f5a422:p003:b012 | body_candidate | candidate_not_approved -->

Ubq₂


<!-- doc_0b7f41f5a422:p003:b019 | caption_candidate | candidate_not_approved -->

Fig. 2 | Starting structures for simulations of multidomain proteins. Starting structures of multidomain proteins used for Martini simulations. See the Methods section
for a description of the source of the structures and how they were assembled.


<!-- doc_0b7f41f5a422:p003:b000 | body_candidate | candidate_not_approved -->

the
simulations.
We
found
that,
on
average
across
the
15
proteins, increasing the strength of protein-water interactions by
λPW = 1.10 substantially improved the direct agreement with the
experimental SAXS data, as quantified by the reduced χ2, χ2
r (Fig. 3). For
only one of the 15 proteins, MyBP-CMTHB-C2, the modified force field
gave rise to reduced agreement with the SAXS data. This result shows
that our previously proposed modification of protein-water interac-
tions in Martini 3, which was optimized to improve the global dimen-
sions of IDPs, also provides a general improvement in the global
dimensions of multidomain proteins.


<!-- doc_0b7f41f5a422:p003:b001 | body_candidate | candidate_not_approved -->

Rescaling protein-protein interactions
Inspired by previous work on earlier versions of the Martini force
field8,9,14, we next examined whether rescaling protein-protein
interactions instead of protein-water interactions would provide a
similar or further improvement in the agreement with the experi-
mental data. To do so, we ran Martini 3 simulations for the set of 12
IDPs with SAXS data available that we had studied previously7 and
the new set of 15 multidomain proteins. In these simulations, we
rescaled ϵ in the Lennard-Jones potential between all protein beads
by a factor λPP. We scanned different values of this parameter, and
found λPP = 0.88 to provide the best agreement with experiments
(Supplementary Fig. 1). We found that this level of rescaling protein-
protein interactions (λPP = 0.88) provides a comparable improve-
ment in the agreement with the experimental data as rescaling
protein-water interactions by λPW = 1.10 for both multidomain pro-
teins (Fig. 3) and IDPs (Fig. 4).
To further test the effect of rescaling protein-protein interactions
by λPP = 0.88 and compare with the approach of rescaling protein-
water interactions, we ran simulations of five IDPs with intramolecular
PRE data available: the LCD of hnRNPA232, the LCD of FUS33, α-
synuclein34, full-length tau (hTau40)35, and osteopontin (OPN)36, and
calculated PRE data from the simulations (Fig. 4e). Again, λPP = 0.88
provided a comparable level of agreement with the PRE data as we
previously found using λPW = 1.107. Specifically, the agreement with the
PRE data improved for all proteins except the hnRNPA2 LCD (Fig. 4e).
To further characterize the symmetry between rescaling protein-
water and protein-protein interactions, we compared the ensembles
produced with the two rescaling approaches, and with unmodified
Martini 3, using the distribution of Rg (Supplementary Fig. 2-3) and a
principal component analysis (PCA) based on the pairwise distances
between backbone beads (Supplementary Fig. 4-5 and Supplementary


<!-- doc_0b7f41f5a422:p003:b002 | caption_candidate | candidate_not_approved -->

Table 1-2). This analysis confirmed that the two rescaling approaches
produce ensembles which are highly similar to each other in com-
parison with unmodified Martini 3. We conclude that decreasing the
strength of protein-protein interactions by λPP = 0.88 provides an
equally good alternative to rescaling protein-water interactions for
IDPs and multidomain proteins in solution.


<!-- doc_0b7f41f5a422:p003:b003 | body_candidate | candidate_not_approved -->

Protein self-association in solution
The observation that multidomain proteins in solution are too
compact in Martini 3 simulations suggests that interactions between
folded protein domains may be overestimated, at least at the high
effective concentration within a single chain. To explore this further,
we examined the effect of rescaling protein-protein interactions on
the interactions between folded proteins in trans. To this aim, we ran
MD simulations of two protein systems that should undergo tran-
sient homodimerization, ubiquitin and villin HP36, which we also
used in our previous work7. Ubiquitin self-associates with a Kd of
4.9 ± 0.3 mM based on NMR chemical shift perturbations37 and villin
HP36 self-associates with a Kd > 1.5 mM based on NMR diffusion
measurements38. We ran MD simulations of two copies of the pro-
teins with λPP = 0.88 and calculated the fraction of the time that the
proteins were bound (Fig. 5a). For both proteins λPP = 0.88 resulted in
decreased self-association, and again we found that λPP = 0.88 gave
comparable results to our previously published simulations with
λPW = 1.107. Comparing the simulations with the expected fraction
bound based on the experimentally determined Kd values, we found
that ubiquitin self-association is likely slightly overestimated with
unmodified Martini 3 and slightly underestimated with λPW = 1.10 and
λPP = 0.88. For villin HP36, all three force fields gave rise to a fraction
bound within the expected range. While the overestimated com-
paction of multidomain proteins suggest that interactions between
folded domains may be too strong in Martini 3, our results on the self-
association of ubiquitin and villin HP36 do not provide a clear indi-
cation that this is the case.
To further investigate the effect of rescaling protein-protein
interactions on protein self-association, we performed simulations of
four IDP systems, which we also used in our previous work7. Specifi-
cally, we ran simulations with λPP = 0.88 of two copies of α-synuclein,
hTau40, or p15PAF, which should not self-associate under the given
conditions based on PRE34,35 or size-exclusion chromatography-multi-
angle laser-light scattering (SEC-MALLS) data39, as well as two copies of
the FUS LCD, which should transiently interact under the given


## PDF第4页 · article


<!-- doc_0b7f41f5a422:p004:b003 | caption_candidate | candidate_not_approved -->

Fig. 3 | Agreement between simulations and SAXS data for multidomain pro-
teins. Mean radii of gyration (Rg) calculated from simulations plotted against Rg
determined from Guinier fits to SAXS data for (a) simulations with unmodified
Martini 3, (b) simulations with protein-water interactions in Martini 3 rescaled by
λPW = 1.10, and (c) simulations with protein-protein interactions in Martini 3
rescaled by λPP = 0.88. Error bars on the experimental Rg-values were determined
using Atsas AUTORG and represent a fitting error from the Guinier fit plus a stan-
dard deviation over possible selections of the Guinier region. The diagonal is shown
as a dashed line and a linear fit with intercept 0 weighted by experimental errors is
shown as a solid line. Pearson correlation coefficients (rP) with standard error of the
mean from bootstrapping with 9999 resamples are shown on the plots. d Reduced


<!-- doc_0b7f41f5a422:p004:b000 | body_candidate | candidate_not_approved -->

conditions based on PRE data33. We then calculated the fraction of time
that the proteins were bound in the simulations (Fig. 5a). Again
λPP = 0.88 gave comparable results to our previously published simu-
lations with λPW = 1.10. The results show that unmodified Martini 3
overestimates the self-association of IDPs, and that both rescaling
approaches result in lowered self-association and therefore better
agreement with experiments. However, none of the force fields give
rise to a clear distinction between the FUS LCD and the three IDPs
which should not self-associate, suggesting that Martini 3 does not
properly capture specificity in IDP-IDP interactions.
To investigate further how well specific interactions between
copies of the FUS LCD were captured, we calculated intermolecular
PRE data from our simulations for direct comparison with the experi-
mental PRE data33 (Fig. 5b-c). Simulations with λPP = 0.88 and λPW = 1.10
produce similar PREs when calculated with the spin-labels at residue 16
and residue 142, but we observed some discrepancy between the two
force fields for PREs calculated with the spin-label at residue 86. These
differences could be due to a true difference between the force fields,
but may also be due to lack of convergence on the protein-protein
contacts, as the bound state is not very populated in the simulations.
Both λPP = 0.88 and λPW = 1.10 show slight improvement over unmo-
dified Martini 3 based on the χ2
r to the experimental PRE data, but none
of the force fields fully capture the variation in interactions across the
sequence. For example, interactions with the N-terminal region seem
to be underestimated with the rescaled force fields based on the PRE
data with the spin-label at residue 16, while the interactions with the


<!-- doc_0b7f41f5a422:p004:b004 | body_candidate | candidate_not_approved -->

χ2 to experimental SAXS intensities given by SAXS intensities calculated from
unmodified Martini 3 simulations (blue) and Martini 3 simulations with protein-
water interactions rescaled by λPW = 1.10 (orange) or protein-protein interactions
rescaled by λPP = 0.88 (green). Mean and standard error of the mean over all 15
proteins are shown on the plot. Note the logarithmic scale for χ2
r . e Representative
conformation of TIA1 with an Rg corresponding to the average Rg in (blue) simu-
lations with unmodified Martini 3, (orange) simulations with protein-water inter-
actions in Martini 3 rescaled by λPW = 1.10, and (green) simulations with protein-
protein interactions in Martini 3 rescaled by λPP = 0.88. Simulations of hnRNPA1,
hisSUMO-hnRNPA1 and TIA1 with λPW = 1.10 were taken from Thomasen et al.7.
Source data are provided as a Source Data file.


<!-- doc_0b7f41f5a422:p004:b001 | body_candidate | candidate_not_approved -->

central region seem to be overestimated with the unmodified force
field based on the PRE data with the spin-label at residue 86. The
interpretation of the results is complicated by the fact that the rota-
tional correlation time, τc, providing the best fit to the experimental
data is lower for the unmodified force field (1 ns), than for λPW = 1.10
(8 ns) and λPP = 0.88 (9 ns), suggesting that the fit of τc is absorbing
some of the true difference between the force fields. Overall, the
comparison with intermolecular PRE data for the FUS LCD is consistent
with an improvement in the overall strength of IDP-IDP interactions,
but a remaining lack of interaction specificity with the rescaled force
fields. The results also show that rescaling protein-protein interactions
gives as good or better agreement with the intermolecular PRE data
when compared with our previous approach of rescaling protein-water
interactions.


<!-- doc_0b7f41f5a422:p004:b002 | body_candidate | candidate_not_approved -->

Rescaling protein-water interactions for backbone beads only
While the overall agreement with SAXS experiments was improved for
almost all proteins when rescaling protein-protein or protein-water
interactions, some proteins were still too expanded or compact with
respect to the experimental Rg, suggesting that some sequence-
specific effects on compaction were not fully captured. We reasoned
that sequence-specific effects on the ensemble properties would
possibly be better captured if we rescaled only the interactions
between the protein backbone and water; this approach could lead to
the desired expansion of the proteins while retaining the interactions
of the amino acid side chains as originally parameterized. We therefore


## PDF第5页 · article


<!-- doc_0b7f41f5a422:p005:b002 | caption_candidate | candidate_not_approved -->

Fig. 4 | Agreement between simulations and SAXS or PRE data for IDPs. Mean
radii of gyration (Rg) calculated from simulations plotted against Rg determined
from Guinier fits to SAXS data for (a) simulations with unmodified Martini 3, (b)
simulations with protein-water interactions in Martini 3 rescaled by λPW = 1.10, and
(c) simulations with protein-protein interactions in Martini 3 rescaled by λPP = 0.88.
Error bars on the experimental Rg-values were determined using Atsas AUTORG
and represent a fitting error from the Guinier fit plus a standard deviation over
possible selections of the Guinier region. The diagonal is shown as a dashed line and
a linear fit with intercept 0 weighted by experimental errors is shown as a solid line.
Pearson correlation coefficients (rP) with standard error of the mean from boot-
strapping with 9999 resamples are shown on the plots. d Reduced χ2 to experi-
mental SAXS intensities given by SAXS intensities calculated from unmodified
Martini 3 simulations (blue) and Martini 3 simulations with protein-water


<!-- doc_0b7f41f5a422:p005:b000 | body_candidate | candidate_not_approved -->

performed simulations of our set of IDPs and multidomain proteins in
which we rescaled ϵ in the Lennard-Jones potential between all protein
backbone and water beads by a factor λPW-BB, scanning different values
of this parameter, and found λPW-BB = 1.22 to provide the best agree-
ment with experiments (Supplementary Fig. 1). However, the simula-
tions of the IDPs and multidomain proteins with λPW-BB = 1.22 showed
similar agreement with experiments as when rescaling all protein-
water
interactions
or
protein-protein
interactions
(Supplemen-
tary Fig. 6–7).
We also compared the ensembles produced with λPW-BB = 1.22 to
the other force fields using Rg distributions (Supplementary Fig. 2-3)
and analyses of the pairwise distances between backbone beads
(Supplementary Fig. 4-5 and Supplementary Table 1-2). The results
show that ensembles produced with λPW-BB = 1.22, λPW = 1.10, and
λPP = 0.88 have a comparable level of similarity to unmodified Martini
3. The ensembles produced with λPW = 1.10 and λPP = 0.88 are slightly
more similar to each other than to λPW-BB = 1.22, possibly due to the
rebalancing of backbone versus side chain interactions in the
λPW-BB = 1.22 force field. Given that rescaling of only protein backbone-
water interactions did not show any substantial improvement in the
agreement with the experimental data or higher similarity to unmo-
dified Martini 3 with respect to the previous approaches, and that the
strong interactions between the protein backbone and water may have
undesirable effects on the behaviour of the hydration shell, we decided
not to pursue this approach further.


<!-- doc_0b7f41f5a422:p005:b003 | body_candidate | candidate_not_approved -->

interactions rescaled by λPW = 1.10 (orange) or protein-protein interactions rescaled
by λPP = 0.88 (green). Mean and standard error of the mean over all 12 proteins are
shown on the plot. Note the logarithmic scale for χ2
r . e Reduced χ2 to experimental
PRE NMR data given by unmodified Martini 3 simulations (blue) and Martini
3 simulations with protein-water interactions rescaled by λPW = 1.10 (orange) or
protein-protein interactions rescaled by λPP = 0.88 (green). Note the logarithmic
scale for χ2
r . f Representative conformation of TauK25 with an Rg corresponding to
the average Rg in (blue) simulations with unmodified Martini 3, (orange) simula-
tions with protein-water interactions in Martini 3 rescaled by λPW = 1.10, and (green)
simulations with protein-protein interactions in Martini 3 rescaled by λPP = 0.88. All
simulations with λPW=1.10 were taken from Thomasen et al.7. Source data are pro-
vided as a Source Data file.


<!-- doc_0b7f41f5a422:p005:b001 | body_candidate | candidate_not_approved -->

Amino acid side chain analogues
We wished to further investigate the symmetry between rescaling
protein-water and protein-protein interactions using simulations of
oil/water partitioning, as this was a central approach in the original
parameterization of non-bonded interactions in Martini. Inspired by
the initial parameterization of Martini proteins, we performed simu-
lations of the cyclohexane/water partitioning of amino acid side chain
analogues5. As rescaling protein-protein interactions should not sub-
stantially affect the interactions of amino acids with water or cyclo-
hexane, we ran a single set of simulations to represent both
unmodified Martini 3 and λPP = 0.88, as well as a set of simulations with
protein-water interactions rescaled by λPW = 1.10. We calculated the
transfer free energy from cyclohexane to water, ΔGCHEX-W, from our
simulations and compared them with experimentally determined
ΔGCHEX-W-values (Supplementary Fig. 8-9)5,40. The results show that
rescaling protein-water interactions by λPW = 1.10 slightly increases
partitioning to the water phase, as would be expected, but the effect is
small when compared with the overall discrepancy between simulation
and experiment. The two rescaling approaches also provide compar-
able Pearson correlations with the experimental ΔGCHEX-W-values
(rPearson = 0.92 ± 0.04 and rPearson = 0.94 ± 0.03 for λPP = 0.88 and
λPW = 1.10 respectively). We conclude that the results from the oil/
water partitioning simulations do not clearly favour one rescaling
approach over the other. However, the results illustrate thatchanges in
the non-bonded interactions which have a very modest effect on small


## PDF第6页 · article


<!-- doc_0b7f41f5a422:p006:b003 | caption_candidate | candidate_not_approved -->

Fig. 5 | Protein self-association in solution. a Fraction bound calculated from MD
simulations of two copies of the folded proteins ubiquitin and villin HP36, and two
copies of the IDPs α-synuclein, p15PAF, hTau40, and FUS LCD, with unmodified
Martini 3 (blue), Martini 3 with protein-water interactions rescaled by λPW = 1.10
(orange) (taken from Thomasen et al.7), and Martini 3 with protein-protein inter-
actions rescaled by λPP = 0.88 (green). Box plots show the results of 10 replica
simulations. The bound fraction in agreement with Kd = 4.9 mM for ubiquitin self-
association is shown as a dashed line37. The bound fraction in agreement with
Kd > 1.5 mM for villin HP36 self-association is shown as a shaded gray area38. α-
synuclein, p15PAF, and hTau40 should not self-associate under the given condi-
tions based on PRE34,35 or SEC-MALLS39 data, while FUS LCD should transiently self-


<!-- doc_0b7f41f5a422:p006:b000 | body_candidate | candidate_not_approved -->

molecule partitioning may have a much larger effect on protein-
protein interactions and the ensemble properties of flexible proteins,
highlighting the importance of a direct comparison with experiments
that report on protein structure.
Simulations of the dimerization of side chain analogues have
previously been used to shed light on similarities and differences
across force fields41. We therefore also performed simulations of the
self-association of Phe-Phe, Tyr-Phe, Tyr-Tyr, Lys-Asp, and Arg-Asp side
chain analogues. Here λPP = 0.88 and λPW = 1.10 both result in a
small decrease in self-association when compared with unmodified
Martini 3 (Supplementary Fig. 10). The two rescaling approaches also
give comparable free energy profiles along the center-of-mass (COM)
distance, despite the fact that λPP = 0.88 results in a rebalancing of the
Coulomb and Lennard-Jones potentials in the Lys-Asp and Arg-Asp
interactions. Comparing with experimentally measured affinities
shows that Martini 3 correctly ranks Arg-Asp interactions as stronger
than Lys-Asp, and this behaviour is preserved with both λPP = 0.88 and
λPW = 1.1042. The ranking of Tyr-Tyr, Tyr-Phe, and Phe-Phe is consistent
with previous analyses of Martini41 and show Phe-Phe to be the stron-
gest in all three versions of Martini 3. In contrast, previous analyses of
experimental data on IDPs suggest that Tyr-Tyr interactions should be
stronger than Tyr-Phe and Phe-Phe43,44, and measurements of vapour


<!-- doc_0b7f41f5a422:p006:b004 | body_candidate | candidate_not_approved -->

associate based on PRE data33. Boxplots show the first quartile, median, and third
quartile; whiskers extend from the box to the farthest data point lying within
1.5 times the inter-quartile range from the box, and points outside the whiskers are
shown individually. b Interchain PREs calculated from the simulations of two copies
of FUS LCD from panel a and comparison with experimental PREs (black)33. PREs are
shown for the three spin-label sites at residues 16, 86, and 142 marked with dashed
black lines. The rotational correlation time, τc, was selected individually for each λ
to minimize χ2
r . Error bars represent the standard error of the mean over 10 replica
simulations. c χ2
r between calculated and experimental PRE data for two copies of
FUS LCD shown in panel (b). Source data are provided as a Source Data file.


<!-- doc_0b7f41f5a422:p006:b001 | body_candidate | candidate_not_approved -->

pressure show that benzene-phenol interactions are stronger than
benzene-benzene interactions45. These results suggest that a rebalan-
cing of aromatic-aromatic interactions in Martini 3 maybe necessary to
better capture sequence-specific effects in IDPs and multidomain
proteins. Additionally, the self-association of Phe-Phe, Tyr-Phe, Lys-
Asp, and Arg-Asp side chain analogues is slightly overestimated with all
three versions of the force field when compared with the experimen-
tally measured affinities.


<!-- doc_0b7f41f5a422:p006:b002 | body_candidate | candidate_not_approved -->

Protein-membrane interactions
In the simulations described above, we found that the effects of
increasing protein-water interactions or decreasing protein-protein
interactions were very similar. We, however, hypothesized that these
two force field modifications could have substantially different effects
on systems in which proteins interact with other classes of molecules
that are not protein or water. We expected that increased protein-
water interactions would result in lower affinity for other molecules,
which bind in competition with solvation, while decreased protein-
protein interactions would not affect the affinity to the same extent,
barring any effects of altering the conformational ensemble.
To examine the effect of rescaling the Lennard-Jones interaction
parameters on the affinity of proteins for different biomolecules, we


## PDF第7页 · article


<!-- doc_0b7f41f5a422:p007:b000 | body_candidate | candidate_not_approved -->

chose to investigate protein interactions with lipid membranes. We
had two main motivations for this choice: first, protein-membrane
interactions have been thoroughly characterized using Martini24,46,47;
second, Martini has been particularly focused on lipid membranes and
protein-membrane interactions since its early development days9,48,49.
We therefore performed simulations of peripheral proteins in the
presence of lipid bilayers, using both unmodified Martini 3 and the two
modified versions, λPP = 0.88 and λPW = 1.10, following a protocol we
have previously described24. In short, we ran unbiased MD simulations
starting with the protein at a minimum distance of 3 nm away from the
bilayer. Over the course of the MD simulation, the proteins interact,
often transiently and reversibly, with the membrane (Supplementary
Fig. 11-12), and membrane binding was quantified as previously
described24 based on defining bound states when the minimum dis-
tance was lower than or equal to 0.7 nm.
To characterize the effect of our rescaling protocol on a broad set
of protein-membrane interactions, we selected a diverse set of pro-
teins: (i) one negative control, hen egg-white lysozyme, which is highly
soluble in water and is not expected to interact specifically with the
membrane in the absence of negatively charged phospholipids50; (ii)
three peripheral membrane proteins consisting of a single folded
domain (Phospholipase2, Arf1 in its GTP-bound state, and the C2
domain of Lactadherin) for which we previously characterized the
membrane-binding behaviour24; (iii) two membrane-binding multi-
domain proteins: PTEN (1–351), containing a N-terminal Phosphatase
domain and C2 domain that are known to be sufficient for membrane
binding, and the Talin FERM domain, which has multiple sub-domains
(F0 to F3) and binds to membranes through specific phosphoinosi-
tol(4,5)phosphate
(PIP2)
binding
sites
present
in
its
F2
and
F3 subdomains51; (iv) two IDRs that have been characterized as


<!-- doc_0b7f41f5a422:p007:b003 | caption_candidate | candidate_not_approved -->

Fig. 6 | Protein-membrane interactions. MD simulations (four replicas, each 3 μs
long) were performed for peripheral membrane proteins, multidomain proteins,
and intrinsically disordered regions with appropriate membrane composition (see
Methods for details). Simulations were performed with unmodified Martini 3 (blue),
protein-water interactions in Martini 3 rescaled by λPW = 1.10 (orange), and protein-
protein interactions in Martini 3 rescaled by λPP = 0.88 (green). For each system, the


<!-- doc_0b7f41f5a422:p007:b001 | body_candidate | candidate_not_approved -->

membrane-binding regions: the N-terminal IDR of TRPV452 and a short
C-terminal motif (CTM) of Complexin53. For the two IDRs, simulations
in solution with both λPP = 0.88 and λPW = 1.10 result in expanded
ensembles and a larger average value of Rg compared to unmodified
Martini 3 (Supplementary Fig. 13).
As hypothesized, the different force field modifications have
different effects on protein-membrane interactions (Fig. 6). In
particular, we found that simulations with decreased protein-
protein interactions (λPP = 0.88) provide a similar degree of
protein-membrane interaction when compared with unmodified
Martini-3. In contrast, simulations with an increased strength of
protein-water interactions (λPW = 1.10) show significantly reduced
membrane affinity and binding for all proteins, almost always
leading to a complete lack of interactions between the protein and
the lipid bilayer. Importantly, we observe a clear difference between
lysozyme (as a non-interacting negative control) and all other pro-
teins (as membrane binding) in our simulations with unmodified
Martini
3
and
λPP = 0.88,
while
this
is
not
the
case
in
our simulations with λPW = 1.10. Given that λPW = 1.10 and λPP = 0.88
provide a comparably good description of IDPs and multidomain
proteins in solution, and that λPP = 0.88 more accurately retains the
specificity and strength of protein-membrane interactions as ori-
ginally parameterized in Martini 3, we suggest that λPP = 0.88 is
overall a more robust and transferable modification to Martini 3.


<!-- doc_0b7f41f5a422:p007:b002 | body_candidate | candidate_not_approved -->

Capturing effects of sequence changes
Having selected λPP = 0.88 as the preferred force field modification for
proteins in solution, we next examined to what extent this force field
could capture more subtle sequence effects in IDPs and multidomain
proteins.


<!-- doc_0b7f41f5a422:p007:b004 | body_candidate | candidate_not_approved -->

corresponding atomistic structure of the protein is shown on top. Boxplots show
the first quartile, median, and third quartile; whiskers extend from the box to the
farthest data point lying within 1.5 times the inter-quartile range from the box, and
points outside the whiskers are shown individually. Source data are provided as a
Source Data file.


## PDF第8页 · article


<!-- doc_0b7f41f5a422:p008:b003 | caption_candidate | candidate_not_approved -->

Fig. 7 | Radii of gyration of mTurq-mNeon and hnRNPA1LCD variants. a Mean
radii of gyration (Rg) calculated from simulations with unmodified Martini 3 (blue),
Martini 3 with protein-water interactions rescaled by λPW = 1.10 (orange), and
Martini 3 with protein-protein interactions rescaled by λPP = 0.88 (green) are plot-
ted against Rg determined by SAXS for mTurquoise2 and mNeonGreen connected
by a linker region with the insertion of 0, 8, 16, 24, 32, or 48 GS repeats30. Error bars
on the experimental Rg-values were determined using Atsas AUTORG and represent
a fitting error from the Guinier fit plus a standard deviation over possible selections
of the Guinier region. b Rg calculated from simulations with unmodified Martini 3


<!-- doc_0b7f41f5a422:p008:b000 | body_candidate | candidate_not_approved -->

The λPP = 0.88 force field provides the same Pearson correlations
between experimental and simulation Rg as unmodified Martini 3,
initially suggesting that there is no improvement in capturing relative
protein-specific differences in Rg (Figs. 3-4). To test this for a series of
similar proteins with systematic differences in sequence and structure,
we first selected the mTurq-GSX-mNeon proteins, for which the Rg
should increase systematically with linker length. We calculated the
Pearson correlation between simulation and experimental Rg-values
for these proteins with the different force fields (Fig. 7a), and found
that the simulations with unmodified Martini 3 only provide a small
separation of the Rg-values as a function of linker length, and therefore
give a Pearson correlation coefficient with a high degree of uncertainty
based on bootstrapping (rPearson = 0.6 ± 0.6), whilethe simulations with
rescaled interactions allow for a clearer separation of Rg as a function
of linker length (rPearson = 0.9 ± 0.1 for both λPW = 1.10 and λPP= 0.88).
This result suggests that rescaling protein-water or protein-protein
interactions allows for a higher sensitivity of ensemble properties to
subtle changes in protein sequence and structure, such as differences
in interdomain linker length.
To further investigate the ability of Martini 3 with rescaled
protein-protein interactions to capture more subtle sequence effects
in IDPs, we performed simulations of six variants of the LCD of
hnRNPA1, which have varied composition of charged and aromatic
residues while retaining the length of the wild-type sequence54, using
unmodified Martini 3 and Martini 3 with λPP = 0.88. We also performed
simulations with λPP = 0.92, as this provided the optimal agreement
with SAXS data for wild-type hnRNPA1 LCD. We compared the Rg cal-
culated from the simulations with Rg values measured by SAXS for the
six variants and wild-type. As expected based on the results presented
above, we found that unmodified Martini 3 substantially under-
estimates the Rg of all variants (Fig. 7b). While modifying protein-
protein interactions by λPP = 0.88 gives the best results on average
across all proteins we studied, it leads to a slight overestimation of the


<!-- doc_0b7f41f5a422:p008:b004 | body_candidate | candidate_not_approved -->

(blue) and Martini 3 with protein-protein interactions rescaled by λPP = 0.92 (pink)
or λPP = 0.88 (green) are plotted against Rg determined by SAXS for wild-type
hnRNPA1LCD and six sequence variants with varied composition of charged and
aromatic residues54. Error bars on the experimental Rg-values represent the fitting
error of the molecular form factor model54,55. We show a zoom-in for each of the
force fields along with the given Pearson correlation coefficient with standard error
of the mean from bootstrapping with 9999 resamples. Source data are provided as
a Source Data file.


<!-- doc_0b7f41f5a422:p008:b001 | body_candidate | candidate_not_approved -->

Rg for the wild-type and variants of the LCD from hnRNPA1 (Fig. 7b). If
we instead select λPP = 0.92 as the value of λPP that gives the best result
for the wild-type hnRNPA1 LCD (among the values that we examined)
we—per construction—find a more accurate level of expansion across
the variants. Equally important, we found that unmodified Martini 3
does not accurately capture the variation in Rg associated with the
sequence
variation
(rPearson = –0.1 ± 0.5),
while
simulations
with
λPP = 0.92 and λPP = 0.88 result in a more accurate estimate of the effect
of the sequence variation on the Rg values (rPearson = 0.7 ± 0.3 and
rPearson = 0.9 ± 0.2 respectively). This result suggests that decreasing
the strength of protein-protein interactions in Martini 3 improves the
sensitivity of IDP ensemble properties to sequence variation.


<!-- doc_0b7f41f5a422:p008:b002 | body_candidate | candidate_not_approved -->

Comparison with high-resolution ensembles
Next, we aimed to test the effect of our proposed force field mod-
ification by comparing our Martini 3 simulations with ensembles pro-
duced
by
higher
resolution
models.
First,
we
compared
our
simulations of α-synuclein with extensive atomistic MD simulations
produced with state-of-the-art force fields. We used an ensemble
similarity metric based on dimensionality reduction of the pairwise
RMSD between ensemble conformers56,57 to quantitatively compare
our unmodified and λPP = 0.88 Martini 3 simulations with atomistic
simulations performed with the Amber03ws and Amber99SB-disp
force fields58. We note that both Amber03ws and Amber99SB-disp
produce ensembles of α-synuclein which are slightly too compact
when compared with Rg from SAXS59, while the ensemble from our
Martini 3 simulation with λPP = 0.88 is more expanded, in excellent
agreement with SAXS. In spite of this discrepancy, the ensemble
comparison shows that rescaling protein-protein interactions in Mar-
tini 3 by λPP = 0.88 increases the similarity to the atomistic simulations
with both Amber03ws and Amber99SB-disp (Table 1). Interestingly,
the λPP = 0.88 Martini 3 simulation is more similar to both atomistic
simulations than the atomistic simulations are to each other,


## PDF第9页 · article


<!-- doc_0b7f41f5a422:p009:b004 | caption_candidate | candidate_not_approved -->

Table 1 | Jensen-Shannon divergence based on Cα RMSD
between α-synuclein ensembles from Martini simulations and
atomistic simulations


<!-- doc_0b7f41f5a422:p009:b005 | body_candidate | hold -->

Martini 3
Martini 3
λPP=0.88
A03ws
A99SB-disp


<!-- doc_0b7f41f5a422:p009:b006 | body_candidate | hold -->

Martini 3
0.0
0.043
0.049
0.065


<!-- doc_0b7f41f5a422:p009:b007 | body_candidate | hold -->

Martini 3
λPP=0.88
0.0
0.039
0.040


<!-- doc_0b7f41f5a422:p009:b008 | body_candidate | candidate_not_approved -->

A03ws
0.0
0.048


<!-- doc_0b7f41f5a422:p009:b009 | body_candidate | candidate_not_approved -->

A99SB-disp
0.0


<!-- doc_0b7f41f5a422:p009:b010 | body_candidate | candidate_not_approved -->

Comparison of unmodified Martini 3 and Martini 3 λPP = 0.88 simulations of α-synuclein with a
20 μs simulation with the Amber03ws force field and a 73 μs simulation with the Amber99SB-
disp force field from Robustelli et al.58. The values shown are the Jensen-Shannon divergence
calculated with the DRES approach in Encore56,57 based on dimensionality reduction of the Cα
RMSD between structures in the two ensembles. The lower bound is 0, corresponding to two
identical ensembles, and the upper bound is ln(2) (~0.69).


<!-- doc_0b7f41f5a422:p009:b011 | caption_candidate | candidate_not_approved -->

Table 2 | Jensen-Shannon divergence based on Cα RMSD
between hnRNPA1 ensembles from Martini simulations and
an integrative atomistic model


<!-- doc_0b7f41f5a422:p009:b012 | body_candidate | candidate_not_approved -->

Martini 3
Martini 3
λPP=0.88
Expt. ensemble


<!-- doc_0b7f41f5a422:p009:b013 | body_candidate | candidate_not_approved -->

Martini 3
0.0
0.030
0.087


<!-- doc_0b7f41f5a422:p009:b014 | body_candidate | candidate_not_approved -->

Martini 3 λPP=0.88
0.0
0.077


<!-- doc_0b7f41f5a422:p009:b015 | body_candidate | candidate_not_approved -->

Expt. ensemble
0.0


<!-- doc_0b7f41f5a422:p009:b016 | body_candidate | candidate_not_approved -->

Comparison of unmodified Martini 3 and Martini 3 λPP = 0.88 simulations of hnRNPA1 with an
atomistic ensemble from Ritsch et al.60 generated based on DEER, PRE, and SAXS data (Protein
Ensemble Database PED00212). The values shown are the Jensen-Shannon divergence calcu-
lated with the DRES approach in Encore56,57 based on dimensionality reduction of the Cα RMSD
between structures in the two ensembles. The lower bound is 0, corresponding to two identical
ensembles, and the upper bound is ln(2) (~0.69).


<!-- doc_0b7f41f5a422:p009:b000 | body_candidate | candidate_not_approved -->

suggesting that the agreement is within the expected variation
between force fields.
Next we wished to perform a similar test for a multidomain pro-
tein. We used the same approach to quantify the similarity between
our unmodified and λPP = 0.88 Martini 3 simulations of hnRNPA1 with
an ensemble that was generated based on data from double electron-
electron resonance (DEER) electron paramagnetic resonance, PRE, and
SAXS experiments60. Again, the comparison shows that the Martini
3 simulation with λPP = 0.88 is more similar to the experimentally
derived atomistic ensemble (Table 2). The results from these two test
cases suggest that our proposed force field modification of λPP = 0.88
also improves the agreement with higher resolution simulations and
experimentally derived ensemble models.


<!-- doc_0b7f41f5a422:p009:b001 | body_candidate | candidate_not_approved -->

Protein self-association in the membrane
To test the effect of rescaling protein-protein and protein-water
interactions on protein behaviour in a lipid membrane environment,
we performed simulations of the homo-dimerization of the trans-
membrane domain of both EphA1 and ErbB1 from the receptor tyr-
osine kinase (RTK) domain family, which were used as test systems for
Martini 36. RTKs are a well-studied protein class for protein-protein
interactions in a membrane environment and, for both proteins,
experimental free energies of association have been determined by
Förster resonance energy transfer (FRET)61,62. Our results show that
unmodified Martini 3 and Martini 3 with λPW = 1.10 produce compar-
able potentials of mean force (PMFs) (Fig. 8), resulting in over-
estimated ΔG of association by ~4 kJ/mol for EphA1 and reasonable
agreement with the experimental ΔG for ErbB1, consistent with the
results from Souza et al.6. Rescaling protein-protein interactions by
λPP = 0.88 results in a complete loss of self-association as the PMF


<!-- doc_0b7f41f5a422:p009:b002 | body_candidate | candidate_not_approved -->

profiles becomes repulsive for both proteins (Fig. 8). These results
suggest that, while unmodified Martini 3 and Martini 3 with λPW = 1.10
may slightly overestimate protein-protein interactions in the mem-
brane environment, λPP = 0.88 results in a substantial underestimation
of protein-protein interactions in the membrane, and is likely not a
suitable force field modification for studying oligomerization of
transmembrane protein systems.


<!-- doc_0b7f41f5a422:p009:b003 | body_candidate | candidate_not_approved -->

Discussion
We have previously shown that simulations with Martini 3 under-
estimate the global dimensions of IDPs, and that increasing the
strength of protein-water interactions by 10% results in more expan-
ded ensembles and substantially improves the agreement with SAXS
data7. Here, we expanded this approach to a set of 15 multidomain
proteins for which SAXS data have been recorded. Our results show
that Martini 3 on average provides too compact ensembles of these
multidomain proteins, and that, as was the case for IDPs, rescaling
protein-water interactions by 10% substantially improves the agree-
ment with SAXS data. We also show that decreasing the strength of
interactions between protein beads by 12% results in the same
expansion of the ensembles and improved agreement with experi-
ments. We also tested the effect of increasing the strength of inter-
actions between only the protein backbone beads and water, but did
not find that this provides any further improvement in the agreement
with the experimental data. While the different rescaling approaches
provide essentially the same results for proteins in solution, we show
that rescaling protein-protein interactions is the preferable option in
order to best retain the specificity and strength of protein-membrane
interactions as originally parameterized in Martini 3. We note, how-
ever, that this change to the force field leads to decreased dimerization
of proteins within a membrane environment, and a significant under-
estimation of free energies of dimerization. Therefore, we suggest that
decreasing the strength of protein-protein interactions by 12% is sui-
table for systems with flexible proteins in solution and in proximity to
membranes, but likely not for systems with specific protein-protein
interactions in the membrane. An important outcome of our work is
also the curation of a set of multidomain proteins with available SAXS
data and starting structures for simulations, which can be used for
future research in force field assessment and development.
One of the challenges when running Martini 3 simulations of
multidomain proteins is selecting which regions to keep folded with
the elastic network model and which regions to leave unrestrained. In
this work, we manually selected the folded domains in the structures
using domain annotations and intuition. It is, however, difficult to
know a priori whether distinct domains should act as single structural
modules due to specific interactions or move freely with respectto one
another. Recently, it has been proposed to use the pairwise alignment
error output from AlphaFold2 predictions to assign automatically the
elastic network restraints63. In future work, this may provide a more
accurate distinction between domains that should be relatively rigid or
dynamic with respect to each other. Additionally, replacing the elastic
network model with a more flexible structure-based model64 may
provide the ability to sample both the bound and unbound state in
cases where folded domains have specific interactions65. In stronger
and more specific interdomain interactions, the resolution of Martini 3
may also play a more important role. For example, water-mediated
hydrogen-bonding networks would not be captured with the 4–1
mapping of water beads. As most of the proteins presented in this
work likely do not have very specific interactions between domains,
the lack of structured water is presumably not an issue.
Although the simple approach of decreasing the strength of
protein-protein interactions uniformly by 12% shows an improvement
over unmodified Martini 3 in reproducing the global dimensions of IDPs
and multidomain proteins, we note that the agreement with the SAXS
data is still not perfect (χ2
r > 1 in most cases), and there are systematic


## PDF第10页 · article


<!-- doc_0b7f41f5a422:p010:b004 | caption_candidate | candidate_not_approved -->

Fig. 8 | Transmembrane protein self-association. a, b Snapshots of simulation
systems (left) and corresponding potential of mean force profiles for dimerization
(right) for transmembrane domains of EphA1 and ErbB1. The two copies of the
protein are shown in green and orange. Lipid headgroups are shown in gray and
lipid tails are shown in yellow. Potential of mean force profiles for the transmem-
brane domains of EphA1 and ErbB1 were calculated from simulations with unmo-
dified Martini 3 (blue), Martini 3 with protein-water interactions rescaled by


<!-- doc_0b7f41f5a422:p010:b000 | body_candidate | candidate_not_approved -->

outliers with respect to the experimental Rg values. Although some of
the system-specific deviations could potentially be alleviated by e.g.
more accurately assigning and modeling the restraints on the folded
domains, the overall deviation from the experimental data suggests that
a more fundamental rebalancing of non-bonded interactions, and per-
haps also CG mapping scheme, is necessary to describe the behaviour
of IDPs and multidomain proteins within the Martini framework. Again,
we suggest that the data we have collected here will be useful to test any
such changes, and the results obtained with λPP = 0.88 are a useful point
of reference for other force field modifications. The increased sensi-
tivity to sequence perturbations observed for the hnRNPA1 LCD
sequence variants and the series of mTurq-GSX-mNeon proteins also
suggests that λPP = 0.88 could provide a good starting point for reba-
lancing protein interactions at the amino acid or bead level to improve
the specificity in weaker protein-protein interactions.
For other types of systems, it has been suggested that the non-
bonded interactions in Martini 3 must be rescaled to a different extent
to reach agreement with experimental observations. For example,
modifying protein-water interactions in Martini 3 affects the pro-
pensity of the disordered LCD of FUS to form condensates in a waythat
appears to depend on the salt concentration66, while the insertion of
transmembrane helices into the phospholipid bilayer may require
decreased
protein-water
interactions67.
Additionally,
unmodified
Martini 3 has been shown to provide accurate free energies of dimer-
ization for transmembrane proteins6. Our results show that this
behaviour is preserved when rescaling protein-water interactions,
whereas decreasing the strength of protein-protein interactions is
likely not suitable for systems with specific protein self-association in
the membrane. In light of these results, it seems that uniformly
rescaling non-bonded interactions may not be able to provide a uni-
versally transferable protein model within the Martini framework, and
that a more detailed rebalancing of interactions or CG mapping
scheme is necessary. Future work could, for example, examine the
combined effects of more modest rescaling of protein-protein and
protein-water interactions, or focus on secondary-structure depen-
dent force field parameters as recently proposed for another CG force
field68.
Overall, however, our results demonstrate that for soluble pro-
teins decreasing the non-bonded interactions between all protein
beads by 12% leads to a more accurate balance of interactions while
retaining the specificity of protein-membrane interactions. We foresee
that our protocol will be a useful starting point to investigate the
interactions of IDPs with lipid membranes using chemically transfer-
able MD simulations, and that these investigations will further provide
insights into possible strategies on future force field development
efforts. Since CG simulations also play an important role in integrative


<!-- doc_0b7f41f5a422:p010:b005 | body_candidate | candidate_not_approved -->

λPW = 1.10 (orange), and Martini 3 with protein-protein interactions rescaled by
λPP = 0.88 (green). Profiles were aligned to zero at the plateau region at r = 3.4 nm,
indicated by the dashed black line. The dashed red line corresponds to the
experimental values of association free energy (ΔG) from FRET experiments for
EphA1 and ErbB1. The errors represents the standard deviation of four profiles
calculated from 2 μs blocks. Source data are provided as a Source Data file.


<!-- doc_0b7f41f5a422:p010:b001 | body_candidate | candidate_not_approved -->

structural biology1, we also expect that these developments will enable
an even tighter link between simulations and experiments to study
large and complex biomolecular assemblies.


<!-- doc_0b7f41f5a422:p010:b002 | body_candidate | candidate_not_approved -->

Methods
IDP simulations
We performed MD simulations of a set of 12 IDPs with SAXS data
available (Supplementary Table 4) and five IDPs with intramolecular
PRE data available (Supplementary Table 5)7,44 using Gromacs 2020.369.
We ran simulations with the Martini 3 force field6 with the well-depth, ϵ,
in the Lennard-Jones potential between all protein beads rescaled by a
factor λPP or with ϵ in the Lennard-Jones potential between all protein
backbone and water beads rescaled by a factor λPW-BB. We generated
CG structures using Martinize2 based on initial all-atom structures
corresponding to the 95th percentile of the Rg-distributions from
simulations in Tesei et al.44. Secondary structure and elastic net-
work restraints were not assigned for IDPs. Structures were placed in a
dodecahedral box using Gromacs editconf and solvated, with NaCl
concentrations corresponding to the ionic strength used in SAXS or PRE
experiments, using the Insane python script70. The systems were equi-
librated for 10 ns with a 2 fs time step using the Velocity-Rescaling
thermostat71 and Parinello-Rahman barostat72. Production simulations
were run for 40 μs with a 20 fs time step using the Velocity-Rescaling
thermostat71 and Parinello-Rahman barostat72. The simulation tem-
perature was set to match the SAXS or PRE experiment, and the pres-
sure was set to 1 bar. Non-bonded interactions were treated with the
Verlet cut-off scheme. A cut-off of 1.1 nm was used for van der Waals
interactions. A dielectric constant of 15 and cut-off of 1.1 nm were used
for Coulomb interactions. Simulation frames were saved every 1 ns.
Molecule breaks from crossing the periodic boundaries were treated
with Gromacs trjconv using the flags: -pbc whole -center. Convergence
of the simulations was assessed by block-error analysis73 of Rg calculated
from simulation coordinates using the blocking code from: https://
github.com/fpesceKU/BLOCKING.
All
CG
trajectories
were
back-
mapped to all-atom structures using a simplified version13 of the Back-
ward algorithm74, in which simulation runs are excluded and the two
energy minimization runs are shortened to 200 steps.


<!-- doc_0b7f41f5a422:p010:b003 | body_candidate | candidate_not_approved -->

Multidomain protein structures
We performed MD simulations of a set of 15 multidomain proteins with
SAXS data available (Supplementary Table 6). We built the initial
structure of MyBP-CMTHB-C2 based on the NMR structure containing
both domains (PDB: 5K6P)27. We built the structures of the linear
polyubiquitin chains, Ubq2, Ubq3, and Ubq4, based on the crystal
structure of the open conformation of Ubq2 (PDB: 2W9N)75. For Ubq3
and Ubq4, the linker regions between the original and extended


## PDF第11页 · article


<!-- doc_0b7f41f5a422:p011:b000 | body_candidate | candidate_not_approved -->

structures were remodelled using Modeller76,77. We built the initial
structure of Gal-3 based on the crystal structure of the folded
C-terminal domain (PDB: 2NMO)78 and the IDR from the AlphaFold
structure of full-length Gal3 (AF-P17931-F1)79,80. We built the structure
of MyBP-CC5-C6-C7 based on the NMR structure of the C5 domain (PDB:
1GXE)81, and the AlphaFold structure of the full-length MyBP-C (AF-
Q14896-F1)79,80. We inserted missing residues in the NMR structure of
the C5 domain using Modeller76. For the mTurq-GSX-mNeon con-
structs, we used structures from Monte-Carlo simulations in30 as
starting structures for our simulations. To validate the starting struc-
tures, we calculated the RMSD between the two fluorescent protein
domains and corresponding crystal structures (mTurquoise2 (PDB:
4AR7)82 and mNeonGreen (PDB: 5LTR)83) using PyMOL align, which
gave an RMSD of 0.2-0.3 Å.


<!-- doc_0b7f41f5a422:p011:b001 | body_candidate | candidate_not_approved -->

Multidomain protein simulations
We ran MD simulations of the set of multidomain proteins using
Gromacs 2020.369. We ran simulations with the Martini 3 force field6, as
well as several modified versions of Martini 3 in which the well-depth, ϵ,
in the Lennard-Jones potential between all protein and water beads was
rescaled by a factor λPW, ϵ in the Lennard-Jones potential between all
protein beads was rescaled by a factor λPP, or ϵ in the Lennard-Jones
potential between all protein backbone and water beads was rescaled
by a factor λPW-BB. We assigned secondary structure-specific potentials
using DSSP84 and Martinize2. The secondary structure of all residues in
linkers and IDRs were manually assigned to coil, turn, or bend. We
applied an elastic network model using Martinize2 consisting of har-
monic potentials with a force constant of 700 kJ mol-1 nm-2 between all
backbone beads within a cut-off distance of 0.9 nm. We removed the
elastic network potentials in all linkers and IDRs and between folded
domains, so only the structures of individual folded domains were
restrained (Supplementary Table 3). Dihedral and angle potentials
between sidechain and backbone beads were assigned using the -scfix
flag in Martinize2, but removed in all linkers and IDRs. Structures were
placed in a dodecahedral box using Gromacs editconf and solvated,
with NaCl concentrations corresponding to the ionic strength used in
SAXS experiments, using the Insane python script70. The systems were
equilibrated for 10 ns with a 2 fs time step using the Berendsen ther-
mostat and Berendsen barostat85. Production simulations were run for
at least 40 μs with a 20 fs time step using the Velocity-Rescaling
thermostat71 and Parinello-Rahman barostat72. The simulation tem-
perature was set to match the corresponding SAXS experiment and the
pressure was set to 1 bar. Non-bonded interactions were treated with
the Verlet cut-off scheme. A cut-off of 1.1 nm was used for van der
Waals interactions.A dielectric constant of 15 and cut-off of 1.1 nm were
used for Coulomb interactions. Simulation frames were saved every
1 ns. Molecule breaks from crossing the periodic boundaries were
treated with Gromacs trjconv using the flags: -pbc whole -center.
Convergence of the simulations was assessed by block-error analysis73


<!-- doc_0b7f41f5a422:p011:b002 | body_candidate | candidate_not_approved -->

of Rg calculated from simulation coordinates using the blocking code
from: https://github.com/fpesceKU/BLOCKING. All CG trajectories
were back-mapped to all-atom structures using a simplified version13 of
the Backward algorithm74, in which simulation runs are excluded and
the two energy minimization runs are shortened to 200 steps.


<!-- doc_0b7f41f5a422:p011:b003 | body_candidate | candidate_not_approved -->

Simulations of protein self-association in solution
We ran MD simulations of two copies of the two folded proteins ubi-
quitin and villin HP36, and the four IDPs FUSLCD, α-synuclein, hTau40,
and p15PAF, as previously described7, using the Martini 3 force field6


<!-- doc_0b7f41f5a422:p011:b004 | body_candidate | candidate_not_approved -->

with the well-depth, ϵ, in the Lennard-Jones potential between all pro-
tein beads rescaled by a factor λPP = 0.88. We used PDB ID 1UBQ86 and
PDB ID 1VII87 as starting structures for ubiquitin and villin HP36,
respectively. The simulations were set up and run using the same
protocol as for IDP simulations. Two copies of ubiquitin, villin HP36,
FUSLCD, α-synuclein, hTau40, and p15PAF were placed in cubic boxes


<!-- doc_0b7f41f5a422:p011:b005 | body_candidate | candidate_not_approved -->

with side lengths 14.92, 7.31, 40.5, 25.51, 48.02, and 34.15 nm giving
protein concentrations of 1000, 8500, 50, 200, 30, and 83.4 μM
respectively. NaCl concentrations and temperatures were set according
to
the
corresponding
experimental
conditions
(Supplementary
Table 7-8). For ubiquitin and villin HP36 the following steps were also
used in the simulation setup: (i) Secondary structure was assigned with
DSSP84 in Martinize2. (ii) An elastic network model was applied with
Martinize2. The elastic network restraints consisted of a harmonic
potential with a force constant of 700 kJ mol-1 nm-2 between backbone
beads within a 0.9 nm cut-off. For ubiquitin, we removed elastic
restraints from the C-terminus (residues 72–76) to allow for flexibility88.
(iv) Dihedral and angular potentials between side chains and backbone
beads were added based on the initial structures with the -scfix flag in
Martinize2. For ubiquitin, villin HP36, α-synuclein, and p15PAF we ran 10
replica simulations of 40 μs per replica. For hTau40 and FUSLCD, we ran
10 replica simulations of 13 μs and 25 μs per replica respectively.
We analyzed the population of the bound states in our simulations
by calculating the minimum distance between beads in the two protein
copies over the trajectory with Gromacs mindist. The fraction bound
was defined as the fraction of frames where the minimum distance was
below 0.8 nm. For ubiquitin and villin HP36, we calculated the
expected fraction of bound protein at the concentrations in our
simulations based on the respective Kd-values of 4.9 mM and 1.5 mM
determined for self-association37,38. The bound fraction was calculated
as


<!-- doc_0b7f41f5a422:p011:b007 | body_candidate | hold -->

4Cp + Kd 
ffiffiffiffiffiffiffiffiffiffiffiffiffiffiffiffiffiffiffiffiffiffiffiffiffiffi
8KdCp + Kd
2
q


<!-- doc_0b7f41f5a422:p011:b008 | body_candidate | candidate_not_approved -->

4Cp
ð1Þ


<!-- doc_0b7f41f5a422:p011:b006 | body_candidate | candidate_not_approved -->

ϕb =


<!-- doc_0b7f41f5a422:p011:b009 | body_candidate | candidate_not_approved -->

where ϕb is the bound fraction, Cp is the concentration of protein in the
simulation box (using the average box volume over all simulation
trajectories), and Kd is the dissociation constant.


<!-- doc_0b7f41f5a422:p011:b010 | body_candidate | candidate_not_approved -->

Amino acid side chain analogue simulation parameters
The Martini 3 parameters for amino acid side chain analogues were
produced based on the existing amino acid parameters by simply
removing the backbone bead and any potentials or exclusions invol-
ving the backbone bead. For simulations of Arg-Asp side chain analo-
gue self-association, the SC1 bead was also removed from Arg (leaving
only the SC2 bead of type SQ3p) in order to best emulate the
guanidine-acetate system used to measure the experimental affinity42.


<!-- doc_0b7f41f5a422:p011:b011 | body_candidate | candidate_not_approved -->

Amino acid side chain analogue self-association simulations
We ran MD simulations of two copies of Tyr and Phe side chain ana-
logues, as well as Tyr-Phe, Arg-Asp, and Lys-Asp side chain analogues
using the Martini 3 force field6 either unmodified or with the well-
depth, ϵ, in the Lennard-Jones potential between all protein and water
beads rescaled by a factor λPW = 1.10 or ϵ in the Lennard-Jones potential
between all protein beads rescaled by a factor λPP = 0.88. The simula-
tions were set up and run using the same protocol as for IDP simula-
tions. The two side chain analogues were placed in a cubic box with a
side length of 5 nm for the Tyr-Tyr, Arg-Asp, and Lys-Asp systems and a
side length of 10 nm for the Phe-Phe and Tyr-Phe systems. A NaCl
concentration of 150 mM was used for Phe-Phe, Tyr-Phe, and Tyr-Tyr
simulations. No NaCl was added in the Lys-Asp and Arg-Asp systems.
The simulations were run for 100 μs each at 300 K.
We used a similar approach as in Souza et al.89 to determine the
standard Gibbs free energy of self-association, ΔG0, from simulations.
We calculated free energy profiles of self-association as:


<!-- doc_0b7f41f5a422:p011:b012 | body_candidate | hold -->

ΔGðrÞ =  RT ln pðrÞ
ð
Þ + 2RT ln rð Þ
ð2Þ


<!-- doc_0b7f41f5a422:p011:b013 | body_candidate | candidate_not_approved -->

where r is the COM distance between side chain analogues calculated
with Gromacs distance, p(r) is the probability density of the COM


## PDF第12页 · article


<!-- doc_0b7f41f5a422:p012:b000 | body_candidate | candidate_not_approved -->

distance, R is the gas constant, and T is the temperature. The second
term is an entropic correction. We then determined the association
constant, Ka, from the free energy profile using:


<!-- doc_0b7f41f5a422:p012:b003 | body_candidate | hold -->



dr
ð3Þ


<!-- doc_0b7f41f5a422:p012:b001 | body_candidate | candidate_not_approved -->

Ka =
Z rmax


<!-- doc_0b7f41f5a422:p012:b002 | body_candidate | hold -->

rmin
4πr2 exp ΔGðrÞ
RT


<!-- doc_0b7f41f5a422:p012:b004 | body_candidate | candidate_not_approved -->

where rmin and rmax define the boundaries of the bound state along the
free energy profile. rmin and rmax were selected for each simulation to
encompass the first negative free-energy well of ΔG(r) as shown in
Supplementary Fig. 10. We then determined ΔG0 as:


<!-- doc_0b7f41f5a422:p012:b005 | body_candidate | hold -->

ΔG0 =  RT ln KaC0


ð4Þ


<!-- doc_0b7f41f5a422:p012:b006 | body_candidate | candidate_not_approved -->

where C0 is a standard concentration of (1/1.66) nm−3. We also used
eq. (4) to calculate ΔG0 from experimental values of Ka using instead
C0 = 1 M. Ka-values of 0.4 M−1 for Phe-Phe (benzene-benzene) and
0.6 M−1 for Phe-Tyr (benzene-phenol) were obtained from Christian
and Tucker45. Experimental Ka-values of 0.31 M−1 for Lys-Asp (buty-
lammonium-acetate) and 0.37 M−1 for Arg-Asp (guanidine-acetate)
were obtained from Springs and Haake42.


<!-- doc_0b7f41f5a422:p012:b007 | body_candidate | candidate_not_approved -->

Amino acid side chain analogue cyclohexane/water partitioning
simulations
We ran MD simulations of the cyclohexane/water partitioning of the
uncharged amino acid side chain analogues for which experimental
transfer free energies were taken from Radzicka and Wolfenden (as in
Monticelli et al.)5,40 using unmodified Martini 3 and Martini 3 with
λPW = 1.10. We prepared a simulation box with 716 copies of Martini 3
cyclohexane (CHEX) and water (W) respectively. For each partitioning
simulation, we added a single copy of a side chain analogue. Simula-
tions were set up and run using the same protocol as for IDP simula-
tions. Each simulation was run for 100 μs at 300 K.
We centered the trajectories on the cyclohexane phase and cal-
culated the normalized density of water, cyclohexane, and side chain
analogue along the z-axis of the simulation box averaged over the
simulation frames. We defined the boundaries between the water and
cyclohexane phases as the cross-over point of their densities and
determined the average density of the side chain analogue in the water
and cyclohexane phase, ρW and ρCHEX, excluding the regions close to
the phase boundaries (Supplementary Fig. 9). We then calculated the
transfer free energy from cyclohexane to water as:


<!-- doc_0b7f41f5a422:p012:b009 | body_candidate | hold -->



ð5Þ


<!-- doc_0b7f41f5a422:p012:b008 | body_candidate | hold -->

ΔGCHEXW = RT ln ρCHEX
ρW


<!-- doc_0b7f41f5a422:p012:b010 | body_candidate | candidate_not_approved -->

where R is the gas constant and T is the temperature. The Pearson
correlations with experimental transfer free energies were calculated
using the pearsonr function in SciPy stats and standard errors were
determined with bootstrapping using the bootstrap function in SciPy
stats with 9999 resamples90.


<!-- doc_0b7f41f5a422:p012:b011 | body_candidate | candidate_not_approved -->

hnRNPA1 LCD variant simulations
We ran MD simulations of a set of six variants of the hnRNPA1 LCD
(-10R, -10R+10K, -12F+12Y, -6R+6K, +7F-7Y, +7K+12D) for which the Rg
has previously been determined by SAXS experiments54. The variants
contain substitutions to and from charged and aromatic residues, but
have the same sequence length as the wild-type protein, and were
selected to have a relatively large deviation in Rg from the wild-type;
protein sequences can be found in the supporting information
of Bremer et al.54. We ran MD simulations with unmodified Martini 3
and Martini 3 with ϵ in the Lennard-Jones potential between all protein
beads rescaled by a factor λPP = 0.92 or λPP = 0.88. Simulations were set
up using the same protocol as for the other IDPs described above. The
systems were equilibrated for 10 ns with a 2 fs time step using the


<!-- doc_0b7f41f5a422:p012:b012 | body_candidate | candidate_not_approved -->

Berendsen thermostat and Berendsen barostat85. Production simula-
tions were run for 100 μs with a 20 fs time step using the Velocity-
Rescaling thermostat71 and Parinello-Rahman barostat72. Simulations
were run with 150 mM NaCl at 298 K and 1 bar.


<!-- doc_0b7f41f5a422:p012:b013 | body_candidate | candidate_not_approved -->

Peripheral membrane protein simulations
We performed MD simulations of one soluble protein as a negative
control, three folded peripheral membrane proteins, two multidomain
proteins, and two IDRs with lipid bilayers of different compositions
(Supplementary Table 9). We ran simulations with the Martini 3 force
field6, or with modified force fields in which ϵ in the Lennard-Jones
potential between all protein beads were rescaled by a factor λPP = 0.88
or with ϵ in the Lennard-Jones potential between all protein and water
beads rescaled by a factor λPW = 1.10.
Initial structures of proteins were obtained either from the RCSB
database91 or from the AlphaFold protein structure database92. For
Complexin CTM, we used ColabFold v1.5.293 to model the 16-residues
long (ATGAFETVKGFFPFGK) disordered region. The N-terminal IDR of
TRPV4 (residues 2–134) was taken from the full-length AlphaFold
structure of TRPV4 (A0A1D5PXA5). Initial structure of the FERM
domains in Talin (PDB:3IVF) had missing residues (134–172), which we
modelled using Modeller76,77 via the Chimera interface94. CG structures
of proteins were generated using Martinize2, with the DSSP84 flag to
assign secondary structure. An elastic network was applied consisting
of harmonic potentials with a force constant of 700 kJ mol-1 nm-2


<!-- doc_0b7f41f5a422:p012:b014 | body_candidate | candidate_not_approved -->

between all backbone beads within a cut-off of 0.8 nm. We removed
elastic network potentials between different domains and in linkers
and in IDRs of multidomain proteins. Secondary structure and elastic
network was not assigned to the two IDRs.
All the lipid bilayers, with initial lateral dimension of 20 nm ×
20 nm, were generated using CHARMM-GUI Martini maker95, except in
the systems where phosphoinositol-(4,5)-phosphate (PIP2) lipids were
needed, which instead were generated using the Insane python script70.
We used the parameters for SAP2_45 lipids96 to model PIP2 in the
bilayer. The bilayers were then minimized and equilibrated following
the 6-step equilibration protocol in CHARMM-GUI. To compute
protein-membrane interactions, systems were generated as previously
described24, with a minimum distance of 3 nm between any protein and
lipid bead. Systems were then solvated and water was removed from
the bilayer. In all cases, a water layer of 1.5 nm was kept at the top of the
protein and bottom of the bilayer, which results in an initial box size of
20 nm × 20 nm in the x and y directions and variable length of the box
in the z direction depending on the size of the protein. Systems were
then neutralized and excess NaCl was added as described (Supple-
mentary Table 9). Systems were first energy minimized using steepest
descent algorithm after which a short MD run of 200 ps was performed
with the protein backbone beads restrained. Production simulations
(four replicas for each system) were run for 3 μs with a time step of 20 fs
using velocity-rescale thermostat71 and Parrinello-Rahman barostat72.
We performed MD simulations of the two IDRs (Complexin CTM
and TRPV4 IDR) in solution with unmodified Martini 3 and both of the
modified versions of Martini 3. For these simulations, we took the CG
structure and placed it in a cubic box using Gromacs editconf, and
solvated with 150 mM NaCl. Then the system was minimized for
10,000 steps with the steepest descent algorithm, and a short equili-
bration run was performed with the Berendsen thermostat and
Berendsen barostat85 with a time step of 2 fs. Production simulations
were run for 10 μs with a 20 fs time-step using the Parrinello-Rahman
barostat72 and velocity-rescaling thermostat71. All the simulations were
performed with GROMACS 2021.569. The initial 100 ns of production
run were discarded from all the trajectories for further analysis.


<!-- doc_0b7f41f5a422:p012:b015 | body_candidate | candidate_not_approved -->

Simulations of transmembrane protein self-association
We performed MD simulations of the transmembrane domains of two
protein dimers from the RTK family to calculate the free energy of


## PDF第13页 · article


<!-- doc_0b7f41f5a422:p013:b000 | body_candidate | candidate_not_approved -->

association, ΔG, using the Martini 3 force field6 either unmodified or
with the well-depth, ϵ, in the Lennard-Jones potential between all
protein and water beads rescaled by a factor λPW = 1.10 or ϵ in the
Lennard-Jones potential between all protein beads rescaled by a factor
λPP = 0.88. Simulations were performed with Gromacs 2021.5. PDB
2K1L97 was used as the starting structure for EphA1. We used Charmm-
GUI95 to embed the EphA1 dimer in a bilayer of 400 DLPC lipids and
0.5 M NaCl corresponding to the conditions in the reference
experiment62, as in Javanainen et al.9. The system was equilibrated
using the standard six-step protocol in Charmm-GUI. For ErbB1, the
starting structure of the system, based on PDB 2M0B98, was taken
from Souza et al.6. The system has 400 DLPC lipids and 0.15 M NaCl
corresponding to the conditions in the reference experiment61. The
system was equilibrated for 50 ns in the NPT ensemble with position
restraints of 1000 kJ/(mol nm2) on both chains of the dimer.
For both systems, pulling simulations were run for 100 ns at a
rate of 0.05 nm/ns. The 2D COM distance between the protein
subunits, rCOM, was used as the reaction coordinate. Frames ranging
from 0.6 nm – 3.4 nm with a spacing of 0.2 nm were extracted from the
pulling simulation trajectories as umbrella sampling windows, to be
consistent with previous work6. A spring constant of 400 kJ/(mol nm2)
was applied as the umbrella potential in production runs. The tem-
perature was maintained at 303 K separately for peptides, lipids, and
solvents and semi-isotropic pressure coupling was applied at 1 bar. The
production run was performed for 10 μs in each window using a time-
step of 20 fs and the Gromacs WHAM tool99 was used to obtain the
PMF. A correction term was added to the PMF obtained using WHAM
to account for the entropic contribution before plotting the profiles.


<!-- doc_0b7f41f5a422:p013:b001 | body_candidate | candidate_not_approved -->

PMF = PMFWHAM + RT ln rð Þ
ð6Þ


<!-- doc_0b7f41f5a422:p013:b002 | body_candidate | candidate_not_approved -->

The error in PMF plots represents the standard deviation of 4 profiles
calculated from 2 μs blocks, where the first 2 μs were discarded. All
PMFs plateaued before rCOM = 3.4 nm and were aligned to zero at this
value. ΔG values were estimated from the minimum of zero aligned
PMFs for comparison with experimental values.


<!-- doc_0b7f41f5a422:p013:b003 | body_candidate | candidate_not_approved -->

SAXS calculations
We extracted 20,000 evenly distributed frames from each back-
mapped trajectory to calculate SAXS profiles using Pepsi-SAXS100. To
avoid overfitting the parameters for the contrast of the hydration layer
(δρ) and the displaced solvent (r0) by fitting them individually for each
structure, we used the fixed values for these parameters determined
in Pesce and Lindorff-Larsen101. We globally fitted the scale and con-
stant background with least-squares regression weighted by the
experimental errors using Scikit-learn102. To assess the agreement
between the experimental SAXS profiles and those calculated from
simulations, we calculated the χ2
r between the ensemble-averaged
calculated SAXS intensities (Icalc) and the experimental SAXS intensity
(Iexp):


<!-- doc_0b7f41f5a422:p013:b008 | body_candidate | candidate_not_approved -->

!2
ð7Þ


<!-- doc_0b7f41f5a422:p013:b007 | body_candidate | hold -->

Icalc
q
 Iexp
q
σexp
q


<!-- doc_0b7f41f5a422:p013:b005 | body_candidate | candidate_not_approved -->

X
m


<!-- doc_0b7f41f5a422:p013:b004 | body_candidate | candidate_not_approved -->

χ2
r = 1
m


<!-- doc_0b7f41f5a422:p013:b006 | body_candidate | candidate_not_approved -->

q


<!-- doc_0b7f41f5a422:p013:b009 | body_candidate | candidate_not_approved -->

where σexp is the error of the experimental SAXS intensity and m is the
number of measured SAXS intensities. We used the Bayesian Indirect
Fourier Transform algorithm (BIFT) to rescale the errors of the
experimental SAXS intensities, in order to obtain a more consistent
error estimate across the different proteins103,104.


<!-- doc_0b7f41f5a422:p013:b010 | body_candidate | candidate_not_approved -->

PRE calulcations
We used the DEER-PREdict software105 to calculate intrachain PREs from
the back-mapped trajectories of α-synuclein, FUSLCD,hnRNPA2LCD, OPN
and hTau40 (Supplementary Table 5), and interchain PREs from the


<!-- doc_0b7f41f5a422:p013:b011 | body_candidate | candidate_not_approved -->

back-mapped trajectories of two copies of FUSLCD. DEER-PREDICT uses
a rotamer library approach to model the MTSL spin-label106 and a
model-free formalism to calculate the spectral density107. We assumed
an effective correlation time of the spin label, τt, of 100 ps, a molecular
correlation time, τc, of 4 ns108, a transverse relaxation rate for the dia-
magnetic protein of 10 s−1 and a total INEPT time of the HSQC mea-
surement of 10 ms109. For the simulations of two copies of FUSLCD, τc was
not fixed to 4 ns. We instead scanned values of τc from 1 – 20 ns in steps
of 1 ns and selected the τc that minimized the χ2
r to the experimental PRE
data for each force field. The optimal values were 1 ns, 8 ns, and 9 ns for
unmodified Martini 3, λPW = 1.10, and λPP = 0.88 respectively. The
agreement between calculated and experimental PREs was assessed by
calculating the χ2
r over all spin-label positions,


<!-- doc_0b7f41f5a422:p013:b018 | body_candidate | candidate_not_approved -->

!2
ð8Þ


<!-- doc_0b7f41f5a422:p013:b017 | body_candidate | hold -->

Y exp
ij
 Y calc
ij
σexp
ij


<!-- doc_0b7f41f5a422:p013:b013 | body_candidate | candidate_not_approved -->

X
Nlabels


<!-- doc_0b7f41f5a422:p013:b015 | body_candidate | candidate_not_approved -->

X
Nres


<!-- doc_0b7f41f5a422:p013:b012 | body_candidate | candidate_not_approved -->

χ2
r =
1
NlabelsNres


<!-- doc_0b7f41f5a422:p013:b014 | body_candidate | candidate_not_approved -->

j


<!-- doc_0b7f41f5a422:p013:b016 | body_candidate | candidate_not_approved -->

i


<!-- doc_0b7f41f5a422:p013:b019 | body_candidate | candidate_not_approved -->

where Nlabels and Nres are the number of spin-labels and residues, Y exp
ij
and Y calc
ij
are the experimental and calculated PRE rates for label j and
residue i, and σexp
ij
is the experimental error of the PRE rate for label j
and residue i. For the simulations of two copies of the FUSLCD, the χ2
r
was calculated as an average over the 10 replica simulations.


<!-- doc_0b7f41f5a422:p013:b020 | body_candidate | candidate_not_approved -->

Radii of gyration
We calculated the Rg from CG simulation trajectories using Gromacs
gyrate69 and calculated the error of the average Rg using block-error
analysis73 (https://github.com/fpesceKU/BLOCKING). Experimental Rg-
values and corresponding error bars were calculated from SAXS pro-
files by Guinier analysis using ATSAS AUTORG with default settings110,
except in the case of the hnRNPA1LCD variants, for which we used the
Rg-values reported in Bremer et al.54, which were determined from
SAXS data using an empirical molecular form factor approach. Pearson
correlation coefficients were calculated using the pearsonr function in
SciPy stats and standard errors were determined with bootstrapping
using the bootstrap function in SciPy stats with 9999 resamples90.


<!-- doc_0b7f41f5a422:p013:b021 | body_candidate | candidate_not_approved -->

Principal component analysis
We used PCA based on the pairwise distances between backbone
beads
to
compare
our
unmodified,
λPW = 1.10,
λPP = 0.88,
and
λPW-BB = 1.22 Martini 3 simulations of IDPs and multidomain proteins.
PCA was performed with PyEMMA111. For each protein, all four
ensembles were pooled for PCA in order to project into the same two
principal components. For all IDPs except PRNNT and CoRNID, and for
the multidomain proteins Gal-3, MyBP-CMTHB-C2, Ubq2, and Ubq3, the
pairwise distances between all backbone beads were used as features
for PCA. For the remaining proteins, the pairwise distances between
every 5th backbone bead were used as features for PCA. To quantify
the similarity between the ensembles, we calculated the Jensen-
Shannon divergence between the probability distribution of the prin-
cipal components produced with each pair of force fields using the
jensenshannon function in SciPy90. We calculated the Jensen-Shannon
divergence between all pairwise combinations of force fields for each
protein, and then averaged these values across the set of proteins to
quantify the overall similarity. For a given protein, we used the same
set of bins to calculate the probability histogram of the principle
components for all force field pairings.


<!-- doc_0b7f41f5a422:p013:b022 | body_candidate | candidate_not_approved -->

Comparison with atomistic ensembles
We compared our unmodified Martini 3 and λPP = 0.88 Martini 3 simu-
lations of α-synuclein with a 20 μs simulation with the Amber03ws force
field and a 73 μs simulation with the Amber99SB-disp force field
from Robustelli et al.58. Because of problems caused by interactions
between periodic images of the protein in the originally published
Amber99SB-disp simulation, we used the corrected version of the


## PDF第14页 · article


<!-- doc_0b7f41f5a422:p014:b000 | body_candidate | candidate_not_approved -->

simulation also used in Ahmed et al.59. We also compared our unmo-
dified Martini 3 and λPP = 0.88 Martini 3 simulations of hnRNPA1 with an
atomistic ensemble from Ritsch et al.60 (Protein Ensemble Database
PED00212). We used the dimensionality reduction ensemble similarity
(DRES) approach in Encore56,57 implemented in MDAnalysis112 to quan-
tify the ensemble similarity based on Cα RMSD. We used the all-atom
back-mapped versions of our Martini simulations (described above).
For hnRNPA1, we used every 10th frame from our Martini simulations
for a total of 4001 frames per simulation and all structures from the
atomistic ensemble. Different constructs of hnRNPA1 were used for our
simulations and the experimentally restrained ensemble60, so the
Encore DRES calculations were only performed for residues 2-258,
which are identical in both constructs17,60. For α-synuclein, we used
every 10th frame from each simulation for a total of 4001 frames per
Martini simulation, 2998 frames from the Amber03ws simulation, and
2998 frames from the Amber99sb-disp simulation.


<!-- doc_0b7f41f5a422:p014:b001 | body_candidate | candidate_not_approved -->

Reporting summary
Further information on research design is available in the Nature
Portfolio Reporting Summary linked to this article.


<!-- doc_0b7f41f5a422:p014:b002 | body_candidate | candidate_not_approved -->

Data availability
The data generated for this paper is available via https://github.com/
KULL-Centre/_2023_Thomasen_Martini and a backup of this repository
is available via https://doi.org/10.5281/zenodo.11545138. Simulation
data for protein membrane simulations are available via https://
zenodo.org/record/8154919. Simulation data for TM helices potential
of mean force are available via https://zenodo.org/records/10949496.
Simulation data for IDP self-association simulations, single-chain
simulations of OPN and htau40, and side chain analogue simulations
are available via https://doi.org/10.17894/ucph.80cbd22e-bb35-46ac-
b14c-95ea92899608. Simulation data for all other simulations are
available via https://zenodo.org/record/8010043. Force field files for
Martini 3 with interactions between protein beads rescaled by λPP =
0.88 are available at https://github.com/KULL-Centre/_2023_
Thomasen_Martini/tree/main/force_field. PDB accession codes for
protein structures used in this paper are available in Supplementary
Table 11. Source data are provided with this paper.


<!-- doc_0b7f41f5a422:p014:b003 | body_candidate | candidate_not_approved -->

Code availability
Code and scripts used for this paper are available via https://github.
com/KULL-Centre/_2023_Thomasen_Martini and a backup of this
repository is available via https://doi.org/10.5281/zenodo.11545138.


<!-- doc_0b7f41f5a422:p014:b004 | references_candidate | hold -->

References
1.
Thomasen, F. E. & Larsen, K. L. Conformational ensembles of
intrinsically disordered proteins and flexible multidomain pro-
teins. Biochem. Soc. Trans. 50, 541–554 (2022).
2.
Bottaro, S. & Lindorff-Larsen, K. Biophysical experiments and
biomolecular simulations: a perfect match? Science 361, 355 LP –
360 (2018).
3.
Ingólfsson, H. I. et al. The power of coarse graining in biomolecular
simulations. Wiley Interdiscip. Rev. Comput. Mol. Sci. 4,
225–248 (2014).
4.
Marrink, S. J., Risselada, H. J., Yefimov, S., Tieleman, D. P. & De
Vries, A. H. The MARTINI force field: coarse grained model for
biomolecular simulations. J. Phys.Chem. B 111, 7812–7824 (2007).
5.
Monticelli, L. et al. The MARTINI coarse-grained force field:
extension to proteins. J. Chem. Theory Comput. 4, 819–834
(2008).
6.
Souza, PauloC. T. et al. Martini 3: a general purpose force field for
coarse-grained molecular dynamics. Nat. Methods 18, 382–388
(2021).
7.
Thomasen, F. E., Pesce, F., Roesgaard, MetteAhrensback, Tesei, G.
& Lindorff-Larsen, K. Improving martini 3 for disordered and


<!-- doc_0b7f41f5a422:p014:b005 | references_candidate | hold -->

multidomain proteins. J. Chem. Theory Comput. 18, 2033–2041
(2022).
8.
Stark, A. C., Andrews, C. T. & Elcock, A. H. Toward optimized
potential functions for protein-protein interactions in aqueous
solutions: osmotic second virial coefficient calculations using the
MARTINI coarse-grained force field. J. Chem. Theory Comput. 9,
10.1021/ct400008p (2013).
9.
Javanainen, M., Martinez-Seara, H. & Vattulainen, I. Excessive
aggregation of membrane proteins in the martini model. PLoS
ONE 12, e0187936 (2017).
10.
Berg, A., Kukharenko, O., Scheffner, M. & Peter, C. Towards a
molecular basis of ubiquitin signaling: a dual-scale simulation
study of ubiquitin dimers. PLoS Comput. Biol. 14, 1–14 (2018).
11.
Berg, A. & Peter, C. Simulating and analysing configurational
landscapes of protein-protein contact formation. Interface Focus
9, 20180062 (2019).
12.
Alessandri, R. et al. Pitfalls of the martini model. J. Chem. Theory
Comput. 15, 5448–5460 (2019).
13.
Larsen, AndreasHaahr et al. Combining molecular dynamics
simulations with small-angle X-ray and neutron scattering data to
study multi-domain proteins in solution. PLoS Comput. Biol. 16,
1–29 (2020).
14.
Benayad, Z., Von Bülow, S. ören, Stelzl, L. S. & Hummer, G.
Simulation of FUS protein condensates with an adapted coarse-
grained model. J. Chem. Theory Comput. 17, 525–537 (2021).
15.
Majumder, A. & Straub, J. E. Addressing the excessive aggregation
of membrane proteins in the MARTINI model. J. Chemi. Theory
Comput. 17, 2513–2521 (2021).
16.
Lamprakis, C. et al. Evaluating the efficiency of the martini force
field to study protein dimerization in aqueous and membrane
environments. J. Chem. Theory Comput. 17, 3088–3102 (2021).
17.
Martin, E. W. et al. Interplay of folded domains and the disordered
low-complexity domain in mediating hnRNPA1 phase separation.
Nucleic Acids Res. 49, 2931–2945 (2021).
18.
Best, R. B., Zheng, W. & Mittal, J. Balanced protein-water interac-
tions improve properties of disordered proteins and non-specific
protein association. J. Chem. Theory Comput. 10,
5113–5124 (2014).
19.
Kjaergaard, M. & Kragelund, B. B. Functions of intrinsic disorder in
transmembrane proteins. Cell. Mol. Life Sci. 74, 3205–3224 (2017).
20.
Zeno, W. F. et al. Synergy between intrinsically disordered
domains and structured proteins amplifies membrane curvature
sensing. Nat. Commun. 9, 4152 (2018).
21.
Das, T. & Eliezer, D. Membrane interactions of intrinsically dis-
ordered proteins: the example of alpha-synuclein. Biochimica. et
Biophysica. Acta (BBA) Proteins Proteom.1867, 879–889 (2019).
22.
Fakhree, MohammadA. A., Blum, C. & Claessens, MireilleM. A. E.
Shaping membranes with disordered proteins. Arch. Biochem.
Biophys. 677, 108163 (2019).
23.
Cornish, J., Chamberlain, S. G., Owen, D. & Mott, H. R. Intrinsically
disordered proteins and membranes: a marriage of convenience
for cell signalling? Biochem. Soc. Trans. 48, 2669–2689 (2020).
24.
Srinivasan, S., Zoni, V. & Vanni, S. Estimating the accuracy of the
MARTINI model towards the investigation of peripheral protein-
membrane interactions. Faraday Discuss. 232, 131–148 (2021).
25.
Srinivasan, S. et al. Conformational dynamics of lipid transfer
domains provide a general framework to decode their functional
mechanism. bioRxiv https://doi.org/10.1101/2023.04.11.
536463 (2023).
26.
Sonntag, M. et al. Segmental, domain-selective perdeuteration
and small-angle neutron scattering for structural analysis of multi-
domain proteins. Angew. Chemie. Int. Ed. Engl. 56, 9322–9325
(2017).
27.
Michie, K. A., Kwan, A. H., Tung, Chang-Shung, Guss, J. M. & Tre-
whella, J. A highly conserved yet flexible linker is part of a


## PDF第15页 · article


<!-- doc_0b7f41f5a422:p015:b000 | references_candidate | hold -->

polymorphic protein-binding domain in myosin-binding protein C.
Structure 24, 2000–2007 (2016).
28.
Nadvi, NaveedAhmed, Michie, K. A., Kwan, A. H., Guss, J. M. &
Trewhella, J. Clinically linked mutations in the central domains of
cardiac myosin-binding protein C with distinct phenotypes show
differential structural effects. Structure 24, 105–115 (2016).
29.
Jussupow, A. et al. The dynamics of linear polyubiquitin. Sci. Adv.
6, eabc3786 (2020).
30.
Moses, D. et al. Structural biases in disordered proteins are pre-
valent in the cell. Nat. Struct. Mol. Biol. 31, 283–292 (2024).
31.
Lin, Yu-Hao et al. The intrinsically disordered N-terminal domain of
galectin-3 dynamically mediates multisite self-association of the
protein through fuzzy interactions. J. Biol. Chem. 292,
17845–17856 (2017).
32.
Ryan, V. H. et al. Mechanistic view of hnRNPA2 low-complexity
domain structure, interactions, and phase separation altered by
mutation and arginine methylation. Mol. cell 69,
465–479.e7 (2018).
33.
Monahan, Z. et al. Phosphorylation of the FUS low-complexity
domain disrupts phase separation, aggregation, and toxicity.
EMBO J. 36, 2951–2967 (2017).
34.
Dedmon, M. M., Lindorff, K., Christodoulou, J., Vendruscolo, M. &
Dobson, C. M. Mapping long-range interactions in α-synuclein
using spin-label NMR and ensemble molecular dynamics simula-
tions. J. Am. Chem. Soc. 127, 476–477 (2005).
35.
Mukrasch, M. D. et al. Structural polymorphism of 441-residue tau
at single residue resolution. PLoS Biol. 7, e1000034 (2009).
36.
Platzer, G. et al. The metastasis-associated extracellular matrix
protein osteopontin forms transient structure in ligand interaction
sites. Biochemistry 50, 6113–6124 (2011).
37.
Liu, Z. et al. Noncovalent dimerization of ubiquitin. Angew. Che-
mie. Int. Ed. Engl. 51, 469–472 (2012).
38.
Brewer, S. H. et al. Effect of modulating unfolded state structure
on the folding kinetics of the villin headpiece subdomain. Proc.
Natl Acad. Sci. USA 102, 16662–16667 (2005).
39.
De Biasio, A. et al. p15PAF is an intrinsically disordered protein with
nonrandom structural preferences at sites of interaction with
other proteins. Biophys. J. 106, 865–874 (2014).
40.
Radzicka, A. & Wolfenden, R. Comparing the polarities of the
amino acids: side-chain distribution coefficients between the
vapor phase, cyclohexane, 1-octanol, and neutral aqueous solu-
tion. Biochemistry 27, 1664–1670 (1988).
41.
de Jong, D. H., Periole, X. & Marrink, S. J. Dimerization of amino
acid side chains: lessons from the comparison of different force
fields. J. Chem.Theory Comput. 8, 1003–1014 (2012).
42.
Springs, B. & Haake, P. Equilibrium constants for association of
guanidinium and ammonium ions with oxyanions: the effect of
changing basicity of the oxyanion. Bio. Chem. 6, 181–190 (1977).
43.
Bremer, A. et al. Deciphering how naturally occurring sequence
features impact the phase behaviors of disordered prion-like
domains. bioRxiv https://doi.org/10.1101/2021.01.01.425046 (2021).
44.
Tesei, G., Schulze, T. K., Crehuet, R., & Lindorff-Larsen, K. Accurate
model of liquid–liquid phase behavior of intrinsically disordered
proteins from optimization of single-chain properties. Proc. Natl
Acad. Sci. USA 118, e2111696118 (2021).
45.
Christian, S. D. & Tucker, E. E. Importance of heat capacity effects
in the association of hydrocarbon moieties in aqueous solution. J.
Solution Chem. 11, 749–754 (1982).
46.
Yamamoto, E., Kalli, A. C., Akimoto, T., Yasuoka, K. & Sansom,
MarkS. P. Anomalous dynamics of a lipid recognition protein on a
membrane surface. Sci. Rep. 5, 18245 (2015).
47.
Naughton, F. B., Kalli, A. C. & Sansom, MarkS. P. Association of
peripheral membrane proteins with membranes: Free energy of
binding of grp1 ph domain with phosphatidylinositol phosphate-
containing model bilayers. J. Phys. Chem. Lett. 7, 1219–1224 (2016).


<!-- doc_0b7f41f5a422:p015:b001 | references_candidate | hold -->

48.
Marrink, S. J. & Tieleman, D. P. Perspective on the martini model.
Chem. Soc. Rev. 42, 6801–6822 (2013).
49.
Herzog, F. A., Braun, L., Schoen, I. & Vogel, V. Improved side chain
dynamics in martini simulations of protein–lipid interfaces. J.
Chem. Theory Comput. 12, 2446–2458 (2016).
50.
Howard, S. B., Twigg, P. J., Baird, J. K. & Meehan, E. J. The solubility
of hen egg-white lysozyme. J. Crystal Growth 90, 94–104 (1988).
51.
Buhr, J., Franz, F. & Gräter, F. Intrinsically disordered region of
talin’s ferm domain functions as an initial pip2 recognition site.
Biophys. J. 122, 1277–1286 (2023).
52.
Goretzki, B. et al. Crosstalk between regulatory elements in dis-
ordered trpv4 n-terminus modulates lipid-dependent channel
activity. Nat. Commun. 14, 4165 (2023).
53.
Snead, D., Wragg, R. T., Dittman, J. S. & Eliezer, D. Membrane
curvature sensing by the c-terminal domain of complexin. Nat.
Commun. 5, 4955 (2014).
54.
Bremer, A. et al. Deciphering how naturally occurring sequence
features impact the phase behaviours of disordered prion-like
domains. Nat. Chem. 14, 196–207 (2022).
55.
Riback, J. A. et al. Innovative scattering analysis shows that
hydrophobic disordered proteins are expanded in water. Science
(New York, N.Y.) 358, 238–241 (2017).
56.
Lindorff-Larsen, K. & Ferkinghoff-Borg, J. Similarity measures for
protein ensembles. PLoS ONE 4, 1–13 (2009).
57.
Tiberti, M., Papaleo, E., Bengtsen, T., Boomsma, W. & Lindorff-
Larsen, K. ENCORE: software for quantitative Ensemble Compar-
ison. PLOS Comput. Biol. 11, e1004415 (2015).
58.
Robustelli, P., Piana, S. & Shaw, D. E. Developing a molecular
dynamics force field for both folded and disordered protein
states. Proc. Natl Acad. Sci. USA 115, E4758 LP – E4766 (2018).
59.
Ahmed, MustaphaCarab et al. Refinement of α-synuclein ensem-
bles against SAXS data: comparison of force fields and methods.
Front. Mol. Biosci. 8, 1–13 (2021).
60.
Ritsch, I. et al. Phase separation of heterogeneous nuclear ribo-
nucleoprotein A1 upon specific RNA-binding observed by mag-
netic resonance. Angew. Chemie. (International ed. in English) 61,
e202204311–e202204311 (2022).
61.
Chen, L., Merzlyakov, M., Cohen, T., Shai, Y. & Hristova, K. Ener-
getics of ErbB1 transmembrane domain dimerization in lipid
bilayers. Biophys. J. 96, 4622–4630 (2009).
62.
Artemenko, E. O., Egorova, N. S., Arseniev, A. S. & Feofanov, A. V.
Transmembrane domain of EphA1 receptor forms dimers in
membrane-like environment. Biochimica. et Biophysica. Acta
(BBA) Biomembranes 1778, 2361–2367 (2008).
63.
Jussupow, A. & Kaila, Ville R I. Effective molecular dynamics from
neural network-based structure prediction models. J. Chem.
Theory Comput. 7, 1965–1975 (2023).
64.
Go, N. Theoretical studies of protein folding. Annu. Rev. Biophys.
Bioeng. 12, 183–210 (1983).
65.
Poma, A. B., Cieplak, M. & Theodorakis, P. E. Combining the
MARTINI and structure-based coarse-grained approaches for the
molecular dynamics studies of conformational transitions in pro-
teins. J. Chem.Theory Comput. 13, 1366–1374 (2017).
66.
Zerze, Gül H. Optimizing the martini 3 force field reveals the
effects of the intricate balance between protein-water Iinterac-
tion strength and salt concentration on biomolecular con-
densate formation. J. Chem. Theory Comput. 4, 1646–1655
(2023).
67.
Claveras Cabezudo, A., Athanasiou, C., Tsengenes, A. & Wade, R.
C. Scaling protein-water interactions in the martini 3 coarse-
grained force field to simulate transmembrane helix dimers in
different lipid environments. J. Chem. Theory Comput. 7,
2109–2119 (2023).
68.
Yamada, T. et al. Improved protein model in spica force field. J.
Chem. Theory Comput. 19, 8967–8977 (2023).


## PDF第16页 · article


<!-- doc_0b7f41f5a422:p016:b000 | references_candidate | hold -->

69.
Abraham, MarkJames et al. Gromacs: High performance mole-
cular simulations through multi-level parallelism from laptops to
supercomputers. SoftwareX 1-2, 19–25 (2015).
70.
Wassenaar, T. A. et al. Computational lipidomics with insane: A
versatile tool for generating custom membranes for molecular
simulations. J. Chem. Theory Comput. 11, 2144–2155 (2015).
71.
Bussi, G., Donadio, D. & Parrinello, M. Canonical sampling through
velocity rescaling. J. Chem. Phys. 126, 1–7 (2007).
72.
Parrinello, M. & Rahman, A. Polymorphic transitions in single
crystals: a new molecular dynamics method. J. Appl. Phys. 52,
7182–7190 (1981).
73.
Flyvbjerg, H. & Petersen, H. G. Error estimates on averages of
correlated data. J. Chem. Phys. 91, 461–466 (1989).
74.
Wassenaar, T. A., Pluhackova, K., Böckmann, R. A., Marrink, S. J. &
Tieleman, D. P. Going backward: a flexible geometric approach to
reverse transformation from coarse grained to atomistic models.
J. Chem.Theory Comput. 10, 676–690 (2014).
75.
Komander, D. et al. Molecular discrimination of structurally
equivalent Lys 63-linked and linear polyubiquitin chains. EMBO
Rep. 10, 466–473 (2009).
76.
Šali, A. & Blundell, T. L. Comparative protein modelling by satis-
faction of spatial restraints. J Mol. Biol. 234, 779–815 (1993).
77.
Webb, B. & Sali, A. Comparative protein structure modeling using
modeller. Curr. Protocols Bioinforma. 54, 5–6 (2016).
78.
Collins, P. M., Hidari, KazuyaI. P. J. & Blanchard, H. Slow diffusion
of lactose out of galectin-3 crystals monitored by X-ray crystal-
lography: possible implications for ligand-exchange protocols.
Acta Crystallogr. Section D 63, 415–419 (2007).
79.
Jumper, J. et al. Highly accurate protein structure prediction with
AlphaFold. Nature 596, 583–589 (2021).
80.
Tunyasuvunakool, K. et al. Highly accurate protein structure pre-
diction for the human proteome. Nature 596, 590–596 (2021).
81.
Idowu, S. M., Gautel, M., Perkins, S. J. & Pfuhl, M. Structure, sta-
bility and dynamics of the central domain of cardiac myosin
binding protein C (MyBP-C): implications for multidomain
assembly and causes for cardiomyopathy. J. Mol. Biol. 329,
745–761 (2003).
82.
Stetten, Davidvon, Noirclerc-Savoye, M., Goedhart, J., Gadella Jr,
TheodorusW. J. & Royant, A. Structure of a fluorescent protein
from aequorea victoria bearing the obligate-monomer mutation
A206K. Acta Crystallogr. Section F 68, 878–882 (2012).
83.
Clavel, D. et al. Structural analysis of the bright monomeric
yellow-green fluorescent protein mNeonGreen obtained by
directed evolution. Acta Crystallogr. Section D 72,
1298–1307 (2016).
84.
Kabsch, W. & Sander, C. Dictionary of protein secondary structure:
pattern recognition of hydrogen-bonded and geometrical fea-
tures. Biopolymers 22, 2577–2637 (1983).
85.
Berendsen, H. J. C., Postma, J. P. M., Gunsteren, W. Fvan, DiNola,A.
& Haak, J. R. Molecular dynamics with coupling to an external
bath. J. Chem. Phys. 81, 3684–3690 (1984).
86.
Vijay-Kumar, S., Bugg, C. E. & Cook, W. J. Structure of ubiquitin
refined at 1.8Åresolution. J. Mol. Biol. 194, 531–544 (1987).
87.
McKnight, C. J., Matsudaira, P. T. & Kim, P. S. NMR structure of the
35-residue villin headpiece subdomain. Nat. Struct. Biol. 4,
180–184 (1997).
88.
Lindorff-Larsen, K., Best, R. B., DePristo, M. A., Dobson, C. M. &
Vendruscolo, M. Simultaneous determination of protein structure
and dynamics. Nature 433, 128–132 (2005).
89.
Souza, PauloC. T. et al. Protein-ligand binding with the coarse-
grained martini model. Nat. Commun. 11, 3714 (2020).
90.
Virtanen, P. et al. SciPy 1.0: Fundamental algorithms for scientific
computing in python. Nat. Methods 17, 261–272 (2020).
91.
Rose, P. W. et al. The rcsb protein data bank: new resources for
research and education. Nucleic Acids Res. 41, D475–D482 (2012).


<!-- doc_0b7f41f5a422:p016:b001 | references_candidate | hold -->

92.
Varadi, M. et al. Alphafold protein structure database: massively
expanding the structural coverage of protein-sequence space
with high-accuracy models. Nucleic Acids Res. 50,
D439–D444 (2022).
93.
Mirdita, M. et al. Colabfold: making protein folding accessible to
all. Nat. methods 19, 679–682 (2022).
94.
Pettersen, E. F. et al. Ucsf chimera-a visualization system for
exploratory research and analysis. J. Computat. Chem. 25,
1605–1612 (2004).
95.
Qi, Y. et al. Charmm-gui martini maker for coarse-grained simu-
lations with the martini force field. J. Chem. Theory Comput. 11,
4486–4494 (2015).
96.
Borges-Araújo, L., Souza, PauloC. T., Fernandes, F. ábio & Melo, M.
N. Improved parameterization of phosphatidylinositide lipid
headgroups for the martini 3 coarse-grain force field. J. Chem.
Theory Comput. 18, 357–373 (2021).
97.
Bocharov, E. V. et al. Spatial structure and ph-dependent con-
formational diversity of dimeric transmembrane domain of the
receptor tyrosine kinase epha1. J. Biol. Chem. 283,
29385–29395 (2008).
98.
Bocharov, E. V. et al. Alternative packing of egfr transmembrane
domain suggests that protein–lipid interactions underlie signal
conduction across membrane. Biochimica. et Biophysica. Acta
(BBA) Biomembranes 1858, 1254–1261 (2016).
99.
Hub, J. S., De Groot, B. L. & Spoel, Davidvander A free weighted
histogram analysis implementation including robust error and
autocorrelation estimates. J. Chem. Theory Comput. 6,
3713–3720 (2010).
100. Grudinin, S., Garkavenko, M. & Kazennov, A. Pepsi-SAXS: An
adaptive method for rapid and accurate computation of small-
angle X-ray scattering profiles. Acta Crystallogr. Section D Struct.
Biol. 73, 449–464 (2017).
101.
Pesce, F. & Lindorff, K. Refining conformational ensembles of
flexible proteins against small-angle x-ray scattering data. Bio-
phys. J. 120, 5124–5135 (2021).
102.
Pedregosa, F. et al. Scikit-learn: machine learning in python. J.
Mach. Learn. Res. 12, 2825–2830 (2011).
103.
Hansen, S. Bayesian estimation of hyperparameters for indirect
fourier transformation in small-angle scattering. J. Appl. Crystal-
logr. 33, 1415–1421 (2000).
104.
Larsen, H. A. & Pedersen, M. C. Experimental noise in small-angle
scattering can be assessed using the bayesian indirect fourier
transformation. J. Appl. Crystallogr. 54, 1281-1289 (2021).
105.
Tesei, G.et al. DEER-PREdict: Software for efficient calculation of
spin-labeling EPR and NMR data from conformational ensembles.
PLoS Comput. Biol. 17, e1008551 2021.
106.
Polyhach, Y., Bordignon, E. & Jeschke, G. Rotamer libraries of spin
labelled cysteines for protein studies. Phys. Chem. Chem.Phys. 13,
2356–2366 (2011).
107.
Iwahara, J., Schwieters, C. D. & Clore, G. M. Ensemble approach
for NMR structure rrefinement against 1H paramagnetic relaxation
enhancement data arising from a flexible paramagnetic group
aattached to a macromolecule. J. Am. Chem. Soc. 126,
5879–5896 (2004).
108.
Gillespie, J. R. & Shortle, D. Characterization of long-range struc-
ture in the denatured state of staphylococcal nuclease. J. Mol.
Biol. 268, 170–184 (1997).
109.
Battiste, J. L. & Wagner, G. Utilization of site-directed spin labeling
and high-resolution heteronuclear nuclear magnetic resonance
for global fold determination of large proteins with limited nuclear
overhauser effect data. Biochemistry 39, 5355–5365 (2000).
110.
Petoukhov, M. V., Konarev, P. V., Kikhney, A. G. & Svergun, D. I.
ATSAS 2.1 towards automated and web-supported small-angle
scattering data analysis. J. Appl. Crystallogr. 40, s223—-s228
(2007).


## PDF第17页 · article


<!-- doc_0b7f41f5a422:p017:b000 | references_candidate | hold -->

111.
Scherer, M. K. et al. PyEMMA 2: A software package for estimation,
validation, and analysis of Markov models. J. Chem. Theory Com-
put. 11, 5525–5542 (2015).
112.
Michaud, N., Denning, E. J., Woolf, T. B. & Beckstein, O. MDAna-
lysis: A toolkit for the analysis of molecular dynamics simulations.
J. Comput. Chem. 32, 2319–2327 (2011).


<!-- doc_0b7f41f5a422:p017:b001 | back_matter_candidate | hold -->

Acknowledgements
We acknowledge the use of computational resources from Computer-
ome 2.0, the ROBUST Resource for Biomolecular Simulations (sup-
ported by the Novo Nordisk Foundation grant no. NF18OC0032608),
and the core facility for biocomputing at the Department of Biology. This
research was supported by the Lundbeck Foundation BRAINSTRUC
initiative (R155-2015-2666 to K.L.-L.) and the PRISM (Protein Interactions
and Stability in Medicine and Genomics) centre funded by the Novo
Nordisk Foundation (NNF18OC0033950, to K.L.-L.). SV and AK
acknowledge support by the Swiss National Science Foundation
through the National Center of Competence in Research Bio-Inspired
Materials. This work was supported by grants from the Swiss National
Supercomputing Centre (CSCS) under project ID s1176 and s1251. This
project has received funding from the European Research Council (ERC)
under the European Union’s Horizon 2020 research and innovation
programme (Grant agreement No. 803952 to SV).


<!-- doc_0b7f41f5a422:p017:b002 | back_matter_candidate | hold -->

Author contributions
F.E.T., S.V. and K.L.-L. conceived the overall study. F.E.T and T.S. per-
formed and analysed simulations of proteins in water under the super-
vision of K.L.-L., and A.K. and S.S. performed and analysed simulations of
proteins interacting with membranes under the supervision of S.V. F.E.T.
wrote the first draft of the manuscript with input from K.L.-L. All authors
contributed to the writing of the manuscript.


<!-- doc_0b7f41f5a422:p017:b003 | back_matter_candidate | hold -->

Competing interests
K.L.-L. holds stock options in and is a consultant for Peptone Ltd. All
other authors declare no competing interests.


<!-- doc_0b7f41f5a422:p017:b004 | back_matter_candidate | hold -->

Additional information
Supplementary information The online version contains
supplementary material available at
https://doi.org/10.1038/s41467-024-50647-9.


<!-- doc_0b7f41f5a422:p017:b005 | back_matter_candidate | hold -->

Correspondence and requests for materials should be addressed to
F. Emil Thomasen, Stefano Vanni or Kresten Lindorff-Larsen.


<!-- doc_0b7f41f5a422:p017:b006 | back_matter_candidate | hold -->

Peer review information Nature Communications thanks Gül Zerze and
the other, anonymous, reviewers for their contribution to the peer review
of this work. A peer review file is available.


<!-- doc_0b7f41f5a422:p017:b007 | back_matter_candidate | hold -->

Reprints and permissions information is available at
http://www.nature.com/reprints


<!-- doc_0b7f41f5a422:p017:b008 | back_matter_candidate | hold -->

Publisher’s note Springer Nature remains neutral with regard to jur-
isdictional claims in published maps and institutional affiliations.


<!-- doc_0b7f41f5a422:p017:b009 | back_matter_candidate | hold -->

Open Access This article is licensed under a Creative Commons
Attribution-NonCommercial-NoDerivatives 4.0 International License,
which permits any non-commercial use, sharing, distribution and
reproduction in any medium or format, as long as you give appropriate
credit to the original author(s) and the source, provide a link to the
Creative Commons licence, and indicate if you modified the licensed
material. You do not have permission under this licence toshare adapted
material derived from this article or parts of it. The images or other third
party material in this article are included in the article’s Creative
Commons licence, unless indicated otherwise in a credit line to the
material. If material is not included in the article’s Creative Commons
licence and your intended use is not permitted by statutory regulation or
exceeds the permitted use, you will need to obtain permission directly
from the copyright holder. To view a copy of this licence, visit http://
creativecommons.org/licenses/by-nc-nd/4.0/.


<!-- doc_0b7f41f5a422:p017:b010 | back_matter_candidate | hold -->

© The Author(s) 2024
