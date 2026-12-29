<div align="center">
  <p align="center">
    <img src="assets/logo.png" alt="E-BatP logo" width="430" />
  </p>
  <h1>Electrochemical Battery Parameters (E-BatP)</h1>
  <p>Curated by <a href="https://github.com/FrankSuperG">Feng Guo</a> · <a href="#research-collaboration">Research collaboration</a></p>
</div>

<p align="center">
  <a href="https://github.com/FrankSuperG/electrochemical-battery-parameters/releases/latest"><img alt="Latest release" src="https://img.shields.io/github/v/release/FrankSuperG/electrochemical-battery-parameters" /></a>
  <a href="https://doi.org/10.5281/zenodo.25758604"><img alt="DOI 10.5281/zenodo.25758604" src="https://zenodo.org/badge/DOI/10.5281/zenodo.25758604.svg" /></a>
  <a href="https://github.com/FrankSuperG/electrochemical-battery-parameters/actions/workflows/ci.yml"><img alt="Catalog and package checks" src="https://github.com/FrankSuperG/electrochemical-battery-parameters/actions/workflows/ci.yml/badge.svg" /></a>
  <a href="LICENSE"><img alt="Code license MIT" src="https://img.shields.io/badge/code-MIT-blue" /></a>
  <a href="DATA_LICENSES.md"><img alt="Data licenses vary by source" src="https://img.shields.io/badge/data-per--source%20licenses-758d89" /></a>
  <img alt="19 cell or study packages" src="https://img.shields.io/badge/cell%20or%20study%20packages-19-2f855a" />
  <img alt="90 OCP records" src="https://img.shields.io/badge/OCP%20records-90-2b6cb0" />
</p>

**Electrochemical Battery Parameters (E-BatP)** is a searchable library of **lithium-ion battery model parameters** for Doyle–Fuller–Newman (DFN/P2D), single-particle (SPM) and single-particle models with electrolyte dynamics (SPMe). Use it to find electrode open-circuit potential (OCP) curves, diffusion coefficients and kinetic parameters, trace them to their sources and check which full-cell experiments match your model.

**Start with what you know.** [Cell or study](#battery-model-index) · [Electrode material](data/ocp/README.md) · [Test conditions](data/full-cell/README.md) · [Local viewer](#install-and-browse) · [Python examples](#python-and-cli)

## What This Library Provides

Version 0.16.1 covers **19 cell or study packages**. You can browse the tables on GitHub without installing Python. Open a record to check its units, temperature, data source, model assumptions and reuse terms.

| What you need | Coverage | Where to start |
|---|---|---|
| Electrode OCP | 90 records across 13 material labels, including 62 measured pseudo-OCP branches, 7 published tables or fits, 19 expressions and 2 modeled OCPn tables | [Curves by material](data/ocp/README.md) |
| Diffusion | 124 records across 13 packages, including temperature dependence and direction-specific fits | [LG MJ1 diffusion CSV](data/parameters/lg-mj1-dlr-sintef--diffusion.csv) |
| Reaction kinetics | 94 records across 13 packages, including exchange-current relations and grouped inputs | [LG M50 kinetics CSV](data/parameters/lg-m50--kinetics.csv) |
| Other model inputs | 823 records covering geometry, electrodes, thermal properties, transport, operating limits, initial state and thermodynamics | [Parameter files](data/parameters/) |
| Supporting tests | 51 packaged full-cell branch or test files and 357 file or archive locations across 11 external sources | [Full-cell tests](data/full-cell/README.md) · [File locations](data/full-cell/files.csv) |

The **1,041 non-OCP records** include fitted parameters, assumptions, borrowed functions and optional model inputs. Several records can describe one physical property. A package can cover only part of a model. See [coverage and gaps](docs/PARAMETER_AUDIT.md) and [source licenses](DATA_LICENSES.md).

## Choosing Parameters for a Cell

**Which LG cell data can I use together?** Start with the study and cell designation, then check whether the electrodes and test data came from the same specimen. The examples below illustrate why the distinction matters.

| Cell and source | What is available | What to check before use |
|---|---|---|
| [LG M50](data/batteries/lg-m50.md) | Two electrode OCP expressions and three packaged full-cell files | Check the current sign and charge/discharge direction when using the original CSVs. |
| [LG M50, O’Regan](data/batteries/lg-m50-oregan2022.md) | Characterization tables and model inputs with reused OCP expressions | Keep the experimental tables separate from the [model implementation](docs/OREGAN2022.md). |
| [LG M50LT, Hallemans](data/batteries/lg-m50lt-hallemans2025.md) | Grouped SPMe parameters and a drive-cycle record | Grouped values require the study’s equations. [OCP reuse rights remain unresolved](docs/HALLEMANS2025.md). |
| [LG MJ1, DLR–SINTEF](data/batteries/lg-mj1-dlr-sintef.md) | Four pseudo-OCP branches and direction-specific GITT fits | The [source review](docs/LG_MJ1.md) found no matching intact-cell test in the same study. |

For a measured branch, check whether the horizontal axis represents normalized throughput or electrode lithium fraction. Converting between them requires a mapping specific to the electrode. For kinetic inputs, check the rate law, concentration units and reference temperature before comparing values.

## Battery model index

[LFP](#lfp) · [NMC](#nmc) · [NCA](#nca) · [LCO](#lco) · [NCO](#nco) · [All cells](data/batteries/README.md) · [Download guide](docs/DATA_ACCESS.md)

Choose a cell to inspect the study and its limitations. The OCP, diffusion and kinetics columns link directly to the relevant records. For supporting tests, check the matching notes before combining sources.

<!-- DATA_QUICKLINKS_START -->

OCP and parameter links open repository data. Every indexed package has stored OCP, diffusion or kinetics records; full-cell links are supporting references to source descriptions and downloads. **Not extracted** means no reusable native record is curated; it is not a claim that no measurement exists.

Coverage labels below are source-level discovery aids. Read each model page for study, temperature, profile, licence and specimen limits. Half-cell temperature is tracked separately.

[Extraction audit for every battery/study: stored / reuse unresolved / definition unresolved / not located](docs/PARAMETER_AUDIT.md)

Record counts include published assumptions, borrowed functions, activation energies and optional submodel inputs, not a count of independent measurements or solid-electrode coefficients. Read parameter names and origin fields before selecting a model input.

### LFP

| Battery / study | OCP | Diffusion | Kinetics | Full-cell tests | Coverage / matching |
|---|---|---|---|---|---|
| [A123 18650M1A &#124; Jahn2024 LFP/graphite](data/batteries/a123-18650m1a-jahn2024.md) | [2 modeled OCPn](data/cells/a123-18650m1a-jahn2024.md#ocp-curves) | Not extracted | Not extracted | [14 packaged](data/batteries/a123-18650m1a-jahn2024.md#full-cell-tests) | See test conditions / gaps<br>same model same study · [Match / gaps](data/batteries/a123-18650m1a-jahn2024.md#matching-and-gaps) |
| [A123 AMP20M1HD-A &#124; 20 Ah LFP pouch](data/batteries/a123-amp20m1hd-a.md) | Not extracted | [6 records](data/parameters/a123-amp20m1hd-a--diffusion.csv) | [6 records](data/parameters/a123-amp20m1hd-a--kinetics.csv) | [1 packaged](data/batteries/a123-amp20m1hd-a.md#full-cell-tests) | See test conditions / gaps<br>same model same study · [Match / gaps](data/batteries/a123-amp20m1hd-a.md#matching-and-gaps) |
| [HAIDI HDCF18650-1800 &#124; Rehm2025 LFP/graphite](data/batteries/haidi-hdcf18650-1800-rehm2025.md) | [7 pseudo-OCP](data/cells/haidi-hdcf18650-1800-rehm2025.md#ocp-curves) | Not extracted | Not extracted | [1 external source](data/batteries/haidi-hdcf18650-1800-rehm2025.md#full-cell-tests) | multi-T, EIS<br>same model same study · [Match / gaps](data/batteries/haidi-hdcf18650-1800-rehm2025.md#matching-and-gaps) |
| [ISU-UConn &#124; laboratory LFP/graphite CR2032 family](data/batteries/isu-uconn-lfp-graphite-lab.md) | [4 pseudo-OCP](data/cells/isu-uconn-lfp-graphite-lab.md#ocp-curves) | Not extracted | Not extracted | [21 packaged](data/batteries/isu-uconn-lfp-graphite-lab.md#full-cell-tests) | See test conditions / gaps<br>same study cell family · [Match / gaps](data/batteries/isu-uconn-lfp-graphite-lab.md#matching-and-gaps) |
| [LFP 2.3 Ah &#124; Prada2013 implementation &#124; part unresolved](data/batteries/prada2013-lfp-nominal-design.md) | [2 reused expressions](data/cells/prada2013-lfp-nominal-design.md#ocp-curves) | [3 records](data/parameters/prada2013-lfp-nominal-design--diffusion.csv) | [6 records](data/parameters/prada2013-lfp-nominal-design--kinetics.csv) | [Not linked](data/batteries/prada2013-lfp-nominal-design.md#full-cell-tests) | See test conditions / gaps<br>parameter set only · [Match / gaps](data/batteries/prada2013-lfp-nominal-design.md#matching-and-gaps) |
| [Undisclosed LFP/graphite 18650, 2 Ah (BPX)](data/batteries/bpx-lfp-18650-2ah-undisclosed.md) | [2 expressions](data/cells/bpx-lfp-18650-2ah-undisclosed.md#ocp-curves) | [6 records](data/parameters/bpx-lfp-18650-2ah-undisclosed--diffusion.csv) | [4 records](data/parameters/bpx-lfp-18650-2ah-undisclosed--kinetics.csv) | [Not linked](data/batteries/bpx-lfp-18650-2ah-undisclosed.md#full-cell-tests) | See test conditions / gaps<br>unmatched · [Match / gaps](data/batteries/bpx-lfp-18650-2ah-undisclosed.md#matching-and-gaps) |

### NMC

| Battery / study | OCP | Diffusion | Kinetics | Full-cell tests | Coverage / matching |
|---|---|---|---|---|---|
| [CALB generation 3b &#124; NEXTBMS2026](data/batteries/calb-gen3b-nextbms2026.md) | [4 pseudo-OCP](data/cells/calb-gen3b-nextbms2026.md#ocp-curves) | Not extracted | Not extracted | [1 external source](data/batteries/calb-gen3b-nextbms2026.md#full-cell-tests) | multi-T, dynamic, ageing, EIS<br>same model same study · [Match / gaps](data/batteries/calb-gen3b-nextbms2026.md#matching-and-gaps) |
| [LG M50 &#124; 5 Ah NMC811/graphite-SiOx](data/batteries/lg-m50.md) | [2 expressions](data/cells/lg-m50.md#ocp-curves) | [6 records](data/parameters/lg-m50--diffusion.csv) | [7 records](data/parameters/lg-m50--kinetics.csv) | [3 packaged + 1 external source](data/batteries/lg-m50.md#full-cell-tests) | multi-T<br>Cross-study / mixed sources · [Match / gaps](data/batteries/lg-m50.md#matching-and-gaps) |
| [LG M50 &#124; O'Regan2022 characterization and model](data/batteries/lg-m50-oregan2022.md) | [2 reused expressions](data/cells/lg-m50-oregan2022.md#ocp-curves) | [43 records](data/parameters/lg-m50-oregan2022--diffusion.csv) | [14 records](data/parameters/lg-m50-oregan2022--kinetics.csv) | [1 external source](data/batteries/lg-m50-oregan2022.md#full-cell-tests) | multi-T<br>Cross-study / mixed sources · [Match / gaps](data/batteries/lg-m50-oregan2022.md#matching-and-gaps) |
| [LG M50LT &#124; Hallemans2025 grouped SPMe](data/batteries/lg-m50lt-hallemans2025.md) | [Reuse unresolved](data/cells/lg-m50lt-hallemans2025.md#ocp-curves) | [2 records (groups)](data/parameters/lg-m50lt-hallemans2025--diffusion.csv) | [4 records (groups)](data/parameters/lg-m50lt-hallemans2025--kinetics.csv) | [1 packaged + 1 external source](data/batteries/lg-m50lt-hallemans2025.md#full-cell-tests) | dynamic, EIS<br>same model same study · [Match / gaps](data/batteries/lg-m50lt-hallemans2025.md#matching-and-gaps) |
| [LG MJ1 &#124; DLR-SINTEF harvested-electrode characterization](data/batteries/lg-mj1-dlr-sintef.md) | [4 pseudo-OCP](data/cells/lg-mj1-dlr-sintef.md#ocp-curves) | [18 records](data/parameters/lg-mj1-dlr-sintef--diffusion.csv) | [6 records](data/parameters/lg-mj1-dlr-sintef--kinetics.csv) | [1 external source](data/batteries/lg-mj1-dlr-sintef.md#full-cell-tests) | dynamic, ageing<br>Cross-study / mixed sources · [Match / gaps](data/batteries/lg-mj1-dlr-sintef.md#matching-and-gaps) |
| [UMBL Mohtat2020 &#124; 5 Ah NMC/graphite research pouch](data/batteries/mohtat2020-nmc532-pouch.md) | [4 expressions](data/cells/mohtat2020-nmc532-pouch.md#ocp-curves) | [9 records](data/parameters/mohtat2020-nmc532-pouch--diffusion.csv) | [12 records](data/parameters/mohtat2020-nmc532-pouch--kinetics.csv) | [5 packaged](data/batteries/mohtat2020-nmc532-pouch.md#full-cell-tests) | See test conditions / gaps<br>same study cell family · [Match / gaps](data/batteries/mohtat2020-nmc532-pouch.md#matching-and-gaps) |

### NCA

| Battery / study | OCP | Diffusion | Kinetics | Full-cell tests | Coverage / matching |
|---|---|---|---|---|---|
| [Panasonic NCR18650B &#124; HNEI2016](data/batteries/panasonic-ncr18650b-hnei2016.md) | [4 pseudo-OCP](data/cells/panasonic-ncr18650b-hnei2016.md#ocp-curves) | Not extracted | Not extracted | [4 external sources](data/batteries/panasonic-ncr18650b-hnei2016.md#full-cell-tests) | multi-T, dynamic, ageing, EIS<br>Cross-study / mixed sources · [Match / gaps](data/batteries/panasonic-ncr18650b-hnei2016.md#matching-and-gaps) |
| [Molicel P45B &#124; About:Energy2026 BPX](data/batteries/molicel-p45b-aboutenergy2026.md) | [5 tables / fits](data/cells/molicel-p45b-aboutenergy2026.md#ocp-curves) | [7 records](data/parameters/molicel-p45b-aboutenergy2026--diffusion.csv) | [8 records](data/parameters/molicel-p45b-aboutenergy2026--kinetics.csv) | [2 external sources](data/batteries/molicel-p45b-aboutenergy2026.md#full-cell-tests) | multi-T, dynamic, ageing<br>same model same study · [Match / gaps](data/batteries/molicel-p45b-aboutenergy2026.md#matching-and-gaps) |
| [Molicel P45B &#124; TUM Rehm2026 measured half-cells](data/batteries/molicel-p45b-tum-rehm2026.md) | [5 pseudo-OCP](data/cells/molicel-p45b-tum-rehm2026.md#ocp-curves) | Not extracted | Not extracted | [1 external source](data/batteries/molicel-p45b-tum-rehm2026.md#full-cell-tests) | ageing<br>same model same study · [Match / gaps](data/batteries/molicel-p45b-tum-rehm2026.md#matching-and-gaps) |
| [NCA_Kim2011 &#124; NCA/graphite &#124; 0.43 Ah model input](data/batteries/kim2011-nca-nominal-design.md) | [2 expressions](data/cells/kim2011-nca-nominal-design.md#ocp-curves) | [6 records](data/parameters/kim2011-nca-nominal-design--diffusion.csv) | [7 records](data/parameters/kim2011-nca-nominal-design--kinetics.csv) | [Not linked](data/batteries/kim2011-nca-nominal-design.md#full-cell-tests) | See test conditions / gaps<br>unmatched · [Match / gaps](data/batteries/kim2011-nca-nominal-design.md#matching-and-gaps) |

### LCO

| Battery / study | OCP | Diffusion | Kinetics | Full-cell tests | Coverage / matching |
|---|---|---|---|---|---|
| [Enertech &#124; LCO/graphite &#124; 2.28 Ah model input](data/batteries/enertech-lco-pouch-ai2020.md) | [2 tables / fits](data/cells/enertech-lco-pouch-ai2020.md#ocp-curves) | [6 records](data/parameters/enertech-lco-pouch-ai2020--diffusion.csv) | [7 records](data/parameters/enertech-lco-pouch-ai2020--kinetics.csv) | [4 packaged](data/batteries/enertech-lco-pouch-ai2020.md#full-cell-tests) | See test conditions / gaps<br>same study cell family · [Match / gaps](data/batteries/enertech-lco-pouch-ai2020.md#matching-and-gaps) |
| [SLPB78205130H &#124; LCO/graphite &#124; 0.680616 Ah model input](data/batteries/kokam-slpb78205130h-marquis2019.md) | [2 expressions](data/cells/kokam-slpb78205130h-marquis2019.md#ocp-curves) | [6 records](data/parameters/kokam-slpb78205130h-marquis2019--diffusion.csv) | [7 records](data/parameters/kokam-slpb78205130h-marquis2019--kinetics.csv) | [Not linked](data/batteries/kokam-slpb78205130h-marquis2019.md#full-cell-tests) | See test conditions / gaps<br>parameter set only · [Match / gaps](data/batteries/kokam-slpb78205130h-marquis2019.md#matching-and-gaps) |

### NCO

| Battery / study | OCP | Diffusion | Kinetics | Full-cell tests | Coverage / matching |
|---|---|---|---|---|---|
| [Kokam SLPB75106100 &#124; 7.5 Ah NCO/graphite](data/batteries/kokam-slpb75106100-ecker2015.md) | [2 expressions](data/cells/kokam-slpb75106100-ecker2015.md#ocp-curves) | [6 records](data/parameters/kokam-slpb75106100-ecker2015--diffusion.csv) | [6 records](data/parameters/kokam-slpb75106100-ecker2015--kinetics.csv) | [2 packaged](data/batteries/kokam-slpb75106100-ecker2015.md#full-cell-tests) | See test conditions / gaps<br>same model same study · [Match / gaps](data/batteries/kokam-slpb75106100-ecker2015.md#matching-and-gaps) |

Material-only curves without a verified battery model remain in [the OCP material index](data/ocp/README.md); no commercial-cell assignment is inferred.

<!-- DATA_QUICKLINKS_END -->

NCR18650B includes four extracted HNEI half-cell branches and four full-cell sources; [read the extraction notes](docs/NCR18650B.md). P45B includes separate About:Energy BPX fits/parameters and [TUM Rehm2026 measured half-cell branches](data/batteries/molicel-p45b-tum-rehm2026.md). [The TUM rights/definition review](docs/TUM_OCP_RIGHTS.md) admits seven first-party curves only; third-party literature inputs remain excluded.

Missing OCP or tests are marked explicitly. Mohtat has separate author and PyBaMM parameter variants; choose one. Generated formula samples are labeled and are not measurements.

**Get involved:** [Contribute data](templates/README.md) · [Suggest a source](.github/ISSUE_TEMPLATE/source-suggestion.md) · [Research collaboration](#research-collaboration)

<details>
<summary>Detailed material coverage and cell-matching evidence</summary>

## Source reviews

- [Scope and admission criteria](docs/PROJECT_SCOPE.md) · [Storage formats](docs/PARAMETER_STORAGE.md) · [Catalog review](docs/FINAL_REVIEW.md)
- [OCP source search](docs/OCP_FIRST_EXPANSION.md) · [External file review](docs/EXTERNAL_FILE_REVIEW.md) · [Full-cell data and licenses](docs/FULL_CELL_DATASETS.md)
- [ISU–UConn and A123 LFP studies](docs/LFP_STUDIES.md) · [HAIDI harvested electrodes](docs/HAIDI_REHM2025.md) · [P45B source review](docs/TUM_OCP_RIGHTS.md)

## Material coverage

| Material family | Measured branches | Published tables | Expressions | Modeled OCPn | Identity / interpretation |
|---|---:|---:|---:|---:|---|
| LFP | 9 | 0 | 3 | 1 | SINTEF/ISU laboratory and HAIDI harvested electrodes; A123 model; Afshar/BPX expressions |
| Graphite | 16 | 2 | 9 | 1 | Distinct measured, modeled, figure-fitted and borrowed inputs; reference/coordinate labels retained |
| NMC111 | 4 | 0 | 0 | 0 | SINTEF specimens; commercial full-cell identity unresolved |
| NMC532 | 6 | 0 | 2 | 0 | SINTEF electrodes, NEXTBMS harvested CALB and Mohtat pouch remain separate sources |
| NMC811 | 0 | 0 | 2 | 0 | Chen2020 M50 positive OCP and its explicitly reused O'Regan model expression |
| NMC (MJ1 source label) | 2 | 0 | 0 | 0 | DLR-SINTEF MJ1 positive half-cell branches |
| Graphite-SiOx | 2 | 0 | 0 | 0 | DLR-SINTEF MJ1 negative half-cell branches |
| LNMO | 4 | 0 | 0 | 0 | High-voltage spinel specimens; distinct from LMO |
| Silicon | 4 | 3 | 0 | 0 | Si-AQ-1 laboratory specimens plus three P45B fitted silicon branches |
| Silicon–graphite | 12 | 0 | 0 | 0 | SINTEF SiGr-AQ-1/2 and four TUM P45B harvested branches remain separate |
| LCO | 0 | 1 | 1 | 0 | Enertech published table; separate borrowed Marquis/Dualfoil expression |
| NCA | 3 | 1 | 1 | 0 | HNEI NCR18650B and TUM P45B measured branches; About:Energy P45B fit; Kim2011 nominal design |
| NCO | 0 | 0 | 1 | 0 | Ecker/Kokam upstream label; no NMC/NCA composition ratio inferred |

LMO and LTO are deferred until a reusable source and its definitions can be verified; LNMO is not relabeled as LMO. All measured branches retain their own direction and relative-throughput coordinate. Formula domains describe numerical evaluation and do not establish experimental fit validity.

## Coverage and cell matches

Use the [battery model index](data/batteries/README.md) for OCP, diffusion,
kinetics and full-cell links together. The [per-model extraction audit](docs/PARAMETER_AUDIT.md)
shows all 19 native parameter packages, remaining source-only leads and why a component
has not been admitted. Each cell page carries its definitions, provenance,
parameter variants, full-cell association and missing items.

Seven pinned PyBaMM dictionaries now have their complete numeric/analytic inputs
stored. Their values include borrowed laws, circuit/thermal defaults and optional
SEI/plating/mechanics assumptions; record counts are not a count of independent
measurements. O'Regan experimental tables and published model inputs are distinct
variants. The Prada nominal LFP package does not identify an A123 commercial part.
Seven first-party TUM branches are admitted; remaining TUM source gaps and
M50LT third-party OCP permission remain explicit.
These records do not establish an independently validated, drop-in full-cell model.

The strongest LFP association is [Lin et al. (2022)](https://pmc.ncbi.nlm.nih.gov/articles/PMC10938860/) and its [Oxford experiment deposit](https://ora.ox.ac.uk/objects/uuid:5f4abb09-c993-4799-9cb1-980218bde513). Its fitted diffusion time is shared by both electrodes. We expose `D = r²/t_d` using the implementation's **assumed 5 µm radius**, with that condition attached; it is not an independently measured intrinsic LFP diffusivity. The deposited full-discharge trace is retained as associated experimental data.

## Full-cell matching and basic tests

Each cell package now includes an **evidence matrix** for OCP, diffusion, kinetics, full-cell observations and basic charge/discharge tests. Each component has record IDs, source IDs, its own match level and missing items. Test metadata separately records available channels and whether the data are instrument series, published experimental series or figure digitizations. See the [matching ledger and remaining gaps](docs/FULL_CELL_MATCHING.md).

**LG M50** files include CCCV charging and C/10, C/2, 1C and 1.5C CC discharge; preconditioning remains labeled. These measured-current files remain distinct from the new time/voltage-only files. A nominal C-rate never becomes a manufactured measured-current trace.

The [official PyBaMM release notes](https://github.com/pybamm-team/pybamm-data/releases/tag/v1.0.0) establish the experimental attribution and Ecker digitization history. Enertech temperature files contain **temperature rise**, not absolute temperature. Their own timebases are retained in sidecars; no alignment, interpolation or addition of an assumed ambient temperature is performed. Test-file counts do not represent independently identified specimens.

**Mohtat data are now available in the catalog.** The [official open-access page](https://deepblue.lib.umich.edu/data/concern/data_sets/kp78gg60j) was accessible through a normal browser, and all ten original files were downloaded. Earlier HTTP 403 responses described an automated-access failure. The five charging exports contain measured voltage and temperature against capacity, but no exported current or original timestamps. Author/PyBaMM differences and source protocol conflicts are detailed in [the Mohtat audit](docs/MOHTAT2020.md).

</details>

## Install and browse

Use Python 3.10 or later. The example uses Python 3.12.

```bash
git clone https://github.com/FrankSuperG/electrochemical-battery-parameters.git
cd electrochemical-battery-parameters
python3.12 -m venv .venv
source .venv/bin/activate
python -m pip install -e .
ebp validate
ebp serve
```

`ebp validate` checks data schemas, references, coordinates, values and checksums. It does not run an electrochemical model.

The [local viewer guide](docs/VIEWER.md) explains the **Cell explorer** tabs for parameters, OCP, experiments and evidence, plus filtered CSV export and cross-study curve comparison. The header links to GitHub; **About Feng** provides the maintainer introduction and collaboration contacts.

Run `ebp cells` to find stable cell IDs. Open [the local viewer](http://127.0.0.1:8765). Filter and compare OCPs, switch between cell packages, inspect coverage and parameter origins, and download data with metadata. Choose **Offline bundle ZIP** to download a cell's data, metadata, available originals and licenses together. Use the **Variant** filter to distinguish the Mohtat author model from PyBaMM inputs. The viewer uses local assets, without CDNs, analytics or remote fonts. `ebp serve` binds to `127.0.0.1`; `ebp build-site --output site` only writes static files.

Website hosting is optional and separate from access to the GitHub repository. See [local/offline use and hosting choices](docs/HOSTING.md). The viewer runs locally; no public website is deployed.

## Python and CLI

```python
from ebp import Catalog

catalog = Catalog()
curve = catalog.get("bpx-lfp18650-lfp-ocp")
voltage = curve(0.5)                         # V vs Li/Li+
x, voltage = curve.sample(501)              # generated samples, not measurements
curves = catalog.search(material="LFP")
linked_ocp = catalog.search(cell_id="bpx-lfp-18650-2ah-undisclosed")

parameters = catalog.search_parameters(
    cell_id="a123-amp20m1hd-a", category="diffusion"
)
for parameter in parameters:
    print(parameter.value, parameter.record["unit"], parameter.record["conditions"])

tests = catalog.linked_tests("a123-amp20m1hd-a")
rows = catalog.full_cell_data(tests[0]["id"], normalized=True)
```

```bash
ebp search --material LFP
ebp search --cell bpx-lfp-18650-2ah-undisclosed
ebp parameters --cell a123-amp20m1hd-a --category kinetics --json
ebp tests --cell a123-amp20m1hd-a
ebp datasets --cell molicel-p45b-aboutenergy2026 --profile WLTP
ebp datasets --material LFP --test-type cccv
ebp datasets --test-type eis --json
ebp datasets --files --cell lg-m50 --test-type constant_current
ebp datasets --files --material LFP --test-type cccv --json
ebp show a123-amp20-effective-diffusivity-soc50
ebp export bpx-lfp18650-lfp-ocp --output formula.csv --count 2001
```

The LFP query for CCCV tests returns the HAIDI study. Adding `--files` returns `[]` because the catalog identifies CCCV tests at the study level only.

Measured OCP tables support linear interpolation and PCHIP. `.points()` returns native retained points; `.export_csv()` preserves them unless a resampling count is explicit. Formulas use a restricted AST interpreter, without `eval` or arbitrary Python imports. Non-finite inputs and out-of-domain evaluation are rejected; no default extrapolation is allowed.

Original LG M50 CSVs encode current as a magnitude plus `Md=C/D`. Normalized files use **charge-positive current**, temperatures in K and source row/index references. Oxford MAT/ZIP originals stay at checksum-pinned URLs; normalized CSVs retain every time row. Source NaNs become empty fields and are counted in metadata. The 9 Ah temperature column has conflicting source descriptions, so its exact sensor/ROI identity remains unresolved. A model interface that uses discharge-positive current needs an explicit sign conversion.

Temperature-dependent particle diffusion retains both source inputs, even when the selected implementation is independent of stoichiometry:

```python
D = catalog.get_parameter("mohtat2020-positive-diffusivity")
print(D(sto=0.5, T=298.15))   # m²/s; source model function, not a new measurement
silicon = catalog.search(material="silicon", representation="table")
```

## Optional PyBaMM OCP export

```bash
python -m pip install -e '.[pybamm]'
PYBAMM_DISABLE_TELEMETRY=true python examples/pybamm_ocp.py
```

`curve.to_pybamm()` creates a linear `pybamm.Interpolant` with extrapolation disabled. Expressions are sampled for this conversion. Measured branch-throughput curves require an explicit `StoichiometryMapping(theta_start, theta_end, evidence)`: no absolute electrode balancing is inferred. The adapter supplies an OCP component, not a complete cell model.

## Data scope and interpretation

- **Electrode OCP, full-cell pseudo-OCV and loaded terminal voltage remain distinct.** Neither Oxford study's conventional allocation of full-cell OCV establishes measured half-cell OCPs.
- **Electrode lithium fraction, normalized branch throughput and whole-cell SOC remain distinct.** Plots group different coordinate types and directions separately.
- **Kinetic definitions travel with values.** AMP20 volumetric exchange current in A/m³, LG surface exchange-current laws, and BPX rate constants in mol/(m²·s) cannot be substituted directly.
- **Measured, fitted, derived, borrowed and assumed origins remain visible.** Optimizer initial guesses are not imported as fitted results. BPX's estimated thermal properties are labeled.
- **Unknown information stays unknown.** Room temperature does not become 298.15 K; nominal capacity does not create a commercial identity; a study link does not establish the same specimen.
- **Data checks establish catalog consistency.** Schema, source-value and export checks do not establish model-prediction accuracy.

PyBaMM's `Prada2013` file borrows its LFP OCP from Afshar2017 and its graphite OCP from Chen2020. Scientific attribution is recorded per function. BPX electrolyte and entropy sources are disclosed in its header; stored laws retain their original source and temperature conventions.

## Reproduction and layout

```bash
python -m pip install -e '.[dev,pybamm]'
python scripts/seed_v01.py --download   # reconstructs all catalog expansions
ebp validate
PYBAMM_DISABLE_TELEMETRY=true python -m pytest -q
ebp build-site
python -m build
```

Upstream commits, URLs and SHA-256 hashes are pinned; Zenodo originals also retain source MD5 checks where supplied. Working source caches are ignored by Git; the small Mohtat author originals are committed and hash-pinned for reliable offline reconstruction. ORA returns HTTP 403 to GitHub-hosted runners, so CI restores the two retained AMP20 Oxford inputs from an attributed [source-cache release](https://github.com/FrankSuperG/electrochemical-battery-parameters/releases/tag/upstream-lfp-v0.2.0) and verifies the same primary-source SHA-256 pins. Primary URLs remain authoritative. Only the selected observations, transcribed evidence, metadata and source notices are packaged. `requirements-lock-py312.txt` documents one Python 3.12 verification environment, not a universal lock.

```text
src/ebp/data/             Authoritative packaged catalog
  catalog.json           Electrode OCP records and representations
  parameters.json        Scalars and kinetic functions
  cells.json             Identities, coverage and match evidence
  full_cell_tests.json    Packaged-test metadata, channels, processing and links
  external_datasets.json Parameter-linked metadata for external full-cell tests
  matching_audit.json     Component match matrix, open gaps and research leads
  sources.json           Papers, datasets and software roles
  assets.json            Original URLs, versions and checksums
  curves/                Retained OCP points and source coordinates
  full_cell/             Original CSVs / normalized observations
  evidence/              Published-table evidence and byte-identical TXT/CSV sources
  schema/                Structural constraints
src/ebp/web/              English static viewer and companion logo
src/ebp/licenses/         Upstream licenses and dataset notices
scripts/seed_lfp.py       LFP extraction and normalization
scripts/seed_materials.py Multi-material measurements and model functions
scripts/seed_fullcell.py  Ecker/Enertech links, basic tests and missing-item audit
scripts/seed_mohtat.py    Official author MATs, original parameters and crosswalk
scripts/mohtat_assets.json Original-author source URLs and SHA-256 pins
scripts/fullcell_assets.json Pinned parameter and experiment assets
scripts/material_assets.json Pinned multi-material source assets
scripts/lfp_assets.json   Pinned LFP source assets
```

See [data definitions](docs/DATA_MODEL.md), [curation and match decisions](docs/CURATION.md), [roadmap](docs/ROADMAP.md) and [contribution guide](CONTRIBUTING.md).

## Contribute data

Help extend the library with OCP curves, diffusion and kinetic parameters, other electrochemical inputs, and matching full-cell tests. **Partial parameter packages and source suggestions are welcome.** Start with the [data contribution template](templates/data-contribution.md) and [CSV templates](templates/README.md), or use the [short source suggestion template](.github/ISSUE_TEMPLATE/source-suggestion.md) to recommend a paper or dataset. The templates ask for sources, reuse terms, definitions, cell-match evidence and missing items; they do not require an already complete parameter set.

See [CONTRIBUTING.md](CONTRIBUTING.md) for the review and import workflow. Open an issue or pull request on GitHub, or contact the maintainer by email with a contribution or source suggestion.

See the [prepublication review](docs/PREPUBLICATION_REVIEW.md) for the current audit scope and remaining limits, and [candidate data sources](docs/DATA_CANDIDATES.md) for newly reviewed leads. Candidate sources are separate from imported catalog records.

## Acknowledgements

Feng Guo acknowledges support from the Research Foundation – Flanders (FWO) through a Senior Postdoctoral Fellowship (grant number **1252326N**).

## Research Collaboration

**Feng Guo** conducts battery research at VITO and UHasselt in Belgium as an FWO Senior Postdoctoral Fellow. He works on electrochemical models for battery management, with interests in parameter identification, state estimation, fault diagnosis and control. He develops [CPG-SPMT](https://github.com/FrankSuperG/CPG-SPMT) and maintains this parameter library and the [Electrochemical Battery Model Atlas](https://github.com/FrankSuperG/electrochemical-battery-model-atlas).

Collaboration is welcome on parameter curation, source matching, electrochemical testing, data sharing and open-source research tools. To discuss a contribution or research collaboration, contact **[feng.guo@vito.be](mailto:feng.guo@vito.be)**.

[Google Scholar](https://scholar.google.com/citations?user=z2SHUxkAAAAJ&hl=en) · [Academic homepage](https://franksuperg.github.io/feng-guo-academic/) · [GitHub](https://github.com/FrankSuperG)

## Citation

> Guo, F. (2026). *E-BatP — Electrochemical Battery Parameters* (Version 0.16.1) [Computer software]. Zenodo. [10.5281/zenodo.25758604](https://doi.org/10.5281/zenodo.25758604)

Report the cell or study ID, parameter or curve ID, and the variant you used. Cite the original data and model sources alongside the software.

[Citation metadata](CITATION.cff) · [Zenodo metadata](.zenodo.json) · [Change history](CHANGELOG.md)

## Attribution and licenses

Retain upstream notices. The MIT license covers the original software, documentation and logo. Experimental data and imported implementations keep their source licenses. See [DATA_LICENSES.md](DATA_LICENSES.md) and [CITATION.cff](CITATION.cff).

| Source | Role / license |
|---|---|
| [SINTEF / Zenodo v3](https://zenodo.org/records/20086298) | Half-cell measurements · CC BY 4.0 |
| [Afshar et al., 2017](https://arxiv.org/abs/1709.03970v1) | LFP OCP scientific attribution |
| [Chen et al., 2020](https://doi.org/10.1149/1945-7111/ab9050), [full-cell data](https://zenodo.org/records/4032561) | LG M50 parameter attribution / observations · CC BY 4.0 data |
| [PyBaMM v25.4.2](https://github.com/pybamm-team/PyBaMM/tree/v25.4.2/src/pybamm/input/parameters/lithium_ion) | Pinned OCP, diffusion and kinetic implementations · BSD-3-Clause |
| [Marquis et al., 2019](https://doi.org/10.1149/2.0341915jes) | LCO/graphite model context; electrode functions attributed to Dualfoil by upstream |
| [Mohtat et al., 2020](https://doi.org/10.1149/1945-7111/aba5d1) | NMC532/graphite parameter attribution via pinned implementation |
| [Kim et al., 2011](https://doi.org/10.1149/1.3597614) | NCA/graphite nominal-design parameter attribution via pinned implementation |
| [BPX example](https://github.com/FaradayInstitution/BPX/blob/0f591336937c2c57509f20ab23f9908e58f7a757/examples/lfp_18650_cell_BPX.json) | LFP parameter example · MIT |
| [O'Regan et al., 2022](https://doi.org/10.1016/j.electacta.2022.140700), [parameter tables](https://zenodo.org/records/5171874) | LG M50 experimental tables · CC BY 4.0; separate model implementation · BSD-3-Clause; three Cp files quarantined |
| [Lin et al., 2022](https://pmc.ncbi.nlm.nih.gov/articles/PMC10938860/), [data](https://ora.ox.ac.uk/objects/uuid:5f4abb09-c993-4799-9cb1-980218bde513), [code](https://github.com/Battery-Intelligence-Lab/multiscale-coupling/tree/dba3649f2eeb4228d2849e4d4e748c91ed6ad7a4) | AMP20 fitted parameters / observations · CC BY 4.0; code · BSD-2-Clause |
| [Kumtepeli et al., 2026](https://doi.org/10.1016/j.jpowsour.2025.238764), [Oxford data](https://ora.ox.ac.uk/objects/uuid:fe9bad3e-8a72-4e3b-8f01-fec3324b6758) | Historical 9 Ah reference, excluded from the active catalog · CC BY 4.0 data |
| [Ecker I](https://doi.org/10.1149/2.0551509jes), [Ecker II](https://doi.org/10.1149/2.0541509jes), [Richardson2020](https://doi.org/10.1016/j.electacta.2020.135862) | Kokam characterization, validation and fitted/digitized curve lineage |
| [Ai2020](https://doi.org/10.1149/2.0122001JES), [Rieger2016](https://doi.org/10.1149/2.0441608jes) | Enertech parameterization and experimental lineage; borrowing remains explicit |
| [PyBaMM data v1.0.2](https://github.com/pybamm-team/pybamm-data/releases/tag/v1.0.2) | Versioned experimental redistribution and published OCP tables · BSD-3-Clause; separate notice retained |

The README identity is a companion to [Electrochemical Battery Model Atlas](https://github.com/FrankSuperG/electrochemical-battery-model-atlas); its generation brief is recorded in [assets/README.md](assets/README.md).
