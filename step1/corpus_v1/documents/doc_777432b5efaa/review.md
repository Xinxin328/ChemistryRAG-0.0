# doc_777432b5efaa

> 自动解析稿；未完成领域专家审核。PDF页序从1开始，文本块不是Step 2检索切块。


## PDF第1页 · article


<!-- doc_777432b5efaa:p001:b000 | body_candidate | candidate_not_approved -->

Article
https://doi.org/10.1038/s41467-024-48609-2
A reactive neural network framework for
water-loaded acidic zeolites


<!-- doc_777432b5efaa:p001:b001 | body_candidate | candidate_not_approved -->

Andreas Erlebach
1
, Martin Šípka1,2, Indranil Saha1, Petr Nachtigall1,3,
Christopher J. Heard
1 & Lukáš Grajciar
1


<!-- doc_777432b5efaa:p001:b005 | body_candidate | candidate_not_approved -->

Received: 12 July 2023


<!-- doc_777432b5efaa:p001:b006 | body_candidate | candidate_not_approved -->

Accepted: 1 May 2024


<!-- doc_777432b5efaa:p001:b002 | body_candidate | candidate_not_approved -->

Under operating conditions, the dynamics of water and ions confined within
protonic aluminosilicate zeolite micropores are responsible for many of their
properties, including hydrothermal stability, acidity and catalytic activity.
However, due to high computational cost, operando studies of acidic zeolites
are currently rare and limited to specific cases and simplified models. In this
work, we have developed a reactive neural network potential (NNP) attempt-
ing to cover the entire class of acidic zeolites, including the full range of
experimentally relevant water concentrations and Si/Al ratios. This NNP has
the potential to dramatically improve sampling, retaining the (meta)GGA DFT
level accuracy, with the capacity for discovery of new chemistry, such as col-
lective defect formation mechanisms at the zeolite surface. Furthermore, we
exemplify how the NNP can be used as a basis for further extensions/
improvements which include data-efficient adoption of higher-level (hybrid)
references via Δ-learning and the acceleration of rare event sampling via
automatic construction of collective variables. These developments represent
a significant step towards accurate simulations of realistic catalysts under
operando conditions.


<!-- doc_777432b5efaa:p001:b007 | body_candidate | candidate_not_approved -->

Check for updates


<!-- doc_777432b5efaa:p001:b003 | body_candidate | candidate_not_approved -->

Zeolites are a class of microporous aluminosilicates with tremendous
structural and chemical diversity, which originates from the myriad
stable three-dimensional arrangements of covalently connected silica/
alumina tetrahedra. This makes zeolites a versatile material class with
applications ranging from thermal energy storage to gas separation
and
water
purification,
but
predominantly
in
heterogeneous
catalysis1,2. The presence of aluminum, and in particular the necessary
charge compensation add another layer of complexity to the structural
characterization of these materials but are crucial to the catalytic
function of zeolites. For example, the proton-exchanged aluminosili-
cate zeolites, i.e., Brønsted acidic site (BAS) zeolites, are one of the
cornerstones of industrial petrochemical processes3. Recently, great
experimental and theoretical efforts have been made to go beyond the
traditional applications of zeolites, for example in converting sus-
tainable bio-feedstocks into chemicals4–6.


<!-- doc_777432b5efaa:p001:b004 | body_candidate | candidate_not_approved -->

A further critical consideration for both existing and emerging
applications is the interaction between BAS zeolites and water. This
relationship governs many features of BAS zeolites including (i) proton
solvation, and thus acidity7,8, (ii) hydrolytic bond dissociation and
defect formation, which controls catalyst durability and activity9, (iii)
water mobility and clustering in zeolite pores10, and (iv) the synthesis
of zeolites from precursor gels containing silica fragments, water and
cations11. Owing to the microporous nature of zeolites, this interaction
is not adequately viewed as a simple bulk-liquid interface, but rather a
collection of complex binding, clustering, exchange, and reaction
steps between variously sized water clusters and an inhomogeneous
surface that is complicated by topology-dependent confinement
effects12. As a result, the proper mechanistic understanding of BAS-
water-zeolite interactions is still lacking, limited to either static calcu-
lations at ultra-high vacuum conditions13,14 or exploratory (ab initio)


<!-- doc_777432b5efaa:p001:b008 | body_candidate | candidate_not_approved -->

1Department of Physical and Macromolecular Chemistry, Faculty of Sciences, Charles University, Hlavova 8, 128 43 Prague 2, Czech Republic. 2Mathematical
Institute, Faculty of Mathematics and Physics, Charles University, Sokolovská 83, 186 75 Prague, Czech Republic. 3Deceased: Petr Nachtigall.


<!-- doc_777432b5efaa:p001:b009 | body_candidate | candidate_not_approved -->

e-mail: andreas.erlebach@natur.cuni.cz; lukas.grajciar@natur.cuni.cz


## PDF第2页 · article


<!-- doc_777432b5efaa:p002:b000 | body_candidate | candidate_not_approved -->

dynamical simulations of narrow scope15–18. These investigations
demonstrate the importance of capturing dynamics under operating
conditions, being able to discover unexpected reaction mechanisms
and defective species that hitherto eluded structural identification, but
are not sufficiently economical for a global exploration of structural
and reactive space.
A standard tool for accelerating the reactive sampling in zeolite-
water systems, and thus reaching experimentally relevant timescale or
realistic levels of model complexity is the class of reactive analytical
potentials, for example, ReaxFF19. However, due to their fixed func-
tional form, these potentials have limited transferability to systems
with different chemical composition20. Therefore, they frequently
require re-parameterization for a specific system for fine-tuning21. An
emerging alternative to analytical force fields is represented by
machine learning potentials (MLPs), which interpolate the potential
energy surface (PES) at the level of an ab initio training set22–24.
Two paradigms dominate the MLP field currently: (i) training of
universal MLP that cover large parts of the chemical space with dozens
of elements, but with limited coverage of the configuration space, e.g.,
not considering all relevant chemical reactions with the associated
transition states, e.g., OC22, CHGNet, and others25–29, and (ii) active-
learning procedures to develop system-specific MLPs to accelerate


<!-- doc_777432b5efaa:p002:b028 | body_candidate | candidate_not_approved -->

a


<!-- doc_777432b5efaa:p002:b022 | body_candidate | candidate_not_approved -->

Ab initio MD
PBE+D3(BJ)


<!-- doc_777432b5efaa:p002:b026 | body_candidate | candidate_not_approved -->

Generalization tests
(biased) MD, NEB


<!-- doc_777432b5efaa:p002:b025 | body_candidate | candidate_not_approved -->

ML CV
construction
Δ-Learning
ωB97X-D3(BJ)


<!-- doc_777432b5efaa:p002:b023 | body_candidate | candidate_not_approved -->

Subsampling
SOAP-FPS


<!-- doc_777432b5efaa:p002:b031 | body_candidate | candidate_not_approved -->

Database
SCAN+D3(BJ)


<!-- doc_777432b5efaa:p002:b027 | body_candidate | candidate_not_approved -->

Learned representations


<!-- doc_777432b5efaa:p002:b024 | body_candidate | candidate_not_approved -->

NNP training (SchNet)


<!-- doc_777432b5efaa:p002:b029 | body_candidate | candidate_not_approved -->

b


<!-- doc_777432b5efaa:p002:b017 | body_candidate | candidate_not_approved -->

Increasing H2O content


<!-- doc_777432b5efaa:p002:b003 | body_candidate | candidate_not_approved -->

(Alumino)silicate
zeolites


<!-- doc_777432b5efaa:p002:b016 | body_candidate | candidate_not_approved -->

Increasing
Al2O3 content


<!-- doc_777432b5efaa:p002:b009 | body_candidate | candidate_not_approved -->

25


<!-- doc_777432b5efaa:p002:b019 | body_candidate | candidate_not_approved -->

SiO2


<!-- doc_777432b5efaa:p002:b002 | body_candidate | hold -->

Al2O3 content
[mol%]


<!-- doc_777432b5efaa:p002:b008 | body_candidate | candidate_not_approved -->

20


<!-- doc_777432b5efaa:p002:b020 | body_candidate | candidate_not_approved -->

FAU (Si/Al=47)
+4 H2O


<!-- doc_777432b5efaa:p002:b007 | body_candidate | candidate_not_approved -->

15


<!-- doc_777432b5efaa:p002:b006 | body_candidate | candidate_not_approved -->

10


<!-- doc_777432b5efaa:p002:b005 | body_candidate | candidate_not_approved -->

5


<!-- doc_777432b5efaa:p002:b004 | body_candidate | candidate_not_approved -->

0


<!-- doc_777432b5efaa:p002:b015 | body_candidate | candidate_not_approved -->

• H2O (bulk)
• H2O (cluster)
• α-Al(OH)3
• γ-AlO(OH)
• Al2O3 (α and θ)


<!-- doc_777432b5efaa:p002:b021 | body_candidate | candidate_not_approved -->

FAU (Si/Al=47)
+1 H2O


<!-- doc_777432b5efaa:p002:b018 | body_candidate | candidate_not_approved -->

Al2O3


<!-- doc_777432b5efaa:p002:b032 | caption_candidate | candidate_not_approved -->

Fig. 1 | Training and testing of general BAS zeolite NNPs. a Computational
workflow for the creation of the SCAN+D3(BJ) database using subsets of ab initio
molecular dynamics (MD) trajectories selected by Farthest Point Sampling (FPS)
with the smooth overlap of atomic positions (SOAP) descriptor. The generality of
the NNPs was tested by (biased) MD and nudged-elastic band (NEB) calculations.
The end-to-end learned representations are used for Δ-learning and construction of


<!-- doc_777432b5efaa:p002:b001 | body_candidate | candidate_not_approved -->

simulations for a specific model or thermodynamic state point30–32,
which capture the details of the PES, including transition states, but
have little or no transferability to systems with different chemical
composition. The universal MLPs, trained on very large datasets (few
million data points), are constructed as highly transferable, but
approximate models, meant for initial screening, typically with a need
for further fine-tuning before being used for production runs. Also,
commonly, the universal MLPs are trained on datasets comprising only
close-to-equilibrium structures25,27–29, hence caution is needed when
applying them to activated events. On the other hand, the system-
specific MLPs are able to achieve quantitative accuracy with respect to
their reference level, even considering highly activated events, and
being typically trained on only hundreds to low thousands of data
points. However, their applicability is limited only to the specific sys-
tem of interest. Hence, MLPs that are able to simultaneously cover the
broad chemical and configurational space needed for a class of
materials such as BAS zeolites, including the complexity of framework
and water-framework-based highly activated reactive transitions, are
currently missing.
In this work, we developed reactive global neural network
potentials (NNP) for an entire material class, namely, BAS zeolites. The
breadth of chemical and configurational space spanned by the training


<!-- doc_777432b5efaa:p002:b030 | body_candidate | candidate_not_approved -->

c


<!-- doc_777432b5efaa:p002:b014 | body_candidate | candidate_not_approved -->

FAU (Si/Al=47)
+48 H2O


<!-- doc_777432b5efaa:p002:b011 | body_candidate | candidate_not_approved -->

FAU (Si/Al=1)
+48 H2O


<!-- doc_777432b5efaa:p002:b010 | body_candidate | candidate_not_approved -->

MFI (2D)
+165 H2O


<!-- doc_777432b5efaa:p002:b012 | body_candidate | candidate_not_approved -->

Si(OH)4
+96 H2O
Al(OH)3
+96 H2O


<!-- doc_777432b5efaa:p002:b013 | body_candidate | candidate_not_approved -->

GIS(T=3000K) +24 H2O


<!-- doc_777432b5efaa:p002:b033 | body_candidate | candidate_not_approved -->

ML collective variables (ML CV). b t-distributed stochastic neighbor embedding (t-
SNE) plot of the average representation vectors of all configurations in the training
database (color codes shown on the left). Generalization tests are highlighted in red
(Si: yellow, Al: gray, O: red, H: white). c Reaction energy error distribution ΔEr (see
Eq 1) of the NNPs in comparison with ReaxFF58.


## PDF第3页 · article


<!-- doc_777432b5efaa:p003:b000 | body_candidate | candidate_not_approved -->

database (see Fig. 1 and Supplementary Figs. 1–2) as well as a con-
sistently good performance of the NNPs in a battery of generalization
and transferability tests considering multiple unseen zeolitic frame-
works, various water loadings, and Si/Al ratios, indicates that these
potentials are indeed able to capture large portions of the configura-
tional and chemical space ranging from dense silica and alumina
polymorphs, through water-containing BAS zeolites of varying Si/Al
ratios, to bulk water and water gas-phase clusters. In addition, gen-
eralization tests showed hitherto unseen chemical species and pro-
cesses, including a collective hydrolysis mechanism at the surface of a
zeolite nanosheet. Finally, we show that the learned representations of
the NNP baseline models can be used for data-efficient learning of
higher (hybrid) DFT level corrections (Δ-learning)33 for specific use
cases, in addition to developing machine-learned collective variables
for the acceleration of rare event sampling34.


<!-- doc_777432b5efaa:p003:b001 | body_candidate | candidate_not_approved -->

Results
Database generation and training of the general BAS
zeolite NNPs
One of the challenges in training general NNPs for a material class is
creating a training database that captures relevant parts of the con-
figuration
and
chemical
space.
The
computational
procedure
employed in this work is summarized in Fig. 1a. The bulk of the data-
base is derived from 500 short (10 ps) ab initio molecular dynamics
(AIMD) trajectories (at PBE + D3(BJ) level)35–37 using a set of BAS zeolite
models. This structure set contains 150 zeolites constructed using ten
topologies (three existing and seven hypothetical) with varying Si/Al
ratios (~1–32, only with Löwenstein pairs) and water loadings (from 0
to ~1.1 g cm−3) at three temperatures ranging from 1200 K to 3600 K
(see Supplementary Table 1). The seven hypothetical zeolite frame-
works were selected from a siliceous zeolite database38 by Farthest
Point Sampling (FPS)39,40 using the smooth overlap of atomic positions
(SOAP)41 kernel as metric to obtain configurations with structurally
distinct atomic environments (see “Methods” section and Supple-
mentary methods). We also added three existing zeolites with different
framework densities (14.9–20.5 Si nm−3) and a low-density, two-
dimensional silica bilayer to further diversify the initial configura-
tions in terms of atomic density and structure (see Supplementary
methods). The chosen structures cover a broad range of zeolite ring
topologies from 3-membered rings all the way 14-membered rings and
are available under: https://doi.org/10.5281/zenodo.10361794. The
AIMD simulations were performed on a wide temperature range (see
above) to sample low- and high-energy parts of the PES which is a
standard procedure to sample reactive, rare events in an unbiased way
(see “Methods” section and Supplementary Methods)38,42–44. During
these high-temperature AIMD simulations a number of distinct bond-
breaking events were observed, such as Si–O/Al–O bond hydrolysis,
generation of hydroxonium/hydroxide species or generation of other
defective species with increased Al/Si coordination.
In addition, nine AIMD runs were performed for bulk water at
three
densities
(0.9–1.1 g cm−3)
and
at
three
temperatures
(300–900 K). All AIMD trajectories were then subsampled by SOAP-
FPS. We also subsampled (using SOAP-FPS) AIMD trajectories of zeolite
CHA taken from our previous works on non-Löwenstein pairs (Al-O-Al)
with various water loadings (0, 1, 15 water molecules)45 and biased
AIMD runs of Si-O(H) and Al-O(H) bond cleavage mechanisms15. These
structures were used for SCAN+D3(BJ)46 single-point (SP) calculations
to create the bulk of the training database. We note that the enhanced
sampling AIMD runs make up only a small portion of our dataset, as
our aim was to allow for unbiased exploration of the phase space,
allowing for the “discovery" of a priori unknown reactive mechanisms
in such complex environments. However, the inclusion of the biased
AIMD runs in the dataset is important and computationally efficient
when generating training data for system-specific/reaction-specific
MLPs47–49. To systematically sample states close to the equilibrium


<!-- doc_777432b5efaa:p003:b002 | body_candidate | candidate_not_approved -->

structures, lattice deformations (see Supplementary Methods and
Methods section) were applied to the optimized structures of the BAS
zeolite models mentioned above, and these structures were then used
for SCAN+D3(BJ) single-point (SP) calculations. Finally, to further
diversify the database, the same lattice deformations were used for
alumina and ice polymorphs as well as water clusters50 (see “Methods”
section).
The resulting database contains 248,439 structures which is much
larger compared to datasets used typically to train MLPs for specific
systems/reactions (e.g., those with fixed chemical composition)30,31 yet
much smaller than databases (e.g., OC22)26 that aim to span the whole
periodic table containing millions of DFT data points. We trained (an
ensemble of six) SchNet-based potentials using a well-tested setup of
hyperparameters38,48,51 which provides the best performance also
herein (see Supplementary Fig. 3 and “Methods” section for details on
hyperparameter testing). The trained NNPs achieve an average test
root mean square errors (RMSE) of 5.3 meV atom−1 and 186 meV Å−1 for
energies and forces, respectively (see Supplementary Table 2). These
errors are similar to other reactive (rotationally invariant) MLPs42,44,52


<!-- doc_777432b5efaa:p003:b003 | body_candidate | candidate_not_approved -->

and about the same as for our previously developed silica NNPs38. Note
also that such errors are not larger than the errors between two dif-
ferent “flavors" of the (meta)GGA exchange-correlation DFT func-
tionals (see, e.g., Supplementary Table 4 in ref. 38 comparing the
energy and force errors of PBE and SCAN functionals). This indicates
that the trained NNPs are expected to retain the (meta)GGA DFT level
of accuracy. With the adoption of the new generation of rotationally
equivariant NNPs one can expect the training errors to drop few-
fold53–55, getting the trained NNPs closer to a specific reference level
used for their training, i.e., the SCAN-D3(BJ) level herein. Nevertheless,
the performance tests of the herein-trained NNPs for reactive events
and various near-equilibrium properties in this work (see below) show
that these errors do not compromise the value of the potentials for
application to zeolite problems, retaining the intended (meta)GGA
DFT quality.
Figure 1 b provides a low-dimensional representation of the
training database. It shows a t-distributed stochastic neighbor
embedding (t-SNE)56 plot of the averaged SchNet representation vec-
tors (see Supplementary methods) to visualize the structural and
chemical diversity of the training database, ranging from water-free
alumina and silica systems through various water-loaded BAS zeolites
to bulk water and small clusters. The t-SNE components of the aver-
aged SchNet representations change smoothly with the chemical
composition of the structures as well as with their total energy (see
Supplementary Fig. 2). In addition, all generalization tests (see below)
lie within the generated interpolation grid of the database and cover a
wide range of application cases for zeolite modeling.


<!-- doc_777432b5efaa:p003:b004 | body_candidate | candidate_not_approved -->

Generalization tests and exploration of configuration space
To properly test the generalization abilities of the trained NNPs, we
employed a series of simulations for systems outside of the training
domain (OOD or generalization tests), i.e., including: (i) MD simula-
tions at ambient conditions that probe the performance of NNPs for
close-to-equilibrium structures and (ii) high-temperature MD simula-
tions (supplemented by nudged-elastic band (NEB) transition path
searches) to assess the NNP quality for highly activated, reactive events
(see “Methods” section). In these MD simulations, the NNP forces were
used to propagate the systems in time and DFT single-point (SP) cal-
culations were carried out for configurations uniformly sampled from
the MD trajectory. In addition, we have carried out further validations
(most of them of OOD nature), in which we have driven the calcula-
tions (biased and equilibrium MD as well as geometry optimization)
using both the DFT and NNP forces and compared their performance
on an equal footing for multiple properties (densities, lattice para-
meters, adsorption energies, free energy profiles, etc.) - we defer fur-
ther discussion of these validations to the sections “Sampling


## PDF第4页 · article


<!-- doc_777432b5efaa:p004:b000 | body_candidate | candidate_not_approved -->

equilibrium properties" and “NNP robustness at high temperatures"
below. The systems considered in generalization tests sample the
chemical and structural space of (water-loaded) BAS zeolites (see
Fig. 1b) varying in water and aluminum content, as well as in the zeolite
topology (FAU, GIS, and MFI zeolite frameworks which are not seen
during the training) and dimensionality of the BAS systems (three-
dimensional crystal, zeolite layer or a zeolitic molecular fragment
interacting with bulk water). Here, we focus on the overall perfor-
mance of our trained NNP in these generalization tests. To quantify the
NNP accuracy and generalization capability, we use two energy error
metrics to compare NNP (and ReaxFF) energies with DFT: a reaction
energy error ΔEr and a relative energy error ΔΔE. Firstly, we define the
reaction energy Er of the hypothetical formation reaction:


<!-- doc_777432b5efaa:p004:b001 | body_candidate | candidate_not_approved -->

xSiO2 + y
2 Al2O3 + z
2 H2OðgÞ ! SixAlyHzO2x + 1:5y + 0:5z
ð1Þ


<!-- doc_777432b5efaa:p004:b002 | body_candidate | candidate_not_approved -->

with α-quartz, corundum (α-Al2O3), and a single water molecule in the
gas phase as reference structures. This reaction energy is used for
calculation of the NNP (and ReaxFF) error ΔEr with respect to the DFT
reference level (here: SCAN+D3(BJ)) using the DFT SP calculations of
the subsampled NNP trajectories. Adoption of ΔEr allows for bench-
marking methods across a broader (BAS zeolite) chemical space, as
exemplified by Hautier et al.57. Alternatively, we also used relative
energies ΔE with respect to a reference configuration with the same
chemical composition, e.g., the initial structure of an MD trajectory or
NEB calculation (see Supplementary Table 3), to define the relative
energy error ΔΔE. This metric only quantifies energy errors within the
same system but not across the chemical space. Obviously, the force
errors as intensive properties are independent of the reference and can
be compared directly across the chemical space. Table 1 summarizes
the RMSEs of energies and forces for all test cases (2700 structures in
total) of the NNP with respect to SCAN+D3(BJ) reference and Fig. 1c
shows the total energy error ΔEr distribution (see Supplementary Fig. 4
for ΔEr and ΔΔE distributions for each system separately). Fig. 1c (and
Supplementary Table 3) also show the performance of the standard
reactive analytical force field ReaxFF specialized for water-loaded BAS
zeolite systems58.
The total NNP errors are similar to other state-of-the-art (rota-
tionally invariant) MLPs38,42,44 for the modeling of reactive events. More
importantly, the NNP calculated reaction energies Er are consistent
over the entire range of chemical BAS zeolite compositions and con-
figurations. Only in the case of GIS(T = 3000K) + 24H2O, the energy
and force errors about twice as high compared to the other test cases.
Such higher errors were also obtained for MLPs when applied to
simulations with a large number of reactive events at extreme
temperatures38,42. To put these NNP errors in context, note that stan-
dard GGA-level DFT functionals show, for 27 formation reactions that
involve silica, an RMSE of about 28 meV atom−1 with respect to
experiment57. Therefore, the NNPs safely retain the metaGGA-level DFT


<!-- doc_777432b5efaa:p004:b005 | caption_candidate | candidate_not_approved -->

Table 1 | Root mean square errors of the NNP reaction ener-
gies ΔEr (see Eq 1) [meV atom−1] and forces [eV Å−1] with
respect to the SCAN+D3(BJ) reference for the test cases
shown in Fig. 2


<!-- doc_777432b5efaa:p004:b006 | body_candidate | candidate_not_approved -->

Generalization test case
Energy
Forces


<!-- doc_777432b5efaa:p004:b007 | body_candidate | candidate_not_approved -->

FAU(Si/Al = 1) + 48H2O
0.9
0.11


<!-- doc_777432b5efaa:p004:b008 | body_candidate | candidate_not_approved -->

FAU(Si/Al = 47) + nH2O
2.4
0.07


<!-- doc_777432b5efaa:p004:b009 | body_candidate | candidate_not_approved -->

Si(OH)4 + 96H2O
4.1
0.12


<!-- doc_777432b5efaa:p004:b010 | body_candidate | candidate_not_approved -->

Al(OH)3 + 96H2O
4.1
0.12


<!-- doc_777432b5efaa:p004:b011 | body_candidate | candidate_not_approved -->

GIS(T = 3000K) + 24H2O
10.0
0.28


<!-- doc_777432b5efaa:p004:b012 | body_candidate | candidate_not_approved -->

MFI(2D) + 165H2O
1.4
0.16


<!-- doc_777432b5efaa:p004:b013 | body_candidate | candidate_not_approved -->

Average
3.8
0.11


<!-- doc_777432b5efaa:p004:b003 | body_candidate | candidate_not_approved -->

quality for the description of the water-loaded BAS zeolite systems. In
addition, we have also tested, whether the NNP reproduces the DFT
potential energy surface consistently across the configurational space.
For this purpose, we evaluated the covariance between the force
(energy) errors and the total forces (and energies) from the explicit
DFT calculations (see Supplementary Table 3). The average covariance
(averaged overall generalizations tests) between the actual forces (at
DFT) and the NNP error in forces is small (0.13), which indicates that
errors in forces are mostly random (the largest force covariance was
obtained for FAU(Si/Al = 1) + 48H2O system reaching 0.24), and largely
independent of the configurations sampled. This shows that the NNP is
not expected to bias the sampling of the configurational space,
representing correctly the (average) curvature (structure) of the
reference potential energy surface. We also note that MLPs with about
the same force accuracy were shown to accurately reproduce equili-
brium properties such as vibrational density of states38,42.


<!-- doc_777432b5efaa:p004:b004 | body_candidate | candidate_not_approved -->

Sampling of equilibrium properties. The dynamic behavior of zeolite-
confined water-containing solvated protons is of high interest due to
the (potential) applications of zeolites in water purification10,59, heat
storage60 or reaction optimization under humid conditions (such as
biomass conversion)7. The ability to realistically model the (water-
loaded) BAS systems close-to equilibrium is crucial for understanding
of many of their signature properties such as acidity, (water) adsorp-
tion and diffusion, or relative stability as a function of topology, water
content, and aluminum distribution and concentration.
The role of water loading and aluminum concentration was pro-
bed using equilibrium MD simulations of water-loaded zeolite with
FAU (faujasite) topology (see “Methods” section for details about the
model generation) - an industrially important zeolite topology unseen
in the NNP training - under standard conditions (300 K). We con-
sidered model systems with the (theoretically) lowest and highest
possible Si/Al ratios in a (primitive) FAU unit cell, namely, a single
Brønsted acid site (BAS) with Si/Al = 47 and Si/Al = 1 according to
Löwenstein’s rule that prohibits the formation of Al–O–Al pairs. In the
case of Si/Al = 47 (FAU(Si/Al = 47) + nH2O), three water loadings n were
tested, fromsinglewater through a water tetramer to fullwater loading
of FAU with 48 water molecules (approximate water density of
1 g cm−3). For Si/Al = 1, full water loading with 48 molecules per FAU
unit cell was chosen to focus onextensive sampling of BAS protonation
and deprotonation events, a key reactive event characterizing these
strong solid acids.
In the case of the FAU (Si/Al = 47) model, the single water mole-
cule (n = 1) remains adsorbed at the BAS throughout the 1 ns MD
simulation, in line with the very strong interaction between BAS and
water molecule. This strong binding is characterized by the water
adsorption energy of approx. −79 kJ mol−1 calculated here using NNP
(evaluated as an average over the MD trajectory) - this strong stabili-
zation is in qualitative agreement with the static single water adsorp-
tion energies in CHA zeolite reported in the literature ranging from
−50 to almost −100 kJ mol−1 depending on the type of exchange-
correlation DFT functional adopted61. We also quantified the degree of
solvation by calculating the minimum distance of Al-OFW-Si framework
oxygens to all hydrogen atoms (see Supplementary Fig. 5). The proton
was considered solvated if it is closer to a water oxygen than to Al-OFW-
Si. Only very few solvated states (less than 3% of the trajectory) were
observed during the 1 ns run, in line with previous (shorter) AIMD
simulations at the DFT level for FAU and CHA zeolite17,45. However, the
water tetramer (n=4) is already able to deprotonate the BAS, but
similarly to single water, the tetramer stays close to the framework Al
during the 1 ns MD trajectory (on average 3.1 Å between Al and the
cluster center-of-mass, see Supplementary Fig. 5). At full water loading
(n = 48), the proton rapidly leaves the BAS and stays solvated with an
average distance of 7.3 Å (ranging from 3 to 10 Å) from the Al-OFW-Si
(see
Supplementary
Fig.
5).
Importantly,
both
the
degree
of


## PDF第5页 · article


<!-- doc_777432b5efaa:p005:b000 | body_candidate | candidate_not_approved -->

deprotonation and the distance of the proton from the BAS as a
function of water loading are in very good agreement with the biased
AIMD simulations of Grifoni et al. for protonic FAU zeolite17. However,
the evaluation of the confined water dynamics herein is hindered by
finite-size effects, due to a small primitive cell of FAU chosen primarily
for benchmarking purposes. Hence, we refer the interested reader to
our preliminary work62 using the NNPs presented here on water dif-
fusion in FAU using an appropriately sized FAU unit cell (cubic cell with
edge length of 25 Å) that is prohibitively large for carrying out routine
DFT calculations. A particularly challenging case is the interaction of
water with the framework of FAU with Si/Al = 1, owing to the large
number of BAS and complex water-mediated communication between
acid sites. Despite the fact that the MD trajectory contains several
protonation and deprotonation events, the errors of the NNP for this
challenging case increase only mildly (see Table 1) and are well below
the test errors for the training database (see above). Thus we conclude
that the NNP is able to reproduce the solvation behavior of zeolites
across a wide space of Si/Al ratios and water loadings.
To check the NNP generality further, we employed the “inverse"
models to water-loaded zeolites, namely the fragments of zeolites
(silicic acid Si(OH)4 and aluminum hydroxide Al(OH)3) solvated in
bulk-like water (using a simulation box containing 96 water mole-
cules). Such systems are relevant for modeling potential precursors of
zeolite synthesis or products of zeolite degradation in hot liquid water
(de-silication and de-alumination)5,9,63,64. Since both processes take
place under rather harsh hydrothermal conditions (temperature above
100 °C and pressure above 10 bars), the test simulations were carried
out at 500 K. In both cases, the NNPs accurately reproduce the SCAN
+D3(BJ) energies and forces. Similar to the previously discussed system
FAU(Si/Al = 1) + 48H2O, the NNP energy errors (4 meV atom−1) are
mainly connected to the offset of Er (see Supplementary Fig. 4).
Besides the generalization tests above, which were based on NNP-
driven MD simulations subsampled with DFT single points, we also
considered three other OOD tests, which compared DFT-driven
simulations (MD and geometry optimizations) with the NNP single
points and geometry optimizations. First, following the geometry
optimizations both at the reference DFT (SCAN+D3(BJ)) and the NNP
level we evaluated their performance in a “head-to-head" fashion for
multiple properties (energies, densities, average Si-O bond distances,
lattice parameters) of the small set of purely siliceous zeolites for
which the corresponding experimental data are known (see Supple-
mentary Table 4). The average results (based on mean absolute
deviation (MAD)) show that the NNP provides essentially identical
values to the reference DFT for lattice parameters and average Si-O
bond distances, slightly underestimates the density (by 0.1 Si nm−3


<!-- doc_777432b5efaa:p005:b001 | body_candidate | candidate_not_approved -->

mostly due to a poorer description of the dense silica polymorphs) and
slightly improves (compared to experimental data) the relative stabi-
lities (by 0.7 kJ mol−3 Si). This dataset allowed us also to compare the
performance of the current NNP to our original NNP trained only using
all-silica data38; despite covering broader chemical space, the current
NNP show similar performance, which we relate to a more diverse set
of silicon and oxygen local atomic environments (including those of
all-silica nature) included in the current database. Next, we tested how
sensitive is the NNP to a mildly different structural nature of symme-
trically nonequivalent aluminum sites in an OOD MFI framework in
protonic form (Si/Al = 95), which we probed by evaluating single water
adsorption energies on all twelve (T1-T12) symmetrically none-
quivalent aluminum sites (see Supplementary Fig. 7). The NNP water
adsorption energies range between −80 and −110 kJ/mol, are char-
acterized by MAD of about 10 kJ mol−1 with respect to the SCAN+D3(BJ)
reference and the NNP in most cases follows the relative ordering of
stabilities observed at the reference level. To put this performance into
context, the MAD of another DFT exchange-correlation (XC) func-
tional (PBE+D3(BJ)) with respect to SCAN+D3(BJ) is 12 kJ mol−1, i.e., the
NNP is at least as good as an approximation to the SCAN+D3(BJ) as


<!-- doc_777432b5efaa:p005:b002 | body_candidate | candidate_not_approved -->

another “flavor” of the XC DFT functional. Lastly, we carried out MD
simulations at the reference DFT level for “pinned hydroxonium”
species (see Supplementary Fig. 6). These species were observed to
form during the NNP MD simulations of FAU(Si/Al = 1) + 48H2O and in
similar NNP-based simulations before62. The “pinned hydroxonium”
species remained stable during 10 ps long SCAN+D3(BJ) AIMD, the
NNP errors both in energies and forces remain rather small (similar to
the overall RMSE for the whole database). Besides validating the NNP,
these results also demonstrate the capacity of the NNP to explore
hitherto unseen species, such as the “pinned hydroxonium”, which
may indeed be present in zeolites with very high Al content. In con-
clusion, the above-presented tests strongly suggest that the NNPs
developed herein enable us to run reliable large-scale equilibrium MD
simulations across broad parts of the chemical and configuration
space of BAS zeolites and water with a level of accuracy that is close-to
metaGGA DFT.


<!-- doc_777432b5efaa:p005:b003 | body_candidate | candidate_not_approved -->

NNP performance for highly activated reactive events. Modeling of
chemical reactions at the BAS zeolite-water interface requires a robust
interpolation of the relevant transition states. However, MLPs are
expected to have only limited capability to reliably describe config-
urations and energetics in extrapolated or sparsely interpolated
regions of the potential energy surface22, which often coincide with the
high-energy transition state configurations. Therefore, we tested the
trained NNPs by performing MD simulations at very high temperatures
(at 1600 and 3000 K) for an unbiased assessment of the NNP quality
and robustness for modeling reactive processes. We note, that the very
high-temperature conditions are not applicable to standard applica-
tions of water-zeolite systems, however, the reactive (rare) events
observed with increased probability at such conditions are expected to
be both realistic (see below) and a challenging case to model accu-
rately. We chose two systems that were not part of the training dataset:
an interface model comprised of a siliceous MFI slab in interaction with
bulk-like water and water-loaded GIS with Si/Al = 1. In addition, we
tested the accuracy of the NNPs using static nudged-elastic band (NEB)
calculations, which are used to locate specific transition pathways, for
four reactions relevant for BAS zeolite-based catalysts (see below).
Lastly, we evaluated the free energy barrier for a proton jump in the
water-free CHA model (an in-domain case) both at the NNP and the
reference SCAN+D3(BJ) level.
The first generalization test was a model for the external interface
of siliceous MFI with bulk water (see “Methods” for details about the
slab model employed). This zeolite model resembles 2D-MFI nanosh-
eets which have been successfully prepared by exfoliation of a multi-
lamellar MFI zeolite65. To sample reactive events at the external zeolite
surface, we performed an exploratory MD run at 1600 K for 1 ns. No
extrapolation was detected using the ensemble of NNPs. As expected,
significantly increased temperature leads to increased probability of
the highly activated reactive events to take place and we do observe a
relevant chemical reaction taking place over the course of 5 ps, in
which a silanol defect is created at the external MFI surface (see
Fig. 2a). In our previous work15, a fairly similar Si-O bond-breaking
mechanism involving proton transfer was found to be characterized by
a free energy of activation amounting to approx. 80 kJ mol−1 (at 450 K).
The observed reaction starts at the intersection of the bulk water phase
with the MFI main channel (along the crystallographic b-direction).
Firstly, a water molecule adsorbs at a surface Si site (Fig. 2b), which is a
standard precursor for Si-O bond hydrolysis reported in multiple
publications before15,66–68. The autoprotolysis of a nearby water mole-
cule leads to the transfer of a proton from the adsorbed water mole-
cule to the formed hydroxide ion creating an additional surface silanol
group at the five-fold coordinated Si atom (Fig. 2c). The remaining
hydroxonium ion shuttles the excess proton together with the sur-
rounding water molecules to a framework oxygen bound to the five-
fold coordinated Si (Fig. 2d). This process finally leads to the cleavage


## PDF第6页 · article


<!-- doc_777432b5efaa:p006:b004 | body_candidate | candidate_not_approved -->

a
c


<!-- doc_777432b5efaa:p006:b009 | body_candidate | candidate_not_approved -->

b


<!-- doc_777432b5efaa:p006:b005 | body_candidate | candidate_not_approved -->

e


<!-- doc_777432b5efaa:p006:b008 | body_candidate | candidate_not_approved -->

d


<!-- doc_777432b5efaa:p006:b006 | body_candidate | candidate_not_approved -->

b


<!-- doc_777432b5efaa:p006:b007 | body_candidate | candidate_not_approved -->

a


<!-- doc_777432b5efaa:p006:b010 | caption_candidate | candidate_not_approved -->

Fig. 2 | Surface defect creation in an 2D-MFI nanosheet. a Snapshot of 2D-MFI
from an exploratory 1 ns MD run at 1600 K to sample reactive events (Si: yellow, O:
red, H: white). b–e Reaction steps of silanol defect creation at the 2D-MFI-water
interface: b water adsorption on a surface Si and water autoprotolysis; c proton
transfer from the adsorbed water to the hydroxide ion; d migration of the hydro-
xonium ion and adsorption on a framework oxygen; e Si--O bond hydrolysis,
creating a silanol defect in axial position to the formed surface silanol.


<!-- doc_777432b5efaa:p006:b000 | body_candidate | candidate_not_approved -->

of the Si–O(H) bond, creating a silanol defect in an axial position to the
previously formed surface silanol, i.e., the same product and
mechanism observed previously to take place inside the cage systems
of various zeolites (CHA15, UTL18). Our exploratory MD simulation
revealed a feasible reaction mechanism for silanol defect creation at
the external zeolite surface involving the autoprotolysis of water,
which would be challenging to find with biased dynamics simulations
with human-designed CVs. These findings are also in line with previous
experimental studies on the hydrolysis of MFI zeolites in hot liquid
water that suggest that zeolite degradation predominantly starts at the
external surface, in which water autoprotolysis and silanol groups play
a crucial role69,70. To confirm that the defect creation process observed
at the NNP level is reliable, we performed SCAN+D3(BJ) SP calculations
using 100 snapshots comprising the reaction steps depicted in
Fig. 2b–e. The NNPs proved very accurate for this test case with an
energy RMSE of 1.4 meV atom−1 (see Table 1).
The second particularly challenging generalization test was a GIS
zeolite model (Si/Al = 1) loaded with waters (24 molecules), which was
molten at 3000 K for 2 ns to sample multiple highly activated reactive
events taking place simultaneously (see also Supplementary Fig. 8). We
obtained a stable MD trajectory of the liquid BAS zeolite state with
thousands of bond-breaking events (including Si–O and Al–O bond
hydrolysis, aluminol, and silanol formation, increase of Al coordination
up to six, water splitting/re-formation, water autoprotolysis, (de)pro-
tonation of the silanols/aluminols and formation of aluminum oxide-
like islands in the framework) over the entire simulation time, without
detecting extrapolation using the trained ensemble of NNPs. However,
this test case shows higher energy RMSE by around a factor of two
when compared to the other test cases (see Table 1). Similar trends of
increased energy errors have also been observed for other MLPs
applied to high-temperature MD runs of the liquid state of strongly
(covalently) bound materials (see e.g., Refs. 38,42). Even though the
NNP accuracy mildly deteriorates at these extremely high tempera-
tures, they proved robust in these simulations of a large variety of
highly activated reactive events.
Next, we tested the accuracy of trained NNPs on specific ele-
mental reactions in water-loaded BAS zeolites with well-known tran-
sition states: a proton jump with and without water48,71,72, and water-
assisted bond-breaking mechanisms of the Si–O and Al–O(H)
bonds14,66,73 (see Supplementary Fig. 9 and Supplementary Table 5 as
well as Fig. 3). All NEB calculations were performed for FAU; an


<!-- doc_777432b5efaa:p006:b001 | body_candidate | candidate_not_approved -->

industrially relevant zeolite topology that was not part of the training
dataset. For quantification of the NNP error, we used SCAN+D3(BJ) SP
calculations on all generated NEB images. On average, the relative NNP
energies only slightly deviate from their DFT reference with an RMSE of
about 6 kJ mol−1. Such small errors for activation barriers can be con-
sidered to lie within DFT accuracy which is on average about
20–30 kJ mol−1 with respect to coupled cluster calculations in the case
of (meta)GGA functionals74.
Lastly, we calculated, using metadynamics simulations75, the free
energy profile of a proton jump process (between O2 and O3 oxygens)
in the water-free CHA model (see Fig. 3a). The NNP is able to reproduce
the reference SCAN-D3(BJ) DFT free energy profile very well, with only
minor deviations (within 10 kJ/mol for both free energy barriers and
reaction energies). Note, that such minor deviations are expected to lie
well within the errors that are due to the sub-optimal set-up of the free
energy method parameters (see Supplementary Fig. 12 or a related
recent work76). These tests strongly suggest that the herein-developed
NNP indeed reconstructs broad parts of the DFT-based PES well and is
thus able to sample similar configurational/phase space as the DFT
reference.
We also note that many of the reactions probed above involve
hydrogen. Hence the nuclear quantum effects (NQEs) will affect the
dynamics and barriers. A recent work from Bocus et al.48 attempted to
quantify these effects for proton jump in H-CHA zeolite reporting the
lowering of the proton jumpbarriers by a rather smallamount (5–10 kJ/
mol) depending on the temperature and we expect similar minor
effects in our simulations. However, quantifying the extent of NQEs is
out of the scope of the current contribution.
In conclusion, the tests presented in this section indicate that the
trained NNPs are robust and general interpolators for simulations
across broad parts of the chemicaland configuration space spanned by
the water-loaded BAS zeolites and that they are able to retain the
reference-level (SCAN+D3(BJ)) DFT quality not only for close-to-
equilibrium simulations but also for highly activated reactive events.


<!-- doc_777432b5efaa:p006:b002 | body_candidate | candidate_not_approved -->

Extensions of the NNP model
Obtaining a general NNP model that describes water-loaded BAS
zeolitic systems with metaGGA DFT quality with several orders of
magnitude speedup is clearly beneficial. However, with such a robust
baseline NNP model available, it is possible to construct extensions
that can improve either the accuracy of the description or the effi-
ciency of sampling of the reactive events of interest.


<!-- doc_777432b5efaa:p006:b003 | body_candidate | candidate_not_approved -->

Improving the baseline model accuracy using Δ-learning. To
improve the accuracy of the benchmark level, one can employ the well-
known Δ-learning concept33. In this way, one may train a correction
model on top of the baseline model, using a computationally more
demanding but more accurate level of theory for a small subset of data
points that typically covers only the specific process/reaction of
interest (e.g., a proton jump in a specific zeolite framework)48. Δ-
learning is typically computationally much more efficient than training
of an NNP directly using only data from a high-level method. The
reason is that the correction- (Δ-) surface is expected to be much
smoother than the full potential energy surface. For the higher-level
reference, we chose the range-separated hybrid DFT functional ωB97X
complemented with the empirical dispersion correction D3(BJ): a
functional that shows considerably better performance for water
cluster binding energies and reaction barriers74,77,78 than our baseline
reference SCAN+D3(BJ) functional.
First, we considered a common application domain/target of the
Δ-learning approach, in which one trains and deploys the correction
(ΔNNP) model on the same reaction/process (the in-domain case)79,
i.e., the proton jump in CHA. Initially, we generated a small ωB97X-
D3(BJ) database containing 500 structures taken from the biased (NNP
level) MD runs of an H-jump in water-free CHA (between O2 and O3,


## PDF第7页 · article


<!-- doc_777432b5efaa:p007:b039 | body_candidate | candidate_not_approved -->

d FAU (OOD)


<!-- doc_777432b5efaa:p007:b053 | body_candidate | candidate_not_approved -->

a CHA (ID)


<!-- doc_777432b5efaa:p007:b050 | body_candidate | candidate_not_approved -->

IS


<!-- doc_777432b5efaa:p007:b049 | body_candidate | candidate_not_approved -->

TS


<!-- doc_777432b5efaa:p007:b038 | body_candidate | candidate_not_approved -->

e


<!-- doc_777432b5efaa:p007:b051 | body_candidate | candidate_not_approved -->

FS


<!-- doc_777432b5efaa:p007:b046 | body_candidate | candidate_not_approved -->

NNP SCAN+D3(BJ)
SCAN+D3(BJ)


<!-- doc_777432b5efaa:p007:b047 | body_candidate | candidate_not_approved -->

NNP ωB97X-D3(BJ)
ωB97X-D3(BJ)
ΔNNP ωB97X-D3(BJ)


<!-- doc_777432b5efaa:p007:b036 | body_candidate | candidate_not_approved -->

TS
IS
FS


<!-- doc_777432b5efaa:p007:b037 | body_candidate | hold -->

I
TS2
FS
TS1
IS


<!-- doc_777432b5efaa:p007:b015 | body_candidate | candidate_not_approved -->

NNP SCAN+D3(BJ)
SCAN+D3(BJ)
NNP ωB97X-D3(BJ)
ωB97X-D3(BJ)


<!-- doc_777432b5efaa:p007:b055 | body_candidate | candidate_not_approved -->

ΔNNP ωB97X-D3(BJ)


<!-- doc_777432b5efaa:p007:b014 | body_candidate | candidate_not_approved -->

100


<!-- doc_777432b5efaa:p007:b045 | body_candidate | candidate_not_approved -->

100


<!-- doc_777432b5efaa:p007:b054 | body_candidate | candidate_not_approved -->

b


<!-- doc_777432b5efaa:p007:b044 | body_candidate | candidate_not_approved -->

80


<!-- doc_777432b5efaa:p007:b008 | body_candidate | hold -->

Energy [kJ mol-1]


<!-- doc_777432b5efaa:p007:b048 | body_candidate | hold -->

Energy [kJ mol-1]


<!-- doc_777432b5efaa:p007:b043 | body_candidate | candidate_not_approved -->

60


<!-- doc_777432b5efaa:p007:b042 | body_candidate | candidate_not_approved -->

40


<!-- doc_777432b5efaa:p007:b041 | body_candidate | candidate_not_approved -->

20


<!-- doc_777432b5efaa:p007:b040 | body_candidate | candidate_not_approved -->

0


<!-- doc_777432b5efaa:p007:b052 | body_candidate | candidate_not_approved -->

IS
TS
FS


<!-- doc_777432b5efaa:p007:b056 | body_candidate | candidate_not_approved -->

c


<!-- doc_777432b5efaa:p007:b057 | body_candidate | hold -->

Free energy [kJ mol-1]


<!-- doc_777432b5efaa:p007:b026 | body_candidate | hold -->

Free energy [kJ mol-1]


<!-- doc_777432b5efaa:p007:b058 | caption_candidate | candidate_not_approved -->

Fig. 3 | Reaction path modeling using Δ-learning and ML collective variables.
Reaction path modeling for an (Δ)NNP in-domain (ID) case: a proton jump in CHA
(a–c); and two out-of-domain (OOD) cases: a proton jump (d, f, h) and an Al–O(H)
bond dissociation (e, g, i) in FAU. a, d, e Atomic structures along the reaction path
(Si: yellow, Al: gray, O: red, H: white). b, f, g Static (Δ)NNP simulations and


<!-- doc_777432b5efaa:p007:b000 | body_candidate | candidate_not_approved -->

see “Methods” section) taken from Ref. 34. Next, we trained a correc-
tion (ΔNNP) to the atomic energies of the NNP baseline model by using
a simple linear regression for the ΔNNP model (see Method section). It
was found that150 training structures were sufficient to reach (test set)
RMSEs of 1.3 meV atom−1 and 69 meV Å−1 for energy and forces,
respectively (see Supplementary Fig. 10). Figure 3b show the results of
the NNP level NEB calculations along with the corresponding DFT
energies. Figure 3a depicts the structures for the reaction path and
Table 2 also compares the relative energies of the proton jump in CHA
(O2–O3). The deviation between the reference ωB97X-D3(BJ) and the
(baseline plus) ΔNNP model is very small (less than 3 kJ/mol), i.e.,
within chemical accuracy (less than 1 kcal/mol).
Next, we focused on more challenging cases, in which we tested
the performance of the ΔNNP model in two out-of-domain (OOD)
scenarios - first, the same type of reaction (proton jump) in an OOD
framework (FAU) and second, an OOD reaction in an OOD framework


<!-- doc_777432b5efaa:p007:b017 | table_candidate | hold -->

g
f


<!-- doc_777432b5efaa:p007:b013 | body_candidate | candidate_not_approved -->

80


<!-- doc_777432b5efaa:p007:b012 | body_candidate | candidate_not_approved -->

60


<!-- doc_777432b5efaa:p007:b011 | body_candidate | candidate_not_approved -->

40


<!-- doc_777432b5efaa:p007:b010 | body_candidate | candidate_not_approved -->

20


<!-- doc_777432b5efaa:p007:b009 | body_candidate | candidate_not_approved -->

0


<!-- doc_777432b5efaa:p007:b016 | body_candidate | hold -->

IS
TS
FS
I
TS2
FS
TS1
IS


<!-- doc_777432b5efaa:p007:b028 | body_candidate | candidate_not_approved -->

NNP SCAN+D3(BJ)


<!-- doc_777432b5efaa:p007:b025 | body_candidate | candidate_not_approved -->

140


<!-- doc_777432b5efaa:p007:b035 | table_candidate | hold -->

i
h


<!-- doc_777432b5efaa:p007:b033 | table_candidate | hold -->

TS


<!-- doc_777432b5efaa:p007:b024 | body_candidate | candidate_not_approved -->

120


<!-- doc_777432b5efaa:p007:b023 | body_candidate | candidate_not_approved -->

100


<!-- doc_777432b5efaa:p007:b030 | table_candidate | hold -->

TS


<!-- doc_777432b5efaa:p007:b022 | body_candidate | candidate_not_approved -->

80


<!-- doc_777432b5efaa:p007:b021 | body_candidate | candidate_not_approved -->

60


<!-- doc_777432b5efaa:p007:b032 | table_candidate | hold -->

FS


<!-- doc_777432b5efaa:p007:b029 | table_candidate | hold -->

FS


<!-- doc_777432b5efaa:p007:b020 | body_candidate | candidate_not_approved -->

40


<!-- doc_777432b5efaa:p007:b034 | table_candidate | hold -->

IS


<!-- doc_777432b5efaa:p007:b019 | body_candidate | candidate_not_approved -->

20


<!-- doc_777432b5efaa:p007:b031 | table_candidate | hold -->

IS


<!-- doc_777432b5efaa:p007:b018 | body_candidate | candidate_not_approved -->

0


<!-- doc_777432b5efaa:p007:b027 | body_candidate | candidate_not_approved -->

ML collective variables


<!-- doc_777432b5efaa:p007:b059 | body_candidate | candidate_not_approved -->

corresponding DFT energies for the NNP baseline level (SCAN+D3(BJ)) and the
ΔNNP level (ωB97X-D3(BJ)). c, e, f Estimated free energy profiles using a standard
collective variable CVd (see “Methods” section) for CHA and using ML collective
variables for FAU.


<!-- doc_777432b5efaa:p007:b001 | body_candidate | candidate_not_approved -->

(Al-O(H) bond dissociation in FAU). In particular, we chose FAU with a
single Al site (Si/Al = 47) as a test case. Figure3d–g and Tables 2–3 show
the results of the NNP level NEB calculations for these OOD tests along
with the corresponding DFT energies. For the proton jump in FAU the
ΔNNP accuracy of the relative energies mildly deteriorates (about


<!-- doc_777432b5efaa:p007:b002 | caption_candidate | candidate_not_approved -->

Table 2 | Relative energies ΔE [kJ mol−1] of the proton jump in
CHA and FAU at the (Δ)NNP and DFT level


<!-- doc_777432b5efaa:p007:b003 | body_candidate | candidate_not_approved -->

CHA
FAU


<!-- doc_777432b5efaa:p007:b004 | body_candidate | hold -->

SCAN
+D3(BJ)
ωB97X-
D3(BJ)
SCAN
+D3(BJ)
ωB97X-D3(BJ)


<!-- doc_777432b5efaa:p007:b005 | body_candidate | hold -->

NNP
DFT
ΔNNP
DFT
NNP
DFT
ΔNNP
DFT


<!-- doc_777432b5efaa:p007:b006 | body_candidate | hold -->

TS
87
86
74
73
84
87
71
76


<!-- doc_777432b5efaa:p007:b007 | body_candidate | hold -->

FS
10
7
16
14
8
8
7
2


## PDF第8页 · article


<!-- doc_777432b5efaa:p008:b003 | caption_candidate | candidate_not_approved -->

Table 3 | Relative energies ΔE [kJ mol−1] of the Al-O(H) bond
dissociation in FAU at the (Δ)NNP and DFT level


<!-- doc_777432b5efaa:p008:b004 | body_candidate | candidate_not_approved -->

SCAN+D3(BJ)
ωB97X-D3(BJ)


<!-- doc_777432b5efaa:p008:b005 | body_candidate | candidate_not_approved -->

NNP
DFT
ΔNNP
DFT


<!-- doc_777432b5efaa:p008:b006 | body_candidate | hold -->

TS1
77
79
93
85


<!-- doc_777432b5efaa:p008:b007 | body_candidate | hold -->

I
63
63
68
60


<!-- doc_777432b5efaa:p008:b008 | body_candidate | hold -->

TS2
66
69
74
68


<!-- doc_777432b5efaa:p008:b009 | body_candidate | hold -->

FS
47
40
48
47


<!-- doc_777432b5efaa:p008:b000 | body_candidate | candidate_not_approved -->

5 kJ mol−1 error) compared to the CHA case, however, it stillprovides an
improved description compared to the baseline NNP model with the
baseline reference-level metaGGA DFT. For the most challenging OOD
case of the Al–O(H)–Si bond scission in FAU (see Method section for
details), the error of the ΔNNP model with respect to the reference
ωB97X-D3(BJ) in the relative energies ΔΔE further mildly increases (up
to 8 kJ mol−1) (see Table 3). Unfortunately, for this particular OOD case,
such an error in relative positioning of the stationary states is already
close to the differences between baseline- (SCAN+D3(BJ)) and the high-
level (ωB97X-D3(BJ)) DFT predictions (within 7 kJ/mol), making the
ΔNNP model predictions, in this particular case, as good (or as bad) as
the those of the baseline NNP model. However, we note that the fact
that the ΔNNP model, in conjunction with the baseline NNP does not
worsen the description over the baseline NNP for such a challenging
OOD case is a surprising result.
A more in-depth analysis of the ΔNNP errors for these OOD cases
is provided in the Supplementary Information (see Supplementary
Table 6), including an extended dataset containing also the single-
point data taken from biased dynamics runs depicted in Fig. 3h, i
(Supplementary Fig. 11 and Supplementary Table 7). In summary,
ΔNNP simulations can model chemical reactions similar to those cov-
ered by the training data, even in an OOD zeolite framework, but has
only limited generalization capability to systems with different che-
mical composition (see Supplementary discussion). Nevertheless, the
fairly good extrapolation robustness of our (very simple) ΔNNP model
for similar reaction pathways indicates both that the general NNP
baseline model is rather robust across the BAS zeolite PES (with water)
and that the correction surface is rather simple (low-dimensional) as,
e.g., shown recently for the DFT-to-MP2 correction surface of alkane
adsorption in protonic zeolites80.


<!-- doc_777432b5efaa:p008:b001 | body_candidate | candidate_not_approved -->

Accelerating rare event sampling using baseline model repre-
sentations. In the previous section, we tested the Δ-learned model for
accurate (hybrid DFT) modeling using static calculations of known
reaction mechanisms. However, prior investigations have shown the
unforeseen and highly collective nature of water-involved reaction
mechanisms as well as the sizable role of temperature effects15,16,18.
Both imply the need for a tool with the ability to effectively discover
and sample transition pathways. For effective sampling of the acti-
vated reactive events, which are therefore rare on the timescales
accessible even for the NNP-accelerated simulations, one typically
adopts a biasing along a low-dimensional representation of the reac-
tive process, i.e., along the reaction coordinates or collective variables
(CVs). However, good CVs can be difficult to construct in case of
unknown, possibly complex, reaction pathways.
Our recent work34 shows how the end-to-end learned atomic
representations of our baseline NNP model can be used to auto-
matically generate robust machine-learned CVs (ML-CVs). In this
approach, the structures of the reactant, product, and perhaps also
tentative transition states are first represented using the atomic
representations of the herein-trained baseline NNP model. Next, these
representations are used as an input for the dimensionality reduction
model (variational autoencoder), which generates a low-dimensional
(typically one- or two-dimensional) latent space from which the model


<!-- doc_777432b5efaa:p008:b002 | body_candidate | candidate_not_approved -->

attempts to reconstruct the input representation vectors as precisely
as possible. As a result, the latent low-dimensional space effectively
distinguishes products from reactants, i.e., it represents the reactive
coordinate or collective variable.
We showed previously that learned ML-CVs coupled with the
baseline NNP enable efficient sampling of the free energy surface for a
proton jump and Si-O bond hydrolysis in CHA zeolite34. Here, we test
this procedure using the aforementioned proton jump and Al-O2(H)
bond dissociation mechanism in FAU with Si/Al = 47 which is outside of
the NNP training domain, in contrast to CHA (see “Methods” section).
Figure 3h, i show the estimated free energy profiles calculated with ML-
CVs using well-tempered metadynamics75 simulations (see Methods
section). The free energy barrier (approx. 110 ± 10 kJ mol−1 at 300 K) of
the proton jump in FAU is somewhat higher compared to the static
calculations (84 kJ mol−1, see Table 2). This is in line with previous
calculations48,72 which showed increasing reaction barriers with tem-
perature (up to 20 kJ mol−1 from 0 K to room temperature). In case of
the Al-O(H) bond dissociation the activation free energy is about
80 kJ mol−1, similar to the barrier found by the NEB simulations (see
Table 3). Hence, with the baseline NNP model, one can not only
accelerate the evaluation of energies (and forces) necessary for sam-
pling the water-loaded BAS zeolite systems but also use it to auto-
matically generate ML-CVs accelerating the sampling of a particular
reactive process.
In this work, we developed a neural network potential (NNP) to
cover the entire class of proton-exchanged aluminosilicate (BAS)
zeolites, which are one of the cornerstones of existing petrochemical
processes3, as well as one of the main candidates for emerging
applications in sustainable chemistry2. The breadth of chemical and
configurational space spanned by the training database as well as a
consistently good performance of the NNPs in a battery of general-
ization and transferability tests suggests that our NNP is able to pro-
vide a general approximation of the potential energy surface of the
BAS zeolites, including reactive interactions with water, capturing
both close-to-equilibrium structures and high-energy bond-breaking
scenarios. These tests ranged from zeolite surfaces varying in water
and aluminum content to zeolite fragments solvated in bulk-like
water and a high-temperature melt of the aluminosilicate zeolite GIS.
The very good performance of the NNP points to the high transfer-
ability of the NNPs, which are able to maintain consistent accuracy
close to the (meta)GGA DFT level, outperforming standard analytical
reactive force fields for water-loaded BAS zeolites58 by at least one
order of magnitude. Moreover, in some of these tests, we observed
hitherto unseen chemical processes and species, which confirms the
capability of the NNP for exploration and discovery of reactive
pathways, in addition to the acceleration of configuration space
sampling.
Furthermore, we exemplified on a small set of use cases, how the
herein-developed NNP can be used as a basis for further extensions/
improvements such as: (i) data-efficient adoption of higher-level
(range-separated hybrid DFT) description via Δ-learning33, and (ii)
acceleration of reactive event sampling using automatic construction
of collective variables, via end-to-end learned atomic representations34.
Hence, we have highlighted how the baseline NNP model with its ML-
based extensions may constitute a broader ML-based framework
within which one can simulate BAS zeolite materials in a comprehen-
sive, bias-free fashion with tunable accuracy.
We expect that the NNP, especially when complemented with the
extensions exemplified above will represent a big step towards large-
scale simulations of BAS zeolites tackling long-lasting challenges in the
field, ranging from understanding the mechanistic underpinnings of
zeolite hydrothermal (in)stability to the determination of the character
of active species and defects under operating conditions. The appli-
cation of these methods to long-time-scale diffusive processes and
reaction networks in highly defective model systems that match those


## PDF第9页 · article


<!-- doc_777432b5efaa:p009:b000 | body_candidate | candidate_not_approved -->

of industrial application is already underway, with more data-efficient
rotationally equivariant NNP architectures being adopted.


<!-- doc_777432b5efaa:p009:b001 | body_candidate | candidate_not_approved -->

Methods
Dataset generation
Covering the chemical and configuration space of BAS zeolites
requires a structurally distinct set of zeolite frameworks with different
water loadings and Si/Al ratios. In our previous publication38, we used
SOAP-FPS39–41 to find a subset of siliceous zeolites that optimally covers
the structural diversity of existing and more than 300 k hypothetical
zeolites. From this subset, ten zeolites were selected, three existing
(CHA, SOD, MVY) and seven hypothetical zeolite frameworks (see
Supplementary methods). These frameworks were used for the con-
struction of 150 initial structures combining four water loadings (from
0 to~1.1 g cm−3) with three Si/Al ratios between ~1–32 (in protonic form)
and water-loaded purely siliceous zeolites (see Supplementary
Table 1). We also added a two-dimensional silica bilayer (12 Å vacuum
layer) used in ref. 38 with three different water loadings to the initial
structure set. This bilayer resembles silicatene, a two-dimensional
double-six-ring layer81, but contains four-, five-, six-, and ten-rings (see
Supplementary Table 1). All 153 initial configurations were then opti-
mized under zero pressure conditions.
Next, the entire structure set was equilibrated for 10 ps at 1200,
2400, and 3600 K using AIMD simulations to sample reactive events at
higher energies. Sampling of the low-energy parts of the PES used 210
unit cell deformations applied to all optimized structures (see Sup-
plementary methods). Apart from microporous structures and two-
dimensional BAS zeolites, we also added the same set of 210 lattice
deformations for six dense BAS zeolite polymorphs, namely, four
alumina polymorphs α-Al2O3 (corundum)82, θ-Al2O3


<!-- doc_777432b5efaa:p009:b002 | body_candidate | candidate_not_approved -->

83, γ-AlO(OH)
(Boehmite)84, and α-Al(OH)3 (Gibbsite)85, as well as two aluminosilicate
polymorphs,
Si3Al2O12H3
(H3O-Natrolite)86
and
Al2Si2O5(OH)4
(Dickite)87. Additionally, we (SOAP-FPS) subsampled AIMD trajectories
of zeolite CHA taken from previous publications15,45 to further extend
the structure database. These trajectories are equilibrium MD runs of
non-Löwenstein pairs (Al-O-Al) with various water loadings (0, 1, 15
water molecules)45 and biased AIMD runs of Si-O(H) and Al-O(H) bond
cleavage mechanisms15.
For interpolation of the interactions in pure water, we performed
AIMD simulations (10 ps) for bulk water with 64 water molecules at
three densities (0.9, 1.0, 1.1 g cm−3) and at three temperatures (300,
600, and 900 K). In addition, we used single water and water clusters in
vacuo taken from the BEGDB database50 (38 isomers from (H2O)2 to
(H2O)10, available under: begdb.org) and four isomers of (H2O)20


<!-- doc_777432b5efaa:p009:b003 | body_candidate | candidate_not_approved -->

88. All
clusters were first optimized (constant volume conditions) with a unit
cell ensuring a distance between equivalent periodic images of at least
1 nm. Then the aforementioned 210 lattice deformations were applied
to all optimized clusters. Finally, the unit cells of two ice polymorphs
(Ice II89 and Ice Ih


<!-- doc_777432b5efaa:p009:b004 | body_candidate | candidate_not_approved -->

90) were deformed in the same way for sampling of
low-energy structures of crystalline water.
All AIMD simulations and structure optimizations were performed
at the computationally less demanding PBE + D3(BJ)35 level employing
the dispersion correction of Grimme et al. (D3)36 along with Becke-
Johnson (BJ)37 damping. The AIMD equilibration used the canonical
(NVT) ensemble along with a 1 fs time step, the Nosé-Hoover
thermostat91,92, and with hydrogen being replaced by tritium. Struc-
turally diverse configurations were extracted from the MD trajectories
using SOAP-FPS (see Supplementary methods). These decorrelated
MD structures were used, together with the generated set of lattice
deformations, for single-point (SP) calculations at the (metaGGA)
SCAN-D3(BJ) level46. The resulting SCAN+D3(BJ) reference dataset
contained 248,439 structures.
An ensemble of six SchNet51 NNPs was trained on the final SCAN
+D3(BJ) database. The six independent training runs used different,
randomly split parts of the DFT dataset with approximately 80% of the


<!-- doc_777432b5efaa:p009:b005 | body_candidate | candidate_not_approved -->

data points as training set and 10% as validation and test set, respec-
tively. We used the same SchNet hyperparameters (6 Å cutoff, 6
interaction blocks, 128 feature vector elements, 60 Gaussians for dis-
tance expansion) and the mean squared error of energies and forces as
loss function with trade-off 0.01 (high weight on force errors) as in our
previous publication38. Minimization of the loss function used mini-
batch gradient descent along with the ADAM optimizer93 and four
structures per batch. If the loss function for the validation set did not
decrease in three subsequent epochs, the learning rate was lowered
(from 10−4 to 3 ⋅10−6) by factor 0.75.


<!-- doc_777432b5efaa:p009:b006 | body_candidate | candidate_not_approved -->

Generalization tests and reaction path searches
Testing of the NNP accuracy, robustness, and generality used a series
of MD and NEB calculations of systems that were not included in the
training database. To test the NNP performance atclose-to-equilibrium
(low temperature) conditions, we performed four MD runs (1 ns,
300 K) for zeolite FAU (primitive unit cell, 48 T-sites) at different
chemical compositions. Three of the MD runs used a single Al atom
(and BAS) per unit cell (Si/Al = 47) and three water loadings (1, 4, 48
water molecules). The fourth run was performed with 24 Al per unit
cell (Si/Al = 1) and 48 water molecules. From every MD trajectory, 500
configurations were selected for subsequent SCAN+D3(BJ) and ReaxFF
SP calculations. As an “inverse" test case to three-dimensional zeolites,
we chose silicic acid Si(OH)4 and aluminum hydroxide Al(OH)3 sol-
vated in bulk water (96 water molecules). Both systems were equili-
brated at hydrothermal conditions 500 K for 1 ns. Subsequently, two
hundred configurations were selected from both MD runs for accuracy
evaluation.
To check the NNP performance and robustness for the sampling
of reactive events, we first constructed a model of the external MFI-
water interface. The starting point was an orthorhombic (96 T-site,
taken from the IZA database) MFI unit cell with one silanol nest at T-site
T9 for exploratory, high-temperature MD runs to sample reactive
events at the internal and external MFI-water interface. Next, an
MFI(010) surface model was created by adding a 12 Å vacuum layer and
cleaving the Si–O bonds between the T-sites T7, T9, T10, and T12
(lattice plane with the lowest number of bridging O) yielding eight
silanol groups on both surfaces. The resulting surface model is similar
to previously used model systems94,95 of synthesized MFI nanosheets65.
After the addition of 165 water molecules, the model was equilibrated
for 2 ns at 1600 K. One hundred structures were selected from the
trajectory that include the surface defect creation shown in Fig. 2 for
SP calculations. As an extreme case to test the NNP robustness at very
high temperatures, we simulated the liquid state-of a BAS-water model
system at 3000 K. The initial configuration was a model of GIS (32
T-site unit cells) with Si/Al = 1 and 24 water molecules which was
equilibrated for 2 ns. Finally, two hundred structures were extracted
from the MD run for the NNP and ReaxFF error evaluation.
For the FAU(Si/Al = 1) + 48H2O system, we also performed an
AIMD simulation directly at the SCAN+D3(BJ) level, in which we used
the forces from the reference level of theory to propagate the struc-
ture in the MD simulation and then calculated the single-point NNP
energies and forces for the selected snapshots from the AIMD trajec-
tory. As the initial structure, we took an optimized structure from the
FAU(Si/Al = 1) + 48H2O test case simulations (see above) since the
“pinned hydroxonium" species (see “Results” section) were observed
to form during the NNP trajectory (see Supplementary Fig. 6). The NNP
optimized initial structure was equilibrated for 10 ps at 300 K.
All MD simulations used a time step of 0.5 fs with hydrogen being
replaced by deuterium, employing the Nosé-Hoover thermostat with a
relaxation time of 40 fs91,92. The final generalization test set collected
from all trajectories contains 2700 configurations for SP calculations at
the SCAN+D3(BJ) and ReaxFF58 level allowing the energy and force
error evaluation shown in Table 1 and Fig. 1c (and Supplementary
Table 3).


## PDF第10页 · article


<!-- doc_777432b5efaa:p010:b000 | body_candidate | candidate_not_approved -->

In addition, we optimized a set of seven silica structures (three
polymorphs: α-quartz, α-cristobalite, tridymite; four zeolites: AFI, FER,
IFR, MTW) at the NNP level (including the unit cell) for which experi-
mental data (structures and enthalpies)96–98 and DFT data (PBE+D3(BJ),
SCAN+D3(BJ))38 are available (see Supplementary Fig. 1 and Supple-
mentary Table 4). This set of structures was chosen to check whether
the current NNPs have the same accuracy as our previously developed
NNPs for silica38 and to evaluate how much the NNP energy/force
errors change the structure and energetics of the DFT-optimized
zeolites. Another accuracy comparison between the current NNPs and
the previously developed silica NNPs involved a SCAN+D3(BJ) dataset
of 1000 hypothetical zeolites randomly chosen from the hypothetical
zeolite database38 (see Supplementary Fig. 1 and Supplementary dis-
cussion). Here, we calculated energy and forces for this test set at the
NNP level while the DFT data was taken from Ref. 38. We also calcu-
lated the adsorption energies of a single water molecule in MFI(Si/
Al = 95) on all twelve (T1-T12) symmetry inequivalent T-sites and (ran-
domly) chosen BAS (see Supplementary Fig. 7). The manually con-
structed initial structures were optimized at the NNP level (at constant
volume). These MFI structures were then re-optimized at the PBE
+D3(BJ) and SCAN+D3(BJ) levels to test the influence of NNP energy/
force errors on structure optimizations and adsorption energy calcu-
lations in direct comparison to DFT.
Next, we conducted NNP performance tests for modeling of
reaction pathways in FAU (primitive unit cell, Si/Al = 47) using NNP
level climbing image NEB calculations. We chose four reaction path-
ways: (i) a proton transfer with one water molecule and without water
(between
O1–O4)48,71,72,
and
(ii)
water-assisted
bond-breaking
mechanisms of the Si–O2 and Al–O2(H) bonds14,66,73 (see Fig. 3 and
Supplementary Fig. 9). In addition, we tested a water-free proton
transfer in CHA between O2 and O3. The numbering of the symmetry
inequivalent oxygen atoms (see Supplementary Fig. 13) is consistent
with the labeling of the zeolite frameworks in the IZA database
(available under: iza-structure.org/databases). Energies at the SCAN
+D3(BJ) were then obtained by SP calculations for all NEB images.
Lastly, the standard metadynamics75 calculations both at the
SCAN+D3(BJ) (using VASP package - see below) and the NNP (using
PLUMED package - see below) level were used to evaluate the free
energy profile of the proton jump in water-free CHA model with Si/
Al = 11 (12 T-site unit cell), with the proton transferring between O2 and
O3 framework oxygens. The collective variable defined as a difference
of O2–H and O3–H distances was used. The simulations were run at
300 K, with the time step of 0.5 fs, the height of Gaussians set to
2.7 kJ mol−1, and with the hydrogen replaced by tritium. The deposition
rate and the Gaussian width were set to 50 and 0.02 Å for DFT calcu-
lations. The DFT calculation took about 60 ps until first recrossing. For
NNP calculations, we could allow for longer simulations times (approx.
110 ps in total until recrossing), and thus slower deposition rate of 200
with the Gaussian width set to 0.04 Å was used (see Supplementary
Fig. 12 for the effect of free energy parameters on NNP the free energy
profiles).


<!-- doc_777432b5efaa:p010:b001 | body_candidate | candidate_not_approved -->

Δ-learning
We applied the Δ-learning approach33 to improve the accuracy of our
baseline SCAN+D3(BJ) model to the (hybrid DFT) ωB97X-D3(BJ) level.
First, we generated a training set using a subset of an (NNP level) biased
dynamics run of a proton jump in CHA between O2 and O3, taken from
Ref. 34. These structures were selected by FPS using the Euclidean
distance of the (baseline) SchNet NNP representation vectors averaged
over each MD snapshot. SP calculations were then applied to 500
extracted configurations to obtain energies and forces at the ωB97X-
D3(BJ) level.
The ΔNNP correction of the atomic energies ΔEi to the NNP
baseline model (SCAN+D3(BJ)) was obtained by linear regression of the
SchNet representation vectors xi of each atom i with the (column)


<!-- doc_777432b5efaa:p010:b002 | body_candidate | candidate_not_approved -->

weight vector wi and bias bi: ΔEi = wTxi + bi. We tested the ΔNNP model
performance using 250 randomly chosen structures from the dataset
and convergence tests showed that 150 training points give sufficiently
low test set errors (see Supplementary Fig. 10). To test the ΔNNP
quality, we repeated the NEB calculations described above for the
water-free proton jump and Al–O2(H) bond hydrolysis in FAU as well as
the proton transfer in CHA (O2–O3) without water. In addition, we
performed two hundred SP calculations for structures taken from the
biased dynamics runs of the proton jump (O1–O4) and the water-
assisted Al–O2(H) bond cleavage to improve the force error statistics
of the ΔNNP model.


<!-- doc_777432b5efaa:p010:b003 | body_candidate | candidate_not_approved -->

Biased dynamics using ML collective variables
Collective variables guiding proton transfer (O1–O4) and Al–O2(H)
bond dissociation reactions in FAU described in the manuscript were
trained using a variational autoencoder build on top of NNP-generated
representation vectors.
To train the proton jump reaction, we used 3500 data points
simulated from equilibrium MD runs on reactants and the same
number on products. The data generated by using intuitively chosen
CV and steered dynamics method were available for verification (see
Supplementary Fig. 14) but were not used during training. The NNP
representations were calculated and saved in a cache and an encoder
producing a single CV was trained together with the decoder. We
trained on 40 epochs with a learning rate of 10−4. The encoder gen-
erating the CV was a simple linear layer on top of pre-trained repre-
sentations. To reduce the complexity of the task, only the 30
representation elements were chosen that maximized the variance
between reactant and product configurations. For the biased dynam-
ics,
we
used
well-tempered
metadynamics from
the
PLUMED
package75,99. The parameters for the simulation are in Supplementary
Table 8. The simulation was run for 1,800,000 steps using a 0.5 fs
time step.
Al–O(H) bond dissociation was trained similarly to the proton
jump case. We used the same number of data points obtained by
running unbiased trajectories in both end states. The encoder was
again only linear and was trained for 60 epochs with a learning rate
2.10−4. 200 representation elements were pre-selected from the
representation vectors generated by the NNP.
Parameters for the well-tempered metadynamics method are
reported in Supplementary Table 7. We ran the biased dynamics for
both test reaction for 1,500,000 timesteps of 0.5 fs. To improve the
sampling of the desired reaction mechanisms we restricted the
dynamics of some of the degrees of freedom. In particular, we required
the distance between the free water molecule and the aluminum atom
to be at most 2.2 Å to avoid it diffusing away. We also fixed two
hydrogen atoms to their corresponding oxygens to avoid permuta-
tions that would complicate the process. In the same fashion, we dis-
allowed the formation of the hydrogen bond (Fig. 3e-FS) for different O
and H pairs. These restraints represent an approximation thatmay lead
to a bias in the reported free energy profiles, however, the aim herein
was to showcase the capabilities of the method rather than to obtain as
accurate free energy profiles as possible. A detailed description of the
autoencoder architecture, python code, and workflow can be found
in ref. 34.


<!-- doc_777432b5efaa:p010:b004 | body_candidate | candidate_not_approved -->

Computational details
All simulations at the DFT level used the Vienna Ab initio Simulation
Package100–103 (VASP, version 5.4.4) along with standard versions of the
Projector Augmented-Wave (PAW) potentials104,105. Calculations at
constant volume were performed with an energy cutoff of 400 eV.
Structure optimizations at constant (zero) pressure employed a larger
energy cutoff of 800 eV. The minimum linear density of the k-point
grids was set to 0.1 Å−1 along the reciprocal lattice vectors. Single-point
calculations using ReaxFF58 were performed with GULP106. NNP training


## PDF第11页 · article


<!-- doc_777432b5efaa:p011:b000 | body_candidate | candidate_not_approved -->

and NNP level simulations used the Python packages SchNetPack107


<!-- doc_777432b5efaa:p011:b001 | body_candidate | candidate_not_approved -->

(version 1.0) and the atomic simulation environment (ASE)108. All initial
structures were constructed using the Materials Studio suite along
with its Solvate module to add water molecules to the unit cell109.
Unless stated otherwise, the initial zeolite structure models for all
simulation were taken from the IZA database96,97 and then optimized in
their siliceous form under constant (zero) pressure conditions. The
subsequent dataset generation and test simulations used constant
volume conditions.


<!-- doc_777432b5efaa:p011:b002 | body_candidate | candidate_not_approved -->

Data availability
The trained Neural Network Potentials (NNP and ΔNNP model), scripts,
and all energy and force data used in this work at the (Δ)NNP, ReaxFF,
and DFT (SCAN+D3(BJ) and ωB97X-D3(BJ)) level as well as the DFT
(SCAN+D3(BJ)) training data are publicly available in a Zenodo repo-
sitory under CC-BY-NC-SA 4.0 license: https://doi.org/10.5281/zenodo.
10361794.


<!-- doc_777432b5efaa:p011:b003 | body_candidate | candidate_not_approved -->

Code availability
The python package enabling automatic generation of the collective
variables using variational autoencoders (see also ref. 34) including
examples with data is available at https://doi.org/10.5281/zenodo.
10938030 and the modified PLUMED library enabling use of these ML-
based collective variables with PLUMED can be found at 10.5281/
zenodo.10938033.


<!-- doc_777432b5efaa:p011:b004 | references_candidate | hold -->

References
1.
Mintova, S., Jaber, M. & Valtchev, V. Nanosized microporous
crystals: emerging applications. Chem. Soc. Rev. 44, 7207–7233
(2015).
2.
Li, Y., Li, L. & Yu, J. Applications of zeolites in sustainable chem-
istry. Chem 3, 928–949 (2017).
3.
Vogt, E. T. C. & Weckhuysen, B. M. Fluid catalytic cracking: recent
developments on the grand old lady of zeolite catalysis. Chem.
Soc. Rev. 44, 7342–7370 (2015).
4.
Ennaert, T. et al. Potential and challenges of zeolite chemistry in
the catalytic conversion of biomass. Chem. Soc. Rev. 45,
584–611 (2016).
5.
Speybroeck, V. V. et al. Advances in theory and their application
within the field of zeolite chemistry. Chem. Soc. Rev. 44,
7044–7111 (2015).
6.
Shamzhy, M., Opanasenko, M., Concepción, P. & Martínez, A. New
trends in tailoring active sites in zeolite-based catalysts. Chem.
Soc. Rev. 48, 1095–1149 (2019).
7.
Pfriem, N. et al. Role of the ionic environment in enhancing the
activity of reacting molecules in zeolite pores. Science 372,
952–957 (2021).
8.
Bates, J. S., Bukowski, B. C., Greeley, J. & Gounder, R. Structure
and solvation of confined water and water–ethanol clusters within
microporous Brønsted acids and their effects on ethanol dehy-
dration catalysis. Chem. Sci. 11, 7102–7122 (2020).
9.
Heard, C. J. et al. Zeolite (In)Stability under Aqueous or Steaming
Conditions. Adv. Mater. 32, 2003264 (2020).
10.
Fasano, M. et al. Interplay between hydrophilicity and surface
barriers on water transport in zeolite membranes. Nat. Commun.
7, 12762 (2016).
11.
Cundy, C. S. & Cox, P. A. The hydrothermal synthesis of zeolites:
precursors, intermediates and reaction mechanism. Micropor.
Mesopor. Mat. 82, 1–78 (2005).
12.
Bukowski, B. C., Bates, J. S., Gounder, R. & Greeley, J. Defect-
mediated ordering of condensed water structures in microporous
zeolites. Angew. Chem. Int. Ed. 58, 16422–16426 (2019).
13.
Silaghi, M.-C. et al. Regioselectivity of Al–O bond hydrolysis dur-
ing zeolites dealumination unified by brønsted–evans–polanyi
relationship. ACS Catal. 5, 11–15 (2015).


<!-- doc_777432b5efaa:p011:b005 | references_candidate | hold -->

14.
Silaghi, M.-C., Chizallet, C., Sauer, J. & Raybaud, P. Dealumination
mechanisms of zeolites and extra-framework aluminum confine-
ment. J. Catal. 339, 242–255 (2016).
15.
Heard, C. J. et al. Fast room temperature lability of aluminosilicate
zeolites. Nat. Commun. 10, 1–7 (2019).
16.
Nielsen, M. et al. Collective action of water molecules in zeolite
dealumination. Catal. Sci. Technol. 9, 3721–3725 (2019).
17.
Grifoni, E. et al. Confinement effects and acid strength in zeolites.
Nat. Commun. 12, 2630 (2021).
18.
Jin, M. et al. The role of water loading and germanium content in
germanosilicate hydrolysis. J. Phys. Chem. C 125, 23744–23757
(2021).
19.
Senftle, T. P. et al. The ReaxFF reactive force-field: development,
applications and future directions. npj Comput. Mater. 2,
1–14 (2016).
20.
Vandermause, J., Xie, Y., Lim, J. S., Owen, C. J. & Kozinsky, B.
Active learning of reactive Bayesian force fields applied to het-
erogeneous catalysis dynamics of H/Pt. Nat. Commun. 13,
5183 (2022).
21.
Shchygol, G., Yakovlev, A., Trnka, T., van Duin, A. C. T. & Ver-
straelen, T. ReaxFF parameter optimization with Monte-Carlo and
evolutionary algorithms: guidelines and insights. J. Chem. Theory
Comput. 15, 6799–6812 (2019).
22.
Unke, O. T. et al. Machine learning force fields. Chem. Rev. 121,
10142–10186 (2021).
23.
Keith, J. A. et al. Combining machine learning and computational
chemistry for predictive insights into chemical systems. Chem.
Rev. 121, 9816–9872 (2021).
24.
Ma, S. & Liu, Z.-P. Machine learning potential era of zeolite simu-
lation. Chem. Sci. 13, 5055–5068 (2022).
25.
Takamoto, S. et al. Towards universal neural network potential for
material discovery applicable to arbitrary combination of 45 ele-
ments. Nat. Commun. 13, 2991 (2022).
26.
Tran, R. et al. The open catalyst 2022 (OC22) dataset and chal-
lenges for oxide electrocatalysts. ACS Catal. 13, 3066–3084
(2023).
27.
Deng, B. et al. CHGNet as a pretrained universal neural network
potential for charge-informed atomistic modelling. Nat. Mach.
Intell. 5, 1031–1041 (2023).
28.
Zhang, D. et al. DPA-2: Towards a universal large atomic model for
molecular and material simulation. Preprint at https://doi.org/10.
48550/arXiv.2312.15492 (2023).
29.
Batatia, I. et al. A foundation model for atomistic materials
chemistry. Preprint at https://doi.org/10.48550/arXiv.2401.
00096 (2024).
30.
Jinnouchi, R., Lahnsteiner, J., Karsai, F., Kresse, G. & Bokdam, M.
Phase transitions of hybrid perovskites simulated by machine-
learning force fields trained on the fly with Bayesian inference.
Phys. Rev. Lett. 122, 225701 (2019).
31.
Vandermause, J. et al. On-the-fly active learning of interpretable
Bayesian force fields for atomistic rare events. npj Comput. Mater.
6, 1–11 (2020).
32.
Zheng, M. & Bukowski, B. C. Probing the role of acid site dis-
tribution on water structure in aluminosilicate zeolites: Insights
from molecular dynamics. J. Phys. Chem. C 18, 7549–7559 (2024)
33.
Ramakrishnan, R., Dral, P. O., Rupp, M. & von Lilienfeld, O. A. Big
data meets quantum chemistry approximations: the Δ-machine
learning approach. J. Chem. Theory Comput. 11, 2087–2096
(2015).
34.
Šípka, M., Erlebach, A. & Grajciar, L. Constructing collective vari-
ables using invariant learned representations. J. Chem. Theory
Comput. 19, 887–901 (2023).
35.
Perdew, J. P., Burke, K. & Ernzerhof, M. Generalized gradient
approximation made simple. Phys. Rev. Lett. 77, 3865–3868
(1996).


## PDF第12页 · article


<!-- doc_777432b5efaa:p012:b000 | references_candidate | hold -->

36.
Grimme, S., Antony, J., Ehrlich, S. & Krieg, H. A consistent and
accurate ab initio parametrization of density functional dispersion
correction (DFT-D) for the 94 elements H-Pu. J. Chem. Phys. 132,
154104 (2010).
37.
Grimme, S., Ehrlich, S. & Goerigk, L. Effect of the damping func-
tion in dispersion corrected density functional theory. J. Comput.
Chem. 32, 1456–1465 (2011).
38.
Erlebach, A., Nachtigall, P. & Grajciar, L. Accurate large-scale
simulations of siliceous zeolites by neural network potentials. npj
Comput. Mater. 8, 1–12 (2022).
39.
Eldar, Y., Lindenbaum, M., Porat, M. & Zeevi, Y. The farthest point
strategy for progressive image sampling. IEEE Trans. Image Pro-
cess. 6, 1305–1315 (1997).
40.
Imbalzano, G. et al. Automatic selection of atomic fingerprints and
reference configurations for machine-learning potentials. J.
Chem. Phys. 148, 241730 (2018).
41.
Bartók, A. P., Kondor, R. & Csányi, G. On representing chemical
environments. Phys. Rev. B 87, 184115 (2013).
42.
George, J., Hautier, G., Bartók, A. P., Csányi, G. & Deringer, V. L.
Combining phonon accuracy with high transferability in Gaussian
approximation potential models. J. Chem. Phys. 153, 044104
(2020).
43.
Erhard, L. C., Rohrer, J., Albe, K. & Deringer, V. L. A machine-
learned interatomic potential for silica and its relation to empirical
models. npj Comput. Mater. 8, 1–12 (2022).
44.
Sivaraman, G. et al. Machine-learned interatomic potentials by
active learning: amorphous and liquid hafnium dioxide. npj
Comput. Mater. 6, 104 (2020).
45.
Heard, C. J., Grajciar, L. & Nachtigall, P. The effect of water on the
validity of Löwenstein’s rule. Chem. Sci. 10, 5705–5711 (2019).
46.
Sun, J., Ruzsinszky, A. & Perdew, J. P. Strongly constrained and
appropriately normed semilocal density functional. Phys. Rev.
Lett. 115, 036402 (2015).
47.
Bonati, L. & Parrinello, M. Silicon liquid structure and crystal
nucleation from ab initio deep metadynamics. Phys. Rev. Lett. 121,
265701 (2018).
48.
Bocus, M. et al. Nuclear quantum effects on zeolite proton hop-
ping kinetics explored with machine learning potentials and path
integral molecular dynamics. Nat. Commun. 14, 1008 (2023).
49.
Tan, A. R., Dietschreit, J. C. B. & Gomez-Bombarelli, R. Enhanced
sampling of robust molecular datasets with uncertainty-based
collective variables. Preprint at https://doi.org/10.48550/arXiv.
2402.03753 (2024).
50.
Temelso, B., Archer, K. A. & Shields, G. C. Benchmark structures
and binding energies of small water clusters with anharmonicity
corrections. J. Phys. Chem. A 115, 12034–12046 (2011).
51.
Schütt, K. T., Sauceda, H. E., Kindermans, P.-J., Tkatchenko, A. &
Müller, K.-R. SchNet - A deep learning architecture for molecules
and materials. J. Chem. Phys. 148, 241722 (2018).
52.
Sours, T. G. & Kulkarni, A. R. Predicting structural properties of
pure silica zeolites using deep neural network potentials. J. Phys.
Chem. C 127, 1455–1463 (2023).
53.
Schütt, K., Unke, O. & Gastegger, M. Equivariant message passing
for the prediction of tensorial properties and molecular spectra. In
Proceedings of the 38th International Conference on Machine
Learning 9377–9388 (PMLR, 2021).
54.
Batzner, S. et al. E(3)-equivariant graph neural networks for data-
efficient and accurate interatomic potentials. Nat. Commun. 13,
2453 (2022).
55.
Batatia, I., Kovacs, D. P., Simm, G., Ortner, C. & Csanyi, G. MACE:
higher order equivariant message passing neural networks for fast
and accurate force fields. Adv. Neural Inf. Process. Syst. 35,
11423–11436 (2022).
56.
van der Maaten, L. & Hinton, G. Visualizing Data using t-SNE. J.
Mach. Learn Res. 9, 2579–2605 (2008).


<!-- doc_777432b5efaa:p012:b001 | references_candidate | hold -->

57.
Hautier, G., Ong, S. P., Jain, A., Moore, C. J. & Ceder, G. Accuracy
of density functional theory in predicting formation energies of
ternary oxides from binary oxides and its implication on phase
stability. Phys. Rev. B 85, 155208 (2012).
58.
Joshi, K. L., Psofogiannakis, G., van Duin, A. C. T. & Raman, S.
Reactive molecular simulations of protonation of water clusters
and depletion of acidity in H-ZSM-5 zeolite. Phys. Chem. Chem.
Phys. 16, 18433–18441 (2014).
59.
Tsapatsis, M. Toward high-throughput zeolite membranes. Sci-
ence 334, 767–768 (2011).
60.
Yu, N., Wang, R. Z. & Wang, L. W. Sorption thermal storage for solar
energy. Prog. Energ. Combust. 39, 489–514 (2013).
61.
Stanciakova, K., Louwen, J. N., Weckhuysen, B. M., Bulo, R. E. &
Göltl, F. Understanding water–zeolite interactions: on the accu-
racy of density functionals. J. Phys. Chem. C 125, 20261–20274
(2021).
62.
Saha, I., Erlebach, A., Nachtigall, P., Heard, C. J. & Grajciar, L.
Reactive Neural Network Potential for Aluminosilicate Zeolites and
Water: Quantifying the effect of Si/Al ratio on proton solvation and
water diffusion in H-FAU. Preprint at https://doi.org/10.26434/
chemrxiv-2022-d1sj9-v3 (2022).
63.
Resasco, D. E., Crossley, S. P., Wang, B. & White, J. L. Interaction of
water with zeolites: a review. Cataly. Rev. 63, 302–362 (2021).
64.
Roy, S., Dürholt, J. P., Asche, T. S., Zipoli, F. & Gómez-Bombarelli,
R. Learning a reactive potential for silica-water through uncer-
tainty attribution. Preprint at https://doi.org/10.48550/arXiv.2307.
01705 (2023).
65.
Zhang, H. et al. Open-pore two-dimensional MFI zeolite nanosh-
eets for the fabrication of hydrocarbon-isomer-selective mem-
branes on porous polymer supports. Angew. Chem. Int. Ed. 55,
7184–7187 (2016).
66.
Jin, M., Liu, M., Nachtigall, P., Grajciar, L. & Heard, C. J. Mechanism
of zeolite hydrolysis under basic conditions. Chem. Mater. 33,
9202–9212 (2021).
67.
Kubicki, J., Xiao, Y. & Lasaga, A. Theoretical reaction pathways for
the formation of [Si(OH)5]1- and the deprotonation of orthosilicic
acid in basic solution. Geochim. Cosmochim. Acta 57, 3847–3853
(1993).
68.
Cypryk, M. & Apeloig, Y. Mechanism of the acid-catalyzed Si-O
bond cleavage in siloxanes and siloxanols. A theoretical study.
Organometallics 21, 2165–2175 (2002).
69.
Zhang, L., Chen, K., Chen, B., White, J. L. & Resasco, D. E. Factors
that determine zeolite stability in hot liquid water. J. Am. Chem.
Soc. 137, 11810–11819 (2015).
70.
Maag, A. R. et al. ZSM-5 decrystallization and dealumination in hot
liquid water. Phys. Chem. Chem. Phys. 21, 17880–17892
(2019).
71.
Ryder, J. A., Chakraborty, A. K. & Bell, A. T. Density functional
theory study of proton mobility in zeolites: proton migration and
hydrogen exchange in ZSM-5. J. Phys. Chem. B 104, 6998–7011
(2000).
72.
Sierka, M. & Sauer, J. Proton mobility in chabazite, faujasite, and
ZSM-5 zeolite catalysts. comparison based on ab initio calcula-
tions. J. Phys. Chem. B 105, 1603–1613 (2001).
73.
Stanciakova, K., Ensing, B., Göltl, F., Bulo, R. E. & Weckhuysen, B. M.
Cooperative role of water molecules during the initial stage of
water-induced zeolite dealumination. ACS Catal. 9, 5119–5135
(2019).
74.
Mardirossian, N. & Head-Gordon, M. Thirty years of density func-
tional theory in computational chemistry: an overview and
extensive assessment of 200 density functionals. Mol. Phys. 115,
2315–2372 (2017).
75.
Barducci, A., Bussi, G. & Parrinello, M. Well-tempered metady-
namics: a smoothly converging and tunable free-energy method.
Phys. Rev. Lett. 100, 020603 (2008).


## PDF第13页 · article


<!-- doc_777432b5efaa:p013:b000 | references_candidate | hold -->

76.
Borgmans, S., Rogge, S. M., Vanduyfhuys, L. & Van Speybroeck, V.
OGRe: Optimal grid refinement protocol for accurate free energy
surfaces and its application to proton hopping in zeolites and 2D
COF stacking. J. Chem. Theory Comput. 19, 9032–9048 (2023).
77.
Mardirossian, N. & Head-Gordon, M. ωB97X-V: a 10-parameter,
range-separated hybrid, generalized gradient approximation
density functional with nonlocal correlation, designed by a
survival-of-the-fittest strategy. Phys. Chem. Chem. Phys. 16,
9904–9924 (2014).
78.
Najibi, A. & Goerigk, L. The nonlocal kernel in van der Waals
density functionals as an additive correction: an extensive analysis
with special emphasis on the B97M-V and ωB97M-V approaches. J.
Chem. Theory Comput. 14, 5725–5738 (2018).
79.
Huang, B., Von Rudorff, G. F. & Von Lilienfeld, O.A. The central role
of density functional theory in the AI age. Science 381, 170–175
(2023).
80.
Berger, F., Rybicki, M. & Sauer, J. Molecular dynamics with che-
mical accuracy-alkane adsorption in acidic zeolites. ACS Catal. 13,
2011–2024 (2023).
81.
Klemm, H. W. et al. A silica bilayer supported on Ru(0001): fol-
lowing the crystalline-to vitreous transformation in real time with
spectro-microscopy. Angew. Chem. Int. Ed. 59, 10587–10593
(2020).
82.
Kirfel, A. & Eichhorn, K. Accurate structure analysis with syn-
chrotron radiation. The electron density in Al2O3 and Cu2O. Acta
Crystallogr. Sect. A 46, 271–284 (1990).
83.
Zhou, R.-S. & Snyder, R. L. Structures and transformation
mechanisms of the η, γ and θ transition aluminas. Acta Crystallogr.
Sect. B 47, 617–630 (1991).
84.
Christensen, A. N. et al. Deuteration of crystalline hydroxides.
hydrogen bonds of gamma-AlOO(H,D) and gamma-FeOO(H,D).
Acta Chem. Scand. 36a, 303–308 (1982).
85.
Balan, E., Lazzeri, M., Morin, G. & Mauri, F. First-principles study of
the OH-stretching modes of gibbsite. Am. Mineral. 91, 115–119
(2006).
86.
Stuckenschmidt, E., Joswig, W. & Baur, W. H. Flexibility and dis-
tortion of the collapsible framework of NAT topology: the crystal
structure of H3O-natrolite. Eur. J. Mineral. 8, 85–92 (1996).
87.
Dera, P., Prewitt, C. T., Japel, S., Bish, D. L. & Johnston, C. T.
Pressure-controlled polytypism in hydrous layered materials. Am.
Mineral. 88, 1428–1435 (2003).
88.
Bryantsev, V. S., Diallo, M. S., van Duin, A. C. T. & Goddard, W. A. I.
Evaluation of B3LYP, X3LYP, and M06-class density functionals for
predicting the binding energies of neutral, protonated, and
deprotonated water clusters. J. Chem. Theory Comput. 5,
1016–1026 (2009).
89.
Kamb, B. Ice. II. A proton-ordered form of ice. Acta Crystallogr. 17,
1437–1449 (1964).
90.
Bernal, J. D. & Fowler, R. H. A theory of water and ionic solution,
with particular reference to hydrogen and hydroxyl ions. J. Chem.
Phys. 1, 515–548 (1933).
91.
Nosé, S. A unified formulation of the constant temperature
molecular dynamics methods. J. Chem. Phys. 81, 511–519 (1984).
92.
Hoover, W. G. Canonical dynamics: equilibrium phase-space dis-
tributions. Phys. Rev. A 31, 1695–1697 (1985).
93.
Kingma, D. P. & Ba, J. Adam: a method for stochastic optimization.
In 3rd International Conference on Learning Representations, ICLR
2015, San Diego, CA, USA, May 7-9, 2015, Conference Track Pro-
ceedings (eds Bengio, Y. & LeCun, Y.) (ICLR, 2015).
94.
Thang, H. V. et al. The Brønsted acidity of three- and two-
dimensional zeolites. Micropor. Mesopor. Mat. 282, 121–132 (2019).
95.
Treps, L., Gomez, A., de Bruin, T. & Chizallet, C. Environment,
stability and acidity of external surface sites of silicalite-1 and ZSM-
5 micro and nano slabs, sheets, and crystals. ACS Catal. 10,
3297–3312 (2020).


<!-- doc_777432b5efaa:p013:b001 | references_candidate | hold -->

96.
Baerlocher, C.H., Meier, W. M. & Olson, D. M. Attas of Zeolite Fra-
mework Types, 5th edn. (Elsevier, Amsterdam, 2001).
97.
Baerlocher,C.H.&McCusker,L.Databaseofzeolitestructureshttp://
www.iza-structure.org/databases/ (accessed: 8 February 2023).
98.
Piccione, P. M. et al. Thermochemistry of pure-silica zeolites. J.
Phys. Chem. B 104, 10001–10011 (2000).
99.
Tribello, G. A., Bonomi, M., Branduardi, D., Camilloni, C. & Bussi, G.
PLUMED 2: New feathers for an old bird. Comput. Phys. Commun.
185, 604–613 (2014).
100. Kresse, G. & Hafner, J. Ab initio molecular dynamics for liquid
metals. Phys. Rev. B 47, 558–561 (1993).
101.
Kresse, G. & Hafner, J. Ab initio molecular-dynamics simulation of
the liquid-metal-amorphous-semiconductor transition in germa-
nium. Phys. Rev. B 49, 14251–14269 (1994).
102.
Kresse, G. & Furthmüller, J. Efficiency of ab-initio total energy
calculations for metals and semiconductors using a plane-wave
basis set. Comp. Mater. Sci. 6, 15–50 (1996).
103.
Kresse, G. & Furthmüller, J. Efficient iterative schemes for ab initio
total-energy calculations using a plane-wave basis set. Phys. Rev.
B 54, 11169–11186 (1996).
104.
Blöchl, P. E. Projector augmented-wave method. Phys. Rev. B 50,
17953–17979 (1994).
105.
Kresse, G. & Joubert, D. From ultrasoft pseudopotentials to the
projector augmented-wave method. Phys. Rev. B 59, 1758–1775
(1999).
106.
Gale, J. D. & Rohl, A. L. The General Utility Lattice Program (GULP).
Mol. Simul. 29, 291–341 (2003).
107.
Schütt, K. T. et al. SchNetPack: a deep learning toolbox for ato-
mistic systems. J. Chem. Theory Comput. 15, 448–455 (2019).
108.
Larsen, A. H. et al. The atomic simulation environment-a Python
library for working with atoms. J. Phys. Condens. Matter 29,
273002 (2017).
109.
BIOVIA, Dassault Systèmes, Materials Studio, Version 22.1, San
Diego: Dassault Systèmes. Version 17.1.0.48, Dassault Systèmes
BIOVIA Corp., Dassault Systèmes (2022).


<!-- doc_777432b5efaa:p013:b002 | back_matter_candidate | hold -->

Acknowledgements
Charles University Centre of Advanced Materials (CUCAM) (OP VVV
Excellent Research Teams, project number CZ.02.1.01/0.0/0.0/15_003/
0000417) is acknowledged. L.G. acknowledges the support of the Pri-
mus Research Program of Charles University (PRIMUS/20/SCI/004) and
that of Czech Science Foundation (23-07616S). Computational resour-
ces were provided by the e-INFRA CZ project (ID:90254), supported by
the Ministry of Education, Youth and Sportsof the Czech Republic. C.J.H.
and L.G. acknowledge support from the Charles University Centre of
Excellence award UNCE/SCI/014.


<!-- doc_777432b5efaa:p013:b003 | back_matter_candidate | hold -->

Author contributions
A.E. performed the simulations needed to obtain the dataset, curated
the training/testing dataset, e.g., using active-learning strategies,
trained and validated the NNP models (both baseline and Δ-learned),
conceived and carried out the bulk of the generalization tests; analyzed
the data, wrote the original manuscript draft and contributed to its later
refinement. M.Š. generated the collective variables using the baseline
NNP, carried out the metadynamics simulations, and co-wrote the sec-
tions on accelerating rare event sampling using baseline model repre-
sentations. I.S. carried out a part of generalization tests, in particular the
transition state modeling, and structure analysis of the silica database.
P.N. acquired funding and partially supervised the work. C.J.H. partially
supervised the work, provided some initial datasets, co-wrote and
revised the manuscript. L.G. acquired funding, supervised the work,
contributed to data analysis/curation, carried out and analyzed the
metadynamics simulation of proton jump in H-CHA, conceived the
extensions of the baseline model, and co-wrote and revised the
manuscript.


## PDF第14页 · article


<!-- doc_777432b5efaa:p014:b000 | back_matter_candidate | hold -->

Competing interests
The authors declare no competing interests.


<!-- doc_777432b5efaa:p014:b001 | back_matter_candidate | hold -->

Additional information
Supplementary information The online version contains
supplementary material available at
https://doi.org/10.1038/s41467-024-48609-2.


<!-- doc_777432b5efaa:p014:b002 | back_matter_candidate | hold -->

Correspondence and requests for materials should be addressed to
Andreas Erlebach or Lukáš. Grajciar.


<!-- doc_777432b5efaa:p014:b003 | back_matter_candidate | hold -->

Peer review information Nature Communications thanks Alvaro Vaz-
quez-Mayagoitia, Tomas Bucko, and the other, anonymous, reviewer(s)
for their contribution to the peer review of this work. A peer review file is
available.


<!-- doc_777432b5efaa:p014:b004 | back_matter_candidate | hold -->

Reprints and permissions information is available at
http://www.nature.com/reprints


<!-- doc_777432b5efaa:p014:b005 | back_matter_candidate | hold -->

Publisher’s note Springer Nature remains neutral with regard to jur-
isdictional claims in published maps and institutional affiliations.


<!-- doc_777432b5efaa:p014:b006 | back_matter_candidate | hold -->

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


<!-- doc_777432b5efaa:p014:b007 | back_matter_candidate | hold -->

© The Author(s) 2024
