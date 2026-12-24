extends SceneTree
# usage: --script shot.gd -- shots.json   [{out,bridge,cam,tgt,fov,sea}]
func _init():
	var S=JSON.parse_string(FileAccess.get_file_as_string(OS.get_cmdline_user_args()[0])); var w=root; w.size=Vector2i(1280,720); w.msaa_3d=Viewport.MSAA_4X
	var env=WorldEnvironment.new(); var e=Environment.new(); e.background_mode=Environment.BG_SKY; e.sky=Sky.new(); var sm=ProceduralSkyMaterial.new(); sm.sky_top_color=Color(.20,.38,.66); sm.sky_horizon_color=Color(.66,.74,.82); sm.ground_horizon_color=Color(.60,.67,.72); sm.ground_bottom_color=Color(.10,.13,.13); sm.sky_energy_multiplier=1.0; e.sky.sky_material=sm; e.tonemap_mode=Environment.TONE_MAPPER_AGX; e.tonemap_exposure=1.15; e.ssao_enabled=true; e.ssao_radius=2.5; e.ssao_intensity=2.0; e.ambient_light_source=Environment.AMBIENT_SOURCE_SKY; e.ambient_light_sky_contribution=1.0; e.ambient_light_energy=.75; e.fog_enabled=true; e.fog_mode=Environment.FOG_MODE_EXPONENTIAL; e.fog_density=.00006; e.fog_light_color=Color(.62,.70,.78); e.fog_sky_affect=0.0; env.environment=e; w.add_child(env)
	var s=DirectionalLight3D.new(); s.light_energy=2.1; s.light_color=Color(1,.93,.82); s.shadow_enabled=true; s.directional_shadow_max_distance=1500; s.shadow_bias=.06; s.shadow_normal_bias=1.2; w.add_child(s); RenderingServer.directional_shadow_atlas_set_size(8192,true)
	var sea=MeshInstance3D.new(); var pm=PlaneMesh.new(); pm.size=Vector2(60000,60000); sea.mesh=pm; var sh=Shader.new(); sh.code="shader_type spatial; uniform sampler2D g:repeat_enable,filter_linear_mipmap_anisotropic; varying vec3 p; void vertex(){p=VERTEX;} void fragment(){ vec2 a=(texture(g,p.xz/31.).rb+texture(g,p.zx/83.+.3).rb+texture(g,p.xz/240.).br)/3.; NORMAL_MAP=vec3(.5+(a-.42)*.30,1.); ALBEDO=vec3(.012,.05,.062); ROUGHNESS=.10; SPECULAR=.55;}"; var mt=ShaderMaterial.new(); mt.shader=sh; mt.set_shader_parameter("g",load("res://bridges/textures/grunge.png")); sea.material_override=mt; w.add_child(sea)
	await process_frame
	var c=Camera3D.new(); c.far=40000; c.near=.5; w.add_child(c); c.current=true; var cur=""; var b=null
	for q in S:
		if q.bridge!=cur:
			if b: b.free()
			b=load("res://bridges/%s/%s.tscn"%[q.bridge,q.bridge]).instantiate(); w.add_child(b); cur=q.bridge
		sea.visible=q.get("sea",true); s.rotation_degrees=Vector3(-q.get("el",36),q.get("az",35),0); c.fov=q.get("fov",50)
		c.position=Vector3(q.cam[0],q.cam[2],-q.cam[1]); c.look_at(Vector3(q.tgt[0],q.tgt[2],-q.tgt[1]))
		for f in 4: await process_frame
		await RenderingServer.frame_post_draw
		w.get_texture().get_image().save_jpg("/home/user/br/ren/%s.jpg"%q.out,.93)
	quit()
