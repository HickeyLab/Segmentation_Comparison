# Segmentation comparison

This repository is aligned with the manuscript:

**Miao et al., Foundation cell segmentation models performance on live microscopy and spatial-omics data**

The repository includes:
- user-friendly segmentation notebooks organized by imaging modality, for running seven segmentation models on your own data
- RGB composite generation workflows for models that expect composite inputs
- feature extraction notebooks for downstream quantitative analysis
- the notebooks used to segment every dataset in the manuscript and to generate its figures and tables

## Repository Overview

The repository has two parts:

1. `Segmentation_notebooks4user/`
   User-facing notebooks for running segmentation models on fluorescence cell culture data, grayscale QPI / phase contrast data, and multiplexed fluorescence data.

2. `manuscript/`
   Notebooks used for the manuscript: segmentation of each dataset, ground truth preparation, CODEX feature extraction and annotation, and one figure notebook per manuscript figure.

## Repository Structure

```text
Segmentation_Comparison/
├── README.md
├── Segmentation_notebooks4user/
│   ├── fluorescence_cell_culture/
│   │   ├── generate_rgb_composite.ipynb
│   │   ├── seg_SAMCell.ipynb
│   │   ├── seg_cellSAM.ipynb
│   │   ├── seg_cellposeSAM.ipynb
│   │   ├── seg_cellpose_cyto3.ipynb
│   │   └── seg_microSAM_apg.ipynb
│   ├── grayscale_QPI/
│   │   ├── seg_qpi_SAMCell.ipynb
│   │   ├── seg_qpi_cellposeSAM.ipynb
│   │   ├── seg_qpi_cellpose_cyto3.ipynb
│   │   ├── seg_qpi_cellsam.ipynb
│   │   └── seg_qpi_microSAM_apg.ipynb
│   └── multiplexed_fluorescence/
│       ├── feature_extraction_clean.ipynb
│       ├── generate_RGB_composite_clean.ipynb
│       ├── seg_SAMCell.ipynb
│       ├── seg_cellSAM.ipynb
│       ├── seg_cellposeSAM.ipynb
│       ├── seg_cellpose_cyto3.ipynb
│       ├── seg_instanseg.ipynb
│       ├── seg_mesmer.ipynb
│       └── seg_microSAM_apg.ipynb
└── manuscript/
    ├── segmentation/              # one folder per dataset, one notebook per model
    │   ├── QPI/ (A549, B16, Vicar)
    │   ├── fluo_culture/
    │   ├── BBBC018_Fluor/
    │   ├── BBBC020_Fluor/
    │   ├── HeLaCytoNuc_Fluor/
    │   ├── CODEX_Aleynick/        # lymph node and tonsil
    │   ├── CODEX/                 # intestine
    │   └── CODEX_lung/
    ├── preprocessing/             # ground truth conversion and Cellpose-SAM fine-tuning
    ├── CODEX_annotation/          # intestine: feature extraction, clustering and annotation
    ├── CODEX_Aleynick_annotation/ # lymph node and tonsil: feature extraction, clustering and annotation
    ├── CODEX_lung/                # lung carcinoma: feature extraction
    └── figure/                    # one notebook per manuscript figure
        ├── Fig2_QPI_A549.ipynb
        ├── Fig3_fluo_A549.ipynb
        ├── Fig4_CODEX_LN_tonsil.ipynb
        ├── Fig5_CODEX_intestine.ipynb
        ├── Fig6_CODEX_intestine_clustering.ipynb
        ├── FigS1_QPI_B16.ipynb
        ├── FigS2_QPI_Vicar.ipynb
        ├── FigS3_fluo_A549_SN.ipynb
        ├── FigS4_BBBC018.ipynb
        ├── FigS5_BBBC020.ipynb
        ├── FigS6_HeLaCytoNuc.ipynb
        ├── FigS7_S8_S9_CODEX_intestine_overlays.ipynb
        ├── FigS8A_S9BC_CODEX_intestine_mixed_clusters.ipynb
        ├── FigS9A_CODEX_intestine_dotplots.ipynb
        ├── FigS10_CODEX_LN_tonsil_GT_clustering/
        └── FigS11_S12_CODEX_lung.ipynb
```

## `Segmentation_notebooks4user/`

This folder contains the main user-facing notebook workflows. These notebooks are intended to be easier to run, easier to modify, and more consistent across model types.

Most notebooks in this folder follow a common pattern:
- a title and short overview
- a setup section that imports packages and defines helper functions
- a configuration section where users edit input/output paths and model settings
- a final run cell that processes the full dataset

### 1. `fluorescence_cell_culture/`

This subfolder contains workflows for fluorescence microscopy datasets where separate nucleus and membrane channels are combined into RGB composites before segmentation.

Included notebooks:
- `generate_rgb_composite.ipynb`
  Generates RGB composite images from paired fluorescence images. The notebook is flexible to filename styles by using editable nucleus and membrane keyword lists.
- `seg_cellposeSAM.ipynb`
  Segments fluorescence RGB composites with the default Cellpose-SAM model.
- `seg_cellpose_cyto3.ipynb`
  Segments fluorescence RGB composites with Cellpose `cyto3`.
- `seg_cellSAM.ipynb`
  Segments fluorescence RGB composites with CellSAM.
- `seg_microSAM_apg.ipynb`
  Segments fluorescence RGB composites with microSAM automatic prompt generation (APG).
- `seg_SAMCell.ipynb`
  Segments one channel of the fluorescence RGB composites (membrane or nucleus) with SAMCell-Generalist.

Typical workflow:
1. Generate RGB composites from raw paired fluorescence channels.
2. Choose one segmentation notebook.
3. Run segmentation to generate `.npy` masks.

### 2. `grayscale_QPI/`

This subfolder contains workflows for grayscale quantitative phase imaging (QPI) and phase contrast data.

Included notebooks:
- `seg_qpi_cellposeSAM.ipynb`
  Runs the default Cellpose-SAM model on QPI images.
- `seg_qpi_cellpose_cyto3.ipynb`
  Runs Cellpose `cyto3` on QPI images.
- `seg_qpi_cellsam.ipynb`
  Runs CellSAM on QPI images.
- `seg_qpi_microSAM_apg.ipynb`
  Runs microSAM APG on QPI images.
- `seg_qpi_SAMCell.ipynb`
  Runs SAMCell-Generalist on QPI images.

Typical workflow:
1. Place QPI `.tif` / `.tiff` images in a single input folder.
2. Open the notebook for the model you want to test.
3. Edit `input_path` and `output_path`.
4. Run the notebook to generate `.npy` masks.

### 3. `multiplexed_fluorescence/`

This subfolder contains workflows for multichannel fluorescence datasets, including CODEX-like or spatial-omics style data.

Included notebooks:
- `generate_RGB_composite_clean.ipynb`
  Builds RGB composites from multichannel images using channel names or marker lists.
- `seg_cellposeSAM.ipynb`
  Segments RGB composites with Cellpose-SAM.
- `seg_cellpose_cyto3.ipynb`
  Segments RGB composites with Cellpose `cyto3`.
- `seg_cellSAM.ipynb`
  Segments RGB composites with CellSAM.
- `seg_microSAM_apg.ipynb`
  Segments RGB composites with microSAM APG.
- `seg_instanseg.ipynb`
  Segments RGB composites with InstanSeg.
- `seg_mesmer.ipynb`
  Runs Mesmer directly on multichannel OME-TIFF-style inputs and saves `.npy` masks.
- `seg_SAMCell.ipynb`
  Segments one channel of the RGB composites (membrane or nucleus) with SAMCell-Generalist.
- `feature_extraction_clean.ipynb`
  Extracts per-cell morphology and channel intensity features from multichannel images and segmentation masks.

Typical workflow:
1. Generate RGB composites if the selected model expects RGB input.
2. Run one segmentation notebook to generate `.npy` masks.
3. Run feature extraction if downstream quantification is needed.

### Notes on SAMCell

SAMCell segments a single grayscale image and was trained on label-free images (LIVECell and the Cellpose cytoplasm dataset). In the manuscript it performed well on phase contrast images but poorly on fluorescence and multiplexed tissue images, so check its masks before using them downstream.

For RGB composites, set `image_channel` to `"membrane"` (red channel, whole-cell segmentation) or `"nucleus"` (blue channel). The membrane setting with CLAHE contrast enhancement was used for the BBBC018, BBBC020, HeLaCytoNuc, lymph node and tonsil, and lung carcinoma images; the nucleus setting without CLAHE was used for the in-house A549 fluorescence and intestine CODEX images.

The notebooks download the SAMCell-Generalist weights (`samcell-generalist.pt`, ~375 MB) on first use if they are not found at `weights_path`.

## `manuscript/`

### `segmentation/`

One folder per dataset, with one notebook per model. These are the notebooks used to produce the masks analysed in the manuscript; model settings are listed in Supplementary Table S5.

| Folder | Dataset |
|---|---|
| `QPI/A549`, `QPI/B16` | In-house phase contrast images of A549 and B16-F10 cells |
| `QPI/Vicar` | Public quantitative phase dataset of five cell lines (Vicar et al.) |
| `fluo_culture` | In-house two-channel fluorescence images of A549 cells |
| `BBBC018_Fluor`, `BBBC020_Fluor`, `HeLaCytoNuc_Fluor` | Public fluorescence datasets |
| `CODEX_Aleynick` | CODEX lymph node and tonsil with human-annotated cell boundaries (Aleynick et al.) |
| `CODEX` | CODEX human intestine (HuBMAP) |
| `CODEX_lung` | CODEX lung carcinoma (tiled whole-slide segmentation and stitching) |

### `preprocessing/`

- `BBBC018_gt_conversion.ipynb`, `BBBC020_gt_conversion.ipynb`: convert the published BBBC018 and BBBC020 outlines into instance masks.
- `QPI_A549_cpsam_finetuning.ipynb`: fine-tuning of Cellpose-SAM on the A549 phase contrast images (4 training, 2 validation, 3 held-out images; Fig. 2I–M).

For the lymph node and tonsil dataset, `figure/Fig4_CODEX_LN_tonsil.ipynb` builds the ground truth by rasterizing the published ImageJ ROI files. It also needs the masks converted from the published PNG images by `CODEX_Aleynick_annotation/CODEX_gt_preparation.ipynb`, which it uses for image dimensions.

### `CODEX_annotation/`, `CODEX_Aleynick_annotation/`, `CODEX_lung/`

Feature extraction, normalization, Leiden clustering and cell type annotation for each segmentation of the intestine (`CODEX_annotation/`), lymph node and tonsil (`CODEX_Aleynick_annotation/`) and lung carcinoma (`CODEX_lung/`) datasets, plus napari notebooks for visual inspection. `CODEX_Aleynick_annotation/CODEX_Aleynick_model_clustering_summary.ipynb` summarizes the clustering of each model's lymph node and tonsil segmentation; it is not used for any figure in the revised manuscript.

### `figure/`

One notebook per manuscript figure. Each notebook reads the saved masks (or feature tables), computes the metrics and statistics, and saves the panels for that figure.

| Figure | Notebook | Dataset |
|---|---|---|
| Fig. 2, Table 1 | `Fig2_QPI_A549.ipynb` | A549 phase contrast, including Cellpose-SAM fine-tuning |
| Fig. 3, Table 2 | `Fig3_fluo_A549.ipynb` | A549 two-channel fluorescence |
| Fig. 4, Table 3 | `Fig4_CODEX_LN_tonsil.ipynb` | CODEX lymph node and tonsil |
| Fig. 5 | `Fig5_CODEX_intestine.ipynb` | CODEX intestine, mask level |
| Fig. 6C–D | `Fig6_CODEX_intestine_clustering.ipynb` | CODEX intestine, cell type composition |
| Fig. 6E | `FigS7_S8_S9_CODEX_intestine_overlays.ipynb` | CODEX intestine, representative epithelial region |
| Supplementary Fig. S1 | `FigS1_QPI_B16.ipynb` | B16-F10 phase contrast |
| Supplementary Fig. S2 | `FigS2_QPI_Vicar.ipynb` | Public quantitative phase dataset |
| Supplementary Fig. S3 | `FigS3_fluo_A549_SN.ipynb` | A549 fluorescence by signal-to-noise ratio (run `Fig3_fluo_A549.ipynb` first) |
| Supplementary Fig. S4 | `FigS4_BBBC018.ipynb` | BBBC018 |
| Supplementary Fig. S5 | `FigS5_BBBC020.ipynb` | BBBC020 |
| Supplementary Fig. S6 | `FigS6_HeLaCytoNuc.ipynb` | HeLaCytoNuc |
| Supplementary Fig. S7 | `FigS7_S8_S9_CODEX_intestine_overlays.ipynb` | CODEX intestine, challenging regions |
| Supplementary Fig. S8A | `FigS8A_S9BC_CODEX_intestine_mixed_clusters.ipynb` | CODEX intestine, mixed clusters |
| Supplementary Fig. S8B–F | `FigS7_S8_S9_CODEX_intestine_overlays.ipynb` | CODEX intestine, epithelial subclustering |
| Supplementary Fig. S9A | `FigS9A_CODEX_intestine_dotplots.ipynb` | CODEX intestine, marker expression by cell type |
| Supplementary Fig. S9B–C | `FigS8A_S9BC_CODEX_intestine_mixed_clusters.ipynb` | CODEX intestine, CD66+ epithelial and plasma clusters |
| Supplementary Fig. S9D–E | `FigS7_S8_S9_CODEX_intestine_overlays.ipynb` | CODEX intestine, representative regions |
| Supplementary Fig. S10 | `FigS10_CODEX_LN_tonsil_GT_clustering/` | CODEX lymph node and tonsil, clustering of human-annotated masks |
| Supplementary Figs. S11, S12 | `FigS11_S12_CODEX_lung.ipynb` | CODEX lung carcinoma |

The three intestine notebooks for Figs. 6E and S7–S9 read the clustered and annotated outputs of `CODEX_annotation/`. Fig. S7B is made by the same cell as Fig. S7C, run on region B004-A-204 (y 3000–4000, x 4000–5000); the note at the top of that cell gives the settings.

`FigS10_CODEX_LN_tonsil_GT_clustering/` contains the full pipeline for Fig. S10: feature extraction from the human-annotated masks (`NB01`), filtering and background correction (`NB02`, `NB02b`), Leiden clustering (`NB03`, parameters in `workflow/clustering_parameters.txt`), cluster annotation and review (`NB04`–`NB07`), and `NB08_FigS10_finalized_figures.ipynb`, which makes the dot plot (S10A) and composition bars (S10B) from the corrected cluster labels in `data/processed/Yang_corrections.csv`. The examples in S10C are napari views of the annotated cells (`view_yang_celltypes.py`). `workflow/workflow.txt` describes each step.

Each figure notebook starts with a `Paths and settings` cell. The notebooks look for the project folder in `$CONFETTI_ROOT` (then the lab server mounts) and expect its `data/` and `output/` sub-folders; set `CONFETTI_ROOT`, or edit the paths in that cell, to point at your copy of the data. Panels and tables are written to a `*_r1_outputs/` folder next to the notebook.

## Supported Model Families

The repository includes workflows for seven segmentation models:
- Cellpose-SAM
- Cellpose `cyto3`
- CellSAM
- microSAM APG
- SAMCell
- InstanSeg (multiplexed fluorescence)
- Mesmer (multiplexed fluorescence)

This design allows users to compare multiple segmentation models on the same imaging dataset with minimal changes to folder structure or output format.

## Inputs and Outputs

### Common inputs
Depending on the notebook, the repository expects one or more of the following:
- `.tif` or `.tiff` images
- OME-TIFF or other multichannel TIFF formats
- RGB composite images
- optional marker lists such as `MarkerList.txt`

### Common outputs
Most segmentation notebooks write:
- `.npy` segmentation masks, one per image

Composite-generation notebooks write:
- RGB TIFF images
- normalized nucleus TIFF images

Feature extraction notebooks write:
- per-image `.csv` files
- merged feature tables across samples

## Recommended Usage

### For routine segmentation runs
1. Go to `Segmentation_notebooks4user/`.
2. Choose the subfolder matching your imaging modality.
3. Pick the segmentation model notebook you want to run.
4. Edit only the configuration cell.
5. Run the notebook top to bottom.

### For model comparison
1. Prepare a common input dataset.
2. Run multiple segmentation notebooks on the same inputs.
3. Save outputs into separate model-specific folders.
4. Compare the resulting masks quantitatively or visually.

### For reproducing the manuscript
1. Download the data (see Data availability).
2. Run the notebooks in `manuscript/segmentation/` for the dataset of interest, or use the segmentation outputs provided with the data.
3. For the CODEX datasets, run feature extraction and annotation in the matching annotation folder.
4. Run the figure notebook in `manuscript/figure/`.

## Data availability

- Human expert-annotated CODEX datasets, segmentation outputs from all models, and raw phase contrast and fluorescence cell culture images: Duke Research Data Repository, https://doi.org/10.7924/R4R505
- CODEX intestine images: HuBMAP portal, https://portal.hubmapconsortium.org
- Public datasets: Vicar et al. quantitative phase dataset (https://doi.org/10.5281/zenodo.5153251), BBBC018 and BBBC020 (https://bbbc.broadinstitute.org), HeLaCytoNuc (https://doi.org/10.14278/rodare.3001), and the CODEX lymph node and tonsil dataset (Synapse, syn27624812)
- The lung carcinoma CODEX images are available upon request from the authors of the original publication.

## Environment and Dependencies

These notebooks depend on a mix of standard scientific Python packages and model-specific packages.

Common packages used across the repository include:
- `numpy`
- `matplotlib`
- `tifffile`
- `scikit-image`
- `pandas`
- `scipy`
- `zarr` (figure notebooks)
- `pathlib`

Model-specific dependencies may include:
- `cellpose`: v4.0.5 (Cellpose-SAM), v3.1.1.2 (`cyto3`)
- `cellSAM`: v1.1
- `micro_sam`: v1.7.0
- `instanseg`: v0.1.0
- `spacec`: v0.0.9 (Mesmer)
- `samcell` (SAMCell-Generalist weights, SAM ViT-B backbone)
- `tensorflow`
- `napari`
- `rapids-singlecell` (Leiden clustering of CODEX data)

Model GitHub Repositories:
- **Mesmer:** https://github.com/yuqiyuqitan/SPACEc
  - See README for installation instructions. Specify "mesmer" when running segmentation
- **Cellpose-cyto3:** https://github.com/MouseLand/cellpose/
  - Released Version 3.1.1
- **Cellpose-SAM:** https://github.com/MouseLand/cellpose/
  - Version 4.0.5 (Do not mix cellpose versions in one environment, only the latest will be used)
- **CellSAM:** https://github.com/vanvalenlab/cellsam
  - See README file for installation instructions
- **MicroSAM:** https://github.com/computational-cell-analytics/micro-sam
  - See README and documentation for installation instructions
- **InstanSeg:** https://github.com/instanseg/instanseg
  - See README for installation instructions
- **SAMCell:** https://github.com/saahilsanganeriya/SAMCell
  - `pip install samcell`; weights from the v1 release (`samcell-generalist.pt`)

Some models are most practical with GPU acceleration. GPU acceleration may require newer CUDA installations to optimize for newer released GPUs. Some cases may require nightly builds.

Because installation requirements vary by model family, separate conda environments may be useful when working across all notebooks.

## Citation

If you use this repository in your work, please cite:
- the associated manuscript
- the original papers or repositories for the segmentation models you used
