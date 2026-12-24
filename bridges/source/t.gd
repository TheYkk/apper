extends SceneTree
func _init():
	var w=root; w.size=Vector2i(960,540)
	var env=WorldEnvironment.new(); var e=Environment.new(); e.background_mode=Environment.BG_SKY; e.sky=Sky.new(); e.sky.sky_material=ProceduralSkyMaterial.new(); e.tonemap_mode=Environment.TONE_MAPPER_AGX; env.environment=e; w.add_child(env)
	var s=DirectionalLight3D.new(); s.rotation_degrees=Vector3(-35,40,0); s.light_energy=1.4; w.add_child(s)
	var c=Camera3D.new(); c.far=60000; c.near=1; c.fov=50; w.add_child(c); c.current=true
	for k in JSON.parse_string(FileAccess.get_file_as_string("res://bridges/bridges.json")):
		var b=load("res://bridges/%s/%s.tscn"%[k,k]).instantiate(); w.add_child(b); await process_frame
		var bb=AABB(); var first=true; var noTex=[]
		for m in b.get_node("LOD0").find_children("*","MeshInstance3D",true,false):
			var a=m.global_transform*m.get_aabb(); bb=a if first else bb.merge(a); first=false
			for i in m.mesh.get_surface_count():
				var mt=m.mesh.surface_get_material(i); if mt.albedo_texture==null and not mt.resource_name in ["lamp","beacon","glass"]: noTex.append(mt.resource_name)
				if mt.albedo_texture and (not mt.normal_enabled or not mt.vertex_color_use_as_albedo): noTex.append("N:"+mt.resource_name)
		var shapes=b.find_children("*","CollisionShape3D",true,false).size(); var r=bb.size.x*.5
		var q=PhysicsRayQueryParameters3D.create(Vector3(bb.get_center().x+3,2000,0),Vector3(bb.get_center().x+3,-500,0)); await physics_frame; await physics_frame
		var hit=w.world_3d.direct_space_state.intersect_ray(q)
		print(k," size ",bb.size.round()," minY ",roundf(bb.position.y)," shapes ",shapes," rayY ",hit.get("position",Vector3.ZERO).y," missing ",noTex)
		var i=0
		for d in [[r*.9+40,1],[r+4000,8],[r+12000,20]]:
			c.fov=50.0/d[1]; c.position=Vector3(-r*.35,bb.end.y*.75+20+d[0]*.05,d[0]*.8); c.look_at(Vector3(0,bb.end.y*.35,0))
			for f in 3: await process_frame
			await RenderingServer.frame_post_draw
			w.get_texture().get_image().save_jpg("/home/user/br/ren/gd_%s_%d.jpg"%[k,i]); i+=1
		if k=="tower_bridge":
			for n in ["bascule_px","bascule_nx"]:
				for m in b.find_children(n,"",true,false): m.rotation.z=deg_to_rad(-70 if n=="bascule_px" else 70)
			c.fov=50; c.position=Vector3(-70,45,150); c.look_at(Vector3(0,28,0))
			for f in 3: await process_frame
			await RenderingServer.frame_post_draw
			w.get_texture().get_image().save_jpg("/home/user/br/ren/gd_open.jpg")
		b.queue_free(); await process_frame
	quit()
