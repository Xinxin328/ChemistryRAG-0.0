# doc_13b0ef8e9a95

> 自动解析稿；未完成领域专家审核。PDF页序从1开始，文本块不是Step 2检索切块。


## PDF第1页 · article


<!-- doc_13b0ef8e9a95:p001:b000 | body_candidate | candidate_not_approved -->

A Unified Approach to Enhanced Sampling


<!-- doc_13b0ef8e9a95:p001:b001 | body_candidate | candidate_not_approved -->

Michele Invernizzi,1, 2, ∗Pablo M. Piaggi,3 and Michele Parrinello4, 2, †


<!-- doc_13b0ef8e9a95:p001:b002 | body_candidate | candidate_not_approved -->

1Department of Physics, ETH Zurich, c/o Universit`a della Svizzera italiana,
Via Giuseppe Buffi13, 6900 Lugano, Switzerland
2Facolt`a di Informatica, Institute of Computational Science,
National Center for Computational Design and Discovery of Novel Materials (MARVEL),
Universit`a della Svizzera italiana, Via Giuseppe Buffi13, 6900 Lugano, Switzerland
3Department of Chemistry, Princeton University, Princeton, New Jersey 08540, USA
4Department of Chemistry and Applied Biosciences,
ETH Zurich, c/o Universit`a della Svizzera italiana,
Via Giuseppe Buffi13, 6900 Lugano, Switzerland,
and Italian Institute of Technology, Via Morego 30, 16163 Genova, Italy
(Dated: August 10, 2020)


<!-- doc_13b0ef8e9a95:p001:b003 | body_candidate | candidate_not_approved -->

The sampling problem lies at the heart of atomistic simulations and over the years many dif-
ferent enhanced sampling methods have been suggested towards its solution. These methods are
often grouped into two broad families. On the one hand methods such as umbrella sampling and
metadynamics that build a bias potential based on few order parameters or collective variables. On
the other hand, tempering methods such as replica exchange that combine different thermodynamic
ensembles in one single expanded ensemble.
We instead adopt a unifying perspective, focusing
on the target probability distribution sampled by the different methods. This allows us to intro-
duce a new class of collective-variables-based bias potentials that can be used to sample any of the
expanded ensembles normally sampled via replica exchange. We also provide a practical implemen-
tation, by properly adapting the iterative scheme of the recently developed on-the-fly probability
enhanced sampling method [Invernizzi and Parrinello, J. Phys. Chem. Lett. 11.7 (2020)], which
was originally introduced for metadynamics-like sampling. The resulting method is very general
and can be used to achieve different types of enhanced sampling. It is also reliable and simple to
use, since it presents only few and robust external parameters and has a straightforward reweighting
scheme. Furthermore, it can be used with any number of parallel replicas. We show the versatil-
ity of our approach with applications to multicanonical and multithermal-multibaric simulations,
thermodynamic integration, umbrella sampling, and combinations thereof.


<!-- doc_13b0ef8e9a95:p001:b009 | body_candidate | hold -->

arXiv:2007.03055v3  [physics.comp-ph]  7 Aug 2020


<!-- doc_13b0ef8e9a95:p001:b004 | body_candidate | candidate_not_approved -->

I.
INTRODUCTION


<!-- doc_13b0ef8e9a95:p001:b005 | body_candidate | candidate_not_approved -->

Sampling is one of the main challenges in atomistic
simulations. In fact even the most accurate models can-
not produce high quality results if the phase space is not
properly sampled. The sampling issue is due to the large
gap between the physical macroscopic timescales and the
actual time that can be explored in standard atomistic
simulations. This results in an ergodicity problem that
can be encountered in fields as varied as materials sci-
ence, chemistry, and biology. One facet of this problem
is the existence of different metastable states separated
by kinetic bottlenecks, that make the transition from one
state to another a rare event. Enhanced sampling meth-
ods are a possible solution to this problem. Instead of
extracting configurations from the relevant physical en-
semble, these methods create an ad hoc modified ensem-
ble in which the probability of sampling rare events is
greatly enhanced. One kind of such target ensembles is
obtained by combining multiple sub-ensembles that differ
only for the temperature or some other quantity, a typ-
ical example being parallel tempering[1]. We shall refer
to these ensembles as expanded ensembles[2].


<!-- doc_13b0ef8e9a95:p001:b006 | body_candidate | candidate_not_approved -->

∗michele.invernizzi@phys.chem.ethz.ch
† parrinello@phys.chem.ethz.ch


<!-- doc_13b0ef8e9a95:p001:b007 | body_candidate | candidate_not_approved -->

In the present paper we formulate the problem of gen-
erating such expanded ensembles in a way that allows us
to use collective-variables-based methods. We find that
the recently developed on-the-fly probability enhanced
sampling[3] (OPES), can be adapted to the scope and
provides and efficient implementation. This method was
introduced as an evolution of metadynamics[4], since it
can provide the same type of enhanced sampling, but
presents in most cases a faster convergence and has only
few and robust adjustable parameters. These properties
of OPES are retained when it is applied to sample ex-
panded ensembles. This provides us with a general and
reliable method, that can be easily applied to sample
many different ensembles.


<!-- doc_13b0ef8e9a95:p001:b008 | body_candidate | candidate_not_approved -->

We accompany this paper with a number of gen-
eral considerations (Secs. II and VII), but the reader
mostly interested in the method itself and its prac-
tical implementation can go directly to Sec. IV. Sec-
tion III briefly recalls OPES in its original formula-
tion for metadynamics-like sampling.
We also present
a variety of simulations to show the versatility of
the new scheme, in particular (Sec. V) multicanon-
ical, multithermal-multibaric, thermodynamic integra-
tion, but also (Sec. VI) enhanced sampling based on an
order parameter, both alone and in combination with the
previous ensembles.


## PDF第2页 · article


<!-- doc_13b0ef8e9a95:p002:b001 | body_candidate | candidate_not_approved -->

II.
A UNIFIED APPROACH


<!-- doc_13b0ef8e9a95:p002:b002 | body_candidate | candidate_not_approved -->

The most popular approaches to enhanced sampling
follow mainly two strategies. A first one was proposed in
a pioneering work by Torrie and Valleau and referred to
as umbrella sampling[5, 6]. This method starts by identi-
fying one or few order parameters, or collective variables
(CVs), s = s(x), that are function of the microscopic
configuration and encode some of the slow modes of the
system.
Then a bias potential that is function of the
CVs is added to the energy of the system, so that the
sampling of the slow modes encoded by the CVs is ac-
celerated. Many have followed this approach, and nowa-
days one of the most popular methods in this class is
metadynamics[4].
A different perspective to enhanced sampling is that
of parallel or simulated tempering[7, 8]. In this case the
idea is to combine in the same generalized ensemble the
configurations explored by the system at different tem-
peratures.
This can improve the sampling because at
higher temperatures the exploration of the phase space
is often more efficient, and the system is less likely to re-
main stuck in metastable states. Over the years this ap-
proach has been extended and implemented in a variety
of different methods, among which replica exchange[9] is
probably the most widely employed.
These two families of enhanced sampling methods of-
ten have been seen as distinct and complementary. Al-
though there are some papers in which the two perspec-
tives are combined[10–13], typically they have been per-
ceived as hybrid approaches[14, 15].
Here we want to
take a closer look at these two families and show that
it is possible to provide a unified perspective to the en-
hanced sampling problem.
For a start we must specify that we are not interested
in looking at the specific computational technique the
various enhanced sampling methods use, since according
to this criterion there would be many more than two
families.
There are methods that use a bias potential
and others that use specific Monte Carlo moves[9], but
also methods that introduce a fictitious dynamics[16], or
that focus on directly modifying the atomic forces[17], to
name just a few. This kind of classification is of course
perfectly legitimate, but we find it of limited relevance
for our purposes.
The distinction between the two families cannot be
based on the fact that one uses system-specific CVs, while
the other makes use of general thermodynamic proper-
ties. For instance it is known that Hamiltonian replica
exchange can be used to enhance the fluctuations of any
chosen CV[18], and on the other hand that it is possible
with metadynamics to use the potential energy itself as
CV and sample a multithermal ensemble[19].
Thus we prefer to focus on the target distribution
ptg(x) that the different methods sample. In fact each
enhanced sampling method explicitly or implicitly aims
at sampling a specific probability distribution in the con-
figuration space that is not the physical one, but assigns


<!-- doc_13b0ef8e9a95:p002:b003 | body_candidate | candidate_not_approved -->

a higher probability to some rare event. Designing such
target distributions so that they are effective is far from
trivial, and we can relate the two families of methods to
the type of target distribution they imply.
A first class of enhanced sampling methods defines the
target distribution by setting a constraint on its marginal
distribution along some chosen CVs, ptg(s) =
R
δ(s(x) −
s) ptg(x) dx. The most common choice is to impose a uni-
form marginal, ptg(s) = const. Among the methods that
adopt this strategy are adaptive umbrella sampling[20]
and metadynamics in its original formulation[4]. Also the
Wang-Landau algorithm[21] and various multicanonical
algorithms[22, 23] chose to sample a flat marginal distri-
bution, using the potential energy as CV. An interesting
case is the one of well-tempered metadynamics[24] that
aims at sampling an s distribution that is a smoothed ver-
sion of the original one. Contrary to the uniform case and
in general to the fixed target case[25], the well-tempered
target explicitly depends on the unbiased probability, and
is thus not completely known beforehand. Other kinds
of targets are also used in the 1/k ensemble[26] and in
nested sampling[27].
Another class of methods will be the main focus of this
paper and it is the one that aims at sampling the so-called
expanded ensembles[2].
These targets are not defined
explicitly as a function of some CVs, but rather con-
sist in the sum of overlapping probability distributions.
A typical enhanced sampling technique that targets ex-
panded distributions is for example replica exchange[9].
Expanded ensembles can be obtained by combining the
same system at different temperatures, or more in general
different Hamiltonians[18, 28, 29]. They can be sampled
also with single replica approaches, such as simulated
tempering[8], and integrated tempering[30, 31]. Broadly
speaking, one could consider as part of this expanded
ensemble class also methods like multiple windows um-
brella sampling[32], or thermodynamic integration[33],
where multiple separated ensembles are simulated and
then combined into one via some post-processing proce-
dure such as WHAM[34].
It is important to notice that by classifying enhanced
sampling methods with respect to ptg(x) we are not im-
plying that methods in the same class are equivalent.
Different methods in fact can use very different strategies
to reach their target, each having its own strengths and
weaknesses.
However, this target-distribution perspec-
tive suggest that there is not a fundamental difference
between the two traditional families, and that a unified
approach is possible.
From this point of view, a special place is occupied
by variationally enhanced sampling (VES)[35] and on-
the-fly probability enhanced sampling (OPES)[3], since
in these methods one has to explicitly choose a target
distribution. This makes them particularly suited for de-
veloping a unified approach, since they are in principle
capable of sampling the targets of both of the two fam-
ilies of enhanced sampling, and also combine them in
new ways. In VES the usefulness of various target dis-


## PDF第3页 · article


<!-- doc_13b0ef8e9a95:p003:b001 | body_candidate | candidate_not_approved -->

tributions has already been explored[36–38]. In particu-
lar, a target distribution has been proposed for sampling
multithermal-multibaric ensembles[39] and also for com-
bining them with a CV that drives a phase transition[40].
It is this paper that inspired us to try a generalized uni-
fied approach.
Our goal here is to introduce explicitly the expanded
ensemble target distribution and show that it can be sam-
pled by using a CV-based bias potential method such as
VES or OPES. In doing so we will introduce the concept
of expansion CVs, that allows us to define both the tar-
get expanded distribution and the bias needed to sample
it. The method we propose is thus capable of sampling
both kind of target distributions, those typical of replica
exchange, but also the uniform and well-tempered dis-
tributions similarly to metadynamics.
In this sense it
provides a unified approach to enhanced sampling.


<!-- doc_13b0ef8e9a95:p003:b002 | body_candidate | candidate_not_approved -->

III.
ON-THE-FLY PROBABILITY
ENHANCED SAMPLING


<!-- doc_13b0ef8e9a95:p003:b003 | body_candidate | candidate_not_approved -->

The recently developed on-the-fly probability en-
hanced sampling (OPES)[3] is a collective-variables-
based method. Collective variables (CVs) are function
of the microscopic configuration, s = s(x), that provide
a low dimensional description of the system. In OPES we
aim at modifying the physical probability distribution of
s, P(s), in order to reach a given target probability distri-
bution, ptg(s). To achieve this we must add the following
bias potential


<!-- doc_13b0ef8e9a95:p003:b005 | body_candidate | candidate_not_approved -->

β log ptg(s)


<!-- doc_13b0ef8e9a95:p003:b004 | body_candidate | candidate_not_approved -->

V (s) = −1


<!-- doc_13b0ef8e9a95:p003:b006 | body_candidate | candidate_not_approved -->

P(s) ,
(1)


<!-- doc_13b0ef8e9a95:p003:b007 | body_candidate | candidate_not_approved -->

where β is the inverse temperature. OPES has been in-
troduced as an evolution of metadynamics and in this
spirit we first have used the well-tempered target distri-
bution, defined as pW T (s) ∝[P(s)]1/γ, where γ > 1 is
known as bias factor. This target distribution aims at
increasing the transition rate between metastable states
of the system, by lowering of a factor γ the free energy
barriers along the CVs. In the limit of γ = ∞it is equiv-
alent to choosing a uniform target.
Since P(s) is not known a priori, we resort to an it-
erative scheme. The core idea in OPES is to estimate
the probability distribution at each step n, Pn(s), by
reweighting on-the-fly a simulation that is biased with
Vn(s) which is itself constructed from such Pn(s) esti-
mate according to Eq. (1). The Pn(s) is obtained via a
weighted kernel density estimation, adding a new kernel
at a fixed small interval, similarly to metadynamics.
We refer the interested reader to Ref. 3, where the
OPES iterative equations for the case of a well-tempered
and a uniform target are presented in detail, and to
Refs. 41, 42 for some initial applications. In the present
paper we introduce a class of target distributions that
allows sampling any expanded ensemble.
We will also
present in detail the OPES iterative scheme for this class


<!-- doc_13b0ef8e9a95:p003:b008 | body_candidate | candidate_not_approved -->

of targets. While the core ingredients of OPES remain
the same, the resulting method will look quite different
from the one presented in Ref. 3. In particular, when tar-
geting expanded ensembles we will not need to use the
kernel density estimation that plays instead a crucial role
in the well-tempered case.
In applying OPES to sample expanded ensembles we
find a method that is similar in spirit to that of Ref. 2 and
to other more recent methods, such as integrated temper-
ing sampling[30], infinite switch simulated tempering[43],
and variationally-derived intermediates[44].


<!-- doc_13b0ef8e9a95:p003:b009 | body_candidate | candidate_not_approved -->

IV.
TARGETING EXPANDED ENSEMBLES


<!-- doc_13b0ef8e9a95:p003:b010 | body_candidate | candidate_not_approved -->

Let us call u(x) the adimensional reduced potential
that contains all the terms depending on the thermo-
dynamic constraints, such as temperature, pressure, or
others. With x we concisely indicate the atomic coor-
dinates and any other configurational variable that the
reduced potential might depend on, such as the volume
or the box tensor.
As an example, in the case of the
canonical ensemble one has u(x) = βU(x), where β is
the inverse temperature and U(x) is the potential energy
of the system. Let us consider a system with a reduced
potential uλ(x) that is a function of λ, where λ could
be either a single parameter or a set of parameters, and
might indicate e.g. a thermodynamic property such as the
temperature. At equilibrium its probability distribution
follows Boltzmann statistics:


<!-- doc_13b0ef8e9a95:p003:b011 | body_candidate | candidate_not_approved -->

Pλ(x) = e−uλ(x)


<!-- doc_13b0ef8e9a95:p003:b012 | body_candidate | candidate_not_approved -->

Zλ
,
(2)


<!-- doc_13b0ef8e9a95:p003:b013 | body_candidate | candidate_not_approved -->

where Zλ is the partition function, Zλ =
R
e−uλ(x)dx.
We are interested in sampling configurations in a range
∆λ of λ-values. Instead of running multiple independent
simulations at different values of λ, we can sample a gen-
eralized ensemble which contains all the relevant micro-
scopic configurations, and then reweight them to retrieve
the correct statistics for any λ ∈∆λ. Sampling such en-
semble over ∆λ instead of the separate single λ-ensembles
is more efficient when different λ-ensembles overlap in the
coordinate space, and it can also help in solving ergodic-
ity problems.
We must choose as target a distribution that covers all
the microscopic configurations relevant to the chosen ∆λ
range. Similarly to what is done in replica exchange, we
choose a set {λ} of N{λ} values λ ∈∆λ such that there
is a good overlap between contiguous Pλ(x). We then
define our target distribution as:


<!-- doc_13b0ef8e9a95:p003:b014 | body_candidate | candidate_not_approved -->

p{λ}(x) =
1
N{λ}


<!-- doc_13b0ef8e9a95:p003:b015 | body_candidate | candidate_not_approved -->

X


<!-- doc_13b0ef8e9a95:p003:b016 | body_candidate | candidate_not_approved -->

λ
Pλ(x) .
(3)


<!-- doc_13b0ef8e9a95:p003:b017 | body_candidate | candidate_not_approved -->

We will refer to this class of target probability distri-
butions as expanded ensemble target distributions.
In
the present paper we limit ourselves to considering non-
weighted expanded targets, that assign the same 1/N{λ}


## PDF第4页 · article


<!-- doc_13b0ef8e9a95:p004:b001 | body_candidate | candidate_not_approved -->

weight to all the sub-ensembles, but it is also possible to
add some λ-dependent weights and give different impor-
tance to different Pλ(x).
Without loss of generality, one can consider λ = 0 to
be inside the desired interval ∆λ. It is then possible to
run a simulation at λ = 0 and use the OPES scheme
to iteratively optimize a bias that allows one to sample
p{λ}(x). Before proceeding to explicitly write the target
distribution and the bias potential, we express Pλ(x) as


<!-- doc_13b0ef8e9a95:p004:b002 | body_candidate | candidate_not_approved -->

Pλ(x) = P0(x) e−uλ(x)+u0(x) Z0


<!-- doc_13b0ef8e9a95:p004:b003 | body_candidate | candidate_not_approved -->

Zλ
= P0(x) e−∆uλ(x)+∆F (λ) ,


<!-- doc_13b0ef8e9a95:p004:b004 | body_candidate | candidate_not_approved -->

(4)
where ∆uλ(x) = uλ(x) −u0(x) is the potential energy
difference and


<!-- doc_13b0ef8e9a95:p004:b005 | body_candidate | candidate_not_approved -->

∆F(λ) = −log Zλ


<!-- doc_13b0ef8e9a95:p004:b006 | body_candidate | candidate_not_approved -->

Z0
= −log⟨e−∆uλ⟩u0 ,
(5)


<!-- doc_13b0ef8e9a95:p004:b007 | body_candidate | candidate_not_approved -->

is the dimensionless free energy difference from the refer-
ence system u0, that can be expressed also as an ensemble
average, indicated with the notation ⟨·⟩u0. Our expanded
target thus becomes


<!-- doc_13b0ef8e9a95:p004:b008 | body_candidate | candidate_not_approved -->

p{λ}(x) = P0(x)
1
N{λ}


<!-- doc_13b0ef8e9a95:p004:b010 | body_candidate | candidate_not_approved -->

λ
e−∆uλ(x)+∆F (λ) .
(6)


<!-- doc_13b0ef8e9a95:p004:b009 | body_candidate | candidate_not_approved -->

X


<!-- doc_13b0ef8e9a95:p004:b011 | body_candidate | candidate_not_approved -->

In order to define the target bias, we first rewrite
Eq. (1) as


<!-- doc_13b0ef8e9a95:p004:b012 | body_candidate | candidate_not_approved -->

v(x) = −log ptg(x)


<!-- doc_13b0ef8e9a95:p004:b013 | body_candidate | candidate_not_approved -->

P0(x) .
(7)


<!-- doc_13b0ef8e9a95:p004:b014 | body_candidate | candidate_not_approved -->

Finally the adimensional bias needed to sample the ex-
panded target p{λ}(x) is:


<!-- doc_13b0ef8e9a95:p004:b016 | body_candidate | candidate_not_approved -->

1
N{λ}


<!-- doc_13b0ef8e9a95:p004:b018 | body_candidate | candidate_not_approved -->

λ
e−∆uλ(x)+∆F (λ)
!


<!-- doc_13b0ef8e9a95:p004:b017 | body_candidate | candidate_not_approved -->

X


<!-- doc_13b0ef8e9a95:p004:b015 | body_candidate | candidate_not_approved -->

v(x) = −log


<!-- doc_13b0ef8e9a95:p004:b019 | body_candidate | candidate_not_approved -->

,
(8)


<!-- doc_13b0ef8e9a95:p004:b020 | body_candidate | candidate_not_approved -->

that bears some resemblance to the one adopted in par-
allel bias metadynamics[45].
Note that in writing the bias in this way P0(x) can-
cels out.
It follows that the bias potential v(x) de-
pends on the coordinates x only through the N{λ} quan-
tities ∆uλ(x).
We shall refer to these ∆uλ as expan-
sion collective variables. The expansion CVs completely
characterize the expansion, since not only the bias, but
also ∆F(λ), Eq. (5), and the expanded target distribu-
tion p{λ}(x), Eq. (6), are unambiguously defined through
these quantities. We will see how, by properly choosing
the expansion CVs ∆uλ(x), it is possible to sample dif-
ferent kinds of expanded ensembles. For each of them we
will also highlight the connection between these expan-
sion CVs and more traditional CVs that have a straight-
forward physical interpretation.
Our target bias, Eq. (8), depends on the free energy
along the λ parameter, ∆F(λ), that is in general un-
known. In the OPES spirit we will reach the target bias
iteratively, by estimating on the fly ∆F(λ) via a reweight-
ing procedure, and using such estimate to define the ap-
plied bias.


<!-- doc_13b0ef8e9a95:p004:b021 | body_candidate | candidate_not_approved -->

A.
Iterative OPES Scheme


<!-- doc_13b0ef8e9a95:p004:b022 | body_candidate | candidate_not_approved -->

The free energy difference ∆F(λ) defined in Eq. (5) can
be written using an ensemble average over the reference
unbiased system u0[46]. However, estimating ⟨e−∆uλ⟩u0
from an unbiased trajectory is practically impossible due
to the extremely small overlap between P0 and e−∆uλ.
For this reason we use reweighting to write it as an aver-
age over the biased ensemble


<!-- doc_13b0ef8e9a95:p004:b023 | body_candidate | candidate_not_approved -->

e−∆F (λ) = ⟨e−∆uλ⟩u0 = ⟨e−∆uλ+v⟩u0+v


<!-- doc_13b0ef8e9a95:p004:b024 | body_candidate | candidate_not_approved -->

⟨ev⟩u0+v
,
(9)


<!-- doc_13b0ef8e9a95:p004:b025 | body_candidate | candidate_not_approved -->

where the ensemble average ⟨·⟩u0+v is computed as a time
average over a biased trajectory. In this way, one can
obtain a much more accurate estimate of ∆F(λ).
The problem with this procedure is that the target
bias v, Eq. (8), is itself a function of ∆F(λ). Therefore
we set up an iterative scheme that consists in running
a biased simulation whose bias is based on the estimate
of the free energy difference that we obtain via on-the-fly
reweighting. At step n the simulation runs with potential
u0(x) + vn(x), where


<!-- doc_13b0ef8e9a95:p004:b027 | body_candidate | candidate_not_approved -->

1
N{λ}


<!-- doc_13b0ef8e9a95:p004:b029 | body_candidate | candidate_not_approved -->

λ
e−∆uλ(x)+∆Fn(λ)
!


<!-- doc_13b0ef8e9a95:p004:b028 | body_candidate | candidate_not_approved -->

X


<!-- doc_13b0ef8e9a95:p004:b026 | body_candidate | candidate_not_approved -->

vn(x) = −log


<!-- doc_13b0ef8e9a95:p004:b030 | body_candidate | candidate_not_approved -->

.
(10)


<!-- doc_13b0ef8e9a95:p004:b031 | body_candidate | candidate_not_approved -->

The reweighted estimate ∆Fn(λ) is updated at every it-
eration step n. In between the iteration steps there is a
fixed short stride where the simulation proceeds and both
∆Fn(λ) and the bias vn(x) are kept constant. The free
energy estimate at the nth step can be explicitly written
as


<!-- doc_13b0ef8e9a95:p004:b035 | body_candidate | candidate_not_approved -->

nP


<!-- doc_13b0ef8e9a95:p004:b033 | body_candidate | candidate_not_approved -->




<!-- doc_13b0ef8e9a95:p004:b039 | body_candidate | candidate_not_approved -->




<!-- doc_13b0ef8e9a95:p004:b036 | body_candidate | candidate_not_approved -->

k=1
e−∆u(k)
λ +v(k)
k−1


<!-- doc_13b0ef8e9a95:p004:b034 | body_candidate | candidate_not_approved -->






<!-- doc_13b0ef8e9a95:p004:b040 | body_candidate | candidate_not_approved -->



,
(11)


<!-- doc_13b0ef8e9a95:p004:b032 | body_candidate | candidate_not_approved -->

∆Fn(λ) = −log


<!-- doc_13b0ef8e9a95:p004:b037 | body_candidate | candidate_not_approved -->

nP


<!-- doc_13b0ef8e9a95:p004:b038 | body_candidate | candidate_not_approved -->

k=1
ev(k)
k−1


<!-- doc_13b0ef8e9a95:p004:b041 | body_candidate | candidate_not_approved -->

where we use the notation ∆u(k)
λ
≡∆uλ(xk) and v(k)
n
≡
vn(xk), with xk the configuration at the kth simulation
step.
As the bias approaches convergence, the ensemble sam-
pled approaches the target one, and the ∆Fn(λ) esti-
mates become more and more accurate. Thus not only
do we obtain the target bias, but we also have an esti-
mate of the free energy as a function of the λ parameter,
i.e. ∆F(λ). Our iterative scheme is similar in spirit to
the one used in integrated tempering sampling[30], but
the two differ both in their implementation and in their
applications.
Eqs. (10) and (11) are the explicit OPES iterative
equations used for sampling the expanded ensemble de-
fined by the target distribution p{λ}(x), Eq. (3), and are
at the heart of our method. In the following sections we
will show how these equations can be used to sample dif-
ferent expanded ensembles, simply by specifying different
expansion CVs ∆uλ(x). Once these are chosen, the only


## PDF第5页 · article


<!-- doc_13b0ef8e9a95:p005:b001 | body_candidate | candidate_not_approved -->

free parameter of the method is the stride between the
iterations. This should be set so that consecutive steps
are not too correlated, as it is the case for the on-the-fly
Gaussians deposition in metadynamics.
It is possible to parallelize the procedure using mul-
tiple replicas of the system, as done in multiple walk-
ers metadynamics[47], where each replica shares the
same bias and all contribute to the ensemble average in
Eq. (11). At variance with replica exchange, the number
of parallel simulations does not have to be equal to the
number N{λ} of λ-points that define the target.
Finally we notice that one could consider expressing
the free energy ∆F(λ) via a cumulant expansion[48, 49].
This generally provides a very good estimate close to the
reference λ = 0, but can be very inaccurate when the
range is broad, requiring a great number of terms in the
expansion. Furthermore we found it can introduce arti-
ficial barriers that might stop the system from visiting
all the relevant configurations, thus making the OPES
self-consistent procedure much less efficient.


<!-- doc_13b0ef8e9a95:p005:b002 | body_candidate | candidate_not_approved -->

B.
Reweighting


<!-- doc_13b0ef8e9a95:p005:b003 | body_candidate | candidate_not_approved -->

Until now we have seen how to sample expanded en-
sembles by applying a bias potential.
We now need a
reweighting procedure in order to retrieve statistics at
any desired value of λ. To this effect one can use standard
umbrella sampling reweighting[6]. Given any observable
O = O(x) that is a function of the atomic coordinates,
we can calculate its average in the ensemble λ via the
following reweighting equation:


<!-- doc_13b0ef8e9a95:p005:b005 | body_candidate | hold -->

⟨e−∆uλ+v⟩u0+v
≈
Pn
k Okwk(λ)
Pn
k wk(λ)
,
(12)


<!-- doc_13b0ef8e9a95:p005:b004 | body_candidate | candidate_not_approved -->

⟨O⟩uλ = ⟨Oe−∆uλ+v⟩u0+v


<!-- doc_13b0ef8e9a95:p005:b006 | body_candidate | candidate_not_approved -->

where Ok ≡O(xk) and the weight wk(λ) is defined as


<!-- doc_13b0ef8e9a95:p005:b007 | body_candidate | candidate_not_approved -->

wk(λ) ≡e−∆u(k)
λ +v(k)
k−1.
This equation assumes that the applied bias is static or
quasi-static, meaning that it is updated in an adiabatic
fashion. It is thus good practice to discard an initial tran-
sient of the simulation, where the bias changes quickly,
and not use it for reweighting. Determining the exact
length to be discarded might not be intuitive, however
OPES generally assigns a very low weight to this initial
transient, and thus the result will not be significantly
affected by this choice[3].
A useful diagnostic tool when performing reweighting
is the so-called effective sample size, defined as the num-
ber of sampled points n times the ratio between the vari-
ance of an observable in the unbiased ensemble and its
variance in the reweighted ensemble[50].
For practical
purposes we will use not this definition, but rather the
popular estimator[51] defined as:


<!-- doc_13b0ef8e9a95:p005:b009 | body_candidate | candidate_not_approved -->

k wk(λ)]2
P


<!-- doc_13b0ef8e9a95:p005:b008 | body_candidate | candidate_not_approved -->

neff(λ) = [P


<!-- doc_13b0ef8e9a95:p005:b010 | body_candidate | candidate_not_approved -->

k w2
k(λ) ,
(13)


<!-- doc_13b0ef8e9a95:p005:b011 | body_candidate | candidate_not_approved -->

where wk(λ) are the importance sampling weights. In-
tuitively, the effective sample size for a given λ will be
smaller than the total number of samples, neff(λ) <
n.
One should expect the efficiency to be roughly
neff(λ)/n ∝1/N{λ}, given a minimal choice of λ-points
that properly covers the target range. Plotting neff/n as
a function of λ can be a good diagnostic tool to monitor
the consistency of the iterative procedure.
Finally we notice that the estimate of uncertainties
requires some extra care in case of weighted samples[52].
In the Appendix A we describe in detail the weighted
block averaging procedure we adopt, and show how the
effective sample size plays a role.


<!-- doc_13b0ef8e9a95:p005:b012 | body_candidate | candidate_not_approved -->

V.
LINEARLY EXPANDED ENSEMBLES


<!-- doc_13b0ef8e9a95:p005:b013 | body_candidate | candidate_not_approved -->

An important type of expanded ensemble is the one
obtained by linearly perturbing the reduced potential of
the system, uλ(x) = u0(x)+λ∆u(x). It is defined by the
following expansion CVs


<!-- doc_13b0ef8e9a95:p005:b014 | body_candidate | candidate_not_approved -->

∆uλ(x) = λ∆u(x) .
(14)


<!-- doc_13b0ef8e9a95:p005:b015 | body_candidate | candidate_not_approved -->

Various different ensembles can be obtained in this
way, such as the multicanonical ensemble and the multi-
baric ensemble, but also alchemical transformations, and
others.
Recently an interesting “multiforce” ensemble
that falls in this category has been proposed[53]. We will
present in detail some of these ensembles in the following
sections.
It can be useful to group together these linearly ex-
panded ensembles because they share some interesting
properties. In particular for these ensembles we can pro-
pose a simple automatic way to chose the λ-points that
define the target p{λ}(x). The idea is to have the λ-points
uniformly distributed in the ∆λ interval with a spacing
∆λ/N{λ} estimated from the effective sample size as a
function of λ, neff(λ). In practice what we do is to run
a short unbiased simulation of n steps at λ = 0 and use
a root finding algorithm to determine the points λ+ > 0
and λ−< 0 such that neff(λ±)/n ≈0.5. Then one can
use a total of N{λ} = ∆λ/(λ+ + λ−) equally spaced λ-
points to define the target p{λ}(x).
This heuristic way of choosing the λ-points is not opti-
mal and more elaborate options have been explored in the
replica exchange literature[54]. However, in our case this
choice is less critical, since within our scheme one can
increase N{λ} without the need to simulate additional
replicas of the system. Thus this procedure provides an
easy and automatic guess for linearly expanded ensem-
bles that can be practically useful in many scenarios.


<!-- doc_13b0ef8e9a95:p005:b016 | body_candidate | candidate_not_approved -->

A.
Multicanonical Ensemble


<!-- doc_13b0ef8e9a95:p005:b017 | body_candidate | candidate_not_approved -->

We start by considering as example of linearly ex-
panded ensemble the case of the multicanonical ensem-
ble, which is probably the one with the longest history.


## PDF第6页 · article


<!-- doc_13b0ef8e9a95:p006:b001 | body_candidate | candidate_not_approved -->

The goal is to sample all the configurations relevant
for canonical simulations in a given range of tempera-
tures. In a canonical simulation the reduced potential
is u(x) = βU(x), where U(x) is the potential energy,
β = 1/(kBT) is the inverse thermodynamic tempera-
ture and kB is Boltzmann constant.
It is possible to
define a multicanonical linearly expanded ensemble, by
putting ∆u(x) = u0(x) = β0U(x) and λ = (β −β0)/β0,
where β0 is the inverse temperature set by the thermo-
stat of the simulation, and β spans the target range,
βmin < β < βmax.
The expansion CVs that define such target are


<!-- doc_13b0ef8e9a95:p006:b002 | body_candidate | candidate_not_approved -->

∆uλ(x) = λβ0U(x) = (β −β0)U(x) ,
(15)


<!-- doc_13b0ef8e9a95:p006:b003 | body_candidate | candidate_not_approved -->

and by using them in the OPES iterative equations,
Eqs. (10) and (11), we obtain our multicanonical sim-
ulation.
Given the physical significance of the inverse
temperature β, it is more natural to directly consider β as
parameter instead of the dimensionless λ. We thus write
∆uβ and ∆F = ∆F(β), where we have set ∆F(β0) = 0.
Similarly, it is natural to consider the potential energy
U(x) as collective variable, and thus write the bias as


<!-- doc_13b0ef8e9a95:p006:b005 | body_candidate | candidate_not_approved -->




<!-- doc_13b0ef8e9a95:p006:b009 | body_candidate | candidate_not_approved -->




<!-- doc_13b0ef8e9a95:p006:b006 | body_candidate | candidate_not_approved -->


1
N{β}


<!-- doc_13b0ef8e9a95:p006:b007 | body_candidate | candidate_not_approved -->

X


<!-- doc_13b0ef8e9a95:p006:b008 | body_candidate | candidate_not_approved -->

β
e−(β−β0)U+∆F (β)


<!-- doc_13b0ef8e9a95:p006:b004 | body_candidate | candidate_not_approved -->

v(U) = −log


<!-- doc_13b0ef8e9a95:p006:b010 | body_candidate | candidate_not_approved -->

.
(16)


<!-- doc_13b0ef8e9a95:p006:b011 | body_candidate | candidate_not_approved -->

It is important to notice that we did not require the
bias to be a function of a single CV, but rather we find
it to be the case when we set as target the temperature-
expanded ensemble. This is in fact a general property of
linearly expanded ensembles. When expanding according
to a given λ, the resulting bias will be a function only of
the thermodynamic conjugate variable ∆u. To define the
bias v = v(∆u) we then need to estimate the free energy
along λ, ∆F(λ).
Other multicanonical methods aim instead at sampling
a flat energy distribution[22, 23, 39]. In order to do so,
they need to estimate the free energy as a function of
U (or equivalently the density of states along U), while
in our method, as in other tempering approaches[43], we
instead need to estimate the free energy as a function of
temperature, ∆F(β).


<!-- doc_13b0ef8e9a95:p006:b012 | body_candidate | candidate_not_approved -->

Example: Alanine Dipeptide


<!-- doc_13b0ef8e9a95:p006:b013 | body_candidate | candidate_not_approved -->

As an example of multicanonical sampling we con-
sider alanine dipeptide in a vacuum, at temperature
T0 = 300 K. This is a typical toy model for testing
enhanced sampling methods, since at room temperature
it presents two metastable states with an extremely low
transition probability. A possible way of enhancing the
sampling is to bias the φ and ψ dihedral angles, using as
target a flat uniform distribution or the well-tempered
distribution[3].
Here instead we bias the potential en-
ergy U, and use as a target the multicanonical ensemble
over a temperature range from 300 K up to 1000 K.


<!-- doc_13b0ef8e9a95:p006:b014 | body_candidate | candidate_not_approved -->

Simulations are performed with the molecular dynam-
ics software GROMACS[55], patched with the enhanced
sampling library PLUMED[56] (see SM for computa-
tional details). The only input needed for OPES, beside
the temperature range we are interested in sampling, is
the stride with which updating the bias, that is taken to
be 500 simulation steps (1 ps).
Fig. 1a shows on the φ, ψ plane the configurations sam-
pled during the 100 ns multicanonical run. It is interest-
ing to notice that the potential energy U would be con-
sidered a bad CV in enhanced sampling methods such as
metadynamics, since it cannot distinguish between the
two basins, that have roughly the same energy. However,
when using the multicanonical ensemble as target, by bi-
asing U we can enhance the probability of visiting the
transition state (roughly the region where φ = 0), and
thus observe multiple transitions between the basins and
converge the free energy difference between them, ∆FAB
(Fig. 1b).
We can use the angle φ to define this free
energy difference between the two basins:


<!-- doc_13b0ef8e9a95:p006:b015 | body_candidate | hold -->

∆FAB = −log
 ⟨χφ∈[0,π]⟩


<!-- doc_13b0ef8e9a95:p006:b017 | body_candidate | hold -->


,
(17)


<!-- doc_13b0ef8e9a95:p006:b016 | body_candidate | candidate_not_approved -->

⟨χφ∈[−π,0]⟩


<!-- doc_13b0ef8e9a95:p006:b018 | body_candidate | candidate_not_approved -->

where χ is a characteristic function, equal to 1 if the
variable is in the proper range and 0 otherwise.
In the supplemental material we show a comparison
between this multicanonical run and a well-tempered run
biasing the two dihedral angles. As expected the latter is
much more efficient (roughly 10 times) in converging the
free energy difference at a single temperature, due to the
fact that it focuses on the relevant degrees of freedom.


<!-- doc_13b0ef8e9a95:p006:b019 | body_candidate | candidate_not_approved -->

B.
Multithermal-Multibaric Ensemble


<!-- doc_13b0ef8e9a95:p006:b020 | body_candidate | candidate_not_approved -->

Within our scheme, combining different linearly ex-
panded ensembles is straightforward. One simply has a
two dimensional parameter λ = {λ1, λ2}, and considers
uλ(x) = u0 + λ1∆u1(x) + λ2∆u2(x). This can be useful
for example to sample multiple temperatures and multi-
ple pressures in a single multithermal-multibaric simula-
tion.
In this case we consider NPT simulations with a ref-
erence reduced potential u0(x) = β0U(x) + β0p0V (x),
where p is the pressure and V (x) the volume. Similarly
to what done before, it is more natural to use as λ pa-
rameters directly the temperature β and the pressure p,
and write the expansion CVs ∆uλ(x) as


<!-- doc_13b0ef8e9a95:p006:b021 | body_candidate | candidate_not_approved -->

∆uβ,p(x) = (β −β0)U(x) + (βp −β0p0)V (x) .
(18)


<!-- doc_13b0ef8e9a95:p006:b022 | body_candidate | candidate_not_approved -->

The target distribution is defined by a set of N{β} tem-
peratures β
∈[βmin, βmax] and N{p} pressures p ∈
[pmin, pmax], for a total of N{β,p} = N{β} × N{p} differ-
ent ∆F(β, p) to be estimated. We will also express the
bias, Eq. (8), as a function of the potential energy and
the volume v = v(U, V ), which come as a natural CVs


## PDF第7页 · article


<!-- doc_13b0ef8e9a95:p007:b001 | caption_candidate | candidate_not_approved -->

FIG. 1. Alanine dipeptide in the multicanonical ensemble (Tmin = 300 K, Tmax = 1000 K). (a) Explored configurations as
a function of the dihedral angles.
Sampled points are colored according to their reweighting weight at T = T0 = 300 K,


<!-- doc_13b0ef8e9a95:p007:b002 | body_candidate | candidate_not_approved -->

wk(β) = e
−(β−β0)Uk+v(k)
k−1. Notice how all the points in the transition state, close to φ = 0, have extremely low probability of
being sampled in an isothermal simulation at 300 K. (b) Free energy difference between the two basins ∆FAB as a function of
temperature. (c) Reweighted free energy surface at two different temperatures.


<!-- doc_13b0ef8e9a95:p007:b003 | body_candidate | candidate_not_approved -->

choice. As already discussed, the intermediate temper-
atures β and pressures p that define the target can be
chosen automatically from a short unbiased simulation.
We can do this independently for the two parameters,
despite the fact that the pressure term p is multiplied by
β in Eq. 18.
Finally we notice how the choice of β0 and p0 is com-
pletely free. As long as they lay inside the range of tem-
peratures and pressures that we aim at sampling, no mat-
ter what thermodynamic conditions we start from at con-
vergence we will sample the same configurational space.
However, when the target range is very broad, choosing
β0 and p0 roughly at the center can help to speed up
convergence.


<!-- doc_13b0ef8e9a95:p007:b004 | body_candidate | candidate_not_approved -->

Example: Chignolin


<!-- doc_13b0ef8e9a95:p007:b005 | body_candidate | candidate_not_approved -->

As an example of a multithermal-multibaric simulation
we consider the miniprotein chignolin (CLN025) with
CHARMM22* force field[57] and TIP3P water (about
2800 molecules), over a temperature range from Tmin =
270 K to Tmax = 800 K and a pressure range from
pmin = 1 bar to pmax = 4000 bar. The velocity-rescaled
thermostat[58] is set at T0 = 500 K and the Parrinello-
Rahman barostat[59] at p0 = 2000 bar. The ∆Fn(β, p)
estimates and the bias are updated every 500 simula-
tion steps (1 ps). The N{β} temperature steps and N{p}
pressure steps are chosen automatically based on a short
100 ps unbiased run. This results in 92 steps in temper-
ature and 26 in pressure, for a total of N{β,p} = 2392
points. In order to avoid the region of low pressure and


<!-- doc_13b0ef8e9a95:p007:b006 | body_candidate | candidate_not_approved -->

high temperature where water could evaporate, we dis-
card any (β, p)-point laying below the line from (500 K,
1 bar) and (800 K, 1000 bar). In this way 91 (β, p)-points
are discarded.
The simulation is performed in parallel using 40 mul-
tiple walkers, and runs for a total of 300 ns of which
roughly 10 ns are needed to converge the bias. Also in
this case we use GROMACS patched with PLUMED.
In Fig. 2a we show the distribution sampled in the
energy-volume space, while in Fig. 2b the corresponding
effective sample size neffis plotted, as a function of tem-
perature and pressure and rescaled over the total number
of samples n. The neff/n is not perfectly uniform, but it
has the same order of magnitude over the whole target
region.
On the right, Fig. 2c, we show for one of the
40 replicas the energy and volume trajectory, together
with the trajectory of the Cα-RMSD to the experimen-
tal NMR structure[60].
In Fig. 3 we show the chignolin folded fraction at the
different temperatures and pressures we targeted. The
folded fraction is defined as in Ref. 61, using a dual-
cutoffon the Cα-RMSD based on the CLN025 exper-
imental NMR structure. A configuration is considered
folded when the RMSD goes below 0.1 nm, and unfolded
when it goes above 0.4 nm. In the inset we compare our
results with those of Ref. 61, that considered a smaller
temperature range at standard pressure. The confidence
interval of our estimate is calculated with the block anal-
ysis described in Appendix A.
The stability diagram of chignolin (Fig. 3) does not
present striking features, in qualitative agreement with
Ref. 62. However, it has been recently shown[63] that


## PDF第8页 · article


<!-- doc_13b0ef8e9a95:p008:b001 | caption_candidate | candidate_not_approved -->

FIG. 2. Multithermal-multibaric simulation of chignolin. (a) Sampled target distribution in the CV space of potential energy
and volume. (b) Relative effective sample size at different temperatures and pressures. The bottom corner of high temperatures
and low pressures is excluded from the target to avoid vaporization of the system. (c) Time evolution of the two biased CVs
and of the Cα-RSMD for one of the 40 walkers. An RMSD threshold between folded and unfolded is highlighted with a dashed
line.


<!-- doc_13b0ef8e9a95:p008:b002 | body_candidate | candidate_not_approved -->

other miniprotein can have a non-trivial phase diagram,
with unfolding both at low temperature and at high pres-
sure.


<!-- doc_13b0ef8e9a95:p008:b003 | body_candidate | candidate_not_approved -->

C.
Thermodynamic Integration


<!-- doc_13b0ef8e9a95:p008:b004 | body_candidate | candidate_not_approved -->

Another interesting application of our method is its
use for performing thermodynamic integration[64]. Let’s
consider a system with reduced potential energy u0(x)
and free energy F0 = −log Z0 and another similar system
with potential u1(x) and free energy F1. We are inter-
ested in calculating the free energy difference ∆F0→1 =
F1 −F0, for instance because we know the free energy of
one of the two systems and in this way we can retrieve
the other one. The key idea of thermodynamic integra-
tion is to define a ladder of intermediate systems with
reduced potentials uλ(x) and 0 < λ < 1, to connect the
two systems.
The free energy difference ∆F0→1 to go
from the u0 system to the u1 can be calculated via the
following integral:


<!-- doc_13b0ef8e9a95:p008:b006 | body_candidate | candidate_not_approved -->

1
Z


<!-- doc_13b0ef8e9a95:p008:b008 | body_candidate | candidate_not_approved -->

∂uλ(x)


<!-- doc_13b0ef8e9a95:p008:b005 | body_candidate | candidate_not_approved -->

∆F0→1 =


<!-- doc_13b0ef8e9a95:p008:b011 | body_candidate | candidate_not_approved -->

uλ
dλ .
(19)


<!-- doc_13b0ef8e9a95:p008:b009 | body_candidate | candidate_not_approved -->

∂λ


<!-- doc_13b0ef8e9a95:p008:b007 | body_candidate | candidate_not_approved -->

0


<!-- doc_13b0ef8e9a95:p008:b012 | body_candidate | candidate_not_approved -->

Typically individual simulations are run using uλ(x)
for different values of λ and the ensemble average
D
∂uλ(x)


<!-- doc_13b0ef8e9a95:p008:b013 | body_candidate | candidate_not_approved -->

∂λ
E


<!-- doc_13b0ef8e9a95:p008:b014 | body_candidate | candidate_not_approved -->

uλ
is estimated for each of them.
Then the


<!-- doc_13b0ef8e9a95:p008:b015 | body_candidate | candidate_not_approved -->

integration in Eq. (19) can be carried out numerically,
e.g. using the trapezoid rule or a Gaussian quadrature.
The most common way to define the intermediate
states uλ(x) is via a linear interpolation


<!-- doc_13b0ef8e9a95:p008:b016 | body_candidate | candidate_not_approved -->

uλ(x) = u0(x) + λ∆u(x) ,
(20)


<!-- doc_13b0ef8e9a95:p008:b017 | body_candidate | candidate_not_approved -->

where ∆u(x) ≡u1(x) −u0(x).
In this case we have
∂uλ/∂λ = ∆u.
In the spirit of the present paper, we aim at perform-
ing a single simulation that samples all values of λ si-
multaneously. It is then possible to reweight for any λ
and calculate the integral in Eq. (19). Thus we simu-
late the system at u0(x) and build a target p{λ}(x) as in
Eq. (3) using N{λ} λ-points in the interval 0 < λ < 1.
The OPES iterative equations, Eqs. (10) and (11), can be
written using the expansion CVs ∆uλ = λ∆u as defined
in Eq. (20).
Finally we notice that thermodynamic integration can
be performed using interpolation schemes different from
the linear one, and our method is general and can be ap-
plied also in those scenarios, simply by properly defining
the expansion CVs ∆uλ(x).


<!-- doc_13b0ef8e9a95:p008:b018 | body_candidate | candidate_not_approved -->

Example: TIP4P Water to Lennard-Jones


<!-- doc_13b0ef8e9a95:p008:b019 | body_candidate | candidate_not_approved -->

We now use the thermodynamic integration formalism
described above to calculate the free energy of TIP4P


## PDF第9页 · article


<!-- doc_13b0ef8e9a95:p009:b001 | caption_candidate | candidate_not_approved -->

FIG. 3.
The fraction folded of chignolin estimated from
the multithermal-multibaric simulation. The inset shows the
same quantity over a smaller range of temperatures at 1 bar
(highlighted with a gray box), in order to compare it with the
reference results from Lindorff-Larsen et al.[61].


<!-- doc_13b0ef8e9a95:p009:b002 | body_candidate | candidate_not_approved -->

water, relative to a reference Lennard-Jones system. The
TIP4P potential energy (UT IP 4P ) is made of an electro-
static energy term and a van der Waals type interaction
between the oxygens described by a Lenard-Jones po-
tential (ULJ). The free energy of a Lennard-Jones fluid
with the same ULJ potential has been fit to an equation of
state and thus is a good reference[65]. For the simulations
we use the LAMMPS[66] molecular dynamics software,
patched with PLUMED. We perform an NVT canonical
simulation at 443 K using the TIP4P water potential,
thus u0(x) = βUT IP 4P (x), with N = 384 molecules. The
reference system is characterized by u1(x) = βULJ(x).


<!-- doc_13b0ef8e9a95:p009:b003 | body_candidate | candidate_not_approved -->

Being β a constant, we consider as collective variable
∆U(x) ≡ULJ(x) −UT IP 4P (x), and write the bias ac-
cording to Eq. (8):


<!-- doc_13b0ef8e9a95:p009:b007 | body_candidate | candidate_not_approved -->

λ
e−λβ∆U+∆F (λ)
!


<!-- doc_13b0ef8e9a95:p009:b005 | body_candidate | candidate_not_approved -->

1
N{λ}


<!-- doc_13b0ef8e9a95:p009:b006 | body_candidate | candidate_not_approved -->

X


<!-- doc_13b0ef8e9a95:p009:b004 | body_candidate | candidate_not_approved -->

v(∆U) = −log


<!-- doc_13b0ef8e9a95:p009:b008 | body_candidate | candidate_not_approved -->

.
(21)


<!-- doc_13b0ef8e9a95:p009:b009 | body_candidate | candidate_not_approved -->

From a short 20 ps unbiased run we obtain with the usual
automatic procedure (Sec. V) 30 equispaced points in the
interval 0 < λ < 1, that define our target distribution.
The evolution of ∆U as a function of simulation time is
shown in Fig. 4a. There is an initial transient of about
3 ns until the bias potential is optimized and then the
system diffuses freely. This has to be compared with a
simulation for a given value of λ in which the fluctuations
of ∆U would be very small. From this simulation the
integrand
D
∂uλ(x)


<!-- doc_13b0ef8e9a95:p009:b010 | body_candidate | candidate_not_approved -->

∂λ
E


<!-- doc_13b0ef8e9a95:p009:b011 | body_candidate | candidate_not_approved -->

uλ
= β⟨∆U⟩λ can be calculated via


<!-- doc_13b0ef8e9a95:p009:b012 | body_candidate | candidate_not_approved -->

reweighting, Eq. (12),


<!-- doc_13b0ef8e9a95:p009:b013 | body_candidate | hold -->

⟨∆U⟩λ =
Pn
k ∆Uk wk(λ)
Pn
k wk(λ)
,
(22)


<!-- doc_13b0ef8e9a95:p009:b014 | body_candidate | candidate_not_approved -->

where ∆Uk = ULJ(xk) −UT IP 4P (xk) and wk(λ) =


<!-- doc_13b0ef8e9a95:p009:b015 | body_candidate | candidate_not_approved -->

e−λβ∆Uk+v(k)
k−1. The values of ⟨∆U⟩λ thus calculated are
shown in Fig. 4b. Using these results and Eq. (19) we find
a free energy difference ∆FT IP 4P →LJ = FLJ −FT IP 4P =
7.00(1) (NkBT units) in agreement with the result re-
ported in Ref. 33.


<!-- doc_13b0ef8e9a95:p009:b016 | body_candidate | candidate_not_approved -->

VI.
BEYOND LINEARITY:
MULTIUMBRELLA ENSEMBLE


<!-- doc_13b0ef8e9a95:p009:b017 | body_candidate | candidate_not_approved -->

We consider now another important kind of expanded
ensemble, namely the one obtained by combining all
the different windows of a typical umbrella sampling
simulation[18]. We will refer to such an ensemble as mul-
tiumbrella ensemble.
Multiple windows umbrella sampling[32] allows for the
free energy surface (FES) reconstruction along some col-
lective variable s = s(x), that can be the reaction co-
ordinate or some slow mode of the system.
Typically
one simulates multiple copies of the system, each one
with a parabolic bias potential centered at a different sλ-
point, in such a way that the resulting probability distri-
butions have an overlap and cover the whole CV range.
Post-processing via WHAM[34] or other methods is then
needed to combine the data in a single FES estimate.
Here instead we aim at sampling all the umbrella win-
dows in the same simulation via a single global potential,
and obtain the FES with the simple reweighting scheme
described in Sec IV B, without further post-processing.
Given a system with reduced potential u0(x) and equi-
librium Boltzmann distribution P0(x), we can write the
reduced potential of each umbrella window as uλ(x) =
u0(x) + ∆uλ(x), with expansion CVs


<!-- doc_13b0ef8e9a95:p009:b018 | body_candidate | candidate_not_approved -->

∆uλ(x) = (s(x) −sλ)2


<!-- doc_13b0ef8e9a95:p009:b019 | body_candidate | candidate_not_approved -->

2σ2
.
(23)


<!-- doc_13b0ef8e9a95:p009:b020 | body_candidate | hold -->

The associated probability distribution is Pλ(x)
∝
P0(x)Gσ(s(x), sλ), where Gσ(s, sλ) is a Gaussian of
width σ centered in sλ. The resulting expanded target
p{λ}(x) =
1
N{λ}
P


<!-- doc_13b0ef8e9a95:p009:b021 | body_candidate | candidate_not_approved -->

λ Pλ(x) is clearly not linear in λ, and
in fact requires an extra parameter σ to be defined. The
width σ can in principle vary with λ, but we consider
here only the case of uniform umbrellas.
Since the expansion CVs, Eq. (23), depend on x only
through s = s(x), it is natural to write the bias as a
function of the s CV


<!-- doc_13b0ef8e9a95:p009:b023 | body_candidate | candidate_not_approved -->

1
N{λ}


<!-- doc_13b0ef8e9a95:p009:b026 | body_candidate | candidate_not_approved -->

2σ2
+∆F (sλ)
!


<!-- doc_13b0ef8e9a95:p009:b025 | body_candidate | candidate_not_approved -->

λ
e−
(s−sλ)2


<!-- doc_13b0ef8e9a95:p009:b024 | body_candidate | candidate_not_approved -->

X


<!-- doc_13b0ef8e9a95:p009:b022 | body_candidate | candidate_not_approved -->

v(s) = −log


<!-- doc_13b0ef8e9a95:p009:b027 | body_candidate | candidate_not_approved -->

.
(24)


<!-- doc_13b0ef8e9a95:p009:b028 | body_candidate | candidate_not_approved -->

Contrary to the linear case, in this multiumbrella case
both the bias v(s) and the free energy differences


## PDF第10页 · article


<!-- doc_13b0ef8e9a95:p010:b001 | caption_candidate | candidate_not_approved -->

FIG. 4. Calculation of the free energy of liquid TIP4P water using a single-simulation thermodynamic integration. (a) Evolution
of the collective variable ∆U as a function of simulation time. (b) Integrand for the thermodynamic integration obtained through
reweighting.


<!-- doc_13b0ef8e9a95:p010:b002 | body_candidate | candidate_not_approved -->

∆F(s) = −log⟨Gσ(s(x), s)⟩u0 are expressed as functions
of the same CV.
The N{λ} sλ-points can be chosen to be uniformly dis-
tributed in the desired ∆s = smax −smin interval, in such
a way to be at most at a distance of σ, ensuring over-
lap between contiguous Pλ. For a small enough σ, the
estimate ∆Fn(s) converges precisely to the free energy
surface (FES), while if σ is too broad there will be small
artifacts, similarly to what happens when a too broad
bandwidth is used in kernel density estimation.
It is instructive to consider the marginal of the target
probability with respect to the CV, p{λ}(s). In the limit
of infinitely small σ and thus infinitely large N{λ}, the
multiumbrella target p{λ}(s) is a uniform flat distribution
over the ∆s interval.
In the opposite limit, of a very
broad σ, the target distribution will look like the original,
hard-to-sample P0. As a rule of thumb σ should be as
small as the smallest features of the FES we are interested
in.
We notice that this is the same criterion used to
chose the σ parameter in metadynamics[67], and it can
typically be guessed from a short unbiased run. For this
reason we prefer to use as parameter σ instead of the
more commonly used strength of the harmonic umbrella
potential K = 1/σ2[32].
In some cases it proved useful to introduce two small
modifications to make the multiumbrella iterative opti-
mization scheme more robust. We leave the explanation
of them to Appendix B, since they have not been neces-
sary for the examples presented in the paper.
For simplifying the exposition we presented the pro-
cedure in case of a 1D CV, but it is straightforward to
extend it to higher dimension, by using multidimensional
Gaussians and placing the sλ-points on an appropriate
multidimensional grid. When dealing with higher dimen-
sions it might be interesting to use some more elaborate
shapes for the umbrellas, e.g. a Gaussian mixture in a


<!-- doc_13b0ef8e9a95:p010:b003 | body_candidate | candidate_not_approved -->

similar but complementary way to Ref. 68, or to follow a
specific path, as in Ref. 69.


<!-- doc_13b0ef8e9a95:p010:b004 | body_candidate | candidate_not_approved -->

Example: Double-well Model


<!-- doc_13b0ef8e9a95:p010:b005 | body_candidate | candidate_not_approved -->

As an example for the multiumbrella ensemble we con-
sider a Langevin dynamics on a 2D model potential[70]
using as CV the x coordinate only, Fig. 5a. Such CV
is suboptimal, in the sense that it does not include all
the slow modes of the system, and can be problematic
when performing standard umbrella sampling with mul-
tiple windows. For instance the window centered at x = 0
cannot be efficiently sampled in a single simulation, since
it presents a barrier along y. With our approach this sub-
optimality only causes a slower convergence, but does not
constitute a problem, and no extra care is required to
handle it.
Figure 5b shows how the target distribution changes
for different σ choices, expressed in units of the unbiased
standard deviation in the basins, σ0 ≈0.18 . The FES
estimate could be directly obtained from the ∆Fn(s), but
in the case of large σ this would lead to an estimate in
which features are oversmoothed (see SM). As a general
rule it is better to estimate the FES via the reweighting
procedure.
In the supplemental material we provide all the simula-
tion details and show the convergence of the free energy,
comparing it to well-tempered OPES and metadynam-
ics.
While in metadynamics and well-tempered OPES
the bias is constructed in such a way to push the sys-
tem out of the visited areas, with multiumbrella OPES
we are forcing the system to stay in a chosen CV region.
Despite this difference in both cases we have similar tar-
get distributions and the resulting sampling allows us to
reconstruct the FES.


## PDF第11页 · article


<!-- doc_13b0ef8e9a95:p011:b001 | caption_candidate | candidate_not_approved -->

FIG. 5. Double-well model in the multiumbrella ensemble. (a) Potential energy of the double-well 2D model system, and its
free energy along the x coordinate. (b) Multiumbrella target distribution, for different values of umbrella width σ. The black
dotted line is the unbiased probability distribution P0(x).


<!-- doc_13b0ef8e9a95:p011:b002 | body_candidate | candidate_not_approved -->

A.
Combining Thermodynamic and
Order Parameter Expansions


<!-- doc_13b0ef8e9a95:p011:b003 | body_candidate | candidate_not_approved -->

An important characteristic of the present scheme is
that it allows for a straightforward combination of dif-
ferent expanded ensembles.
In particular it allows for
a rigorous and efficient combination of thermodynamic
generalized ensembles with enhanced sampling along a
system-specific order parameter.
To understand why this is important one can think
about a first order phase transition, where there is a ki-
netic bottleneck between the two phases that is responsi-
ble of an ergodicity problem. Increasing the temperature
typically changes the relative stability of the two phases,
but the free energy barrier separating them might remain
high along the whole coexistence line, thus making con-
vergence very slow. A possible solution is to identify a
suitable order parameter and biasing it to increase the
transition probability.
Combining the two approaches
might actually outperform both[71, 72].
This kind of
combination can be useful not only for phase transitions,
for instance also in alchemical free energy calculations an
open problem is how to properly handle barriers orthog-
onal to the transformation[73].
We have already cited some hybrid methods that com-
bine a replica-exchange approach with metadynamics, in
order to enhance the sampling both along a thermody-
namic quantity and an order parameter[10–13, 71].
A
non-hybrid approach has been first proposed with multi-
dimensional replica exchange[18], but it has the drawback
of requiring a sometimes impractical number of parallel
replicas, due to the multidimensionality of the expan-


<!-- doc_13b0ef8e9a95:p011:b004 | body_candidate | candidate_not_approved -->

sion. With OPES we can sample the same target distri-
bution of multidimensional replica exchange, but using
a bias potential and without requiring a minimum num-
ber of parallel replicas.
In developing our method we
followed the footsteps of another non-hybrid approach
that has been recently proposed by our group, using the
VES formalism and a custom target distribution[40, 74].
Compared to the very flexible and customizable VES ap-
proach, OPES has the advantage of having much fewer
free parameters and thus being simpler to set up and use.


<!-- doc_13b0ef8e9a95:p011:b005 | body_candidate | candidate_not_approved -->

Example: Sodium


<!-- doc_13b0ef8e9a95:p011:b006 | body_candidate | candidate_not_approved -->

We consider here as an example the calculation of the
liquid-bcc phase diagram of a model of sodium[75], the
same studied in Ref. 40. We will sample the liquid and
solid phase over a range of temperatures and pressures,
using a recently proposed order parameter s, called envi-
ronment similarity collective variable[40]. Such CV pro-
vides a measure of the crystallinity of the system, by
comparing the local environment of the atoms to a refer-
ence one. For this reason we will refer to it as crystallinity
CV, but it is actually more general and can be used to
describe a variety of phase transitions[74, 76].
Using LAMMPS patched with PLUMED, we perform
NPT simulations, u0(x) = β0U(x) + β0p0V (x). We can
write the OPES equations, Eqs. (10) and Eqs. (11), via
the following expansion CVs


<!-- doc_13b0ef8e9a95:p011:b007 | body_candidate | candidate_not_approved -->

∆uβ,p,s(x) = (β −β0)U(x)+(βp−β0p0)V + (s(x) −s)2


<!-- doc_13b0ef8e9a95:p011:b008 | body_candidate | candidate_not_approved -->

2σ2
.


<!-- doc_13b0ef8e9a95:p011:b009 | body_candidate | candidate_not_approved -->

(25)


## PDF第12页 · article


<!-- doc_13b0ef8e9a95:p012:b001 | body_candidate | candidate_not_approved -->

The free energy estimates ∆Fn(β, p, s) are expressed as
a function of the inverse temperature β, the pressure p
and the crystallinity CV s. The bias v = v(U, V, s), is
expressed as a function of the potential energy U, the
volume V and the crystallinity CV s.
The simulation is performed with 250 atoms at T0 =
400 K and p0 = 0.5 GPa (5 kbar), using 4 multiple walk-
ers that share the same bias and contribute to the same
ensemble averages to update the ∆Fn(β, p, s) estimate.
The aim is to sample liquid and solid configurations in
the temperature range from 350 K to 450 K and pressures
from 0 GPa to 1 GPa (10 kbar). The uniform grid over
β and p to define the target distribution is automatically
generated from a short 100 ps unbiased run, and consists
of 4 temperature steps and 8 pressure steps. We chose as
σ for the multiumbrella target a value of about 2.5 times
the unbiased standard deviation in the basins, and it de-
termines the presence of 26 umbrellas uniformly placed
between smin = 0 (liquid) and smax = 1 (solid). In total
the ∆Fn(β, p, s) to be estimated are 4 × 8 × 26 = 832.
After less than 3 ns the bias is practically converged,
but the simulation is kept running until a total combined
time of 100 ns, in order to collect enough statistic for a
smooth reweighting.
In Fig. 6a we show the points sampled in the CV space
during the simulation, colored according to the value of
the bias potential v(U, V, s). We can clearly distinguish
the hourglass shape described in Ref. 40.
In Fig. 6b
we see the same trajectory plotted on the energy-volume
plane. For comparison we show the configuration sam-
pled in an unbiased simulation at a single temperature
and pressure, in which the system remains all the time
in the bcc crystal phase.
We can define the free energy difference between the
two phases as in Ref. 40:


<!-- doc_13b0ef8e9a95:p012:b002 | body_candidate | hold -->

∆Fliq→bcc(T, p) = −log
⟨χs∈[0.5,1]⟩T,p


<!-- doc_13b0ef8e9a95:p012:b004 | body_candidate | hold -->


,
(26)


<!-- doc_13b0ef8e9a95:p012:b003 | body_candidate | candidate_not_approved -->

⟨χs∈[0,0.5]⟩T,p


<!-- doc_13b0ef8e9a95:p012:b005 | body_candidate | candidate_not_approved -->

where χ is a characteristic function, equal to 1 if the
variable is in the proper range and 0 otherwise, and ⟨·⟩T,p
is the ensemble average at temperature T and pressure
p.
In Fig. 7a we show ∆Fliq→bcc(T, p) obtained by
reweighting at different temperatures and pressures. The
coexistence line ∆Fliq→bcc(T, p) = 0 is shown with a dot-
ted gray line.
On the right side, Fig. 7b, we provide
the free energy surface as a function of the CV, F(s), at
different thermodynamic conditions. Error bars are cal-
culated with a weighted block average (Appendix A) and
all the results are in agreement with Ref. 40, see SM.
It is important to notice that while the relative sta-
bility between liquid and solid changes across the range
considered here, the probability of being in the transi-
tion state between the two is always extremely small, as
can be seen from the high FES values around s = 0.5 in
Fig. 7b. By actively biasing the CV s we allow the system
to efficiently sample the transition region as well, and this


<!-- doc_13b0ef8e9a95:p012:b006 | body_candidate | candidate_not_approved -->

makes it possible to quickly converge the multithermal-
multibaric simulation despite the presence of a first order
phase transition.


<!-- doc_13b0ef8e9a95:p012:b007 | body_candidate | candidate_not_approved -->

VII.
ABOUT THE OPTIMAL
TARGET DISTRIBUTION


<!-- doc_13b0ef8e9a95:p012:b008 | body_candidate | candidate_not_approved -->

Before reaching the conclusion of the paper we would
like to add a final remark. At the beginning of Sec. IV
we presented the non-weighted expanded ensemble target
distribution, p{λ}(x) =
1
N{λ}
P


<!-- doc_13b0ef8e9a95:p012:b009 | body_candidate | candidate_not_approved -->

λ Pλ(x). It is reasonable
to wonder if this is an optimal target and in which sense.
We argue here that the effective sample size can be used
to define an optimality criterion.


<!-- doc_13b0ef8e9a95:p012:b010 | body_candidate | candidate_not_approved -->

Let’s say our goal is to sample from a generalized en-
semble that contains all the relevant microscopical con-
figurations for a give range of the parameter λ. While
the expanded target distribution p{λ}(x), Eq. (3), fulfills
such goal, there are in principle other possible choices.


<!-- doc_13b0ef8e9a95:p012:b011 | body_candidate | candidate_not_approved -->

It is useful to look at the special case of multicanoni-
cal ensembles, that has a long history (see also Sec. V A).
In this context various different target distributions have
been used, other than the non-weighted expanded ensem-
bles one. One option is to have a uniform sampling in
the energy[22, 23, 39], another one is to have a uniform
sampling in the entropy[26], and a third one is to define
the target by integrating the probability over the tem-
perature, as in Refs. 30, 43. In this last approach one
often approximates the integral with a sum, and effec-
tively uses a target similar to our, Eq. (3), which is also
the one used in temperature replica exchange. Another
interesting perspective is presented in Ref. 77, where a
Riemann metric is introduced to define optimality.


<!-- doc_13b0ef8e9a95:p012:b012 | body_candidate | candidate_not_approved -->

We believe that if our goal is to reweight at differ-
ent temperatures, then the optimal target distribution is
the one that yields the highest possible uniform effective
sample size over the whole considered ∆λ range. Here
we will not further explore such optimal target distribu-
tion nor dig deeper in the definition of effective sample
size. However, simply by defining this criterion we can
notice that one should not see the sum in Eq. (3) as an
approximation to an integral. As a matter of fact, using
as few as possible intermediate λ-points brings us closer
to this optimal target than having more, at least in the
systems we studied (see SM).


<!-- doc_13b0ef8e9a95:p012:b013 | body_candidate | candidate_not_approved -->

It might also be the case that one is not interested in
obtaining statistic for the whole ∆λ range, but only for a
subset of λ-states. In this case the optimal target would
be the one that maximizes the effective sample size for
those λ-states while ensuring ergodicity.
According to
this criterion we argued in Ref. 3 that the well-tempered
target is better than a uniform one, since it allows for
an ergodic sampling while providing a higher neff/n ratio
and avoids unimportant high free energy regions.


## PDF第13页 · article


<!-- doc_13b0ef8e9a95:p013:b001 | caption_candidate | candidate_not_approved -->

FIG. 6. Configurations of sodium sampled during the multithermal-multibaric-multiumbrella simulation. (a) The points are
colored accordingly to the value of the bias v(U, V, s).
(b) The points are shown in the energy-volume space and colored
accordingly to the value of the crystallinity CV s. As reference we also show in grey the region sampled during an unbiased
simulation in the bcc phase.


<!-- doc_13b0ef8e9a95:p013:b002 | caption_candidate | candidate_not_approved -->

FIG. 7.
Phase equilibrium of liquid and solid (bcc) sodium using a combination of thermodynamic and order parameter
expansions. (a) Free energy difference between the phases, ∆Fliq→bcc, at different thermodynamic conditions. The coexistence
line is shown as a grey dashed line. (b) Free energy surfaces as a function of the crystallinity CV, for three representative
thermodynamic conditions. Error bars are smaller than the line width.


<!-- doc_13b0ef8e9a95:p013:b003 | body_candidate | candidate_not_approved -->

VIII.
CONCLUSION


<!-- doc_13b0ef8e9a95:p013:b004 | body_candidate | candidate_not_approved -->

In this paper we presented a general framework that
provides a unified approach to enhanced sampling. To
implement our method we leveraged the iterative scheme
of OPES, an enhanced sampling method based on the
construction of a bias potential along a set of col-
lective variables,
that was originally introduced for
metadynamics-like sampling.
We showed how this ap-
proach can be used to sample the same expanded ensem-
bles typically sampled by a different family of enhanced


<!-- doc_13b0ef8e9a95:p013:b005 | body_candidate | candidate_not_approved -->

sampling methods.
We also introduced the concept of expansion CVs,
∆uλ(x), that can be used to fully characterize a non-
weighted expanded target distribution p{λ}(x), Eq. (3),
together with the free energy differences to be iteratively
estimated, Eq. (5), and the target bias, Eq. (8).
We then presented various examples of the application
of the method to sample the most common expanded en-
sembles. These ensembles are summarized in Tab. I. In
particular we have shown how OPES can be used to en-
hance at the same time temperature-related fluctuations


## PDF第14页 · article


<!-- doc_13b0ef8e9a95:p014:b001 | body_candidate | candidate_not_approved -->

and a system-specific order parameter, Sec. VI A.
We notice that in defining the target distribution
ptg(x) we consider only the positional degrees of freedom,
and not the atomic velocities. Thus the ensembles sam-
pled by our method are not identical to the ones sampled
for instance by replica exchange, even though the target
distribution is the same. In fact the two methods sam-
ple the same configuration space, but a different velocity
space.
This does not have an effect on any statistical
average of observables that are function of the coordi-
nates only, but might be an interesting point for further
research.
In the future it would be interesting to combine ex-
panded target distributions with well-tempered-like dis-
tributions, which can scale better with higher dimension-
ality. Also weighted expanded targets might be of inter-
est, where each sub-ensemble λ has a specific different
normalized weight. More generally, we believe that our
perspective of focusing on the target distribution has fur-
ther potential that should be explored.


<!-- doc_13b0ef8e9a95:p014:b002 | body_candidate | candidate_not_approved -->

DATA AVAILABILITY STATEMENT


<!-- doc_13b0ef8e9a95:p014:b003 | body_candidate | candidate_not_approved -->

The method is implemented in the open source
PLUMED enhanced sampling library[56], and will be
available as a contributed module called OPES. All the
input files and post-processing scripts used for this pa-
per are openly available on the PLUMED-NEST[78]
(www.plumed-nest.org plumID:20.022), and in the Ma-
terials Cloud Archive (www.materialscloud.org mate-
rialscloud:2020.81), where also the trajectories of the sim-
ulations are stored.


<!-- doc_13b0ef8e9a95:p014:b004 | back_matter_candidate | hold -->

ACKNOWLEDGMENTS


<!-- doc_13b0ef8e9a95:p014:b005 | back_matter_candidate | hold -->

The authors thank Riccardo Capelli and Sandro Bot-
taro for useful discussions, and Andrea Rizzi for helpful
feedback on the manuscript.
This research was supported by the NCCR MAR-
VEL, funded by the Swiss National Science Founda-
tion, and European Union Grant No. ERC-2014-AdG-
670227/VARMET. P.M.P. acknowledges support from
the Swiss National Science Foundation through an Early
Postdoc.Mobility fellowship.
Calculations were carried
out on Euler cluster at ETH Zurich and in Swiss Na-
tional Supercomputing Center (CSCS) cluster Piz Daint.


<!-- doc_13b0ef8e9a95:p014:b006 | body_candidate | candidate_not_approved -->

Appendix A: Weighted Block Average


<!-- doc_13b0ef8e9a95:p014:b007 | body_candidate | candidate_not_approved -->

It is well know that when performing molecular dynam-
ics one should take into account for the time correlation
of the samples in order to compute the uncertainty of
a given estimate. Methods such as block averaging[79]
are commonly used to properly handle this. The effect


<!-- doc_13b0ef8e9a95:p014:b008 | body_candidate | candidate_not_approved -->

of such time correlation is to make the sample size ef-
fectively smaller, thus simply taking the square root of
the variance divided by the number of samples would un-
derestimate the actual uncertainty. When dealing with
weighted samples, as it is the case when a bias poten-
tial is used, the effective sample size is further reduced
by the presence of these weights.
We must take into
account also for this effect when we perform block av-
eraging. We report here the protocol that we follow to
estimate uncertainties, which is the same as the one pre-
sented in Ref 52, but here we highlight the role played
by the effective sample size.
We are interested in estimating the ensemble average
of an observable O = O(x) from a biased ensemble


<!-- doc_13b0ef8e9a95:p014:b009 | body_candidate | hold -->

⟨O⟩≈ˆO =
Pn
k=1 Okwk
Pn
k=1 wk
,
(A1)


<!-- doc_13b0ef8e9a95:p014:b010 | body_candidate | candidate_not_approved -->

where wk are the weights due to the bias potential, as in
Eq. (12). In order to estimate the uncertainty we divide
the data into M sub-sets or blocks, each containing an
equal number of samples n/M. We then calculate the
estimate ˆOi from each block, via a weighted average, and
also the weight of the ith block


<!-- doc_13b0ef8e9a95:p014:b012 | body_candidate | candidate_not_approved -->

i(n/M)
X


<!-- doc_13b0ef8e9a95:p014:b013 | body_candidate | candidate_not_approved -->

k=(i−1)(n/M)
wk .
(A2)


<!-- doc_13b0ef8e9a95:p014:b011 | body_candidate | candidate_not_approved -->

Wi =


<!-- doc_13b0ef8e9a95:p014:b014 | body_candidate | candidate_not_approved -->

In this way the total estimate can be obtained as the
weighted average of the blocks,


<!-- doc_13b0ef8e9a95:p014:b015 | body_candidate | hold -->

ˆO =
PM
i=1 Wi ˆOi
PM
i=1 Wi
.
(A3)


<!-- doc_13b0ef8e9a95:p014:b016 | body_candidate | candidate_not_approved -->

Then according to the usual block average procedure we
estimate the unbiased variance between the blocks, that
in this case is a weighted variance:


<!-- doc_13b0ef8e9a95:p014:b018 | body_candidate | candidate_not_approved -->

PM
i=1 Wi( ˆOi −ˆO)2


<!-- doc_13b0ef8e9a95:p014:b017 | body_candidate | candidate_not_approved -->

σ2
O =
Meff
Meff−1


<!-- doc_13b0ef8e9a95:p014:b019 | body_candidate | candidate_not_approved -->

PM
i=1 Wi
,
(A4)


<!-- doc_13b0ef8e9a95:p014:b020 | body_candidate | candidate_not_approved -->

where instead of the total number of blocks M, we use
the effective block size Meff< M:


<!-- doc_13b0ef8e9a95:p014:b022 | body_candidate | hold -->

PM
i=1 Wi
2


<!-- doc_13b0ef8e9a95:p014:b021 | body_candidate | candidate_not_approved -->

Meff=


<!-- doc_13b0ef8e9a95:p014:b023 | body_candidate | hold -->

PM
i=1 W 2
i
,
(A5)


<!-- doc_13b0ef8e9a95:p014:b024 | body_candidate | candidate_not_approved -->

that is the same as Eq. (13).
The statistical error on
the ˆO estimate is then σO/√Meff. When the number of
blocks M is small, or when the weight Wi are unbalanced,
using M instead of Meffcan introduce a considerable un-
derestimate of the real uncertainty.
The usual block average procedure can then be car-
ried out, repeating the analysis using different number of
blocks M and looking for a plateau in the error estimate.


## PDF第15页 · article


<!-- doc_13b0ef8e9a95:p015:b001 | body_candidate | candidate_not_approved -->

TABLE I. Some of the most common expanded ensembles, together with the expansion collective variables ∆uλ(x) that define
the OPES target bias, Eq. (8), and the free energy differences ∆F(λ), Eq. (5). Each of the considered target biases can in turn
be expressed as a function of one or two CVs. It is also possible to easily combine these ensembles to form new ones, as shown
in Sec. VI A.


<!-- doc_13b0ef8e9a95:p015:b002 | body_candidate | hold -->

Target Ensemble
Expansion CVs
Parameters
CVs
Linearly Expanded
λ∆u(x)
{λ}
∆u(x)
Multicanonical
(β −β0)U(x)
{β}
U(x)
Multibaric
β0(p −p0)V (x)
{p}
V (x)
Multithermal-Multibaric
(β −β0)U(x) + (βp −β0p0)V (x)
{β, p}
U(x), V (x)
Multiumbrella
(s(x) −sλ)2/(2σ2)
{sλ}
s(x)


<!-- doc_13b0ef8e9a95:p015:b003 | body_candidate | candidate_not_approved -->

Appendix B: Improving Robustness for
the Multiumbrella Target


<!-- doc_13b0ef8e9a95:p015:b004 | body_candidate | candidate_not_approved -->

In order to make the iterative optimization scheme
more effective, in some cases it proved useful to intro-
duce two small modifications when targeting the mul-
tiumbrella ensemble.
When the iterative scheme starts, the first guess of
the ∆Fn(sλ) comes from just one single point, and is
thus very inaccurate for CV values far away from the
visited one. In particular it tends to become extremely
large, which causes the bias to be very strong in pushing
the system to the farthest sλ-value. This initial bias is
stronger the smaller the σ, and might even cause the
simulation to fail during the very first biased steps. To
avoid this, we can limit the initial value of the ∆Fn(sλ)
estimates to be always smaller than a given value, thus
∆F0(sλ) ≤∆E. This ∆E value can be set to be equal
to an estimate of the free energy barrier that has to be
overcome.
Thus, similarly to Ref. 3, we add an extra
optional parameter called “barrier”, that sets the value
of ∆E. This barrier guess does not have to be perfect and


<!-- doc_13b0ef8e9a95:p015:b006 | body_candidate | candidate_not_approved -->

[1] D. J. Earl and M. W. Deem, Parallel tempering: Theory,
applications, and new perspectives, Physical Chemistry
Chemical Physics 7, 3910 (2005).
[2] A. P. Lyubartsev, A. A. Martsinovski, S. V. Shevkunov,
and P. N. VorontsovVelyaminov, New approach to Monte
Carlo calculation of the free energy: Method of expanded
ensembles, The Journal of Chemical Physics 96, 1776
(1992).
[3] M. Invernizzi and M. Parrinello, Rethinking Metady-
namics: From Bias Potentials to Probability Distribu-
tions, The Journal of Physical Chemistry Letters 11,
2731 (2020), arXiv:1909.07250.
[4] A. Laio and M. Parrinello, Escaping free-energy min-
ima, Proceedings of the National Academy of Sciences
99, 12562 (2002).
[5] G. M. Torrie and J. P. Valleau, Monte Carlo free energy
estimates using non-Boltzmann sampling: Application to
the sub-critical Lennard-Jones fluid, Chemical Physics
Letters 28, 578 (1974).
[6] G. Torrie and J. Valleau, Nonphysical sampling distri-


<!-- doc_13b0ef8e9a95:p015:b005 | body_candidate | candidate_not_approved -->

a very rough estimate typically suffices. Also, we did not
observe significant change in the convergence speed, thus
we suggest to use this extra parameter only in case of an
initial failure of the simulation, due to a too strong initial
bias. The barrier parameter can in principle be used also
with types of expansion other than the multiumbrella
one, even though in those cases it might be less useful.
The second modification, comes from the observation
that, contrary to the previously considered expanded en-
sembles, the multiumbrella one is not granted to sample
the full unbiased distribution P0(x). This can be a prob-
lem for the iterative scheme, because all the ∆Fn(sλ)
use as reference the unbiased free energy F0 = −log Z0,
whose estimate can vary substantially if P0 is not prop-
erly sampled. Typically it should be easy to chose an
interval ∆s that contains all the s values relevant for P0,
but if this is not the case then the problem can be fixed by
simply adding P0 itself to the target distribution. To add
P0 to the target, it is sufficient to add an extra expansion
CV ∆u0(x) ≡0, that always returns zero.
In the examples presented in the paper we did not have
to use any of these two modifications.


<!-- doc_13b0ef8e9a95:p015:b007 | body_candidate | candidate_not_approved -->

butions in Monte Carlo free-energy estimation:
Um-
brella sampling, Journal of Computational Physics 23,
187 (1977).
[7] R. H. Swendsen and J.-S. Wang, Replica Monte Carlo
Simulation of Spin-Glasses, Physical Review Letters 57,
2607 (1986).
[8] E. Marinari and G. Parisi, Simulated Tempering: A New
Monte Carlo Scheme, Europhysics Letters (EPL) 19, 451
(1992).
[9] Y. Sugita and Y. Okamoto, Replica-exchange molecular
dynamics method for protein folding, Chemical Physics
Letters 314, 141 (1999).
[10] G. Bussi, F. L. Gervasio, A. Laio, and M. Parrinello, Free-
Energy Landscape for β Hairpin Folding from Combined
Parallel Tempering and Metadynamics, Journal of the
American Chemical Society 128, 13435 (2006).
[11] S. Piana and A. Laio, A Bias-Exchange Approach to Pro-
tein Folding, The Journal of Physical Chemistry B 111,
4553 (2007).
[12] M. Bonomi and M. Parrinello, Enhanced Sampling in the


## PDF第16页 · article


<!-- doc_13b0ef8e9a95:p016:b001 | body_candidate | candidate_not_approved -->

Well-Tempered Ensemble, Physical Review Letters 104,
190601 (2010), arXiv:0910.4914.
[13] M. Nava, R. Quhe, F. Palazzesi, P. Tiwary, and M. Par-
rinello, de Broglie Swapping Metadynamics for Quantum
and Classical Sampling, Journal of Chemical Theory and
Computation 11, 5114 (2015).
[14] C. Abrams and G. Bussi, Enhanced sampling in molec-
ular dynamics using metadynamics, replica-exchange,
and temperature-acceleration, Entropy 16, 163 (2014),
arXiv:1401.0387.
[15] Y. I. Yang, Q. Shao, J. Zhang, L. Yang, and Y. Q. Gao,
Enhanced sampling in molecular dynamics, The Journal
of Chemical Physics 151, 070902 (2019).
[16] L. Rosso, P. Min´ary, Z. Zhu, and M. E. Tuckerman, On
the use of the adiabatic molecular dynamics technique
in the calculation of free energy profiles, The Journal of
Chemical Physics 116, 4389 (2002).
[17] E. Darve and A. Pohorille, Calculating free energies using
average force, The Journal of Chemical Physics 115, 9169
(2001).
[18] Y. Sugita, A. Kitao, and Y. Okamoto, Multidimen-
sional replica-exchange method for free-energy calcula-
tions, The Journal of Chemical Physics 113, 6042 (2000).
[19] C. Micheletti, A. Laio, and M. Parrinello, Reconstructing
the Density of States by History-Dependent Metadynam-
ics, Physical Review Letters 92, 170601 (2004).
[20] M. Mezei, Adaptive umbrella sampling: Self-consistent
determination of the non-Boltzmann bias, Journal of
Computational Physics 68, 237 (1987).
[21] F. Wang and D. P. Landau, Efficient, Multiple-Range
Random Walk Algorithm to Calculate the Density of
States, Physical Review Letters 86, 2050 (2001).
[22] B. A. Berg and T. Neuhaus, Multicanonical algorithms
for first order phase transitions, Physics Letters B 267,
249 (1991).
[23] J. Lee, New Monte Carlo algorithm: Entropic sampling,
Physical Review Letters 71, 211 (1993).
[24] A. Barducci, G. Bussi, and M. Parrinello, Well-Tempered
Metadynamics:
A Smoothly Converging and Tunable
Free-Energy Method, Physical Review Letters 100,
020603 (2008), arXiv:0803.3861.
[25] A. D. White, J. F. Dama, and G. A. Voth, Designing Free
Energy Surfaces That Match Experimental Data with
Metadynamics, Journal of Chemical Theory and Com-
putation 11, 2451 (2015).
[26] B. Hesselbo and R. B. Stinchcombe, Monte Carlo Simula-
tion and Global Optimization without Parameters, Phys-
ical Review Letters 74, 2151 (1995).
[27] L. B. P´artay, A. P. Bart´ok, and G. Cs´anyi, Efficient Sam-
pling of Atomic Configurational Spaces, The Journal of
Physical Chemistry B 114, 10502 (2010).
[28] P. Liu, B. Kim, R. A. Friesner, and B. J. Berne, Replica
exchange with solute tempering: A method for sampling
biological systems in explicit water, Proceedings of the
National Academy of Sciences 102, 13749 (2005).
[29] G. Bussi, Hamiltonian replica exchange in GROMACS:
a flexible implementation, Molecular Physics 112, 379
(2014).
[30] Y. Q. Gao, An integrate-over-temperature approach for
enhanced sampling, The Journal of Chemical Physics
128, 064105 (2008).
[31] H. Nymeyer, Serial tempering without exchange, The
Journal of Chemical Physics 133, 114113 (2010).
[32] J. K¨astner, Umbrella sampling, Wiley Interdisciplinary


<!-- doc_13b0ef8e9a95:p016:b002 | body_candidate | candidate_not_approved -->

Reviews:
Computational Molecular Science 1, 932
(2011).
[33] C. Vega, E. Sanz, J. L. F. Abascal, and E. G. Noya,
Determination of phase diagrams via computer simula-
tion: methodology and applications to water, electrolytes
and proteins, Journal of Physics: Condensed Matter 20,
153101 (2008).
[34] S. Kumar, J. M. Rosenberg, D. Bouzida, R. H. Swend-
sen, and P. A. Kollman, The weighted histogram analy-
sis method for free-energy calculations on biomolecules.
I. The method, Journal of Computational Chemistry 13,
1011 (1992).
[35] O. Valsson and M. Parrinello, Variational Approach to
Enhanced Sampling and Free Energy Calculations, Phys-
ical Review Letters 113, 090601 (2014).
[36] P. Shaffer, O. Valsson, and M. Parrinello, Enhanced,
targeted sampling of high-dimensional free-energy land-
scapes using variationally enhanced sampling, with an
application to chignolin, Proceedings of the National
Academy of Sciences 113, 1150 (2016).
[37] M. Invernizzi, O. Valsson, and M. Parrinello, Coarse
graining from variationally enhanced sampling applied to
the GinzburgLandau model, Proceedings of the National
Academy of Sciences 114, 3370 (2017).
[38] J. Debnath, M. Invernizzi, and M. Parrinello, Enhanced
Sampling of Transition States, Journal of Chemical The-
ory and Computation 15, 2454 (2019).
[39] P. M. Piaggi and M. Parrinello, Multithermal-Multibaric
Molecular Simulations from a Variational Principle,
Physical Review Letters 122, 050601 (2019).
[40] P. M. Piaggi and M. Parrinello, Calculation of phase
diagrams in the multithermal-multibaric ensemble, The
Journal of Chemical Physics 150, 244119 (2019).
[41] L. Bonati, V. Rizzi, and M. Parrinello, Data-Driven Col-
lective Variables for Enhanced Sampling, The Journal of
Physical Chemistry Letters 11, 2998 (2020).
[42] D. Mandelli, B. Hirshberg, and M. Parrinello, Metady-
namics of Paths, Physical Review Letters 125, 026001
(2020).
[43] A. Martinsson, J. Lu, B. Leimkuhler, and E. Vanden-
Eijnden, The simulated tempering method in the infi-
nite switch limit with adaptive weight learning, Journal
of Statistical Mechanics: Theory and Experiment 2019,
013207 (2019).
[44] M. Reinhardt and H. Grubm¨uller, Determining Free En-
ergy Differences Through Variationally-Derived Interme-
diates, Journal of Chemical Theory and Computation
116, acs.jctc.0c00106 (2020), arXiv:1906.12124.
[45] J. Pfaendtner and M. Bonomi, Efficient Sampling of
High-Dimensional Free-Energy Landscapes with Paral-
lel Bias Metadynamics, Journal of Chemical Theory and
Computation 11, 5062 (2015).
[46] R. W. Zwanzig, HighTemperature Equation of State by
a Perturbation Method. I. Nonpolar Gases, The Journal
of Chemical Physics 22, 1420 (1954).
[47] P. Raiteri, A. Laio, F. L. Gervasio, C. Micheletti, and
M. Parrinello, Efficient Reconstruction of Complex Free
Energy Landscapes by Multiple Walkers Metadynamics ,
The Journal of Physical Chemistry B 110, 3533 (2006).
[48] S. Park, Comparison of the serial and parallel algorithms
of generalized ensemble simulations: An analytical ap-
proach, Physical Review E 77, 016709 (2008).
[49] B. K. Radak, D. Suh, and B. Roux, A generalized linear
response framework for expanded ensemble and replica


## PDF第17页 · article


<!-- doc_13b0ef8e9a95:p017:b001 | body_candidate | candidate_not_approved -->

exchange simulations, The Journal of Chemical Physics
149, 072315 (2018).
[50] A. Kong, J. S. Liu, and W. H. Wong, Sequential Impu-
tations and Bayesian Missing Data Problems, Journal of
the American Statistical Association 89, 278 (1994).
[51] L. Kish, Sampling Organizations and Groups of Unequal
Sizes, American Sociological Review 30, 564 (1965).
[52] G. Bussi and G. A. Tribello, Analyzing and Biasing
Simulations with PLUMED, in Biomolecular Simula-
tions: Methods and Protocols, edited by M. Bonomi and
C. Camilloni (Springer New York, New York, NY, 2019)
pp. 529–578, arXiv:1812.08213.
[53] M. J. Hartmann, Y. Singh, E. Vanden-Eijnden, and
G. M. Hocky, Infinite switch simulated tempering in force
(FISST), The Journal of Chemical Physics 152, 244120
(2020).
[54] M.
K.
Prakash,
A.
Barducci,
and
M.
Parrinello,
Replica Temperatures for Uniform Exchange and Effi-
cient Roundtrip Times in Explicit Solvent Parallel Tem-
pering Simulations, Journal of Chemical Theory and
Computation 7, 2025 (2011).
[55] M. J. Abraham, T. Murtola, R. Schulz, S. P´all, J. C.
Smith, B. Hess, and E. Lindahl, GROMACS: High per-
formance molecular simulations through multi-level par-
allelism from laptops to supercomputers, SoftwareX 1-2,
19 (2015).
[56] G. A. Tribello, M. Bonomi, D. Branduardi, C. Camilloni,
and G. Bussi, PLUMED 2: New feathers for an old bird,
Computer Physics Communications 185, 604 (2014).
[57] S. Piana, K. Lindorff-Larsen, and D. E. Shaw, How Ro-
bust Are Protein Folding Simulations with Respect to
Force Field Parameterization?, Biophysical Journal 100,
L47 (2011).
[58] G. Bussi, D. Donadio, and M. Parrinello, Canonical sam-
pling through velocity rescaling, The Journal of Chemical
Physics 126, 014101 (2007), arXiv:0803.4060.
[59] M. Parrinello and A. Rahman, Polymorphic transitions
in single crystals: A new molecular dynamics method,
Journal of Applied Physics 52, 7182 (1981).
[60] S. Honda, T. Akiba, Y. S. Kato, Y. Sawada, M. Seki-
jima, M. Ishimura, A. Ooishi, H. Watanabe, T. Odahara,
and K. Harata, Crystal Structure of a Ten-Amino Acid
Protein, Journal of the American Chemical Society 130,
15327 (2008).
[61] K. Lindorff-Larsen, P. Maragakis, S. Piana, M. P. East-
wood, R. O. Dror, and D. E. Shaw, Systematic Validation
of Protein Force Fields against Experimental Data, PLoS
ONE 7, e32131 (2012).
[62] H. Okumura, Temperature and pressure denaturation
of chignolin:
Folding and unfolding simulation by
multibaric-multithermal molecular dynamics method,
Proteins: Structure, Function, and Bioinformatics 80,
2397 (2012).
[63] B. Uralcan and P. G. Debenedetti, Computational Inves-
tigation of the Effect of Pressure on Protein Stability, The
Journal of Physical Chemistry Letters 10, 1894 (2019).


<!-- doc_13b0ef8e9a95:p017:b002 | body_candidate | candidate_not_approved -->

[64] D. Frenkel and B. Smit, Understanding molecular simu-
lation: from algorithms to applications, Vol. 1 (Academic
press, 2001).
[65] J. K. Johnson, J. A. Zollweg, and K. E. Gubbins,
The Lennard-Jones equation of state revisited, Molecular
Physics 78, 591 (1993).
[66] S. Plimpton, Fast Parallel Algorithms for Short-Range
Molecular Dynamics, Journal of Computational Physics
117, 1 (1995).
[67] O. Valsson, P. Tiwary, and M. Parrinello, Enhancing Im-
portant Fluctuations: Rare Events and Metadynamics
from a Conceptual Viewpoint, Annual Review of Physi-
cal Chemistry 67, 159 (2016).
[68] J.
Debnath
and
M.
Parrinello,
Gaussian
Mixture
Based Enhanced Sampling For Statics And Dynam-
ics,
The
Journal
of
Physical
Chemistry
Letters
,
acs.jpclett.0c01125 (2020), arXiv:1909.07773.
[69] D. Branduardi, F. L. Gervasio, and M. Parrinello, From
A to B in free energy space, The Journal of Chemical
Physics 126, 054103 (2007).
[70] M. Invernizzi and M. Parrinello, Making the Best of a
Bad Situation: A Multiscale Approach to Free Energy
Calculation, Journal of Chemical Theory and Computa-
tion 15, 2187 (2019).
[71] Y. I. Yang, H. Niu, and M. Parrinello, Combining Meta-
dynamics and Integrated Tempering Sampling, The Jour-
nal of Physical Chemistry Letters 9, 6426 (2018).
[72] H. Niu, Y. I. Yang, and M. Parrinello, Temperature De-
pendence of Homogeneous Nucleation in Ice, Physical Re-
view Letters 122, 245501 (2019).
[73] D. F. Hahn, G. K¨onig, and P. H. H¨unenberger, Over-
coming Orthogonal Barriers in Alchemical Free Energy
Calculations: On the Relative Merits of λ-Variations, λ-
Extrapolations, and Biasing, Journal of Chemical Theory
and Computation 16, 1630 (2020).
[74] H. Niu, L. Bonati, P. M. Piaggi, and M. Parrinello, Ab
initio phase diagram and nucleation of gallium, Nature
Communications 11, 2654 (2020).
[75] S. R. Wilson, K. G. S. H. Gunawardana, and M. I.
Mendelev, Solid-liquid interface free energies of pure bcc
metals and B2 phases, The Journal of Chemical Physics
142, 134705 (2015).
[76] P. M. Piaggi and R. Car, Phase equilibrium of liquid wa-
ter and hexagonal ice from enhanced sampling molecular
dynamics simulations, The Journal of Chemical Physics
152, 204116 (2020).
[77] V. Lindahl, J. Lidmar, and B. Hess, Riemann metric
approach to optimal sampling of multidimensional free-
energy landscapes, Physical Review E 98, 023312 (2018).
[78] The PLUMED consortium, Promoting transparency and
reproducibility in enhanced molecular simulations, Na-
ture Methods 16, 670 (2019).
[79] H. Flyvbjerg and H. G. Petersen, Error estimates on aver-
ages of correlated data, The Journal of Chemical Physics
91, 461 (1989), arXiv:arXiv:1011.1669v3.
