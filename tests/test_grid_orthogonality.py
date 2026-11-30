import numpy as np
import pytest

from Delft3DFileManager.Delft3DFileManager import Delft3DFileManager
from Delft3DFileManager.grid_orthogonality import (
    _face_circumcenter,
    edge_orthogonality,
    face_orthogonality,
    maximum_orthogonality,
    mesh_properties,
    orthogonality_cosines,
)


class _NativeMesh:
    pass


class _NativeMeshLayer:
    def nativeMesh(self):
        return _NativeMesh()


def test_qgis_native_mesh_accessor_is_supported():
    mesh = Delft3DFileManager._native_mesh(_NativeMeshLayer())

    assert isinstance(mesh, _NativeMesh)


class _ProviderMesh:
    def __init__(self):
        self.vertices_data = [(0.0, 0.0), (1.0, 0.0)]
        self.faces_data = [(0, 1, 0)]

    def vertexCount(self):
        return len(self.vertices_data)

    def vertex(self, index):
        return self.vertices_data[index]

    def faceCount(self):
        return len(self.faces_data)

    def face(self, index):
        return self.faces_data[index]


def test_indexed_mesh_topology_is_supported():
    vertices, faces = Delft3DFileManager._mesh_vertices_faces(_ProviderMesh())

    assert vertices == [(0.0, 0.0), (1.0, 0.0)]
    assert faces == [(0, 1, 0)]


def _two_cell_mesh():
    return (
        np.array([0.0, 1.0, 1.0, 0.0, 2.0]),
        np.array([0.0, 0.0, 1.0, 1.0, 0.0]),
        [(0, 1, 2, 3), (1, 4, 2)],
    )


def test_orthogonal_shared_edge_has_near_zero_cosine():
    node_x, node_y, faces = _two_cell_mesh()

    results = edge_orthogonality(node_x, node_y, faces)

    assert len(results) == 1
    assert results[0][:4] == (1, 2, 0, 1)
    assert results[0][-1] == pytest.approx(0.0, abs=1e-12)
    assert maximum_orthogonality(node_x, node_y, faces) == pytest.approx(0.0, abs=1e-12)


def test_circumcenter_is_stable_for_large_coordinate_offsets():
    offset = 1e8
    points = np.array(
        [
            [offset, offset],
            [offset + 1.0, offset],
            [offset + 1.0, offset + 1.0],
        ]
    )

    assert _face_circumcenter(points) == pytest.approx(
        [offset + 0.5, offset + 0.5],
        abs=2e-8,
    )


def test_orthogonality_is_scale_independent_for_small_meshes():
    node_x, node_y, faces = _two_cell_mesh()

    results = edge_orthogonality(node_x * 1e-10, node_y * 1e-10, faces)

    assert results[0][-1] == pytest.approx(0.0, abs=1e-12)


def test_face_values_use_worst_adjacent_internal_edge():
    node_x, node_y, faces = _two_cell_mesh()
    edge_results = edge_orthogonality(node_x, node_y, faces)

    assert face_orthogonality(faces, edge_results) == pytest.approx([0.0, 0.0], abs=1e-12)


def test_single_face_has_no_orthogonality_metric():
    with pytest.raises(ValueError, match="two faces"):
        orthogonality_cosines(
            np.array([0.0, 1.0, 0.0]),
            np.array([0.0, 0.0, 1.0]),
            [(0, 1, 2)],
        )


def test_degenerate_face_is_rejected():
    with pytest.raises(ValueError, match="degenerate"):
        orthogonality_cosines(
            np.array([0.0, 1.0, 2.0, 3.0]),
            np.array([0.0, 0.0, 0.0, 1.0]),
            [(0, 1, 2), (1, 3, 2)],
        )


def test_invalid_node_reference_is_rejected():
    with pytest.raises(ValueError, match="outside"):
        edge_orthogonality(
            np.array([0.0, 1.0, 0.0]),
            np.array([0.0, 0.0, 1.0]),
            [(0, 1, 2), (1, 3, 2)],
        )


def test_repeated_node_in_face_is_rejected():
    with pytest.raises(ValueError, match="zero-length"):
        edge_orthogonality(
            np.array([0.0, 1.0, 0.0, 1.0]),
            np.array([0.0, 0.0, 1.0, 1.0]),
            [(0, 1, 2), (1, 2, 2, 3)],
        )


def test_zero_length_face_center_link_uses_worst_case_sentinel():
    node_x = np.array([0.0, 1.0, 1.0, 0.0])
    node_y = np.array([0.0, 0.0, 1.0, 1.0])

    values = orthogonality_cosines(node_x, node_y, [(0, 1, 2), (0, 1, 2)])

    assert values.tolist() == [1.0, 1.0, 1.0]


def test_mesh_properties_classifies_neighbors_components_and_dual_links():
    node_x = np.array([0.0, 1.0, 1.0, 0.0, 3.0, 4.0, 3.0])
    node_y = np.array([0.0, 0.0, 1.0, 1.0, 0.0, 0.0, 1.0])
    faces = [(0, 1, 2, 3), (1, 4, 5, 2), (4, 5, 6)]

    properties = mesh_properties(node_x, node_y, faces)

    assert properties["neighbor_counts"].tolist() == [1, 2, 1]
    assert properties["component_ids"].tolist() == [0, 0, 0]
    assert properties["boundary_flags"].tolist() == [True, True, True]
    assert len(properties["dual_links"]) == 2
    assert len(properties["edges"]) == 9


def test_mesh_properties_preserves_disconnected_components():
    node_x = np.array([0.0, 1.0, 0.0, 3.0, 4.0, 3.0])
    node_y = np.array([0.0, 0.0, 1.0, 0.0, 0.0, 1.0])
    faces = [(0, 1, 2), (3, 4, 5)]

    properties = mesh_properties(node_x, node_y, faces)

    assert properties["neighbor_counts"].tolist() == [0, 0]
    assert properties["component_ids"].tolist() == [0, 1]
    assert properties["dual_links"] == []


def test_mesh_properties_flags_nonmanifold_shared_edge():
    node_x = np.array([0.0, 1.0, 0.0, 0.0, 1.0])
    node_y = np.array([0.0, 0.0, 1.0, -1.0, 1.0])
    faces = [(0, 1, 2), (1, 0, 3), (0, 1, 4)]

    properties = mesh_properties(node_x, node_y, faces)

    assert properties["neighbor_counts"].tolist() == [2, 2, 2]
    assert properties["nonmanifold_flags"].tolist() == [True, True, True]
    assert sum(edge["nonmanifold"] for edge in properties["edges"]) == 1


def test_mesh_properties_edge_orthogonality_only_skips_optional_properties():
    node_x, node_y, faces = _two_cell_mesh()

    properties = mesh_properties(
        node_x,
        node_y,
        faces,
        compute_connectivity=False,
        compute_face_quality=False,
        compute_dual_links=False,
    )

    assert len(properties["edges"]) == 6
    assert properties["dual_links"] == []
    assert properties["neighbor_counts"].size == 0
    assert np.isnan(properties["face_orthogonality"]).all()


def test_mesh_properties_face_quality_without_connectivity_keeps_face_values():
    node_x, node_y, faces = _two_cell_mesh()

    properties = mesh_properties(
        node_x,
        node_y,
        faces,
        compute_connectivity=False,
        compute_face_quality=True,
        compute_dual_links=False,
    )

    assert properties["face_orthogonality"].shape == (len(faces),)
    assert properties["neighbor_counts"].size == 0


def test_mesh_properties_uses_supplied_face_centers():
    node_x, node_y, faces = _two_cell_mesh()
    supplied_centers = np.array([[10.0, 20.0], [30.0, 40.0]])

    properties = mesh_properties(
        node_x,
        node_y,
        faces,
        face_centers=supplied_centers,
        compute_connectivity=False,
        compute_face_quality=False,
    )

    np.testing.assert_array_equal(properties["centers"], supplied_centers)


def test_mesh_properties_rejects_invalid_supplied_face_centers():
    node_x, node_y, faces = _two_cell_mesh()

    with pytest.raises(ValueError, match="shape"):
        mesh_properties(node_x, node_y, faces, face_centers=np.zeros((1, 2)))

    with pytest.raises(ValueError, match="finite"):
        mesh_properties(
            node_x,
            node_y,
            faces,
            face_centers=np.array([[0.0, 0.0], [np.nan, 1.0]]),
        )
