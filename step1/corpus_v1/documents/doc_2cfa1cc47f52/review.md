# doc_2cfa1cc47f52

> 自动解析稿；未完成领域专家审核。PDF页序从1开始，文本块不是Step 2检索切块。


## PDF第1页 · article


<!-- doc_2cfa1cc47f52:p001:b000 | body_candidate | candidate_not_approved -->

Article
https://doi.org/10.1038/s41467-024-52491-3
Machine learning the electric field response
of condensed phase systems using perturbed
neural network potentials


<!-- doc_2cfa1cc47f52:p001:b001 | body_candidate | hold -->

Kit Joll
1, Philipp Schienbein
1,2
, Kevin M. Rosso
3 &
Jochen Blumberger
1


<!-- doc_2cfa1cc47f52:p001:b005 | body_candidate | candidate_not_approved -->

Received: 28 March 2024


<!-- doc_2cfa1cc47f52:p001:b006 | body_candidate | candidate_not_approved -->

Accepted: 11 September 2024


<!-- doc_2cfa1cc47f52:p001:b002 | body_candidate | candidate_not_approved -->

The interaction of condensed phase systems with external electric fields is of
major importance in a myriad of processes in nature and technology, ranging
from the field-directed motion of cells (galvanotaxis), to geochemistry and the
formation of ice phases on planets, to field-directed chemical catalysis and
energy storage and conversion systems including supercapacitors, batteries
and solar cells. Molecular simulation in the presence of electric fields would
give important atomistic insight into these processes but applications of the
most accurate methods such as ab-initio molecular dynamics (AIMD) are
limited in scope by their computational expense. Here we introduce Perturbed
Neural Network Potential Molecular Dynamics (PNNP MD) to push back the
accessible time and length scales of such simulations. We demonstrate that
important dielectric properties of liquid water including the field-induced
relaxation dynamics, the dielectric constant and the field-dependent IR spec-
trum can be machine learned up to surprisingly high field strengths of about
0.2 V Å−1 without loss in accuracy when compared to ab-initio molecular
dynamics. This is remarkable because, in contrast to most previous approa-
ches, the two neural networks on which PNNP MD is based are exclusively
trained on molecular configurations sampled from zero-field MD simulations,
demonstrating that the networks not only interpolate but also reliably extra-
polate the field response. PNNP MD is based on rigorous theory yet it is simple,
general, modular, and systematically improvable allowing us to obtain ato-
mistic insight into the interaction of a wide range of condensed phase systems
with external electric fields.


<!-- doc_2cfa1cc47f52:p001:b007 | body_candidate | candidate_not_approved -->

Check for updates


<!-- doc_2cfa1cc47f52:p001:b003 | body_candidate | candidate_not_approved -->

Electric fields are omnipresent in nature and technology. Their pre-
sence guides bumblebees to find nectar1, and they are believed to
cause a superionic ice VII phase on Venus2. They play a central role in a
myriad of electronic and energy conversion devices, including field
effect transistors, (super-)capacitors, batteries and solar cells. In
chemistry, electric fields can be used to steer selectivities in catalysis3


<!-- doc_2cfa1cc47f52:p001:b004 | body_candidate | candidate_not_approved -->

and to control reactivities4, whilst, in physics, they are used to accel-
erate particles close to the speed of light. The field strengths in these
examples span an extraordinarily large range. Atmospheric fields in
fair weather are on the order of 10−6 V Å−15, and electric fields acting as
floral cues can be as large as 10−5 V Å−11. In electrical components, the
field strength can vary significantly depending on the actual design and


<!-- doc_2cfa1cc47f52:p001:b008 | body_candidate | candidate_not_approved -->

1Department of Physics and Astronomy and Thomas Young Centre, University College London, London, UK. 2Department of Physics, Imperial College London,
South Kensington, London, UK. 3Pacific Northwest National Laboratory, Richland, Washington, UK.
e-mail: p.schienbein@ucl.ac.uk;
j.blumberger@ucl.ac.uk


## PDF第2页 · article


<!-- doc_2cfa1cc47f52:p002:b000 | body_candidate | candidate_not_approved -->

the envisaged application from about 10−10 to 10−3 V Å−1. Particle
accelerators typically operate at a field strength of up to 5 × 10−3 V Å−1.
At charged electrodes, field strengths on the order of 0.1 V Å−1 6 can be
found, which also marks the onset of chemical bond activation7 and
electrofreezing of water8,9. The making and breaking of chemical
bonds may require more than 1 V Å−110,11.
Molecular dynamics (MD) or Monte Carlo simulations are the
most suitable methods to understand and predict the interaction of
liquids, electrolytes and liquid/solid interfaces with external electric
fields because they sample the correct equilibrium distribution of
molecular configurations. Many finite electric field simulations12 have
been carried out with classical force fields13–15, which typically give a
good description for pure solvents but tend to perform poorly on
more complex systems where charge transfer and polarisation effects
become important, e.g., electrode/electrolyte interfaces. Ab initio MD
(AIMD) simulations16 solve the electronic structure of the system from
first principles at every MD time step (usually at the density functional
theory (DFT) level of theory) and thus give the most accurate
description for such cases. Indeed, AIMD simulations with finite elec-
tric fields have been carried out on a number of systems17, ranging
from crystals12 and pure liquid water18,19 to electrode/electrolyte
interfaces13,20–22. A serious disadvantage of AIMD simulations is that
they are still computationally demanding, with simulation times typi-
cally limited to a few 10 picoseconds and system sizes limited to a few
100 atoms depending on the density functional chosen. As such, AIMD
simulations of important field-induced phenomena, such as dielectric
relaxation, ionic conductivity15, electric double layer formation23 or
capacitive charging, are prohibitively expensive due to the large
number of atoms required to faithfully model such processes.
The advent of machine learning (ML) has transformed the field of
MD simulations. It is now possible to carry out nanosecond MLMD
simulations at virtually no loss in accuracy compared to AIMD by
training ML potentials from just a few hundred explicit electronic
structure calculations24–26. Originally, these ML models were designed
to calculate potential energies and forces only, including schemes that
decouple the total energy of the system into internal and environ-
mental contributions27,28. Over the last years, a full bouquet of ML
models
has
been
published
to
predict
dipole
moments
and
polarizabilities29–36, as well as other response properties, including
atomic polar tensors (APT)37. Following these developments, some ML
models were recently introduced that explicitly describe the interac-
tion of a molecular system with external electric fields and were suc-
cessfully applied to such systems and liquids38–42. In most of these
approaches, the field dependence of the potential energy surface is
explicitly or implicitly part of the ML potential38–40,42. Hence, the elec-
tric field is an input parameter to the ML potential, and therefore,
training data for different field strengths are required, which is com-
putationally expensive at the AIMD level.
Herein, we introduce a simple and robust alternative for MLMD
with electric fields that learns the field response exclusively from zero-
field molecular configurations, i.e., it circumvents the need to generate
training configurations by running AIMD simulations with electric
fields. We start from a standard potential energy surface and account
for the interaction with the electric field in a perturbative manner by a
series expansion truncated at first order, noting that the first
order force term can be written in terms of the APT37,43. Two ML models
are trained: one standard ML potential for the unperturbed potential
energy surface (here, a committee neural network potential (c-
NNP)24,26,44) and one ML model for the APT (here, an equivariant graph
neural network denoted “APTNN”37). Combined, they form a “per-
turbed ML potential” (here, “perturbed neural network potential”
(PNNP)). The two networks have no knowledge of electric field effects
(neither explicitly nor implicitly) because they are both trained
exclusively on configurations sampled at zero field, and the electric
field itself is not an input of the machine learning models. The


<!-- doc_2cfa1cc47f52:p002:b001 | body_candidate | candidate_not_approved -->

interaction with the field during MD simulation is, therefore, entirely
due to the first-order term in the series expansion given by the product
of the APT represented by the graph neural network and the external
field. The use of the APT and its ML representation to calculate the
field-induced forces on the atoms has not been explored before, to our
best knowledge, and represents the major conceptual advance of
this paper.
PNNPs are based on rigorous physical principles and follow pre-
cisely the treatment of electric fields in quantum chemical calculations,
where the total energy is expanded at zero field45. The accuracy can
thus be systematically improved by adding higher-order contributions,
such as polarizabilities and hyperpolarizabilities, in ML representation.
Since we do not introduce or modify ML models, the advantages and
accuracies, but also the limitations of the two employed ML models are
inherited. Importantly, a PNNP follows the spirit of the modern theory
of polarization46 because the APT relates to a change of polarization
and is thus not affected by the multivaluedness of the polarization in
periodic boundary conditions. This makes PNNP applicable to a broad
range of condensed phase systems typically modelled under periodic
boundary conditions, including solids, liquids, and interfaces.
In the following section, we describe the PNNP approach in detail.
After validation we apply the method to simulate the dielectric
response of pure liquid water. We demonstrate reversible polarization
and depolarisation of liquid water as the field strength is stepped up
and down. Then the dielectric relaxation dynamics are analysed in
detail, followed by the calculation of the dielectric constant from the
response of polarization with respect to the field strength resulting in
excellent agreement with the experimental value. Moreover, we show
that PNNP correctly predicts the field-induced red shift in the O-H
stretching mode and the field-induced blue shift in the librational
mode of liquid water, in very good agreement with results from AIMD.
In the Discussion section, we compare the PNNP to previously intro-
duced ML methods for the calculation of molecular systems with
electric
fields
and
discuss
current
limitations
and
ways
to
overcome them.


<!-- doc_2cfa1cc47f52:p002:b002 | body_candidate | candidate_not_approved -->

Results
Perturbed Neural Network Potential (PNNP)
In our approach, the interaction of the atomistic system with a
homogeneous external electric field E is treated perturbatively via a
series expansion truncated at first order in the field13,15,20,45


<!-- doc_2cfa1cc47f52:p002:b003 | body_candidate | hold -->

HEðrN, pNÞ = H0ðrN, pNÞ  E  MðrNÞ ,
ð1Þ


<!-- doc_2cfa1cc47f52:p002:b004 | body_candidate | candidate_not_approved -->

where H0ðrN, pNÞ is the total unperturbed Hamiltonian comprised of
the kinetic energy of the N nuclei with momenta pN and the electronic
potential
energy
depending
on
all
nuclear
positions
rN,
H0ðrN, pNÞ = EkinðpNÞ + EpotðrNÞ, and
−E ⋅M(rN) is the perturbation
induced by the electric field E acting on the total dipole moment of the
system at zero field M(rN). The truncation to first order in the field is
expected to be accurate for the weak and medium strong electric fields
investigated in this work, as will be demonstrated further below. The
field dependence of the dipole moment or, equivalently, higher order
terms (polarizability, hyperpolarizability) may be added at stronger
fields to account for the field-dependent perturbation of the electronic
structure47. Applying Hamilton’s equation of motion, we get the force
acting on atom i


<!-- doc_2cfa1cc47f52:p002:b005 | body_candidate | hold -->

Fiξ =  ∂EpotðrNÞ
∂riξ
+
X


<!-- doc_2cfa1cc47f52:p002:b007 | body_candidate | candidate_not_approved -->

∂Mζ
∂riξ
Eζ ,
ð2Þ


<!-- doc_2cfa1cc47f52:p002:b006 | body_candidate | candidate_not_approved -->

ζ


<!-- doc_2cfa1cc47f52:p002:b008 | body_candidate | candidate_not_approved -->

where ζ = x, y, z and ξ = x, y, z represent the three Cartesian coordi-
nates and Eζ is the ζ-component of E. The first term is the force on the
nuclei in the absence of an electric field, and the second term is the
field-induced contribution which can be written in terms of the


## PDF第3页 · article


<!-- doc_2cfa1cc47f52:p003:b001 | body_candidate | candidate_not_approved -->

37,43 (not to be confused with the
polarization P, Eq. (6)), with elements


<!-- doc_2cfa1cc47f52:p003:b000 | body_candidate | candidate_not_approved -->

transpose of the APT of atom i, Pi


<!-- doc_2cfa1cc47f52:p003:b002 | body_candidate | hold -->

∂Mζ
∂riξ
 ½PT
i ξζ:
ð3Þ


<!-- doc_2cfa1cc47f52:p003:b003 | body_candidate | candidate_not_approved -->

In our approach, we train two ML models, one for the potential energy
(Epot(rN)) and one for the APT (Pi) and use the corresponding forces,
Eq. (2), to carry out MD simulations in the presence of an external
electric field. We emphasise that both quantities are trained without an
external field present, in contrast to the schemes
suggested
before38–40,42.
We
use a
committee44
of
2nd
generation
high-
dimensional Neural Network potentials24,26 (c-NNP) to model Epot(rN)
and an E(3)-equivariant graph neural network to model the APT
(APTNN) as recently introduced by one of us37. For details of the force
implementation, we refer to the Methods section. In the following, the
combined c-NNP and APTNN model for the electronic potential
energy, including the field term, Epot(rN) −E ⋅M(rN), is simply referred
to as “perturbed neural network potential” (PNNP).
PNNP MD simulations give access to a number of important
dielectric properties of solids, liquids and ionic solutions. The time
derivative of the total dipole moment can be obtained by summing all
APTs multiplied by the respective velocities of the nuclei, viξ


<!-- doc_2cfa1cc47f52:p003:b004 | body_candidate | candidate_not_approved -->

37


<!-- doc_2cfa1cc47f52:p003:b005 | body_candidate | hold -->

_M  d M
dt =
X


<!-- doc_2cfa1cc47f52:p003:b007 | body_candidate | candidate_not_approved -->

∂M
∂riξ
viξ:
ð4Þ


<!-- doc_2cfa1cc47f52:p003:b006 | body_candidate | candidate_not_approved -->

i,ξ


<!-- doc_2cfa1cc47f52:p003:b008 | body_candidate | candidate_not_approved -->

Thus, field-dependent IR spectra can be readily obtained from the
autocorrelation function of _M sampled along PNNP trajectories (see
Eq. (9) below). Time-integration gives the total dipole moment of the
cell,


<!-- doc_2cfa1cc47f52:p003:b009 | body_candidate | candidate_not_approved -->

MðtÞ = Mðt0Þ +
Z t


<!-- doc_2cfa1cc47f52:p003:b010 | body_candidate | candidate_not_approved -->

t0
d t0 _Mðt0Þ,
ð5Þ


<!-- doc_2cfa1cc47f52:p003:b011 | body_candidate | candidate_not_approved -->

and the polarization P,


<!-- doc_2cfa1cc47f52:p003:b012 | body_candidate | candidate_not_approved -->

PðtÞ = MðtÞ
V
,
ð6Þ


<!-- doc_2cfa1cc47f52:p003:b013 | body_candidate | candidate_not_approved -->

where V is the volume of the simulation box. In passing, we refer to the
modern theory of polarization in solids47, where _MðtÞ=V is the transient
current density that, when integrated over time, gives the itinerant
dipole moment. The polarization in Eq. (6) is of major importance,
allowing for the calculation of relevant dielectric properties including
the dielectric constant (or relative permittivity, see Eq. (7) below),
capacitance and ionic conductivity.


<!-- doc_2cfa1cc47f52:p003:b014 | body_candidate | candidate_not_approved -->

Validation of PNNP
We demonstrate our approach by simulation of pure liquid water at
room temperature for different electric field strengths ranging from
about 0.002 to 0.2 V Å−1. Details on the training of the c-NNP and
APTNN for liquid water are given in the Methods section. Initialising a
trajectory from an equilibrated water configuration at zero centre of
mass momentum and running PNNP MD at an intermediate field
strength of 0.0129 V Å−1, we obtain a drift in the conserved total energy
of −2.2 × 10−9 Hartree atom−1 ps−1 and a mean magnitude of the con-
served centre of mass momentum of 8.4 × 10−9 au, see Supplementary
Fig. S1 A and B, respectively. Similar values are obtained for simulations
at all other applied electric field strengths, and they are also typical for
simulations
without
a
field,
attesting
to
the
correct
force
implementation.
Next, weassess the quality of the PNNP by validating the predicted
forces along the trajectories against an unseen test set. At each field


<!-- doc_2cfa1cc47f52:p003:b015 | body_candidate | candidate_not_approved -->

strength, 101 configurations are equidistantly extracted from 100 ps
PNNP trajectories. Then the total force on each atom is computed
using DFT reference calculations at the same field strength and com-
pared to the total force from PNNP (data shown in Fig. 1A for an
exemplary field strength of 0.0129 V Å−1). We then decompose the DFT
reference force into unperturbed and electric field-induced contribu-
tions by performing an additional DFT calculation on the same con-
figurations but without the external electric field. The difference
between the forces with and without the field isolates the field-induced
forces. This allows us to separately validate the unperturbed c-NNP
force contribution, first term on the right-hand side of Eq. (2), with the
unperturbed DFT contribution (Fig. 1B) and the electric field-induced
APTNN contribution, second term on the right-hand side of Eq. (2),
with the field-induced DFT contribution (Fig. 1C). Evidently, we obtain
a strong correlation between PNNP and DFT for the total forces and for
the unperturbed and field-induced contributions.
The root-mean-square-error (RMSE) in the atomic forces as a
function of field strength is shown in Fig. 1D. The total force RMSEs are
on the order of 90 meV Å−1 and thus in line with previously published
high-dimensional NNPs and c-NNPs on various systems44,48–50, yet
somewhat larger than most recently reported values (see Discussion).
Remarkably, we find that the RMSE for the unperturbed contribution
remains almost constant at about 90 meV Å−1 even at field strengths up
to 0.2057 V Å−1, although the training set is only composed of unper-
turbed, i.e., zero-field equilibrium configurations of liquid water. The
field-induced force contributions are about two orders of magnitude
smaller than the unperturbed contribution, and so are their RMSEs.
Notably, the field-induced force RMSE increases in proportion with the
field strength from 8.6 × 10−2 meV Å−1 at 0.0026 V Å−1 to 9.05 meV Å−1 at
the largest simulated field of 0.2057 V Å−1. Dividing the RMSE by the
range of field-induced forces one obtains 1.1% error at 0.0129 V Å−1 and
1.2% error at 0.2057 V Å−1. Alternatively, dividing the RMSE by the root-
mean-square of the reference DFT forces, as is commonly done in the
literature50 (see also Supplementary Note 4), we obtain a relative RMSE
for the field-induced contribution of ≈8.2% up to a field strength of
about 0.02 V Å−1 and 9.8% at 0.2057 V Å−1 (Fig. 1E). Hence, the relative
force error on both error metrics exhibits remarkably constancy across
the range of field strengths investigated.
Lastly, we validate the calculation of the total dipole moment
along the PNNP MD trajectories as obtained by integration of the
time derivative of the dipole moment according to Eq. (5). We find
that the dipole moment tracks the reference dipole moments
obtained from explicit DFT calculations very well for about 10–100
ps depending on the field strength (see Supplementary Fig. S1C).
However, at longer times, deviations become larger due to the
accumulation of errors when integrating over the finite time steps,
even though _MðtÞ is accurately reproduced. This problem is addres-
sed here by calculating reference DFT dipole moments along PNNP
MD trajectories in periodic intervals and integrating the time deri-
vative of the dipole moment obtained from APTNN only from one
DFT reference value to the next. Using this integration procedure, we
calculated the mean dipole moment averaged over the 100 ps PNNP
MD trajectories, 〈M(t)〉, as a function of the time interval between
two DFT reference values. The relative errors with respect to the
reference DFT mean dipole moments averaged over the same 100 ps
PNNP MD trajectories (calculated using a sampling frequency of 1
ps−1) are shown in Fig. 1F. We find that the error decreases rapidly, to
below 5% for spacing between two DFT reference dipole moments of
10 ps, for all field strengths. This integration procedure with a spa-
cing of 10 ps is used for the total dipole moments reported in this
work. Hence, in practice, only a very small number of additional DFT
calculations are necessary to accurately calculate the dipole moment
along the PNNP MD trajectories at a resolution that is only limited by
the MD time step.


## PDF第4页 · article


<!-- doc_2cfa1cc47f52:p004:b003 | caption_candidate | candidate_not_approved -->

Fig. 1 | Error metrics of the trained Perturbed Neural Network Potential (PNNP).
Scatter plots are presented comparing the predicted PNNP forces on the atoms
with the corresponding reference density functional theory (DFT) forces for the
total force (A), which is broken down into the unperturbed force contribution
predicted by the committee Neural Network Potential (c-NNP) (B) and the field-
induced force contribution predicted by the Atomic Polar Tensor Neural Network
(APTNN) (C).The field strength was 0.0129 V Å−1, and 101 configurations were tested
against. Forces acting on O and H atoms are colour-coded in blue and red,
respectively. The root-mean-square-error (RMSE) of the PNNP forces relative to
DFT forces as a function of the field strength is shown in panel (D), where the total


<!-- doc_2cfa1cc47f52:p004:b000 | body_candidate | candidate_not_approved -->

Orientational relaxation dynamics
Having validated the forces and polarization against DFT reference
data, we now apply the PNNP to simulate the relaxation of water
orientation in response to interaction with an electric field. We extract
20 independent configurations from a sample of liquid water equili-
brated for 1 ns with field-free c-NNP MD and use them as starting
configurations for 40 ps PNNP MD simulations, each run at a field
strength of 0.0257 V Å−1. In addition, we take the same initial config-
urations and perform explicit AIMD simulations at the same field
strength and integration time step (1 fs). The orientation of the water
molecules at a given time, t, is described by the angle between the
direction of the applied electric field and the bisector between the two
intramolecular OH bond vectors averaged over all water molecules,
〈Θ〉(t). The results are shown in Fig. 2. At t = 0, the initial average
orientation is very close to 90∘corresponding to the expectation value
of the randomly oriented water molecules at equilibrium. When the
field is switched on at t = 0, the relaxation dynamics obtained from
PNNP MD are in very good agreement with the results from AIMD.
Exponential fits give time constants τ = 5.9 ps−1 (R2 = 0.99) for PNNP


<!-- doc_2cfa1cc47f52:p004:b004 | body_candidate | candidate_not_approved -->

force, unperturbed force contribution and field-induced force contribution are
depicted in squares, circles, and left-facing triangles, respectively. The corre-
sponding relative RMSE, defined by the ratio of the force RMSE (FRMSE) to the root
mean square of the DFT forces (FRMS), is displayed as a percentage in panel (E) (see
Supplementary Note 4 for detailed definition). The relative error of the mean
polarization in the direction of the field (〈Pz〉), obtained by integrating the total
dipole moment time derivative (Eq. (5)), is shown in panel (F) as a function of the
number of DFT reference calculations of dipole moments per 100 ps, see main text
for details. Source data are provided in the Source Data files.


<!-- doc_2cfa1cc47f52:p004:b001 | body_candidate | candidate_not_approved -->

compared to τ = 6.6 ps−1 (R2 = 0.99) for AIMD. Moreover, the PNNP and
AIMD simulations converge to nearly the same final average angle of
60∘and 61∘, respectively. Since the standard deviations in 〈Θ〉overlap
for the two methods (shaded areas in Fig. 2), we ascribe the remaining
small differences to statistical uncertainty. A much larger number of
trajectories totalling several nanoseconds would be needed to clarify
this point, but this is unfeasible due to the computational expense
of AIMD.


<!-- doc_2cfa1cc47f52:p004:b002 | body_candidate | candidate_not_approved -->

Electric field sweep
In the following we vary the strength of the field in time and monitor
the structural and dielectric response of the water sample as obtained
from PNNP simulations. The results are presented in Fig. 3. The tem-
poral profile of the applied electric field strength is shown in panel A,
the average water orientation 〈Θ〉(t) in panel B and the total dipole
moment in the direction of the applied electric field, Mz(t), in panel C.
We obtain an approximately linear response in the average orientation
and a concomitant linear increase in the dipole moment as the field is
stepped up from 0 to 0.0154 V Å−1 (in increments of 0.0026 V Å−1). This


## PDF第5页 · article


<!-- doc_2cfa1cc47f52:p005:b011 | body_candidate | candidate_not_approved -->

Ez


<!-- doc_2cfa1cc47f52:p005:b007 | body_candidate | candidate_not_approved -->

Ez


<!-- doc_2cfa1cc47f52:p005:b008 | body_candidate | candidate_not_approved -->

Ez


<!-- doc_2cfa1cc47f52:p005:b009 | body_candidate | candidate_not_approved -->

t=0ps


<!-- doc_2cfa1cc47f52:p005:b010 | body_candidate | candidate_not_approved -->

t=40ps


<!-- doc_2cfa1cc47f52:p005:b012 | caption_candidate | candidate_not_approved -->

Fig. 2 | Electric field-induced orientational relaxation of liquid water. The
change in the average orientation of the water molecules defined by 〈Θ〉is shown
for the Perturbed Neural Network Potential molecular dynamics (PNNP MD) (blue
circles), and ab initio molecular dynamics (AIMD) (red circles) after an electric field
along the z-direction with field strength Ez = 0.0257 V Å−1 is switched on at t = 0.
The angle Θ is defined for each water molecule as the angle between the bisector of
the two intramolecular OH bond vectors and the applied electric field vector, as
illustrated in the inset at the top right corner. The average, 〈Θ〉, is obtained by
averaging Θ overall water molecules in a given configuration. The shaded areas
indicate the standard deviations obtained from 20 independent trajectories. The
data are fit to exponential decay functions (solid lines). The insets show a snapshot
of an equilibrated water sample at t = 0, where 〈Θ〉≈90∘corresponds to randomly
orientated water molecules, and a snapshot att = 40 ps, where the water molecules
are polarised at an average angle of about 60∘. Source data are provided in the
Source Data files.


<!-- doc_2cfa1cc47f52:p005:b000 | body_candidate | candidate_not_approved -->

is in line, albeit somewhat lower than, previously published estimates
for the upper bound of the linear regime, 0.03 to 0.07 V Å−1 17,51. At
larger field strengths, the dielectric response becomes weaker, indi-
cating that the non-linear regime is reached. At 0.2057 V Å−1, a strong
orientational alignment along the field direction is observed, 〈Θ〉= 20∘.
Notice that at these high field strengths, the PNNP still predicts rea-
sonably accurate forces (see Fig. 1D, E) despite the absence of elec-
tronic polarization terms and any field-dependent training data. At
0.4114 V Å−1, we observe water splitting into a proton and a hydroxide
ion, in line with previous reports that chemical bond activation occurs
at these field strengths7. Here, one could train the c-NNP further to
include proton and hydroxide species, and thereby test even larger
field strengths. However, an accurate description of these species
would require explicit inclusion of nuclear quantum effects52,53, which
is beyond the scope of this work. Instead, an additional set of simula-
tions is run where the field strength is reversed from the value at the
end of the linear regime, 0.0154 V Å−1, down to 0 in increments of
0.0026 V Å−1. That sweep is detailed in Supplementary Fig. S2. We
obtained very similar mean orientations and dipole moment as for the
forward sweep, demonstrating that the sample can be reversibly
polarized and depolarised.


<!-- doc_2cfa1cc47f52:p005:b001 | body_candidate | candidate_not_approved -->

Dielectric constant
The time series of dipole moments shown in Fig. 3C are time-averaged
for each applied electric field strength to obtain the mean of the
polarization (Eq. (6)) along the field direction, 〈Pz〉, as a function of the
field strength. The results are shown in Fig. 4 for the forward and
backward sweeps (data in blue and red, respectively). The data points
in the linear regime are shown magnified in the inset of Fig. 4. They are
fit to straight lines, and the slopes used to obtain the static dielectric


<!-- doc_2cfa1cc47f52:p005:b013 | caption_candidate | candidate_not_approved -->

Fig. 3 | Electric field sweep for liquid water. The applied electric field along the z-
direction, Ez, the average angle 〈Θ〉measuring the orientation of water dipoles
along the z-axis (as defined in Fig. 2) and the dipole moment of the simulation cell
along the z-direction, Mz, are shown in panels (A–C), respectively, as a function of
the simulation time. The vertical dashed line indicates the upper limit of the linear
response regime at 0.0154 V Å−1. It was determined from the data shown in Fig. 4 as
the threshold above which the polarization versus electric field response starts to
deviate from linearity. Perturbed Neural Network Potential molecular dynamics
(PNNP MD) simulations were carried out for 200 ps at each field strength until the
end of the linear regime was reached and for 100 ps at each field strength in the
non-linear regime. A change in colour indicates a step change in the electric field
strength. Mz was obtained by integration of the Atomic Polar Tensor Neural Net-
work (APTNN) prediction of the time derivative of the dipole moment according to
Eq. (5), as explained in the main text. Source data are provided in the Source
Data files.


<!-- doc_2cfa1cc47f52:p005:b002 | body_candidate | candidate_not_approved -->

constant, ϵr, according to Eq. (7),


<!-- doc_2cfa1cc47f52:p005:b004 | body_candidate | candidate_not_approved -->

∂hPzi
∂Ez
,
ð7Þ


<!-- doc_2cfa1cc47f52:p005:b003 | body_candidate | candidate_not_approved -->

ϵr = 1 + 1
ϵ0


<!-- doc_2cfa1cc47f52:p005:b005 | body_candidate | candidate_not_approved -->

where ϵ0 is the vacuum permittivity. We obtain values ϵr = 77.9 ± 2.7
(R2 = 0.99), 80.6 ± 2.7 (R2 = 0.96) for forward and backward sweep and
ϵr = 79.3 ± 2.2 (R2 = 0.99, data in green) from a linear fit to the weighted
average data for forward and backward sweep, in agreement with the
experimental value of ϵr = 78.454. Similar values would be obtained
using only one data point due to the robust linear correlation.
Remarkably, the dielectric constant was converged after only about
175ps of simulation time per applied electric field (see Supplementary
Fig. S3), similar to what was previously reported for classical MD
simulations employing finite field Hamiltonians13. This is an order of
magnitude less simulation time than what is required to calculate the
dielectric constant from the fluctuations of the polarization13,55–57,


<!-- doc_2cfa1cc47f52:p005:b006 | body_candidate | hold -->

ϵr = ϵ1 +
1
3ϵ0kBVT
hM2i  hMi2


,
ð8Þ


## PDF第6页 · article


<!-- doc_2cfa1cc47f52:p006:b008 | caption_candidate | candidate_not_approved -->

Fig. 4 | Polarization and dielectric constant. The time-averaged polarization of
liquid water, 〈Pz〉, is shown as a function of the applied electric field along the z-
direction, Ez. Data points obtained from the field sweep in the forward (backward)
direction, where the field is stepped up (down), are depicted in blue (red) triangles.
Data points in the linear response regime between 0 and 0.0154 V Å−1 are fit to
straight lines with zero intercept. The data were averaged over the Perturbed
Neural Network Potential molecular dynamics (PNNP MD) trajectories shown in
Fig. 3 (Supplementary Fig. S2) for forward (backwards) sweep and converted to
polarization according to Eq. (6). The number of polarization samples averaged
over was 180001 in the linear regime and 80001 in the non-linear regime. The
standard error of the mean (SEM) is displayed and was calculated as the standard
deviation of the sample divided by the square root of the sample size, adjusted for
statistical inefficiency. To this end, a literature autocorrelation time of 10ps was
used99. The weighted averages over data from forward and backward sweeps are
depicted in green circles and fit into a straight line. The linear response regime is
shown enlarged in the inset. The slope is used to obtain the dielectric constant
according to Eq. (7). Source data are provided in the Source Data files.


<!-- doc_2cfa1cc47f52:p006:b000 | body_candidate | candidate_not_approved -->

where the total dipole moment, M, is sampled at zero electric field and
ϵ∞= 1.7258 is the optical dielectric constant for liquid water. Indeed,
sampling the total dipole moment M along zero field c-NNP
trajectories, we obtain a converged value ϵr = 90.6 ± 1.7 only after 3
ns (see Supplementary Fig. S4), similarly as in previous simulations59.
The reason for the difference in the dielectric constant from the field
sweep and from zero field simulation is not known but could be due to
a number of reasons. The fluctuations of the polarization are likely to
be more sensitive to simulation details than the mean values, e.g.,
thermostat used, finite system size and remaining inaccuracies of the
PNNP. Moreover, the approximations made to derive the dielectric
constant in terms of the polarization fluctuations from Eq. (7)60 could
also contribute to the difference.


<!-- doc_2cfa1cc47f52:p006:b001 | body_candidate | candidate_not_approved -->

Field-dependent IR spectra
The APTs and nuclear velocities along the PNNP trajectories give direct
accessto the time derivative of the dipolemoment, _M, according to Eq.
(4), and the frequency (ω)-dependent Beer-Lambert absorption coef-
ficient of IR spectroscopy, α(ω),


<!-- doc_2cfa1cc47f52:p006:b004 | body_candidate | candidate_not_approved -->

Z 1


<!-- doc_2cfa1cc47f52:p006:b005 | body_candidate | hold -->

1
dt eiωt
_Mð0Þ _MðtÞ
D
E
,
ð9Þ


<!-- doc_2cfa1cc47f52:p006:b002 | body_candidate | candidate_not_approved -->

αðωÞnðωÞ =
π
3Vcϵ0kBT


<!-- doc_2cfa1cc47f52:p006:b003 | body_candidate | candidate_not_approved -->

1
2π


<!-- doc_2cfa1cc47f52:p006:b009 | caption_candidate | candidate_not_approved -->

Fig. 5 | Field-dependent Infrared (IR) spectrum of liquid water. The product of
Beer-Lambert absorption coefficient and refractive index, αðeνÞnðeνÞ, Eq. (9), is shown
as a function of the vibrational wavenumber ~ν for different applied electric field
strengths, as indicated. The time derivative of the polarization is directly obtained
from the Atomic Polar Tensor Neural Network (APTNN) and the atomic velocities
sampled along the Perturbed Neural Network Potential molecular dynamics (PNNP
MD) trajectories via Eq. (4). The experimental spectrum at zero field (shown in
shaded grey) is taken from ref. 61. Source data are provided in the Source Data files.


<!-- doc_2cfa1cc47f52:p006:b006 | body_candidate | candidate_not_approved -->

where n(ω) is the frequency-dependent refractive index, c is the speed
of light in vacuum, kB is the Boltzmann constant and T the
temperature. In Fig. 5 we present the calculated spectrum as obtained
from c-NNP MD at zero field strength and from PNNP MD at finite field
strengths. The experimental IR spectrum at zero-field61 is very well
reproduced using the RPBE-D3 functional, as reported previously37.
The spectrum remains remarkably insensitive to the presence of an
electric field in the linear regime and beyond, up to about 0.0514 V Å−1.
For larger fields, we observe a systematic red-shift of the intramole-
cular OH stretching vibration at around 3500 cm−1, by approximately
100 cm−1 at 0.2057 V Å−1. A redshift of the OH stretch is generally
ascribed to the formation of stronger intermolecular hydrogen
bonds62–64, here induced by the external electric field. This notion is
further supported by the systematic blue shift of the librational band at
around 600 cm−1 by approximately 200 cm−1 at 0.2057 V Å−1 suggesting
that the interaction with the field leads to a stiffening of the potential
for rotational motion of the water molecules65. This is in line with a
previous study describing water at these field strengths to be more ice-
like8,9. The trends in the IR spectra agree very well with previously
published results obtained from other approaches that differ in many
aspects from our method, e.g., AIMD simulations with external electric
fields8 and MLMD simulations using the FIREANN-wF model42. The
computed band shifts are thus a sensitive fingerprint of the local
electric fields. In turn, such calculations may provide a way to estimate
the local field strength in a sample from their measured IR spectrum.


<!-- doc_2cfa1cc47f52:p006:b007 | body_candidate | candidate_not_approved -->

Discussion
In this work, we extend MLMD simulations to include the interaction
with an external electric field by adding the field-induced perturba-
tion up to first-order to the unperturbed Hamiltonian (Eq. (1)). The
resulting force equation (Eq. (2)) allows us to separately calculate the
unperturbed forces from a standard machine learning potential
(here: a c-NNP) and the field-induced forces from the APTNN. The
force calculation, therefore, rigorously follows the laws of electro-
statics without any additional approximations.
The resulting scheme termed PNNP MD has several advantages:
First, the approach is modular because the electric field contribution is


## PDF第7页 · article


<!-- doc_2cfa1cc47f52:p007:b000 | body_candidate | candidate_not_approved -->

independent of the employed unperturbed potential energy surface.
As such, the APTNN can be coupled with any ML potential (not only
NNPs) or even with force fields to include the interaction with an
external electric field. The level of theory of the reference electronic
structure calculations for the training of APTNN and ML potential can
be chosen differently in accord with the accuracy requirements for
unperturbed and perturbed potentials. Moreover, the modular
approach allows one to assess the accuracy of each component
separately. Second, APTs are well-defined for any atomistic system,
and thus, APTNNs can be trained out of the box, without requiring any
conceptual tailoring or adjustment or the use of arbitrarily defined
proxies (e.g., atomic charges, molecular dipole moments, or similar)37.
Importantly, APTs are uniquely defined when using periodic boundary
conditions as they quantify a change in the total dipole moment or
polarization. This is in contrast to the total dipole moment, which is
multi-valued in periodic boundary conditions46. Third, the approach
does not require sampling training configurations as a function of the
applied electric field. Yet, the interaction with electric fields is pre-
dicted at near DFT reference accuracy up to high field strengths on the
order of 0.2 V Å−1. Fourth, the method can be systematically improved
by including higher order terms to the perturbation, e.g., polarizability
and hyperpolarizability45. This would allow for more accurate simula-
tions at very high field strengths exceeding 0.2 V Å−1.
These features make our PNNP method distinct from other
approaches introduced to model the interaction with external electric
fields in ML simulations38–40,42. The FIREANN-wF model42 is trained on
atomistic forces in the presence of an electric field to perform finite-
field simulations of liquid water and thus requires field-dependent
training data. The model adds a pseudo atom to each real atom which
is explicitly dependent on the electric field and thereby captures the
response to an applied electric field in an effective atomic dipole
moment. It has been used remarkably successfully to calculate
response functions, such as dipole moments and polarizabilities, and
subsequently, field-dependent vibrational spectra of liquid water were
computed from these quantities. In principle, this approach allows one
to accurately model arbitrarily large electric fields and field gradients,
as the relevant polarized configurations are explicitly included in the
training set. By contrast to PNNP, in FIREANN-wF the field-induced
contribution to the total energy and forces is not learned explicitly but
“implicitly in the force-only training”42. It remains to be seen whether
implicit learning is a robust strategy thatcan be applied to a wide range
of systems.
FieldSchNet39 incorporates external field effects by introducing
vector-valued representations of atomic environments, e.g., utilizing
fictitious atomic dipole moments. It then uses vector fields to model
interactions between molecules and arbitrary external environments
by adding terms for dipole-field and dipole-dipole interactions. In
contrast to PNNP, it is trained on data that include molecular struc-
tures in various dielectric environments and field strengths. Electro-
static response properties of the field are available as analytical
derivatives of the network and have been used to compute vibrational
spectra from MD simulations conducted at zero field. Certain limita-
tions of this method have recently been pointed out, e.g., an incom-
plete description of the field-system interaction when atomic dipoles
are orthogonal to the applied field direction42.
Complementary to the above methods, SCFNN40 relies on training
the position of Wannier centres around water molecules. The method
has been introduced with the main goal of incorporating long-range
electrostatics but also allows one to evaluate configurations in the
presence of external electric fields. The method can indeed be gen-
eralised such that molecules other than water can be treated, but “the
set of possible molecules must be known in advance”40. Moreover, a
reference frame around each kind of molecule needs to be defined; in
the case of a water molecule, this was done by associating four Wan-
nier centres with the molecule and examining their coordinates within


<!-- doc_2cfa1cc47f52:p007:b001 | body_candidate | candidate_not_approved -->

the local molecular frame. This construction thus likely introduces an
overhead when more molecules need to be treated, molecular frames
cannot be constructed (e.g., a simple ion), or reactions occur during
the MD simulations (e.g., proton transfer in water).
Returning to PNNP MD, we have shown that our method predicts
accurate dipolar response dynamics (Fig. 2) and electric field-
dependent IR spectra when compared to AIMD (Fig. 5) as well as an
accurate dielectric constant when compared to the experimental
value (Fig. 4). The almost quantitative agreement obtained for the
dielectric constant is remarkable because one generally cannot expect
perfect agreement between electronic structure calculations at the
level of DFT and experiments. Moreover, nuclear quantum effects52,53


<!-- doc_2cfa1cc47f52:p007:b002 | body_candidate | candidate_not_approved -->

were ignored in our simulations. The RPBE-D3 functional, in combi-
nation with classical MD simulation, is known to describe water, aqu-
eous solutions and interfaces over a wide range of temperatures and
pressures very well37,59,65–70. With the help of PNNP simulations, we
could show that the strong performance of the RPBE-D3 functional in
describing radial distribution functions, self-diffusion, orientational
relaxation processes, and vibrational spectra of liquid water with
respect to experimental data extends to its dielectric response prop-
erties. This is in part because the remaining deficiencies of this func-
tional tend to be effectively compensated by missing nuclear quantum
effects. Indeed, our computed IR spectrum at zero-field is in almost
quantitative agreement with experimental data. Moreover, our com-
puted peak shifts in the IR spectra in the presence of an applied electric
field are in almost quantitative agreement with the results reported for
the FIREANN-wF model42. Therein a more accurate and computation-
ally expensive revPBE0-D3 hybrid functional was employed in combi-
nation with path integral MD simulations to explicitly account for
nuclear quantum effects.
The performance of PNNP might be surprising considering that
the typical field-induced contribution to the total force, in the order of
10 meV Å−1 at moderate field strengths of 0.01 V Å−1 (Fig. 1C), is even
smaller than the RMSEs of the unperturbed force contribution and the
total force, about 90 meV Å−1 (Fig. 1D). We explain this by noting that
the error in the unperturbed force contribution is approximately
Gaussian distributed and does not have a directional preference
whereas the field-induced force contribution has, of course, a net
direction along the field. Thus, when averaged over many configura-
tions and atoms, the error in the unperturbed force contribution
cancels out, whereas the field-induced force contribution does not.
Therefore, the RMSE in the unperturbed force contribution does not
compromise the accuracy of the electric field response.
We would like to point out that the total force RMSE of our PNNP,
about 90 meV Å−1, is in line with typical values that have been pre-
viously reported for ML models, see e.g., refs. 26,48–50. Yet, some
recent studies reported RMSEs that are about a factor of 2–3 smaller,
for instance, an RMSE of 39.4 meV Å−1 was reported for the FIREANN-
wF model42. The training set used herein for c-NNP was not very
exhaustive and consisted of only 260 configurations of a 128-meter
molecule box. Hence, it is much smaller than the training set used in
ref. 42. Similarly, the APTNN was trained on only 27 randomly selected
configurations of liquid water37. Another important aspect is the
quality of the underlying reference DFT calculations. For consistency
reasons, we employed exactly the same DFT setup that was used in
previous AIMD studies on liquid water67,68. In particular, we adopted a
kinetic energy cutoff of 600 Ry, whereas, in the case of the FIREANN-
wF model42, a very tight cutoff of 1200 Ry was used. It is well known
that tighter convergence of the electronic structure calculations leads
to less noise and smaller RMSEs in the ML model26. Thus, we expect
that the RMSEs of our ML models could be further lowered by
increasing the training set in combination with the use of tighter
convergence criteria for the DFT calculations. The strong performance
of our PNNP model compared to AIMD and experimentaldata suggests
that the current RMSE is sufficiently low for the purpose of this study.


## PDF第8页 · article


<!-- doc_2cfa1cc47f52:p008:b000 | body_candidate | candidate_not_approved -->

As with any method, our current implementation of PNNP MD has
some limitations, which we would like to discuss in the following. First,
the itinerant cell dipole moment is obtained by integrating the current
density according to Eq. (5). Therefore, cell dipole moments are only
indirectly obtained by numerical integration, in contrast to previously
published techniques39,40,42. To compensate for the accumulation of
integration errors, the integration is restarted periodically by explicitly
calculating the dipole moment by the underlying electronic structure
method (Fig. 1F). While this significantly reduces the amount of elec-
tronic structure calculations required, the additional DFT calculations
may become performance-limiting for very large system sizes that can
no longer be routinely treated at DFT level (e.g., 1000s of water
molecules). Yet, the DFT calculations do not restrict the accessible
time scale that can be accessed by PNNP MD. As we show in Fig. 1F, it is
sufficient to carry out DFT calculations in periodic intervals (10 ps) on
the time scale accessible to PNNP MD simulations (tens of ns). Notably,
these DFT calculations are only post-processing of the PNNP MD such
that they can be calculated in parallel. Moreover, many relevant
properties do not require knowledge of the itinerant cell dipole
moment, e.g., vibrational spectra, or transport properties, where the
current density (Eq. (4)) is sufficient. The latter is readily available in
the PNNP scheme and does not require numerical integration.
While the APT rigorously accounts for all long-range electrostatics
and non-local charge transfer effects, our neural network representa-
tion of the APT (APTNN) only uses local descriptors, i.e., it does not
contain explicit long-range electrostatics information. This is similar in
spirit to the 2nd generation c-NNP used here to represent the intera-
tomic potential. ML models with local descriptors are bound to fail for
vapour phases or apolar media where long-range electrostatics are no
longer effectively screened, or in situations where the electric field
induces a long-range charge transfer. Yet, this is where the modularity
of our PNNP approach offers a distinct advantage because it allows us
to replace the underlying ML models as required. For example, the 2nd
generation c-NNP currently modelling the interatomic potential can be
replaced by a 4th generation c-NNP26,71,72 which explicitly takes long-
range electrostatics and non-local charge transfer into account. Simi-
larly, the APTNN with local descriptors could eventually be replaced
with a version including non-local descriptors. The idea introduced
here to perturb an interatomic potential with an electric field using the
APT is generally valid. It is a matter of the underlying machine learning
models to incorporate non-locality when needed.
We also note that the perturbation series expansion in the
electric field Eq. (4) only contains the dipolar term. The low relative
RMSE in the field-induced force contribution suggests that higher
order terms (dipole polarizabilities and hyperpolarizabilities) are
not needed up to high field strengths of about 0.2 V Å−1 (Fig. 1E). Yet,
the RMSE slowly but steadily increases at this point indicating that
dipole polarizability becomes increasingly important in this electric
field regime. In principle, the polarizability tensor can be learned in
a similar way as the APT, and we are currently exploring efficient
schemes for this purpose. Finally, another limitation of the current
scheme is that we only considered homogeneous electric fields. For
simulation under inhomogeneous fields induced, e.g., by an STM tip
or an electrode interface, one would need to supplement the mul-
tipole expansion Eq. (4) with the quadrupolar interaction terms
(since field gradients interact with quadrupole moments). This
could be done using the Born charges obtained from the APT for the
calculations of the quadrupole moment.
In conclusion, we have implemented an ML methodology, deno-
ted PNNP, to run MD simulations in the presence of an external
homogeneous electric field. Key to this development is the APT, which
is trained by an ML model and used to compute the field induced
forces. The latter are combined with the forces obtained from a stan-
dard ML potential describing the interatomic potential. The method is
modular, it makes use of the APT which is well defined in periodic


<!-- doc_2cfa1cc47f52:p008:b001 | body_candidate | candidate_not_approved -->

boundary conditions, it does not require training as a function of the
applied electric field and it is systematically improvable.
We performed PNNP simulations at several different field
strengths and compared our results against reference AIMD calcula-
tions and experimental literature data. In general, we found very good
to excellent agreement for all properties investigated. We demon-
strated reversible orientational polarization and depolarisation of the
water molecules as the electric field is stepped up and down, with
orientational relaxation times within the statistical accuracy of the
AIMD data (Fig. 2). This permitted successful calculation of the relative
permittivity, ϵr, on simulation time scales that are an order of magni-
tude shorter than in more standard approaches that suffer from the
very slow convergence of the polarization fluctuations at zero field
(Fig. 4). The value obtained was in good agreement with experiment
validating our approach in the linear response (low electric field)
regime. We also calculated the IR spectra and compared them with
previous explicit AIMD simulations8. The systematic peak shifts for
libration and intramolecular OH stretch vibration at high electric fields
match AIMD reference data very well, thereby validating our approach
also for the non-linear response (high electric field) regime.
We expect PNNP MD to become a useful tool for the ab initio-level
simulation of a wide range of condensed phase systems interacting
with external electric fields and for the calculation of electric field-
dependent properties not investigated in this work, including ionic
conductivity and capacitance. The implementation of higher-order
terms in the energy expansion with respect to the electric field will
enable accurate simulations at even higher field strengths and give
access to Raman and Sum-Frequency-Generation spectra of con-
densed phase systems within the APT framework. Moreover, owing to
the modularity of our approach, one can readily take advantage of
future developments in non-local ML potentials, which might be
necessary for simulation in media where dielectric screening is not as
strong as in water.


<!-- doc_2cfa1cc47f52:p008:b002 | body_candidate | candidate_not_approved -->

Methods
Implementation of PNNP
The unperturbed potential energy, Epot, and the corresponding forces,
the first term on the right-hand side of Eq. (2), are modelled by a
committee of 2nd generation high-dimensional Neural Network
potentials24,26,
as
recently
implemented
in
the
cp2k
software
package44. The field-dependent force contribution related to the APT,
the second term on the right-hand side of Eq. (2), is modelled by an
APTNN, which is based on the E(3)-equivariant graph neural network
e3nn73 based on the PyTorch library74. A new force evaluation envir-
onment was added to cp2k, linking the Fortran-based cp2k and the
Python/C++ based PyTorch in a client/server approach. Inspired by
the i-PI implementation75cp2k launches and connects to a Python
server that waits to receive configurations and sends back APTs pre-
dicted by the APTNN model. The APTs are then used in cp2k, to
evaluate the corresponding force contributions. They are added to the
c-NNP forces using the built-in mixing force environment to obtain
the total forces for propagation of the atoms using the velocity-Verlet
algorithm.


<!-- doc_2cfa1cc47f52:p008:b003 | body_candidate | candidate_not_approved -->

Training of c-NNP and APTNN
The committee members of the c-NNP were trained using n2p276. The
parameters for the neural network were taken from a previous ML
potential study on liquid water59, in conjunction with generic sym-
metry functions44. The c-NNP is trained on the energies and forces
obtained from DFT calculations at the level of RPBE-D3, as detailed
further below using the active learning procedure reported in ref. 44.
With regard to the APT, we use the recently published APTNN devel-
oped by one of us37 containing APTs from only 27 snapshots of an
equilibrated 128 water molecule box in its training set at the level of
RPBE-D337. The resultant 10,368 APTs were obtained by single-point


## PDF第9页 · article


<!-- doc_2cfa1cc47f52:p009:b000 | body_candidate | candidate_not_approved -->

finite difference calculations, which required significant computa-
tional effort. Notice that the goal of the present work was to introduce
the PNNP approach and to give a proof-of-principle demonstration,
not to optimise the training protocol. Here, we just used the largest
training set that was already available from our previous work37. This
has allowed us to benchmark the accuracy of PNNP whilst ensuring
that possible errors from using too small training sets are minimised.
We are very confident that the computational effort for the gen-
eration of training data for APTNN can be significantly reduced in the
near future. First, we previously showed that the IR spectrum requires
only 9 training configurations for a 128 water molecule box (i.e., 3456
APTs) to accurately reproduce the reference spectrum, reducing the
required reference calculations by a factor of three. We anticipate that
this applies to other observables of interest as well. Second, our cur-
rent training strategy for the APTNN has not yet been optimised. Cal-
culating APTs for all atoms in a given configuration likely includes
redundant data due to the high correlation between APTs of neigh-
bouring atoms. Training on a per-atom basis, where APTs are calcu-
lated for a subset of atoms only, is expected to be more efficient. This
method could also be combined with active learning, where the net-
work iteratively selects atoms for the training set; for example, by
using a query-by-committee approach as in the c-NNP44. We expect
that these two strategies allow us to reduce the number of reference
APT calculations by an order of magnitude, if not more. Finally, the
method for calculating APTs could also be made more efficient, for
example, by using analytic density functional perturbation theory77


<!-- doc_2cfa1cc47f52:p009:b001 | body_candidate | candidate_not_approved -->

rather than finite difference calculations. Exploring these strategies is
beyond the scope of this manuscript but will be addressed in
future work.


<!-- doc_2cfa1cc47f52:p009:b002 | body_candidate | candidate_not_approved -->

Reference DFT calculations
Electronic structure calculations for the generation of reference
training and test data were performed using cp2k78 version 2023.1 and
the quickstep module79. The RPBE functional was evaluated by the
libxc package80 and supplemented by D3 dispersion corrections81.
We employed a mixed Gaussian orbital/plane wave (GPW) basis set82


<!-- doc_2cfa1cc47f52:p009:b003 | body_candidate | candidate_not_approved -->

with a plane wave cutoff of 600 Ry and a relative cutoff of 20 Ry, and
the Gaussian orbitals are constructed using the triple-ζ quality TZV2P
basis
set83,
including
polarization
functions
as
employed
previously65–68. Core electrons are described by norm-conserving
Goedecker-Teter-Hutter (GTH) pseudopotentials84,85. Homogeneous
electric fields were treated by the approach introduced by Umari and
Pasquarello86 as implemented in cp2k. Dipole moments of the simu-
lation cell (M) were obtained from the DFT calculations via maximally
localised Wannier functions16.


<!-- doc_2cfa1cc47f52:p009:b004 | body_candidate | candidate_not_approved -->

Charge conservation
Charge conservation is strictly enforced in PNNP via the acoustic sum
rule for the atomic polar tensors77,87,88,


<!-- doc_2cfa1cc47f52:p009:b007 | body_candidate | candidate_not_approved -->

∂Mζ
∂riξ
= 0 8 ζ, ξ:
ð10Þ


<!-- doc_2cfa1cc47f52:p009:b005 | body_candidate | candidate_not_approved -->

X
atoms


<!-- doc_2cfa1cc47f52:p009:b006 | body_candidate | candidate_not_approved -->

i


<!-- doc_2cfa1cc47f52:p009:b008 | body_candidate | candidate_not_approved -->

This is done by calculating the sum of every component divided by the
number of atoms and distributing any small excess evenly across all
atoms in the system. Note that this correction is akin to correcting
atomic charges, as it has previously been done in the literature, dis-
tributing any excess charge evenly across the total system89–91.


<!-- doc_2cfa1cc47f52:p009:b009 | body_candidate | candidate_not_approved -->

Simulation details
All calculations, including training, testing and production runs, were
carried out for a 128 water molecule box of length 15.6627 Åemploying
periodic boundary conditions (density 0.996 kg L−1). Finite field PNNP
MD simulations were carried out in the NVT ensemble using a CSVR
thermostat with a time constant of 1 ps92 and a MD integration time


<!-- doc_2cfa1cc47f52:p009:b010 | body_candidate | candidate_not_approved -->

step of 1 fs, zero field c-NNP MD simulations were carried out in the
NVT ensemble using a Nose-Hoover thermostat93,94 and a time step of
0.5 fs, except where indicated otherwise. The simulations of the
orientational relaxation dynamics and the IR spectra were carried out
in the NVE ensemble. The Beer-Lambert absorption coefficients were
calculated as in previous work65. For each electric field strength
(0.0514, 0.1028, and 0.2057 V Å−1), 20 independent configurations
were chosen from the field sweep PNNP simulation. For each of these
configurations short (20 ps) PNNP simulations in the NVE ensemble
were conducted. The spectrum was calculated for each of the
20 simulations and then averaged.


<!-- doc_2cfa1cc47f52:p009:b011 | body_candidate | candidate_not_approved -->

Reporting summary
Further information on research design is available in the Nature
Portfolio Reporting Summary linked to this article.


<!-- doc_2cfa1cc47f52:p009:b012 | body_candidate | candidate_not_approved -->

Data availability
The source figure data are available on figshare with the following
https://doi.org/10.6084/m9.figshare.2671663195. The supplementary
data are also available on figshare with the following https://doi.org/
10.6084/m9.figshare.2666935096.


<!-- doc_2cfa1cc47f52:p009:b013 | body_candidate | candidate_not_approved -->

Code availability
All field simulations were performed using the cp2k-2023.1 software
package, which has been customised in-house. This is a development
version and is publicly available on: https://github.com/kjaj98/cp2k-apt-
pnnp-paper, https://doi.org/10.5281/zenodo.1362784997. The atomic polar
tensor neural network and all scripts used to train and predict atomic
polar tensors are publicly available at: https://github.com/pschienbein/
AtomicPolarTensor, https://doi.org/10.5281/zenodo.1332358798. Version
2.1.0 of n2p2 was used to train the committee neural networks.


<!-- doc_2cfa1cc47f52:p009:b014 | references_candidate | hold -->

References
1.
Clarke, D., Whitney, H., Sutton, G. & Robert, D. Detection and
learning of floral electric fields by bumblebees. Science 340,
66–69 (2013).
2.
Futera, Z., Tse, J. S. & English, N. J. Possibility of realizing superionic
ice vii in external electric fields of planetary bodies. Sci. Adv. 6,
eaaz2915 (2020).
3.
Besalú-Sala, P., Solà, M., Luis, J. M. & Torrent-Sucarrat, M. Fast and
simple evaluation of the catalysis and selectivity induced by
external electric fields. ACS Catal. 11, 14467–14479 (2021).
4.
Shaik, S., Danovich, D., Joy, J., Wang, Z. & Stuyver, T. Electric-field
mediated chemistry: Uncovering and exploiting the potential of
(oriented) electric fields to exert chemical catalysis and reaction
control. J. Am. Chem. Soc. 142, 12551–12562 (2020).
5.
Rycroft, M. J., Israelsson, S. & Price, C. The global atmospheric
electric circuit, solar activity and climate change. J. Atmos. Sol. Terr.
Phys. 62, 1563–1576 (2000).
6.
Toney, M. F. et al. Voltage-dependent ordering of water mole-
cules at an electrode-electrolyte interface. Nature 368, 444–446
(1994).
7.
Hao, H., Leven, I. & Head-Gordon, T. Can electric fields drive
chemistry for an aqueous microdroplet? Nat. Commun. 13, 280
(2022).
8.
Cassone, G., Sponer, J., Trusso, S. & Saija, F. Ab initio spectroscopy
of water under electric fields. Phys. Chem. Chem. Phys. 21,
21205–21212 (2019).
9.
Cassone, G. & Martelli, F. Electrofreezing of liquid water at ambient
conditions. Nat. Commun. 15, 1856 (2024).
10.
Schirmer, B. & Grimme, S. Electric field induced activation of h2-can
dft do the job? Chem. Commun. 46, 7942–7944 (2010).
11.
Ashton, M., Mishra, A., Neugebauer, J. & Freysoldt, C. Ab initio
description of bond breaking in large electric fields. Phys. Rev. Lett.
124, 176801 (2020).


## PDF第10页 · article


<!-- doc_2cfa1cc47f52:p010:b000 | references_candidate | hold -->

12.
Stengel, M., Spaldin, N. A. & Vanderbilt, D. Electric displacement as
the fundamental variable in electronic-structure calculations. Nat.
Phys. 5, 304–308 (2009).
13.
Zhang, C. & Sprik, M. Computing the dielectric constant of liquid
water at constant dielectric displacement. Phys. Rev. B 93, 144201
(2016).
14.
Sayer, T., Zhang, C. & Sprik, M. Charge compensation at the inter-
face between the polar nacl(111) surface and a nacl aqueous solu-
tion. J. Chem. Phys. 147, 104702 (2017).
15.
Cox, S. J. & Sprik, M. Finite field formalism for bulk electrolyte
solutions. J. Chem. Phys. 151, 064506 (2019).
16.
Marx, D. & Hutter, J.Ab Initio Molecular Dynamics: Basic Theory and
Advanced Methods (Cambridge University Press, Cambridge,
2009).
17.
English, N. J. & Waldron, C. J. Perspectives on external electric fields
in molecular simulation: progress, prospects and challenges. Phys.
Chem. Chem. Phys. 17, 12407–12440 (2015).
18.
Elgabarty, H., Kaliannan, N. K. & Kühne, T. D. Enhancement of the
local asymmetry in the hydrogen bond network of liquid water by
an ultrafast electric field pulse. Sci. Rep. 9, 10002 (2019).
19.
Elgabarty, H. et al. Energy transfer within the hydrogen bonding
network of water following resonant terahertz excitation. Sci. Adv.
6, eaay7074 (2020).
20. Zhang, C., Sayer, T., Hutter, J. & Sprik, M. Modelling electro-
chemical systems with finite field molecular dynamics. J. Phys.
Energy 2, 032005 (2020).
21.
Jia, M., Zhang, C. & Cheng, J. Origin of asymmetric electric double
layers at electrified oxide/electrolyte interfaces. J. Phys. Chem. Lett.
12, 4616–4622 (2021).
22. Futera, Z. & English, N. J. Water breakup at fe2o3–hematite/water
interfaces: Influence of external electric fields from nonequilibrium
ab initio molecular dynamics. J. Phys. Chem. Lett. 12, 6818–6826
(2021).
23. Huang, J., Zhang, Y., Li, M., Groß, A. & Sakong, S. Comparing ab
initio molecular dynamics and a semiclassical grand canonical
scheme for the electric double layer of the pt(111)/water interface. J.
Phys. Chem. Lett. 14, 2354–2363 (2023).
24. Behler, J. & Parrinello, M. Generalized neural-network representa-
tion of high-dimensional potential-energy surfaces. Phys. Rev. Lett.
98, 146401 (2007).
25. Bartók, A. P., Payne, M. C., Kondor, R. & Csányi, G. Gaussian
approximation potentials: The accuracy of quantum mechanics,
without the electrons. Phys. Rev. Lett. 104, 136403 (2010).
26. Behler, J. Four generations of high-dimensional neural network
potentials. Chem. Rev. 121, 10037–10072 (2021).
27.
Bereau, T., DiStasio, J. R. A., Tkatchenko, A. & von Lilienfeld, O. A.
Non-covalent interactions across organic and biological subsets of
chemical space: Physics-based potentials parametrized from
machine learning. J. Chem. Phys. 148, 241706 (2018).
28. Zinovjev, K. Electrostatic embedding of machine learning poten-
tials. J. Chem. Theory Comput. 19, 1888–1897 (2023).
29. Zhang, Y. et al. Efficient and accurate simulations of vibrational and
electronic spectra with symmetry-preserving neural network
models for tensorial properties. J. Phys. Chem. B 124, 7284–7290
(2020).
30. Zhang, L. et al. Deep neural network for the dielectric response of
insulators. Phys. Rev. B 102, 041121 (2020).
31.
Sommers, G. M., Calegari Andrade, M. F., Zhang, L., Wang, H. & Car,
R. Raman spectrum and polarizability of liquid water from
deep neural networks. Phys. Chem. Chem. Phys. 22, 10592–10602
(2020).
32. Schütt, K., Unke, O. & Gastegger, M. Equivariant message passing
for the prediction of tensorial properties and molecular spectra. In
Proceedings of the 38th International Conference on Machine
Learning Research 9377–9388 (2021).


<!-- doc_2cfa1cc47f52:p010:b001 | references_candidate | hold -->

33. Wilkins, D. M. et al. Accurate molecular polarizabilities with coupled
cluster theory and machine learning. Proc. Natl. Acad. Sci. USA 116,
3401–3406 (2019).
34. Kapil, V., Wilkins, D. M., Lan, J. & Ceriotti, M. Inexpensive modeling
of quantum dynamics using path integral generalized langevin
equation thermostats. J. Chem. Phys. 152, 124104 (2020).
35. Shepherd, S., Lan, J., Wilkins, D. M. & Kapil, V. Efficient quantum
vibrational spectroscopy of water with high-order path integrals:
From bulk to interfaces. J. Phys. Chem. Lett. 12, 9108–9114 (2021).
36. Beckmann, R., Brieuc, F., Schran, C. & Marx, D. Infrared spectra at
coupled cluster accuracy from neural network representations. J.
Chem. Theory Comput. 18, 5492–5501 (2022).
37. Schienbein, P. Spectroscopy from machine learning by accurately
representing the atomic polar tensor. J. Chem. Theory Comput. 19,
705–712 (2023).
38. Christensen, A. S., Faber, F. A. & von Lilienfeld, O. A. Operators in
quantum machine learning: Response properties in chemical
space. J. Chem. Phys. 150, 064105 (2019).
39. Gastegger, M., Schütt, K. T. & Müller, K.-R. Machine learning of
solvent effects on molecular spectra and reactions. Chem. Sci. 12,
11473–11483 (2021).
40. Gao, A. & Remsing, R. C. Self-consistent determination of long-
range electrostatics in neural network potentials. Nat. Commun. 13,
1572 (2022).
41.
Shao, Y., Andersson, L., Knijff, L. & Zhang, C. Finite-field coupling via
learning the charge response kernel. Electron. Struct. 4,
014012 (2022).
42. Zhang, Y. & Jiang, B. Universal machine learning for the response of
atomistic systems to external fields. Nat. Commun. 14, 6424 (2023).
43. Person, W. B. & Newton, J. H. Dipole moment derivatives and
infrared intensities. i. polar tensors. J. Chem. Phys. 61, 1040–1049
(1974).
44. Schran, C., Brezina, K. & Marsalek, O. Committee neural network
potentials control generalization errors and enable active learning.
J. Chem. Phys. 153, 104105 (2020).
45. Szabo, A. & Ostlund, N. S. Modern Quantum Chemistry (Dover
Publications, Inc., 1996).
46. Resta, R. Theory of the electric polarization in crystals. Ferro-
electrics 136, 51–55 (1992).
47. Resta, R. & Vanderbilt, D. Theory of polarization: a modern
approach. In Physics of Ferroelectrics: a Modern Perspective, 31–68
(Springer, 2007).
48. Natarajan, S. K. & Behler, J. Neural network molecular dynamics
simulations of solid-liquid interfaces: water at low-index copper
surfaces. Phys. Chem. Chem. Phys. 18, 28704–28725 (2016).
49. Schienbein, P. & Blumberger, J. Nanosecond solvation dynamics of
the hematite/liquid water interface at hybrid dft accuracy using
committee neural network potentials. Phys. Chem. Chem. Phys. 24,
15365–15375 (2022).
50. Schran, C. et al. Machine learning potentials for complex aqueous
systems made simple. Proc. Natl. Acad. Sci. USA 118, e2110077118
(2021).
51.
Montenegro, A. et al. Asymmetric response of interfacial water to
applied electric fields. Nature 594, 62–65 (2021).
52. Ceriotti, M. et al. Nuclear quantum effects in water and aqueous
systems: Experiment, theory, and current challenges. Chem. Rev.
116, 7529–7550 (2016).
53. Cassone, G. Nuclear quantum effects largely influence molecular
dissociation and proton transfer in liquid water under an electric
field. J. Phys. Chem. Lett. 11, 8983–8988 (2020).
54. Fernández, D. P., Goodwin, A. R. H., Lemmon, E. W., Levelt Sengers,
J. M. H. & Williams, R. C. A formulation for the static permittivity of
water and steam at temperatures from 238 k to 873 k at pressures
up to 1200 mpa, including derivatives and debye-hückel coeffi-
cients. J. Phys. Chem. Ref. Data 26, 1125–1166 (1997).


## PDF第11页 · article


<!-- doc_2cfa1cc47f52:p011:b000 | references_candidate | hold -->

55. Kirkwood, J. G. The dielectric polarization of polar liquids. J. Chem.
Phys. 7, 911–919 (1939).
56. Neumann, M. & Steinhauser, O. On the calculation of the frequency-
dependent dielectric constant in computer simulations. Chem.
Phys. Lett. 102, 508–513 (1983).
57. de Leeuw, S. W., Perram, J. W., Smith, E. R. & Rowlinson, J. S.
Simulation of electrostatic systems in periodic boundary condi-
tions. i. lattice sums and dielectric constants. Proc. R. Soc. Lond. A
373, 27–56 (1980).
58. Lu, D., Gygi, Fmc & Galli, G. Dielectric properties of ice and liquid
water from first-principles calculations. Phys. Rev. Lett. 100,
147601 (2008).
59. Morawietz, T., Singraber, A., Dellago, C. & Behler, J. How van der
waals interactions determine the unique properties of water. Proc.
Natl. Acad. Sci. USA 113, 8368–8373 (2016).
60. Neumann, M. & Steinhauser, O. Computer simulation and the
dielectric constant of polarizable polar systems. Chem. Phys. Lett.
106, 563–569 (1984).
61.
Bertie, J. E. & Lan, Z. Infrared intensities of liquids xx: The intensity of
the oh stretching band of liquid water revisited, and the best cur-
rent values of the optical constants of h2o(l) at 25∘c between 15000
and 1 cm−1. Appl. Spectrosc. 50, 1047–1057 (1996).
62. Rey, R., Møller, K. B. & Hynes, J. T. Hydrogen bond dynamics in
water and ultrafast infrared spectroscopy. J. Phys. Chem. A 106,
11993–11996 (2002).
63. Lawrence, C. P. & Skinner, J. L. Vibrational spectroscopy of HOD in
liquid D2O. iii. spectral diffusion, and hydrogen-bonding and rota-
tional dynamics. J. Chem. Phys. 118, 264–272 (2003).
64. Fecko, C. J., Eaves, J. D., Loparo, J. J., Tokmakoff, A. & Geissler, P. L.
Ultrafast hydrogen-bond dynamics in the infrared spectroscopy of
water. Science 301, 1698–1702 (2003).
65. Schienbein, P. & Marx, D. Supercritical water is not hydrogen bon-
ded. Angew. Chem. Int. Ed. 59, 18578–18585 (2020).
66. Schienbein, P. & Marx, D. Liquid-vapor phase diagram of rpbe-d3
water: Electronic properties along the coexistence curve and in the
supercritical phase. J. Phys. Chem. B 122, 3318–3329 (2018).
67. Schienbein, P. & Marx, D. Assessing the properties of supercritical
water in terms of structural dynamics and electronic polarization
effects. Phys. Chem. Chem. Phys. 22, 10462–10479 (2020).
68. Imoto, S., Forbert, H. & Marx, D. Water structure and solvation of
osmolytes at high hydrostatic pressure: pure water and tmao
solutions at 10 kbar versus 1 bar. Phys. Chem. Chem. Phys. 17,
24224–24237 (2015).
69. Forster-Tonigold, K. & Groß, A. Dispersion corrected RPBE studies of
liquid water. J. Chem. Phys. 141, 064501 (2014).
70. Groß, A. & Sakong, S. Ab initio simulations of water/metal inter-
faces. Chem. Rev. 122, 10746–10776 (2022).
71.
Ko, T. W., Finkler, J. A., Goedecker, S. & Behler, J. A fourth-
generation high-dimensional neural network potential with accu-
rate electrostatics including non-local charge transfer. Nat. Com-
mun.12, 398 (2021).
72.
Ko, T. W., Finkler, J. A., Goedecker, S. & Behler, J. Accurate fourth-
generation machine learning potentials by electrostatic embed-
ding. J. Chem. Theory Comput. 19, 3567–3579 (2023).
73. Geiger, M. et al. Euclidean neural networks: e3nn. Preprint at


<!-- doc_2cfa1cc47f52:p011:b001 | references_candidate | hold -->

https://doi.org/10.48550/arXiv.2207.09453 (2022).
74. Paszke, A. et al. Pytorch: An imperative style, high-performance
deep learning library. Adv. Neural Inf. Process. Syst. 32 (2019).
75. Kapil, V. et al. i-pi 2.0: A universal force engine for advanced
molecular simulations. Comput. Phys. Commun. 236, 214–223
(2019).
76. Singraber, A., Morawietz, T., Behler, J. & Dellago, C. Parallel multi-
stream training of high-dimensional neural network potentials. J.
Chem. Theory Comput. 15, 3075–3092 (2019).


<!-- doc_2cfa1cc47f52:p011:b002 | references_candidate | hold -->

77.
Ditler, E., Kumar, C. & Luber, S. Analytic calculation and analysis of
atomic polar tensors for molecules and materials using the Gaus-
sian and plane waves approach. J. Chem. Phys. 154, 104121 (2021).
78. Kühne, T. D. et al. CP2K: An electronic structure and molecular
dynamics software package - Quickstep: Efficient and accurate
electronic structure calculations. J. Chem. Phys. 152, 194103
(2020).
79. VandeVondele, J. et al. Quickstep: Fast and accurate density func-
tional calculations using a mixed gaussian and plane waves
approach. Comput. Phys. Commun. 167, 103–128 (2005).
80. Marques, M. A., Oliveira, M. J. & Burnus, T. Libxc: A library of
exchange and correlation functionals for density functional theory.
Comput. Phys. Commun. 183, 2272–2281 (2012).
81.
Grimme, S., Antony, J., Ehrlich, S. & Krieg, H. A consistent and
accurate ab initio parametrization of density functional dispersion
correction (DFT-D) for the 94 elements H-Pu. J. Chem. Phys. 132,
154104 (2010).
82. Lippert, G., Hutter, J. & Parrinello, M. A hybrid gaussian and plane
wave density functional scheme. Mol. Phys. 92, 477–488 (1997).
83. VandeVondele, J. & Hutter, J. Gaussian basis sets for accurate cal-
culations on molecular systems in gas and condensed phases. J.
Chem. Phys. 127, 114105 (2007).
84. Goedecker, S., Teter, M. & Hutter, J. Separable dual-space gaussian
pseudopotentials. Phys. Rev. B 54, 1703–1710 (1996).
85. Hartwigsen, C., Goedecker, S. & Hutter, J. Relativistic separable
dual-space gaussian pseudopotentials from h to rn. Phys. Rev. B 58,
3641–3662 (1998).
86. Umari, P. & Pasquarello, A. Ab initio molecular dynamics in a finite
homogeneous electric field. Phys. Rev. Lett. 89, 157602 (2002).
87. Pick, R. M., Cohen, M. H. & Martin, R. M. Microscopic theory of force
constants in the adiabatic approximation. Phys. Rev. B 1, 910–920
(1970).
88. Nicu, V. P., Neugebauer, J., Wolff, S. K. & Baerends, E. J. A vibrational
circular dichroism implementation within a slater-type-orbital
based density functional framework and its application to hexa-and
hepta-helicenes. Theor. Chem. Acc. 119, 245–263 (2008).
89. Unke, O. T. & Meuwly, M. Physnet: A neural network for predicting
energies, forces, dipole moments, and partial charges. J. Chem.
Theor. Comput. 15, 3678–3693 (2019).
90. Unke, O. T. et al. Spookynet: Learning force fields with electronic
degrees of freedom and nonlocal effects. Nat. Commun. 12, 7273
(2021).
91.
Song, Z., Han, J., Henkelman, G. & Li, L. Charge-optimized elec-
trostatic interaction atom-centered neural network algorithm. J.
Chem. Theor. Comput. 20, 2088–2097 (2024).
92. Bussi, G., Donadio, D. & Parrinello, M. Canonical sampling through
velocity rescaling. J. Chem. Phys. 126, https://doi.org/10.1063/1.
2408420 (2007).
93. Nosé, S. A unified formulation of the constant temperature mole-
cular dynamics methods. J. Chem. Phys. 81, 511–519 (1984).
94. Nosé, S. A molecular dynamics method for simulations in the
canonical ensemble. Mol. Phys. 52, 255–268 (1984).
95. Joll, K., Schienbein, P., Rosso, K. & Blumberger, J. Machine learning
the electric field response of condensed phase systems using
perturbed neural network potentials. Source data 1, https://doi.org/
10.6084/m9.figshare.26716631 (2024).
96. Joll, K., Schienbein, P., Rosso, K. & Blumberger, J. Machine learning
the electric field response of condensed phase systems using
perturbed neural network potentials. Supplementary data 1, https://
doi.org/10.6084/m9.figshare.26669350 (2024).
97. Joll, K., Schienbein, P., Rosso, K. & Blumberger, J. Machine learning
the electric field response of condensed phase systems using
perturbed neural network potentials. custom APT CP2K, https://doi.
org/10.5281/zenodo.13627849 (2024).


## PDF第12页 · article


<!-- doc_2cfa1cc47f52:p012:b000 | references_candidate | hold -->

98. Joll, K., Schienbein, P., Rosso, K. & Blumberger, J. Machine learning
the electric field response of condensed phase systems using
perturbed neural network potentials. AtomicPolarTensor, https://
doi.org/10.5281/zenodo.13323587 (2024).
99. Zhang, C. & Galli, G. Dipolar correlations in liquid water. J. Chem.
Phys. 141, https://doi.org/10.1063/1.4893638 (2014).


<!-- doc_2cfa1cc47f52:p012:b001 | back_matter_candidate | hold -->

Acknowledgements
K.J. gratefully acknowledges a PhD studentship co-sponsored by Uni-
versity College London and Pacific Northwest National Laboratory
(PNNL) through its BES Geosciences programme (FWP 56674) sup-
ported by the U.S. Department of Energy’s Office of Science, Office of
Basic Energy Sciences, Chemical Sciences, Geosciences and Bios-
ciences Division. This work was further supported by an individual
postdoc grant to P.S. funded by the Deutsche Forschungsgemeinschaft
(DFG, German Research Foundation) under project number 519139248
(Walter Benjamin Programme). J.B. and P.S. acknowledge EPSRC - UKRI
for the award of computing time via an ARCHER2 Pioneer Project
(ARCHER2 PR17125). Via our membership of the UK’s HEC Materials
Chemistry Consortium, which is funded by EPSRC (EP/L000202, EP/
R029431), this work used the ARCHER2 UK National Supercomputing
Service (http://www.archer2.ac.uk).


<!-- doc_2cfa1cc47f52:p012:b002 | back_matter_candidate | hold -->

Author contributions
K.J. implemented PNNP under the supervision of P.S. K.J. carried out and
analysed all simulations. P.S. calculated the IR spectra and helped
analyse the data. P.S. and J.B. designed the research. K.J., P.S. and J.B.
wrote the manuscript, with input from K.R. All authors reviewed and
discussed the manuscript.


<!-- doc_2cfa1cc47f52:p012:b003 | back_matter_candidate | hold -->

Competing interests
The authors declare no competing interests.


<!-- doc_2cfa1cc47f52:p012:b004 | back_matter_candidate | hold -->

Additional information
Supplementary information The online version contains
supplementary material available at
https://doi.org/10.1038/s41467-024-52491-3.


<!-- doc_2cfa1cc47f52:p012:b005 | back_matter_candidate | hold -->

Correspondence and requests for materials should be addressed to
Philipp Schienbein or Jochen Blumberger.


<!-- doc_2cfa1cc47f52:p012:b006 | back_matter_candidate | hold -->

Peer review information Nature Communications thanks Anders M. N.
Niklasson, Kirill Zinovjev, and the other anonymous reviewer(s) for their
contribution to the peer review of this work. A peer review file is available.


<!-- doc_2cfa1cc47f52:p012:b007 | back_matter_candidate | hold -->

Reprints and permissions information is available at
http://www.nature.com/reprints


<!-- doc_2cfa1cc47f52:p012:b008 | back_matter_candidate | hold -->

Publisher’s note Springer Nature remains neutral with regard to jur-
isdictional claims in published maps and institutional affiliations.


<!-- doc_2cfa1cc47f52:p012:b009 | back_matter_candidate | hold -->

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


<!-- doc_2cfa1cc47f52:p012:b010 | back_matter_candidate | hold -->

© The Author(s) 2024
