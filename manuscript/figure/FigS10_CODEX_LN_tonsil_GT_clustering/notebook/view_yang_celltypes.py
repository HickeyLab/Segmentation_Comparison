"""Open one CODEX crop in napari with Yang-corrected (post-annotation) cell types.

Usage (napari-env):
    python notebook/view_yang_celltypes.py "CODEX_LN(4500,2000)"
    python notebook/view_yang_celltypes.py            # lists available crops

Layers:
  - CD68 channel only (SHOW list; each extra layer slows napari noticeably)
  - Boundaries (whole-cell mask outlines)
  - one visible points layer per Yang cell type (same colours as the stacked bar)
  - hover a dot to see its raw Leiden cluster (C<k>) and mask label in the status bar

Labels come from data/processed/Yang_corrections.csv joined on (organ, leiden) to the active
NB04 cell table. Visualization only; nothing is written.
"""

import glob
import sys
from pathlib import Path

import napari
import numpy as np
import pandas as pd
import tifffile
from napari.utils import DirectLabelColormap
from skimage.morphology import skeletonize
from skimage.segmentation import find_boundaries

# same colours as the stacked bar in NB08_FigS10_finalized_figures.ipynb
CELLTYPE_COLORS = {
    "B": "#4E79A7",
    "Mixed B/CD8+ T": "#6BAED6",
    "CD4+ T": "#59A14F",
    "Unresolved B/T": "#B6992D",
    "CD8+ T": "#E15759",
    "Macrophage": "#F28E2B",
    "Mixed B/Macrophage": "#B07AA1",
    "Mixed macrophage/unknown": "#9C755F",
    "Epithelial": "#756BB1",
    "Endothelial": "#499894",
    "Unclassified": "#C9C9C9",
}

ROOT = Path(__file__).resolve().parents[1]
IMAGES_DIR = ROOT / "data" / "raw" / "images"
MASKS_DIR = ROOT / "data" / "processed" / "masks"
CHANNEL_TABLE = ROOT / "data" / "raw" / "codex_channel_table.csv"
CELLS_PATH = ROOT / "data" / "processed" / "NB04" / "cell_annotations.csv"
CORRECTION_PATH = ROOT / "data" / "processed" / "Yang_corrections.csv"

SHOW = ["CD68"]  # every extra napari layer slows the window down; add markers here if needed
EXTRA_COLORS = {"Artifacts": "#000000"}


def load_cells() -> pd.DataFrame:
    cells = pd.read_csv(CELLS_PATH, usecols=["sample_id", "organ", "label", "x", "y", "leiden"])
    corr = pd.read_csv(CORRECTION_PATH)
    cells = cells.merge(corr, on=["organ", "leiden"], how="left", validate="many_to_one")
    if cells["yang_correction"].isna().any():
        bad = cells.loc[cells["yang_correction"].isna(), ["organ", "leiden"]].drop_duplicates()
        raise ValueError(f"cells without a Yang label:\n{bad}")
    return cells


def channel_names(sample_id: str, n: int) -> list[str]:
    ct = pd.read_csv(CHANNEL_TABLE)
    ct = ct[ct["sample_type"] == sample_id.split("(")[0]]
    idx2marker = dict(zip(ct["channel_index"].astype(int), ct["marker"]))
    return [idx2marker.get(i, f"ch{i}") for i in range(n)]


def open_sample(sample_id: str, cells: pd.DataFrame, point_size: int = 6) -> napari.Viewer:
    df = cells[cells["sample_id"] == sample_id]
    if df.empty:
        raise ValueError(f"no cells for {sample_id}")
    is_tnsl = sample_id.startswith("Codex_Tnsl")
    visible = ("CD68",)

    raw = tifffile.imread(glob.glob(str(IMAGES_DIR / (sample_id + "*.tif")))[0])
    raw = raw.reshape(-1, *raw.shape[-2:])
    names = channel_names(sample_id, raw.shape[0])
    masks = np.load(MASKS_DIR / f"{sample_id}_cell_mask.npy").astype(np.int32)

    print(f"{sample_id}: data loaded, opening viewer", flush=True)
    viewer = napari.Viewer(title=f"{sample_id} - Yang-corrected cell types")
    print(f"{sample_id}: viewer open, adding layers", flush=True)
    for i, (img, name) in enumerate(zip(raw, names)):
        if name not in SHOW:
            continue
        lo, hi = float(img.min()), float(np.percentile(img, 99.9))
        viewer.add_image(img, name=f"{i:02d}_{name}", blending="additive",
                         contrast_limits=[lo, max(hi, lo + 1)], visible=name in visible)
        print(f"  + channel {name}", flush=True)

    edge = skeletonize(find_boundaries(masks, mode="outer")).astype(np.uint8)  # 1-px line
    b = viewer.add_labels(edge, name="Boundaries", opacity=1.0)
    b.colormap = DirectLabelColormap(color_dict={0: (0, 0, 0, 0), 1: (1, 1, 0, 1), None: (0, 0, 0, 0)})
    b.editable = False
    print("  + boundaries", flush=True)

    for t in sorted(df["yang_correction"].unique()):
        sub = df[df["yang_correction"] == t]
        color = CELLTYPE_COLORS.get(t) or EXTRA_COLORS.get(t, "#FF00FF")
        viewer.add_points(sub[["y", "x"]].to_numpy(), name=t.replace("/", "-"), size=point_size,
                          face_color=color, border_width=0, visible=True,
                          features=pd.DataFrame({"cluster": "C" + sub["leiden"].astype(str), "label": sub["label"]}))
        print(f"  + type {t}", flush=True)

    print(f"{sample_id}: {len(df)} cells")
    print(df["yang_correction"].value_counts().to_string())
    return viewer


if __name__ == "__main__":
    cells = load_cells()
    if len(sys.argv) < 2:
        print("crops:", *cells["sample_id"].unique(), sep="\n  ")
        sys.exit(0)
    for sid in sys.argv[1:]:
        open_sample(sid, cells)
    napari.run()
