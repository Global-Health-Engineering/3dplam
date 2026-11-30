<!-- badges: start -->
[![Licence: CERN-OHL-S v2](https://img.shields.io/badge/hardware-CERN--OHL--S%20v2-873671)](LICENSE-CERN-OHL-S-2.0.md)
[![Licence: CC BY 4.0](https://img.shields.io/badge/docs%20%26%20data-CC%20BY%204.0-457ec1)](LICENSE-CC-BY-4.0.md)
[![DOI: 10.5281/zenodo.22025813](.github/badges/doi.svg)](https://doi.org/10.5281/zenodo.22025813)
[![Deploy site to GitHub Pages](https://github.com/Global-Health-Engineering/3dplam/actions/workflows/deploy-site.yml/badge.svg)](https://github.com/Global-Health-Engineering/3dplam/actions/workflows/deploy-site.yml)
<!-- badges: end -->

<br>
<p align="middle">
<img src="site/public/brand/ETH_GHE_logo.svg" width="480" alt="Global Health Engineering, ETH Zurich">
<br><br>
This work is certified by the Open Source Hardware Association.
<br>
<a href="https://certification.oshwa.org/ch000032.html"><img src="site/public/brand/certification-mark-CH000032-wide.svg" width=300></a>
</p>

# 3DPLAM

- **Moreno Gabriel** [![ORCID](https://info.orcid.org/wp-content/uploads/2019/11/orcid_16x16.png) 0009-0008-8260-2625](https://orcid.org/0009-0008-8260-2625) (ETH Zürich, Global Health Engineering) *design, construction, testing, writing*
- **Jakub Tkaczuk** [![ORCID](https://info.orcid.org/wp-content/uploads/2019/11/orcid_16x16.png) 0000-0001-7997-9423](https://orcid.org/0000-0001-7997-9423) (ETH Zürich, Global Health Engineering) *supervision, page development & maintenance*
- **Caetano Dorea** [![ORCID](https://info.orcid.org/wp-content/uploads/2019/11/orcid_16x16.png) 0000-0001-9367-0668](https://orcid.org/0000-0001-9367-0668) (University of Victoria) *supervision*
- **Elizabeth Tilley** [![ORCID](https://info.orcid.org/wp-content/uploads/2019/11/orcid_16x16.png) 0000-0002-2095-9724](https://orcid.org/0000-0002-2095-9724) (ETH Zürich, Global Health Engineering) *supervision*

**Open-source, 3D-printable membrane-filtration manifold for *Escherichia coli* quantification in drinking water.** The manifold consists of three printed parts (base, funnel and filter support) and tests drinking water with a syringe and a membrane filter. All three parts print without support structures on any FDM printer. 3DPLAM was validated against a Millipore EZ-Fit™ stainless-steel manifold, the reference instrument for the household drinking-water testing used in WHO/UNICEF water-quality surveys. 3DPLAM is an alternative route to the same measurement and does not replace the Millipore EZ-Fit™. The 3DPLAM design is open and can be printed locally at low cost, whereas the reference instrument can only be bought at a comparatively high price.

**The full site, with photos, renders and the print-settings requirement, is available [here](https://global-health-engineering.github.io/3dplam/).**

## At a glance

| Characteristic       | Description                                                                                |
| -------------------- | ------------------------------------------------------------------------------------------ |
| Parts                | Base + funnel + filter support (2 concurrent alternatives), no supports                    |
| Material cost        | ≈ $1.30 per set (ABS)                                                                      |
| Mass                 | ≈ 52 g                                                                                     |
| Print time           | ≈ 100 min                                                                                  |
| Reference instrument | Millipore EZ-Fit™ stainless-steel manifold (≈ $2,460)                                      |
| Validation           | 8 sites × 3 manifolds × 3 replicates = 72 filtrations, 16 printed-vs-reference comparisons |
| Headline result      | **15 of 16** classifications accepted within the 5 % boundary-tolerance rule; **12 of 16** match exactly with no tolerance applied |
| Sustainable route    | Funnel and filter support printable in rPET from recycled bottles                          |

## Quick start

1. Read [`hardware/README.md`](hardware/README.md) for the parts table, envelopes, and the choice between the two filter-support and two funnel variants.
2. A manifold sliced at default settings is porous. The syringe then draws air through the walls instead of pulling water through the membrane, and filtration fails. Import the profile for your printer from [`hardware/print-profiles/`](hardware/print-profiles/) and read [`hardware/print-profiles/README.md`](hardware/print-profiles/README.md) for the any-slicer equivalents.
3. Print `stl/base.stl`, `stl/funnel.stl` and `stl/filter-support-strand-mesh.stl` (the default, validated filter support) as separate jobs.
4. Assemble and operate the manifold following [`docs/assembly.md`](docs/assembly.md) and [`docs/operation.md`](docs/operation.md).

When printing in recycled PET instead of ABS, use the geometry in [`hardware/rpet/`](hardware/rpet/) instead of `hardware/stl/`, and follow [`docs/rpet.md`](docs/rpet.md).

## Repository layout

```
hardware/              CERN-OHL-S v2: the parts to print
├── README.md          Parts table, envelopes, variant choices
├── stl/               Printable meshes (millimetres)
├── step/              Editable B-rep: modify the design here
├── rpet/              Shrinkage-compensated geometry for recycled PET
├── assembly/          Reference assembly (not a printable part)
├── print-profiles/    Slicer settings for a gas-tight print
└── onshape.md         Source CAD in Onshape, copy it and edit your own

docs/                  CC BY 4.0: how to print, build, run and interpret it
├── printing.md        Print settings, orientation, materials matrix
├── assembly.md        Putting the three parts together
├── operation.md       The E. coli filtration protocol
├── validation.md      What was tested and the headline result
├── rpet.md            Bottle-to-filament, with upstream credit
└── design-history.md  Version history predating this repository

data/                  CC BY 4.0: functional and material test data
├── raw/               The test records as handed over, kept unchanged
├── derived/           Tidy CSVs generated from raw/ by tools/tidy_data.py
└── metadata/          Codebook describing every derived CSV
tools/                 Scripts that regenerate every figure and gate CI
paper/                 Figures, graphical abstract and statistics of the journal article
site/                  This repository's GitHub Pages site (Astro)
CITATION.cff           Machine-readable citation metadata
```

## Citation

If you use this hardware, please cite it as shown below. [`CITATION.cff`](CITATION.cff) holds the machine-readable record.

> 3DPLAM, 3D-Printed Lightweight Affordable Manifold for Microbial Water
> Quality Testing. Moreno Gabriel, Jakub Tkaczuk, Caetano Dorea, Elizabeth Tilley.
> ETH Zürich, Global Health Engineering. Version 1.0.1.
> https://doi.org/10.5281/zenodo.22025813

## License

Different parts of this repository are released under different licenses, following standard practice for open-hardware projects:

| Component                                                    | License                                    |
| ------------------------------------------------------------ | ------------------------------------------ |
| Hardware design (CAD, STL, STEP in [`hardware/`](hardware/)) | [CERN-OHL-S v2](LICENSE-CERN-OHL-S-2.0.md) |
| Documentation ([`docs/`](docs/), this README)                | [CC BY 4.0](LICENSE-CC-BY-4.0.md)          |
| Datasets ([`data/`](data/))                                  | [CC BY 4.0](LICENSE-CC-BY-4.0.md)          |
| Site and tooling ([`site/`](site/), [`tools/`](tools/))      | [CC BY 4.0](LICENSE-CC-BY-4.0.md)          |

The rPET route in [`hardware/rpet/`](hardware/rpet/) and [`docs/rpet.md`](docs/rpet.md) rebuilds Petamentor2, an open-source PET-bottle-to-filament machine designed by Ondřej Šraitr (<https://petamentor2.com/>). This repository credits Petamentor2 and does not redistribute its files. To build one, use the upstream project.
