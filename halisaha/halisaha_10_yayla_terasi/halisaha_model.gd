@tool
extends Node3D
## Drop-in halı saha: switches detail levels by distance, stops the nets from
## casting solid shadows, and can turn the floodlights on at night.

@export var lod1_distance := 250.0: set = _set_lod1
@export var lod2_distance := 900.0: set = _set_lod2
## 0 = never hidden
@export var max_distance := 0.0: set = _set_max
@export var night := false: set = _set_night
## Spotlights are expensive, so the floodlights share at most this many.
@export_range(0, 64) var max_lights := 8: set = _set_max_lights
@export var light_energy := 12.0: set = _set_energy

func _set_lod1(v): lod1_distance = v; _apply()
func _set_lod2(v): lod2_distance = v; _apply()
func _set_max(v): max_distance = v; _apply()
func _set_night(v): night = v; _apply()
func _set_max_lights(v): max_lights = v; _apply()
func _set_energy(v): light_energy = v; _apply()

func _ready() -> void:
	_apply()

func _apply() -> void:
	if not is_node_ready():
		return
	var ranges := [[0.0, lod1_distance], [lod1_distance, lod2_distance], [lod2_distance, max_distance]]
	for i in 3:
		var level := get_node_or_null("LOD%d" % i)
		if level == null:
			continue
		for mesh: MeshInstance3D in level.find_children("*", "MeshInstance3D", true, false):
			mesh.visibility_range_begin = ranges[i][0]
			mesh.visibility_range_end = ranges[i][1]
			for s in mesh.mesh.get_surface_count():
				_fix_material(mesh, s)
	_lights()

func _fix_material(mesh: MeshInstance3D, s: int) -> void:
	var src := mesh.mesh.surface_get_material(s) as StandardMaterial3D
	if src == null:
		return
	if src.transparency == BaseMaterial3D.TRANSPARENCY_ALPHA_DEPTH_PRE_PASS:
		var m := src.duplicate() as StandardMaterial3D
		m.transparency = BaseMaterial3D.TRANSPARENCY_ALPHA
		mesh.set_surface_override_material(s, m)
	elif src.resource_name == "lamp":
		var m := src.duplicate() as StandardMaterial3D
		m.emission_enabled = night
		mesh.set_surface_override_material(s, m)

func _lights() -> void:
	var old := get_node_or_null("Floodlights")
	if old:
		remove_child(old)
		old.queue_free()
	var level := get_node_or_null("LOD0")
	if not night or max_lights == 0 or level == null:
		return
	var marks := level.find_children("light_*", "Node3D", true, false)
	var count := mini(max_lights, marks.size())
	var root := Node3D.new()
	root.name = "Floodlights"
	add_child(root)
	for i in count:
		var mark: Node3D = marks[int(i * marks.size() / float(count))]
		var spot := SpotLight3D.new()
		root.add_child(spot)
		spot.global_transform = mark.global_transform.orthonormalized()
		spot.spot_angle = 60.0
		spot.spot_range = 60.0
		spot.light_energy = light_energy
		spot.light_color = Color(1.0, 0.96, 0.9)
		spot.distance_fade_enabled = true
		spot.distance_fade_begin = lod2_distance
