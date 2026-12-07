# doc_2a0fe3065ac8

> 自动解析稿；未完成领域专家审核。PDF页序从1开始，文本块不是Step 2检索切块。


## PDF第1页 · article


<!-- doc_2a0fe3065ac8:p001:b000 | body_candidate | candidate_not_approved -->

Article
https://doi.org/10.1038/s41467-024-50620-6
A Euclidean transformer for fast and stable
machine learned force fields


<!-- doc_2a0fe3065ac8:p001:b001 | body_candidate | hold -->

J. Thorben Frank1,2, Oliver T. Unke3, Klaus-Robert Müller
1,2,3,4,5
&
Stefan Chmiela
1,2


<!-- doc_2a0fe3065ac8:p001:b005 | body_candidate | candidate_not_approved -->

Received: 25 August 2023


<!-- doc_2a0fe3065ac8:p001:b006 | body_candidate | candidate_not_approved -->

Accepted: 10 July 2024


<!-- doc_2a0fe3065ac8:p001:b002 | body_candidate | candidate_not_approved -->

Recent years have seen vast progress in the development of machine learned
force fields (MLFFs) based on ab-initio reference calculations. Despite achieving
low test errors, the reliability of MLFFs in molecular dynamics (MD) simulations
is facing growing scrutiny due to concerns about instability over extended
simulation timescales. Our findings suggest a potential connection between
robustness to cumulative inaccuracies and the use of equivariant representa-
tions in MLFFs, but the computational cost associated with these representa-
tions can limit this advantage in practice. To address this, we propose a
transformer architecture called SO3KRATES that combines sparse equivariant
representations (Euclidean variables) with a self-attention mechanism that
separates invariant and equivariant information, eliminating the need for
expensive tensor products. SO3KRATES achieves a unique combination of accu-
racy, stability, and speed that enables insightful analysis of quantum properties
of matter on extended time and system size scales. To showcase this capability,
we generate stable MD trajectories for flexible peptides and supra-molecular
structures with hundreds of atoms. Furthermore, we investigate the PES
topology for medium-sized chainlike molecules (e.g., small peptides) by
exploring thousands of minima. Remarkably, SO3KRATES demonstrates the
ability to strike a balance between the conflicting demands of stability and the
emergence of new minimum-energy conformations beyond the training data,
which is crucial for realistic exploration tasks in the field of biochemistry.


<!-- doc_2a0fe3065ac8:p001:b007 | body_candidate | candidate_not_approved -->

Check for updates


<!-- doc_2a0fe3065ac8:p001:b003 | body_candidate | candidate_not_approved -->

Atomistic modeling relies on long-timescale molecular dynamics (MD)
simulations to reveal how experimentally observed macroscopic
properties of a system emerge from interactions on the microscopic
scale1. The predictive accuracy of such simulations is determined by
the accuracy of the interatomic forces that drive them. Traditionally,
these forces are either obtained from exceedingly approximate
mechanistic force fields (FF) or accurate, but computationally prohi-
bitive ab initio electronic structure calculations. Recently, machine
learning (ML) potentials have started to bridge this gap, by exploiting
statistical dependencies of molecular systems with so far unprece-
dented flexibility2–27.


<!-- doc_2a0fe3065ac8:p001:b004 | body_candidate | candidate_not_approved -->

The accuracy of MLFFs is traditionally determined by their test
errors on a few established benchmark datasets8,28,29. Despite provid-
ing an initial estimate of MLFF accuracy, recent research30–33 indicates
that there is only a weak correlation between MLFF test errors and their
performance in long-timescale MD simulations, which is considered
the true measure of predictive usefulness. Faithful representations of
dynamical and thermodynamic observables can only be derived from
accurate MD trajectories. From an ML perspective this shortcoming
can be attributed to poor extrapolation behavior, which becomes
particularly severe for high-temperature configurations or con-
formationally flexible structures. In these cases, the geometries


<!-- doc_2a0fe3065ac8:p001:b008 | body_candidate | candidate_not_approved -->

1Machine Learning Group, TU Berlin, Berlin, Germany. 2BIFOLD, Berlin Institute for the Foundations of Learning and Data, Berlin, Germany. 3Google DeepMind,
Berlin, Germany. 4Department of Artificial Intelligence, Korea University, Seoul, Korea. 5Max Planck Institut für Informatik, Saarbrücken, Germany.


<!-- doc_2a0fe3065ac8:p001:b009 | body_candidate | candidate_not_approved -->

e-mail: klaus-robert.mueller@tu-berlin.de; stefan@chmiela.com


## PDF第2页 · article


<!-- doc_2a0fe3065ac8:p002:b000 | body_candidate | candidate_not_approved -->

explored during MD simulations significantly deviate from the dis-
tribution of the training data.
The ongoing progress in MLFF development has resulted in a wide
range of increasingly sophisticated model architectures aiming to
improve the extrapolation behavior. Among these, message passing
neural networks (MPNNs)9,12,34 have emerged as a particularly effective
class of architectures. MPNNs can be considered as a generalization of
convolutions to handle unstructured data domains, such as molecular
graphs. This operation provides an effective way to extract features
from the input data and is ubiquitous in many modern ML archi-
tectures. Recent advances in this area focused on the incorporation of
physically meaningful geometric priors8,11,23,35,36. This has lead to so-
called equivariant MPNNs, which have been found to reduce the
obtained approximation error36–40 and offer better data efficiencies
than invariant models36. Invariant models rely on pairwise distances to
describe atomic interactions, as they do not change upon rotation5.
However, with growing system size, flexibility or chemical hetero-
geneity, it becomes increasingly harder to derive the correct interac-
tion patterns within this limited representation. This is why equivariant
models enable to incorporate additional directional information, to
capture interactions depending on the relative orientation of neigh-
boring atoms. It allows them to discriminate interactions that can
appear inseparable to simpler models37,41 and to learn more transfer-
able interaction patterns from the same training data.
A fundamental building block of most equivariant architectures is
the tensor product. It is evaluated within the convolution operation
(f ∗g)(x) between pairs of functions f(x) and g(x) expanded in linear
bases42. The result is then defined in the product space of the original
basis function sets. Thus, the associated product space quickly
becomes computationally intractable as it grows exponentially in the
number of convolution operations.
In SO(3) equivariant architectures, convolutions are performed
over the SO(3) group of rotations in the basis of the spherical harmo-
nics. The exponential growth of the associated function space is
avoided by fixing the maximum degree lmax of the spherical harmonics
in the architecture. The maximum degree has been shown to be closely
connected to accuracy, data efficiency24,36 and linked to the reliability
of the model in MD simulations. However, SO(3) convolutions scale as
l6
max, which can increase the prediction time per conformation by up to
two orders of magnitude compared to an invariant model32,43. This has
lead to a situation where one has to compromise between accuracy,
stability and speed, which can pose significant practical problems that
need to be addressed before such models can become useful in
practice for high-throughput or extensive exploration tasks.
We take this as motivation to propose a Euclidean self-attention
mechanism that replaces SO(3) convolutions with a filter on the
relative orientation of atomic neighborhoods, representing atomic
interactions without the need for expensive tensor products. Our
solution builds on recent advances in neural network architecture
design44 and from the field of geometric deep learning36,37,39,45. Our
SO3KRATES method uses a sparse representation for the molecular
geometry and restricts projections of all convolution responses to
the most relevant invariant component of the equivariant basis
functions. Due to the orthonormality of the spherical harmonics,
such a projection corresponds to the trace of the product-tensor,
which can be expressed in terms of a linear-scaling inner product.
This enables efficient scaling to high-degree equivariant repre-
sentations without sacrificing computational speed and memory
cost. Force predictions are obtained from the gradient of the
resulting invariant energy model, which represents a piece-wise lin-
earization that is naturally equivariant. Throughout, a self-attention
mechanism is used to decouple invariant and equivariant basis ele-
ments within the model. We compare the stability and speed of the
proposed SO3KRATES model with current state-of-the art ML potentials
and find that our solution overcomes the limitations of current


<!-- doc_2a0fe3065ac8:p002:b001 | body_candidate | candidate_not_approved -->

equivariant MLFFs, without compromising on their advantages. Our
proposed mathematical formulation leading to an efficient equivar-
iant architecture enables reliably stable MD simulations with a
speedup of up to a factor of
~30 over equivariant MPNNs with
comparable stability and accuracy32. To demonstrate this, we run
accurate nanosecond-long MD simulations for supra-molecular
structures within only a few hours, which allows us to calculate
Fourier transforms of converged velocity auto-correlation functions
for structures that range from small peptides with 42 atoms up to
nanostructures with 370 atoms. We further apply our model to
explore the topology of the PES of docosahexaenoic acid (DHA) and
Ac-Ala3-NHMe by investigating 10k minima using a minima hopping
algorithm46. Such an investigation requires roughly 30M FF evalua-
tions that are queried at temperatures between a few 100 K up to
~1200 K. With DFT methods, this analysis would require more than a
year of computation time. Existing equivariant MLFFs with compar-
able prediction accuracy would run more than a month for such an
analysis. In contrast, we are able to perform the simulation in only
2.5 days, opening up the possibility to explore hundreds of thou-
sands of PES minima on practical timescales. Furthermore, we show
that SO3KRATES enables the detection of physically-valid minima
conformations which have not been part of the training data. The
ability to extrapolate to unknown parts of the PES is essential for
scaling MLFFs to large structures, since the availability of ab-initio
reference data can only cover sub-regions for conformationally rich
structures.
We also examine the impact of disabling the equivariance prop-
erty in our network architecture to gain a deeper understanding of its
influence on the characteristics of the model and its reliability in MD
simulations. Here we find, that the equivariant nature can be linked to
the stability of the resulting MD simulation and to the extrapolation
behavior to higher temperatures. We are able to show, that equivar-
iance lowers the spread in the error distribution even when the test
error estimate is the same on average. Thus, using directional infor-
mation via equivariant representations shows analogies in spirit to
classical ML theory, where mapping into higher dimensions yields
richer features spaces that are easier to parametrize47–49.


<!-- doc_2a0fe3065ac8:p002:b002 | body_candidate | candidate_not_approved -->

Results
From equivariant message passing neural networks to separat-
ing invariant and equivariant structure: SO3KRATES
MPNNs34 carry over many of the properties of convolutions to
unstructured input domains, such as sets of atomic positions in
Euclidean space. This has made them one promising approach for the
description of the PES12,17,24,36,50–52, where the potential energy is typi-
cally predicted as


<!-- doc_2a0fe3065ac8:p002:b003 | body_candidate | candidate_not_approved -->

Epotð~r1, . . . ,~rnÞ =
X
n


<!-- doc_2a0fe3065ac8:p002:b004 | body_candidate | candidate_not_approved -->

i = 1
Ei:
ð1Þ


<!-- doc_2a0fe3065ac8:p002:b005 | body_candidate | hold -->

The energy contributions Ei 2 R are calculated from high-dimensional
atomic representations f ½T
i . They are constructed iteratively (from
T steps), by aggregating pairwise messages mij over atomic neighbor-
hoods N ðiÞ


<!-- doc_2a0fe3065ac8:p002:b008 | body_candidate | candidate_not_approved -->

0


<!-- doc_2a0fe3065ac8:p002:b010 | body_candidate | candidate_not_approved -->

1


<!-- doc_2a0fe3065ac8:p002:b006 | body_candidate | hold -->

f ½t + 1
i
= UPD
f ½t
i ,
M


<!-- doc_2a0fe3065ac8:p002:b009 | body_candidate | candidate_not_approved -->

@


<!-- doc_2a0fe3065ac8:p002:b011 | body_candidate | candidate_not_approved -->

A,
ð2Þ


<!-- doc_2a0fe3065ac8:p002:b007 | body_candidate | candidate_not_approved -->

j2N ðiÞ
mij


<!-- doc_2a0fe3065ac8:p002:b012 | body_candidate | candidate_not_approved -->

where UPD( ⋅) is an update function that mixes the representations
from the prior iteration and the aggregated messages.
One way of incorporating the rotational invariance of the PES is to
build messages that are based on potentially incomplete sets of
invariant inputs such as distances, angles or dihedral angles. An
alternative is to use SO(3) equivariant representations36,38,39,52 within a


## PDF第3页 · article


<!-- doc_2a0fe3065ac8:p003:b010 | caption_candidate | candidate_not_approved -->

Fig. 1 | Results overview. a Illustration of an invariant convolution. b Illustration of
an SO(3) convolution. c Illustration of the Euclidean attention mechanism that
underlies the SO3KRATES transformer. We decompose the representation of mole-
cular structure into high dimensional invariant features and equivariant Euclidean


<!-- doc_2a0fe3065ac8:p003:b012 | caption_candidate | candidate_not_approved -->

Fig. 2 | Learning on invariants. SO(3) convolutions are constructed as triplet
tensor products in the spherical harmonics basis, which is performed F times along
the feature dimension F. We replace SO(3) convolutions by a parametrized filter
function on the invariants (red blocks), which effectively reduces the tripled tensor
product to taking the partial (per-degree) trace of a simple tensor product. Colored
volumes correspond to the non-zero entries in the Clebsch-Gordan coefficients
Cm1m2M
l1l2L
, which mask the tensor products, l denotes the degree and Y m
l is the
spherical harmonics function.


<!-- doc_2a0fe3065ac8:p003:b000 | body_candidate | candidate_not_approved -->

basis that allows for systematic multipole expansion of the geometry
to match the complexity of the modeled system.
This requires to generalize the concept of invariant continuous
convolutions12 to the SO(3)-group of rotations. A message function


<!-- doc_2a0fe3065ac8:p003:b011 | body_candidate | candidate_not_approved -->

variables (EV), which interact via self-attention. d The combination of simulation
stability and computational efficiency of SO3KRATES enables the analysis of a broad
set of properties (power spectra, folding dynamics, minima analysis, radius of
gyration) on different simulation timescales.


<!-- doc_2a0fe3065ac8:p003:b001 | body_candidate | candidate_not_approved -->

performing an SO(3) convolution can be written as36,42


<!-- doc_2a0fe3065ac8:p003:b002 | body_candidate | candidate_not_approved -->

mLM
ij
=
X


<!-- doc_2a0fe3065ac8:p003:b003 | body_candidate | hold -->

l1l2m1m2
Cm1m2M
l1l2L
ϕl1l2LðrijÞY m1
l1 ð^rijÞf l2m2
j
,
ð3Þ


<!-- doc_2a0fe3065ac8:p003:b004 | body_candidate | candidate_not_approved -->

where Cm1m2M
l1l2L
are the Clebsch-Gordan coefficients, Y m
l is a spherical
harmonic of degree l and order m, the function ϕl1l2 : R7!RF


<!-- doc_2a0fe3065ac8:p003:b005 | body_candidate | hold -->

modulates the radial part and f l2m2
j
2 RF is an atomic feature vec-
tor. Thus, performing a single convolution scales as Oðl6
max × FÞ,
where lmax is the largest degree in the network Fig. 1b and Fig. 2).
Here we propose two conceptual changes to Eq. (3) that we will
denote as Euclidean self-attention: (1) We separate the message
into an invariant and an equivariant part and (2) replace the SO(3)
convolution by an attention function on its invariant output. To do
so, we start by initializing atomic features f ½t = 0
i
2 RF and Euclidean
variables (EV) x½t = 0
i,LM 2 R from the atomic types and the atomic
neighborhoods, respectively. Collecting all orders and degrees for
the EV in a single vector, gives ðlmax + 1Þ2 dimensional representa-
tions xi that transform equivariant under rotation and lmax
(“Methods” section IV A).


<!-- doc_2a0fe3065ac8:p003:b006 | body_candidate | candidate_not_approved -->

1.
The message for the invariant components is expressed as


<!-- doc_2a0fe3065ac8:p003:b007 | body_candidate | candidate_not_approved -->

mij = αijf j,
ð4Þ


<!-- doc_2a0fe3065ac8:p003:b008 | body_candidate | candidate_not_approved -->

whereas the equivariant parts propagate as


<!-- doc_2a0fe3065ac8:p003:b009 | body_candidate | candidate_not_approved -->

mijLM = αij,LY M
L ð^rijÞ,
ð5Þ


## PDF第4页 · article


<!-- doc_2a0fe3065ac8:p004:b015 | caption_candidate | candidate_not_approved -->

Table 1 | Computational complexity


<!-- doc_2a0fe3065ac8:p004:b016 | body_candidate | hold -->

Architecture
Scaling
lmax
SCHNET9
Oðn × hN i × 1 × FÞ
0


<!-- doc_2a0fe3065ac8:p004:b017 | body_candidate | candidate_not_approved -->

PAINN37
Oðn × hN i × 4 × FÞ
1


<!-- doc_2a0fe3065ac8:p004:b018 | body_candidate | candidate_not_approved -->

SPOOKYNET24
Oðn × hN i × ðlmax + 1Þ2 × FÞ
2


<!-- doc_2a0fe3065ac8:p004:b019 | body_candidate | candidate_not_approved -->

NEQUIP36
Oðn × hN i × ðlmax + 1Þ6 × FÞ
3


<!-- doc_2a0fe3065ac8:p004:b020 | body_candidate | candidate_not_approved -->

SO3KRATES
Oðn × hN i × ððlmax + 1Þ2 + FÞÞ
3


<!-- doc_2a0fe3065ac8:p004:b021 | body_candidate | candidate_not_approved -->

Scaling for differentmessage passing architectures, wheren is the number of atoms, hN i the average
number of neighbors, lmax the maximal degree and F the feature dimension. SCHNET and PAINN have
fixed maximal degree of lmax = 0 and lmax = 1 whereas they are free parameter in other models.


<!-- doc_2a0fe3065ac8:p004:b000 | body_candidate | candidate_not_approved -->

where αij 2 R are (per-degree) attention coefficients. Features and EV
are updated with the aggregated messages to


<!-- doc_2a0fe3065ac8:p004:b001 | body_candidate | hold -->

f ½t + 1
i
= f ½t
i +
X


<!-- doc_2a0fe3065ac8:p004:b002 | body_candidate | candidate_not_approved -->

j2N ðiÞ
mij,
ð6Þ


<!-- doc_2a0fe3065ac8:p004:b003 | body_candidate | candidate_not_approved -->

for the features and


<!-- doc_2a0fe3065ac8:p004:b004 | body_candidate | hold -->

x½t + 1
iLM = x½t
iLM +
X


<!-- doc_2a0fe3065ac8:p004:b005 | body_candidate | candidate_not_approved -->

j2N ðiÞ
mijLM,
ð7Þ


<!-- doc_2a0fe3065ac8:p004:b006 | body_candidate | candidate_not_approved -->

respectively. Due to this separation, the overall message calculation
scales as Oðl2
max + FÞ, as it replaces the multiplication of feature
dimension and lmax that appears in other equivariant architectures by
an addition (Table 1). As shown in53, a separation between invariant and
equivariant representations can also achieved by adding an invariant
latent space that is updated using iterated tensor products on an
equivariant, edge based feature space. In contrast, our approach is
centered around atom-wise representations and the a priori separation
of both interaction spaces allows to fully avoid the usage of tensor
products. Both design choices benefit computational efficiency.
2.
Instead of performing full SO(3) convolutions, we move the
learning of complex interaction patterns into an attention func-
tion


<!-- doc_2a0fe3065ac8:p004:b007 | body_candidate | hold -->

αij = α f i, f j, rij, lmax
l = 0xij,l!0


,
ð8Þ


<!-- doc_2a0fe3065ac8:p004:b008 | body_candidate | hold -->

where lmax
l = 0xij,l!0 is the invariant output of the SO(3) convolution over
the EV signals located on atom i and j (“Methods” section IV B). Thus,
Eq. (8) non-linearly incorporates information about the relative
orientation of atomic neighborhoods. Since the Clebsch-Gordan
coefficients are diagonal matrices along the l = 0 axis (Fig. 2),
calculating the invariant projections requires to take per-degree traces
of length (2l + 1) and can be computed efficiently in Oðl2
maxÞ. Within
SO3KRATES atomic representations are refined iteratively as


<!-- doc_2a0fe3065ac8:p004:b010 | body_candidate | candidate_not_approved -->

h
i


<!-- doc_2a0fe3065ac8:p004:b009 | body_candidate | hold -->

½f ½t + 1
i
, x½t + 1
i
 = ECTBLOCK ff½t
j , x½t
j ,~rijg
j2N ðiÞ


<!-- doc_2a0fe3065ac8:p004:b011 | body_candidate | candidate_not_approved -->

,
ð9Þ


<!-- doc_2a0fe3065ac8:p004:b012 | body_candidate | hold -->

where each Euclidean transformer block (ECTBLOCK) consists of a self-
attention block and an interaction block. The self-attention block,
implements the Euclidean self-attention mechanism described in the
previous section. The interaction block gives additional freedom for
parametrization by exchanging information between features and EV
located at the same atom. After T MP steps, per-atom energies Ei are
calculated from the final features f ½T
i
using a two-layered neural
network and are summed to the total potential energy (Eq. (1)).
Atomic forces are obtained using automatic differentiation, which
ensures energy conservation8.
We remark that the outlined equivariant architecture does not
preclude the modeling of vectorial and tensorial properties, such as
atomic
quadrupoles
or
octopoles,
up
to
the
set
maximum


<!-- doc_2a0fe3065ac8:p004:b013 | body_candidate | candidate_not_approved -->

degree lmax. For example, molecular dipoles can be learned by
combining invariant partial charge predictions with atomic dipoles
extracted from the EVs of degree l = 124,37.
A detailed outline of the architectural components and the pro-
posed Euclidean self-attention framework is given in the “Methods”
section and in Fig. 3.


<!-- doc_2a0fe3065ac8:p004:b014 | body_candidate | candidate_not_approved -->

Overcoming accuracy-stability-speed trade-offs
We now demonstrate in the following numerical experiment, that
SO3KRATES can overcome the trade-offs between MD stability, accuracy
and computational efficiency (Fig. 4).
A recent study compared the stability of different state-of-the-
art MLFFs in short MD simulations and found that only the SO(3)
convolution-based architecture NEQUIP36 gave reliable results32.
However, the excellent stability of such models comes at a sub-
stantial computational cost associated with this operation (Fig. 4a,
top panel). This necessitates a trade-off between the stability and the
computational efficiency of the MLFF, which SO3KRATES can now
overcome (Fig. 4b). Our model allows the prediction of up to one
order of magnitude more frames per second (FPS) (Fig. 4c), enabling
step times at sub-millisecond speed, without sacrificing reliability or
accuracy in MD simulations (Fig. 4 (b)). We remark however, that test
accuracy and stability do not necessarily correlate (compare e.g.,
GEMNET and SPHERENET in Fig. 4a) but only simultanously accurate and
stable models are of practical interest. We find, that SO3KRATES yields
accurate force predictions, thus overcoming this trade-off effectively
(Fig. 4b). As for stability and speed, the investigated models in ref. 32
show an accuracy-speed trade-off (Fig. 4a, lower panel) in line with
the findings reported in ref. 54.
Any empirical runtime measurement depends on specific hard-
ware and software conditions. The run times reported in32 have been
measured for MLFF models implemented in PYTORCH+ASE. To ensure
comparability with SO3KRATES (implemented in JAX), we re-implement
two representative models along the trade-off lines (Fig. 4a) under
SO3KRATES-identical settings. Since the study mentioned above reports
that the fastest model (FORCENET) yields wrong observables in their
benchmark, we instead chose the second fastest contender (SCHNET)
for our re-implementation. As the most stable and accurate model we
chose NEQUIP for re-implementation. This selection of architectures is
also representative for invariant (SCHNET) and equivariant SO(3)-con-
volution-based models (NEQUIP), constituting the upper and lower
bounds in terms of computational complexity (Table 1). All models are
re-implemented in JAX55 using the E3X library56. MD step times are
measured with the same MD code written in JAX-MD57 on the same
physical device (Nvidia V100 GPU). The models follow the default
MD17 hyperparameters as outlined in the original publications12,36. This
ensures equal footing for our runtime comparisons that follow. Inter-
estingly, the transition from PYTORCH+ASE (Fig. 4b) purple dashed line)
to JAX+JAX-MD (Fig. 4b) purple solid line) allows for a speed-up between
28 for NEQUIP and 15 for SCHNET. This illustrates the importance of
identical settings and the potential of the JAX ecosystem. Notably, the
step times are measured without the time required for IO operations,
since they are highly dependent on the local HPC infrastructure. Thus,
wall times we report for full simulations have a constant offset w. r. t.
the reported step times.
For small organic molecules with up to 21 atoms SO3KRATES achieves
an averaged speed-up by a factor of 5 compared to the NEQUIP archi-
tecture whereas step times are slightly larger (by a factor of 1.4) than for
the invariant SCHNET model. The speed-up over SO(3) convolutions
increases in the total number of atoms (Fig. 4c), which is in line with the
smaller pre-factor in the theoretical scaling analysis (Table 1) such that
for the double walled nanotube (370 atoms), the speed-up compared to
NEQUIP has grown to a factor of 30. Compared to invariant convolutions,
we find our approach to yield a slightly slower prediction speed which is
in line with theoretical considerations.


## PDF第5页 · article


<!-- doc_2a0fe3065ac8:p005:b003 | caption_candidate | candidate_not_approved -->

Fig. 3 | SO3KRATES architecture and building blocks. a The SO3KRATES transformer
takes atomic types Z = {z1, …, zn} and atomic positions R = f~r1, . . . ,~rng and returns a
corresponding energy Epot. Within the embedding block Z and R are embedded into
invariant features F and equivariant Euclidean variables (EV) X. They are refined via
T Euclidean transformer blocks. Per-atom energies are predicted from the final
features via a multilayer perceptron (MLP) and are summed up to yield the total
energy. b A Euclidean transformer block consists of a Euclidean attention block and
an interaction block. Both blocks are enveloped by skip connections which allow to
carry over information from prior layers. c The Euclidean attention block aggre-
gates atomic neighborhood information. It consists of two branches one updating
the features and one the EV. Within the feature branch the invariant features and
the filter vectors wij are split into h attention heads. Query, key and value vector are
constructed from the features via trainable matrices Q, K and V. Query and filter are
multiplied point-wise before a dot product with the key vector yields attention


<!-- doc_2a0fe3065ac8:p005:b000 | body_candidate | candidate_not_approved -->

For the radial distribution functions (RDFs), we find consistent
results across five simulation runs (Supplementary Fig. 3) for all of the
four investigated structures, which are in agreement with the RDFs
from DFT calculations. Interestingly, it has been found that some faster
MLFF models can give inaccurate RDFs, which result in MAEs between
0.35 for salicylic acid and 1.02 for naphthalene32. In comparison the
achieved accuracies with SO3KRATES show that the seemingly contra-
dictory requirements of high computational speed and accurate
observables from MD trajectories can be reconciled.
A recent work, proposed a strictly local equivariant architecture,
called ALLEGRO53. This allows for parallelization without additional
communication, whereas parallelization of MPNNs with T layers
requires T −1 additional communication calls between computational
nodes. On the example of the Li3PO4 solid electrolyte we compare
accuracy and speed to the ALLEGRO model for a unit cell with 192 atoms
(Table 2). For the recommended hyperparameter settings, SO3KRATES


<!-- doc_2a0fe3065ac8:p005:b004 | body_candidate | candidate_not_approved -->

coefficients αij which weight the value vectors during neighborhood aggregation.
The aggregated per-head features are stacked back together and yield a single
attended feature f Att
i
. The EV branch follows a similar design with the number of
heads being determined by the minimum (lmin) and maximal degree (lmax) in the
network. Instead of an invariant value vector, spherical harmonics vectors Y l
ij from
minimal to maximal degree are used for the different heads. d The interaction block
exchanges per-atom information between features and EV. It contracts the EV to
per-degree invariants and concatenates the result with the invariant features. The
concatenated result is passed through an affine transformation which gives
updates for the features and the EV. e A pairwise difference vector between EV is
contracted to per-degree invariants and passed through an MLP. From the atomic
displacement vector the pairwise distance is calculated and expanded in radial
basis functions before fed into an MLP. The MLP outputs are summed to yield the
filter vector wij.


<!-- doc_2a0fe3065ac8:p005:b001 | body_candidate | candidate_not_approved -->

achieves energy and force accuracies, more than 50% better than the
ones reported in ref. 53, even with only one tenth of the training data.
At the same time, the timings in MD simulations are on par. Notably the
model settings in ref. 53 have been optimized for speed rather than
accuracy in order to demonstrate scalability. This again expresses
an accuracy-speed trade-off that we can improve upon using the
SO3KRATES architecture. To further validate the physical correctness of
the obtained MD trajectory, we compare the RDFs at 600K to the ones
obtained from DFT in the quenched phase of Li3PO4 (Supplementary
Fig. 7). The results showcase the applicability of SO3KRATES to materials,
beyond molecular structures.


<!-- doc_2a0fe3065ac8:p005:b002 | body_candidate | candidate_not_approved -->

Data efficiency, stability and extrapolation
Data efficiency and MD stability play an important role for the
applicability of a MLFFs. High data efficiency allows to obtain accurate
PES approximations even when only little data is available, which is a


## PDF第6页 · article


<!-- doc_2a0fe3065ac8:p006:b002 | caption_candidate | candidate_not_approved -->

Fig. 4 | Computational efficiency and molecular dynamics (MD) stability.
a Number of frames per second (FPS) vs. the averaged stability coefficient (upper
panel) and FPS vs. the averaged force mean absolute error (MAE) (lower panel) for
four small organic molecules from the MD17 data set as reported in32 for different
state-of-the-art MPNN architectures12,36,37,43,50,94–96. b Since run times are sensitive to
hardware and software implementation details, we re-implement two representa-
tive models along the trade-off lines under settings identical to the SO3KRATES MLFF
(using JAX), which yields framework-corrected FPS (dashed vs. solid line). We
observe speed-ups between 28 (for NEQUIP) and 15 (for SCHNET) in our re-
implementations. We find, that SO3KRATES enables reliable MD simulations and high
accuracies without sacrificing computational performance. Gray shaded area
indicates the regime of sub-millisecond step time. c MD step time vs. the number of


<!-- doc_2a0fe3065ac8:p006:b000 | body_candidate | candidate_not_approved -->

common setting due to the computational complexity of quantum
mechanical ab-initio methods. Even when high accuracies can be
achieved, without MD stability the calculation of physical observables
from the trajectories becomes impossible. Here, we show that the data
efficiency of SO3KRATES can be successively increased further by
increasing the maximum degree lmax in the network (Supplementary


<!-- doc_2a0fe3065ac8:p006:b004 | caption_candidate | candidate_not_approved -->

Table 2 | Accuracy and speed for periodic systems


<!-- doc_2a0fe3065ac8:p006:b005 | body_candidate | hold -->

ntrain
EMAE [meV
atom]
FMAE [meV
A ]
μ s
stepatom
ALLEGRO53
10k
1.7
73.4
27.785*


<!-- doc_2a0fe3065ac8:p006:b006 | body_candidate | hold -->

SO3KRATES
10k
0.2
28.2
23.593*


<!-- doc_2a0fe3065ac8:p006:b007 | body_candidate | hold -->

SO3KRATES
1k
0.3
31.8
23.593*


<!-- doc_2a0fe3065ac8:p006:b008 | body_candidate | candidate_not_approved -->

Speed in MD simulation and accuracy comparison to the strictly local ALLEGRO model for Li3PO4
(192 atoms) on a single V100 GPU as reported in ref. 53. In ref. 53 no inference times and only MD
step times with LAMMPS93 have been reported. This prohibits a purely model based comparison.
We run MD simulations using the MDX code92, such that timings should be understood as
illustration of the competitive nature in speed rather than an exact comparison.


<!-- doc_2a0fe3065ac8:p006:b003 | body_candidate | candidate_not_approved -->

atoms in the system. The smaller pre-factor in the computational complexity
compared to SO(3) convolutions (Table 1) results in computational speed-ups that
grow in system size. d MD stability observed at temperatures 300 K and 500 K. The
transition to higher temperatures results in a drop of stability for the invariant
model, hinting towards less robustness and weaker extrapolation behavior. Flexible
molecules such as DHA pose a challenge for the invariant model at 300 K already.
Bar height is the mean stability over six MD runs and yellow dots denote stability for
individual MD runs. Error bars correspond to the 2σ confidence interval. Per-
structure error distributions for an invariant and an equivariant SO3KRATES model
with the same error on the test set. Spread and mean of the error distributions are
given in Supplementary Table 1.


<!-- doc_2a0fe3065ac8:p006:b001 | caption_candidate | candidate_not_approved -->

Fig. 4). We further find, that the stability and extrapolation to higher
temperatures of the MLFF can be linked to the presence of equivariant
representations, independent of the test error estimate (Fig. 4 (d)).
To understand the benefits of directional information, we use an
equivariant (lmax = 3) and an invariant model (lmax = 0) within our
analysis. Due to the use of multi-head attention, the change in the
number of network parameters is negligible when going from lmax = 0
to lmax = 3 (“Methods” section IV H). All models were trained on 11k
randomly sampled geometries from which 1k are used for validation.
This number of training samples was necessary to attain force errors
close to 1 kcal mol−1 Å−1 for the invariant model. Since equivariant
representations increase the data efficiency of ML potentials24,36, we
expect the equivariant model to have a smaller test error estimate
given the same number of training samples. We confirm this expec-
tation on the example of the DHA molecule, where we compare the
data efficiency for different degrees lmax on the example of the DHA
molecule (Supplementary Fig. 4). To make the comparison of invariant
and equivariant model as fair as possible, we train the invariant model


## PDF第7页 · article


<!-- doc_2a0fe3065ac8:p007:b003 | caption_candidate | candidate_not_approved -->

Fig. 5 | Stable, long-timescale molecular dynamics (MD) simulations and
extrapolation to larger bio-molecules. a Stability and speed of SO3KRATES enable
nanosecond-long MD simulations for supra-molecular structures within a few
hours. For the buckyball catcher, the ball stays in the catcher over the full simula-
tion time of 20 ns, illustrating that the model successfully picks up on weak, non-
covalent bonding. b Distribution of the radius of gyration (ROG) for Ac-Ala3-NHMe
as a function of MD simulation time in 20 ns steps. The distribution converges after
60–80 ns simulation time, underlining the importance of stable, but at the same


<!-- doc_2a0fe3065ac8:p007:b000 | body_candidate | hold -->

until the validation loss converges. Afterwards, we train the equivariant
model towards the same validation error, which leads to identical
errors on the unseen test set (Fig. 4d, and Supplementary Table 1).
Since the equivariant model makes more efficient use of the training
data, it requires only
~1/5 of the number of training steps of an
invariant model to reach the same validation error (Supplemen-
tary Fig. 4d).
After training, we compare the test error distributions since
identical mean statistics do not imply a similar distribution. We cal-
culate per atom force errors as ϵi = jj~F
pred
i
 ~F
ref
i
jj2 and compare the
resulting distribution of the invariant and the equivariant model. The
so observed distributions are identical in nature and only differ slightly
in height and spread without the presence of a clear trend (Supple-
mentary Fig. 5b). In the distributions of the per-structure S force error
Ri =
1
jSj
P
i2Sϵi, however, one finds a consistently larger spread of the
error (Fig. 4d). Thus, the invariant model performs particularly well
(and even better than the equivariant model) on certain conformations
which comes at the price of worse performance for other conforma-
tions, a fact which is invisible to per-atom errors.
The stability coefficients (Eq. (28)) are determined from six 300 ps
MD simulations with a time step of 0.5 fs attemperatures T = 300 K and
T = 500 K (Fig. 4d). We find the invariant model to perform best on Ac-
Ala3-NHMe, which is the smallest and less flexible structure of the
three under investigation where one observes a noticeable decay in
stability for the larger temperature. Due to the increase in tempera-
ture, configurations that have not been part of the training data are
visited more frequently, which requires better extrapolation behavior.
When going to flexible structures such as DHA (second row Fig. 4 (d))
the invariant model becomes unable to yield stable MD simulations. To
exclude the possibility thatthe instabilities in the invariant case are due


<!-- doc_2a0fe3065ac8:p007:b004 | body_candidate | candidate_not_approved -->

time computationally efficient, simulations. In Supplementary Fig. 8 the ROG as a
function of simulation time is shown. c Dynamics of Ala15 obtained from a
SO3KRATES model, trained on only 1k data points of a much smaller peptide (Ac-Ala3-
NHMe). Analysis of the end-to-end difference shows rapid folding into helical
structure illustrating the generalization capabilities of the learned local repre-
sentations towards conformational changes on length-scales greatly exceeding
the training data (dashed gray line).


<!-- doc_2a0fe3065ac8:p007:b001 | body_candidate | candidate_not_approved -->

to the SO3KRATES model itself, we also trained a SCHNET model which
yielded MD stabilities comparable to the invariant SO3KRATES model.
Thus, directional information has effects on the learned energy
manifold that go beyond accuracy and data efficiency.
A subtle case is highlighted by the adenine-thymine complex (AT-
AT). The MD simulations show one instability (in a total of six runs) for
the equivariant model at 500 K, which illustrates that the stability
improvement of an equivariant model should be considered as a
reduction of the chance of failure rather than a guarantee for stability.
We remark that unexpected behaviors can not be ruled out for any
empirical model. We further observed dissociation of substructures
(either A, T or AT) from the AT-AT complex during MD simulations
(Supplementary Fig. 6). Such a behavior corresponds to the breaking
of hydrogen bonds or π-π-interactions, which highlights weak inter-
actions as a challenge for MLFFs. Interestingly, for other supra-
molecular structures the non-covalent interactions are described
correctly (section II F and Fig. 5a). The training data for AT-AT has been
sampled from a 20 ps long ab-initio MD trajectory which only covers a
small subset of all possible conformations and makes it likely to leave
the data manifold. As a consequence, we observe an increase in the
rate of dissociation when increasing the simulation temperature, since
it effectively extends the space of accessible conformations per unit
simulation time.


<!-- doc_2a0fe3065ac8:p007:b002 | body_candidate | candidate_not_approved -->

Radius of gyration
The radius of gyration (ROG) is an important observable for deter-
mining the structural and dynamical behavior of polymers as it allows
to gain an estimate for structural compactness of proteins58 and is
experimentally accessible59. The timescales of structural changes are
often between tenths or even hundreds of nanoseconds60 which


## PDF第8页 · article


<!-- doc_2a0fe3065ac8:p008:b000 | body_candidate | candidate_not_approved -->

requires simulation durations at the same order of magnitude to
observe a converged distribution of the ROG. Thus, the MLFF must be
robust enough to yield stable dynamics for hundreds of nanoseconds
while being computationally efficient at the same time.
Here we showcase the potential of the proposed SO3KRATES model
for such applications by using it to calculate a converged distribution
of the ROG for Ac-Ala3-NHMe from 100 ns long MD simulations at
300 K (Fig. 5b). With a time step of 0.5 fs such a simulation requires
200M force evaluations. The SO3KRATES model enables us to perform
such simulations within 5 days on a single A100 GPU. By analyzing the
ROG distribution as a function of simulation time (different colors in
Fig. 5b) we find such timescales to be necessary for convergence. We
find characteristic peaks in the distribution, which correspond to the
folded and unfolded conformation, respectively. Details on the MD
simulation can be found in the “Methods” section.


<!-- doc_2a0fe3065ac8:p008:b001 | body_candidate | candidate_not_approved -->

Generalization to larger peptides
Generalization to larger structures and unknown conformations is an
inevitable requirement for scaling MLFFs to realistic simulations in
biochemistry. Here, we showcase that by only using 1k training points
of a small peptide (42 atoms), SO3KRATES can generalize to much larger
peptides (151 atoms) without the need of any additional training data.
Despite the locality of the model, we observe folding into a helical
structure, illustrating the extrapolation capabilities of the learned
representations to larger structures.
We use the same model as for the ROG experiment from section II
D. As already illustrated, the obtained model is able to perform long
and stable dynamics for the structure it has been trained on. To further
increase the complexity of the task, we use the model without any
modification to investigate the dynamics of Ala15, starting from the
extended structure (most left structure in Fig. 5c). Our analysis of
the end-to-end distance between the carbonyl carbon of the first
residue and the last residue (green spheres in Fig. 5c) reveals that the
peptide rapidly folds into the secondary, helical structure (most right
structure in Fig. 5c). A comparison to the end-to-end distance in
Ac-Ala3-NHMe (dashed horizontal line) reveals the generalization
capabilities of SO3KRATES towards conformational changes on length-
scales that go beyond the ones present in the training data (gray
dashed line in Fig. 5c).


<!-- doc_2a0fe3065ac8:p008:b002 | body_candidate | candidate_not_approved -->

Power spectra
Power spectra of the atom velocities are an important tool to relate MD
simulations to real world experimental data. They are calculated as the
Fourier transform of the velocity auto-correlation function for systems
ranging from small peptides up to host-guest systems and nanos-
tructures. To achieve a correct description for such systems, the model
must describe both covalent and non-covalent bonding correctly. For
the largest structure with 370 atoms, 5M MD steps with SO3KRATES takes
20 h simulation time ( ~15 ms per step).
We train an individual model for each structure in the MD22 data
set and compare it to the SGDML model (Table 3). A comparison of
training time to other neural network architectures is given in the
“Methods” section IV I. To that end, we decided to train the model on
two different sets of training data sizes: (A) On structure depended
sizes (600 to 8k) as reported in61, and (B) on structure independent
sizes of 1k training points per structure. Since some settings might
require accurate predictions when trained on a smaller number of
training data points, we chose to include setting (B) into our analysis.
The approximation accuracies achievable with SO3KRATES compare
favorably to the ones that have been observed with the SGDML
model35,61 (Table 3). Even for setting (B) the force errors on the test set
are below 1 kcal mol−1 Å−1. We use the SO3KRATES FF to run 1 ns long MD
simulations, from which we calculate the power spectra, enabling a
comparison to experimental data from IR spectroscopy. Although the
frequencies in these systems do not require such simulation lengths,


<!-- doc_2a0fe3065ac8:p008:b003 | body_candidate | candidate_not_approved -->

we chose them to illustrate computational feasibility as well as simu-
lation stability. We start by analyzing two supra-molecular structures in
form of a host-guest system and a small nanomaterial. The former play
an important role for a wide range of systems in chemistry and
biology26,62, whereas the latter offer promises for the design of mate-
rials with so far unprecedented properties63. Here, we investigate the
applicability of the SO3KRATES FF to such structures on the example of
the buckyball catcher and the double walled nanotube (Fig. 6a).
For both systems under investigation, one finds notable peaks for
C-C vibrations (500 cm−1 and 1500 cm−1), C-H bending ( ~900 cm−1) and
for high frequency C-H stretching ( ~3000 cm−1). Both systems exhibit
covalent and non-covalent interactions62,64, where e.g., van-der-Waals
interactions hold the inner tube within the outer one. Although small in
magnitude, we find the MLFF to yield a correct description for both
interaction classes, such that the largest degree of freedom for the
double walled nanotube corresponds to the rotation of the tubes w. r.
t. each other, in line with the findings from61.
For DHA, we further analyze the evolution of the power spectrum
with temperature and find non-trivial shifts in the spectrum hinting
towards the capability of the model to learn non-harmonic contribu-
tions of the PES (6b). As pointed out in65, FFs that only rely on (learn)
harmonic bond and angle approximations fail to predict changing
population or temperature shifts in the middle to high frequency
regime. To further showcase the anharmonicity of the spectra
obtained with SO3KRATES, we first identify the global minimum of DHA
(using the minima hopping results from section II G). For the found
conformation, we calculate harmonic frequencies as well as the zero
point energy (ZPE) from harmonic approximation. The ZPE is
12.979 eV, which corresponds to a temperature of roughly 930 K. We
find that our method yields stable dynamics, even though the simu-
lation temperature is almost twice as high as the one used for gen-
erating the training data (500 K). The emergence of non-trivial shifts
between the spectra from the NVE (blue curve) with the harmonic
frequencies (dashed red lines) illustrates the non-trivial anharmonicity
that our proposed method is able to model. Similar results are
obtained for Ac-Ala3-NHMe (Supplementary Fig. 2).


<!-- doc_2a0fe3065ac8:p008:b004 | body_candidate | candidate_not_approved -->

Potential energy surface topology
The accurate description of conformational changes remains one of the
hardest challenges in molecular biophysics. Every conformation is
associated with a local minimum on the PES, and the count of these
minima
increases
exponentially
with
system
size.
This
limits
the applicability of ab-initio methods or computationally expensive
MLFFs, since even the sampling of sub-regions of the PES involves the
calculation
of
thousands
to
millions
of
equilibrium
structures.
Here, we explore 10k minima for two small bio-molecules, which
requires
~30M FF evaluations per simulation. This analysis would
require more than a year with DFT and more than a month with previous
equivariant architectures, whereas we are able to perform it in ~2 days.
We employ the minima hopping algorithm46, which explores the
PES based on short MD simulations (escapes) that are followed by
structure relaxations. The MD temperature is determined dynamically,
based on the history of minima already found. In that way low energy
regions are explored and high energy (temperature) barriers can be
crossed as soon as no new minima are found. This necessitates a fast
MLFF, since each escape and structure relaxation process consists of
up to a few thousands of steps.At the same time, the adaptive nature of
the MD temperature, can result in temperatures larger than the
training temperature (Supplementary Fig. 9a) which requires stability
towards out-of-distribution geometries.
We start by exploring the PES of DHA and analyze the minima that
are visited during the optimization (Fig. 6c). We find many minima
close in energy that are associated with different foldings of the carbon
chain due to van-der-Waals interactions. This is in contrast to the
minimum energies found for other chainlike molecules such as


## PDF第9页 · article


<!-- doc_2a0fe3065ac8:p009:b000 | caption_candidate | candidate_not_approved -->

Table 3 | Performance on MD22


<!-- doc_2a0fe3065ac8:p009:b001 | body_candidate | hold -->

Ac-Ala3-NHMe
DHA
Stachyose
AT-AT
AT-AT-CG-CG
Buckyball catcher
Double walled
nanotube
# training points
6k
8k
8k
3k
2k
600
800


<!-- doc_2a0fe3065ac8:p009:b002 | body_candidate | hold -->

SGDML
Energy
Forces
0.39
0.79
1.29
0.75
4.00
0.68
0.72
0.69
1.42
0.70
1.17
0.68
4.00
0.52


<!-- doc_2a0fe3065ac8:p009:b003 | body_candidate | hold -->

SO3KRATES
Energy
Forces
0.337
0.244
0.379
0.242
0.442
0.435
0.178
0.216
0.345
0.332
0.381
0.237
0.993
0.727


<!-- doc_2a0fe3065ac8:p009:b004 | body_candidate | hold -->

# training points
1k
1k
1k
1k
1k
1k
1k


<!-- doc_2a0fe3065ac8:p009:b005 | body_candidate | hold -->

SO3KRATES
Energy
Forces
0.270
0.417
0.338
0.363
0.571
0.623
0.237
0.310
0.387
0.404
0.343
0.224
1.171
0.761


<!-- doc_2a0fe3065ac8:p009:b006 | body_candidate | candidate_not_approved -->

We report mean absolute errors (MAEs) for the recently introduced MD22 benchmark and compare it to the SGDML results. Additionally, we report results for a constant number of 1k training points.
Units for energy and forces are kcal mol−1 and 1 kcal mol−1 Å−1.


<!-- doc_2a0fe3065ac8:p009:b007 | caption_candidate | candidate_not_approved -->

Fig. 6 | Power spectra and potential energy surface exploration via minima
hopping. a Power spectra for the buckyball catcher (upper panel) and the double
walled nanotube (lower panel) computed as the Fourier transform of the velocity
auto-correlation function. For the nanotube, the structure is shown from the side
and from the front. b Power spectrum for DHA from anNVE at the zero point energy
(ZPE) (light blue) and 500 K (dark blue), as well as the frequencies from harmonic
approximation (red dashed lines). c Results of a minima search for DHA. We ran the
simulation until 10k minima had been visited, which corresponds to 20 M mole-
cular dynamics steps for the escape trials and to ~10 M PES evaluations for the
structure relaxations, afterwards. Next to it minima with the largest energy (top),
the lowest energy (bottom) and an example minimum with an intermediate energy
value (middle) are depicted. d Ramachandran density plots for the training


<!-- doc_2a0fe3065ac8:p009:b008 | body_candidate | candidate_not_approved -->

conformations (upper, blue) and of the visited minima during minima hopping
(lower, green) for two of the six backbone angles in Ac-Ala3-NHMe. Yellow dots
correspond to the actually visited minima. Parts of the visited minima have not
been in the training data, hinting towards the capability of the model to find minima
beyond the training data. e Ac-Ala3-NHMe structure with backbone angles as inset.
f Relative energies for four minima, which have been selected from the regions in
ψ −ϕ space visited most frequently during minima hopping (A–D in (d)). SO3KRATES
energies are compared to a DFT single point calculation and to the conformation
obtained from a full DFT relaxation starting from the minima obtained from
SO3KRATES. g Location in the Ramachandran plot of the minima obtained with
SO3KRATES and the relaxed DFT minima.


## PDF第10页 · article


<!-- doc_2a0fe3065ac8:p010:b000 | body_candidate | candidate_not_approved -->

Ac-Ala3-NHMe, where less local minima are found per energy unit
(Supplementary Fig. 11a). The largest observed energy difference
corresponds to 0.57 eV, where the minima with the largest potential
energy (top) and the lowest potential energy (bottom) as well as an
example structure from the intermediate energy regime (middle) are
shown in Fig. 6c). We find the observed geometries to be in line with
the expectation that higher energy configurations promote an
unfolding of the carbon chain.
Funnels are sets of local minima separated from other sets of local
minima by large energy barriers. The detection of folding funnels plays
an important role in protein folding and finding native states, which
determine the biological functioning and properties of proteins. The
combinatorial explosion of the number of minima configurations
makes funnel detection unfeasible with ab initio methods or compu-
tationally expensive MLFFs. We use the visited minima and the tran-
sition state energies that are estimated from the MD between
successive minima to create a so-called disconnectivity graph66. It
allows detect multiple funnels in the PES of DHA, which are separated
by energy barriers up to 3 eV (Supplementary Fig. 12).
Ac-Ala-NHMe is a popular example system for bio-molecular
simulations, as its conformational changes are primarily determined
by Ramachandran dihedral angles. These dihedral angles also play a
crucial role in representing important degrees of freedom in sig-
nificantly larger peptides or proteins67. Here, we go beyond this simple
example and use the minima hopping algorithm to explore 10k minima
of Ac-Ala3-NHMe and visualize their locations in a Ramachandran plot
(green in Fig. 6d) for twoselected backbone angles ϕ and ψ (Fig. 6e).By
investigating high-density minima regions and comparing them to the
training data (blue in 6d), we can show that SO3KRATES finds minima in
PES regions, which highlights the capability of the model to extra-
polate beyond known conformations. Extrapolation to unknown parts
of the PES is inevitable for the application of MLFFs in bio-molecular
simulations, since the computational cost of DFT only allows to sample
sub-regions of the PES for increasingly large structures.
To confirm the physical validity of the found minima, we select
one equilibrium geometry from each of the four highest density
regions in the Ramachandran plots (A–D in Fig. 6d). A comparison of
the corresponding energies predicted by SO3KRATES with DFT single
point calculations (Fig. 6f) shows excellent agreement with a mean
deviation of 3.45 meV for this set of four points. Remarkably, the
minimum in the unsampled region of the PES (gray box in Fig. 6d)
only deviates by a mere 0.7 meV in energy. We further compare the
SO3KRATES relaxed structure to structures obtained from a DFT
relaxation, initiated from the same starting points. For minima A and B,
we again find excellent agreement with an energy error of 2.38 meV
and 3.57 meV, respectively. The extrapolated minima D shows a
slightly increased deviation (41.84 meV), which aligns with our expec-
tation that the model performs optimally within the training data
regime. Further, minima A, B, and D show good agreement with the
backbone angles obtained from DFT relaxations (Fig. 6g).
For minimum C, we find the largest energy deviation w. r. t. both,
DFT single point calculation and DFT relaxation. When comparing the
relaxed structures, we observe a rotation of 180∘for one methyl group,
the addition of a hydrogen bond and a stronger steric strain in the
SO3KRATES prediction. These deviations coincide with a relatively large
distance in the ϕ-ψ plane (Fig. 6g). To investigate the extend of mini-
mum 3, we have generated random perturbations of the equilibrium
geometry from which additional relaxation runs have been initiated.
All optimizations returned into the original minimum (Supplementary
Fig. 11b), confirming that it is not an artifact due to a non-smooth or
noisy PES representation.


<!-- doc_2a0fe3065ac8:p010:b001 | body_candidate | candidate_not_approved -->

Discussion
Long-timescale MD simulations are essential to reveal converged
dynamic and thermodynamic observables of molecular systems60,68–71.


<!-- doc_2a0fe3065ac8:p010:b002 | body_candidate | candidate_not_approved -->

Despite achieving low test errors, many state-of-the-art MLFFs exhibit
unpredictable behavior caused by the accumulation of unphysical
contributions to the output, making it extremely difficult or even
impossible to reach extended timescales32. This prevents the extrac-
tion of physically faithful observables at scale. Ongoing research aims
at improving stability by incorporating physically meaningful induc-
tive biases via various kinds of symmetry constraints8,11,17,36,37,72,73, but
the large computational cost of current solutions mitigates many
practical advantages.
We overcome the challenging trade-off between stability and
computational cost by combining two concepts—a Euclidean self-
attention mechanism and the EV as efficient representation for mole-
cular geometry—within the equivariant transformer architecture
SO3KRATES. The exceptional performance of our approach is due to the
decoupling of invariant and equivariant information, which enables a
substantial reduction in computational complexity compared to other
equivariant models.
Our architecture strategically emphasizes the importance of the
more significant invariant features over equivariant ones, resulting in a
more efficient allocation of computational resources. While equivar-
iant features carry important directional information, the core of ML
inference lies in the invariant features. Only invariant features can be
subjected to powerful non-linear transformations within the archi-
tecture, while equivariant features essentially have to be passed-
through to the output in order to be preserved. In our implementation,
the computationally cheap invariant parts (l = 0) of the model are
allowed to use significantly more parameters than the costly equivar-
iant ones (l > 0). Despite this heavy parameter reduction of the
equivariant components, desirable properties associated with equiv-
ariant models, such as high data efficiency, reliable MD stability, and
temperature extrapolation, could still be preserved.
In the context of MD simulations, we found that the equivariant
network (SO3KRATES with lmax>0) gives smaller force error distributions
than its invariant counterpart (SO3KRATES with lmax = 0). This effect,
however, is only visible when the force error is investigated on a per-
structure and not on the per-atom level. This observation indicates
that the invariant network over-fits to certain structures. We also found
the equivariant model to remain stable across a large range of tem-
peratures, whereas the stability of the invariant model quickly
decreases with increasing temperature. Since higher temperatures
increase the probability of out-of-distribution geometries, this may
hint towards a better extrapolation behavior of the equivariant model.
Applying the SO3KRATES architecture to different structures from
the MD22 benchmark, including peptides (Ac-Ala3-NHMe, DHA) and
supra-molecular structures (AT-AT, buckyball catcher, double walled
nanotube), yields stable molecular dynamics (MD) simulations with
remarkable timescales on the order of tens of nanoseconds per day.
This enables the computation of experimentally relevant observables,
including power spectra and converged distributions for the radius of
gyration for small peptides. We have also shown, that SO3KRATES reli-
ably reveals conformational changes in small bio-molecules on the
example of DHA and Ac-Ala3-NHMe. To that end, SO3KRATES is able to
predict physically valid minima conformations that have not been part
of the training data. The representative nature of Ac-Ala3-NHMe holds
the potential that a similar behavior can be obtained for much larger
peptides and proteins. The limited availability of ab-initio data for
structures at this scale, makes extrapolation to unknown parts of the
PES a crucial ingredient on the way to large scale bio-molecular
modeling.
In a recent line of work, methods have been proposed that aim to
reduce the computational complexity of SO(3) convolutions74,75. They
serve as a drop-in replacement for full SO(3) convolutions whereas the
method presented here allows to fully avoid expensive SO(3) con-
volutions within the message passing paradigm. This result as well as
ours demonstrates that the optimization of equivariant interaction is


## PDF第11页 · article


<!-- doc_2a0fe3065ac8:p011:b000 | body_candidate | candidate_not_approved -->

an active research field that has not yet fully matured, potentially
offering further paths for improvement.
While our development makes stable extended simulation time-
scales accessible using modern MLFF modeling paradigms, future
work remains to be done in order to bring the applicability of MLFFs
even closer to that of conventional classical FFs. Various encouraging
avenues in that direction are currently emerging: In the current design,
the EV are only defined in terms of two-body interactions. Recent
results suggest that accuracy can be further improved by incorporat-
ing atomic cluster expansions into the MP step52,76–78. At the same time,
this may help reduce the number of MP steps which in turn decreases
the computational complexity of the model.
Another yet open discussion is the appropriate treatment of global
effects.
Promising
steps
have
been
taken
by
using
low-rank
approximations24,79, trainable Ewald summation80 or by learning long-
range corrections in a physically inspired way17,24,81–87. Approaches of the
latter type are of particular importance when extrapolation to larger
systems is required. Although equivariant models can improve the
extrapolation capabilities for local interactions, this does not hold for
interactions that go beyond the length scales present in the training
data or beyond the effective cutoff of the model. Since the aforemen-
tioned methods rely on local properties such as partial charges17,24,83,84,
electronegativities85 or Hirshfeld volumes81,82 they can be seamlessly
integrated into our method by learning a corresponding local
descriptor in the invariant feature branch of the SO3KRATES architecture.
Future work will, therefore, focus on the incorporation of many-
body expansions, global effects, and long-range interactions into the
EV formalism and aim to further increase computational efficiency to
ultimately bridge MD timescales at high accuracy.


<!-- doc_2a0fe3065ac8:p011:b001 | body_candidate | candidate_not_approved -->

Methods
Features and Euclidean variables (EV)
Per-atom feature representations are initialized based on the atomic
number zi using an embedding function


<!-- doc_2a0fe3065ac8:p011:b002 | body_candidate | candidate_not_approved -->

f i = f embðziÞ,
ð10Þ


<!-- doc_2a0fe3065ac8:p011:b003 | body_candidate | candidate_not_approved -->

which maps the atomic number into the F dimensional feature
space f emb : N + 7!RF.
For a given degree l and order m, the EV are defined as


<!-- doc_2a0fe3065ac8:p011:b005 | body_candidate | candidate_not_approved -->

X


<!-- doc_2a0fe3065ac8:p011:b004 | body_candidate | candidate_not_approved -->

xilm =
1
hN i


<!-- doc_2a0fe3065ac8:p011:b006 | body_candidate | hold -->

j2N ðiÞ
ϕrcutðrijÞ  Y l
mð^rijÞ,
ð11Þ


<!-- doc_2a0fe3065ac8:p011:b007 | body_candidate | candidate_not_approved -->

where the output of Y l
mð^rijÞ is modulated with a distance dependent
cutoff function which ensures a smooth PES when atoms leave or enter
the cutoff sphere. Alternatively, the EV can be initialized with all zeros,
such that they are “initialized" in the first attention update (16). The
aggregation is re-scaled by the average number of neighbors over the
whole training data set hN i, which helps stabilize network training. By
collecting all degrees and orders up to lmax within one vector


<!-- doc_2a0fe3065ac8:p011:b009 | body_candidate | candidate_not_approved -->

h
i
,
ð12Þ


<!-- doc_2a0fe3065ac8:p011:b008 | body_candidate | hold -->

xi = xi00,xi11, . . . ,xilmaxlmax


<!-- doc_2a0fe3065ac8:p011:b010 | body_candidate | candidate_not_approved -->

one obtains an equivariant per-atom representation of dimension
ðlmax + 1Þ2 which transforms according to the corresponding Wigner-D
matrices.


<!-- doc_2a0fe3065ac8:p011:b011 | body_candidate | candidate_not_approved -->

SO(3) Convolution Invariants
The convolution output for degree L and order M on the difference
vector xij= xj −xi can be written as


<!-- doc_2a0fe3065ac8:p011:b012 | body_candidate | candidate_not_approved -->

xLM
ij
=
X


<!-- doc_2a0fe3065ac8:p011:b013 | body_candidate | hold -->

l1l2m1m2
Cm1m2M
l1l2L
xl1m1
ij
xl2m2
ij
ð13Þ


<!-- doc_2a0fe3065ac8:p011:b014 | body_candidate | candidate_not_approved -->

where Cm1m2M
l1l2L
are the Clebsch-Gordan coefficients. Considering the
projection on the zeroth degree L = M = 0


<!-- doc_2a0fe3065ac8:p011:b015 | body_candidate | candidate_not_approved -->

x00
ij =
X


<!-- doc_2a0fe3065ac8:p011:b017 | body_candidate | candidate_not_approved -->

X


<!-- doc_2a0fe3065ac8:p011:b018 | body_candidate | hold -->

m1
Cm1m10
l1l10
xl1m1
ij
xl1m1
ij
|fflfflfflfflfflfflfflfflfflfflfflfflfflfflfflfflfflfflffl{zfflfflfflfflfflfflfflfflfflfflfflfflfflfflfflfflfflfflffl}


<!-- doc_2a0fe3065ac8:p011:b020 | body_candidate | candidate_not_approved -->

,
ð14Þ


<!-- doc_2a0fe3065ac8:p011:b016 | body_candidate | candidate_not_approved -->

l1


<!-- doc_2a0fe3065ac8:p011:b019 | body_candidate | hold -->

Llmax
l = 0 xij,l!0


<!-- doc_2a0fe3065ac8:p011:b021 | body_candidate | candidate_not_approved -->

one can make use of the fact that Cm1m2M
l1l2L
is valid for ∣l1 −l2∣≤L ≤l1 + l2
and M = m1+ m2, which corresponds to having nonzero values along
the diagonal only (Fig. 2). Thus, evaluating Llmax
l = 0xij,l!0 requires to take
per-degree traces of length (2l + 1) and can be computed efficiently
in Oðl2
maxÞ.


<!-- doc_2a0fe3065ac8:p011:b022 | body_candidate | candidate_not_approved -->

Euclidean transformer block (ECTBLOCK) and Euclidean
self-attention
Given input features, EV and pairwise distance vectors the Euclidean
attention block returns attended features and EV as


<!-- doc_2a0fe3065ac8:p011:b023 | body_candidate | candidate_not_approved -->

f ATT
i
= f i +
X


<!-- doc_2a0fe3065ac8:p011:b024 | body_candidate | hold -->

j2N ðiÞ
ϕrcutðrijÞ  αij  f j ,
ð15Þ


<!-- doc_2a0fe3065ac8:p011:b025 | body_candidate | candidate_not_approved -->

and


<!-- doc_2a0fe3065ac8:p011:b026 | body_candidate | candidate_not_approved -->

xATT
ilm = xilm +
X


<!-- doc_2a0fe3065ac8:p011:b027 | body_candidate | hold -->

j2N ðiÞ
ϕrcutðrijÞ  αijl  Y m
l ð^rijÞ,
ð16Þ


<!-- doc_2a0fe3065ac8:p011:b028 | body_candidate | candidate_not_approved -->

with a cosine cutoff function


<!-- doc_2a0fe3065ac8:p011:b030 | body_candidate | hold -->



+ 1


,
ð17Þ


<!-- doc_2a0fe3065ac8:p011:b029 | body_candidate | candidate_not_approved -->

ϕrcutðrijÞ = 1
2
cos πrij
rcut


<!-- doc_2a0fe3065ac8:p011:b031 | body_candidate | candidate_not_approved -->

which guarantees that pairwise interactions (attention coefficients)
smoothly decay to zero when atoms enter or leave the cutoff radius
rcut. Eqs. (15) and Eq. (16) from above involve attention coefficients
which are constructed from an equivariant attention operation (next
paragraphs).
Attention coefficients are calculated as


<!-- doc_2a0fe3065ac8:p011:b032 | body_candidate | hold -->

αij = α f i,f j,g1,...KðrijÞ,lmax
l = 0xij,l!0


,
ð18Þ


<!-- doc_2a0fe3065ac8:p011:b033 | body_candidate | hold -->

where xij  xj  xi 2 Rðlmax + 1Þ2
is a relative, higher order geometric
shift between neighborhoods. The function Llmax
l = 0xij,l!0 contracts
each degree in xij to the zeroth degree which results in lmax + 1 invariant
scalars (Eq. (14)). The function g expands interatomic distances in K
radial basis functions (RBFs)


<!-- doc_2a0fe3065ac8:p011:b034 | body_candidate | hold -->

gkðrijÞ = exp γðexpðrijÞ  μkÞ2


,
ð19Þ


<!-- doc_2a0fe3065ac8:p011:b035 | body_candidate | candidate_not_approved -->

where μk is the center of the k-th basis function and γ is a function of K
and rcut


<!-- doc_2a0fe3065ac8:p011:b036 | body_candidate | candidate_not_approved -->

17.
Based on the output of the contraction function and the RBFs we
construct an F-dimensional filter vector as


<!-- doc_2a0fe3065ac8:p011:b037 | body_candidate | hold -->

w = MLP½F=4,FðuÞ + MLP½F,FðgÞ,
ð20Þ


<!-- doc_2a0fe3065ac8:p011:b038 | body_candidate | hold -->

where MLP½F1,...,FL denotes a multi layer perceptron network with L
layers, layer dimension Fi and SILU non-linearity. The first MLP acting on
u has a reduced dimension in the first hidden layer (since the
dimension of u itself is only lmax + 1).
Attention coefficients are then calculated using dot-product
attention as


<!-- doc_2a0fe3065ac8:p011:b039 | body_candidate | hold -->

αij =
1ffiffiffi
F
p
qT
i ðwij  kjÞ,
ð21Þ


## PDF第12页 · article


<!-- doc_2a0fe3065ac8:p012:b020 | caption_candidate | candidate_not_approved -->

Fig. 7 | Potential instabilities that can occur in a molecular dynamics (MD) simulation using machine learning force fields. a Illustration of an “explosion" during an
MD simulation. b Illustration of a temporarily limited instability (here the breaking of a covalent bond). The point of time of the instability is marked via a red cross.


<!-- doc_2a0fe3065ac8:p012:b000 | body_candidate | candidate_not_approved -->

where ⊙denotes the entry-wise product and qi= Qfj and kj= Kfj with
K 2 RF × F and Q 2 RF × F are trainable key and query matrices. The
attention update of the features (Eq. (15)) is performed for h heads in
parallel. The features fi of dimension F are split into h feature heads f h
i
of dimension (h, F/h). From each feature head, one attention
coefficient αh
ij is calculated following Eq. (18) where qi, kj and wij are
all of dimension F/h. For each head, the attended features are then
calculated from Eq. (15) with fi replaced by the corresponding head f h
i .
Afterwards, the heads are stacked to form again a feature vector of
dimension fi. Multi-head attention allows the model to focus on
different sub-spaces in the feature representation, e.g., information
about distances, angles or atomic types44.


<!-- doc_2a0fe3065ac8:p012:b001 | body_candidate | candidate_not_approved -->

Interaction Block
An interaction block (IBLOCK) aims to interchange per-atom infor-
mation between the invariant and the geometric variables. Refine-
ments for invariant features and equivariant EV are calculated as


<!-- doc_2a0fe3065ac8:p012:b002 | body_candidate | hold -->

df i,dxi = IBLOCK f ATT
i
,lmax
l = 0x att
i,l!0



,
ð22Þ


<!-- doc_2a0fe3065ac8:p012:b003 | body_candidate | candidate_not_approved -->

More specifically, the refinements are calculated as


<!-- doc_2a0fe3065ac8:p012:b004 | body_candidate | candidate_not_approved -->

df i = a
ð23Þ


<!-- doc_2a0fe3065ac8:p012:b005 | body_candidate | candidate_not_approved -->

and


<!-- doc_2a0fe3065ac8:p012:b006 | body_candidate | candidate_not_approved -->

dxilm = blxATT
ilm ,
ð24Þ


<!-- doc_2a0fe3065ac8:p012:b007 | body_candidate | candidate_not_approved -->

where a 2 RF and one bl 2 R for each degree l. They are calculated
from a singled layered MLP as


<!-- doc_2a0fe3065ac8:p012:b008 | body_candidate | hold -->

a, b = MLP½f + lmax + 1 f ATT
i
,lmax
l = 0x att
i,l!0


ð25Þ


<!-- doc_2a0fe3065ac8:p012:b009 | body_candidate | hold -->

such that a and b = ½b0, .. . ,blmax contain mixed information about both
fi and xi. Updates are then calculated as


<!-- doc_2a0fe3065ac8:p012:b010 | body_candidate | hold -->

f ½t + 1
i
= f ATT
i
+ df i,
ð26Þ


<!-- doc_2a0fe3065ac8:p012:b011 | body_candidate | hold -->

x½t + 1
i
= xATT
i
+ dxi,
ð27Þ


<!-- doc_2a0fe3065ac8:p012:b012 | body_candidate | candidate_not_approved -->

which builds the relation to the initially stated update equations of the


<!-- doc_2a0fe3065ac8:p012:b013 | body_candidate | candidate_not_approved -->

ECTBLOCK and concludes the architecture description.


<!-- doc_2a0fe3065ac8:p012:b014 | body_candidate | candidate_not_approved -->

MD stability
We define an MD simulation to be stable when (A) there is no non-
physical dissociation of the system, and (B) each bond length follows a
reasonable distribution over time. We refer to failure mode (A) when
there is a divergence in the predicted velocities resulting in instanta-
neous dissociation of all or some atoms in the molecule which corre-
sponds to non-physical behavior (Fig. 7a). In contrast, a physically
meaningful dissociation happens on reasonable time and kinetic
energy scales. A decomposition of (parts of) the molecule can be
detected by a strong peak in MD temperature, which is usually a few


<!-- doc_2a0fe3065ac8:p012:b015 | body_candidate | candidate_not_approved -->

orders of magnitude larger than the target temperature. We assume a
bond length to be distributed reasonably, when it does not differ by
more than 50 % from the equilibrium bond distance at any point of the
simulation. Criteria (A) has e.g., been used in32 to determine the MD
stability of different MLFFs. However, in certain cases analyzing MD
temperature can be an insufficient condition to detect unstable
behavior, e.g., when single bonds dissociate slowly over time or take on
non-physical values over a temporarily limited interval (Fig. 7b). Such a
behavior, however, is easily identified using criteria (B).
A stability coefficient cs ∈[0, 1] is then calculated as


<!-- doc_2a0fe3065ac8:p012:b016 | body_candidate | candidate_not_approved -->

cs = ns
ntot
,
ð28Þ


<!-- doc_2a0fe3065ac8:p012:b017 | body_candidate | candidate_not_approved -->

where ns is the number of MD steps until an instability occurs and ntot is
the maximal number of MD steps. When no instability is observed in
the simulations we set ns= ntot.


<!-- doc_2a0fe3065ac8:p012:b018 | body_candidate | candidate_not_approved -->

MD Simulations
For the MD simulation of Li3PO4 we chose the first conformation in the
quenched state as initial starting point. We then run the simulation for
50 ps with a time step of 2 fs using a Nose-Hoover thermostat at 600 K.
For MD simulations with molecules from the MD22 data set we first
chose a structure which has not been part of the training data. It is then
relaxed using the LBFGS optimizer until the maximal force norm per
atom is smaller than 10−4 eVÅ−1. The relaxed structure serves as starting
point for the MD simulation. For the comparison of invariant and
equivariant model, we run three MD simulations per molecule from
three different initial conformations with a time step of 0.5 fs and a
total time of 300 ps using the Velocity Verlet algorithm without ther-
mostat. For the radius of gyration and Ala15 experiments we per-
formed simulations with 0.5 fs time step at a temperature T = 300 K
with the system coupled to a heat bath via a Langevin thermostat88 with
a friction coefficient of γ = 10−3. For the calculation of the spectra, we
ran MD simulations with a time step of 0.2 fs following61 and a total
time of 1 ns for the buckyball catcher and the nanotube and 200 ps for
the MD of DHA at the zero point energy. Temperatures vary between
molecules and are reported in the main body of the text. Again only the
Velocity Verlet without thermostat is used. We show in the Supple-
mentary information, that the performed simulations are energy
conserving and reach temperature equilibrium. When using the Velo-
city Verlet algorithm, initial velocities are drawn from a Maxwell
Boltzmann distribution with a temperature twice as large as the MD
target temperature. For the MD stability experiments on the MD17
molecules, we follow32 and run simulations with a Nose-Hoover ther-
mostat at 500 K and a time step of 0.5 fs for 300 ps.


<!-- doc_2a0fe3065ac8:p012:b019 | body_candidate | candidate_not_approved -->

Minima hopping algorithm
For the minima hopping experiments we use the models that have
been trained on the MD22 data set with 1k training samples. Each
escape run corresponds to a 1 ps MD simulation with a time step of
0.5 fs using the Velocity Verlet algorithm. The following structure
relaxation is performed using the LBFGS optimizer until the maximal
norm per atomic force vector is smaller than 10−4 eVÅ−1, which took


## PDF第13页 · article


<!-- doc_2a0fe3065ac8:p013:b000 | body_candidate | candidate_not_approved -->

around 1k optimizer steps on average. The initial velocities are drawn
from the Maxwell-Boltzmann distribution at temperature T0, which are
re-scaled afterwards such that the systems temperature matches T0
exactly. Since the structure is in a (local) minima at initialization, the
equipartition principle will result in an MD which has temperature T0/2
on average. After the MD escape run the newly proposed minima is
compared to the current minima as well as to all the minima that have
been visited before (history). Minima are compared based on their
RMSD. To remove translations, we compare the coordinates relative to
the center of mass. Also, since structures might differ by a global
rotation only, we minimize the RMSD over SO(3), following the algo-
rithm described in section 7.1.9 Rotations (p. 246–250) in89. If
RMSD≤10−1 between two minima, they are considered to be identical. If
the newly proposed minima is not the current minima (i.e., it is either
completely new or in the history), the new minima is accepted if the
energy difference is below a certain threshold Ediff.
For the initial temperature we chose T0 = 1000 K and for Ediff = 2
eV. Both quantities are dynamically adjusted during runtime, where we
stick to the default parameters46. The development of T0 along the
number of performed escape runs shows initial temperatures ranging
from ~300 K up to ~1300 K (Supplementary Fig. 9b). To estimate the
transition states for the connectivity graph, the largest potential
energy observed between two connected minima is taken for its
energy (Supplementary Fig. 9b).


<!-- doc_2a0fe3065ac8:p013:b001 | body_candidate | candidate_not_approved -->

Network and training
All SO3KRATES models use a feature dimension of F = 132, h = 4 heads in
the invariant MP update and rcut = 5 Å. The number of MP updates and
the degrees in the EV vary between experiments. For the comparison
of invariant and equivariant model we use degrees l = {0} and
l = {0, 1, 2, 3}, T = 3 and EV initialization following Eq. (11). The invariant
degree is explicitly included, in order to exclude the possibility that
stability issues might come from the inclusion of degree l = 0. The
number of network parameters of the invariant model is 386k and of
the equivariant model is 311k, such that the better stability is not be
related to a larger parameter capacity but truly to the degree of geo-
metric information. Due to the use of as many heads as degrees in the
MP update for the EV, increasing the number of degrees results in a
slightly smaller parameter number for the equivariant model. Per
molecule 10,500 conformations are drawn of which 500 are used for
validation. For the invariant and equivariant model, two models are
trained on training data sets which are drawn with different random
seeds. The model for Li4PO3 uses T = 2, l = {1, 2, 3} and initializes the EV
to all zeros. For training, 11k samples are drawn randomly from the full
data set of which 1k are used for validation, following53.
All other models use degrees l = {1, 2, 3} in the EV, T = 3 and initi-
alize the EV according to Eq. (11). For the MD17 stability experiments,
10,000 conformations are randomly selected of which 9500 are used
for training and 500 for validation. For the MD22 benchmark a varying
number of training samples plus 500 validation samples or 1000
training samples plus 500 validation samples are drawn randomly. The
models trained on 1000 samples are used for the calculation of the
spectra, for the minima hopping experiments and for the radius of
gyration analysis.
All models are trained on a combined loss of energy and forces


<!-- doc_2a0fe3065ac8:p013:b003 | body_candidate | candidate_not_approved -->

X
n


<!-- doc_2a0fe3065ac8:p013:b005 | body_candidate | candidate_not_approved -->

X


<!-- doc_2a0fe3065ac8:p013:b002 | body_candidate | hold -->

L = ð1  βÞ  ðE  ~EÞ
2 + β
3N


<!-- doc_2a0fe3065ac8:p013:b006 | body_candidate | hold -->

i2ðx,y,zÞ
ðFi
k  ~F
i
kÞ
2
,
ð29Þ


<!-- doc_2a0fe3065ac8:p013:b004 | body_candidate | candidate_not_approved -->

k = 1


<!-- doc_2a0fe3065ac8:p013:b007 | body_candidate | candidate_not_approved -->

where ~E and ~F are the ground truth and E and F are the predictions of
the model. We use the ADAM90 optimizer with an initial learning rate
(LR) of η = 10−3 and a trade-off parameter of β = 0.99. The LR is
decreased by a factor of 0.7 every 100k training steps using
exponential LR decay. Training is stopped after 1M steps. The batch
sizes Bs for training depends on the number of training points ntrain,


<!-- doc_2a0fe3065ac8:p013:b008 | body_candidate | candidate_not_approved -->

where we use Bs = 1 if ntrain≤1000 and Bs = 10 if ntrain≥1000. All
presented models can be trained in less than 12 h on a single NVIDIA
A100 GPU.


<!-- doc_2a0fe3065ac8:p013:b009 | body_candidate | candidate_not_approved -->

Training step time
The total training time can strongly vary depending on selection of
hyperparameters such as batch size or the number of epochs until
convergence of the loss, which itself depends on the number of data
points, the learning rate and the optimizer that is used. To make a
comparison as fair as possible it thus makes sense to report the time
per gradient update when comparing MLFF models.
In ref. 91, the training time consumption has been compared for
different state-of-the-art models, where e.g., PAINN37 takes ~10 ms,
VISNET91 takes ~50 ms and NEQUIP36 or ALLEGRO53 take
~200 ms for
Chignolin (166 atoms). When training on Chignolin we achieve a
training time consumption of
~8 ms measured on an A100GPU.
The training times reported in91 are measured on a V100 GPU, which
is a factor 1.6–3.4 slower than an A100, depending on the data
modality and architecture. Thus, our runtime comparison has an
uncertainty of the same factor, but can illustrate an order of mag-
nitude faster training step speed compared to models such as NEQUIP
or ALLEGRO.
The gradient step time depends on the inference speed of the
model as well as on the number of parameters in the model. As already
shown SO3KRATES outperforms other equivariant models that are
competitive in stability and accuracy in the terms of inference speed.
Further, SO3KRATES has only 311 k parameters which is lightweight
compared to other equivariant models as ALLEGRO or NEQUIP. Thus, our
measured runtimes for training are also in line with our expectation
from theoretical considerations.


<!-- doc_2a0fe3065ac8:p013:b010 | body_candidate | candidate_not_approved -->

Reporting summary
Further information on research design is available in the Nature
Portfolio Reporting Summary linked to this article.


<!-- doc_2a0fe3065ac8:p013:b011 | body_candidate | candidate_not_approved -->

Code availability
The code for SO3KRATES is available at https://doi.org/10.5281/zenodo.
1147365392, which contains interfaces for model training and running
MD simulations on GPU.


<!-- doc_2a0fe3065ac8:p013:b012 | body_candidate | candidate_not_approved -->

Data availability
MD17 data for stability experiments and MD22 data are freely available
from http://sgdml.org/#datasets. The Li3PO4 data can be downloaded
from
https://archive.materialscloud.org/record/2022.128
and
the
Chignolin data can be found at https://github.com/microsoft/AI2BMD/
tree/ViSNet/chignolin_data. Source data are provided in this paper.


<!-- doc_2a0fe3065ac8:p013:b013 | references_candidate | hold -->

References
1.
Tuckerman, M. E. Ab initio molecular dynamics: basic concepts,
current trends and novel applications. J. Phys. Condens. Matter 14,
R1297 (2002).
2.
Behler, J. & Parrinello, M. Generalized neural-network representa-
tion of high-dimensional potential-energy surfaces. Phys. Rev. Lett.
98, 146401 (2007).
3.
Bartók, A. P., Payne, M. C., Kondor, R. & Csányi, G. Gaussian
approximation potentials: the accuracy of quantum mechanics,
without the electrons. Phys. Rev. Lett. 104, 136403 (2010).
4.
Behler, J. Atom-centered symmetry functions for constructing high-
dimensional neural network potentials. J. Chem. Phys. 134,
074106 (2011).
5.
Rupp, M., Tkatchenko, A., Müller, K.-R. & Von Lilienfeld, O. A. Fast
and accurate modeling of molecular atomization energies with
machine learning. Phys. Rev. Lett. 108, 058301 (2012).
6.
Bartók, A. P., Kondor, R. & Csányi, G. On representing chemical
environments. Phys. Rev. B 87, 184115 (2013).


## PDF第14页 · article


<!-- doc_2a0fe3065ac8:p014:b000 | references_candidate | hold -->

7.
Li, Z., Kermode, J. R. & De Vita, A. Molecular dynamics with on-the-
fly machine learning of quantum-mechanical forces. Phys. Rev. Lett.
114, 096405 (2015).
8.
Chmiela, S. et al. Machine learning of accurate energy-conserving
molecular force fields. Sci. Adv. 3, e1603015 (2017).
9.
Schütt, K. T., Arbabzadah, F., Chmiela, S., Müller, K.-R. & Tkatch-
enko, A. Quantum-chemical insights from deep tensor neural net-
works. Nat. Commun. 8, 13890 (2017).
10.
Gastegger, M., Behler, J. & Marquetand, P. Machine learning
molecular dynamics for the simulation of infrared spectra. Chem.
Sci. 8, 6924–6935 (2017).
11.
Chmiela, S., Sauceda, H. E., Müller, K.-R. & Tkatchenko, A. Towards
exact molecular dynamics simulations with machine-learned force
fields. Nat. Commun. 9, 3887 (2018).
12.
Schütt, K. T., Sauceda, H. E., Kindermans, P.-J., Tkatchenko, A. &
Müller, K.-R. SchNet – a deep learning architecture for molecules
and materials. J. Chem. Phys. 148, 241722 (2018).
13.
Smith, J. S., Isayev, O. & Roitberg, A. E. ANI-1: an extensible neural
network potential with DFT accuracy at force field computational
cost. Chem. Sci. 8, 3192–3203 (2017).
14.
Lubbers, N., Smith, J. S. & Barros, K. Hierarchical modeling of
molecular energies using a deep neural network. J. Chem. Phys.
148, 241715 (2018).
15.
Stöhr, M., Sandonas, L. M. & Tkatchenko, A. Accurate many-body
repulsive potentials for density-functional tight-binding from deep
tensor neural networks. J. Phys. Chem. Lett. 11, 6835–6843 (2020).
16.
Faber, F. A., Christensen, A. S., Huang, B. & von Lilienfeld, O. A.
Alchemical and structural distribution based representation for
universal quantum machine learning. J. Chem. Phys. 148,
241717 (2018).
17.
Unke, O. T. & Meuwly, M. PhysNet: a neural network for predicting
energies, forces, dipole moments, and partial charges. J. Chem.
Theory Comput. 15, 3678–3693 (2019).
18.
Christensen, A. S., Bratholm, L. A., Faber, F. A. & Anatole von
Lilienfeld, O. FCHL revisited: faster and more accurate quantum
machine learning. J. Chem. Phys. 152, 044107 (2020).
19.
Zhang, Y., Hu, C. & Jiang, B. Embedded atom neural network
potentials: efficient and accurate machine learning with a physi-
cally inspired representation. J. Phys. Chem. Lett. 10,
4962–4967 (2019).
20. Käser, S., Unke, O. & Meuwly, M. Reactive dynamics and spectro-
scopy of hydrogen transfer from neural network-based reactive
potential energy surfaces. N. J. Phys. 22, 55002 (2020).
21.
Noé, F., Tkatchenko, A., Müller, K.-R. & Clementi, C. Machine
learning for molecular simulation. Annu. Rev. Phys. Chem. 71,
361–390 (2020).
22. von Lilienfeld, O. A., Müller, K.-R. & Tkatchenko, A. Exploring che-
mical compound space with quantum-based machine learning.
Nat. Rev. Chem. 4, 347–358 (2020).
23. Unke, O. T. et al. Machine learning force fields. Chem. Rev. 121,
10142–10186 (2021).
24. Unke, O. T. et al. SpookyNet: learning force fields with electronic
degrees of freedom and nonlocal effects. Nat. Commun. 12,
7273 (2021).
25. Keith, J. A. et al. Combining machine learning and computational
chemistry for predictive insights into chemical systems. Chem. Rev.
121, 9816–9872 (2021).
26. Unke, O. T. et al. Biomolecular dynamics with machine-learned
quantum-mechanical force fields trained on diverse chemical
fragments. Sci. Adv. 10, eadn4397 (2024).
27.
Sauceda, H. E. et al. Bigdml-towards accurate quantum machine
learning force fields for materials. Nat. Commun. 13, 3733 (2022).
28. Smith, J. S. et al. The ani-1ccx and ani-1x data sets, coupled-cluster
and density functional theory properties for molecules. Sci. Data 7,
1–10 (2020).


<!-- doc_2a0fe3065ac8:p014:b001 | references_candidate | hold -->

29. Hoja, J. et al. Qm7-x, a comprehensive dataset of quantum-
mechanical properties spanning the chemical space of small
organic molecules. Sci. Data 8, 1–11 (2021).
30. Miksch, A. M., Morawietz, T., Kästner, J., Urban, A. & Artrith, N.
Strategies for the construction of machine-learning potentials for
accurate and efficient atomic-scale simulations. Mach. Learn. Sci.
Technol. 2, 031001 (2021).
31.
Stocker, S., Gasteiger, J., Becker, F., Günnemann, S. & Margraf, J. T.
How robust are moderngraphneural networkpotentials in long and
hot molecular dynamics simulations? Mach. Learn. Sci. Technol. 3,
045010 (2022).
32. Fu, X. et al. Forces are not enough: benchmark and critical
evaluation for machine learning force fields with molecular
simulations. In Transactions on Machine Learning Research
(TMLR, 2022).
33. Wang, Z. et al. Improving machine learning force fields for mole-
cular dynamics simulations with fine-grained force metrics. J.
Chem. Phys. 159, 035101 (2023).
34. Gilmer, J., Schoenholz, S. S., Riley, P. F., Vinyals, O. & Dahl, G. E.
Neural message passing for quantum chemistry. In International
Conference on Machine Learning 70, 1263–1272 (PMLR, 2017).
35. Chmiela, S., Sauceda, H. E., Poltavsky, I., Müller, K.-R. & Tkatchenko,
A. sgdml: constructing accurate and data efficient molecular force
fields using machine learning. Comput. Phys. Commun. 240,
38–45 (2019).
36. Batzner, S. et al. E (3)-equivariant graph neural networks for data-
efficient and accurate interatomic potentials. Nat. Commun. 13,
2453 (2022).
37. Schütt, K., Unke, O. & Gastegger, M. Equivariant message passing
for the prediction of tensorial properties and molecular spectra. In
International Conference on Machine Learning 139, 9377–9388
(PMLR, 2021).
38. Thölke, P. & De Fabritiis, G. Equivariant transformers for neural
network based molecular potentials. In International Conference on
Learning Representations (2021).
39. Frank, T., Unke, O. & Müller, K.-R. So3krates: equivariant attention
for interactions on arbitrary length-scales in molecular systems.
Adv. Neural Inf. Process. Syst. 35, 29400–29413 (2022).
40. Stark, W. G. et al. Machine learning interatomic potentials for
reactive hydrogen dynamics at metal surfaces based on iterative
refinement of reaction probabilities. J. Phys. Chem. C 127,
24168–24182 (2023).
41.
Pozdnyakov, S. N. et al. Incompleteness of atomic structure
representations. Phys. Rev. Lett. 125, 166001 (2020).
42. Thomas, N. et al. Tensor field networks: rotation-and translation-
equivariant neural networks for 3D point clouds. arXiv preprint
arXiv:1802.08219 (2018).
43. Gasteiger, J., Becker, F. & Günnemann, S. Gemnet: Universal
directional graph neural networks for molecules. Adv. Neural. Inf.
Process. Syst. 34, 6790–6802 (2021).
44. Vaswani, A et al. Attention is all you need. In Advances in Neural
Information Processing Systems 30 (NIPS, 2017).
45. Satorras, V. G., Hoogeboom, E. & Welling, M. E (n) equivariant graph
neural networks. In International Conference on Machine Learning,
9323–9332 (PMLR, 2021).
46. Goedecker, S. Minima hopping: An efficient search method for the
global minimum of the potential energy surface of complex mole-
cular systems. J. Chem. Phys. 120, 9911–9917 (2004).
47. Schölkopf, B., Smola, A. & Müller, K.-R. Nonlinear component ana-
lysis as a kernel eigenvalue problem. Neural Comput. 10,
1299–1319 (1998).
48. Vapnik, V.The nature of statistical learning theory (Springer science
& business media, 1999).
49. Braun, M. L., Buhmann, J. M. & Müller, K.-R. On relevant dimensions
in kernel feature spaces. J. Mach. Learn. Res. 9, 1875–1908 (2008).


## PDF第15页 · article


<!-- doc_2a0fe3065ac8:p015:b000 | references_candidate | hold -->

50. Gasteiger, J., Groß, J. & Günnemann, S. Directional message pas-
sing for molecular graphs. In International Conference on Learning
Representations (2020).
51.
Frank, T. & Chmiela, S. Detect the interactions that matter in matter:
Geometric attention for many-body systems. arXiv preprint
arXiv:2106.02549 (2021).
52. Batatia, I., Kovacs, D. P., Simm, G., Ortner, C. & Csányi, G. Mace:
Higher order equivariant message passing neural networks for fast
and accurate force fields. Adv. Neural Inf. Process. Syst. 35,
11423–11436 (2022).
53. Musaelian, A. et al. Learning local equivariant representations for
large-scale atomistic dynamics. Nat. Commun. 14, 579 (2023).
54. Khan, D., Heinen, S. & von Lilienfeld, O. A. Kernel based quantum
machine learning at record rate: Many-body distribution functionals
as compact representations. The Journal of Chemical Phy-
sics159 (2023).
55. Bradbury, J. et al. JAX: composable transformations of Python
+NumPy programs (2018). http://github.com/google/jax.
56. Unke, O. T. & Maennel, H. E3x: E(3)-equivariant deep learning made
easy. arXiv preprint arXiv:2401.07595 (2024).
57. Schoenholz, S. S. & Cubuk, E. D. Jax, md a framework for differ-
entiable physics. J. Stat. Mech.: Theory Exp. 2021, 124016 (2021).
58. Lobanov, M. Y., Bogatyreva, N. & Galzitskaya, O. Radius of gyration
as an indicator of protein structure compactness. Mol. Biol. 42,
623–628 (2008).
59. Funari, R., Bhalla, N. & Gentile, L. Measuring the radius of gyration
and intrinsic flexibility of viral proteins in buffer solution using
small-angle x-ray scattering. ACS Meas. Sci. Au 2, 547–552 (2022).
60. Yamamoto, E., Akimoto, T., Mitsutake, A. & Metzler, R. Universal
relation between instantaneous diffusivity and radius of gyration of
proteins in aqueous solution. Phys. Rev. Lett. 126, 128101 (2021).
61.
Chmiela, S. et al. Accurate global machine learning force fields for
molecules with hundreds of atoms. Sci. Adv. 9, eadf0873 (2023).
62. DiStasio, R. A., Gobre, V. V. & Tkatchenko, A. Many-body van der
waals interactions in molecules and condensed matter. J. Phys.
Condens. Matter 26, 213202 (2014).
63. Roduner, E. Size matters: why nanomaterials are different. Chem.
Soc. Rev. 35, 583–592 (2006).
64. Kimoto, Y. et al. Molecular dynamics study of double-walled carbon
nanotubes for nano-mechanical manipulation. Jpn. J. Appl. Phys.
44, 1641 (2005).
65. Sauceda, H. E., Gastegger, M., Chmiela, S., Müller, K.-R. & Tkatch-
enko, A. Molecular force fields with gradient-domain machine
learning (gdml): Comparison and synergies with classical force
fields. J. Chem. Phys. 153, 124109 (2020).
66. Becker, O. M. & Karplus, M. The topology of multidimensional
potential energy surfaces: Theory and application to peptide
structure and kinetics. J. Chem. Phys. 106, 1495–1517 (1997).
67. Spiwok, V., Králová, B. & Tvaroška, I. Continuous metadynamics in
essential coordinates as a tool for free energy modelling of con-
formational changes. J. Mol. Model. 14, 995–1002 (2008).
68. Lindorff-Larsen, K., Trbovic, N., Maragakis, P., Piana, S. & Shaw, D. E.
Structure and dynamics of an unfolded protein examined by
molecular dynamics simulation. J. Am. Chem. Soc. 134,
3787–3791 (2012).
69. Westermayr, J. et al. Machine learning enables long time scale
molecular photodynamics simulations. Chem. Sci. 10, 8100–8107
(2019).
70. Langer, M. F. et al. Heat flux for semilocal machine-learning
potentials. Phys. Rev. B. 108, L100302 (2023).
71.
Langer, M. F., Frank, J. T. & Knoop, F. Stress and heat flux via
automatic differentiation. J. Chem. Phys. 159, 174105 (2023).
72.
Brandon, A., Hy, T.-S. & Kondor, R. Cormorant: covariant molecular
neural networks. In Advances in Neural Information Processing
Systems 32 (NIPS, 2019).


<!-- doc_2a0fe3065ac8:p015:b001 | references_candidate | hold -->

73. Schmitz, N. F., Müller, K.-R. & Chmiela, S. Algorithmic differentiation
for automated modeling of machine learned force fields. J. Phys.
Chem. Lett. 13, 10183–10189 (2022).
74. Passaro, S. & Zitnick, C. L. Reducing SO(3) convolutions to SO(2) for
efficient equivariant GNNs. International Conference on Machine
Learning 202, 27420–27438 (2023)
75. Luo, S., Chen, T. & Krishnapriyan, A. S. Enabling efficient equivariant
operations in the fourier basis via gaunt tensor products. Interna-
tional Conference on Learning Representations (2024).
76. Drautz, R. Atomic cluster expansion for accurate and transferable
interatomic potentials. Phys. Rev. B 99, 014104 (2019).
77.
Drautz, R. & Ortner, C. Atomic cluster expansion and wave function
representations. arXiv preprint arXiv:2206.11375 (2022).
78. Batatia, I. et al. The design space of e (3)-equivariant atom-centered
interatomic potentials. arXiv preprint arXiv:2205.06643 (2022).
79. Blücher, S., Müller, K.-R. & Chmiela, S. Reconstructing kernel-based
machine learning force fields with superlinear convergence. J.
Chem. Theory Comput. 19, 4619–4630 (2023).
80. Yu, H., Hong, L., Chen, S., Gong, X. & Xiang, H. Capturing long-
range interaction with reciprocal space neural network. arXiv pre-
print arXiv:2211.16684 (2022).
81.
Muhli, H. et al. Machine learning force fields based on local para-
metrization of dispersion interactions: Application to the phase
diagram of c 60. Phys. Rev. B 104, 054106 (2021).
82. Westermayr, J., Chaudhuri, S., Jeindl, A., Hofmann, O. T. & Maurer,
R. J. Long-range dispersion-inclusive machine learning potentials
for structure search and optimization of hybrid organic–inorganic
interfaces. Digital Discov. 1, 463–475 (2022).
83. Artrith, N., Morawietz, T. & Behler, J. High-dimensional neural-net-
work potentials for multicomponent systems: Applications to zinc
oxide. Phys. Rev. B 83, 153101 (2011).
84. Morawietz, T., Sharma, V. & Behler, J. A neural network potential-
energy surface for the water dimer based on environment-
dependent atomic energies and charges. J. Chem. Phys. 136,
064103 (2012).
85. Ko, T. W., Finkler, J. A., Goedecker, S. & Behler, J. A fourth-
generation high-dimensional neural network potential with accu-
rate electrostatics including non-local charge transfer. Nat. Com-
mun. 12, 1–11 (2021).
86. Pagotto J, Zhang J, Duignan T. Predicting the properties of salt
water using neural network potentials and continuum solvent
theory. ChemRxiv https://doi.org/10.26434/chemrxiv-2022-
jndlx (2022)
87. Li, Y. et al. Long-short-range message-passing: A physics-informed
framework to capture non-local interaction for scalable molecular
dynamics simulation. International Conference on Learning Repre-
sentations (2023).
88. Davidchack, R. L., Ouldridge, T. & Tretyakov, M. New langevin and
gradient thermostats for rigid body dynamics J. Chem. Phys.
142 (2015).
89. Barfoot, T. D.State Estimation For Robotics (Cambridge University
Press, 2017).
90. Kingma, D. P. & Ba, J. Adam: a method for stochastic optimization.
International Conference on Learning Representations (2015).
91.
Wang, Y. et al. Enhancing geometric representations for molecules
with equivariant vector-scalar interactive message passing. Nat.
Commun. 15, 313 (2024).
92. Frank, T., Unke, O. T., Müller, K.-R. & Chmiela, S. A euclidean
transformer for fast and stable machine learned force fields.
https://doi.org/10.5281/zenodo.11473653 (2024).
93. Thompson, A. P. et al. Lammps-a flexible simulation tool for
particle-based materials modeling at the atomic, meso, and con-
tinuum scales. Comput. Phys. Commun. 271, 108171 (2022).
94. Hu, W. et al. Forcenet: a graph neural network for large-scale
quantum calculations. arXiv preprint arXiv:2103.01436 (2021).


## PDF第16页 · article


<!-- doc_2a0fe3065ac8:p016:b000 | references_candidate | hold -->

95. Liu, Y. et al. Spherical message passing for 3d molecular graphs. In
International Conference on Learning Representations (2021).
96. Lu, L. et al. Learning nonlinear operators via DeepONet based on the
universal approximation theorem of operators. Nat. Mach. Intell. 3,
218–229 (2021).


<!-- doc_2a0fe3065ac8:p016:b001 | back_matter_candidate | hold -->

Acknowledgements
JTF, KRM, and SC acknowledge support by the Federal Ministry of
Education and Research (BMBF) for BIFOLD (01IS18037A). KRM was
partly supported by the Institute of Information & Communications
Technology Planning & Evaluation (IITP) grants funded by the Korea
government(MSIT) (No. 2019-0-00079, Artificial Intelligence Graduate
School Program, Korea University and No. 2022-0-00984, Development
of Artificial Intelligence Technology for Personalized Plug-and-Play
Explanation and Verification of Explanation), and was partly supported
by the German Ministry for Education and Research (BMBF) under Grants
01IS14013A-E, AIMM, 01GQ1115, 01GQ0850, 01IS18025A and
01IS18037A; the German Research Foundation (DFG). The authors would
like to thank Niklas Schmitz and Mihail Bogojeski for the helpful dis-
cussion. Correspondence to KRM and SC.


<!-- doc_2a0fe3065ac8:p016:b002 | back_matter_candidate | hold -->

Author contributions
J.T.F. conceptualized the SO3KRATES model. J.T.F. and S.C. prepared the
first version of the manuscript. J.T.F. developed the software and per-
formed the numerical experiments. O.T.U. calculated the (relaxed) DFT
energies for Ac-Ala3-NHMe. S.C., O.T.U. and K.R.M. supervised and
guided the project from conception to design of experiments, theory, as
well as analysis of data. All authors contributed to the manuscript.


<!-- doc_2a0fe3065ac8:p016:b003 | back_matter_candidate | hold -->

Funding
Open Access funding enabled and organized by Projekt DEAL.


<!-- doc_2a0fe3065ac8:p016:b004 | back_matter_candidate | hold -->

Competing interests
The authors declare no competing interests.


<!-- doc_2a0fe3065ac8:p016:b005 | back_matter_candidate | hold -->

Additional information
Supplementary information The online version contains
supplementary material available at
https://doi.org/10.1038/s41467-024-50620-6.


<!-- doc_2a0fe3065ac8:p016:b006 | back_matter_candidate | hold -->

Correspondence and requests for materials should be addressed to
Klaus-Robert Müller or Stefan Chmiela.


<!-- doc_2a0fe3065ac8:p016:b007 | back_matter_candidate | hold -->

Peer review information Nature Communications thanks the anon-
ymous, reviewer(s) for their contribution to the peer review of this work.
A peer review file is available.


<!-- doc_2a0fe3065ac8:p016:b008 | back_matter_candidate | hold -->

Reprints and permissions information is available at
http://www.nature.com/reprints


<!-- doc_2a0fe3065ac8:p016:b009 | back_matter_candidate | hold -->

Publisher’s note Springer Nature remains neutral with regard to jur-
isdictional claims in published maps and institutional affiliations.


<!-- doc_2a0fe3065ac8:p016:b010 | back_matter_candidate | hold -->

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


<!-- doc_2a0fe3065ac8:p016:b011 | back_matter_candidate | hold -->

© The Author(s) 2024
