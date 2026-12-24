@tool
extends Node3D
## Switches the LOD0 / LOD1 / LOD2 children by camera distance.
## Also puts the layered materials from <bridge>/materials on every part (matched by name).
## Distances are measured from the edge of each part, so long decks swap correctly.
@export var lod1_distance := 1500.0
@export var lod2_distance := 8000.0

func _ready() -> void:
	_apply($LOD0, 0.0, lod1_distance)
	_apply($LOD1, lod1_distance, lod2_distance)
	_apply($LOD2, lod2_distance, 0.0)

func _apply(root: Node, from: float, to: float) -> void:
	for n in root.find_children("*", "GeometryInstance3D", true, false):
		var r: float = n.get_aabb().size.length() * 0.5
		if n is MeshInstance3D: _dress(n)
		n.visibility_range_begin = from + r if from > 0.0 else 0.0
		n.visibility_range_end = to + r if to > 0.0 else 0.0

func _dress(m: MeshInstance3D) -> void:
	var dir := scene_file_path.get_base_dir() + "/materials/"
	for i in m.mesh.get_surface_count():
		var src := m.mesh.surface_get_material(i)
		if src and ResourceLoader.exists(dir + src.resource_name + ".tres"):
			m.set_surface_override_material(i, load(dir + src.resource_name + ".tres"))
