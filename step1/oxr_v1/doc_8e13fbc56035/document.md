

ARTICLE

Check for updates

https://doi.org/10.1038/s41467-022-30687-9

OPEN

## Towards universal neural network potential for material discovery applicable to arbitrary combination of 45 elements

So Takamoto$^{1}$$^{✉}$, Chikashi Shinagawa$^{1}$, Daisuke Motoki$^{1}$, Kosuke Nakago$^{1}$, Wenwen Li$^{1}$, Iori Kurata$^{1}$, Taku Watanabe$^{2}$, Yoshihiro Yayama$^{2}$, Hiroki Iriguchi$^{2}$, Yusuke Asano$^{2}$, Tasuku Onodera$^{2}$, Takafumi Ishii$^{2}$, Takao Kudo$^{2}$, Hideki Ono$^{2}$, Ryohito Sawada$^{1}$, Ryuichiro Ishitani$^{1}$, Marc Ong$^{1}$, Taiki Yamaguchi$^{1}$, Toshiki Kataoka$^{1}$, Akihide Hayashi$^{1}$, Nontawat Charoenphakdee$^{1}$ & Takeshi Ibuka$^{2}$$^{✉}$

Computational material discovery is under intense study owing to its ability to explore the vast space of chemical systems. Neural network potentials (NNPs) have been shown to be particularly effective in conducting atomistic simulations for such purposes. However, existing NNPs are generally designed for narrow target materials, making them unsuitable for broader applications in material discovery. Here we report a development of universal NNP called PreFerred Potential (PFP), which is able to handle any combination of 45 elements. Particular emphasis is placed on the datasets, which include a diverse set of virtual structures used to attain the universality. We demonstrated the applicability of PFP in selected domains: lithium diffusion in $LiFeSO _ {4}F$, molecular adsorption in metal-organic frameworks, an order-disorder transition of Cu-Au alloys, and material discovery for a Fischer-Tropsch catalyst. They showcase the power of PFP, and this technology provides a highly useful tool for material discovery.

$^{1}$Preferred Networks, Inc., 100-0004, 1-6-1 Otemachi, Chiyoda-ku, Tokyo, Japan. $^{2}$Central Technical Research Laboratory, ENEOS Corporation, 231-0815, 8 Chidoricho, Naka-ku, Yokohama, Kanagawa, Japan. email: takamoto@preferred.jp; ibuka.takeshi@eneos.com

Finding new and useful materials is a difficult task. Because the number of possible material combinations in the real world is astronomically large$^{1}$, methods for material exploration depending only on computer simulations are required to search through a vast number of candidate materials within a feasible amount of time.

One approach to the problem of material exploration is a quantum chemical simulation, such as a density functional theory (DFT)-based method, because many properties of materials stem from atomistic-level phenomena. However, quantum chemical calculations generally require enormous computational resources, limiting the practical use of this method in material discovery for two reasons. First, phenomena of interest in real-world applications often involve temporal and spatial scales vastly exceeding the limitations of quantum calculations, which are usually several hundreds of atoms at a sub-nanosecond scale. Second, many simulations are required to explore the configurational space during computational material discovery.

To address these challenges, several alternate computational models have been developed to directly estimate the potential energy surface of an atomic structure. For example, conventional methods called empirical potentials, which model the interaction between atoms as a combination of analytic functions, have been developed with some success, including for simple pairwise models$^{2}$, metals$^{3,4}$, covalent bonds$^{5}$, and reactive phenomena$^{6,7}$. More recently, some machine learning-based approaches have been proposed, including Gaussian processes$^{8-10}$ and support vector machines$^{11}$.

In recent years, neural network potentials (NNPs) have rapidly gained attention owing to the high expressive power of neural networks (NNs) combined with the availability of large-scale datasets. As datasets and models evolve, the scope of NNP applications has gradually expanded. As a benchmark for molecular systems, the QM9 dataset$^{12,13}$, which covers possible patterns of small molecules, has been widely used. Initially, NNPs for organic molecules have focused on H, C, N, and O, which are the major elements in organic molecules. In subsequent studies, NNPs have been extended to include elements such as S, F, and Cl$^{14,15}$. For NNPs targeting crystal structures$^{16,17}$, the Materials Project$^{18}$, a large-scale materials database based on DFT calculations, is often used as a benchmark dataset. The Open Catalyst Project, which targets molecular adsorption in catalytic reactions, has constructed a massive surface adsorption structure dataset known as the Open Catalyst 2020 (OC20) dataset$^{19,20}$. In this way, the area covered by NNPs has gradually expanded.

However, significant challenges remain in the application of NNPs to computational material discovery. One unsolved issue is how to achieve the generalization needed to accurately assess the properties of unknown structures. All previously proposed datasets were generated based on known structures, and thus models trained using such datasets are only applicable to a limited configurational space. For example, the Open Catalyst Project have clearly stated that previous datasets are inappropriate for their adsorption task. By defining the system to be simulated in advance, the local configuration of atoms and combinations of elements to be generated can be reduced, thus significantly decreasing the difficulty in creating the model. However, as a disadvantage of this approach, it is necessary to recreate the NNPs and datasets for each structure of interest.

In contrast to the tasks described in previous datasets, simulations of unknown or hypothetical materials are quite common in the process of material exploration. Thus, limiting the target domain to existing materials is undesirable. This is where a major gap exists between the requirements for current NNPs and material exploration. This gap is analogous to the difference between specific object recognition and general object recognition in computer vision.

It was recently demonstrated that the NN losses in various tasks follow a power law well based on the size of the dataset and the number of NN parameters when applying a suitable model, regardless of the target domain$^{21,22}$. Thus, NNs can achieve a high accuracy even with datasets having high diversity. This result indicated that there is a way to overcome this challenging task through the use of a sufficient dataset and architecture.

We applied the above concept to the development of an NNP. Instead of collecting realistic, known stable structures, we aggressively gathered a dataset containing unstable structures to improve the robustness and generalization ability of the model. The dataset includes structures with irregular substitutions of elements in a variety of crystal systems and molecular structures, disordered structures in which a variety of different elements exist simultaneously, and structures in which the temperature and density are varied. The NNP architecture was also designed under the premise of this highly diverse dataset. The architecture should treat many elements without a combinatorial explosion. In addition, it can utilize higher-order geometric features and handle the necessary invariances.

In this study, we created a universal NNP, called PreFerred Potential (PFP), which is capable of handling any combination of 45 elements selected from the periodic table. We conducted simulations using PFP for a variety of systems, including (i) lithium diffusion in $LiFeSO _ {4}F$, (ii) molecular adsorption in metal-organic frameworks, (iii) a Cu-Au alloy order-disorder transition, and (iv) material discovery for a Fischer-Tropsch catalyst. All results demonstrated that PFP produces a quantitatively excellent performance. All results were reproduced using a single model in which no prior information regarding these four types of systems was applied as a prerequisite for training.

## Results

Lithium diffusion. The first example application is lithium diffusion in lithium-ion batteries. Lithium-ion batteries are used in various applications, such as portable electronic devices and electric vehicles. The demand for lithium-ion batteries has been increasing in recent decades, and new battery materials have been explored. One of the essential properties of lithium-ion batteries is their charge–discharge rate. Faster lithium diffusion, that is, a lower activation energy of lithium diffusion, leads to faster charge and discharge rates. DFT calculations have been widely applied to lithium-ion battery materials$^{23,24}$, and the activation energies of lithium diffusion have also been calculated for various materials$^{25,26}$. An activation energy calculation requires accurate transition state estimations, as well as the initial and final states. The transition state is a first-order saddle point in the reaction pathway between the initial and final states. To correctly obtain the structure and energy of the transition state, a smooth and reproducible potential is required, even near the first-order saddle point, which is far from the geometrically optimized structures and harmonic vibration. The nudged elastic band (NEB) method$^{27}$ is one of the most widely used methods for obtaining the reaction path, and an improved version of this method, climbing-image NEB (CI-NEB)$^{28}$, can be used to obtain the transition state.

The favorite-structured $LiFeSO _ {4}F$ (P1) is a cathode material for lithium-ion batteries with a high voltage of 3.6 V$^{29}$. According to existing DFT calculations, this material shows a one-dimensional diffusion, that is, the low activation energy of lithium diffusion in only a single direction$^{30}$. We calculated the activation energy of lithium diffusion in $LiFeSO _ {4}F$ using the CI-NEB method using PFP and compared the results with those of the existing DFT calculations. It is noted that neither the crystal structure of $LiFeSO _ {4}F$ nor that of $FeSO _ {4}F$ are included in the dataset.

A delithiated structure of $LiFeSO _ {4}F$, that is, the structure of $FeSO _ {4}F$, is obtained by removing all lithium in the $LiFeSO _ {4}F$ unit cell and then geometrically optimizing the cell parameters and site positions while maintaining the symmetry. All CI-NEB calculations were conducted with one lithium atom and a $2 \times  2 \times  2$ supercell of $FeSO _ {4}F$. The chemical formula is $Li _ {1/16}FeSO _ {4}F$. The cell parameters are frozen to those of $FeSO _ {4}F$. The diffusion paths in the [111] and [101] directions contain three diffusion hops for each, and the diffusion path in the [100] direction contains one diffusion hop$^{29}$. There are nine NEB images for each CI-NEB calculation. PFP conducts all of this calculation on a single GPU in $\sim5$ min.

In addition, MD simulations were performed to confirm the results of the CI-NEB calculation and demonstrate that PFP can be used for the finite-temperature dynamics simulation. The same structure as the initial state of the CI-NEB calculation was used for MD simulations. The temperature was set at 300, 325, 350, 375, and 400 K. Eight trajectories of 100 ps were generated for each temperature. The details of the MD simulation settings and the calculation method for the activation energy are described in Supplementary Note 13.

The obtained lithium diffusion paths are shown in Fig. 1, and the activation energies are shown in Table 1. The PFP qualitatively reproduces a DFT result in which $LiFeSO _ {4}F$ exhibits one-dimensional diffusion. Furthermore, quantitatively, the PFP reproduces the DFT result with high accuracy. Although neither transition states nor reaction pathways are explicitly given in the training data for creating PFP, it is possible to correctly infer the energies of the transition states far from a stable state, as well as harmonic oscillations from such state.

Molecular adsorption in metal-organic framework. Metal-organic frameworks (MOFs) are a class of nanoporous crystalline materials with exceptionally high surface area. They consist of metal centers bridged by organic linkers, thereby creating diverse crystalline structures with a wide range of elements. Thus, these materials are ideal for testing the capability of PFP owing to their complex chemical structures containing organic and inorganic parts with unique crystalline pore structures. Such a system is normally difficult to reproduce using a conventional classical

interatomic potential without finetuning the potential parameters. Quantum chemical calculations, such as the DFT approach, may avoid such issues in exchange for tremendous computational costs.

To test the applicability of PFP to MOFs, some representative materials were selected, and the cell geometries were optimized. Here, it should be emphasized that none of the MOF structures are included in our training dataset; thus, this is an out-of-domain test of our model. The starting crystalline structures were obtained from the Cambridge Structure Database (CSD)$^{33}$. The initial structures were cleaned by removing the physically adsorbed molecules in the pores of the MOFs. Water molecules that are chemically bound to the metal centers are maintained. These structures are referred to as hydrated structures. Other minor cleansing procedures were performed by adding hydrogen atoms to the framework and removing overlapping atoms to ensure physically reasonable crystal structures and stoichiometries. Dispersion interactions were also considered. The Grimmes D3 model was adopted for this purpose$^{34}$. Notably, the dispersion correction can be calculated separately from the DFT, and adding it to PFP is still effective from a view of calculation time. To maximize the efficiency of the dispersion correction calculation, we implemented the GPU-accelerated version of DFT-D3 using PyTorch$^{35}$ and made it open-source and freely available$^{36}$. Details of the calculation setup are provided in Supplementary Note 14.

The PFP-optimized crystal structures were compared with the experimental crystalline structures reported in the literature. Figure 2a shows the relative error in the cell volume of the MOF crystals. The individual cell parameters are provided in Supplementary Note 15. The predicted and experimental lattice parameters are in good agreement, and the mean absolute error of the cell volume is +4.5% and +3.4% with and without dispersion corrections, respectively. This translates to a deviation in the lattice parameters of approximately +0.7% for both cases. The results are encouraging because a good agreement is obtained, although MOFs are out-of-domain datasets, and no such structure is used to train the PFP.

Some MOFs have unsaturated open-metal sites that are active for the chemisorption of small molecules. For example, MOF-74 is a MOF with a one-dimensional pore structure consisting of

![The image depicts a molecular structure with gray hexagonal units, white spheres, and colored atoms (red, blue, green, purple) connected by lines. A coordinate system is shown at the bottom left.](https://sce-test.oss-cn-shanghai.aliyuncs.com/261127164323541_6821_1f4e2ffd421b98b2734dc375838852d2/imgs/image2-2.jpg)

Fig. 1 Lithium diffusion paths projected onto a $2 \times  2 \times  2$ supercell of $FeSO _ {4}F$. Elements are represented by white spheres (oxygen), black spheres (fluorine), dark gray octahedra (iron), and light gray tetrahedra (sulfur). The small red spheres represent the lithium diffusion path in the [111] direction, from the large green sphere (initial lithium site) to the large red sphere (final lithium site). The diffusion paths in the [101] and [100] directions are represented by purple and blue spheres, respectively. The figure is drawn using the VESTA visualization package$^{[31]}$.

Table 1 Activation energies for lithium diffusion through $LiFeSO _ {4}F$ at the dilution limit (i.e., through $FeSO _ {4}F$).



<table><tr><td rowspan="2">Method</td><td colspan="3">Activation energy (eV)</td></tr><tr><td>[111]</td><td>[101]</td><td>[100]</td></tr><tr><td>$DFT^{30}$</td><td>0.208</td><td>0.700</td><td>0.976</td></tr><tr><td>PFP (NEB)</td><td>0.214</td><td>0.677</td><td>1.015</td></tr><tr><td>PFP (MD)</td><td>0.202</td><td></td><td></td></tr></table>

Note that DFT values are calculated without Hubbard U corrections$^{32}$, although our datasets were calculated based on the corrections. The tests conducted by Muller et al. indicate that the corrections do not significantly affect the predicted activation energies$^{30}$.

![The image displays two bar graphs comparing volumetric errors and binding energies for various metal-organic frameworks (MOFs) using PFP and PFP+D3 methods. Graph (a) shows relative volumetric error percentages, while graph (b) illustrates binding energy values in electron volts (eV).](https://sce-test.oss-cn-shanghai.aliyuncs.com/261127164323541_6821_1f4e2ffd421b98b2734dc375838852d2/imgs/image3-2.jpg)

Fig. 2 Validations of MOF structures created by PFP. a Relative error between optimized unit cell and experimentally determined cell volumes. b Mean binding energies of $H _ {2}O$ molecules in selected MOFs with open metal sites with PFP, PFP+D3, and reference values. All reference values are obtained from DFT calculations.

metal(M)-oxide nodes bridged by a DOBDC ligand (DOBDC = 2,5-dioxido-1,4-benzenedicarboxylate)$^{37}$. It is one of the early generations of MOFs, and its unique structure and properties have been well-studied$^{38}$. There are different versions of MOF-74 with Ni, Co, Mg, and Zn, as well as of their combinations as the metals. The metal node is normally coordinated with water molecules because of the hydrothermal synthesis. The sample needs to be dehydrated by annealing at 200°C to remove the water molecules and create open metal sites. These sites can be the locations for the adsorption of various small molecules and may act as metal centers for catalytic reactions. Another well-known example of MOFs with open metal sites is Cu-BTC $\left(\mathrm{Cu} _ {3}(\mathrm{BTC}) _ {2}\right.$, where $\mathrm{BTC}=\mathrm{benzene}-1,3,5$-tricarboxylate$\left.\right)$$^{39}$. Cu-

BTC contains a copper-oxide node linked by BTC. These copper nodes can be activated by removing the chemisorbed molecules. These systems are a good test ground for the fidelity of PFP for molecular adsorption in nanoporous materials.

The mean binding energy of a water molecule is given by

$$
\begin{array}{c}\Delta E=-E\Big(\mathrm{MOF}+N_{\mathrm{H}_{2}O}\times \mathrm{H}_{2}O\Big)/N_{\mathrm{H}_{2}O}\\ +E(\mathrm{MOF})/N_{\mathrm{H}_{2}O}+E\big(\mathrm{H}_{2}O\big),\end{array} \qquad(1)
$$

where $E(\mathrm{MOF} + N _ {\mathrm{H} _ {2}\mathrm{O}} \times  \mathrm{H} _ {2}\mathrm{O}), E(\mathrm{MOF})$, and $E(\mathrm{H} _ {2}\mathrm{O})$ are the total energies of the fully hydrated, dehydrated, and isolated water molecules, respectively. In addition, $N _ {H _ {2}O}$ is the number of water molecules in the system, which is 18 for all cases. Based on this definition, the more stable the compound, the more positive $\Delta E$.

Figure 2b displays the mean binding energies of water molecules in the selected MOFs with open-metal centers. The agreement between our predictions and those found in the literature is quite impressive. The largest deviation is in the case of Mg, where the error is more than 10%, whereas all other cases remain within a few percent points on average. For MOF-74 series, the agreement is better with PFP+D3. This is consistent with the fact that the literature reports use vdw-DF as the DFT functional. Conversely, in the case of Cu-BTC, the result is nearly identical to that of PFP. However, this reference uses PBE functional only, and there is no dispersion correction applied. Therefore, this is also consistent with our observation. Most importantly, PFP correctly predicts the trend in the binding energy of water molecules in a quantitative fashion.

It should be emphasized that neither the MOFs nor the metal-organic complexes examined in this section are explicitly provided in the training dataset for creating the PFP. Therefore, PFP learned to correctly predict the interaction between the metal centers and water molecules in such structures from the energies and forces of isolated molecules and periodic solids.

Cu-Au alloy order-disorder transition. Some precious metal alloys are well known for their catalytic activity, and extensive experimental and theoretical studies have been conducted. For example, gold-copper alloys are well-studied catalysts for the oxidation of CO and selected alcohol$^{40-42}$.

Local microscopic structures and atomic arrangements are essential for the performance of the catalyst. The Cu–Au alloy is a particularly interesting example because it is fully miscible over a wide composition range and exhibits an order-disorder transition$^{43}$. The critical temperature is known to depend on the composition of the alloy and has been well-studied in the literature$^{44}$.

To demonstrate the applicability of PFP, we conducted Metropolis Monte Carlo (MC) simulations to investigate the transition temperature between ordered and disordered phases at various compositions of Cu-Au alloy. The calculations were applied at three different compositions: $CuAu _ {3}$, CuAu, and $Cu _ {3}Au$ for their well-defined ordered structures. Each unit cell was expanded to $4 \times  4 \times  4$ unit cells and used as the starting geometry. The details of MC moves are shown in Supplementary Note 16.

The characterization of the resulting structures from MC simulations is summarized in Fig. 3. The computed order parameters show a clear transition from ordered to disordered phases. Perfectly ordered structures at low temperatures have well-defined order parameters and can be seen as a single point. By contrast, as the temperature increases, disturbances appear, and the plot becomes dispersed. The calculated transition temperatures are 300–400 K for $CuAu _ {3}$, 800–900 K for CuAu, and 600–700 K for $Cu _ {3}Au$. These trends are consistent with the

![The image displays a grid of scatter plots showing data points for CuAu3, CuAu, and Cu3Au at various temperatures ranging from 300 K to 1000 K. The plots illustrate changes in distribution patterns across different temperatures.](https://sce-test.oss-cn-shanghai.aliyuncs.com/261127164323541_6821_1f4e2ffd421b98b2734dc375838852d2/imgs/image4-2.jpg)

Fig. 3 Voronoi weighted Steinhardt parameters of $CuAu _ {3}$, CuAu, and $Cu _ {3}Au$. The ordinate and abscissa of each plot represent q4 and q6, respectively. These order parameters are calculated with respect to Cu in the case of $CuAu _ {3}$ and CuAu, and with respect to Au in the case of $Cu _ {3}Au$. The disordered structures can be observed as the diffused points in the figures.

reported transition temperatures $\left(\mathrm{CuAu} _ {3}, 440-480\mathrm{K}; \mathrm{CuAu}, 670-700\mathrm{K}; \mathrm{Cu} _ {3}\mathrm{Au}, 660-670\mathrm{K}^{44}\right)$ and demonstrate the applicability of PFP.

Material discovery for a Fischer-Tropsch catalyst. Another example of the power of PFP is given in the context of a heterogeneous catalysis. The Fischer-Tropsch (FT) reaction is a synthesis of hydrocarbons from hydrogen and carbon monoxide, involving a wide variety of elementary chemical reactions$^{45,46}$. This reaction process is particularly important for the generation of fuel from renewable and sustainable energy sources. In this example, we focus our attention on the methanation reactions and CO dissociation processes on Co surfaces.

The methanation reactions of synthesis gases are well documented in the literature$^{47}$. In particular, 20 elementary reactions on the Co(0001) surface have been examined, and corresponding activation energies are compared with the values reported in the literature.

Each simulation cell geometry consisted of 45 Co atoms with 5 atomic layers. Only the bottom three layers were constrained, and the rest were allowed to relax. The vacuum size was set to $10 \AA$ ($1 \AA = 10^{-10} m$). The geometry is optimized until the maximum force of all atoms reaches below 0.05 eV/$\AA$. The activation energy was determined by CI-NEB using 14 images for each process. Zero-point energy corrections were also included in the calculations.

Figure 4 shows a comparison of the computed activation energies between PFP and the reported values$^{47}$. The correlation coefficient is 0.98, and the mean absolute error is 0.097 eV, indicating the high fidelity of PFP for the prediction of activation energies in this class of chemical reactions.

Backed with the high fidelity of PFP, we explored possible promoter elements for the CO dissociation reaction on a Co surface. CO dissociation is a critical part of the overall reaction mechanism of the FT process. Although it was reported to be approximately 1 eV for the activation energy of pure Co surfaces, a reduction of the activation barrier is desired, and several efforts have been reported in the literature$^{48}$. However, DFT calculations for such exploration demand a high computational cost, and PFP can accelerate such a screening process. Specifically, we explored the CO dissociation reaction pathways by CI-NEB on the Co(1121) step surface. In the promoter search process, a Co atom was randomly replaced with a promoter element, and the CI-NEB calculations were repeated over the surface. The CI-NEB was repeated 10 times on each surface, and a list of activation energies was obtained.

![The image shows a scatter plot with a dashed diagonal line representing a linear relationship between PFP (eV) and DFT (eV). The data points are clustered around this line, indicating a strong correlation between the two variables.](https://sce-test.oss-cn-shanghai.aliyuncs.com/261127164323541_6821_1f4e2ffd421b98b2734dc375838852d2/imgs/image5-2.jpg)

Fig. 4 Comparison of the activation energies of methanation reactions of synthesis gas on Co(0001). The ordinate and abscissa represent the PFP prediction and reference DFT values, respectively. The zero-point energy corrections of the transition states are also included in the data.

![The image shows a bar graph labeled (a) with a y-axis titled "Activation Energy Ratio" ranging from 0 to 1.2 and an x-axis listing various elements: Ag, Ce, K, Li, Mg, Mn, Na, Pt, Ru, V, Zn. The bars represent the activation energy ratio for each element, with most values clustering around 1.0 except for V and Zn, which have lower ratios.](https://sce-test.oss-cn-shanghai.aliyuncs.com/261127164323541_6821_1f4e2ffd421b98b2734dc375838852d2/imgs/image5-3.jpg)

![The image depicts a molecular structure with pink and gray spheres representing atoms, and red spheres indicating hydrogen atoms attached to a central atom. The background is blue, emphasizing the molecular arrangement.](https://sce-test.oss-cn-shanghai.aliyuncs.com/261127164323541_6821_1f4e2ffd421b98b2734dc375838852d2/imgs/image5-4.jpg)

Fig. 5 CO molecule interactions on the Co(11$\overline{2}$1) surface. a Normalized activation energies of CO dissociation. b CO adsorbed configuration of a Co(11$\overline{2}$1) surface with V promoters. The representative atoms are Co (pink), O (red), C (small gray), and V (big gray).

Because they are often found in the literature as promoters of certain reactions, we chose the following 11 elements (Ag, Ce, K, Li, Mg, Mn, Na, Pt, Ru, V, and Zn) for our study. The results are summarized in Fig. 5a. Among the list, the most significant reduction ($\sim40\%$) was found with V, whereas the others showed a minor impact on the activation barrier. The lowest energy configuration of CO adsorbed Co(11$\overline{2}$1) with V is shown in Fig. 5b. The CO molecule was found to lie across the Co and V bridge sites. In fact, some experimental studies have already reported a significant reduction in the activation energy of Co by V, although we identified the element without any prior knowledge from the literature$^{49,50}$. The agreement between our findings and the literature is consistent. It is encouraging to note that our approach can facilitate the use of PFP in complex systems such as a heterogeneous catalysis.

## Discussion

We developed a universal NNP called PFP, which operates on systems with any combination of 45 elements.

The results indicate that a single NNP model can describe a diverse set of phenomena with high quantitative accuracy and low computational cost. In addition, it was also shown that PFP can reproduce structures and energetic properties that were not envisioned during the design phase. The detailed correspondence between the results and the PFP dataset is shown in Supplementary Note 11. The reproduction of the simulations in the Results section using OC20 DimeNet++ model is shown in Supplementary Note 12. Our results suggest that the approach to constructing a unified NNP, instead of training an independent NNP for each target task, is promising. Further comparison of calculation time between PFP and DFT is included in Supplementary Note 6. Although DFT calculations or other electronic structure calculations from first principles are still considered to

be reliable because of the strong physics background, PFP can greatly mitigate another limitation of atomistic simulations caused by the time and space scales. The combined study of DFT and PFP or experiments using PFP-based screening will also accelerate the field of material discovery. The simulation script files and output data are provided in Supplementary Data 1.

The result of the Fischer–Tropsch catalyst is an example of applying PFP to an actual material discovery task. This is a typical case in which NNP is able to achieve the following three properties at the same time: (1) the ability to handle a wide variety of elements, (2) the ability to handle phenomena that were not assumed at the time of training, and (3) a significantly faster speed than that of DFT.

These results further confirm that PFP is versatile and applicable for screening a wide range of materials without prior knowledge of the atomic structures in the target domain.

## Methods

Dataset systems and structures. In this study, we generated an original dataset which covers various systems. See Supplementary Note 10 for the definition of each subcomponents and the detailed calculation conditions on how to generate them, and Supplementary Note 19 for the statistical information of our dataset. The summary of our dataset is shown below. The visualized examples of typical structures are shown in Supplementary Note 7.

Early examples of large datasets with quantum chemical calculations include QM9$^{12,13}$ and the Materials Project$^{18}$. They were generated by conducting DFT calculations on various molecules or inorganic materials and collecting physical properties in geometrically optimized structures to accelerate drug or material discovery. Although they have been utilized for predicting physical properties such as HOMO–LUMO gaps or formation energies of optimized structures, they are insufficient for generating universal potentials for new material discovery because they mainly focus on optimized structures. In particular, the reaction, diffusion, and phase transitions are dominated by structures far from the optimized structures. By contrast, it is unsuitable to sample geometrically random structures. Because the probability distribution of the structures follows a Boltzmann distribution, geometrically random structures that tend to show much higher energies compared to optimized structures rarely appear in reality. Therefore, it is important to cover as many diverse structures as possible while limiting those showing valid energies.

To achieve this, ANI–1$^{14}$, ANI–2x$^{15}$, and tensor-mo$^{51}$ sampled not only geometrically optimized structures of various molecules, but also their surrounding regions using NMS, MD, or meta-dynamics. Using these methods, we can obtain datasets to generate the potential to reproduce phenomena with large structural deformations, such as protein-drug docking, which is important in drug discovery. However, these datasets focus only on molecules and do not cover systems such as crystals and surfaces. One recent study that deserves attention is OC20$^{20}$, which has an order of magnitude larger number of data than previous studies. Nevertheless, this dataset also focuses on catalytic reactions and only contains data on the adsorbed structures. As we have shown, it is worth noting that these adsorbed structures are generated with known stable structures. As a result, the accuracy of the energy predictions is much lower for structures that depart from known stable structures.

Following these insights and issues, we generate an original dataset that covers all systems with molecular, crystal, slab, cluster, adsorption, and disordered structures, as shown in Table 2. For each system, we sampled various structures, such as geometrically optimized structures, vibration structures, and MD snapshots, to collect the data necessary to obtain a universal potential.

Our dataset consists of a molecular dataset calculated without periodic boundary conditions, and a crystal dataset calculated with periodic boundary conditions. Each dataset contains the structure and corresponding total energies and forces obtained through DFT calculations. The crystal dataset also includes the atomic charges. The molecular dataset supports nine elements: H, C, N, O, P, S, F, Cl, and Br. There is a maximum of eight atoms from among C, N, O, P, and S in a molecule. In addition to stable molecules, unstable molecules and radicals are also included. Various structures are generated for a single molecule through geometrical optimization, NMS, and MD at high temperatures. The two-body potentials for almost all combinations of up to H–Kr are also calculated as additional data. For the crystal dataset, 45 elements are supported, as shown in Fig. 6. This includes a variety of systems, such as bulk, cluster, slab (surface), and adsorption on slabs. Non-stable structures, such as Si with simple cubic (Pm3m) or FCC (Fm3m) structures or NaCl with a zincblende structure (F43m), as well as non-optimized structures, are also included in the crystal dataset. For the bulk, cluster, and slab, we generated structures by changing the cell volumes or shapes, or by randomly displacing the atomic positions, instead of applying the NMS method. For the adsorbed systems, we generated structures with randomly placed molecules in addition to the structure-optimized ones using PFP. Disordered structures are generated using MD at high temperatures for randomly selected and placed atoms.

Molecules are also included in the crystal dataset. The two-body potentials for almost all combinations of up to H–Bi were also calculated. The computational resources used to acquire these datasets were $\sim6\times 10^{4}$ GPU days.

We provide an atomic structure dataset called the high-temperature multielement 2021 (HME21) dataset, which consists of a portion of the PFP dataset$^{52}$. See Supplementary Note 17 for further details.

Training with multiple datasets. In addition to the above molecular and crystal datasets, we used the OC20 dataset as a training dataset. This means that there are multiple datasets generated by different DFT conditions that are inconsistent with each other. Attempting to merge these datasets simply does not yield a good performance in practice. Overlapping dataset regions with different DFT conditions may have harmed the training because each data point would have resulted in inconsistent energy surfaces.

However, because these datasets are well sampled in each area of strength, it is desirable to use as much data as possible to improve the generalization. Therefore, we assigned labels corresponding to the DFT conditions during training and trained the entire dataset concurrently. During inference, it is also possible to select which DFT condition to infer by assigning labels in the same way as during training. This approach makes it possible to learn multiple mutually contradictory datasets with high accuracy. In addition, as the model learns the consistent properties of all datasets and the differences in each, it is expected that domains that have only been computed in one DFT condition will be transferred to the inference under other DFT conditions. The additional benchmark is shown in Supplementary Note 20.

Considering that datasets will become even larger in the future, the mechanism for the simultaneous training of datasets with different DFT conditions will become more important.

We considered the crystal dataset as the most basic one. All applications shown in this study are calculated in the corresponding calculation mode.

DFT calculation conditions. DFT calculations for the molecular dataset are carried out using the $\omega$B97X-D exchange-correlation functional$^{61}$ and the 6-31G(d) basis set$^{62}$ implemented in Gaussian 16$^{63}$. To reproduce the symmetry-breaking phenomena of the wavefunction, such as a hydrogen dissociation, we carry out unrestricted DFT calculations with a symmetry-broken initial guess for the wavefunction. However, for geometrical optimization calculations, we carry out restricted DFT calculations. We only consider singlet or doublet spin configurations except for diatomic potentials.

Spin-polarized DFT calculations for the crystal dataset are carried out using the Perdew-Burke-Ernzerhof (PBE) exchange-correlation functional$^{64}$ implemented in the Vienna Ab-initio Simulation Package$^{65-68}$ (VASP), version 5.4.4, with GPU acceleration$^{69,70}$. The projector-augmented wave (PAW) method$^{71,72}$ and plane-wave basis are used with a kinetic energy cutoff of 520 eV and pseudopotentials, as shown in Fig. 6. Here, k-point meshes are constructed based on the cell parameters and the k-point density of 1000 k-points per reciprocal atom. However, $\Gamma$-point-only calculations are carried out for structures with vacuum regions in all directions, such as molecules and clusters. For the DFT calculations on a wide variety of systems, including insulators, semiconductors, and metals, under the same conditions, we use Gaussian smearing with a smearing width of 0.05 eV. The generalized gradient approximation with Hubbard U corrections (GGA+U) proposed by Dudarev et al.$^{32}$ is used with the U-J parameters shown in Table 3. To maintain the consistency of the energies and forces in the different systems, we use the GGA+U method for all structures, including metallic systems. To consider both ferromagnetism and anti-ferromagnetism, we carry out a calculation with both parallel and anti-parallel initial magnetic moments and adopt the result with the lowest energy. Nevertheless, for some systems, we carry out the calculations using only parallel initial magnetic moments. Bader charge analyses$^{73-76}$ are carried out to obtain atomic charges.

Trained properties. The energy of the system, atomic forces, and atomic charges are used for the training procedure. Atomic charges are considered as supplementary data. Although they are neither directly used to calculate energy nor to simulate the dynamics, they are expected to have information about the local environment of the atoms.

Neural network architecture. The TeaNet$^{60}$ architecture was used for the base NNP architecture of the PFP. The TeaNet architecture incorporates a second-order Euclidean tensor into the GNN and performs message passing of scalar, vector, and tensor values to represent higher-order geometric features while maintaining the necessary equivariances. For a detailed explanation of the TeaNet architecture, such as step-by-step operation, the method of treating invariances, schematic comparison between the other models, and the reported original performances for both learning procedure and MD applications, see the original material$^{60}$. The benchmark score using HME21 dataset is shown in Supplementary Note 18. The corresponding code is provided in Supplementary Data 2. In addition, OC20 dataset benchmark is shown in Supplementary Note 1. The comparison of NNP architectures from the view of invariances are shown in Supplementary Note 9.

Table 2 Comparison of DFT calculated datasets that can be used to train the neural network potential.



<table><tr><td rowspan="2">Dataset</td><td colspan="6">Systems</td><td colspan="4">Structures</td><td colspan="2"># of</td></tr><tr><td>Molecule</td><td>Bulk</td><td>Cluster</td><td>Slab</td><td>Adsorption</td><td>Disorder</td><td>Opt.</td><td>Vib.</td><td>MD</td><td>TS</td><td>Elements</td><td>Data</td></tr><tr><td>$Materials Project^{18}$</td><td></td><td>✓</td><td></td><td></td><td></td><td></td><td>✓</td><td></td><td></td><td></td><td>Unlimited</td><td>$>1\times10^{5}$</td></tr><tr><td>$OQMD^{53}$</td><td></td><td>✓</td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td>Unlimited</td><td>$8\times10^{5}$</td></tr><tr><td>$NOMAD^{54}$</td><td></td><td>✓</td><td></td><td></td><td></td><td></td><td>✓</td><td></td><td></td><td></td><td>Unlimited</td><td>$>5\times10^7$</td></tr><tr><td>Jarvis-DFT$^{55}$</td><td></td><td>✓</td><td></td><td></td><td></td><td></td><td>✓</td><td></td><td></td><td></td><td>Unlimited</td><td>$>4\times10^{5}$</td></tr><tr><td>$AFLOW^{56}$</td><td></td><td>✓</td><td>✓</td><td></td><td></td><td></td><td>✓</td><td></td><td></td><td></td><td>Unlimited</td><td>$>3\times10^{6}(^1)$</td></tr><tr><td>QM9^{12,13}</td><td>✓</td><td></td><td></td><td></td><td></td><td></td><td>✓</td><td></td><td></td><td></td><td>5</td><td>$1\times 10^{5}$</td></tr><tr><td>$PubChemQC^{57}$</td><td>✓</td><td></td><td></td><td></td><td></td><td></td><td>✓</td><td></td><td></td><td></td><td>30</td><td>$>3\times10^{6}(^2)$</td></tr><tr><td>$MD17^{58}$</td><td>✓</td><td></td><td></td><td></td><td></td><td></td><td></td><td>✓</td><td></td><td></td><td>4</td><td>$9\times10^{6}$</td></tr><tr><td>$S _ N2 reactions^{59}$</td><td>✓</td><td></td><td></td><td></td><td></td><td></td><td>✓</td><td></td><td>✓</td><td>✓</td><td>6</td><td>$4\times10^5$</td></tr><tr><td>$ANI-1^{14}$</td><td>$\checkmark$</td><td></td><td></td><td></td><td></td><td></td><td>✓</td><td>✓</td><td>✓</td><td></td><td>5</td><td>$2\times10^7$</td></tr><tr><td>$ANI-2x^{15}$</td><td>✓</td><td></td><td></td><td></td><td></td><td></td><td>✓</td><td>✓</td><td>✓</td><td></td><td>7</td><td>$9\times10^{6}$</td></tr><tr><td>$COMP6v2^{15}$</td><td>✓</td><td></td><td></td><td></td><td></td><td></td><td>✓</td><td>✓</td><td>✓</td><td></td><td>7</td><td>$2\times10^{5}$</td></tr><tr><td>tensor-mol 0.1</td><td>✓</td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td>✓</td><td></td><td>2</td><td>$4\times10^{5}$</td></tr><tr><td colspan="13">$water^{51}$</td></tr><tr><td>tensor-mol</td><td>✓</td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td>✓</td><td></td><td>4</td><td>$3\times10^{6}$</td></tr><tr><td>$0.1 spider^{51}$</td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td></tr><tr><td>$TeaNet^60$</td><td>$\checkmark$</td><td></td><td></td><td></td><td></td><td>$\checkmark$</td><td></td><td></td><td></td><td></td><td>18</td><td>$3\times10^5$</td></tr><tr><td>OC20^{19,20}</td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td>✓</td><td></td><td></td><td>56(*3)</td><td>$1\times 10^{8}$</td></tr><tr><td>PFP molecular</td><td>$\checkmark$</td><td></td><td></td><td></td><td></td><td></td><td></td><td>✓</td><td></td><td></td><td>9</td><td>$6\times10^{6}$</td></tr><tr><td>dataset (ours)PFP crystaldataset (ours)</td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td>✓</td><td></td><td>45</td><td>$3\times10^6$</td></tr></table>

(*1): The number is checked on May 24, 2021. (*2): The number is taken from ${}^{57}$, and is updated weekly. (*3): The number was checked using only the training dataset of version 1.



<table><tr><td>H$^{1}$</td><td colspan="16"></td><td>He$^{2}$</td></tr><tr><td>$Li _ sv^3$</td><td>$Be _ sv^4$</td><td colspan="10" rowspan="2"></td><td>$B^5$</td><td>C</td><td>$N^7$</td><td>O</td><td>F9</td><td>$Ne^{10}$</td></tr><tr><td>$Na _ pv^{11}$</td><td>$Mg _ pv^{12}$</td><td>$Al^{13}$</td><td>$Si^{14}$</td><td>$P^{15}$</td><td>$S^{16}$</td><td>$^{17} _ {\rm Cl}$</td><td>$Ar^{18}$</td></tr><tr><td>$K _ { _ sv}^{19}$</td><td>$Ca _ sv^{20}$</td><td>$^{21}Sc _ sv$</td><td>$Ti _ pv^{22}$</td><td>$V _ {sv}^{23}$</td><td>$Cr _ pv^{24}$</td><td>$Mn _ pv^{25}$</td><td>$Fe _ pv^{26}$</td><td>$Co^{27}$</td><td>$Ni _ pv^{28}$</td><td>$Cu _ pv^{28}$</td><td>$Zn^{30}$</td><td>$Ga _ d^{31}$</td><td>$Ge _ d^{32}$</td><td>$^{33}As$</td><td>$^{34}$Se</td><td>$^{35}$Br</td><td>$^{36}$Kr</td></tr><tr><td>$^{37}Rb _ sv$</td><td>$Sr _ sv^{38}$</td><td>$Y _ sv^{39}$</td><td>$^{40}$Zr _ sv</td><td>$Nb _ pv^{41}$</td><td>$Mo _ pv^{42}$</td><td>$^{43} _ {Tc _ pv}$</td><td>$Ru _ pv^{44}$</td><td>$Rh _ pv^{45}$</td><td>$Pd^{46}$</td><td>$^{47}$Ag</td><td>$Cd^{48}$</td><td>$ln _ d^{49}$</td><td>$Sn _ d^{50}$</td><td>$^{51}$Sb</td><td>$Te^{52}$</td><td>$^{53}$I</td><td>$^{54}$Xe</td></tr><tr><td>$^{55} _ {Cs _ sv}$</td><td>Ba _ sv</td><td></td><td>$Hf _ pv^{72}$</td><td>$Ta _ pv^{73}$</td><td>$W _ sv^{74}$</td><td>$^{75}Re _ pv$</td><td>$^{76}Os _ pv$</td><td>Ir</td><td>$^{78}$Pt</td><td>$Au^{79}$</td><td>$Hg^{80}$</td><td>$TI _ d^{81}$</td><td>Pb _ d</td><td>$^{83} _ {Bi _ d}$</td><td>84-</td><td>85</td><td>-</td></tr><tr><td>87</td><td></td><td></td><td>104</td><td>105</td><td>106</td><td>107</td><td>108</td><td>109</td><td>110</td><td>111</td><td>112</td><td>113</td><td>114</td><td>115</td><td>116</td><td>117</td><td>110</td></tr><tr><td colspan="2" rowspan="3"></td><td colspan="16"></td></tr><tr><td>$La^{57}$</td><td>$Ce^{58}$</td><td>$Pr _ 3^{50}$</td><td>$Nd _ 3^{60}$</td><td>$Pm _ 3^{61}$</td><td>$Sm _ 3^{62}$</td><td>$Eu^{63}$</td><td>$Gd^{64}$</td><td>$Tb _ 3^{65}$</td><td>$Dy _ 3^{66}$</td><td>$Ho _ 3^{67}$</td><td>$Er _ 3^{68}$</td><td>$Tm _ 3^{69}$</td><td>$Yb^{70}$</td><td>$Lu _ 3^{71}$</td><td></td></tr><tr><td>89</td><td>90</td><td>91</td><td>92</td><td>93</td><td>94</td><td>95-</td><td>96</td><td>97</td><td>96</td><td>98</td><td>100</td><td>101</td><td>102</td><td>103</td><td></td></tr></table>

Fig. 6 The 45 elements supported by PFP are colored in the periodic table. Pseudopotentials used in the DFT calculations for the PFP crystal dataset are also shown in the periodic table. These are supplied with the VASP package, version 5.4.4, and chosen by the Materials Project$^{18}$.

Table 3 List of U–J parameters. Values except for Cu are used in the Materials Project$^{18}$, and the value for Cu is determined by Weng et al.$^{77}$.



<table><tr><td>Elements</td><td>v</td><td>Cr</td><td>Mn</td><td>Fe</td><td>Co</td><td>Ni</td><td>Cu</td><td>Mo</td><td>W</td></tr><tr><td>U-J (eV)</td><td>3.25</td><td>3.7</td><td>3.9</td><td>5.3</td><td>3.32</td><td>6.2</td><td>4.0</td><td>4.38</td><td>6.2</td></tr></table>

To adopt the PFP dataset, several architectural modifications were made in this study. The major modifications are shown below.

First, the Morse-style two-body potential term is introduced in addition to the TeaNet architecture. The main purpose is to reproduce the short-range repulsion effect. When the distance between two atoms becomes much closer than the stable bond distance, the nuclear repulsion force becomes dominant, and the energy increases rapidly as the distance decreases. Usually, these types of structures are not observed during the dynamics simulations. In addition, the requirement of accurate energy estimations is not considered for these high-energy structures. However, if the NNP does not learn these structures, it is difficult to reproduce the above nature when the structure accidentally contains a very close atom pair. It is possible to estimate extremely low energies for these structures. As an example of the

application of PFP, such a scenario may be fatal when performing exploratory atomic system calculations, such as structure sampling using Monte Carlo methods or structure estimation using generative models. From the aspect of the training procedure, extremely large values make the training process difficult. Therefore, we trained the parameters of the Morse-style two-body potential for all possible combinations of elements independently and added them to the energy term separately. This modification is aimed to expand the practical convenience. Neither the dataset nor the applications presented in this study deal with such an energetically extreme region, and it is assumed that the introduction of the two-body potential has negligible effect.

As described in the "Dataset systems and structures" section, the dataset contains multiple DFT conditions, such as different basis functions or exchange-correlation functionals. The data points are consistent at a high accuracy level under the same computational conditions but not between different computational conditions. This difference cannot be eliminated by zero-point shifts or linear multiplications of the energy. Unifying these sub-datasets directly is considered to provide unintended virtual energy gaps. To address this problem, the DFT condition is set as an additional input label during the training. Label information is also needed during inference. This is referred to as the calculation mode of PFP. Therefore, the calculation mode has two aspects. One is to enable the training of multiple datasets that have different conditions simultaneously, and the other is to provide a feature to select those conditions for users.

The output of the TeaNet architecture is modified to output atomic charges in addition to the total energy. Charges are considered auxiliary values. Unlike the

charge equilibrium method, the charges are calculated using the forward path of the GNN. The explicit Coulombic interaction term was not included. This modification has two purposes. One is to allow PFP users to use the output charges for post-processing molecular dynamics. The other is to increase the number of learned properties for the same DFT calculations.

NNP characteristics. In this section, the characteristics of PFP are summarized from the perspective of NNP architecture.

PFP, or its GNN architecture TeaNet, has invariance for $E(3)$ transformations. In other words, PFP holds rotational invariance, translational invariance, and mirror-image reversal invariance. In addition, PFP is a fully local interaction model. This means that the information of the local structure cannot propagate over an infinite distance. For example, suppose there are two molecules, A and B, that are sufficiently far apart. It is guaranteed that whatever state molecule B is in (i.e., stationary, in the middle of a chemical reaction, or artificially erased at a certain moment during the simulation), molecule A is, in principle, unaffected. The number of GNN layers is 5. The cutoff distance of the GNN layer depends on the stage of the layer; they are set to 3, 3, 4, 6, and 6 Å, respectively. This was determined by considering the balance between computational cost and accuracy. This can be regarded as a special case where all cutoff distances are equal to 6 Å, which is the original TeaNet architecture. Since GNN is multi-layered, the information of the atoms propagates through the network to their neighbors, and thus the distance at which one atom interacts with another is the summation of those cutoff distances, which is 22 Å. The physical counterpart of this phenomenon is the long-range interactions that occur as a result of the connected electron orbitals, such as metallic bonds and interactions through $\pi$-bonds.

Those properties are beneficial for improving generalization. Since both invariances and the local interaction model are satisfied, the spatial invariances are maintained for two spatially separated molecules independently. Furthermore, the extensive energy properties are preserved. In other words, when a system is composed of the sum of separated subsystems, the energy is also the sum of such subsystems. In addition, when the size of the system is doubled in the direction of the periodic boundary, the energy of the system is guaranteed to double.

PFP follows TeaNet’s differentiable nature up to a higher order with respect to the position of the atom. The smoothness of the energy surface is a property directly related to the stability of the calculation, both in minimization calculations, such as structural relaxation calculations and NEB methods, and in long-time dynamics calculations. Furthermore, although molecular dynamics simulations use forces corresponding to first-order derivatives of energy, they often require quantities corresponding to higher-order derivatives, such as elastic modulus calculation, or minimization based on the quasi-Newton method.

The additional benchmark of the PFP architecture using OC20 dataset is shown in Supplementary Notes 1, 3, 4 and 8. The regression score for our dataset is shown in Supplementary Note 2 and Note 5.

## Data availability

The simulation script files and output data corresponding to the result section data generated in this study are provided in Supplementary Data 1. The atomic structure dataset called the high-temperature multi-element 2021 (HME21) dataset generated in this study have been deposited in open access repository figshare under accession code https://doi.org/10.6084/m9.figshare.1965853852.

## Code availability

The code for NNP architecture benchmark using HME21 including TeaNet (base model of PFP) implementation with the trained parameters is provided in Supplementary Data 2. PFP is provided in the proprietary software named Matlantis. The code and trained parameters are not open-source, but PFP can be used to reproduce the results through software-as-a-service ( https://matlantis.com/ ).

Received: 21 August 2021; Accepted: 10 May 2022;

Published online: 30 May 2022

## References



1. Reymond, J.-L. The chemical space project. Acc. Chem. Res. 48, 722–730 (2015). PMID: 25687211.

2. Jones, J. E. On the determination of molecular fields.-i. from the variation of the viscosity of a gas with temperature. Proc. R. Soc. Lond. Ser. A 106, 441–462 (1924).

3. Daw, M. S. & Baskes, M. I. Embedded-atom method: derivation and application to impurities, surfaces and other defects in metals. Phys. Rev. B 29, 6443–6453 (1984).



4. Finnis, M. W. & Sinclair, J. E. A simple empirical n-body potential for transition metals. Philos. Mag. A 50, 45–55 (1984).

5. Tersoff, J. Modeling solid-state chemistry: Interatomic potentials for multicomponent systems. Phys. Rev. B 39, 5566–5568 (1989).

6. van Duin, A. C. T., Dasgupta, S., Lorant, F. & Goddard, W. A. Reaxff: A reactive force field for hydrocarbons. J. Phys. Chem. A 105, 9396–9409 (2001).

7. Senftle, T. P. et al. The reaxff reactive force-field: development, applications and future directions. npj Comput. Mater. 2, 1–14 (2016).

8. Bartók, A. P., Kermode, J., Bernstein, N. & Csányi, G. Machine learning a general-purpose interatomic potential for silicon. Phys. Rev. X 8, 041048 (2018).

9. Bartók, A. P., Payne, M. C., Kondor, R. & Csányi, G. Gaussian approximation potentials: the accuracy of quantum mechanics, without the electrons. Phys. Rev. Lett. 104, 136403 (2010).

10. Rupp, M., Tkatchenko, A., Müller, K.-R. & von Lilienfeld, O. A. Fast and accurate modeling of molecular atomization energies with machine learning. Phys. Rev. Lett. 108, 058301 (2012).

11. Vitek, A., Stachon, M., Krömer, P. & Snašel, V. Towards the modeling of atomic and molecular clusters energy by support vector regression. In Proc. 2013 5th International Conference on Intelligent Networking and Collaborative Systems, INCOS '13, USA, 2013 (eds Xhafa, F., Barolli, L. & Chen, X.) (IEEE Computer Society).

12. Ruddigkeit, L., van Deursen, R., Blum, L. C. & Reymond, J.-L. Enumeration of 166 billion organic small molecules in the chemical universe database gdb-17. J. Chem. Inf. Model. 52, 2864–2875 (2012).

13. Ramakrishnan, R., Dral, P. O., Rupp, M. & von Lilienfeld, O. A. Quantum chemistry structures and properties of 134 kilo molecules. Sci. Data 1, 140022 (2014).

14. Smith, J. S., Isayev, O. & Roitberg, A. E. Ani-1: an extensible neural network potential with dft accuracy at force field computational cost. Chem. Sci. 8, 3192–3203 (2017).

15. Devereux, C. et al. Extending the applicability of the ANI deep learning molecular potential to sulfur and halogens. J. Chem. Theory Comput. 16, 4192–4202 (2020). PMID: 32543858.

16. Xie, T. & Grossman, J. C. Crystal graph convolutional neural networks for an accurate and interpretable prediction of material properties. Phys. Rev. Lett. 120, 145301 (2018).

17. Chen, C., Ye, W., Zuo, Y., Zheng, C. & Ong, S. P. Graph networks as a universal machine learning framework for molecules and crystals. Chem. Mater. 31, 3564–3572 (2019).

18. Jain, A. et al. The Materials Project: a materials genome approach to accelerating materials innovation. APL Mater. 1, 011002 (2013).

19. Zitnick, C. L. et al. An introduction to electrocatalyst design using machine learning for renewable energy storage. Preprint at https://doi.org/10.48550/arXiv.2010.09435 (2020).

20. Chanussot, L. et al. Open catalyst 2020 (oc20) dataset and community challenges. ACS Catal. 11, 6059–6072 (2021).

21. Kaplan, J. et al. Scaling laws for neural language models. Preprint at https://doi.org/10.48550/arXiv.2001.08361 (2020).

22. Liu, H., Dai, Z., So, D. R. & Le, Q. V. Pay attention to mlps. Preprint at https://doi.org/10.48550/arXiv.2105.08050 (2021).

23. Van der Ven, A., Aydinol, M. K., Ceder, G., Kresse, G. & Hafner, J. First-principles investigation of phase stability in Lixcoo2. Phys. Rev. B 58, 2975 (1998).

24. Yamada, Y. et al. Hydrate-melt electrolytes for high-energy-density aqueous batteries. Nat. Energy 1, 1–9 (2016).

25. Morgan, D., Van der Ven, A. & Ceder, G. Li conductivity in li x mpo 4 (m= mn, fe, co, ni) olivine materials. Electrochem. Solid State Lett. 7, A30 (2003).

26. He, X., Zhu, Y. & Mo, Y. Origin of fast ion diffusion in super-ionic conductors. Nat. Commun. 8, 1–7 (2017).

27. Jónsson, H., Mills, G. & Jacobsen, K. W. Nudged Elastic Band Method for Finding Minimum Energy Paths of Transitions 385–404 (World Scientific Pub Co Pte Ltd, 1998).

28. Henkelman, G., Uberuaga, B. P. & Jónsson, H. A climbing image nudged elastic band method for finding saddle points and minimum energy paths. J. Chem. Phys. 113, 9901–9904 (2000).

29. Recham, N. et al. A 3.6 v lithium-based fluorosulphate insertion positive electrode for lithium-ion batteries. Nat. Mater. 9, 68–74 (2010).

30. Mueller, T., Hautier, G., Jain, A. & Ceder, G. Evaluation of favorite-structured cathode materials for lithium-ion batteries using high-throughput computing. Chem. Mater. 23, 3854–3862 (2011).

31. Momma, K. & Izumi, F. Vesta 3 for three-dimensional visualization of crystal, volumetric and morphology data. J. Appl. Crystallogr. 44, 1272–1276 (2011).

32. Dudarev, S. L., Botton, G. A., Savrasov, S. Y., Humphreys, C. J. & Sutton, A. P. Electron-energy-loss spectra and the structural stability of nickel oxide: an lsda+ u study. Phys. Rev. B 57, 1505 (1998).

33. Groom, C. R., Bruno, I. J., Lightfoot, M. P. & Ward, S. C. The Cambridge structural database. Acta Crystallogr. Sect. B 72, 171–179 (2016).

34. Fletcher, R. Practical Methods of Optimization, 2nd edn (Wiley, 2000).

35. Paszke, A. et al. Pytorch: an imperative style, high-performance deep learning library. In Advances in Neural Information Processing Systems, Vol. 32 (eds, Wallach, H., Larochelle, H., Beygelzimer, A., D'Alché-Buc, F., Fox, E. & Garnett, R.) (Curran Associates, Inc., 2019).

36. Nakago, K. torch-dftd. https://github.com/pfnet-research/torch-dftd (2021).

37. Dietzel, P. D. C., Johnsen, R. E., Blom, R. & Fjellvåg, H. Structural changes and coordinatively unsaturated metal atoms on dehydration of honeycomb analogous microporous metal-organic frameworks. Chem. - Eur. J. 14, 2389–2397 (2008).

38. Furukawa, H., Cordova, K. E., O'Keeffe, M. & Yaghi, O. M. The chemistry and applications of metal-organic frameworks. Science 341, 1230444 (2013).

39. Chui, S. S.-Y., Lo, S. M.-F., Charmant, J. P. H., Orpen, A. G. & Williams, I. D. A chemically functionalizable nanoporous material $[Cu _ {3}(TMA) _ {2}(H _ {2}O) _ {3}] _ {n}$. Science 283, 1148–1150 (1999).

40. Liu, X., Wang, A., Zhang, T., Su, D.-S. & Mou, C.-Y. Au-Cu alloy nanoparticles supported on silica gel as catalyst for co-oxidation: effects of Au/Cu ratios. Catal. Today 160, 103–108 (2011). Heterogeneous catalysis by metals: New synthetic methods and characterization techniques for high reactivity.

41. Li, W., Wang, A., Liu, X. & Zhang, T. Silica-supported Au-Cu alloy nanoparticles as an efficient catalyst for selective oxidation of alcohols. Appl. Catal. A: Gen. 433–434, 146–151 (2012).

42. Najafishirtari, S. et al. Nanoscale transformations of alumina-supported AuCu ordered phase nanocrystals and their activity in co oxidation. ACS Catal. 5, 2154–2163 (2015).

43. Guisbiers, G. et al. Gold-copper nano-alloy, "tumbaga", in the era of nano: phase diagram and segregation. Nano Lett. 14, 6718–6726 (2014).

44. Mendoza-Cruz, R. et al. Order–disorder phase transitions in Au–Cu nanocubes: from nano-thermodynamics to synthesis. Nanoscale 9, 9267–9274 (2017).

45. Dry, M. E. The fischer-tropsch process: 1950-2000. Catal. Today 71, 227–241 (2002). Fischer-Tropsch synthesis on the eve of the XXI Century.

46. Zijlstra, B. et al. The vital role of step-edge sites for both co-activation and chain growth on cobalt fischer-tropsch catalysts revealed through first-principles-based microkinetic modeling including lateral interactions. ACS Catal. 10, 9376–9400 (2020).

47. Zijlstra, B., Broos, R. J. P., Chen, W., Filot, I. A. W. & Hensen, E. J. M. First-principles based microkinetic modeling of transient kinetics of co-hydrogenation on cobalt catalysts. Catal. Today 342, 131–141 (2020). SI: Syngas Convention 3.

48. Zijlstra, B. et al. Coverage effects in co dissociation on metallic cobalt nanoparticles. ACS Catal. 9, 7365–7372 (2019).

49. Wang, T. et al. Effect of vanadium promotion on activated carbon-supported cobalt catalysts in fischer–tropsch synthesis. Catal. Lett. 107, 47–52 (2006).

50. Shimura, K., Miyazawa, T., Hanaoka, T. & Hirata, S. Fischer–Tropsch synthesis over alumina supported cobalt catalyst: Effect of promoter addition. Appl. Catal. A: Gen. 494, 1–11 (2015).

51. Yao, K., Herr, J. E., Toth, D. W., Mckintyre, R. & Parkhill, J. The tensormol-0.1 model chemistry: a neural network augmented with long-range physics. Chem. Sci. 9, 2261–2269 (2018).

52. Takamoto, S. et al. High-temperature multi-element 2021 (HME21) dataset. figshare https://doi.org/10.6084/m9.figshare.19658538 (2022).

53. Kirkin, S. et al. The open quantum materials database (oqmd): assessing the accuracy of dft formation energies. npj Comput. Mater. 1, 15010 (2015).

54. Draxl, C. & Scheffler, M. Nomad: The fair concept for big-data-driven materials science. MRS Bulletin 43, 676–682 (2018).

55. Choudhary, K. et al. The joint automated repository for various integrated simulations (jarvis) for data-driven materials design. npj Comput. Mater. 6, 173 (2020).

56. Curtarolo, S. et al. Aflow: an automatic framework for high-throughput materials discovery. Comput. Mater. Sci. 58, 218–226 (2012).

57. Nakata, M. & Shimazaki, T. Pubchemqc project: a large-scale first-principles electronic structure database for data-driven chemistry. J. Chem. Inf. Model. 57, 1300–1308 (2017).

58. Chmiela, S. et al. Machine learning of accurate energy-conserving molecular force fields. Sci. Adv. 3, e1603015 (2017).

59. Unke, O. T. & Meuwly, M. Physnet: a neural network for predicting energies, forces, dipole moments and partial charges. J. Chem. Theory Comput. 15, 3678–3693 (2019).

60. Takamoto, S., Izumi, S. & Li, J. Teanet: universal neural network interatomic potential inspired by iterative electronic relaxations. Comput. Mater. Sci. 207, 111280 (2022).

61. Chai, J.-D. & Head-Gordon, M. Long-range corrected hybrid density functionals with damped atom-atom dispersion corrections. Phys. Chem. Chem. Phys. 10, 6615–6620 (2008).



62. Ditchfield, R., Hehre, W. J. & Pople, J. A. Self-consistent molecular-orbital methods. ix. an extended gaussian-type basis for molecular-orbital studies of organic molecules. J. Chem. Phys. 54, 724–728 (1971).

63. Frisch, M. J. et al. Gaussian16 Revision C.01 (Gaussian Inc., Wallingford, CT, 2016).

64. Perdew, J. P., Burke, K. & Ernzerhof, M. Generalized gradient approximation made simple. Phys. Rev. Lett. 77, 3865 (1996).

65. Kresse, G. & Hafner, J. Ab initio molecular dynamics for liquid metals. Phys. Rev. B 47, 558 (1993).

66. Kresse, G. & Hafner, J. Ab initio molecular-dynamics simulation of the liquid-metal-amorphous-semiconductor transition in germanium. Phys. Rev. B 49, 14251 (1994).

67. Kresse, G. & Furthmüller, J. Efficiency of ab-initio total energy calculations for metals and semiconductors using a plane-wave basis set. Comput. Mater. Sci. 6, 15–50 (1996).

68. Kresse, G. & Furthmüller, J. Efficient iterative schemes for ab initio total-energy calculations using a plane-wave basis set. Phys. Rev. B 54, 11169 (1996).

69. Hacene, M. et al. Accelerating vasp electronic structure calculations using graphic processing units. J. Comput. Chem. 33, 2581–2589 (2012).

70. Hutchinson, M. & Widom, M. Vasp on a gpu: application to exact-exchange calculations of the stability of elemental boron. Comput. Phys. Commun. 183, 1422–1426 (2012).

71. Blöchl, P. E. Projector augmented-wave method. Phys. Rev. B 50, 17953 (1994).

72. Kresse, G. & Joubert, D. From ultrasoft pseudopotentials to the projector augmented-wave method. Phys. Rev. B 59, 1758 (1999).

73. Tang, W., Sanville, E. & Henkelman, G. A grid-based bader analysis algorithm without lattice bias. J. Phys.: Condens. Matter 21, 084204 (2009).

74. Sanville, E., Kenny, S. D., Smith, R. & Henkelman, G. Improved grid-based algorithm for bader charge allocation. J. Comput. Chem. 28, 899–908 (2007).

75. Henkelman, G., Arnaldsson, A. & Jónsson, H. A fast and robust algorithm for bader decomposition of charge density. Comput. Mater. Sci. 36, 354–360 (2006).

76. Yu, M. & Trinkle, D. R. Accurate and efficient algorithm for bader charge integration. J. Chem. Phys. 134, 064111 (2011).

77. Wang, L., Maxisch, T. & Ceder, G. Oxidation energies of transition metal oxides within the gga+ u framework. Phys. Rev. B 73, 195107 (2006).

## Author contributions

S.T. developed the PFP model. S.T., C.S., I.K., R.S., and M.O. collected the dataset. D.M. started this project and conducted initial research. K.N. conducted the survey and developed torch-dftd. W.L., I.K., and H.I. benchmarked PFP accuracy. C.S., T.W., and Y.Y. created result cases. S.T., C.S., T.W., and Y.Y. wrote the manuscript. W.L., T.W., R.I., and M.O. elaborated the manuscript. H.I., Y.A., T.O., T.Ish., T.Ku., and H.O. validated PFP in various material fields. T.W., Y.Y., Y.A., T.O., T.Ish., R.S., R.I., M.O., T.Y., T.Ka., and A.H. developed simulation methods using PFP. N.C. took the benchmark. K.N., T.Ku., and H.O. managed the team. T.Ib. supervised this project.

## Competing interests

S.T., C.S., D.M., K.N., W.L., I.K., R.S., R.I., O.M., T.Y., T.Ka., A.H. and N.C. are employees of Preferred Networks, Inc. T.W., Y.Y., H.I., Y.A., T.O., T.Ish, T.Ku., H.O., and T.Ib. are employees of ENEOS Corporation. In addition, Preferred Computational Chemistry, Inc. provides software-as-a-service named Matlantis which is based on the product of this research.

## Additional information

Supplementary information The online version contains supplementary material available at https://doi.org/10.1038/s41467-022-30687-9.

Correspondence and requests for materials should be addressed to So Takamoto or Takeshi Ibuka.

Peer review information Nature Communications thanks Tian Xie, and the other, anonymous, reviewer(s) for their contribution to the peer review of this work. Peer reviewer reports are available.

Reprints and permission information is available at http:// www.nature.com/reprints

Publisher's note Springer Nature remains neutral with regard to jurisdictional claims in published maps and institutional affiliations.

![这是一个灰色背景的版权标志，左侧有一个黑色圆圈，内有白色字母“CC”，右侧是一个黑色圆圈，内有白色人形符号。下方是黑色背景，上面用白色字母写着“BY”。](https://sce-test.oss-cn-shanghai.aliyuncs.com/261127164323541_6821_1f4e2ffd421b98b2734dc375838852d2/imgs/image10-1_textbox_0_fig_0_global_0.jpg) Open Access This article is licensed under a Creative Commons Attribution 4.0 International License, which permits use, sharing, adaptation, distribution and reproduction in any medium or format, as long as you give appropriate credit to the original author(s) and the source, provide a link to the Creative Commons license, and indicate if changes were made. The images or other third party material in this article are included in the article’s Creative Commons license, unless indicated otherwise in a credit line to the material. If material is not included in the article’s Creative Commons license and your intended use is not permitted by statutory regulation or exceeds the permitted use, you will need to obtain permission directly from the copyright holder. To view a copy of this license, visit http://creativecommons.org/licenses/by/4.0/.

© The Author(s) 2022