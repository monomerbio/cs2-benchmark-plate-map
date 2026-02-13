import streamlit as st
import pandas as pd
import json
import plotly.graph_objects as go
import numpy as np

st.set_page_config(page_title="CS2 Benchmark Plate Map", layout="wide")
st.title("CS2 Benchmark — BENCHMARK_001 Plate Map")

# --- Load data ---
WELL_MAP = {
    "S001": ["H1", "E12", "F3"], "S002": ["A10", "C10", "C3"],
    "S003": ["A2", "F9", "B4"], "S004": ["F1", "F4", "A11"],
    "S005": ["E5", "G3", "E4"], "S006_NM": ["H6", "E2", "D6"],
    "S007": ["F6", "C7", "E8"], "S008": ["G1", "D10", "C9"],
    "S009": ["G9", "F8", "H8"], "S010": ["A9", "D2", "G5"],
    "S011": ["G8", "D12", "D9"], "S012": ["D7", "H11", "E3"],
    "S013": ["G11", "B1", "D1"], "S014": ["B12", "D4", "D5"],
    "S015": ["B7", "G6", "F11"], "S016": ["E9", "A8", "C11"],
    "S017": ["G7", "D11", "A3"], "S018": ["B5", "D3", "F7"],
    "S019": ["B11", "E11", "C1"], "S020": ["A6", "A7", "B10"],
    "S021": ["E1", "F2", "H5"], "S022": ["B8", "G2", "D8"],
    "S023": ["G12", "B9", "A1"], "S024": ["H9", "E10", "H7"],
    "S025": ["E6", "H4", "C2"], "S026": ["F12", "H12", "F5"],
    "S027": ["C6", "C4", "H2"], "S028": ["H10", "A5", "E7"],
    "S029": ["G4", "A12", "F10"], "S030": ["H3", "B2", "B6"],
    "S031": ["C5", "C8", "C12"], "S032": ["A4", "B3", "G10"],
}

COMPOSITIONS = {
    "S001": {"Novel_Bio": 0, "Tryptone": 17, "Yeast_Extract": 13, "Glycerol": 17, "Glucose": 17, "NaCl": 15, "MgSO4": 13, "KCl": 17, "NH4SO4": 12, "K2HPO4": 12, "KH2PO4": 15, "MOPS": 17, "CaCl2": 0, "Trace_Metals": 15},
    "S002": {"Novel_Bio": 0, "Tryptone": 16, "Yeast_Extract": 0, "Glycerol": 0, "Glucose": 21, "NaCl": 21, "MgSO4": 0, "KCl": 15, "NH4SO4": 15, "K2HPO4": 15, "KH2PO4": 15, "MOPS": 21, "CaCl2": 26, "Trace_Metals": 15},
    "S003": {"Novel_Bio": 0, "Tryptone": 32, "Yeast_Extract": 0, "Glycerol": 24, "Glucose": 0, "NaCl": 0, "MgSO4": 32, "KCl": 17, "NH4SO4": 17, "K2HPO4": 17, "KH2PO4": 24, "MOPS": 0, "CaCl2": 17, "Trace_Metals": 0},
    "S004": {"Novel_Bio": 0, "Tryptone": 25, "Yeast_Extract": 25, "Glycerol": 32, "Glucose": 0, "NaCl": 0, "MgSO4": 0, "KCl": 25, "NH4SO4": 0, "K2HPO4": 32, "KH2PO4": 0, "MOPS": 25, "CaCl2": 16, "Trace_Metals": 0},
    "S005": {"Novel_Bio": 0, "Tryptone": 17, "Yeast_Extract": 0, "Glycerol": 24, "Glucose": 23, "NaCl": 0, "MgSO4": 0, "KCl": 30, "NH4SO4": 17, "K2HPO4": 0, "KH2PO4": 0, "MOPS": 23, "CaCl2": 23, "Trace_Metals": 23},
    "S006_NM": {"Novel_Bio": 180, "Tryptone": 0, "Yeast_Extract": 0, "Glycerol": 0, "Glucose": 0, "NaCl": 0, "MgSO4": 0, "KCl": 0, "NH4SO4": 0, "K2HPO4": 0, "KH2PO4": 0, "MOPS": 0, "CaCl2": 0, "Trace_Metals": 0},
    "S007": {"Novel_Bio": 0, "Tryptone": 22, "Yeast_Extract": 21, "Glycerol": 14, "Glucose": 21, "NaCl": 21, "MgSO4": 0, "KCl": 18, "NH4SO4": 0, "K2HPO4": 0, "KH2PO4": 21, "MOPS": 21, "CaCl2": 0, "Trace_Metals": 21},
    "S008": {"Novel_Bio": 0, "Tryptone": 21, "Yeast_Extract": 14, "Glycerol": 13, "Glucose": 0, "NaCl": 21, "MgSO4": 17, "KCl": 17, "NH4SO4": 13, "K2HPO4": 13, "KH2PO4": 13, "MOPS": 0, "CaCl2": 17, "Trace_Metals": 21},
    "S009": {"Novel_Bio": 0, "Tryptone": 15, "Yeast_Extract": 19, "Glycerol": 0, "Glucose": 19, "NaCl": 19, "MgSO4": 19, "KCl": 23, "NH4SO4": 14, "K2HPO4": 0, "KH2PO4": 0, "MOPS": 15, "CaCl2": 23, "Trace_Metals": 14},
    "S010": {"Novel_Bio": 0, "Tryptone": 0, "Yeast_Extract": 13, "Glycerol": 13, "Glucose": 18, "NaCl": 14, "MgSO4": 14, "KCl": 0, "NH4SO4": 22, "K2HPO4": 22, "KH2PO4": 14, "MOPS": 14, "CaCl2": 18, "Trace_Metals": 18},
    "S011": {"Novel_Bio": 0, "Tryptone": 0, "Yeast_Extract": 22, "Glycerol": 14, "Glucose": 14, "NaCl": 14, "MgSO4": 22, "KCl": 22, "NH4SO4": 22, "K2HPO4": 0, "KH2PO4": 14, "MOPS": 14, "CaCl2": 22, "Trace_Metals": 0},
    "S012": {"Novel_Bio": 0, "Tryptone": 15, "Yeast_Extract": 20, "Glycerol": 0, "Glucose": 0, "NaCl": 13, "MgSO4": 16, "KCl": 20, "NH4SO4": 16, "K2HPO4": 20, "KH2PO4": 20, "MOPS": 20, "CaCl2": 20, "Trace_Metals": 0},
    "S013": {"Novel_Bio": 0, "Tryptone": 0, "Yeast_Extract": 25, "Glycerol": 26, "Glucose": 21, "NaCl": 0, "MgSO4": 26, "KCl": 0, "NH4SO4": 21, "K2HPO4": 21, "KH2PO4": 26, "MOPS": 0, "CaCl2": 0, "Trace_Metals": 14},
    "S014": {"Novel_Bio": 0, "Tryptone": 12, "Yeast_Extract": 14, "Glycerol": 14, "Glucose": 14, "NaCl": 12, "MgSO4": 16, "KCl": 14, "NH4SO4": 14, "K2HPO4": 12, "KH2PO4": 16, "MOPS": 14, "CaCl2": 16, "Trace_Metals": 12},
    "S015": {"Novel_Bio": 0, "Tryptone": 14, "Yeast_Extract": 0, "Glycerol": 21, "Glucose": 14, "NaCl": 17, "MgSO4": 14, "KCl": 17, "NH4SO4": 21, "K2HPO4": 17, "KH2PO4": 17, "MOPS": 14, "CaCl2": 14, "Trace_Metals": 0},
    "S016": {"Novel_Bio": 0, "Tryptone": 20, "Yeast_Extract": 0, "Glycerol": 20, "Glucose": 0, "NaCl": 23, "MgSO4": 23, "KCl": 15, "NH4SO4": 0, "K2HPO4": 24, "KH2PO4": 0, "MOPS": 15, "CaCl2": 20, "Trace_Metals": 20},
    "S017": {"Novel_Bio": 0, "Tryptone": 0, "Yeast_Extract": 17, "Glycerol": 17, "Glucose": 17, "NaCl": 16, "MgSO4": 16, "KCl": 16, "NH4SO4": 20, "K2HPO4": 13, "KH2PO4": 0, "MOPS": 16, "CaCl2": 16, "Trace_Metals": 16},
    "S018": {"Novel_Bio": 0, "Tryptone": 0, "Yeast_Extract": 15, "Glycerol": 15, "Glucose": 19, "NaCl": 15, "MgSO4": 15, "KCl": 24, "NH4SO4": 19, "K2HPO4": 15, "KH2PO4": 0, "MOPS": 24, "CaCl2": 0, "Trace_Metals": 19},
    "S019": {"Novel_Bio": 0, "Tryptone": 21, "Yeast_Extract": 0, "Glycerol": 21, "Glucose": 13, "NaCl": 14, "MgSO4": 0, "KCl": 13, "NH4SO4": 13, "K2HPO4": 17, "KH2PO4": 17, "MOPS": 17, "CaCl2": 13, "Trace_Metals": 21},
    "S020": {"Novel_Bio": 0, "Tryptone": 0, "Yeast_Extract": 28, "Glycerol": 28, "Glucose": 0, "NaCl": 28, "MgSO4": 28, "KCl": 16, "NH4SO4": 0, "K2HPO4": 21, "KH2PO4": 16, "MOPS": 0, "CaCl2": 15, "Trace_Metals": 0},
    "S021": {"Novel_Bio": 0, "Tryptone": 19, "Yeast_Extract": 0, "Glycerol": 15, "Glucose": 15, "NaCl": 24, "MgSO4": 15, "KCl": 15, "NH4SO4": 0, "K2HPO4": 19, "KH2PO4": 24, "MOPS": 0, "CaCl2": 19, "Trace_Metals": 15},
    "S022": {"Novel_Bio": 0, "Tryptone": 25, "Yeast_Extract": 0, "Glycerol": 21, "Glucose": 26, "NaCl": 0, "MgSO4": 0, "KCl": 21, "NH4SO4": 14, "K2HPO4": 26, "KH2PO4": 0, "MOPS": 0, "CaCl2": 21, "Trace_Metals": 26},
    "S023": {"Novel_Bio": 0, "Tryptone": 20, "Yeast_Extract": 20, "Glycerol": 0, "Glucose": 24, "NaCl": 24, "MgSO4": 19, "KCl": 0, "NH4SO4": 20, "K2HPO4": 0, "KH2PO4": 19, "MOPS": 19, "CaCl2": 0, "Trace_Metals": 15},
    "S024": {"Novel_Bio": 0, "Tryptone": 25, "Yeast_Extract": 26, "Glycerol": 0, "Glucose": 0, "NaCl": 26, "MgSO4": 26, "KCl": 0, "NH4SO4": 34, "K2HPO4": 0, "KH2PO4": 26, "MOPS": 17, "CaCl2": 0, "Trace_Metals": 0},
    "S025": {"Novel_Bio": 0, "Tryptone": 18, "Yeast_Extract": 13, "Glycerol": 18, "Glucose": 0, "NaCl": 0, "MgSO4": 18, "KCl": 18, "NH4SO4": 16, "K2HPO4": 13, "KH2PO4": 16, "MOPS": 16, "CaCl2": 16, "Trace_Metals": 18},
    "S026": {"Novel_Bio": 0, "Tryptone": 16, "Yeast_Extract": 16, "Glycerol": 0, "Glucose": 19, "NaCl": 13, "MgSO4": 18, "KCl": 0, "NH4SO4": 18, "K2HPO4": 18, "KH2PO4": 18, "MOPS": 13, "CaCl2": 13, "Trace_Metals": 18},
    "S027": {"Novel_Bio": 0, "Tryptone": 0, "Yeast_Extract": 36, "Glycerol": 27, "Glucose": 18, "NaCl": 0, "MgSO4": 0, "KCl": 0, "NH4SO4": 0, "K2HPO4": 0, "KH2PO4": 36, "MOPS": 36, "CaCl2": 0, "Trace_Metals": 27},
    "S028": {"Novel_Bio": 0, "Tryptone": 17, "Yeast_Extract": 17, "Glycerol": 0, "Glucose": 17, "NaCl": 0, "MgSO4": 16, "KCl": 0, "NH4SO4": 0, "K2HPO4": 23, "KH2PO4": 16, "MOPS": 29, "CaCl2": 29, "Trace_Metals": 16},
    "S029": {"Novel_Bio": 0, "Tryptone": 14, "Yeast_Extract": 14, "Glycerol": 17, "Glucose": 14, "NaCl": 17, "MgSO4": 14, "KCl": 0, "NH4SO4": 17, "K2HPO4": 21, "KH2PO4": 17, "MOPS": 0, "CaCl2": 14, "Trace_Metals": 21},
    "S030": {"Novel_Bio": 0, "Tryptone": 21, "Yeast_Extract": 21, "Glycerol": 14, "Glucose": 21, "NaCl": 21, "MgSO4": 14, "KCl": 14, "NH4SO4": 16, "K2HPO4": 0, "KH2PO4": 0, "MOPS": 0, "CaCl2": 21, "Trace_Metals": 17},
    "S031": {"Novel_Bio": 0, "Tryptone": 18, "Yeast_Extract": 23, "Glycerol": 0, "Glucose": 23, "NaCl": 22, "MgSO4": 0, "KCl": 14, "NH4SO4": 22, "K2HPO4": 22, "KH2PO4": 22, "MOPS": 14, "CaCl2": 0, "Trace_Metals": 0},
    "S032": {"Novel_Bio": 0, "Tryptone": 0, "Yeast_Extract": 13, "Glycerol": 13, "Glucose": 20, "NaCl": 16, "MgSO4": 16, "KCl": 16, "NH4SO4": 0, "K2HPO4": 16, "KH2PO4": 13, "MOPS": 19, "CaCl2": 19, "Trace_Metals": 19},
}

REAGENTS = [
    "Novel_Bio", "Tryptone", "Yeast_Extract", "Glycerol", "Glucose",
    "NaCl", "MgSO4", "KCl", "NH4SO4", "K2HPO4", "KH2PO4",
    "MOPS", "CaCl2", "Trace_Metals",
]

ROWS = list("ABCDEFGH")
COLS = list(range(1, 13))

# Build well -> sample lookup
well_to_sample = {}
for sample, wells in WELL_MAP.items():
    for w in wells:
        well_to_sample[w] = sample

# Build plate grid data
plate_data = []
for r in ROWS:
    for c in COLS:
        well = f"{r}{c}"
        sample = well_to_sample.get(well, "")
        plate_data.append({"row": r, "col": c, "well": well, "sample": sample})

plate_df = pd.DataFrame(plate_data)

# --- Sidebar ---
st.sidebar.header("View Mode")
view_mode = st.sidebar.radio("", ["Sample Map", "Reagent Heatmap", "Composition Table"])

if view_mode == "Reagent Heatmap":
    selected_reagent = st.sidebar.selectbox("Reagent", REAGENTS)

# Assign numeric IDs to samples for color coding
sample_ids = sorted(WELL_MAP.keys(), key=lambda s: (not s.endswith("_NM"), s))
sample_to_num = {s: i for i, s in enumerate(sample_ids)}

# --- Sample Map View ---
if view_mode == "Sample Map":
    st.subheader("96-Well Plate — Sample Layout")
    st.caption("Hover over wells for composition details. **S006_NM** = Novel Media control (180 uL).")

    # Build heatmap matrix (rows x cols)
    z = []
    hover_text = []
    for r in ROWS:
        z_row = []
        hover_row = []
        for c in COLS:
            well = f"{r}{c}"
            sample = well_to_sample[well]
            z_row.append(sample_to_num[sample])
            comp = COMPOSITIONS[sample]
            nonzero = {k: v for k, v in comp.items() if v > 0}
            comp_str = "<br>".join(f"  {k}: {v} uL" for k, v in nonzero.items())
            hover_row.append(
                f"<b>{well}</b> — {sample}<br>"
                f"<b>Composition ({sum(comp.values())} uL):</b><br>{comp_str}"
            )
        z.append(z_row)
        hover_text.append(hover_row)

    # Color scale: novel media gets a distinct color
    n_samples = len(sample_ids)
    nm_idx = sample_to_num["S006_NM"]

    # Build a discrete color scale
    import plotly.express as px
    colors = px.colors.qualitative.Alphabet + px.colors.qualitative.Dark24
    color_map = []
    for i in range(n_samples):
        if sample_ids[i] == "S006_NM":
            color_map.append("rgb(255, 50, 50)")
        else:
            color_map.append(colors[i % len(colors)])

    # Normalize for plotly colorscale
    colorscale = []
    for i, clr in enumerate(color_map):
        lo = i / n_samples
        hi = (i + 1) / n_samples
        colorscale.append([lo, clr])
        colorscale.append([hi, clr])

    fig = go.Figure(
        data=go.Heatmap(
            z=z,
            x=[str(c) for c in COLS],
            y=ROWS,
            hovertext=hover_text,
            hoverinfo="text",
            colorscale=colorscale,
            showscale=False,
            xgap=3,
            ygap=3,
        )
    )

    # Add sample ID text annotations
    for i, r in enumerate(ROWS):
        for j, c in enumerate(COLS):
            well = f"{r}{c}"
            sample = well_to_sample[well]
            label = "NM" if sample == "S006_NM" else sample.replace("S0", "").lstrip("0") or "0"
            fig.add_annotation(
                x=str(c), y=r,
                text=f"<b>{label}</b>",
                showarrow=False,
                font=dict(size=11, color="white"),
            )

    fig.update_layout(
        height=450,
        xaxis=dict(title="Column", side="top", dtick=1),
        yaxis=dict(title="Row", autorange="reversed"),
        margin=dict(l=40, r=40, t=60, b=20),
    )
    st.plotly_chart(fig, use_container_width=True)

    # Replicate legend
    st.subheader("Sample Replicates")
    cols_per_row = 4
    sample_list = sorted(WELL_MAP.keys())
    for i in range(0, len(sample_list), cols_per_row):
        row_samples = sample_list[i : i + cols_per_row]
        ui_cols = st.columns(cols_per_row)
        for j, s in enumerate(row_samples):
            wells = WELL_MAP[s]
            marker = " (Novel Media)" if s == "S006_NM" else ""
            ui_cols[j].markdown(f"**{s}**{marker}: `{', '.join(wells)}`")

# --- Reagent Heatmap View ---
elif view_mode == "Reagent Heatmap":
    st.subheader(f"Reagent Heatmap — {selected_reagent} (uL)")

    z = []
    hover_text = []
    for r in ROWS:
        z_row = []
        hover_row = []
        for c in COLS:
            well = f"{r}{c}"
            sample = well_to_sample[well]
            vol = COMPOSITIONS[sample][selected_reagent]
            z_row.append(vol)
            hover_row.append(f"<b>{well}</b> — {sample}<br>{selected_reagent}: {vol} uL")
        z.append(z_row)
        hover_text.append(hover_row)

    fig = go.Figure(
        data=go.Heatmap(
            z=z,
            x=[str(c) for c in COLS],
            y=ROWS,
            hovertext=hover_text,
            hoverinfo="text",
            colorscale="YlOrRd",
            colorbar=dict(title="uL"),
            xgap=3,
            ygap=3,
        )
    )

    # Volume annotations
    for i, r in enumerate(ROWS):
        for j, c in enumerate(COLS):
            well = f"{r}{c}"
            sample = well_to_sample[well]
            vol = COMPOSITIONS[sample][selected_reagent]
            fig.add_annotation(
                x=str(c), y=r,
                text=str(vol) if vol > 0 else "",
                showarrow=False,
                font=dict(size=10, color="black" if vol < 25 else "white"),
            )

    fig.update_layout(
        height=450,
        xaxis=dict(title="Column", side="top", dtick=1),
        yaxis=dict(title="Row", autorange="reversed"),
        margin=dict(l=40, r=40, t=60, b=20),
    )
    st.plotly_chart(fig, use_container_width=True)

    # Stats
    all_vols = [COMPOSITIONS[well_to_sample[f"{r}{c}"]][selected_reagent] for r in ROWS for c in COLS]
    nonzero = [v for v in all_vols if v > 0]
    c1, c2, c3, c4 = st.columns(4)
    c1.metric("Wells with reagent", len(nonzero))
    c2.metric("Min (uL)", min(nonzero) if nonzero else 0)
    c3.metric("Max (uL)", max(nonzero) if nonzero else 0)
    c4.metric("Mean (uL)", f"{np.mean(nonzero):.1f}" if nonzero else "0")

# --- Composition Table View ---
elif view_mode == "Composition Table":
    st.subheader("Full Composition Table")

    highlight_sample = st.selectbox(
        "Highlight sample (shows replicate wells)",
        ["All"] + sorted(WELL_MAP.keys()),
    )

    rows = []
    for sample in sorted(COMPOSITIONS.keys()):
        comp = COMPOSITIONS[sample]
        wells = ", ".join(WELL_MAP[sample])
        row = {"Sample": sample, "Wells": wells, **comp, "Total": sum(comp.values())}
        rows.append(row)

    df = pd.DataFrame(rows)

    if highlight_sample != "All":
        def highlight_row(row):
            if row["Sample"] == highlight_sample:
                return ["background-color: #fff3cd"] * len(row)
            return [""] * len(row)
        styled = df.style.apply(highlight_row, axis=1)
        st.dataframe(styled, use_container_width=True, height=600)

        # Show detail card
        comp = COMPOSITIONS[highlight_sample]
        wells = WELL_MAP[highlight_sample]
        st.markdown(f"### {highlight_sample}")
        st.markdown(f"**Wells:** {', '.join(wells)}")
        nonzero = {k: v for k, v in comp.items() if v > 0}
        zero = [k for k, v in comp.items() if v == 0]

        det_cols = st.columns(2)
        with det_cols[0]:
            st.markdown("**Present reagents:**")
            for k, v in nonzero.items():
                pct = v / 180 * 100
                st.markdown(f"- {k}: **{v} uL** ({pct:.0f}%)")
        with det_cols[1]:
            st.markdown("**Absent reagents:**")
            for k in zero:
                st.markdown(f"- ~~{k}~~")
    else:
        st.dataframe(df, use_container_width=True, height=600)

    # Download
    csv = df.to_csv(index=False)
    st.download_button("Download CSV", csv, "benchmark_001_compositions.csv", "text/csv")
