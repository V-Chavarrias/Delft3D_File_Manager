import numpy as np
from netCDF4 import Dataset

from Delft3DFileManager.froude import compute_froude_number, create_froude_sidecar


def _write_map(path, topology_name="mesh2d", include_velocity_components=False):
    with Dataset(str(path), "w") as dataset:
        dataset.createDimension("time", 2)
        dataset.createDimension("mesh2d_nNodes", 3)
        dataset.createDimension("mesh2d_nEdges", 2)
        dataset.createDimension("mesh2d_nFaces", 1)
        dataset.createDimension("mesh2d_nMax_face_nodes", 3)
        dataset.createDimension("Two", 2)
        topology = dataset.createVariable(topology_name, "i4")
        topology.cf_role = "mesh_topology"
        topology.topology_dimension = 2
        topology.node_dimension = "mesh2d_nNodes"
        topology.face_dimension = "mesh2d_nFaces"
        topology.max_face_nodes_dimension = "mesh2d_nMax_face_nodes"
        topology.node_coordinates = f"{topology_name}_node_x {topology_name}_node_y"
        topology.face_coordinates = f"{topology_name}_face_x {topology_name}_face_y"
        topology.face_node_connectivity = f"{topology_name}_face_nodes"
        dataset.createVariable(
            f"{topology_name}_node_x",
            "f8",
            ("mesh2d_nNodes",),
        )[:] = [0, 1, 0]
        dataset.createVariable(
            f"{topology_name}_node_y",
            "f8",
            ("mesh2d_nNodes",),
        )[:] = [0, 0, 1]
        dataset.createVariable(
            f"{topology_name}_edge_nodes",
            "i4",
            ("mesh2d_nEdges", "Two"),
        )[:] = [[0, 1], [1, 2]]
        face_nodes = dataset.createVariable(
            f"{topology_name}_face_nodes",
            "i4",
            ("mesh2d_nFaces", "mesh2d_nMax_face_nodes"),
            fill_value=-1,
        )
        face_nodes[:] = [[0, 1, 2]]
        for axis, values in (("x", [0.5]), ("y", [0.5])):
            dataset.createVariable(
                f"{topology_name}_face_{axis}",
                "f8",
                ("mesh2d_nFaces",),
            )[:] = values
        dataset.createVariable("time", "f8", ("time",))[:] = [0, 1]
        dataset.variables["time"].units = "seconds since 2000-01-01"
        dataset.createVariable("mesh2d_waterdepth", "f8", ("time", "mesh2d_nFaces"))[:] = [[4], [1]]
        if include_velocity_components:
            velocity_x = dataset.createVariable(
                "mesh2d_ucx",
                "f8",
                ("mesh2d_nFaces", "time"),
            )
            velocity_x.long_name = "x component of velocity"
            velocity_x[:] = [[3.0, 3.0]]
            velocity_y = dataset.createVariable(
                "mesh2d_ucy",
                "f8",
                ("mesh2d_nFaces", "time"),
            )
            velocity_y.long_name = "y component of velocity"
            velocity_y[:] = [[4.0, 4.0]]
        dataset.createVariable("mesh2d_ucmag", "f8", ("mesh2d_nFaces", "time"))[:] = [[9.81, 9.81]]


def test_compute_froude_number_uses_gravity_9_81():
    np.testing.assert_allclose(compute_froude_number([[4.0]], [[9.81]]), [[1.5660459763]])


def test_create_froude_sidecar_writes_time_face_field(tmp_path):
    source = tmp_path / "map.nc"
    output = tmp_path / "froude.nc"
    _write_map(source)

    assert create_froude_sidecar(source, output) == str(output.resolve())
    with Dataset(str(output)) as dataset:
        variable = dataset.variables["froude_number"]
        assert variable.dimensions == ("time", "mesh2d_nFaces")
        assert variable.location == "face"
        np.testing.assert_allclose(variable[:], [[1.5660459763], [3.1320919527]])


def test_create_froude_sidecar_prefers_velocity_magnitude(tmp_path):
    source = tmp_path / "components.nc"
    output = tmp_path / "froude.nc"
    _write_map(source, include_velocity_components=True)

    create_froude_sidecar(source, output)

    with Dataset(str(output)) as dataset:
        np.testing.assert_allclose(
            dataset.variables["froude_number"][:],
            [[1.5660459763], [3.1320919527]],
        )


def test_create_froude_sidecar_preserves_capitalized_ugrid_topology(tmp_path):
    source = tmp_path / "capitalized.nc"
    output = tmp_path / "froude.nc"
    _write_map(source, topology_name="Mesh2d")

    create_froude_sidecar(source, output)

    with Dataset(str(output)) as dataset:
        topology = dataset.variables["Mesh2d"]
        assert topology.cf_role == "mesh_topology"
        assert "Mesh2d_face_x" in dataset.variables
        assert "Mesh2d_face_y" in dataset.variables
        assert "Mesh2d_face_nodes" in dataset.variables
        assert dataset.variables["Mesh2d_face_nodes"]._FillValue == -1
        froude = dataset.variables["froude_number"]
        assert froude.mesh == "Mesh2d"
        assert froude.coordinates == "Mesh2d_face_x Mesh2d_face_y"