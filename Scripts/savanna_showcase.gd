extends Node3D

# First visual benchmark: a broad, walkable African savanna vista.
# All environmental models are local files so the finished scene works offline.
const WORLD_SIZE := 420.0
const TERRAIN_RES := 120
const ASSET_TREE := "res://Assets/Models/umbrella_acacia_lod1.glb"
const ASSET_GRASS := "res://Assets/Models/savanna_grass_lod1.glb"
const ASSET_BUSH := "res://Assets/Models/savanna_thornbush_lod2.glb"
const ASSET_ROCK := "res://Assets/Models/kopje_boulder_cluster.glb"

var noise := FastNoiseLite.new()
var camera_pivot: Node3D
var camera: Camera3D
var drag_active := false
var last_pointer := Vector2.ZERO
var yaw := 0.0
var pitch := -0.22

func _ready() -> void:
	_setup_noise()
	_build_atmosphere()
	_build_terrain()
	_build_waterhole()
	_scatter_models()
	_build_camera()
	_build_hud()

func _setup_noise() -> void:
	noise.seed = 20261230
	noise.noise_type = FastNoiseLite.TYPE_SIMPLEX_SMOOTH
	noise.frequency = 0.0045
	noise.fractal_octaves = 4
	noise.fractal_lacunarity = 2.1
	noise.fractal_gain = 0.48

func _height(x: float, z: float) -> float:
	var broad := noise.get_noise_2d(x, z) * 10.0
	var detail := noise.get_noise_2d(x * 2.8 + 81.0, z * 2.8 - 39.0) * 1.25
	var ridge := maxf(0.0, noise.get_noise_2d(x * 0.55 - 140.0, z * 0.55 + 70.0)) * 15.0
	return broad + detail + ridge

func _build_terrain() -> void:
	var st := SurfaceTool.new()
	st.begin(Mesh.PRIMITIVE_TRIANGLES)
	var half := WORLD_SIZE * 0.5
	for z_i in range(TERRAIN_RES):
		for x_i in range(TERRAIN_RES):
			var x0 := -half + WORLD_SIZE * float(x_i) / TERRAIN_RES
			var x1 := -half + WORLD_SIZE * float(x_i + 1) / TERRAIN_RES
			var z0 := -half + WORLD_SIZE * float(z_i) / TERRAIN_RES
			var z1 := -half + WORLD_SIZE * float(z_i + 1) / TERRAIN_RES
			var a := Vector3(x0, _height(x0, z0), z0)
			var b := Vector3(x1, _height(x1, z0), z0)
			var c := Vector3(x0, _height(x0, z1), z1)
			var d := Vector3(x1, _height(x1, z1), z1)
			_add_terrain_vertex(st, a)
			_add_terrain_vertex(st, c)
			_add_terrain_vertex(st, b)
			_add_terrain_vertex(st, b)
			_add_terrain_vertex(st, c)
			_add_terrain_vertex(st, d)
	st.generate_normals()
	var mesh := st.commit()
	var terrain := MeshInstance3D.new()
	terrain.name = "Sculpted_Savanna_Terrain"
	terrain.mesh = mesh
	var ground := StandardMaterial3D.new()
	ground.vertex_color_use_as_albedo = true
	ground.roughness = 1.0
	ground.metallic = 0.0
	terrain.material_override = ground
	add_child(terrain)
	var body := StaticBody3D.new()
	body.name = "Terrain_Collision"
	var collision := CollisionShape3D.new()
	var shape := HeightMapShape3D.new()
	shape.map_width = TERRAIN_RES + 1
	shape.map_depth = TERRAIN_RES + 1
	var heights := PackedFloat32Array()
	for z_i in range(TERRAIN_RES + 1):
		for x_i in range(TERRAIN_RES + 1):
			var x := -half + WORLD_SIZE * float(x_i) / TERRAIN_RES
			var z := -half + WORLD_SIZE * float(z_i) / TERRAIN_RES
			heights.append(_height(x, z))
	shape.map_data = heights
	collision.shape = shape
	collision.position = Vector3(0, 0, 0)
	body.add_child(collision)
	add_child(body)

func _add_terrain_vertex(st: SurfaceTool, p: Vector3) -> void:
	var slope := 1.0 - clampf(p.y / 24.0, 0.0, 1.0)
	var variation := noise.get_noise_2d(p.x * 0.8, p.z * 0.8) * 0.045
	var dry_grass := Color(0.53, 0.43, 0.24)
	var sun_grass := Color(0.69, 0.56, 0.31)
	var earth := Color(0.35, 0.27, 0.18)
	var color := dry_grass.lerp(sun_grass, clampf(0.5 + variation * 5.0, 0.0, 1.0))
	if slope < 0.22:
		color = color.lerp(earth, 0.32)
	st.set_color(color)
	st.add_vertex(p)

func _build_atmosphere() -> void:
	var world := WorldEnvironment.new()
	var env := Environment.new()
	env.background_mode = Environment.BG_SKY
	var sky := Sky.new()
	var sky_mat := ProceduralSkyMaterial.new()
	sky_mat.sky_top_color = Color(0.16, 0.32, 0.48)
	sky_mat.sky_horizon_color = Color(0.82, 0.67, 0.46)
	sky_mat.ground_bottom_color = Color(0.18, 0.16, 0.12)
	sky_mat.ground_horizon_color = Color(0.55, 0.43, 0.29)
	sky.sky_material = sky_mat
	env.sky = sky
	env.ambient_light_source = Environment.AMBIENT_SOURCE_COLOR
	env.ambient_light_color = Color(0.68, 0.72, 0.75)
	env.ambient_light_energy = 0.55
	env.tonemap_mode = Environment.TONE_MAPPER_FILMIC
	env.fog_enabled = true
	env.fog_light_color = Color(0.78, 0.66, 0.49)
	env.fog_density = 0.0018
	world.environment = env
	add_child(world)
	var sun := DirectionalLight3D.new()
	sun.name = "Late_Afternoon_Sun"
	sun.rotation_degrees = Vector3(-42.0, -28.0, 0.0)
	sun.light_color = Color(1.0, 0.82, 0.61)
	sun.light_energy = 1.35
	sun.shadow_enabled = true
	sun.directional_shadow_max_distance = 180.0
	add_child(sun)

func _build_waterhole() -> void:
	var water := MeshInstance3D.new()
	water.name = "Savanna_Waterhole"
	var plane := PlaneMesh.new()
	plane.size = Vector2(34.0, 23.0)
	water.mesh = plane
	water.position = Vector3(0.0, 0.65, 0.0)
	var mat := StandardMaterial3D.new()
	mat.albedo_color = Color(0.10, 0.22, 0.23, 0.92)
	mat.roughness = 0.16
	mat.metallic = 0.12
	mat.transparency = BaseMaterial3D.TRANSPARENCY_ALPHA
	water.material_override = mat
	add_child(water)

func _load_model(path: String) -> PackedScene:
	if not ResourceLoader.exists(path):
		push_warning("Missing local model: " + path)
		return null
	var resource = load(path)
	if resource is PackedScene:
		return resource
	push_warning("Model did not import as a PackedScene: " + path)
	return null

func _scatter_models() -> void:
	var tree_scene := _load_model(ASSET_TREE)
	var grass_scene := _load_model(ASSET_GRASS)
	var bush_scene := _load_model(ASSET_BUSH)
	var rock_scene := _load_model(ASSET_ROCK)
	var rng := RandomNumberGenerator.new()
	rng.seed = 842019
	if tree_scene:
		for i in range(18):
			var x := rng.randf_range(-175.0, 175.0)
			var z := rng.randf_range(-175.0, 175.0)
			if Vector2(x / 1.4, z).length() < 26.0:
				continue
			var tree := tree_scene.instantiate() as Node3D
			tree.position = Vector3(x, _height(x, z), z)
			tree.rotation.y = rng.randf_range(0.0, TAU)
			var s := rng.randf_range(0.85, 1.3)
			tree.scale = Vector3.ONE * s
			add_child(tree)
	if grass_scene:
		for i in range(110):
			var x := rng.randf_range(-190.0, 190.0)
			var z := rng.randf_range(-190.0, 190.0)
			if Vector2(x, z).length() < 21.0:
				continue
			var grass := grass_scene.instantiate() as Node3D
			grass.position = Vector3(x, _height(x, z), z)
			grass.rotation.y = rng.randf_range(0.0, TAU)
			var s := rng.randf_range(0.65, 1.2)
			grass.scale = Vector3.ONE * s
			add_child(grass)
	if bush_scene:
		for i in range(24):
			var x := rng.randf_range(-170.0, 170.0)
			var z := rng.randf_range(-170.0, 170.0)
			var bush := bush_scene.instantiate() as Node3D
			bush.position = Vector3(x, _height(x, z), z)
			bush.rotation.y = rng.randf_range(0.0, TAU)
			add_child(bush)
	if rock_scene:
		for p in [Vector3(-44, 0, -54), Vector3(48, 0, -72), Vector3(112, 0, 24), Vector3(-130, 0, 62)]:
			var rock := rock_scene.instantiate() as Node3D
			rock.position = Vector3(p.x, _height(p.x, p.z), p.z)
			rock.rotation.y = rng.randf_range(0.0, TAU)
			add_child(rock)

func _build_camera() -> void:
	camera_pivot = Node3D.new()
	camera_pivot.name = "Showcase_Camera_Pivot"
	camera_pivot.position = Vector3(0.0, 8.0, 0.0)
	add_child(camera_pivot)
	camera = Camera3D.new()
	camera.position = Vector3(0.0, 12.0, 36.0)
	camera.fov = 66.0
	camera.far = 650.0
	camera.current = true
	camera_pivot.add_child(camera)
	camera.look_at(Vector3(0.0, 3.0, -18.0))

func _build_hud() -> void:
	var layer := CanvasLayer.new()
	add_child(layer)
	var label := Label.new()
	label.text = "WILDLANDS  |  SAVANNA SHOWCASE     DRAG TO LOOK"
	label.position = Vector2(22, 20)
	label.add_theme_font_size_override("font_size", 15)
	label.add_theme_color_override("font_color", Color(0.96, 0.88, 0.69))
	layer.add_child(label)

func _input(event: InputEvent) -> void:
	if event is InputEventScreenTouch:
		drag_active = event.pressed
		last_pointer = event.position
	elif event is InputEventScreenDrag and drag_active:
		_rotate_camera(event.position - last_pointer)
		last_pointer = event.position
	elif event is InputEventMouseButton and event.button_index == MOUSE_BUTTON_LEFT:
		drag_active = event.pressed
		last_pointer = event.position
	elif event is InputEventMouseMotion and drag_active:
		_rotate_camera(event.position - last_pointer)
		last_pointer = event.position

func _rotate_camera(delta: Vector2) -> void:
	yaw -= delta.x * 0.004
	pitch = clampf(pitch - delta.y * 0.003, -0.85, 0.18)
	camera_pivot.rotation = Vector3(pitch, yaw, 0.0)
