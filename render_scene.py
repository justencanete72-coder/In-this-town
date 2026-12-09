import bpy
import math
import os

# 1. Linisin ang default scene
bpy.ops.object.select_all(action='SELECT')
bpy.ops.object.delete(use_global=False)

# Helper para sa kulay
def make_mat(name, color):
    mat = bpy.data.materials.new(name=name)
    mat.use_nodes = True
    bsdf = mat.node_tree.nodes.get("Principled BSDF")
    bsdf.inputs['Base Color'].default_value = color
    return mat

# 2. Lupa (Grass) at Kalsada (Road)
bpy.ops.mesh.primitive_plane_add(size=60, location=(0, 0, 0))
ground = bpy.context.active_object
ground.data.materials.append(make_mat("Grass", (0.1, 0.5, 0.1, 1)))

bpy.ops.mesh.primitive_plane_add(size=6, location=(0, 0, 0.01))
road = bpy.context.active_object
road.scale = (1, 5, 1)
road.data.materials.append(make_mat("Road", (0.1, 0.1, 0.1, 1)))

# 3. City Hall (Gitna)
bpy.ops.mesh.primitive_cube_add(size=8, location=(0, 8, 4))
ch = bpy.context.active_object
ch.scale = (1, 1, 1.5)
ch.data.materials.append(make_mat("CityHall", (0.8, 0.8, 0.8, 1))) # Kulay puti/abo

# 4. Mga Gusali (Bahay)
for x in [-12, -6, 6, 12]:
    bpy.ops.mesh.primitive_cube_add(size=4, location=(x, -6, 2))
    b = bpy.context.active_object
    b.scale = (1, 1, 2)
    # Iba't ibang kulay
    color = (0.8, 0.2, 0.2, 1) if x < 0 else (0.2, 0.4, 0.8, 1)
    b.data.materials.append(make_mat(f"House_{x}", color))

# 5. Ilaw (Araw)
bpy.ops.object.light_add(type='SUN', location=(10, 10, 20))
bpy.context.active_object.data.energy = 3.0

# 6. Camera Setup
bpy.ops.object.camera_add(location=(0, -25, 25))
camera = bpy.context.active_object
bpy.context.scene.camera = camera

# I-animate ang Camera (1 minuto = 1800 frames)
# Shot 1: Aerial view (0 - 600 frames / 0 - 20s)
camera.location = (0, -25, 25)
camera.keyframe_insert(data_path="location", frame=1)
camera.location = (0, -10, 10)
camera.keyframe_insert(data_path="location", frame=600)

# Shot 2: Street level view (600 - 1200 frames / 20 - 40s)
camera.location = (-15, -15, 4)
camera.rotation_euler = (math.radians(75), 0, math.radians(-45))
camera.keyframe_insert(data_path="location", frame=600)
camera.keyframe_insert(data_path="rotation_euler", frame=600)

camera.location = (15, -15, 4)
camera.rotation_euler = (math.radians(75), 0, math.radians(45))
camera.keyframe_insert(data_path="location", frame=1200)
camera.keyframe_insert(data_path="rotation_euler", frame=1200)

# Shot 3: Wide shot ng City Hall (1200 - 1800 frames / 40 - 60s)
camera.location = (0, -20, 8)
camera.rotation_euler = (math.radians(80), 0, 0)
camera.keyframe_insert(data_path="location", frame=1200)
camera.keyframe_insert(data_path="rotation_euler", frame=1200)

camera.location = (0, -10, 15)
camera.rotation_euler = (math.radians(70), 0, 0)
camera.keyframe_insert(data_path="location", frame=1800)
camera.keyframe_insert(data_path="rotation_euler", frame=1800)

# 7. Render Settings (1 Minuto = 1800 frames)
scene = bpy.context.scene
scene.render.engine = 'CYCLES'
scene.cycles.samples = 16 
scene.render.resolution_x = 640
scene.render.resolution_y = 360
scene.render.fps = 30
scene.frame_start = 1
scene.frame_end = 1800 # <--- 1 Minute!

# 8. Output
scene.render.image_settings.file_format = 'FFMPEG'
scene.render.ffmpeg.format = 'MPEG4'
scene.render.ffmpeg.codec = 'H264'
scene.render.filepath = os.path.abspath('output.mp4')

# 9. Simulan ang Render
bpy.ops.render.render(animation=True)
