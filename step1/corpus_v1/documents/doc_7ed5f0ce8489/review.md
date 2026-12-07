# doc_7ed5f0ce8489

> 自动解析稿；未完成领域专家审核。PDF页序从1开始，文本块不是Step 2检索切块。


## PDF第1页 · article


<!-- doc_7ed5f0ce8489:p001:b000 | body_candidate | candidate_not_approved -->

Orbital-resolved DFT+U for molecules and solids


<!-- doc_7ed5f0ce8489:p001:b001 | body_candidate | candidate_not_approved -->

Eric Macke,∗,† Iurii Timrov,‡,§ Nicola Marzari,‡,¶ and Lucio Colombi Ciacchi†


<!-- doc_7ed5f0ce8489:p001:b024 | body_candidate | hold -->

arXiv:2312.13580v1  [cond-mat.mtrl-sci]  21 Dec 2023


<!-- doc_7ed5f0ce8489:p001:b002 | body_candidate | candidate_not_approved -->

†Faculty of Production Engineering, Bremen Center for Computational Materials Science


<!-- doc_7ed5f0ce8489:p001:b003 | body_candidate | candidate_not_approved -->

and MAPEX Center for Materials and Processes, Hybrid Materials Interfaces Group,


<!-- doc_7ed5f0ce8489:p001:b004 | body_candidate | candidate_not_approved -->

University of Bremen, Am Fallturm 1, 28359 Bremen, Germany


<!-- doc_7ed5f0ce8489:p001:b005 | body_candidate | candidate_not_approved -->

‡Theory and Simulation of Materials (THEOS) and National Centre for Computational


<!-- doc_7ed5f0ce8489:p001:b006 | body_candidate | candidate_not_approved -->

Design and Discovery of Novel Materials (MARVEL), ´Ecole Polytechnique F´ed´erale de


<!-- doc_7ed5f0ce8489:p001:b007 | body_candidate | candidate_not_approved -->

Lausanne, CH-1015 Lausanne, Switzerland


<!-- doc_7ed5f0ce8489:p001:b008 | body_candidate | candidate_not_approved -->

¶University of Bremen Excellence Chair, Bremen Center for Computational Materials


<!-- doc_7ed5f0ce8489:p001:b009 | body_candidate | candidate_not_approved -->

Science


<!-- doc_7ed5f0ce8489:p001:b010 | body_candidate | candidate_not_approved -->

§Present address: Laboratory for Materials Simulations (LMS), Paul Scherrer Institut


<!-- doc_7ed5f0ce8489:p001:b011 | body_candidate | candidate_not_approved -->

(PSI), CH-5232 Villigen PSI, Switzerland


<!-- doc_7ed5f0ce8489:p001:b012 | body_candidate | candidate_not_approved -->

E-mail: emacke@uni-bremen.de


<!-- doc_7ed5f0ce8489:p001:b013 | body_candidate | candidate_not_approved -->

Abstract


<!-- doc_7ed5f0ce8489:p001:b014 | body_candidate | candidate_not_approved -->

We present an orbital-resolved extension of the Hubbard U correction to density-


<!-- doc_7ed5f0ce8489:p001:b015 | body_candidate | candidate_not_approved -->

functional theory (DFT). Compared to the conventional shell-averaged approach, the


<!-- doc_7ed5f0ce8489:p001:b016 | body_candidate | candidate_not_approved -->

prediction of energetic, electronic and structural properties is strongly improved, par-


<!-- doc_7ed5f0ce8489:p001:b017 | body_candidate | candidate_not_approved -->

ticularly for compounds characterized by both localized and hybridized states in the


<!-- doc_7ed5f0ce8489:p001:b018 | body_candidate | candidate_not_approved -->

Hubbard manifold. The numerical values of all Hubbard parameters are readily ob-


<!-- doc_7ed5f0ce8489:p001:b019 | body_candidate | candidate_not_approved -->

tained from linear-response calculations. The relevance of this more refined approach


<!-- doc_7ed5f0ce8489:p001:b020 | body_candidate | candidate_not_approved -->

is showcased by its application to bulk solids pyrite (FeS2) and pyrolusite (β-MnO2),


<!-- doc_7ed5f0ce8489:p001:b021 | body_candidate | candidate_not_approved -->

as well as to six Fe(II) molecular complexes. Our findings indicate that a careful defini-


<!-- doc_7ed5f0ce8489:p001:b022 | body_candidate | candidate_not_approved -->

tion of Hubbard manifolds is indispensable for extending the applicability of DFT+U


<!-- doc_7ed5f0ce8489:p001:b023 | body_candidate | candidate_not_approved -->

1


## PDF第2页 · article


<!-- doc_7ed5f0ce8489:p002:b000 | body_candidate | candidate_not_approved -->

beyond its current boundaries. The present orbital-resolved scheme aims to provide


<!-- doc_7ed5f0ce8489:p002:b001 | body_candidate | candidate_not_approved -->

a computationally undemanding yet accurate tool for electronic structure calculations


<!-- doc_7ed5f0ce8489:p002:b002 | body_candidate | candidate_not_approved -->

of charge-transfer insulators, transition-metal (TM) complexes and other compounds


<!-- doc_7ed5f0ce8489:p002:b003 | body_candidate | candidate_not_approved -->

displaying significant orbital hybridization.


<!-- doc_7ed5f0ce8489:p002:b004 | body_candidate | candidate_not_approved -->

1
Introduction


<!-- doc_7ed5f0ce8489:p002:b005 | body_candidate | candidate_not_approved -->

Hubbard corrections are among the most widely used improvements to approximate Kohn-


<!-- doc_7ed5f0ce8489:p002:b006 | body_candidate | candidate_not_approved -->

Sham (KS) density-functional theory (DFT).1,2 The combination of DFT with the Hub-


<!-- doc_7ed5f0ce8489:p002:b007 | body_candidate | candidate_not_approved -->

bard model,3 referred to as DFT+U, was inspired by this widely studied model of elec-


<!-- doc_7ed5f0ce8489:p002:b008 | body_candidate | candidate_not_approved -->

tron correlations and introduced to improve the description provided by local or semi-local


<!-- doc_7ed5f0ce8489:p002:b009 | body_candidate | candidate_not_approved -->

exchange-correlation (xc) functionals, such as the local-density approximation (LDA) and


<!-- doc_7ed5f0ce8489:p002:b010 | body_candidate | candidate_not_approved -->

the generalized-gradient approximation (GGA), for the case of Mott-Hubbard insulators4–6


<!-- doc_7ed5f0ce8489:p002:b011 | body_candidate | candidate_not_approved -->

or more broadly strongly correlated electrons.


<!-- doc_7ed5f0ce8489:p002:b012 | body_candidate | candidate_not_approved -->

It was recognized early on7,8 that a simplified, rotationally invariant formulation of


<!-- doc_7ed5f0ce8489:p002:b013 | body_candidate | candidate_not_approved -->

DFT+U 9 provided a natural connection to the requirement of piecewise linearity of the


<!-- doc_7ed5f0ce8489:p002:b014 | body_candidate | candidate_not_approved -->

exact energy functional:10,11 the Hubbard correction of Dudarev effectively removes the non-


<!-- doc_7ed5f0ce8489:p002:b015 | body_candidate | candidate_not_approved -->

linear (almost quadratic) behavior of the total energy with respect to the occupation of the


<!-- doc_7ed5f0ce8489:p002:b016 | body_candidate | candidate_not_approved -->

Hubbard manifold, and replaces it with a linear term. In this light, the strength of the


<!-- doc_7ed5f0ce8489:p002:b017 | body_candidate | candidate_not_approved -->

U parameter can be determined fully from first principles, and obtained from the second


<!-- doc_7ed5f0ce8489:p002:b018 | body_candidate | candidate_not_approved -->

derivative of the energy (once the non-interacting terms are removed) with respect to the


<!-- doc_7ed5f0ce8489:p002:b019 | body_candidate | candidate_not_approved -->

occupations,7,8 so that the quadratic curvature is removed by DFT+U. This connection


<!-- doc_7ed5f0ce8489:p002:b020 | body_candidate | candidate_not_approved -->

is heuristic, and relies on the (very reasonable) assumption that the localized electrons in


<!-- doc_7ed5f0ce8489:p002:b021 | body_candidate | candidate_not_approved -->

the d or f manifold are only weakly interacting with the rest of the electron bath, so that


<!-- doc_7ed5f0ce8489:p002:b022 | body_candidate | candidate_not_approved -->

this manifold also follows the condition of piecewise linearity (PWL) that is in principle


<!-- doc_7ed5f0ce8489:p002:b023 | body_candidate | candidate_not_approved -->

valid only for the total energy functional.10 The overstabilization of fractional occupations


<!-- doc_7ed5f0ce8489:p002:b024 | body_candidate | candidate_not_approved -->

in standard (semi)-local functionals is driven by the incomplete cancellation from the xc


<!-- doc_7ed5f0ce8489:p002:b025 | body_candidate | candidate_not_approved -->

functional to the Hartree term (cancellation that is exact instead in Hartree-Fock), leading


<!-- doc_7ed5f0ce8489:p002:b026 | body_candidate | candidate_not_approved -->

2


## PDF第3页 · article


<!-- doc_7ed5f0ce8489:p003:b000 | body_candidate | candidate_not_approved -->

to a strong (one-electron) self-interaction component. This is particularly severe for local-


<!-- doc_7ed5f0ce8489:p003:b001 | body_candidate | candidate_not_approved -->

ized electrons, that over-delocalize and over-hybridize with their ligands. So, the DFT+U


<!-- doc_7ed5f0ce8489:p003:b002 | body_candidate | candidate_not_approved -->

correction should be seen as a self-interaction correction, providing an approximate screened


<!-- doc_7ed5f0ce8489:p003:b003 | body_candidate | candidate_not_approved -->

Fock-like contribution; this was stated early on, highlighting how even for molecular systems


<!-- doc_7ed5f0ce8489:p003:b004 | body_candidate | candidate_not_approved -->

containing only one site (i.e., one TM atom) the electronic-structure description provided


<!-- doc_7ed5f0ce8489:p003:b005 | body_candidate | candidate_not_approved -->

by DFT+U is greatly improved, both qualitatively and quantitatively.12 In other words,


<!-- doc_7ed5f0ce8489:p003:b006 | body_candidate | candidate_not_approved -->

while the original Hubbard model was concerned with the correlation effects that appear


<!-- doc_7ed5f0ce8489:p003:b007 | body_candidate | candidate_not_approved -->

on a lattice, where each site can only contain 0, 1 or 2 electrons, the functional form that


<!-- doc_7ed5f0ce8489:p003:b008 | body_candidate | candidate_not_approved -->

the model inspires, once applied to the continuum of the electron gas of approximate DFT,


<!-- doc_7ed5f0ce8489:p003:b009 | body_candidate | candidate_not_approved -->

does not any more account for correlations between sites, but counteracts the tendency of


<!-- doc_7ed5f0ce8489:p003:b010 | body_candidate | candidate_not_approved -->

strongly localized electrons to hybridize with their ligands, driven by incomplete cancellation


<!-- doc_7ed5f0ce8489:p003:b011 | body_candidate | candidate_not_approved -->

in the Hartree term of the one-electron self-interaction. This can be easily argued not only


<!-- doc_7ed5f0ce8489:p003:b012 | body_candidate | candidate_not_approved -->

by applying DFT+U to molecules,12 but also by the simple observation that changing the


<!-- doc_7ed5f0ce8489:p003:b013 | body_candidate | candidate_not_approved -->

value of U changes the charge transfer to/from the ligands,13 but does not transfer charge


<!-- doc_7ed5f0ce8489:p003:b014 | body_candidate | candidate_not_approved -->

to the Hubbard manifolds on the other sites, highlighting the completely different physics of


<!-- doc_7ed5f0ce8489:p003:b015 | body_candidate | candidate_not_approved -->

the Hubbard Hamiltonian on a lattice, and the Hubbard U correction in the continuum of


<!-- doc_7ed5f0ce8489:p003:b016 | body_candidate | candidate_not_approved -->

Kohn-Sham electrons. Incidentally, strongly correlated materials have almost invariably very


<!-- doc_7ed5f0ce8489:p003:b017 | body_candidate | candidate_not_approved -->

localized d or f electrons, so do benefit from DFT+U – but not because the latter improves


<!-- doc_7ed5f0ce8489:p003:b018 | body_candidate | candidate_not_approved -->

the treatment of correlations, but just because it decreases the self-interaction errors (SIE).


<!-- doc_7ed5f0ce8489:p003:b019 | body_candidate | candidate_not_approved -->

It is important to iterate that PWL is a property that a system must obey on the global


<!-- doc_7ed5f0ce8489:p003:b020 | body_candidate | candidate_not_approved -->

scale, i.e., with respect to the changes in the total number of electrons.14 DFT+U, on the


<!-- doc_7ed5f0ce8489:p003:b021 | body_candidate | candidate_not_approved -->

other hand, seeks to eliminate the curvature locally by restoring the piece-wise linear behav-


<!-- doc_7ed5f0ce8489:p003:b022 | body_candidate | candidate_not_approved -->

ior in a subspace known as the Hubbard manifold.8,15 The relation between self-interaction


<!-- doc_7ed5f0ce8489:p003:b023 | body_candidate | candidate_not_approved -->

and piecewise linearity in many-electron systems is somewhat confusing; in fact, Koopmans


<!-- doc_7ed5f0ce8489:p003:b024 | body_candidate | candidate_not_approved -->

functionals16,17 impose (very accurately) piecewise linearity on each orbital in a given sys-


<!-- doc_7ed5f0ce8489:p003:b025 | body_candidate | candidate_not_approved -->

tem, but do not correct self-interaction; the integer Koopmans functional (KI) provides the


<!-- doc_7ed5f0ce8489:p003:b026 | body_candidate | candidate_not_approved -->

same exact total energy of the base functional (LDA or GGA), but a completely different


<!-- doc_7ed5f0ce8489:p003:b027 | body_candidate | candidate_not_approved -->

3


## PDF第4页 · article


<!-- doc_7ed5f0ce8489:p004:b000 | body_candidate | candidate_not_approved -->

spectrum.


<!-- doc_7ed5f0ce8489:p004:b001 | body_candidate | candidate_not_approved -->

A key challenge in DFT+U arises from the (a priori) choice of the value of the on-site


<!-- doc_7ed5f0ce8489:p004:b002 | body_candidate | candidate_not_approved -->

Hubbard U parameter. Often, U is considered a tunable quantity, adjusted to achieve agree-


<!-- doc_7ed5f0ce8489:p004:b003 | body_candidate | candidate_not_approved -->

ment with experimental results for specific properties of interest such as band gaps, lattice


<!-- doc_7ed5f0ce8489:p004:b004 | body_candidate | candidate_not_approved -->

parameters, magnetic moments, or formation enthalpies.18–21 However, this empirical proce-


<!-- doc_7ed5f0ce8489:p004:b005 | body_candidate | candidate_not_approved -->

dure possesses limited predictive capabilities due to its reliance on experimental data; not


<!-- doc_7ed5f0ce8489:p004:b006 | body_candidate | candidate_not_approved -->

to mention that certain quantities, like band gaps, are not even meant to be predicted by


<!-- doc_7ed5f0ce8489:p004:b007 | body_candidate | candidate_not_approved -->

DFT. Alternatively, U values can be computed from first principles. The different methods


<!-- doc_7ed5f0ce8489:p004:b008 | body_candidate | candidate_not_approved -->

that have been proposed for this purpose can be classified into three groups: the constrained


<!-- doc_7ed5f0ce8489:p004:b009 | body_candidate | candidate_not_approved -->

DFT approach (cDFT),22–30 the constrained random phase approximation (cRPA),31–35 and


<!-- doc_7ed5f0ce8489:p004:b010 | body_candidate | candidate_not_approved -->

Hartree-Fock based approaches.36–41 The linear-response formulation of constrained DFT


<!-- doc_7ed5f0ce8489:p004:b011 | body_candidate | candidate_not_approved -->

(LR-cDFT)8 has become a method of choice for many DFT+U studies.42–50 A recent refor-


<!-- doc_7ed5f0ce8489:p004:b012 | body_candidate | candidate_not_approved -->

mulation of this method in terms of density-functional perturbation theory (DFPT)51,52 has


<!-- doc_7ed5f0ce8489:p004:b013 | body_candidate | candidate_not_approved -->

significantly enhanced its success. This reformulation enables the replacement of computa-


<!-- doc_7ed5f0ce8489:p004:b014 | body_candidate | candidate_not_approved -->

tionally expensive supercells with primitive unit cells, utilizing monochromatic perturbations.


<!-- doc_7ed5f0ce8489:p004:b015 | body_candidate | candidate_not_approved -->

As a result, the computational burden of determining Hubbard parameters is substantially


<!-- doc_7ed5f0ce8489:p004:b016 | body_candidate | candidate_not_approved -->

reduced.


<!-- doc_7ed5f0ce8489:p004:b017 | body_candidate | candidate_not_approved -->

As evident from the large variety of available methods, considerable attention has been


<!-- doc_7ed5f0ce8489:p004:b018 | body_candidate | candidate_not_approved -->

devoted to the numerical evaluation of U for a given manifold.
However, the question


<!-- doc_7ed5f0ce8489:p004:b019 | body_candidate | candidate_not_approved -->

how this manifold must be defined, that is, which electronic states require on-site Hubbard


<!-- doc_7ed5f0ce8489:p004:b020 | body_candidate | candidate_not_approved -->

corrections, is a critical yet often overlooked aspect in DFT+U. Recalling that the main


<!-- doc_7ed5f0ce8489:p004:b021 | body_candidate | candidate_not_approved -->

motivation of Hubbard U corrections lies in the mitigation of local SIE through recovery of


<!-- doc_7ed5f0ce8489:p004:b022 | body_candidate | candidate_not_approved -->

PWL of the total energy, the Hubbard manifold should contain those and only those states


<!-- doc_7ed5f0ce8489:p004:b023 | body_candidate | candidate_not_approved -->

that substantially contribute to the former. Oftentimes, self-interaction occurs in partially


<!-- doc_7ed5f0ce8489:p004:b024 | body_candidate | candidate_not_approved -->

occupied d and f shells due to their high electron count and localization; hence, these are


<!-- doc_7ed5f0ce8489:p004:b025 | body_candidate | candidate_not_approved -->

the traditional targets of Hubbard U corrections.
Nevertheless, self-interaction can also


<!-- doc_7ed5f0ce8489:p004:b026 | body_candidate | candidate_not_approved -->

manifest itself in s and p shells, and even in localized molecular orbitals (MO).53 Moreover,


<!-- doc_7ed5f0ce8489:p004:b027 | body_candidate | candidate_not_approved -->

4


## PDF第5页 · article


<!-- doc_7ed5f0ce8489:p005:b000 | body_candidate | candidate_not_approved -->

the definition of the Hubbard manifold also involves choosing so-called Hubbard-projector


<!-- doc_7ed5f0ce8489:p005:b001 | body_candidate | candidate_not_approved -->

functions that suitably represent the states to be corrected (details follow in Section 2.2).


<!-- doc_7ed5f0ce8489:p005:b002 | body_candidate | candidate_not_approved -->

In fact, it has been shown that the choice of the projector function can have a stronger


<!-- doc_7ed5f0ce8489:p005:b003 | body_candidate | candidate_not_approved -->

impact on the calculation than the numerical value of U, especially when orbital overlap is


<!-- doc_7ed5f0ce8489:p005:b004 | body_candidate | candidate_not_approved -->

appreciable.45,54,55 Therefore, it is essential to choose a U value that is consistent with the


<!-- doc_7ed5f0ce8489:p005:b005 | body_candidate | candidate_not_approved -->

projectors used (see appendix of Ref. 56).


<!-- doc_7ed5f0ce8489:p005:b006 | body_candidate | candidate_not_approved -->

The significance of judiciously selecting the Hubbard manifold becomes particularly ev-


<!-- doc_7ed5f0ce8489:p005:b007 | body_candidate | candidate_not_approved -->

ident in the context of optical properties. Although DFT is a total energy theory and KS


<!-- doc_7ed5f0ce8489:p005:b008 | body_candidate | candidate_not_approved -->

orbitals have no direct physical meaning except for the highest occupied molecular orbital


<!-- doc_7ed5f0ce8489:p005:b009 | body_candidate | candidate_not_approved -->

(HOMO), KS eigenvalues are commonly used as estimates for experimental quasiparticle


<!-- doc_7ed5f0ce8489:p005:b010 | body_candidate | candidate_not_approved -->

energies. Unfortunately, uncorrected (semi-)local DFT functionals tend to severely under-


<!-- doc_7ed5f0ce8489:p005:b011 | body_candidate | candidate_not_approved -->

estimate properties such as band gaps and ionization energies; a fact that has been linked


<!-- doc_7ed5f0ce8489:p005:b012 | body_candidate | candidate_not_approved -->

to deviations from PWL.16,17,57 Thus, Koopmans-compliant functionals16,17,58 systematically


<!-- doc_7ed5f0ce8489:p005:b013 | body_candidate | candidate_not_approved -->

improve spectral properties by imposing PWL on all orbitals in the system. For example,


<!-- doc_7ed5f0ce8489:p005:b014 | body_candidate | candidate_not_approved -->

a recent study by Nguyen et al. found an average band gap error of only 0.22 eV for a test


<!-- doc_7ed5f0ce8489:p005:b015 | body_candidate | candidate_not_approved -->

set of 30 semiconductors.59 Conversely, DFT+U can only achieve such improvements if the


<!-- doc_7ed5f0ce8489:p005:b016 | body_candidate | candidate_not_approved -->

Hubbard manifold sufficiently overlaps with the frontier orbitals.15,45,60 This might explain


<!-- doc_7ed5f0ce8489:p005:b017 | body_candidate | candidate_not_approved -->

why DFT+U has been successfully applied to many Mott-Hubbard insulators, while its pre-


<!-- doc_7ed5f0ce8489:p005:b018 | body_candidate | candidate_not_approved -->

dictive capabilities are less reliable when applied to charge-transfer (CT) insulators. While


<!-- doc_7ed5f0ce8489:p005:b019 | body_candidate | candidate_not_approved -->

in the former both the valence band maximum (VBM) and the conduction band minimum


<!-- doc_7ed5f0ce8489:p005:b020 | body_candidate | candidate_not_approved -->

(CBM) primarily consist of localized TM d states, the frontier states of the latter possess


<!-- doc_7ed5f0ce8489:p005:b021 | body_candidate | candidate_not_approved -->

significant ligand orbital character. In this case, the sole correction of TM d shells does not


<!-- doc_7ed5f0ce8489:p005:b022 | body_candidate | candidate_not_approved -->

necessarily target all major sources of SIE. Additionally, the representation of the hybridized


<!-- doc_7ed5f0ce8489:p005:b023 | body_candidate | candidate_not_approved -->

orbitals through atomic-like Hubbard projectors can be deceptive.


<!-- doc_7ed5f0ce8489:p005:b024 | body_candidate | candidate_not_approved -->

Some authors have explored including ligand orbitals in the on-site Hubbard manifold,


<!-- doc_7ed5f0ce8489:p005:b025 | body_candidate | candidate_not_approved -->

for example applying U corrections to oxygen and S-p shells of TM oxides, perovskites and


<!-- doc_7ed5f0ce8489:p005:b026 | body_candidate | candidate_not_approved -->

sulfides.45,48,61–63 The extended DFT+U+V framework53 was adopted for scenarios where


<!-- doc_7ed5f0ce8489:p005:b027 | body_candidate | candidate_not_approved -->

5


## PDF第6页 · article


<!-- doc_7ed5f0ce8489:p006:b000 | body_candidate | candidate_not_approved -->

hybridization plays an eminent role. This method augments DFT+U by an inter-site Hub-


<!-- doc_7ed5f0ce8489:p006:b001 | body_candidate | candidate_not_approved -->

bard V term, and so acts on combinations of projectors located on different sites, enhancing


<!-- doc_7ed5f0ce8489:p006:b002 | body_candidate | candidate_not_approved -->

accuracy and transferability.41,54,64–73 Finally, many open-shell systems require unlike-spin


<!-- doc_7ed5f0ce8489:p006:b003 | body_candidate | candidate_not_approved -->

terms such as Hund’s J. In DFT+U+J, these terms introduce anisotropy in the Hubbard


<!-- doc_7ed5f0ce8489:p006:b004 | body_candidate | candidate_not_approved -->

correction with respect to the spin channels, while also reducing the effective value of the U


<!-- doc_7ed5f0ce8489:p006:b005 | body_candidate | candidate_not_approved -->

parameter.48,60,62,74,75 On the other hand, it is unlikely that multi-reference configurations,


<!-- doc_7ed5f0ce8489:p006:b006 | body_candidate | candidate_not_approved -->

as common in open-shell systems, might be described well with any +U or U+J correction.


<!-- doc_7ed5f0ce8489:p006:b007 | body_candidate | candidate_not_approved -->

What is striking about the aforementioned approaches is that the d shell Hubbard man-


<!-- doc_7ed5f0ce8489:p006:b008 | body_candidate | candidate_not_approved -->

ifold is either extended by additional states (U on ligands or V on molecular orbitals) or


<!-- doc_7ed5f0ce8489:p006:b009 | body_candidate | candidate_not_approved -->

internally rebalanced (DFT+U+J). But what if the practice of including the entire d shell


<!-- doc_7ed5f0ce8489:p006:b010 | body_candidate | candidate_not_approved -->

is, in itself, problematic? Recent work by Mariano et al. suggests that this might indeed


<!-- doc_7ed5f0ce8489:p006:b011 | body_candidate | candidate_not_approved -->

occur in some cases. Their study revealed that applying U corrections to the d shells of


<!-- doc_7ed5f0ce8489:p006:b012 | body_candidate | candidate_not_approved -->

Fe in strong-field Fe(II) hexacomplexes leads to a spurious suppression of LS states due to


<!-- doc_7ed5f0ce8489:p006:b013 | body_candidate | candidate_not_approved -->

what appears to be an over-correction of hybridized eg orbitals.76,77 Furthermore, the use of


<!-- doc_7ed5f0ce8489:p006:b014 | body_candidate | candidate_not_approved -->

ab initio Hubbard U parameters derived from LR-cDFT led to a significant decrease in the


<!-- doc_7ed5f0ce8489:p006:b015 | body_candidate | candidate_not_approved -->

overall accuracy of the spin-state energies when compared to empirical U values. These and


<!-- doc_7ed5f0ce8489:p006:b016 | body_candidate | candidate_not_approved -->

other observations suggest a critical analysis of the current practice of how (shell-averaged)


<!-- doc_7ed5f0ce8489:p006:b017 | body_candidate | candidate_not_approved -->

Hubbard U corrections are applied to DFT. After all, the correction of all magnetic quan-


<!-- doc_7ed5f0ce8489:p006:b018 | body_candidate | candidate_not_approved -->

tum orbitals within a given shell using the same scalar U parameter is inherently a simplistic


<!-- doc_7ed5f0ce8489:p006:b019 | body_candidate | candidate_not_approved -->

approximation.78


<!-- doc_7ed5f0ce8489:p006:b020 | body_candidate | candidate_not_approved -->

Therefore, it is worthwhile to investigate whether departing from the shell-averaged ap-


<!-- doc_7ed5f0ce8489:p006:b021 | body_candidate | candidate_not_approved -->

proximation can improve DFT+U calculations concerning energetic, structural, and mag-


<!-- doc_7ed5f0ce8489:p006:b022 | body_candidate | candidate_not_approved -->

netic properties. This possibility has been explored in a few works. For example, Solovyev


<!-- doc_7ed5f0ce8489:p006:b023 | body_candidate | candidate_not_approved -->

et al. showed that a selective application of U corrections to the t2g manifolds of LaMO3


<!-- doc_7ed5f0ce8489:p006:b024 | body_candidate | candidate_not_approved -->

perovskites (M––Ti–Cu) significantly improves the agreement of band gaps and magnetic or-


<!-- doc_7ed5f0ce8489:p006:b025 | body_candidate | candidate_not_approved -->

derings with experiments compared to both uncorrected LDA and shell-averaged LDA+U.79


<!-- doc_7ed5f0ce8489:p006:b026 | body_candidate | candidate_not_approved -->

The authors argue that eg electrons are reasonably described by the uncorrected LDA func-


<!-- doc_7ed5f0ce8489:p006:b027 | body_candidate | candidate_not_approved -->

6


## PDF第7页 · article


<!-- doc_7ed5f0ce8489:p007:b000 | body_candidate | candidate_not_approved -->

tional because of their “itinerant“ behavior that arises due to the strong σ overlap between


<!-- doc_7ed5f0ce8489:p007:b001 | body_candidate | candidate_not_approved -->

O-2p and M-eg orbitals. Pickett et al. adopted the cDFT approach to compute the Hub-


<!-- doc_7ed5f0ce8489:p007:b002 | body_candidate | candidate_not_approved -->

bard parameters of Fe in bulk FeO as a matrix (U) with U values specific to the t2g and


<!-- doc_7ed5f0ce8489:p007:b003 | body_candidate | candidate_not_approved -->

eg manifolds, respectively.27 Using a different scheme, orbital-resolved Hubbard parameters


<!-- doc_7ed5f0ce8489:p007:b004 | body_candidate | candidate_not_approved -->

were obtained by mapping shell-averaged U and J parameters onto orbital-dependent inter-


<!-- doc_7ed5f0ce8489:p007:b005 | body_candidate | candidate_not_approved -->

action and exchange matrices Umm′ and Jmm′ using atomic Slater integrals and Gaunt’s num-


<!-- doc_7ed5f0ce8489:p007:b006 | body_candidate | candidate_not_approved -->

bers.80–83 Other works focused on the spin-dependence of U, finding that the spin-resolved


<!-- doc_7ed5f0ce8489:p007:b007 | body_candidate | candidate_not_approved -->

on-site parameters can be pivotal for a physical description of magnetic systems.49,50,84


<!-- doc_7ed5f0ce8489:p007:b008 | body_candidate | candidate_not_approved -->

Despite these early efforts, orbital-resolved Hubbard U parameters have not gained


<!-- doc_7ed5f0ce8489:p007:b009 | body_candidate | candidate_not_approved -->

widespread use in the DFT community. This is surprising in light of the fact that orbital-


<!-- doc_7ed5f0ce8489:p007:b010 | body_candidate | candidate_not_approved -->

specific Hubbard manifolds are quite common in the dynamical mean-field theory (DMFT)


<!-- doc_7ed5f0ce8489:p007:b011 | body_candidate | candidate_not_approved -->

community.85–88 In the latter, Hubbard U parameters are routinely computed for manifolds


<!-- doc_7ed5f0ce8489:p007:b012 | body_candidate | candidate_not_approved -->

that range from groups of orbitals (e.g., t2g models) to combinations of multiple shells local-


<!-- doc_7ed5f0ce8489:p007:b013 | body_candidate | candidate_not_approved -->

ized on different atoms (e.g., d −p models)86 using cRPA in conjunction with various sets of


<!-- doc_7ed5f0ce8489:p007:b014 | body_candidate | candidate_not_approved -->

Wannier projector functions that encompass the specific manifold of interest.31,32 To date,


<!-- doc_7ed5f0ce8489:p007:b015 | body_candidate | candidate_not_approved -->

only a few publicly available DFT codes incorporate this capability. For example, DFT


<!-- doc_7ed5f0ce8489:p007:b016 | body_candidate | candidate_not_approved -->

codes that use Wannier function-based Hubbard projectors (e.g., ONETEP89) indirectly


<!-- doc_7ed5f0ce8489:p007:b017 | body_candidate | candidate_not_approved -->

facilitate orbital-resolved DFT+U calculations as the Wannier functions can be chosen to


<!-- doc_7ed5f0ce8489:p007:b018 | body_candidate | candidate_not_approved -->

only represent the desired subset of orbitals, e.g., t2g.55


<!-- doc_7ed5f0ce8489:p007:b019 | body_candidate | candidate_not_approved -->

In this paper we present a user-friendly yet general implementation of orbital-resolved


<!-- doc_7ed5f0ce8489:p007:b020 | body_candidate | candidate_not_approved -->

DFT+U that works with any kind of Hubbard projector.
The numerical values of the


<!-- doc_7ed5f0ce8489:p007:b021 | body_candidate | candidate_not_approved -->

necessary parameters are extracted from first principles using an orbital-resolved LR-cDFT


<!-- doc_7ed5f0ce8489:p007:b022 | body_candidate | candidate_not_approved -->

approach.8 We benchmark the orbital-resolved scheme by carrying out calculations of bulk


<!-- doc_7ed5f0ce8489:p007:b023 | body_candidate | candidate_not_approved -->

pyrite (FeS2), bulk pyrolusite (β-MnO2) and six Fe(II) molecular hexacomplexes of varying


<!-- doc_7ed5f0ce8489:p007:b024 | body_candidate | candidate_not_approved -->

ligand strength. For all of these strongly covalent compounds, the refined approach leads to


<!-- doc_7ed5f0ce8489:p007:b025 | body_candidate | candidate_not_approved -->

a substantial improvement in the prediction of structural and energetic properties, aligning


<!-- doc_7ed5f0ce8489:p007:b026 | body_candidate | candidate_not_approved -->

more closely with experimental observations than conventional DFT+U or even DFT+U +V .


<!-- doc_7ed5f0ce8489:p007:b027 | body_candidate | candidate_not_approved -->

7


## PDF第8页 · article


<!-- doc_7ed5f0ce8489:p008:b000 | body_candidate | candidate_not_approved -->

Moreover, we observe that the orbital-resolved U parameters are considerably smaller, by


<!-- doc_7ed5f0ce8489:p008:b001 | body_candidate | candidate_not_approved -->

up to 80%, than their corresponding shell-averaged counterparts.


<!-- doc_7ed5f0ce8489:p008:b002 | body_candidate | candidate_not_approved -->

The remainder of the paper is organized as follows. In Section 2, we describe the transition


<!-- doc_7ed5f0ce8489:p008:b003 | body_candidate | candidate_not_approved -->

from the customary, shell-averaged implementations of the DFT+U energy functional and


<!-- doc_7ed5f0ce8489:p008:b004 | body_candidate | candidate_not_approved -->

the LR-cDFT approach to their generalized, orbital-resolved forms. Subsequently, Section 3


<!-- doc_7ed5f0ce8489:p008:b005 | body_candidate | candidate_not_approved -->

briefly lists the relevant technical details of the calculations, whose results are presented and


<!-- doc_7ed5f0ce8489:p008:b006 | body_candidate | candidate_not_approved -->

discussed in Section 4. Section 5 is dedicated to the relationship between the orbital-resolved


<!-- doc_7ed5f0ce8489:p008:b007 | body_candidate | candidate_not_approved -->

(on-site) Hubbard U presented in this work and the (inter-site) V terms of Ref. 53. Finally,


<!-- doc_7ed5f0ce8489:p008:b008 | body_candidate | candidate_not_approved -->

we summarize the main conclusions in Section 6.


<!-- doc_7ed5f0ce8489:p008:b009 | body_candidate | candidate_not_approved -->

2
DFT+U: orbital-resolved Hubbard parameters


<!-- doc_7ed5f0ce8489:p008:b010 | body_candidate | candidate_not_approved -->

2.1
The energy functional


<!-- doc_7ed5f0ce8489:p008:b011 | body_candidate | candidate_not_approved -->

As this work focuses on the on-site U term of Hubbard-corrected DFT, we start from the


<!-- doc_7ed5f0ce8489:p008:b012 | body_candidate | candidate_not_approved -->

widespread shell-averaged and rotationally-invariant formulation of DFT+U by Dudarev


<!-- doc_7ed5f0ce8489:p008:b013 | body_candidate | candidate_not_approved -->

et al..9 Written in a way that allows for the simultaneous correction of multiple subshells on


<!-- doc_7ed5f0ce8489:p008:b014 | body_candidate | candidate_not_approved -->

the same atom, the energy functional reads:90


<!-- doc_7ed5f0ce8489:p008:b019 | body_candidate | hold -->

U I
nl
2 Tr

nIσ
nl (1 −nIσ
nl )

,
(1)


<!-- doc_7ed5f0ce8489:p008:b015 | body_candidate | candidate_not_approved -->

EDFT+U = EDFT + EU = EDFT +
X


<!-- doc_7ed5f0ce8489:p008:b017 | body_candidate | candidate_not_approved -->

X


<!-- doc_7ed5f0ce8489:p008:b016 | body_candidate | candidate_not_approved -->

I,σ


<!-- doc_7ed5f0ce8489:p008:b018 | body_candidate | candidate_not_approved -->

nl


<!-- doc_7ed5f0ce8489:p008:b020 | body_candidate | candidate_not_approved -->

where EDFT is the DFT total energy computed with standard (semi-)local xc functionals,


<!-- doc_7ed5f0ce8489:p008:b021 | body_candidate | candidate_not_approved -->

U I
nl is an effective on-site Hubbard parameter, and nIσ
nl is the orbital occupation matrix. The


<!-- doc_7ed5f0ce8489:p008:b022 | body_candidate | candidate_not_approved -->

summation over the principal (n) and orbital (l) quantum numbers implies that Hubbard


<!-- doc_7ed5f0ce8489:p008:b023 | body_candidate | candidate_not_approved -->

U corrections can be applied simultaneously to multiple subshells of the same atom,45,53


<!-- doc_7ed5f0ce8489:p008:b024 | body_candidate | candidate_not_approved -->

although it usually suffices to treat the valence shell alone.
For the sake of clarity, we


<!-- doc_7ed5f0ce8489:p008:b025 | body_candidate | candidate_not_approved -->

henceforth omit the index nl, assuming that the Hubbard manifolds consist of, at most, one


<!-- doc_7ed5f0ce8489:p008:b026 | body_candidate | candidate_not_approved -->

subshell per atom. The orbital occupation matrix defines how the Hubbard correction is


<!-- doc_7ed5f0ce8489:p008:b027 | body_candidate | candidate_not_approved -->

8


## PDF第9页 · article


<!-- doc_7ed5f0ce8489:p009:b000 | body_candidate | candidate_not_approved -->

applied. For a given spin σ, its elements are computed by projecting the valence KS wave


<!-- doc_7ed5f0ce8489:p009:b001 | body_candidate | candidate_not_approved -->

functions onto the Hubbard manifold of an atom I:


<!-- doc_7ed5f0ce8489:p009:b003 | body_candidate | hold -->

k,ν
f σ
k,ν⟨ψσ
k,ν| ˆP I
m′m|ψσ
k,ν⟩,
(2)


<!-- doc_7ed5f0ce8489:p009:b002 | body_candidate | candidate_not_approved -->

nIσ
mm′ =
X


<!-- doc_7ed5f0ce8489:p009:b004 | body_candidate | candidate_not_approved -->

where m and m′ are the magnetic quantum numbers of the Hubbard manifold, ν represents


<!-- doc_7ed5f0ce8489:p009:b005 | body_candidate | candidate_not_approved -->

the band labels of the KS wave functions, k indicates points in the first Brillouin zone,


<!-- doc_7ed5f0ce8489:p009:b006 | body_candidate | candidate_not_approved -->

and f σ
k,ν are occupations of the KS wave functions ψσ
k,ν. If atomic-like orbitals (φI
m) are


<!-- doc_7ed5f0ce8489:p009:b007 | body_candidate | candidate_not_approved -->

used as projector functions (vide infra), one may define ˆP I
m′m = |φI
m′⟩⟨φI
m|. Note, however,


<!-- doc_7ed5f0ce8489:p009:b008 | body_candidate | candidate_not_approved -->

that if plane-wave basis sets are used, the expression of ˆP also depends on the type of the


<!-- doc_7ed5f0ce8489:p009:b009 | body_candidate | candidate_not_approved -->

pseudopotential.52 Applying Hubbard U corrections also modifies the KS potential of the


<!-- doc_7ed5f0ce8489:p009:b010 | body_candidate | candidate_not_approved -->

target orbitals according to


<!-- doc_7ed5f0ce8489:p009:b015 | body_candidate | hold -->

2
−nIσ
mm′

|φI
m⟩⟨φI
m′|,
(3)


<!-- doc_7ed5f0ce8489:p009:b014 | body_candidate | hold -->

δmm′


<!-- doc_7ed5f0ce8489:p009:b011 | body_candidate | candidate_not_approved -->

ˆV σ
U =
X


<!-- doc_7ed5f0ce8489:p009:b012 | body_candidate | candidate_not_approved -->

I
U I X


<!-- doc_7ed5f0ce8489:p009:b013 | body_candidate | candidate_not_approved -->

mm′


<!-- doc_7ed5f0ce8489:p009:b016 | body_candidate | candidate_not_approved -->

where δmm′ is the Kronecker delta. It is evident from Eq. (3) that Hubbard U corrections


<!-- doc_7ed5f0ce8489:p009:b017 | body_candidate | candidate_not_approved -->

exert a stabilizing influence on fully occupied orbitals, reducing their KS potential by up to


<!-- doc_7ed5f0ce8489:p009:b018 | body_candidate | candidate_not_approved -->

U/2, while producing the opposite effect on empty orbitals.


<!-- doc_7ed5f0ce8489:p009:b019 | body_candidate | candidate_not_approved -->

Provided a correct normalization of the Hubbard projector functions, the eigenvalues of


<!-- doc_7ed5f0ce8489:p009:b020 | body_candidate | candidate_not_approved -->

nIσ
mm′ express the occupation of the 2l+1 orbitals with numbers between 0 (fully empty) and


<!-- doc_7ed5f0ce8489:p009:b021 | body_candidate | candidate_not_approved -->

1 (fully occupied). They are obtained by solving the eigenvalue problem8


<!-- doc_7ed5f0ce8489:p009:b022 | body_candidate | hold -->

nIσvIσ
i
= λIσ
i vIσ
i ,
(4)


<!-- doc_7ed5f0ce8489:p009:b023 | body_candidate | hold -->

where λIσ
i
and vIσ
i
are the eigenvalues and eigenvectors, respectively, and i is a dummy index


<!-- doc_7ed5f0ce8489:p009:b024 | body_candidate | candidate_not_approved -->

running from 1 to 2l + 1. This allows us to re-write the EU contribution of Eq. (1) more


<!-- doc_7ed5f0ce8489:p009:b025 | body_candidate | candidate_not_approved -->

9


## PDF第10页 · article


<!-- doc_7ed5f0ce8489:p010:b000 | body_candidate | candidate_not_approved -->

concisely in terms of these eigenvalues:


<!-- doc_7ed5f0ce8489:p010:b005 | body_candidate | candidate_not_approved -->

2l+1
X


<!-- doc_7ed5f0ce8489:p010:b003 | body_candidate | candidate_not_approved -->

U I


<!-- doc_7ed5f0ce8489:p010:b001 | body_candidate | candidate_not_approved -->

EU =
X


<!-- doc_7ed5f0ce8489:p010:b006 | body_candidate | hold -->

i
λIσ
i (1 −λIσ
i ) .
(5)


<!-- doc_7ed5f0ce8489:p010:b004 | body_candidate | candidate_not_approved -->

2


<!-- doc_7ed5f0ce8489:p010:b002 | body_candidate | candidate_not_approved -->

I,σ


<!-- doc_7ed5f0ce8489:p010:b007 | body_candidate | candidate_not_approved -->

Within this diagonal representation, Eq. (5) can be readily generalized to become an orbital-


<!-- doc_7ed5f0ce8489:p010:b008 | body_candidate | candidate_not_approved -->

resolved correction:


<!-- doc_7ed5f0ce8489:p010:b011 | body_candidate | candidate_not_approved -->

2l+1
X


<!-- doc_7ed5f0ce8489:p010:b013 | body_candidate | hold -->

U I
i
2 λIσ
i (1 −λIσ
i ) ,
(6)


<!-- doc_7ed5f0ce8489:p010:b009 | body_candidate | candidate_not_approved -->

EU =
X


<!-- doc_7ed5f0ce8489:p010:b012 | body_candidate | candidate_not_approved -->

i


<!-- doc_7ed5f0ce8489:p010:b010 | body_candidate | candidate_not_approved -->

I,σ


<!-- doc_7ed5f0ce8489:p010:b014 | body_candidate | candidate_not_approved -->

Here, U I
i is now an effective on-site Hubbard parameter specific to the ith orbital of the


<!-- doc_7ed5f0ce8489:p010:b015 | body_candidate | candidate_not_approved -->

Hubbard manifold localized on atom I.


<!-- doc_7ed5f0ce8489:p010:b016 | body_candidate | candidate_not_approved -->

Similar generalizations of the shell-averaged DFT+U functional were already postulated


<!-- doc_7ed5f0ce8489:p010:b017 | body_candidate | candidate_not_approved -->

by Pickett et al. and used by Solovyev et al., although these early works adopted DFT+U


<!-- doc_7ed5f0ce8489:p010:b018 | body_candidate | candidate_not_approved -->

energy functionals different from Dudarev et al.’s formulation.


<!-- doc_7ed5f0ce8489:p010:b019 | body_candidate | candidate_not_approved -->

In practical calculations, not every orbital requires a distinct U I
i , and it might suffice


<!-- doc_7ed5f0ce8489:p010:b020 | body_candidate | candidate_not_approved -->

to distinguish between the irreducible representations that follow from local point group


<!-- doc_7ed5f0ce8489:p010:b021 | body_candidate | candidate_not_approved -->

symmetry. For instance, considering the d shell of an octahedrally coordinated atom with


<!-- doc_7ed5f0ce8489:p010:b022 | body_candidate | candidate_not_approved -->

local Oh point group symmetry, Eq. (6) can be written as


<!-- doc_7ed5f0ce8489:p010:b025 | body_candidate | candidate_not_approved -->

U I
t2g
2


<!-- doc_7ed5f0ce8489:p010:b029 | body_candidate | candidate_not_approved -->

U I
eg
2


<!-- doc_7ed5f0ce8489:p010:b027 | body_candidate | hold -->

i∈{t2g}
λIσ
i (1 −λIσ
i ) +
X


<!-- doc_7ed5f0ce8489:p010:b026 | body_candidate | candidate_not_approved -->

X


<!-- doc_7ed5f0ce8489:p010:b030 | body_candidate | candidate_not_approved -->

X


<!-- doc_7ed5f0ce8489:p010:b023 | body_candidate | candidate_not_approved -->

EU =
X


<!-- doc_7ed5f0ce8489:p010:b031 | body_candidate | hold -->

i∈{eg}
λIσ
i (1 −λIσ
i ) ,
(7)


<!-- doc_7ed5f0ce8489:p010:b028 | body_candidate | candidate_not_approved -->

I,σ


<!-- doc_7ed5f0ce8489:p010:b024 | body_candidate | candidate_not_approved -->

I,σ


<!-- doc_7ed5f0ce8489:p010:b032 | body_candidate | candidate_not_approved -->

where U I
t2g and U I
eg are the Hubbard parameters for the t2g and eg orbitals, respectively, and


<!-- doc_7ed5f0ce8489:p010:b033 | body_candidate | candidate_not_approved -->

i ∈{t2g} means that i runs over the orbital indices of the t2g subshell, while i ∈{eg} means


<!-- doc_7ed5f0ce8489:p010:b034 | body_candidate | candidate_not_approved -->

that i runs over the orbital indices of the eg subshell. It is also possible to selectively exclude


<!-- doc_7ed5f0ce8489:p010:b035 | body_candidate | candidate_not_approved -->

specific orbitals from receiving Hubbard corrections by setting U I
i = 0.


<!-- doc_7ed5f0ce8489:p010:b036 | body_candidate | candidate_not_approved -->

The calculation of the Hubbard potential (Eq. (3)) is also performed in the diagonal


<!-- doc_7ed5f0ce8489:p010:b037 | body_candidate | candidate_not_approved -->

representation by rotating the atomic-like orbitals φI
m from the global to the local coor-


<!-- doc_7ed5f0ce8489:p010:b038 | body_candidate | candidate_not_approved -->

dinate system using the eigenvectors vIσ
i . However, after computing the orbital-resolved


<!-- doc_7ed5f0ce8489:p010:b039 | body_candidate | candidate_not_approved -->

contributions to the Hubbard potential ˆ
VU, we perform a backrotation into the non-diagonal


<!-- doc_7ed5f0ce8489:p010:b040 | body_candidate | candidate_not_approved -->

10


## PDF第11页 · article


<!-- doc_7ed5f0ce8489:p011:b000 | body_candidate | candidate_not_approved -->

representation as this allows to use existing implementations of density mixing as well as the


<!-- doc_7ed5f0ce8489:p011:b001 | body_candidate | candidate_not_approved -->

calculation of forces and stresses with no further adaption.


<!-- doc_7ed5f0ce8489:p011:b002 | body_candidate | candidate_not_approved -->

A crucial aspect for a successful application of Hubbard corrections lies in finding a


<!-- doc_7ed5f0ce8489:p011:b003 | body_candidate | candidate_not_approved -->

suitable projector function for the target manifold, as this controls the occupation eigenvalues


<!-- doc_7ed5f0ce8489:p011:b004 | body_candidate | candidate_not_approved -->

λIσ
i
(Eq. (2)) which govern the corrective Hubbard energy. The next subsection offers a


<!-- doc_7ed5f0ce8489:p011:b005 | body_candidate | candidate_not_approved -->

concise introduction to the prevailing and commonly utilized approaches.


<!-- doc_7ed5f0ce8489:p011:b006 | body_candidate | candidate_not_approved -->

2.2
Hubbard projector functions


<!-- doc_7ed5f0ce8489:p011:b007 | body_candidate | candidate_not_approved -->

There are many ways to define Hubbard projector functions within the DFT+U approach,


<!-- doc_7ed5f0ce8489:p011:b008 | body_candidate | candidate_not_approved -->

and the reader is referred to Ref. 91 and references therein for a more comprehensive


<!-- doc_7ed5f0ce8489:p011:b009 | body_candidate | candidate_not_approved -->

overview.
For electronic-structure codes employing a localized basis set, natural choices


<!-- doc_7ed5f0ce8489:p011:b010 | body_candidate | candidate_not_approved -->

for Hubbard occupations are either Mulliken or L¨owdin population matrices.92 In contrast,


<!-- doc_7ed5f0ce8489:p011:b011 | body_candidate | candidate_not_approved -->

codes based on plane-wave basis sets often use atomic orbitals as projectors,8,93 whose lo-


<!-- doc_7ed5f0ce8489:p011:b012 | body_candidate | candidate_not_approved -->

calized functions are parameterized with free-atom calculations and then stored in the pseu-


<!-- doc_7ed5f0ce8489:p011:b013 | body_candidate | candidate_not_approved -->

dopotentials. During the generation of pseudopotentials, the atomic orbitals are chosen to be


<!-- doc_7ed5f0ce8489:p011:b014 | body_candidate | candidate_not_approved -->

orthonormal to all other orbitals centered on the same atom. However, this cannot guarantee


<!-- doc_7ed5f0ce8489:p011:b015 | body_candidate | candidate_not_approved -->

orthogonality to orbitals localized on other sites during practical calculations. Hence, these


<!-- doc_7ed5f0ce8489:p011:b016 | body_candidate | candidate_not_approved -->

projector functions are referred to as nonorthogonalized atomic orbitals (NAO).54 While


<!-- doc_7ed5f0ce8489:p011:b017 | body_candidate | candidate_not_approved -->

straightforward to implement and use, NAO may display spatially extended ‘tails’, poten-


<!-- doc_7ed5f0ce8489:p011:b018 | body_candidate | candidate_not_approved -->

tially resulting in the same domain being tackled twice by Hubbard corrections if the atomic


<!-- doc_7ed5f0ce8489:p011:b019 | body_candidate | candidate_not_approved -->

orbitals of two neighboring atoms overlap.


<!-- doc_7ed5f0ce8489:p011:b020 | body_candidate | candidate_not_approved -->

Truncation spheres93 provide a means of ruling out such double counting by cutting off


<!-- doc_7ed5f0ce8489:p011:b021 | body_candidate | candidate_not_approved -->

possible tails. 1 However, the radius of these spheres represents an additional parameter that


<!-- doc_7ed5f0ce8489:p011:b022 | body_candidate | candidate_not_approved -->

affects the obtained occupation numbers.94 The value of this parameter varies depending on


<!-- doc_7ed5f0ce8489:p011:b023 | body_candidate | candidate_not_approved -->

the code utilized and may require manual adjustment (e.g., muffin-tin radius in the linearized


<!-- doc_7ed5f0ce8489:p011:b024 | body_candidate | candidate_not_approved -->

augmented plane-wave approach) or can be embedded within the pseudopotential (typical


<!-- doc_7ed5f0ce8489:p011:b025 | body_candidate | candidate_not_approved -->

1Note that this “double counting” must not be confused with the double counting term in DFT+U energy
functionals derived from the Hubbard model.


<!-- doc_7ed5f0ce8489:p011:b026 | body_candidate | candidate_not_approved -->

11


## PDF第12页 · article


<!-- doc_7ed5f0ce8489:p012:b000 | body_candidate | candidate_not_approved -->

of projector-augmented-wave (PAW) pseudopotentials).


<!-- doc_7ed5f0ce8489:p012:b001 | body_candidate | candidate_not_approved -->

An alternative, parameter-free approach to circumvent truncation involves orthogonal-


<!-- doc_7ed5f0ce8489:p012:b002 | body_candidate | candidate_not_approved -->

izing NAO across all atomic sites, e.g., using L¨owdin’s scheme,95 thus transforming them


<!-- doc_7ed5f0ce8489:p012:b003 | body_candidate | candidate_not_approved -->

into orthogonalized atomic orbitals (OAO).54,91 The resulting inter-site orthogonality clears


<!-- doc_7ed5f0ce8489:p012:b004 | body_candidate | candidate_not_approved -->

the overlap of projectors on different sites91 and even accounts for possible hybridization


<!-- doc_7ed5f0ce8489:p012:b005 | body_candidate | candidate_not_approved -->

between them, albeit to a limited extent. Several benchmark studies have shown that OAO


<!-- doc_7ed5f0ce8489:p012:b006 | body_candidate | candidate_not_approved -->

projectors consistently outperform NAO projectors with respect to structural, electronic and


<!-- doc_7ed5f0ce8489:p012:b007 | body_candidate | candidate_not_approved -->

spectral properties.45,54,69


<!-- doc_7ed5f0ce8489:p012:b008 | body_candidate | candidate_not_approved -->

Finally, Wannier functions are also viable Hubbard projector functions.29,96,97 Specifically,


<!-- doc_7ed5f0ce8489:p012:b009 | body_candidate | candidate_not_approved -->

maximally localized Wannier functions (MLWF)98,99 can separate manifolds in a system-


<!-- doc_7ed5f0ce8489:p012:b010 | body_candidate | candidate_not_approved -->

specific fashion,100 and can serve as effective Hubbard projector functions within the gen-


<!-- doc_7ed5f0ce8489:p012:b011 | body_candidate | candidate_not_approved -->

eralized DFT+U framework presented in Eq. (6). Despite the extensive use of Wannier


<!-- doc_7ed5f0ce8489:p012:b012 | body_candidate | candidate_not_approved -->

functions, their current adoption in DFT+U calculations remains limited,55,101,102 possibly


<!-- doc_7ed5f0ce8489:p012:b013 | body_candidate | candidate_not_approved -->

due to the non-trivial steps of finding an appropriate starting guess and disentangling over-


<!-- doc_7ed5f0ce8489:p012:b014 | body_candidate | candidate_not_approved -->

lapping bands during wannierization. Moreover, features relevant for practical studies such


<!-- doc_7ed5f0ce8489:p012:b015 | body_candidate | candidate_not_approved -->

as the calculation of forces and stresses are cumbersome to implement.


<!-- doc_7ed5f0ce8489:p012:b016 | body_candidate | candidate_not_approved -->

2.3
LR-cDFT to compute orbital-resolved U parameters


<!-- doc_7ed5f0ce8489:p012:b017 | body_candidate | candidate_not_approved -->

LR-cDFT is based on using the DFT+U energy functional to (heuristically) restore piecewise-


<!-- doc_7ed5f0ce8489:p012:b018 | body_candidate | candidate_not_approved -->

linearity for the Hubbard manifold in (semi-)local DFT functionals suffering from electron


<!-- doc_7ed5f0ce8489:p012:b019 | body_candidate | candidate_not_approved -->

self-interaction.8,12 An important manifestation of the latter are so-called fractional charge


<!-- doc_7ed5f0ce8489:p012:b020 | body_candidate | candidate_not_approved -->

errors (FCE), which are spurious (usually convex) deviations from linearity of EDFT with


<!-- doc_7ed5f0ce8489:p012:b021 | body_candidate | candidate_not_approved -->

respect to fractional addition or removal of charge,15 i.e.,


<!-- doc_7ed5f0ce8489:p012:b022 | body_candidate | candidate_not_approved -->

FCE = ∂2EDFT


<!-- doc_7ed5f0ce8489:p012:b023 | body_candidate | candidate_not_approved -->

∂q2
,
(8)


<!-- doc_7ed5f0ce8489:p012:b024 | body_candidate | candidate_not_approved -->

12


## PDF第13页 · article


<!-- doc_7ed5f0ce8489:p013:b000 | body_candidate | candidate_not_approved -->

where q represents the charge of the system under consideration. Inspection of Eq. (1) shows


<!-- doc_7ed5f0ce8489:p013:b001 | body_candidate | candidate_not_approved -->

that the Hubbard U correction amounts to removing a quadratic term and adding a linear


<!-- doc_7ed5f0ce8489:p013:b002 | body_candidate | candidate_not_approved -->

one, scaled by the numerical value of U. Note, however, that the curvature removed by


<!-- doc_7ed5f0ce8489:p013:b003 | body_candidate | candidate_not_approved -->

Eq. (1) is not with respect to the total charge of the system q but instead with respect to the


<!-- doc_7ed5f0ce8489:p013:b004 | body_candidate | candidate_not_approved -->

projected local occupation of the Hubbard manifold nIσ. Thus, a fundamental assumption is


<!-- doc_7ed5f0ce8489:p013:b005 | body_candidate | candidate_not_approved -->

that the electrons in this localized Hubbard manifold are the most affected by self-interaction


<!-- doc_7ed5f0ce8489:p013:b006 | body_candidate | candidate_not_approved -->

and can be dealt with separately. This interpretation makes it possible to define the value of


<!-- doc_7ed5f0ce8489:p013:b007 | body_candidate | candidate_not_approved -->

Hubbard U as the one for which the second derivative of the total energy functional becomes


<!-- doc_7ed5f0ce8489:p013:b008 | body_candidate | candidate_not_approved -->

zero with respect to changes in the occupation of the shell,8


<!-- doc_7ed5f0ce8489:p013:b009 | body_candidate | candidate_not_approved -->

U I =
∂2E
∂(ΛI)2|q ,
(9)


<!-- doc_7ed5f0ce8489:p013:b010 | body_candidate | candidate_not_approved -->

where we now use ΛI = P


<!-- doc_7ed5f0ce8489:p013:b011 | body_candidate | hold -->

σ
P2l+1
i
λIσ
i
to define the local occupation of the Hubbard manifold.


<!-- doc_7ed5f0ce8489:p013:b012 | body_candidate | candidate_not_approved -->

Because a direct control of orbital occupations is not tractable in codes that obtain them


<!-- doc_7ed5f0ce8489:p013:b013 | body_candidate | candidate_not_approved -->

as output quantities, Lagrange multipliers α are introduced to linearly shift the potential of


<!-- doc_7ed5f0ce8489:p013:b014 | body_candidate | candidate_not_approved -->

the Hubbard manifold and thus indirectly control ΛI (see Refs. 7,8,27 for the derivation).


<!-- doc_7ed5f0ce8489:p013:b015 | body_candidate | candidate_not_approved -->

Then, two response matrices are defined using finite differences:


<!-- doc_7ed5f0ce8489:p013:b016 | body_candidate | candidate_not_approved -->

(χ)IJ = ∆ΛI


<!-- doc_7ed5f0ce8489:p013:b017 | body_candidate | hold -->

∆αJ ,
(χ0)IJ = ∆ΛI
0
∆αJ ,
(10)


<!-- doc_7ed5f0ce8489:p013:b018 | body_candidate | candidate_not_approved -->

where χ represents the self-consistent, screened response of the manifold, whereas χ0 is due


<!-- doc_7ed5f0ce8489:p013:b019 | body_candidate | candidate_not_approved -->

to the non-interacting, unscreened response coming from the re-hybridization of the atomic


<!-- doc_7ed5f0ce8489:p013:b020 | body_candidate | candidate_not_approved -->

orbital projectors that results from the perturbation.
In many plane-wave codes, these


<!-- doc_7ed5f0ce8489:p013:b021 | body_candidate | candidate_not_approved -->

latter non-interacting orbital occupations ΛI
0 can be obtained from the first iteration in the


<!-- doc_7ed5f0ce8489:p013:b022 | body_candidate | candidate_not_approved -->

self-consistent cycle of the perturbative calculation. Since the response χ0 is unrelated to


<!-- doc_7ed5f0ce8489:p013:b023 | body_candidate | candidate_not_approved -->

electron self-interaction, it must be subtracted from the interacting (i.e., screened) response


<!-- doc_7ed5f0ce8489:p013:b024 | body_candidate | candidate_not_approved -->

when computing U:


<!-- doc_7ed5f0ce8489:p013:b025 | body_candidate | hold -->

U I =
 
χ−1
0
−χ−1II .
(11)


<!-- doc_7ed5f0ce8489:p013:b026 | body_candidate | candidate_not_approved -->

13


## PDF第14页 · article


<!-- doc_7ed5f0ce8489:p014:b000 | body_candidate | candidate_not_approved -->

In practice, the response functions are obtained by either applying multiple small (positive


<!-- doc_7ed5f0ce8489:p014:b001 | body_candidate | candidate_not_approved -->

and negative) perturbations to the shells of interest of a converged ground state8 (with peri-


<!-- doc_7ed5f0ce8489:p014:b002 | body_candidate | candidate_not_approved -->

odic systems requiring a supercell approach to avoid interactions between a perturbed Hub-


<!-- doc_7ed5f0ce8489:p014:b003 | body_candidate | candidate_not_approved -->

bard manifold and its periodic images) or from DFPT51,103 using the response to monochro-


<!-- doc_7ed5f0ce8489:p014:b004 | body_candidate | candidate_not_approved -->

matic perturbations in a primitive cell.


<!-- doc_7ed5f0ce8489:p014:b005 | body_candidate | candidate_not_approved -->

Orbital-resolved Hubbard U parameters can be evaluated using the formalism of Eqs. (10)


<!-- doc_7ed5f0ce8489:p014:b006 | body_candidate | candidate_not_approved -->

and (11) by adapting the definition of the total occupation of the Hubbard manifold. In


<!-- doc_7ed5f0ce8489:p014:b007 | body_candidate | candidate_not_approved -->

the most general case, every magnetic quantum orbital i of the nl subshell can acquire an


<!-- doc_7ed5f0ce8489:p014:b008 | body_candidate | candidate_not_approved -->

individual Hubbard parameter. The occupation of such a manifold is given by


<!-- doc_7ed5f0ce8489:p014:b009 | body_candidate | candidate_not_approved -->

ΛI
i =
X


<!-- doc_7ed5f0ce8489:p014:b010 | body_candidate | candidate_not_approved -->

σ
λIσ
i .
(12)


<!-- doc_7ed5f0ce8489:p014:b011 | body_candidate | candidate_not_approved -->

With this, the elements of the response matrices (Eq. (10)) can be redefined as


<!-- doc_7ed5f0ce8489:p014:b012 | body_candidate | hold -->

(χ)IJ
ij = ∆ΛI
i
∆αJ
j
,
(χ0)IJ
ij = ∆ΛI
i,0
∆αJ
j
,
(13)


<!-- doc_7ed5f0ce8489:p014:b013 | body_candidate | candidate_not_approved -->

while the expression for the orbital-resolved on-site Hubbard U parameters becomes


<!-- doc_7ed5f0ce8489:p014:b014 | body_candidate | hold -->

U I
ij =
 
χ−1
0
−χ−1II
ij .
(14)


<!-- doc_7ed5f0ce8489:p014:b015 | body_candidate | candidate_not_approved -->

The generalized formalism of Eq. (14) not only accommodates orbital-resolved on-site U


<!-- doc_7ed5f0ce8489:p014:b016 | body_candidate | candidate_not_approved -->

parameters, but allows for the determination of inter-site parameters (U IJ
ij with I ̸= J, or,


<!-- doc_7ed5f0ce8489:p014:b017 | body_candidate | candidate_not_approved -->

following the nomenclature of DFT+U +V , V IJ
ij ), as well as on-site inter-orbital parameters


<!-- doc_7ed5f0ce8489:p014:b018 | body_candidate | candidate_not_approved -->

(U II
ij for i ̸= j). Nevertheless, the primary emphasis of this study lies in investigating the


<!-- doc_7ed5f0ce8489:p014:b019 | body_candidate | candidate_not_approved -->

on-site intra-manifold parameters U II
ii ≡U I
i .


<!-- doc_7ed5f0ce8489:p014:b020 | body_candidate | candidate_not_approved -->

For the sake of illustration, let us consider a d shell of an atom exhibiting local Oh


<!-- doc_7ed5f0ce8489:p014:b021 | body_candidate | candidate_not_approved -->

symmetry.
Also, we assume that this atom be the only Hubbard atom in the system,


<!-- doc_7ed5f0ce8489:p014:b022 | body_candidate | candidate_not_approved -->

thereby enabling us to neglect inter-site responses and to drop the superscript I. Then, one


<!-- doc_7ed5f0ce8489:p014:b023 | body_candidate | candidate_not_approved -->

14


## PDF第15页 · article


<!-- doc_7ed5f0ce8489:p015:b000 | body_candidate | candidate_not_approved -->

can define an orbital-resolved Hubbard matrix of size 2 × 2 that reads


<!-- doc_7ed5f0ce8489:p015:b011 | body_candidate | candidate_not_approved -->

−1


<!-- doc_7ed5f0ce8489:p015:b018 | body_candidate | candidate_not_approved -->

−1


<!-- doc_7ed5f0ce8489:p015:b001 | body_candidate | candidate_not_approved -->




<!-- doc_7ed5f0ce8489:p015:b004 | body_candidate | candidate_not_approved -->




<!-- doc_7ed5f0ce8489:p015:b006 | body_candidate | candidate_not_approved -->




<!-- doc_7ed5f0ce8489:p015:b009 | body_candidate | candidate_not_approved -->




<!-- doc_7ed5f0ce8489:p015:b013 | body_candidate | candidate_not_approved -->




<!-- doc_7ed5f0ce8489:p015:b016 | body_candidate | candidate_not_approved -->




<!-- doc_7ed5f0ce8489:p015:b002 | body_candidate | hold -->




Ut2g,t2g
Ueg,t2g


<!-- doc_7ed5f0ce8489:p015:b007 | body_candidate | hold -->




(χ0)t2g,t2g
(χ0)eg,t2g


<!-- doc_7ed5f0ce8489:p015:b014 | body_candidate | hold -->




(χ)t2g,t2g
(χ)eg,t2g


<!-- doc_7ed5f0ce8489:p015:b005 | body_candidate | candidate_not_approved -->



=


<!-- doc_7ed5f0ce8489:p015:b010 | body_candidate | candidate_not_approved -->






<!-- doc_7ed5f0ce8489:p015:b017 | body_candidate | candidate_not_approved -->






<!-- doc_7ed5f0ce8489:p015:b012 | body_candidate | candidate_not_approved -->

−


<!-- doc_7ed5f0ce8489:p015:b019 | body_candidate | candidate_not_approved -->

,
(15)


<!-- doc_7ed5f0ce8489:p015:b003 | body_candidate | candidate_not_approved -->

Ut2g,eg
Ueg,eg


<!-- doc_7ed5f0ce8489:p015:b008 | body_candidate | candidate_not_approved -->

(χ0)t2g,eg
(χ0)eg,eg


<!-- doc_7ed5f0ce8489:p015:b015 | body_candidate | candidate_not_approved -->

(χ)t2g,eg
(χ)eg,eg


<!-- doc_7ed5f0ce8489:p015:b020 | body_candidate | candidate_not_approved -->

where the indices represent the response in occupations of manifold a to perturbation of


<!-- doc_7ed5f0ce8489:p015:b022 | body_candidate | candidate_not_approved -->

∆αb , for instance (χ)eg,t2g =
∆Λeg
∆αt2g . Pickett et al. showed that the orbital-


<!-- doc_7ed5f0ce8489:p015:b021 | body_candidate | candidate_not_approved -->

manifold b, (χ)a,b = ∆Λa


<!-- doc_7ed5f0ce8489:p015:b023 | body_candidate | candidate_not_approved -->

resolved matrix elements of Eq. (15) are related to the shell-averaged Hubbard parameter U


<!-- doc_7ed5f0ce8489:p015:b024 | body_candidate | candidate_not_approved -->

through a sum rule.27 A slightly adapted form of this rule that accounts for the role of the


<!-- doc_7ed5f0ce8489:p015:b025 | body_candidate | candidate_not_approved -->

non-interacting response reads2


<!-- doc_7ed5f0ce8489:p015:b032 | body_candidate | candidate_not_approved -->

−1


<!-- doc_7ed5f0ce8489:p015:b039 | body_candidate | candidate_not_approved -->

−1


<!-- doc_7ed5f0ce8489:p015:b030 | body_candidate | candidate_not_approved -->




<!-- doc_7ed5f0ce8489:p015:b034 | body_candidate | candidate_not_approved -->




<!-- doc_7ed5f0ce8489:p015:b037 | body_candidate | candidate_not_approved -->




<!-- doc_7ed5f0ce8489:p015:b027 | body_candidate | candidate_not_approved -->




<!-- doc_7ed5f0ce8489:p015:b028 | body_candidate | candidate_not_approved -->


X


<!-- doc_7ed5f0ce8489:p015:b035 | body_candidate | candidate_not_approved -->


X


<!-- doc_7ed5f0ce8489:p015:b033 | body_candidate | candidate_not_approved -->

−


<!-- doc_7ed5f0ce8489:p015:b029 | body_candidate | candidate_not_approved -->

a,b=t2g,eg
(χ0)a,b


<!-- doc_7ed5f0ce8489:p015:b036 | body_candidate | candidate_not_approved -->

a,b=t2g,eg
(χ)a,b


<!-- doc_7ed5f0ce8489:p015:b040 | body_candidate | candidate_not_approved -->

.
(16)


<!-- doc_7ed5f0ce8489:p015:b026 | body_candidate | candidate_not_approved -->

U
=


<!-- doc_7ed5f0ce8489:p015:b031 | body_candidate | candidate_not_approved -->




<!-- doc_7ed5f0ce8489:p015:b038 | body_candidate | candidate_not_approved -->




<!-- doc_7ed5f0ce8489:p015:b041 | body_candidate | candidate_not_approved -->

The lesson to learn from Eq. (16) lies in the off-diagonal values of χ, whose physical


<!-- doc_7ed5f0ce8489:p015:b042 | body_candidate | candidate_not_approved -->

implication consists in intra-shell screening (in this example eg ↔t2g). Since the sign of


<!-- doc_7ed5f0ce8489:p015:b043 | body_candidate | candidate_not_approved -->

these off-diagonal values is normally opposite to that of the diagonal ones 3, they diminish


<!-- doc_7ed5f0ce8489:p015:b044 | body_candidate | candidate_not_approved -->

the contribution of the term P


<!-- doc_7ed5f0ce8489:p015:b045 | body_candidate | candidate_not_approved -->

ab(χ)a,b, which may substantially increase U values upon


<!-- doc_7ed5f0ce8489:p015:b046 | body_candidate | candidate_not_approved -->

computation of the inverse. Note that χ0 is not affected by this, because the off-diagonal


<!-- doc_7ed5f0ce8489:p015:b047 | body_candidate | candidate_not_approved -->

elements of the unscreened response are zero by definition (except for numerical noise). In


<!-- doc_7ed5f0ce8489:p015:b048 | body_candidate | candidate_not_approved -->

the extreme scenario where perturbations are exclusively screened within the same shell, the


<!-- doc_7ed5f0ce8489:p015:b049 | body_candidate | candidate_not_approved -->

sum over the off-diagonal elements equals the trace of χ, causing det(χ) to approach zero,


<!-- doc_7ed5f0ce8489:p015:b050 | body_candidate | candidate_not_approved -->

leading to U →∞. Consequently, if the current definition of the response matrices is used


<!-- doc_7ed5f0ce8489:p015:b051 | body_candidate | candidate_not_approved -->

to compute orbital-resolved U parameters, the determinant required for the full inversion


<!-- doc_7ed5f0ce8489:p015:b052 | body_candidate | candidate_not_approved -->

2Pickett et al. define the d shell-averaged Hubbard parameter (in their
notation) as Udd
=
hP


<!-- doc_7ed5f0ce8489:p015:b053 | body_candidate | candidate_not_approved -->

a,b=t2g,eg(χ)a,b
i−1
, whereas in this work we use the definition of Eq. (16) due to the non-interacting


<!-- doc_7ed5f0ce8489:p015:b054 | body_candidate | candidate_not_approved -->

(bare) response.
3This results from a physical necessity: if a perturbation to the potential of a manifold a causes the
occupation of a to increase, the electrons must be borrowed from another manifold, whose orbital occupation
will naturally decrease, since the global charge is kept constant in LR-cDFT.


<!-- doc_7ed5f0ce8489:p015:b055 | body_candidate | candidate_not_approved -->

15


## PDF第16页 · article


<!-- doc_7ed5f0ce8489:p016:b000 | body_candidate | candidate_not_approved -->

of χ inadvertently reintroduces the shell-averaging of the response. This is evident in the


<!-- doc_7ed5f0ce8489:p016:b001 | body_candidate | candidate_not_approved -->

findings of the aforementioned study by Pickett et al., where the computed Ut2g (≡Ut2g,t2g)


<!-- doc_7ed5f0ce8489:p016:b002 | body_candidate | candidate_not_approved -->

displayed only minimal differences compared to Ueg (≡Ueg,eg) and the shell-averaged U.27


<!-- doc_7ed5f0ce8489:p016:b003 | body_candidate | candidate_not_approved -->

In order to derive on-site U parameters that explicitly incorporate intra-shell screening


<!-- doc_7ed5f0ce8489:p016:b004 | body_candidate | candidate_not_approved -->

effects, it is necessary to set the off-diagonal matrix elements of χ and χ0 to zero before


<!-- doc_7ed5f0ce8489:p016:b005 | body_candidate | candidate_not_approved -->

computing their inverses.
This scheme was employed by Linscott et al., who refer to it


<!-- doc_7ed5f0ce8489:p016:b006 | body_candidate | candidate_not_approved -->

as pointwise (“1 × 1”) inversion, in order to compute screened and spin-resolved Hubbard


<!-- doc_7ed5f0ce8489:p016:b007 | body_candidate | candidate_not_approved -->

parameters for metal aquo complexes.50 Solovyev et al. also applied this strategy, albeit


<!-- doc_7ed5f0ce8489:p016:b008 | body_candidate | candidate_not_approved -->

implicitly, to obtain screened U parameters specific to t2g in perovskites.79 Although the


<!-- doc_7ed5f0ce8489:p016:b009 | body_candidate | candidate_not_approved -->

removal of off-diagonal elements seems a drastic approximation, it allows for a more tailored


<!-- doc_7ed5f0ce8489:p016:b010 | body_candidate | candidate_not_approved -->

definition of Hubbard manifolds compared to the conventional DFT+U approach. The latter


<!-- doc_7ed5f0ce8489:p016:b011 | body_candidate | candidate_not_approved -->

assumes (without proof) that ligand orbitals account for the majority of screening while the


<!-- doc_7ed5f0ce8489:p016:b012 | body_candidate | candidate_not_approved -->

role of intra-shell interactions is neglected. In fact, several cRPA studies suggest that the


<!-- doc_7ed5f0ce8489:p016:b013 | body_candidate | candidate_not_approved -->

opposite is true, showing that intra-shell screening can be as significant, or even more so, as


<!-- doc_7ed5f0ce8489:p016:b014 | body_candidate | candidate_not_approved -->

inter-shell screening.86,87 An important caveat to the LR-cDFT approach that also affects


<!-- doc_7ed5f0ce8489:p016:b015 | body_candidate | candidate_not_approved -->

the orbital-resolved form presented here is that unphysical U values may result when it is


<!-- doc_7ed5f0ce8489:p016:b016 | body_candidate | candidate_not_approved -->

applied to fully occupied manifolds. This is a well-known limitation104,105 that follows from


<!-- doc_7ed5f0ce8489:p016:b017 | body_candidate | candidate_not_approved -->

the fact that the response of a deep-lying state to a relatively small perturbation (≈0.05 eV)


<!-- doc_7ed5f0ce8489:p016:b018 | body_candidate | candidate_not_approved -->

is often on the same order of magnitude as the numerical noise, leading to instabilities during


<!-- doc_7ed5f0ce8489:p016:b019 | body_candidate | candidate_not_approved -->

the inversion of the response matrices.


<!-- doc_7ed5f0ce8489:p016:b020 | body_candidate | candidate_not_approved -->

3
Computational details


<!-- doc_7ed5f0ce8489:p016:b021 | body_candidate | candidate_not_approved -->

All calculations are carried out using the Quantum ESPRESSO distribution.106–108 We


<!-- doc_7ed5f0ce8489:p016:b022 | body_candidate | candidate_not_approved -->

have incorporated the capability to utilize and determine orbital-resolved Hubbard U pa-


<!-- doc_7ed5f0ce8489:p016:b023 | body_candidate | candidate_not_approved -->

rameters with the pw.x code and will make this accessible in a future release.
Struc-


<!-- doc_7ed5f0ce8489:p016:b024 | body_candidate | candidate_not_approved -->

ture and isosurface plots for pyrite (FeS2) and pyrolusite (β-MnO2) are generated using


<!-- doc_7ed5f0ce8489:p016:b025 | body_candidate | candidate_not_approved -->

16


## PDF第17页 · article


<!-- doc_7ed5f0ce8489:p017:b000 | body_candidate | candidate_not_approved -->

VESTA.109 Unless stated otherwise, all systems are structurally optimized using the Broyden-


<!-- doc_7ed5f0ce8489:p017:b001 | body_candidate | candidate_not_approved -->

Fletcher-Goldfarb-Shanno (BFGS) algorithm110 with convergence thresholds of 10−4 Ry,


<!-- doc_7ed5f0ce8489:p017:b002 | body_candidate | candidate_not_approved -->

10−3 Ry/Bohr, and 0.5 kbar for the total energy, forces, and pressure, respectively.
KS


<!-- doc_7ed5f0ce8489:p017:b003 | body_candidate | candidate_not_approved -->

wavefunctions (charge density) are expanded in plane waves up to a kinetic-energy cutoff


<!-- doc_7ed5f0ce8489:p017:b004 | body_candidate | candidate_not_approved -->

of 90 Ry (1080 Ry) using PBE111 pseudopotentials for pyrite and the Fe(II) molecular com-


<!-- doc_7ed5f0ce8489:p017:b005 | body_candidate | candidate_not_approved -->

plexes, and PBEsol pseudopotentials for β-MnO2 4 taken from the SSSP Precision library


<!-- doc_7ed5f0ce8489:p017:b006 | body_candidate | candidate_not_approved -->

v. 1.1.2.115,116 The projected density of states (PDOS) is obtained using a Gaussian smear-


<!-- doc_7ed5f0ce8489:p017:b007 | body_candidate | candidate_not_approved -->

ing with a broadening parameter of 0.02 Ry and employing the diag basis feature of the


<!-- doc_7ed5f0ce8489:p017:b008 | body_candidate | candidate_not_approved -->

projwfc.x code, which projects the wavefunctions onto the eigenstates of the occupation


<!-- doc_7ed5f0ce8489:p017:b009 | body_candidate | candidate_not_approved -->

matrix rather than using unrotated atomic orbital projectors.54 This allows for a clear dis-


<!-- doc_7ed5f0ce8489:p017:b010 | body_candidate | candidate_not_approved -->

tinction between tg/t2g and eg states, regardless of the orientation of the global coordinate


<!-- doc_7ed5f0ce8489:p017:b011 | body_candidate | candidate_not_approved -->

system. Fe(II) molecular complexes are simulated at a fixed +2 charge state in cubic boxes


<!-- doc_7ed5f0ce8489:p017:b012 | body_candidate | candidate_not_approved -->

with an edge length of 15 ˚A and using only the Γ point to sample the Brillouin zone. The


<!-- doc_7ed5f0ce8489:p017:b013 | body_candidate | candidate_not_approved -->

total magnetization of the molecular complexes is always fixed to either 4.0 µB or 0.0 µB in


<!-- doc_7ed5f0ce8489:p017:b014 | body_candidate | candidate_not_approved -->

order to compute high-spin (HS) and low-spin (LS) configurations, respectively. The start-


<!-- doc_7ed5f0ce8489:p017:b015 | body_candidate | candidate_not_approved -->

ing geometries of the Fe(II) molecular complexes are taken from the SI of Ref. 76, whereas


<!-- doc_7ed5f0ce8489:p017:b016 | body_candidate | candidate_not_approved -->

experimental structures are chosen as a starting points for FeS2 and β-MnO2. The Brillouin


<!-- doc_7ed5f0ce8489:p017:b017 | body_candidate | candidate_not_approved -->

zones of FeS2 and β-MnO2 are sampled with uniform Γ-centered Monkhorst-Pack meshes of


<!-- doc_7ed5f0ce8489:p017:b018 | body_candidate | candidate_not_approved -->

sizes 9 × 9 × 9 and 4 × 4 × 6, respectively.


<!-- doc_7ed5f0ce8489:p017:b019 | body_candidate | candidate_not_approved -->

We use L¨owdin-orthogonalized atomic orbitals as Hubbard projectors (OAO)91,95 for all


<!-- doc_7ed5f0ce8489:p017:b020 | body_candidate | candidate_not_approved -->

DFT+U calculations including those with orbital-resolved U parameters.
Shell-averaged


<!-- doc_7ed5f0ce8489:p017:b021 | body_candidate | candidate_not_approved -->

Hubbard parameters are evaluated using the DFPT implementation51,52 of the HP code


<!-- doc_7ed5f0ce8489:p017:b022 | body_candidate | candidate_not_approved -->

(hp.x)67 included in Quantum ESPRESSO , employing q point meshes of size 2 × 2 × 2


<!-- doc_7ed5f0ce8489:p017:b023 | body_candidate | candidate_not_approved -->

for FeS2 and β-MnO2, and 1 × 1 × 1 for the Fe(II) molecular complexes, respectively. We


<!-- doc_7ed5f0ce8489:p017:b024 | body_candidate | candidate_not_approved -->

compute orbital-resolved U parameters according to the LR-cDFT approach described in


<!-- doc_7ed5f0ce8489:p017:b025 | body_candidate | candidate_not_approved -->

4We
used
Fe.pbe-spn-kjpaw psl.0.2.1.UPF,112
s pbe v1.4.uspp.F.UPF,113


<!-- doc_7ed5f0ce8489:p017:b026 | body_candidate | candidate_not_approved -->

O.pbe-n-kjpaw psl.0.1.UPF,112 H.pbe-rrkjus psl.1.0.0.UPF,114 P.pbe-n-rrkjus psl.1.0.0.UPF,114


<!-- doc_7ed5f0ce8489:p017:b027 | body_candidate | candidate_not_approved -->

C.pbe-n-kjpaw psl.1.0.0.UPF,114
N.pbe-n-radius 5.UPF
(THEOS
pseudo)
and
mn pbesol v1.5.uspp.F.UPF113 and O.pbesol-n-kjpaw psl.0.1.UPF112 for β-MnO2.


<!-- doc_7ed5f0ce8489:p017:b028 | body_candidate | candidate_not_approved -->

17


## PDF第18页 · article


<!-- doc_7ed5f0ce8489:p018:b000 | body_candidate | candidate_not_approved -->

Section 2 by applying perturbations of α = [−0.05, 0.05] eV to the manifold of interest


<!-- doc_7ed5f0ce8489:p018:b001 | body_candidate | candidate_not_approved -->

and recording the non-interacting and interacting responses of the orbital occupations. To


<!-- doc_7ed5f0ce8489:p018:b002 | body_candidate | candidate_not_approved -->

avoid interactions of perturbations with their periodic images, the calculations of FeS2 and


<!-- doc_7ed5f0ce8489:p018:b003 | body_candidate | candidate_not_approved -->

β-MnO2 are conducted in a 2 × 2 × 2 supercell containing 96 atoms. We emphasize that


<!-- doc_7ed5f0ce8489:p018:b004 | body_candidate | candidate_not_approved -->

DFPT and LR-cDFT are equivalent by construction, and therefore yield the same Hubbard


<!-- doc_7ed5f0ce8489:p018:b005 | body_candidate | candidate_not_approved -->

parameters when applied to identical systems.51 As the orbital response depends on the


<!-- doc_7ed5f0ce8489:p018:b006 | body_candidate | candidate_not_approved -->

system’s electronic structure, calculated Hubbard parameters may vary significantly when


<!-- doc_7ed5f0ce8489:p018:b007 | body_candidate | candidate_not_approved -->

transitioning from a PBE/PBEsol ground state to a PBE/PBEsol+U one. Therefore, to


<!-- doc_7ed5f0ce8489:p018:b008 | body_candidate | candidate_not_approved -->

achieve self-consistency of the computed U values, we employ an iterative procedure that


<!-- doc_7ed5f0ce8489:p018:b009 | body_candidate | candidate_not_approved -->

consists of structural optimizations and subsequent perturbative calculations.30,52,117 This


<!-- doc_7ed5f0ce8489:p018:b010 | body_candidate | candidate_not_approved -->

procedure is repeated until the difference between the input and output parameters falls


<!-- doc_7ed5f0ce8489:p018:b011 | body_candidate | candidate_not_approved -->

below the predefined threshold of ∼0.1 eV. The resulting Hubbard parameters are reported


<!-- doc_7ed5f0ce8489:p018:b012 | body_candidate | candidate_not_approved -->

in Section 4.


<!-- doc_7ed5f0ce8489:p018:b013 | body_candidate | candidate_not_approved -->

4
Results and discussion


<!-- doc_7ed5f0ce8489:p018:b014 | body_candidate | candidate_not_approved -->

4.1
Pyrite (FeS2)


<!-- doc_7ed5f0ce8489:p018:b015 | body_candidate | candidate_not_approved -->

4.1.1
Challenging theoretical description


<!-- doc_7ed5f0ce8489:p018:b016 | body_candidate | candidate_not_approved -->

Under normal conditions, pyrite is the stable polymorph of FeS2 and crystallizes in the cubic


<!-- doc_7ed5f0ce8489:p018:b017 | body_candidate | candidate_not_approved -->

space group Pa¯3 with an experimental lattice parameter a = 5.418 ˚A.118 The crystal struc-


<!-- doc_7ed5f0ce8489:p018:b018 | body_candidate | candidate_not_approved -->

ture, shown in Figure 1, consists of S2 dimers octahedrally coordinating Fe2+ ions, which


<!-- doc_7ed5f0ce8489:p018:b019 | body_candidate | candidate_not_approved -->

form a fcc sublattice.119 At 0 K, the compound is diamagnetic (S = 0) due to the preferred


<!-- doc_7ed5f0ce8489:p018:b020 | body_candidate | candidate_not_approved -->

LS configuration of the Fe2+ ions. Pyrite’s natural abundance, optical band gap of ∼0.95 eV,


<!-- doc_7ed5f0ce8489:p018:b021 | body_candidate | candidate_not_approved -->

and large optical absorption coefficient make it an appealing material for photovoltaic appli-


<!-- doc_7ed5f0ce8489:p018:b022 | body_candidate | candidate_not_approved -->

cations. Nevertheless, despite theoretical predictions suggesting an open circuit voltage of


<!-- doc_7ed5f0ce8489:p018:b023 | body_candidate | candidate_not_approved -->

∼0.71 V based on the Shockley-Queisser equations, experimental results have consistently


<!-- doc_7ed5f0ce8489:p018:b024 | body_candidate | candidate_not_approved -->

18


## PDF第19页 · article


<!-- doc_7ed5f0ce8489:p019:b000 | caption_candidate | candidate_not_approved -->

Figure 1: The experimental crystal structure of pyrite (FeS2). Fe (brown) is octrahedrally
coordinated by S (yellow), which also forms characteristic S–S dimers. The octahedra are
slightly distorted and display angles different from 90◦.


<!-- doc_7ed5f0ce8489:p019:b001 | body_candidate | candidate_not_approved -->

fallen short, typically measuring values around 0.2 V.120 This discrepancy is among several


<!-- doc_7ed5f0ce8489:p019:b002 | body_candidate | candidate_not_approved -->

reasons motivating an accurate quantum-mechanical description of pyrite’s ground state.


<!-- doc_7ed5f0ce8489:p019:b003 | body_candidate | candidate_not_approved -->

In early DFT studies, the LDA functional demonstrated exceptional accuracy in predict-


<!-- doc_7ed5f0ce8489:p019:b004 | body_candidate | candidate_not_approved -->

ing the equilibrium volume, band gap, and relative energy levels of the S-3p bands compared


<!-- doc_7ed5f0ce8489:p019:b005 | body_candidate | candidate_not_approved -->

to the valence band maximum (VBM).119,121 PBE111 and AM05122 provide a qualitatively


<!-- doc_7ed5f0ce8489:p019:b006 | body_candidate | candidate_not_approved -->

similar picture but underestimate the band gap by about 0.5 eV and 0.75 eV, respectively.120


<!-- doc_7ed5f0ce8489:p019:b007 | body_candidate | candidate_not_approved -->

At first glance, the dominant eg contributions in the conduction band (Figure 2) indicate


<!-- doc_7ed5f0ce8489:p019:b008 | body_candidate | candidate_not_approved -->

Mott-Hubbard insulation. However, a more detailed analysis of the electronic band struc-


<!-- doc_7ed5f0ce8489:p019:b009 | body_candidate | candidate_not_approved -->

ture (Figure 3) reveals that the conduction band minimum (CBM), located at the Γ point,


<!-- doc_7ed5f0ce8489:p019:b010 | body_candidate | candidate_not_approved -->

is composed of a d-p σ* hybrid orbital with dominant S-3pz contributions. This observation


<!-- doc_7ed5f0ce8489:p019:b011 | body_candidate | candidate_not_approved -->

holds the key to understanding why numerous electronic structure methods, including more


<!-- doc_7ed5f0ce8489:p019:b012 | body_candidate | candidate_not_approved -->

advanced approaches, face challenges in improving the prediction of the band gap beyond


<!-- doc_7ed5f0ce8489:p019:b013 | body_candidate | candidate_not_approved -->

the capabilities of PBE. For instance, when employing G0W0, the small PBE band gap di-


<!-- doc_7ed5f0ce8489:p019:b014 | body_candidate | candidate_not_approved -->

minishes further.124 In contrast, hybrid functionals such as PBE0,125 HSE06,126 DSH,127 and


<!-- doc_7ed5f0ce8489:p019:b015 | body_candidate | candidate_not_approved -->

M06128 overestimate its value by more than 1 eV.129 Previous PBE+U studies focused on


<!-- doc_7ed5f0ce8489:p019:b016 | body_candidate | candidate_not_approved -->

correcting the Fe-d shell using shell-averaged Hubbard parameters. For example, Sun et al.


<!-- doc_7ed5f0ce8489:p019:b017 | body_candidate | candidate_not_approved -->

5The point group symmetry of Fe in pyrite is Th rather than Oh; thus, the triply degenerate irreducible
representation is correctly named tg instead of t2g.123


<!-- doc_7ed5f0ce8489:p019:b018 | body_candidate | candidate_not_approved -->

19


## PDF第20页 · article


<!-- doc_7ed5f0ce8489:p020:b008 | table_candidate | hold -->

Fe-tg
Fe-eg
S-(s+p)


<!-- doc_7ed5f0ce8489:p020:b006 | body_candidate | candidate_not_approved -->

25


<!-- doc_7ed5f0ce8489:p020:b007 | body_candidate | hold -->

PDOS (states/eV/cell)


<!-- doc_7ed5f0ce8489:p020:b005 | body_candidate | candidate_not_approved -->

20


<!-- doc_7ed5f0ce8489:p020:b004 | body_candidate | candidate_not_approved -->

15


<!-- doc_7ed5f0ce8489:p020:b003 | body_candidate | candidate_not_approved -->

10


<!-- doc_7ed5f0ce8489:p020:b002 | body_candidate | candidate_not_approved -->

5


<!-- doc_7ed5f0ce8489:p020:b001 | body_candidate | candidate_not_approved -->

0


<!-- doc_7ed5f0ce8489:p020:b000 | body_candidate | hold -->

-5
-4
-3
-2
-1
0
1
2
3
E
EVBM (eV)


<!-- doc_7ed5f0ce8489:p020:b009 | caption_candidate | candidate_not_approved -->

Figure 2: Stacked projected density of states (PDOS) of the nonmagnetic PBE ground-state
of pyrite FeS2. The small tg contributions5 in the conduction band and the eg contributions
close to the VBM are likely projection artifacts resulting from the slightly canted geometry
of the FeS6 octahedra.


<!-- doc_7ed5f0ce8489:p020:b010 | body_candidate | candidate_not_approved -->

applied U = 2.0 eV (with PAW projectors),120 whereas Schena et al. used a combination


<!-- doc_7ed5f0ce8489:p020:b011 | body_candidate | candidate_not_approved -->

of U = 3.0 eV with J = 1.0 eV (Muffin-Tin sphere projectors).124 Notably, no set of ab


<!-- doc_7ed5f0ce8489:p020:b012 | body_candidate | candidate_not_approved -->

initio computed Hubbard parameters has been published for this material to date, to the


<!-- doc_7ed5f0ce8489:p020:b013 | body_candidate | candidate_not_approved -->

best of our knowledge. The rationale behind the use of empirical parameters likely lies in


<!-- doc_7ed5f0ce8489:p020:b014 | body_candidate | candidate_not_approved -->

a pronounced influence of shell-averaged U corrections on the equilibrium properties, as we


<!-- doc_7ed5f0ce8489:p020:b015 | body_candidate | candidate_not_approved -->

demonstrate hereinafter.


<!-- doc_7ed5f0ce8489:p020:b016 | body_candidate | candidate_not_approved -->

4.1.2
Double impact of shell-averaged U corrections


<!-- doc_7ed5f0ce8489:p020:b017 | body_candidate | candidate_not_approved -->

We perform PBE+U calculations incorporating empirical on-site Hubbard U corrections


<!-- doc_7ed5f0ce8489:p020:b018 | body_candidate | candidate_not_approved -->

ranging from 1.0 to 5.0 eV and analyze their impact on the estimated band gap and on


<!-- doc_7ed5f0ce8489:p020:b019 | body_candidate | candidate_not_approved -->

the crystal structure.
To differentiate between a band gap broadening caused by struc-


<!-- doc_7ed5f0ce8489:p020:b020 | body_candidate | candidate_not_approved -->

tural changes and one resulting directly from the influence of U on the electronic structure,


<!-- doc_7ed5f0ce8489:p020:b021 | body_candidate | candidate_not_approved -->

we perform the calculations under three different constrained conditions. Initially, we re-


<!-- doc_7ed5f0ce8489:p020:b022 | body_candidate | candidate_not_approved -->

tain the PBE ionic structure, keeping the cell vectors and ionic positions fixed (setup 1).


<!-- doc_7ed5f0ce8489:p020:b023 | body_candidate | candidate_not_approved -->

Subsequently, we perform another set of calculations with ionic position relaxations while


<!-- doc_7ed5f0ce8489:p020:b024 | body_candidate | candidate_not_approved -->

maintaining a constant cell volume (setup 2). Lastly, we conduct full optimization, allow-


<!-- doc_7ed5f0ce8489:p020:b025 | body_candidate | candidate_not_approved -->

20


## PDF第21页 · article


<!-- doc_7ed5f0ce8489:p021:b000 | caption_candidate | candidate_not_approved -->

Figure 3: (Fat-)Band structure of pyrite computed using the PBE functional. The coloring
indicates the most dominant contribution of the manifolds to the individual bands. The
uppermost valence bands are predominantly Fe-tg, whereas the conduction bands display a
strong S-3pz character at Γ but Fe-eg character elsewhere. Thus, the band gap of pyrite is
not a d-d transition, but a d-p one.


<!-- doc_7ed5f0ce8489:p021:b001 | body_candidate | candidate_not_approved -->

ing for simultaneous adjustments of both ionic positions and cell vectors (setup 3). While


<!-- doc_7ed5f0ce8489:p021:b002 | body_candidate | candidate_not_approved -->

band gaps are fundamentally outside the realm of DFT, DFT+U should improve upon the


<!-- doc_7ed5f0ce8489:p021:b003 | body_candidate | candidate_not_approved -->

performance of the uncorrected functional as long as the compound’s frontier states are well-


<!-- doc_7ed5f0ce8489:p021:b004 | body_candidate | candidate_not_approved -->

represented by the Hubbard manifold.45,57 For this case, one can argue that the Hubbard U


<!-- doc_7ed5f0ce8489:p021:b005 | body_candidate | candidate_not_approved -->

corrections (locally) act in the spirit of a Koopmans-compliant functional.17


<!-- doc_7ed5f0ce8489:p021:b006 | caption_candidate | candidate_not_approved -->

Figure 4 illustrates that even when no ionic relaxation is considered (setup 1), the band


<!-- doc_7ed5f0ce8489:p021:b007 | body_candidate | candidate_not_approved -->

gap slowly but steadily expands with increasing U values. The shifts in band eigenvalues


<!-- doc_7ed5f0ce8489:p021:b008 | body_candidate | candidate_not_approved -->

indicate that this expansion primarily stems from a downshift of the tg orbitals’ KS potential


<!-- doc_7ed5f0ce8489:p021:b009 | body_candidate | candidate_not_approved -->

in the valence region (see Table SI 1). On the other hand, the CBM remains largely unaffected


<!-- doc_7ed5f0ce8489:p021:b010 | body_candidate | candidate_not_approved -->

by the Hubbard correction with the corresponding eigenvalues showing minimal changes.


<!-- doc_7ed5f0ce8489:p021:b011 | body_candidate | candidate_not_approved -->

Consistent with previous studies, we find that the experimental band gap is accurately


<!-- doc_7ed5f0ce8489:p021:b012 | body_candidate | candidate_not_approved -->

reproduced at U ≈2.0 eV, but is overestimated by approximately 53% at U = 5.0 eV. This


<!-- doc_7ed5f0ce8489:p021:b013 | body_candidate | candidate_not_approved -->

overestimation of the band gap at such moderate values of U is surprising since the CBM,


<!-- doc_7ed5f0ce8489:p021:b014 | body_candidate | candidate_not_approved -->

consisting of S-3pz states, is not included in the Hubbard manifold, and its local deviation


<!-- doc_7ed5f0ce8489:p021:b015 | body_candidate | candidate_not_approved -->

from PWL remains uncorrected. Upon relaxing the ionic positions while keeping the cell


<!-- doc_7ed5f0ce8489:p021:b016 | body_candidate | candidate_not_approved -->

volume constant (setup 2), the band gap shows a more sensitive response to higher values


<!-- doc_7ed5f0ce8489:p021:b017 | body_candidate | candidate_not_approved -->

21


## PDF第22页 · article


<!-- doc_7ed5f0ce8489:p022:b005 | body_candidate | hold -->

(a)
setup 3
setup 2
setup 1
Expt.


<!-- doc_7ed5f0ce8489:p022:b003 | body_candidate | candidate_not_approved -->

2.0


<!-- doc_7ed5f0ce8489:p022:b004 | body_candidate | hold -->

band gap (eV)


<!-- doc_7ed5f0ce8489:p022:b002 | body_candidate | candidate_not_approved -->

1.5


<!-- doc_7ed5f0ce8489:p022:b001 | body_candidate | candidate_not_approved -->

1.0


<!-- doc_7ed5f0ce8489:p022:b000 | body_candidate | candidate_not_approved -->

0.5


<!-- doc_7ed5f0ce8489:p022:b013 | body_candidate | candidate_not_approved -->

(b)


<!-- doc_7ed5f0ce8489:p022:b011 | body_candidate | candidate_not_approved -->

2.18


<!-- doc_7ed5f0ce8489:p022:b010 | body_candidate | candidate_not_approved -->

2.16


<!-- doc_7ed5f0ce8489:p022:b012 | body_candidate | hold -->

dS
S (Å)


<!-- doc_7ed5f0ce8489:p022:b009 | body_candidate | candidate_not_approved -->

2.14


<!-- doc_7ed5f0ce8489:p022:b017 | table_candidate | hold -->

5.6


<!-- doc_7ed5f0ce8489:p022:b018 | table_candidate | hold -->

a (Å)


<!-- doc_7ed5f0ce8489:p022:b008 | body_candidate | candidate_not_approved -->

2.12


<!-- doc_7ed5f0ce8489:p022:b016 | table_candidate | hold -->

5.5


<!-- doc_7ed5f0ce8489:p022:b015 | table_candidate | hold -->

5.4


<!-- doc_7ed5f0ce8489:p022:b007 | body_candidate | candidate_not_approved -->

2.10


<!-- doc_7ed5f0ce8489:p022:b014 | table_candidate | hold -->

1
3
5


<!-- doc_7ed5f0ce8489:p022:b006 | table_candidate | hold -->

0
1
2
3
4
5
U (eV)


<!-- doc_7ed5f0ce8489:p022:b019 | caption_candidate | candidate_not_approved -->

Figure 4: (a) calculated band gaps and (b) S–S bond lengths computed with PBE+U using
three setups: at fixed cell and ionic positions (setup 1); at constant cell volume relaxing the
ionic positions (setup 2); and relaxing both the ionic positions and the cell volume (setup 3).
The inset in the bottom panel shows the dependence of the lattice parameter on U during
volume relaxations. Red dashed horizontal lines correspond to the experimental values.118,130


<!-- doc_7ed5f0ce8489:p022:b020 | body_candidate | candidate_not_approved -->

of U. The experimental band gap is already achieved at U ≈1.5 eV and is overestimated


<!-- doc_7ed5f0ce8489:p022:b021 | body_candidate | candidate_not_approved -->

by 115% at U = 5.0 eV. This trend becomes even more pronounced when relaxation of


<!-- doc_7ed5f0ce8489:p022:b022 | body_candidate | candidate_not_approved -->

the cell vectors is enabled (setup 3), resulting in a band gap overestimation of 147% at


<!-- doc_7ed5f0ce8489:p022:b023 | body_candidate | candidate_not_approved -->

U = 5.0 eV. As shown in Figure 4(b), the additional expansion following ionic relaxations


<!-- doc_7ed5f0ce8489:p022:b024 | body_candidate | candidate_not_approved -->

is correlated with a significant contraction of the S–S bonds.
This aligns well with the


<!-- doc_7ed5f0ce8489:p022:b025 | body_candidate | candidate_not_approved -->

findings of Eyert et al., who pointed out that the S–S bond length governs the band gap, as


<!-- doc_7ed5f0ce8489:p022:b026 | body_candidate | candidate_not_approved -->

it controls the dispersion of the lowest conduction band around the Γ point.121 Remarkably,


<!-- doc_7ed5f0ce8489:p022:b027 | body_candidate | candidate_not_approved -->

in variable-cell calculations (setup 3) the S–S bonds continue to contract with increasing


<!-- doc_7ed5f0ce8489:p022:b028 | body_candidate | candidate_not_approved -->

values of U, despite the simultaneous growth of the lattice parameter (inset of Figure 4(b)).


<!-- doc_7ed5f0ce8489:p022:b029 | body_candidate | candidate_not_approved -->

The differences observed between relaxed and fixed structure calculations reveal that shell-


<!-- doc_7ed5f0ce8489:p022:b030 | body_candidate | candidate_not_approved -->

averaged U corrections modify the band gap through two distinct mechanisms: first, through


<!-- doc_7ed5f0ce8489:p022:b031 | body_candidate | candidate_not_approved -->

the expected downshift of the valence band eigenvalues, and second by causing pronounced


<!-- doc_7ed5f0ce8489:p022:b032 | body_candidate | candidate_not_approved -->

contractions of the S–S bonds.


<!-- doc_7ed5f0ce8489:p022:b033 | body_candidate | candidate_not_approved -->

22


## PDF第23页 · article


<!-- doc_7ed5f0ce8489:p023:b000 | body_candidate | candidate_not_approved -->

We now shift our focus from conventional equilibrium properties to investigate the un-


<!-- doc_7ed5f0ce8489:p023:b001 | body_candidate | candidate_not_approved -->

derlying reasons behind the substantial influence of shell-averaged U corrections on these


<!-- doc_7ed5f0ce8489:p023:b002 | body_candidate | candidate_not_approved -->

bonds, which can be elucidated by examining the occupations of the individual orbitals.


<!-- doc_7ed5f0ce8489:p023:b003 | caption_candidate | candidate_not_approved -->

Table 1 presents the eigenvalues of the Fe-d occupation matrix and the corresponding Hub-


<!-- doc_7ed5f0ce8489:p023:b004 | body_candidate | candidate_not_approved -->

bard energies EU for an illustrative case with U = 3.0 eV, both prior to and after complete


<!-- doc_7ed5f0ce8489:p023:b005 | body_candidate | candidate_not_approved -->

structural relaxation. As the eigenvalues of the tg orbitals (dxy, dxz, dyz) approach idem-


<!-- doc_7ed5f0ce8489:p023:b006 | body_candidate | candidate_not_approved -->

potency, this manifold is responsible for the smaller share of the overall Hubbard energy,


<!-- doc_7ed5f0ce8489:p023:b007 | body_candidate | candidate_not_approved -->

approximately 33%. In contrast, the eg orbitals (dx2−y2 and dz2) contribute to nearly 66%


<!-- doc_7ed5f0ce8489:p023:b008 | body_candidate | candidate_not_approved -->

of the total Hubbard energy due to possessing occupation eigenvalues far from either 0 or


<!-- doc_7ed5f0ce8489:p023:b009 | body_candidate | candidate_not_approved -->

1. Structural relaxation induces both intra-shell and inter-shell charge transfers that allow


<!-- doc_7ed5f0ce8489:p023:b010 | body_candidate | candidate_not_approved -->

for a 6% reduction of the total Hubbard energy. At the intra-shell level, the occupation


<!-- doc_7ed5f0ce8489:p023:b011 | body_candidate | candidate_not_approved -->

of tg orbitals grows at the expense of eg. Even more significantly, the overall d-occupancy


<!-- doc_7ed5f0ce8489:p023:b012 | body_candidate | candidate_not_approved -->

slightly drops from 6.996 to 6.970, indicating a migration of some eg electrons into adjacent


<!-- doc_7ed5f0ce8489:p023:b013 | body_candidate | candidate_not_approved -->

S-p orbitals. This transfer of charge effectively enhances the S–S bond order and leads to


<!-- doc_7ed5f0ce8489:p023:b014 | body_candidate | candidate_not_approved -->

the observed contraction of dS−S. Thus, the unexpectedly potent influence of the value of U


<!-- doc_7ed5f0ce8489:p023:b015 | body_candidate | candidate_not_approved -->

on the band gap is rooted in the correction of the eg manifold.


<!-- doc_7ed5f0ce8489:p023:b016 | caption_candidate | candidate_not_approved -->

Table 1: Occupation eigenvalues λ and corresponding Hubbard energies EU obtained for the
Fe-d orbitals in FeS2 using PBE+U with U = 3.0 eV. Results are shown for the fixed PBE
structure (setup 1, a = 5.406 ˚A
and a S–S distance of 2.195 ˚A, top) and after structural
relaxation (setup 3, a = 5.469 ˚A and a S–S distance of 2.132 ˚A, bottom). The last column
shows the total occupations (2 P λ) and Hubbard energies (2 P EU), which correspond to
twice the sum (due to spin degeneracy) of the individual contributions.


<!-- doc_7ed5f0ce8489:p023:b017 | body_candidate | hold -->

Orbital
dx2−y2
dz2
dxy
dxz
dyz
2Σ


<!-- doc_7ed5f0ce8489:p023:b018 | body_candidate | hold -->

setup 1
λ
0.383
0.383
0.901
0.901
0.930
6.996


<!-- doc_7ed5f0ce8489:p023:b019 | body_candidate | hold -->

EU (meV)
354
354
134
134
98
2148


<!-- doc_7ed5f0ce8489:p023:b020 | body_candidate | hold -->

setup 3
λ
0.359
0.359
0.915
0.915
0.937
6.970


<!-- doc_7ed5f0ce8489:p023:b021 | body_candidate | hold -->

EU (meV)
343
343
117
117
89
2018


<!-- doc_7ed5f0ce8489:p023:b022 | body_candidate | candidate_not_approved -->

We recall that the eigenvalues listed in Table 1 are not universal quantities but the result


<!-- doc_7ed5f0ce8489:p023:b023 | body_candidate | candidate_not_approved -->

23


## PDF第24页 · article


<!-- doc_7ed5f0ce8489:p024:b000 | body_candidate | candidate_not_approved -->

of a projection of the KS wave functions onto atom-centered OAO. The accuracy of on-


<!-- doc_7ed5f0ce8489:p024:b001 | body_candidate | candidate_not_approved -->

site occupations provided by atomic-like projectors relies on the similarity between a given


<!-- doc_7ed5f0ce8489:p024:b002 | body_candidate | candidate_not_approved -->

orbital’s shape in the system under inspection and that in a free atom, since the general


<!-- doc_7ed5f0ce8489:p024:b003 | body_candidate | candidate_not_approved -->

shape and extension of projector AOs is typically determined in free atom calculations.


<!-- doc_7ed5f0ce8489:p024:b004 | body_candidate | candidate_not_approved -->

However, one-center projections using atomic orbitals struggle to account for strong orbital


<!-- doc_7ed5f0ce8489:p024:b005 | body_candidate | candidate_not_approved -->

hybridization, where electrons localize ‘off-site’ between the bonded atoms. In the case of


<!-- doc_7ed5f0ce8489:p024:b006 | body_candidate | candidate_not_approved -->

FeS2, the tg manifold is only marginally bonding, while the formally unoccupied eg orbitals


<!-- doc_7ed5f0ce8489:p024:b007 | body_candidate | candidate_not_approved -->

form σ MOs with neighboring S-3pz orbitals. Consequently, it is misleading to interpret the


<!-- doc_7ed5f0ce8489:p024:b008 | body_candidate | candidate_not_approved -->

eigenvalues corresponding to dx2−y2 and dz2 as indicative of actual on-site orbital occupancies


<!-- doc_7ed5f0ce8489:p024:b009 | body_candidate | candidate_not_approved -->

in the context of Hubbard U corrections. Moreover, their numerical values significantly hinge


<!-- doc_7ed5f0ce8489:p024:b010 | body_candidate | candidate_not_approved -->

on computational factors like the chosen pseudopotentials and the specific charge state for


<!-- doc_7ed5f0ce8489:p024:b011 | body_candidate | candidate_not_approved -->

which they were parameterized.56,121


<!-- doc_7ed5f0ce8489:p024:b012 | body_candidate | candidate_not_approved -->

Within the setup of this study, the U correction effectively penalizes the hybridization


<!-- doc_7ed5f0ce8489:p024:b013 | body_candidate | candidate_not_approved -->

between Fe and S; however, the use of different Hubbard projector functions cause the


<!-- doc_7ed5f0ce8489:p024:b014 | body_candidate | candidate_not_approved -->

opposite effect, for example, if NAO projectors yield eg eigenvalues larger than 0.5. In this


<!-- doc_7ed5f0ce8489:p024:b015 | body_candidate | candidate_not_approved -->

case, the Hubbard correction would draw electrons into the eg manifold rather than expelling


<!-- doc_7ed5f0ce8489:p024:b016 | body_candidate | candidate_not_approved -->

them (see Eq. (3)).


<!-- doc_7ed5f0ce8489:p024:b017 | body_candidate | candidate_not_approved -->

4.1.3
Absence of intra-shell screening in shell-averaged LR-cDFT


<!-- doc_7ed5f0ce8489:p024:b018 | body_candidate | candidate_not_approved -->

Having investigated how the shell-averaged U parameter affects equilibrium observables, our


<!-- doc_7ed5f0ce8489:p024:b019 | body_candidate | candidate_not_approved -->

focus now shifts to understanding the implications when this parameter is determined from


<!-- doc_7ed5f0ce8489:p024:b020 | body_candidate | candidate_not_approved -->

first principles. Applying DFPT to the PBE ground state of FeS2 yields a U value of 7.37 eV.


<!-- doc_7ed5f0ce8489:p024:b021 | body_candidate | candidate_not_approved -->

After undergoing four iterations within the self-consistency loop detailed in Section 2.3, U


<!-- doc_7ed5f0ce8489:p024:b022 | body_candidate | candidate_not_approved -->

converges to 6.47 eV. Unfortunately, neither of these parameters can reasonably reproduce


<!-- doc_7ed5f0ce8489:p024:b023 | body_candidate | candidate_not_approved -->

the experimental characteristics of pyrite. In fact, both values result in the stabilization


<!-- doc_7ed5f0ce8489:p024:b024 | body_candidate | candidate_not_approved -->

of a spurious ferromagnetic ground state (2 µB/cell) in unrestricted open-shell calculations.


<!-- doc_7ed5f0ce8489:p024:b025 | body_candidate | candidate_not_approved -->

For comparison, all of the following U parameters and observables are reported for the


<!-- doc_7ed5f0ce8489:p024:b026 | body_candidate | candidate_not_approved -->

24


## PDF第25页 · article


<!-- doc_7ed5f0ce8489:p025:b000 | body_candidate | candidate_not_approved -->

nonmagnetic ground state that was enforced by fixing the total magnetization to 0.0 µB.


<!-- doc_7ed5f0ce8489:p025:b007 | body_candidate | hold -->

a     b
tg to tg
eg to eg
eg to tg
tg to eg
d   to d


<!-- doc_7ed5f0ce8489:p025:b005 | body_candidate | candidate_not_approved -->

0.04


<!-- doc_7ed5f0ce8489:p025:b006 | body_candidate | hold -->

( 0)a
( 0)a, unpert.


<!-- doc_7ed5f0ce8489:p025:b004 | body_candidate | candidate_not_approved -->

0.02


<!-- doc_7ed5f0ce8489:p025:b003 | body_candidate | candidate_not_approved -->

0.00


<!-- doc_7ed5f0ce8489:p025:b002 | body_candidate | candidate_not_approved -->

-0.02


<!-- doc_7ed5f0ce8489:p025:b001 | body_candidate | candidate_not_approved -->

-0.04


<!-- doc_7ed5f0ce8489:p025:b014 | body_candidate | candidate_not_approved -->

0.010


<!-- doc_7ed5f0ce8489:p025:b013 | body_candidate | candidate_not_approved -->

0.005


<!-- doc_7ed5f0ce8489:p025:b015 | body_candidate | hold -->

a
a, unpert.


<!-- doc_7ed5f0ce8489:p025:b012 | body_candidate | candidate_not_approved -->

0.000


<!-- doc_7ed5f0ce8489:p025:b011 | body_candidate | candidate_not_approved -->

-0.005


<!-- doc_7ed5f0ce8489:p025:b010 | body_candidate | candidate_not_approved -->

-0.010


<!-- doc_7ed5f0ce8489:p025:b008 | body_candidate | candidate_not_approved -->

-0.05
0.00
0.05


<!-- doc_7ed5f0ce8489:p025:b009 | body_candidate | candidate_not_approved -->

b (eV)


<!-- doc_7ed5f0ce8489:p025:b016 | caption_candidate | candidate_not_approved -->

Figure 5: Unscreened/non-interacting (top) and screened/interacting (bottom) responses of
the occupations λ of manifolds “a” to perturbations α applied to manifolds “b” in FeS2,
obtained through the orbital-resolved LR-cDFT approach. The starting point is the fully
relaxed PBE ground state.


<!-- doc_7ed5f0ce8489:p025:b017 | body_candidate | candidate_not_approved -->

The reason for this significant overestimation of the shell-averaged Hubbard U param-


<!-- doc_7ed5f0ce8489:p025:b018 | body_candidate | candidate_not_approved -->

eter can be understood from Figure 5, which shows the response of orbital occupancies to


<!-- doc_7ed5f0ce8489:p025:b019 | body_candidate | candidate_not_approved -->

perturbations for both the entire 3d-shell and for its irreducible representations tg and eg.


<!-- doc_7ed5f0ce8489:p025:b020 | body_candidate | candidate_not_approved -->

This information cannot be extracted from shell-averaged LR-cDFT, but can be recovered


<!-- doc_7ed5f0ce8489:p025:b021 | body_candidate | candidate_not_approved -->

by adopting the orbital-resolved approach. The substantial opposing responses of eg occu-


<!-- doc_7ed5f0ce8489:p025:b022 | body_candidate | candidate_not_approved -->

pations to perturbations of tg and vice versa (depicted by dashed lines in the bottom panel)


<!-- doc_7ed5f0ce8489:p025:b023 | body_candidate | candidate_not_approved -->

suggest the presence of a robust intra-shell tg ↔eg screening channel. Inserting the values


<!-- doc_7ed5f0ce8489:p025:b024 | body_candidate | candidate_not_approved -->

25


## PDF第26页 · article


<!-- doc_7ed5f0ce8489:p026:b000 | body_candidate | candidate_not_approved -->

of χ0 and χ (represented by the line slopes in Figure 5) into Eq. (16), one obtains


<!-- doc_7ed5f0ce8489:p026:b022 | body_candidate | candidate_not_approved -->

−1


<!-- doc_7ed5f0ce8489:p026:b011 | body_candidate | candidate_not_approved -->

−1


<!-- doc_7ed5f0ce8489:p026:b020 | body_candidate | candidate_not_approved -->




<!-- doc_7ed5f0ce8489:p026:b018 | body_candidate | candidate_not_approved -->




<!-- doc_7ed5f0ce8489:p026:b015 | body_candidate | candidate_not_approved -->




<!-- doc_7ed5f0ce8489:p026:b013 | body_candidate | candidate_not_approved -->




<!-- doc_7ed5f0ce8489:p026:b009 | body_candidate | candidate_not_approved -->




<!-- doc_7ed5f0ce8489:p026:b007 | body_candidate | candidate_not_approved -->




<!-- doc_7ed5f0ce8489:p026:b004 | body_candidate | candidate_not_approved -->




<!-- doc_7ed5f0ce8489:p026:b002 | body_candidate | candidate_not_approved -->




<!-- doc_7ed5f0ce8489:p026:b016 | body_candidate | hold -->




−0.2266
0.1843


<!-- doc_7ed5f0ce8489:p026:b005 | body_candidate | hold -->




−0.4608
0.0001


<!-- doc_7ed5f0ce8489:p026:b014 | body_candidate | candidate_not_approved -->


X


<!-- doc_7ed5f0ce8489:p026:b003 | body_candidate | candidate_not_approved -->


X


<!-- doc_7ed5f0ce8489:p026:b021 | body_candidate | candidate_not_approved -->




<!-- doc_7ed5f0ce8489:p026:b019 | body_candidate | candidate_not_approved -->






<!-- doc_7ed5f0ce8489:p026:b010 | body_candidate | candidate_not_approved -->




<!-- doc_7ed5f0ce8489:p026:b008 | body_candidate | candidate_not_approved -->






<!-- doc_7ed5f0ce8489:p026:b012 | body_candidate | candidate_not_approved -->

−


<!-- doc_7ed5f0ce8489:p026:b001 | body_candidate | candidate_not_approved -->

U
=


<!-- doc_7ed5f0ce8489:p026:b017 | body_candidate | candidate_not_approved -->

0.1843
−0.2592


<!-- doc_7ed5f0ce8489:p026:b006 | body_candidate | candidate_not_approved -->

0.0001
−0.4131


<!-- doc_7ed5f0ce8489:p026:b023 | body_candidate | candidate_not_approved -->

=
(−0.8737)−1 −(−0.1172)−1 = −1.144 −(−8.532) = 7.388 eV,
(17)


<!-- doc_7ed5f0ce8489:p026:b024 | body_candidate | candidate_not_approved -->

where the first and second matrix represent the unscreened and the screened responses,


<!-- doc_7ed5f0ce8489:p026:b025 | body_candidate | candidate_not_approved -->

respectively. Note the almost perfect agreement between this LR-cDFT Hubbard parameter


<!-- doc_7ed5f0ce8489:p026:b026 | body_candidate | candidate_not_approved -->

(U = 7.39 eV) and the one derived from DFPT (U = 7.37 eV); the minor discrepancies


<!-- doc_7ed5f0ce8489:p026:b027 | body_candidate | candidate_not_approved -->

are due to numerical noise.
The individual matrix elements of Eq. (17) reveal that the


<!-- doc_7ed5f0ce8489:p026:b028 | body_candidate | candidate_not_approved -->

apparent overestimation of the shell-averaged Hubbard parameter primarily stems from the


<!-- doc_7ed5f0ce8489:p026:b029 | body_candidate | candidate_not_approved -->

suppression of intra-shell screening that occurs due to the simultaneous perturbation of the


<!-- doc_7ed5f0ce8489:p026:b030 | body_candidate | candidate_not_approved -->

tg and the eg manifolds. While the individual screened responses of the tg and eg orbitals are


<!-- doc_7ed5f0ce8489:p026:b031 | body_candidate | candidate_not_approved -->

substantial (χtg,tg = −0.2266 eV−1 and χeg,eg = −0.2592 eV−1), the overall response of the d


<!-- doc_7ed5f0ce8489:p026:b032 | body_candidate | candidate_not_approved -->

shell is massively reduced by the off-diagonal elements of χ (both 0.1843 eV−1). Inversion of


<!-- doc_7ed5f0ce8489:p026:b033 | body_candidate | candidate_not_approved -->

this apparently small screened response of the d shell (−0.1172 eV−1) yields χ−1 = −8.532 eV,


<!-- doc_7ed5f0ce8489:p026:b034 | body_candidate | candidate_not_approved -->

which is what ultimately fuels the overestimation of the shell-averaged Hubbard parameter.


<!-- doc_7ed5f0ce8489:p026:b035 | body_candidate | candidate_not_approved -->

It should be noted that this shell-averaged U parameter also encompasses, to a certain


<!-- doc_7ed5f0ce8489:p026:b036 | body_candidate | candidate_not_approved -->

extent, the response of the S-3p orbitals, because the eg eigenstates likely contain substantial


<!-- doc_7ed5f0ce8489:p026:b037 | body_candidate | candidate_not_approved -->

S-3p contributions. With these insights in mind, it becomes pertinent to investigate whether


<!-- doc_7ed5f0ce8489:p026:b038 | body_candidate | candidate_not_approved -->

the orbital-resolved approach to Hubbard U can offer improvements over the unsatisfactory


<!-- doc_7ed5f0ce8489:p026:b039 | body_candidate | candidate_not_approved -->

performance of shell-averaged PBE+U.


<!-- doc_7ed5f0ce8489:p026:b040 | body_candidate | candidate_not_approved -->

4.1.4
Application of the orbital-resolved U


<!-- doc_7ed5f0ce8489:p026:b041 | body_candidate | candidate_not_approved -->

Employing the orbital-resolved LR-cDFT methodology detailed in Section 2.3, we proceed to


<!-- doc_7ed5f0ce8489:p026:b042 | body_candidate | candidate_not_approved -->

compute individual Hubbard parameters for the tg and eg orbitals of FeS2. Prior to inverting


<!-- doc_7ed5f0ce8489:p026:b043 | body_candidate | candidate_not_approved -->

26


## PDF第27页 · article


<!-- doc_7ed5f0ce8489:p027:b000 | body_candidate | candidate_not_approved -->

the response matrix, all off-diagonal intra-shell matrix elements are set to zero:


<!-- doc_7ed5f0ce8489:p027:b001 | body_candidate | candidate_not_approved -->

(χ)II
i̸=j = 0 , and (χ0)II
i̸=j = 0.
(18)


<!-- doc_7ed5f0ce8489:p027:b002 | body_candidate | candidate_not_approved -->

This ensures that the resulting orbital-resolved Hubbard parameters incorporate the effect of


<!-- doc_7ed5f0ce8489:p027:b003 | body_candidate | candidate_not_approved -->

tg ↔eg screening. The parameters Utg and Ueg converge rapidly, reaching their self-consistent


<!-- doc_7ed5f0ce8489:p027:b004 | body_candidate | candidate_not_approved -->

values of 3.29 eV and 2.16 eV, respectively, within just three iterations of self-consistency.


<!-- doc_7ed5f0ce8489:p027:b005 | body_candidate | candidate_not_approved -->

The final response matrices read


<!-- doc_7ed5f0ce8489:p027:b020 | body_candidate | candidate_not_approved -->

−1


<!-- doc_7ed5f0ce8489:p027:b031 | body_candidate | candidate_not_approved -->

−1


<!-- doc_7ed5f0ce8489:p027:b013 | body_candidate | candidate_not_approved -->




<!-- doc_7ed5f0ce8489:p027:b016 | body_candidate | candidate_not_approved -->




<!-- doc_7ed5f0ce8489:p027:b018 | body_candidate | candidate_not_approved -->




<!-- doc_7ed5f0ce8489:p027:b024 | body_candidate | candidate_not_approved -->




<!-- doc_7ed5f0ce8489:p027:b027 | body_candidate | candidate_not_approved -->




<!-- doc_7ed5f0ce8489:p027:b029 | body_candidate | candidate_not_approved -->




<!-- doc_7ed5f0ce8489:p027:b006 | body_candidate | candidate_not_approved -->




<!-- doc_7ed5f0ce8489:p027:b009 | body_candidate | candidate_not_approved -->




<!-- doc_7ed5f0ce8489:p027:b011 | body_candidate | candidate_not_approved -->




<!-- doc_7ed5f0ce8489:p027:b022 | body_candidate | candidate_not_approved -->




<!-- doc_7ed5f0ce8489:p027:b014 | body_candidate | hold -->




−0.3516
0


<!-- doc_7ed5f0ce8489:p027:b025 | body_candidate | hold -->




−0.1998
0


<!-- doc_7ed5f0ce8489:p027:b007 | body_candidate | hold -->




Utg
0


<!-- doc_7ed5f0ce8489:p027:b010 | body_candidate | candidate_not_approved -->




=


<!-- doc_7ed5f0ce8489:p027:b012 | body_candidate | candidate_not_approved -->




<!-- doc_7ed5f0ce8489:p027:b017 | body_candidate | candidate_not_approved -->






<!-- doc_7ed5f0ce8489:p027:b019 | body_candidate | candidate_not_approved -->




<!-- doc_7ed5f0ce8489:p027:b023 | body_candidate | candidate_not_approved -->




<!-- doc_7ed5f0ce8489:p027:b028 | body_candidate | candidate_not_approved -->






<!-- doc_7ed5f0ce8489:p027:b030 | body_candidate | candidate_not_approved -->




<!-- doc_7ed5f0ce8489:p027:b021 | body_candidate | candidate_not_approved -->

−


<!-- doc_7ed5f0ce8489:p027:b015 | body_candidate | candidate_not_approved -->

0
−0.1948


<!-- doc_7ed5f0ce8489:p027:b026 | body_candidate | candidate_not_approved -->

0
−0.1187


<!-- doc_7ed5f0ce8489:p027:b008 | body_candidate | candidate_not_approved -->

0
Ueg


<!-- doc_7ed5f0ce8489:p027:b036 | body_candidate | candidate_not_approved -->




<!-- doc_7ed5f0ce8489:p027:b033 | body_candidate | candidate_not_approved -->




<!-- doc_7ed5f0ce8489:p027:b034 | body_candidate | hold -->




3.29
0


<!-- doc_7ed5f0ce8489:p027:b037 | body_candidate | candidate_not_approved -->



.
(19)


<!-- doc_7ed5f0ce8489:p027:b032 | body_candidate | candidate_not_approved -->

=


<!-- doc_7ed5f0ce8489:p027:b035 | body_candidate | candidate_not_approved -->

0
2.16


<!-- doc_7ed5f0ce8489:p027:b038 | body_candidate | candidate_not_approved -->

Following the approach of Solovyev et al., one may also exclusively target the tg manifold


<!-- doc_7ed5f0ce8489:p027:b039 | body_candidate | candidate_not_approved -->

and not correct the eg states at all. This choice is driven by the expectation that inter-


<!-- doc_7ed5f0ce8489:p027:b040 | body_candidate | candidate_not_approved -->

actions of genuine on-site character should manifest within the occupied tg orbitals rather


<!-- doc_7ed5f0ce8489:p027:b041 | body_candidate | candidate_not_approved -->

than in the hybridized and formally empty eg manifold. Moreover, as previously stated, it


<!-- doc_7ed5f0ce8489:p027:b042 | body_candidate | candidate_not_approved -->

is unlikely that one-center atomic orbital projectors are suited to provide meaningful on-site


<!-- doc_7ed5f0ce8489:p027:b043 | body_candidate | candidate_not_approved -->

occupation numbers for the eg orbitals. With Ueg corrections absent, the converged value of


<!-- doc_7ed5f0ce8489:p027:b044 | body_candidate | candidate_not_approved -->

Utg slightly decreases to 3.01 eV. Having established the necessary parameters, we now focus


<!-- doc_7ed5f0ce8489:p027:b045 | body_candidate | candidate_not_approved -->

on their impact in practical calculations. Table 2 shows that the orbital-resolved approach


<!-- doc_7ed5f0ce8489:p027:b046 | body_candidate | candidate_not_approved -->

consistently outperforms the shell-averaged approach, except when U is tuned empirically


<!-- doc_7ed5f0ce8489:p027:b047 | body_candidate | candidate_not_approved -->

(U emp). When utilizing only Utg, both the lattice parameter and the S–S bond length exhibit


<!-- doc_7ed5f0ce8489:p027:b048 | body_candidate | candidate_not_approved -->

deviations of less than 1% from the experimental values. With orbital-resolved corrections


<!-- doc_7ed5f0ce8489:p027:b049 | body_candidate | candidate_not_approved -->

applied to tg and eg, this agreement with the experimental data is slightly worsened but


<!-- doc_7ed5f0ce8489:p027:b050 | body_candidate | candidate_not_approved -->

27


## PDF第28页 · article


<!-- doc_7ed5f0ce8489:p028:b000 | caption_candidate | candidate_not_approved -->

Table 2: Comparison of the equilibrium lattice parameter a, the S–S bond length dS−S
and the band gap Eg of pyrite derived from Hubbard-corrected PBE calculations targeting
different manifolds. On-site Hubbard U1 and U2 refer to various parametrizations of the
PBE+U approach, while V is the inter-site Hubbard parameter of the PBE+U+V approach.


<!-- doc_7ed5f0ce8489:p028:b001 | body_candidate | hold -->

PBE
+U
+U +V
+U emp
+Utg + Ueg
+Utg
Expt.


<!-- doc_7ed5f0ce8489:p028:b002 | body_candidate | hold -->

U1 (eV)
—
6.47
6.73
1.50
3.29
3.01
—


<!-- doc_7ed5f0ce8489:p028:b003 | body_candidate | hold -->

U2 or V (eV)
—
—
0.62
—
2.16
—
—


<!-- doc_7ed5f0ce8489:p028:b004 | body_candidate | hold -->

a (˚A)
5.41
5.63
5.51
5.43
5.46
5.44
5.42118


<!-- doc_7ed5f0ce8489:p028:b005 | body_candidate | hold -->

dS−S (˚A)
2.20
2.10
2.12
2.16
2.13
2.14
2.16118


<!-- doc_7ed5f0ce8489:p028:b006 | body_candidate | hold -->

Eg (eV)
0.41
2.63
2.06
1.00
1.70
1.45
0.95130


<!-- doc_7ed5f0ce8489:p028:b007 | body_candidate | candidate_not_approved -->

still surpasses that of shell-averaged PBE+U, where the lattice parameter deviates by 4%.


<!-- doc_7ed5f0ce8489:p028:b008 | body_candidate | candidate_not_approved -->

Furthermore, the significant overestimation of the band gap amounting to 177% in the case


<!-- doc_7ed5f0ce8489:p028:b009 | body_candidate | candidate_not_approved -->

of shell-averaged PBE+U is substantially mitigated to 53% when switching to Utg. The


<!-- doc_7ed5f0ce8489:p028:b010 | body_candidate | candidate_not_approved -->

DFT+U +V approach yields noticeable improvements compared to the traditional +U ap-


<!-- doc_7ed5f0ce8489:p028:b011 | body_candidate | candidate_not_approved -->

proach; however, it appears that the inter-site V term lacks the strength to fully restore


<!-- doc_7ed5f0ce8489:p028:b012 | body_candidate | candidate_not_approved -->

the hybridization between Fe and S that is suppressed by the shell-averaged on-site term.


<!-- doc_7ed5f0ce8489:p028:b013 | body_candidate | candidate_not_approved -->

Therefore, the estimation of the lattice parameters and the band gap still remains notably


<!-- doc_7ed5f0ce8489:p028:b014 | body_candidate | candidate_not_approved -->

worse than for the orbital-resolved PBE+U approach.


<!-- doc_7ed5f0ce8489:p028:b015 | body_candidate | candidate_not_approved -->

These results underscore the critical importance of the choice of the Hubbard manifold in


<!-- doc_7ed5f0ce8489:p028:b016 | body_candidate | candidate_not_approved -->

DFT+U calculations for the FeS2 polymorph pyrite. Under the shell-averaged approxima-


<!-- doc_7ed5f0ce8489:p028:b017 | body_candidate | candidate_not_approved -->

tion, the ground-state properties are extremely sensitive to the numerical value of U. This


<!-- doc_7ed5f0ce8489:p028:b018 | body_candidate | candidate_not_approved -->

sensitivity primarily arises due to the correction of the hybridized eg part of the d shell. More-


<!-- doc_7ed5f0ce8489:p028:b019 | body_candidate | candidate_not_approved -->

over, the shell-averaged Hubbard parameter derived from LR-cDFT lacks full screening, as


<!-- doc_7ed5f0ce8489:p028:b020 | body_candidate | candidate_not_approved -->

the intra-shell screening channel (tg ↔eg) is deactivated during the concurrent perturbation


<!-- doc_7ed5f0ce8489:p028:b021 | body_candidate | candidate_not_approved -->

of both manifolds. On the other hand, the orbital-resolved approach accounts for intra-shell


<!-- doc_7ed5f0ce8489:p028:b022 | body_candidate | candidate_not_approved -->

screening during perturbative calculations, resulting in significantly smaller Hubbard param-


<!-- doc_7ed5f0ce8489:p028:b023 | body_candidate | candidate_not_approved -->

eters. We have shown that correcting the localized Fe-tg manifold alone suffices to obtain


<!-- doc_7ed5f0ce8489:p028:b024 | body_candidate | candidate_not_approved -->

structural properties in very good agreement with experimental data, all without requiring


<!-- doc_7ed5f0ce8489:p028:b025 | body_candidate | candidate_not_approved -->

28


## PDF第29页 · article


<!-- doc_7ed5f0ce8489:p029:b000 | body_candidate | candidate_not_approved -->

empirical adjustments to the parameters. A viable option for further improvements involves


<!-- doc_7ed5f0ce8489:p029:b001 | body_candidate | candidate_not_approved -->

supplementing the orbital-resolved U corrections with inter-site V terms, as discussed in


<!-- doc_7ed5f0ce8489:p029:b002 | body_candidate | candidate_not_approved -->

Section 5. Additionally, the PWL condition should also be enforced for the S-3pz orbital


<!-- doc_7ed5f0ce8489:p029:b003 | body_candidate | candidate_not_approved -->

composing the CBM. Given the strong sp3 hybridization of S, this would, however, require


<!-- doc_7ed5f0ce8489:p029:b004 | body_candidate | candidate_not_approved -->

an adaption of the atomic-like projectors used in this study.


<!-- doc_7ed5f0ce8489:p029:b005 | body_candidate | candidate_not_approved -->

4.2
Fe(II) molecular complexes


<!-- doc_7ed5f0ce8489:p029:b006 | body_candidate | candidate_not_approved -->

4.2.1
Adiabatic spin energy differences


<!-- doc_7ed5f0ce8489:p029:b007 | body_candidate | candidate_not_approved -->

A crucial quantity for many TM compounds is the total energy difference between their HS


<!-- doc_7ed5f0ce8489:p029:b008 | body_candidate | candidate_not_approved -->

and LS states, denoted as:


<!-- doc_7ed5f0ce8489:p029:b009 | body_candidate | candidate_not_approved -->

∆EH−L = EHS
tot −ELS
tot .
(20)


<!-- doc_7ed5f0ce8489:p029:b010 | body_candidate | candidate_not_approved -->

Based on calculations of six Fe(II)-hexacomplexes, Mariano et al. showed that shell-averaged


<!-- doc_7ed5f0ce8489:p029:b011 | body_candidate | candidate_not_approved -->

Hubbard U corrections to PBE and LDA introduce an unphysical bias against LS config-


<!-- doc_7ed5f0ce8489:p029:b012 | body_candidate | candidate_not_approved -->

urations, primarily due to substantial discrepancies in the Hubbard energies of LS and HS


<!-- doc_7ed5f0ce8489:p029:b013 | body_candidate | candidate_not_approved -->

complexes.76 This arises from the electron occupation patterns: LS-Fe(II) complexes exhibit


<!-- doc_7ed5f0ce8489:p029:b014 | body_candidate | hold -->

a t6
2g/e0
g electron configuration, while HS complexes a t4
2g/e2
g configuration. In octahedral


<!-- doc_7ed5f0ce8489:p029:b015 | body_candidate | candidate_not_approved -->

coordination environments, unoccupied eg orbitals display substantial σ overlap with neigh-


<!-- doc_7ed5f0ce8489:p029:b016 | body_candidate | candidate_not_approved -->

boring ligand orbitals. Consequently, in LS-Fe(II) all four eg spin-orbitals can adopt frac-


<!-- doc_7ed5f0ce8489:p029:b017 | body_candidate | candidate_not_approved -->

tional occupation eigenvalues, whereas in HS-Fe(II) this only applies to two spin-orbitals, as


<!-- doc_7ed5f0ce8489:p029:b018 | body_candidate | candidate_not_approved -->

the other two are fully occupied. Considering that the Hubbard energy functional (Eq. (1))


<!-- doc_7ed5f0ce8489:p029:b019 | body_candidate | candidate_not_approved -->

induces corrections of up to U/2 eV for fractional occupations, but of 0 eV for idempotent


<!-- doc_7ed5f0ce8489:p029:b020 | body_candidate | candidate_not_approved -->

occupations, Hubbard energies of LS-Fe(II) tend to be larger than those of HS-Fe(II). Fur-


<!-- doc_7ed5f0ce8489:p029:b021 | body_candidate | candidate_not_approved -->

thermore, the LR-cDFT approach was shown to generate larger shell-averaged U parameters


<!-- doc_7ed5f0ce8489:p029:b022 | body_candidate | candidate_not_approved -->

for LS-Fe(II) compared to HS-Fe(II),76 thus enhancing this disparity.


<!-- doc_7ed5f0ce8489:p029:b023 | body_candidate | candidate_not_approved -->

In the following, we investigate whether the orbital-resolved DFT+U approach can rec-


<!-- doc_7ed5f0ce8489:p029:b024 | body_candidate | candidate_not_approved -->

tify the unphysical bias against LS states and deliver accurate adiabatic spin energy dif-


<!-- doc_7ed5f0ce8489:p029:b025 | body_candidate | candidate_not_approved -->

29


## PDF第30页 · article


<!-- doc_7ed5f0ce8489:p030:b000 | caption_candidate | candidate_not_approved -->

Table 3: PBE+U manifolds and their calculated on-site parameters in eV. For t2g the same
parameter was applied to LS and HS complexes. The complexes are sorted in ascending
order according to the ligand’s field strength.


<!-- doc_7ed5f0ce8489:p030:b001 | body_candidate | hold -->

Complex
manifold I
manifold II
U LS
t2g
U LS
U HS
eg
U LS
U HS


<!-- doc_7ed5f0ce8489:p030:b002 | body_candidate | hold -->

[Fe(H2O)6]2+
eg
—
—
4.28
2.69
5.71
4.13


<!-- doc_7ed5f0ce8489:p030:b003 | body_candidate | hold -->

[Fe(NH3)6]2+
eg
—
—
3.64
3.07
6.14
4.43


<!-- doc_7ed5f0ce8489:p030:b004 | body_candidate | hold -->

[Fe(NCH)6]2+
t2g
t2g+eg
7.05
2.12
1.87
6.76
5.53


<!-- doc_7ed5f0ce8489:p030:b005 | body_candidate | hold -->

[Fe(PH3)6]2+
t2g
t2g+eg
4.13
2.29
2.12
6.88
4.78


<!-- doc_7ed5f0ce8489:p030:b006 | body_candidate | hold -->

[Fe(CO)6]2+
t2g
t2g+eg
4.63
1.92
1.89
7.16
5.43


<!-- doc_7ed5f0ce8489:p030:b007 | body_candidate | hold -->

[Fe(CNH)6]2+
t2g
t2g+eg
4.64
2.13
1.72
7.43
5.79


<!-- doc_7ed5f0ce8489:p030:b008 | body_candidate | candidate_not_approved -->

ferences. For this purpose, we compute ∆EH−L for all six octahedrally coordinated Fe(II)-


<!-- doc_7ed5f0ce8489:p030:b009 | body_candidate | candidate_not_approved -->

hexacomplexes studied in Ref. 76 and benchmark the results against coupled-cluster cor-


<!-- doc_7ed5f0ce8489:p030:b010 | body_candidate | candidate_not_approved -->

rected CASPT2 (CASPT2/CC)131 values, which are also taken from Ref. 76. We compare


<!-- doc_7ed5f0ce8489:p030:b011 | body_candidate | candidate_not_approved -->

the performance of two distinct Hubbard manifolds. In manifold I, Hubbard corrections


<!-- doc_7ed5f0ce8489:p030:b012 | body_candidate | candidate_not_approved -->

are applied either only to eg states ([Fe(H2O)6]2+ and [Fe(NH3)6]2+) or to only t2g states


<!-- doc_7ed5f0ce8489:p030:b013 | body_candidate | candidate_not_approved -->

([Fe(NCH)6]2+, [Fe(PH3)6]2+, [Fe(CO)6]2+, [Fe(CNH)6]2+). While it would be desirable to


<!-- doc_7ed5f0ce8489:p030:b014 | body_candidate | candidate_not_approved -->

obtain t2g-specific Hubbard parameters for the former two compounds, this proves elusive


<!-- doc_7ed5f0ce8489:p030:b015 | body_candidate | candidate_not_approved -->

due to the fact that the t2g orbitals are fully occupied in the numerical sense (λ ≥0.997)


<!-- doc_7ed5f0ce8489:p030:b016 | body_candidate | candidate_not_approved -->

and thus respond non-linearly to perturbations.104 For the same reason, no U HS
t2g parameters


<!-- doc_7ed5f0ce8489:p030:b017 | body_candidate | candidate_not_approved -->

could be computed for the HS complexes either. Therefore, all Hubbard corrections to t2g


<!-- doc_7ed5f0ce8489:p030:b018 | body_candidate | candidate_not_approved -->

states utilize the U LS
t2g value. In manifold II, both t2g and eg orbitals are corrected simul-


<!-- doc_7ed5f0ce8489:p030:b019 | body_candidate | candidate_not_approved -->

taneously. When comparing the present work with Ref. 76, it is important to note that


<!-- doc_7ed5f0ce8489:p030:b020 | body_candidate | candidate_not_approved -->

we use OAO projector functions and self-consistent procedures for geometry relaxations and


<!-- doc_7ed5f0ce8489:p030:b021 | body_candidate | candidate_not_approved -->

determination of Hubbard terms. A comprehensive list of all complexes, the Hubbard man-


<!-- doc_7ed5f0ce8489:p030:b022 | body_candidate | candidate_not_approved -->

ifolds considered and the corresponding orbital-resolved and shell-averaged U parameters is


<!-- doc_7ed5f0ce8489:p030:b023 | body_candidate | candidate_not_approved -->

provided in Table 3.


<!-- doc_7ed5f0ce8489:p030:b024 | body_candidate | candidate_not_approved -->

The resulting adiabatic spin energy differences are visualized in Figure 6.
Addition-


<!-- doc_7ed5f0ce8489:p030:b025 | body_candidate | candidate_not_approved -->

ally, Table 4 lists the mean absolute error (MAE) of the different corrections against the


<!-- doc_7ed5f0ce8489:p030:b026 | body_candidate | candidate_not_approved -->

30


## PDF第31页 · article


<!-- doc_7ed5f0ce8489:p031:b008 | table_candidate | hold -->

5


<!-- doc_7ed5f0ce8489:p031:b010 | table_candidate | hold -->

CASPT2/CC [60]
PBE [60]
PBE+U [60]
PBE+U (this study)
PBE+Ut2g or PBE + Ueg
PBE+Ut2g + Ueg


<!-- doc_7ed5f0ce8489:p031:b007 | table_candidate | hold -->

4


<!-- doc_7ed5f0ce8489:p031:b006 | table_candidate | hold -->

3


<!-- doc_7ed5f0ce8489:p031:b009 | table_candidate | hold -->

EH
L (eV)


<!-- doc_7ed5f0ce8489:p031:b005 | table_candidate | hold -->

2


<!-- doc_7ed5f0ce8489:p031:b004 | table_candidate | hold -->

1


<!-- doc_7ed5f0ce8489:p031:b003 | table_candidate | hold -->

0


<!-- doc_7ed5f0ce8489:p031:b002 | table_candidate | hold -->

-1


<!-- doc_7ed5f0ce8489:p031:b001 | table_candidate | hold -->

-2


<!-- doc_7ed5f0ce8489:p031:b000 | body_candidate | hold -->

H2O
NH3
NCH
PH3
CO
CNH
Ligand


<!-- doc_7ed5f0ce8489:p031:b011 | caption_candidate | candidate_not_approved -->

Figure 6: Adiabatic spin energies calculated for six Fe(II)-hexacomplexes using different
DFT corrections and CASPT2/CC as the reference method. Data for PBE, PBE+U, and
CASPT2/CC was taken from the SI of Ref. 76.


<!-- doc_7ed5f0ce8489:p031:b012 | body_candidate | candidate_not_approved -->

CASPT2/CC131 reference values. In line with the findings of Mariano et al., shell-averaged


<!-- doc_7ed5f0ce8489:p031:b013 | body_candidate | candidate_not_approved -->

PBE+U drastically overstabilizes HS configurations and fails to reproduce the trend of in-


<!-- doc_7ed5f0ce8489:p031:b014 | body_candidate | candidate_not_approved -->

creasing ∆EH−L. Conversely, uncorrected PBE displays its known bias towards LS con-


<!-- doc_7ed5f0ce8489:p031:b015 | body_candidate | candidate_not_approved -->

figurations. The introduction of orbital-resolved U corrections substantially enhances the


<!-- doc_7ed5f0ce8489:p031:b016 | body_candidate | candidate_not_approved -->

predictive accuracy across all complexes analyzed, outperforming both PBE and the shell-


<!-- doc_7ed5f0ce8489:p031:b017 | body_candidate | candidate_not_approved -->

averaged PBE+U by a large margin. Correcting either t2g or eg (manifold I) closely aligns


<!-- doc_7ed5f0ce8489:p031:b018 | body_candidate | candidate_not_approved -->

adiabatic spin energy differences with the CASPT2/CC values, resulting in the lowest MAE


<!-- doc_7ed5f0ce8489:p031:b019 | body_candidate | candidate_not_approved -->

of 0.27 eV. The simultaneous correction of t2g and eg (manifold II) yields a slightly higher


<!-- doc_7ed5f0ce8489:p031:b020 | body_candidate | candidate_not_approved -->

MAE of 0.57 eV, with larger deviation particularly for [Fe(PH3)6]2+ and [Fe(CNH)6]2+, but


<!-- doc_7ed5f0ce8489:p031:b021 | body_candidate | candidate_not_approved -->

a better agreement for [Fe(NCH)6]2+. In general, Ueg corrections are smaller and less sig-


<!-- doc_7ed5f0ce8489:p031:b022 | body_candidate | candidate_not_approved -->

nificant for the overall quantitative agreement than Ut2g corrections, since the t2g orbitals


<!-- doc_7ed5f0ce8489:p031:b023 | body_candidate | candidate_not_approved -->

host more – and more localized – electrons. The good overall agreement (qualitative and


<!-- doc_7ed5f0ce8489:p031:b024 | body_candidate | candidate_not_approved -->

quantitative) of orbital-resolved PBE+U with the CASPT2/CC data is surprising since the


<!-- doc_7ed5f0ce8489:p031:b025 | body_candidate | candidate_not_approved -->

latter is a multiconfigurational approach, while the former can only improve the accuracy of


<!-- doc_7ed5f0ce8489:p031:b026 | body_candidate | candidate_not_approved -->

a single reference state.


<!-- doc_7ed5f0ce8489:p031:b027 | body_candidate | candidate_not_approved -->

The good performance of the orbital-resolved U compared to the shell-averaged approach


<!-- doc_7ed5f0ce8489:p031:b028 | body_candidate | candidate_not_approved -->

stems from two main factors. First, excluding the eg orbitals from the Hubbard manifold of


<!-- doc_7ed5f0ce8489:p031:b029 | body_candidate | candidate_not_approved -->

31


## PDF第32页 · article


<!-- doc_7ed5f0ce8489:p032:b000 | caption_candidate | candidate_not_approved -->

Table 4: Mean absolute error (MAE) of ∆EH−L for various Hubbard correction manifolds
against the CASPT2/CC reference value from Ref. 76.


<!-- doc_7ed5f0ce8489:p032:b001 | body_candidate | candidate_not_approved -->

PBE76
+U
+Ut2g or +Ueg
+Ut2g+Ueg


<!-- doc_7ed5f0ce8489:p032:b002 | body_candidate | hold -->

MAE (eV)
1.07
1.94
0.27
0.57


<!-- doc_7ed5f0ce8489:p032:b003 | body_candidate | candidate_not_approved -->

strong-field complexes (manifold I) eliminates the primary cause of spuriously large Hubbard


<!-- doc_7ed5f0ce8489:p032:b004 | body_candidate | candidate_not_approved -->

energies. Again, the exclusion of eg orbitals can be justified with the inadequate represen-


<!-- doc_7ed5f0ce8489:p032:b005 | body_candidate | candidate_not_approved -->

tation of their strongly hybridized character by atomic orbital projectors.
Second, even


<!-- doc_7ed5f0ce8489:p032:b006 | body_candidate | candidate_not_approved -->

when the eg orbitals are included (manifold II), independently computed Ueg parameters


<!-- doc_7ed5f0ce8489:p032:b007 | body_candidate | candidate_not_approved -->

are significantly smaller than Ut2g or shell-averaged U parameters owing to the explicit in-


<!-- doc_7ed5f0ce8489:p032:b008 | body_candidate | candidate_not_approved -->

corporation of intra-shell screening. For instance, in [Fe(CO)6]2+ U LS
eg = 1.92 eV compared


<!-- doc_7ed5f0ce8489:p032:b009 | body_candidate | candidate_not_approved -->

to U LS = 7.16 eV. Hence, the orbital-resolved approach effectively diminishes the impact of


<!-- doc_7ed5f0ce8489:p032:b010 | body_candidate | candidate_not_approved -->

non-ideal Hubbard projectors.


<!-- doc_7ed5f0ce8489:p032:b011 | body_candidate | candidate_not_approved -->

4.2.2
Piece-wise linearity of the total energy


<!-- doc_7ed5f0ce8489:p032:b012 | body_candidate | candidate_not_approved -->

As mentioned earlier, the use of on-site Hubbard U corrections in (semi-)local DFT is moti-


<!-- doc_7ed5f0ce8489:p032:b013 | body_candidate | candidate_not_approved -->

vated by the mitigation of SIE, which have been linked to the spurious global deviation from


<!-- doc_7ed5f0ce8489:p032:b014 | body_candidate | candidate_not_approved -->

PWL of the total energy with respect to fractional addition or removal of electronic charge q


<!-- doc_7ed5f0ce8489:p032:b015 | body_candidate | candidate_not_approved -->

to the entire system.12,15,132 However, a study by Zhao et al. indicates that (shell-averaged)


<!-- doc_7ed5f0ce8489:p032:b016 | body_candidate | candidate_not_approved -->

U corrections to TM d shells might be unfit for this purpose for a wide range of TM/ligand


<!-- doc_7ed5f0ce8489:p032:b017 | body_candidate | candidate_not_approved -->

combinations when the Hubbard U parameters are derived from LR-cDFT.15


<!-- doc_7ed5f0ce8489:p032:b018 | body_candidate | candidate_not_approved -->

Thus, to directly benchmark the performance of orbital-resolved DFT+U, we explicitly


<!-- doc_7ed5f0ce8489:p032:b019 | body_candidate | candidate_not_approved -->

determine the global curvature following the approach presented in Ref. 15. For our anal-


<!-- doc_7ed5f0ce8489:p032:b020 | body_candidate | candidate_not_approved -->

ysis, we chose the strongest ligand complex [Fe(CNH)6]q+ and perform several fixed-charge


<!-- doc_7ed5f0ce8489:p032:b021 | body_candidate | candidate_not_approved -->

calculations where the total charge is varied between q = 2 and q = 3 in increments of


<!-- doc_7ed5f0ce8489:p032:b022 | body_candidate | candidate_not_approved -->

0.1e−. A useful metric to assess a functional’s deviation from PWL is given by Edev, which


<!-- doc_7ed5f0ce8489:p032:b023 | body_candidate | candidate_not_approved -->

is computed by subtracting the DFT total energy of a fractional charge calculation from


<!-- doc_7ed5f0ce8489:p032:b024 | body_candidate | candidate_not_approved -->

the linear interpolation between the energies of the integer-charge endpoints Etot(q = 2) and


<!-- doc_7ed5f0ce8489:p032:b025 | body_candidate | candidate_not_approved -->

32


## PDF第33页 · article


<!-- doc_7ed5f0ce8489:p033:b011 | table_candidate | hold -->

LS (S = 0)


<!-- doc_7ed5f0ce8489:p033:b023 | body_candidate | hold -->

HS (S = 2)
PBE
PBE+U
PBE+Ut2g
PBE+Ut2g + Ueg


<!-- doc_7ed5f0ce8489:p033:b009 | body_candidate | candidate_not_approved -->

0.4


<!-- doc_7ed5f0ce8489:p033:b021 | body_candidate | candidate_not_approved -->

0.4


<!-- doc_7ed5f0ce8489:p033:b008 | body_candidate | candidate_not_approved -->

0.3


<!-- doc_7ed5f0ce8489:p033:b020 | body_candidate | candidate_not_approved -->

0.3


<!-- doc_7ed5f0ce8489:p033:b007 | body_candidate | candidate_not_approved -->

0.2


<!-- doc_7ed5f0ce8489:p033:b019 | body_candidate | candidate_not_approved -->

0.2


<!-- doc_7ed5f0ce8489:p033:b006 | body_candidate | candidate_not_approved -->

0.1


<!-- doc_7ed5f0ce8489:p033:b018 | body_candidate | candidate_not_approved -->

0.1


<!-- doc_7ed5f0ce8489:p033:b010 | body_candidate | hold -->

Edev (eV)


<!-- doc_7ed5f0ce8489:p033:b022 | table_candidate | hold -->

Edev (eV)


<!-- doc_7ed5f0ce8489:p033:b005 | body_candidate | candidate_not_approved -->

0.0


<!-- doc_7ed5f0ce8489:p033:b017 | body_candidate | candidate_not_approved -->

0.0


<!-- doc_7ed5f0ce8489:p033:b004 | body_candidate | candidate_not_approved -->

-0.1


<!-- doc_7ed5f0ce8489:p033:b016 | body_candidate | candidate_not_approved -->

-0.1


<!-- doc_7ed5f0ce8489:p033:b003 | body_candidate | candidate_not_approved -->

-0.2


<!-- doc_7ed5f0ce8489:p033:b015 | body_candidate | candidate_not_approved -->

-0.2


<!-- doc_7ed5f0ce8489:p033:b002 | body_candidate | candidate_not_approved -->

-0.3


<!-- doc_7ed5f0ce8489:p033:b014 | body_candidate | candidate_not_approved -->

-0.3


<!-- doc_7ed5f0ce8489:p033:b001 | body_candidate | candidate_not_approved -->

-0.4


<!-- doc_7ed5f0ce8489:p033:b013 | body_candidate | candidate_not_approved -->

-0.4


<!-- doc_7ed5f0ce8489:p033:b000 | body_candidate | hold -->

2.0
2.2
2.4
2.6
2.8
3.0
q +


<!-- doc_7ed5f0ce8489:p033:b012 | body_candidate | hold -->

2.0
2.2
2.4
2.6
2.8
3.0
q +


<!-- doc_7ed5f0ce8489:p033:b024 | caption_candidate | candidate_not_approved -->

Figure 7:
Deviation from piecewise linearity of the total energy upon fractional addi-
tion/removal of charge of [Fe(CNH)6](q+) in low-spin (left) and high-spin (right) configu-
rations. Note that the data points of PBE+Ut2g and PBE+Ut2g +Ueg overlap in the LS case.


<!-- doc_7ed5f0ce8489:p033:b025 | body_candidate | candidate_not_approved -->

Etot(q = 3). Note that this explicit approach differs from the method employed by Mari-


<!-- doc_7ed5f0ce8489:p033:b026 | body_candidate | candidate_not_approved -->

ano et al., who approximate Edev using a cubic interpolation parameterized by the energy


<!-- doc_7ed5f0ce8489:p033:b027 | body_candidate | candidate_not_approved -->

difference ∆Eq = Etot(q = 2) −Etot(q = 3) and the HOMO and LUMO eigenvalues of the


<!-- doc_7ed5f0ce8489:p033:b028 | body_candidate | candidate_not_approved -->

integer-charge system.76


<!-- doc_7ed5f0ce8489:p033:b029 | caption_candidate | candidate_not_approved -->

Figure 7 shows that while shell-averaged Hubbard U corrections markedly reduce the


<!-- doc_7ed5f0ce8489:p033:b030 | body_candidate | candidate_not_approved -->

deviation from PWL of HS [Fe(CNH)6]q+, the global curvature of the LS compound is


<!-- doc_7ed5f0ce8489:p033:b031 | body_candidate | candidate_not_approved -->

not eased. In fact, in the LS case the typical convex-shaped FCE displayed by bare PBE


<!-- doc_7ed5f0ce8489:p033:b032 | body_candidate | candidate_not_approved -->

is transformed into a concave one of similar magnitude. In contrast, the orbital-resolved


<!-- doc_7ed5f0ce8489:p033:b033 | body_candidate | candidate_not_approved -->

corrections reduce the deviation from PWL by an order of magnitude for both the LS and


<!-- doc_7ed5f0ce8489:p033:b034 | body_candidate | candidate_not_approved -->

the HS configurations. It is worth noting that the remaining curvature barely differs between


<!-- doc_7ed5f0ce8489:p033:b035 | body_candidate | candidate_not_approved -->

manifold I (+Ut2g only) and manifold II (+Ut2g + Ueg). Again, this observation is likely


<!-- doc_7ed5f0ce8489:p033:b036 | body_candidate | candidate_not_approved -->

related to the low numerical value of the Ueg parameters, which further supports the previous


<!-- doc_7ed5f0ce8489:p033:b037 | body_candidate | candidate_not_approved -->

assumption that the primary contributor to the FCE is the rather localized t2g manifold. For


<!-- doc_7ed5f0ce8489:p033:b038 | body_candidate | candidate_not_approved -->

the same reason, applying U corrections to ligand orbitals like C-p is unlikely to significantly


<!-- doc_7ed5f0ce8489:p033:b039 | body_candidate | candidate_not_approved -->

affect the FCE.


<!-- doc_7ed5f0ce8489:p033:b040 | body_candidate | candidate_not_approved -->

33


## PDF第34页 · article


<!-- doc_7ed5f0ce8489:p034:b000 | body_candidate | candidate_not_approved -->

4.3
The importance of correcting ligand states in β-MnO2


<!-- doc_7ed5f0ce8489:p034:b001 | body_candidate | candidate_not_approved -->

Unlike in TM sulfides, partially filled d shells of TM oxides are a frequent target for on-site


<!-- doc_7ed5f0ce8489:p034:b002 | body_candidate | candidate_not_approved -->

corrections (see the discussion e.g. in Ref. 73). While Mott-Hubbard insulators such as


<!-- doc_7ed5f0ce8489:p034:b003 | body_candidate | candidate_not_approved -->

the prototypical w¨ustite (FeO) present an energy gap separating different d states, so-called


<!-- doc_7ed5f0ce8489:p034:b004 | body_candidate | candidate_not_approved -->

charge-transfer insulators, often involving highly oxidized and/or heavy TM species, exhibit


<!-- doc_7ed5f0ce8489:p034:b005 | body_candidate | candidate_not_approved -->

O-2p →d band gaps.133 The significant fraction of electrons localized on O-2p orbitals adds


<!-- doc_7ed5f0ce8489:p034:b006 | body_candidate | candidate_not_approved -->

complexity to the definition of the Hubbard manifold for DFT+U calculations, as studied


<!-- doc_7ed5f0ce8489:p034:b007 | body_candidate | candidate_not_approved -->

below for the case of β-MnO2.


<!-- doc_7ed5f0ce8489:p034:b008 | body_candidate | candidate_not_approved -->

Crystallizing in the rutile structure (space group P42/mnm), β-MnO2 displays a complex


<!-- doc_7ed5f0ce8489:p034:b009 | body_candidate | candidate_not_approved -->

helical (screw-type spiral) antiferromagnetic (AFM) ordering below TN = 92 K.134 As done


<!-- doc_7ed5f0ce8489:p034:b010 | body_candidate | candidate_not_approved -->

here, this ordering can be approximated by a collinear arrangement of the Mn4+ ions along


<!-- doc_7ed5f0ce8489:p034:b011 | body_candidate | candidate_not_approved -->

[001], referred to as A1-AFM.69 Considerable uncertainty surrounds the electronic properties


<!-- doc_7ed5f0ce8489:p034:b012 | body_candidate | candidate_not_approved -->

of β-MnO2. Sato et al. measured a large electrical resistivity at 0.3 K, suggesting insulating


<!-- doc_7ed5f0ce8489:p034:b013 | body_candidate | candidate_not_approved -->

behavior.134 However, the magnitude of the band gap has not been yet determined with uni-


<!-- doc_7ed5f0ce8489:p034:b014 | body_candidate | candidate_not_approved -->

versally accepted accuracy. Mid-twentieth-century works reported narrow band gaps around


<!-- doc_7ed5f0ce8489:p034:b015 | body_candidate | candidate_not_approved -->

0.26 −0.28 eV,135,136 while more recent optical absorption studies reported much larger val-


<!-- doc_7ed5f0ce8489:p034:b016 | body_candidate | candidate_not_approved -->

ues ranging from 1.5 eV (nanocacti and nanorods)137 to 2.0 eV for β-MnO2 nanostructures


<!-- doc_7ed5f0ce8489:p034:b017 | body_candidate | candidate_not_approved -->

grown on fluorine-doped tin oxide.138 These results align with a reported hybrid functional


<!-- doc_7ed5f0ce8489:p034:b018 | body_candidate | candidate_not_approved -->

DFT (PBE0) value of 1.5 eV, but not with a prediction of the closely related HSE03 func-


<!-- doc_7ed5f0ce8489:p034:b019 | body_candidate | candidate_not_approved -->

tional (0.6 eV).139 Previous works employing the shell-averaged DFT+U approach suggest


<!-- doc_7ed5f0ce8489:p034:b020 | body_candidate | candidate_not_approved -->

that a band gap is not opened unless the Mn-d states are corrected using U values larger


<!-- doc_7ed5f0ce8489:p034:b021 | body_candidate | candidate_not_approved -->

than 6 eV.54,139 In general, the calculated properties are sensitive to the choice of projector


<!-- doc_7ed5f0ce8489:p034:b022 | body_candidate | candidate_not_approved -->

functions. For instance, NAO projectors stabilize a ferromagnetic ordering, whereas OAO


<!-- doc_7ed5f0ce8489:p034:b023 | body_candidate | candidate_not_approved -->

projectors favor the expected A1-AFM ordering.54 Only by adding inter-site V between


<!-- doc_7ed5f0ce8489:p034:b024 | body_candidate | candidate_not_approved -->

Mn-d and O-p states54 or Hund’s J corrections,140 small gaps ranging from 0.25 to 0.32 eV


<!-- doc_7ed5f0ce8489:p034:b025 | body_candidate | candidate_not_approved -->

emerge. A band gap of 0.8 eV was also obtained83 with the anisotropic DFT+U+J approach


<!-- doc_7ed5f0ce8489:p034:b026 | body_candidate | candidate_not_approved -->

of Czy˙zyk and Sawatzky. In this method, shell-averaged Hubbard U and J corrections are


<!-- doc_7ed5f0ce8489:p034:b027 | body_candidate | candidate_not_approved -->

34


## PDF第35页 · article


<!-- doc_7ed5f0ce8489:p035:b000 | body_candidate | candidate_not_approved -->

augmented with orbital-resolved Umm′ and Jmm′ matrices parameterized from summation re-


<!-- doc_7ed5f0ce8489:p035:b001 | body_candidate | candidate_not_approved -->

lations involving Slater integrals of atomic Hartree-Fock calculations.80 This approach thus


<!-- doc_7ed5f0ce8489:p035:b002 | body_candidate | candidate_not_approved -->

differs from the here-presented scheme, which does not rely on model systems like the free


<!-- doc_7ed5f0ce8489:p035:b003 | body_candidate | candidate_not_approved -->

atom and includes intra-manifold screening effects, such as t2g ↔eg.


<!-- doc_7ed5f0ce8489:p035:b004 | body_candidate | candidate_not_approved -->

The wide range of band gap values reported in both the theoretical and experimental


<!-- doc_7ed5f0ce8489:p035:b005 | body_candidate | candidate_not_approved -->

literature underscores the pressing need for a more profound understanding of the insulat-


<!-- doc_7ed5f0ce8489:p035:b006 | body_candidate | candidate_not_approved -->

ing behavior of β-MnO2. Considering the charge-transfer nature of the band gap and the


<!-- doc_7ed5f0ce8489:p035:b007 | body_candidate | candidate_not_approved -->

coexistence of relatively localized and strongly hybridized states in both the Mn-d shell and


<!-- doc_7ed5f0ce8489:p035:b008 | body_candidate | candidate_not_approved -->

the O-p shell, orbital-resolved DFT+U calculations offer a promising starting point. In the


<!-- doc_7ed5f0ce8489:p035:b009 | body_candidate | candidate_not_approved -->

interest of comparability, our calculations are carried out using a setup equivalent to that of


<!-- doc_7ed5f0ce8489:p035:b010 | body_candidate | candidate_not_approved -->

Ref. 54, imposing the A1-AFM ordering in a 2 × 2 × 2 supercell containing 48 atoms and


<!-- doc_7ed5f0ce8489:p035:b011 | body_candidate | candidate_not_approved -->

considering once again different Hubbard manifolds.


<!-- doc_7ed5f0ce8489:p035:b012 | caption_candidate | candidate_not_approved -->

Table 5: Comparison of equilibrium properties of A1-AFM β-MnO2 obtained from PBEsol
without and with various Hubbard corrections.
U1 and U2 refer to various parameteri-
zations of the PBEsol+U approach, while V is the inter-site Hubbard parameter of the
PBEsol+U+V approach. a and c are the lattice parameters, V0 is the unit cell volume,
and Eg is the band gap value. All the presented results (including those from Ref.54) were
obtained using OAO projectors.


<!-- doc_7ed5f0ce8489:p035:b014 | body_candidate | candidate_not_approved -->

(Ref. 54)
+U Mn+V Mn−O


<!-- doc_7ed5f0ce8489:p035:b013 | body_candidate | hold -->

PBEsol
+U Mn
t2g
+U Mn
t2g + U O
pz
+U Mn


<!-- doc_7ed5f0ce8489:p035:b015 | body_candidate | candidate_not_approved -->

(Ref. 54)
Expt.


<!-- doc_7ed5f0ce8489:p035:b016 | body_candidate | hold -->

U1 (eV)
—
1.59
1.64
6.34
6.76
—


<!-- doc_7ed5f0ce8489:p035:b017 | body_candidate | hold -->

U2/V (eV)
—
—
4.62
—
(0.99, 1.10)
—


<!-- doc_7ed5f0ce8489:p035:b018 | body_candidate | hold -->

a (˚A)
4.37
4.37
4.38
4.40
4.39
4.40141


<!-- doc_7ed5f0ce8489:p035:b019 | body_candidate | hold -->

c (˚A)
2.83
2.86
2.88
2.94
2.92
2.88141


<!-- doc_7ed5f0ce8489:p035:b020 | body_candidate | hold -->

V0 (˚A3)
54.68
54.64
55.26
57.07
56.35
55.79141


<!-- doc_7ed5f0ce8489:p035:b021 | body_candidate | hold -->

Eg (eV)
0.00
0.00
1.01
0.02
0.32
0.26,135


<!-- doc_7ed5f0ce8489:p035:b022 | body_candidate | candidate_not_approved -->

1.50,137 2.0138


<!-- doc_7ed5f0ce8489:p035:b023 | body_candidate | candidate_not_approved -->

The first manifold solely considers the t2g orbitals in order to single out the impact of


<!-- doc_7ed5f0ce8489:p035:b024 | body_candidate | candidate_not_approved -->

the localized Mn-d states. 6 As shown in Table 5, this correction only marginally influences


<!-- doc_7ed5f0ce8489:p035:b025 | body_candidate | candidate_not_approved -->

6Here, we use the t2g irreducible representation in spite of the actual D4h site symmetry of Mn4+ and
therefore neglect the small energetic splitting between the A1g, B1g and B2g representations.


<!-- doc_7ed5f0ce8489:p035:b026 | body_candidate | candidate_not_approved -->

35


## PDF第36页 · article


<!-- doc_7ed5f0ce8489:p036:b000 | caption_candidate | candidate_not_approved -->

Figure 8: Isosurface plot of the highest fully occupied KS band of A1-AFM β-MnO2 obtained
using PBEsol+U Mn
t2g , showing π interactions between O-pz and Mn-t2g orbitals. Mn atoms of
opposite spin-polarization are colored dark and light brown, O atoms are red. For clarity,
the interaction is only shown for one MnO6 octahedron.


<!-- doc_7ed5f0ce8489:p036:b001 | body_candidate | candidate_not_approved -->

the band gap or the structural properties in comparison to bare PBEsol. This observation


<!-- doc_7ed5f0ce8489:p036:b002 | body_candidate | candidate_not_approved -->

aligns with the modest value of U Mn
t2g = 1.59 eV, indicative of minimal local curvature due to


<!-- doc_7ed5f0ce8489:p036:b003 | body_candidate | candidate_not_approved -->

the t2g states. A much more significant improvement is achieved by considering the localized


<!-- doc_7ed5f0ce8489:p036:b004 | body_candidate | candidate_not_approved -->

O-pz orbitals (Figure 8). Correcting these states with a self-consistent Hubbard parameter


<!-- doc_7ed5f0ce8489:p036:b005 | body_candidate | candidate_not_approved -->

U O
pz = 4.62 eV (in addition to the U Mn
t2g correction) leads to an insulating gap of 1.01 eV.


<!-- doc_7ed5f0ce8489:p036:b006 | body_candidate | candidate_not_approved -->

Moreover, the lattice parameters approach their experimental values, resulting in an error


<!-- doc_7ed5f0ce8489:p036:b007 | body_candidate | candidate_not_approved -->

on the predicted cell volume smaller than 1%. Conversely, a shell-averaged U correction


<!-- doc_7ed5f0ce8489:p036:b008 | body_candidate | candidate_not_approved -->

as large as 6.34 eV for Mn-d states only results in less accurate cell parameters and a still


<!-- doc_7ed5f0ce8489:p036:b009 | body_candidate | candidate_not_approved -->

negligible band gap. This situation is only partly mended by the application of an additional


<!-- doc_7ed5f0ce8489:p036:b010 | body_candidate | candidate_not_approved -->

inter-site V parameter.54


<!-- doc_7ed5f0ce8489:p036:b011 | body_candidate | candidate_not_approved -->

The importance of including O-pz in the Hubbard manifold is evidenced by the PDOS


<!-- doc_7ed5f0ce8489:p036:b012 | body_candidate | candidate_not_approved -->

depicted in Figure 9. The states near the Fermi level exhibit notable O-p contributions,


<!-- doc_7ed5f0ce8489:p036:b013 | body_candidate | candidate_not_approved -->

regardless of the correction applied. These contributions primarily stem from localized pz


<!-- doc_7ed5f0ce8489:p036:b014 | body_candidate | candidate_not_approved -->

orbitals, which engage in π interactions with the Mn-t2g manifold (Figure 8). The other


<!-- doc_7ed5f0ce8489:p036:b015 | body_candidate | candidate_not_approved -->

two p orbitals are subject to sp2 hybridization and contribute to the formation of the lower-


<!-- doc_7ed5f0ce8489:p036:b016 | body_candidate | candidate_not_approved -->

lying σ MOs in conjunction with Mn-eg states. This observation underscores that applying


<!-- doc_7ed5f0ce8489:p036:b017 | body_candidate | candidate_not_approved -->

shell-averaged U corrections to the entire O-p shell would weaken the σ bonds and lead to


<!-- doc_7ed5f0ce8489:p036:b018 | body_candidate | candidate_not_approved -->

36


## PDF第37页 · article


<!-- doc_7ed5f0ce8489:p037:b001 | body_candidate | hold -->

Mn1-t2g
Mn1-eg
Mn2-t2g
Mn2-eg
O-s+p


<!-- doc_7ed5f0ce8489:p037:b000 | table_candidate | hold -->

PBEsol


<!-- doc_7ed5f0ce8489:p037:b008 | body_candidate | hold -->

PDOS (arb. units)


<!-- doc_7ed5f0ce8489:p037:b002 | table_candidate | hold -->

UMn


<!-- doc_7ed5f0ce8489:p037:b003 | table_candidate | hold -->

t2g


<!-- doc_7ed5f0ce8489:p037:b005 | table_candidate | hold -->

UMn


<!-- doc_7ed5f0ce8489:p037:b006 | table_candidate | hold -->

t2g + UO


<!-- doc_7ed5f0ce8489:p037:b007 | table_candidate | hold -->

pz


<!-- doc_7ed5f0ce8489:p037:b004 | body_candidate | hold -->

-8
-6
-4
-2
0
2
4
E
EVBM (eV)


<!-- doc_7ed5f0ce8489:p037:b009 | caption_candidate | candidate_not_approved -->

Figure 9: Stacked spin-resolved PDOS of the A1-AFM collinear ordering of β-MnO2 com-
puted with PBEsol and two types of orbital-resolved U corrections. Metallic behavior is
observed when using PBEsol and PBEsol+U Mn
t2g , whereas an insulating character is obtained
with PBEsol+U Mn
t2g + U O
pz. On each panel, the upper and lower subpannels correspond to the
spin-up and spin-down channels, respectively.


<!-- doc_7ed5f0ce8489:p037:b010 | body_candidate | candidate_not_approved -->

Mn-O underbinding. For the same reason, applying corrections to the Mn-eg states is neither


<!-- doc_7ed5f0ce8489:p037:b011 | body_candidate | candidate_not_approved -->

required nor useful.


<!-- doc_7ed5f0ce8489:p037:b012 | body_candidate | candidate_not_approved -->

In conclusion, the orbital-resolved approach pinpoints deviations from PWL in the lo-


<!-- doc_7ed5f0ce8489:p037:b013 | body_candidate | candidate_not_approved -->

calized O-pz orbitals as the potential root-cause of the absence of a band gap in β-MnO2


<!-- doc_7ed5f0ce8489:p037:b014 | body_candidate | candidate_not_approved -->

when using DFT with semi-local functionals. This outcome underscores the frequently over-


<!-- doc_7ed5f0ce8489:p037:b015 | body_candidate | candidate_not_approved -->

looked significance of ligand orbitals in electronic localization and establishes a foundation


<!-- doc_7ed5f0ce8489:p037:b016 | body_candidate | candidate_not_approved -->

for future investigations. Again, achieving more comprehensive descriptions of this intricate


<!-- doc_7ed5f0ce8489:p037:b017 | body_candidate | candidate_not_approved -->

charge-transfer insulator could entail incorporating the orbital-resolved U approach alongside


<!-- doc_7ed5f0ce8489:p037:b018 | body_candidate | candidate_not_approved -->

inter-site V and unlike-spin Hund’s J terms.


<!-- doc_7ed5f0ce8489:p037:b019 | body_candidate | candidate_not_approved -->

37


## PDF第38页 · article


<!-- doc_7ed5f0ce8489:p038:b000 | body_candidate | candidate_not_approved -->

5
Outlook: orbital-resolved inter-site Hubbard inter-


<!-- doc_7ed5f0ce8489:p038:b001 | body_candidate | candidate_not_approved -->

actions?


<!-- doc_7ed5f0ce8489:p038:b002 | body_candidate | candidate_not_approved -->

Hubbard U corrections are primarily designed to mitigate the FCE in KS states exhibiting


<!-- doc_7ed5f0ce8489:p038:b003 | body_candidate | candidate_not_approved -->

strong atomic-like character, that is, at the on-site level. Orbitals involved in strong inter-


<!-- doc_7ed5f0ce8489:p038:b004 | body_candidate | candidate_not_approved -->

atomic hybridization should not be corrected using U terms. This limitation is a consequence


<!-- doc_7ed5f0ce8489:p038:b005 | body_candidate | candidate_not_approved -->

of the one-center projectors that are typically used to determine the occupation numbers for


<!-- doc_7ed5f0ce8489:p038:b006 | body_candidate | candidate_not_approved -->

the Hubbard U energy functional, which inherently lack the ability to adequately represent


<!-- doc_7ed5f0ce8489:p038:b007 | body_candidate | candidate_not_approved -->

localization on hybrid (i.e., molecular) orbitals.
To counteract the FCE within covalent


<!-- doc_7ed5f0ce8489:p038:b008 | body_candidate | candidate_not_approved -->

environments, the extended DFT+U +V framework was introduced in Ref. 53, where con-


<!-- doc_7ed5f0ce8489:p038:b009 | body_candidate | candidate_not_approved -->

ventional shell-averaged U corrections are augmented with an inter-site term scaled by a


<!-- doc_7ed5f0ce8489:p038:b010 | body_candidate | candidate_not_approved -->

Hubbard parameter V in a way that restores ligand hybridization through two-center (dual)


<!-- doc_7ed5f0ce8489:p038:b011 | body_candidate | candidate_not_approved -->

occupation numbers. However, although the +V correction often improves the predictions


<!-- doc_7ed5f0ce8489:p038:b012 | body_candidate | candidate_not_approved -->

of electronic and structural properties compared to plain DFT+U, the results presented for


<!-- doc_7ed5f0ce8489:p038:b013 | body_candidate | candidate_not_approved -->

FeS2 and MnO2 exemplify that it only partially mitigates the impact of shell-averaged U


<!-- doc_7ed5f0ce8489:p038:b014 | body_candidate | candidate_not_approved -->

corrections. Specifically, inter-site terms cannot rectify a substantial bias in the total energy


<!-- doc_7ed5f0ce8489:p038:b015 | body_candidate | candidate_not_approved -->

arising from on-site terms since the values of U (for first-row TM elements) are typically


<!-- doc_7ed5f0ce8489:p038:b016 | body_candidate | candidate_not_approved -->

between 4 and 10 eV, which is several times greater than typical values of V , which amount


<!-- doc_7ed5f0ce8489:p038:b017 | body_candidate | candidate_not_approved -->

to ≈1 eV. For instance, the Hubbard U and V parameters of the strong-field molecular


<!-- doc_7ed5f0ce8489:p038:b018 | body_candidate | candidate_not_approved -->

complex [Fe(CNH)6]2+ from Sec. 4 are 8.42 (for Fe-3d states) and 1.12 eV (between Fe-3d


<!-- doc_7ed5f0ce8489:p038:b019 | body_candidate | candidate_not_approved -->

and C-2p states) for the LS configuration, and 6.57 and 1.11 eV for the HS configuration,


<!-- doc_7ed5f0ce8489:p038:b020 | body_candidate | candidate_not_approved -->

respectively. Applying these parameters, one obtains an adiabatic spin energy difference


<!-- doc_7ed5f0ce8489:p038:b021 | body_candidate | candidate_not_approved -->

∆EH−L = −0.42 eV that erroneously suggests a HS ground state for [Fe(CNH)6]2+ (the


<!-- doc_7ed5f0ce8489:p038:b022 | body_candidate | candidate_not_approved -->

CASPT2/CC reference is +2.82 eV, see Figure 6).


<!-- doc_7ed5f0ce8489:p038:b023 | body_candidate | candidate_not_approved -->

Given that the majority of spurious contributions to the total energy arise from the


<!-- doc_7ed5f0ce8489:p038:b024 | body_candidate | candidate_not_approved -->

shell-averaged form of U, the implementation of orbital-resolved DFT+U+V is an intriguing


<!-- doc_7ed5f0ce8489:p038:b025 | body_candidate | candidate_not_approved -->

prospect, as already hinted in the concluding remarks of Ref. 53. This extension could ex-


<!-- doc_7ed5f0ce8489:p038:b026 | body_candidate | candidate_not_approved -->

38


## PDF第39页 · article


<!-- doc_7ed5f0ce8489:p039:b000 | body_candidate | candidate_not_approved -->

ert precise control over electron localization on molecular orbitals, which could be achieved


<!-- doc_7ed5f0ce8489:p039:b001 | body_candidate | candidate_not_approved -->

through individual Hubbard V IJ
ij
parameters. Moreover, such highly tailored but still fully


<!-- doc_7ed5f0ce8489:p039:b002 | body_candidate | candidate_not_approved -->

first-principles corrections should allow to eliminate potential conflicts arising from the si-


<!-- doc_7ed5f0ce8489:p039:b003 | body_candidate | candidate_not_approved -->

multaneous treatment of orbitals by both U and V terms. With regard to the compounds


<!-- doc_7ed5f0ce8489:p039:b004 | body_candidate | candidate_not_approved -->

discussed in the present work, the orbital-resolved U corrections of the localized tg/t2g or-


<!-- doc_7ed5f0ce8489:p039:b005 | body_candidate | candidate_not_approved -->

bitals could be augmented by V terms specific to the interaction of eg with neighboring


<!-- doc_7ed5f0ce8489:p039:b006 | body_candidate | candidate_not_approved -->

ligand orbitals. Note that orbital-resolved inter-site V parameters are readily obtained as a


<!-- doc_7ed5f0ce8489:p039:b007 | body_candidate | candidate_not_approved -->

by-product of the calculation of U parameters within the generalized LR-cDFT approach.


<!-- doc_7ed5f0ce8489:p039:b008 | body_candidate | candidate_not_approved -->

However, practical calculations with this fully-resolved approach would require the a priori


<!-- doc_7ed5f0ce8489:p039:b009 | body_candidate | candidate_not_approved -->

assignment of two-center occupation numbers to specific MOs, which involves additional


<!-- doc_7ed5f0ce8489:p039:b010 | body_candidate | candidate_not_approved -->

preparatory effort.
Desirable will be the conception and implementation of appropriate


<!-- doc_7ed5f0ce8489:p039:b011 | body_candidate | candidate_not_approved -->

automation workflows in supporting tools such as AiiDA.142,143 Alternatively, a simplified


<!-- doc_7ed5f0ce8489:p039:b012 | body_candidate | candidate_not_approved -->

approach could involve using the Hubbard V correction in its current (averaged) form while


<!-- doc_7ed5f0ce8489:p039:b013 | body_candidate | candidate_not_approved -->

retaining the orbital-dependence of U. This would serve as a pragmatic ad-hoc solution to


<!-- doc_7ed5f0ce8489:p039:b014 | body_candidate | candidate_not_approved -->

the issues of U at the expense of consistency.


<!-- doc_7ed5f0ce8489:p039:b015 | body_candidate | candidate_not_approved -->

Another avenue for extension pertains to Hund’s J corrections, whose combination with


<!-- doc_7ed5f0ce8489:p039:b016 | body_candidate | candidate_not_approved -->

the orbital-resolved U should be straightforward. Such ‘unlike-spin’ terms play a pivotal role


<!-- doc_7ed5f0ce8489:p039:b017 | body_candidate | candidate_not_approved -->

in addressing the fractional spin error that occurs in systems characterized by significant


<!-- doc_7ed5f0ce8489:p039:b018 | body_candidate | candidate_not_approved -->

magnetic coupling.50,62,75,84,132,144,145


<!-- doc_7ed5f0ce8489:p039:b019 | body_candidate | candidate_not_approved -->

6
Conclusions


<!-- doc_7ed5f0ce8489:p039:b020 | body_candidate | candidate_not_approved -->

In this study, we have introduced an orbital-resolved generalization of the DFT+U functional


<!-- doc_7ed5f0ce8489:p039:b021 | body_candidate | candidate_not_approved -->

originally formulated by Dudarev et al.. Our implementation is agnostic about the specific


<!-- doc_7ed5f0ce8489:p039:b022 | body_candidate | candidate_not_approved -->

nature of the Hubbard projectors employed and maintains full invariance against basis vec-


<!-- doc_7ed5f0ce8489:p039:b023 | body_candidate | candidate_not_approved -->

tor rotations. As a result, calculations involving forces and stresses require no adjustments


<!-- doc_7ed5f0ce8489:p039:b024 | body_candidate | candidate_not_approved -->

stemming from this expansion. The true potential of the scheme emerges when the required


<!-- doc_7ed5f0ce8489:p039:b025 | body_candidate | candidate_not_approved -->

39


## PDF第40页 · article


<!-- doc_7ed5f0ce8489:p040:b000 | body_candidate | candidate_not_approved -->

Hubbard parameters are derived from first principles. For this purpose, we have employed an


<!-- doc_7ed5f0ce8489:p040:b001 | body_candidate | candidate_not_approved -->

adapted version of the LR-cDFT approach, enabling perturbative calculations with orbital


<!-- doc_7ed5f0ce8489:p040:b002 | body_candidate | candidate_not_approved -->

resolution. This approach intrinsically incorporates intra-shell screening, which often causes


<!-- doc_7ed5f0ce8489:p040:b003 | body_candidate | candidate_not_approved -->

orbital-resolved U parameters to be significantly smaller than their shell-averaged counter-


<!-- doc_7ed5f0ce8489:p040:b004 | body_candidate | candidate_not_approved -->

parts. Provided a proper selection of the target manifold, the orbital resolution therefore


<!-- doc_7ed5f0ce8489:p040:b005 | body_candidate | candidate_not_approved -->

enables a more surgical use of DFT+U that avoids overcorrections, as comparative calcula-


<!-- doc_7ed5f0ce8489:p040:b006 | body_candidate | candidate_not_approved -->

tions of six Fe(II) molecular hexacomplexes as well as of the charge-transfer insulators pyrite


<!-- doc_7ed5f0ce8489:p040:b007 | body_candidate | candidate_not_approved -->

and pyrolusite underscore.


<!-- doc_7ed5f0ce8489:p040:b008 | body_candidate | candidate_not_approved -->

For instance, the orbital-resolved approach effectively addresses the bias in adiabatic spin


<!-- doc_7ed5f0ce8489:p040:b009 | body_candidate | candidate_not_approved -->

energies towards HS states observed in shell-averaged DFT+U.76 Particularly noteworthy is


<!-- doc_7ed5f0ce8489:p040:b010 | body_candidate | candidate_not_approved -->

its success in accurately predicting spin energies across a diverse spectrum of Fe(II) hexa-


<!-- doc_7ed5f0ce8489:p040:b011 | body_candidate | candidate_not_approved -->

complexes, achieved through selective corrections of the highly localized t2g orbitals. Explicit


<!-- doc_7ed5f0ce8489:p040:b012 | body_candidate | candidate_not_approved -->

fractional charge calculations on Fe[CNH]6
2+ suggest that these improvements are not co-


<!-- doc_7ed5f0ce8489:p040:b013 | body_candidate | candidate_not_approved -->

incidental: the orbital-resolved approach reliably counteracts the spurious global curvature


<!-- doc_7ed5f0ce8489:p040:b014 | body_candidate | candidate_not_approved -->

of DFT with (semi-)local functionals with respect to the fractional addition or removal of


<!-- doc_7ed5f0ce8489:p040:b015 | body_candidate | candidate_not_approved -->

electrons, reducing the FCE by an order of magnitude. In contrast, shell-averaged Hub-


<!-- doc_7ed5f0ce8489:p040:b016 | body_candidate | candidate_not_approved -->

bard U corrections exhibit a mixed performance: while they effectively diminish the FCE


<!-- doc_7ed5f0ce8489:p040:b017 | body_candidate | candidate_not_approved -->

in the HS states, their efficacy wanes when addressing the LS states. Here, instead of rec-


<!-- doc_7ed5f0ce8489:p040:b018 | body_candidate | candidate_not_approved -->

tifying the FCE, the convex error characteristic of (semi-)local DFT is converted into a


<!-- doc_7ed5f0ce8489:p040:b019 | body_candidate | candidate_not_approved -->

comparably pronounced concave error. The results also suggest that a sole correction of the


<!-- doc_7ed5f0ce8489:p040:b020 | body_candidate | candidate_not_approved -->

localized t2g orbitals performs slightly better than a joint correction of t2g and the rather


<!-- doc_7ed5f0ce8489:p040:b021 | body_candidate | candidate_not_approved -->

hybridized eg manifold, even when using orbital-resolved U parameters. The superiority of


<!-- doc_7ed5f0ce8489:p040:b022 | body_candidate | candidate_not_approved -->

the orbital-resolved formulation over the shell-averaged approximation also extends to the


<!-- doc_7ed5f0ce8489:p040:b023 | body_candidate | candidate_not_approved -->

charge-transfer insulators FeS2 and β-MnO2. The correct non-magnetic ground state of the


<!-- doc_7ed5f0ce8489:p040:b024 | body_candidate | candidate_not_approved -->

former is only stabilized when orbital-resolved Hubbard parameters are used. The magni-


<!-- doc_7ed5f0ce8489:p040:b025 | body_candidate | candidate_not_approved -->

tude of the large experimental band gap of the latter can only be achieved by applying a


<!-- doc_7ed5f0ce8489:p040:b026 | body_candidate | candidate_not_approved -->

pinpointed Hubbard correction to the frontier O-pz orbitals, whereas standard Hubbard U


<!-- doc_7ed5f0ce8489:p040:b027 | body_candidate | candidate_not_approved -->

40


## PDF第41页 · article


<!-- doc_7ed5f0ce8489:p041:b000 | body_candidate | candidate_not_approved -->

corrections to the d shell of Mn fail to open a significant band gap.


<!-- doc_7ed5f0ce8489:p041:b001 | body_candidate | candidate_not_approved -->

As these examples illustrate, the success of the orbital-resolved formulation predom-


<!-- doc_7ed5f0ce8489:p041:b002 | body_candidate | candidate_not_approved -->

inantly originates from the exclusion of hybridized orbitals from the Hubbard manifold.


<!-- doc_7ed5f0ce8489:p041:b003 | body_candidate | candidate_not_approved -->

From a theoretical perspective, the necessity to exclude hybridized orbitals is rooted in the


<!-- doc_7ed5f0ce8489:p041:b004 | body_candidate | candidate_not_approved -->

very definition of U as an on-site term. However, practically implementing this definition


<!-- doc_7ed5f0ce8489:p041:b005 | body_candidate | candidate_not_approved -->

poses challenges, particularly given that many DFT+U investigations rely on atomic-like


<!-- doc_7ed5f0ce8489:p041:b006 | body_candidate | candidate_not_approved -->

orbitals as Hubbard projectors. This approach can lead to occupancy eigenvalues far from


<!-- doc_7ed5f0ce8489:p041:b007 | body_candidate | candidate_not_approved -->

0 or 1, especially in compounds featuring covalent bonds. These fractional values, however,


<!-- doc_7ed5f0ce8489:p041:b008 | body_candidate | candidate_not_approved -->

are not related to the electron self-interaction, as they arise from a one-center projector be-


<!-- doc_7ed5f0ce8489:p041:b009 | body_candidate | candidate_not_approved -->

ing applied to a two-center phenomenon, namely a molecular orbital. In such scenarios, the


<!-- doc_7ed5f0ce8489:p041:b010 | body_candidate | candidate_not_approved -->

orbital-resolved approach provides an ad-hoc solution that allows to circumvent the potential


<!-- doc_7ed5f0ce8489:p041:b011 | body_candidate | candidate_not_approved -->

conflict of on-site corrections with the intricacies of covalently bonded systems.


<!-- doc_7ed5f0ce8489:p041:b012 | body_candidate | candidate_not_approved -->

In a broader context, it is crucial to emphasize that the refined approach presented in this


<!-- doc_7ed5f0ce8489:p041:b013 | body_candidate | candidate_not_approved -->

work constitutes just one among various potent (Hubbard) corrections available to DFT. As


<!-- doc_7ed5f0ce8489:p041:b014 | body_candidate | candidate_not_approved -->

such, its effectiveness and ability to achieve consistent enhancements relies on a thoughtful


<!-- doc_7ed5f0ce8489:p041:b015 | body_candidate | candidate_not_approved -->

and technically well-executed application. In practical terms, this is achieved by adopting a


<!-- doc_7ed5f0ce8489:p041:b016 | body_candidate | candidate_not_approved -->

more nuanced strategy for the determination of Hubbard manifolds, tailored to the specific


<!-- doc_7ed5f0ce8489:p041:b017 | body_candidate | candidate_not_approved -->

Hubbard projectors employed. Such a strategy should consider localized ligand orbitals for


<!-- doc_7ed5f0ce8489:p041:b018 | body_candidate | candidate_not_approved -->

Hubbard corrections in situations where these act as frontier states. In addition, it might be


<!-- doc_7ed5f0ce8489:p041:b019 | body_candidate | candidate_not_approved -->

desirable to address the FCE in hybrid (i.e., molecular) orbitals. For this purpose, the use


<!-- doc_7ed5f0ce8489:p041:b020 | body_candidate | candidate_not_approved -->

of Wannier functions as Hubbard projectors or the adoption of an extended orbital-resolved


<!-- doc_7ed5f0ce8489:p041:b021 | body_candidate | candidate_not_approved -->

DFT+U+V approach should be contemplated. A pivotal aspect of our future investigations


<!-- doc_7ed5f0ce8489:p041:b022 | body_candidate | candidate_not_approved -->

will focus on developing a protocol to automate the choice of Hubbard manifolds based on


<!-- doc_7ed5f0ce8489:p041:b023 | body_candidate | candidate_not_approved -->

measurable criteria. This step aims to streamline and standardize the approach’s application,


<!-- doc_7ed5f0ce8489:p041:b024 | body_candidate | candidate_not_approved -->

ensuring its systematic and effective use across diverse systems and scenarios.


<!-- doc_7ed5f0ce8489:p041:b025 | body_candidate | candidate_not_approved -->

41


## PDF第42页 · article


<!-- doc_7ed5f0ce8489:p042:b000 | back_matter_candidate | hold -->

Acknowledgement


<!-- doc_7ed5f0ce8489:p042:b001 | back_matter_candidate | hold -->

We thank Louis Ponet for fruitful discussions. EM was funded by the Deutsche Forschungs-


<!-- doc_7ed5f0ce8489:p042:b002 | back_matter_candidate | hold -->

gemeinschaft (DFG, German Research Foundation) – Project No. 286518848 – RTG 2247


<!-- doc_7ed5f0ce8489:p042:b003 | back_matter_candidate | hold -->

QM3. IT and NM acknowledge support from the Swiss National Science Foundation (SNSF)


<!-- doc_7ed5f0ce8489:p042:b004 | back_matter_candidate | hold -->

through its National Centre of Competence in Research (NCCR) MARVEL (Grant No.


<!-- doc_7ed5f0ce8489:p042:b005 | back_matter_candidate | hold -->

205602). NM acknowledges funding from the U Bremen Excellence Chair programme. The


<!-- doc_7ed5f0ce8489:p042:b006 | back_matter_candidate | hold -->

authors also acknowledge the computing time granted by the Resource Allocation Board


<!-- doc_7ed5f0ce8489:p042:b007 | back_matter_candidate | hold -->

and provided on the supercomputers Lise and Emmy at NHR@ZIB and NHR@G¨ottingen as


<!-- doc_7ed5f0ce8489:p042:b008 | back_matter_candidate | hold -->

part of the NHR infrastructure (project hbc00053) and the Swiss National Supercomputing


<!-- doc_7ed5f0ce8489:p042:b009 | back_matter_candidate | hold -->

Centre (CSCS) under project No. s1073.


<!-- doc_7ed5f0ce8489:p042:b010 | body_candidate | candidate_not_approved -->

Supporting Information Available


<!-- doc_7ed5f0ce8489:p042:b011 | body_candidate | candidate_not_approved -->

Shifts of VBM and CBM KS eigenvalues in pyrite due to Hubbard corrections.


<!-- doc_7ed5f0ce8489:p042:b012 | references_candidate | hold -->

References


<!-- doc_7ed5f0ce8489:p042:b013 | references_candidate | hold -->

(1) Hohenberg, P.; Kohn, W. Inhomogeneous Electron Gas. Phys. Rev. 1964, 136, B864–


<!-- doc_7ed5f0ce8489:p042:b014 | references_candidate | hold -->

B871.


<!-- doc_7ed5f0ce8489:p042:b015 | references_candidate | hold -->

(2) Kohn, W.; Sham, L. J. Self-Consistent Equations Including Exchange and Correlation


<!-- doc_7ed5f0ce8489:p042:b016 | references_candidate | hold -->

Effects. Phys. Rev. 1965, 140, A1133–A1138.


<!-- doc_7ed5f0ce8489:p042:b017 | references_candidate | hold -->

(3) Hubbard, J. Electron correlations in narrow energy bands. Proc. R. Soc. A: Math.


<!-- doc_7ed5f0ce8489:p042:b018 | references_candidate | hold -->

Phys. 1963, 276, 238–257.


<!-- doc_7ed5f0ce8489:p042:b019 | references_candidate | hold -->

(4) Anisimov, V.; Zaanen, J.; Andersen, O. Band theory and Mott insulators: Hubbard


<!-- doc_7ed5f0ce8489:p042:b020 | references_candidate | hold -->

U instead of Stoner I. Phys. Rev. B 1991, 44, 943.


<!-- doc_7ed5f0ce8489:p042:b021 | references_candidate | hold -->

42


## PDF第43页 · article


<!-- doc_7ed5f0ce8489:p043:b000 | references_candidate | hold -->

(5) Anisimov, V. I.; Solovyev, I. V.; Korotin, M. A.; Czy˙zyk, M. T.; Sawatzky, G. A.


<!-- doc_7ed5f0ce8489:p043:b001 | references_candidate | hold -->

Density-functional theory and NiO photoemission spectra. Phys. Rev. B 1993, 48,


<!-- doc_7ed5f0ce8489:p043:b002 | references_candidate | hold -->

16929–16934.


<!-- doc_7ed5f0ce8489:p043:b003 | references_candidate | hold -->

(6) Liechtenstein, A. I.; Anisimov, V. I.; Zaanen, J. Density-functional theory and strong


<!-- doc_7ed5f0ce8489:p043:b004 | references_candidate | hold -->

interactions: Orbital ordering in Mott-Hubbard insulators. Phys. Rev. B 1995, 52,


<!-- doc_7ed5f0ce8489:p043:b005 | references_candidate | hold -->

R5467–R5470.


<!-- doc_7ed5f0ce8489:p043:b006 | references_candidate | hold -->

(7) Cococcioni, M. A LDA+U Study of Selected Iron Compounds. Ph.D. thesis, Interna-


<!-- doc_7ed5f0ce8489:p043:b007 | references_candidate | hold -->

tional School for Advanced Studies (SISSA), Trieste, 2002.


<!-- doc_7ed5f0ce8489:p043:b008 | references_candidate | hold -->

(8) Cococcioni, M.; de Gironcoli, S. Linear response approach to the calculation of the


<!-- doc_7ed5f0ce8489:p043:b009 | references_candidate | hold -->

effective interaction parameters in the LDA + U method. Phys. Rev. B 2005, 71,


<!-- doc_7ed5f0ce8489:p043:b010 | references_candidate | hold -->

035105.


<!-- doc_7ed5f0ce8489:p043:b011 | references_candidate | hold -->

(9) Dudarev, S. L.; Botton, G. A.; Savrasov, S. Y.; Humphreys, C. J.; Sutton, A. P.


<!-- doc_7ed5f0ce8489:p043:b012 | references_candidate | hold -->

Electron-energy-loss spectra and the structural stability of nickel oxide: An LSDA+U


<!-- doc_7ed5f0ce8489:p043:b013 | references_candidate | hold -->

study. Phys. Rev. B 1998, 57, 1505–1509.


<!-- doc_7ed5f0ce8489:p043:b014 | references_candidate | hold -->

(10) Perdew, J. P.; Parr, R. G.; Levy, M.; Balduz, J. L. Density-Functional Theory for


<!-- doc_7ed5f0ce8489:p043:b015 | references_candidate | hold -->

Fractional Particle Number: Derivative Discontinuities of the Energy. Phys. Rev. Lett.


<!-- doc_7ed5f0ce8489:p043:b016 | references_candidate | hold -->

1982, 49, 1691–1694.


<!-- doc_7ed5f0ce8489:p043:b017 | references_candidate | hold -->

(11) Yang, W.; Zhang, Y.; Ayers, P. W. Degenerate Ground States and a Fractional Num-


<!-- doc_7ed5f0ce8489:p043:b018 | references_candidate | hold -->

ber of Electrons in Density and Reduced Density Matrix Functional Theory. Phys.


<!-- doc_7ed5f0ce8489:p043:b019 | references_candidate | hold -->

Rev. Lett. 2000, 84, 5172–5175.


<!-- doc_7ed5f0ce8489:p043:b020 | references_candidate | hold -->

(12) Kulik, H. J.; Cococcioni, M.; Scherlis, D. A.; Marzari, N. Density Functional Theory


<!-- doc_7ed5f0ce8489:p043:b021 | references_candidate | hold -->

in Transition-Metal Chemistry: A Self-Consistent Hubbard U Approach. Phys. Rev.


<!-- doc_7ed5f0ce8489:p043:b022 | references_candidate | hold -->

Lett. 2006, 97, 103001.


<!-- doc_7ed5f0ce8489:p043:b023 | references_candidate | hold -->

43


## PDF第44页 · article


<!-- doc_7ed5f0ce8489:p044:b000 | references_candidate | hold -->

(13) Zhao, Q.; Kulik, H. J. Where Does the Density Localize in the Solid State? Divergent


<!-- doc_7ed5f0ce8489:p044:b001 | references_candidate | hold -->

Behavior for Hybrids and DFT+U. J. Chem. Theory Comput. 2018, 14, 670–683.


<!-- doc_7ed5f0ce8489:p044:b002 | references_candidate | hold -->

(14) Levy, M. Electron densities in search of Hamiltonians. Phys. Rev. A 1982, 26, 1200–


<!-- doc_7ed5f0ce8489:p044:b003 | references_candidate | hold -->

1208.


<!-- doc_7ed5f0ce8489:p044:b004 | references_candidate | hold -->

(15) Zhao, Q.; Ioannidis, E. I.; Kulik, H. J. Global and local curvature in density functional


<!-- doc_7ed5f0ce8489:p044:b005 | references_candidate | hold -->

theory. J. Chem. Phys. 2016, 145, 054109.


<!-- doc_7ed5f0ce8489:p044:b006 | references_candidate | hold -->

(16) Dabo, I.; Ferretti, A.; Poilvert, N.; Li, Y.; Marzari, N.; Cococcioni, M. Koopmans’


<!-- doc_7ed5f0ce8489:p044:b007 | references_candidate | hold -->

Condition for Density-Functional Theory. Phys. Rev. B 2010, 82, 115121.


<!-- doc_7ed5f0ce8489:p044:b008 | references_candidate | hold -->

(17) Borghi, G.; Ferretti, A.; Nguyen, N. L.; Dabo, I.; Marzari, N. Koopmans-Compliant


<!-- doc_7ed5f0ce8489:p044:b009 | references_candidate | hold -->

Functionals and Their Performance against Reference Molecular Data. Phys. Rev. B


<!-- doc_7ed5f0ce8489:p044:b010 | references_candidate | hold -->

2014, 90, 075135.


<!-- doc_7ed5f0ce8489:p044:b011 | references_candidate | hold -->

(18) Wang, L.; Maxisch, T.; Ceder, G. Oxidation energies of transition metal oxides within


<!-- doc_7ed5f0ce8489:p044:b012 | references_candidate | hold -->

the GGA+U framework. Phys. Rev. B 2006, 73, 195107.


<!-- doc_7ed5f0ce8489:p044:b013 | references_candidate | hold -->

(19) Le Bacq, O.; Pasturel, A.; Bengone, O. Impact on electronic correlations on the struc-


<!-- doc_7ed5f0ce8489:p044:b014 | references_candidate | hold -->

tural stability, magnetism, and voltage of LiCoPO4 battery. Phys. Rev. B 2004, 69,


<!-- doc_7ed5f0ce8489:p044:b015 | references_candidate | hold -->

245107.


<!-- doc_7ed5f0ce8489:p044:b016 | references_candidate | hold -->

(20) Aykol, M.; Wolverton, C. Local environment dependent GGA+U method for accurate


<!-- doc_7ed5f0ce8489:p044:b017 | references_candidate | hold -->

thermochemistry of transition metal compounds. Phys. Rev. B 2014, 90, 115105.


<!-- doc_7ed5f0ce8489:p044:b018 | references_candidate | hold -->

(21) Isaacs, E.; Marianetti, C. Compositional phase stability of strongly correlated electron


<!-- doc_7ed5f0ce8489:p044:b019 | references_candidate | hold -->

materials within DFT+U. Phys. Rev. B 2017, 95, 045141.


<!-- doc_7ed5f0ce8489:p044:b020 | references_candidate | hold -->

(22) Dederichs, P. H.; Bl¨ugel, S.; Zeller, R.; Akai, H. Ground States of Constrained Systems:


<!-- doc_7ed5f0ce8489:p044:b021 | references_candidate | hold -->

Application to Cerium Impurities. Phys. Rev. Lett. 1984, 53, 2512–2515.


<!-- doc_7ed5f0ce8489:p044:b022 | references_candidate | hold -->

(23) McMahan, A.; Martin, R.; Satpathy, S. Calculated effective Hamiltonian for La2CuO4


<!-- doc_7ed5f0ce8489:p044:b023 | references_candidate | hold -->

and solution in the impurity Anderson approximation. Phys. Rev. B 1988, 38, 6650.


<!-- doc_7ed5f0ce8489:p044:b024 | references_candidate | hold -->

44


## PDF第45页 · article


<!-- doc_7ed5f0ce8489:p045:b000 | references_candidate | hold -->

(24) Gunnarsson, O.; Andersen, O.; Jepsen, O.; Zaanen, J. Density-functional calculation


<!-- doc_7ed5f0ce8489:p045:b001 | references_candidate | hold -->

of the parameters in the Anderson model: Application to Mn in CdTe. Phys. Rev. B


<!-- doc_7ed5f0ce8489:p045:b002 | references_candidate | hold -->

1989, 39, 1708.


<!-- doc_7ed5f0ce8489:p045:b003 | references_candidate | hold -->

(25) Hybertsen, M.; Schl¨uter, M.; Christensen, N. Calculation of Coulomb-interaction pa-


<!-- doc_7ed5f0ce8489:p045:b004 | references_candidate | hold -->

rameters for La2CuO4 using a constrained-density-functional approach. Phys. Rev. B


<!-- doc_7ed5f0ce8489:p045:b005 | references_candidate | hold -->

1989, 39, 9028.


<!-- doc_7ed5f0ce8489:p045:b006 | references_candidate | hold -->

(26) Gunnarsson, O. Calculation of parameters in model Hamiltonians. Phys. Rev. B 1990,


<!-- doc_7ed5f0ce8489:p045:b007 | references_candidate | hold -->

41, 514.


<!-- doc_7ed5f0ce8489:p045:b008 | references_candidate | hold -->

(27) Pickett, W. E.; Erwin, S. C.; Ethridge, E. C. Reformulation of the LDA + U method


<!-- doc_7ed5f0ce8489:p045:b009 | references_candidate | hold -->

for a local-orbital basis. Phys. Rev. B 1998, 58, 1201–1209.


<!-- doc_7ed5f0ce8489:p045:b010 | references_candidate | hold -->

(28) Solovyev, I.; Imada, M. Screening of Coulomb interactions in transition metals. Phys.


<!-- doc_7ed5f0ce8489:p045:b011 | references_candidate | hold -->

Rev. B 2005, 71, 045103.


<!-- doc_7ed5f0ce8489:p045:b012 | references_candidate | hold -->

(29) Nakamura, K.; Arita, R.; Yoshimoto, Y.; Tsuneyuki, S. First-principles calculation


<!-- doc_7ed5f0ce8489:p045:b013 | references_candidate | hold -->

of effective onsite Coulomb interactions of 3d transition metals: Constrained local


<!-- doc_7ed5f0ce8489:p045:b014 | references_candidate | hold -->

density functional approach with maximally localized Wannier functions. Phys. Rev.


<!-- doc_7ed5f0ce8489:p045:b015 | references_candidate | hold -->

B 2006, 74, 235113.


<!-- doc_7ed5f0ce8489:p045:b016 | references_candidate | hold -->

(30) Shishkin, M.; Sato, H. Self-consistent parametrization of DFT + U framework using


<!-- doc_7ed5f0ce8489:p045:b017 | references_candidate | hold -->

linear response approach: Application to evaluation of redox potentials of battery


<!-- doc_7ed5f0ce8489:p045:b018 | references_candidate | hold -->

cathodes. Phys. Rev. B 2016, 93, 085135.


<!-- doc_7ed5f0ce8489:p045:b019 | references_candidate | hold -->

(31) Springer, M.; Aryasetiawan, F. Frequency-dependent screened interaction in Ni within


<!-- doc_7ed5f0ce8489:p045:b020 | references_candidate | hold -->

the random-phase approximation. Phys. Rev. B 1998, 57, 4364.


<!-- doc_7ed5f0ce8489:p045:b021 | references_candidate | hold -->

(32) Kotani, T. Ab initio random-phase-approximation calculation of the frequency-


<!-- doc_7ed5f0ce8489:p045:b022 | references_candidate | hold -->

dependent effective interaction between 3d electrons: Ni, Fe, and MnO. J. Phys.


<!-- doc_7ed5f0ce8489:p045:b023 | references_candidate | hold -->

Condens. Matter 2000, 12, 2413.


<!-- doc_7ed5f0ce8489:p045:b024 | references_candidate | hold -->

45


## PDF第46页 · article


<!-- doc_7ed5f0ce8489:p046:b000 | references_candidate | hold -->

(33) Aryasetiawan, F.; Imada, M.; Georges, A.; Kotliar, G.; Biermann, S.; Lichten-


<!-- doc_7ed5f0ce8489:p046:b001 | references_candidate | hold -->

stein, A. I. Frequency-dependent local interactions and low-energy effective models


<!-- doc_7ed5f0ce8489:p046:b002 | references_candidate | hold -->

from electronic structure calculations. Phys. Rev. B 2004, 70, 195104.


<!-- doc_7ed5f0ce8489:p046:b003 | references_candidate | hold -->

(34) Aryasetiawan, F.; Karlsson, K.; Jepsen, O.; Sc¨onberger, U. Calculations of Hubbard


<!-- doc_7ed5f0ce8489:p046:b004 | references_candidate | hold -->

U from first-principles. Phys. Rev. B 2006, 74, 125106.


<!-- doc_7ed5f0ce8489:p046:b005 | references_candidate | hold -->

(35) Karlsson, K.; Aryasetiawan, F.; Jepsen, O. Method for calculating the electronic struc-


<!-- doc_7ed5f0ce8489:p046:b006 | references_candidate | hold -->

ture of correlated materials from a truly first-principles LDA + U scheme. Phys. Rev.


<!-- doc_7ed5f0ce8489:p046:b007 | references_candidate | hold -->

B 2010, 81, 245113.


<!-- doc_7ed5f0ce8489:p046:b008 | references_candidate | hold -->

(36) Mosey, N. J.; Carter, E. A. Ab initio evaluation of Coulomb and exchange parameters


<!-- doc_7ed5f0ce8489:p046:b009 | references_candidate | hold -->

for DFT + U calculations. Phys. Rev. B 2007, 76, 155123.


<!-- doc_7ed5f0ce8489:p046:b010 | references_candidate | hold -->

(37) Mosey, N. J.; Liao, P.; Carter, E. A. Rotationally invariant ab initio evaluation of


<!-- doc_7ed5f0ce8489:p046:b011 | references_candidate | hold -->

Coulomb and exchange parameters for DFT+U calculations. J. Chem. Phys. 2008,


<!-- doc_7ed5f0ce8489:p046:b012 | references_candidate | hold -->

129, 014103.


<!-- doc_7ed5f0ce8489:p046:b013 | references_candidate | hold -->

(38) Andriotis, A.; Sheetz, R.; Menon, M. LSDA+U method: A calculation of the U values


<!-- doc_7ed5f0ce8489:p046:b014 | references_candidate | hold -->

at the Hartree-Fock level of approximation. Phys. Rev. B 2010, 81, 245103.


<!-- doc_7ed5f0ce8489:p046:b015 | references_candidate | hold -->

(39) Agapito, L.; Curtarolo, S.; Buongiorno Nardelli, M. Reformulation of DFT+U as a


<!-- doc_7ed5f0ce8489:p046:b016 | references_candidate | hold -->

Pseudohybrid Hubbard Density Functional for Accelerated Materials Discovery. Phys.


<!-- doc_7ed5f0ce8489:p046:b017 | references_candidate | hold -->

Rev. X 2015, 5, 011006.


<!-- doc_7ed5f0ce8489:p046:b018 | references_candidate | hold -->

(40) Tancogne-Dejean, N.; Rubio, A. Parameter-free hybridlike functional based on an


<!-- doc_7ed5f0ce8489:p046:b019 | references_candidate | hold -->

extended Hubbard model: DFT+U+V. Phys. Rev. B 2020, 102, 155117.


<!-- doc_7ed5f0ce8489:p046:b020 | references_candidate | hold -->

(41) Lee, S.-H.; Son, Y.-W. First-principles approach with a pseudohybrid density func-


<!-- doc_7ed5f0ce8489:p046:b021 | references_candidate | hold -->

tional for extended Hubbard interactions. Phys. Rev. Res. 2020, 2, 043410.


<!-- doc_7ed5f0ce8489:p046:b022 | references_candidate | hold -->

(42) Cococcioni, M.; Marzari, N. Energetics and cathode voltages of Li M PO 4 olivines


<!-- doc_7ed5f0ce8489:p046:b023 | references_candidate | hold -->

46


## PDF第47页 · article


<!-- doc_7ed5f0ce8489:p047:b000 | references_candidate | hold -->

( M = Fe , Mn) from extended Hubbard functionals. Phys. Rev. Materials 2019, 3,


<!-- doc_7ed5f0ce8489:p047:b001 | references_candidate | hold -->

033801.


<!-- doc_7ed5f0ce8489:p047:b002 | references_candidate | hold -->

(43) Ricca, C.; Timrov, I.; Cococcioni, M.; Marzari, N.; Aschauer, U. Self-consistent site-


<!-- doc_7ed5f0ce8489:p047:b003 | references_candidate | hold -->

dependent DFT+U study of stoichiometric and defective SrMnO3. Phys. Rev. B 2019,


<!-- doc_7ed5f0ce8489:p047:b004 | references_candidate | hold -->

99, 094102.


<!-- doc_7ed5f0ce8489:p047:b005 | references_candidate | hold -->

(44) Sun, Y.; Cococcioni, M.; Wentzcovitch, R. Phys. Rev. Mater. 2020, 4, 063605.


<!-- doc_7ed5f0ce8489:p047:b006 | references_candidate | hold -->

(45) Kirchner-Hall, N. E.; Zhao, W.; Xiong, Y.; Timrov, I.; Dabo, I. Extensive Benchmark-


<!-- doc_7ed5f0ce8489:p047:b007 | references_candidate | hold -->

ing of DFT+U Calculations for Predicting Band Gaps. Appl. Sci. 2021, 11, 2395.


<!-- doc_7ed5f0ce8489:p047:b008 | references_candidate | hold -->

(46) Xiong, Y.; Campbell, Q.; Fanghanel, J.; Badding, C.; Wang, H.; Kirchner-Hall, N.;


<!-- doc_7ed5f0ce8489:p047:b009 | references_candidate | hold -->

Theibault, M.; Timrov, I.; Mondschein, J.; Seth, K.; Katz, R.; Molina Villarino, A.;


<!-- doc_7ed5f0ce8489:p047:b010 | references_candidate | hold -->

Pamuk, B.; Penrod, M.; Khan, M.; Rivera, T.; Smith, N.; Quintana, X.; Orbe, P.;


<!-- doc_7ed5f0ce8489:p047:b011 | references_candidate | hold -->

Fennie, C.; Asem-Hiablie, S.; Young, J.; Deutsch, T.; Cococcioni, M.; Gopalan, V.;


<!-- doc_7ed5f0ce8489:p047:b012 | references_candidate | hold -->

Abru˜na, H.; Schaak, R.; Dabo, I. Optimizing accuracy and efficacy in data-driven


<!-- doc_7ed5f0ce8489:p047:b013 | references_candidate | hold -->

materials discovery for the solar production of hydrogen. Energy Environ. Sci. 2021,


<!-- doc_7ed5f0ce8489:p047:b014 | references_candidate | hold -->

14, 2335.


<!-- doc_7ed5f0ce8489:p047:b015 | references_candidate | hold -->

(47) Zhou, J.-J.; Park, J.; Timrov, I.; Floris, A.; Cococcioni, M.; Marzari, N.; Bernardi, M.


<!-- doc_7ed5f0ce8489:p047:b016 | references_candidate | hold -->

Ab Initio Electron-Phonon Interactions in Correlated Electron Systems. Phys. Rev.


<!-- doc_7ed5f0ce8489:p047:b017 | references_candidate | hold -->

Lett. 2021, 127, 126404.


<!-- doc_7ed5f0ce8489:p047:b018 | references_candidate | hold -->

(48) Moore, G. C.; Horton, M. K.; Ganose, A. M.; Siron, M.; Linscott, E.; O’Regan, D. D.;


<!-- doc_7ed5f0ce8489:p047:b019 | references_candidate | hold -->

Persson, K. A. High-throughput determination of Hubbard U and Hund J values for


<!-- doc_7ed5f0ce8489:p047:b020 | references_candidate | hold -->

transition metal oxides via linear response formalism. 2022; http://arxiv.org/abs/


<!-- doc_7ed5f0ce8489:p047:b021 | references_candidate | hold -->

2201.04213, arXiv:2201.04213.


<!-- doc_7ed5f0ce8489:p047:b022 | references_candidate | hold -->

(49) Haddadi, F.; Linscott, E.; Timrov, I.; Marzari, N.; Gibertini, M. On-Site and Inter-Site


<!-- doc_7ed5f0ce8489:p047:b023 | references_candidate | hold -->

Hubbard Corrections in Magnetic Monolayers: The Case of FePS3 and CrI3. 2023;


<!-- doc_7ed5f0ce8489:p047:b024 | references_candidate | hold -->

http://arxiv.org/abs/2306.06286, arXiv:2201.04213.


<!-- doc_7ed5f0ce8489:p047:b025 | references_candidate | hold -->

47


## PDF第48页 · article


<!-- doc_7ed5f0ce8489:p048:b000 | references_candidate | hold -->

(50) Linscott, E. B.; Cole, D. J.; Payne, M. C.; O’Regan, D. D. Role of spin in the calcula-


<!-- doc_7ed5f0ce8489:p048:b001 | references_candidate | hold -->

tion of Hubbard U and Hund’s J parameters from first principles. Phys. Rev. B 2018,


<!-- doc_7ed5f0ce8489:p048:b002 | references_candidate | hold -->

98, 235157.


<!-- doc_7ed5f0ce8489:p048:b003 | references_candidate | hold -->

(51) Timrov, I.; Marzari, N.; Cococcioni, M. Hubbard parameters from density-functional


<!-- doc_7ed5f0ce8489:p048:b004 | references_candidate | hold -->

perturbation theory. Phys. Rev. B 2018, 98, 085127.


<!-- doc_7ed5f0ce8489:p048:b005 | references_candidate | hold -->

(52) Timrov, I.; Marzari, N.; Cococcioni, M. Self-consistent Hubbard parameters from


<!-- doc_7ed5f0ce8489:p048:b006 | references_candidate | hold -->

density-functional perturbation theory in the ultrasoft and projector-augmented wave


<!-- doc_7ed5f0ce8489:p048:b007 | references_candidate | hold -->

formulations. Phys. Rev. B 2021, 103, 045141.


<!-- doc_7ed5f0ce8489:p048:b008 | references_candidate | hold -->

(53) Leiria Campo Jr, V.; Cococcioni, M. Extended DFT + U + V method with on-site


<!-- doc_7ed5f0ce8489:p048:b009 | references_candidate | hold -->

and inter-site electronic interactions. J. Phys. Condens. Matter 2010, 22, 055602.


<!-- doc_7ed5f0ce8489:p048:b010 | references_candidate | hold -->

(54) Mahajan, R.; Timrov, I.; Marzari, N.; Kashyap, A. Importance of intersite Hubbard


<!-- doc_7ed5f0ce8489:p048:b011 | references_candidate | hold -->

interactions in beta - MnO2 : A first-principles DFT+U+V study. Phys. Rev. Mater.


<!-- doc_7ed5f0ce8489:p048:b012 | references_candidate | hold -->

2021, 5, 104402.


<!-- doc_7ed5f0ce8489:p048:b013 | references_candidate | hold -->

(55) O’Regan, D. D.; Hine, N. D. M.; Payne, M. C.; Mostofi, A. A. Projector self-consistent


<!-- doc_7ed5f0ce8489:p048:b014 | references_candidate | hold -->

DFT + U using nonorthogonal generalized Wannier functions. Phys. Rev. B 2010,


<!-- doc_7ed5f0ce8489:p048:b015 | references_candidate | hold -->

82, 081102.


<!-- doc_7ed5f0ce8489:p048:b016 | references_candidate | hold -->

(56) Kulik, H. J.; Marzari, N. A self-consistent Hubbard U density-functional theory ap-


<!-- doc_7ed5f0ce8489:p048:b017 | references_candidate | hold -->

proach to the addition-elimination reactions of hydrocarbons on bare FeO+. J. Chem.


<!-- doc_7ed5f0ce8489:p048:b018 | references_candidate | hold -->

Phys. 2008, 129, 134314.


<!-- doc_7ed5f0ce8489:p048:b019 | references_candidate | hold -->

(57) Kraisler, E.; Kronik, L. Piecewise Linearity of Approximate Density Functionals Re-


<!-- doc_7ed5f0ce8489:p048:b020 | references_candidate | hold -->

visited: Implications for Frontier Orbital Energies. Phys. Rev. Lett. 2013, 110, 126403.


<!-- doc_7ed5f0ce8489:p048:b021 | references_candidate | hold -->

(58) Linscott, E. B.; Colonna, N.; De Gennaro, R.; Nguyen, N. L.; Borghi, G.; Ferretti, A.;


<!-- doc_7ed5f0ce8489:p048:b022 | references_candidate | hold -->

Dabo, I.; Marzari, N. Koopmans : An Open-Source Package for Accurately and Effi-


<!-- doc_7ed5f0ce8489:p048:b023 | references_candidate | hold -->

48


## PDF第49页 · article


<!-- doc_7ed5f0ce8489:p049:b000 | references_candidate | hold -->

ciently Predicting Spectral Properties with Koopmans Functionals. J. Chem. Theory


<!-- doc_7ed5f0ce8489:p049:b001 | references_candidate | hold -->

Comput. 2023, 19, 7097–7111.


<!-- doc_7ed5f0ce8489:p049:b002 | references_candidate | hold -->

(59) Nguyen, N. L.; Colonna, N.; Ferretti, A.; Marzari, N. Koopmans-Compliant Spectral


<!-- doc_7ed5f0ce8489:p049:b003 | references_candidate | hold -->

Functionals for Extended Systems. Phys. Rev. X 2018, 8, 021051.


<!-- doc_7ed5f0ce8489:p049:b004 | references_candidate | hold -->

(60) Himmetoglu, B.; Floris, A.; de Gironcoli, S.; Cococcioni, M. Hubbard-corrected DFT


<!-- doc_7ed5f0ce8489:p049:b005 | references_candidate | hold -->

energy functionals: The LDA+U description of correlated systems. Int. J. Quantum


<!-- doc_7ed5f0ce8489:p049:b006 | references_candidate | hold -->

Chem. 2014, 114, 14–49.


<!-- doc_7ed5f0ce8489:p049:b007 | references_candidate | hold -->

(61) May, K. J.; Kolpak, A. M. Improved description of perovskite oxide crystal structure


<!-- doc_7ed5f0ce8489:p049:b008 | references_candidate | hold -->

and electronic properties using self-consistent Hubbard U corrections from ACBN0.


<!-- doc_7ed5f0ce8489:p049:b009 | references_candidate | hold -->

Phys. Rev. B 2020, 101, 165117.


<!-- doc_7ed5f0ce8489:p049:b010 | references_candidate | hold -->

(62) Orhan, O. K.; O’Regan, D. D. First-principles Hubbard U and Hund’s J corrected


<!-- doc_7ed5f0ce8489:p049:b011 | references_candidate | hold -->

approximate density functional theory predicts an accurate fundamental gap in rutile


<!-- doc_7ed5f0ce8489:p049:b012 | references_candidate | hold -->

and anatase TiO 2. Phys. Rev. B 2020, 101, 245137.


<!-- doc_7ed5f0ce8489:p049:b013 | references_candidate | hold -->

(63) Gelin, S.; Kirchner-Hall, N.; Katzbaer, R.; Theibault, M.; Xiong, Y.; Zhao, W.;


<!-- doc_7ed5f0ce8489:p049:b014 | references_candidate | hold -->

Khan, M.; Andrewlavage, E.; Orbe, P.; Baksa, S.; Cococcioni, M.; Timrov, I.; Camp-


<!-- doc_7ed5f0ce8489:p049:b015 | references_candidate | hold -->

bell, Q.; Abruna, H.; Schaak, R.; Dabo, I. Ternary oxides of s−and p−block metals


<!-- doc_7ed5f0ce8489:p049:b016 | references_candidate | hold -->

for photocatalytic solar-to-hydrogen conversion. arXiv:2303.03332


<!-- doc_7ed5f0ce8489:p049:b017 | references_candidate | hold -->

(64) Timrov, I.; Agrawal, P.; Zhang, X.; Erat, S.; Liu, R.; Braun, A.; Cococcioni, M.; Ca-


<!-- doc_7ed5f0ce8489:p049:b018 | references_candidate | hold -->

landra, M.; Marzari, N.; Passerone, D. Electronic structure of Ni-substituted LaFeO3


<!-- doc_7ed5f0ce8489:p049:b019 | references_candidate | hold -->

from near edge x-ray absorption fine structure experiments and first-principles simu-


<!-- doc_7ed5f0ce8489:p049:b020 | references_candidate | hold -->

lations. Phys. Rev. Res. 2020, 2, 033265.


<!-- doc_7ed5f0ce8489:p049:b021 | references_candidate | hold -->

(65) Ricca, C.; Timrov, I.; Cococcioni, M.; Marzari, N.; Aschauer, U. Self-consistent


<!-- doc_7ed5f0ce8489:p049:b022 | references_candidate | hold -->

DFT+U+V study of oxygen vacancies in SrTiO3. Phys. Rev. Res. 2020, 2, 023313.


<!-- doc_7ed5f0ce8489:p049:b023 | references_candidate | hold -->

49


## PDF第50页 · article


<!-- doc_7ed5f0ce8489:p050:b000 | references_candidate | hold -->

(66) Floris, A.; Timrov, I.; Himmetoglu, B.; Marzari, N.; de Gironcoli, S.; Cococcioni, M.


<!-- doc_7ed5f0ce8489:p050:b001 | references_candidate | hold -->

Hubbard-corrected density functional perturbation theory with ultrasoft pseudopo-


<!-- doc_7ed5f0ce8489:p050:b002 | references_candidate | hold -->

tentials. Phys. Rev. B 2020, 101, 064305.


<!-- doc_7ed5f0ce8489:p050:b003 | references_candidate | hold -->

(67) Timrov, I.; Aquilante, F.; Cococcioni, M.; Marzari, N. Accurate Electronic Properties


<!-- doc_7ed5f0ce8489:p050:b004 | references_candidate | hold -->

and Intercalation Voltages of Olivine-Type Li-Ion Cathode Materials from Extended


<!-- doc_7ed5f0ce8489:p050:b005 | references_candidate | hold -->

Hubbard Functionals. PRX Energy 2022, 1, 033003.


<!-- doc_7ed5f0ce8489:p050:b006 | references_candidate | hold -->

(68) Kulik, H. J.; Marzari, N. Transition-metal dioxides: A case for the intersite term in


<!-- doc_7ed5f0ce8489:p050:b007 | references_candidate | hold -->

Hubbard-model functionals. J. Chem. Phys. 2011, 134, 094103.


<!-- doc_7ed5f0ce8489:p050:b008 | references_candidate | hold -->

(69) Mahajan, R.; Kashyap, A.; Timrov, I. Pivotal Role of Intersite Hubbard Interactions


<!-- doc_7ed5f0ce8489:p050:b009 | references_candidate | hold -->

in Fe-Doped α-MnO2. J. Phys. Chem. C 2022, 126, 14353–14365.


<!-- doc_7ed5f0ce8489:p050:b010 | references_candidate | hold -->

(70) Timrov, I.; Kotiuga, M.; Marzari, N. Unraveling the effects of inter-site Hubbard


<!-- doc_7ed5f0ce8489:p050:b011 | references_candidate | hold -->

interactions in spinel Li-ion cathode materials. Phys. Chem. Chem. Phys. 2023, 25,


<!-- doc_7ed5f0ce8489:p050:b012 | references_candidate | hold -->

9061.


<!-- doc_7ed5f0ce8489:p050:b013 | references_candidate | hold -->

(71) Binci, L.; Kotiuga, M.; Timrov, I.; Marzari, N. Hybridization driving distortions and


<!-- doc_7ed5f0ce8489:p050:b014 | references_candidate | hold -->

multiferroicity in rare-earth nickelates. Phys. Rev. Research 2023, 5, 033146.


<!-- doc_7ed5f0ce8489:p050:b015 | references_candidate | hold -->

(72) Bonf´a, P.; Onuorah, I.; Lang, F.; Timrov, I.; Monacelli, L.; Wang, C.; Sun, X.; Pe-


<!-- doc_7ed5f0ce8489:p050:b016 | references_candidate | hold -->

tracic, O.; Pizzi, G.; Marzari, N.; Blundell, S.; De Renzi, R. Magnetostriction-driven


<!-- doc_7ed5f0ce8489:p050:b017 | references_candidate | hold -->

muon localisation in an antiferromagnetic oxide. arXiv:2305.12237


<!-- doc_7ed5f0ce8489:p050:b018 | references_candidate | hold -->

(73) Gebreyesus, G.; Bastonero, L.; Kotiuga, M.; Marzari, N.; Timrov, I. Understanding the


<!-- doc_7ed5f0ce8489:p050:b019 | references_candidate | hold -->

role of Hubbard corrections in the rhombohedral phase of BaTiO3. arXiv:2309.04348


<!-- doc_7ed5f0ce8489:p050:b020 | references_candidate | hold -->

(74) Shishkin, M.; Sato, H. Challenges in computational evaluation of redox and magnetic


<!-- doc_7ed5f0ce8489:p050:b021 | references_candidate | hold -->

properties of Fe-based sulfate cathode materials of Li- and Na-ion batteries. J. Phys.


<!-- doc_7ed5f0ce8489:p050:b022 | references_candidate | hold -->

Condens. Matter 2017, 29, 215701.


<!-- doc_7ed5f0ce8489:p050:b023 | references_candidate | hold -->

50


## PDF第51页 · article


<!-- doc_7ed5f0ce8489:p051:b000 | references_candidate | hold -->

(75) Shishkin, M.; Sato, H. Evaluation of redox potentials of cathode materials of alkali-


<!-- doc_7ed5f0ce8489:p051:b001 | references_candidate | hold -->

ion batteries using extended DFT+U +U up/down method: The role of interactions


<!-- doc_7ed5f0ce8489:p051:b002 | references_candidate | hold -->

between the electrons with opposite spins. J. Chem. Phys. 2021, 154, 114709.


<!-- doc_7ed5f0ce8489:p051:b003 | references_candidate | hold -->

(76) Mariano, L. A.; Vlaisavljevich, B.; Poloni, R. Biased Spin-State Energetics of Fe(II)


<!-- doc_7ed5f0ce8489:p051:b004 | references_candidate | hold -->

Molecular Complexes within Density-Functional Theory and the Linear-Response


<!-- doc_7ed5f0ce8489:p051:b005 | references_candidate | hold -->

Hubbard U Correction. J. Chem. Theory Comput. 2020, 16, 6755–6762.


<!-- doc_7ed5f0ce8489:p051:b006 | references_candidate | hold -->

(77) Mariano, L. A.; Vlaisavljevich, B.; Poloni, R. Improved Spin-State Energy Differences


<!-- doc_7ed5f0ce8489:p051:b007 | references_candidate | hold -->

of Fe(II) Molecular and Crystalline Complexes via the Hubbard U -Corrected Density.


<!-- doc_7ed5f0ce8489:p051:b008 | references_candidate | hold -->

J. Chem. Theory Comput. 2021, 17, 2807–2816.


<!-- doc_7ed5f0ce8489:p051:b009 | references_candidate | hold -->

(78) O’Regan, D. D. Optimised Projections for the Ab Initio Simulation of Large and


<!-- doc_7ed5f0ce8489:p051:b010 | references_candidate | hold -->

Strongly Correlated Systems; Springer Berlin Heidelberg: Berlin, Heidelberg, 2012;


<!-- doc_7ed5f0ce8489:p051:b011 | references_candidate | hold -->

pp 89–123.


<!-- doc_7ed5f0ce8489:p051:b012 | references_candidate | hold -->

(79) Solovyev, I.; Hamada, N.; Terakura, K. t23 versus all 3d localization in LaM O3 per-


<!-- doc_7ed5f0ce8489:p051:b013 | references_candidate | hold -->

ovskites (M =Ti–Cu): First-principles study. Phys. Rev. B 1996, 53, 7158–7170.


<!-- doc_7ed5f0ce8489:p051:b014 | references_candidate | hold -->

(80) Czy˙zyk, M. T.; Sawatzky, G. A. Local-density functional and on-site correlations: The


<!-- doc_7ed5f0ce8489:p051:b015 | references_candidate | hold -->

electronic structure of La2CuO4 and LaCuO3. Phys. Rev. B 1994, 49, 14211–14228.


<!-- doc_7ed5f0ce8489:p051:b016 | references_candidate | hold -->

(81) Ylvisaker, E. R.; Pickett, W. E.; Koepernik, K. Anisotropy and magnetism in the


<!-- doc_7ed5f0ce8489:p051:b017 | references_candidate | hold -->

LSDA + U method. Phys. Rev. B 2009, 79, 035103.


<!-- doc_7ed5f0ce8489:p051:b018 | references_candidate | hold -->

(82) Kasinathan, D.; Koepernik, K.; Pickett, W. E. Pressure-driven magnetic moment


<!-- doc_7ed5f0ce8489:p051:b019 | references_candidate | hold -->

collapse in the ground state of MnO. New Journal of Physics 2007, 9, 235–235.


<!-- doc_7ed5f0ce8489:p051:b020 | references_candidate | hold -->

(83) Tompsett, D. A.; Middlemiss, D. S.; Islam, M. S. Importance of Anisotropic Coulomb


<!-- doc_7ed5f0ce8489:p051:b021 | references_candidate | hold -->

Interactions and Exchange to the Band Gap and Antiferromagnetism of beta-MnO2


<!-- doc_7ed5f0ce8489:p051:b022 | references_candidate | hold -->

from DFT+U. Phys. Rev. B 2012, 86, 205126.


<!-- doc_7ed5f0ce8489:p051:b023 | references_candidate | hold -->

51


## PDF第52页 · article


<!-- doc_7ed5f0ce8489:p052:b000 | references_candidate | hold -->

(84) Shishkin, M.; Sato, H. DFT+ U in Dudarev’s formulation with corrected interactions


<!-- doc_7ed5f0ce8489:p052:b001 | references_candidate | hold -->

between the electrons with opposite spins: The form of Hamiltonian, calculation of


<!-- doc_7ed5f0ce8489:p052:b002 | references_candidate | hold -->

forces, and bandgap adjustments. J. Chem. Phys. 2019, 151, 024102.


<!-- doc_7ed5f0ce8489:p052:b003 | references_candidate | hold -->

(85) Georges, A.; Kotliar, G.; Krauth, W.; Rozenberg, M. J. Dynamical mean-field theory


<!-- doc_7ed5f0ce8489:p052:b004 | references_candidate | hold -->

of strongly correlated fermion systems and the limit of infinite dimensions. Rev. Mod.


<!-- doc_7ed5f0ce8489:p052:b005 | references_candidate | hold -->

Phys. 1996, 68, 13–125.


<!-- doc_7ed5f0ce8489:p052:b006 | references_candidate | hold -->

(86) Vaugier, L.; Jiang, H.; Biermann, S. Hubbard U and Hund exchange J in transition


<!-- doc_7ed5f0ce8489:p052:b007 | references_candidate | hold -->

metal oxides: Screening versus localization trends from constrained random phase


<!-- doc_7ed5f0ce8489:p052:b008 | references_candidate | hold -->

approximation. Phys. Rev. B 2012, 86, 165105.


<!-- doc_7ed5f0ce8489:p052:b009 | references_candidate | hold -->

(87) Hampel, A.; Lee-Hand, J.; Georges, A.; Dreyer, C. E. Correlation-induced octahedral


<!-- doc_7ed5f0ce8489:p052:b010 | references_candidate | hold -->

rotations in SrMoO3. Phys. Rev. B 2021, 104, 035102.


<!-- doc_7ed5f0ce8489:p052:b011 | references_candidate | hold -->

(88) Merkel, M. E.; Ederer, C. Calculation of Screened Coulomb Interaction Parameters


<!-- doc_7ed5f0ce8489:p052:b012 | references_candidate | hold -->

for the Charge-Disproportionated Insulator CaFeO3. 2023; arXiv:2310.16541.


<!-- doc_7ed5f0ce8489:p052:b013 | references_candidate | hold -->

(89) Prentice, J. C. A.; Aarons, J.; Womack, J. C.; Allen, A. E. A.; Andrinopoulos, L.;


<!-- doc_7ed5f0ce8489:p052:b014 | references_candidate | hold -->

Anton, L.; Bell, R. A.; Bhandari, A.; Bramley, G. A.; Charlton, R. J.; Clements, R. J.;


<!-- doc_7ed5f0ce8489:p052:b015 | references_candidate | hold -->

Cole, D. J.; Constantinescu, G.; Corsetti, F.; Dubois, S. M.-M.; Duff, K. K. B.; Es-


<!-- doc_7ed5f0ce8489:p052:b016 | references_candidate | hold -->

cart´ın, J. M.; Greco, A.; Hill, Q.; Lee, L. P.; Linscott, E.; O’Regan, D. D.; Phipps, M.


<!-- doc_7ed5f0ce8489:p052:b017 | references_candidate | hold -->

J. S.; Ratcliff, L. E.; Serrano, A. R.; Tait, E. W.; Teobaldi, G.; Vitale, V.; Ye-


<!-- doc_7ed5f0ce8489:p052:b018 | references_candidate | hold -->

ung, N.; Zuehlsdorff, T. J.; Dziedzic, J.; Haynes, P. D.; Hine, N. D. M.; Mostofi, A. A.;


<!-- doc_7ed5f0ce8489:p052:b019 | references_candidate | hold -->

Payne, M. C.; Skylaris, C.-K. The ONETEP linear-scaling density functional theory


<!-- doc_7ed5f0ce8489:p052:b020 | references_candidate | hold -->

program. J. Chem. Phys. 2020, 152, 174111.


<!-- doc_7ed5f0ce8489:p052:b021 | references_candidate | hold -->

(90) Kulik, H. J. Perspective:
Treating electron over-delocalization with the DFT+U


<!-- doc_7ed5f0ce8489:p052:b022 | references_candidate | hold -->

method. J. Chem. Phys. 2015, 142, 240901.


<!-- doc_7ed5f0ce8489:p052:b023 | references_candidate | hold -->

(91) Timrov, I.; Aquilante, F.; Binci, L.; Cococcioni, M.; Marzari, N. Pulay forces in


<!-- doc_7ed5f0ce8489:p052:b024 | references_candidate | hold -->

52


## PDF第53页 · article


<!-- doc_7ed5f0ce8489:p053:b000 | references_candidate | hold -->

density-functional theory with extended Hubbard functionals: From nonorthogonal-


<!-- doc_7ed5f0ce8489:p053:b001 | references_candidate | hold -->

ized to orthogonalized manifolds. Phys. Rev. B 2020, 102, 235159.


<!-- doc_7ed5f0ce8489:p053:b002 | references_candidate | hold -->

(92) Kulik, H. J.; Seelam, N.; Mar, B. D.; Mart´ınez, T. J. Adapting DFT+ U for the Chem-


<!-- doc_7ed5f0ce8489:p053:b003 | references_candidate | hold -->

ically Motivated Correction of Minimal Basis Set Incompleteness. J. Phys. Chem. A


<!-- doc_7ed5f0ce8489:p053:b004 | references_candidate | hold -->

2016, 120, 5939–5949.


<!-- doc_7ed5f0ce8489:p053:b005 | references_candidate | hold -->

(93) Rohrbach, A.; Hafner, J.; Kresse, G. Molecular adsorption on the surface of strongly


<!-- doc_7ed5f0ce8489:p053:b006 | references_candidate | hold -->

correlated transition-metal oxides: A case study for CO/NiO(100). Phys. Rev. B 2004,


<!-- doc_7ed5f0ce8489:p053:b007 | references_candidate | hold -->

69, 075413.


<!-- doc_7ed5f0ce8489:p053:b008 | references_candidate | hold -->

(94) Nawa, K.; Akiyama, T.; Ito, T.; Nakamura, K.; Oguchi, T.; Weinert, M. Scaled ef-


<!-- doc_7ed5f0ce8489:p053:b009 | references_candidate | hold -->

fective on-site Coulomb interaction in the DFT+ U method for correlated materials.


<!-- doc_7ed5f0ce8489:p053:b010 | references_candidate | hold -->

Phys. Rev. B 2018, 97, 035117.


<!-- doc_7ed5f0ce8489:p053:b011 | references_candidate | hold -->

(95) L¨owdin, P. On the Non-Orthogonality Problem Connected with the Use of Atomic


<!-- doc_7ed5f0ce8489:p053:b012 | references_candidate | hold -->

Wave Functions in the Theory of Molecules and Crystals. J. Chem. Phys. 1950, 18,


<!-- doc_7ed5f0ce8489:p053:b013 | references_candidate | hold -->

365–375.


<!-- doc_7ed5f0ce8489:p053:b014 | references_candidate | hold -->

(96) Korotin, D.; Kukolev, V.; Kozhevnikov, A.; Novoselov, D.; Anisimov, V. Electronic


<!-- doc_7ed5f0ce8489:p053:b015 | references_candidate | hold -->

correlations and crystal structure distortions in BaBiO3. J. Phys. Condens. Matter


<!-- doc_7ed5f0ce8489:p053:b016 | references_candidate | hold -->

2012, 24, 415603.


<!-- doc_7ed5f0ce8489:p053:b017 | references_candidate | hold -->

(97) Novoselov, D.; Korotin, D.; Anisimov, V. Hellmann-Feynman forces within the


<!-- doc_7ed5f0ce8489:p053:b018 | references_candidate | hold -->

DFT+U in Wannier functions basis. J. Phys. Condens. Matter 2015, 27, 325602.


<!-- doc_7ed5f0ce8489:p053:b019 | references_candidate | hold -->

(98) Marzari, N.; Vanderbilt, D. Maximally localized generalized Wannier functions for


<!-- doc_7ed5f0ce8489:p053:b020 | references_candidate | hold -->

composite energy bands. Phys. Rev. B 1997, 56, 12847–12865.


<!-- doc_7ed5f0ce8489:p053:b021 | references_candidate | hold -->

(99) Marzari, N.; Mostofi, A.; Yates, J.; Souza, I.; Vanderbilt, D. Maximally localized


<!-- doc_7ed5f0ce8489:p053:b022 | references_candidate | hold -->

Wannier functions: Theory and applications. Rev. Mod. Phys. 2012, 84, 1419–1475.


<!-- doc_7ed5f0ce8489:p053:b023 | references_candidate | hold -->

53


## PDF第54页 · article


<!-- doc_7ed5f0ce8489:p054:b000 | references_candidate | hold -->

(100) Qiao, J.; Pizzi, G.; Marzari, N. Automated mixing of maximally localized Wannier


<!-- doc_7ed5f0ce8489:p054:b001 | references_candidate | hold -->

functions into target manifolds. npj Comp. Mater. 2023, 9.


<!-- doc_7ed5f0ce8489:p054:b002 | references_candidate | hold -->

(101) Tesch, R.; Kowalski, P. M. Hubbard U parameters for transition metals from first


<!-- doc_7ed5f0ce8489:p054:b003 | references_candidate | hold -->

principles. Phys. Rev. B 2022, 105, 195153.


<!-- doc_7ed5f0ce8489:p054:b004 | references_candidate | hold -->

(102) Sakuma, R.; Aryasetiawan, F. First-principles calculations of dynamical screened in-


<!-- doc_7ed5f0ce8489:p054:b005 | references_candidate | hold -->

teractions for the transition metal oxides MO (M=Mn, Fe, Co, Ni). Phys. Rev. B


<!-- doc_7ed5f0ce8489:p054:b006 | references_candidate | hold -->

2013, 87, 165118.


<!-- doc_7ed5f0ce8489:p054:b007 | references_candidate | hold -->

(103) Timrov, I.; Marzari, N.; Cococcioni, M. HP – A code for the calculation of Hubbard


<!-- doc_7ed5f0ce8489:p054:b008 | references_candidate | hold -->

parameters using density-functional perturbation theory. Comput. Phys. Commun.


<!-- doc_7ed5f0ce8489:p054:b009 | references_candidate | hold -->

2022, 279, 108455.


<!-- doc_7ed5f0ce8489:p054:b010 | references_candidate | hold -->

(104) Kulik, H. J.; Marzari, N. Systematic study of first-row transition-metal diatomic


<!-- doc_7ed5f0ce8489:p054:b011 | references_candidate | hold -->

molecules: A self-consistent DFT+U approach. J. Chem. Phys. 2010, 133, 114103.


<!-- doc_7ed5f0ce8489:p054:b012 | references_candidate | hold -->

(105) Yu, K.; Carter, E. Communication: Comparing ab initio methods of obtaining effective


<!-- doc_7ed5f0ce8489:p054:b013 | references_candidate | hold -->

U parameters for closed-shell materials. J. Chem. Phys. 2014, 140, 121105.


<!-- doc_7ed5f0ce8489:p054:b014 | references_candidate | hold -->

(106) Giannozzi, P.; Baroni, S.; Bonini, N.; Calandra, M.; Car, R.; Cavazzoni, C.;


<!-- doc_7ed5f0ce8489:p054:b015 | references_candidate | hold -->

Ceresoli, D.; Chiarotti, G.; Cococcioni, M.; Dabo, I.; Dal Corso, A.; De Gironcoli, S.;


<!-- doc_7ed5f0ce8489:p054:b016 | references_candidate | hold -->

Fabris, S.; Fratesi, G.; Gebauer, R.; Gerstmann, U.; Gougoussis, C.; Kokalj, A.;


<!-- doc_7ed5f0ce8489:p054:b017 | references_candidate | hold -->

Lazzeri, M.; Martin-Samos, L.; Marzari, N.; Mauri, F.; Mazzarello, R.; Paolini, S.;


<!-- doc_7ed5f0ce8489:p054:b018 | references_candidate | hold -->

Pasquarello, A.; Paulatto, L.; Sbraccia, C.; Scandolo, S.; Sclauzero, G.; Seitsonen, A.;


<!-- doc_7ed5f0ce8489:p054:b019 | references_candidate | hold -->

Smogunov, A.; Umari, P.; Wentzcovitch, R. Quantum ESPRESSO: A modular and


<!-- doc_7ed5f0ce8489:p054:b020 | references_candidate | hold -->

open-source software project for quantum simulations of materials. J. Phys. Condens.


<!-- doc_7ed5f0ce8489:p054:b021 | references_candidate | hold -->

Matter 2009, 21, 395502.


<!-- doc_7ed5f0ce8489:p054:b022 | references_candidate | hold -->

(107) Giannozzi, P.; Andreussi, O.; Brumme, T.; Bunau, O.; Buongiorno Nardelli, M.;


<!-- doc_7ed5f0ce8489:p054:b023 | references_candidate | hold -->

Calandra, M.; Car, R.; Cavazzoni, C.; Ceresoli, D.; Cococcioni, M.; Colonna, N.;


<!-- doc_7ed5f0ce8489:p054:b024 | references_candidate | hold -->

54


## PDF第55页 · article


<!-- doc_7ed5f0ce8489:p055:b000 | references_candidate | hold -->

Carnimeo, I.; Dal Corso, A.; de Gironcoli, S.; Delugas, P.; DiStasio Jr., R. A.; Fer-


<!-- doc_7ed5f0ce8489:p055:b001 | references_candidate | hold -->

retti, A.; Floris, A.; Fratesi, G.; Fugallo, G.; Gebauer, R.; Gerstmann, U.; Giustino, F.;


<!-- doc_7ed5f0ce8489:p055:b002 | references_candidate | hold -->

Gorni, T.; Jia, J.; Kawamura, M.; Ko, H.-Y.; Kokalj, A.; K¨u¸c¨ukbenli, E.; Lazzeri, M.;


<!-- doc_7ed5f0ce8489:p055:b003 | references_candidate | hold -->

Marsili, M.; Marzari, N.; Mauri, F.; Nguyen, N. L.; Nguyen, H.-V.; Otero-de-la


<!-- doc_7ed5f0ce8489:p055:b004 | references_candidate | hold -->

Rosa, A.; Paulatto, L.; Ponc´e, S.; Rocca, D.; Sabatini, R.; Santra, B.; Schlipf, M.;


<!-- doc_7ed5f0ce8489:p055:b005 | references_candidate | hold -->

Seitsonen, A.; Smogunov, A.; Timrov, I.; Thonhauser, T.; Umari, P.; Vast, N.; Ba-


<!-- doc_7ed5f0ce8489:p055:b006 | references_candidate | hold -->

roni, S. Advanced capabilities for materials modelling with Quantum ESPRESSO. J.


<!-- doc_7ed5f0ce8489:p055:b007 | references_candidate | hold -->

Phys. Condens. Matter 2017, 29, 465901.


<!-- doc_7ed5f0ce8489:p055:b008 | references_candidate | hold -->

(108) Giannozzi, P.; Baseggio, O.; Bonf`a, P.; Brunato, D.; Car, R.; Carnimeo, I.; Cavaz-


<!-- doc_7ed5f0ce8489:p055:b009 | references_candidate | hold -->

zoni, C.; de Gironcoli, S.; Delugas, P.; Ferrari Ruffino, F.; Ferretti, A.; Marzari, N.;


<!-- doc_7ed5f0ce8489:p055:b010 | references_candidate | hold -->

Timrov, I.; Urru, A.; Baroni, S. Quantum ESPRESSO toward the exascale. J. Chem.


<!-- doc_7ed5f0ce8489:p055:b011 | references_candidate | hold -->

Phys. 2020, 152, 154105.


<!-- doc_7ed5f0ce8489:p055:b012 | references_candidate | hold -->

(109) Momma, K.; Izumi, F. VESTA for Three-Dimensional Visualization of Crystal, Volu-


<!-- doc_7ed5f0ce8489:p055:b013 | references_candidate | hold -->

metric and Morphology Data. J. Appl. Crystallogr. 2011, 44, 1272–1276.


<!-- doc_7ed5f0ce8489:p055:b014 | references_candidate | hold -->

(110) Fletcher, R. Practical Methods of Optimization, 2nd ed.; Wiley: Chichester, 1987.


<!-- doc_7ed5f0ce8489:p055:b015 | references_candidate | hold -->

(111) Perdew, J. P.; Burke, K.; Ernzerhof, M. Generalized Gradient Approximation Made


<!-- doc_7ed5f0ce8489:p055:b016 | references_candidate | hold -->

Simple. Phys. Rev. Lett. 1996, 77, 3865–3868.


<!-- doc_7ed5f0ce8489:p055:b017 | references_candidate | hold -->

(112) Kucukbenli, E.; Monni, M.; Adetunji, B. I.; Ge, X.; Adebayo, G. A.; Marzari, N.;


<!-- doc_7ed5f0ce8489:p055:b018 | references_candidate | hold -->

de Gironcoli, S.; Corso, A. D. Projector augmented-wave and all-electron calculations


<!-- doc_7ed5f0ce8489:p055:b019 | references_candidate | hold -->

across the periodic table: a comparison of structural and energetic properties. 2014;


<!-- doc_7ed5f0ce8489:p055:b020 | references_candidate | hold -->

http://arxiv.org/abs/1404.3015, arXiv:1404.3015.


<!-- doc_7ed5f0ce8489:p055:b021 | references_candidate | hold -->

(113) Garrity, K. F.; Bennett, J. W.; Rabe, K. M.; Vanderbilt, D. Pseudopotentials for


<!-- doc_7ed5f0ce8489:p055:b022 | references_candidate | hold -->

high-throughput DFT calculations. Comput. Mater. Sci. 2014, 81, 446–452.


<!-- doc_7ed5f0ce8489:p055:b023 | references_candidate | hold -->

(114) Dal Corso, A. Pseudopotentials periodic table: From H to Pu. Comput. Mater. Sci.


<!-- doc_7ed5f0ce8489:p055:b024 | references_candidate | hold -->

2014, 95, 337–350.


<!-- doc_7ed5f0ce8489:p055:b025 | references_candidate | hold -->

55


## PDF第56页 · article


<!-- doc_7ed5f0ce8489:p056:b000 | references_candidate | hold -->

(115) Lejaeghere, K.; Bihlmayer, G.; Bj¨orkman, T.; Blaha, P.; Bl¨ugel, S.; Blum, V.; Cal-


<!-- doc_7ed5f0ce8489:p056:b001 | references_candidate | hold -->

iste, D.; Castelli, I. E.; Clark, S. J.; Dal Corso, A.; de Gironcoli, S.; Deutsch, T.;


<!-- doc_7ed5f0ce8489:p056:b002 | references_candidate | hold -->

Dewhurst, J. K.; Di Marco, I.; Draxl, C.; Du lak, M.; Eriksson, O.; Flores-Livas, J. A.;


<!-- doc_7ed5f0ce8489:p056:b003 | references_candidate | hold -->

Garrity, K. F.; Genovese, L.; Giannozzi, P.; Giantomassi, M.; Goedecker, S.; Gonze, X.;


<!-- doc_7ed5f0ce8489:p056:b004 | references_candidate | hold -->

Gr˚an¨as, O.; Gross, E. K. U.; Gulans, A.; Gygi, F.; Hamann, D. R.; Hasnip, P. J.;


<!-- doc_7ed5f0ce8489:p056:b005 | references_candidate | hold -->

Holzwarth, N. A. W.; Iu¸san, D.; Jochym, D. B.; Jollet, F.; Jones, D.; Kresse, G.;


<!-- doc_7ed5f0ce8489:p056:b006 | references_candidate | hold -->

Koepernik, K.; K¨u¸c¨ukbenli, E.; Kvashnin, Y. O.; Locht, I. L. M.; Lubeck, S.;


<!-- doc_7ed5f0ce8489:p056:b007 | references_candidate | hold -->

Marsman, M.; Marzari, N.; Nitzsche, U.; Nordstr¨om, L.; Ozaki, T.; Paulatto, L.;


<!-- doc_7ed5f0ce8489:p056:b008 | references_candidate | hold -->

Pickard, C. J.; Poelmans, W.; Probert, M. I. J.; Refson, K.; Richter, M.; Rignanese, G.-


<!-- doc_7ed5f0ce8489:p056:b009 | references_candidate | hold -->

M.; Saha, S.; Scheffler, M.; Schlipf, M.; Schwarz, K.; Sharma, S.; Tavazza, F.; Thun-


<!-- doc_7ed5f0ce8489:p056:b010 | references_candidate | hold -->

str¨om, P.; Tkatchenko, A.; Torrent, M.; Vanderbilt, D.; van Setten, M. J.; Van Spey-


<!-- doc_7ed5f0ce8489:p056:b011 | references_candidate | hold -->

broeck, V.; Wills, J. M.; Yates, J. R.; Zhang, G.-X.; Cottenier, S. Reproducibility in


<!-- doc_7ed5f0ce8489:p056:b012 | references_candidate | hold -->

density functional theory calculations of solids. Science 2016, 351.


<!-- doc_7ed5f0ce8489:p056:b013 | references_candidate | hold -->

(116) Prandini, G.; Marrazzo, A.; Castelli, I. E.; Mounet, N.; Marzari, N. Precision and


<!-- doc_7ed5f0ce8489:p056:b014 | references_candidate | hold -->

efficiency in solid-state pseudopotential calculations. Npj Comput. Mater. 2018, 4,


<!-- doc_7ed5f0ce8489:p056:b015 | references_candidate | hold -->

72.


<!-- doc_7ed5f0ce8489:p056:b016 | references_candidate | hold -->

(117) Moynihan, G.; Teobaldi, G.; O’Regan, D. D. A self-consistent ground-state formulation


<!-- doc_7ed5f0ce8489:p056:b017 | references_candidate | hold -->

of the first-principles Hubbard U parameter validated on one-electron self-interaction


<!-- doc_7ed5f0ce8489:p056:b018 | references_candidate | hold -->

error. 2017; http://arxiv.org/abs/1704.08076, arXiv:1704.08076.


<!-- doc_7ed5f0ce8489:p056:b019 | references_candidate | hold -->

(118) Zu˜niga-Puelles, E.; Cardoso-Gil, R.; Bobnar, M.; Veremchuk, I.; Himcinschi, C.; Hen-


<!-- doc_7ed5f0ce8489:p056:b020 | references_candidate | hold -->

nig, C.; Kortus, J.; Heide, G.; Gumeniuk, R. Structural stability and thermoelectric


<!-- doc_7ed5f0ce8489:p056:b021 | references_candidate | hold -->

performance of high quality synthetic and natural pyrites (FeS2). Dalton Trans. 2019,


<!-- doc_7ed5f0ce8489:p056:b022 | references_candidate | hold -->

48, 10703–10713.


<!-- doc_7ed5f0ce8489:p056:b023 | references_candidate | hold -->

(119) Banjara, D.; Malozovsky, Y.; Franklin, L.; Bagayoko, D. First-principles studies of elec-


<!-- doc_7ed5f0ce8489:p056:b024 | references_candidate | hold -->

tronic, transport and bulk properties of pyrite FeS2. AIP Advances 2018, 8, 025212.


<!-- doc_7ed5f0ce8489:p056:b025 | references_candidate | hold -->

56


## PDF第57页 · article


<!-- doc_7ed5f0ce8489:p057:b000 | references_candidate | hold -->

(120) Sun, R.; Chan, M. K. Y.; Ceder, G. First-principles electronic structure and relative


<!-- doc_7ed5f0ce8489:p057:b001 | references_candidate | hold -->

stability of pyrite and marcasite: Implications for photovoltaic performance. Phys.


<!-- doc_7ed5f0ce8489:p057:b002 | references_candidate | hold -->

Rev. B 2011, 83, 235311.


<!-- doc_7ed5f0ce8489:p057:b003 | references_candidate | hold -->

(121) Eyert, V.; H¨ock, K.-H.; Fiechter, S.; Tributsch, H. Electronic structure of FeS2: The


<!-- doc_7ed5f0ce8489:p057:b004 | references_candidate | hold -->

crucial role of electron-lattice interaction. Phys. Rev. B 1998, 57, 6350–6359.


<!-- doc_7ed5f0ce8489:p057:b005 | references_candidate | hold -->

(122) Armiento, R.; Mattsson, A. E. Functional designed to include surface effects in self-


<!-- doc_7ed5f0ce8489:p057:b006 | references_candidate | hold -->

consistent density functional theory. Phys. Rev. B 2005, 72, 085108.


<!-- doc_7ed5f0ce8489:p057:b007 | references_candidate | hold -->

(123) Burns, G. Introduction to group theory with applications; Materials science and tech-


<!-- doc_7ed5f0ce8489:p057:b008 | references_candidate | hold -->

nology; Academic Press: New York, 1977.


<!-- doc_7ed5f0ce8489:p057:b009 | references_candidate | hold -->

(124) Schena, T.; Bihlmayer, G.; Bl¨ugel, S. First-principles studies of FeS2 using many-body


<!-- doc_7ed5f0ce8489:p057:b010 | references_candidate | hold -->

perturbation theory in the G0W0 approximation. Phys. Rev. B 2013, 88, 235203.


<!-- doc_7ed5f0ce8489:p057:b011 | references_candidate | hold -->

(125) Perdew, J. P.; Ernzerhof, M.; Burke, K. Rationale for mixing exact exchange with


<!-- doc_7ed5f0ce8489:p057:b012 | references_candidate | hold -->

density functional approximations. J. Chem. Phys. 1996, 105, 9982–9985.


<!-- doc_7ed5f0ce8489:p057:b013 | references_candidate | hold -->

(126) Heyd, J.; Scuseria, G. E.; Ernzerhof, M. Hybrid functionals based on a screened


<!-- doc_7ed5f0ce8489:p057:b014 | references_candidate | hold -->

Coulomb potential. J. Chem. Phys. 2003, 118, 8207–8215.


<!-- doc_7ed5f0ce8489:p057:b015 | references_candidate | hold -->

(127) Cui, Z.-H.; Wang, Y.-C.; Zhang, M.-Y.; Xu, X.; Jiang, H. Doubly Screened Hybrid


<!-- doc_7ed5f0ce8489:p057:b016 | references_candidate | hold -->

Functional: An Accurate First-Principles Approach for Both Narrow- and Wide-Gap


<!-- doc_7ed5f0ce8489:p057:b017 | references_candidate | hold -->

Semiconductors. J. Phys. Chem. Lett. 2018, 9, 2338–2345.


<!-- doc_7ed5f0ce8489:p057:b018 | references_candidate | hold -->

(128) Zhao, Y.; Truhlar, D. G. The M06 suite of density functionals for main group ther-


<!-- doc_7ed5f0ce8489:p057:b019 | references_candidate | hold -->

mochemistry, thermochemical kinetics, noncovalent interactions, excited states, and


<!-- doc_7ed5f0ce8489:p057:b020 | references_candidate | hold -->

transition elements: two new functionals and systematic testing of four M06-class


<!-- doc_7ed5f0ce8489:p057:b021 | references_candidate | hold -->

functionals and 12 other functionals. Theor. Chem. Acc. 2008, 120, 215–241.


<!-- doc_7ed5f0ce8489:p057:b022 | references_candidate | hold -->

(129) Zhang, M.-Y.; Jiang, H. Accurate Prediction of Band Structure of FeS2: A Hard Quest


<!-- doc_7ed5f0ce8489:p057:b023 | references_candidate | hold -->

of Advanced First-Principles Approaches. Front. Chem. 2021, 9, 747972.


<!-- doc_7ed5f0ce8489:p057:b024 | references_candidate | hold -->

57


## PDF第58页 · article


<!-- doc_7ed5f0ce8489:p058:b000 | references_candidate | hold -->

(130) Ennaoui, A.; Tributsch, H. Iron sulphide solar cells. Sol. Cells 1984, 13, 197–200.


<!-- doc_7ed5f0ce8489:p058:b001 | references_candidate | hold -->

(131) Phung, Q. M.; Feldt, M.; Harvey, J. N.; Pierloot, K. Toward Highly Accurate Spin


<!-- doc_7ed5f0ce8489:p058:b002 | references_candidate | hold -->

State Energetics in First-Row Transition Metal Complexes: A Combined CASPT2/CC


<!-- doc_7ed5f0ce8489:p058:b003 | references_candidate | hold -->

Approach. J. Chem. Theory Comput. 2018, 14, 2446–2455.


<!-- doc_7ed5f0ce8489:p058:b004 | references_candidate | hold -->

(132) Bajaj, A.; Janet, J. P.; Kulik, H. J. Communication: Recovering the flat-plane condi-


<!-- doc_7ed5f0ce8489:p058:b005 | references_candidate | hold -->

tion in electronic structure theory at semi-local DFT cost. J. Chem. Phys. 2017, 147,


<!-- doc_7ed5f0ce8489:p058:b006 | references_candidate | hold -->

191101.


<!-- doc_7ed5f0ce8489:p058:b007 | references_candidate | hold -->

(133) Zaanen, J.; Sawatzky, G. A.; Allen, J. W. Band gaps and electronic structure of


<!-- doc_7ed5f0ce8489:p058:b008 | references_candidate | hold -->

transition-metal compounds. Phys. Rev. Lett. 1985, 55, 418–421.


<!-- doc_7ed5f0ce8489:p058:b009 | references_candidate | hold -->

(134) Sato, H.; Enoki, T.; Isobe, M.; Ueda, Y. Transport properties and magnetism of a


<!-- doc_7ed5f0ce8489:p058:b010 | references_candidate | hold -->

helically Hund-coupled conductor: beta-MnO2. Phys. Rev. B 2000, 61, 3563–3569.


<!-- doc_7ed5f0ce8489:p058:b011 | references_candidate | hold -->

(135) Chevillot, J.-P.; Brenet, J. Influence d’ions ´etrangers sur la semi-conductibilit´e des


<!-- doc_7ed5f0ce8489:p058:b012 | references_candidate | hold -->

bioxydes de mangan`ese. C. R. Acad. Sci. Paris 1959, 278, 776–778.


<!-- doc_7ed5f0ce8489:p058:b013 | references_candidate | hold -->

(136) Druilhe, R. Nouveaux Semi-Conducteurs Magnetiques, Cristal-Lisant Dans La Struc-


<!-- doc_7ed5f0ce8489:p058:b014 | references_candidate | hold -->

ture Du Rutile. C. R. Hebd. S´eances Acad. Sci., Ser. B 1966, 653.


<!-- doc_7ed5f0ce8489:p058:b015 | references_candidate | hold -->

(137) Kumar, N.; Sen, A.; Rajendran, K.; Rameshbabu, R.; Ragupathi, J.; Therese, H. A.;


<!-- doc_7ed5f0ce8489:p058:b016 | references_candidate | hold -->

Maiyalagan, T. Morphology and phase tuning of alpha- and beta-MnO 2 nanocacti


<!-- doc_7ed5f0ce8489:p058:b017 | references_candidate | hold -->

evolved at varying modes of acid count for their well-coordinated energy storage and


<!-- doc_7ed5f0ce8489:p058:b018 | references_candidate | hold -->

visible-light-driven photocatalytic behaviour. RSC Adv. 2017, 7, 25041–25053.


<!-- doc_7ed5f0ce8489:p058:b019 | references_candidate | hold -->

(138) Bigiani, L.; Gasparotto, A.; Maccato, C.; Sada, C.; Verbeeck, J.; Andreu, T.;


<!-- doc_7ed5f0ce8489:p058:b020 | references_candidate | hold -->

Morante, J. R.; Barreca, D. Dual Improvement of beta-MnO2 Oxygen Evolution Elec-


<!-- doc_7ed5f0ce8489:p058:b021 | references_candidate | hold -->

trocatalysts via Combined Substrate Control and Surface Engineering. ChemCatChem


<!-- doc_7ed5f0ce8489:p058:b022 | references_candidate | hold -->

2020, 12, 5984–5992.


<!-- doc_7ed5f0ce8489:p058:b023 | references_candidate | hold -->

58


## PDF第59页 · article


<!-- doc_7ed5f0ce8489:p059:b000 | references_candidate | hold -->

(139) Franchini, C.; Podloucky, R.; Paier, J.; Marsman, M.; Kresse, G. Ground-state proper-


<!-- doc_7ed5f0ce8489:p059:b001 | references_candidate | hold -->

ties of multivalent manganese oxides: Density functional and hybrid density functional


<!-- doc_7ed5f0ce8489:p059:b002 | references_candidate | hold -->

calculations. Phys. Rev. B 2007, 75, 195128.


<!-- doc_7ed5f0ce8489:p059:b003 | references_candidate | hold -->

(140) Lim, J. S.; Saldana-Greco, D.; Rappe, A. M. Improved pseudopotential transferability


<!-- doc_7ed5f0ce8489:p059:b004 | references_candidate | hold -->

for magnetic and electronic properties of binary manganese oxides from DFT+U+J


<!-- doc_7ed5f0ce8489:p059:b005 | references_candidate | hold -->

calculations. Phys. Rev. B 2016, 94, 165151.


<!-- doc_7ed5f0ce8489:p059:b006 | references_candidate | hold -->

(141) Bolzan, A.; Fong, C.; Kennedy, B.; Howard, C. Powder Neutron Diffraction Study of


<!-- doc_7ed5f0ce8489:p059:b007 | references_candidate | hold -->

Pyrolusite, beta-MnO2. Aust. J. Chem. 1993, 46, 939.


<!-- doc_7ed5f0ce8489:p059:b008 | references_candidate | hold -->

(142) Huber, S. P.; Zoupanos, S.; Uhrin, M.; Talirz, L.; Kahle, L.; H¨auselmann, R.;


<!-- doc_7ed5f0ce8489:p059:b009 | references_candidate | hold -->

Gresch, D.; M¨uller, T.; Yakutovich, A. V.; Andersen, C. W.; Ramirez, F. F.;


<!-- doc_7ed5f0ce8489:p059:b010 | references_candidate | hold -->

Adorf, C. S.; Gargiulo, F.; Kumbhar, S.; Passaro, E.; Johnston, C.; Merkys, A.;


<!-- doc_7ed5f0ce8489:p059:b011 | references_candidate | hold -->

Cepellotti, A.; Mounet, N.; Marzari, N.; Kozinsky, B.; Pizzi, G. AiiDA 1.0, a Scal-


<!-- doc_7ed5f0ce8489:p059:b012 | references_candidate | hold -->

able Computational Infrastructure for Automated Reproducible Workflows and Data


<!-- doc_7ed5f0ce8489:p059:b013 | references_candidate | hold -->

Provenance. Sci. Data 2020, 7, 300.


<!-- doc_7ed5f0ce8489:p059:b014 | references_candidate | hold -->

(143) Uhrin, M.; Huber, S. P.; Yu, J.; Marzari, N.; Pizzi, G. Workflows in AiiDA: Engi-


<!-- doc_7ed5f0ce8489:p059:b015 | references_candidate | hold -->

neering a high-throughput, event-based engine for robust and modular computational


<!-- doc_7ed5f0ce8489:p059:b016 | references_candidate | hold -->

workflows. Comput. Mater. Sci. 2021, 187, 110086.


<!-- doc_7ed5f0ce8489:p059:b017 | references_candidate | hold -->

(144) Himmetoglu, B.; Wentzcovitch, R. M.; Cococcioni, M. First-principles study of elec-


<!-- doc_7ed5f0ce8489:p059:b018 | references_candidate | hold -->

tronic and structural properties of CuO. Phys. Rev. B 2011, 84, 115108.


<!-- doc_7ed5f0ce8489:p059:b019 | references_candidate | hold -->

(145) Mori-S´anchez, P.; Cohen, A. J.; Yang, W. Discontinuous Nature of the Exchange-


<!-- doc_7ed5f0ce8489:p059:b020 | references_candidate | hold -->

Correlation Functional in Strongly Correlated Systems. Phys. Rev. Lett. 2009, 102,


<!-- doc_7ed5f0ce8489:p059:b021 | references_candidate | hold -->

066403.


<!-- doc_7ed5f0ce8489:p059:b022 | references_candidate | hold -->

59
