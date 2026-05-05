# Segmentation comparison

This repository is aligned with the manuscript:

**Miao et al., Foundation cell segmentation models performance on live microscopy and spatial-omics data**

The repository includes:
- user-friendly segmentation notebooks organized by imaging modality
- RGB composite generation workflows for models that expect composite inputs
- feature extraction notebooks for downstream quantitative analysis
- manuscript-support notebooks for annotation, preprocessing, and visualization

## Repository Overview

At a high level, the repository is organized into two major components:

1. `Segmentation_notebooks4user/`
   User-facing notebooks for running segmentation models on fluorescence cell culture data, grayscale QPI data, and multiplexed fluorescence data.

2. `manuscript/CODEX_annotation/`
   Manuscript-related notebooks used for annotation preparation, visualization, and feature extraction in the CODEX / multiplexed fluorescence workflow.

## Repository Structure

```text
Segmentation_Comparison/
├── README.md
├── Segmentation_notebooks4user/
│   ├── fluorescence_cell_culture/
│   │   ├── generate_rgb_composite.ipynb
│   │   ├── seg_cellSAM.ipynb
│   │   ├── seg_cellposeSAM.ipynb
│   │   ├── seg_cellpose_cyto3.ipynb
│   │   └── seg_microSAM_apg.ipynb
│   ├── grayscale_QPI/
│   │   ├── seg_qpi_cellposeSAM.ipynb
│   │   ├── seg_qpi_cellpose_cyto3.ipynb
│   │   ├── seg_qpi_cellsam.ipynb
│   │   └── seg_qpi_microSAM_apg.ipynb
│   └── multiplexed_fluorescence/
│       ├── feature_extraction_clean.ipynb
│       ├── generate_RGB_composite_clean.ipynb
│       ├── seg_cellSAM.ipynb
│       ├── seg_cellposeSAM.ipynb
│       ├── seg_cellpose_cyto3.ipynb
│       ├── seg_instanseg.ipynb
│       ├── seg_mesmer.ipynb
│       └── seg_microSAM_apg.ipynb
└── manuscript/
    └── CODEX_annotation/
        ├── feature_extraction.ipynb
        ├── napari_visual.ipynb
        ├── preprocessing_annotation_cellSAM.ipynb
        ├── preprocessing_annotation_cellposeSAM.ipynb
        ├── preprocessing_annotation_cellpose_cyto3.ipynb
        ├── preprocessing_annotation_instanseg.ipynb
        ├── preprocessing_annotation_mesmer.ipynb
        └── preprocessing_annotation_microSAM_apg.ipynb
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

Typical workflow:
1. Generate RGB composites from raw paired fluorescence channels.
2. Choose one segmentation notebook.
3. Run segmentation to generate `.npy` masks.

### 2. `grayscale_QPI/`

This subfolder contains workflows for grayscale quantitative phase imaging (QPI) data.

Included notebooks:
- `seg_qpi_cellposeSAM.ipynb`
  Runs the default Cellpose-SAM model on QPI images.
- `seg_qpi_cellpose_cyto3.ipynb`
  Runs Cellpose `cyto3` on QPI images.
- `seg_qpi_cellsam.ipynb`
  Runs CellSAM on QPI images.
- `seg_qpi_microSAM_apg.ipynb`
  Runs microSAM APG on QPI images.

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
- `feature_extraction_clean.ipynb`
  Extracts per-cell morphology and channel intensity features from multichannel images and segmentation masks.

Typical workflow:
1. Generate RGB composites if the selected model expects RGB input.
2. Run one segmentation notebook to generate `.npy` masks.
3. Run feature extraction if downstream quantification is needed.

## `manuscript/CODEX_annotation/`

This folder contains notebooks used for manuscript support, especially for CODEX annotation, preprocessing, model-specific preparation, and visualization.

Included notebooks:
- `feature_extraction.ipynb`
  Feature extraction workflow used in the manuscript-oriented CODEX annotation pipeline.
- `napari_visual.ipynb`
  Visualization notebook for inspecting data, masks, or annotations in napari.
- `preprocessing_annotation_cellSAM.ipynb`
  Preprocessing notebook for CellSAM annotation workflows.
- `preprocessing_annotation_cellposeSAM.ipynb`
  Preprocessing notebook for Cellpose-SAM annotation workflows.
- `preprocessing_annotation_cellpose_cyto3.ipynb`
  Preprocessing notebook for Cellpose `cyto3` annotation workflows.
- `preprocessing_annotation_instanseg.ipynb`
  Preprocessing notebook for InstanSeg annotation workflows.
- `preprocessing_annotation_mesmer.ipynb`
  Preprocessing notebook for Mesmer annotation workflows.
- `preprocessing_annotation_microSAM_apg.ipynb`
  Preprocessing notebook for microSAM APG annotation workflows.

These notebooks are more manuscript- and analysis-specific than the notebooks in `Segmentation_notebooks4user/`.

## Supported Model Families

The repository includes workflows for several segmentation model families:
- Cellpose-SAM
- Cellpose `cyto3`
- CellSAM
- microSAM APG
- InstanSeg
- Mesmer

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

### For manuscript workflows
1. Use notebooks in `manuscript/CODEX_annotation/` for annotation-specific preprocessing and visualization.
2. Use the corresponding segmentation outputs or feature tables downstream in your analysis pipeline.

## Environment and Dependencies

These notebooks depend on a mix of standard scientific Python packages and model-specific packages.

Common packages used across the repository include:
- `numpy`
- `matplotlib`
- `tifffile`
- `scikit-image`
- `pandas`
- `pathlib`

Model-specific dependencies may include:
- `cellpose`: v4.0.5, v3.1.1.2 
- `cellSAM`: v1.1
- `micro_sam`: v1.7.0
- `instanseg`: v0.1.0
- `spacec`: v0.0.9
- `tensorflow`
- `napari`

Model GitHub Repositories:
- **Mesmer:** https://github.com/yuqiyuqitan/SPACEc
  - See README for installation instructions. Specify "mesmer" when running segmentation
- **Cellpose-cyto3:** https://github.com/MouseLand/cellpose/
  - Released Version 3.1.1
- **CellposeSAM:** https://github.com/yuqiyuqitan/SPACEc
  - Release Version 4.0.7 (Do not mix cellpose versions in one environment, only the latest will be used)
- **CellSAM:** https://github.com/vanvalenlab/cellsam
  - See README file for installation instructions
- **MicroSAM:** https://github.com/computational-cell-analytics/micro-sam
  - See README and documentation for installation instructions
- **InstanSeg:** https://github.com/instanseg/instanseg
  - See README for installation instructions

Some models are most practical with GPU acceleration. GPU acceleration may require newer CUDA installations to optimize for newer released GPUs. Some cases may require nightly builds.

Because installation requirements vary by model family, separate conda environments may be useful when working across all notebooks.

## Citation

If you use this repository in your work, please cite:
- the associated manuscript
- the original papers or repositories for the segmentation models you used
