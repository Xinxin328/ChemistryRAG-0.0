

## A Unified Approach to Enhanced Sampling

Michele Invernizzi,$^{1,2,*}$ Pablo M. Piaggi,$^{3}$ and Michele Parrinello$^{4,2,\dagger}$

$^{1}$Department of Physics, ETH Zurich, c/o Università della Svizzera italiana,

Via Giuseppe Buffi 13, 6900 Lugano, Switzerland

$^{2}$Facoltà di Informatica, Institute of Computational Science,

National Center for Computational Design and Discovery of Novel Materials (MARVEL),

Università della Svizzera italiana, Via Giuseppe Buffi 13, 6900 Lugano, Switzerland

$^{3}$Department of Chemistry, Princeton University, Princeton, New Jersey 08540, USA

$^{4}$Department of Chemistry and Applied Biosciences,

ETH Zurich, c/o Università della Svizzera italiana,

Via Giuseppe Buffi 13, 6900 Lugano, Switzerland,

and Italian Institute of Technology, Via Morego 30, 16163 Genova, Italy

(Dated: August 10, 2020)

The sampling problem lies at the heart of atomistic simulations and over the years many different enhanced sampling methods have been suggested towards its solution. These methods are often grouped into two broad families. On the one hand methods such as umbrella sampling and metadynamics that build a bias potential based on few order parameters or collective variables. On the other hand, tempering methods such as replica exchange that combine different thermodynamic ensembles in one single expanded ensemble. We instead adopt a unifying perspective, focusing on the target probability distribution sampled by the different methods. This allows us to introduce a new class of collective-variables-based bias potentials that can be used to sample any of the expanded ensembles normally sampled via replica exchange. We also provide a practical implementation, by properly adapting the iterative scheme of the recently developed on-the-fly probability enhanced sampling method [Invernizzi and Parrinello, J. Phys. Chem. Lett. 11.7 (2020)], which was originally introduced for metadynamics-like sampling. The resulting method is very general and can be used to achieve different types of enhanced sampling. It is also reliable and simple to use, since it presents only few and robust external parameters and has a straightforward reweighting scheme. Furthermore, it can be used with any number of parallel replicas. We show the versatility of our approach with applications to multicanonical and multithermal-multibaric simulations, thermodynamic integration, umbrella sampling, and combinations thereof.

## I. INTRODUCTION

Sampling is one of the main challenges in atomistic simulations. In fact even the most accurate models cannot produce high quality results if the phase space is not properly sampled. The sampling issue is due to the large gap between the physical macroscopic timescales and the actual time that can be explored in standard atomistic simulations. This results in an ergodicity problem that can be encountered in fields as varied as materials science, chemistry, and biology. One facet of this problem is the existence of different metastable states separated by kinetic bottlenecks, that make the transition from one state to another a rare event. Enhanced sampling methods are a possible solution to this problem. Instead of extracting configurations from the relevant physical ensemble, these methods create an ad hoc modified ensemble in which the probability of sampling rare events is greatly enhanced. One kind of such target ensembles is obtained by combining multiple sub-ensembles that differ only for the temperature or some other quantity, a typical example being parallel tempering$^{[1]}$. We shall refer to these ensembles as expanded ensembles$^{[2]}$.

In the present paper we formulate the problem of generating such expanded ensembles in a way that allows us to use collective-variables-based methods. We find that the recently developed on-the-fly probability enhanced sampling$^{[3]}$ (OPES), can be adapted to the scope and provides and efficient implementation. This method was introduced as an evolution of metadynamics$^{[4]}$, since it can provide the same type of enhanced sampling, but presents in most cases a faster convergence and has only few and robust adjustable parameters. These properties of OPES are retained when it is applied to sample expanded ensembles. This provides us with a general and reliable method, that can be easily applied to sample many different ensembles.

We accompany this paper with a number of general considerations (Secs. II and VII), but the reader mostly interested in the method itself and its practical implementation can go directly to Sec. IV. Section III briefly recalls OPES in its original formulation for metadynamics-like sampling. We also present a variety of simulations to show the versatility of the new scheme, in particular (Sec. V) multiconical, multithermal-multibaric, thermodynamic integration, but also (Sec. VI) enhanced sampling based on an order parameter, both alone and in combination with the previous ensembles.

$^{*}$michele.invernizzi@phys.chem.ethz.ch

† parrinello@phys.chem.ethz.ch

## II. A UNIFIED APPROACH

The most popular approaches to enhanced sampling follow mainly two strategies. A first one was proposed in a pioneering work by Torrie and Valleau and referred to as umbrella sampling$^{[5, 6]}$. This method starts by identifying one or few order parameters, or collective variables (CVs), $\mathbf{s} = \mathbf{s}(\mathbf{x})$, that are function of the microscopic configuration and encode some of the slow modes of the system. Then a bias potential that is function of the CVs is added to the energy of the system, so that the sampling of the slow modes encoded by the CVs is accelerated. Many have followed this approach, and nowadays one of the most popular methods in this class is metadynamics$^{[4]}$.

A different perspective to enhanced sampling is that of parallel or simulated tempering$^{[7, 8]}$. In this case the idea is to combine in the same generalized ensemble the configurations explored by the system at different temperatures. This can improve the sampling because at higher temperatures the exploration of the phase space is often more efficient, and the system is less likely to remain stuck in metastable states. Over the years this approach has been extended and implemented in a variety of different methods, among which replica exchange$^{[9]}$ is probably the most widely employed.

These two families of enhanced sampling methods often have been seen as distinct and complementary. Although there are some papers in which the two perspectives are combined$^{[10-13]}$, typically they have been perceived as hybrid approaches$^{[14, 15]}$. Here we want to take a closer look at these two families and show that it is possible to provide a unified perspective to the enhanced sampling problem.

For a start we must specify that we are not interested in looking at the specific computational technique the various enhanced sampling methods use, since according to this criterion there would be many more than two families. There are methods that use a bias potential and others that use specific Monte Carlo moves$^{[9]}$, but also methods that introduce a fictitious dynamics$^{[16]}$, or that focus on directly modifying the atomic forces$^{[17]}$, to name just a few. This kind of classification is of course perfectly legitimate, but we find it of limited relevance for our purposes.

The distinction between the two families cannot be based on the fact that one uses system-specific CVs, while the other makes use of general thermodynamic properties. For instance it is known that Hamiltonian replica exchange can be used to enhance the fluctuations of any chosen CV$^{[18]}$, and on the other hand that it is possible with metadynamics to use the potential energy itself as CV and sample a multithermal ensemble$^{[19]}$.

Thus we prefer to focus on the target distribution $p^{tg}(\mathbf{x})$ that the different methods sample. In fact each enhanced sampling method explicitly or implicitly aims at sampling a specific probability distribution in the configuration space that is not the physical one, but assigns

a higher probability to some rare event. Designing such target distributions so that they are effective is far from trivial, and we can relate the two families of methods to the type of target distribution they imply.

A first class of enhanced sampling methods defines the target distribution by setting a constraint on its marginal distribution along some chosen CVs, $p^{tg}(\mathbf{s}) = \int \delta(s(\mathbf{x}) - s) p^{tg}(\mathbf{x}) \, d\mathbf{x}$. The most common choice is to impose a uniform marginal, $p^{tg}(\mathbf{s}) = \text{const.}$. Among the methods that adopt this strategy are adaptive umbrella sampling$^{[20]}$ and metadynamics in its original formulation$^{[4]}$. Also the Wang-Landau algorithm$^{[21]}$ and various multiconical algorithms$^{[22, 23]}$ chose to sample a flat marginal distribution, using the potential energy as CV. An interesting case is the one of well-tempered metadynamics$^{[24]}$ that aims at sampling an s distribution that is a smoothed version of the original one. Contrary to the uniform case and in general to the fixed target case$^{[25]}$, the well-tempered target explicitly depends on the unbiased probability, and is thus not completely known beforehand. Other kinds of targets are also used in the 1/k ensemble$^{[26]}$ and in nested sampling$^{[27]}$.

Another class of methods will be the main focus of this paper and it is the one that aims at sampling the so-called expanded ensembles$^{[2]}$. These targets are not defined explicitly as a function of some CVs, but rather consist in the sum of overlapping probability distributions. A typical enhanced sampling technique that targets expanded distributions is for example replica exchange$^{[9]}$. Expanded ensembles can be obtained by combining the same system at different temperatures, or more in general different Hamiltonians$^{[18, 28, 29]}$. They can be sampled also with single replica approaches, such as simulated tempering$^{[8]}$, and integrated tempering$^{[30, 31]}$. Broadly speaking, one could consider as part of this expanded ensemble class also methods like multiple windows umbrella sampling$^{[32]}$, or thermodynamic integration$^{[33]}$, where multiple separated ensembles are simulated and then combined into one via some post-processing procedure such as WHAM$^{[34]}$.

It is important to notice that by classifying enhanced sampling methods with respect to $p^{tg}(\mathbf{x})$ we are not implying that methods in the same class are equivalent. Different methods in fact can use very different strategies to reach their target, each having its own strengths and weaknesses. However, this target-distribution perspective suggests that there is not a fundamental difference between the two traditional families, and that a unified approach is possible.

From this point of view, a special place is occupied by variationally enhanced sampling (VES)$^{[35]}$ and on-the-fly probability enhanced sampling (OPES)$^{[3]}$, since in these methods one has to explicitly choose a target distribution. This makes them particularly suited for developing a unified approach, since they are in principle capable of sampling the targets of both of the two families of enhanced sampling, and also combine them in new ways. In VES the usefulness of various target dis

tributions has already been explored$^{[36-38]}$. In particular, a target distribution has been proposed for sampling multithermal-multibaric ensembles$^{[39]}$ and also for combining them with a CV that drives a phase transition$^{[40]}$. It is this paper that inspired us to try a generalized unified approach.

Our goal here is to introduce explicitly the expanded ensemble target distribution and show that it can be sampled by using a CV-based bias potential method such as VES or OPES. In doing so we will introduce the concept of expansion CVs, that allows us to define both the target expanded distribution and the bias needed to sample it. The method we propose is thus capable of sampling both kind of target distributions, those typical of replica exchange, but also the uniform and well-tempered distributions similarly to metadynamics. In this sense it provides a unified approach to enhanced sampling.

## III. ON-THE-FLY PROBABILITY ENHANCED SAMPLING

The recently developed on-the-fly probability enhanced sampling (OPES)$^{[3]}$ is a collective-variables-based method. Collective variables (CVs) are function of the microscopic configuration, $\mathbf{s} = \mathbf{s}(\mathbf{x})$, that provide a low dimensional description of the system. In OPES we aim at modifying the physical probability distribution of s, $P(\mathbf{s})$, in order to reach a given target probability distribution, $p^{tg}(\mathbf{s})$. To achieve this we must add the following bias potential

$$
V(\mathbf{s})=-\frac{1}{\beta}\log\frac{p^{tg}(\mathbf{s})}{P( \mathbf{s})}\,,\qquad\qquad\qquad(1)
$$

where $\beta$ is the inverse temperature. OPES has been introduced as an evolution of metadynamics and in this spirit we first have used the well-tempered target distribution, defined as $p^{WT}(\mathbf{s}) \propto [P(\mathbf{s})]^{1/\gamma}$, where $\gamma > 1$ is known as bias factor. This target distribution aims at increasing the transition rate between metastable states of the system, by lowering of a factor $\gamma$ the free energy barriers along the CVs. In the limit of $\gamma = \infty$ it is equivalent to choosing a uniform target.

Since $P(\mathbf{s})$ is not known a priori, we resort to an iterative scheme. The core idea in OPES is to estimate the probability distribution at each step n, $P _ {n}(\mathbf{s})$, by reweighting on-the-fly a simulation that is biased with $V _ {n}(\mathbf{s})$ which is itself constructed from such $P _ {n}(\mathbf{s})$ estimate according to Eq. (1). The $P _ {n}(\mathbf{s})$ is obtained via a weighted kernel density estimation, adding a new kernel at a fixed small interval, similarly to metadynamics.

We refer the interested reader to Ref. 3, where the OPES iterative equations for the case of a well-tempered and a uniform target are presented in detail, and to Refs. 41, 42 for some initial applications. In the present paper we introduce a class of target distributions that allows sampling any expanded ensemble. We will also present in detail the OPES iterative scheme for this class.

of targets. While the core ingredients of OPES remain the same, the resulting method will look quite different from the one presented in Ref. 3. In particular, when targeting expanded ensembles we will not need to use the kernel density estimation that plays instead a crucial role in the well-tempered case.

In applying OPES to sample expanded ensembles we find a method that is similar in spirit to that of Ref. 2 and to other more recent methods, such as integrated tempering sampling$^{[30]}$, infinite switch simulated tempering$^{[43]}$, and variationally-derived intermediates$^{[44]}$.

## IV. TARGETING EXPANDED ENSEMBLES

Let us call $u(\mathbf{x})$ the adimensional reduced potential that contains all the terms depending on the thermodynamic constraints, such as temperature, pressure, or others. With x we concisely indicate the atomic coordinates and any other configurational variable that the reduced potential might depend on, such as the volume or the box tensor. As an example, in the case of the canonical ensemble one has $u(\mathbf{x}) = \beta U(\mathbf{x})$, where $\beta$ is the inverse temperature and $U(\mathbf{x})$ is the potential energy of the system. Let us consider a system with a reduced potential $u _ {\lambda}(\mathbf{x})$ that is a function of $\lambda$, where $\lambda$ could be either a single parameter or a set of parameters, and might indicate e.g. a thermodynamic property such as the temperature. At equilibrium its probability distribution follows Boltzmann statistics:

$$
P_{\lambda}(\mathbf{x})=\frac{e^{-u_{\lambda}(\mathbf{x})}}{Z_{\lambda}} \,,\qquad\qquad\qquad\qquad(2)
$$

where $Z _ {\lambda}$ is the partition function, $Z _ {\lambda} = \int e^{-u _ {\lambda}(\mathbf{x})} d\mathbf{x}$.
We are interested in sampling configurations in a range $\Delta\lambda$ of $\lambda$-values. Instead of running multiple independent simulations at different values of $\lambda$, we can sample a generalized ensemble which contains all the relevant microscopic configurations, and then reweight them to retrieve the correct statistics for any $\lambda \in \Delta\lambda$. Sampling such ensemble over $\Delta\lambda$ instead of the separate single $\lambda$-ensembles is more efficient when different $\lambda$-ensembles overlap in the coordinate space, and it can also help in solving ergodicity problems.

We must choose as target a distribution that covers all the microscopic configurations relevant to the chosen $\Delta\lambda$ range. Similarly to what is done in replica exchange, we choose a set $\{\lambda\}$ of $N _ {\{\lambda\}}$ values $\lambda\in\Delta\lambda$ such that there is a good overlap between contiguous $P _ {\lambda}(\mathbf{x})$. We then define our target distribution as:

$$
p_{\{\lambda\}}(\mathbf{x})=\frac{1}{N_{\{\lambda\}}}\sum_{\lambda}P_{ \lambda}(\mathbf{x})\,.\qquad\qquad\qquad(3)
$$

We will refer to this class of target probability distributions as expanded ensemble target distributions. In the present paper we limit ourselves to considering non-weighted expanded targets, that assign the same $1/N _ {\{\lambda\}}$

weight to all the sub-ensembles, but it is also possible to add some $\lambda$-dependent weights and give different importance to different $P _ {\lambda}(\mathbf{x})$.

Without loss of generality, one can consider $\lambda=0$ to be inside the desired interval $\Delta\lambda$. It is then possible to run a simulation at $\lambda=0$ and use the OPES scheme to iteratively optimize a bias that allows one to sample $p _ {\{\lambda\}}(\mathbf{x})$. Before proceeding to explicitly write the target distribution and the bias potential, we express $P _ {\lambda}(\mathbf{x})$ as

$$
\begin{aligned}P_{\lambda}(\mathbf{x})=P_{0}(\mathbf{x})\,e^{-u_{ \lambda}(\mathbf{x})+u_{0}(\mathbf{x})}\frac{Z_{0}}{Z_{\lambda}}=P_{0}( \mathbf{x})\,e^{-\Delta u_{\lambda}(\mathbf{x})+\Delta F(\lambda)}\,,\\(4)\end{aligned}
$$

where $\Delta u _ {\lambda}(\mathbf{x}) = u _ {\lambda}(\mathbf{x}) - u _ {0}(\mathbf{x})$ is the potential energy difference and

$$
\Delta F(\lambda)=-\log\frac{Z_{\lambda}}{Z_{0}}=-\log\langle e^{- \Delta u_{\lambda}}\rangle_{u_{0}}\,,\qquad\quad(5)
$$

is the dimensionless free energy difference from the reference system $u _ {0}$, that can be expressed also as an ensemble average, indicated with the notation $\langle\cdot \rangle _ {u _ {0}}$. Our expanded target thus becomes

$$
p_{\{\lambda\}}(\mathbf{x})=P_{0}(\mathbf{x})\frac{1}{N_{\{\lambda\}}} \sum_{\lambda}e^{-\Delta u_{\lambda}(\mathbf{x})+\Delta F(\lambda)}\,. \qquad(6)
$$

In order to define the target bias, we first rewrite Eq. (1) as

$$
v(\mathbf{x})=-\log\frac{p^{tg}(\mathbf{x})}{P_{0}(\mathbf{x})}\,.\qquad \qquad\qquad(7)
$$

Finally the adimensional bias needed to sample the expanded target $p _ {\{\lambda\}}(\mathbf{x})$ is:

$$
v(\mathbf{x})=-\log\left(\frac{1}{N_{\{\lambda\}}}\sum_{\lambda}e^{- \Delta u_{\lambda}(\mathbf{x})+\Delta F(\lambda)}\right)\,,\quad(8)
$$

that bears some resemblance to the one adopted in parallel bias metadynamics$^{[45]}$.

Note that in writing the bias in this way $P _ {0}(\mathbf{x})$ cancels out. It follows that the bias potential $v(\mathbf{x})$ depends on the coordinates x only through the $N _ {\{\lambda\}}$ quantities $\Delta u _ {\lambda}(\mathbf{x})$. We shall refer to these $\Delta u _ {\lambda}$ as expansion collective variables. The expansion CVs completely characterize the expansion, since not only the bias, but also $\Delta F(\lambda)$, Eq. (5), and the expanded target distribution $p _ {\{\lambda\}}(\mathbf{x})$, Eq. (6), are unambiguously defined through these quantities. We will see how, by properly choosing the expansion CVs $\Delta u _ {\lambda}(\mathbf{x})$, it is possible to sample different kinds of expanded ensembles. For each of them we will also highlight the connection between these expansion CVs and more traditional CVs that have a straightforward physical interpretation.

Our target bias, Eq. (8), depends on the free energy along the $\lambda$ parameter, $\Delta F(\lambda)$, that is in general unknown. In the OPES spirit we will reach the target bias iteratively, by estimating on the fly $\Delta F(\lambda)$ via a reweighting procedure, and using such estimate to define the applied bias.

## A. Iterative OPES Scheme

The free energy difference $\Delta F(\lambda)$ defined in Eq. (5) can be written using an ensemble average over the reference unbiased system $u _ {0}[46]$. However, estimating $\langle e^{-\Delta u _ {\lambda}}\rangle _ {u _ {0}}$ from an unbiased trajectory is practically impossible due to the extremely small overlap between $P _ {0}$ and $e^{-\Delta u _ {\lambda}}$. For this reason we use reweighting to write it as an average over the biased ensemble.

$$
e^{-\Delta F(\lambda)}=\left\langle e^{-\Delta u_{\lambda}}\right\rangle _{u_{0}}=\frac{\left\langle e^{-\Delta u_{\lambda}+v}\right\rangle_{u_{0}+v }}{\left\langle e^{v}\right\rangle_{u_{0}+v}},\qquad(9)
$$

where the ensemble average $\langle\cdot \rangle _ {u _ {0}+v}$ is computed as a time average over a biased trajectory. In this way, one can obtain a much more accurate estimate of $\Delta F(\lambda)$.

The problem with this procedure is that the target bias v, Eq. (8), is itself a function of $\Delta F(\lambda)$. Therefore we set up an iterative scheme that consists in running a biased simulation whose bias is based on the estimate of the free energy difference that we obtain via on-the-fly reweighting. At step n the simulation runs with potential $u _ {0}(\mathbf{x}) + v _ {n}(\mathbf{x})$, where

$$
v_{n}(\mathbf{x})=-\log\left(\frac{1}{N_{\{\lambda\}}}\sum_{\lambda}e^{- \Delta u_{\lambda}(\mathbf{x})+\Delta F_{n}(\lambda)}\right)\,.\quad\quad(10)
$$

The reweighted estimate $\Delta F _ {n}(\lambda)$ is updated at every iteration step n. In between the iteration steps there is a fixed short stride where the simulation proceeds and both $\Delta F _ {n}(\lambda)$ and the bias $v _ {n}(\mathbf{x})$ are kept constant. The free energy estimate at the nth step can be explicitly written as

$$
\Delta F_{n}(\lambda)=-\log\left(\frac{\sum\limits_{k=1}^{n}e^{-\Delta u_{ \lambda}^{(k)}+v_{k-1}^{(k)}}}{\sum\limits_{k=1}^{n}e^{v_{k-1}^{(k)}}}\right), \qquad(11)
$$

where we use the notation $\Delta u _ {\lambda}^{(k)} \equiv \Delta u _ {\lambda}(\mathbf{x} _ {k})$ and $v _ {n}^{(k)} \equiv v _ {n}(\mathbf{x} _ {k})$, with $x _ {k}$ the configuration at the kth simulation step.

As the bias approaches convergence, the ensemble sampled approaches the target one, and the $\Delta F _ {n}(\lambda)$ estimates become more and more accurate. Thus not only do we obtain the target bias, but we also have an estimate of the free energy as a function of the $\lambda$ parameter, i.e. $\Delta F(\lambda)$. Our iterative scheme is similar in spirit to the one used in integrated tempering sampling$^{[30]}$, but the two differ both in their implementation and in their applications.

Eqs. (10) and (11) are the explicit OPES iterative equations used for sampling the expanded ensemble defined by the target distribution $p _ {\{\lambda\}}(\mathbf{x})$, Eq. (3), and are at the heart of our method. In the following sections we will show how these equations can be used to sample different expanded ensembles, simply by specifying different expansion CVs $\Delta u _ {\lambda}(\mathbf{x})$. Once these are chosen, the only

free parameter of the method is the stride between the iterations. This should be set so that consecutive steps are not too correlated, as it is the case for the on-the-fly Gaussians deposition in metadynamics.

It is possible to parallelize the procedure using multiple replicas of the system, as done in multiple walkers metadynamics$^{[47]}$, where each replica shares the same bias and all contribute to the ensemble average in Eq. (11). At variance with replica exchange, the number of parallel simulations does not have to be equal to the number $N _ {\{\lambda\}}$ of $\lambda$-points that define the target.

Finally we notice that one could consider expressing the free energy $\Delta F(\lambda)$ via a cumulant expansion$^{[48, 49]}$. This generally provides a very good estimate close to the reference $\lambda = 0$, but can be very inaccurate when the range is broad, requiring a great number of terms in the expansion. Furthermore we found it can introduce artificial barriers that might stop the system from visiting all the relevant configurations, thus making the OPES self-consistent procedure much less efficient.

## B. Reweighting

Until now we have seen how to sample expanded ensembles by applying a bias potential. We now need a reweighting procedure in order to retrieve statistics at any desired value of $\lambda$. To this effect one can use standard umbrella sampling reweighting$^{[6]}$. Given any observable $O = O(\mathbf{x})$ that is a function of the atomic coordinates, we can calculate its average in the ensemble $\lambda$ via the following reweighting equation:

$$
\left\langle O\right\rangle_{u_{\lambda}}=\frac{\left\langle Oe^{-\Delta u _{\lambda}+v}\right\rangle_{u_{0}+v}}{\left\langle e^{-\Delta u_{\lambda}+v }\right\rangle_{u_{0}+v}}\approx\frac{\sum_{k}^{n}O_{k}w_{k}(\lambda)}{ \sum_{k}^{n}w_{k}(\lambda)}\,,\qquad(12)
$$

where $O _ {k} \equiv O(\mathbf{x} _ {k})$ and the weight $w _ {k}(\lambda)$ is defined as $w _ {k}(\lambda) \equiv e^{-\Delta u _ {\lambda}^{(k)} + v _ {k-1}^{(k)}}$.

This equation assumes that the applied bias is static or quasi-static, meaning that it is updated in an adiabatic fashion. It is thus good practice to discard an initial transient of the simulation, where the bias changes quickly, and not use it for reweighting. Determining the exact length to be discarded might not be intuitive, however. OPES generally assigns a very low weight to this initial transient, and thus the result will not be significantly affected by this choice$^{[3]}$.

A useful diagnostic tool when performing reweighting is the so-called effective sample size, defined as the number of sampled points n times the ratio between the variance of an observable in the unbiased ensemble and its variance in the reweighted ensemble$^{[50]}$. For practical purposes we will use not this definition, but rather the popular estimator$^{[51]}$ defined as:

$$
n_{\rm eff}(\lambda)=\frac{[\sum_{k}w_{k}(\lambda)]^{2}}{\sum_{k}w_{k}^{2}( \lambda)}\,,\qquad\qquad(13)
$$

where $w _ {k}(\lambda)$ are the importance sampling weights. Intuitively, the effective sample size for a given $\lambda$ will be smaller than the total number of samples, $n _ {\mathrm{eff}}(\lambda) < n$. One should expect the efficiency to be roughly $n _ {\mathrm{eff}}(\lambda)/n \propto 1/N _ {\{\lambda\}}$, given a minimal choice of $\lambda$-points that properly covers the target range. Plotting $n _ {eff}/n$ as a function of $\lambda$ can be a good diagnostic tool to monitor the consistency of the iterative procedure.

Finally we notice that the estimate of uncertainties requires some extra care in case of weighted samples$^{[52]}$. In the Appendix A we describe in detail the weighted block averaging procedure we adopt, and show how the effective sample size plays a role.

## V. LINEARLY EXPANDED ENSEMBLES

An important type of expanded ensemble is the one obtained by linearly perturbing the reduced potential of the system, $u _ {\lambda}(\mathbf{x}) = u _ {0}(\mathbf{x}) + \lambda \Delta u(\mathbf{x})$. It is defined by the following expansion CVs

$$
\Delta u_{\lambda}(\mathbf{x})=\lambda\Delta u(\mathbf{x})\,.\qquad\qquad \qquad(14)
$$

Various different ensembles can be obtained in this way, such as the multicononical ensemble and the multibaric ensemble, but also alchemical transformations, and others. Recently an interesting “multiforce” ensemble that falls in this category has been proposed$^{[53]}$. We will present in detail some of these ensembles in the following sections.

It can be useful to group together these linearly expanded ensembles because they share some interesting properties. In particular for these ensembles we can propose a simple automatic way to chose the $\lambda$-points that define the target $p _ {\{\lambda\}}(\mathbf{x})$. The idea is to have the $\lambda$-points uniformly distributed in the $\Delta\lambda$ interval with a spacing $\Delta\lambda/N _ {\{\lambda\}}$ estimated from the effective sample size as a function of $\lambda$, $n _ {\mathrm{eff}}(\lambda)$. In practice what we do is to run a short unbiased simulation of n steps at $\lambda=0$ and use a root finding algorithm to determine the points $\lambda _ {+}>0$ and $\lambda _ {-}<0$ such that $n _ {\mathrm{eff}}(\lambda _ {\pm})/n\approx0.5$. Then one can use a total of $N _ {\{\lambda\}}=\Delta\lambda/(\lambda _ {+}+\lambda _ {-})$ equally spaced $\lambda$-points to define the target $p _ {\{\lambda\}}(\mathbf{x})$.

This heuristic way of choosing the $\lambda$-points is not optimal and more elaborate options have been explored in the replica exchange literature$^{[54]}$. However, in our case this choice is less critical, since within our scheme one can increase $N _ {\{\lambda\}}$ without the need to simulate additional replicas of the system. Thus this procedure provides an easy and automatic guess for linearly expanded ensembles that can be practically useful in many scenarios.

## A. Multicanonical Ensemble

We start by considering as example of linearly expanded ensemble the case of the multiconical ensemble, which is probably the one with the longest history.

The goal is to sample all the configurations relevant for canonical simulations in a given range of temperatures. In a canonical simulation the reduced potential is $u(\mathbf{x}) = \beta U(\mathbf{x})$, where $U(\mathbf{x})$ is the potential energy, $\beta = 1 / (k _ {B} T)$ is the inverse thermodynamic temperature and $k _ {B}$ is Boltzmann constant. It is possible to define a multicanonical linearly expanded ensemble, by putting $\Delta u(\mathbf{x}) = u _ {0}(\mathbf{x}) = \beta _ {0} U(\mathbf{x})$ and $\lambda = (\beta - \beta _ {0}) / \beta _ {0}$, where $\beta _ {0}$ is the inverse temperature set by the thermostat of the simulation, and $\beta$ spans the target range, $\beta _ {min} < \beta < \beta _ {max}$.

The expansion CVs that define such target are

$$
\Delta u_{\lambda}(\mathbf{x})=\lambda\beta_{0}U(\mathbf{x})=(\beta-\beta_{ 0})U(\mathbf{x})\,,\qquad\quad(15)
$$

and by using them in the OPES iterative equations, Eqs. (10) and (11), we obtain our multiconical simulation. Given the physical significance of the inverse temperature $\beta$, it is more natural to directly consider $\beta$ as parameter instead of the dimensionless $\lambda$. We thus write $\Delta u _ {\beta}$ and $\Delta F = \Delta F(\beta)$, where we have set $\Delta F(\beta _ {0}) = 0$. Similarly, it is natural to consider the potential energy $U(\mathbf{x})$ as collective variable, and thus write the bias as

$$
v(U)=-\log\left(\frac{1}{N_{\{\beta\}}}\sum_{\beta}e^{-(\beta-\beta_{0})U+ \Delta F(\beta)}\right)\;.\quad\;\;\;\text{(16)}
$$

It is important to notice that we did not require the bias to be a function of a single CV, but rather we find it to be the case when we set as target the temperature-expanded ensemble. This is in fact a general property of linearly expanded ensembles. When expanding according to a given $\lambda$, the resulting bias will be a function only of the thermodynamic conjugate variable $\Delta u$. To define the bias $v = v(\Delta u)$ we then need to estimate the free energy along $\lambda$, $\Delta F(\lambda)$.

Other multicanonical methods aim instead at sampling a flat energy distribution$22, 23, 39$. In order to do so, they need to estimate the free energy as a function of U (or equivalently the density of states along U), while in our method, as in other tempering approaches$43$, we instead need to estimate the free energy as a function of temperature, $\Delta F(\beta)$.

## Example: Alanine Dipeptide

As an example of multiconical sampling we consider alanine dipeptide in a vacuum, at temperature $T _ {0} = 300$ K. This is a typical toy model for testing enhanced sampling methods, since at room temperature it presents two metastable states with an extremely low transition probability. A possible way of enhancing the sampling is to bias the $\phi$ and $\psi$ dihedral angles, using as target a flat uniform distribution or the well-tempered distribution$^{[3]}$. Here instead we bias the potential energy U, and use as a target the multiconical ensemble over a temperature range from 300 K up to 1000 K.

Simulations are performed with the molecular dynamics software GROMACS$^{[55]}$, patched with the enhanced sampling library PLUMED$^{[56]}$ (see SM for computational details). The only input needed for OPES, beside the temperature range we are interested in sampling, is the stride with which updating the bias, that is taken to be 500 simulation steps (1 ps).

Fig. 1a shows on the $\phi,\psi$ plane the configurations sampled during the 100 ns multiconical run. It is interesting to notice that the potential energy U would be considered a bad CV in enhanced sampling methods such as metadynamics, since it cannot distinguish between the two basins, that have roughly the same energy. However, when using the multiconical ensemble as target, by biasing U we can enhance the probability of visiting the transition state (roughly the region where $\phi=0$), and thus observe multiple transitions between the basins and converge the free energy difference between them, $\Delta F _ {AB}$ (Fig. 1b). We can use the angle $\phi$ to define this free energy difference between the two basins:

$$
\Delta F_{AB}=-\log\left(\frac{\langle\chi_{\phi\in[0,\pi]}\rangle}{ \langle\chi_{\phi\in[-\pi,0]}\rangle}\right)\;,\qquad\qquad(17)
$$

where $\chi$ is a characteristic function, equal to 1 if the variable is in the proper range and 0 otherwise.

In the supplemental material we show a comparison between this multiconical run and a well-tempered run biasing the two dihedral angles. As expected the latter is much more efficient (roughly 10 times) in converging the free energy difference at a single temperature, due to the fact that it focuses on the relevant degrees of freedom.

## B. Multithermal-Multibaric Ensemble

Within our scheme, combining different linearly expanded ensembles is straightforward. One simply has a two dimensional parameter $\lambda=\{\lambda _ {1},\lambda _ {2}\}$, and considers $u _ {\lambda}(\mathbf{x})=u _ {0}+\lambda _ {1}\Delta u _ {1}(\mathbf{x})+\lambda _ {2}\Delta u _ {2}(\mathbf{x})$. This can be useful for example to sample multiple temperatures and multiple pressures in a single multithermal-multibaric simulation.

In this case we consider NPT simulations with a reference reduced potential $u _ {0}(\mathbf{x}) = \beta _ {0}U(\mathbf{x}) + \beta _ {0}p _ {0}V(\mathbf{x})$, where p is the pressure and $V(\mathbf{x})$ the volume. Similarly to what done before, it is more natural to use as $\lambda$ parameters directly the temperature $\beta$ and the pressure p, and write the expansion CVs $\Delta u _ {\lambda}(\mathbf{x})$ as

$$
\Delta u_{\beta,p}(\mathbf{x})=(\beta-\beta_{0})U(\mathbf{x})+(\beta p- \beta_{0}p_{0})V(\mathbf{x})\,.\quad(18)
$$

The target distribution is defined by a set of $N _ {\{\beta\}}$ temperatures $\beta \in [\beta _ {\operatorname*{min}}, \beta _ {\operatorname*{max}}]$ and $N _ {\{p\}}$ pressures $p \in [p _ {\operatorname*{min}}, p _ {\operatorname*{max}}]$, for a total of $N _ {\{\beta,p\}} = N _ {\{\beta\}} \times  N _ {\{p\}}$ different $\Delta F(\beta,p)$ to be estimated. We will also express the bias, Eq. (8), as a function of the potential energy and the volume $v = v(U,V)$, which come as a natural CVs.

![The image displays a scientific figure with three parts: (a) a scatter plot showing molecular weights at T=300 K, (b) a graph depicting ΔF_AB vs. Temperature, and (c) two heatmaps illustrating free energy at T=300 K and T=1000 K.](https://sce-test.oss-cn-shanghai.aliyuncs.com/261127164021818_6821_bd2986969fe8a6d94e63b31a26163af1/imgs/image6-2.jpg)

FIG. 1. Alanine dipeptide in the multiconical ensemble $(T _ {\mathrm{min}} = 300 \, \mathrm{K}, T _ {\mathrm{max}} = 1000 \, \mathrm{K})$. (a) Explored configurations as a function of the dihedral angles. Sampled points are colored according to their reweighting weight at $T = T _ {0} = 300 \, K$, $w _ {k}(\beta) = e^{-(\beta - \beta _ {0})U _ {k} + v _ {k}^{(k)}-1}$. Notice how all the points in the transition state, close to $\phi = 0$, have extremely low probability of being sampled in an isothermal simulation at 300 K. (b) Free energy difference between the two basins $\Delta F _ {AB}$ as a function of temperature. (c) Reweighted free energy surface at two different temperatures.

choice. As already discussed, the intermediate temperatures $\beta$ and pressures p that define the target can be chosen automatically from a short unbiased simulation. We can do this independently for the two parameters, despite the fact that the pressure term p is multiplied by $\beta$ in Eq. 18.

Finally we notice how the choice of $\beta _ {0}$ and $p _ {0}$ is completely free. As long as they lay inside the range of temperatures and pressures that we aim at sampling, no matter what thermodynamic conditions we start from at convergence we will sample the same configurational space. However, when the target range is very broad, choosing $\beta _ {0}$ and $p _ {0}$ roughly at the center can help to speed up convergence.

## Example: Chignolin

As an example of a multithermal-multibaric simulation we consider the miniprotein chignolin (CLN025) with CHARMM22* force field$^{[57]}$ and TIP3P water (about 2800 molecules), over a temperature range from $T _ {min} = 270$ K to $T _ {max} = 800$ K and a pressure range from $p _ {min} = 1$ bar to $p _ {max} = 4000$ bar. The velocity-rescaled thermostat$^{[58]}$ is set at $T _ {0} = 500$ K and the Parrinello-Rahman barostat$^{[59]}$ at $p _ {0} = 2000$ bar. The $\Delta F _ {n}(\beta, p)$ estimates and the bias are updated every 500 simulation steps (1 ps). The $N _ {\{\beta\}}$ temperature steps and $N _ {\{p\}}$ pressure steps are chosen automatically based on a short 100 ps unbiased run. This results in 92 steps in temperature and 26 in pressure, for a total of $N _ {\{\beta, p\}} = 2392$ points. In order to avoid the region of low pressure and

high temperature where water could evaporate, we discard any $(\beta,p)$-point laying below the line from (500 K, 1 bar) and (800 K, 1000 bar). In this way 91 $(\beta,p)$-points are discarded.

The simulation is performed in parallel using 40 multiple walkers, and runs for a total of 300 ns of which roughly 10 ns are needed to converge the bias. Also in this case we use GROMACS patched with PLUMED.

In Fig. 2a we show the distribution sampled in the energy-volume space, while in Fig. 2b the corresponding effective sample size $n _ {eff}$ is plotted, as a function of temperature and pressure and rescaled over the total number of samples n. The $n _ {eff}/n$ is not perfectly uniform, but it has the same order of magnitude over the whole target region. On the right, Fig. 2c, we show for one of the 40 replicas the energy and volume trajectory, together with the trajectory of the C$\alpha$-RMSD to the experimental NMR structure$^{[60]}$.

In Fig. 3 we show the chignolin folded fraction at the different temperatures and pressures we targeted. The folded fraction is defined as in Ref. 61, using a dual-cutoff on the Cα-RMSD based on the CLN025 experimental NMR structure. A configuration is considered folded when the RMSD goes below 0.1 nm, and unfolded when it goes above 0.4 nm. In the inset we compare our results with those of Ref. 61, that considered a smaller temperature range at standard pressure. The confidence interval of our estimate is calculated with the block analysis described in Appendix A.

The stability diagram of chignolin (Fig. 3) does not present striking features, in qualitative agreement with Ref. 62. However, it has been recently shown$^{[63]}$ that

![The image displays three graphs: (a) shows volume vs energy, (b) pressure vs temperature, and (c) volume and RMSD over time. It includes molecular structures and data visualizations related to molecular dynamics simulations.](https://sce-test.oss-cn-shanghai.aliyuncs.com/261127164021818_6821_bd2986969fe8a6d94e63b31a26163af1/imgs/image7-2.jpg)

FIG. 2. Multithermal-multibaric simulation of chignolin. (a) Sampled target distribution in the CV space of potential energy and volume. (b) Relative effective sample size at different temperatures and pressures. The bottom corner of high temperatures and low pressures is excluded from the target to avoid vaporization of the system. (c) Time evolution of the two biased CVs and of the C$\alpha$-RSMD for one of the 40 walkers. An RMSD threshold between folded and unfolded is highlighted with a dashed line.

other miniprotein can have a non-trivial phase diagram, with unfolding both at low temperature and at high pressure.

## C. Thermodynamic Integration

Another interesting application of our method is its use for performing thermodynamic integration$^{[64]}$. Let's consider a system with reduced potential energy $u _ {0}(\mathbf{x})$ and free energy $F _ {0} = -\log Z _ {0}$ and another similar system with potential $u _ {1}(\mathbf{x})$ and free energy $F _ {1}$. We are interested in calculating the free energy difference $\Delta F _ {0 \to 1} = F _ {1} - F _ {0}$, for instance because we know the free energy of one of the two systems and in this way we can retrieve the other one. The key idea of thermodynamic integration is to define a ladder of intermediate systems with reduced potentials $u _ {\lambda}(\mathbf{x})$ and $0 < \lambda < 1$, to connect the two systems. The free energy difference $\Delta F _ {0 \to 1}$ to go from the $u _ {0}$ system to the $u _ {1}$ can be calculated via the following integral:

$$
\Delta F_{0\to 1}=\int\limits_{0}^{1}\left\langle\frac{\partial u_{ \lambda}(\mathbf{x})}{\partial\lambda}\right\rangle_{u_{\lambda}}d\lambda\,. \qquad\qquad(19)
$$

Typically individual simulations are run using $u _ {\lambda}(\mathbf{x})$ for different values of $\lambda$ and the ensemble average $\left\langle \frac{\partial u _ {\lambda}(\mathbf{x})}{\partial \lambda} \right\rangle _ {u _ {\lambda}}$ is estimated for each of them. Then the

integration in Eq. (19) can be carried out numerically, e.g. using the trapezoid rule or a Gaussian quadrature.
The most common way to define the intermediate states $u _ {\lambda}(\mathbf{x})$ is via a linear interpolation

$$
u_{\lambda}(\mathbf{x})=u_{0}(\mathbf{x})+\lambda\Delta u(\mathbf{x})\,, \qquad\qquad\qquad(20)
$$

where $\Delta u(\mathbf{x}) \equiv u _ {1}(\mathbf{x}) - u _ {0}(\mathbf{x})$. In this case we have $\partial u _ {\lambda}/\partial\lambda = \Delta u$.

In the spirit of the present paper, we aim at performing a single simulation that samples all values of $\lambda$ simultaneously. It is then possible to reweight for any $\lambda$ and calculate the integral in Eq. (19). Thus we simulate the system at $u _ {0}(\mathbf{x})$ and build a target $p _ {\{\lambda\}}(\mathbf{x})$ as in Eq. (3) using $N _ {\{\lambda\}}$ $\lambda$-points in the interval $0 < \lambda < 1$. The OPES iterative equations, Eqs. (10) and (11), can be written using the expansion CVs $\Delta u _ {\lambda} = \lambda \Delta u$ as defined in Eq. (20).

Finally we notice that thermodynamic integration can be performed using interpolation schemes different from the linear one, and our method is general and can be applied also in those scenarios, simply by properly defining the expansion $\mathrm{CVs}\;\Delta u _ {\lambda}(\mathbf{x})$.

## Example: TIP4P Water to Lennard-Jones

We now use the thermodynamic integration formalism described above to calculate the free energy of TIP4P

![The image shows a color-coded graph with temperature (K) on the x-axis ranging from 300 to 800 and pressure (kbar) on the y-axis from 0 to 4. The color gradient represents the fraction folded, with blue indicating lower fractions and red higher fractions. An inset graph plots fraction folded against temperature, showing a trend line with error bars.](https://sce-test.oss-cn-shanghai.aliyuncs.com/261127164021818_6821_bd2986969fe8a6d94e63b31a26163af1/imgs/image8-2.jpg)

FIG. 3. The fraction folded of chignolin estimated from the multithermal-multibaric simulation. The inset shows the same quantity over a smaller range of temperatures at 1 bar (highlighted with a gray box), in order to compare it with the reference results from Lindorff-Larsen et al.$^{[61]}$.

water, relative to a reference Lennard-Jones system. The TIP4P potential energy $(U _ {TIP4P})$ is made of an electrostatic energy term and a van der Waals type interaction between the oxygens described by a Lenard-Jones potential $(U _ {LJ})$. The free energy of a Lennard-Jones fluid with the same $U _ {LJ}$ potential has been fit to an equation of state and thus is a good reference$^{[65]}$. For the simulations we use the LAMMPS$^{[66]}$ molecular dynamics software, patched with PLUMED. We perform an NVT canonical simulation at 443 K using the TIP4P water potential, thus $u _ {0}(\mathbf{x}) = \beta U _ {TIP4P}(\mathbf{x})$, with N = 384 molecules. The reference system is characterized by $u _ {1}(\mathbf{x}) = \beta U _ {LJ}(\mathbf{x})$.

Being $\beta$ a constant, we consider as collective variable $\Delta U(\mathbf{x}) \equiv U _ {LJ}(\mathbf{x}) - U _ {TIP4P}(\mathbf{x})$, and write the bias according to Eq. (8):

$$
v(\Delta U)=-\log\left(\frac{1}{N_{\{\lambda\}}}\sum_{\lambda}e^{-\lambda \beta\Delta U+\Delta F(\lambda)}\right)\,.\quad\quad(21)
$$

From a short 20 ps unbiased run we obtain with the usual automatic procedure (Sec. V) 30 equispaced points in the interval $0 < \lambda < 1$, that define our target distribution. The evolution of $\Delta U$ as a function of simulation time is shown in Fig. 4a. There is an initial transient of about 3 ns until the bias potential is optimized and then the system diffuses freely. This has to be compared with a simulation for a given value of $\lambda$ in which the fluctuations of $\Delta U$ would be very small. From this simulation the integrand $\left\langle\frac{\partial u _ {\lambda}(\mathbf{x})}{\partial\lambda}\right\rangle _ {u _ {\lambda}}=\beta\langle\Delta U\rangle _ {\lambda}$ can be calculated via

reweighting, Eq. (12),

$$
\langle\Delta U\rangle_{\lambda}=\frac{\sum_{k}^{n}\Delta U_{k}\,w_{k}( \lambda)}{\sum_{k}^{n}w_{k}(\lambda)}\,,\qquad\qquad(22)
$$

where $\Delta U _ {k}=U _ {LJ}(\mathbf{x} _ {k})-U _ {TIP4P}(\mathbf{x} _ {k})$ and $w _ {k}(\lambda)=e^{-\lambda\beta\Delta U _ {k}+v _ {k-1}^{(k)}}$. The values of $\langle\Delta U\rangle _ {\lambda}$ thus calculated are shown in Fig. 4b. Using these results and Eq. (19) we find a free energy difference $\Delta F _ {TIP4P\rightarrow LJ}=F _ {LJ}-F _ {TIP4P}=7.00(1)$ ($Nk _ {B}T$ units) in agreement with the result reported in Ref. 33.

## VI. BEYOND LINEARITY: MULTIUMBRELLA ENSEMBLE

We consider now another important kind of expanded ensemble, namely the one obtained by combining all the different windows of a typical umbrella sampling simulation$^{[18]}$. We will refer to such an ensemble as multiumbrella ensemble.

Multiple windows umbrella sampling$^{[32]}$ allows for the free energy surface (FES) reconstruction along some collective variable $s = s(\mathbf{x})$, that can be the reaction coordinate or some slow mode of the system. Typically one simulates multiple copies of the system, each one with a parabolic bias potential centered at a different $s _ {\lambda}$-point, in such a way that the resulting probability distributions have an overlap and cover the whole CV range. Post-processing via WHAM$^{[34]}$ or other methods is then needed to combine the data in a single FES estimate. Here instead we aim at sampling all the umbrella windows in the same simulation via a single global potential, and obtain the FES with the simple reweighting scheme described in Sec IV B, without further post-processing.

Given a system with reduced potential $u _ {0}(\mathbf{x})$ and equilibrium Boltzmann distribution $P _ {0}(\mathbf{x})$, we can write the reduced potential of each umbrella window as $u _ {\lambda}(\mathbf{x}) = u _ {0}(\mathbf{x}) + \Delta u _ {\lambda}(\mathbf{x})$, with expansion CVs

$$
\Delta u_{\lambda}(\mathbf{x})=\frac{(s(\mathbf{x})-s_{\lambda})^{2}}{2 \sigma^{2}}\,.\hskip 50pt(23)
$$

The associated probability distribution is $P _ {\lambda}(\mathbf{x}) \propto P _ {0}(\mathbf{x}) G _ {\sigma}(s(\mathbf{x}), s _ {\lambda})$, where $G _ {\sigma}(s, s _ {\lambda})$ is a Gaussian of width $\sigma$ centered in $s _ {\lambda}$. The resulting expanded target $p _ {\{\lambda\}}(\mathbf{x}) = \frac{1}{N _ {\{\lambda\}}} \sum _ {\lambda} P _ {\lambda}(\mathbf{x})$ is clearly not linear in $\lambda$, and in fact requires an extra parameter $\sigma$ to be defined. The width $\sigma$ can in principle vary with $\lambda$, but we consider here only the case of uniform umbrellas.

Since the expansion CVs, Eq. (23), depend on x only through $s = s(\mathbf{x})$, it is natural to write the bias as a function of the s CV

$$
v(s)=-\log\left(\frac{1}{N_{\{\lambda\}}}\sum_{\lambda}e^{-\frac{(s-s_{ \lambda})^{2}}{2\sigma^{2}}+\Delta F(s_{\lambda})}\right)\,.\qquad(24)
$$

Contrary to the linear case, in this multiumbrella case both the bias $v(s)$ and the free energy differences

![The image shows two graphs: (a) a time series plot of U_LJ - U_TIP4P (N_k_BT) vs. Time (ns), and (b) a phase diagram with TIP4P water molecules represented by red and white spheres, illustrating the relationship between LJ and λ values.](https://sce-test.oss-cn-shanghai.aliyuncs.com/261127164021818_6821_bd2986969fe8a6d94e63b31a26163af1/imgs/image9-2.jpg)

FIG. 4. Calculation of the free energy of liquid TIP4P water using a single-simulation thermodynamic integration. (a) Evolution of the collective variable $\Delta U$ as a function of simulation time. (b) Integrand for the thermodynamic integration obtained through reweighting.

$\Delta F(s) = -\log\langle G _ {\sigma}(s(\mathbf{x}), s) \rangle _ {u _ 0}$ are expressed as functions of the same CV.

The $N _ {\{\lambda\}}$ $s _ {\lambda}$-points can be chosen to be uniformly distributed in the desired $\Delta s = s _ {max} - s _ {min}$ interval, in such a way to be at most at a distance of $\sigma$, ensuring overlap between contiguous $P _ {\lambda}$. For a small enough $\sigma$, the estimate $\Delta F _ {n}(s)$ converges precisely to the free energy surface (FES), while if $\sigma$ is too broad there will be small artifacts, similarly to what happens when a too broad bandwidth is used in kernel density estimation.

It is instructive to consider the marginal of the target probability with respect to the CV, $p _ {\{\lambda\}}(s)$. In the limit of infinitely small $\sigma$ and thus infinitely large $N _ {\{\lambda\}}$, the multiumbrella target $p _ {\{\lambda\}}(s)$ is a uniform flat distribution over the $\Delta s$ interval. In the opposite limit, of a very broad $\sigma$, the target distribution will look like the original, hard-to-sample $P _ {0}$. As a rule of thumb $\sigma$ should be as small as the smallest features of the FES we are interested in. We notice that this is the same criterion used to chose the $\sigma$ parameter in metadynamics$^{[67]}$, and it can typically be guessed from a short unbiased run. For this reason we prefer to use as parameter $\sigma$ instead of the more commonly used strength of the harmonic umbrella potential $K = 1/\sigma^{2}$$^{[32]}$.

In some cases it proved useful to introduce two small modifications to make the multiumbrella iterative optimization scheme more robust. We leave the explanation of them to Appendix B, since they have not been necessary for the examples presented in the paper.

For simplifying the exposition we presented the procedure in case of a 1D CV, but it is straightforward to extend it to higher dimension, by using multidimensional Gaussians and placing the $s _ {\lambda}$-points on an appropriate multidimensional grid. When dealing with higher dimensions it might be interesting to use some more elaborate shapes for the umbrellas, e.g. a Gaussian mixture in a

similar but complementary way to Ref. 68, or to follow a specific path, as in Ref. 69.

## Example: Double-well Model

As an example for the multiumbrella ensemble we consider a Langevin dynamics on a 2D model potential$70$ using as CV the x coordinate only, Fig. 5a. Such CV is suboptimal, in the sense that it does not include all the slow modes of the system, and can be problematic when performing standard umbrella sampling with multiple windows. For instance the window centered at x = 0 cannot be efficiently sampled in a single simulation, since it presents a barrier along y. With our approach this suboptimality only causes a slower convergence, but does not constitute a problem, and no extra care is required to handle it.

Figure 5b shows how the target distribution changes for different $\sigma$ choices, expressed in units of the unbiased standard deviation in the basins, $\sigma _ {0} \approx 0.18$. The FES estimate could be directly obtained from the $\Delta F _ {n}(s)$, but in the case of large $\sigma$ this would lead to an estimate in which features are oversmoothed (see SM). As a general rule it is better to estimate the FES via the reweighting procedure.

In the supplemental material we provide all the simulation details and show the convergence of the free energy, comparing it to well-tempered OPES and metadynamics. While in metadynamics and well-tempered OPES the bias is constructed in such a way to push the system out of the visited areas, with multiumbrella OPES we are forcing the system to stay in a chosen CV region. Despite this difference in both cases we have similar target distributions and the resulting sampling allows us to reconstruct the FES.

(a)

![The image displays two graphs related to potential energy and target probability distributions. The left graph shows a contour plot of potential energy with a color scale ranging from 0 to 30 k_BT. The right graph depicts multiple curves representing target probability distributions for different standard deviations (σ) and their corresponding initial values (σ₀). The x-axis ranges from -2 to 2, and the y-axis represents free energy in k_BT.](https://sce-test.oss-cn-shanghai.aliyuncs.com/261127164021818_6821_bd2986969fe8a6d94e63b31a26163af1/imgs/image10-2.jpg)

FIG. 5. Double-well model in the multiumbrella ensemble. (a) Potential energy of the double-well 2D model system, and its free energy along the x coordinate. (b) Multiumbrella target distribution, for different values of umbrella width $\sigma$. The black dotted line is the unbiased probability distribution $P _ {0}(x)$.

## A. Combining Thermodynamic and Order Parameter Expansions

An important characteristic of the present scheme is that it allows for a straightforward combination of different expanded ensembles. In particular it allows for a rigorous and efficient combination of thermodynamic generalized ensembles with enhanced sampling along a system-specific order parameter.

To understand why this is important one can think about a first order phase transition, where there is a kinetic bottleneck between the two phases that is responsible of an ergodicity problem. Increasing the temperature typically changes the relative stability of the two phases, but the free energy barrier separating them might remain high along the whole coexistence line, thus making convergence very slow. A possible solution is to identify a suitable order parameter and biasing it to increase the transition probability. Combining the two approaches might actually outperform both$^{[71, 72]}$. This kind of combination can be useful not only for phase transitions, for instance also in alchemical free energy calculations an open problem is how to properly handle barriers orthogonal to the transformation$^{[73]}$.

We have already cited some hybrid methods that combine a replica-exchange approach with metadynamics, in order to enhance the sampling both along a thermodynamic quantity and an order parameter$^{[10-13, 71]}$. A non-hybrid approach has been first proposed with multidimensional replica exchange$^{[18]}$, but it has the drawback of requiring a sometimes impractical number of parallel replicas, due to the multidimensionality of the expan-

sion. With OPES we can sample the same target distribution of multidimensional replica exchange, but using a bias potential and without requiring a minimum number of parallel replicas. In developing our method we followed the footsteps of another non-hybrid approach that has been recently proposed by our group, using the VES formalism and a custom target distribution$^{[40, 74]}$. Compared to the very flexible and customizable VES approach, OPES has the advantage of having much fewer free parameters and thus being simpler to set up and use.

## Example: Sodium

We consider here as an example the calculation of the liquid-bcc phase diagram of a model of sodium$^{[75]}$, the same studied in Ref. 40. We will sample the liquid and solid phase over a range of temperatures and pressures, using a recently proposed order parameter s, called environment similarity collective variable$^{[40]}$. Such CV provides a measure of the crystallinity of the system, by comparing the local environment of the atoms to a reference one. For this reason we will refer to it as crystallinity CV, but it is actually more general and can be used to describe a variety of phase transitions$^{[74, 76]}$.

Using LAMMPS patched with PLUMED, we perform NPT simulations, $u _ {0}(\mathbf{x}) = \beta _ {0} U(\mathbf{x}) + \beta _ {0} p _ {0} V(\mathbf{x})$. We can write the OPES equations, Eqs. (10) and Eqs. (11), via the following expansion CVs

$$
\Delta u_{\beta,p,s}(\mathbf{x})=(\beta-\beta_{0})U(\mathbf{x})+(\beta p- \beta_{0}p_{0})V+\frac{(s(\mathbf{x})-s)^{2}}{2\sigma^{2}}\,.
$$

The free energy estimates $\Delta F _ {n}(\beta,p,s)$ are expressed as a function of the inverse temperature $\beta$, the pressure p and the crystallinity CV s. The bias $v = v(U,V,s)$, is expressed as a function of the potential energy U, the volume V and the crystallinity CV s.

The simulation is performed with 250 atoms at $T _ {0}=400 ~ K$ and $p _ {0}=0.5 ~ GPa$ (5 kbar), using 4 multiple walkers that share the same bias and contribute to the same ensemble averages to update the $\Delta F _ {n}(\beta,p,s)$ estimate. The aim is to sample liquid and solid configurations in the temperature range from 350 K to 450 K and pressures from 0 GPa to 1 GPa (10 kbar). The uniform grid over $\beta$ and p to define the target distribution is automatically generated from a short 100 ps unbiased run, and consists of 4 temperature steps and 8 pressure steps. We chose as $\sigma$ for the multiumbrella target a value of about 2.5 times the unbiased standard deviation in the basins, and it determines the presence of 26 umbrellas uniformly placed between $s _ {\min}=0$ (liquid) and $s _ {\max}=1$ (solid). In total the $\Delta F _ {n}(\beta,p,s)$ to be estimated are $4\times 8\times 26=832$. After less than 3 ns the bias is practically converged, but the simulation is kept running until a total combined time of 100 ns, in order to collect enough statistic for a smooth reweighting.

In Fig. 6a we show the points sampled in the CV space during the simulation, colored according to the value of the bias potential $v(U,V,s)$. We can clearly distinguish the hourglass shape described in Ref. 40. In Fig. 6b we see the same trajectory plotted on the energy-volume plane. For comparison we show the configuration sampled in an unbiased simulation at a single temperature and pressure, in which the system remains all the time in the bcc crystal phase.

We can define the free energy difference between the two phases as in Ref. 40:

$$
\Delta F_{liq\to bcc}(T,p)=-\log\left(\frac{\langle\chi_{s\in[0.5,1]}\rangle _{T,p}}{\langle\chi_{s\in[0,0.5]}\rangle_{T,p}}\right)\;,\qquad(26)
$$

where $\chi$ is a characteristic function, equal to 1 if the variable is in the proper range and 0 otherwise, and $\langle\cdot \rangle _ {T,p}$ is the ensemble average at temperature T and pressure p.

In Fig. 7a we show $\Delta F _ {liq\rightarrow bcc}(T,p)$ obtained by reweighting at different temperatures and pressures. The coexistence line $\Delta F _ {liq\rightarrow bcc}(T,p)=0$ is shown with a dotted gray line. On the right side, Fig. 7b, we provide the free energy surface as a function of the CV, $F(s)$, at different thermodynamic conditions. Error bars are calculated with a weighted block average (Appendix A) and all the results are in agreement with Ref. 40, see SM.

It is important to notice that while the relative stability between liquid and solid changes across the range considered here, the probability of being in the transition state between the two is always extremely small, as can be seen from the high FES values around s = 0.5 in Fig. 7b. By actively biasing the CV s we allow the system to efficiently sample the transition region as well, and this

makes it possible to quickly converge the multithermal-multibaric simulation despite the presence of a first order phase transition.

## VII. ABOUT THE OPTIMAL TARGET DISTRIBUTION

Before reaching the conclusion of the paper we would like to add a final remark. At the beginning of Sec. IV we presented the non-weighted expanded ensemble target distribution, $p _ {\{\lambda\}}(\mathbf{x}) = \frac{1}{N _ {\{\lambda\}}} \sum _ {\lambda} P _ {\lambda}(\mathbf{x})$. It is reasonable to wonder if this is an optimal target and in which sense. We argue here that the effective sample size can be used to define an optimality criterion.

Let’s say our goal is to sample from a generalized ensemble that contains all the relevant microscopical configurations for a given range of the parameter $\lambda$. While the expanded target distribution $p _ {\{\lambda\}}(\mathbf{x})$, Eq. (3), fulfills such goal, there are in principle other possible choices.

It is useful to look at the special case of multicanonical ensembles, that has a long history (see also Sec. V A). In this context various different target distributions have been used, other than the non-weighted expanded ensembles one. One option is to have a uniform sampling in the energy$22, 23, 39$, another one is to have a uniform sampling in the entropy$26$, and a third one is to define the target by integrating the probability over the temperature, as in Refs. 30, 43. In this last approach one often approximates the integral with a sum, and effectively uses a target similar to our, Eq. (3), which is also the one used in temperature replica exchange. Another interesting perspective is presented in Ref. 77, where a Riemann metric is introduced to define optimality.

We believe that if our goal is to reweight at different temperatures, then the optimal target distribution is the one that yields the highest possible uniform effective sample size over the whole considered $\Delta\lambda$ range. Here we will not further explore such optimal target distribution nor dig deeper in the definition of effective sample size. However, simply by defining this criterion we can notice that one should not see the sum in Eq. (3) as an approximation to an integral. As a matter of fact, using as few as possible intermediate $\lambda$-points brings us closer to this optimal target than having more, at least in the systems we studied (see SM).

It might also be the case that one is not interested in obtaining statistic for the whole $\Delta\lambda$ range, but only for a subset of $\lambda$-states. In this case the optimal target would be the one that maximizes the effective sample size for those $\lambda$-states while ensuring ergodicity. According to this criterion we argued in Ref. 3 that the well-tempered target is better than a uniform one, since it allows for an ergodic sampling while providing a higher $n _ {eff}/n$ ratio and avoids unimportant high free energy regions.

![The image shows two graphs labeled (a) and (b). Graph (a) is a 3D plot titled "Bias Potential," with axes for energy, volume, and crystallinity. Graph (b) is a scatter plot titled "Multi thermal-baric-umbrella," with axes for energy and volume, and a color scale for crystallinity ranging from 0 to 1. Both graphs display data points representing different configurations of molecular systems.](https://sce-test.oss-cn-shanghai.aliyuncs.com/261127164021818_6821_bd2986969fe8a6d94e63b31a26163af1/imgs/image12-2.jpg)

FIG. 6. Configurations of sodium sampled during the multithermal-multibaric-multiumbrella simulation. (a) The points are colored accordingly to the value of the bias $v(U,V,s)$. (b) The points are shown in the energy-volume space and colored accordingly to the value of the crystallinity CV s. As reference we also show in grey the region sampled during an unbiased simulation in the bcc phase.

![The image shows two graphs: (a) a phase diagram with temperature and pressure axes, displaying crystal structures; (b) a graph of free energy versus crystallinity at different temperatures and pressures.](https://sce-test.oss-cn-shanghai.aliyuncs.com/261127164021818_6821_bd2986969fe8a6d94e63b31a26163af1/imgs/image12-3.jpg)

FIG. 7. Phase equilibrium of liquid and solid (bcc) sodium using a combination of thermodynamic and order parameter expansions. (a) Free energy difference between the phases, $\Delta F _ {liq\rightarrow bcc}$, at different thermodynamic conditions. The coexistence line is shown as a grey dashed line. (b) Free energy surfaces as a function of the crystallinity CV, for three representative thermodynamic conditions. Error bars are smaller than the line width.

## VIII. CONCLUSION

In this paper we presented a general framework that provides a unified approach to enhanced sampling. To implement our method we leveraged the iterative scheme of OPES, an enhanced sampling method based on the construction of a bias potential along a set of collective variables, that was originally introduced for metadynamics-like sampling. We showed how this approach can be used to sample the same expanded ensembles typically sampled by a different family of enhanced

sampling methods.

We also introduced the concept of expansion CVs, $\Delta u _ {\lambda}(\mathbf{x})$, that can be used to fully characterize a non-weighted expanded target distribution $p _ {\{\lambda\}}(\mathbf{x})$, Eq. (3), together with the free energy differences to be iteratively estimated, Eq. (5), and the target bias, Eq. (8).

We then presented various examples of the application of the method to sample the most common expanded ensembles. These ensembles are summarized in Tab. I. In particular we have shown how OPES can be used to enhance at the same time temperature-related fluctuations

and a system-specific order parameter, Sec. VI A.

We notice that in defining the target distribution $p^{tg}(\mathbf{x})$ we consider only the positional degrees of freedom, and not the atomic velocities. Thus the ensembles sampled by our method are not identical to the ones sampled for instance by replica exchange, even though the target distribution is the same. In fact the two methods sample the same configuration space, but a different velocity space. This does not have an effect on any statistical average of observables that are function of the coordinates only, but might be an interesting point for further research.

In the future it would be interesting to combine expanded target distributions with well-tempered-like distributions, which can scale better with higher dimensionality. Also weighted expanded targets might be of interest, where each sub-ensemble $\lambda$ has a specific different normalized weight. More generally, we believe that our perspective of focusing on the target distribution has further potential that should be explored.

## DATA AVAILABILITY STATEMENT

The method is implemented in the open source PLUMED enhanced sampling library$^{[56]}$, and will be available as a contributed module called OPES. All the input files and post-processing scripts used for this paper are openly available on the PLUMED-NEST$^{[78]}$( www.plumed-nest.org plumID:20.022), and in the Materials Cloud Archive ( www.materialscloud.org materialscloud:2020.81), where also the trajectories of the simulations are stored.

## ACKNOWLEDGMENTS

The authors thank Riccardo Capelli and Sandro Bottaro for useful discussions, and Andrea Rizzi for helpful feedback on the manuscript.

This research was supported by the NCCR MARVEL, funded by the Swiss National Science Foundation, and European Union Grant No. ERC-2014-AdG670227/VARMET. P.M.P. acknowledges support from the Swiss National Science Foundation through an Early Postdoc.Mobility fellowship. Calculations were carried out on Euler cluster at ETH Zurich and in Swiss National Supercomputing Center (CSCS) cluster Piz Daint.

## Appendix A: Weighted Block Average

It is well known that when performing molecular dynamics one should take into account for the time correlation of the samples in order to compute the uncertainty of a given estimate. Methods such as block averaging$^{[79]}$ are commonly used to properly handle this. The effect

of such time correlation is to make the sample size effectively smaller, thus simply taking the square root of the variance divided by the number of samples would underestimate the actual uncertainty. When dealing with weighted samples, as it is the case when a bias potential is used, the effective sample size is further reduced by the presence of these weights. We must take into account also for this effect when we perform block averaging. We report here the protocol that we follow to estimate uncertainties, which is the same as the one presented in Ref 52, but here we highlight the role played by the effective sample size.

We are interested in estimating the ensemble average of an observable $O = O(\mathbf{x})$ from a biased ensemble

$$
\langle O\rangle\approx\hat{O}=\frac{\sum_{k=1}^{n}O_{k}w_{k}}{\sum_{k=1}^ {n}w_{k}}\,,\qquad\qquad\qquad\text{(A1)}
$$

where $w _ {k}$ are the weights due to the bias potential, as in Eq. (12). In order to estimate the uncertainty we divide the data into M sub-sets or blocks, each containing an equal number of samples n/M. We then calculate the estimate $\hat{O} _ {i}$ from each block, via a weighted average, and also the weight of the ith block

$$
W_{i}=\sum_{k=(i-1)(n/M)}^{i(n/M)}w_{k}\,. \qquad\qquad\qquad\qquad\qquad\text{(A2)}
$$

In this way the total estimate can be obtained as the weighted average of the blocks,

$$
\hat{O}=\frac{\sum_{i=1}^{M}W_{i}\hat{O}_{i}}{\sum_{i=1}^{M}W_{i}}\,. \qquad\qquad\text{(A3)}
$$

Then according to the usual block average procedure we estimate the unbiased variance between the blocks, that in this case is a weighted variance:

$$
\sigma_{O}^{2}=\frac{M_{\rm eff}}{M_{\rm eff}-1}\frac{\sum_{i=1}^{M}W_{i}( \hat{O}_{i}-\hat{O})^{2}}{\sum_{i=1}^{M}W_{i}}\,,\qquad\text{(A4)}
$$

where instead of the total number of blocks M, we use the effective block size $M _ {eff} < M$:

$$
M_{\rm eff}=\frac{\left(\sum_{i=1}^{M}W_{i}\right)^{2}}{\sum_{i=1}^{M}W_{i}^ {2}}\,,\qquad\qquad\qquad\text{(A5)}
$$

that is the same as Eq. (13). The statistical error on the $\hat{O}$ estimate is then $\sigma _ {O}/\sqrt{M _ {eff}}$. When the number of blocks M is small, or when the weight $W _ {i}$ are unbalanced, using M instead of $M _ {eff}$ can introduce a considerable underestimate of the real uncertainty.

The usual block average procedure can then be carried out, repeating the analysis using different number of blocks M and looking for a plateau in the error estimate.

TABLE I. Some of the most common expanded ensembles, together with the expansion collective variables $\Delta u _ {\lambda}(\mathbf{x})$ that define the OPES target bias, Eq. (8), and the free energy differences $\Delta F(\lambda)$, Eq. (5). Each of the considered target biases can in turn be expressed as a function of one or two CVs. It is also possible to easily combine these ensembles to form new ones, as shown in Sec. VI A.



<table><tr><td>Target Ensemble</td><td>Expansion CVs</td><td>Parameters</td><td>CVs</td></tr><tr><td>Linearly Expanded</td><td>$\lambda\Delta u(\mathbf{x})$</td><td>$\{\lambda\}$</td><td>$\quad\Delta u({\bf x})$</td></tr><tr><td>Multicanonical</td><td>$\quad\quad(\beta-\beta _ 0)U({\bf x})$</td><td>$\{\beta\}$</td><td>$U({\bf x})$</td></tr><tr><td>Multibaric</td><td>$\quad\quad\quad\beta _ {0}(p-p _ {0})V(\mathbf{x})$</td><td>$\quad\quad\{p\}$</td><td>$V({\bf x})$</td></tr><tr><td>Multithermal-Multibaric</td><td>$\quad\quad(\beta-\beta _ 0)U({\bf x})+(\beta p-\beta _ 0p _ 0)V({\bf x})$</td><td>$\quad\quad\{\beta,p\}$</td><td>$U(\mathbf{x}),V(\mathbf{x})$</td></tr><tr><td>Multiumbrella</td><td>$\quad\quad(s(\mathbf{x})-s _ {\lambda})^2/(2\sigma^2)$</td><td>$\{s _ {\lambda}\}$</td><td>$s(\mathbf{x})$</td></tr></table>

## Appendix B: Improving Robustness for the Multiumbrella Target

In order to make the iterative optimization scheme more effective, in some cases it proved useful to introduce two small modifications when targeting the multiumbrella ensemble.

When the iterative scheme starts, the first guess of the $\Delta F _ {n}(s _ {\lambda})$ comes from just one single point, and is thus very inaccurate for CV values far away from the visited one. In particular it tends to become extremely large, which causes the bias to be very strong in pushing the system to the farthest $s _ {\lambda}$-value. This initial bias is stronger the smaller the $\sigma$, and might even cause the simulation to fail during the very first biased steps. To avoid this, we can limit the initial value of the $\Delta F _ {n}(s _ {\lambda})$ estimates to be always smaller than a given value, thus $\Delta F _ {0}(s _ {\lambda}) \leq \Delta E$. This $\Delta E$ value can be set to be equal to an estimate of the free energy barrier that has to be overcome. Thus, similarly to Ref. 3, we add an extra optional parameter called “barrier”, that sets the value of $\Delta E$. This barrier guess does not have to be perfect and



[1] D. J. Earl and M. W. Deem, Parallel tempering: Theory, applications, and new perspectives, Physical Chemistry Chemical Physics 7, 3910 (2005).

[2] A. P. Lyubartsev, A. A. Martsinovski, S. V. Shevkunov, and P. N. Vorontsov Velyaminov, New approach to Monte Carlo calculation of the free energy: Method of expanded ensembles, The Journal of Chemical Physics 96, 1776 (1992).

[3] M. Invernizzi and M. Parrinello, Rethinking Metadynamics: From Bias Potentials to Probability Distributions, The Journal of Physical Chemistry Letters 11, 2731 (2020), arXiv:1909.07250.

[4] A. Laio and M. Parrinello, Escaping free-energy minima, Proceedings of the National Academy of Sciences 99, 12562 (2002).

[5] G. M. Torrie and J. P. Valleau, Monte Carlo free energy estimates using non-Boltzmann sampling: Application to the sub-critical Lennard-Jones fluid, Chemical Physics Letters 28, 578 (1974).

[6] G. Torrie and J. Valleau, Nonphysical sampling distri-

a very rough estimate typically suffices. Also, we did not observe significant change in the convergence speed, thus we suggest to use this extra parameter only in case of an initial failure of the simulation, due to a too strong initial bias. The barrier parameter can in principle be used also with types of expansion other than the multiumbrella one, even though in those cases it might be less useful.

The second modification, comes from the observation that, contrary to the previously considered expanded ensembles, the multiumbrella one is not granted to sample the full unbiased distribution $P _ {0}(\mathbf{x})$. This can be a problem for the iterative scheme, because all the $\Delta F _ {n}(s _ {\lambda})$ use as reference the unbiased free energy $F _ {0} = -\log Z _ {0}$, whose estimate can vary substantially if $P _ {0}$ is not properly sampled. Typically it should be easy to choose an interval $\Delta s$ that contains all the s values relevant for $P _ {0}$, but if this is not the case then the problem can be fixed by simply adding $P _ {0}$ itself to the target distribution. To add $P _ {0}$ to the target, it is sufficient to add an extra expansion CV $\Delta u _ {0}(\mathbf{x}) \equiv 0$, that always returns zero.

In the examples presented in the paper we did not have to use any of these two modifications.



butions in Monte Carlo free-energy estimation: Umbrella sampling, Journal of Computational Physics 23, 187 (1977).

[7] R. H. Swendsen and J.-S. Wang, Replica Monte Carlo Simulation of Spin-Glasses, Physical Review Letters 57, 2607 (1986).

[8] E. Marinari and G. Parisi, Simulated Tempering: A New Monte Carlo Scheme, Europhysics Letters (EPL) 19, 451 (1992).

[9] Y. Sugita and Y. Okamoto, Replica-exchange molecular dynamics method for protein folding, Chemical Physics Letters 314, 141 (1999).

[10] G. Bussi, F. L. Gervasio, A. Laio, and M. Parrinello, Free-Energy Landscape for $\beta$ Hairpin Folding from Combined Parallel Tempering and Metadynamics, Journal of the American Chemical Society 128, 13435 (2006).

[11] S. Piana and A. Laio, A Bias-Exchange Approach to Protein Folding, The Journal of Physical Chemistry B 111, 4553 (2007).

[12] M. Bonomi and M. Parrinello, Enhanced Sampling in the

Well-Tempered Ensemble, Physical Review Letters 104, 190601 (2010), arXiv:0910.4914.

[13] M. Nava, R. Quhe, F. Palazzesi, P. Tiwary, and M. Parrinello, de Broglie Swapping Metadynamics for Quantum and Classical Sampling, Journal of Chemical Theory and Computation 11, 5114 (2015).

[14] C. Abrams and G. Bussi, Enhanced sampling in molecular dynamics using metadynamics, replica-exchange, and temperature-acceleration, Entropy 16, 163 (2014), arXiv:1401.0387.

[15] Y. I. Yang, Q. Shao, J. Zhang, L. Yang, and Y. Q. Gao, Enhanced sampling in molecular dynamics, The Journal of Chemical Physics 151, 070902 (2019).

[16] L. Rosso, P. Mináry, Z. Zhu, and M. E. Tuckerman, On the use of the adiabatic molecular dynamics technique in the calculation of free energy profiles, The Journal of Chemical Physics 116, 4389 (2002).

[17] E. Darve and A. Pohorille, Calculating free energies using average force, The Journal of Chemical Physics 115, 9169 (2001).

[18] Y. Sugita, A. Kitao, and Y. Okamoto, Multidimensional replica-exchange method for free-energy calculations, The Journal of Chemical Physics 113, 6042 (2000).

[19] C. Micheletti, A. Laio, and M. Parrinello, Reconstructing the Density of States by History-Dependent Metadynamics, Physical Review Letters 92, 170601 (2004).

[20] M. Mezei, Adaptive umbrella sampling: Self-consistent determination of the non-Boltzmann bias, Journal of Computational Physics 68, 237 (1987).

[21] F. Wang and D. P. Landau, Efficient, Multiple-Range Random Walk Algorithm to Calculate the Density of States, Physical Review Letters 86, 2050 (2001).

[22] B. A. Berg and T. Neuhaus, Multicanonical algorithms for first order phase transitions, Physics Letters B 267, 249 (1991).

[23] J. Lee, New Monte Carlo algorithm: Entropic sampling, Physical Review Letters 71, 211 (1993).

[24] A. Barducci, G. Bussi, and M. Parrinello, Well-Tempered Metadynamics: A Smoothly Converging and Tunable Free-Energy Method, Physical Review Letters 100, 020603 (2008), arXiv:0803.3861.

[25] A. D. White, J. F. Dama, and G. A. Voth, Designing Free Energy Surfaces That Match Experimental Data with Metadynamics, Journal of Chemical Theory and Computation 11, 2451 (2015).

[26] B. Hesselbo and R. B. Stinchcombe, Monte Carlo Simulation and Global Optimization without Parameters, Physical Review Letters 74, 2151 (1995).

[27] L. B. Pártay, A. P. Bartók, and G. Csányi, Efficient Sampling of Atomic Configurational Spaces, The Journal of Physical Chemistry B 114, 10502 (2010).

[28] P. Liu, B. Kim, R. A. Friesner, and B. J. Berne, Replica exchange with solute tempering: A method for sampling biological systems in explicit water, Proceedings of the National Academy of Sciences 102, 13749 (2005).

[29] G. Bussi, Hamiltonian replica exchange in GROMACS: a flexible implementation, Molecular Physics 112, 379 (2014).

[30] Y. Q. Gao, An integrate-over-temperature approach for enhanced sampling, The Journal of Chemical Physics 128, 064105 (2008).

[31] H. Nymeyer, Serial tempering without exchange, The Journal of Chemical Physics 133, 114113 (2010).

[32] J. Kästner, Umbrella sampling, Wiley Interdisciplinary



Reviews: Computational Molecular Science 1, 932 (2011).

[33] C. Vega, E. Sanz, J. L. F. Abascal, and E. G. Noya, Determination of phase diagrams via computer simulation: methodology and applications to water, electrolytes and proteins, Journal of Physics: Condensed Matter 20, 153101 (2008).

[34] S. Kumar, J. M. Rosenberg, D. Bouzida, R. H. Swendsen, and P. A. Kollman, The weighted histogram analysis method for free-energy calculations on biomolecules. I. The method, Journal of Computational Chemistry 13, 1011 (1992).

[35] O. Valsson and M. Parrinello, Variational Approach to Enhanced Sampling and Free Energy Calculations, Physical Review Letters 113, 090601 (2014).

[36] P. Shaffer, O. Valsson, and M. Parrinello, Enhanced, targeted sampling of high-dimensional free-energy landscapes using variationally enhanced sampling, with an application to chignolin, Proceedings of the National Academy of Sciences 113, 1150 (2016).

[37] M. Invernizzi, O. Valsson, and M. Parrinello, Coarse graining from variationally enhanced sampling applied to the GinzburgLandau model, Proceedings of the National Academy of Sciences 114, 3370 (2017).

[38] J. Debnath, M. Invernizzi, and M. Parrinello, Enhanced Sampling of Transition States, Journal of Chemical Theory and Computation 15, 2454 (2019).

[39] P. M. Piaggi and M. Parrinello, Multithermal-Multibaric Molecular Simulations from a Variational Principle, Physical Review Letters 122, 050601 (2019).

[40] P. M. Piaggi and M. Parrinello, Calculation of phase diagrams in the multithermal-multibaric ensemble, The Journal of Chemical Physics 150, 244119 (2019).

[41] L. Bonati, V. Rizzi, and M. Parrinello, Data-Driven Collective Variables for Enhanced Sampling, The Journal of Physical Chemistry Letters 11, 2998 (2020).

[42] D. Mandelli, B. Hirshberg, and M. Parrinello, Metadynamics of Paths, Physical Review Letters 125, 026001 (2020).

[43] A. Martinsson, J. Lu, B. Leimkuhler, and E. Vanden-Eijnden, The simulated tempering method in the infinite switch limit with adaptive weight learning, Journal of Statistical Mechanics: Theory and Experiment 2019, 013207 (2019).

[44] M. Reinhardt and H. Grubmüller, Determining Free Energy Differences Through Variationally-Derived Intermediates, Journal of Chemical Theory and Computation 116, acs.jctc.0c00106 (2020), arXiv:1906.12124.

[45] J. Pfaendtner and M. Bonomi, Efficient Sampling of High-Dimensional Free-Energy Landscapes with Parallel Bias Metadynamics, Journal of Chemical Theory and Computation 11, 5062 (2015).

[46] R. W. Zwanzig, High Temperature Equation of State by a Perturbation Method. I. Nonpolar Gases, The Journal of Chemical Physics 22, 1420 (1954).

[47] P. Raiteri, A. Laio, F. L. Gervasio, C. Micheletti, and M. Parrinello, Efficient Reconstruction of Complex Free Energy Landscapes by Multiple Walkers Metadynamics, The Journal of Physical Chemistry B 110, 3533 (2006).

[48] S. Park, Comparison of the serial and parallel algorithms of generalized ensemble simulations: An analytical approach, Physical Review E 77, 016709 (2008).

[49] B. K. Radak, D. Suh, and B. Roux, A generalized linear response framework for expanded ensemble and replica

exchange simulations, The Journal of Chemical Physics 149, 072315 (2018).

[50] A. Kong, J. S. Liu, and W. H. Wong, Sequential Imputations and Bayesian Missing Data Problems, Journal of the American Statistical Association 89, 278 (1994).

[51] L. Kish, Sampling Organizations and Groups of Unequal Sizes, American Sociological Review 30, 564 (1965).

[52] G. Bussi and G. A. Tribello, Analyzing and Biasing Simulations with PLUMED, in Biomolecular Simulations: Methods and Protocols, edited by M. Bonomi and C. Camilloni (Springer New York, New York, NY, 2019) pp. 529–578, arXiv:1812.08213.

[53] M. J. Hartmann, Y. Singh, E. Vanden-Eijnden, and G. M. Hocky, Infinite switch simulated tempering in force (FISST), The Journal of Chemical Physics 152, 244120 (2020).

[54] M. K. Prakash, A. Barducci, and M. Parrinello, Replica Temperatures for Uniform Exchange and Efficient Roundtrip Times in Explicit Solvent Parallel Tempering Simulations, Journal of Chemical Theory and Computation 7, 2025 (2011).

[55] M. J. Abraham, T. Murtola, R. Schulz, S. Päll, J. C. Smith, B. Hess, and E. Lindahl, GROMACS: High performance molecular simulations through multi-level parallelism from laptops to supercomputers, SoftwareX 1-2, 19 (2015).

[56] G. A. Tribello, M. Bonomi, D. Branduardi, C. Camilloni, and G. Bussi, PLUMED 2: New feathers for an old bird, Computer Physics Communications 185, 604 (2014).

[57] S. Piana, K. Lindorff-Larsen, and D. E. Shaw, How Robust Are Protein Folding Simulations with Respect to Force Field Parameterization?, Biophysical Journal 100, L47 (2011).

[58] G. Bussi, D. Donadio, and M. Parrinello, *Canonical sampling through velocity rescaling*, The Journal of Chemical Physics **126**, 014101 (2007), arXiv:0803.4060.

[59] M. Parrinello and A. Rahman, Polymorphic transitions in single crystals: A new molecular dynamics method, Journal of Applied Physics 52, 7182 (1981).

[60] S. Honda, T. Akiba, Y. S. Kato, Y. Sawada, M. Sekijima, M. Ishimura, A. Ooishi, H. Watanabe, T. Odahara, and K. Harata, Crystal Structure of a Ten-Amino Acid Protein, Journal of the American Chemical Society 130, 15327 (2008).

[61] K. Lindorff-Larsen, P. Maragakis, S. Piana, M. P. Eastwood, R. O. Dror, and D. E. Shaw, Systematic Validation of Protein Force Fields against Experimental Data, PLoS ONE 7, e32131 (2012).

[62] H. Okumura, Temperature and pressure denaturation of chignolin: Folding and unfolding simulation by multibaric-multithermal molecular dynamics method, Proteins: Structure, Function, and Bioinformatics 80, 2397 (2012).

[63] B. Uralcan and P. G. Debenedetti, Computational Investigation of the Effect of Pressure on Protein Stability, The Journal of Physical Chemistry Letters 10, 1894 (2019).



[64] D. Frenkel and B. Smit, Understanding molecular simulation: from algorithms to applications, Vol. 1 (Academic press, 2001).

[65] J. K. Johnson, J. A. Zollweg, and K. E. Gubbins, The Lennard-Jones equation of state revisited, Molecular Physics 78, 591 (1993).

[66] S. Plimpton, Fast Parallel Algorithms for Short-Range Molecular Dynamics, Journal of Computational Physics 117, 1 (1995).

[67] O. Valsson, P. Tiwary, and M. Parrinello, Enhancing Important Fluctuations: Rare Events and Metadynamics from a Conceptual Viewpoint, Annual Review of Physical Chemistry 67, 159 (2016).

[68] J. Debnath and M. Parrinello, Gaussian Mixture Based Enhanced Sampling For Statics And Dynamics, The Journal of Physical Chemistry Letters, acs.jpclett.0c01125 (2020), arXiv:1909.07773.

[69] D. Branduardi, F. L. Gervasio, and M. Parrinello, From A to B in free energy space, The Journal of Chemical Physics 126, 054103 (2007).

[70] M. Invernizzi and M. Parrinello, Making the Best of a Bad Situation: A Multiscale Approach to Free Energy Calculation, Journal of Chemical Theory and Computation 15, 2187 (2019).

[71] Y. I. Yang, H. Niu, and M. Parrinello, Combining Meta-dynamics and Integrated Tempering Sampling, The Journal of Physical Chemistry Letters 9, 6426 (2018).

[72] H. Niu, Y. I. Yang, and M. Parrinello, Temperature Dependence of Homogeneous Nucleation in Ice, Physical Review Letters 122, 245501 (2019).

[73] D. F. Hahn, G. König, and P. H. Hünenberger, Overcoming Orthogonal Barriers in Alchemical Free Energy Calculations: On the Relative Merits of $\lambda$-Variations, $\lambda$-Extrapolations, and Biasing, Journal of Chemical Theory and Computation 16, 1630 (2020).

[74] H. Niu, L. Bonati, P. M. Piaggi, and M. Parrinello, Ab initio phase diagram and nucleation of gallium, Nature Communications 11, 2654 (2020).

[75] S. R. Wilson, K. G. S. H. Gunawardana, and M. I. Mendelev, Solid-liquid interface free energies of pure bcc metals and B2 phases, The Journal of Chemical Physics 142, 134705 (2015).

[76] P. M. Piaggi and R. Car, Phase equilibrium of liquid water and hexagonal ice from enhanced sampling molecular dynamics simulations, The Journal of Chemical Physics 152, 204116 (2020).

[77] V. Lindahl, J. Lidmar, and B. Hess, Riemann metric approach to optimal sampling of multidimensional free-energy landscapes, Physical Review E 98, 023312 (2018).

[78] The PLUMED consortium, Promoting transparency and reproducibility in enhanced molecular simulations, Nature Methods 16, 670 (2019).

[79] H. Flyvbjerg and H. G. Petersen, Error estimates on averages of correlated data, The Journal of Chemical Physics 91, 461 (1989), arXiv:arXiv:1011.1669v3.