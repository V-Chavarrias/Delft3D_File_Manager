# Delft3D File Manager

[![Tests](https://github.com/V-Chavarrias/Delft3D_File_Manager/actions/workflows/test.yml/badge.svg?branch=main)](https://github.com/V-Chavarrias/Delft3D_File_Manager/actions/workflows/test.yml)
[![Coverage](https://codecov.io/gh/V-Chavarrias/Delft3D_File_Manager/branch/main/graph/badge.svg)](https://codecov.io/gh/V-Chavarrias/Delft3D_File_Manager)
[![Release build](https://github.com/V-Chavarrias/Delft3D_File_Manager/actions/workflows/build.yml/badge.svg)](https://github.com/V-Chavarrias/Delft3D_File_Manager/actions/workflows/build.yml)
[![Latest release](https://img.shields.io/github/v/release/V-Chavarrias/Delft3D_File_Manager)](https://github.com/V-Chavarrias/Delft3D_File_Manager/releases)
[![CI Python](https://img.shields.io/badge/CI%20Python-3.10%20%7C%203.11%20%7C%203.12-blue)](https://github.com/V-Chavarrias/Delft3D_File_Manager/actions/workflows/test.yml)
[![QGIS](https://img.shields.io/badge/QGIS-3.40%2B%20%7C%204.x-589632)](https://qgis.org/)

An integrated QGIS workspace for importing, inspecting, analyzing, and exporting Delft3D FM models, meshes, forcing data, cross-sections, and simulation results.

## About

Delft3D File Manager brings common Delft3D FM pre-processing, inspection, and post-processing tasks into QGIS. It connects text-based model inputs, UGRID NetCDF meshes, FM results, and QGIS vector or raster layers in one workflow, so model data can be checked spatially before it is edited, analyzed, or exported.

The plugin is intended for Delft3D FM modelers and GIS users who need to move between model files and map-based analysis. It supports complete simulation imports, mesh and partition inspection, cross-section and boundary-condition viewing, 1D and 2D result exploration, derived mesh calculations, bed-level interpolation, and creation of Delft3D-ready network and roughness-related inputs. Imported data is added to the current QGIS project as native mesh, vector, or table layers where possible, while derived outputs are written to documented NetCDF or ASCII side-cars.

It supports QGIS 3.40 and newer QGIS 3 releases, as well as QGIS 4.x. The CI workflow is configured to test QGIS 3.40.15 and QGIS 4.0.3. QGIS 4.0.3 has also been smoke-tested locally. The plugin is designed to keep original model files unchanged unless an explicit in-place write operation is selected.

## Compatibility
- QGIS 3.40 and newer QGIS 3 releases, and QGIS 4.x.
- The QGIS CI workflow runs runtime integration and packaged-plugin lifecycle checks against QGIS 3.40.15 and QGIS 4.0.3 using pinned container images. QGIS 4.0.3 runtime and packaged-plugin smoke tests have passed locally.

## Features
- Installs the required Python dependencies from the plugin menu.
- Imports fixed-weir, polyline, bridge, point-cloud, XYZ, ShorelineS, cross-section, and Delft3D FM input files.
- Imports complete Delft3D FM simulations from `dimr_config.xml` and follows linked model input files.
- Imports Delft3D FM model-definition files (`.mdu`) and loads linked meshes, forcing, cross-sections, structures, 1D fields, and roughness data.
- Imports external-forcing link files (`.ext`) as spatial boundary/lateral features and boundary-condition forcing files (`.bc`) as timeseries records linked to those features.
- Imports Delft3D `.ini` files for structures, ini fields, 1D fields, and roughness, resolving spatial records against mesh branch geometry when available.
- Imports classic Delft3D FM restart NetCDF files as grouped flow-element-center and flow-link point layers, including partitioned restart output with selectable all-partition or selected-partition loading.
- Loads UGRID mesh NetCDF files with a native 2D mesh layer plus mesh1d branches, nodes, and network geometry layers.
- Plots M2D NetCDF cell-value arrays on the active 2D mesh when the global `description` is `gdm_write_M2D_netcdf; v1.0`.
- Detects NetCDF variables with dimensions beyond time and mesh space that are not handled by the regular loader, and offers those variables plus cumulative bed-level change for side-car flattening. Substrate patch data is read from the source MAP output on demand.
- Writes flattened NetCDF side-cars and loads the original and flattened datasets as separate layers, with flattened layers tagged as `morpho`.
- Imports partitioned mesh outputs with owner-masked or original ghost-cell rendering modes and synchronized layer groups.
- Opens a shared profile chart for cross-section profiles and boundary-condition timeseries, including double-click and selection-driven workflows.
- Visualizes HIS station and cross-section timeseries in a dedicated explorer with variable selection and New Plot/Add To Plot modes.
- Visualizes time-dependent mesh1d node and edge results in point and shortest-path track modes, including derived Froude values.
- Draws scalar dataset slices across 2D mesh edges for imported mesh results and plots point time series from temporal node/face datasets.
- Plots variables of very large (partitioned) MAP and classic restart files by reading only the selected variable, time, and index, with previous/next stepping and MAP-derived Froude, velocity magnitude, bed level change, and streamfunction; replaces the previous viewer layers when a new file is loaded; extracts all-time point series at selected map locations.
- Computes a time-dependent node streamfunction from `q1` discharge.
- Computes a time-dependent face Froude number from 2D flow depth and velocity.
- Creates a difference mesh from all compatible matching datasets in two selected same-grid mesh layers.
- Checks properties for the active 2D mesh and creates quality, connectivity, center, and dual-link layers.
- Exports line, bridge point, fixed-weir point, and generic point layers with the main `Export` action; generic points (including observation stations) are written to ASCII `.xyn` files.
- Writes bed level data into UGRID mesh NetCDF files using NetCDF, raster, or vector point sources.
- Creates trachytope point layers from UGRID mesh edge coordinates, updates values inside polygons, and exports `.arl` files.
- Creates bridge and fixed-weir point layers from polyline vertices with editable default attributes.
- Creates 1D network UGRID NetCDF files from branch polylines with optional snapped special points, diagnostics, and logs.
- Creates a temporary polyline routed along the active mesh's cell edges.

## Menu Structure

The plugin menu contains these actions in order. The links point to the corresponding sections below.

1. [Install Python Dependencies](#install-python-dependencies)
2. [Open Guide](#menu-structure)
3. [Viewer](#viewer)
	- [Cross-Section](#cross-section-and-boundary-conditions-viewer)
	- [HIS Time Series](#his-time-series-explorer)
	- [1D MAP](#1d-map)
	- [2D Slice](#2d-slice)
	- [Large MAP Viewer](#large-map-viewer)
	- [Boundary Conditions](#cross-section-and-boundary-conditions-viewer)
4. [Compute 2D Variables](#compute-2d-variables)
	- [Froude Number](#froude-number)
	- [Streamfunction](#streamfunction)
	- [Mesh Properties](#mesh-properties)
	- [Mesh Difference](#mesh-difference)
5. [Import](#file-import)
6. [Export](#export)
7. [Write Bed Level to Mesh](#bed-level-to-mesh)
8. [Create Trachytopes from Mesh](#trachytopes-from-mesh)
9. [Create Bridge Points from Polyline](#create-bridge-points-from-polyline)
10. [Create Fixed-Weir Points from Polyline](#fixed-weir-points-from-polyline)
11. [Create 1D Network](#create-1d-network)
12. [Create Polyline from Mesh](#create-polyline-from-mesh)
13. [Set Trachytopes in Polygons](#set-trachytopes-in-polygons)
14. [Export Trachytopes (.arl)](#export-trachytopes-arl)

The **Open Guide** action displays this README in a Qt window. The build packages a copy of this file with the plugin so the guide is available offline.

The actions outside the two submenus remain top-level actions. In version 11.0.0, point-cloud export is part of **Export**; the separate **Export Point Cloud (.xyn)** menu action has been removed.

## Create Polyline from Mesh

Use **Create Polyline from Mesh** with the intended 2D mesh layer active. Only that layer's native mesh topology is used; partition siblings are never joined. A valid mesh CRS and readable native face topology are required.

Workflow:
1. Start **Create Polyline from Mesh**. The map tool builds the active mesh's edge graph and snapping index once for the capture.
2. Left-click to select the nearest mesh corner, then click further corners. Each click snaps in displayed canvas coordinates and appends the shortest physical-distance route along cell edges, including every intermediate mesh corner.
   After the first click, moving the mouse shows the proposed route in yellow; clicked routes remain blue. Left-click to accept the proposed endpoint.
3. Right-click to finish and create one temporary line feature in the mesh CRS. Use the existing **Export** action to save it to a supported line format.

Controls and behavior:
- Backspace removes the complete route added by the last accepted click; undoing the first click clears the start.
- Esc cancels without creating a layer. Changing map tools, removing the source mesh, or unloading the plugin also cancels and cleans up the draft.
- Clicking the current endpoint does nothing. An unreachable corner produces a warning and leaves the current route and undo history unchanged.
- The hover preview never changes the saved route or undo history; right-click saves only clicked segments. Hovering an unreachable corner clears the preview and warns once until the hovered corner changes.
- Preview routes are recalculated only when the snapped corner or clicked endpoint changes. Long routes on very large meshes can still take time to calculate.
- Snapping uses Euclidean distance in the canvas CRS (the displayed map coordinate space), with ties resolved by the lowest source mesh node ID. There is no snap-radius limit.
- Edge routing uses metre-based ellipsoidal lengths, measured with the mesh CRS's declared ellipsoid; if that CRS declares none, the QGIS project ellipsoid is used. If neither is available, capture does not start. QGIS supplies ellipsoidal measurements in metres directly; project display units do not affect routing.
- The output layer is temporary and contains one feature. All intermediate cell-edge vertices are retained for export.

## Install Python Dependencies

The plugin can install its required Python packages from **Delft3D File Manager -> Install Python Dependencies**. The allowlisted packages are `netCDF4`, `pyproj`, `scipy`, and `defusedxml`.

Restart QGIS after installation. `defusedxml` is required for `dimr_config.xml` imports; the other packages support NetCDF, projection, interpolation, and mesh workflows.

## Viewer

The Viewer actions are documented here:

- [Cross-Section and Boundary Conditions](#cross-section-and-boundary-conditions-viewer)
- [HIS Time Series](#his-time-series-explorer)
- [1D MAP](#1d-map)
- [2D Slice](#2d-slice)
- [Large MAP Viewer](#large-map-viewer)

### Cross-section and Boundary Conditions Viewer

The **Viewer -> Cross-Section** and **Viewer -> Boundary Conditions** actions open the same profile window, which supports:
- Delft3D FM cross-section profile previews
- Delft3D FM boundary-condition timeseries previews, with the horizontal axis shown as dates when the `.bc` time unit is `<unit> since <datetime>`
- Matplotlib navigation toolbar above the chart for zooming and panning

### HIS Time Series Explorer

Use **Viewer -> HIS Time Series**.

Workflow:
1. Select source and scope in the HIS window.
2. Select variable from dropdown.
3. For station/cross-section scope, select one or more features in the active HIS layer.
4. Choose `New Plot` or `Add To Plot`.

Notes:
- No right-click is required; plotting is selection-driven.
- Global variables can be plotted without map selection.
- Multiple selected features are plotted together for quick comparison.
- Opening the viewer or choosing `Refresh Selection` recovers HIS sources from observation layers already in the project, including after a plugin restart. The referenced HIS files must remain accessible.

### 1D MAP

Use **Viewer -> 1D MAP** with an imported mesh layer active. The active mesh must have a readable NetCDF source containing mesh1d topology, a `time` coordinate, and time-dependent variables located at either `mesh1d_nodes` or `mesh1d_edges`.

Workflow:
1. Open the visualizer and click `Point` or `Track`.
2. Click one map location for Point mode, or two mesh1d nodes for Track mode. Track selection follows the shortest path through the mesh graph, including junctions.
3. Select a node or edge variable. Point mode resolves the nearest node or edge according to that variable's location. The variable list can include a derived Froude number when compatible flow-depth and velocity variables are present at the same mesh location.
4. Select `All times`, one of the sampled available times, or enter one-based inclusive time indices such as `1:10,20:25`.
5. Track mode supports distance-line plots and distance-time heatmaps. Point mode plots time on the x-axis and the selected result on the y-axis.
6. `New Plot` replaces the current figure. `Add To Plot` overlays compatible plots; use New Plot when switching between line and heatmap views.

### 2D Slice

The **Viewer -> 2D Slice** action provides a Crayfish-like scalar profile for imported 2D mesh results:

Point time series are available alongside spatial line profiles:
1. Click **Draw Point Time Series**, then click once on the map to sample the active scalar dataset through all available times.
2. To sample existing features, select one or more point features and click **Add Selected Point Time Series**. Point-layer coordinates are transformed to the map CRS before sampling.
3. Values use the nearest mesh node or face sample for the dataset location. The time series replaces spatial line curves in the chart so chainage and time axes are not mixed; click **Clear Slices** to clear either plot.

The point-series actions require a time-dependent scalar node or face dataset. A static or edge dataset produces a clear status message instead of a time series.

For morphodynamic outputs with sediment fractions, **2D Slice** reads
`mesh2d_lyrfrac`, `mesh2d_thlyr`, `mesh2d_mor_bl`, and `sedfrac_name` directly
from the original MAP output when creating a substrate patch. This also works
when the active mesh is a flattened or owner-filtered sidecar; the raw
substrate arrays are not duplicated in the sidecar solely for patch capture.
Selecting `mesh2d_lyrfrac` or `mesh2d_thlyr` themselves still expands them into
per-layer (and per-fraction) mesh datasets that can be viewed in QGIS. In
**2D Slice**, the dropdown defaults to **Dataset slice**. Choosing
**Arithmetic mean grain size**, **Geometric mean grain size**, or one of the
available sediment fractions draws a substrate patch immediately along the
last drawn or selected line; if there is no line yet, draw one on the map.
While a substrate entry is selected, **Draw Dataset Slice** and
**Add Selected Line Slices** draw substrate patches instead of dataset
curves. A patch shows one line; with several selected lines, the first is used.
Volume fraction patches do not require a
sediment table; the grain-size modes use the first loaded `.sed` table or a
compatible sediment table already present in the QGIS project.

Use the **y limits** and **color limits** fields (empty = automatic) to change
the axis and color range of the plot on display without resampling it. Press
Enter to apply; clear a field and press Enter to restore its automatic limit.
For substrate patches, check **Show layer lines** beside **color limits** to
trace the layer boundaries in black. Uncheck it to return to the fill-only
view (the default). Toggling the lines preserves the zoom and color scale.

### Large MAP Viewer

Use **Viewer -> Large MAP Viewer** (or its toolbar icon) for Delft3D FM MAP or
classic D-Flow FM restart files that are too large to load as regular layers.
Only the grid or cell-center point locations are read once; each plot then
reads just the selected variable, time, and index from the NetCDF file(s).

Workflow:
1. Click **Browse...** and select a `*_map.nc` or `*_rst.nc` file. For
   partitioned output (`<name>_0000_map.nc`, `<name>_0001_map.nc`, or
   `<name>_0000_<timestamp>_rst.nc`, ...) any partition can be selected; all
   siblings are found automatically. A MAP grid is loaded and shown as soon as
   the file is selected in a `<name> (Large MAP)` group with one in-memory mesh
   layer per partition (ghost cells excluded). Restart files contain cell-center
   coordinates rather than UGRID node topology, so they are shown in a
   `<name> (Large MAP / Restart)` group with one in-memory point layer per
   partition (owner cells only).
2. Select a **Variable**. MAP files list all 2D face and node variables, plus
	the derived variables that can be computed from the file. Restart files
	list cell-centered flow-element variables, plus derived velocity magnitude
	(when `ucmag` is absent) and cumulative bed level change (`mor_bl` relative
	to the first time). MAP theta variables require an imported `.sed` file
	containing `RhoSol` for each fraction. They use `mesh2d_taus` when
	available; otherwise they use velocity and `mesh2d_czs` to calculate the
	bed shear stress.
3. Select the **Time**. For variables with additional dimensions (for example
   sediment fraction or bed layer) one index selector per dimension is shown.
4. Click **Plot**. The selected data replaces the plotted dataset on the
   existing mesh layers. Select another variable/time/index and click **Plot**
   again to update.
5. For a time-dependent variable, click **Select Point Time Series** and then
   click the map once. The selected variable and extra-dimension indexes are
   sampled at the nearest node or face (or restart cell center) through every
   available time step and shown in a separate chart window. The Large MAP
   Viewer remains open, and its existing single-time map plot is unchanged.

The ◀ / ▶ buttons next to the time and index selectors plot the previous or
next entry immediately.

Colour scale: use the layer **Symbology** as usual. Editing one partition layer
applies the same settings to all partitions. Stepping through time or indices
keeps your colour settings and range; selecting another variable keeps the
colour ramp and resets the range to the data range of all partitions. The
partition link is stored with the project layers and restored when the project
is reopened.

Limitations:
- Edge, flow-link, and mesh1d variables are not listed.
- Classic restart files do not contain UGRID node coordinates, so their values
  are rendered at flow-element centers rather than as filled mesh cells.
- The viewer's file-reading state is not restored from the project. QGIS saves
  the plotted mesh layers (which can make the project file large), and their
  symbology link is restored, but reselect the MAP file in the viewer to resume
  plotting other variables, times, or indexes.
- The streamfunction graph is built the first time the streamfunction is
  plotted, which takes a few seconds for large models.

### Profile Chart Window

- Open by double-clicking a cross-section point or a spatial forcing feature on the map.
- Also available from **Viewer -> Cross-Section** and **Viewer -> Boundary Conditions**.
- Supports `yz` definitions from `def_yCoords` / `def_zCoords`, `circle` definitions from `def_diam`, and `zwRiver` definitions from `def_levels`, `def_flowWidths`, `def_totalWidths`, `def_mainWidth`, `def_fp1Width`, `def_fp2Width`.
- `zwRiver` profiles plot `flowWidths` and `totalWidths` against `levels` as two lines (width `[m]` on the horizontal axis, level `[m]` on the vertical axis). The main, FP1 and FP2 widths are drawn as consecutive horizontal segments at the lowest level.
- Axes are labeled with units (`y [m]`, `z [m]`; `width [m]`, `level [m]` for `zwRiver`).
- The window uses a matplotlib plot when matplotlib is available, and falls back to the built-in renderer otherwise.
- The chart updates automatically when selection changes on the active supported layer.
- No extra dependencies are required.
- For boundary forcing linked through `.ext`, activate the imported `*_ext_spatial` layer and click or select a feature to display its series.

## Compute 2D Variables

These actions operate on the active imported 2D mesh layer, except **Mesh Difference**, which uses two selected layers. Derived mesh results are backed by NetCDF files.

### Mesh Difference

1. Select exactly two valid 2D mesh layers in the **Layers** panel (Ctrl-click to select both).
2. Click the **Mesh Difference** toolbar button, or choose **Compute 2D Variables -> Mesh Difference**.
3. Choose layer **A** in the order prompt. The other selected layer is **B**; every result is **A - B**.
4. Choose a new `.nc` output filename. The plugin writes a persistent UGRID mesh and adds a layer named `<A> - <B>` to the project. Existing output files are not overwritten.

The layers must have the same valid CRS, identical node X/Y coordinates and node ordering, and identical face connectivity and face ordering. No spatial interpolation, node remapping, or partition merging is performed. The original layers and source files are unchanged.

All dataset groups with exactly matching names are compared when they have the same data location, scalar/vector type, and declared units. Both face-centered and node-centered datasets are supported; vectors are subtracted component by component, not by magnitude. Unmatched names, duplicate names, incompatible units/types, edge data, and 3D volume data are skipped with an explicit summary. If no compatible groups remain, a warning explains why no output can be created.

- Two static scalar datasets produce a static difference.
- A static dataset and a temporal dataset produce a difference at every time of the temporal dataset.
- Two temporal datasets are compared only at common timestamps, taking their reference dates into account. Timestamps are matched at QGIS's millisecond precision; there is no temporal interpolation. Datasets reported as temporal by QGIS retain a time axis in the saved file, even if only one timestamp matches.
- If neither temporal dataset has a reference date (including the layer's fallback reference date), their relative elapsed times are matched. Absolute and relative time axes cannot be compared or combined in one output.
- Different groups can have different common times. The output uses their union as its time axis; a group has NoData at times outside its own intersection. Static scalar groups remain static.
- QGIS/MDAL's time-independent NetCDF vector reader can duplicate X values into Y. To preserve both components on reopening, static vector differences are stored as constant values at every output time, or at one elapsed-time-zero step if the result has no temporal datasets. The file records whether each source pair was temporal.
- Missing and non-finite values remain NoData. Inactive faces are masked for face datasets; node datasets mask nodes with no adjacent active face.

The output stores the subtraction order and source-layer URIs as metadata, retains the source CRS, and can be reopened as a native mesh. Keep the saved NetCDF with the QGIS project. Large meshes or many time steps can take time to process; datasets are written one time step at a time.

### Froude Number

Activate an imported 2D mesh and choose **Compute 2D Variables -> Froude Number**. The action computes the time-dependent face Froude number from flow depth and velocity magnitude:

$\mathrm{Froude} = \frac{\mathrm{velocity}}{\sqrt{9.81 \cdot \mathrm{flow\ depth}}}$

The required depth and velocity variables are detected from their names and metadata. The result is written beside the source MAP output as `<source>_qgis_froude.nc`, with a `froude_number` face dataset and the source mesh topology copied into the sidecar. The derived mesh layer is loaded into QGIS for time navigation and styling.

The active mesh must have a readable NetCDF source containing time-dependent 2D face flow-depth and velocity-magnitude variables. Missing inputs or incompatible dimensions produce a warning without creating a layer.

### Streamfunction

Activate an imported 2D mesh and choose **Compute 2D Variables -> Streamfunction**. The action reads the time-dependent `q1` edge discharge, integrates it over the oriented UGRID edge connectivity, and adds a derived mesh layer with a node-centered `stream_function` dataset for every output time.

Partitioned map outputs are merged globally before calculation. Partition face ownership is used to remove ghost-edge duplicates; outputs with conflicting or incomplete topology are rejected rather than producing discontinuities at partition boundaries. The generated UGRID sidecar is stored beside the source map output with the `_qgis_stream_function.nc` suffix.

### Mesh Properties

Activate a loaded 2D mesh and choose **Compute 2D Variables -> Mesh Properties**. The action can create quality, connectivity, center, and dual-link layers without changing the source mesh.

#### Output Layers

The action can create the following memory layers, depending on the selected options:

- `<mesh_name>_mesh_properties_faces` (Polygon), with `neighbor_count`, `boundary_flag`, `nonmanifold_flag`, `component_id`, and `max_orthogonality` fields. It receives graduated coloring by orthogonality.
- `<mesh_name>_mesh_properties_edges` (LineString), with edge incidence, boundary/non-manifold flags, and `orthogonality`. Values near `0` are more orthogonal; values near `1` are worse.
- `<mesh_name>_mesh_properties_centers` (Point), with one point per face and the same connectivity and quality attributes.
- `<mesh_name>_mesh_properties_dual_links` (LineString), connecting the centers of adjacent faces and identifying their shared edge.

Face center points are optional and disabled by default. They are not required for edge orthogonality, face quality, connectivity, or dual-link calculations; centers are retained internally for those calculations. Enable **Face center points** only when a point layer is useful for labeling, selection, or point-based processing.

The `neighbor_count` and `component_id` fields can be used with graduated or categorized symbology to inspect connectivity. The dual-link layer is a center-to-center dual graph; it is not a clipped polygonal Voronoi dual.

#### Output Fields

The properties are calculated from the mesh topology. Mesh edges are treated as undirected: an edge connecting nodes `A` and `B` is the same edge as one connecting `B` and `A`.

- `neighbor_count`: number of distinct faces that share an edge with the current face. A face with no shared edges has value `0`. A normal interior quadrilateral generally has four neighbors only when all four of its edges are shared; boundary faces have fewer neighbors.
- `boundary_flag`: `1` when at least one edge of the face belongs to only one face in the analyzed mesh, otherwise `0`. Such an edge is a mesh boundary edge. This identifies the boundary of the active mesh or active partition, not necessarily the physical model boundary.
- `nonmanifold_flag`: `1` when at least one edge of the face belongs to more than two faces, otherwise `0`. An edge shared by exactly two faces is treated as regular; an edge shared by three or more faces is non-manifold.
- `component_id`: identifier of the connected component containing the face. Faces are connected when they share an edge. IDs start at `0` and are assigned while traversing the mesh; the specific numeric ID is not a persistent physical identifier.
- `max_orthogonality`: largest orthogonality cosine among the face's shared edges. It is computed from the angle between each shared mesh edge and the line joining the circumcenters of its two adjacent faces. Values near `0` indicate better orthogonality and values near `1` indicate worse orthogonality. A face without any shared edge has a null value because no orthogonality measure can be computed.

For the edge layer, `incident_count` is the number of faces using the edge, `boundary_flag` is `1` for `incident_count = 1`, and `nonmanifold_flag` is `1` for `incident_count > 2`. The `face_ids` field lists the incident face IDs. Dual links are created only for adjacent face pairs and therefore represent shared-edge connectivity.

For partitioned imports, the active partition is analyzed independently.
- `<file_name>_geometry_edges` (LineString layer, with `name` field)
- `<file_name>_geometry_nodes` (Point layer, with `name` field)

## File Import

Load Delft3D files into QGIS. File type is detected automatically by extension and, for `.pliz`, by the number of columns declared in the file header.

### Supported File Extensions
- **`.fxw`** — Fixed weir file (creates line + point layers)
- **`.pli`, `.ldb`, `.spl`, `.pol`** — Polyline files (creates line layer; `.spl` supports comment lines)
- **`.pliz`** — Auto-detected as polyline, bridge, or fixed weir based on header column count
- **`.xyn`** — Point files (creates point layer)
- **`.xyz`** — Point files with elevation attribute (creates point layer)
- **`.sed`** — Sediment definition files (imports characteristic grain sizes)
- **`dimr_config.xml`** — DIMR simulation config (loads referenced component input files)
- **`.mdu`** — Delft3D FM model definition file (creates a summary table and loads linked files)
- **`.ext`** — Delft3D FM external forcing links (creates spatial boundary/lateral features and links `.bc` forcing series)
- **`.bc`** — Delft3D FM boundary-condition forcing file (creates forcing/timeseries records)
- **`.nc`** — M2D cell values, classic Delft3D FM restart data, UGRID mesh NetCDF, or Delft3D FM HIS NetCDF (auto-detected)
- **`.mat`** — ShorelineS results file (creates coastline + optional hard structures/groynes layers)
- **`.csl`, `.csd`** — Delft3D FM cross-section locations/definitions (prompts for required companion files and creates one point layer)

### Import: Full Delft3D FM Simulation (`dimr_config.xml`)

Import a complete simulation setup by selecting `dimr_config.xml`.

DIMR import requires `defusedxml`. If it is missing, run `Delft3D File Manager -> Install Python Dependencies`, restart QGIS, and retry.

#### Workflow
1. Parse all `<component><inputFile>` entries from the DIMR XML.
2. Resolve paths relative to the DIMR file location.
3. Dispatch each referenced file to the corresponding importer.

This allows one-click loading of model configuration and linked Delft3D FM inputs.

### Import: Delft3D FM Model Definition (`.mdu`)

Load a Delft3D FM model definition and its linked input files without adding a
Hydrolib-core dependency.

#### Behavior
- Creates an `*_mdu_files` summary table with resolved input paths and existence flags.
- Loads linked mesh (`NetFile`) when available.
- Loads cross-sections when `CrossLocFile`, `CrossDefFile`, and mesh are all available.
- Loads supported geometry, restart, external-forcing, observation, mass-balance, and other input references, including `LandBoundaryFile`, `ObsFile`, and `CrsFile`.
- Follows `locationFile` and `forcingFile` links in EXT files, plus nested `dataFile` links in iniField files.
- Resolves nested links relative to their parent file when `PathsRelativeToParent=1`, or relative to the MDU directory otherwise.
- Imports supported referenced files independently of whether they can be resolved to 1D branch/node features.
- Does not load generated outputs such as `MapFile`, `HisFile`, or `FlowGeomFile`, and does not scan `OutputDir`.

### Import: External Forcing (`.ext`) and Boundary Forcing (`.bc`)

#### `.ext`
- Imports boundary/lateral link entries into an `*_ext_spatial` point layer.
- Resolves geometry from `nodeId` (boundaries) and `branchId + chainage` (laterals).
- Links referenced `.bc` series by forcing identifier so features are clickable and plottable.
- For boundaries with `locationFile`, imports the referenced location geometry and forcing file without requiring a mesh; point features continue to use node/branch references when present.

#### `.bc`
- Imports each `[forcing]` block into an `*_bc` table.
- Stores forcing metadata (`name`, `function`, quantities, units).
- Stores numeric timeseries pairs for chart display.

### Import: Structures / IniField / 1dField / Roughness (`.ini`)

When INI `fileType` is one of `structure`, `inifield`, `1dfield`, or `roughness`, the plugin imports these as spatial point features (not only table rows) using the Delft3D FM grid as geometric context.

- `structure`:
	- Imports **all** `[Structure]` blocks found in the file.
	- Creates a spatial `*_structures` point layer for non-compound records.
	- Applies automatic categorized styling by the `type` field for quick per-type visualization.
	- Uses deterministic colors for known structure types (for example weir/gate/pump), and stable fallback colors for unknown types.
	- Creates a non-spatial `*_structures_compound` table for `type=compound` records.
	- Keeps unresolved non-compound records in the spatial layer with `resolve_status` and `resolve_note`.
	- Adds dynamic parameter fields from keys present in the file (for example `crestWidth`), so only existing parameters appear as columns.
	- Supports per-type viewing by filtering the `type` field (for example `"type" = 'weir'` or `"type" = 'gate'`).
- `inifield`: imports `[Initial]` data files as spatial 1D fields and loads every referenced `[Parameter]` data file (such as polygon files) by file extension.
- `1dfield`: places branch value points from `chainage`/`values` arrays.
- `roughness`: places branch roughness points from `chainage`/`frictionValues` arrays.

### Import: Fixed Weir (`.fxw`, `.pliz` with 5-9 columns)

Parse a fixed-weir text file into two memory layers:
- a line layer containing one polyline per weir
- a point layer containing per-point weir attributes

#### Expected Input Format
Each weir block is read in this structure:
1. Weir name line
2. Header line: `<number_of_rows> <number_of_columns>`
3. One row per weir point with:
	 - X, Y
	 - crest level
	 - left sill height
	 - right sill height
	 - crest width
	 - left slope
	 - right slope
	 - roughness coefficient

The first five columns (X, Y, crest level, and left/right sill heights) are required.
Trailing columns may be omitted; their corresponding point attributes are left null.
Each row must contain at least the number of values declared in its block header.

#### Output Layers
- `<file_name>_lines` (LineString, EPSG:28992)
	- field: `weir_name`
- `<file_name>_points` (Point, EPSG:28992)
	- fields: `weir_name`, `crest_lvl`, `sill_hL`, `sill_hR`, `crest_w`, `slope_L`, `slope_R`, `rough_cd`

### Import: Polyline (`.pli`, `.ldb`, `.spl`, `.pol`, `.pliz` with 2 columns)

Parse a polyline file into a memory line layer with named polylines.

#### Expected Input Format
Each polyline block is read in this structure:
1. Polyline name line
2. Header line: `<number_of_points> 2`
3. One row per vertex with:
	 - X Y

#### Output Layer
- `<file_name>` (LineString, EPSG:28992)
	- field: `weir_name` (contains the polyline block name)

### `.pliz` Detection Rule

When loading a `.pliz` file, the plugin reads the block header line and checks the declared number of columns:
- If the header column count is `2`, the file is loaded as a polyline.
- If the header column count is `4`, the file is loaded as a bridge file.
- If the header column count is `5` through `9`, the file is loaded as a fixed weir.
- Other column counts are rejected with a warning.

### Import: Bridge (`.pliz` with 4 columns)

Parse a bridge file into:
- a line layer with one polyline per bridge block
- a companion point layer with one point per bridge vertex

#### Expected Input Format
Each bridge block is read in this structure:
1. Bridge name line
2. Header line: `<number_of_rows> 4`
3. One row per bridge vertex with:
	 - `x y width drag_cd`

#### Output Layers
- `<file_name>` (LineString, EPSG:28992)
	- field: `bridge_name`
- `<file_name>_points` (Point, EPSG:28992)
	- fields: `bridge_name`, `width`, `drag_cd`

### Import: Point (`.xyn`)

Parse an ASCII point file into a memory point layer.

#### Expected Input Format
Each non-empty row contains:
- `x y name`
- or `x y` when name is missing

Columns are whitespace-separated.

#### Name Handling
- If a row has a name value, that value is used.
- If name is missing, the plugin generates `obs_%d` in import order (`obs_1`, `obs_2`, ...).

#### Output Layer
- `<file_name>` (Point, EPSG:28992)
	- fields: `x`, `y`, `name`

### Import: XYZ Point (`.xyz`)

Parse an ASCII point file with elevation values into a 2D memory point layer.

#### Expected Input Format
Each non-empty row contains exactly:
- `x y z`

All three columns must be numeric and whitespace-separated.

#### Output Layer
- `<file_name>` (Point, EPSG:28992)
	- fields: `x`, `y`, `z`

#### Data Handling
- Geometry is imported as standard 2D points
- Elevation is stored in the `z` attribute
- Rows with missing or non-numeric `x`, `y`, or `z` values trigger a validation warning

### Import: UGRID Mesh (`.nc`)

Load UGRID-format NetCDF files containing 1D and/or 2D computational mesh components.
The plugin automatically detects and creates separate layers for each component found.

NetCDF files whose global `description` is exactly `gdm_write_M2D_netcdf; v1.0` are treated as per-cell scalar values instead. Activate the matching 2D mesh layer before importing; the file's one-dimensional `data` array must have exactly one value per face. The importer validates the face count but cannot verify that a same-sized mesh has the same face identity or ordering, so confirm that the active layer is the exact source mesh. The plugin combines those values with the active mesh topology in a temporary UGRID NetCDF and loads it as a native mesh layer with scalar rendering enabled. This avoids creating a separate polygon feature for each cell. The original input and grid files are not changed. The temporary companion is intended for the current QGIS session and may not be available when reopening a saved project.

When a UGRID file contains variables with extra dimensions beyond time and mesh space (for example sediment fraction or bed layer dimensions), and those variables are not handled by the regular loader, the plugin prompts for which non-topology data variables to include. Regular flow-element-center variables such as `mesh2d_mor_bl` are not offered again, but **Cumulative bed level change** remains available as a derived option. The plugin creates or reuses a sidecar NetCDF file (`*_qgis_flat.nc`) next to the source, flattens the selected variables into additional variables, and loads that flattened mesh file in QGIS.

When an imported sediment table contains `RhoSol`, the flattening dialog also
offers **Non-dimensional bed shear stress**. It creates one `mesh2d_theta_*`
face variable per sediment fraction using `mesh2d_taus`, or the velocity/Chezy
fallback when `mesh2d_taus` is absent. The water density is 1000 kg/m3 and
gravity is 9.81 m/s2.

If there is no valid active 2D mesh, the active mesh has no readable NetCDF source, the cell array is not one-dimensional numeric data, or the number of values differs from the mesh face count, the importer reports a warning and does not create a plotted layer.

For large datasets, the plugin now shows a live progress bar (plus status text) during analysis, flattening, and layer loading.

#### Partitioned map output (parallel runs)

- When a selected mesh file matches a partitioned filename pattern like `*_0000_*.nc`, the plugin scans sibling partition files in the same folder (for example `*_0001_*.nc`, `*_0002_*.nc`).
- The plugin keeps data in partition files and does not build a merged master mesh file.
- During import, the plugin prompts for partition rendering mode:
	- **Mask ghost cells (default)**: creates/reuses owner-filter sidecars (`*_qgis_owner.nc`) per partition and masks non-owner (ghost) face values using `mesh2d_flowelem_domain` and the partition id from the filename.
	- **Load original partition files**: loads partition files directly and keeps overlap visible in ghost regions.
- If owner masking is selected but `mesh2d_flowelem_domain` is missing, the plugin falls back to loading that partition without owner filtering and reports a warning.
- Loaded partition meshes are grouped under one layer-tree group and synchronized for dataset-group/renderer updates to provide one logical mesh experience during time navigation. The synchronization link is saved with the layers and restored when the project is reopened. Older projects are also re-linked when their partition source filenames identify a common partition family.

#### Supported Components

**2D Mesh (mesh2d)**
- Creates a native QGIS mesh layer from the `Mesh2d` topology
- Loads only the 2D mesh topology as mesh, so mesh1d is not added as a separate mesh layer

**1D Mesh Branches (mesh1d)**
- Creates a polyline layer from mesh1d discretization
- Aggregates `mesh1d_edge_nodes` by branch (via `mesh1d_edge_branch` mapping)
- One polyline feature per branch
- Field: `name` (e.g., "Branch_0", "Branch_1", ...)

**1D Mesh Nodes (mesh1d)**
- Creates a point layer from `mesh1d_node_x`/`mesh1d_node_y` coordinates
- One point feature per mesh1d node
- Fields: `name` (from `mesh1d_node_id` if available), `branch` (owning branch name, if resolvable), `offset` (chainage along branch, from `mesh1d_node_offset` if available)

**Network Geometry Edges**
- Creates a polyline layer from network topology geometry
- Built from `network_edge_nodes` and network node coordinates
- One polyline feature per network edge/branch
- Field: `name` (from `network_branch_long_name` if available)

**Network Geometry Nodes**
- Creates a point layer from detailed geometry nodes
- Extracted from `network_geom_x`, `network_geom_y` coordinates
- One point feature per geometry node
- Field: `name` (descriptive node identifier)

#### Output Layers
When loading a mesh file, the following layers are created (if components exist):
- `<file_name>_mesh2d` (Mesh layer)
- `<file_name>_mesh1d_branches` (LineString layer, with `name` field)
- `<file_name>_mesh1d_nodes` (Point layer, with `name`, `branch`, `offset` fields)

Flattened morphodynamic variables are stored in the sidecar file as additional derived variables whose names include the original variable name and dimension labels/values when available.

#### CRS Handling
- The plugin attempts to read EPSG code from NetCDF metadata
- If not found, defaults to EPSG:28992 (RD New projection, common for Dutch models)

### Import: Delft3D FM restart (`*_rst.nc`)

Classic D-Flow FM restart files can be selected from the regular **Import**
action. The importer detects their `nFlowElem` cell-center layout and creates
separate center and flow-link layers inside a `<name> (Restart)` layer group.
For partitioned files such as `<name>_0000_<timestamp>_rst.nc`, matching
siblings are discovered automatically and Import asks whether to load all
partitions or only the selected file. Loading all partitions keeps only
`FlowElemDomain` owner cells/links to avoid duplicate coverage; loading only
the selected partition preserves its raw ghost overlap.

The center layer (`*_centers`) contains flow-element points and the first
restart time step as numeric attributes. The link layer (`*_links`) contains
points at `FlowLink_xu`/`FlowLink_yu`, with adjacent flow-element IDs, shared
`NetElemNode` IDs where available, and the first-time-step flow-link variables.
Variables with bed-layer or sediment-fraction dimensions are flattened into
separate fields with dimension labels in their names. A `source_index` field
stores the source flow-element or flow-link index, and the original restart
path and time are stored as layer properties. Restart files do not contain
UGRID node coordinates, so regular Import does not reconstruct a native mesh;
use **Viewer -> Large MAP Viewer** to select another time or variable
interactively.

### Import: Delft3D FM HIS (`.nc`)

When a selected `.nc` file is detected as a Delft3D FM HIS output, the plugin imports only observation locations and keeps timeseries data lazy-loaded.

#### Output Layers
- `<file_name>_his_stations` (Point layer)
- `<file_name>_his_cross_sections` (LineString layer)

Each feature stores only lightweight references (`his_source`, `obs_type`, `obs_index`, `obs_name`, `obs_id`) and does not store full timeseries payloads.
Station dimensions named either `station` or `stations` are supported. Cross-sections without at least two valid geometry coordinates in the HIS file are omitted from the line layer and reported after import.

### Import: ShorelineS Results (`.mat`)

Load ShorelineS coastal evolution model results from MATLAB files into separate line layers for coastline and hard features.

#### Expected Input Format

A MATLAB `.mat` file containing ShorelineS results with the following required structure:

The data is organized in a nested structure: **`output.O`** contains the ShorelineS data fields:

- **`output.O.x`** — 2D numeric array (n_points × n_timesteps): x-coordinates of coastline
- **`output.O.y`** — 2D numeric array (n_points × n_timesteps): y-coordinates of coastline
- **`output.O.timenum`** — 1D numeric array (n_timesteps): time values for each timestep

Optional datasets (processed when present in `output.O`):
- **`output.O.xhard`, `output.O.yhard`** — 1D or 2D numeric arrays: coordinates of hard structures (e.g., seawalls, dikes). If 2D, the first timestep is used.
- **`output.O.x_groyne`, `output.O.y_groyne`** — 1D or 2D numeric arrays: coordinates of groynes (hard points). If 2D, the first timestep is used.

The plugin automatically detects and extracts data from the nested `output.O` structure.

#### Output Layers

The plugin creates separate layers for each dataset found:

**Coastline Layer** (`<file_name>_coastline`, LineString, EPSG:28992)
- One feature per timestep
- Fields: `t_index` (timestep index), `timenum` (MATLAB datenum), `datetime` (native QGIS DateTime converted from MATLAB datenum)

**Hard Structures Layer** (`<file_name>_hard_structures`, LineString, EPSG:28992)
- Created only if `xhard` and `yhard` are present and contain valid coordinates
- Represents fixed structures like seawalls or dikes
- Fields: `kind` (value: "hard_structure"), `segment_id` (polyline segment index)
- Polylines are separated by NaN markers in the coordinate arrays

**Groynes Layer** (`<file_name>_groynes`, LineString, EPSG:28992)
- Created only if `x_groyne` and `y_groyne` are present and contain valid coordinates
- Represents groynes or other hard point features
- Fields: `kind` (value: "groyne"), `segment_id` (polyline segment index)
- Polylines are separated by NaN markers in the coordinate arrays

#### Data Handling

- **Time-varying coastline**: One feature per timestep; all coastline points at that time are connected in a single polyline (or multiple if NaN-separated)
- **Time-invariant structures/groynes**: Single dataset per type; multiple polylines extracted as separate features, with NaN rows treated as segment separators
- **Coordinate validation**: Only finite (non-NaN) coordinates are imported; short polylines (<2 points) are filtered
- **Empty datasets**: If optional datasets (hard structures/groynes) are all-NaN or empty, no corresponding layer is created; import still succeeds

#### Validation

The plugin validates ShorelineS file structure before import:
- Missing required fields (`x`, `y`, `timenum`) triggers a warning with available field names
- Array shape mismatches (e.g., x and y have different dimensions) trigger an error
- Incompatible data types (non-numeric) trigger an error
- Non-ShorelineS `.mat` files are rejected with a clear diagnostic message

### Import: Delft3D FM Cross-Sections (`.csl` or `.csd`)

Import Delft3D Flexible Mesh 1D cross-sections into one point layer.

#### Required Input Files
The importer requires all three files:
- **Grid**: UGRID NetCDF file (`.nc`) with mesh1d topology
- **Cross-section locations**: `.csl` (`fileType = crossLoc`)
- **Cross-section definitions**: `.csd` (`fileType = crossDef`)

You can start by selecting either `.csl` or `.csd` from the normal `Import` action.
The plugin then prompts for the missing companion file and the grid file.

#### Location Input (`.csl`)
Each `[CrossSection]` block is expected to contain:
- `id`
- `branchId`
- `chainage`
- `shift`
- `definitionId`

#### Definition Input (`.csd`)
Each `[Definition]` block is keyed by `id` and merged into the output attributes.
For `yz` definitions, arrays such as `yCoordinates` and `zCoordinates` are preserved as text attributes.
For `zwRiver` definitions, `levels`, `flowWidths`, `totalWidths`, `mainWidth`, `fp1Width`, and `fp2Width` are preserved as text attributes.

#### Output Layer
- `<csl_file_name>_cross_sections` (Point, mesh EPSG from grid or fallback EPSG:28992)

Output attributes include:
- location fields: `id`, `branchId`, `chainage`, `shift`, `definitionId`
- definition fields (if found): `def_type`, `def_thalweg`, `def_singleValZ`, `def_yzCount`, `def_convey`, `def_secCount`, `def_fricIds`, `def_fricPos`, `def_diam`, `def_fricType`, `def_fricVal`, `def_yCoords`, `def_zCoords`, `def_levels`, `def_flowWidths`, `def_totalWidths`, `def_mainWidth`, `def_fp1Width`, `def_fp2Width`
- full serialized definition payload: `def_raw`
- diagnostics: `def_found`, `import_note`

#### Geometry Construction
- Branch geometry is derived from mesh1d connectivity in the selected grid
- Point coordinates are interpolated along the branch at `chainage + shift`

#### Validation And Partial Import
- Cross-sections with missing branch geometry or out-of-range chainage are skipped
- Missing definitions do not block import; points are still created with `def_found = 0`
- Success message reports loaded points and skipped/missing-definition counts

### Typical Workflow
1. Open `Import` from the plugin menu or toolbar.
2. Select an input file (.fxw, .pli/.ldb/.pol/.pliz, .xyn, .xyz, .nc, .mat, .csl, or .csd).
3. The plugin creates appropriate layer(s) and adds them to the current project.

## Export

Use the main `Export` action to export the active layer to the appropriate Delft3D format.

### Dispatch Rules
- Active line layer: exported to the Delft3D-style polyline text format.
- If multiple line layers are selected in the QGIS layer tree, they are exported together into one file for polyline (`.pli`, `.ldb`, `.spl`, `.pol`) and `.xy` output.
- Active point layer with all fixed-weir fields: exported to fixed-weir `.pliz`.
- Otherwise, an active point layer with all bridge fields (`bridge_name`, `width`, `drag_cd`): exported to bridge `.pliz`.
- Other point layers (including observation stations): exported to ASCII `.xyn` through the same `Export` action. See [Point Cloud Export](#point-cloud-export-xyn).

Required bridge and fixed-weir field names are matched case-insensitively. Fixed-weir export takes precedence if both complete schemas are present. Invalid values in a recognized bridge/fixed-weir layer produce a warning; they do not trigger an XYN fallback. Layers missing required schema fields are treated as generic points.

XYN is not a full attribute-table export: it writes only geometry coordinates and a name, omitting other attributes (including elevation). The XYN save dialog and success message identify this output explicitly. Use the separate trachytope export for `.arl` data.

### Export: Polyline

#### Input Requirements
- Active layer must be a vector line layer.
- Supports single-part and multi-part line geometries.

#### Output Formats

**Polyline (`.pli`, `.ldb`, `.spl`, `.pol`)** — Delft3D block format. For each exported line:
1. A non-empty feature attribute named `name` is used as the block name; otherwise the source line layer name is used.
2. Header line: `<number_of_points> 2`
3. One line per vertex with `x y`

When no feature `name` is available, a layer contributing multiple polylines gets block names suffixed as `_1`, `_2`, etc. Repeated block names across features, multipart geometries, or selected layers keep the first name and suffix later occurrences as `_2`, `_3`, etc.; the exporter warns when it does this.
All four extensions write the same block format.

**XY (`.xy`)** — Two-column format, compatible with tools that expect plain coordinate lists:
- Two columns per row: `x y`
- No name or header lines
- Consecutive polylines are separated by a `NaN NaN` line
- No trailing `NaN NaN` after the last polyline
- When multiple line layers are selected, all valid polylines are written into the same file using the same separator rules.

#### Typical Workflow
1. Select the line layer to export.
	Optionally select multiple line layers in the layer tree to combine them into one output file.
2. Open `Export` from the plugin menu or toolbar.
3. Choose output file path — use `.pli`, `.ldb`, `.spl`, or `.pol` for Delft3D block format, or `.xy` for two-column format.
   If no known extension is typed, `.pli` is appended automatically.
4. The plugin writes valid line features to the target file.

### Export: Fixed Weir (`.pliz`)

Export a compatible QGIS point layer to fixed-weir `.pliz` format.

#### Input Requirements
- Active layer must be a vector point layer.
- The layer must contain these fields:
	`weir_name`, `crest_lvl`, `sill_hL`, `sill_hR`, `crest_w`, `slope_L`, `slope_R`, `rough_cd`
- `weir_name` must be non-empty.
- Numeric fixed-weir attributes must be finite values.

#### Output Format
For each `weir_name`, the plugin writes one block:
1. Weir name line
2. Header line: `<number_of_rows> 9`
3. One row per point with:
	`x y crest_lvl sill_hL sill_hR crest_w slope_L slope_R rough_cd`

#### Grouping And Order
- Points are grouped by `weir_name`.
- The current feature iteration order is preserved within each weir block.
- If a block name does not already end with `:`, the exporter adds it in the output file for importer compatibility.

#### Typical Workflow
1. Select a compatible fixed-weir point layer.
2. Open `Export` from the plugin menu or toolbar.
3. Choose output `.pliz` path.
4. The plugin writes one fixed-weir block per `weir_name`.

### Export: Bridge (`.pliz`)

Export a compatible QGIS point layer to bridge `.pliz` format.

#### Input Requirements
- Active layer must be a vector point layer.
- The layer must contain these fields:
	`bridge_name`, `width`, `drag_cd`
- `bridge_name` must be non-empty.
- `width` and `drag_cd` must be finite numeric values.

#### Output Format
For each `bridge_name`, the plugin writes one block:
1. Bridge name line
2. Header line: `<number_of_rows> 4`
3. One row per point with:
	`x y width drag_cd`

#### Grouping And Order
- Points are grouped by `bridge_name`.
- The current feature iteration order is preserved within each bridge block.

#### Typical Workflow
1. Select a compatible bridge point layer.
2. Open `Export` from the plugin menu or toolbar.
3. Choose output `.pliz` path.
4. The plugin writes one bridge block per `bridge_name`.

## Bed Level To Mesh

The plugin now supports interpolation of elevation data from external datasets to
UGRID mesh nodes (for example writing to `mesh2d_node_z`).

### Supported Input Sources
- NetCDF file (user selects variable, e.g. `height`)
- QGIS raster layer (user selects band)
- QGIS vector point layer (user selects numeric attribute)

### Interpolation Method
- Mean of points in dual cell

For each mesh node, the plugin builds the node dual cell and computes the mean
of source points inside that polygon.

### Outside Coverage
When no point is inside a node's dual cell, choose one of these options:
- Preserve existing value (default): leave the mesh node unchanged.
- Closest source value: write the value of the nearest finite source point.
- Linear extrapolation: fit a local plane through nearby source points and
	evaluate it at the mesh node. If a plane cannot be determined, the closest
	source value is used.

### Output Behavior
- If `Output mesh` is empty: the selected mesh file is updated in place.
- If `Output mesh` is set: the input mesh is copied first, and results are
	written to the copied file.

### Dependencies
Required Python packages:
- `netCDF4`
- `pyproj`
- `scipy`
- `defusedxml`

Use one-click installer from the plugin menu:
- `Delft3D File Manager -> Install Python Dependencies`

After installation, restart QGIS.

### Typical Workflow
1. Open `Write Bed Level to Mesh` from the plugin menu.
2. Select target mesh NetCDF file.
3. Select mesh elevation variable (for example `mesh2d_node_z`).
4. Select source type and source variable/layer.
5. Optionally select `Output mesh` to avoid overwriting the input.
6. Choose interpolation method and click `Run`.
7. Open the resulting mesh file and inspect updated node elevations.

## Trachytopes From Mesh

Create trachytopes points from mesh edge coordinates and export selected values
in Delft3D-style ASCII format.

### Create Trachytopes Layer
The plugin reads edge coordinates from the selected UGRID NetCDF mesh:
- primary variables: `mesh2d_edge_x`, `mesh2d_edge_y`
- fallback: edge coordinates from UGRID topology metadata when available

It creates a point layer with one feature per mesh edge coordinate and these fields:
- `x`
- `y`
- `trachytope_number` (initial value `0`)
- `fraction` (initial value `0`)

### Typical Workflow
1. Open `Create Trachytopes from Mesh`.
2. Select the UGRID mesh file and create the trachytopes point layer.
3. Assign values manually or continue to [Set Trachytopes in Polygons](#set-trachytopes-in-polygons).

## Bridge Points From Polyline

Create a companion bridge point layer from vertices of the active polyline layer.
This is useful before exporting bridge `.pliz` files that require per-vertex `width` and `drag_cd` values.

### Menu Action
- `Create Bridge Points from Polyline`

### Behavior
1. Set a polyline layer as active.
2. Run `Create Bridge Points from Polyline`.
3. Enter default values for:
	- `width`
	- `drag_cd`
4. The plugin creates `<active_layer_name>_points` with one point per vertex and fields:
	- `bridge_name`
	- `width`
	- `drag_cd`

`bridge_name` values are derived from the active layer name.
If multiple polylines are present in the layer, names use suffixes (`<layer_name>_1`, `<layer_name>_2`, ...).

All created points receive the entered default values, which you can edit later per point.

## Fixed-Weir Points From Polyline

Create a fixed-weir point layer from vertices of the active polyline layer.
This is useful before exporting fixed-weir `.pliz` files that require per-point fixed-weir attributes.

### Menu Action
- `Create Fixed-Weir Points from Polyline`

### Behavior
1. Set a polyline layer as active.
2. Run `Create Fixed-Weir Points from Polyline`.
3. Enter default values for:
	- `crest_lvl`
	- `sill_hL`
	- `sill_hR`
	- `crest_w`
	- `slope_L`
	- `slope_R`
	- `rough_cd`
4. The plugin creates `<active_layer_name>_weir_points` with one point per vertex and fields:
	- `weir_name`
	- `crest_lvl`
	- `sill_hL`
	- `sill_hR`
	- `crest_w`
	- `slope_L`
	- `slope_R`
	- `rough_cd`

`weir_name` values are derived from the active layer name.
If multiple polylines are present in the layer, names use suffixes (`<layer_name>_1`, `<layer_name>_2`, ...).

All created points receive the entered default values, which you can edit later per point.

## Create 1D Network

Create a 1D UGRID network NetCDF file from a branch polyline layer.

### Menu Action
- `Create 1D Network`

### Input Requirements
- Branch layer must be a vector polyline layer.
- Branch layer must contain a branch-name field (for branch IDs/names in output).
- Geometry nodes layer must be a vector point layer.
- Geometry nodes layer must contain a node-name field.
- Constant mesh spacing must be positive.
- Optional branch-length field can be provided on the branch layer.

### Optional Structures Points Layer
- You can select an optional point layer with structure locations.
- Each structure point is projected to the nearest branch and validated by snapping tolerance.
- For each valid structure, the mesh generator finds the closest base mesh1d node on that branch and forces additional nodes at:
	- `closest_mesh_node_chainage - offset_distance`
	- `closest_mesh_node_chainage + offset_distance`
- Default offset distance is `10 m`.
- Points outside the selected snapping tolerance are marked invalid and ignored for offset insertion.

### Branch Terminals and Junctions
- Each branch terminal (its first and last vertex, direction-agnostic) is snapped to the nearest geometry node.
- Junction identity is based on shared snapped terminal node names.
- This means branch orientation is arbitrary: start-start, end-end, and start-end combinations all map to the same shared junction mesh node.

### What The Tool Prompts For
1. Branch line layer
2. Branch name field
3. Optional branch-length field (`None` is allowed)
4. Geometry nodes point layer
5. Geometry node name field
6. Constant spacing (`m`)
7. Optional structures points layer (`None` is allowed)
8. Offset distance and snapping tolerance (only when structures layer is selected)
9. Output NetCDF file path (`.nc`)

### Output
- NetCDF file with mesh/network arrays compatible with the plugin 1D import path, including:
	- `mesh1d_node_x`, `mesh1d_node_y`
	- `mesh1d_edge_nodes`, `mesh1d_edge_branch`
	- `network_branch_long_name`, `network_branch_id`
	- `network_geom_x`, `network_geom_y`, `network_geom_node_count`
	- `network_node_x`, `network_node_y`, `network_node_id`, `network_node_long_name`

### Diagnostics Layer (when structures points are used)
The plugin also creates a diagnostics point layer with:
- `special_id`
- `branchId`
- `chainage_m`
- `snap_dist_m`
- `valid_flag`
- `note`

### Log File
- A text log file is written alongside the output `.nc` using the same basename with `.log` extension.
- The log includes at least:
	- node-branch connectivity
	- branch length from imposed value
	- branch length from branch geometry
	- number of mesh1d_nodes
	- number of mesh1d_edges
	- chainage of mesh1d_nodes and mesh1d_edges

### Reusable Python API
- The plugin exposes helper methods for scripted usage:
	- `create_1d_network_from_layers(...)` for QGIS layer objects
	- `create_1d_network_from_paths(...)` for file paths

### Typical Workflow
1. Enable QGIS snapping (Vertex + Segment) and draw/edit branch lines so junctions are snapped.
2. Ensure branch names are set in the chosen branch-name field.
3. Optionally create/edit a special points layer and snap points onto branches.
4. Run `Create 1D Network` and fill the prompts.
5. Inspect diagnostics (if any), then import the generated `.nc` to verify network layers.

## Set Trachytopes in Polygons

Set the trachytope values for points inside selected polygons (or all polygons when none are selected).

1. Set the trachytopes layer as active.
2. Open `Set Trachytopes in Polygons`.
3. Choose a polygon layer.
4. Enter target `trachytope_number` and `fraction` values.

Manual editing in the QGIS attribute table is also supported.

## Export Trachytopes (.arl)

Export writes an ASCII text file with extension `.arl` and single-space separators.

Each output row is:
- `x y 0 trachytope_number fraction`

Export rules:
- Only points with `trachytope_number != 0` are written.
- Points with invalid or non-finite numeric values are skipped.

Typical workflow:
1. Open `Export Trachytopes (.arl)`.
2. Save the ASCII `.arl` output file.

## Point Cloud Export (`.xyn`)

Use the main **Export** menu action or toolbar button to export a generic QGIS point layer to ASCII `.xyn` format. No separate point-cloud menu action is needed.

### Input Requirements
- Active layer must be a vector point layer.
- Layers with a complete fixed-weir or bridge schema use their specialized `.pliz` exporter instead.

### Output Format
One row per point:
- `x y name`
- Coordinates come from the layer geometry, not its `x`/`y` attribute columns, and are written to six decimal places in the layer CRS without reprojection.
- Only coordinates and names are written; other attributes and Z values are omitted.
- Multipart features produce one row per point. Empty geometries are skipped.

### Name Handling
- The plugin tries to use a name-like field with priority:
	`name`, `weir_name`, `naam`, `id`, then first available field.
- If a name is missing, empty, or non-ASCII, a fallback name such as `obs_1` is used; the counter increments for each generated name.
- Repeated output names, including names repeated by multipart features, keep the first value and suffix later rows as `_2`, `_3`, etc. The exporter warns when it does this.

### Typical Workflow
1. Select the point layer to export.
2. Open **Export** from the plugin menu or toolbar.
3. The **Save Point Cloud XYN file (x y name only)** dialog appears. Choose the output path; `.xyn` is appended if needed.
4. The plugin writes one line per valid point and reports XYN export in the success message.

## Plugin Installation
1. Download the latest release ZIP from [Releases](../../releases).
2. In QGIS: **Plugins → Manage and Install Plugins → Install from ZIP**.

## Development
Clone this repository and copy the folder into your QGIS plugins directory:

- Windows: `%APPDATA%\QGIS\QGIS3\profiles\default\python\plugins`
- Linux: `~/.local/share/QGIS/QGIS3/profiles/default/python/plugins`

Then restart QGIS and enable *Delft3D File Manager*.

Security guardrails (for contributors and coding agents):
- Do not introduce shell-command execution for dependency installation or file import/export paths.
- Avoid high-risk calls such as `subprocess.run`, `subprocess.Popen`, `os.system`, `eval`, and `exec` unless explicitly approved and reviewed.
- Prefer in-process Python APIs (for example `pip` or `ensurepip`) over spawning external commands.
- Keep package installation restricted to the internal allowlist (`self._required_packages`) and never pass user-controlled strings into command execution.
- If process execution is absolutely required in future work, use strict allowlists, argument lists (never shell strings), and document the threat model in the pull request.

Testing

This repository uses `pip` for test/development dependencies. The setup
commands and CI upgrade pip before resolving `requirements-test.txt`; `uv`,
`pixi`, and Poetry are not configured for this project.
Matplotlib remains optional when running the plugin; the test dependencies
install it to exercise plotting code, and tests separately verify the fallback
widgets used when plotting is unavailable.

For day-to-day development, run the fast unit suite. It uses QGIS/PyQt stubs
and does not start a real QGIS runtime:
```bash
python -m pytest -m unit
```

Before pushing, run the full test suite and coverage check:
```bash
python -m pytest
python -m pytest --cov=Delft3DFileManager --cov-report=term-missing --cov-report=xml --cov-fail-under=55
```

The full `python -m pytest` run also looks for a QGIS 4 Python launcher on
Windows and runs the real-QGIS integration tests in a separate process,
isolated from the unit-test stubs. Set `QGIS_PYTHON` to override the automatic
search. The QGIS Python environment must have `pytest` and `netCDF4` installed;
with OSGeo4W, install them using that installation's
`python-qgis.bat -m pip install --user pytest netCDF4`. The CI workflow installs
`python3-netcdf4` in the QGIS containers because the images do not include it.

Real-QGIS integration and end-to-end tests use actual QGIS/Qt classes. Run
these heavier checks before pushing, using QGIS's Python launcher and
bypassing the root unit-test stubs:
```bash
python-qgis.bat -m pytest --confcutdir=tests\integration tests\integration -m qgis_runtime
python-qgis.bat -m pytest --confcutdir=tests\integration tests\integration -m e2e
python-qgis.bat -m pytest --confcutdir=tests\e2e tests\e2e -m e2e
```

The packaged-plugin lifecycle smoke test builds and extracts the ZIP before
loading the package through `classFactory`, then checks menu/action registration
and unload cleanup. It runs headlessly in the pinned QGIS 3.40.15 container in
the [QGIS E2E workflow](./.github/workflows/qgis-e2e.yml). The pull-request job
is blocking so runtime regressions fail CI.

Coverage is branch-aware. CI enforces a 55% coverage floor and the test
workflow publishes `coverage.xml` as an artifact. The standard test suite
stubs QGIS/PyQt, so its coverage report does not replace runtime testing in
QGIS.

Build:
```bash
python .\build_plugin.py
```

Pre-commit (recommended):
```bash
python -m pip install --upgrade pip
python -m pip install -r requirements-test.txt
pre-commit install
pre-commit run --all-files
```

Release:
```
git tag v11.9.0
git push origin v11.9.0
```

## License
MIT License © Victor Chavarrias