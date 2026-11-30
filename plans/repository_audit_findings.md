# Repository audit findings

**Audit snapshot:** 2026-11-30
**Repository:** `V-Chavarrias/Delft3D_File_Manager`
**Audited revision:** `7a953e8` (`more testing`)
**Remediation version:** 11.8.2
**Status:** Earlier packaging, support-floor, plotting-test, and documentation fixes plus the QGIS 3/4 CI matrix are committed. Additional QGIS dataset-value assertions, Froude sidecar fixes, and grid-orthogonality numerical fixes are in the working tree. The CI matrix has not yet run on GitHub, and the feature-by-feature review remains incomplete.

This is a continuation document for future audit and remediation sessions. “Confirmed” means the behavior follows directly from the workflow/source or was reproduced by a check in this environment. Coverage gaps and compatibility claims are risks to investigate, not proof of a functional bug.

## Validation performed

| Check | Result |
| --- | --- |
| Full pytest suite with branch coverage | **524 passed, 4 skipped**, 61.68% total coverage (62% rounded); 55% configured floor passed. |
| QGIS 4.0.3 runtime integration | **3 passed**, including partition grouping and numeric UGRID dataset reads; one NumPy binary-compatibility warning occurred during partition fixture loading. |
| Packaged-plugin lifecycle in QGIS 4.0.3 | **1 passed**. |
| Focused Froude and grid-orthogonality regressions | **4 passed** and **18 passed**, respectively. |
| Pre-commit and whitespace checks | Passed on all changed files. |
| QGIS 4 CI image | The official `qgis/qgis:4.0.3-trixie` image digest was verified and added to the workflow matrix; GitHub has not run the updated workflow yet. |
| Matplotlib-enabled and fallback dialog tests | All three dialog test modules ran in the full suite; fallback-selection regression tests cover the no-matplotlib branch. Matplotlib is now a test dependency but remains optional at plugin runtime. |
| Workflow YAML and contract checks | All three workflow files parse; release packaging, one tag trigger, pinned Python, least-privilege permissions, blocking QGIS E2E behavior, the real-QGIS integration tier, and pinned QGIS 3/4 container images are covered by tests. |
| Qt/QGIS API name probe in QGIS 4.0.3 | All 40 extracted Qt/QGIS attribute chains resolved. Common `QVariant` field types also worked with a QGIS memory vector layer. |
| Static analysis | Pyflakes reported no undefined names. It did report unused imports/locals and f-strings without placeholders; these are low-priority cleanup/review leads, not confirmed defects by themselves. |

The four standard-suite skips were:

- The three real-QGIS integration tests and packaged-plugin E2E test are skipped inside the unit-test process because it installs QGIS stubs. Separate QGIS 4.0.3 runs exercised all three integration tests and the lifecycle E2E.

Reproduce the core checks from the repository root:

```powershell
.venv\Scripts\python.exe -m pytest -rs -q -p no:cacheprovider --cov=Delft3DFileManager --cov-branch --cov-report=term-missing --cov-fail-under=55
& "$env:ProgramFiles\QGIS 4.0.3\bin\python-qgis.bat" -m pytest --confcutdir=tests\integration tests\integration -m qgis_runtime -q
& "$env:ProgramFiles\QGIS 4.0.3\bin\python-qgis.bat" -m pytest --confcutdir=tests\e2e tests\e2e -m e2e -q
```

The QGIS launcher path is machine-specific. The QGIS 3.34.13 and 3.44.6 directories present during this audit did not contain `python-qgis.bat`; therefore, local real-QGIS validation was performed on QGIS 4.0.3 only.

## Prioritized findings

### PKG-01 — Release ZIP omits the bundled guide

- **Severity:** High
- **Confidence:** High — source/workflow mismatch is explicit.
- **Status:** Resolved in the working tree.
- **Original evidence:** [`open_guide`](../Delft3DFileManager/Delft3DFileManager.py#L904) constructs `README.md` relative to the installed plugin directory. The local packager adds the repository README as `Delft3DFileManager/README.md` ([`build_plugin.py`](../build_plugin.py#L34)), but the release workflow originally zipped only the plugin directory.
- **Impact:** A plugin installed from the GitHub Release ZIP cannot display its guide; the UI falls into its “guide unavailable” path.
- **Resolution:** The release job now invokes `build_plugin.py`, the same packager used by the passing QGIS E2E test. A workflow-contract test prevents bypassing that packager; the E2E archive assertion verifies the README entry.

### CI-01 — Release workflow runs for both tag push and release creation

- **Severity:** Medium
- **Confidence:** High that duplicate workflow runs can be triggered; the resulting asset collision depends on release timing/action behavior.
- **Status:** Resolved in the working tree.
- **Original evidence:** [`build.yml`](../.github/workflows/build.yml#L1) listened to both `push` for `v*` tags and `release: created`, allowing duplicate builds and uploads.
- **Impact:** Creating and publishing a tagged release can launch two builds and two release-asset uploads. Depending on ordering, this wastes CI capacity or causes a duplicate-asset upload failure.
- **Resolution:** The workflow now triggers only on `v*` tag pushes; the release action creates or updates the associated GitHub Release from that run.

### CI-02 — Release test uses a floating Python version

- **Severity:** Medium
- **Confidence:** High.
- **Status:** Resolved in the working tree.
- **Original evidence:** The release workflow used `python-version: "3.x"` while the normal test workflow explicitly tests Python 3.10–3.12.
- **Impact:** A new Python release can become the release gate before the project has tested or certified it, even when the regular test matrix remains green.
- **Resolution:** The release test is pinned to Python 3.12, the newest version in the regular CI matrix. A workflow-contract test protects the pin.

### CI-03 — Build workflow grants write access to jobs that do not need it

- **Severity:** Low
- **Confidence:** High.
- **Status:** Resolved in the working tree.
- **Original evidence:** [`build.yml`](../.github/workflows/build.yml#L8) granted `contents: write` at workflow scope, including the test and build jobs.
- **Impact:** A compromised or misbehaving action in a non-publishing job receives broader repository permissions than its task requires.
- **Resolution:** Workflow-level permissions are now `contents: read`; only the release job receives `contents: write`. A workflow-contract test checks the scope.

### TEST-01 — Unit coverage relies on QGIS stubs and is not equivalent to runtime coverage

- **Severity:** Medium
- **Confidence:** High.
- **Status:** Partially addressed.
- **Evidence:** [`tests/conftest.py`](../tests/conftest.py#L1) installs QGIS mocks for the standard suite; [`fixtures_qgis_mocks.py`](../tests/fixtures_qgis_mocks.py#L3) builds those mocks with `MagicMock`. Real-QGIS tests exercise bridge import/export ([`test_qgis_runtime.py`](../tests/integration/test_qgis_runtime.py#L45)), partitioned mesh grouping ([`test_qgis_runtime.py`](../tests/integration/test_qgis_runtime.py#L102)), and numeric values from a valid UGRID dataset ([`test_qgis_runtime.py`](../tests/integration/test_qgis_runtime.py#L151)). The blocking PR workflow runs this integration tier and the packaged-plugin lifecycle test against pinned QGIS 3.40.15 and 4.0.3 images ([`qgis-e2e.yml`](../.github/workflows/qgis-e2e.yml#L26)).
- **Impact:** Incorrect QGIS API names, signatures, provider behavior, or version-specific behavior can pass the bulk unit suite. The current real-runtime tests cover only a small fraction of the plugin’s import, mesh, dataset, and export surface.
- **Resolution:** The blocking PR job now runs the integration tier and packaged-plugin lifecycle in pinned QGIS 3.40.15 and QGIS 4.0.3 containers. All three integration tests passed locally on QGIS 4.0.3, including reading known Bed Elevation values from a complete UGRID fixture.
- **Remaining:** The updated GitHub matrix has not yet run. Runtime coverage remains narrow and does not yet test the complete UGRID import flow, partition ownership masking, 1D MAP/HIS, restart, or broader exports.
- **Fixture caveat:** The minimal estuary partitions expose `Mesh2d_face_nodes` as a QGIS dataset group, so a nonzero group count alone does not prove that `mesh2d_s1` was loaded. The numeric dataset test uses the complete `Waal_z_net.nc` fixture instead.

### TEST-02 — Optional matplotlib branches are skipped in the normal test environment

- **Severity:** Low to Medium
- **Confidence:** High.
- **Status:** Resolved in the working tree.
- **Evidence:** `matplotlib` is imported by the cross-section, HIS, and 1D result dialogs and is now installed by [`requirements-test.txt`](../requirements-test.txt). The README documents that plotting has a fallback at runtime ([`README.md`](../README.md#L1116)).
- **Impact:** The plugin still permits running without matplotlib, but CI now installs it so the plotting tests are executed. Tests force each fallback factory branch, and the README documents the optional runtime dependency.
- **Resolution:** Added matplotlib to `requirements-test.txt`, added fallback-selection tests for all three dialog modules, and documented the test/runtime dependency distinction.

### COMPAT-01 — QGIS 3.0 was advertised despite validation only at QGIS 3.40

- **Severity:** Medium
- **Confidence:** Medium — the declared floor and validation gap are confirmed; the exact oldest working QGIS release remains unverified.
- **Status:** Addressed conservatively; reassess only if older QGIS releases are to be supported.
- **Evidence:** [`metadata.txt`](../Delft3DFileManager/metadata.txt#L3) now declares `qgisMinimumVersion=3.40`, matching the QGIS 3.40.15 runtime configured in the blocking E2E workflow. The standard Python test matrix remains Python 3.10–3.12 ([`test.yml`](../.github/workflows/test.yml#L13)); QGIS 4.0.3 runtime and package smoke tests passed locally.
- **Impact:** Older, unvalidated QGIS 3 versions are no longer advertised as supported.
- **Resolution:** Raised the declared floor to QGIS 3.40 and aligned the README and plugin `about` text. QGIS 4 remains supported; CI coverage beyond the tested QGIS 3.40.15 and local QGIS 4.0.3 smoke tests remains limited.

### DOC-01 — README release example is stale

- **Severity:** Low
- **Confidence:** High.
- **Status:** Resolved in the working tree.
- **Evidence:** The README now uses `v11.8.2`, matching plugin metadata. A contract test checks that the documented tag matches the metadata version.
- **Resolution:** Updated the example and added the version-sync test.

### FROUDE-01 — Froude selection and sidecar topology handling are incorrect for valid MAP files

- **Severity:** Medium
- **Confidence:** High — both failures were reproduced with focused NetCDF fixtures.
- **Status:** Resolved in the working tree.
- **Evidence:** When directional components appear before `mesh2d_ucmag`, generic “velocity” matching selected `mesh2d_ucx`; a fixture expected Froude values `1.5660` and `3.1321` but produced `0.4789` and `0.9578`. A valid topology named `Mesh2d` was not copied because the sidecar hardcoded lowercase names.
- **Impact:** Froude calculations could use one directional component instead of velocity magnitude, and sidecars for capitalized UGRID topology names could be unusable or lack their referenced coordinate/connectivity data.
- **Resolution:** Apply explicit alias priority and exclude directional components from the generic velocity fallback. Discover and preserve the source topology name, referenced topology variables/dimensions, face coordinates, and fill values in the sidecar. Regression tests cover component ordering and a capitalized topology.

### GRID-01 — Orthogonality geometry calculations are scale-dependent

- **Severity:** Medium
- **Confidence:** High — reproduced with deterministic coordinate fixtures.
- **Status:** Resolved in the working tree.
- **Evidence:** The circumcenter formula subtracted squared absolute coordinates, losing the `0.5` offset for a unit triangle translated to coordinates near `1e8`. Separately, comparing a length-product denominator against the absolute machine epsilon classified a perfectly orthogonal mesh scaled to `1e-10` as cosine `1.0`.
- **Impact:** Mesh quality results could become inaccurate for large coordinate origins or small coordinate scales, despite unchanged mesh geometry.
- **Resolution:** Solve for circumcenter offsets relative to a face vertex and normalize edge and center-link vectors before taking their dot product. Added regression tests for large coordinate offsets and small-scale orthogonal meshes.

### M2D-01 — Face count does not establish active-mesh identity

- **Severity:** Medium
- **Confidence:** High — the importer uses the M2D array and active mesh topology without comparing a mesh identifier or face ordering.
- **Status:** Documented limitation; correct association still depends on selecting the exact source mesh.
- **Evidence:** [`create_m2d_cell_vector_sidecar`](../Delft3DFileManager/m2d_cell_vector.py) checks that the one-dimensional data array length equals the active mesh face count, then pairs values with that mesh's topology. The README already instructed users to activate the matching mesh but did not make clear that equal face counts cannot detect a different grid.
- **Impact:** Importing values against a different mesh with the same number of faces can silently assign values to the wrong cells.
- **Resolution:** Clarified the README that the importer validates face count only and users must confirm the exact source mesh and face ordering. Automatic verification requires a stable grid identifier or topology carried by the M2D input.

## Coverage and untested behavior

The updated branch-aware suite reports **61.68% total coverage**. Coverage is not a correctness score, but it identifies a large unexercised surface that deserves targeted scenarios:

- `Delft3DFileManager.py`: **56%**. Large unexecuted regions include the 2D slice workflow (approximately lines 2667–3596), HIS and 1D result plumbing (4211–5003), restart import/prompt paths, HIS observation-layer creation, and substantial 1D network/trachytope GUI and export paths (roughly 12958–13669, 14292–14588).
- `cross_section_profile_dialog.py`: **50%**.
- `one_d_results_dialog.py`: **52%**.
- `his_timeseries_dialog.py`: **54%**.
- `bed_level_dialog.py`: **43%**.
- Better-covered helper modules include `grid_orthogonality.py` (93%), `mesh_difference.py` (93%), `large_map_reader.py` (87%), and `one_d_results.py` (87%); these still have uncovered branches.

High-value test additions for future sessions:

1. Exercise both success and malformed/missing-input paths for each importer, including nested MDU/EXT/INI references and case-insensitive extensions.
2. Cover 2D slice variable/location selection, empty datasets, time selection, and sampling at mesh points.
3. Cover partitioned UGRID and restart inputs, including missing sidecars, ghost/owner behavior, dataset synchronization, and partial partition selection.
4. Cover HIS station selection and 1D MAP result variables, time axes, and plotting/fallback behavior.
5. Cover export overwrite/cancel/error paths and round-trip representative bridge, fixed-weir, polyline, and point-cloud formats.
6. Exercise plugin load/unload cleanup after open dialogs, active map tools, and interrupted background work.

These are coverage-driven priorities; they are not assertions that each listed behavior is currently broken.

## Targeted follow-up reviews

- `sediment.py`: Reviewed the parser and its focused tests; no confirmed defect was reproduced. The repository has no checked-in `.sed` sample fixture, so compatibility with additional real-world dialects remains unverified.
- `mesh_difference.py`: Reviewed the temporal matching, scalar/vector handling, active-face masking, topology validation, and output cleanup paths. Its unit tests cover these cases; a real-QGIS provider round trip for the generated difference file remains a useful integration test.
- `mesh_edge_paths.py` and `mesh_polyline_capture.py`: Reviewed normalization, deterministic routing, undo, hover preview, and cleanup paths. A QGIS 4.0.3 probe confirmed `layersWillBeRemoved` passes string layer IDs as expected; full interactive capture has not been exercised on a real canvas.
- `m2d_cell_vector.py`: Confirmed the open mesh-identity limitation recorded as **M2D-01**; otherwise, the sidecar creation and face-count checks have focused tests.

## Static-analysis follow-up

Pyflakes found no undefined names. Unused imports, unused locals (including `normalized_branch_lookup` and two NetCDF variable handles), and f-strings without placeholders were also reported. Review those in context before changing them: some may be intentional API handles or stale code, and lint output alone does not establish a user-visible defect.

## Suggested order for continuation

1. Review and commit the current Froude/grid fixes and version bump; prior packaging, support-floor, plotting-test, README, and QGIS CI changes are already committed.
2. Verify the first GitHub run of the QGIS 3/4 CI matrix, then expand real-QGIS coverage from the current tests, beginning with partition ownership and result viewers (**TEST-01**).
3. Continue the feature-by-feature review using the coverage hotspots above; record newly confirmed issues with a reproduction or a focused test before treating them as bugs.

## Audit boundaries

- The Froude/grid fixes, QGIS dataset-value assertions, and 11.8.2 version bump are in the working tree and have not been committed or released.
- The broad functional review of every importer/exporter and GUI workflow is not complete. The earlier parallel review agents were cancelled before returning findings; their work is not represented here.
- Real-QGIS execution was confirmed locally on QGIS 4.0.3; the blocking CI matrix is configured for QGIS 3.40.15 and QGIS 4.0.3 but has not been triggered against GitHub.
- No release was created, and no workflow was triggered against GitHub during this review.
