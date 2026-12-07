

## Bayesian Force Fields from Active Learning for Simulation of Inter-Dimensional Transformation of Stanene

Yu Xie,$^{1,*}$ Jonathan Vandermause,$^{1}$ Lixin Sun,$^{1}$ Andrea Cepellotti,$^{1}$ and Boris Kozinsky$^{1,2,\dagger}$

$^{1}$John A. Paulson School of Engineering and Applied Sciences, Harvard University, Cambridge, MA 02138, USA  
$^{2}$Robert Bosch LLC, Research and Technology Center, Cambridge, Massachusetts 02142, USA

## Abstract

We present a way to dramatically accelerate Gaussian process models for interatomic force fields based on many-body kernels by mapping both forces and uncertainties onto functions of low-dimensional features. This allows for automated active learning of models combining near-quantum accuracy, built-in uncertainty, and constant cost of evaluation that is comparable to classical analytical models, capable of simulating millions of atoms. Using this approach, we perform large scale molecular dynamics simulations of the stability of the stanene monolayer. We discover an unusual phase transformation mechanism of 2D stanene, where ripples lead to nucleation of bilayer defects, densification into a disordered multilayer structure, followed by formation of bulk liquid at high temperature or nucleation and growth of the 3D bcc crystal at low temperature. The presented method opens possibilities for rapid development of fast accurate uncertainty-aware models for simulating long-time large-scale dynamics of complex materials.

$^{*}$ xiey@g.harvard.edu

$^{\dagger}$ bkoz@seas.harvard.edu

Density functional theory (DFT) is one of the most successful methods for simulating condensed matter thanks to a reasonable accuracy for a wide range of systems. Ab-initio molecular dynamics (AIMD) offers a way to simulate the atomic motion using forces computed at the DFT level. Unfortunately, computational requirements limit the time-scale and size of AIMD simulations to a few hundred atoms for a few hundred picoseconds of time, precluding investigation of phase transitions and heterogeneous reactions. Such large-scale molecular dynamics (MD) simulation must resort to empirically derived analytical interatomic force fields with fixed functional form $[1-4]$, trading accuracy and transferability for larger length and time scales. Classical analytical force fields often do not match the accuracy of ab-initio results, limiting simulations to describing results qualitatively at best or, at worst, deviating from the correct behavior. In order to broaden the reach of computational simulations, it would be desirable to compute forces with ab-initio accuracy at the same cost of classical interatomic force fields.

In recent years, machine learning (ML) algorithms emerged as powerful tools in regression and classification problems. This interest has inspired several works to develop ML algorithms for interatomic force fields, for example neural-networks (NN) $[5–12]$, MTP $[13–15]$, FLARE $[16, 17]$, GAP $[18–21]$, SNAP $[22]$, SchNet $[23–25]$, DeePMD $[26–28]$, among others. All these machine learning potentials can make predictions at near ab-initio accuracy, while greatly reducing the computational cost compared to DFT.

However, most machine learning models have no predictive distributions which provide uncertainty for energy/force predictions. Without uncertainty, the training data is generally selected from ab-initio calculations via a manual or random scheme. Determining the reliability of the force fields then becomes difficult, which could result in untrustworthy configurations in the molecular dynamics simulations. Therefore, uncertainty quantification is a highly desirable capability $[29, 30]$. Neural network potentials, e.g. ANI $[11, 31]$ uses ensemble disagreement as an uncertainty measure. This statistical approach is, however, not guaranteed to yield reliable calibrated uncertainty. In addition, NN approaches usually require tens of thousands of data for training, and are a few orders of magnitude slower than analytical force fields. Bayesian models are promising for uncertainty quantification in atomistic simulations since they have an internal principled uncertainty quantification.

mechanism, the variance of the posterior prediction distribution, which can be used to keep track of the error on forces during a molecular dynamics (MD) run. For instance, Jinnouchi et al. [32, 33] used high-dimensional SOAP descriptors with Bayesian linear regression [19]. Gaussian Process (GP) regression [18, 19, 34–36] is a Bayesian method that has been shown to learn accurate forces with relatively small training data sets. Bartok et al. [21] used GP uncertainty with the GAP/SOAP framework to obtain only qualitative estimates of the force field's accuracy. Recently Vandermause et al. [16] demonstrated a GP-based Bayesian active learning (BAL) scheme in the FLARE framework, utilizing rigorously principled and quantitatively calibrated uncertainty, applying it to a variety of multi-component materials.

In the most common form, however, GP models require using the whole training data set for prediction of both the force and uncertainty, meaning that the computational cost of prediction grows linearly with the size of the training set, and so accuracy increases together with computational cost. In complex multi-component structures, more than $O(10^{2})$ training structures or $O(10^{3})$ local environments are typically required to construct an accurate GP model, which makes predictions slow $[37, 38]$. Because of the linear scaling of GP, the on-the-fly training becomes slower as more data are collected. This precludes the active learning of GP on larger system sizes which may be needed due to finite size effects, as well as longer time scales needed to explore phase space more thoroughly. To accelerate the on-the-fly training, fast and lossless mappings as approximations of both the force and uncertainty are desired, such that the mappings can replace GP to make predictions during the Bayesian active learning.

The force mapping has been addressed by Glielmo et al.$[34–36]$ and Vandermause et al.$[16]$. They noted that, for a suitable choice of the n-body kernel function, it is possible to decompose GP force/energy prediction into a summation of low-dimensional functions of atomic positions. As a result, one can construct a parametric mapping of the n-body kernel function combined with a fixed training set. This approach reaches a constant scaling, which increases the speed of the GP model without accuracy loss. We also present the formalism of the force mapping in the Methods section.

Since the uncertainty plays a central role in the on-the-fly training $[16]$ and also suffers from the linear-scaling complexity with respect to the training set size, it is desirable to have a similar mapping of the uncertainty as that of the force. However, this was not attempted in $[16, 34–36]$, since the mathematical form of the predictive variance results in

decomposition with twice the dimension of the corresponding mean function, dramatically increasing the computational cost of their evaluation with spline interpolation. Thus, to date there is no method that combines high accuracy, modest training data requirement and fast prediction of both forces and their principled Bayesian uncertainty. In this work, we introduce a dimensionality reduction technique for the uncertainty mapping, such that the interpolation can be done on the same dimensionality as the force mapping, enabling development and application of efficient Bayesian force field (BFF) models for complex materials. The mathematical formalism of the uncertainty mapping is presented in the Methods section.

In this article, we present an accurate mapping of both force (mean) and uncertainty (variance) implemented as the Mapped Gaussian Process (MGP) method. As a result, the MGP method benefits from the capability of quantifying uncertainty, while at the same time retaining cost independent of training size. The original BAL with GP can then be accelerated by the fast evaluation of forces and uncertainties of MGP. The training can also be extended to larger system sizes and longer time scales that are challenging for the full GP. To illustrate the performance for large-scale dynamics simulations, we incorporate the MGP force field with mean-only mapping in the parallel MD simulation code LAMMPS $[39]$, and apply it to the investigation of phase transformation dynamics. The MGP force field is shown to be efficient for large-scale (million atom) simulations, achieving speeds comparable to classical analytical force fields, several orders of magnitude faster than available NN or full GP approaches.

As a test application, we focus on stanene, a 2D material that has recently gathered attention as a quantum spin Hall insulator $[40]$. Moreover, the only published force field for stanene is, to the best of our knowledge, the bond-order potential by Cherukara et al.$[41]$, which is fitted to capture stanene's low-temperature crystalline characteristics but, as common to many empirical interatomic potentials, suffers in accuracy near the melting temperature. In particular, we show that MGP is capable of rapidly learning to describe a wide range of temperatures, below and around the melting temperature, and that we can efficiently monitor the uncertainty on forces at each time step of the molecular dynamics, and use this capability to iteratively increase the accuracy of the force field by hierarchical active training. Using parallel simulations of large-scale structures, we characterize the unusual phase transition, where the 2D monolayer transforms to bcc bulk Sn at the temperature of

200K, and melts to ultimately form a 3D liquid phase at the temperature of 500K.

## RESULTS

## Accelerated Bayesian Active Learning with Mapped Gaussian Processes

In a MD simulation, it is likely that the system will evolve to atomic configurations unseen before, and are far from those in the training set. In this situation, the uncertainties of the predictions will grow to large values which may be considered unsatisfactory. Therefore, it is desirable to obtain an accurate estimate of the forces for such configurations using a relatively expensive first principles calculation, and add this new information to the training set of the GP regression model.

This procedure is referred to as Bayesian Active Learning (BAL), where training examples are added on the fly as more information is obtained about the problem. Bayesian machine learning models such as GP are particularly well-suited to such uncertainty-based active learning approaches, as they provide a well-defined probability distribution over model outputs which can be used to extract rigorous estimates of model uncertainty for any test point $[42, 43]$.

Here we adopt BAL to achieve automatic training of models for atomic forces, expanding on our earlier workflow $[16]$. This way the accuracy of the GP model increases with time, particularly in the configuration regions that are less explored and likely to be inaccurate.

![The image illustrates a workflow combining molecular dynamics and active learning for computational chemistry. It shows how uncertainty is managed through Bayesian force fields, DFT calculations, and GP regression models, with iterations depicted on the right.](https://sce-test.oss-cn-shanghai.aliyuncs.com/261127164304023_6821_2567de19e7546d90838f90eef4552438/imgs/image4-2.jpg)

FIG. 1. Bayesian active learning (BAL) workflow with MGP. Iterations of BAL can be run for different system sizes to refine the force field.

As mentioned above, GP regression cost scales linearly with the training set size, so the prediction of forces and uncertainties becomes more expensive as the BAL algorithm keeps adding data to the training set, hindering simulations of complex materials systems. The MGP approach is an essentially exact mapping of both mean and variance of the predicted forces from a full GP model for a fixed training set to a low-dimensional spline model. This approach has the ability to accelerate prediction of not only the mean, but also GP's internal uncertainty without loss of accuracy. MGP is incorporated into the BAL workflow as depicted in Fig.1. In this scheme, the mapping is constructed every time the GP model is updated. Atomic forces and their uncertainties for MD are produced by MGP, reducing the computational cost of the full original GP prediction by orders of magnitude. We stress that not only is the MGP BFF faster than the original GP, but also its speedup is more pronounced as the training data set size $N _ {T}$ increases. This is especially critical in complex systems with multiple atomic and molecular species and phases, where more training configurations are needed.

In addition, fast evaluation of forces and their variances enables training the force field model on larger system sizes. Therefore, we can train the BFF using a hierarchical scheme, i.e. for different system sizes, we can run several iterations of active learning. First, a small system size is used to train the BFF using the BAL workflow. Then, we perform BAL on a larger system size, where DFT calculations are more expensive but are needed less frequently, in order to capture potentially new unexplored configurations such as defects that are automatically identified as high uncertainty by the model of the previous step. We note that DFT calculations scale as the 3rd power of the number of electrons in the system, so it is efficient to perform most of the training at smaller sizes, and to only require re-training on fewer large-scale structures. This way the hierarchical training scheme helps to overcome finite size effects and explore phenomena that cannot be captured with small system sizes, such as phase transformations.

## Case Study: 2D to 3D Transformation of Stanene

To illustrate our method, we apply the mapped on-the-fly workflow (Fig.1) to study the phase transformation of stanene, a two-dimensional slightly buckled honeycomb lattice of tin. This structure has received much attention recently due to its unique topological electronic

properties. Stanene can be synthesized by molecular beam epitaxy $[44]$ and has been shown to have topologically protected states in the band gap $[45]$. Moreover, tri-layer stanene is a superconductor $[46]$. As a demonstration of our methodology, here we want to focus on the less studied aspects of thermodynamic stability and phase transition mechanisms of free standing stanene. We note that a substrate is currently always used in the growth of stanene monolayers, and the interaction between the monolayer and the substrate will be investigated in a future work. By studying the intrinsic thermodynamics properties of the free-standing stanene, we are able to examine its stability and decomposition timescales as a function of temperature, which are relevant for device engineering.

Despite the intense interest, capability is still lacking for accurate modeling of thermodynamic properties and phase stability of stanene, and most other 2D materials, for which $\sim$nm scale supercells are required. Such simulations are beyond the ability of DFT, and to the best of our knowledge, the only published classical force field for stanene is a bond-order potential (BOP) [41]. Our focus is on developing an accurate potential to model the 2D melting process, which is a notoriously difficult problem to tackle with existing classical force fields. In fact, describing the melting mechanism of a 2D material is a highly non-trivial problem, since it can be characterized by specific behaviors such as defect formation and nucleation. For example, the melting of graphene is thought to occur in a temperature range between 4000K and 6000K [47–49], and seems to be characterized by the formation of defects, while above 6000K the structure melts directly into a totally disordered configuration. Since bulk tin melts at a much lower temperature ($\sim$ 500K) than graphite ($\sim$ 4300K), we expect that stanene will transform at a relatively low temperature. However, little is known about its melting mechanism and transition temperature. The MGP method is uniquely suited to describe the transformation processes, as it is scalable to large systems and capable of accurately describing any configuration that is sufficiently close to the training data.

To train the force field for stanene, we start by training the MGP BFF using the BAL loop on a small system size, and gradually increase the size of the simulation, iteratively improving upon the force field developed for the smaller size.

The DFT settings and the hyperparameters of GP are shown in Supplementary Table 1. The parameters of MGP model are shown in Supplementary Table 2. The atomic configurations are plotted by OVITO $[50]$.

The first iteration of training is started with a $4 \times  4 \times  1$ supercell of stanene (32 atoms in

total) and a 20 ps long MD simulation at a temperature of 50K. Subsequently, we increase the temperature of the system at 300K, 500K and 800K by velocity rescaling, and let the system evolve for 20, 30 and 30 ps respectively. This way we efficiently augment the training set with relevant configurations. During the simulation, DFT was called whenever the uncertainty on any single force component exceeded the current optimized noise parameter of the Gaussian process, after which the N = 1 atomic environment with the highest force uncertainty was added to the training set. Fig.2b shows the mean square displacement (MSD) of atoms during the on-the-fly BAL training. As one would expect, the DFT is called multiple times at the beginning of the MD simulation, since the model needs to build an initial training data set to make force predictions. Additionally, the DFT is called whenever temperature is increased, as the trajectory explores new configurations that have not been visited before. Clearly, the variance increases rapidly when temperature is increased.

![The image shows a molecular structure diagram labeled 'a' and a graph labeled 'b'. The diagram illustrates a hexagonal lattice with atoms connected by bonds, highlighting an atom 'a' and a bond 'i-d'. The graph plots Mean Square Displacement (MSD) over simulation time, indicating DFT calls at different temperatures.](https://sce-test.oss-cn-shanghai.aliyuncs.com/261127164304023_6821_2567de19e7546d90838f90eef4552438/imgs/image7-2.jpg)

FIG. 2. Bayesian active learning of stanene. a. Pristine stanene, top view and front view. b. Atomic mean square displacement (MSD) of the on-the-fly training trajectory. The solid black line shows the MSD of the 32 atoms, the color blocks indicate time intervals corresponding to different temperatures, and the red dots represent events when DFT calculations are called as the uncertainty predictions exceed the data acquisition decision threshold and new data is added to the training set.

In this small simulation, the stanene monolayer decomposes at 800K, where Sn atoms start moving around the simulation cell. This allows us to augment the training set with such disordered configurations. However, the small size of the simulation cell does not yet allow us to draw conclusions about the melting process of stanene: for this, we need a larger

simulation cell.

![The image displays graphs and visualizations related to molecular dynamics simulations, including uncertainty plots, force prediction MAEs, and molecular structures with color-coded height and coordination numbers.](https://sce-test.oss-cn-shanghai.aliyuncs.com/261127164304023_6821_2567de19e7546d90838f90eef4552438/imgs/image8-2.jpg)

FIG. 3. Uncertainty and accuracy in the Bayesian active learning. a. Uncertainty of the force predictions in the whole MD trajectory decreases in three iterations. b. Mean absolute errors (MAE) of MGP forces against DFT in three iterations, validated on atomic structures of different phases. c. Upper: A snapshot of 2048 atoms from MD simulation at 500K, colored by MGP uncertainty. The outlined area has highest predicted uncertainty, since it contains a defect and a compact region not known to the first MGP model. Lower-left: Zoomed-in structure of the region of high uncertainty, colored by atomic heights (z-coordinate) to show the bilayer structure of the defect. Lower-right: The same snapshot colored by coordination number, which shows strong correlation with the uncertainty measure.

We continue with our hierarchical active learning scheme to refine the force field, but retaining the training data from the previous smaller MD run. We now increase the number of atoms in the simulation, which allows us to explore additional atomic configurations and improve the quality of the model. Since the system becomes larger and more computationally

expensive, instead of updating the model at each learning step, we update it at the end of each MD simulation. This “batching” approach is one of many possible training schemes and is chosen for reasons of efficiency. The procedure is as below:

1. Run MD simulation on a system of a given size with MGP;

2. Predict mapped uncertainties for the frames from the MD trajectory;

3. Select frames of highest uncertainties in different structures (crystal, transition state and disordered phase) for additional DFT calculations;

4. Add atomic environments from those frames based on uncertainty to the training set of GP;

5. Construct a new MGP BFF using the updated GP;

6. Repeat the process for same or larger simulation using the new BFF.

The above steps form one iteration, and can be run several times to refine the force field. In our force field training for stanene, we performed one iteration of 32 atoms as described before, and two iterations all on the system size of 200 atoms at 500K, a relatively high temperature to explore diverse structures in the configuration phase space. We denote the MGP BFF from the on-the-fly training of 32 atoms as MGP-1, the ones from the two iterations of training on 200 atoms as MGP-2 and MGP-3. MD are simulated by MGP-1, 2, 3 and the predicted uncertainties of the frames from the three MD trajectories predicted by MGP BFF are shown in Fig.3a. First, there is a drastic increase of uncertainty within each trajectory at a certain time. This increase corresponds to the transition from crystal lattice to a disordered phase, so the uncertainty acts as an automatic indicator of the structural change. Next, the uncertainties of MGP-1, 2, 3 decrease iteration by iteration, indicating our model becomes more confident as it collects more data. The mean absolute error (MAE) of force predictions of MGP BFF against DFT is investigated, as presented in Fig.3b, showing that MGP BFF becomes also more accurate with each subsequent training iterations. The accuracy of force prediction from MGP force field is also much higher than BOP [41] for different phases of stanene, as shown in Supplementary Table 4.

It is worth noting that in the transition process of the simulation by MGP-1, there appear a bi-layer stacked defect and a specific compact triangular lattice around the defect. It is a

visibly new ordered structure different from the hexagonal stanene, and is thus missing in the initial training set, as shown in Fig.3c. The uncertainty is low in honeycomb lattice, as expected, and becomes high around the bi-layer defect, exhibiting also a strong correlation with the coordination number. Thus, the mapped uncertainty is an accurate automatic indicator of the novelty of the new configurations. We note that after iterative model refinement by the hierarchical training scheme, the triangular lattice no longer appears in the simulation. This example illustrates how the hierarchical active learning scheme helps avoid qualitatively incorrect results that arise due to the a priori unknown relevant configurations. In contrast, a single-pass training of a force field based on manually chosen configurations is very likely to result in non-physical predictions.

To investigate the full phase transition mechanism of stanene, we consider low temperature (below 200K) and high temperature (above 500K) values, corresponding to the crystal and liquid phase for bulk tin. In studying the graphite-diamond transition, Khaliullin et al.$^{[51]}$ identified that nucleation and growth of the disordered phase play key roles in the phase transition process. We also find that in stanene the phase transition begins with the appearance of defects and the consequent nucleation and growth of the disordered phase that eventually transforms the structure.

From DFT ab-initio calculations, the ground state energy of honeycomb monolayer is $\sim0.38$ eV/atom higher than the bulk, so the 2D monolayer structure is expected to be metastable. The full transformation described below is therefore a sequence of 2D melting, followed by a kinetically controlled transition to the bulk phase of lower free energy. We set up the simulation of stanene monolayer of size $15.6nm \times  18.1nm$ (3000 atoms), and run MD in the NPT ensemble for 3 ns at the temperature of 200K. We discover that the ordered honeycomb monolayer loses long-range order and undergoes densification, and finally rearranges into the bcc bulk structure spontaneously, following three transformation steps. At first, the atoms vibrate around the honeycomb lattice sites, and the monolayer remains in its ordered 2D phase (Fig.4a - 0.3 ns). The main deviation from the ideal lattice is the out-of-plane rippling due to membrane fluctuations. The fluctuating ripples are similar to what was reported in simulations of graphene $[47-49]$. Next, double-layer stacking defects appear due to buckling and densification. These defect regions grow and quickly expand to the whole system, indicative of a first order phase transition in 2D. The atomic configuration appears to be a “disordered” phase (Fig.4a - 0.8 ns). In this stage, the structure becomes

denser and increasingly three-dimensional driven by energetic gains from increasing Sn atom coordination, with the unit cell dimensions shrinking. Finally, patches of bcc lattice nucleate during the atomic rearrangement (Fig.4a - 1.6 ns), and those patches grow until the whole system forms the crystal bcc slab and atoms start vibrating around the lattice sites (Fig.4a - 2 ns).

The stable phase of bulk tin below 286.35K is expected to be the $\alpha$-phase with the diamond structure, which is different from what we observe here. The reason for the formation of the bcc phase is kinetic rather than thermodynamic, caused by a lower free energy barrier separating the 3D disordered structure from the bcc phase than the $\alpha$-phase, making the former phase more kinetically accessible. One well-known example is the graphite-diamond transition, in which the meta-stable hexagonal diamond (HD) is obtained from hexagonal graphite (HG) in most laboratory synthesis, instead of the more thermodynamically stable cubic diamond (CD) $[52–56]$. Computational study $[51]$ reveals that the higher in-layer distortions result in higher energy barrier for HG - CD than HG - HD transformation, under most of the experimental conditions. We observe that the 2D stacking order-disorder and the 3D crystallization transformation steps proceed via nucleation and growth, where the defect nuclei grow and turn the whole system into the intermediate disordered dense phase, while in the second step the bcc nuclei appear from the disordered configuration and grow, turning the system into the bcc crystal phase. Our simulation result implies the meta-stability of the free-standing stanene monolayer. The evidences provided by the MD simulation are consistent with the experimental fact that all the existing growths of the stanene monolayer are achieved on substrates $[3, 44–46, 57–59]$. The role that the substrate plays in stabilizing the two-dimensional stanene monolayer is thus of great interests and realistic significance, and will be investigated in our future work.

To investigate the melting behavior at higher temperature, we focus on a 600 ps long MD run that starts from a pristine sample of stanene with size $39.4nm \times  22.7nm$ (10,000 atoms) at $\sim 500K$. A few frames of this simulation are shown in Fig.4b. The melting process can also be identified as three stages. The first stage is the development of large out-of-plane ripples in the free-standing 2D lattice. In the second stage, at around 100 ps, double-layer defects in the monolayer form and agglomerate, causing densification. After 200 ps, densification due to large patches of disordered structures lead to the formation of holes, and a large void area grows. We observe breaking of the 2-dimensionality of the crystal and formation of stacked

![The image shows a series of blue and orange dot patterns representing molecular structures at different time intervals, ranging from 0.3 ns to 600 ps.](https://sce-test.oss-cn-shanghai.aliyuncs.com/261127164304023_6821_2567de19e7546d90838f90eef4552438/imgs/image12-2.jpg)

FIG. 4. Large-scale molecular dynamics simulation of the inter-dimensional transformation of stanene. a. The monolayer - bulk transition at $\sim$ 200K. Using common neighbor analysis, the orange atoms are identified as bcc sites, and atoms of other colors are identified as other sites. b. Frames from $\sim$ 500K NPT simulation with 10,000 atoms (39.4nm $\times$ 22.7nm) at 100, 200, 400 and 600 ps, showing the melting process of the monolayer.

configurations where atoms climb over other atoms of 2D stanene. In the third stage, the disordered stacked configurations shrink into spherical liquid droplets connected by a neck (400 ps). Subsequently the droplets merge to form a large sphere, minimizing the surface energy (600 ps). In Supplementary Figure 3, we include more discussions and animations of the transition processes.

## Performance

In this section, we discuss the computational cost of the MGP model in application to large scale MD simulations, and its advantages and limitations. Timing results are shown in Fig.5a, comparing different models including DFT, full GP (without mapping; implemented in Python), MGP (with mapped force and uncertainty; Python), MGP-F (MGP with force prediction only; Python), MGP (force only; implemented in LAMMPS) and BOP (LAMMPS force field). For DFT, we tested prediction time for system sizes of 32 atoms and 200 atoms, where computational cost grows as the cube of the system size. The other algorithms' cost scales linearly with system size, since they rely on local environments with finite cutoff.

radius, we measure the same per atom computational cost for both system sizes.

![The image shows two graphs comparing computational times and costs for different methods: DFT, GP, MGP (python), MGP-F (python), LAMMPS, and BOP. Graph a compares time per atom across methods with varying system sizes. Graph b illustrates computational cost versus the number of atoms, highlighting linear scaling for ordered and disordered systems.](https://sce-test.oss-cn-shanghai.aliyuncs.com/261127164304023_6821_2567de19e7546d90838f90eef4552438/imgs/image13-2.jpg)

FIG. 5. Computational cost and scaling. a. The comparison of prediction time (s × processors/atom) between DFT, full GP, MGP (Python, with force and uncertainty), MGP-F (Python, with force only), MGP (LAMMPS, with force only), BOP (LAMMPS). b. The scaling of MGP in LAMMPS with respect to different system sizes, in different phases. Green: 2D honeycomb lattice. Blue: 3D dense liquid.

It is important to highlight the acceleration of the MGP relative to the original full GP. We present the timings of GP and MGP built from different training set sizes (100 and 400 training data) in Fig.5, where the GP scales linearly. MGP-F (without uncertainty) and MGP (with uncertainty, fixed rank) are independent of the training set size. In the

stanene system MGP BFF is two orders of magnitude faster than GP with $O(10^{2})$ training data points when both force and variance are predicted, and the speedup becomes more significant as the GP collects more training data, as reported in Supplementary Figure 4. We also note that although the prediction of MGP gets rid of the linear scaling with training set size, the construction of the mappings does scale linearly with training set size, since it requires GP to make prediction on each grid point.



<table><tr><td>System size (atoms)</td><td>1,000,000</td></tr><tr><td>CPU number</td><td>256</td></tr><tr><td>Thermostat</td><td>NVT</td></tr><tr><td>Temperature (K)</td><td>100</td></tr><tr><td>BOP cutoff (\AA)</td><td>6.0</td></tr><tr><td>MGP cutoff (Å)</td><td>7.2</td></tr><tr><td>BOP speed (atom·timestep/processor/s)</td><td>$\sim 2.3\times10^6$</td></tr><tr><td>MGP speed (atom·timestep/processor/s)</td><td>$\sim 5.0\times10^5$</td></tr></table>

TABLE 1. Performance in LAMMPS

The cost of the MGP force field implemented in LAMMPS (force-only) is comparable to that of empirical interatomic BOP force field, since both BOP and MGP models consider interatomic distances within the local environment of a central atom and thus have similar computational cost at the same cutoff radius. For accurate simulations, however, the MGP uses a larger cutoff radius (7.2Å) than what is used by the BOP (6Å), and thus a simulation with our MGP force field for stanene is slower by a factor of 4 ∼ 7 approximately, see our test of 1 million atoms in Table 1. The computational cost of the MGP force field in LAMMPS as a function of the system size is shown in Fig.5b. The prefactor of the linear dependence depends on the number of pairs and triplets within a local environment. The scaling factor for the 2D honeycomb lattice structure is lower than for the dense 3D liquid, because each atom in the 3D liquid has more neighbors than the honeycomb lattice within the same cutoff radius.

The hierarchical active learning scheme adopted here is an efficient path to systematically improve the force field. However, it must be noted that the training is still limited by the system sizes that can be tackled with a DFT calculation. In fact, DFT calculations

with thousands of atoms are unaffordable. To circumvent this problem, regions of high uncertainties may be cropped out of the large simulation cell, in order to perform DFT calculation on a smaller subset of atoms with a relevant structure. In this direction, we note that uncertainty is a local predicted property in MGP BFF, indicating how each atom contributes to the total uncertainty. In the Fig.3c we show that the largest uncertainty in an MD frame of 2048 atoms comes from regions close to defects, since these configurations are missing in the training set for that particular model. Therefore, one may use the uncertainty to automatically select a section of the crystal close to the high-uncertainty region, and use a DFT simulation to add a training data point to the MGP. Automatically constructing such structures remains an open challenge in complex materials. However, access to the local uncertainty for each force prediction already allows for assessment of reliability of simulations, and is central to the paradigm of BFFs.

Finally, we mention that the descriptive power of our current BFF is limited due to the lack of full many-body interactions in GP kernel, since the n-body kernel only uses low-dimensional functions of crystal coordinates. In this work, we have implemented the MGP for 2- and 3-body interactions, which, for the mapping problem, translate to interpolation problems in 3 dimensions. The approach may be extended to higher interaction orders at the expense of computational efficiency, but it becomes expensive in terms of both computation and storage requirements for splines on uniform grids to reach a satisfactory accuracy. Many-body descriptors can be taken into account to increase the descriptive power. To map it in the same way as the methodology we introduced, it is necessary to have a descriptor such that it can be decomposed into low-dimensional functions. For example, the SOAP approach of Refs. $[32, 33]$ cannot be mapped using the methodology followed in this work, since it relies on a high-dimensional descriptor. In particular, the interpolation procedure may be too computationally expensive to be a viable solution.

## DISCUSSION

In conclusion, we present an extended method for mapping the Gaussian Process regression model with many-body kernels, where we accurately parameterize both the force and its variance obtained from the original Bayesian model as functions of atomic configurations. The mapped forces and their variance are then utilized in an active learning workflow to ob

tain a machine learned force field that includes its own uncertainty, the first realization of a fast Bayesian force field. The resulting model has near-quantum accuracy and computational cost comparable to empirical analytical interatomic potentials. Large scale simulations are used as a demonstration to investigate the microscopic details of inter-dimensional transformation behavior of 2D stanene into 3D tin. We discover that the transformation proceeds by nucleation of bilayer defects, densification due to continued disordered multilayer stacking, and finally conversion into either crystalline or molten bulk tin, depending on temperature. This application shows that we can actively monitor the uncertainties of force predictions during molecular dynamics simulations and iteratively improve the model as the material undergoes reorganization, exploring diverse structures in the configuration phase space. The ability to reach simulation sizes of over 1 million atoms is promising for application of machine learning force fields to study phase diagrams and transformation dynamics of complex systems, while automated active learning of force fields opens a way to accelerate wide-range material design and discovery.

## METHODS

## Background: Gaussian Process Force Field

In this section, we summarize the GP model introduced in Ref. [16]. From here on, we use bold letters to denote matrices/vectors and regular letters for scalars/numbers.

An atomic configuration is defined by atomic coordinates $R _ {\alpha}$, a vector of dimension equal to the number of atoms $N _ {atoms}$, where $\alpha$ labels the three Cartesian directions $\alpha = x, y, z$. While in general the crystal may contain atoms of different species, we here consider only a single species case for the sake of simplicity. The results can be extended to the multicomponent case, which is discussed in Supplementary Method 1.

The objective of the GP regression model is to predict the forces $F _ {\alpha}$ for an given atomic configuration $R _ {\alpha}$. To this aim, we associate the forces of an atom i, $F _ {i,\alpha}$, to the local environment around this atom $\rho _ {i}$. $F _ {i,\alpha}$ can then be computed by comparing its environment with a training data set of atomic environments with known forces, which is quantified by distance d between the target environment and the training set.

The atomic environment $\rho _ {i}$ of the atom i is defined as all the atoms that are within a

sphere of a cutoff radius $r _ {cut}$ centered at the atom i. We proceed by partitioning this atomic environment $\rho _ {i}$ into a set of n-atom subsets, denoted by $\rho _ {i}^{(n)}$. A distance $d^{(n)}$ can be defined to quantify the difference between environments. We show examples of n=2 and n=3 on the construction of $\rho _ {i}^{(n)}$ and $d^{(n)}$. For n=2, $\rho _ {i}^{(2)}$ is a set of pairs p, between central atom i and another atom $i'$ in $\rho _ {i}$,

$$
\rho_{i}^{(2)}=\{p=(i,i^{'});i^{'}\in\rho_{i},i^{'}\neq i\}; \qquad\qquad\qquad\qquad\qquad\qquad\qquad\qquad\qquad\qquad\qquad\qquad(1)
$$

To each atomic pair p we associate an interatomic distance $r _ {p}$ between the two atoms. The distance metric between two pairs p and q is then defined as $(r _ {p} - r _ {q})^{2}$. And the distance metric between two atomic environments $\rho _ {i}^{(2)}$ and $\rho _ {j}^{(2)}$ is defined as

$$
(d_{ij}^{(2)})^{2}=\sum\limits_{p\in\rho_{i}^{(2)},q\in\rho_{j}^{(2)}}(r_ {p}-r_{q})^{2}.\\ \quad\quad\quad\quad\quad\quad\quad\quad\quad\quad\quad\quad\quad (2)
$$

This distance $d^{(2)}$ will be used to determine the two-body contribution to the atomic forces, for the purposes of constructing the kernel function.

This construction can be extended to higher order interatomic interactions. In this work, we also include three-body interactions, corresponding to n = 3. Similar to the two-body case, the set $\rho _ {i}^{(3)}$ of triplets p between the central atom i and two other atoms $i'$ and $i''$ in $\rho _ {i}$ is defined as,

$$
\rho_{i}^{(3)}=\left\{p=(i,i^{'},i^{''});i^{'},i^{' '}\in\rho_{i},i^{'}\neq i,i^{''}\neq i,i^{'}\neq i ^{''}\right\}\,.\qquad\qquad\qquad\qquad\qquad\qquad\qquad\qquad (3)
$$

This time, each triplet p is characterized by a vector $\pmb{r} _ {p}=\{r _ {p,1},r _ {p,2},r _ {p,3}\}$, which represents the three interatomic distances of this atomic triplet p. Including permutation, the distance metric between two triplets p and q can be defined as $\sum _ {u,v}(r _ {p,u}-r _ {q,v})^{2}$. And the 3-body distance metric between two atomic environments $\rho _ {i}^{(3)}$ and $\rho _ {j}^{(3)}$ is

$$
\begin{array}{l}(d_{ij}^{(3)})^{2}=\sum\limits_{p\in\rho_{i}^{(3)},q \in\rho_{j}^{(3)}}\sum\limits_{u,v}\!\!(r_{p,u}-r_{q,v})^{2}\\ (4)\end{array}
$$

Having now defined a distance between atomic environments, we can build a GP regression model for atomic forces. We define the equivariant force-force kernel function to compare two atomic environments as

$$
k_{\alpha\beta}(\rho_{i},\rho_{j})=\sum_{n}k^{(n)}_{\alpha\beta}(\rho^{(n)}_ {i},\rho^{(n)}_{j})=\sum_{n}\frac{\partial^{2}k^{(n)}(\rho^{(n)}_{i},\rho^{(n) }_{j})}{\partial R_{i\alpha}\partial R_{i\beta}}\;,\qquad\qquad(5)
$$

where $\alpha$ and $\beta$ label Cartesian coordinates, and $\frac{\partial}{\partial R _ {i\alpha}}$ indicates the partial derivative of the kernel with respect to the position of atom i. The n-body energy kernel function $k^{(n)}(\rho _ {i}^{(n)},\rho _ {j}^{(n)})$ is first expressed in terms of the partitions of n atoms of the two atomic environments $\rho _ {i}$ and $\rho _ {j}$, and is defined as:

$$
k^{(n)}(\rho_{i}^{(n)},\rho_{j}^{(n)})=\sum_{\begin{subarray}{c}p\in\rho_{ i}^{(n)}\\ q\in\rho_{j}^{(n)}\end{subarray}}\tilde{k}^{(n)}(p,q)=\sum_{\begin{subarray}{c }p\in\rho_{i}^{(n)}\\ q\in\rho_{j}^{(n)}\end{subarray}}\sigma_{\mathrm{sig}}^{(n)}\exp\left[-\frac{( d_{ij}^{(n)})^{2}}{2(l^{(n)})^{2}}\right]\varphi_{\mathrm{cut}}^{(n)}\,,\qquad \qquad(6)
$$

where $\tilde{k}^{(n)}(p,q)$ is a Gaussian kernel function, built using the definition of distance between n-atoms subsets as described before. The $\sigma _ {\mathrm{sig}}^{(n)}$ and $l^{(n)}$ are hyperparameters independent of p and q, that set the signal variance related to the maximum uncertainty and the length scale, respectively. The smooth cutoff function $\varphi _ {\mathrm{cut}}^{(n)}$ dampens the kernel to zero as interatomic distances approach $r _ {cut}$. In this work, we chose a quadratic form for the cutoff function,

$$
\varphi_{\rm cut}^{(2)}(p,q)=(r_{q}-r_{\rm cut})^{2}(r_{p}-r_{\rm cut})^{2}, \qquad\qquad\qquad\qquad\qquad\qquad\qquad\qquad\qquad\qquad\qquad\qquad\qquad (7)
$$

$$
\varphi_{\rm cut}^{(3)}(p,q)=\prod_{s}(r_{p}^{s}-r_{\rm cut})^{2}\prod_{t}(r_ {q}^{t}-r_{\rm cut})^{2}.\\ (8)
$$

The GP regression model uses training data as a reference set of $N _ {T}$ atomic environments. In particular, predictions of force values and variances require a $3N _ {T} \times  3N _ {T}$ covariance matrix.

$$
\bm{\Sigma}=\Sigma_{i\alpha,j\beta}=k_{\alpha\beta}(\rho_{i},\rho_{j})+ \sigma_{n}^{2}\delta_{ij}\delta_{\alpha\beta}\qquad\qquad\qquad(9)
$$

where $\sigma _ {n}$ is a noise parameter (indices $i\alpha$ and $j\beta$ are grouped together). We define an auxiliary $3N _ {T}$ dimensional vector $\eta$ with components

$$
\eta_{i\alpha}:=(\Sigma^{-1})_{i\alpha,j\beta}F_{j\beta}\;.\qquad\qquad \qquad\qquad\qquad(10)
$$

In order to make a prediction of forces and their errors on a target structure $\rho _ {i}$, we compute the Gaussian kernel vector $\bar{k} _ {i\alpha}$ for atom i and a direction $\alpha$ ($\alpha = x, y, z$), where the components of the vector are kernel distances $(\bar{k} _ {i\alpha}) _ {j\beta} := k _ {\alpha\beta}(\rho _ {i}, \rho _ {j})$ between the prediction $i\alpha$ and the training set points $j\beta, j = 1, \ldots, N _ {T}, \beta = x, y, z$. Finally, the predictions of the mean value of the Cartesian component $\alpha$ of the force $F _ {i\alpha}$ acting on the atom at the center of the atomic environment $\rho _ {i}$ and its variance $V _ {i\alpha}$ are given by [60]:

$$
F_{i\alpha}=\bar{\bm{k}}_{i\alpha}^{\top}\bm{\eta}\;,\qquad\qquad\qquad \qquad\qquad\qquad\qquad\qquad\qquad\qquad\qquad\qquad\qquad\qquad\qquad(11)
$$

$$
V_{i\alpha}=k_{\alpha\alpha}(\rho_{i},\rho_{i})-\bar{\bm{k}}_{i \alpha}^{\top}\bm{\Sigma}^{-1}\bar{\bm{k}}_{i\alpha}\;.\qquad\qquad\qquad(12)
$$

We notice that this formulation has two major computational bottlenecks, that we intend to address in this work. First, the vector $\bar{k} _ {i\alpha}$ needs to be constructed for every force prediction; for each atom, the evaluation of $\bar{k} _ {i\alpha}$ requires the evaluation of the kernel between the atomic environment and the entire training data set, i.e. $N _ {T}$ calls to the Gaussian kernel. We discuss an approach to speed up the evaluation of $\bar{k} _ {i\alpha}$. Second, every variance calculation requires a matrix-vector multiplication that is computationally expensive, and thus will be further discussed in the Methods section.

## Mapped Force Field

In GP regression, a kernel function is used to build weights that depend on the distance from training data: training data that are similar to the test data contribute with a larger weight, and vice versa, dissimilar training data contributes less. To make a prediction on a data point (force on an atom in its local environment), the GP regression model requires the evaluation of the kernel between such point and all the $N _ {T}$ training set data points. The GP mean prediction is a weighted average of the training labels, using the distances as measured by the kernel function as weights. In Eq. 11, we notice that the predictive mean requires the evaluation of a $3N _ {T}$-dimensional vector $\bar{k} _ {i\alpha}$, which quantitatively weighs the contribution to the test atomic environment $\rho _ {i}$ coming from the training atomic environments $\rho _ {j}$.

In the following discussion, we consider a specific subset size n, capturing n-body atomic structure information, i.e. $(\bar{k} _ {i\alpha}^{(n)}) _ {j\beta} = k _ {\alpha\beta}^{(n)}(\rho _ {i}^{(n)}, \rho _ {j}^{(n)})$ without loss of generality. The same treatment below can be implemented on each n and summed over the mappings of all “n”s to get the final prediction if we are using a kernel function of the form of Eq.5.

Starting with the idea introduced in Ref. [34], the kernel definition (Eq.6) allows us to decompose the force prediction into contributions from n-atom subsets, and to decompose the variance into contributions from pairs of n-atom subsets.

To see this, we first note that the kernel vector of atomic environments $\rho _ {i}$ can be decomposed into the kernel of all the n-atom subsets in $\rho _ {i}$, and the kernel of an n-atom subset p can be further decomposed into the contributions from all the n-1 neighbor atoms (except for the center atom i). We denote $r _ {p}^{s} := R^{s} - R^{i}$ as a bond in p, where s labels the remaining n-1 neighbor atoms, and introduce the unit vector $\hat{r} _ {p}^{s} := r _ {p}^{s} / r _ {p}^{s}$ denoting the direction of

the bond. Then the force kernel has decomposition

$$
\bar{\bm{k}}_{i\alpha}^{(n)}=\sum_{p\in\rho_{i}}\tilde{\bm{k}}_{i \alpha}^{(n)}(p)=\sum_{p}\sum_{s}\bm{\mu}_{s}^{(n)}(p)\hat{r}_{p,\alpha}^{s} \;,\qquad\qquad\qquad\qquad\qquad\qquad\qquad\qquad\qquad\qquad\qquad\qquad (13)
$$

where

$$
\left[\tilde{k}^{(n)}_{i\alpha}(p)\right]_{j\beta}:=\frac{\partial^{2}\tilde {k}^{(n)}(p,q)}{\partial R^{i}_{\alpha}\partial R^{j}_{\beta}}\qquad\quad(14)
$$

and

$$
\left[\mu_{s}^{(n)}(p)\right]_{j\beta}:=\sum_{q\in\rho_{j}}\sum_{t}\frac{ \partial^{2}\tilde{k}^{(n)}(p,q)}{\partial r_{p}^{s}\partial r_{q}^{t}}\hat{r }_{q,\beta}^{t}\qquad\qquad(15)
$$

are vectors in $R^{3N _ {T}}$ space. In the first equality of Eq.13 we used the decomposition of Eq.6, and in the second equality we first convert the derivative from atomic coordinates to the relative distances of the n-atom subset, then take advantage of the fact that the kernel only depends on relative distances between atoms, i.e. $r _ {p}^{s} = \|r _ {p}^{s}\|$.

Therefore, forces may be written as

$$
F^{(n)}_{i\alpha}=\sum_{p\in\rho_{i}}\sum_{s}f^{(n)}_{s}(p)\hat{r}^{s}_{p, \alpha}\;.\qquad\qquad\qquad(16)
$$

where

$$
f_{s}^{(n)}(p):=\boldsymbol{\mu}_{s}^{(n)^{T}}(p)\boldsymbol{\eta}\qquad \qquad\qquad\qquad\qquad\qquad\left(17\right)
$$

and $\eta$ is define in Eq.10.

As noted in Ref. [34], we can achieve a better scaling by a computationally efficient parametric method, i.e. an approximate way for constructing such functions f. In fact, a parametric function can quickly yield the value without evaluating kernel distances from all the GP training points, making the cost independent of the size of the training set, thus remove a computational bottleneck of the full GP implementation.

In order to achieve an effective parametrization of these weight functions, we use a cubic spline interpolation on a uniform grid of points, which benefits from having an analytic form and a continuous second derivative. By increasing the number of points in the uniform grid, the MGP BFF prediction can be made arbitrarily close to the original functions.

The construction of the mapped force field includes the following steps:

Step 1: Define a uniform grid of points $\{x _ {k}\in[a,b]^{\binom{n}{2}}\}$ in the space of distances given by the vectors $r _ {p}$. The lower bound $a\geq0$ is chosen to be smaller than the minimal interatomic

distance, and the upper bound b can be set to the cutoff radius of atomic neighborhoods, above which the prediction vanishes (using the zero prior of GP), and $\binom{n}{2} = \frac{n(n-1)}{2}$ is the number of interatomic distances in the n-atom subset.

Step 2: A GP model with a fixed training set yields the values $\{f _ {s}^{(n)}(x _ {k})\}$ for each grid point $x _ {k}$ using Eq.17.

Step 3: Interpolate with a cubic spline function $\hat{f} _ {s}^{(n)}$ through the points $\{(x _ {k}^{(n)}, f _ {s}^{(n)}(x _ {k}))\}$.

In prediction, contributions from all n-bodies are added up, so the force of local environment $\rho$ is predicted as:

$$
\hat{F}_{\alpha}(\rho)=\sum_{n}\sum_{p\in\rho^{(n)}}\sum_{s}\hat{f}_{s}^{(n )}(p)\hat{r}_{p,\alpha}^{s}\;.
$$

## Mapped Variance Field

Using a derivation similar to that of the force decomposition (Eq.16), we derive the decomposition of the variance

$$
V_{i\alpha}=\sum_{n,n^{'}}\sum_{\begin{subarray}{c}p\in\rho^{(n)}\\ q\in\rho^{(n^{'})}\end{subarray}}\sum_{s,t}v_{s,t}^{(n,n^{'})}(p,q) \hat{r}_{p,\alpha}^{s}\hat{r}_{q,\alpha}^{t}\;, (18)
$$

where

$$
v_{s,t}^{(n,n^{'})}(p,q):=\delta_{nn^{'}}\tilde{k}_{ \alpha\alpha}^{(n)}(p,q)-\boldsymbol{\mu}_{s}^{(n)}(p)^{\top}\boldsymbol{ \Sigma}^{-1}\boldsymbol{\mu}_{t}^{(n^{'})}(q)\;.\qquad\qquad(19)\qquad
$$

with the covariance matrix $\Sigma$ defined in Eq.9.

We note that the domain of the variance function v has dimensionality twice that of f, so that when the interaction order n > 3, the number of grid points becomes prohibitively large to efficiently map v. Even for a 3-body kernel, when v is a 6-D function, we find that the evaluation of the variance, both in terms of computational time and memory footprint, limits its usage to simple benchmarks.

An efficient evaluation of the variance is critical for adopting Bayesian active learning. We now discuss a key result of this work and introduce an accurate yet efficient approximate mapping field for the variance. In particular, we focus on simplifying the vector $\boldsymbol{\mu} _ {s}^{(n)}(p)$, which, from our tests, is the most computationally expensive term for predicting variance. In particular, since $\boldsymbol{\mu} _ {s}^{(n)}(p)$ evaluates the kernel function between the test point p and all

the training points, it scales linearly with the training set size. By implementing a mapping of the variance weight field, the cost of variance prediction depends only on the rank of our dimension reduction approach, and is independent of the training data set size.

To this aim, we first define the vector $\psi _ {s}^{(n)}(p):=\mathbf{L}^{-1}\boldsymbol{\mu} _ {s}^{(n)}(p)\in\mathbb{R}^{3N _ {\mathrm{T}}}$, where L is the Cholesky decomposition of $\Sigma$, i.e. $\Sigma=LL^{\top}$, so that Eq. 19 can be written as

$$
v_{s,t}^{(n,n^{'})}(p,q)=\delta_{nn^{'}}\tilde{k}_{\alpha, \alpha}^{(n)}(p,q)-\bm{\psi}_{s}^{(n)}(p)^{\top}\bm{\psi}_{t}^{(n^{'}) }(q)\;.\qquad\qquad(20)\qquad
$$

The domain of vector function $\psi _ {s}^{(n)}(p)$ is half the dimensionality of that of $v _ {s,t}^{(n,n')}(p,q)$.

As a first idea, since each component of $\psi^{(n)}$ has domain of lower dimensionality, one may think of building $3N _ {T}$ spline functions to interpolate the $3N _ {T}$ components separately, which means the number of spline functions needed grows with the training set size.

To achieve a more efficient mapping of $\psi _ {s}^{(n)}$, we take advantage of the principal component analysis (PCA), a common dimensionality reduction method. The construction of the mapped variance field includes the following steps:

Step 1: We start by evaluating the function values on the uniform grid $\{x _ {k}\in[a,b]^{\binom{n}{2}}, k=1,\ldots,G\}$ as introduced in the section above. At each grid point $x _ {k}$, we evaluate the vectors $\psi _ {s}^{(n)}(x _ {k})$ and use them to build the matrix $\mathbf{M} _ {s}^{(n)} := (\psi _ {s}^{(n)}(x _ {1}), \psi _ {s}^{(n)}(x _ {2}), \ldots, \psi _ {s}^{(n)}(x _ {G}))^{\top} \in \mathbb{R}^{G\times 3N _ {\mathrm{T}}}$.

Step 2: In PCA we perform singular value decomposition (SVD) on $\mathbf{M} _ {s}^{(n)}$, such that $\mathbf{M} _ {s}^{(n)} = \mathbf{U} _ {s}^{(n)}\mathbf{\Lambda} _ {s}^{(n)}(\mathbf{V} _ {s}^{(n)})^{\top}$, where $\mathbf{U} _ {s}^{(n)} \in R^{G \times  3N _ {\mathrm{T}}}$ and $\mathbf{V} _ {s}^{(n)} \in R^{3N _ {\mathrm{T}} \times  3N _ {\mathrm{T}}}$ have orthogonal columns, and $\mathbf{\Lambda} _ {s}^{(n)} \in \mathbb{R}^{3N _ {\mathrm{T}} \times  3N _ {\mathrm{T}}}$ is diagonal.

Step 3: We reduce the dimensionality by picking the m largest eigenvalues of $\mathbf{\Lambda} _ {s}^{(n)}$ and their corresponding eigenvectors from $\mathbf{U} _ {s}^{(n)}$ and $\mathbf{V} _ {s}^{(n)}$ (here we assume that eigenvalues are ordered). Then, we readily obtain a low-rank approximation as

$$
\mathbf{M}_{s}^{(n)}\approx\bar{\mathbf{M}}_{s}^{(n)}=\bar{\mathbf{U}}_ {s}^{(n)}\bar{\boldsymbol{\Lambda}}_{s}^{(n)}(\bar{\mathbf{V}}_{s}^{(n)})^ {\top}\;,\qquad\qquad\qquad(21)
$$

with $\bar{\mathbf{\Lambda}} _ {s}^{(n)}\in\mathbb{R}^{m\times  m},\bar{\mathbf{U}} _ {s}^{(n)}\in\mathbb{R}^{G\times  m}$, and $\bar{\mathbf{V}} _ {s}^{(n)}\in\mathbb{R}^{3N _ {\mathrm{T}}\times  m}$

Step 4: Define $\phi _ {s}^{(n)}:=(\bar{\mathbf{V}} _ {s}^{(n)})^{\top}\psi _ {s}^{(n)}$, which is a vector in $R^{m}$, and interpolate this vector between its values at the grid points $\{x _ {k}\}$ (in detail, $\phi _ {s,i}^{(n)}(x _ {k})=\bar{U} _ {s,ij}^{(n)}\bar{\Lambda} _ {s,j}^{(n)}$, for $i,j=1,\ldots,m$). As done previously for the force mapping, spline interpolation $\hat{\phi}$ can now be used for approximating the $\phi _ {s}^{(n)}$ vector as well.

Therefore, the MGP prediction of the variance is given by

$$
\hat{v}_{s,t}^{(n,n^{'})}(p,q):=\delta_{nn^{'}}\tilde{k}_{ \alpha,\alpha}^{(n)}(p,q)-\hat{\bm{\phi}}_{s}^{(n)}(p)^{\top}(\bar{\mathbf{V }}_{s}^{(n)})^{\top}\bar{\mathbf{V}}_{t}^{(n^{'})}\hat{\bm{\phi}}_{t}^{ (n^{'})}(q)\;.\quad\quad\quad(22)
$$

In this form, the variance would still require a multiplication between two matrices of size $m \times  3N _ {T}$. However, we note that the computational cost of total variance can be reduced

$$
\hat{V}_{\alpha}(\rho)=k_{\alpha,\alpha}(\rho,\rho)-\left(\sum_{n}\sum_{p \in\rho^{(n)}}\sum_{s}\bar{\mathrm{V}}_{s}^{(n)}\hat{\phi}_{s}^{(n)}(p)\hat{r }_{p,\alpha}^{s}\right)^{2}.\\ (23)
$$

Nominally, the calculation of the second term in the variance still scales with the data set size $N _ {T}$, since the size of $\bar{\mathbf{V}}^{(n)}$ depends on $N _ {T}$. However, we find the cost of the vector-matrix multiplication negligible compared to evaluations of the self-kernel function (the 1st term in Eq.22). Therefore, we have formulated a way to significantly speed up the calculation of the variance, which only weakly depends on the training set size. In addition, by tuning the PCA rank m, we can optimize the balance between accuracy and efficiency, increasing the flexibility of this model.

The convergence of the accuracy of mapped forces and uncertainty with different grid numbers G and ranks m is discussed in Supplementary Figure 2.

## DATA AVAILABILITY

The code used to generate results in this paper, and the related data are published in Materials Cloud Archive $[61]$ with DOI: 10.24435/materialscloud:qg-99 $[62]$.

## CODE AVAILABILITY

The algorithm for the MGP and mapped Bayesian active learning has been implemented in the open-source package FLARE $[16]$ and is publicly available online: https://github.com/mir-group/flare.

The python scripts for generating the stanene force field and MD simulations are also publicly available online: https://github.com/YuuuXie/Stanene _ FLARE.

We thank Steven Torrisi and Simon Batzner for help with the development of the FLARE code. We thank Anders Johansson for the development of the KOKKOS GPU acceleration of the MGP LAMMPS pair style. We thank Dr. Nicola Molinari, Dr. Aldo Glielmo, Dr. Claudio Zeni, Dr. Sebastian Matera, Dr. Christoph Scheurer, Dr. Nakib Protik and Jenny Coulter for useful discussions. Y.X. is supported by the US Department of Energy (DOE) Office of Basic Energy Sciences under Award No. DE-SC0020128. L.S. is supported by the Integrated Mesoscale Architectures for Sustainable Catalysis (IMASC), an Energy Frontier Research Center funded by the US Department of Energy (DOE) Office of Basic Energy Sciences under Award No. DE-SC0012573. A.C. is supported by the Harvard Quantum Initiative. J.V. is supported by Robert Bosch LLC and the National Science Foundation (NSF), Office of Advanced Cyberinfrastructure, Award No. 2003725.

## AUTHOR CONTRIBUTIONS

Y.X. developed the mapped variance method. J.V. led the development of the FLARE Bayesian active learning framework, with contributions from L.S. and Y.X. Y.X. implemented the Bayesian active learning training workflow based on the mapped Bayesian force field. L.S. and Y.X. developed the LAMMPS pair style for the mapped force fields. Y.X. trained the models for stanene and performed molecular dynamics and analysis. A.C. guided the setup of DFT calculations. B.K. initiated and supervised the work and contributed to algorithm development. Y.X. wrote the manuscript, with contributions from all authors.

## COMPETING INTERESTS

The authors declare no competing financial or non-financial interests.

## REFERENCES



[1] Van Duin, A. C., Dasgupta, S., Lorant, F. & Goddard, W. A. Reaxff: a reactive force field for hydrocarbons. J. Phys. Chem. A 105, 9396–9409 (2001).

[2] Chenoweth, K., Van Duin, A. C. & Goddard, W. A. Reaxff reactive force field for molecular dynamics simulations of hydrocarbon oxidation. J. Phys. Chem. A 112, 1040–1053 (2008).

[3] Baskes, M. Application of the embedded-atom method to covalent materials: a semiempirical potential for silicon. Phys. Rev. Lett. 59, 2666 (1987).

[4] Lindsay, L. & Broido, D. Optimized tersoff and brenner empirical potential parameters for lattice dynamics and phonon thermal transport in carbon nanotubes and graphene. Phys. Rev. B 81, 205441 (2010).

[5] Behler, J. & Parrinello, M. Generalized neural-network representation of high-dimensional potential-energy surfaces. Phys. Rev. Lett. 98, 146401 (2007).

[6] Behler, J. Atom-centered symmetry functions for constructing high-dimensional neural network potentials. J. Chem. Phys. 134, 074106 (2011).

[7] Behler, J. Neural network potential-energy surfaces in chemistry: a tool for large-scale simulations. Phys. Chem. Chem. Phys 13, 17930–17955 (2011).

[8] Behler, J. Constructing high-dimensional neural network potentials: A tutorial review. Int. J. Quantum Chem. 115, 1032–1050 (2015).

[9] Behler, J. Perspective: Machine learning potentials for atomistic simulations. J. Chem. Phys. 145, 170901 (2016).

[10] Mailoa, J. P. et al. A fast neural network approach for direct covariant forces prediction in complex multi-element extended systems. Nat. Mach. Intell. 1, 471–479 (2019).

[11] Smith, J. S., Isayev, O. & Roitberg, A. E. Ani-1: an extensible neural network potential with dft accuracy at force field computational cost. Chem. Sci. 8, 3192–3203 (2017).

[12] Batzner, S. et al. Se (3)-equivariant graph neural networks for data-efficient and accurate interatomic potentials. Preprint at https://arxiv.org/abs/2101.03164 (2021).

[13] Shapeev, A. V. Moment tensor potentials: A class of systematically improvable interatomic potentials. Multiscale Model. Simul. 14, 1153–1173 (2016).

[14] Podryabinkin, E. V. & Shapeev, A. V. Active learning of linearly parametrized interatomic potentials. Comput. Mater. Sci. 140, 171–180 (2017).

[15] Hodapp, M. & Shapeev, A. In operando active learning of interatomic interaction during large-scale simulations. Mach. Learn.: Sci. Technol. 1, 045005 (2020).

[16] Vandermause, J. et al. On-the-fly active learning of interpretable bayesian force fields for atomistic rare events. npj Comput. Mater. 6, 1–11 (2020).

[17] Lim, J. S. et al. Evolution of Metastable Structures at Bimetallic Surfaces from Microscopy and Machine-Learning Molecular Dynamics. J. Am. Chem. Soc. 142, 15907–15916 (2020).

[18] Bartók, A. P., Payne, M. C., Kondor, R. & Csányi, G. Gaussian approximation potentials: The accuracy of quantum mechanics, without the electrons. Phys. Rev. Lett. 104, 136403 (2010).

[19] Bartók, A. P., Kondor, R. & Csányi, G. On representing chemical environments. Phys. Rev. B 87, 184115 (2013).

[20] Bartók, A. P. & Csányi, G. Gaussian approximation potentials: A brief tutorial introduction. Int. J. Quantum Chem. 115, 1051–1057 (2015).

[21] Bartók, A. P., Kermode, J., Bernstein, N. & Csányi, G. Machine learning a general-purpose interatomic potential for silicon. Phys. Rev. X 8, 041048 (2018).

[22] Thompson, A. P., Swiler, L. P., Trott, C. R., Foiles, S. M. & Tucker, G. J. Snap: Automated generation of quantum-accurate interatomic potentials. J. Comput. Phys. (2014).

[23] Schütt, K. et al. Schnet: A continuous-filter convolutional neural network for modeling quantum interactions. In Advances in Neural Information Processing Systems, 991–1001 (2017).

[24] Schütt, K. T., Sauceda, H. E., Kindermans, P.-J., Tkatchenko, A. & Müller, K.-R. Schnet—a deep learning architecture for molecules and materials. J. Chem. Phys. 148, 241722 (2018).

[25] Schütt, K. et al. Schnetpack: A deep learning toolbox for atomistic systems. J. Chem. Theory Comput. 15, 448–455 (2018).

[26] Zhang, L., Han, J., Wang, H., Car, R. & Weinan, E. Deep potential molecular dynamics: a scalable model with the accuracy of quantum mechanics. Phys. Rev. Lett. 120, 143001 (2018).

[27] Wang, H., Zhang, L., Han, J. & Weinan, E. Deepmd-kit: A deep learning package for many-body potential energy representation and molecular dynamics. Comput. Phys. Commun. 228, 178–184 (2018).

[28] Han, J., Zhang, L., Car, R. & E, W. Deep potential: A general representation of a many-body potential energy surface. Commun. Comput. Phys. 23, 629–639 (2018).

[29] Musil, F., Willatt, M. J., Langovoy, M. A. & Ceriotti, M. Fast and accurate uncertainty estimation in chemical machine learning. J. Chem. Theory Comput. 15, 906–915 (2019).

[30] Peterson, A. A., Christensen, R. & Khorshidi, A. Addressing uncertainty in atomistic machine learning. Phys. Chem. Chem. Phys 19, 10978–10985 (2017).

[31] Smith, J. S., Nebgen, B., Lubbers, N., Isayev, O. & Roitberg, A. E. Less is more: Sampling chemical space with active learning. J. Chem. Phys. 148, 241733 (2018).

[32] Jinnouchi, R., Lahnsteiner, J., Karsai, F., Kresse, G. & Bokdam, M. Phase transitions of hybrid perovskites simulated by machine-learning force fields trained on the fly with bayesian inference. Phys. Rev. Lett. 122, 225701 (2019).

[33] Jinnouchi, R., Karsai, F. & Kresse, G. On-the-fly machine learning force field generation: Application to melting points. Phys. Rev. B 100, 014105 (2019).

[34] Glielmo, A., Zeni, C. & De Vita, A. Efficient nonparametric n-body force fields from machine learning. Phys. Rev. B 97, 184307 (2018).

[35] Glielmo, A., Sollich, P. & De Vita, A. Accurate interatomic force fields via machine learning with covariant kernels. Phys. Rev. B 95, 214302 (2017).

[36] Glielmo, A., Zeni, C., Fekete, Á. & De Vita, A. Building nonparametric n-body force fields using gaussian process regression. In Machine Learning Meets Quantum Physics, 67–98 (Springer, 2020).

[37] Chmiela, S., Sauceda, H. E., Müller, K.-R. & Tkatchenko, A. Towards exact molecular dynamics simulations with machine-learned force fields. Nat. Commun. 9, 1–10 (2018).

[38] Zuo, Y. et al. Performance and cost assessment of machine learning interatomic potentials. J. Phys. Chem. A 124 (2020).

[39] Plimpton, S. Fast parallel algorithms for short-range molecular dynamics. J. Comput. Phys. 117, 1–19 (1995). URL http://lammps.sandia.gov.

[40] Tang, P. et al. Stable two-dimensional dumbbell stanene: A quantum spin hall insulator. Phys. Rev. B 90, 121408 (2014).

[41] Cherukara, M. J. et al. Ab initio-based bond order potential to investigate low thermal conductivity of stanene nanostructures. J. Phys. Chem. Lett. 7, 3752–3759 (2016).

[42] Bishop, C. M. Pattern Recognition and Machine Learning (springer, 2006).

[43] Murphy, K. P. Machine Learning: a Probabilistic Perspective (MIT press, 2012).

[44] Zhu, F.-f. et al. Epitaxial growth of two-dimensional stanene. Nat. Mater. 14, 1020 (2015).

[45] Deng, J. et al. Epitaxial growth of ultraflat stanene with topological band inversion. Nat. Mater. 17, 1081 (2018).

[46] Liao, M. et al. Superconductivity in few-layer stanene. Nat. Phys. 14, 344 (2018).

[47] Ganz, E., Ganz, A. B., Yang, L.-M. & Dornfeld, M. The initial stages of melting of graphene between 4000 k and 6000 k. Phys. Chem. Chem. Phys 19, 3756–3762 (2017).

[48] Los, J. H., Zakharchenko, K. V., Katsnelson, M. I. & Fasolino, A. Melting temperature of graphene. Phys. Rev. B 91, 045415 (2015).

[49] Zakharchenko, K. V., Fasolino, A., Los, J. & Katsnelson, M. Melting of graphene: from two to one dimension. J. Phys. Condens. Matter 23, 202202 (2011).

[50] Stukowski, A. Visualization and analysis of atomistic simulation data with OVITO-the Open Visualization Tool. Modell. Simul. Mater. Sci. Eng. 18 (2010).

[51] Khaliullin, R. Z., Eshet, H., Kühne, T. D., Behler, J. & Parrinello, M. Nucleation mechanism for the direct graphite-to-diamond phase transition. Nat. Mater. 10, 693–697 (2011).

[52] Bundy, F. Direct conversion of graphite to diamond in static pressure apparatus. J. Chem. Phys. 38, 631–643 (1963).

[53] Bundy, F. et al. The pressure-temperature phase and transformation diagram for carbon; updated through 1994. Carbon 34, 141–153 (1996).

[54] Irifune, T., Kurio, A., Sakamoto, S., Inoue, T. & Sumiya, H. Correction: ultrahard polycrystalline diamond from graphite. Nature 421, 806–806 (2003).

[55] Britun, V. F., Kurdyumov, A. V. & Petrusha, I. A. Diffusionless nucleation of lonsdaleite and diamond in hexagonal graphite under static compression. Powder Metall. Met. Ceram. 43, 87–93 (2004).

[56] Ohfuji, H. & Kuroki, K. Origin of unique microstructures in nano-polycrystalline diamond synthesized by direct conversion of graphite at static high pressure. J. Mineral. Petrol. Sci. 104, 307–312 (2009).

[57] Pang, W. et al. Epitaxial growth of honeycomb-like stanene on Au (111). Appl. Surf. Sci. 146224 (2020).

[58] Yuhara, J. et al. Large area planar stanene epitaxially grown on ag (111). 2D Mater. 5, 025002 (2018).

[59] Gao, J., Zhang, G. & Zhang, Y.-W. Exploring ag (111) substrate for epitaxially growing monolayer stanene: a first-principles study. Sci. Rep. 6, 1–8 (2016).

[60] Rasmussen, C. E. Gaussian processes in machine learning. In Summer School on Machine Learning, 63–71 (Springer, 2003).

[61] Talirz, L. et al. Materials cloud, a platform for open computational science. Sci. Data 7, 1–12 (2020).

[62] Xie, Y., Vandermause, J., Sun, L., Cepellotti, A. & Kozinsky, B. Fast bayesian force fields from active learning: study of inter-dimensional transformation of stanene. https://doi.org/10.24435/materialscloud :qg-99.

## Bayesian Force Fields from Active Learning for Simulation of Inter-Dimensional Transformation of Stanene

Yu Xie,$^{1,*}$ Jonathan Vandermause,$^{1}$ Lixin Sun,$^{1}$ Andrea Cepellotti,$^{1}$ and Boris Kozinsky$^{1,2,\dagger}$
$^{1}$John A. Paulson School of Engineering and Applied Sciences,
Harvard University, Cambridge, MA 02138, USA
$^{2}$Robert Bosch LLC, Research and Technology Center, Cambridge, Massachusetts 02142, USA

## Supplementary Materials

Supplementary Methods 2
Supplementary Method 1: Multi-Component Systems 2
Supplementary Tables 3
Supplementary Table 1: On-the-fly Training Settings of Gaussian Process 3
Supplementary Table 2: On-the-fly Training Settings of Mapped Gaussian Process 4
Supplementary Table 3: Bulk Polymorphism 5
Supplementary Table 4: Accuracy Validation 6
Supplementary Figures 7
Supplementary Figure 1: Bulk Polymorphism 7
Supplementary Figure 2: Convergence 9
Supplementary Figure 3: Phase Transition Process 11
Supplementary Figure 4: Performance 13
Supplementary References 14

$^{*}$ xiey@g.harvard.edu

† bkoz@seas.harvard.edu

## Supplementary Method 1: Multi-Component Systems

In the main text, we derived the mathematical formulation in the context of single component. We note that our GP and MGP are natural to extend to multiple components, by differentiating combinations of species. As described in the main text, the n-body kernel compares two n-atom subsets $p \in \rho _ {i}^{(n)}$, $q \in \rho _ {j}^{(n)}$. When there are multiple species in the system, we define the kernel function $\tilde{k}^{(n)}(p, q)$ to be non-zero only when p and q have the same species in their corresponding atoms. To formulate rigorously, denote $s _ {p}$ is the sequence of species of atom in p, we define the multi-component kernel as

$$
\tilde{k}^{(n)}(p,q)=\delta_{\mathbf{s}_{p},\mathbf{s}_{q}}\exp\left(-\frac{ d^{(n)}(p,q)^{2}}{2(l^{(n)})^{2}}\right)\varphi_{\mathrm{cut}}^{(n)}(p,q) \;,\qquad\qquad(1)
$$

Therefore, the mapped force and variance can be extended to multi-component system in the way that for each possible $s _ {p}$, we construct $\hat{f}^{(n)}(p)$ and $\hat{\phi}^{(n)}(p)$ the same as the single-component system that is described in the main text. In prediction, the force and variance contributions from n-atom subsets in the testing atomic environment are predicted by the spline functions corresponding to their species.

Supplementary Table 1: On-the-fly Training Settings of Gaussian Process



<table><tr><td rowspan="2">Kernel</td><td rowspan="2">Cutoff (Å)</td><td colspan="3">Initial Hyps</td><td colspan="3">Optimized Hyps</td></tr><tr><td colspan="3">$\sigma _ {\mathrm {sig}}\left(\mathrm {eV}\cdot \mathrm {\AA}^{-1}\right)\,l\,\left(\mathrm {\AA}\right)\,\sigma _ {n}\left(\mathrm {eV}\cdot \mathrm {\AA}^{-1}\right)$</td><td colspan="3">$\sigma _ {\mathrm {sig}}\left(\mathrm {eV}\cdot \mathrm {\AA}^{-1}\right)\ l\ (\mathrm {\AA})\ \sigma _ {n}\left(\mathrm {eV}\cdot \mathrm {\AA}^{-1}\right)$</td></tr><tr><td>2-body</td><td>$7.2$</td><td>$0.2$</td><td>$1.0$</td><td>0.05</td><td>$3.27{\rm e-2}$</td><td>0.518</td><td>0.140</td></tr><tr><td>3-body</td><td>$7.2$</td><td>$1.0\mathrm{e-4}$</td><td>$1.0$</td><td>0.05</td><td>$3.75{\rm e-5}$</td><td>0.691</td><td>0.140</td></tr></table>

TABLE 1: GP hyperparameters

In the Bayesian active learning of stanene, we start constructing a $4 \times  4 \times  1$ supercell of stanene (32 atoms in total), a size that can be tackled with first-principles techniques. The lattice constant $a = 4.58 \AA$ and buckling height $d = 0.83 \AA$ are determined from the DFT structural optimization. The vacuum size of $c = 20 \AA$ is used to make sure that the stanene monolayer is well isolated so that the periodic boundary condition in the z-direction has little influence on the result. We perform MD with the MGP BFF using a time step of 1 fs, and the Velocity Verlet algorithm to integrate Newton's equations of motion, in the NVE ensemble.

We use Quantum-ESPRESSO $[1]$, a plane-wave implementation of DFT, and an ultra-soft pseudo-potential with PBEsol $[2]$ exchange-correlation functional for Sn. The k-point mesh is $4 \times  4 \times  1$, and the energy cutoff is 50 Ry, with charge density cutoff of 400 Ry.

Python is used in all our code except for DFT. FLARE $[3]$ is our base framework of Bayesian active learning with GP, and the newly developed MGP is inserted into the workflow. The radial cutoffs for local environments are chosen as $7.2\AA$, the right end of the fourth peak in the radial distribution function (RDF). The cutoffs are tuned from maximizing the objective function (maximize likelihood and minimize redundancy).

The initialization of signal strength ($\sigma$), length scale l and noise $\sigma _ {n}$ are shown in the table below, and are optimized to maximize the marginal likelihood function during the training, using the BFGS algorithm [4–7]. More details on the hyperparameter optimization are explained in our earlier work [3].

Supplementary Table 2: On-the-fly Training Settings of Mapped Gaussian Process



<table><tr><td></td><td>grid number</td><td>lower bound</td><td>upper bound</td></tr><tr><td>2-body</td><td>144</td><td>2.35 Å</td><td>$7.2 ~ \rm{A}$</td></tr><tr><td>3-body</td><td>$128\times 128\times 128$</td><td>2.35 Å, 2.35 Å, 0 rad</td><td>$7.2 ~ \mathrm{A}, 7.2 ~ \mathrm{A}, \pi ~ \mathrm{rad}$</td></tr></table>

TABLE 2: MGP hyperparameters

For MGP, the hyperparameters are shown in Table 2. To interpolate a function, we need to choose a closed interval and determine the grid points in this interval. The number of grid points for the mapped spline models is chosen based on the trade-off between accuracy and efficiency of the interpolation. For 2-body, the interval is chosen as $[a, b]$, where a should be smaller than the minimal interatomic distance in MD simulation, and b is set to be the same as the 2-body cutoff of GP. For 3-body, we choose a “cube” space, where we find a closed interval in each dimension. Since 3-body describes triplets, i.e. the triangle formed by three atoms, that can be determined by the two bonds connected to the center atom, $r _ {1}$, $r _ {2}$, and the angle $a _ {12} = \langle \hat{r} _ {1}, \hat{r} _ {2} \rangle$ between $r _ {1}$ and $r _ {2}$, we use $(r _ {1}, r _ {2}, a _ {12})$ as grid points to build up interpolation function. So the interval for $r _ {1}$ and $r _ {2}$ should be chosen the same as 2-body, only the upper bound is changed to the 3-body cutoff of GP. For the angle, the lower bound and upper bound are fixed to be 0 and $\pi$, which are not varied in different systems and not chosen by users.

The 1-D and 3-D cubic spline functions come from Github repository interpolation.py [8].

<table><tr><td>Phase</td><td>Property</td><td colspan="2">$\mathrm {MGP} _ {f-label}\ \ \mathrm {MGP} _ {e-label}$</td><td>DFT</td><td>Experiment</td></tr><tr><td rowspan="3">$\alpha$-Sn</td><td>Lattice constant $a$ (Å)</td><td>6.44</td><td>$6.48$</td><td>6.48</td><td>$6.491^a, 6.483^b$</td></tr><tr><td>$\begin{array}{c}\mathrm {Bulk ~ modulus ~ (GPa)}\end{array}$</td><td>79.46</td><td>40.90</td><td>41.86</td><td>$42.6^c$</td></tr><tr><td>$\quad \mathrm {Force ~ MAE ~ (eV\cdot \AA ^{-1})}$</td><td>0.024</td><td>0.043</td><td>-</td><td></td></tr><tr><td rowspan="4">$\beta$-Sn</td><td>$\quad$ Lattice constant $a\ (\mathrm{Å})$</td><td>6.06</td><td>5.80</td><td>5.82</td><td>$5.820^a, ~ 5.831^b$</td></tr><tr><td>$\quad$ Lattice constant $c/a$</td><td>0.541</td><td>$0.552$</td><td>0.546</td><td>$0.546^b$</td></tr><tr><td>$\begin{array}{c} \mathrm { Bulk ~ modulus ~ (GPa) } \\ \end{array}$</td><td>51.42</td><td>$57.36$</td><td>56.97</td><td>$57.0^c,\,54.9^d$</td></tr><tr><td>$\quad \mathrm {Force ~ MAE ~ (eV\cdot \AA ^{-1})}$</td><td>0.034</td><td>0.053</td><td>-</td><td></td></tr></table>

TABLE 3: a. Ref.$[9]$, b. Ref.$[10]$, c. Ref.$[11]$, d. Ref.$[12]$

We also examine the ability of active learning and BFFs to capture the bulk polymorphism of Sn by collecting training data from $\alpha$-Sn and $\beta$-Sn, and then computing the physical properties such as lattice constant, bulk modulus and phonon dispersion with the resulting force field. We compare the performance of two models with different training data. The first model $MGP _ {f-label}$ uses the training data of 872 force labels, and the second model $MGP _ {e-label}$ also includes 10 frames of global energies for training. The lattice constant, bulk modulus and mean absolute error of force prediction obtained from different methods are compared in Table 3. We also computed the phonon dispersion of $\alpha$-Sn and $\beta$-Sn, and the results are shown in Supplementary Figure 1.

<table><tr><td></td><td colspan="2">Crystal</td><td colspan="2">Transition</td><td colspan="2">Molten</td></tr><tr><td>DFT</td><td>I</td><td>II</td><td>I</td><td>II</td><td>I</td><td>II</td></tr><tr><td>BOP</td><td>0.254</td><td>0.241</td><td>0.322</td><td>0.376</td><td>0.258</td><td>0.305</td></tr><tr><td>MGP</td><td>0.082</td><td>0.120</td><td>0.148</td><td>0.206</td><td>0.110</td><td>0.139</td></tr></table>

TABLE 4: Mean absolute error (MAE) of the force prediction compared to DFT, in units of $eV \cdot  \mathring{A}^{-1}$.

We compare the performance of the MGP against the BOP force field of Ref. [13]. In particular, we validate results using frames of different atomic structures taken from an independent MD trajectory simulating a melting process of stanene at temperature $T \approx 500K$, which contains 2D crystal lattice, crystal-to-liquid transition state and disordered liquid configurations. Then we compute the mean absolute error of forces with respect to the DFT prediction. Since the MGP force field is trained with PBEsol exchange-correlation functional, ultra-soft pseudopotential, of the platform Quantum Espresso (labelled as DFT “I”), while the BOP potential is trained with PBE functional, PAW pseudopotential of VASP (labelled as DFT “II”), we make a comparison of the mean absolute error of force prediction with both DFT “I” and “II” as the ground truth. In Table 4 we show that the MGP achieves a better accuracy than the BOP in all of these frames, by at least 50%. As temperature is increased, and as the deviation from the crystal phase increases, both force fields have larger MAE. This is because the system at high temperature explores many more different configurations, likely different from the training set, nevertheless, the results show that the MGP has uniformly better accuracy.

Supplementary Figure 1: Bulk Polymorphism

![The image displays graphs comparing DFPT and MGPs for α-Sn and β-Sn, showing frequency (THz) across different points (Γ, L, X, Γ). It also includes 3D molecular models of Sn atoms in cubic and scattered arrangements.](https://sce-test.oss-cn-shanghai.aliyuncs.com/261127164304023_6821_2567de19e7546d90838f90eef4552438/imgs/image36-2.jpg)

FIG. 1: a. The phonon dispersions of $\alpha$-Sn and $\beta$-Sn predicted by $MGP _ {f-label}$. b. The phonon dispersions predicted by $MGP _ {e-label}$. c. The resulting configurations of monolayer-bulk (left) and monolayer-liquid (right) transitions from $MGP _ {f-label}$. d. The resulting configurations of monolayer-bulk (left) and monolayer-liquid (right) transitions from $MGP _ {e-label}$.

We compute the phonon dispersions from $MGP _ {f-label}$ and $MGP _ {e-label}$ presented in Supplementary Table 3. The results compared with the density functional perturbation theory (DFPT) are shown in Fig.1(a)(b). The monolayer-bulk and monolayer-liquid transitions of stanene obtained with the initial BFF are qualitatively similar to those from both updated force fields with bulk phase training data included, as shown in Fig.1(c)(d), with ordered bulk and liquid phases emerging at the end of transitions. We note that the model without bulk phase training data has low force errors of 0.064 and $0.063 ~ eV\cdot \AA^{-1}$ for $\alpha$-Sn and $\beta$-Sn, while $MGP _ {f-label}$ and $MGP _ {e-label}$ that include bulk phase training data further improves the BFF accuracy for these bulk phases, as expected. $MGP _ {f-label}$ presents a good match of phonon spectrum while the predicted bulk modulus is not satisfactory. Adding global en-

ergies as additional training labels resolves this issue and renders accurate lattice constant and bulk modulus, as shown by $MGP _ {e-label}$, while the phonon spectrum becomes somewhat less accurate due to the slight degradation of force accuracy. This is an indication that the GP BFF performance is determined by the choice of training data labels, likely due to the limited descriptive power of the $2+3$ body interaction model. We note that, given the computational speed approaching classical force fields, our model can describe well the forces and hence dynamics in different phases, but careful selection of the training labels is needed if high accuracy is desired in multiple properties related to absolute energies and their second derivatives. A separate effort is underway focused on developing kernels with higher descriptive power to expand the capability of MGP models to capture multiple structural and dynamical properties.

![The image shows two graphs labeled (a) and (b). Graph (a) plots MAE of forces (eV/Å) on the y-axis against grid number of 3-body map (G) on the x-axis, with a logarithmic scale. Graph (b) is a color-coded heatmap showing MAE of uncertainties (eV/Å) across different ranks (m) and grid numbers, with a color bar indicating values from 10^-7 to 10^0. The text "M > full rank" is visible in the heatmap.](https://sce-test.oss-cn-shanghai.aliyuncs.com/261127164304023_6821_2567de19e7546d90838f90eef4552438/imgs/image38-2.jpg)

FIG. 2: a. Convergence of the MGP force w.r.t. the GP forces with different grid numbers (G). b. Convergence of the MGP uncertainty prediction w.r.t. the GP uncertainty with different grid numbers (G) and SVD ranks (m)

As a demonstration of the accuracy of the mapping method, a training set of 100 atomic environments from the stanene system is used to build up the Gaussian Process model, based on which the MGP with mapped force and uncertainty is constructed. Then the GP and MGP are used to predict both the forces and uncertainties for a testing configuration, and the mean absolute error (MAE) of the MGP predictions with respect to the GP predictions are computed.

The Gaussian process model uses 2+3-body kernel functions with optimized hyperparameters. The 2-body component and the 3-body component are mapped separately and summed over in prediction. The uncertainty mapping for the 2-body component is cheap in terms of both the computational cost and storage requirement, and is fixed using 144 grid points and full rank 144. The uncertainty mapping for the 3-body component is constructed with different grid numbers, ranging from $2 \times  2 \times  2$ to $128 \times  128 \times  128$, as presented in the y-axis of Fig.2b. For each grid number, different ranks are used for prediction, ranging from 5 to $3N _ {T} = 300$ (the full rank with $N _ {T} = 100$ training points), as presented in the

x-axis of Fig.2b. Smaller mean absolute error (MAE) between MGP uncertainties and GP uncertainties is indicated by darker color in Fig.2b, while for small grid numbers $2 \times  2 \times  2$ and $4 \times  4 \times  4$ the full rank is small, thus there are no testing data from higher ranks, as shown in the slash line area.

From the convergence plot Fig.2, we observe that the mapping with a relatively small grid number of $32 \times  32 \times  32$ and only $\sim 10\%$ full rank can reach a mean absolute error below the level of $1 \, meV \cdot  \mathring{A}^{-1}$. Larger number of grid points increases the accuracy since the interpolation mesh becomes finer. In addition, given a grid number the accuracy saturates after the rank exceeds a value much smaller than the full rank, which implies the information in the kernel matrix can be extracted with a low-rank approximation, therefore, justifies our mapping approach of the uncertainty prediction.

![The image shows two graphs comparing g(r) curves for bcc bulk phase from MGP MD and perfect bcc bulk reference, with MGP LAMMPS MD and Ab initio MD curves also present.](https://sce-test.oss-cn-shanghai.aliyuncs.com/261127164304023_6821_2567de19e7546d90838f90eef4552438/imgs/image40-2.jpg)

FIG. 3: Radial distribution function (RDF) of 3D slab and liquid

The radial distribution function (RDF) of the slab configuration from 200K MD simulation is shown in Fig.3 (top), corresponding to the configuration at 2ns in Fig.4(a) of the main text. The black dash line is the RDF of the perfect bcc lattice of tin [14]. As shown in Fig.4(a)-2ns, besides the orange atoms which are identified as bcc sites by the common neighbor analysis, the atoms near the surfaces and grain boundaries are not recognized as any known crystal lattice sites. Therefore, the RDF of this configuration does not match with the bcc phase perfectly.

The radial distribution function of 600 ps frame (the liquid phase configuration) in the melting process simulation is shown in Fig.3 (bottom), which shows a peak at $\sim3.1\ \AA$ and a tail that converges to a uniform density. To validate this liquid phase, we run an ab-initio molecular dynamics simulation of a small system (64 atoms) in the liquid phase for 10 ps,

and compute the radial distribution function from the trajectory. The AIMD cell size is 12.22 Å in each dimension, so the RDF is truncated at 6.1 Å. The result is shown as the red dash line, which aligns well with our MD simulation with the MGP force field. This indicates that the final cluster becomes a 3D disordered dense liquid phase of Sn.

The videos of the phase transformation process from MD simulation can be downloaded from DOI: 10.24435/materialscloud:qg-99 [15].

![The graph shows speed-up of prediction for two methods: "Force & Uncertainty" and "Force only," against training set size (number of atoms). The y-axis represents speed-up over GP, ranging from 0 to 2000. The x-axis shows training set sizes from 0 to 300 atoms. The red line, representing "Force only," increases significantly with training set size, peaking at around 1800 at 300 atoms. The blue line, representing "Force & Uncertainty," remains relatively flat, around 250 across all training set sizes.](https://sce-test.oss-cn-shanghai.aliyuncs.com/261127164304023_6821_2567de19e7546d90838f90eef4552438/imgs/image42-2.jpg)

FIG. 4: Speed-up of MGP compared to GP grows linearly w.r.t. the training size. Prediction of both force and uncertainty reaches 2 orders of magnitude of acceleration when GP has 300 training data, while force-only prediction is 3 orders of magnitude faster.

Since the original GP is a non-parametric method, it depends on the training data set completely, thus its prediction cost scales linearly with respect to the training data set size. After the force field is trained and mapped, MGP is obtained as a parametric model, whose basis is a group of cubic spline functions, and can be directly employed independent of the original GP regression model as well as training data set, thus reaches constant scaling of computational cost at prediction. The major computational bottleneck in the prediction of the current scheme lies in two parts. One is the construction of the local atomic environment, which requires calculating interatomic distances and identifying all n-atom subsets. The other is the calculation of the first term in the variance formulation, the self-kernel function $k _ {\alpha\alpha}(\rho, \rho)$ which scales quadratically with the number of n-atom subsets in $\rho$, while the second term, the vectorized spline function $\hat{\phi}$, scales linearly. We note the situation is different in the original GP, where the construction of atomic environment and the evaluation of the self-kernel are negligible compared to the evaluation of the kernel vector. In this way the present mapping scheme for both forces and uncertainties eliminated the main computational bottleneck of the full GP model.

## SUPPLEMENTARY REFERENCES



[1] Giannozzi, P. et al. Quantum espresso: a modular and open-source software project for quantum simulations of materials. Journal of physics: Condensed matter 21, 395502 (2009).

[2] Csonka, G. I. et al. Assessing the performance of recent density functionals for bulk solids. Phys. Rev. B 79, 155107 (2009).

[3] Vandermause, J. et al. On-the-fly active learning of interpretable bayesian force fields for atomistic rare events. npj Comput. Mater. 6, 1–11 (2020).

[4] Broyden, C. G. The convergence of a class of double-rank minimization algorithms: 2. the new algorithm. IMA Journal of Applied Mathematics 6, 222–231 (1970).

[5] Fletcher, R. A new approach to variable metric algorithms. The Computer Journal 13, 317–322 (1970).

[6] Goldfarb, D. A family of variable-metric methods derived by variational means. Mathematics of Computation 24, 23–26 (1970).

[7] Shanno, D. F. Conditioning of quasi-newton methods for function minimization. Mathematics of Computation 24, 647–656 (1970).

[8] https://github.com/EconForge/interpolation.py.

[9] Wyckoff, R. Interscience publishers, new york, new york rocksalt structure. Crystal Structures 1, 85–237 (1963).

[10] Barrett, C. S., CS, B. & TB, M. Structure of Metals. Crystallographic Methods, Principles and Data (1980).

[11] Brandes, E. A. & Brook, G. Smithells Metals Reference Book (Elsevier, 2013).

[12] Vaboya, S. & Kennedy, G. Compressibility of 18 metals to 45 kbar. Journal of Physics and Chemistry of Solids 31, 2329–2345 (1970).

[13] Cherukara, M. J. et al. Ab initio-based bond order potential to investigate low thermal conductivity of stanene nanostructures. J. Phys. Chem. Lett. 7, 3752–3759 (2016).

[14] Project, M. Crystal structure of bcc sn (mp-7162). https://materialsproject.org/materials/mp-7162.

[15] Xie, Y., Vandermause, J., Sun, L., Cepellotti, A. & Kozinsky, B. Fast bayesian force fields from active learning: study of inter-dimensional transformation of stanene. https://doi.org/10.24435/materialscloud :qg-99.