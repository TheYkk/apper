@tool
class_name Landmark
extends Node3D
## Loads one landmark and switches between its three detail levels by camera distance.
## Set `id` to a folder name, for example "anitkabir". Distances scale with the size of the model.

const ROOT := "res://landmarks/"

@export var id := "":
	set(value):
		id = value
		if is_inside_tree():
			_build()
## Raise this to keep the detailed versions visible from further away.
@export_range(0.25, 8.0) var detail_distance := 1.0:
	set(value):
		detail_distance = value
		if is_inside_tree():
			_build()

func _ready() -> void:
	_build()

func _build() -> void:
	for child in get_children():
		if child.has_meta("landmark_lod"):
			child.free()
	if id.is_empty():
		return
	var ends: Array[float] = [0.0, 0.0, 0.0]
	for level in 3:
		var suffix := "" if level == 0 else "_lod%d" % level
		var scene := load("%s%s/%s%s.glb" % [ROOT, id, id, suffix]) as PackedScene
		if scene == null:
			push_error("Landmark not found: %s%s" % [id, suffix])
			return
		var node := scene.instantiate()
		node.set_meta("landmark_lod", level)
		var meshes := node.find_children("*", "MeshInstance3D", true, false)
		if node is MeshInstance3D:
			meshes.append(node)
		if level == 0:
			var radius: float = meshes[0].mesh.get_aabb().size.length() * 0.5
			ends = [radius * 5.0 * detail_distance, radius * 16.0 * detail_distance, 0.0]
		for mesh: MeshInstance3D in meshes:
			mesh.visibility_range_begin = 0.0 if level == 0 else ends[level - 1]
			mesh.visibility_range_end = ends[level]
			mesh.visibility_range_begin_margin = 0.0 if level == 0 else ends[level - 1] * 0.05
			mesh.visibility_range_end_margin = ends[level] * 0.05
		add_child(node)
