# doc_3806d3c18816

> 自动解析稿；未完成领域专家审核。PDF页序从1开始，文本块不是Step 2检索切块。


## PDF第1页 · article


<!-- doc_3806d3c18816:p001:b000 | body_candidate | candidate_not_approved -->

Bayesian Force Fields from Active Learning for Simulation of


<!-- doc_3806d3c18816:p001:b001 | body_candidate | candidate_not_approved -->

Inter-Dimensional Transformation of Stanene


<!-- doc_3806d3c18816:p001:b002 | body_candidate | candidate_not_approved -->

Yu Xie,1, ∗Jonathan Vandermause,1 Lixin Sun,1 Andrea Cepellotti,1 and Boris Kozinsky1, 2, †


<!-- doc_3806d3c18816:p001:b003 | body_candidate | candidate_not_approved -->

1John A. Paulson School of Engineering and Applied Sciences,


<!-- doc_3806d3c18816:p001:b022 | body_candidate | hold -->

arXiv:2008.11796v2  [physics.comp-ph]  18 Feb 2021


<!-- doc_3806d3c18816:p001:b004 | body_candidate | candidate_not_approved -->

Harvard University, Cambridge, MA 02138, USA


<!-- doc_3806d3c18816:p001:b005 | body_candidate | candidate_not_approved -->

2Robert Bosch LLC, Research and Technology Center,


<!-- doc_3806d3c18816:p001:b006 | body_candidate | candidate_not_approved -->

Cambridge, Massachusetts 02142, USA


<!-- doc_3806d3c18816:p001:b007 | body_candidate | candidate_not_approved -->

Abstract


<!-- doc_3806d3c18816:p001:b008 | body_candidate | candidate_not_approved -->

We present a way to dramatically accelerate Gaussian process models for interatomic force


<!-- doc_3806d3c18816:p001:b009 | body_candidate | candidate_not_approved -->

fields based on many-body kernels by mapping both forces and uncertainties onto functions of low-


<!-- doc_3806d3c18816:p001:b010 | body_candidate | candidate_not_approved -->

dimensional features. This allows for automated active learning of models combining near-quantum


<!-- doc_3806d3c18816:p001:b011 | body_candidate | candidate_not_approved -->

accuracy, built-in uncertainty, and constant cost of evaluation that is comparable to classical ana-


<!-- doc_3806d3c18816:p001:b012 | body_candidate | candidate_not_approved -->

lytical models, capable of simulating millions of atoms. Using this approach, we perform large scale


<!-- doc_3806d3c18816:p001:b013 | body_candidate | candidate_not_approved -->

molecular dynamics simulations of the stability of the stanene monolayer. We discover an unusual


<!-- doc_3806d3c18816:p001:b014 | body_candidate | candidate_not_approved -->

phase transformation mechanism of 2D stanene, where ripples lead to nucleation of bilayer defects,


<!-- doc_3806d3c18816:p001:b015 | body_candidate | candidate_not_approved -->

densification into a disordered multilayer structure, followed by formation of bulk liquid at high


<!-- doc_3806d3c18816:p001:b016 | body_candidate | candidate_not_approved -->

temperature or nucleation and growth of the 3D bcc crystal at low temperature. The presented


<!-- doc_3806d3c18816:p001:b017 | body_candidate | candidate_not_approved -->

method opens possibilities for rapid development of fast accurate uncertainty-aware models for


<!-- doc_3806d3c18816:p001:b018 | body_candidate | candidate_not_approved -->

simulating long-time large-scale dynamics of complex materials.


<!-- doc_3806d3c18816:p001:b019 | body_candidate | candidate_not_approved -->

∗xiey@g.harvard.edu


<!-- doc_3806d3c18816:p001:b020 | body_candidate | candidate_not_approved -->

† bkoz@seas.harvard.edu


## PDF第2页 · article


<!-- doc_3806d3c18816:p002:b000 | body_candidate | candidate_not_approved -->

INTRODUCTION


<!-- doc_3806d3c18816:p002:b001 | body_candidate | candidate_not_approved -->

Density functional theory (DFT) is one of the most successful methods for simulating


<!-- doc_3806d3c18816:p002:b002 | body_candidate | candidate_not_approved -->

condensed matter thanks to a reasonable accuracy for a wide range of systems. Ab-initio


<!-- doc_3806d3c18816:p002:b003 | body_candidate | candidate_not_approved -->

molecular dynamics (AIMD) offers a way to simulate the atomic motion using forces com-


<!-- doc_3806d3c18816:p002:b004 | body_candidate | candidate_not_approved -->

puted at the DFT level. Unfortunately, computational requirements limit the time-scale and


<!-- doc_3806d3c18816:p002:b005 | body_candidate | candidate_not_approved -->

size of AIMD simulations to a few hundred atoms for a few hundred picoseconds of time,


<!-- doc_3806d3c18816:p002:b006 | body_candidate | candidate_not_approved -->

precluding investigation of phase transitions and heterogeneous reactions. Such large-scale


<!-- doc_3806d3c18816:p002:b007 | body_candidate | candidate_not_approved -->

molecular dynamics (MD) simulation must resort to empirically derived analytical inter-


<!-- doc_3806d3c18816:p002:b008 | body_candidate | candidate_not_approved -->

atomic force fields with fixed functional form [1–4], trading accuracy and transferability for


<!-- doc_3806d3c18816:p002:b009 | body_candidate | candidate_not_approved -->

larger length and time scales. Classical analytical force fields often do not match the accu-


<!-- doc_3806d3c18816:p002:b010 | body_candidate | candidate_not_approved -->

racy of ab-initio results, limiting simulations to describing results qualitatively at best or, at


<!-- doc_3806d3c18816:p002:b011 | body_candidate | candidate_not_approved -->

worst, deviating from the correct behavior. In order to broaden the reach of computational


<!-- doc_3806d3c18816:p002:b012 | body_candidate | candidate_not_approved -->

simulations, it would be desirable to compute forces with ab-initio accuracy at the same cost


<!-- doc_3806d3c18816:p002:b013 | body_candidate | candidate_not_approved -->

of classical interatomic force fields.


<!-- doc_3806d3c18816:p002:b014 | body_candidate | candidate_not_approved -->

In recent years, machine learning (ML) algorithms emerged as powerful tools in regression


<!-- doc_3806d3c18816:p002:b015 | body_candidate | candidate_not_approved -->

and classification problems. This interest has inspired several works to develop ML algo-


<!-- doc_3806d3c18816:p002:b016 | body_candidate | candidate_not_approved -->

rithms for interatomic force fields, for example neural-networks (NN) [5–12], MTP [13–15],


<!-- doc_3806d3c18816:p002:b017 | body_candidate | candidate_not_approved -->

FLARE [16, 17], GAP [18–21], SNAP [22], SchNet [23–25], DeePMD [26–28], among others.


<!-- doc_3806d3c18816:p002:b018 | body_candidate | candidate_not_approved -->

All these machine learning potentials can make predictions at near ab-initio accuracy, while


<!-- doc_3806d3c18816:p002:b019 | body_candidate | candidate_not_approved -->

greatly reducing the computational cost compared to DFT.


<!-- doc_3806d3c18816:p002:b020 | body_candidate | candidate_not_approved -->

However, most machine learning models have no predictive distributions which provide


<!-- doc_3806d3c18816:p002:b021 | body_candidate | candidate_not_approved -->

uncertainty for energy/force predictions. Without uncertainty, the training data is gener-


<!-- doc_3806d3c18816:p002:b022 | body_candidate | candidate_not_approved -->

ally selected from ab-initio calculations via a manual or random scheme. Determining the


<!-- doc_3806d3c18816:p002:b023 | body_candidate | candidate_not_approved -->

reliability of the force fields then becomes difficult, which could result in untrustworthy


<!-- doc_3806d3c18816:p002:b024 | body_candidate | candidate_not_approved -->

configurations in the molecular dynamics simulations. Therefore, uncertainty quantification


<!-- doc_3806d3c18816:p002:b025 | body_candidate | candidate_not_approved -->

is a highly desirable capability [29, 30]. Neural network potentials, e.g. ANI [11, 31] uses


<!-- doc_3806d3c18816:p002:b026 | body_candidate | candidate_not_approved -->

ensemble disagreement as an uncertainty measure. This statistical approach is, however,


<!-- doc_3806d3c18816:p002:b027 | body_candidate | candidate_not_approved -->

not guaranteed to yield reliable calibrated uncertainty. In addition, NN approaches usually


<!-- doc_3806d3c18816:p002:b028 | body_candidate | candidate_not_approved -->

require tens of thousands of data for training, and are a few orders of magnitude slower


<!-- doc_3806d3c18816:p002:b029 | body_candidate | candidate_not_approved -->

than analytical force fields. Bayesian models are promising for uncertainty quantification


<!-- doc_3806d3c18816:p002:b030 | body_candidate | candidate_not_approved -->

in atomistic simulations since they have an internal principled uncertainty quantification


## PDF第3页 · article


<!-- doc_3806d3c18816:p003:b000 | body_candidate | candidate_not_approved -->

mechanism, the variance of the posterior prediction distribution, which can be used to keep


<!-- doc_3806d3c18816:p003:b001 | body_candidate | candidate_not_approved -->

track of the error on forces during a molecular dynamics (MD) run. For instance, Jinnouchi


<!-- doc_3806d3c18816:p003:b002 | body_candidate | candidate_not_approved -->

et al. [32, 33] used high-dimensional SOAP descriptors with Bayesian linear regression [19].


<!-- doc_3806d3c18816:p003:b003 | body_candidate | candidate_not_approved -->

Gaussian Process (GP) regression [18, 19, 34–36] is a Bayesian method that has been shown


<!-- doc_3806d3c18816:p003:b004 | body_candidate | candidate_not_approved -->

to learn accurate forces with relatively small training data sets. Bartok et al. [21] used


<!-- doc_3806d3c18816:p003:b005 | body_candidate | candidate_not_approved -->

GP uncertainty with the GAP/SOAP framework to obtain only qualitative estimates of the


<!-- doc_3806d3c18816:p003:b006 | body_candidate | candidate_not_approved -->

force field’s accuracy. Recently Vandermause et al. [16] demonstrated a GP-based Bayesian


<!-- doc_3806d3c18816:p003:b007 | body_candidate | candidate_not_approved -->

active learning (BAL) scheme in the FLARE framework, utilizing rigorously principled and


<!-- doc_3806d3c18816:p003:b008 | body_candidate | candidate_not_approved -->

quantitatively calibrated uncertainty, applying it to a variety of multi-component materials.


<!-- doc_3806d3c18816:p003:b009 | body_candidate | candidate_not_approved -->

In the most common form, however, GP models require using the whole training data


<!-- doc_3806d3c18816:p003:b010 | body_candidate | candidate_not_approved -->

set for prediction of both the force and uncertainty, meaning that the computational cost of


<!-- doc_3806d3c18816:p003:b011 | body_candidate | candidate_not_approved -->

prediction grows linearly with the size of the training set, and so accuracy increases together


<!-- doc_3806d3c18816:p003:b012 | body_candidate | candidate_not_approved -->

with computational cost. In complex multi-component structures, more than O(102) training


<!-- doc_3806d3c18816:p003:b013 | body_candidate | candidate_not_approved -->

structures or O(103) local environments are typically required to construct an accurate GP


<!-- doc_3806d3c18816:p003:b014 | body_candidate | candidate_not_approved -->

model, which makes predictions slow [37, 38]. Because of the linear scaling of GP, the on-


<!-- doc_3806d3c18816:p003:b015 | body_candidate | candidate_not_approved -->

the-fly training becomes slower as more data are collected. This precludes the active learning


<!-- doc_3806d3c18816:p003:b016 | body_candidate | candidate_not_approved -->

of GP on larger system sizes which may be needed due to finite size effects, as well as longer


<!-- doc_3806d3c18816:p003:b017 | body_candidate | candidate_not_approved -->

time scales needed to explore phase space more thoroughly. To accelerate the on-the-fly


<!-- doc_3806d3c18816:p003:b018 | body_candidate | candidate_not_approved -->

training, fast and lossless mappings as approximations of both the force and uncertainty are


<!-- doc_3806d3c18816:p003:b019 | body_candidate | candidate_not_approved -->

desired, such that the mappings can replace GP to make predictions during the Bayesian


<!-- doc_3806d3c18816:p003:b020 | body_candidate | candidate_not_approved -->

active learning.


<!-- doc_3806d3c18816:p003:b021 | body_candidate | candidate_not_approved -->

The force mapping has been addressed by Glielmo et al.[34–36] and Vandermause et al.


<!-- doc_3806d3c18816:p003:b022 | body_candidate | candidate_not_approved -->

[16]. They noted that, for a suitable choice of the n-body kernel function, it is possible to


<!-- doc_3806d3c18816:p003:b023 | body_candidate | candidate_not_approved -->

decompose GP force/energy prediction into a summation of low-dimensional functions of


<!-- doc_3806d3c18816:p003:b024 | body_candidate | candidate_not_approved -->

atomic positions. As a result, one can construct a parametric mapping of the n-body kernel


<!-- doc_3806d3c18816:p003:b025 | body_candidate | candidate_not_approved -->

function combined with a fixed training set. This approach reaches a constant scaling, which


<!-- doc_3806d3c18816:p003:b026 | body_candidate | candidate_not_approved -->

increases the speed of the GP model without accuracy loss. We also present the formalism


<!-- doc_3806d3c18816:p003:b027 | body_candidate | candidate_not_approved -->

of the force mapping in the Methods section.


<!-- doc_3806d3c18816:p003:b028 | body_candidate | candidate_not_approved -->

Since the uncertainty plays a central role in the on-the-fly training [16] and also suffers


<!-- doc_3806d3c18816:p003:b029 | body_candidate | candidate_not_approved -->

from the linear-scaling complexity with respect to the training set size, it is desirable to


<!-- doc_3806d3c18816:p003:b030 | body_candidate | candidate_not_approved -->

have a similar mapping of the uncertainty as that of the force.
However, this was not


<!-- doc_3806d3c18816:p003:b031 | body_candidate | candidate_not_approved -->

attempted in [16, 34–36], since the mathematical form of the predictive variance results in


## PDF第4页 · article


<!-- doc_3806d3c18816:p004:b000 | body_candidate | candidate_not_approved -->

decomposition with twice the dimension of the corresponding mean function, dramatically


<!-- doc_3806d3c18816:p004:b001 | body_candidate | candidate_not_approved -->

increasing the computational cost of their evaluation with spline interpolation. Thus, to


<!-- doc_3806d3c18816:p004:b002 | body_candidate | candidate_not_approved -->

date there is no method that combines high accuracy, modest training data requirement


<!-- doc_3806d3c18816:p004:b003 | body_candidate | candidate_not_approved -->

and fast prediction of both forces and their principled Bayesian uncertainty. In this work,


<!-- doc_3806d3c18816:p004:b004 | body_candidate | candidate_not_approved -->

we introduce a dimensionality reduction technique for the uncertainty mapping, such that


<!-- doc_3806d3c18816:p004:b005 | body_candidate | candidate_not_approved -->

the interpolation can be done on the same dimensionality as the force mapping, enabling


<!-- doc_3806d3c18816:p004:b006 | body_candidate | candidate_not_approved -->

development and application of efficient Bayesian force field (BFF) models for complex


<!-- doc_3806d3c18816:p004:b007 | body_candidate | candidate_not_approved -->

materials.
The mathematical formalism of the uncertainty mapping is presented in the


<!-- doc_3806d3c18816:p004:b008 | body_candidate | candidate_not_approved -->

Methods section.


<!-- doc_3806d3c18816:p004:b009 | body_candidate | candidate_not_approved -->

In this article, we present an accurate mapping of both force (mean) and uncertainty


<!-- doc_3806d3c18816:p004:b010 | body_candidate | candidate_not_approved -->

(variance) implemented as the Mapped Gaussian Process (MGP) method. As a result, the


<!-- doc_3806d3c18816:p004:b011 | body_candidate | candidate_not_approved -->

MGP method benefits from the capability of quantifying uncertainty, while at the same


<!-- doc_3806d3c18816:p004:b012 | body_candidate | candidate_not_approved -->

time retaining cost independent of training size. The original BAL with GP can then be


<!-- doc_3806d3c18816:p004:b013 | body_candidate | candidate_not_approved -->

accelerated by the fast evaluation of forces and uncertainties of MGP. The training can also


<!-- doc_3806d3c18816:p004:b014 | body_candidate | candidate_not_approved -->

be extended to larger system sizes and longer time scales that are challenging for the full


<!-- doc_3806d3c18816:p004:b015 | body_candidate | candidate_not_approved -->

GP. To illustrate the performance for large-scale dynamics simulations, we incorporate the


<!-- doc_3806d3c18816:p004:b016 | body_candidate | candidate_not_approved -->

MGP force field with mean-only mapping in the parallel MD simulation code LAMMPS [39],


<!-- doc_3806d3c18816:p004:b017 | body_candidate | candidate_not_approved -->

and apply it to the investigation of phase transformation dynamics. The MGP force field is


<!-- doc_3806d3c18816:p004:b018 | body_candidate | candidate_not_approved -->

shown to be efficient for large-scale (million atom) simulations, achieving speeds comparable


<!-- doc_3806d3c18816:p004:b019 | body_candidate | candidate_not_approved -->

to classical analytical force fields, several orders of magnitude faster than available NN or


<!-- doc_3806d3c18816:p004:b020 | body_candidate | candidate_not_approved -->

full GP approaches.


<!-- doc_3806d3c18816:p004:b021 | body_candidate | candidate_not_approved -->

As a test application, we focus on stanene, a 2D material that has recently gathered


<!-- doc_3806d3c18816:p004:b022 | body_candidate | candidate_not_approved -->

attention as a quantum spin Hall insulator [40]. Moreover, the only published force field


<!-- doc_3806d3c18816:p004:b023 | body_candidate | candidate_not_approved -->

for stanene is, to the best of our knowledge, the bond-order potential by Cherukara et


<!-- doc_3806d3c18816:p004:b024 | body_candidate | candidate_not_approved -->

al.[41], which is fitted to capture stanene’s low-temperature crystalline characteristics but,


<!-- doc_3806d3c18816:p004:b025 | body_candidate | candidate_not_approved -->

as common to many empirical interatomic potentials, suffers in accuracy near the melting


<!-- doc_3806d3c18816:p004:b026 | body_candidate | candidate_not_approved -->

temperature. In particular, we show that MGP is capable of rapidly learning to describe a


<!-- doc_3806d3c18816:p004:b027 | body_candidate | candidate_not_approved -->

wide range of temperatures, below and around the melting temperature, and that we can


<!-- doc_3806d3c18816:p004:b028 | body_candidate | candidate_not_approved -->

efficiently monitor the uncertainty on forces at each time step of the molecular dynamics, and


<!-- doc_3806d3c18816:p004:b029 | body_candidate | candidate_not_approved -->

use this capability to iteratively increase the accuracy of the force field by hierarchical active


<!-- doc_3806d3c18816:p004:b030 | body_candidate | candidate_not_approved -->

training. Using parallel simulations of large-scale structures, we characterize the unusual


<!-- doc_3806d3c18816:p004:b031 | body_candidate | candidate_not_approved -->

phase transition, where the 2D monolayer transforms to bcc bulk Sn at the temperature of


## PDF第5页 · article


<!-- doc_3806d3c18816:p005:b000 | body_candidate | candidate_not_approved -->

200K, and melts to ultimately form a 3D liquid phase at the temperature of 500K.


<!-- doc_3806d3c18816:p005:b001 | body_candidate | candidate_not_approved -->

RESULTS


<!-- doc_3806d3c18816:p005:b002 | body_candidate | candidate_not_approved -->

Accelerated Bayesian Active Learning with Mapped Gaussian Processes


<!-- doc_3806d3c18816:p005:b003 | body_candidate | candidate_not_approved -->

In a MD simulation, it is likely that the system will evolve to atomic configurations unseen


<!-- doc_3806d3c18816:p005:b004 | body_candidate | candidate_not_approved -->

before, and are far from those in the training set. In this situation, the uncertainties of the


<!-- doc_3806d3c18816:p005:b005 | body_candidate | candidate_not_approved -->

predictions will grow to large values which may be considered unsatisfactory. Therefore,


<!-- doc_3806d3c18816:p005:b006 | body_candidate | candidate_not_approved -->

it is desirable to obtain an accurate estimate of the forces for such configurations using a


<!-- doc_3806d3c18816:p005:b007 | body_candidate | candidate_not_approved -->

relatively expensive first principles calculation, and add this new information to the training


<!-- doc_3806d3c18816:p005:b008 | body_candidate | candidate_not_approved -->

set of the GP regression model.


<!-- doc_3806d3c18816:p005:b009 | body_candidate | candidate_not_approved -->

This procedure is referred to as Bayesian Active Learning (BAL), where training exam-


<!-- doc_3806d3c18816:p005:b010 | body_candidate | candidate_not_approved -->

ples are added on the fly as more information is obtained about the problem. Bayesian


<!-- doc_3806d3c18816:p005:b011 | body_candidate | candidate_not_approved -->

machine learning models such as GP are particularly well-suited to such uncertainty-based


<!-- doc_3806d3c18816:p005:b012 | body_candidate | candidate_not_approved -->

active learning approaches, as they provide a well-defined probability distribution over model


<!-- doc_3806d3c18816:p005:b013 | body_candidate | candidate_not_approved -->

outputs which can be used to extract rigorous estimates of model uncertainty for any test


<!-- doc_3806d3c18816:p005:b014 | body_candidate | candidate_not_approved -->

point [42, 43].


<!-- doc_3806d3c18816:p005:b015 | body_candidate | candidate_not_approved -->

Here we adopt BAL to achieve automatic training of models for atomic forces, expanding


<!-- doc_3806d3c18816:p005:b016 | body_candidate | candidate_not_approved -->

on our earlier workflow [16]. This way the accuracy of the GP model increases with time,


<!-- doc_3806d3c18816:p005:b017 | body_candidate | candidate_not_approved -->

particularly in the configuration regions that are less explored and likely to be inaccurate.


<!-- doc_3806d3c18816:p005:b018 | caption_candidate | candidate_not_approved -->

FIG. 1. Bayesian active learning (BAL) workflow with MGP. Iterations of BAL can be run for


<!-- doc_3806d3c18816:p005:b019 | body_candidate | candidate_not_approved -->

different system sizes to refine the force field.


## PDF第6页 · article


<!-- doc_3806d3c18816:p006:b000 | body_candidate | candidate_not_approved -->

As mentioned above, GP regression cost scales linearly with the training set size, so


<!-- doc_3806d3c18816:p006:b001 | body_candidate | candidate_not_approved -->

the prediction of forces and uncertainties becomes more expensive as the BAL algorithm


<!-- doc_3806d3c18816:p006:b002 | body_candidate | candidate_not_approved -->

keeps adding data to the training set, hindering simulations of complex materials systems.


<!-- doc_3806d3c18816:p006:b003 | body_candidate | candidate_not_approved -->

The MGP approach is an essentially exact mapping of both mean and variance of the


<!-- doc_3806d3c18816:p006:b004 | body_candidate | candidate_not_approved -->

predicted forces from a full GP model for a fixed training set to a low-dimensional spline


<!-- doc_3806d3c18816:p006:b005 | body_candidate | candidate_not_approved -->

model. This approach has the ability to accelerate prediction of not only the mean, but


<!-- doc_3806d3c18816:p006:b006 | body_candidate | candidate_not_approved -->

also GP’s internal uncertainty without loss of accuracy. MGP is incorporated into the BAL


<!-- doc_3806d3c18816:p006:b007 | body_candidate | candidate_not_approved -->

workflow as depicted in Fig.1. In this scheme, the mapping is constructed every time the


<!-- doc_3806d3c18816:p006:b008 | body_candidate | candidate_not_approved -->

GP model is updated. Atomic forces and their uncertainties for MD are produced by MGP,


<!-- doc_3806d3c18816:p006:b009 | body_candidate | candidate_not_approved -->

reducing the computational cost of the full original GP prediction by orders of magnitude.


<!-- doc_3806d3c18816:p006:b010 | body_candidate | candidate_not_approved -->

We stress that not only is the MGP BFF faster than the original GP, but also its speedup


<!-- doc_3806d3c18816:p006:b011 | body_candidate | candidate_not_approved -->

is more pronounced as the training data set size NT increases. This is especially critical


<!-- doc_3806d3c18816:p006:b012 | body_candidate | candidate_not_approved -->

in complex systems with multiple atomic and molecular species and phases, where more


<!-- doc_3806d3c18816:p006:b013 | body_candidate | candidate_not_approved -->

training configurations are needed.


<!-- doc_3806d3c18816:p006:b014 | body_candidate | candidate_not_approved -->

In addition, fast evaluation of forces and their variances enables training the force field


<!-- doc_3806d3c18816:p006:b015 | body_candidate | candidate_not_approved -->

model on larger system sizes. Therefore, we can train the BFF using a hierarchical scheme,


<!-- doc_3806d3c18816:p006:b016 | body_candidate | candidate_not_approved -->

i.e. for different system sizes, we can run several iterations of active learning. First, a small


<!-- doc_3806d3c18816:p006:b017 | body_candidate | candidate_not_approved -->

system size is used to train the BFF using the BAL workflow. Then, we perform BAL


<!-- doc_3806d3c18816:p006:b018 | body_candidate | candidate_not_approved -->

on a larger system size, where DFT calculations are more expensive but are needed less


<!-- doc_3806d3c18816:p006:b019 | body_candidate | candidate_not_approved -->

frequently, in order to capture potentially new unexplored configurations such as defects


<!-- doc_3806d3c18816:p006:b020 | body_candidate | candidate_not_approved -->

that are automatically identified as high uncertainty by the model of the previous step.


<!-- doc_3806d3c18816:p006:b021 | body_candidate | candidate_not_approved -->

We note that DFT calculations scale as the 3rd power of the number of electrons in the


<!-- doc_3806d3c18816:p006:b022 | body_candidate | candidate_not_approved -->

system, so it is efficient to perform most of the training at smaller sizes, and to only require


<!-- doc_3806d3c18816:p006:b023 | body_candidate | candidate_not_approved -->

re-training on fewer large-scale structures. This way the hierarchical training scheme helps


<!-- doc_3806d3c18816:p006:b024 | body_candidate | candidate_not_approved -->

to overcome finite size effects and explore phenomena that cannot be captured with small


<!-- doc_3806d3c18816:p006:b025 | body_candidate | candidate_not_approved -->

system sizes, such as phase transformations.


<!-- doc_3806d3c18816:p006:b026 | body_candidate | candidate_not_approved -->

Case Study: 2D to 3D Transformation of Stanene


<!-- doc_3806d3c18816:p006:b027 | body_candidate | candidate_not_approved -->

To illustrate our method, we apply the mapped on-the-fly workflow (Fig.1) to study the


<!-- doc_3806d3c18816:p006:b028 | body_candidate | candidate_not_approved -->

phase transformation of stanene, a two-dimensional slightly buckled honeycomb lattice of tin.


<!-- doc_3806d3c18816:p006:b029 | body_candidate | candidate_not_approved -->

This structure has received much attention recently due to its unique topological electronic


## PDF第7页 · article


<!-- doc_3806d3c18816:p007:b000 | body_candidate | candidate_not_approved -->

properties. Stanene can be synthesized by molecular beam epitaxy [44] and has been shown


<!-- doc_3806d3c18816:p007:b001 | body_candidate | candidate_not_approved -->

to have topologically protected states in the band gap [45].
Moreover, tri-layer stanene


<!-- doc_3806d3c18816:p007:b002 | body_candidate | candidate_not_approved -->

is a superconductor [46]. As a demonstration of our methodology, here we want to focus


<!-- doc_3806d3c18816:p007:b003 | body_candidate | candidate_not_approved -->

on the less studied aspects of thermodynamic stability and phase transition mechanisms of


<!-- doc_3806d3c18816:p007:b004 | body_candidate | candidate_not_approved -->

free standing stanene. We note that a substrate is currently always used in the growth of


<!-- doc_3806d3c18816:p007:b005 | body_candidate | candidate_not_approved -->

stanene monolayers, and the interaction between the monolayer and the substrate will be


<!-- doc_3806d3c18816:p007:b006 | body_candidate | candidate_not_approved -->

investigated in a future work. By studying the intrinsic thermodynamics properties of the


<!-- doc_3806d3c18816:p007:b007 | body_candidate | candidate_not_approved -->

free-standing stanene, we are able to examine its stability and decomposition timescales as


<!-- doc_3806d3c18816:p007:b008 | body_candidate | candidate_not_approved -->

a function of temperature, which are relevant for device engineering.


<!-- doc_3806d3c18816:p007:b009 | body_candidate | candidate_not_approved -->

Despite the intense interest, capability is still lacking for accurate modeling of thermo-


<!-- doc_3806d3c18816:p007:b010 | body_candidate | candidate_not_approved -->

dynamic properties and phase stability of stanene, and most other 2D materials, for which


<!-- doc_3806d3c18816:p007:b011 | body_candidate | candidate_not_approved -->

∼nm scale supercells are required. Such simulations are beyond the ability of DFT, and to


<!-- doc_3806d3c18816:p007:b012 | body_candidate | candidate_not_approved -->

the best of our knowledge, the only published classical force field for stanene is a bond-order


<!-- doc_3806d3c18816:p007:b013 | body_candidate | candidate_not_approved -->

potential (BOP) [41]. Our focus is on developing an accurate potential to model the 2D


<!-- doc_3806d3c18816:p007:b014 | body_candidate | candidate_not_approved -->

melting process, which is a notoriously difficult problem to tackle with existing classical force


<!-- doc_3806d3c18816:p007:b015 | body_candidate | candidate_not_approved -->

fields. In fact, describing the melting mechanism of a 2D material is a highly non-trivial


<!-- doc_3806d3c18816:p007:b016 | body_candidate | candidate_not_approved -->

problem, since it can be characterized by specific behaviors such as defect formation and


<!-- doc_3806d3c18816:p007:b017 | body_candidate | candidate_not_approved -->

nucleation. For example, the melting of graphene is thought to occur in a temperature range


<!-- doc_3806d3c18816:p007:b018 | body_candidate | candidate_not_approved -->

between 4000K and 6000K [47–49], and seems to be characterized by the formation of defects,


<!-- doc_3806d3c18816:p007:b019 | body_candidate | candidate_not_approved -->

while above 6000K the structure melts directly into a totally disordered configuration. Since


<!-- doc_3806d3c18816:p007:b020 | body_candidate | candidate_not_approved -->

bulk tin melts at a much lower temperature (∼500K) than graphite (∼4300K), we expect


<!-- doc_3806d3c18816:p007:b021 | body_candidate | candidate_not_approved -->

that stanene will transform at a relatively low temperature. However, little is known about


<!-- doc_3806d3c18816:p007:b022 | body_candidate | candidate_not_approved -->

its melting mechanism and transition temperature. The MGP method is uniquely suited


<!-- doc_3806d3c18816:p007:b023 | body_candidate | candidate_not_approved -->

to describe the transformation processes, as it is scalable to large systems and capable of


<!-- doc_3806d3c18816:p007:b024 | body_candidate | candidate_not_approved -->

accurately describing any configuration that is sufficiently close to the training data.


<!-- doc_3806d3c18816:p007:b025 | body_candidate | candidate_not_approved -->

To train the force field for stanene, we start by training the MGP BFF using the BAL


<!-- doc_3806d3c18816:p007:b026 | body_candidate | candidate_not_approved -->

loop on a small system size, and gradually increase the size of the simulation, iteratively


<!-- doc_3806d3c18816:p007:b027 | body_candidate | candidate_not_approved -->

improving upon the force field developed for the smaller size.


<!-- doc_3806d3c18816:p007:b028 | body_candidate | candidate_not_approved -->

The DFT settings and the hyperparameters of GP are shown in Supplementary Table


<!-- doc_3806d3c18816:p007:b029 | body_candidate | candidate_not_approved -->

1.
The parameters of MGP model are shown in Supplementary Table 2.
The atomic


<!-- doc_3806d3c18816:p007:b030 | body_candidate | candidate_not_approved -->

configurations are plotted by OVITO [50].


<!-- doc_3806d3c18816:p007:b031 | body_candidate | candidate_not_approved -->

The first iteration of training is started with a 4 × 4 × 1 supercell of stanene (32 atoms in


## PDF第8页 · article


<!-- doc_3806d3c18816:p008:b000 | body_candidate | candidate_not_approved -->

total) and a 20 ps long MD simulation at a temperature of 50K. Subsequently, we increase the


<!-- doc_3806d3c18816:p008:b001 | body_candidate | candidate_not_approved -->

temperature of the system at 300K, 500K and 800K by velocity rescaling, and let the system


<!-- doc_3806d3c18816:p008:b002 | body_candidate | candidate_not_approved -->

evolve for 20, 30 and 30 ps respectively. This way we efficiently augment the training set with


<!-- doc_3806d3c18816:p008:b003 | body_candidate | candidate_not_approved -->

relevant configurations. During the simulation, DFT was called whenever the uncertainty on


<!-- doc_3806d3c18816:p008:b004 | body_candidate | candidate_not_approved -->

any single force component exceeded the current optimized noise parameter of the Gaussian


<!-- doc_3806d3c18816:p008:b005 | body_candidate | candidate_not_approved -->

process, after which the N = 1 atomic environment with the highest force uncertainty was


<!-- doc_3806d3c18816:p008:b006 | body_candidate | candidate_not_approved -->

added to the training set. Fig.2b shows the mean square displacement (MSD) of atoms


<!-- doc_3806d3c18816:p008:b007 | body_candidate | candidate_not_approved -->

during the on-the-fly BAL training. As one would expect, the DFT is called multiple times


<!-- doc_3806d3c18816:p008:b008 | body_candidate | candidate_not_approved -->

at the beginning of the MD simulation, since the model needs to build an initial training


<!-- doc_3806d3c18816:p008:b009 | body_candidate | candidate_not_approved -->

data set to make force predictions. Additionally, the DFT is called whenever temperature


<!-- doc_3806d3c18816:p008:b010 | body_candidate | candidate_not_approved -->

is increased, as the trajectory explores new configurations that have not been visited before.


<!-- doc_3806d3c18816:p008:b011 | body_candidate | candidate_not_approved -->

Clearly, the variance increases rapidly when temperature is increased.


<!-- doc_3806d3c18816:p008:b012 | body_candidate | candidate_not_approved -->

a
b


<!-- doc_3806d3c18816:p008:b013 | caption_candidate | candidate_not_approved -->

FIG. 2. Bayesian active learning of stanene. a. Pristine stanene, top view and front view. b.


<!-- doc_3806d3c18816:p008:b014 | body_candidate | candidate_not_approved -->

Atomic mean square displacement (MSD) of the on-the-fly training trajectory. The solid black


<!-- doc_3806d3c18816:p008:b015 | body_candidate | candidate_not_approved -->

line shows the MSD of the 32 atoms, the color blocks indicate time intervals corresponding to


<!-- doc_3806d3c18816:p008:b016 | body_candidate | candidate_not_approved -->

different temperatures, and the red dots represent events when DFT calculations are called as the


<!-- doc_3806d3c18816:p008:b017 | body_candidate | candidate_not_approved -->

uncertainty predictions exceed the data acquisition decision threshold and new data is added to


<!-- doc_3806d3c18816:p008:b018 | body_candidate | candidate_not_approved -->

the training set.


<!-- doc_3806d3c18816:p008:b019 | body_candidate | candidate_not_approved -->

In this small simulation, the stanene monolayer decomposes at 800K, where Sn atoms


<!-- doc_3806d3c18816:p008:b020 | body_candidate | candidate_not_approved -->

start moving around the simulation cell. This allows us to augment the training set with


<!-- doc_3806d3c18816:p008:b021 | body_candidate | candidate_not_approved -->

such disordered configurations. However, the small size of the simulation cell does not yet


<!-- doc_3806d3c18816:p008:b022 | body_candidate | candidate_not_approved -->

allow us to draw conclusions about the melting process of stanene: for this, we need a larger


## PDF第9页 · article


<!-- doc_3806d3c18816:p009:b000 | body_candidate | candidate_not_approved -->

simulation cell.


<!-- doc_3806d3c18816:p009:b001 | body_candidate | candidate_not_approved -->

a


<!-- doc_3806d3c18816:p009:b003 | body_candidate | candidate_not_approved -->

c


<!-- doc_3806d3c18816:p009:b002 | body_candidate | candidate_not_approved -->

b


<!-- doc_3806d3c18816:p009:b004 | caption_candidate | candidate_not_approved -->

FIG. 3. Uncertainty and accuracy in the Bayesian active learning. a. Uncertainty of the force


<!-- doc_3806d3c18816:p009:b005 | body_candidate | candidate_not_approved -->

predictions in the whole MD trajectory decreases in three iterations. b. Mean absolute errors


<!-- doc_3806d3c18816:p009:b006 | body_candidate | candidate_not_approved -->

(MAE) of MGP forces against DFT in three iterations, validated on atomic structures of different


<!-- doc_3806d3c18816:p009:b007 | body_candidate | candidate_not_approved -->

phases. c. Upper: A snapshot of 2048 atoms from MD simulation at 500K, colored by MGP


<!-- doc_3806d3c18816:p009:b008 | body_candidate | candidate_not_approved -->

uncertainty. The outlined area has highest predicted uncertainty, since it contains a defect and a


<!-- doc_3806d3c18816:p009:b009 | body_candidate | candidate_not_approved -->

compact region not known to the first MGP model. Lower-left: Zoomed-in structure of the region


<!-- doc_3806d3c18816:p009:b010 | body_candidate | candidate_not_approved -->

of high uncertainty, colored by atomic heights (z-coordinate) to show the bilayer structure of the


<!-- doc_3806d3c18816:p009:b011 | body_candidate | candidate_not_approved -->

defect.
Lower-right: The same snapshot colored by coordination number, which shows strong


<!-- doc_3806d3c18816:p009:b012 | body_candidate | candidate_not_approved -->

correlation with the uncertainty measure.


<!-- doc_3806d3c18816:p009:b013 | body_candidate | candidate_not_approved -->

We continue with our hierarchical active learning scheme to refine the force field, but


<!-- doc_3806d3c18816:p009:b014 | body_candidate | candidate_not_approved -->

retaining the training data from the previous smaller MD run. We now increase the number


<!-- doc_3806d3c18816:p009:b015 | body_candidate | candidate_not_approved -->

of atoms in the simulation, which allows us to explore additional atomic configurations and


<!-- doc_3806d3c18816:p009:b016 | body_candidate | candidate_not_approved -->

improve the quality of the model. Since the system becomes larger and more computationally


## PDF第10页 · article


<!-- doc_3806d3c18816:p010:b000 | body_candidate | candidate_not_approved -->

expensive, instead of updating the model at each learning step, we update it at the end of


<!-- doc_3806d3c18816:p010:b001 | body_candidate | candidate_not_approved -->

each MD simulation. This “batching” approach is one of many possible training schemes


<!-- doc_3806d3c18816:p010:b002 | body_candidate | candidate_not_approved -->

and is chosen for reasons of efficiency. The procedure is as below:


<!-- doc_3806d3c18816:p010:b003 | body_candidate | candidate_not_approved -->

1. Run MD simulation on a system of a given size with MGP;


<!-- doc_3806d3c18816:p010:b004 | body_candidate | candidate_not_approved -->

2. Predict mapped uncertainties for the frames from the MD trajectory;


<!-- doc_3806d3c18816:p010:b005 | body_candidate | candidate_not_approved -->

3. Select frames of highest uncertainties in different structures (crystal, transition state


<!-- doc_3806d3c18816:p010:b006 | body_candidate | candidate_not_approved -->

and disordered phase) for additional DFT calculations;


<!-- doc_3806d3c18816:p010:b007 | body_candidate | candidate_not_approved -->

4. Add atomic environments from those frames based on uncertainty to the training set


<!-- doc_3806d3c18816:p010:b008 | body_candidate | candidate_not_approved -->

of GP;


<!-- doc_3806d3c18816:p010:b009 | body_candidate | candidate_not_approved -->

5. Construct a new MGP BFF using the updated GP;


<!-- doc_3806d3c18816:p010:b010 | body_candidate | candidate_not_approved -->

6. Repeat the process for same or larger simulation using the new BFF.


<!-- doc_3806d3c18816:p010:b011 | body_candidate | candidate_not_approved -->

The above steps form one iteration, and can be run several times to refine the force


<!-- doc_3806d3c18816:p010:b012 | body_candidate | candidate_not_approved -->

field. In our force field training for stanene, we performed one iteration of 32 atoms as


<!-- doc_3806d3c18816:p010:b013 | body_candidate | candidate_not_approved -->

described before, and two iterations all on the system size of 200 atoms at 500K, a relatively


<!-- doc_3806d3c18816:p010:b014 | body_candidate | candidate_not_approved -->

high temperature to explore diverse structures in the configuration phase space. We denote


<!-- doc_3806d3c18816:p010:b015 | body_candidate | candidate_not_approved -->

the MGP BFF from the on-the-fly training of 32 atoms as MGP-1, the ones from the two


<!-- doc_3806d3c18816:p010:b016 | body_candidate | candidate_not_approved -->

iterations of training on 200 atoms as MGP-2 and MGP-3. MD are simulated by MGP-1, 2,


<!-- doc_3806d3c18816:p010:b017 | body_candidate | candidate_not_approved -->

3 and the predicted uncertainties of the frames from the three MD trajectories predicted by


<!-- doc_3806d3c18816:p010:b018 | body_candidate | candidate_not_approved -->

MGP BFF are shown in Fig.3a. First, there is a drastic increase of uncertainty within each


<!-- doc_3806d3c18816:p010:b019 | body_candidate | candidate_not_approved -->

trajectory at a certain time. This increase corresponds to the transition from crystal lattice


<!-- doc_3806d3c18816:p010:b020 | body_candidate | candidate_not_approved -->

to a disordered phase, so the uncertainty acts as an automatic indicator of the structural


<!-- doc_3806d3c18816:p010:b021 | body_candidate | candidate_not_approved -->

change. Next, the uncertainties of MGP-1, 2, 3 decrease iteration by iteration, indicating our


<!-- doc_3806d3c18816:p010:b022 | body_candidate | candidate_not_approved -->

model becomes more confident as it collects more data. The mean absolute error (MAE) of


<!-- doc_3806d3c18816:p010:b023 | body_candidate | candidate_not_approved -->

force predictions of MGP BFF against DFT is investigated, as presented in Fig.3b, showing


<!-- doc_3806d3c18816:p010:b024 | body_candidate | candidate_not_approved -->

that MGP BFF becomes also more accurate with each subsequent training iterations. The


<!-- doc_3806d3c18816:p010:b025 | body_candidate | candidate_not_approved -->

accuracy of force prediction from MGP force field is also much higher than BOP [41] for


<!-- doc_3806d3c18816:p010:b026 | body_candidate | candidate_not_approved -->

different phases of stanene, as shown in Supplementary Table 4.


<!-- doc_3806d3c18816:p010:b027 | body_candidate | candidate_not_approved -->

It is worth noting that in the transition process of the simulation by MGP-1, there appear


<!-- doc_3806d3c18816:p010:b028 | body_candidate | candidate_not_approved -->

a bi-layer stacked defect and a specific compact triangular lattice around the defect. It is a


## PDF第11页 · article


<!-- doc_3806d3c18816:p011:b000 | body_candidate | candidate_not_approved -->

visibly new ordered structure different from the hexagonal stanene, and is thus missing in


<!-- doc_3806d3c18816:p011:b001 | body_candidate | candidate_not_approved -->

the initial training set, as shown in Fig.3c. The uncertainty is low in honeycomb lattice, as


<!-- doc_3806d3c18816:p011:b002 | body_candidate | candidate_not_approved -->

expected, and becomes high around the bi-layer defect, exhibiting also a strong correlation


<!-- doc_3806d3c18816:p011:b003 | body_candidate | candidate_not_approved -->

with the coordination number. Thus, the mapped uncertainty is an accurate automatic


<!-- doc_3806d3c18816:p011:b004 | body_candidate | candidate_not_approved -->

indicator of the novelty of the new configurations.
We note that after iterative model


<!-- doc_3806d3c18816:p011:b005 | body_candidate | candidate_not_approved -->

refinement by the hierarchical training scheme, the triangular lattice no longer appears in the


<!-- doc_3806d3c18816:p011:b006 | body_candidate | candidate_not_approved -->

simulation. This example illustrates how the hierarchical active learning scheme helps avoid


<!-- doc_3806d3c18816:p011:b007 | body_candidate | candidate_not_approved -->

qualitatively incorrect results that arise due to the a priori unknown relevant configurations.


<!-- doc_3806d3c18816:p011:b008 | body_candidate | candidate_not_approved -->

In contrast, a single-pass training of a force field based on manually chosen configurations


<!-- doc_3806d3c18816:p011:b009 | body_candidate | candidate_not_approved -->

is very likely to result in non-physical predictions.


<!-- doc_3806d3c18816:p011:b010 | body_candidate | candidate_not_approved -->

To investigate the full phase transition mehanism of stanene, we consider low tempera-


<!-- doc_3806d3c18816:p011:b011 | body_candidate | candidate_not_approved -->

ture (below 200K) and high temperature (above 500K) values, corresponding to the crystal


<!-- doc_3806d3c18816:p011:b012 | body_candidate | candidate_not_approved -->

and liquid phase for bulk tin. In studying the graphite-diamond transition, Khaliullin et


<!-- doc_3806d3c18816:p011:b013 | body_candidate | candidate_not_approved -->

al.[51] identified that nucleation and growth of the disordered phase play key roles in the


<!-- doc_3806d3c18816:p011:b014 | body_candidate | candidate_not_approved -->

phase transition process. We also find that in stanene the phase transition begins with the


<!-- doc_3806d3c18816:p011:b015 | body_candidate | candidate_not_approved -->

appearance of defects and the consequent nucleation and growth of the disordered phase


<!-- doc_3806d3c18816:p011:b016 | body_candidate | candidate_not_approved -->

that eventually transforms the structure.


<!-- doc_3806d3c18816:p011:b017 | body_candidate | candidate_not_approved -->

From DFT ab-initio calculations, the ground state energy of honeycomb monolayer is


<!-- doc_3806d3c18816:p011:b018 | body_candidate | candidate_not_approved -->

∼0.38 eV/atom higher than the bulk, so the 2D monolayer structure is expected to be


<!-- doc_3806d3c18816:p011:b019 | body_candidate | candidate_not_approved -->

metastable. The full transformation described below is therefore a sequence of 2D melting,


<!-- doc_3806d3c18816:p011:b020 | body_candidate | candidate_not_approved -->

followed by a kinetically controlled transition to the bulk phase of lower free energy. We


<!-- doc_3806d3c18816:p011:b021 | body_candidate | candidate_not_approved -->

set up the simulation of stanene monolayer of size 15.6nm × 18.1nm (3000 atoms), and


<!-- doc_3806d3c18816:p011:b022 | body_candidate | candidate_not_approved -->

run MD in the NPT ensemble for 3 ns at the temperature of 200K. We discover that the


<!-- doc_3806d3c18816:p011:b023 | body_candidate | candidate_not_approved -->

ordered honeycomb monolayer loses long-range order and undergoes densification, and finally


<!-- doc_3806d3c18816:p011:b024 | body_candidate | candidate_not_approved -->

rearranges into the bcc bulk structure spontaneously, following three transformation steps.


<!-- doc_3806d3c18816:p011:b025 | body_candidate | candidate_not_approved -->

At first, the atoms vibrate around the honeycomb lattice sites, and the monolayer remains


<!-- doc_3806d3c18816:p011:b026 | body_candidate | candidate_not_approved -->

in its ordered 2D phase (Fig.4a - 0.3 ns). The main deviation from the ideal lattice is the


<!-- doc_3806d3c18816:p011:b027 | body_candidate | candidate_not_approved -->

out-of-plane rippling due to membrane fluctuations. The fluctuating ripples are similar to


<!-- doc_3806d3c18816:p011:b028 | body_candidate | candidate_not_approved -->

what was reported in simulations of graphene [47–49]. Next, double-layer stacking defects


<!-- doc_3806d3c18816:p011:b029 | body_candidate | candidate_not_approved -->

appear due to buckling and densification. These defect regions grow and quickly expand to


<!-- doc_3806d3c18816:p011:b030 | body_candidate | candidate_not_approved -->

the whole system, indicative of a first order phase transition in 2D. The atomic configuration


<!-- doc_3806d3c18816:p011:b031 | body_candidate | candidate_not_approved -->

appears to be a “disordered” phase (Fig.4a - 0.8 ns). In this stage, the structure becomes


## PDF第12页 · article


<!-- doc_3806d3c18816:p012:b000 | body_candidate | candidate_not_approved -->

denser and increasingly three-dimensional driven by energetic gains from increasing Sn atom


<!-- doc_3806d3c18816:p012:b001 | body_candidate | candidate_not_approved -->

coordination, with the unit cell dimensions shrinking. Finally, patches of bcc lattice nucleate


<!-- doc_3806d3c18816:p012:b002 | body_candidate | candidate_not_approved -->

during the atomic rearrangement (Fig.4a - 1.6 ns), and those patches grow until the whole


<!-- doc_3806d3c18816:p012:b003 | body_candidate | candidate_not_approved -->

system forms the crystal bcc slab and atoms start vibrating around the lattice sites (Fig.4a


<!-- doc_3806d3c18816:p012:b004 | body_candidate | candidate_not_approved -->

- 2 ns).


<!-- doc_3806d3c18816:p012:b005 | body_candidate | candidate_not_approved -->

The stable phase of bulk tin below 286.35K is expected to be the α-phase with the dia-


<!-- doc_3806d3c18816:p012:b006 | body_candidate | candidate_not_approved -->

mond structure, which is different from what we observe here. The reason for the formation


<!-- doc_3806d3c18816:p012:b007 | body_candidate | candidate_not_approved -->

of the bcc phase is kinetic rather than thermodynamic, caused by a lower free energy barrier


<!-- doc_3806d3c18816:p012:b008 | body_candidate | candidate_not_approved -->

separating the 3D disordered structure from the bcc phase than the α-phase, making the


<!-- doc_3806d3c18816:p012:b009 | body_candidate | candidate_not_approved -->

former phase more kinetically accessible. One well-known example is the graphite-diamond


<!-- doc_3806d3c18816:p012:b010 | body_candidate | candidate_not_approved -->

transition, in which the meta-stable hexagonal diamond (HD) is obtained from hexagonal


<!-- doc_3806d3c18816:p012:b011 | body_candidate | candidate_not_approved -->

graphite (HG) in most laboratory synthesis, instead of the more thermodynamically stable


<!-- doc_3806d3c18816:p012:b012 | body_candidate | candidate_not_approved -->

cubic diamond (CD) [52–56]. Computational study [51] reveals that the higher in-layer dis-


<!-- doc_3806d3c18816:p012:b013 | body_candidate | candidate_not_approved -->

tortions result in higher energy barrier for HG - CD than HG - HD transformation, under


<!-- doc_3806d3c18816:p012:b014 | body_candidate | candidate_not_approved -->

most of the experimental conditions. We observe that the 2D stacking order-disorder and the


<!-- doc_3806d3c18816:p012:b015 | body_candidate | candidate_not_approved -->

3D crystallization transformation steps proceed via nucleation and growth, where the defect


<!-- doc_3806d3c18816:p012:b016 | body_candidate | candidate_not_approved -->

nuclei grow and turn the whole system into the intermediate disordered dense phase, while


<!-- doc_3806d3c18816:p012:b017 | body_candidate | candidate_not_approved -->

in the second step the bcc nuclei appear from the disordered configuration and grow, turning


<!-- doc_3806d3c18816:p012:b018 | body_candidate | candidate_not_approved -->

the system into the bcc crystal phase. Our simulation result implies the meta-stability of


<!-- doc_3806d3c18816:p012:b019 | body_candidate | candidate_not_approved -->

the free-standing stanene monolayer. The evidences provided by the MD simulation are


<!-- doc_3806d3c18816:p012:b020 | body_candidate | candidate_not_approved -->

consistent with the experimental fact that all the existing growths of the stanene monolayer


<!-- doc_3806d3c18816:p012:b021 | body_candidate | candidate_not_approved -->

are achieved on substrates [3, 44–46, 57–59]. The role that the substrate plays in stabilizing


<!-- doc_3806d3c18816:p012:b022 | body_candidate | candidate_not_approved -->

the two-dimensional stanene monolayer is thus of great interests and realistic significance,


<!-- doc_3806d3c18816:p012:b023 | body_candidate | candidate_not_approved -->

and will be investigated in our future work.


<!-- doc_3806d3c18816:p012:b024 | body_candidate | candidate_not_approved -->

To investigate the melting behavior at higher temperature, we focus on a 600 ps long MD


<!-- doc_3806d3c18816:p012:b025 | body_candidate | candidate_not_approved -->

run that starts from a pristine sample of stanene with size 39.4nm×22.7nm (10,000 atoms) at


<!-- doc_3806d3c18816:p012:b026 | body_candidate | candidate_not_approved -->

∼500K. A few frames of this simulations are shown in Fig.4b. The melting process can also


<!-- doc_3806d3c18816:p012:b027 | body_candidate | candidate_not_approved -->

be identified as three stages. The first stage is the development of large out-of-plane ripples


<!-- doc_3806d3c18816:p012:b028 | body_candidate | candidate_not_approved -->

in the free-standing 2D lattice. In the second stage, at around 100 ps, double-layer defects in


<!-- doc_3806d3c18816:p012:b029 | body_candidate | candidate_not_approved -->

the monolayer form and agglomerate, causing densification. After 200 ps, densification due


<!-- doc_3806d3c18816:p012:b030 | body_candidate | candidate_not_approved -->

to large patches of disordered structures lead to the formation of holes, and a large void area


<!-- doc_3806d3c18816:p012:b031 | body_candidate | candidate_not_approved -->

grows. We observe breaking of the 2-dimensionality of the crystal and formation of stacked


## PDF第13页 · article


<!-- doc_3806d3c18816:p013:b002 | body_candidate | candidate_not_approved -->

a
b


<!-- doc_3806d3c18816:p013:b000 | body_candidate | candidate_not_approved -->

100 ps
200 ps
0.3 ns
0.8 ns


<!-- doc_3806d3c18816:p013:b001 | body_candidate | candidate_not_approved -->

2 ns
1.6 ns
400 ps
600 ps


<!-- doc_3806d3c18816:p013:b003 | caption_candidate | candidate_not_approved -->

FIG. 4.
Large-scale molecular dynamics simulation of the inter-dimensional transformation of


<!-- doc_3806d3c18816:p013:b004 | body_candidate | candidate_not_approved -->

stanene. a. The monolayer - bulk transition at ∼200K. Using common neighbor analysis, the


<!-- doc_3806d3c18816:p013:b005 | body_candidate | candidate_not_approved -->

orange atoms are identified as bcc sites, and atoms of other colors are identified as other sites. b.


<!-- doc_3806d3c18816:p013:b006 | body_candidate | candidate_not_approved -->

Frames from ∼500K NPT simulation with 10,000 atoms (39.4nm × 22.7nm) at 100, 200, 400 and


<!-- doc_3806d3c18816:p013:b007 | body_candidate | candidate_not_approved -->

600 ps, showing the melting process of the monolayer.


<!-- doc_3806d3c18816:p013:b008 | body_candidate | candidate_not_approved -->

configurations where atoms climb over other atoms of 2D stanene. In the third stage, the


<!-- doc_3806d3c18816:p013:b009 | body_candidate | candidate_not_approved -->

disordered stacked configurations shrink into spherical liquid droplets connected by a neck


<!-- doc_3806d3c18816:p013:b010 | body_candidate | candidate_not_approved -->

(400 ps). Subsequently the droplets merge to form a large sphere, minimizing the surface


<!-- doc_3806d3c18816:p013:b011 | body_candidate | candidate_not_approved -->

energy (600 ps). In Supplementary Figure 3, we include more discussions and animations of


<!-- doc_3806d3c18816:p013:b012 | body_candidate | candidate_not_approved -->

the transition processes.


<!-- doc_3806d3c18816:p013:b013 | body_candidate | candidate_not_approved -->

Performance


<!-- doc_3806d3c18816:p013:b014 | body_candidate | candidate_not_approved -->

In this section, we discuss the computational cost of the MGP model in application to


<!-- doc_3806d3c18816:p013:b015 | body_candidate | candidate_not_approved -->

large scale MD simulations, and its advantages and limitations. Timing results are shown in


<!-- doc_3806d3c18816:p013:b016 | caption_candidate | candidate_not_approved -->

Fig.5a, comparing different models including DFT, full GP (without mapping; implemented


<!-- doc_3806d3c18816:p013:b017 | body_candidate | candidate_not_approved -->

in Python), MGP (with mapped force and uncertainty; Python), MGP-F (MGP with force


<!-- doc_3806d3c18816:p013:b018 | body_candidate | candidate_not_approved -->

prediction only; Python), MGP (force only; implemented in LAMMPS) and BOP (LAMMPS


<!-- doc_3806d3c18816:p013:b019 | body_candidate | candidate_not_approved -->

force field). For DFT, we tested prediction time for system sizes of 32 atoms and 200 atoms,


<!-- doc_3806d3c18816:p013:b020 | body_candidate | candidate_not_approved -->

where computational cost grows as the cube of the system size. The other algorithms’ cost


<!-- doc_3806d3c18816:p013:b021 | body_candidate | candidate_not_approved -->

scales linearly with system size, since they rely on local environments with finite cutoff


## PDF第14页 · article


<!-- doc_3806d3c18816:p014:b000 | body_candidate | candidate_not_approved -->

radius, we measure the same per atom computational cost for both system sizes.


<!-- doc_3806d3c18816:p014:b002 | body_candidate | candidate_not_approved -->

a


<!-- doc_3806d3c18816:p014:b001 | body_candidate | candidate_not_approved -->

b


<!-- doc_3806d3c18816:p014:b003 | caption_candidate | candidate_not_approved -->

FIG. 5.
Computational cost and scaling.
a.
The comparison of prediction time (s ×


<!-- doc_3806d3c18816:p014:b004 | body_candidate | candidate_not_approved -->

processors/atom) between DFT, full GP, MGP (Python, with force and uncertainty), MGP-F


<!-- doc_3806d3c18816:p014:b005 | body_candidate | candidate_not_approved -->

(Python, with force only), MGP (LAMMPS, with force only), BOP (LAMMPS). b. The scal-


<!-- doc_3806d3c18816:p014:b006 | body_candidate | candidate_not_approved -->

ing of MGP in LAMMPS with respect to different system sizes, in different phases. Green: 2D


<!-- doc_3806d3c18816:p014:b007 | body_candidate | candidate_not_approved -->

honeycomb lattice. Blue: 3D dense liquid.


<!-- doc_3806d3c18816:p014:b008 | body_candidate | candidate_not_approved -->

It is important to highlight the acceleration of the MGP relative to the original full GP.


<!-- doc_3806d3c18816:p014:b009 | body_candidate | candidate_not_approved -->

We present the timings of GP and MGP built from different training set sizes (100 and


<!-- doc_3806d3c18816:p014:b010 | body_candidate | candidate_not_approved -->

400 training data) in Fig.5, where the GP scales linearly. MGP-F (without uncertainty)


<!-- doc_3806d3c18816:p014:b011 | body_candidate | candidate_not_approved -->

and MGP (with uncertainty, fixed rank) are independent of the training set size. In the


## PDF第15页 · article


<!-- doc_3806d3c18816:p015:b000 | body_candidate | candidate_not_approved -->

stanene system MGP BFF is two orders of magnitude faster than GP with O(102) training


<!-- doc_3806d3c18816:p015:b001 | body_candidate | candidate_not_approved -->

data points when both force and variance are predicted, and the speedup becomes more


<!-- doc_3806d3c18816:p015:b002 | body_candidate | candidate_not_approved -->

significant as the GP collects more training data, as reported in Supplementary Figure 4.


<!-- doc_3806d3c18816:p015:b003 | body_candidate | candidate_not_approved -->

We also note that although the prediction of MGP gets rid of the linear scaling with training


<!-- doc_3806d3c18816:p015:b004 | body_candidate | candidate_not_approved -->

set size, the construction of the mappings does scale linearly with training set size, since it


<!-- doc_3806d3c18816:p015:b005 | body_candidate | candidate_not_approved -->

requires GP to make prediction on each grid point.


<!-- doc_3806d3c18816:p015:b006 | table_candidate | hold -->

System size (atoms)
1, 000, 000


<!-- doc_3806d3c18816:p015:b007 | table_candidate | hold -->

CPU number
256


<!-- doc_3806d3c18816:p015:b008 | table_candidate | hold -->

Thermostat
NVT


<!-- doc_3806d3c18816:p015:b009 | table_candidate | hold -->

Temperature (K)
100


<!-- doc_3806d3c18816:p015:b010 | table_candidate | hold -->

BOP cutoff(˚A)
6.0


<!-- doc_3806d3c18816:p015:b011 | table_candidate | hold -->

MGP cutoff(˚A)
7.2


<!-- doc_3806d3c18816:p015:b012 | table_candidate | hold -->

BOP speed (atom · timestep/processor/s) ∼2.3 × 106


<!-- doc_3806d3c18816:p015:b013 | table_candidate | hold -->

MGP speed (atom · timestep/processor/s) ∼5.0 × 105


<!-- doc_3806d3c18816:p015:b014 | caption_candidate | candidate_not_approved -->

TABLE 1. Performance in LAMMPS


<!-- doc_3806d3c18816:p015:b015 | body_candidate | candidate_not_approved -->

The cost of the MGP force field implemented in LAMMPS (force-only) is comparable to


<!-- doc_3806d3c18816:p015:b016 | body_candidate | candidate_not_approved -->

that of empirical interatomic BOP force field, since both BOP and MGP models consider


<!-- doc_3806d3c18816:p015:b017 | body_candidate | candidate_not_approved -->

interatomic distances within the local environment of a central atom and thus have similar


<!-- doc_3806d3c18816:p015:b018 | body_candidate | candidate_not_approved -->

computational cost at the same cutoffradius. For accurate simulations, however, the MGP


<!-- doc_3806d3c18816:p015:b019 | body_candidate | candidate_not_approved -->

uses a larger cutoffradius (7.2˚A) than what is used by the BOP (6˚A), and thus a simulation


<!-- doc_3806d3c18816:p015:b020 | body_candidate | candidate_not_approved -->

with our MGP force field for stanene is slower by a factor of 4 ∼7 approximately, see


<!-- doc_3806d3c18816:p015:b021 | body_candidate | candidate_not_approved -->

our test of 1 million atoms in Table 1. The computational cost of the MGP force field in


<!-- doc_3806d3c18816:p015:b022 | body_candidate | candidate_not_approved -->

LAMMPS as a function of the system size is shown in Fig.5b. The prefactor of the linear


<!-- doc_3806d3c18816:p015:b023 | body_candidate | candidate_not_approved -->

dependence depends on the number of pairs and triplets within a local environment. The


<!-- doc_3806d3c18816:p015:b024 | body_candidate | candidate_not_approved -->

scaling factor for the 2D honeycomb lattice structure is lower than for the dense 3D liquid,


<!-- doc_3806d3c18816:p015:b025 | body_candidate | candidate_not_approved -->

because each atom in the 3D liquid has more neighbors than the honeycomb lattice within


<!-- doc_3806d3c18816:p015:b026 | body_candidate | candidate_not_approved -->

the same cutoffradius.


<!-- doc_3806d3c18816:p015:b027 | body_candidate | candidate_not_approved -->

The hierarchical active learning scheme adopted here is an efficient path to systematically


<!-- doc_3806d3c18816:p015:b028 | body_candidate | candidate_not_approved -->

improve the force field.
However, it must be noted that the training is still limited by


<!-- doc_3806d3c18816:p015:b029 | body_candidate | candidate_not_approved -->

the system sizes that can be tackled with a DFT calculation. In fact, DFT calculations


## PDF第16页 · article


<!-- doc_3806d3c18816:p016:b000 | body_candidate | candidate_not_approved -->

with thousands of atoms are unaffordable.
To circumvent this problem, regions of high


<!-- doc_3806d3c18816:p016:b001 | body_candidate | candidate_not_approved -->

uncertainties may be cropped out of the large simulation cell, in order to perform DFT


<!-- doc_3806d3c18816:p016:b002 | body_candidate | candidate_not_approved -->

calculation on a smaller subset of atoms with a relevant structure. In this direction, we


<!-- doc_3806d3c18816:p016:b003 | body_candidate | candidate_not_approved -->

note that uncertainty is a local predicted property in MGP BFF, indicating how each atom


<!-- doc_3806d3c18816:p016:b004 | body_candidate | candidate_not_approved -->

contributes to the total uncertainty. In the Fig.3c we show that the largest uncertainty in an


<!-- doc_3806d3c18816:p016:b005 | body_candidate | candidate_not_approved -->

MD frame of 2048 atoms comes from regions close to defects, since these configurations are


<!-- doc_3806d3c18816:p016:b006 | body_candidate | candidate_not_approved -->

missing in the training set for that particular model. Therefore, one may use the uncertainty


<!-- doc_3806d3c18816:p016:b007 | body_candidate | candidate_not_approved -->

to automatically select a section of the crystal close to the high-uncertainty region, and use


<!-- doc_3806d3c18816:p016:b008 | body_candidate | candidate_not_approved -->

a DFT simulation to add a training data point to the MGP. Automatically constructing


<!-- doc_3806d3c18816:p016:b009 | body_candidate | candidate_not_approved -->

such structures remains an open challenge in complex materials. However, access to the


<!-- doc_3806d3c18816:p016:b010 | body_candidate | candidate_not_approved -->

local uncertainty for each force prediction already allows for assessment of reliability of


<!-- doc_3806d3c18816:p016:b011 | body_candidate | candidate_not_approved -->

simulations, and is central to the paradigm of BFFs.


<!-- doc_3806d3c18816:p016:b012 | body_candidate | candidate_not_approved -->

Finally, we mention that the descriptive power of our current BFF is limited due to the


<!-- doc_3806d3c18816:p016:b013 | body_candidate | candidate_not_approved -->

lack of full many-body interactions in GP kernel, since the n-body kernel only uses low-


<!-- doc_3806d3c18816:p016:b014 | body_candidate | candidate_not_approved -->

dimensional functions of crystal coordinates. In this work, we have implemented the MGP


<!-- doc_3806d3c18816:p016:b015 | body_candidate | candidate_not_approved -->

for 2- and 3-body interactions, which, for the mapping problem, translate to interpolation


<!-- doc_3806d3c18816:p016:b016 | body_candidate | candidate_not_approved -->

problems in 3 dimensions. The approach may be extended to higher interaction orders at the


<!-- doc_3806d3c18816:p016:b017 | body_candidate | candidate_not_approved -->

expense of computational efficiency, but it becomes expensive in terms of both computation


<!-- doc_3806d3c18816:p016:b018 | body_candidate | candidate_not_approved -->

and storage requirements for splines on uniform grids to reach a satisfactory accuracy. Many-


<!-- doc_3806d3c18816:p016:b019 | body_candidate | candidate_not_approved -->

body descriptors can be taken into account to increase the descriptive power. To map it


<!-- doc_3806d3c18816:p016:b020 | body_candidate | candidate_not_approved -->

in the same way as the methodology we introduced, it is necessary to have a descriptor


<!-- doc_3806d3c18816:p016:b021 | body_candidate | candidate_not_approved -->

such that it can be decomposed into low-dimensional functions. For example, the SOAP


<!-- doc_3806d3c18816:p016:b022 | body_candidate | candidate_not_approved -->

approach of Refs. [32, 33] cannot be mapped using the methodology followed in this work,


<!-- doc_3806d3c18816:p016:b023 | body_candidate | candidate_not_approved -->

since it relies on a high-dimensional descriptor. In particular, the interpolation procedure


<!-- doc_3806d3c18816:p016:b024 | body_candidate | candidate_not_approved -->

may be too computationally expensive to be a viable solution.


<!-- doc_3806d3c18816:p016:b025 | body_candidate | candidate_not_approved -->

DISCUSSION


<!-- doc_3806d3c18816:p016:b026 | body_candidate | candidate_not_approved -->

In conclusion, we present an extended method for mapping the Gaussian Process regres-


<!-- doc_3806d3c18816:p016:b027 | body_candidate | candidate_not_approved -->

sion model with many-body kernels, where we accurately parameterize both the force and


<!-- doc_3806d3c18816:p016:b028 | body_candidate | candidate_not_approved -->

its variance obtained from the original Bayesian model as functions of atomic configurations.


<!-- doc_3806d3c18816:p016:b029 | body_candidate | candidate_not_approved -->

The mapped forces and their variance are then utilized in an active learning workflow to ob-


## PDF第17页 · article


<!-- doc_3806d3c18816:p017:b000 | body_candidate | candidate_not_approved -->

tain a machine learned force field that includes its own uncertainty, the first realization of a


<!-- doc_3806d3c18816:p017:b001 | body_candidate | candidate_not_approved -->

fast Bayesian force field. The resulting model has near-quantum accuracy and computational


<!-- doc_3806d3c18816:p017:b002 | body_candidate | candidate_not_approved -->

cost comparable to empirical analytical interatomic potentials. Large scale simulations are


<!-- doc_3806d3c18816:p017:b003 | body_candidate | candidate_not_approved -->

used as a demonstration to investigate the microscopic details of inter-dimensional transfor-


<!-- doc_3806d3c18816:p017:b004 | body_candidate | candidate_not_approved -->

mation behavior of 2D stanene into 3D tin. We discover that the transformation proceeds by


<!-- doc_3806d3c18816:p017:b005 | body_candidate | candidate_not_approved -->

nucleation of bilayer defects, densification due to continued disordered multilayer stacking,


<!-- doc_3806d3c18816:p017:b006 | body_candidate | candidate_not_approved -->

and finally conversion into either crystalline or molten bulk tin, depending on temperature.


<!-- doc_3806d3c18816:p017:b007 | body_candidate | candidate_not_approved -->

This application shows that we can actively monitor the uncertainties of force predictions


<!-- doc_3806d3c18816:p017:b008 | body_candidate | candidate_not_approved -->

during molecular dynamics simulations and iteratively improve the model as the material


<!-- doc_3806d3c18816:p017:b009 | body_candidate | candidate_not_approved -->

undergoes reorganization, exploring diverse structures in the configuration phase space. The


<!-- doc_3806d3c18816:p017:b010 | body_candidate | candidate_not_approved -->

ability to reach simulation sizes of over 1 million atoms is promising for application of ma-


<!-- doc_3806d3c18816:p017:b011 | body_candidate | candidate_not_approved -->

chine learning force fields to study phase diagrams and transformation dynamics of complex


<!-- doc_3806d3c18816:p017:b012 | body_candidate | candidate_not_approved -->

systems, while automated active learning of force fields opens a way to accelerate wide-range


<!-- doc_3806d3c18816:p017:b013 | body_candidate | candidate_not_approved -->

material design and discovery.


<!-- doc_3806d3c18816:p017:b014 | body_candidate | candidate_not_approved -->

METHODS


<!-- doc_3806d3c18816:p017:b015 | body_candidate | candidate_not_approved -->

Background: Gaussian Process Force Field


<!-- doc_3806d3c18816:p017:b016 | body_candidate | candidate_not_approved -->

In this section, we summarize the GP model introduced in Ref. [16]. From here on, we


<!-- doc_3806d3c18816:p017:b017 | body_candidate | candidate_not_approved -->

use bold letters to denote matrices/vectors and regular letters for scalars/numbers.


<!-- doc_3806d3c18816:p017:b018 | body_candidate | candidate_not_approved -->

An atomic configuration is defined by atomic coordinates Rα, a vector of dimension equal


<!-- doc_3806d3c18816:p017:b019 | body_candidate | candidate_not_approved -->

to the number of atoms Natoms, where α labels the three Cartesian directions α = x, y, z.


<!-- doc_3806d3c18816:p017:b020 | body_candidate | candidate_not_approved -->

While in general the crystal may contain atoms of different species, we here consider only


<!-- doc_3806d3c18816:p017:b021 | body_candidate | candidate_not_approved -->

a single species case for the sake of simplicity. The results can be extended to the multi-


<!-- doc_3806d3c18816:p017:b022 | body_candidate | candidate_not_approved -->

component case, which is discussed in Supplementary Method 1.


<!-- doc_3806d3c18816:p017:b023 | body_candidate | candidate_not_approved -->

The objective of the GP regression model is to predict the forces Fα for an given atomic


<!-- doc_3806d3c18816:p017:b024 | body_candidate | candidate_not_approved -->

configuration Rα.
To this aim, we associate the forces of an atom i, Fi,α, to the local


<!-- doc_3806d3c18816:p017:b025 | body_candidate | candidate_not_approved -->

environment around this atom ρi. Fi,α can then be computed by comparing its environment


<!-- doc_3806d3c18816:p017:b026 | body_candidate | candidate_not_approved -->

with a training data set of atomic environments with known forces, which is quantified by


<!-- doc_3806d3c18816:p017:b027 | body_candidate | candidate_not_approved -->

distance d between the target environment and the training set.


<!-- doc_3806d3c18816:p017:b028 | body_candidate | candidate_not_approved -->

The atomic environment ρi of the atom i is defined as all the atoms that are within a


## PDF第18页 · article


<!-- doc_3806d3c18816:p018:b000 | body_candidate | candidate_not_approved -->

sphere of a cutoffradius rcut centered at the atom i. We proceed by partitioning this atomic


<!-- doc_3806d3c18816:p018:b001 | body_candidate | candidate_not_approved -->

environment ρi into a set of n-atom subsets, denoted by ρ(n)
i . A distance d(n) can be defined


<!-- doc_3806d3c18816:p018:b002 | body_candidate | candidate_not_approved -->

to quantify the difference between environments. We show examples of n = 2 and n = 3 on


<!-- doc_3806d3c18816:p018:b003 | body_candidate | candidate_not_approved -->

the construction of ρ(n)
i
and d(n). For n = 2, ρ(2)
i
is a set of pairs p, between central atom i


<!-- doc_3806d3c18816:p018:b004 | body_candidate | candidate_not_approved -->

and another atom i′ in ρi,


<!-- doc_3806d3c18816:p018:b005 | body_candidate | candidate_not_approved -->

ρ(2)
i
= {p = (i, i′); i′ ∈ρi, i′ ̸= i};
(1)


<!-- doc_3806d3c18816:p018:b006 | body_candidate | candidate_not_approved -->

To each atomic pair p we associate an interatomic distance rp between the two atoms. The


<!-- doc_3806d3c18816:p018:b007 | body_candidate | candidate_not_approved -->

distance metric between two pairs p and q is then defined as (rp −rq)2. And the distance


<!-- doc_3806d3c18816:p018:b008 | body_candidate | hold -->

metric between two atomic environments ρ(2)
i
and ρ(2)
j
is defined as


<!-- doc_3806d3c18816:p018:b009 | body_candidate | candidate_not_approved -->

(d(2)
ij )2 =
X


<!-- doc_3806d3c18816:p018:b011 | body_candidate | candidate_not_approved -->

(rp −rq)2.
(2)


<!-- doc_3806d3c18816:p018:b010 | body_candidate | candidate_not_approved -->

p∈ρ(2)
i
,q∈ρ(2)
j


<!-- doc_3806d3c18816:p018:b012 | body_candidate | candidate_not_approved -->

This distance d(2) will be used to determine the two-body contribution to the atomic forces,


<!-- doc_3806d3c18816:p018:b013 | body_candidate | candidate_not_approved -->

for the purposes of constructing the kernel function.


<!-- doc_3806d3c18816:p018:b014 | body_candidate | candidate_not_approved -->

This construction can be extended to higher order interatomic interactions. In this work,


<!-- doc_3806d3c18816:p018:b015 | body_candidate | candidate_not_approved -->

we also include three-body interactions, corresponding to n = 3. Similar to the two-body


<!-- doc_3806d3c18816:p018:b016 | body_candidate | candidate_not_approved -->

case, the set ρ(3)
i
of triplets p between the central atom i and two other atoms i′ and i′′ in ρi


<!-- doc_3806d3c18816:p018:b017 | body_candidate | candidate_not_approved -->

is defined as,


<!-- doc_3806d3c18816:p018:b018 | body_candidate | candidate_not_approved -->

ρ(3)
i
= {p = (i, i′, i′′); i′, i′′ ∈ρi, i′ ̸= i, i′′ ̸= i, i′ ̸= i′′} .
(3)


<!-- doc_3806d3c18816:p018:b019 | body_candidate | candidate_not_approved -->

This time, each triplet p is characterized by a vector rp = {rp,1, rp,2, rp,3}, which represents


<!-- doc_3806d3c18816:p018:b020 | body_candidate | candidate_not_approved -->

the three interatomic distances of this atomic triplet p. Including permutation, the distance


<!-- doc_3806d3c18816:p018:b021 | body_candidate | candidate_not_approved -->

metric between two triplets p and q can be defined as P


<!-- doc_3806d3c18816:p018:b022 | body_candidate | candidate_not_approved -->

u,v(rp,u −rq,v)2. And the 3-body


<!-- doc_3806d3c18816:p018:b023 | body_candidate | hold -->

distance metric between two atomic environments ρ(3)
i
and ρ(3)
j
is


<!-- doc_3806d3c18816:p018:b024 | body_candidate | candidate_not_approved -->

(d(3)
ij )2 =
X


<!-- doc_3806d3c18816:p018:b026 | body_candidate | candidate_not_approved -->

X


<!-- doc_3806d3c18816:p018:b027 | body_candidate | candidate_not_approved -->

u,v
(rp,u −rq,v)2 .
(4)


<!-- doc_3806d3c18816:p018:b025 | body_candidate | candidate_not_approved -->

p∈ρ(3)
i
,q∈ρ(3)
j


<!-- doc_3806d3c18816:p018:b028 | body_candidate | candidate_not_approved -->

Having now defined a distance between atomic environments, we can build a GP re-


<!-- doc_3806d3c18816:p018:b029 | body_candidate | candidate_not_approved -->

gression model for atomic forces. We define the equivariant force-force kernel function to


<!-- doc_3806d3c18816:p018:b030 | body_candidate | candidate_not_approved -->

compare two atomic environments as


<!-- doc_3806d3c18816:p018:b034 | body_candidate | hold -->

∂2k(n)(ρ(n)
i , ρ(n)
j )
∂Riα∂Riβ
,
(5)


<!-- doc_3806d3c18816:p018:b031 | body_candidate | candidate_not_approved -->

kαβ(ρi, ρj) =
X


<!-- doc_3806d3c18816:p018:b032 | body_candidate | hold -->

n
k(n)
αβ (ρ(n)
i , ρ(n)
j ) =
X


<!-- doc_3806d3c18816:p018:b033 | body_candidate | candidate_not_approved -->

n


## PDF第19页 · article


<!-- doc_3806d3c18816:p019:b000 | body_candidate | candidate_not_approved -->

where α and β label Cartesian coordinates, and
∂
∂Riα indicates the partial derivative of


<!-- doc_3806d3c18816:p019:b001 | body_candidate | candidate_not_approved -->

the kernel with respect to the position of atom i.
The n-body energy kernel function


<!-- doc_3806d3c18816:p019:b002 | body_candidate | candidate_not_approved -->

k(n)(ρ(n)
i , ρ(n)
j ) is first expressed in terms of the partitions of n atoms of the two atomic


<!-- doc_3806d3c18816:p019:b003 | body_candidate | candidate_not_approved -->

environments ρi and ρj, and is defined as:


<!-- doc_3806d3c18816:p019:b008 | body_candidate | hold -->

σ(n)
sig exp

−(d(n)
ij )2


<!-- doc_3806d3c18816:p019:b010 | body_candidate | hold -->


ϕ(n)
cut ,
(6)


<!-- doc_3806d3c18816:p019:b004 | body_candidate | candidate_not_approved -->

k(n)(ρ(n)
i , ρ(n)
j ) =
X


<!-- doc_3806d3c18816:p019:b006 | body_candidate | candidate_not_approved -->

˜k(n)(p, q) =
X


<!-- doc_3806d3c18816:p019:b009 | body_candidate | candidate_not_approved -->

2(l(n))2


<!-- doc_3806d3c18816:p019:b005 | body_candidate | candidate_not_approved -->

p∈ρ(n)
i
q∈ρ(n)
j


<!-- doc_3806d3c18816:p019:b007 | body_candidate | candidate_not_approved -->

p∈ρ(n)
i
q∈ρ(n)
j


<!-- doc_3806d3c18816:p019:b011 | body_candidate | candidate_not_approved -->

where ˜k(n)(p, q) is a Gaussian kernel function, built using the definition of distance between


<!-- doc_3806d3c18816:p019:b012 | body_candidate | candidate_not_approved -->

n-atoms subsets as described before. The σ(n)
sig and l(n) are hyperparameters independent of p


<!-- doc_3806d3c18816:p019:b013 | body_candidate | candidate_not_approved -->

and q, that set the signal variance related to the maximum uncertainty and the length scale,


<!-- doc_3806d3c18816:p019:b014 | body_candidate | candidate_not_approved -->

respectively. The smooth cutofffunction ϕ(n)
cut dampens the kernel to zero as interatomic


<!-- doc_3806d3c18816:p019:b015 | body_candidate | candidate_not_approved -->

distances approach rcut. In this work, we chose a quadratic form for the cutofffunction,


<!-- doc_3806d3c18816:p019:b016 | body_candidate | candidate_not_approved -->

ϕ(2)
cut(p, q) = (rq −rcut)2(rp −rcut)2,
(7)


<!-- doc_3806d3c18816:p019:b017 | body_candidate | candidate_not_approved -->

ϕ(3)
cut(p, q) =
Y


<!-- doc_3806d3c18816:p019:b018 | body_candidate | candidate_not_approved -->

s
(rs
p −rcut)2 Y


<!-- doc_3806d3c18816:p019:b019 | body_candidate | candidate_not_approved -->

t
(rt
q −rcut)2.
(8)


<!-- doc_3806d3c18816:p019:b020 | body_candidate | candidate_not_approved -->

The GP regression model uses training data as a reference set of NT atomic environments.


<!-- doc_3806d3c18816:p019:b021 | body_candidate | candidate_not_approved -->

In particular, predictions of force values and variances require a 3NT×3NT covariance matrix


<!-- doc_3806d3c18816:p019:b022 | body_candidate | candidate_not_approved -->

Σ = Σiα,jβ = kαβ(ρi, ρj) + σ2
nδijδαβ
(9)


<!-- doc_3806d3c18816:p019:b023 | body_candidate | candidate_not_approved -->

where σn is a noise parameter (indices iα and jβ are grouped together).
We define an


<!-- doc_3806d3c18816:p019:b024 | body_candidate | candidate_not_approved -->

auxiliary 3NT dimensional vector η with components


<!-- doc_3806d3c18816:p019:b025 | body_candidate | candidate_not_approved -->

ηiα := (Σ−1)iα,jβFjβ .
(10)


<!-- doc_3806d3c18816:p019:b026 | body_candidate | candidate_not_approved -->

In order to make a prediction of forces and their errors on a target structure ρi, we


<!-- doc_3806d3c18816:p019:b027 | body_candidate | candidate_not_approved -->

compute the Gaussian kernel vector ¯kiα for atom i and a direction α (α = x, y, z), where the


<!-- doc_3806d3c18816:p019:b028 | body_candidate | candidate_not_approved -->

components of the vector are kernel distances (¯kiα)jβ := kαβ(ρi, ρj) between the prediction


<!-- doc_3806d3c18816:p019:b029 | body_candidate | candidate_not_approved -->

iα and the training set points jβ, j = 1, ..., NT, β = x, y, z. Finally, the predictions of the


<!-- doc_3806d3c18816:p019:b030 | body_candidate | candidate_not_approved -->

mean value of the Cartesian component α of the force Fiα acting on the atom at the center


<!-- doc_3806d3c18816:p019:b031 | body_candidate | candidate_not_approved -->

of the atomic environment ρi and its variance Viα are given by [60]:


<!-- doc_3806d3c18816:p019:b032 | body_candidate | candidate_not_approved -->

Fiα = ¯k⊤
iαη ,
(11)


<!-- doc_3806d3c18816:p019:b033 | body_candidate | candidate_not_approved -->

Viα = kαα(ρi, ρi) −¯k⊤
iαΣ−1¯kiα .
(12)


## PDF第20页 · article


<!-- doc_3806d3c18816:p020:b000 | body_candidate | candidate_not_approved -->

We notice that this formulation has two major computational bottlenecks, that we intend


<!-- doc_3806d3c18816:p020:b001 | body_candidate | candidate_not_approved -->

to address in this work. First, the vector ¯kiα needs to be constructed for every force predic-


<!-- doc_3806d3c18816:p020:b002 | body_candidate | candidate_not_approved -->

tion; for each atom, the evaluation of ¯kiα requires the evaluation of the kernel between the


<!-- doc_3806d3c18816:p020:b003 | body_candidate | candidate_not_approved -->

atomic environment and the entire training data set, i.e. NT calls to the Gaussian kernel.


<!-- doc_3806d3c18816:p020:b004 | body_candidate | candidate_not_approved -->

We discuss an approach to speed up the evaluation of ¯kiα. Second, every variance calculation


<!-- doc_3806d3c18816:p020:b005 | body_candidate | candidate_not_approved -->

requires a matrix-vector multiplication that is computationally expensive, and thus will be


<!-- doc_3806d3c18816:p020:b006 | body_candidate | candidate_not_approved -->

further discussed in the Methods section.


<!-- doc_3806d3c18816:p020:b007 | body_candidate | candidate_not_approved -->

Mapped Force Field


<!-- doc_3806d3c18816:p020:b008 | body_candidate | candidate_not_approved -->

In GP regression, a kernel function is used to build weights that depend on the distance


<!-- doc_3806d3c18816:p020:b009 | body_candidate | candidate_not_approved -->

from training data: training data that are similar to the test data contribute with a larger


<!-- doc_3806d3c18816:p020:b010 | body_candidate | candidate_not_approved -->

weight, and vice versa, dissimilar training data contributes less. To make a prediction on a


<!-- doc_3806d3c18816:p020:b011 | body_candidate | candidate_not_approved -->

data point (force on an atom in its local environment), the GP regression model requires the


<!-- doc_3806d3c18816:p020:b012 | body_candidate | candidate_not_approved -->

evaluation of the kernel between such point and all the NT training set data points. The GP


<!-- doc_3806d3c18816:p020:b013 | body_candidate | candidate_not_approved -->

mean prediction is a weighted average of the training labels, using the distances as measured


<!-- doc_3806d3c18816:p020:b014 | body_candidate | candidate_not_approved -->

by the kernel function as weights. In Eq. 11, we notice that the predictive mean requires the


<!-- doc_3806d3c18816:p020:b015 | body_candidate | candidate_not_approved -->

evaluation of a 3NT-dimensional vector ¯kiα, which quantitatively weighs the contribution to


<!-- doc_3806d3c18816:p020:b016 | body_candidate | candidate_not_approved -->

the test atomic environment ρi coming from the training atomic environments ρj.


<!-- doc_3806d3c18816:p020:b017 | body_candidate | candidate_not_approved -->

In the following discussion, we consider a specific subset size n, capturing n-body atomic


<!-- doc_3806d3c18816:p020:b018 | body_candidate | candidate_not_approved -->

structure information, i.e. (¯k(n)
iα )jβ = k(n)
αβ (ρ(n)
i , ρ(n)
j ) without loss of generality. The same


<!-- doc_3806d3c18816:p020:b019 | body_candidate | candidate_not_approved -->

treatment below can be implemented on each n and summed over the mappings of all “n”s


<!-- doc_3806d3c18816:p020:b020 | body_candidate | candidate_not_approved -->

to get the final prediction if we are using a kernel function of the form of Eq.5.


<!-- doc_3806d3c18816:p020:b021 | body_candidate | candidate_not_approved -->

Starting with the idea introduced in Ref. [34], the kernel definition (Eq.6) allows us to


<!-- doc_3806d3c18816:p020:b022 | body_candidate | candidate_not_approved -->

decompose the force prediction into contributions from n-atom subsets, and to decompose


<!-- doc_3806d3c18816:p020:b023 | body_candidate | candidate_not_approved -->

the variance into contributions from pairs of n-atom subsets.


<!-- doc_3806d3c18816:p020:b024 | body_candidate | candidate_not_approved -->

To see this, we first note that the kernel vector of atomic environments ρi can be decom-


<!-- doc_3806d3c18816:p020:b025 | body_candidate | candidate_not_approved -->

posed into the kernel of all the n-atom subsets in ρi, and the kernel of an n-atom subset p


<!-- doc_3806d3c18816:p020:b026 | body_candidate | candidate_not_approved -->

can be further decomposed into the contributions from all the n −1 neighbor atoms (except


<!-- doc_3806d3c18816:p020:b027 | body_candidate | candidate_not_approved -->

for the center atom i). We denote rs
p := Rs−Ri as a bond in p, where s labels the remaining


<!-- doc_3806d3c18816:p020:b028 | body_candidate | candidate_not_approved -->

n −1 neighbor atoms, and introduce the unit vector ˆrs
p := rs
p/rs
p denoting the direction of


## PDF第21页 · article


<!-- doc_3806d3c18816:p021:b000 | body_candidate | candidate_not_approved -->

the bond. Then the force kernel has decomposition


<!-- doc_3806d3c18816:p021:b001 | body_candidate | candidate_not_approved -->

¯k(n)
iα =
X


<!-- doc_3806d3c18816:p021:b003 | body_candidate | candidate_not_approved -->

˜k(n)
iα (p) =
X


<!-- doc_3806d3c18816:p021:b005 | body_candidate | candidate_not_approved -->

X


<!-- doc_3806d3c18816:p021:b006 | body_candidate | hold -->

s
µ(n)
s (p)ˆrs
p,α ,
(13)


<!-- doc_3806d3c18816:p021:b002 | body_candidate | candidate_not_approved -->

p∈ρi


<!-- doc_3806d3c18816:p021:b004 | body_candidate | candidate_not_approved -->

p


<!-- doc_3806d3c18816:p021:b007 | body_candidate | candidate_not_approved -->

where


<!-- doc_3806d3c18816:p021:b008 | body_candidate | candidate_not_approved -->

h
˜k(n)
iα (p)
i


<!-- doc_3806d3c18816:p021:b009 | body_candidate | candidate_not_approved -->

jβ := ∂2˜k(n)(p, q)


<!-- doc_3806d3c18816:p021:b010 | body_candidate | candidate_not_approved -->

∂Ri
α∂Rj
β
(14)


<!-- doc_3806d3c18816:p021:b011 | body_candidate | candidate_not_approved -->

and


<!-- doc_3806d3c18816:p021:b012 | body_candidate | candidate_not_approved -->

h
µ(n)
s (p)
i


<!-- doc_3806d3c18816:p021:b013 | body_candidate | candidate_not_approved -->

jβ :=
X


<!-- doc_3806d3c18816:p021:b015 | body_candidate | candidate_not_approved -->

X


<!-- doc_3806d3c18816:p021:b017 | body_candidate | candidate_not_approved -->

∂2˜k(n)(p, q)


<!-- doc_3806d3c18816:p021:b018 | body_candidate | hold -->

∂rs
p∂rt
q
ˆrt
q,β
(15)


<!-- doc_3806d3c18816:p021:b014 | body_candidate | candidate_not_approved -->

q∈ρj


<!-- doc_3806d3c18816:p021:b016 | body_candidate | candidate_not_approved -->

t


<!-- doc_3806d3c18816:p021:b019 | body_candidate | candidate_not_approved -->

are vectors in R3NT space. In the first equality of Eq.13 we used the decomposition of Eq.


<!-- doc_3806d3c18816:p021:b020 | body_candidate | candidate_not_approved -->

6, and in the second equality we first convert the derivative from atomic coordinates to the


<!-- doc_3806d3c18816:p021:b021 | body_candidate | candidate_not_approved -->

relative distances of the n-atom subset, then take advantage of the fact that the kernel only


<!-- doc_3806d3c18816:p021:b022 | body_candidate | candidate_not_approved -->

depends on relative distances between atoms, i.e. rs
p = ∥rs
p∥.


<!-- doc_3806d3c18816:p021:b023 | body_candidate | candidate_not_approved -->

Therefore, forces may be written as


<!-- doc_3806d3c18816:p021:b024 | body_candidate | candidate_not_approved -->

F (n)
iα =
X


<!-- doc_3806d3c18816:p021:b026 | body_candidate | candidate_not_approved -->

X


<!-- doc_3806d3c18816:p021:b027 | body_candidate | hold -->

s
f (n)
s
(p)ˆrs
p,α .
(16)


<!-- doc_3806d3c18816:p021:b025 | body_candidate | candidate_not_approved -->

p∈ρi


<!-- doc_3806d3c18816:p021:b028 | body_candidate | candidate_not_approved -->

where


<!-- doc_3806d3c18816:p021:b029 | body_candidate | hold -->

f (n)
s
(p) := µ(n)
s
⊤(p)η
(17)


<!-- doc_3806d3c18816:p021:b030 | body_candidate | candidate_not_approved -->

and η is define in Eq.10.


<!-- doc_3806d3c18816:p021:b031 | body_candidate | candidate_not_approved -->

As noted in Ref. [34], we can achieve a better scaling by a computationally efficient


<!-- doc_3806d3c18816:p021:b032 | body_candidate | candidate_not_approved -->

parametric method, i.e. an approximate way for constructing such functions f. In fact, a


<!-- doc_3806d3c18816:p021:b033 | body_candidate | candidate_not_approved -->

parametric function can quickly yield the value without evaluating kernel distances from all


<!-- doc_3806d3c18816:p021:b034 | body_candidate | candidate_not_approved -->

the GP training points, making the cost independent of the size of the training set, thus


<!-- doc_3806d3c18816:p021:b035 | body_candidate | candidate_not_approved -->

remove a computational bottleneck of the full GP implementation.


<!-- doc_3806d3c18816:p021:b036 | body_candidate | candidate_not_approved -->

In order to achieve an effective parametrization of these weight functions, we use a cubic


<!-- doc_3806d3c18816:p021:b037 | body_candidate | candidate_not_approved -->

spline interpolation on a uniform grid of points, which benefits from having an analytic form


<!-- doc_3806d3c18816:p021:b038 | body_candidate | candidate_not_approved -->

and a continuous second derivative. By increasing the number of points in the uniform grid,


<!-- doc_3806d3c18816:p021:b039 | body_candidate | candidate_not_approved -->

the MGP BFF prediction can be made arbitrarily close to the original functions.


<!-- doc_3806d3c18816:p021:b040 | body_candidate | candidate_not_approved -->

The construction of the mapped force field includes the following steps:


<!-- doc_3806d3c18816:p021:b041 | body_candidate | candidate_not_approved -->

Step 1: Define a uniform grid of points {xk ∈[a, b](n
2)} in the space of distances given by


<!-- doc_3806d3c18816:p021:b042 | body_candidate | candidate_not_approved -->

the vectors rp. The lower bound a ≥0 is chosen to be smaller than the minimal interatomic


## PDF第22页 · article


<!-- doc_3806d3c18816:p022:b000 | body_candidate | candidate_not_approved -->

distance, and the upper bound b can be set to the cutoffradius of atomic neighborhoods,


<!-- doc_3806d3c18816:p022:b001 | body_candidate | hold -->

above which the prediction vanishes (using the zero prior of GP), and
 n
2

= n(n−1)


<!-- doc_3806d3c18816:p022:b002 | body_candidate | candidate_not_approved -->

2
is the


<!-- doc_3806d3c18816:p022:b003 | body_candidate | candidate_not_approved -->

number of interatomic distances in the n-atom subset.


<!-- doc_3806d3c18816:p022:b004 | body_candidate | candidate_not_approved -->

Step 2: A GP model with a fixed training set yields the values {f (n)
s
(xk)} for each grid


<!-- doc_3806d3c18816:p022:b005 | body_candidate | candidate_not_approved -->

point xk using Eq.17.


<!-- doc_3806d3c18816:p022:b006 | body_candidate | hold -->

Step 3: Interpolate with a cubic spline function ˆf (n)
s
through the points {(x(n)
k , f (n)
s
(xk))}.


<!-- doc_3806d3c18816:p022:b007 | body_candidate | candidate_not_approved -->

In prediction, contributions from all n-bodies are added up, so the force of local environ-


<!-- doc_3806d3c18816:p022:b008 | body_candidate | candidate_not_approved -->

ment ρ is predicted as:


<!-- doc_3806d3c18816:p022:b009 | body_candidate | candidate_not_approved -->

ˆFα(ρ) =
X


<!-- doc_3806d3c18816:p022:b011 | body_candidate | candidate_not_approved -->

X


<!-- doc_3806d3c18816:p022:b013 | body_candidate | candidate_not_approved -->

X


<!-- doc_3806d3c18816:p022:b014 | body_candidate | hold -->

s
ˆf (n)
s
(p)ˆrs
p,α .


<!-- doc_3806d3c18816:p022:b010 | body_candidate | candidate_not_approved -->

n


<!-- doc_3806d3c18816:p022:b012 | body_candidate | candidate_not_approved -->

p∈ρ(n)


<!-- doc_3806d3c18816:p022:b015 | body_candidate | candidate_not_approved -->

Mapped Variance Field


<!-- doc_3806d3c18816:p022:b016 | body_candidate | candidate_not_approved -->

Using a derivation similar to that of the force decomposition (Eq.16), we derive the


<!-- doc_3806d3c18816:p022:b017 | body_candidate | candidate_not_approved -->

decomposition of the variance


<!-- doc_3806d3c18816:p022:b020 | body_candidate | candidate_not_approved -->

X


<!-- doc_3806d3c18816:p022:b023 | body_candidate | candidate_not_approved -->

X


<!-- doc_3806d3c18816:p022:b018 | body_candidate | candidate_not_approved -->

Viα =
X


<!-- doc_3806d3c18816:p022:b024 | body_candidate | hold -->

s,t
v(n,n′)
s,t
(p, q)ˆrs
p,αˆrt
q,α ,
(18)


<!-- doc_3806d3c18816:p022:b019 | body_candidate | candidate_not_approved -->

n,n′


<!-- doc_3806d3c18816:p022:b021 | body_candidate | candidate_not_approved -->

p∈ρ(n)


<!-- doc_3806d3c18816:p022:b022 | body_candidate | candidate_not_approved -->

q∈ρ(n′)


<!-- doc_3806d3c18816:p022:b025 | body_candidate | candidate_not_approved -->

where


<!-- doc_3806d3c18816:p022:b026 | body_candidate | hold -->

v(n,n′)
s,t
(p, q) := δnn′˜k(n)
αα(p, q) −µ(n)
s (p)⊤Σ−1µ(n′)
t
(q) .
(19)


<!-- doc_3806d3c18816:p022:b027 | body_candidate | candidate_not_approved -->

with the covariance matrix Σ defined in Eq.9.


<!-- doc_3806d3c18816:p022:b028 | body_candidate | candidate_not_approved -->

We note that the domain of the variance function v has dimensionality twice that of f,


<!-- doc_3806d3c18816:p022:b029 | body_candidate | candidate_not_approved -->

so that when the interaction order n > 3, the number of grid points becomes prohibitively


<!-- doc_3806d3c18816:p022:b030 | body_candidate | candidate_not_approved -->

large to efficiently map v. Even for a 3-body kernel, when v is a 6-D function, we find that


<!-- doc_3806d3c18816:p022:b031 | body_candidate | candidate_not_approved -->

the evaluation of the variance, both in terms of computational time and memory footprint,


<!-- doc_3806d3c18816:p022:b032 | body_candidate | candidate_not_approved -->

limits its usage to simple benchmarks.


<!-- doc_3806d3c18816:p022:b033 | body_candidate | candidate_not_approved -->

An efficient evaluation of the variance is critical for adopting Bayesian active learning.


<!-- doc_3806d3c18816:p022:b034 | body_candidate | candidate_not_approved -->

We now discuss a key result of this work and introduce an accurate yet efficient approximate


<!-- doc_3806d3c18816:p022:b035 | body_candidate | candidate_not_approved -->

mapping field for the variance. In particular, we focus on simplifying the vector µ(n)
s (p),


<!-- doc_3806d3c18816:p022:b036 | body_candidate | candidate_not_approved -->

which, from our tests, is the most computationally expensive term for predicting variance.


<!-- doc_3806d3c18816:p022:b037 | body_candidate | candidate_not_approved -->

In particular, since µ(n)
s (p) evaluates the kernel function between the test point p and all


## PDF第23页 · article


<!-- doc_3806d3c18816:p023:b000 | body_candidate | candidate_not_approved -->

the training points, it scales linearly with the training set size. By implementing a mapping


<!-- doc_3806d3c18816:p023:b001 | body_candidate | candidate_not_approved -->

of the variance weight field, the cost of variance prediction depends only on the rank of our


<!-- doc_3806d3c18816:p023:b002 | body_candidate | candidate_not_approved -->

dimension reduction approach, and is independent of the training data set size.


<!-- doc_3806d3c18816:p023:b003 | body_candidate | candidate_not_approved -->

To this aim, we first define the vector ψ(n)
s (p) := L−1µ(n)
s (p) ∈R3NT, where L is the


<!-- doc_3806d3c18816:p023:b004 | body_candidate | candidate_not_approved -->

Cholesky decomposition of Σ, i.e. Σ = LL⊤, so that Eq. 19 can be written as


<!-- doc_3806d3c18816:p023:b005 | body_candidate | hold -->

v(n,n′)
s,t
(p, q) = δnn′˜k(n)
α,α(p, q) −ψ(n)
s (p)⊤ψ(n′)
t
(q) .
(20)


<!-- doc_3806d3c18816:p023:b006 | body_candidate | candidate_not_approved -->

The domain of vector function ψ(n)
s (p) is half the dimensionality of that of v(n,n′)
s,t
(p, q).


<!-- doc_3806d3c18816:p023:b007 | body_candidate | candidate_not_approved -->

As a first idea, since each component of ψ(n) has domain of lower dimensionality, one


<!-- doc_3806d3c18816:p023:b008 | body_candidate | candidate_not_approved -->

may think of building 3NT spline functions to interpolate the 3NT components separately,


<!-- doc_3806d3c18816:p023:b009 | body_candidate | candidate_not_approved -->

which means the number of spline functions needed grows with the training set size.


<!-- doc_3806d3c18816:p023:b010 | body_candidate | candidate_not_approved -->

To achieve a more efficient mapping of ψ(n)
s , we take advantage of the principal compo-


<!-- doc_3806d3c18816:p023:b011 | body_candidate | candidate_not_approved -->

nent analysis (PCA), a common dimensionality reduction method. The construction of the


<!-- doc_3806d3c18816:p023:b012 | body_candidate | candidate_not_approved -->

mapped variance field includes the following steps:


<!-- doc_3806d3c18816:p023:b013 | body_candidate | candidate_not_approved -->

Step 1: We start by evaluating the function values on the uniform grid {xk ∈[a, b](n
2), k =


<!-- doc_3806d3c18816:p023:b014 | body_candidate | candidate_not_approved -->

1, . . . , G} as introduced in the section above. At each grid point xk, we evaluate the vectors


<!-- doc_3806d3c18816:p023:b015 | body_candidate | hold -->

ψ(n)
s (xk) and use them to build the matrix M(n)
s
:= (ψ(n)
s (x1), ψ(n)
s (x2), ..., ψ(n)
s (xG))⊤∈


<!-- doc_3806d3c18816:p023:b016 | body_candidate | candidate_not_approved -->

RG×3NT.


<!-- doc_3806d3c18816:p023:b017 | body_candidate | candidate_not_approved -->

Step 2: In PCA we perform singular value decomposition (SVD) on M(n)
s , such that


<!-- doc_3806d3c18816:p023:b018 | body_candidate | hold -->

M(n)
s
= U(n)
s Λ(n)
s (V(n)
s )⊤, where U(n)
s
∈RG×3NT and V(n)
s
∈R3NT×3NT have orthogonal


<!-- doc_3806d3c18816:p023:b019 | body_candidate | candidate_not_approved -->

columns, and Λ(n)
s
∈R3NT×3NT is diagonal.


<!-- doc_3806d3c18816:p023:b020 | body_candidate | candidate_not_approved -->

Step 3: We reduce the dimensionality by picking the m largest eigenvalues of Λ(n)
s
and


<!-- doc_3806d3c18816:p023:b021 | body_candidate | hold -->

their corresponding eigenvectors from U(n)
s
and V(n)
s
(here we assume that eigenvalues are


<!-- doc_3806d3c18816:p023:b022 | body_candidate | candidate_not_approved -->

ordered). Then, we readily obtain a low-rank approximation as


<!-- doc_3806d3c18816:p023:b023 | body_candidate | hold -->

M(n)
s
≈¯M(n)
s
= ¯U(n)
s
¯Λ(n)
s ( ¯V(n)
s )⊤,
(21)


<!-- doc_3806d3c18816:p023:b024 | body_candidate | hold -->

with ¯Λ(n)
s
∈Rm×m, ¯U(n)
s
∈RG×m, and ¯V(n)
s
∈R3NT×m.


<!-- doc_3806d3c18816:p023:b025 | body_candidate | hold -->

Step 4: Define φ(n)
s
:= ( ¯V(n)
s )⊤ψ(n)
s , which is a vector in Rm, and interpolate this vector


<!-- doc_3806d3c18816:p023:b026 | body_candidate | candidate_not_approved -->

between its values at the grid points {xk} (in detail, φ(n)
s,i (xk) = ¯U (n)
s,ij ¯Λ(n)
s,j , for i, j = 1, ..., m).


<!-- doc_3806d3c18816:p023:b027 | body_candidate | candidate_not_approved -->

As done previously for the force mapping, spline interpolation ˆφ can now be used for ap-


<!-- doc_3806d3c18816:p023:b028 | body_candidate | candidate_not_approved -->

proximating the φ(n)
s
vector as well.


## PDF第24页 · article


<!-- doc_3806d3c18816:p024:b000 | body_candidate | candidate_not_approved -->

Therefore, the MGP prediction of the variance is given by


<!-- doc_3806d3c18816:p024:b001 | body_candidate | hold -->

ˆv(n,n′)
s,t
(p, q) := δnn′˜k(n)
α,α(p, q) −ˆφ(n)
s (p)⊤( ¯V(n)
s )⊤¯V(n′)
t
ˆφ(n′)
t
(q) .
(22)


<!-- doc_3806d3c18816:p024:b002 | body_candidate | candidate_not_approved -->

In this form, the variance would still require a multiplication between two matrices of size


<!-- doc_3806d3c18816:p024:b003 | body_candidate | candidate_not_approved -->

m × 3NT. However, we note that the computational cost of total variance can be reduced


<!-- doc_3806d3c18816:p024:b004 | body_candidate | hold -->

ˆVα(ρ) = kα,α(ρ, ρ) −
 X


<!-- doc_3806d3c18816:p024:b010 | body_candidate | hold -->

2
.
(23)


<!-- doc_3806d3c18816:p024:b006 | body_candidate | candidate_not_approved -->

X


<!-- doc_3806d3c18816:p024:b008 | body_candidate | candidate_not_approved -->

X


<!-- doc_3806d3c18816:p024:b009 | body_candidate | hold -->

s
¯V(n)
s
ˆφ(n)
s (p)ˆrs
p,α


<!-- doc_3806d3c18816:p024:b005 | body_candidate | candidate_not_approved -->

n


<!-- doc_3806d3c18816:p024:b007 | body_candidate | candidate_not_approved -->

p∈ρ(n)


<!-- doc_3806d3c18816:p024:b011 | body_candidate | candidate_not_approved -->

Nominally, the calculation of the second term in the variance still scales with the data set


<!-- doc_3806d3c18816:p024:b012 | body_candidate | candidate_not_approved -->

size NT, since the size of ¯V(n) depends on NT. However, we find the cost of the vector-matrix


<!-- doc_3806d3c18816:p024:b013 | body_candidate | candidate_not_approved -->

multiplication negligible compared to evaluations of the self-kernel function (the 1st term


<!-- doc_3806d3c18816:p024:b014 | body_candidate | candidate_not_approved -->

in Eq.22). Therefore, we have formulated a way to significantly speed up the calculation of


<!-- doc_3806d3c18816:p024:b015 | body_candidate | candidate_not_approved -->

the variance, which only weakly depends on the training set size. In addition, by tuning the


<!-- doc_3806d3c18816:p024:b016 | body_candidate | candidate_not_approved -->

PCA rank m, we can optimize the balance between accuracy and efficiency, increasing the


<!-- doc_3806d3c18816:p024:b017 | body_candidate | candidate_not_approved -->

flexibility of this model.


<!-- doc_3806d3c18816:p024:b018 | body_candidate | candidate_not_approved -->

The convergence of the accuracy of mapped forces and uncertainty with different grid


<!-- doc_3806d3c18816:p024:b019 | body_candidate | candidate_not_approved -->

numbers G and ranks m is discussed in Supplementary Figure 2.


<!-- doc_3806d3c18816:p024:b020 | body_candidate | candidate_not_approved -->

DATA AVAILABILITY


<!-- doc_3806d3c18816:p024:b021 | body_candidate | candidate_not_approved -->

The code used to generate results in this paper, and the related data are published in


<!-- doc_3806d3c18816:p024:b022 | body_candidate | candidate_not_approved -->

Materials Cloud Archive [61] with DOI: 10.24435/materialscloud:qg-99 [62].


<!-- doc_3806d3c18816:p024:b023 | body_candidate | candidate_not_approved -->

CODE AVAILABILITY


<!-- doc_3806d3c18816:p024:b024 | body_candidate | candidate_not_approved -->

The algorithm for the MGP and mapped Bayesian active learning has been implemented


<!-- doc_3806d3c18816:p024:b025 | body_candidate | candidate_not_approved -->

in the open-source package FLARE [16] and is publicly available online: https://github.


<!-- doc_3806d3c18816:p024:b026 | body_candidate | candidate_not_approved -->

com/mir-group/flare.


<!-- doc_3806d3c18816:p024:b027 | body_candidate | candidate_not_approved -->

The python scripts for generating the stanene force field and MD simulations are also


<!-- doc_3806d3c18816:p024:b028 | body_candidate | candidate_not_approved -->

publicly available online: https://github.com/YuuuXie/Stanene_FLARE.


## PDF第25页 · article


<!-- doc_3806d3c18816:p025:b000 | back_matter_candidate | hold -->

ACKNOWLEDGEMENT


<!-- doc_3806d3c18816:p025:b001 | back_matter_candidate | hold -->

We thank Steven Torrisi and Simon Batzner for help with the development of the FLARE


<!-- doc_3806d3c18816:p025:b002 | back_matter_candidate | hold -->

code. We thank Anders Johansson for the development of the KOKKOS GPU acceleration


<!-- doc_3806d3c18816:p025:b003 | back_matter_candidate | hold -->

of the MGP LAMMPS pair style. We thank Dr. Nicola Molinari, Dr. Aldo Glielmo, Dr.


<!-- doc_3806d3c18816:p025:b004 | back_matter_candidate | hold -->

Claudio Zeni, Dr. Sebastian Matera, Dr. Christoph Scheurer, Dr. Nakib Protik and Jenny


<!-- doc_3806d3c18816:p025:b005 | back_matter_candidate | hold -->

Coulter for useful discussions. Y.X. is supported by the US Department of Energy (DOE)


<!-- doc_3806d3c18816:p025:b006 | back_matter_candidate | hold -->

Office of Basic Energy Sciences under Award No. DE-SC0020128. L.S. is supported by the


<!-- doc_3806d3c18816:p025:b007 | back_matter_candidate | hold -->

Integrated Mesoscale Architectures for Sustainable Catalysis (IMASC), an Energy Frontier


<!-- doc_3806d3c18816:p025:b008 | back_matter_candidate | hold -->

Research Center funded by the US Department of Energy (DOE) Office of Basic Energy


<!-- doc_3806d3c18816:p025:b009 | back_matter_candidate | hold -->

Sciences under Award No. DE-SC0012573. A.C. is supported by the Harvard Quantum


<!-- doc_3806d3c18816:p025:b010 | back_matter_candidate | hold -->

Initiative. J.V. is supported by Robert Bosch LLC and the National Science Foundation


<!-- doc_3806d3c18816:p025:b011 | back_matter_candidate | hold -->

(NSF), Office of Advanced Cyberinfrastructure, Award No. 2003725.


<!-- doc_3806d3c18816:p025:b012 | back_matter_candidate | hold -->

AUTHOR CONTRIBUTIONS


<!-- doc_3806d3c18816:p025:b013 | back_matter_candidate | hold -->

Y.X. developed the mapped variance method. J.V. led the development of the FLARE


<!-- doc_3806d3c18816:p025:b014 | back_matter_candidate | hold -->

Bayesian active learning framework, with contributions from L.S. and Y.X. Y.X. imple-


<!-- doc_3806d3c18816:p025:b015 | back_matter_candidate | hold -->

mented the Bayesian active learning training workflow based on the mapped Bayesian force


<!-- doc_3806d3c18816:p025:b016 | back_matter_candidate | hold -->

field. L.S. and Y.X. developed the LAMMPS pair style for the mapped force fields. Y.X.


<!-- doc_3806d3c18816:p025:b017 | back_matter_candidate | hold -->

trained the models for stanene and performed molecular dynamics and analysis. A.C. guided


<!-- doc_3806d3c18816:p025:b018 | back_matter_candidate | hold -->

the setup of DFT calculations. B.K. initiated and supervised the work and contributed to


<!-- doc_3806d3c18816:p025:b019 | back_matter_candidate | hold -->

algorithm development. Y.X. wrote the manuscript, with contributions from all authors.


<!-- doc_3806d3c18816:p025:b020 | back_matter_candidate | hold -->

COMPETING INTERESTS


<!-- doc_3806d3c18816:p025:b021 | back_matter_candidate | hold -->

The authors declare no competing financial or non-financial interests.


<!-- doc_3806d3c18816:p025:b022 | references_candidate | hold -->

REFERENCES


<!-- doc_3806d3c18816:p025:b023 | references_candidate | hold -->

[1] Van Duin, A. C., Dasgupta, S., Lorant, F. & Goddard, W. A. Reaxff: a reactive force field


<!-- doc_3806d3c18816:p025:b024 | references_candidate | hold -->

for hydrocarbons. J. Phys. Chem. A 105, 9396–9409 (2001).


## PDF第26页 · article


<!-- doc_3806d3c18816:p026:b000 | references_candidate | hold -->

[2] Chenoweth, K., Van Duin, A. C. & Goddard, W. A. Reaxffreactive force field for molecular


<!-- doc_3806d3c18816:p026:b001 | references_candidate | hold -->

dynamics simulations of hydrocarbon oxidation. J. Phys. Chem. A 112, 1040–1053 (2008).


<!-- doc_3806d3c18816:p026:b002 | references_candidate | hold -->

[3] Baskes, M. Application of the embedded-atom method to covalent materials: a semiempirical


<!-- doc_3806d3c18816:p026:b003 | references_candidate | hold -->

potential for silicon. Phys. Rev. Lett. 59, 2666 (1987).


<!-- doc_3806d3c18816:p026:b004 | references_candidate | hold -->

[4] Lindsay, L. & Broido, D. Optimized tersoffand brenner empirical potential parameters for lat-


<!-- doc_3806d3c18816:p026:b005 | references_candidate | hold -->

tice dynamics and phonon thermal transport in carbon nanotubes and graphene. Phys. Rev. B


<!-- doc_3806d3c18816:p026:b006 | references_candidate | hold -->

81, 205441 (2010).


<!-- doc_3806d3c18816:p026:b007 | references_candidate | hold -->

[5] Behler, J. & Parrinello, M. Generalized neural-network representation of high-dimensional


<!-- doc_3806d3c18816:p026:b008 | references_candidate | hold -->

potential-energy surfaces. Phys. Rev. Lett. 98, 146401 (2007).


<!-- doc_3806d3c18816:p026:b009 | references_candidate | hold -->

[6] Behler, J. Atom-centered symmetry functions for constructing high-dimensional neural net-


<!-- doc_3806d3c18816:p026:b010 | references_candidate | hold -->

work potentials. J. Chem. Phys. 134, 074106 (2011).


<!-- doc_3806d3c18816:p026:b011 | references_candidate | hold -->

[7] Behler, J. Neural network potential-energy surfaces in chemistry: a tool for large-scale simu-


<!-- doc_3806d3c18816:p026:b012 | references_candidate | hold -->

lations. Phys. Chem. Chem. Phys 13, 17930–17955 (2011).


<!-- doc_3806d3c18816:p026:b013 | references_candidate | hold -->

[8] Behler, J.
Constructing high-dimensional neural network potentials:
A tutorial review.


<!-- doc_3806d3c18816:p026:b014 | references_candidate | hold -->

Int. J. Quantum Chem. 115, 1032–1050 (2015).


<!-- doc_3806d3c18816:p026:b015 | references_candidate | hold -->

[9] Behler, J. Perspective: Machine learning potentials for atomistic simulations. J. Chem. Phys.


<!-- doc_3806d3c18816:p026:b016 | references_candidate | hold -->

145, 170901 (2016).


<!-- doc_3806d3c18816:p026:b017 | references_candidate | hold -->

[10] Mailoa, J. P. et al. A fast neural network approach for direct covariant forces prediction in


<!-- doc_3806d3c18816:p026:b018 | references_candidate | hold -->

complex multi-element extended systems. Nat. Mach. Intell. 1, 471–479 (2019).


<!-- doc_3806d3c18816:p026:b019 | references_candidate | hold -->

[11] Smith, J. S., Isayev, O. & Roitberg, A. E. Ani-1: an extensible neural network potential with


<!-- doc_3806d3c18816:p026:b020 | references_candidate | hold -->

dft accuracy at force field computational cost. Chem. Sci. 8, 3192–3203 (2017).


<!-- doc_3806d3c18816:p026:b021 | references_candidate | hold -->

[12] Batzner, S. et al. Se (3)-equivariant graph neural networks for data-efficient and accurate


<!-- doc_3806d3c18816:p026:b022 | references_candidate | hold -->

interatomic potentials. Preprint at https://arxiv.org/abs/2101.03164 (2021).


<!-- doc_3806d3c18816:p026:b023 | references_candidate | hold -->

[13] Shapeev, A. V. Moment tensor potentials: A class of systematically improvable interatomic


<!-- doc_3806d3c18816:p026:b024 | references_candidate | hold -->

potentials. Multiscale Model. Simul. 14, 1153–1173 (2016).


<!-- doc_3806d3c18816:p026:b025 | references_candidate | hold -->

[14] Podryabinkin, E. V. & Shapeev, A. V. Active learning of linearly parametrized interatomic


<!-- doc_3806d3c18816:p026:b026 | references_candidate | hold -->

potentials. Comput. Mater. Sci. 140, 171–180 (2017).


<!-- doc_3806d3c18816:p026:b027 | references_candidate | hold -->

[15] Hodapp, M. & Shapeev, A. In operando active learning of interatomic interaction during


<!-- doc_3806d3c18816:p026:b028 | references_candidate | hold -->

large-scale simulations. Mach. Learn.: Sci. Technol. 1, 045005 (2020).


<!-- doc_3806d3c18816:p026:b029 | references_candidate | hold -->

[16] Vandermause, J. et al. On-the-fly active learning of interpretable bayesian force fields for


<!-- doc_3806d3c18816:p026:b030 | references_candidate | hold -->

atomistic rare events. npj Comput. Mater. 6, 1–11 (2020).


## PDF第27页 · article


<!-- doc_3806d3c18816:p027:b000 | references_candidate | hold -->

[17] Lim, J. S. et al. Evolution of Metastable Structures at Bimetallic Surfaces from Microscopy


<!-- doc_3806d3c18816:p027:b001 | references_candidate | hold -->

and Machine-Learning Molecular Dynamics. J. Am. Chem. Soc. 142, 15907–15916 (2020).


<!-- doc_3806d3c18816:p027:b002 | references_candidate | hold -->

[18] Bart´ok, A. P., Payne, M. C., Kondor, R. & Cs´anyi, G. Gaussian approximation potentials:


<!-- doc_3806d3c18816:p027:b003 | references_candidate | hold -->

The accuracy of quantum mechanics, without the electrons. Phys. Rev. Lett. 104, 136403


<!-- doc_3806d3c18816:p027:b004 | references_candidate | hold -->

(2010).


<!-- doc_3806d3c18816:p027:b005 | references_candidate | hold -->

[19] Bart´ok, A. P., Kondor, R. & Cs´anyi, G. On representing chemical environments. Phys. Rev. B


<!-- doc_3806d3c18816:p027:b006 | references_candidate | hold -->

87, 184115 (2013).


<!-- doc_3806d3c18816:p027:b007 | references_candidate | hold -->

[20] Bart´ok, A. P. & Cs´anyi, G. Gaussian approximation potentials: A brief tutorial introduction.


<!-- doc_3806d3c18816:p027:b008 | references_candidate | hold -->

Int. J. Quantum Chem. 115, 1051–1057 (2015).


<!-- doc_3806d3c18816:p027:b009 | references_candidate | hold -->

[21] Bart´ok, A. P., Kermode, J., Bernstein, N. & Cs´anyi, G. Machine learning a general-purpose


<!-- doc_3806d3c18816:p027:b010 | references_candidate | hold -->

interatomic potential for silicon. Phys. Rev. X 8, 041048 (2018).


<!-- doc_3806d3c18816:p027:b011 | references_candidate | hold -->

[22] Thompson, A. P., Swiler, L. P., Trott, C. R., Foiles, S. M. & Tucker, G. J. Snap: Automated


<!-- doc_3806d3c18816:p027:b012 | references_candidate | hold -->

generation of quantum-accurate interatomic potentials. J. Comput. Phys. (2014).


<!-- doc_3806d3c18816:p027:b013 | references_candidate | hold -->

[23] Sch¨utt, K. et al. Schnet: A continuous-filter convolutional neural network for modeling quan-


<!-- doc_3806d3c18816:p027:b014 | references_candidate | hold -->

tum interactions. In Advances in Neural Information Processing Systems, 991–1001 (2017).


<!-- doc_3806d3c18816:p027:b015 | references_candidate | hold -->

[24] Sch¨utt, K. T., Sauceda, H. E., Kindermans, P.-J., Tkatchenko, A. & M¨uller, K.-R. Schnet–a


<!-- doc_3806d3c18816:p027:b016 | references_candidate | hold -->

deep learning architecture for molecules and materials. J. Chem. Phys. 148, 241722 (2018).


<!-- doc_3806d3c18816:p027:b017 | references_candidate | hold -->

[25] Sch¨utt,
K.
et
al.
Schnetpack:
A
deep
learning
toolbox
for
atomistic
systems.


<!-- doc_3806d3c18816:p027:b018 | references_candidate | hold -->

J. Chem. Theory Comput. 15, 448–455 (2018).


<!-- doc_3806d3c18816:p027:b019 | references_candidate | hold -->

[26] Zhang, L., Han, J., Wang, H., Car, R. & Weinan, E. Deep potential molecular dynamics: a


<!-- doc_3806d3c18816:p027:b020 | references_candidate | hold -->

scalable model with the accuracy of quantum mechanics. Phys. Rev. Lett. 120, 143001 (2018).


<!-- doc_3806d3c18816:p027:b021 | references_candidate | hold -->

[27] Wang, H., Zhang, L., Han, J. & Weinan, E. Deepmd-kit: A deep learning package for many-


<!-- doc_3806d3c18816:p027:b022 | references_candidate | hold -->

body potential energy representation and molecular dynamics. Comput. Phys. Commun. 228,


<!-- doc_3806d3c18816:p027:b023 | references_candidate | hold -->

178–184 (2018).


<!-- doc_3806d3c18816:p027:b024 | references_candidate | hold -->

[28] Han, J., Zhang, L., Car, R. & E, W. Deep potential: A general representation of a many-body


<!-- doc_3806d3c18816:p027:b025 | references_candidate | hold -->

potential energy surface. Commun. Comput. Phys. 23, 629–639 (2018).


<!-- doc_3806d3c18816:p027:b026 | references_candidate | hold -->

[29] Musil, F., Willatt, M. J., Langovoy, M. A. & Ceriotti, M. Fast and accurate uncertainty


<!-- doc_3806d3c18816:p027:b027 | references_candidate | hold -->

estimation in chemical machine learning. J. Chem. Theory Comput. 15, 906–915 (2019).


<!-- doc_3806d3c18816:p027:b028 | references_candidate | hold -->

[30] Peterson, A. A., Christensen, R. & Khorshidi, A. Addressing uncertainty in atomistic machine


<!-- doc_3806d3c18816:p027:b029 | references_candidate | hold -->

learning. Phys. Chem. Chem. Phys 19, 10978–10985 (2017).


## PDF第28页 · article


<!-- doc_3806d3c18816:p028:b000 | references_candidate | hold -->

[31] Smith, J. S., Nebgen, B., Lubbers, N., Isayev, O. & Roitberg, A. E. Less is more: Sampling


<!-- doc_3806d3c18816:p028:b001 | references_candidate | hold -->

chemical space with active learning. J. Chem. Phys. 148, 241733 (2018).


<!-- doc_3806d3c18816:p028:b002 | references_candidate | hold -->

[32] Jinnouchi, R., Lahnsteiner, J., Karsai, F., Kresse, G. & Bokdam, M. Phase transitions of


<!-- doc_3806d3c18816:p028:b003 | references_candidate | hold -->

hybrid perovskites simulated by machine-learning force fields trained on the fly with bayesian


<!-- doc_3806d3c18816:p028:b004 | references_candidate | hold -->

inference. Phys. Rev. Lett. 122, 225701 (2019).


<!-- doc_3806d3c18816:p028:b005 | references_candidate | hold -->

[33] Jinnouchi, R., Karsai, F. & Kresse, G. On-the-fly machine learning force field generation:


<!-- doc_3806d3c18816:p028:b006 | references_candidate | hold -->

Application to melting points. Phys. Rev. B 100, 014105 (2019).


<!-- doc_3806d3c18816:p028:b007 | references_candidate | hold -->

[34] Glielmo, A., Zeni, C. & De Vita, A. Efficient nonparametric n-body force fields from machine


<!-- doc_3806d3c18816:p028:b008 | references_candidate | hold -->

learning. Phys. Rev. B 97, 184307 (2018).


<!-- doc_3806d3c18816:p028:b009 | references_candidate | hold -->

[35] Glielmo, A., Sollich, P. & De Vita, A. Accurate interatomic force fields via machine learning


<!-- doc_3806d3c18816:p028:b010 | references_candidate | hold -->

with covariant kernels. Phys. Rev. B 95, 214302 (2017).


<!-- doc_3806d3c18816:p028:b011 | references_candidate | hold -->

[36] Glielmo, A., Zeni, C., Fekete, ´A. & De Vita, A.
Building nonparametric n-body force


<!-- doc_3806d3c18816:p028:b012 | references_candidate | hold -->

fields using gaussian process regression. In Machine Learning Meets Quantum Physics, 67–98


<!-- doc_3806d3c18816:p028:b013 | references_candidate | hold -->

(Springer, 2020).


<!-- doc_3806d3c18816:p028:b014 | references_candidate | hold -->

[37] Chmiela, S., Sauceda, H. E., M¨uller, K.-R. & Tkatchenko, A.
Towards exact molecular


<!-- doc_3806d3c18816:p028:b015 | references_candidate | hold -->

dynamics simulations with machine-learned force fields. Nat. Commun. 9, 1–10 (2018).


<!-- doc_3806d3c18816:p028:b016 | references_candidate | hold -->

[38] Zuo, Y. et al. Performance and cost assessment of machine learning interatomic potentials.


<!-- doc_3806d3c18816:p028:b017 | references_candidate | hold -->

J. Phys. Chem. A 124 (2020).


<!-- doc_3806d3c18816:p028:b018 | references_candidate | hold -->

[39] Plimpton, S. Fast parallel algorithms for short-range molecular dynamics. J. Comput. Phys.


<!-- doc_3806d3c18816:p028:b019 | references_candidate | hold -->

117, 1–19 (1995). URL http://lammps.sandia.gov.


<!-- doc_3806d3c18816:p028:b020 | references_candidate | hold -->

[40] Tang, P. et al. Stable two-dimensional dumbbell stanene: A quantum spin hall insulator.


<!-- doc_3806d3c18816:p028:b021 | references_candidate | hold -->

Phys. Rev. B 90, 121408 (2014).


<!-- doc_3806d3c18816:p028:b022 | references_candidate | hold -->

[41] Cherukara, M. J. et al.
Ab initio-based bond order potential to investigate low thermal


<!-- doc_3806d3c18816:p028:b023 | references_candidate | hold -->

conductivity of stanene nanostructures. J. Phys. Chem. Lett. 7, 3752–3759 (2016).


<!-- doc_3806d3c18816:p028:b024 | references_candidate | hold -->

[42] Bishop, C. M. Pattern Recognition and Machine Learning (springer, 2006).


<!-- doc_3806d3c18816:p028:b025 | references_candidate | hold -->

[43] Murphy, K. P. Machine Learning: a Probabilistic Perspective (MIT press, 2012).


<!-- doc_3806d3c18816:p028:b026 | references_candidate | hold -->

[44] Zhu, F.-f. et al. Epitaxial growth of two-dimensional stanene. Nat. Mater. 14, 1020 (2015).


<!-- doc_3806d3c18816:p028:b027 | references_candidate | hold -->

[45] Deng, J. et al.
Epitaxial growth of ultraflat stanene with topological band inversion.


<!-- doc_3806d3c18816:p028:b028 | references_candidate | hold -->

Nat. Mater. 17, 1081 (2018).


<!-- doc_3806d3c18816:p028:b029 | references_candidate | hold -->

[46] Liao, M. et al. Superconductivity in few-layer stanene. Nat. Phys. 14, 344 (2018).


## PDF第29页 · article


<!-- doc_3806d3c18816:p029:b000 | references_candidate | hold -->

[47] Ganz, E., Ganz, A. B., Yang, L.-M. & Dornfeld, M. The initial stages of melting of graphene


<!-- doc_3806d3c18816:p029:b001 | references_candidate | hold -->

between 4000 k and 6000 k. Phys. Chem. Chem. Phys 19, 3756–3762 (2017).


<!-- doc_3806d3c18816:p029:b002 | references_candidate | hold -->

[48] Los, J. H., Zakharchenko, K. V., Katsnelson, M. I. & Fasolino, A. Melting temperature of


<!-- doc_3806d3c18816:p029:b003 | references_candidate | hold -->

graphene. Phys. Rev. B 91, 045415 (2015).


<!-- doc_3806d3c18816:p029:b004 | references_candidate | hold -->

[49] Zakharchenko, K. V., Fasolino, A., Los, J. & Katsnelson, M. Melting of graphene: from two


<!-- doc_3806d3c18816:p029:b005 | references_candidate | hold -->

to one dimension. J. Phys. Condens. Matter 23, 202202 (2011).


<!-- doc_3806d3c18816:p029:b006 | references_candidate | hold -->

[50] Stukowski, A. Visualization and analysis of atomistic simulation data with OVITO-the Open


<!-- doc_3806d3c18816:p029:b007 | references_candidate | hold -->

Visualization Tool. Modell. Simul. Mater. Sci. Eng. 18 (2010).


<!-- doc_3806d3c18816:p029:b008 | references_candidate | hold -->

[51] Khaliullin, R. Z., Eshet, H., K¨uhne, T. D., Behler, J. & Parrinello, M. Nucleation mechanism


<!-- doc_3806d3c18816:p029:b009 | references_candidate | hold -->

for the direct graphite-to-diamond phase transition. Nat. Mater. 10, 693–697 (2011).


<!-- doc_3806d3c18816:p029:b010 | references_candidate | hold -->

[52] Bundy,
F.
Direct conversion of graphite to diamond in static pressure apparatus.


<!-- doc_3806d3c18816:p029:b011 | references_candidate | hold -->

J. Chem. Phys. 38, 631–643 (1963).


<!-- doc_3806d3c18816:p029:b012 | references_candidate | hold -->

[53] Bundy, F. et al. The pressure-temperature phase and transformation diagram for carbon;


<!-- doc_3806d3c18816:p029:b013 | references_candidate | hold -->

updated through 1994. Carbon 34, 141–153 (1996).


<!-- doc_3806d3c18816:p029:b014 | references_candidate | hold -->

[54] Irifune, T., Kurio, A., Sakamoto, S., Inoue, T. & Sumiya, H. Correction: ultrahard polycrys-


<!-- doc_3806d3c18816:p029:b015 | references_candidate | hold -->

talline diamond from graphite. Nature 421, 806–806 (2003).


<!-- doc_3806d3c18816:p029:b016 | references_candidate | hold -->

[55] Britun, V. F., Kurdyumov, A. V. & Petrusha, I. A. Diffusionless nucleation of lonsdaleite


<!-- doc_3806d3c18816:p029:b017 | references_candidate | hold -->

and diamond in hexagonal graphite under static compression. Powder Metall. Met. Ceram.


<!-- doc_3806d3c18816:p029:b018 | references_candidate | hold -->

43, 87–93 (2004).


<!-- doc_3806d3c18816:p029:b019 | references_candidate | hold -->

[56] Ohfuji, H. & Kuroki, K. Origin of unique microstructures in nano-polycrystalline diamond


<!-- doc_3806d3c18816:p029:b020 | references_candidate | hold -->

synthesized by direct conversion of graphite at static high pressure. J. Mineral. Petrol. Sci.


<!-- doc_3806d3c18816:p029:b021 | references_candidate | hold -->

104, 307–312 (2009).


<!-- doc_3806d3c18816:p029:b022 | references_candidate | hold -->

[57] Pang, W. et al. Epitaxial growth of honeycomb-like stanene on au (111). Appl. Surf. Sci.


<!-- doc_3806d3c18816:p029:b023 | references_candidate | hold -->

146224 (2020).


<!-- doc_3806d3c18816:p029:b024 | references_candidate | hold -->

[58] Yuhara, J. et al. Large area planar stanene epitaxially grown on ag (111). 2D Mater. 5,


<!-- doc_3806d3c18816:p029:b025 | references_candidate | hold -->

025002 (2018).


<!-- doc_3806d3c18816:p029:b026 | references_candidate | hold -->

[59] Gao, J., Zhang, G. & Zhang, Y.-W. Exploring ag (111) substrate for epitaxially growing


<!-- doc_3806d3c18816:p029:b027 | references_candidate | hold -->

monolayer stanene: a first-principles study. Sci. Rep. 6, 1–8 (2016).


<!-- doc_3806d3c18816:p029:b028 | references_candidate | hold -->

[60] Rasmussen,
C.
E.
Gaussian
processes
in
machine
learning.
In


<!-- doc_3806d3c18816:p029:b029 | references_candidate | hold -->

Summer School on Machine Learning, 63–71 (Springer, 2003).


## PDF第30页 · article


<!-- doc_3806d3c18816:p030:b000 | references_candidate | hold -->

[61] Talirz, L. et al. Materials cloud, a platform for open computational science. Sci. Data 7, 1–12


<!-- doc_3806d3c18816:p030:b001 | references_candidate | hold -->

(2020).


<!-- doc_3806d3c18816:p030:b002 | references_candidate | hold -->

[62] Xie, Y., Vandermause, J., Sun, L., Cepellotti, A. & Kozinsky, B. Fast bayesian force fields


<!-- doc_3806d3c18816:p030:b003 | references_candidate | hold -->

from active learning: study of inter-dimensional transformation of stanene. https://doi.


<!-- doc_3806d3c18816:p030:b004 | references_candidate | hold -->

org/10.24435/materialscloud:qg-99.


## PDF第31页 · embedded_supplement


<!-- doc_3806d3c18816:p031:b000 | body_candidate | candidate_not_approved -->

Bayesian Force Fields from Active Learning for Simulation of


<!-- doc_3806d3c18816:p031:b001 | body_candidate | candidate_not_approved -->

Inter-Dimensional Transformation of Stanene


<!-- doc_3806d3c18816:p031:b002 | body_candidate | candidate_not_approved -->

Yu Xie,1, ∗Jonathan Vandermause,1 Lixin Sun,1 Andrea Cepellotti,1 and Boris Kozinsky1, 2, †


<!-- doc_3806d3c18816:p031:b003 | body_candidate | candidate_not_approved -->

1John A. Paulson School of Engineering and Applied Sciences,


<!-- doc_3806d3c18816:p031:b024 | body_candidate | hold -->

arXiv:2008.11796v2  [physics.comp-ph]  18 Feb 2021


<!-- doc_3806d3c18816:p031:b004 | body_candidate | candidate_not_approved -->

Harvard University, Cambridge, MA 02138, USA


<!-- doc_3806d3c18816:p031:b005 | body_candidate | candidate_not_approved -->

2Robert Bosch LLC, Research and Technology Center,


<!-- doc_3806d3c18816:p031:b006 | body_candidate | candidate_not_approved -->

Cambridge, Massachusetts 02142, USA


<!-- doc_3806d3c18816:p031:b007 | body_candidate | candidate_not_approved -->

Supplementary Materials


<!-- doc_3806d3c18816:p031:b008 | body_candidate | candidate_not_approved -->

Supplementary Methods
2


<!-- doc_3806d3c18816:p031:b009 | body_candidate | candidate_not_approved -->

Supplementary Method 1: Multi-Component Systems
2


<!-- doc_3806d3c18816:p031:b010 | caption_candidate | candidate_not_approved -->

Supplementary Tables
3


<!-- doc_3806d3c18816:p031:b011 | caption_candidate | candidate_not_approved -->

Supplementary Table 1: On-the-fly Training Settings of Gaussian Process
3


<!-- doc_3806d3c18816:p031:b012 | caption_candidate | candidate_not_approved -->

Supplementary Table 2: On-the-fly Training Settings of Mapped Gaussian Process
4


<!-- doc_3806d3c18816:p031:b013 | caption_candidate | candidate_not_approved -->

Supplementary Table 3: Bulk Polymorphism
5


<!-- doc_3806d3c18816:p031:b014 | caption_candidate | candidate_not_approved -->

Supplementary Table 4: Accuracy Validation
6


<!-- doc_3806d3c18816:p031:b015 | caption_candidate | candidate_not_approved -->

Supplementary Figures
7


<!-- doc_3806d3c18816:p031:b016 | caption_candidate | candidate_not_approved -->

Supplementary Figure 1: Bulk Polymorphism
7


<!-- doc_3806d3c18816:p031:b017 | caption_candidate | candidate_not_approved -->

Supplementary Figure 2: Convergence
9


<!-- doc_3806d3c18816:p031:b018 | caption_candidate | candidate_not_approved -->

Supplementary Figure 3: Phase Transition Process
11


<!-- doc_3806d3c18816:p031:b019 | caption_candidate | candidate_not_approved -->

Supplementary Figure 4: Performance
13


<!-- doc_3806d3c18816:p031:b020 | references_candidate | hold -->

Supplementary References
14


<!-- doc_3806d3c18816:p031:b021 | references_candidate | hold -->

∗xiey@g.harvard.edu


<!-- doc_3806d3c18816:p031:b022 | references_candidate | hold -->

† bkoz@seas.harvard.edu


## PDF第32页 · embedded_supplement


<!-- doc_3806d3c18816:p032:b000 | references_candidate | hold -->

SUPPLEMENTARY METHODS


<!-- doc_3806d3c18816:p032:b001 | references_candidate | hold -->

Supplementary Method 1: Multi-Component Systems


<!-- doc_3806d3c18816:p032:b002 | references_candidate | hold -->

In the main text, we derived the mathematical formulation in the context of single com-


<!-- doc_3806d3c18816:p032:b003 | references_candidate | hold -->

ponent. We note that our GP and MGP are natural to extend to multiple components, by


<!-- doc_3806d3c18816:p032:b004 | references_candidate | hold -->

differentiating combinations of species. As described in the main text, the n-body kernel


<!-- doc_3806d3c18816:p032:b005 | references_candidate | hold -->

compares two n-atom subsets p ∈ρ(n)
i , q ∈ρ(n)
j . When there are multiple species in the sys-


<!-- doc_3806d3c18816:p032:b006 | references_candidate | hold -->

tem, we define the kernel function ˜k(n)(p, q) to be non-zero only when p and q have the same


<!-- doc_3806d3c18816:p032:b007 | references_candidate | hold -->

species in their corresponding atoms. To formulate rigorously, denote sp is the sequence of


<!-- doc_3806d3c18816:p032:b008 | references_candidate | hold -->

species of atom in p, we define the multi-component kernel as


<!-- doc_3806d3c18816:p032:b011 | references_candidate | hold -->


ϕ(n)
cut(p, q) ,
(1)


<!-- doc_3806d3c18816:p032:b009 | references_candidate | hold -->

˜k(n)(p, q) = δsp,sq exp

−d(n)(p, q)2


<!-- doc_3806d3c18816:p032:b010 | references_candidate | hold -->

2(l(n))2


<!-- doc_3806d3c18816:p032:b012 | references_candidate | hold -->

Therefore, the mapped force and variance can be extended to multi-component system


<!-- doc_3806d3c18816:p032:b013 | references_candidate | hold -->

in the way that for each possible sp, we construct ˆf (n)(p) and ˆφ
(n)(p) the same as the single-


<!-- doc_3806d3c18816:p032:b014 | references_candidate | hold -->

component system that is described in the main text. In prediction, the force and variance


<!-- doc_3806d3c18816:p032:b015 | references_candidate | hold -->

contributions from n-atom subsets in the testing atomic environment are predicted by the


<!-- doc_3806d3c18816:p032:b016 | references_candidate | hold -->

spline functions corresponding to their species.


## PDF第33页 · embedded_supplement


<!-- doc_3806d3c18816:p033:b000 | references_candidate | hold -->

SUPPLEMENTARY TABLES


<!-- doc_3806d3c18816:p033:b001 | references_candidate | hold -->

Supplementary Table 1: On-the-fly Training Settings of Gaussian Process


<!-- doc_3806d3c18816:p033:b003 | references_candidate | hold -->

Initial Hyps
Optimized Hyps


<!-- doc_3806d3c18816:p033:b002 | references_candidate | hold -->

Kernel Cutoff(˚A)


<!-- doc_3806d3c18816:p033:b004 | references_candidate | hold -->

σsig (eV · ˚A−1) l (˚A) σn (eV · ˚A−1) σsig (eV · ˚A−1) l (˚A) σn (eV · ˚A−1)


<!-- doc_3806d3c18816:p033:b005 | references_candidate | hold -->

2-body
7.2
0.2
1.0
0.05
3.27e-2
0.518
0.140


<!-- doc_3806d3c18816:p033:b006 | references_candidate | hold -->

3-body
7.2
1.0e-4
1.0
0.05
3.75e-5
0.691
0.140


<!-- doc_3806d3c18816:p033:b007 | references_candidate | hold -->

TABLE 1: GP hyperparameters


<!-- doc_3806d3c18816:p033:b008 | references_candidate | hold -->

In the Bayesian active learning of stanene, we start constructing a 4 × 4 × 1 supercell of


<!-- doc_3806d3c18816:p033:b009 | references_candidate | hold -->

stanene (32 atoms in total), a size that can be tackled with first-principles techniques. The


<!-- doc_3806d3c18816:p033:b010 | references_candidate | hold -->

lattice constant a = 4.58˚A and buckling height d = 0.83˚A are determined from the DFT


<!-- doc_3806d3c18816:p033:b011 | references_candidate | hold -->

structural optimization. The vacuum size of c = 20˚A is used to make sure that the stanene


<!-- doc_3806d3c18816:p033:b012 | references_candidate | hold -->

monolayer is well isolated so that the periodic boundary condition in the z-direction has


<!-- doc_3806d3c18816:p033:b013 | references_candidate | hold -->

little influence on the result. We perform MD with the MGP BFF using a time step of 1 fs,


<!-- doc_3806d3c18816:p033:b014 | references_candidate | hold -->

and the Velocity Verlet algorithm to integrate Newton’s equations of motion, in the NVE


<!-- doc_3806d3c18816:p033:b015 | references_candidate | hold -->

ensemble.


<!-- doc_3806d3c18816:p033:b016 | references_candidate | hold -->

We use Quantum-ESPRESSO [1], a plane-wave implementation of DFT, and an ultra-


<!-- doc_3806d3c18816:p033:b017 | references_candidate | hold -->

soft pseudo-potential with PBEsol [2] exchange-correlation functional for Sn. The k-point


<!-- doc_3806d3c18816:p033:b018 | references_candidate | hold -->

mesh is 4 × 4 × 1, and the energy cutoffis 50 Ry, with charge density cutoffof 400 Ry.


<!-- doc_3806d3c18816:p033:b019 | references_candidate | hold -->

Python is used in all our code except for DFT. FLARE [3] is our base framework of


<!-- doc_3806d3c18816:p033:b020 | references_candidate | hold -->

Bayesian active learning with GP, and the newly developed MGP is inserted into the work-


<!-- doc_3806d3c18816:p033:b021 | references_candidate | hold -->

flow. The radial cutoffs for local environments are chosen as 7.2˚A, the right end of the fourth


<!-- doc_3806d3c18816:p033:b022 | references_candidate | hold -->

peak in the radial distribution function (RDF). The cutoffs are tuned from maximizing the


<!-- doc_3806d3c18816:p033:b023 | references_candidate | hold -->

objective function (maximize likelihood and minimize redundancy).


<!-- doc_3806d3c18816:p033:b024 | references_candidate | hold -->

The initialization of signal strength (σ), length scale l and noise σn are shown in the


<!-- doc_3806d3c18816:p033:b025 | references_candidate | hold -->

table below, and are optimized to maximize the marginal likelihood function during the


<!-- doc_3806d3c18816:p033:b026 | references_candidate | hold -->

training, using the BFGS algorithm [4–7]. More details on the hyperparameter optimization


<!-- doc_3806d3c18816:p033:b027 | references_candidate | hold -->

are explained in our earlier work [3].


## PDF第34页 · embedded_supplement


<!-- doc_3806d3c18816:p034:b000 | references_candidate | hold -->

Supplementary Table 2: On-the-fly Training Settings of Mapped Gaussian Process


<!-- doc_3806d3c18816:p034:b001 | references_candidate | hold -->

grid number
lower bound
upper bound


<!-- doc_3806d3c18816:p034:b002 | references_candidate | hold -->

2-body
144
2.35 ˚A
7.2 ˚A


<!-- doc_3806d3c18816:p034:b003 | references_candidate | hold -->

3-body 128 × 128 × 128 2.35 ˚A, 2.35 ˚A, 0 rad 7.2 ˚A, 7.2 ˚A, π rad


<!-- doc_3806d3c18816:p034:b004 | references_candidate | hold -->

TABLE 2: MGP hyperparameters


<!-- doc_3806d3c18816:p034:b005 | references_candidate | hold -->

For MGP, the hyperparameters are shown in Table 2. To interpolate a function, we need


<!-- doc_3806d3c18816:p034:b006 | references_candidate | hold -->

to choose a closed interval and determine the grid points in this interval. The number of


<!-- doc_3806d3c18816:p034:b007 | references_candidate | hold -->

grid points for the mapped spline models is chosen based on the trade-offbetween accuracy


<!-- doc_3806d3c18816:p034:b008 | references_candidate | hold -->

and efficiency of the interpolation. For 2-body, the interval is chosen as [a, b], where a should


<!-- doc_3806d3c18816:p034:b009 | references_candidate | hold -->

be smaller than the minimal interatomic distance in MD simulation, and b is set to be the


<!-- doc_3806d3c18816:p034:b010 | references_candidate | hold -->

same as the 2-body cutoffof GP. For 3-body, we choose a “cube” space, where we find a


<!-- doc_3806d3c18816:p034:b011 | references_candidate | hold -->

closed interval in each dimension. Since 3-body describes triplets, i.e. the triangle formed


<!-- doc_3806d3c18816:p034:b012 | references_candidate | hold -->

by three atoms, that can be determined by the two bonds connected to the center atom, r1,


<!-- doc_3806d3c18816:p034:b013 | references_candidate | hold -->

r2, and the angle a12 = ⟨ˆr1, ˆr2⟩between r1 and r2, we use (r1, r2, a12) as grid points to build


<!-- doc_3806d3c18816:p034:b014 | references_candidate | hold -->

up interpolation function. So the interval for r1 and r2 should be chosen the same as 2-body,


<!-- doc_3806d3c18816:p034:b015 | references_candidate | hold -->

only the upper bound is changed to the 3-body cutoffof GP. For the angle, the lower bound


<!-- doc_3806d3c18816:p034:b016 | references_candidate | hold -->

and upper bound are fixed to be 0 and π, which are not varied in different systems and not


<!-- doc_3806d3c18816:p034:b017 | references_candidate | hold -->

chosen by users.


<!-- doc_3806d3c18816:p034:b018 | references_candidate | hold -->

The 1-D and 3-D cubic spline functions come from Github repository interpolation.py [8].


## PDF第35页 · embedded_supplement


<!-- doc_3806d3c18816:p035:b000 | references_candidate | hold -->

Supplementary Table 3: Bulk Polymorphism


<!-- doc_3806d3c18816:p035:b001 | references_candidate | hold -->

Phase
Property
MGPf−label MGPe−label
DFT
Experiment


<!-- doc_3806d3c18816:p035:b002 | references_candidate | hold -->

Lattice constant a (˚A)
6.44
6.48
6.48
6.491a, 6.483b


<!-- doc_3806d3c18816:p035:b003 | references_candidate | hold -->

α-Sn
Bulk modulus (GPa)
79.46
40.90
41.86
42.6c


<!-- doc_3806d3c18816:p035:b004 | references_candidate | hold -->

Force MAE (eV · ˚A−1)
0.024
0.043
-
-


<!-- doc_3806d3c18816:p035:b005 | references_candidate | hold -->

Lattice constant a (˚A)
6.06
5.80
5.82
5.820a, 5.831b


<!-- doc_3806d3c18816:p035:b007 | references_candidate | hold -->

Lattice constant c/a
0.541
0.552
0.546
0.546b


<!-- doc_3806d3c18816:p035:b006 | references_candidate | hold -->

β-Sn


<!-- doc_3806d3c18816:p035:b008 | references_candidate | hold -->

Bulk modulus (GPa)
51.42
57.36
56.97
57.0c, 54.9d


<!-- doc_3806d3c18816:p035:b009 | references_candidate | hold -->

Force MAE (eV · ˚A−1)
0.034
0.053
-
-


<!-- doc_3806d3c18816:p035:b010 | references_candidate | hold -->

TABLE 3: a. Ref.[9], b. Ref.[10], c. Ref.[11], d. Ref.[12]


<!-- doc_3806d3c18816:p035:b011 | references_candidate | hold -->

We also examine the ability of active learning and BFFs to capture the bulk polymorphism


<!-- doc_3806d3c18816:p035:b012 | references_candidate | hold -->

of Sn by collecting training data from α-Sn and β-Sn, and then computing the physical


<!-- doc_3806d3c18816:p035:b013 | references_candidate | hold -->

properties such as lattice constant, bulk modulus and phonon dispersion with the resulting


<!-- doc_3806d3c18816:p035:b014 | references_candidate | hold -->

force field. We compare the performance of two models with different training data. The


<!-- doc_3806d3c18816:p035:b015 | references_candidate | hold -->

first model MGPf−label uses the training data of 872 force labels, and the second model


<!-- doc_3806d3c18816:p035:b016 | references_candidate | hold -->

MGPe−label also includes 10 frames of global energies for training. The lattice constant, bulk


<!-- doc_3806d3c18816:p035:b017 | references_candidate | hold -->

modulus and mean absolute error of force prediction obtained from different methods are


<!-- doc_3806d3c18816:p035:b018 | references_candidate | hold -->

compared in Table 3. We also computed the phonon dispersion of α-Sn and β-Sn, and the


<!-- doc_3806d3c18816:p035:b019 | references_candidate | hold -->

results are shown in Supplementary Figure 1.


## PDF第36页 · embedded_supplement


<!-- doc_3806d3c18816:p036:b000 | references_candidate | hold -->

Supplementary Table 4: Accuracy Validation


<!-- doc_3806d3c18816:p036:b001 | references_candidate | hold -->

Crystal
Transition
Molten


<!-- doc_3806d3c18816:p036:b002 | references_candidate | hold -->

DFT
I
II
I
II
I
II


<!-- doc_3806d3c18816:p036:b003 | references_candidate | hold -->

BOP 0.254 0.241 0.322 0.376 0.258 0.305


<!-- doc_3806d3c18816:p036:b004 | references_candidate | hold -->

MGP 0.082 0.120 0.148 0.206 0.110 0.139


<!-- doc_3806d3c18816:p036:b005 | references_candidate | hold -->

TABLE 4: Mean absolute error (MAE) of the force prediction compared to DFT, in units


<!-- doc_3806d3c18816:p036:b006 | references_candidate | hold -->

of eV · ˚A
−1.


<!-- doc_3806d3c18816:p036:b007 | references_candidate | hold -->

We compare the performance of the MGP against the BOP force field of Ref. [13]. In


<!-- doc_3806d3c18816:p036:b008 | references_candidate | hold -->

particular, we validate results using frames of different atomic structures taken from an


<!-- doc_3806d3c18816:p036:b009 | references_candidate | hold -->

independent MD trajectory simulating a melting process of stanene at temperature T ≈


<!-- doc_3806d3c18816:p036:b010 | references_candidate | hold -->

500K, which contains 2D crystal lattice, crystal-to-liquid transition state and disordered


<!-- doc_3806d3c18816:p036:b011 | references_candidate | hold -->

liquid configurations. Then we compute the mean absolute error of forces with respect to


<!-- doc_3806d3c18816:p036:b012 | references_candidate | hold -->

the DFT prediction. Since the MGP force field is trained with PBEsol exchange-correlation


<!-- doc_3806d3c18816:p036:b013 | references_candidate | hold -->

functional, ultra-soft pseudopotential, of the platform Quantum Espresso (labelled as DFT


<!-- doc_3806d3c18816:p036:b014 | references_candidate | hold -->

“I”), while the BOP potential is trained with PBE functional, PAW pseudopotential of


<!-- doc_3806d3c18816:p036:b015 | references_candidate | hold -->

VASP (labelled as DFT “II”), we make a comparison of the mean absolute error of force


<!-- doc_3806d3c18816:p036:b016 | references_candidate | hold -->

prediction with both DFT “I” and “II” as the ground truth. In Table 4 we show that the


<!-- doc_3806d3c18816:p036:b017 | references_candidate | hold -->

MGP achieves a better accuracy than the BOP in all of these frames, by at least 50%. As


<!-- doc_3806d3c18816:p036:b018 | references_candidate | hold -->

temperature is increased, and as the deviation from the crystal phase increases, both force


<!-- doc_3806d3c18816:p036:b019 | references_candidate | hold -->

fields have larger MAE. This is because the system at high temperature explores many more


<!-- doc_3806d3c18816:p036:b020 | references_candidate | hold -->

different configurations, likely different from the training set, nevertheless, the results show


<!-- doc_3806d3c18816:p036:b021 | references_candidate | hold -->

that the MGP has uniformly better accuracy.


## PDF第37页 · embedded_supplement


<!-- doc_3806d3c18816:p037:b000 | references_candidate | hold -->

SUPPLEMENTARY FIGURES


<!-- doc_3806d3c18816:p037:b001 | references_candidate | hold -->

Supplementary Figure 1: Bulk Polymorphism


<!-- doc_3806d3c18816:p037:b017 | references_candidate | hold -->

c


<!-- doc_3806d3c18816:p037:b009 | references_candidate | hold -->

a
-Sn


<!-- doc_3806d3c18816:p037:b019 | references_candidate | hold -->

-Sn


<!-- doc_3806d3c18816:p037:b015 | references_candidate | hold -->

6


<!-- doc_3806d3c18816:p037:b007 | references_candidate | hold -->

8


<!-- doc_3806d3c18816:p037:b010 | references_candidate | hold -->

DFPT
MGPf
label


<!-- doc_3806d3c18816:p037:b020 | references_candidate | hold -->

DFPT
MGPf
label


<!-- doc_3806d3c18816:p037:b008 | references_candidate | hold -->

Frequency (THz)


<!-- doc_3806d3c18816:p037:b016 | references_candidate | hold -->

Frequency (THz)


<!-- doc_3806d3c18816:p037:b006 | references_candidate | hold -->

6


<!-- doc_3806d3c18816:p037:b014 | references_candidate | hold -->

4


<!-- doc_3806d3c18816:p037:b005 | references_candidate | hold -->

4


<!-- doc_3806d3c18816:p037:b013 | references_candidate | hold -->

2


<!-- doc_3806d3c18816:p037:b004 | references_candidate | hold -->

2


<!-- doc_3806d3c18816:p037:b003 | references_candidate | hold -->

0


<!-- doc_3806d3c18816:p037:b012 | references_candidate | hold -->

0


<!-- doc_3806d3c18816:p037:b002 | references_candidate | hold -->

L
X


<!-- doc_3806d3c18816:p037:b011 | references_candidate | hold -->

X
N


<!-- doc_3806d3c18816:p037:b028 | references_candidate | hold -->

b
-Sn


<!-- doc_3806d3c18816:p037:b018 | references_candidate | hold -->

d


<!-- doc_3806d3c18816:p037:b036 | references_candidate | hold -->

-Sn


<!-- doc_3806d3c18816:p037:b034 | references_candidate | hold -->

6


<!-- doc_3806d3c18816:p037:b026 | references_candidate | hold -->

8


<!-- doc_3806d3c18816:p037:b029 | references_candidate | hold -->

DFPT
MGPe
label


<!-- doc_3806d3c18816:p037:b037 | references_candidate | hold -->

DFPT
MGPe
label


<!-- doc_3806d3c18816:p037:b027 | references_candidate | hold -->

Frequency (THz)


<!-- doc_3806d3c18816:p037:b035 | references_candidate | hold -->

Frequency (THz)


<!-- doc_3806d3c18816:p037:b025 | references_candidate | hold -->

6


<!-- doc_3806d3c18816:p037:b033 | references_candidate | hold -->

4


<!-- doc_3806d3c18816:p037:b024 | references_candidate | hold -->

4


<!-- doc_3806d3c18816:p037:b032 | references_candidate | hold -->

2


<!-- doc_3806d3c18816:p037:b023 | references_candidate | hold -->

2


<!-- doc_3806d3c18816:p037:b022 | references_candidate | hold -->

0


<!-- doc_3806d3c18816:p037:b031 | references_candidate | hold -->

0


<!-- doc_3806d3c18816:p037:b021 | references_candidate | hold -->

L
X


<!-- doc_3806d3c18816:p037:b030 | references_candidate | hold -->

X
N


<!-- doc_3806d3c18816:p037:b038 | references_candidate | hold -->

FIG. 1: a. The phonon dispersions of α-Sn and β-Sn predicted by MGPf−label. b. The


<!-- doc_3806d3c18816:p037:b039 | references_candidate | hold -->

phonon dispersions predicted by MGPe−label. c. The resulting configurations of


<!-- doc_3806d3c18816:p037:b040 | references_candidate | hold -->

monolayer-bulk (left) and monolayer-liquid (right) transitions from MGPf−label. d. The


<!-- doc_3806d3c18816:p037:b041 | references_candidate | hold -->

resulting configurations of monolayer-bulk (left) and monolayer-liquid (right) transitions


<!-- doc_3806d3c18816:p037:b042 | references_candidate | hold -->

from MGPe−label.


<!-- doc_3806d3c18816:p037:b043 | references_candidate | hold -->

We compute the phonon dispersions from MGPf−label and MGPe−label presented in Sup-


<!-- doc_3806d3c18816:p037:b044 | references_candidate | hold -->

plementary Table 3. The results compared with the density functional perturbation theory


<!-- doc_3806d3c18816:p037:b045 | references_candidate | hold -->

(DFPT) are shown in Fig.1(a)(b). The monolayer-bulk and monolayer-liquid transitions of


<!-- doc_3806d3c18816:p037:b046 | references_candidate | hold -->

stanene obtained with the initial BFF are qualitatively similar to those from both updated


<!-- doc_3806d3c18816:p037:b047 | references_candidate | hold -->

force fields with bulk phase training data included, as shown in Fig.1(c)(d), with ordered


<!-- doc_3806d3c18816:p037:b048 | references_candidate | hold -->

bulk and liquid phases emerging at the end of transitions. We note that the model without


<!-- doc_3806d3c18816:p037:b049 | references_candidate | hold -->

bulk phase training data has low force errors of 0.064 and 0.063 eV · ˚A
−1for α-Sn and β-Sn,


<!-- doc_3806d3c18816:p037:b050 | references_candidate | hold -->

while MGPf−label and MGPe−label that include bulk phase training data further improves


<!-- doc_3806d3c18816:p037:b051 | references_candidate | hold -->

the BFF accuracy for these bulk phases, as expected. MGPf−label presents a good match of


<!-- doc_3806d3c18816:p037:b052 | references_candidate | hold -->

phonon spectrum while the predicted bulk modulus is not satisfactory. Adding global en-


## PDF第38页 · embedded_supplement


<!-- doc_3806d3c18816:p038:b000 | references_candidate | hold -->

ergies as additional training labels resolves this issue and renders accurate lattice constant


<!-- doc_3806d3c18816:p038:b001 | references_candidate | hold -->

and bulk modulus, as shown by MGPe−label, while the phonon spectrum becomes somewhat


<!-- doc_3806d3c18816:p038:b002 | references_candidate | hold -->

less accurate due to the slight degradation of force accuracy. This is an indication that the


<!-- doc_3806d3c18816:p038:b003 | references_candidate | hold -->

GP BFF performance is determined by the choice of training data labels, likely due to the


<!-- doc_3806d3c18816:p038:b004 | references_candidate | hold -->

limited descriptive power of the 2+3 body interaction model. We note that, given the com-


<!-- doc_3806d3c18816:p038:b005 | references_candidate | hold -->

putational speed approaching classical force fields, our model can describe well the forces


<!-- doc_3806d3c18816:p038:b006 | references_candidate | hold -->

and hence dynamics in different phases, but careful selection of the training labels is needed


<!-- doc_3806d3c18816:p038:b007 | references_candidate | hold -->

if high accuracy is desired in multiple properties related to absolute energies and their sec-


<!-- doc_3806d3c18816:p038:b008 | references_candidate | hold -->

ond derivatives. A separate effort is underway focused on developing kernels with higher


<!-- doc_3806d3c18816:p038:b009 | references_candidate | hold -->

descriptive power to expand the capability of MGP models to capture multiple structural


<!-- doc_3806d3c18816:p038:b010 | references_candidate | hold -->

and dynamical properties.


## PDF第39页 · embedded_supplement


<!-- doc_3806d3c18816:p039:b000 | references_candidate | hold -->

Supplementary Figure 2: Convergence


<!-- doc_3806d3c18816:p039:b009 | references_candidate | hold -->

a


<!-- doc_3806d3c18816:p039:b021 | references_candidate | hold -->

b


<!-- doc_3806d3c18816:p039:b029 | references_candidate | hold -->

10
0


<!-- doc_3806d3c18816:p039:b012 | references_candidate | hold -->

23


<!-- doc_3806d3c18816:p039:b019 | references_candidate | hold -->

Grid number of 3-body map (G)


<!-- doc_3806d3c18816:p039:b020 | references_candidate | hold -->

M > full rank


<!-- doc_3806d3c18816:p039:b007 | references_candidate | hold -->

10
1


<!-- doc_3806d3c18816:p039:b028 | references_candidate | hold -->

10
1


<!-- doc_3806d3c18816:p039:b030 | references_candidate | hold -->

MAE of uncertainties (eV/A)


<!-- doc_3806d3c18816:p039:b013 | references_candidate | hold -->

43


<!-- doc_3806d3c18816:p039:b008 | references_candidate | hold -->

MAE of forces (eV/A)


<!-- doc_3806d3c18816:p039:b027 | references_candidate | hold -->

10
2


<!-- doc_3806d3c18816:p039:b006 | references_candidate | hold -->

10
2


<!-- doc_3806d3c18816:p039:b014 | references_candidate | hold -->

83


<!-- doc_3806d3c18816:p039:b026 | references_candidate | hold -->

10
3


<!-- doc_3806d3c18816:p039:b015 | references_candidate | hold -->

163


<!-- doc_3806d3c18816:p039:b005 | references_candidate | hold -->

10
3


<!-- doc_3806d3c18816:p039:b025 | references_candidate | hold -->

10
4


<!-- doc_3806d3c18816:p039:b016 | references_candidate | hold -->

323


<!-- doc_3806d3c18816:p039:b024 | references_candidate | hold -->

10
5


<!-- doc_3806d3c18816:p039:b004 | references_candidate | hold -->

10
4


<!-- doc_3806d3c18816:p039:b017 | references_candidate | hold -->

643


<!-- doc_3806d3c18816:p039:b023 | references_candidate | hold -->

10
6


<!-- doc_3806d3c18816:p039:b018 | references_candidate | hold -->

1283


<!-- doc_3806d3c18816:p039:b003 | references_candidate | hold -->

10
5


<!-- doc_3806d3c18816:p039:b022 | references_candidate | hold -->

10
7


<!-- doc_3806d3c18816:p039:b001 | references_candidate | hold -->

23
43
83
163 323 643 1283


<!-- doc_3806d3c18816:p039:b010 | references_candidate | hold -->

50
100 150 200 250


<!-- doc_3806d3c18816:p039:b011 | references_candidate | hold -->

Rank (m)


<!-- doc_3806d3c18816:p039:b002 | references_candidate | hold -->

Grid number of 3-body map (G)


<!-- doc_3806d3c18816:p039:b031 | references_candidate | hold -->

FIG. 2: a. Convergence of the MGP force w.r.t. the GP forces with different grid numbers


<!-- doc_3806d3c18816:p039:b032 | references_candidate | hold -->

(G). b. Convergence of the MGP uncertainty prediction w.r.t. the GP uncertainty with


<!-- doc_3806d3c18816:p039:b033 | references_candidate | hold -->

different grid numbers (G) and SVD ranks (m)


<!-- doc_3806d3c18816:p039:b034 | references_candidate | hold -->

As a demonstration of the accuracy of the mapping method, a training set of 100 atomic


<!-- doc_3806d3c18816:p039:b035 | references_candidate | hold -->

environments from the stanene system is used to build up the Gaussian Process model, based


<!-- doc_3806d3c18816:p039:b036 | references_candidate | hold -->

on which the MGP with mapped force and uncertainty is constructed. Then the GP and


<!-- doc_3806d3c18816:p039:b037 | references_candidate | hold -->

MGP are used to predict both the forces and uncertainties for a testing configuration, and


<!-- doc_3806d3c18816:p039:b038 | references_candidate | hold -->

the mean absolute error (MAE) of the MGP predictions with respect to the GP predictions


<!-- doc_3806d3c18816:p039:b039 | references_candidate | hold -->

are computed.


<!-- doc_3806d3c18816:p039:b040 | references_candidate | hold -->

The Gaussian process model uses 2+3-body kernel functions with optimized hyperpa-


<!-- doc_3806d3c18816:p039:b041 | references_candidate | hold -->

rameters. The 2-body component and the 3-body component are mapped separately and


<!-- doc_3806d3c18816:p039:b042 | references_candidate | hold -->

summed over in prediction. The uncertainty mapping for the 2-body component is cheap in


<!-- doc_3806d3c18816:p039:b043 | references_candidate | hold -->

terms of both the computational cost and storage requirement, and is fixed using 144 grid


<!-- doc_3806d3c18816:p039:b044 | references_candidate | hold -->

points and full rank 144. The uncertainty mapping for the 3-body component is constructed


<!-- doc_3806d3c18816:p039:b045 | references_candidate | hold -->

with different grid numbers, ranging from 2 × 2 × 2 to 128 × 128 × 128, as presented in


<!-- doc_3806d3c18816:p039:b046 | references_candidate | hold -->

the y-axis of Fig.2b. For each grid number, different ranks are used for prediction, ranging


<!-- doc_3806d3c18816:p039:b047 | references_candidate | hold -->

from 5 to 3NT = 300 (the full rank with NT = 100 training points), as presented in the


## PDF第40页 · embedded_supplement


<!-- doc_3806d3c18816:p040:b000 | references_candidate | hold -->

x-axis of Fig.2b. Smaller mean absolute error (MAE) between MGP uncertainties and GP


<!-- doc_3806d3c18816:p040:b001 | references_candidate | hold -->

uncertainties is indicated by darker color in Fig.2b, while for small grid numbers 2 × 2 × 2


<!-- doc_3806d3c18816:p040:b002 | references_candidate | hold -->

and 4 × 4 × 4 the full rank is small, thus there are no testing data from higher ranks, as


<!-- doc_3806d3c18816:p040:b003 | references_candidate | hold -->

shown in the slash line area.


<!-- doc_3806d3c18816:p040:b004 | references_candidate | hold -->

From the convergence plot Fig.2, we observe that the mapping with a relatively small


<!-- doc_3806d3c18816:p040:b005 | references_candidate | hold -->

grid number of 32×32×32 and only ∼10% full rank can reach a mean absolute error below


<!-- doc_3806d3c18816:p040:b006 | references_candidate | hold -->

the level of 1 meV · ˚A
−1. Larger number of grid points increases the accuracy since the


<!-- doc_3806d3c18816:p040:b007 | references_candidate | hold -->

interpolation mesh becomes finer. In addition, given a grid number the accuracy saturates


<!-- doc_3806d3c18816:p040:b008 | references_candidate | hold -->

after the rank exceeds a value much smaller than the full rank, which implies the information


<!-- doc_3806d3c18816:p040:b009 | references_candidate | hold -->

in the kernel matrix can be extracted with a low-rank approximation, therefore, justifies our


<!-- doc_3806d3c18816:p040:b010 | references_candidate | hold -->

mapping approach of the uncertainty prediction.


## PDF第41页 · embedded_supplement


<!-- doc_3806d3c18816:p041:b000 | references_candidate | hold -->

Supplementary Figure 3: Phase Transition Process


<!-- doc_3806d3c18816:p041:b007 | references_candidate | hold -->

bcc bulk phase from MGP MD
perfect bcc bulk reference


<!-- doc_3806d3c18816:p041:b005 | references_candidate | hold -->

40


<!-- doc_3806d3c18816:p041:b004 | references_candidate | hold -->

30


<!-- doc_3806d3c18816:p041:b006 | references_candidate | hold -->

g(r)


<!-- doc_3806d3c18816:p041:b003 | references_candidate | hold -->

20


<!-- doc_3806d3c18816:p041:b002 | references_candidate | hold -->

10


<!-- doc_3806d3c18816:p041:b001 | references_candidate | hold -->

0


<!-- doc_3806d3c18816:p041:b014 | references_candidate | hold -->

4


<!-- doc_3806d3c18816:p041:b016 | references_candidate | hold -->

MGP LAMMPS MD
Ab initio MD


<!-- doc_3806d3c18816:p041:b013 | references_candidate | hold -->

3


<!-- doc_3806d3c18816:p041:b012 | references_candidate | hold -->

2


<!-- doc_3806d3c18816:p041:b015 | references_candidate | hold -->

g(r)


<!-- doc_3806d3c18816:p041:b011 | references_candidate | hold -->

1


<!-- doc_3806d3c18816:p041:b010 | references_candidate | hold -->

0


<!-- doc_3806d3c18816:p041:b008 | references_candidate | hold -->

0
2
4
6
8
10


<!-- doc_3806d3c18816:p041:b009 | references_candidate | hold -->

Pair separation distance (A)


<!-- doc_3806d3c18816:p041:b017 | references_candidate | hold -->

FIG. 3: Radial distribution function (RDF) of 3D slab and liquid


<!-- doc_3806d3c18816:p041:b018 | references_candidate | hold -->

The radial distribution function (RDF) of the slab configuration from 200K MD simu-


<!-- doc_3806d3c18816:p041:b019 | references_candidate | hold -->

lation is shown in Fig.3 (top), corresponding to the configuration at 2ns in Fig.4(a) of the


<!-- doc_3806d3c18816:p041:b020 | references_candidate | hold -->

main text. The black dash line is the RDF of the perfect bcc lattice of tin [14]. As shown


<!-- doc_3806d3c18816:p041:b021 | references_candidate | hold -->

in Fig.4(a)-2ns, besides the orange atoms which are identified as bcc sites by the common


<!-- doc_3806d3c18816:p041:b022 | references_candidate | hold -->

neighbor analysis, the atoms near the surfaces and grain boundaries are not recognized as


<!-- doc_3806d3c18816:p041:b023 | references_candidate | hold -->

any known crystal lattice sites. Therefore, the RDF of this configuration does not match


<!-- doc_3806d3c18816:p041:b024 | references_candidate | hold -->

with the bcc phase perfectly.


<!-- doc_3806d3c18816:p041:b025 | references_candidate | hold -->

The radial distribution function of 600 ps frame (the liquid phase configuration) in the


<!-- doc_3806d3c18816:p041:b026 | references_candidate | hold -->

melting process simulation is shown in Fig.3 (bottom), which shows a peak at ∼3.1 ˚A and


<!-- doc_3806d3c18816:p041:b027 | references_candidate | hold -->

a tail that converges to a uniform density. To validate this liquid phase, we run an ab-initio


<!-- doc_3806d3c18816:p041:b028 | references_candidate | hold -->

molecular dynamics simulation of a small system (64 atoms) in the liquid phase for 10 ps,


## PDF第42页 · embedded_supplement


<!-- doc_3806d3c18816:p042:b000 | references_candidate | hold -->

and compute the radial distribution function from the trajectory. The AIMD cell size is


<!-- doc_3806d3c18816:p042:b001 | references_candidate | hold -->

12.22 ˚A in each dimension, so the RDF is truncated at 6.1 ˚A. The result is shown as the


<!-- doc_3806d3c18816:p042:b002 | references_candidate | hold -->

red dash line, which aligns well with our MD simulation with the MGP force field. This


<!-- doc_3806d3c18816:p042:b003 | references_candidate | hold -->

indicates that the final cluster becomes a 3D disordered dense liquid phase of Sn.


<!-- doc_3806d3c18816:p042:b004 | references_candidate | hold -->

The videos of the phase transformation process from MD simulation can be downloaded


<!-- doc_3806d3c18816:p042:b005 | references_candidate | hold -->

from DOI: 10.24435/materialscloud:qg-99 [15].


## PDF第43页 · embedded_supplement


<!-- doc_3806d3c18816:p043:b000 | references_candidate | hold -->

Supplementary Figure 4: Performance


<!-- doc_3806d3c18816:p043:b012 | references_candidate | hold -->

Speed-up of Prediction


<!-- doc_3806d3c18816:p043:b010 | references_candidate | hold -->

2000


<!-- doc_3806d3c18816:p043:b013 | references_candidate | hold -->

Force & Uncertainty
Force only


<!-- doc_3806d3c18816:p043:b009 | references_candidate | hold -->

1750


<!-- doc_3806d3c18816:p043:b011 | references_candidate | hold -->

Speed-up of MGP over GP


<!-- doc_3806d3c18816:p043:b008 | references_candidate | hold -->

1500


<!-- doc_3806d3c18816:p043:b007 | references_candidate | hold -->

1250


<!-- doc_3806d3c18816:p043:b006 | references_candidate | hold -->

1000


<!-- doc_3806d3c18816:p043:b005 | references_candidate | hold -->

750


<!-- doc_3806d3c18816:p043:b004 | references_candidate | hold -->

500


<!-- doc_3806d3c18816:p043:b003 | references_candidate | hold -->

250


<!-- doc_3806d3c18816:p043:b002 | references_candidate | hold -->

0


<!-- doc_3806d3c18816:p043:b001 | references_candidate | hold -->

0
50
100
150
200
250
300
Training Set Size (# of atoms)


<!-- doc_3806d3c18816:p043:b014 | references_candidate | hold -->

FIG. 4: Speed-up of MGP compared to GP grows linearly w.r.t. the training size.


<!-- doc_3806d3c18816:p043:b015 | references_candidate | hold -->

Prediction of both force and uncertainty reaches 2 orders of magnitude of acceleration


<!-- doc_3806d3c18816:p043:b016 | references_candidate | hold -->

when GP has 300 training data, while force-only prediction is 3 orders of magnitude faster.


<!-- doc_3806d3c18816:p043:b017 | references_candidate | hold -->

Since the original GP is a non-parametric method, it depends on the training data set


<!-- doc_3806d3c18816:p043:b018 | references_candidate | hold -->

completely, thus its prediction cost scales linearly with respect to the training data set


<!-- doc_3806d3c18816:p043:b019 | references_candidate | hold -->

size. After the force field is trained and mapped, MGP is obtained as a parametric model,


<!-- doc_3806d3c18816:p043:b020 | references_candidate | hold -->

whose basis is a group of cubic spline functions, and can be directly employed independent


<!-- doc_3806d3c18816:p043:b021 | references_candidate | hold -->

of the original GP regression model as well as training data set, thus reaches constant


<!-- doc_3806d3c18816:p043:b022 | references_candidate | hold -->

scaling of computational cost at prediction. The major computational bottleneck in the


<!-- doc_3806d3c18816:p043:b023 | references_candidate | hold -->

prediction of the current scheme lies in two parts.
One is the construction of the local


<!-- doc_3806d3c18816:p043:b024 | references_candidate | hold -->

atomic environment, which requires calculating interatomic distances and identifying all n-


<!-- doc_3806d3c18816:p043:b025 | references_candidate | hold -->

atom subsets. The other is the calculation of the first term in the variance formulation, the


<!-- doc_3806d3c18816:p043:b026 | references_candidate | hold -->

self-kernel function kαα(ρ, ρ) which scales quadratically with the number of n-atom subsets


<!-- doc_3806d3c18816:p043:b027 | references_candidate | hold -->

in ρ, while the second term, the vectorized spline function ˆφ, scales linearly. We note the


<!-- doc_3806d3c18816:p043:b028 | references_candidate | hold -->

situation is different in the original GP, where the construction of atomic environment and


<!-- doc_3806d3c18816:p043:b029 | references_candidate | hold -->

the evaluation of the self-kernel are negligible compared to the evaluation of the kernel


<!-- doc_3806d3c18816:p043:b030 | references_candidate | hold -->

vector. In this way the present mapping scheme for both forces and uncertainties eliminated


<!-- doc_3806d3c18816:p043:b031 | references_candidate | hold -->

the main computational bottleneck of the full GP model.


## PDF第44页 · embedded_supplement


<!-- doc_3806d3c18816:p044:b000 | references_candidate | hold -->

SUPPLEMENTARY REFERENCES


<!-- doc_3806d3c18816:p044:b001 | references_candidate | hold -->

[1] Giannozzi, P. et al.
Quantum espresso: a modular and open-source software project for


<!-- doc_3806d3c18816:p044:b002 | references_candidate | hold -->

quantum simulations of materials. Journal of physics: Condensed matter 21, 395502 (2009).


<!-- doc_3806d3c18816:p044:b003 | references_candidate | hold -->

[2] Csonka, G. I. et al. Assessing the performance of recent density functionals for bulk solids.


<!-- doc_3806d3c18816:p044:b004 | references_candidate | hold -->

Phys. Rev. B 79, 155107 (2009).


<!-- doc_3806d3c18816:p044:b005 | references_candidate | hold -->

[3] Vandermause, J. et al. On-the-fly active learning of interpretable bayesian force fields for


<!-- doc_3806d3c18816:p044:b006 | references_candidate | hold -->

atomistic rare events. npj Comput. Mater. 6, 1–11 (2020).


<!-- doc_3806d3c18816:p044:b007 | references_candidate | hold -->

[4] Broyden, C. G. The convergence of a class of double-rank minimization algorithms: 2. the


<!-- doc_3806d3c18816:p044:b008 | references_candidate | hold -->

new algorithm. IMA Journal of Applied Mathematics 6, 222–231 (1970).


<!-- doc_3806d3c18816:p044:b009 | references_candidate | hold -->

[5] Fletcher, R.
A new approach to variable metric algorithms.
The Computer Journal 13,


<!-- doc_3806d3c18816:p044:b010 | references_candidate | hold -->

317–322 (1970).


<!-- doc_3806d3c18816:p044:b011 | references_candidate | hold -->

[6] Goldfarb, D. A family of variable-metric methods derived by variational means. Mathematics


<!-- doc_3806d3c18816:p044:b012 | references_candidate | hold -->

of Computation 24, 23–26 (1970).


<!-- doc_3806d3c18816:p044:b013 | references_candidate | hold -->

[7] Shanno, D. F. Conditioning of quasi-newton methods for function minimization. Mathematics


<!-- doc_3806d3c18816:p044:b014 | references_candidate | hold -->

of Computation 24, 647–656 (1970).


<!-- doc_3806d3c18816:p044:b015 | references_candidate | hold -->

[8] https://github.com/EconForge/interpolation.py.


<!-- doc_3806d3c18816:p044:b016 | references_candidate | hold -->

[9] Wyckoff, R. Interscience publishers, new york, new york rocksalt structure. Crystal Structures


<!-- doc_3806d3c18816:p044:b017 | references_candidate | hold -->

1, 85–237 (1963).


<!-- doc_3806d3c18816:p044:b018 | references_candidate | hold -->

[10] Barrett, C. S., CS, B. & TB, M. Structure of Metals. Crystallographic Methods, Principles


<!-- doc_3806d3c18816:p044:b019 | references_candidate | hold -->

and Data (1980).


<!-- doc_3806d3c18816:p044:b020 | references_candidate | hold -->

[11] Brandes, E. A. & Brook, G. Smithells Metals Reference Book (Elsevier, 2013).


<!-- doc_3806d3c18816:p044:b021 | references_candidate | hold -->

[12] Vaboya, S. & Kennedy, G. Compressibility of 18 metals to 45 kbar. Journal of Physics and


<!-- doc_3806d3c18816:p044:b022 | references_candidate | hold -->

Chemistry of Solids 31, 2329–2345 (1970).


<!-- doc_3806d3c18816:p044:b023 | references_candidate | hold -->

[13] Cherukara, M. J. et al.
Ab initio-based bond order potential to investigate low thermal


<!-- doc_3806d3c18816:p044:b024 | references_candidate | hold -->

conductivity of stanene nanostructures. J. Phys. Chem. Lett. 7, 3752–3759 (2016).


<!-- doc_3806d3c18816:p044:b025 | references_candidate | hold -->

[14] Project, M.
Crystal structure of bcc sn (mp-7162).
https://materialsproject.org/


<!-- doc_3806d3c18816:p044:b026 | references_candidate | hold -->

materials/mp-7162.


<!-- doc_3806d3c18816:p044:b027 | references_candidate | hold -->

[15] Xie, Y., Vandermause, J., Sun, L., Cepellotti, A. & Kozinsky, B. Fast bayesian force fields


<!-- doc_3806d3c18816:p044:b028 | references_candidate | hold -->

from active learning: study of inter-dimensional transformation of stanene. https://doi.


<!-- doc_3806d3c18816:p044:b029 | references_candidate | hold -->

org/10.24435/materialscloud:qg-99.
