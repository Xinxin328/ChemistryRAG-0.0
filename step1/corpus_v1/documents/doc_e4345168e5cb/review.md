# doc_e4345168e5cb

> 自动解析稿；未完成领域专家审核。PDF页序从1开始，文本块不是Step 2检索切块。


## PDF第1页 · article


<!-- doc_e4345168e5cb:p001:b000 | body_candidate | candidate_not_approved -->

Article
https://doi.org/10.1038/s41467-024-46723-9
Activation and friction in enzymatic loop
opening and closing dynamics


<!-- doc_e4345168e5cb:p001:b001 | body_candidate | candidate_not_approved -->

Kirill Zinovjev1, Paul Guénon
1,2, Carlos A. Ramos-Guzmán
1,3,
J. Javier Ruiz-Pernía
1, Damien Laage
2 & Iñaki Tuñón
1,2


<!-- doc_e4345168e5cb:p001:b005 | body_candidate | candidate_not_approved -->

Received: 2 August 2023


<!-- doc_e4345168e5cb:p001:b006 | body_candidate | candidate_not_approved -->

Accepted: 4 March 2024


<!-- doc_e4345168e5cb:p001:b002 | body_candidate | candidate_not_approved -->

Protein loop dynamics have recently been recognized as central to enzymatic
activity, specificity and stability. However, the factors controlling loop opening
and closing kinetics have remained elusive. Here, we combine molecular
dynamics simulations with string-method determination of complex reaction
coordinates to elucidate the molecular mechanism and rate-limiting step for
WPD-loop dynamics in the PTP1B enzyme. While protein conformational
dynamics is often represented as diffusive motion hindered by solvent visc-
osity and internal friction, we demonstrate that loop opening and closing is
activated. It is governed by torsional rearrangement around a single loop
peptide group and by significant friction caused by backbone adjustments,
which can dynamically trap the loop. Considering both torsional barrier and
time-dependent friction, our calculated rate constants exhibit very good
agreement with experimental measurements, reproducing the change in loop
opening kinetics between proteins. Furthermore, we demonstrate the applic-
ability of our results to other enzymatic loops, including the M20 DHFR loop,
thereby offering prospects for loop engineering potentially leading to
enhanced designs.


<!-- doc_e4345168e5cb:p001:b007 | body_candidate | candidate_not_approved -->

Check for updates


<!-- doc_e4345168e5cb:p001:b003 | body_candidate | candidate_not_approved -->

Enzymes are complex and flexible structures that can adopt different
conformations necessary for their function1,2. Conformational changes
occur during the enzymatic catalytic cycle and are often required to
accommodate the substrate in the active site, position the catalytic
residues correctly for the chemical transformation, and release the
reaction product into the bulk. In some cases, these conformational
transitions are the slowest step in the catalytic cycle, limiting the
enzymatic turnover. Therefore, the mechanism and the factors gov-
erning the dynamics of enzymatic conformational changes have
attracted considerable attention in recent years3–7.
One of the most ubiquitous conformational changes observed
during the catalytic cycles of enzymes is the closing and opening
motions of loops that cover active sites. Loop motion is essential for
catalysis in many natural enzymes, such as Dihydrofolate Reductase8,
Triosephosphate
Isomerase9
or
Orotidine
5′-Monophosphate
Decarboxylase10, to name a few well-known examples. Loop closing


<!-- doc_e4345168e5cb:p001:b004 | body_candidate | candidate_not_approved -->

over active sites ensures substrate sequestration from the solvent11 and
improves active site preorganization, favoring its desolvation12.
Experimentally, the structures of the open and closed conformations
are accessible via X-ray crystallography13, while the loop opening and
closing kinetics can be measured by NMR relaxation14,15. Loop motions
are found to occur on a broad range of timescales, typically from
picoseconds to milliseconds16, and in some cases are the rate-limiting
step during the catalytic cycle. There is now growing evidence high-
lighting the tremendous importance of flexible loop dynamics not only
for the regulation of enzymatic activity17 but also for selectivity and
thermal stability17,18, and controlling the properties of flexible loops is a
promising and attractive avenue to obtain enzymes with tailored
features17.
However, this requires determining the microscopic factors
governing both the equilibrium between open and closed forms of
enzymatic loops and the kinetics of these interstate conversions, and


<!-- doc_e4345168e5cb:p001:b008 | body_candidate | candidate_not_approved -->

1Departamento de Química Física, Universidad de Valencia, 46100 Burjasot, Spain. 2PASTEUR, Département de Chimie, École Normale Supérieure, PSL
University, Sorbonne Université, CNRS, 75005 Paris, France. 3Instituto de Materiales Avanzados, Universidad Jaume I, 12071 Castelló, Spain.


<!-- doc_e4345168e5cb:p001:b009 | body_candidate | candidate_not_approved -->

e-mail: ignacio.tunon@uv.es


## PDF第2页 · article


<!-- doc_e4345168e5cb:p002:b000 | body_candidate | candidate_not_approved -->

the latter have so far remained elusive. This is largely due to the
complexity of large collective displacements occurring during the
loop motions and the delicate balance between protein-protein,
protein-solvent, and protein-ligand interactions that are involved.
Some insights into the underlying factors controlling protein con-
formational
dynamics can be gained
from experimental
and
numerical studies of protein folding. Some studies have suggested
that structural dynamics can be described as a diffusive motion on a
rough energy landscape with friction caused both by the solvent
viscosity and by intrachain protein interactions19–22. In contrast,
temperature-jump experiments23,24 suggest that loop conformational
changes can also present large activation energies. Elucidating the
molecular factors governing protein-loop dynamics thus requires
identifying the molecular rearrangements responsible for the sug-
gested barrier and the origin of friction.
The paradigm flexible loop protein that we have selected to
investigate this issue is human Protein Tyrosine Phosphatase 1B
(PTP1B). It is part of the Protein Tyrosine Phosphatases (PTPs) super-
family of enzymes whose activity is regulated by conformational loop
motions25. PTP1B is involved in the regulation of insulin and leptin
signaling and the signaling of epidermal growth factor26. It catalyzes
the dephosphorylation of one of the tyrosine residues of its protein
substrates in a two-step process involving the cleavage of the tyrosine
phosphate monoester, followed by the hydrolysis of the phos-
phoenzyme intermediate. In the first step, the thiol group of a con-
served cysteine (Cys215) acts as a nucleophile, breaking the phosphate
bond to a tyrosine residue of the substrate and forming a thiopho-
sphate enzyme intermediate. In the second step, this intermediate is
hydrolyzed thanks to the nucleophilic attack performed by a water
molecule6. Both steps are assisted by an aspartic residue (Asp181) that
acts as a general acid/base and lies on a loop known as the WPD-loop,
named for the three residues placed in the N-terminal side and con-
served in the superfamily, Trp179-Pro180-Asp181 in PTP1B. The WPD-
loop is a flexible Ω-loop consisting of a dozen residues (117–188),
including the catalytic Asp181. Although this loop can exist in both
open and closed conformations (see Fig. 1), only the closed-loop form
allows catalysis27: the loop must be closed to bring the catalytic Asp181
into proximity with the substrate in the active site. Both open and
closed forms have been observed in the apo and holo forms of the
protein25,28,29. In fact, the substrate can bind to both forms27. As seen in
Fig. 1, Asp181 forms a salt bridge with Arg112 in the open state, while in
the apo closed state, the sidechain of Asp181 is rotated to establish a
new interaction with Arg221, a residue of the active site that partici-
pates in substrate recognition.


<!-- doc_e4345168e5cb:p002:b003 | caption_candidate | candidate_not_approved -->

Fig. 1 | Open and closed states of the WPD-loop in PTP1B. Superposition of the
open (red) and closed (blue) loop conformations of PTP1B from PDB structure
6B90. On the right a closer view of the loop highlighting the positions of Asp181 and
the salt-bridges formed by this latter residue in the open (red) and closed (blue)


<!-- doc_e4345168e5cb:p002:b001 | body_candidate | candidate_not_approved -->

The loop opening and closing rate constants have been deter-
mined experimentally using NMR techniques. In the apo form of
PTP1B, the values obtained for kclosed and kopen are 22 and 890 s−1


<!-- doc_e4345168e5cb:p002:b002 | body_candidate | candidate_not_approved -->

respectively, resulting in an equilibrium constant of 40 in favor of the
open form25. A comparative study between PTP1B and the Yersinia PTP
(YopH) found that the rates of loop motions mirror the catalytic rate
constants in these two enzymes, the rate of loop motions in YopH
being about 50 times larger than for PTP1B25. However, the barriers
found for the chemical steps show only modest differences, suggest-
ing that loop motions contribute to the observed differences in the
catalytic rate constants between these two PTPs6. Kamerlin, Hengge,
and coworkers built a series of chimeric enzymes with varied com-
positions of the WPD-loop, demonstrating that point mutations along
the loop can alter the equilibrium between the open and closed states,
changing the hydrogen bonding network established by the loop27,
and affecting the enzymatic activity30. In some cases, the increased
mobility of chimeric enzymes can result in the exploration of unpro-
ductive conformations and consequently in a reduced catalytic rate
constant31. These results thus stress the key role played by loop
dynamics in PTP1B catalytic activity.
While these previous studies have already highlighted important
factors
contributing
to
the
PTP
WPD-loop
conformational
equilibrium6,27,30,32, a detailed description of the mechanism governing
the conformational change of enzymatic loops is still lacking. In this
paper, our goal is thus to characterize this mechanism and its rate-
limiting step, to identify the molecular origin of the large activation
energy measured in temperature-jump experiments, and to establish
the roles of solvent-induced and internal frictions, which have been
shown to be important for protein folding dynamics21. We combine all-
atom molecular dynamics (MD) simulations with a string-method
approach to determine the complex reaction coordinate for the open/
closed transition and critically, to identify the transition state (TS). Our
simulations show that WPD-loop opening in PTP1B results from two
successive processes: an activated and localized conformational
change first occurs in the loop backbone, followed by diffusive loop
motions. The key rate-limiting conformational change is the torsion of
a single peptide group involving the Asp181 and Phe182 residues. Our
analysis of the friction on the reaction coordinate relies on the
Grote–Hynes theory33 to describe the different response timescales in
the system and reveals that the relevant friction exclusively arises from
other torsions along the loop backbone which need to be rearranged
when the key dihedral angles switch. This strong friction leads to a
dynamical caging effect which considerably slows the barrier crossing.
Finally, we show that our picture highlighting the importance of single


<!-- doc_e4345168e5cb:p002:b004 | body_candidate | candidate_not_approved -->

states with Arg112 and Arg221 respectively. The dihedral angles Φ182 and Ψ181
controlling the rotation of the peptide bond between residues 181 and 182 are
also shown.


## PDF第3页 · article


<!-- doc_e4345168e5cb:p003:b003 | caption_candidate | candidate_not_approved -->

Fig. 2 | Characterization of the open and closed states of the WPD-loop.
a Probability distributions of the backbone dihedral angles (ϕ and ψ) corre-
sponding to the WPD-loop obtained from 10 × 100 ns MD simulations of the open
(red) and closed (blue) states along with the distances between the Cγ atom of
Asp181 and the Cζ atoms of Arg221 (d1) and Arg112 (d2).The two dihedral angles that


<!-- doc_e4345168e5cb:p003:b000 | body_candidate | candidate_not_approved -->

peptide group rotation strongly coupled to other torsions of the loop
for opening and closing kinetics applies not only to other members of
the PTP family but also extends to other types of enzymes including E.
coli Dihydrofolate Reductase. This demonstrates the general applic-
ability of our picture, offering new avenues for engineering flexible
loop dynamics in proteins.


<!-- doc_e4345168e5cb:p003:b001 | body_candidate | candidate_not_approved -->

Results
MD simulations of the open/closed state and identification of
order parameters
We ran 10 independent 100 ns long MD simulations for both open and
closed states of the PTP1B apo form to analyze the order parameters
that distinguish the two states. Running relatively shorter simulations
from uncorrelated structures is, in general, a good strategy to sample
correctly the configurational space of a given state34. We monitored all
the ψ and ϕ torsion angles of the WPD-loop backbone as well as two
distances that correspond to the salt-bridges formed in the open
(Asp181Cγ-Arg112Cζ) and closed (Asp181Cγ-Arg221Cζ) states, see Fig. 1.
The values of these distances in the X-ray open/closed conformations
are 4.3/11.5 and 7.8/4.0 Å, respectively28.
Figure 2 displays the probability distributions of the distances and
torsion angles for simulations in the closed and open states. The
analysis of the distances reveals that large transient displacements of
the loop are possible, especially for the open state, and that the
probability distributions of these distances for the two states overlap.
Therefore, it is not possible to distinguish between these two con-
formational states using only these distances or a function of them (see
Supplementary Fig. 1). In contrast, two torsion angles ψ181 and ϕ182
clearly differentiate between both states because their distributions
are clearly separated, as shown in Fig. 2 and Supplementary Fig. 1. The
difference between the two conformational states in terms of these


<!-- doc_e4345168e5cb:p003:b004 | body_candidate | candidate_not_approved -->

clearly distinguish the open and closed states are ψ181, ϕ182 (highlighted in pale
yellow). b Conformation of the Asp181-Phe182 peptide bond in the closed con-
formation. c Conformation of the Asp181-Phe182 peptide bond in the open
conformation.


<!-- doc_e4345168e5cb:p003:b002 | body_candidate | candidate_not_approved -->

torsions can be explained by the fact that the WPD-loop contains a β-
turn defined by four residues, Pro180-Asp181-Phe182-Gly183. When the
loop is closed, this β-turn adopts a standard type II conformation35,
stabilized by a hydrogen bond between the carbonyl group of Pro180
and the NH group of Gly183 (the N-O distance is 2.68 Å in the X-ray
structure of the closed form, see Supplementary Fig. 2). In the open
form, the peptide group between Asp181-Phe182 is rotated, as seen in
Fig. 2b, c, with the amide and carbonyl groups pointing in opposite
directions to those in the closed state and the Gly183N-Pro180O dis-
tance is now substantially larger, 5.22 Å in the X-ray structure. In a
recent study, Shaw and coworkers also identified this motif as the key
conformational switch in the closed-to-open transformation32.
The previous analysis reveals that both closed and open states are
stable, well separated and that the open-closed transition of the WPD-
loop involves two distinct types of motions: (i) the displacement of the
loop, which is reflected in the varying distances between Asp181 and
the two anchoring arginines, and (ii) the conformational change of the
backbone, particularly the peptide bond between residues Asp181-
Phe182. Figure 2 and Supplementary Fig. 1 illustrate the different nat-
ure of these motions, with broad fluctuations observed in terms of
distances, while the torsional angles ψ181 and ϕ182 clearly differentiate
the two states, indicating that changes in these dihedral angles are
related to a free energy barrier between the open and closed forms.
Before addressing the selection of an appropriate reaction coordinate
to obtain the free energy profile corresponding to the loop con-
formational change, it is interesting to understand the reasons for the
conformational change of the Asp181-Phe182 peptide bond. As men-
tioned earlier, the loop closes to attain a catalytically active con-
formation where the Asp181 residue forms a salt-bridge interaction
with Arg221. The formation of this interaction necessitates the rotation
of the Asp181-Phe182 peptide bond to prevent repulsion between the


## PDF第4页 · article


<!-- doc_e4345168e5cb:p004:b004 | caption_candidate | candidate_not_approved -->

Fig. 3 | Free energy landscape for the WPD-loop closed-to-open conformational
change in PTP1B. a Free energy profile for the closed (left) to open (right) tran-
sition along the s path-CV. The shaded region corresponds to the statistical
uncertainty; b Average RMSD measured for the backbone atoms of the WPD-loop
for snapshots obtained from the Umbrella Sampling simulations along the path-CV
with respect to the X-ray structures (PDB 6B90) corresponding to the closed (blue)
and open (red) states. The shaded region corresponds to the statistical uncertainty


<!-- doc_e4345168e5cb:p004:b000 | body_candidate | candidate_not_approved -->

carbonyl group and the carboxyl oxygen atoms of Asp181. This
repulsion is eliminated when the peptide bond is rotated, and the
carbonyl group is positioned towards the inner part of the loop, far
from the carboxylate group (see Fig. 1). Thus, based on MD simula-
tions, it has been observed that the open-closed transitions of the
WPD-loop involve not only a displacement but also a significant con-
formational rearrangement.


<!-- doc_e4345168e5cb:p004:b001 | body_candidate | candidate_not_approved -->

Reaction coordinate and free energy profile for the open/closed
transition
From our previous analysis, it is clear that the ψ181 and ϕ182 torsional
angles are key ingredients of a dividing surface separating the open
and closed states and thus of a putative reaction coordinate. Although
the salt-bridge distances between Asp181 and Arg112/Arg221 are not
sufficient to distinguish between the two states, they can still be
important to verify that the transition leads to the correct structures,
particularly in the case of the open state where a wide range of
structures exists6. Thus, we explored the free energy landscape for the
open/closed transition using four collective variables (CVs): ψ181, ϕ182,
Asp181Cγ-Arg221Cζ (d1) and Asp181Cγ-Arg112Cζ (d2). We employed the
Adaptive String Method (ASM)36 as explained in the “Methods” section.
This method determines the Minimum Free Energy Path (MFEP) for the
transition along these four CVs and then builds a single path-CV


<!-- doc_e4345168e5cb:p004:b005 | body_candidate | candidate_not_approved -->

(95% confidence interval); c Projection of the MFEP along the antisymmetric
combinations of the two distances and two dihedral angles used as CVs. The yellow
dot indicates the position of the Transition State; d Evolution of the individual CVs
(distances on the right vertical axis and dihedrals on the left vertical axis) along the
MFEP. The CVs used in the ASM calculations are: ψ181, ϕ182 torsional angles and the
distances Asp181Cγ-Arg221Cζ (d1) and Asp181Cγ-Arg112Cζ (d2). Vertical lines indi-
cate the stages of the process discussed in the text.


<!-- doc_e4345168e5cb:p004:b002 | body_candidate | candidate_not_approved -->

(denoted as s) to obtain a one-dimensional free energy profile using
Umbrella Sampling (see “Methods” section).
Figure 3 shows the results of applying the ASM to study the open/
closed transition of the WPD-loop in PTP1B. Figure 3a shows the
Potential of Mean Force (PMF) along the path-CV (G(s)). To demon-
strate that this method correctly drives the protein from the closed-
loop to the open-loop conformation, Fig. 3b shows the average RMSD
of the loop backbone atoms between structures sampled along the
path and the reference X-ray structures of the closed and open states.
A movie of the conformational change along the path is provided as
Supplementary Movie 1. The G(s) profile displays two rugged free
energy minima that correspond to the closed (left) and open (right)
conformations with a sharp free energy barrier of ~12 kcal·mol−1


<!-- doc_e4345168e5cb:p004:b003 | body_candidate | candidate_not_approved -->

between them. The barrier at s‡ separates the closed (s < s‡) and open
(s > s‡) configurations. The equilibrium constant between the open and
closed forms is determined by the free energy difference between the
two states. We emphasize that the latter is not the free energy differ-
ence between the most stable geometries in each form but includes a
contribution due to the number of configurations accessible in each
form. While G(s) in Fig. 3a is determined by the probability of each
specific value of the coordinate s, the relative free energies of the open
and closed states are determined by the sums of the probabilities over
the range of s values corresponding to the definition of each state.


## PDF第5页 · article


<!-- doc_e4345168e5cb:p005:b000 | body_candidate | candidate_not_approved -->

With our reaction coordinate, the valley corresponding to the open
form is significantly wider than that of the closed conformation. This
can be seen as an entropic contribution to the free energy because the
closed state is more constrained than the open state. The equilibrium
constant between open and closed states thus depends on the inte-
grated probabilities over the s ranges defining each state, as described
in the “Methods” section. The value obtained for the equilibrium
constant from our free energy profile is 1.0, indicating that both states
are equally probable. In contrast, the experimental value is 4025, which
translates into a free energy difference of 2.3 kcal·mol−1, the open state
being more stable than the closed state. The difference is within the
uncertainty of our simulations (see Fig. 3a).
Figure 3c, d represent the projection of the path on the antisym-
metric combination of distances and torsional angles and the evolu-
tion of the individual CVs along the MFEP, respectively. These figures
show that the closed-to-open transition can be decomposed into three
stages. This allows identifying the transition mechanism and the rate-
limiting step. The first and the third stages essentially correspond to a
change in the distances describing the salt bridges between Asp181-
Arg112 and Asp181-Arg221. In the transition from the closed-to-open
state, the Asp181-Arg221 salt bridge must first be broken, and finally, a
new salt bridge, Asp181-Arg112, must be formed. These processes take
place within each of the two free energy valleys, showing that these salt
bridges can be formed or broken with small free energy changes,
roughly within 2.0 kcal·mol−1. The disruption of the salt bridges is
facilitated by the presence of water molecules that can efficiently
shield the charge-charge interaction between Asp181 and the arginine,
modulating the energy gain associated to this interaction. This can be
seen in the evolution of the number of solvent molecules around the
carboxylate group of Asp181, that shows a clear increase in the inter-
mediate stages of the process (see Supplementary Fig. 3).
The second stage of the closed-to-open transition is associated to
the change in the ψ181 and ϕ182 torsional angles. These angles change
concertedly, with the first angle increasing and the second angle
decreasing. This coordinated motion allows for the complete rotation
of the Asp182-Phe182 peptide group (see Fig. 1). Once the Asp181-
Arg221 interaction is broken, the peptide group can be rotated,
resulting in the system transitioning to the open state. The open state
is then stabilized by the formation of the new Asp181-Arg112 salt
bridge. This second stage is responsible for the free energy barrier
observed in Fig. 3a and, subsequently, for the rate of the process as
discussed below.
According to the picture obtained from our MFEP calculations,
loop opening in PTP1B is a combination of two kinds of motions: the
loop displacement and the loop backbone conformational rearrange-
ment. The former occurs along a rugged free energy landscape with-
out large energy barriers, while the latter is clearly activated. To
confirm this picture, we performed free molecular dynamic simula-
tions initiated from configurations selected from the closed state and
where we rotated the peptide group between residues 181 and 182,
changing the ψ181 and ϕ182 angles from the closed state values to values
corresponding to the open state (see SI for details). Then the system
was evolved without any external bias and after 1 μs of simulation, 18 of
the 20 trajectories resulted in a stable open loop conformation with a
significant displacement from the closed position (see Supplementary
Fig. 4a). None of the trajectories reverted to a stable closed state,
confirming the existence of a significant free energy barrier. Analysis of
the loop displacement shows a linear increase of the mean squared
Asp181Cα-Gly220Cα distance with time (see Supplementary Fig. 4b, c),
corresponding to a diffusive displacement with a diffusion coefficient
of 1.18·10−2 Å2·ns−1. Considering that, according to the X-ray structures,
the Asp181Cα-Gly220Cα distance must increase by 4.4 Å from the
closed-to-open conformation, a purely diffusive loop motion should
be completed in approximately 800 ns. However, the experimental
rate constant shows that the PTP1B loop opening/closing process takes


<!-- doc_e4345168e5cb:p005:b001 | body_candidate | candidate_not_approved -->

place in the millisecond/second timescale25, indicating the presence of
a free energy barrier separating the closed and open states, in agree-
ment with the proposed PMF. Our free MD simulations demonstrate
that flipping a single peptide group, the one between residues 181–182,
is the key factor triggering the WPD-loop conformational change in
PTP1B, and that the free energy barrier in between the closed and open
states is largely associated with the rotation of this particular peptide
group. Once this rotation is completed, the loop can diffusively evolve
from the closed-to-open state. Note that temperature-jump studies on
different enzymes have demonstrated that loop conformational
changes can present a significant activation barrier, in agreement with
our picture23,24.


<!-- doc_e4345168e5cb:p005:b002 | body_candidate | candidate_not_approved -->

Evaluation of the rate constant and the impact of friction in
loop motion
According to our previous description, the inverse rate constant for
loop opening motion should be obtained by combining the inverse
rates constants for the loop displacement (1/kdis) and for the con-
formational change associated to the torsion of a single peptide bond
(1/kconf):


<!-- doc_e4345168e5cb:p005:b003 | body_candidate | hold -->

1
kclosed=open
=
1
kdis
+
1
kconf
ð1Þ


<!-- doc_e4345168e5cb:p005:b004 | body_candidate | candidate_not_approved -->

As discussed above, the displacement of the loop is a diffusive
motion that takes place in the ns-μs timescale, while the conforma-
tional change involves a large associated free energy barrier and takes
place in the ms-s timescale. Therefore, we can focus on the latter
contribution. Dihedral rotations in general and protein backbone
conformational changes in particular, can be modeled as the passage
over a one-dimensional free energy barrier subject to the friction
exerted by the environment19,37,38. This friction results, in principle,
from the coupling of solvent and protein degrees of freedom with the
reaction coordinate, in this case essentially defined by a combination
of the ψ181, ϕ182 torsional angles (see TS crossing in Fig. 3c). We can
thus express the rate constant as the product of two terms: one term
associated with the free energy barrier that can be derived from
Transition State Theory (TST) and a transmission coefficient due to the
friction:


<!-- doc_e4345168e5cb:p005:b005 | body_candidate | hold -->

kclose=open = κkTST
close=open
ð2Þ


<!-- doc_e4345168e5cb:p005:b006 | body_candidate | candidate_not_approved -->

The TST rate constant can be obtained from the free energy
barrier along the path-collective variable s as described in the “Meth-
ods” section39. In the context of protein conformational changes, the
transmission coefficient (κ) has been usually modeled with Kramers’
theory, that considers that the progress along the reaction coordinate
is delayed by frictional effects due to the coupling with other degrees
of freedom40. A key assumption of this theory is that environmental
dynamics are infinitely faster than barrier-crossing dynamics, resulting
in a full friction from all environmental coordinates. However, in the
present situation, only part of the environment can respond on the
timescale of barrier crossing, resulting in significant deviations from
the behavior expected by this theory33,41. In this study, we used the
Grote–Hynes (GH) approach based on the generalized Langevin
equation to include frequency-dependent frictional effects on the
reaction rate constant, accounting for the different response time-
scales of environmental degrees of freedom (see SI for details)33.
The rate constants corresponding to the opening and closing
processes are reported in Table 1. The information required for their
calculation is provided in Supplementary Table 6. The calculated rate
constants closely match the experimental values, with a maximum
difference of only one order of magnitude. This can be translated into
an error of only 2 kcal·mol−1 in the corresponding activation free


## PDF第6页 · article


<!-- doc_e4345168e5cb:p006:b000 | body_candidate | candidate_not_approved -->

energies. The statistical uncertainties obtained for the opening and
closing activation free energies (see SI) are of 1.1 kcal·mol−1.
The observed agreement between experimental and calculated
rate constants supports the theoretical framework chosen to describe
the loop opening process. In our approach, the rate is determined by a
combination of a free energy barrier and a friction term, which enters
through the transmission coefficient and slows down the process.
Notably, the effect of the friction on the rate constant is not negligible.
The value of the transmission coefficient according to GH is κ = 0.17
(see Supplementary Table 6), which reduces the rate of the process by
almost one order of magnitude with respect to the TST estimation.
Although the value of κ is small, Kramers’ prediction is significantly
smaller (κKr = 0.05), indicating that this theory overestimates the effect
of
friction
by
ignoring
its
time
dependence,
as
previously
recognized33,41. In general, the GH theory yields values that align more
closely with transmission coefficients obtained from molecular
dynamics (MD) simulations compared to Kramers’ approach42. The
value predicted here by GH theory agrees with the calculated ratio of
reactive trajectories estimated from the free trajectories initiated at
the TS depicted in Supplementary Fig. 5 (13 out of 60 trajectories are
reactive, i.e., evolve from closed-to-open states, some of them under-
going recrossings). This ratio serves as a qualitative estimation of the
transmission coefficient derived from MD simulations and is useful to
stress the better performance of GH theory with respect to Kramers’
approach.
The molecular origin of friction during protein folding processes
has been long discussed in the literature. In general, both solvent and
protein degrees of freedom contribute to this friction, but the extent
of their participation seems to be case-dependent19,21,38,43. Our frame-
work provides a strategy for a systematic analysis. The time-dependent


<!-- doc_e4345168e5cb:p006:b004 | caption_candidate | candidate_not_approved -->

Table 1 | Experimental and calculated values for the rate
constants (in s−1) and equilibrium constant corresponding to
the opening/closing process of the WPD-loop in PTP1B
and YoPH


<!-- doc_e4345168e5cb:p006:b005 | body_candidate | hold -->

kopening
kclosing
Keq
PTP1B
Exp.
890
22
40


<!-- doc_e4345168e5cb:p006:b006 | body_candidate | candidate_not_approved -->

Calc.
470
470
1.0


<!-- doc_e4345168e5cb:p006:b007 | body_candidate | hold -->

YoPH
Exp.
42000
1240
34


<!-- doc_e4345168e5cb:p006:b008 | body_candidate | candidate_not_approved -->

Calc.
79000
610
130


<!-- doc_e4345168e5cb:p006:b002 | caption_candidate | candidate_not_approved -->

Fig. 4 | Contributions to the friction acting on the conformational change of
the WPD-loop in PTP1B. a Time-dependent friction acting on the reaction coor-
dinate for the closed-to-open loop transition in PTP1B, calculated at the TS. The
total friction is decomposed into contributions from solvent and intramolecular


<!-- doc_e4345168e5cb:p006:b001 | body_candidate | hold -->

friction and its power spectra for the conformational change of the
PTP1B WPD-loop are presented in Fig. 4. The friction exerted by the
environment on the reaction coordinate is so high (the friction at t = 0
equals 960cm−1) that it leads to a force that surpasses the force pro-
duced by the underlying free energy barrier  1
2 ω2
eqðs  szÞ, where
ωeq = 409cm1. This indicates that the motion of the system at the TS
enters the so-called polarization caging regime (different friction
regimes in GH theory are discussed in the SI)42. In this regime, the
environment can dynamically trap the system in the TS region, so that
relaxation of the system from the TS is controlled by the motion of the
coupled degrees of freedom in the environment. The analysis of the
free trajectories started at the TS confirms such a caging regime, where
the system remains in the TS region for several ps in some of the
trajectories (see Supplementary Fig. 5).
A unique feature of our GH approach is that it provides a detailed
determination of the degrees of freedom responsible for the friction
on loop motion. To determine which degrees of freedom are coupled
to the reaction coordinate we recalculated the friction coming from
the forces exerted by the solvent and the protein separately, taking
advantage of the pairwise nature of the force field. We further
decomposed the protein contribution to the friction into inter- and
intramolecular contributions (backbone and sidechain torsions). Fig-
ure 4a shows the different contributions to the total friction including
solvent and protein intramolecular contributions (stretching, bending,
and torsions). This demonstrates that the protein term almost entirely
determines the friction acting on the loop conformational change.
Figure 4b shows the power spectrum of the friction, focusing on the
lower frequency region. Slower movements are responsible for the
deviation of the transmission coefficient from unity since these
motions may lag behind the progress of the system along the reaction
coordinate, causing the trajectory to return to the reactants valley or
the caging effect mentioned above. An analysis of the friction power
spectrum indicates that some stretching/bending contributions
appear in the 200–700 cm−1 region while torsions mainly appear in the
region below 400 cm−1 and constitute the only contribution below
200 cm−1. Among these torsions, ϕ and ψ backbone angles make the
most significant contribution to the friction, indicating the resistance
of the loop backbone to follow the rotation of the Asp181-Phe182
peptide group. Supplementary Fig. 6 shows a Fourier Transform ana-
lysis of the motion of the ϕ and ψ backbone angles coupled to the
reaction coordinate at the TS, which shows that the low-frequency
contributions to the friction are largely dominated by two particular


<!-- doc_e4345168e5cb:p006:b003 | body_candidate | candidate_not_approved -->

protein forces, which is responsible for almost all the friction; b Power spectra of
the total friction and the contribution caused by torsions, separating the con-
tributions of backbone torsions (ϕ and ψ) from the remaining protein torsions.


## PDF第7页 · article


<!-- doc_e4345168e5cb:p007:b000 | body_candidate | candidate_not_approved -->

torsions, ψ182 (from Phe182) and ϕ183 (from Gly183). As discussed
below, this indicates that the magnitude of the torsional friction is
sequence-dependent.
This study presents a rigorous decomposition of the contribu-
tions to the friction that occurs during a protein conformational
change (within the pairwise approximation of the force field). Our
findings reveal that the torsional motions of the loop backbone resist
the conformational change. In the context of protein folding, time-
resolved fluorescence anisotropy has been used to show that short-
range backbone dihedrals cause the friction acting during conforma-
tional transitions of intrinsically disordered proteins22. Furthermore,
simulations of peptide and protein folding processes have shown that
internal friction effects can be ascribed to torsional barriers19,41. In the
case of the loop opening and closing motion in PTP1B, we have
demonstrated that barrier crossing takes place under strong internal
friction due to the accommodation of those torsions that are coupled
to the conformational change. This coupling can be efficiently cap-
tured as a time-dependent friction acting on a properly chosen reac-
tion coordinate. It must be emphasized that while friction can account
for a rate constant reduction roughly by a factor of 10, the barrier
height remains the main factor controlling loop kinetics.
Our proposed mechanism for the opening/closing conforma-
tional change of a loop consists of two types of motions: diffusive
displacement and activated torsional rearrangement. The torsional
rearrangement occurs around a specific peptide group (Asp181-Phe182
in the WPD-loop of PTP1B). The resistance of the rest of the loop to the
conformational transition can be considered as a frictional force acting
on the reaction coordinate. We now demonstrate that this picture is
general and we show how it applies to other protein loops, first for
another member of the PTP family and then for a different type of
enzymes.


<!-- doc_e4345168e5cb:p007:b001 | body_candidate | candidate_not_approved -->

The YopH case
A particularly interesting system is the YopH, another member of the
PTP family that also contains a WPD-loop, like PTP1B. The WPD-loop of
YopH also has a β-turn but composed in this case by residues Pro355-
Asp356-Gln357-Thr358. Another difference between the two enzymes
is that the catalytic aspartate of YopH (Asp356) forms a salt bridge with
an arginine (Arg409) only in the closed state (apo form), whereas in the
open state, Asp356 interacts with Ser289. The main difference in
conformation between the loop backbones in the open and closed
forms of the YopH loop is the rotation of the peptide group Asp356-
Gln357 (see Supplementary Fig. 2). Interestingly, the experimental rate
constant for loop opening in YopH is about two orders of magnitude
larger than that of PTP1B25. As explained in the “Methods” section, we
followed a similar computational protocol to that used in PTP1B to
estimate the rate and equilibrium constants for the open/closed con-
formational change of the WPD-loop in YopH. The values obtained for
the rate and equilibrium constants for the loop change in YopH (see
Table 1) are in very good agreement with the experimental
observations.
To understand the similarities and differences between the con-
formational changes of the WPD-loop in PTP1B and YopH, we analyze
the MFEP obtained for the latter in Fig. 5a. The picture obtained for the
loop conformational change in YopH is very similar to that described
for PTP1B: the process is a combination of a diffusive displacement of
the loop and an activated rotation of the Asp356-Gln357 peptide group
(see evolution of distances and torsional angles in Fig. 5b). After the
free energy barrier, the open state valley presents a first minimum
corresponding to the formation of a transient salt-bridge interaction
between residues Asp356 and Lys447, with an average Cγ-Nζ distance
of 3.6 ± 0.3 Å. Once this interaction is broken, the system evolves
towards a completely open structure. The free energy barrier in YopH
is about 3 kcal·mol−1 smaller than in the case of PTP1B, which explains
the observed increase in the rate constants. One contribution to the


<!-- doc_e4345168e5cb:p007:b002 | body_candidate | candidate_not_approved -->

reduced activation free energy for loop opening in YopH with respect
to PTP1B is the composition of the β-turn. The residue in the fourth
position of this β-turn is bulkier in YopH than in the WPD-loop of PTP1B
(Thr358 in YopH versus Gly183 in PTP1B). This results in a weaker
hydrogen bond between the carbonyl group of the first residue and the
NH group of the fourth residue of the β-turn in the case of YopH, as
seen in Supplementary Fig. 2. This difference may be the origin of the
increased free energy barrier in PTP1B, because this intra-β-turn
hydrogen bond must be broken at the TS (see Supplementary Fig. 7).
The time-dependent friction acting on the reaction coordinate for
the loop change is presented in Fig. 5c. The friction is smaller for YopH
than in the case of PTP1B, but still corresponds to a caging regime
where the initial friction is larger than the equilibrium reaction fre-
quency (see Supplementary Table 6). The transmission coefficient
obtained for YopH is larger than for PTP1B: 0.24 versus 0.17, reflecting
the smaller friction. This friction in YopH is also dominated by intra-
molecular contributions to the force field, and the role of inter-
molecular interactions is negligible. The power spectra (Fig. 5d) shows
that the reduced friction in YopH compared to PTP1B is due to the
smaller contribution of backbone torsions in YopH, which dominate
the friction at low frequencies below 50 cm−1, while in PTP1B backbone
torsions were predominant already at 200 cm−1. The comparison of the
Fourier transforms of the time evolution of the backbone torsions
coupled to the reaction coordinate show that the lack of Phe and Gly at
positions three and four of the β-turn explains the differences
observed in the friction acting on both enzymes These observations
suggest that the internal friction arising due to torsional relaxation is
controlled by the local sequence composition, in agreement with a
recent experimental study on the origin of friction in the folding of
intrinsically disordered proteins43.


<!-- doc_e4345168e5cb:p007:b003 | body_candidate | candidate_not_approved -->

Extension to other enzymatic systems
Our picture of the protein-loop opening mechanism applies to a broad
range of systems beyond the PTP family. Upon inspection of several
X-ray structures of enzymes with loops in open and closed con-
formations, we have observed that the torsional difference between
the backbones in the two conformations is primarily due to a local
rotation around a single peptide group. In the case of Triosephosphate
Isomerase, the open and closed forms of loop 644,45 differ in the
orientation of the carbonyl and amide groups of the Leu174-Ala175
peptide group. A similar difference is observed for the loop closing the
active site in Lactate Dehydrogenase (Arg105-Leu106 peptide group in
the rabbit version)46. Finally, in the case of the Zika virus helicase47, the
conformational change of motif V involves the rotation of the Met414-
Gly415 peptide group48.
A paradigmatic example for loop conformational changes is the
M20 loop of E. coli Dihydrofolate Reductase (EcDHFR)49. This loop is
key for catalysis and it experiences a conformational rearrangement
from closed-to-open and then to occluded conformations along the
catalytic cycle. The closed conformation of the M20 loop, found in the
Michaelis complex, is stabilized by hydrogen bonding to the FG loop.
After the chemical step, the M20 loop adopts the occluded con-
formation, stabilized by hydrogen bonds to the neighboring GH loop.
NMR experiments indicate that the exchange between M20 con-
formations occurs in the millisecond timescale, being sensitive to the
presence of different ligands50. We simulated here the closed-to-open
part of the complete transition using a protocol similar to that applied
to the members of the PTP family. For the selection of CVs, we ran MD
simulations of the closed and open states and observed little or no
overlap for the probability distributions of the ψ17 and ϕ18 torsional
angles that define the rotation of the peptide group Glu17-Asn18. We
also observed no overlap for the probability distributions of the con-
tiguous ϕ17, indicating a very strong coupling of this torsional angle
with the rotation of the Glu17-Asn18 peptide group (see Supplemen-
tary Fig. 8) and then ϕ17 was also included as a CV. This finding agrees


## PDF第8页 · article


<!-- doc_e4345168e5cb:p008:b003 | caption_candidate | candidate_not_approved -->

Fig. 5 | Results for the closed-to-open conformational change of the WPD-loop
in YopH. a Free energy profile for the closed (left) to open (right) transition along
the s path-CV as obtained from the string method. The shaded region corresponds
to the statistical uncertainty (95% CI); b Evolution of the individual CVs (distances in
right vertical axis and dihedrals left vertical axis) along the MFEP. The selected CVs
are the torsional angles ψ357, ϕ358 and the distances Asp356Cγ-Arg409Cζ (d1),
Asp356Cγ-Ser289 Oγ (d2) and Asp356Cα-Gly408Cα (d3). c Time-dependent friction


<!-- doc_e4345168e5cb:p008:b000 | body_candidate | candidate_not_approved -->

with the friction analysis presented above that emphasizes the role of
contiguous torsions during the rotation of a peptide group. The dis-
tances selected to guide the displacement of the loop were Asn18Cγ-
His45Cα and Asn18Cγ-Glu120Cα, that increase/decrease significantly
from the closed to the open state, respectively. The first distance
corresponds to a contact formed in the closed state, while the distance
with respect to Glu120 defines the positioning of the Met20 loop
relative to the FG one (see Supplementary Fig. 8c). The results of the
string calculations carried out for this set of 5 CVs is shown in Fig. 6.
The conformational change from closed-to-open present an activation
free energy of 6.5 kcal·mol−1 (Fig. 6a), which is compatible with the
values observed for the complete conformational transition50. The
loop RMSD values determined with respect to the X-ray structures,
show that our simulations successfully lead the protein from the
closed-to-open state (Fig. 6b). As in the preceding examples the free
energy profile shows two minima corresponding to the closed and
open states separated by torsional barriers. The main contribution to
this barrier is the rotation of the peptide Glu17-Asn18, as observed
from the evolution of the CVs (Fig. 6c). In this case, the conformational
readjustment of the contiguous torsion ϕ17 causes a second free
energy barrier before ψ17 and ϕ18 can relax to the values correspond-
ing to the open state. Note that this second torsional barrier can be
seen as an extreme case of strong friction leading to a caging regime
discussed above, reflected here in the existence of a high-energy


<!-- doc_e4345168e5cb:p008:b004 | body_candidate | candidate_not_approved -->

acting on the reaction coordinate for the closed-to-open loop transition calculated
at the TS. The total friction is decomposed in contributions coming from solvent
and intramolecular protein contributions, the latter is responsible for most of the
friction; d Power spectra of the total friction and the contribution due to torsions,
with the contributions of backbone (ϕ and ψ) separated from the rest of the protein
torsions.


<!-- doc_e4345168e5cb:p008:b001 | body_candidate | candidate_not_approved -->

intermediate. MD simulations (see Supplementary Fig. 9) show that
this intermediate can exist during tens of ns before relaxing to the
open state. The results obtained in the case of the EcDHFR M20 loop
thus confirm the picture derived from the simulations of PTPs
enzymes: loop conformational transitions can be described as a local
change in a peptide group coupled to neighbor backbone torsions.


<!-- doc_e4345168e5cb:p008:b002 | body_candidate | candidate_not_approved -->

Discussion
Loop motions are crucial constituents of protein dynamics during the
catalytic cycle of many enzymes. Loop opening and closing allow the
binding of the substrate in the active site and/or bring different reac-
tion partners together within adequate distances and orientation.
Therefore, understanding the mechanisms that govern loop motions is
necessary to rationalize enzyme behavior and to engineer better bio-
catalysts. In this study, we conducted a computational analysis of the
opening/closing conformational change of the WPD-loop in two PTP
enzymes, PTP1B and YopH, and of the M20 loop in EcDHFR. The WPD-
loop loop contains one of the key residues for the phosphatase activity
of these enzymes, Asp181 or Asp356, and loop closing over the active
site is a necessary step for catalysis. Our simulations are based on a
path-collective variable that depends on a combination of few dis-
tances and torsions that define the position of the loop and the con-
formational changes in the backbone. The rate constants for the loop
opening and closing transitions obtained within this picture are in


## PDF第9页 · article


<!-- doc_e4345168e5cb:p009:b004 | caption_candidate | candidate_not_approved -->

Fig. 6 | Free energy landscape for the M20 loop closed-to-open conformational
change in EcDHFR. a Free energy profile for the closed (left) to open (right)
transition along the s path-CV. The shaded region corresponds to the statistical
uncertainty (95% CI); b Average RMSD measured for the backbone atoms of the
M20 loop for snapshots obtained from the Umbrella Sampling simulations along
the path-CV with respect to the X-ray structures (PDB 1RA1 and 1RX2)


<!-- doc_e4345168e5cb:p009:b000 | body_candidate | candidate_not_approved -->

excellent agreement with experimental observations for both the
WPD-loop of PTP1B and YopH. According to our findings, the transi-
tion of the loop between the closed and open conformations can be
described as a combination of a diffusive displacement of the loop and
a local torsional rearrangement that requires crossing a significant
barrier. This free energy barrier is associated with the torsional rear-
rangement of the two dihedral angles that govern the rotation of a
single peptide group, Asp181-Phe182 or Asp356-Gln357 in PTP1B and
YopH, respectively. The same general picture holds in the case of the
closed-to-open transition for the M20 loop of EcDHFR, where the
rotation of the Glu17-Asn18 determines the conformational transition.
The conformational change defined by a ψ /ϕ pair has been shown
to be strongly coupled to the rest of loop backbone torsions and, in
particular, with the contiguous torsional angles. The loop backbone
must be adapted to the local conformational change around the
peptide group, offering a resistance that can be described as a strong
friction acting during the barrier crossing event, as in the case of PTP
enzymes, or as an additional contribution to the free energy barrier, as
in the case of EcDHFR. The coupling of other degrees of freedom,
particularly those of the solvent, is of minor importance here. We have
also shown that the friction is correctly incorporated to the rate con-
stant using Grote–Hynes equation, while Kramers’ approximation
overestimates the effect of this friction by ignoring its frequency-
dependence. For the loop conformational transition, the friction is so
strong that the barrier crossing is found in the so-called polarization
cage regime. In this regime, the motion of the slow environmental
degrees of freedom, such as the rest of torsions of the loop backbone,
is required for the system to relax off the transition state region. In the
case of EcDHFR the caging effect is so intense that it manifests itself
with the presence of an intermediate when an additional torsional
angle is incorporated in the reaction coordinate. These observations
are also relevant for the treatment of internal friction in the study of
protein folding processes, which is mainly due to torsional degrees of
freedom.
Engineering of enzymatic loops has attracted an increased
attention as a strategy to alter enzymatic function, stability, and spe-
cificity. The framework presented here offers an opportunity to
rationalize the consequences of mutations on loop kinetics. It reveals
how mutations can increase/decrease loop kinetics by decreasing/
increasing the torsional barrier associated to the backbone rearran-
gement. This is mostly a local effect around a particular peptide group
that can be understood in terms of changes in protein-loop and/or
intra-loop interactions. On the other side, mutations can also con-
tribute to a fine-tuning of loop kinetics through a change in the


<!-- doc_e4345168e5cb:p009:b005 | body_candidate | candidate_not_approved -->

corresponding to the closed (blue) and open (red) states. The shaded region cor-
responds to the statistical uncertainty; c Evolution of the individual CVs (distances
on the right vertical axis and dihedrals on the left vertical axis) along the MFEP. The
CVs used in the ASM calculations are: ϕ17, ψ17, ϕ18 torsional angles and the distances
Asn18Cγ-His45Cα (d1) and Asn18Cγ-Glu120Cα (d2).


<!-- doc_e4345168e5cb:p009:b001 | body_candidate | candidate_not_approved -->

friction, which is a more collective effect involving the rearrangement
of the whole loop backbone. This picture can be extended not only to
loop motions in other enzymatic systems but also to lid motions and
conformational changes of larger protein motifs51, which could involve
a few key torsional rearrangements determining the barrier height
accompanied by an extensive backbone readaptation entering as a
friction into the rate constant. As the importance of protein con-
formational dynamics is increasingly recognized, identifying the
molecular rearrangements that control its kinetics is critical.


<!-- doc_e4345168e5cb:p009:b002 | body_candidate | candidate_not_approved -->

Methods
Preparation of the systems
The simulation PTP1B system was based on the PDB structure 6B90,
which contains the enzyme with the studied loop in both states (closed
and open). The missing residues were taken from PDB structure 4Y14
after aligning it using PyMOL52. The hydrogen atoms and tautomeric
states were assigned with pdb4amber from AmberTools20. The pro-
tonation states were assigned with Propka 3.053 at pH = 7.0. The pro-
tonated PTP1B structures (with closed and open loop) were described
using the ff19SB force field54. OPC water55 box and sodium counterions
were added with tleap from AmberTools2056. The two systems were
then minimized, the simulation box size was relaxed by running 100 ps
of NPT MD followed by 100 ns of NVT MD using pmemd of Amber2056.
Full details of the equilibration and simulation protocol are given in the
SI. Except when indicated, all simulations employed a timestep of 2 fs
and the SHAKE algorithm57 was used to constrain bond lengths. Peri-
odic boundary conditions were applied, long-range electrostatic
interactions were treated with PME58 and a non-bonded cutoff distance
of 8.0 Å was used for van der Waals interactions. Langevin thermostat
was used to control the temperature with a collision frequency of
2.0 ps−1. The same system preparation and relaxation protocol was
used for the YopH system. In this case the starting PDB structures for
the closed and open states were 1YPT and 2I42, respectively, removing
the vanadate ion present in the active site of the latter. Missing
C-terminal residues in 1YPT were added from 2I42. In the case of
EcDHFR the reference X-ray structures for the closed and open states
were 1RX2 and 1RA1, respectively. To simulate the apo form, substrate
and cofactor were removed.
See “Data availability” section for the files containing parameters
and relaxed structures of the enzymes in the two states.


<!-- doc_e4345168e5cb:p009:b003 | body_candidate | candidate_not_approved -->

Conventional molecular dynamics
The thermodynamic ensembles with the loop in closed and open
states were obtained by running 10 × 100 ns NVT simulations in each


## PDF第10页 · article


<!-- doc_e4345168e5cb:p010:b000 | body_candidate | candidate_not_approved -->

of the two states, starting from snapshots taken every 5 ns from the
last 50 ns of the relaxation MD. To probe the response of the loop to
the conformational change in the β-turn of PTP1B, 20 replicas start-
ing from different structures with “closed” loop were run with
dihedral restraints that force the flip of the peptide bond. Then the
restraints were removed, and the replicas were allowed to evolve for
1 μs each. These MD simulations used the same specifications as
indicated above.


<!-- doc_e4345168e5cb:p010:b001 | body_candidate | candidate_not_approved -->

String simulations
Adaptive string method (ASM)36,59 is an equilibrium approach to loca-
lize the minimum free energy path between two minima. Here ASM
calculations were performed to capture both the local conformational
change (controlled by torsional angles) and the loop displacement
(controlled by distances). In ASM simulations are carried out over a
series of replicas of the system (string nodes) centered at different
positions in the space of collective variables (CVs) formed by the set of
dihedrals and distances. The string nodes (see SI for details) evolve
towards lower free energy regions while being evenly distributed,
which ensures convergence to the MFEP. Half of the nodes were
initiated with different uncorrelated structures taken from the simu-
lations of the closed state and half from different structures of the
open state. Hamiltonian replica exchange was attempted between
neighboring string nodes every 250 simulation steps, improving con-
vergence. Once the string has converged, a single path-CV, denoted as
s, is used as a reaction coordinate for subsequent umbrella sampling
free energy calculations, accumulating 10–15 ns per node. The initial
guesses and the definitions of CVs for both string calculations are
provided in the SI together with details about convergence and pro-
duction times to obtain the free energy profiles.


<!-- doc_e4345168e5cb:p010:b002 | body_candidate | candidate_not_approved -->

Rare event simulations
60 structures were selected from the TS simulation window, with
values of the path-CV differing less than ±0.1 a.m.u.1/2·Å from the value
corresponding to the maximum of the free energy profile. Trajectories
were initiated assigning velocities taken from a Maxwell-Boltzmann
distribution. Trajectories were propagated forward (t > 0) and back-
ward (t < 0) in time reversing the sign of initial velocities. Trajectories
were propagated during 2x100 ps with a timestep of 2 fs. The outcome
of the trajectories was classified as open/closed state according to the
values obtained for ψ181, ϕ182 torsional angles.


<!-- doc_e4345168e5cb:p010:b003 | body_candidate | candidate_not_approved -->

Calculation of equilibrium and rate constants and the associated
free energies
The equilibrium constant between the open and closed forms of the
loop were obtained after integration of the PMF along the reaction
coordinate (s):


<!-- doc_e4345168e5cb:p010:b005 | body_candidate | candidate_not_approved -->

R


<!-- doc_e4345168e5cb:p010:b006 | body_candidate | hold -->

s>szC1
s
 e
GðsÞ
kBTds
R


<!-- doc_e4345168e5cb:p010:b007 | body_candidate | hold -->

s<szC1
s
 e
GðsÞ
kBTds
ð3Þ


<!-- doc_e4345168e5cb:p010:b004 | body_candidate | candidate_not_approved -->

Keq =


<!-- doc_e4345168e5cb:p010:b008 | body_candidate | candidate_not_approved -->

where Cs is a normalization constant with units of the s coordinate
(1 a.m.u.1/2·Å) and s‡ is the position of the TS.
The TST rate constant can be obtained from equilibrium flux
across the dividing surface defined by the path-collective variable s39:


<!-- doc_e4345168e5cb:p010:b011 | body_candidate | candidate_not_approved -->

"
#


<!-- doc_e4345168e5cb:p010:b010 | body_candidate | hold -->

zC1
s  exp  ΔGz
s
kBT


<!-- doc_e4345168e5cb:p010:b009 | body_candidate | hold -->

kTST = 1
2
_s
 




<!-- doc_e4345168e5cb:p010:b012 | body_candidate | candidate_not_approved -->

ð4Þ


<!-- doc_e4345168e5cb:p010:b013 | body_candidate | candidate_not_approved -->

The preexponential term in Eq. (4) contains the normalization
constant and the average modulus of the velocity along the reaction
coordinate at the TS that was obtained assuming a Maxwell-Boltzmann
distribution and the reduced masses of the reaction coordinate at the


<!-- doc_e4345168e5cb:p010:b014 | body_candidate | candidate_not_approved -->

TS (0.917 and 1.032 for PTP1B and YopH, respectively). The term in the
exponential contains the free energy difference between reactants
(closed/open states) and the TS:


<!-- doc_e4345168e5cb:p010:b015 | body_candidate | hold -->

ΔGz
s = GðszÞ  kBT  ln
Z


<!-- doc_e4345168e5cb:p010:b016 | body_candidate | hold -->

s
C1
s
 e
GðsÞ
kBTds
ð5Þ


<!-- doc_e4345168e5cb:p010:b017 | body_candidate | candidate_not_approved -->

The reaction and activation free energies were then derived from
the equilibrium and rate constants, respectively:


<!-- doc_e4345168e5cb:p010:b018 | body_candidate | hold -->

ΔGeq = kBTlnKeq
ð6Þ


<!-- doc_e4345168e5cb:p010:b019 | body_candidate | hold -->

ΔGz
i = kBTln kih
kBT = kBTln κkTST
i
h
kBT
ð7Þ


<!-- doc_e4345168e5cb:p010:b020 | body_candidate | candidate_not_approved -->

where i stands for closing/opening processes. The contribution of the
transmission coefficient to the activation free energy can be evaluated
as:


<!-- doc_e4345168e5cb:p010:b021 | body_candidate | hold -->

ΔGz
κ = kBTln κ
ð8Þ


<!-- doc_e4345168e5cb:p010:b022 | body_candidate | candidate_not_approved -->

Grote–Hynes simulations
Using the fluctuation-dissipation theorem, the time-dependent friction
acting on the reaction coordinate at the TS can be calculated from the
autocorrelation of the forces projected on the reaction coordinate (Fs):


<!-- doc_e4345168e5cb:p010:b023 | body_candidate | hold -->

ξ tð Þ =
1
kBT Fs 0
ð ÞFsðtÞ




<!-- doc_e4345168e5cb:p010:b024 | body_candidate | candidate_not_approved -->

z
ð9Þ


<!-- doc_e4345168e5cb:p010:b025 | body_candidate | hold -->

where we assumed mass-weighted coordinates.
Under the effect of this friction, the reaction frequency (ωr) for
crossing a free energy barrier equal to  1
2 ω2
eqðs  szÞ is given by the GH
equation33:


<!-- doc_e4345168e5cb:p010:b026 | body_candidate | hold -->

ω2
r  ω2
eq + ωr
Z t


<!-- doc_e4345168e5cb:p010:b027 | body_candidate | hold -->

0
ξ tð Þeωrtdt = 0
ð10Þ


<!-- doc_e4345168e5cb:p010:b028 | body_candidate | candidate_not_approved -->

The difference with respect to Kramers’ theory is due to the fact
that the effect of the friction is modulated by the reaction frequency,
appearing inside the integral in Eq. (10). Using GH equation, the
transmission coefficient appearing in Eq. (2) is simply obtained as the
ratio between both frequencies:


<!-- doc_e4345168e5cb:p010:b029 | body_candidate | candidate_not_approved -->

κ = ωr
ωeq
ð11Þ


<!-- doc_e4345168e5cb:p010:b030 | body_candidate | candidate_not_approved -->

The friction was obtained as an average over 60 independent TS
trajectories, where the initial configurations were selected from string
simulations at the top of the PMF. To decompose the different con-
tributions to the friction, the forces were recalculated using the same
configurations but zeroing different contributions to the MM force
field. Details of Grote–Hynes simulations are provided in the SI.


<!-- doc_e4345168e5cb:p010:b031 | body_candidate | candidate_not_approved -->

Reporting summary
Further information on research design is available in the Nature
Portfolio Reporting Summary linked to this article.


<!-- doc_e4345168e5cb:p010:b032 | body_candidate | candidate_not_approved -->

Data availability
The raw data, notebooks for figures, parameters files and coordinates
used in this study are available in the Zenodo database under accession
code https://doi.org/10.5281/zenodo.10670397.
PDB data: 6B90, 4Y14, 1YPT, 2I42, 1RX2 and 1RA1.


## PDF第11页 · article


<!-- doc_e4345168e5cb:p011:b000 | body_candidate | candidate_not_approved -->

Code availability
The adaptive string method is available in the Zenodo database under
accession
code
https://doi.org/10.5281/zenodo.10670371
and
in
GitHub https://github.com/kzinovjev/string-amber.
Codes for data analysis and representation are available in the
Zenodo database under accession code https://doi.org/10.5281/
zenodo.10670397.


<!-- doc_e4345168e5cb:p011:b001 | references_candidate | hold -->

References
1.
Villali, J. & Kern, D. Choreographing an enzyme’s dance. Curr. Opin.
Chem. Biol. 14, 636–643 (2010).
2.
Richard, J. P. Protein flexibility and stiffness enable efficient enzy-
matic catalysis. J. Am. Chem. Soc. 141, 3320–3331 (2019).
3.
McGeagh, J. D., Ranaghan, K. E. & Mulholland, A. J. Protein
dynamics and enzyme catalysis: Insights from simulations. Biochim.
Biophys. Acta BBA Proteins Proteom. 1814, 1077–1092 (2011).
4.
Gora, A., Brezovsky, J. & Damborsky, J. Gates of enzymes. Chem.
Rev. 113, 5871–5923 (2013).
5.
Kohen, A. Role of dynamics in enzyme catalysis: substantial versus
semantic controversies. Acc. Chem. Res. 48, 466–473 (2015).
6.
Crean, R. M., Biler, M., van der Kamp, M. W., Hengge, A. C. &
Kamerlin, S. C. L. Loop dynamics and enzyme catalysis in protein
tyrosine phosphatases. J. Am. Chem. Soc. 143, 3830–3845 (2021).
7.
Romero-Rivera, A., Corbella, M., Parracino, A., Patrick, W. M. &
Kamerlin, S. C. L. Complex loop dynamics underpin activity, spe-
cificity, and evolvability in the (βα) 8 barrel enzymes of histidine and
tryptophan biosynthesis. JACS Au 2, 943–960 (2022).
8.
Singh, A., Fenwick, R. B., Dyson, H. J. & Wright, P. E. Role of active
site loop dynamics in mediating ligand release from E. coli dihy-
drofolate reductase. Biochemistry 60, 2663–2671 (2021).
9.
Liao, Q. et al. Loop motion in triosephosphate isomerase is not a
simple open and shut case. J. Am. Chem. Soc. 140,
15889–15903 (2018).
10.
Goryanova, B., Amyes, T. L. & Richard, J. P. Role of the carboxylate in
enzyme-catalyzed decarboxylation of orotidine 5′-monophosphate:
transition state stabilization dominates over ground state destabi-
lization. J. Am. Chem. Soc. 141, 13468–13478 (2019).
11.
Malabanan, M. M., Amyes, T. L. & Richard, J. P. A role for flexible
loops in enzyme catalysis. Curr. Opin. Struct. Biol. 20,
702–710 (2010).
12.
Richard, J. P., Amyes, T. L., Goryanova, B. & Zhai, X. Enzyme archi-
tecture: on the importance of being in a protein cage. Curr. Opin.
Chem. Biol. 21, 1–10 (2014).
13.
Woldeyes, R. A., Sivak, D. A. & Fraser, J. S. E pluribus unum, no more:
from one crystal, many conformations. Curr. Opin. Struct. Biol. 28,
56–62 (2014).
14.
Kleckner, I. R. & Foster, M. P. An introduction to NMR-based
approaches for measuring protein dynamics. Biochim. Biophys.
Acta BBA Proteins Proteom. 1814, 942–968 (2011).
15.
Palmer, A. G. I. Enzyme dynamics from NMR spectroscopy. Acc.
Chem. Res. 48, 457–465 (2015).
16.
Gu, Y., Li, D.-W. & Brüschweiler, R. Decoding the mobility and time
scales of protein loops. J. Chem. Theory Comput. 11,
1308–1314 (2015).
17.
Corbella, M., Pinto, G. P. & Kamerlin, S. C. L. Loop dynamics and the
evolution of enzyme activity. Nat. Rev. Chem. https://doi.org/10.
1038/s41570-023-00495-w (2023).
18.
Nestl, B. M. & Hauer, B. Engineering of flexible loops in enzymes.
ACS Catal. 4, 3201–3211 (2014).
19.
de Sancho, D., Sirur, A. & Best, R. B. Molecular origins of internal
friction effects on protein-folding rates. Nat. Commun. 5,
4307 (2014).
20. Zheng, W., De Sancho, D., Hoppe, T. & Best, R. B. Dependence of
internal friction on folding mechanism. J. Am. Chem. Soc. 137,
3283–3290 (2015).


<!-- doc_e4345168e5cb:p011:b002 | references_candidate | hold -->

21.
Chung, H. S., Piana-Agostinetti, S., Shaw, D. E. & Eaton, W. A.
Structural origin of slow diffusion in protein folding. Science 349,
1504–1510 (2015).
22. Das, D. & Mukhopadhyay, S. Molecular origin of internal friction in
intrinsically disordered proteins. Acc. Chem. Res. 55,
3470–3480 (2022).
23. Nie, B., Lodewyks, K., Deng, H., Desamero, R. Z. B. & Callender, R.
Active-loop dynamics within the michaelis complex of lactate
dehydrogenase from Bacillus stearothermophilus. Biochemistry 55,
3803–3814 (2016).
24. Thompson, M. C. et al. Temperature-jump solution X-ray scattering
reveals distinct motions in a dynamic enzyme. Nat. Chem. 11,
1058–1066 (2019).
25. Whittier, S. K., Hengge, A. C. & Loria, J. P. Conformational motions
regulate phosphoryl transfer in related protein tyrosine phospha-
tases. Science 341, 899–903 (2013).
26. Zhang, Z.-Y. Protein tyrosine phosphatases: prospects for ther-
apeutics. Curr. Opin. Chem. Biol. 5, 416–423 (2001).
27.
Shen, R., Crean, R. M., Johnson, S. J., Kamerlin, S. C. L. & Hengge, A.
C. Single residue on the WPD-loop affects the pH dependency of
catalysis in protein tyrosine phosphatases. JACS Au 1,
646–659 (2021).
28. Keedy, D. A. et al. An expanded allosteric network in PTP1B by
multitemperature crystallography, fragment screening, and cova-
lent tethering. eLife 7, e36307 (2018).
29. Barford, D., Flint, A. J. & Tonks, N. K. Crystal structure of human
protein tyrosine phosphatase 1B. Science 263, 1397–1404 (1994).
30. Shen, R. et al. Insights into the importance of WPD-loop sequence
for activity and structure in protein tyrosine phosphatases. Chem.
Sci. 13, 13524–13540 (2022).
31.
Moise, G. et al. A YopH PTP1B chimera shows the importance of
the WPD-loop sequence to the activity, structure, and dynamics of
protein tyrosine phosphatases. Biochemistry 57,
5315–5326 (2018).
32. Yeh, C. Y. et al. A conserved local structural motif controls the
kinetics of PTP1B catalysis. J. Chem. Inf. Model. 63,
4115–4124 (2023).
33. Grote, R. F. & Hynes, J. T. The stable states picture of chemical
reactions. II. Rate constants for condensed and gas phase reaction
models. J. Chem. Phys. 73, 2715–2732 (1980).
34. Perez, J. J., Tomas, M. S. & Rubio-Martinez, J. Assessment of the
sampling performance of multiple-copy dynamics versus a unique
trajectory. J. Chem. Inf. Model. 56, 1950–1962 (2016).
35. Chou, P. Y. & Fasman, G. D. β-turns in proteins. J. Mol. Biol. 115,
135–175 (1977).
36. Zinovjev, K. & Tuñón, I. Adaptive finite temperature string method in
collective variables. J. Phys. Chem. A 121, 9764–9772 (2017).
37. Daldrop, J. O., Kappler, J., Brünig, F. N. & Netz, R. R. Butane dihedral
angle dynamics in water is dominated by internal friction. Proc. Natl
Acad. Sci. USA 115, 5169–5174 (2018).
38. Echeverria, I., Makarov, D. E. & Papoian, G. A. Concerted dihedral
rotations give rise to internal friction in unfolded proteins. J. Am.
Chem. Soc. 136, 8708–8713 (2014).
39. Peters, B. Reaction Rate Theory and Rare Events (Elsevier, 2017).
40. Kramers, H. A. Brownian motion in a field of force and the diffusion
model of chemical reactions. Physica 7, 284–304 (1940).
41.
Zheng, W., de Sancho, D. & Best, R. B. Modulation of folding internal
friction by local and global barrier heights. J. Phys. Chem. Lett. 7,
1028–1034 (2016).
42. Gertner, B. J., Wilson, K. R. & Hynes, J. T. Nonequilibrium solvation
effects on reaction rates for model SN2 reactions in water. J. Chem.
Phys. 90, 3537–3558 (1989).
43. Das, D., Arora, L. & Mukhopadhyay, S. Short-range backbone dihe-
dral rotations modulate internal friction in intrinsically disordered
proteins. J. Am. Chem. Soc. 144, 1739–1747 (2022).


## PDF第12页 · article


<!-- doc_e4345168e5cb:p012:b000 | references_candidate | hold -->

44. Lolis, E. et al. Structure of yeast triosephosphate isomerase at 1.9-
.ANG. resolution. Biochemistry 29, 6609–6618 (1990).
45. Jogl, G., Rozovsky, S., McDermott, A. E. & Tong, L. Optimal align-
ment for enzymatic proton transfer: structure of the Michaelis
complex of triosephosphate isomerase at 1.2-Å resolution. Proc.
Natl Acad. Sci. USA 100, 50–55 (2003).
46. Świderek, K., Panczakiewicz, A., Bujacz, A., Bujacz, G. & Paneth, P.
Modeling of isotope effects on binding oxamate to lactic dehy-
drogenase. J. Phys. Chem. B 113, 12782–12789 (2009).
47. Ge, M. et al. Octahedral trifluoromagnesate, an anomalous metal
fluoride species, stabilizes the transition state in a biological motor.
ACS Catal. 11, 2769–2773 (2021).
48. García-Martínez, A., Zinovjev, K., Ruiz-Pernía, J. J. & Tuñón, I. Con-
formational changes and ATP hydrolysis in Zika helicase: the
molecular basis of a biomolecular motor unveiled by multiscale
simulations. J. Am. Chem. Soc. 145, 24809–24819 (2023).
49. Sawaya, M. R. & Kraut, J. Loop and subdomain movements in the
mechanism of Escherichia coli dihydrofolate reductase: crystal-
lographic evidence. Biochemistry 36, 586–603 (1997).
50. Boehr, D. D., McElheny, D., Dyson, H. J. & Wright, P. E. Millisecond
timescale fluctuations in dihydrofolate reductase are exquisitely
sensitive to the bound ligands. Proc. Natl Acad. Sci. USA 107,
1373–1378 (2010).
51.
Kerns, S. J. et al. The energy landscape of adenylate kinase during
catalysis. Nat. Struct. Mol. Biol. 22, 124–131 (2015).
52. The PyMOL Molecular Graphics System, Version 2.5.0 (Schrö-
dinger, LLC, 2021).
53. Olsson, M. H. M., Søndergaard, C. R., Rostkowski, M. & Jensen, J. H.
PROPKA3: consistent treatment of internal and surface residues in
empirical pKa predictions. J. Chem. Theory Comput. 7,
525–537 (2011).
54. Tian, C. et al. ff19SB: amino-acid-specific protein backbone para-
meters trained against quantum mechanics energy surfaces in
solution. J. Chem. Theory Comput. 16, 528–552 (2020).
55. Izadi, S., Anandakrishnan, R. & Onufriev, A. V. Building water mod-
els: a different approach. J. Phys. Chem. Lett. 5, 3863–3871 (2014).
56. Case, D. A. et al. AMBER 2020 (University of California, San Fran-
cisco, 2020).
57. Ryckaert, J.-P., Ciccotti, G. & Berendsen, H. J. C. Numerical inte-
gration of the cartesian equations of motion of a system with con-
straints: molecular dynamics of n-alkanes. J. Comput. Phys. 23,
327–341 (1977).
58. Darden, T., York, D. & Pedersen, L. Particle mesh Ewald: An N·log(N)
method for Ewald sums in large systems. J. Chem. Phys. 98,
10089–10092 (1993).
59. Zinovjev, K. Adaptive string method. Zenodo https://doi.org/10.
5281/zenodo.10670371 (2023).


<!-- doc_e4345168e5cb:p012:b001 | back_matter_candidate | hold -->

Acknowledgements
PID2021-123332OB-C22 funded by MCIN/AEI/10.13039/501100011033/
and by “ERDF A way of making Europe” K.Z., J.J.R-P and I.T. PROMETEO


<!-- doc_e4345168e5cb:p012:b002 | back_matter_candidate | hold -->

CIPROM/2021/079 of Generalitat Valenciana. C.A.R-G, J.J. R-P and I.T.
Maria Zambrano fellowship by Ministerio de Universidades (Spain). K.Z.
‘Salvador de Madariaga’ grant of MCIN (Spain). I.T. acknowledges the
warm hospitality of the Département de Chimie (École Normale Supér-
ieure, Paris).


<!-- doc_e4345168e5cb:p012:b003 | back_matter_candidate | hold -->

Author contributions
K.Z., D.L., J.J R-P., and I.T. were responsible of the design of the work.
K.Z., P.G., and C.A. R-G. performed the calculations and all the authors
participated in the discussion and analysis. K.Z. wrote the code needed
to use Grote–Hynes theory and the string method. I.T., K.Z., and D.L.
wrote the draft, while all the authors participated in the revision and
editing of the manuscript.


<!-- doc_e4345168e5cb:p012:b004 | back_matter_candidate | hold -->

Competing interests
The authors declare no competing interests.


<!-- doc_e4345168e5cb:p012:b005 | back_matter_candidate | hold -->

Additional information
Supplementary information The online version contains
supplementary material available at
https://doi.org/10.1038/s41467-024-46723-9.


<!-- doc_e4345168e5cb:p012:b006 | back_matter_candidate | hold -->

Correspondence and requests for materials should be addressed to
Iñaki Tuñón.


<!-- doc_e4345168e5cb:p012:b007 | back_matter_candidate | hold -->

Peer review information Nature Communications thanks the anon-
ymous reviewer(s) for their contribution to the peer review of this work. A
peer review file is available.


<!-- doc_e4345168e5cb:p012:b008 | back_matter_candidate | hold -->

Reprints and permissions information is available at
http://www.nature.com/reprints


<!-- doc_e4345168e5cb:p012:b009 | back_matter_candidate | hold -->

Publisher’s note Springer Nature remains neutral with regard to jur-
isdictional claims in published maps and institutional affiliations.


<!-- doc_e4345168e5cb:p012:b010 | back_matter_candidate | hold -->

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


<!-- doc_e4345168e5cb:p012:b011 | back_matter_candidate | hold -->

© The Author(s) 2024
