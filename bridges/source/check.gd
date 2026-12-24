extends SceneTree
func _init():
	await process_frame
	for k in JSON.parse_string(FileAccess.get_file_as_string("res://bridges/bridges.json")):
		var b=load("res://bridges/%s/%s.tscn"%[k,k]).instantiate(); root.add_child(b); await process_frame
		var bad=[]; var n=0
		for l in ["LOD0","LOD1","LOD2"]:
			for m in b.get_node(l).find_children("*","MeshInstance3D",true,false):
				for i in m.mesh.get_surface_count():
					n+=1; var nm=m.mesh.surface_get_material(i).resource_name; var o=m.get_surface_override_material(i)
					if nm in ["lamp","beacon","glass"]: continue
					if not (o is ShaderMaterial): bad.append(l+":"+nm); continue
					for t in ["albedo_tex","normal_tex","orm_tex","grunge_tex","rust_tex"]:
						if o.get_shader_parameter(t)==null: bad.append(nm+"/"+t)
					if not (m.mesh.surface_get_format(i) & Mesh.ARRAY_FORMAT_CUSTOM0): bad.append(l+":"+nm+" no custom0")
		print(k," surfaces ",n," shapes ",b.find_children("*","CollisionShape3D",true,false).size()," problems ",bad); b.free()
	quit()
