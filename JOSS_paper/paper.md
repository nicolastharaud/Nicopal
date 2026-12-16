---
title: 'Nicopal: Colour palettes for different types of colour vision deficiency'
tags:
  - Python
  - colour palettes
  - colourblind-friendly
  - accessibility
  - visualisation
authors:
  - name: Nicolas Tharaud
    orcid: 0009-0002-3990-6291
    equal-contrib: true
    affiliation: 1
affiliations:
 - name: Laboratoire des Sciences du Climat et de l’Environnement (LSCE), CEA, CNRS, UVSQ, Université Paris-Saclay, Gif-sur-Yvette, France
   index: 1
date: 16 December 2026
bibliography: paper.bib
---

# Summary

Nicopal is a Python package containing 32 colour palettes – 20 sequentials, 10 diverging and 2 others – designed to improve readability for colour vision deficiency (CVD) people, keeping in mind that there are multiple types of CVD with different level of severity (Figure 1). The package also offers features to visualize, combine, reverse, sample the available colour palettes and use them as a colourmap in publication-level scientific figures.  

![Nicopal colour palettes overview (v1.0.1). The letters associated with each colour palette indicate the types of colour vision deficiency for which the palette is best suited. The terms Protan, Deutan and Tritan refer to the three main types of colour vision deficiency. The Universal category indicates that the palette offers sufficient contrast for people with all types of colour vision deficiency. The Rainbow category indicates that these palettes can be used as alternatives to traditional rainbow colour charts in daily work and for visualisation purposes, but that they are not intended for scientific publications or communication.](https://github.com/nicolastharaud/Nicopal/blob/main/JOSS_figures/Figure1_JOSS.png)  


# Statement of need

The use of colours in academic research is pivotal to visualize data, share results with peers or the general audience. However, the perception of a scientific figure can vary from a person to another due to different chromatic vision. Approximatively 200 million people in the world are affected by a CVD (2 – 8% of the male population, 0.4 – 0.8% of the female population for a red-green CVD) [@machado2009]. Articles with inappropriate CVD-friendly colours – using for instance rainbow or red-green colour palettes – remain common in the scientific literature [@crameri2020; @stoelzle2021]. 
Three types of CVD can be defined: protan, deutan and tritan respectively corresponding to red, green and blue deficiency. Besides, the severity of a CVD (from weak to total) varies from one person to another. Efforts have been made to create “colourblind-friendly” palettes, but CVD levels vary widely and someone with blue issues will not see the same thing as someone with red issues (Figure 2). The Nicopal colour palettes have been designed with a dual purpose in mind: 
-	To make available a majority of colour palettes that are readable by most CVD people.
-	To offer specific colour palettes dedicated to certain types of CVD, so that they can be used for daily work, thereby improving inclusiveness of CVD scientists and general public. Note that the package itself was developed by a protanope person with a moderate to strong red deficiency and weak green deficiency. 

![Comparison of the commonly used Matplotlib `Jet` and `Viridis` colour palettes with the Nicopal `Xenon` colour palette under normal vision and three CVD simulations. `Jet` shows substantial losses of colour discrimination and contrast under all CVD conditions, whereas `Viridis` exhibits reduced contrast in tropical regions under tritan simulation. Nicopal `Xenon` maintains consistent contrast and similar colour perception across all simulations. CVD simulations were generated using the protan, deutan, and tritan functions of the colorspace package [@stauffer2024].](https://github.com/nicolastharaud/Nicopal/blob/main/JOSS_figures/Figure2_JOSS.png)  


# State of the field                                                                                                                  

Numerous perceptually-uniform colour palettes already exists and some of them are “colourblind-friendly”: cmocean [@thyng2016], colorcet [@kovesi2015], ColorBrewer [@brewer2003], Scientific Colour Maps [@crameri2020], CMasher [@vandervelden2020], `cividis` [@nunez2018]. Numerical tools also exist that allows to simulate the different types of CVD and visualise the different metrics of a colour palette like colorspacious [@smith2018], viscm [@smith2023], colorspace [@stauffer2024]; but also, to create accessible colour palettes [@salvi2024].        

The Nicopal colour palettes do not intend to replace these existing colour palettes and tools but aim at complementing the available choice for scientific and general users. Nicopal palettes `Arsenic`, `Boron`, `Caesium`, `Nitrogen`, `Cobalt`, `Iron`, `Silicon` and `Sulfur` are specifically designed for certain types of CVD (Figures 1 and 3) and add to the CET palettes from the colorcet package and the `cividis` palette, which has also been optimised for protanopia and deuteranopia [@kovesi2015; @nunez2018].  

![Colourmap perceptual conservation under CVDs. The first three columns show the commonly used blue - red colour palettes under normal, protanopic and deuteranopic vision, illustrating how colour perception changes under different CVD conditions. The fourth column quantifies the preservation of local perceptual colour differences relative to normal vision, using the CIEDE2000 formula [@luo2001]. The black line shows a perfect conservation. The mean absolute deviation (MAD) from 1 is used to quantify overall conservation, with the lower indicating better preservation of perceptual colour differences. Among the colormaps tested, Nicopal `Sulfur` exhibits the best overall conservation.](https://github.com/nicolastharaud/Nicopal/blob/main/JOSS_figures/Figure3_JOSS.png)  


# Software design 

The Nicopal package is written in Python and only requires the NumPy and Matplolib dependencies in its standard installation, obtained with commands `pip install nicopal` or `conda install -c conda-forge nicopal`. The package can then be imported with the command `import nicopal as ncp`. An optional advanced installation is also available for users who wish to access additional visualisation features. It requires two additional dependencies, Cartopy and SciPy, and can be installed using the command `pip install nicopal“[advanced]”`. This installation provides access to the additional function `ncp.pal_demo_advanced(“name”)`, which extends the standard function `ncp.pal_demo(“name”)` by including two map visualisations using the selected colour palette. These map visualisations are not available in the standard installation. Apart from this additional visualisation function, the two installations offer exactly the same functionality. Each palette is stored as a matrix of 256 colours (or 257 for diverging palettes) in RGB format, as well as 50 colours in HEX format. Palettes can be used in figures using the following function `cmap = ncp.pal(“name”)`. The package also allows to combine and sample colours palettes using respectively `ncp.pal_multiseq(“name1”, “name2”)` and `ncp.pal_sample(“name”, N=x)`. The complete description of functions and how to use them is available on [PyPI](https://pypi.org/project/nicopal/).  

Nicopal sequential colour palettes have been designed respecting criteria of lightness monotonicity, perceptual uniformity and accessibility in black and white described in the @kovesi2015 guidelines for creating colourmap. Diverging colour palettes also respect criteria of lightness monotonicity and perceptual uniformity for each branch following the recommendations of @moreland2009, but also an uncoloured centre. Each colour palette was simulated using the model of @machado2009 to assess its appearance under the three types of CVD and verify that sufficient contrast is maintained in each case (Figure 2). A colour palette can be represented as a trajectory in a three-dimensional colour space, where each colour corresponds to a point and the sequence of colours defines the trajectory. Every palette’s trajectories have been adjusted in the CIELab colorspace [@robertson1977] to avoid angles, and the perceptual distance between each colour has been computed using the CIEDE2000 formula [@luo2001]. Nicopal `Lithium` and `Sodium` colour palettes have been designed to replace the notorious rainbow-like colour palettes for daily work, but are absolutely inappropriate for scientific communication as they do not ensure sufficient colour contrast for observers with any of the three types of CVD, potentially leading to confusion between certain colours [@golebiowska2022].  

The `ncp.pal_badge(“name”)` function assigns an accessibility category for people with a CVD. These categories are hard coded in the palettes.py code. An article on the methodology behind the definition of these badges is currently in preparation. Users are encouraged to give feedbacks that will help improving the current Nicopal colour palettes or design new ones.  


# Research impact statement  

Nicopal colour palettes have already started to be used in scientific publication (Ladant et al., in prep). Nicopal is available on PyPI since 5 March 2026 (https://pypi.org/project/nicopal/). The source code and various format of the colour palettes are available on GitHub (https://github.com/nicolastharaud/Nicopal). The package can also be installed via conda-forge (https://anaconda.org/conda-forge/nicopal/manage).   


# AI usage disclosure

ChatGPT-5.2 was used during the coding and debugging phases of this project. All coding suggestions were verified by the author before being implemented. No AI was used in the writing of this paper.


# Acknowledgements  

I would like to thank Fabio Crameri for his work which has served as a source of inspiration, as well as for his support and invaluable advice in developing this project. I would also like to thank colleagues at the Laboratoire des Sciences du Climat et de l’Environnement who supported me in elaborating and communicating this work. I would also like to acknowledge the support provided by the PhD Track programme at Université Paris-Saclay.  


# References