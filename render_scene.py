import bpy
import math
import os

# 1. Linisin ang default scene
bpy.ops.object.select_all(action='SELECT')
bpy.ops.object.delete(use_global=False)

# Helper function para sa kulay (Materials)
def make_mat(name, color):
    mat = bpy.data.materials.new(name=name)
    mat.use_nodes = True
    bsdf = mat.node_tree.nodes.get("Principled BSDF")
    bsdf.inputs['Base Color'].default_value = color
    return mat

# 2. Lupa (Grass)
bpy.ops.mesh.primitive_plane_add(size=30, location=(0, 0, 0))
ground = bpy.context.active_object
ground.data.materials.append(make_mat("Grass", (0.1, 0.6, 0.1, 1)))

# 3. Kalsada (Road)
bpy.ops.mesh.primitive_plane_add(size=4, location=(0, 0, 0.01))
road = bpy.context.active_object
road.scale = (1, 3, 1) # Hahabaon natin ang kalsada
road.data.materials.append(make_mat("Road", (0.15, 0.15, 0.15, 1)))

# 4. Mga Gusali (Mga Bahay)
# Pula (Kaliwa)
bpy.ops.mesh.primitive_cube_add(size=2, location=(-4, 3, 1.5))
b1 = bpy.context.active_object
b1.scale = (1, 1, 3)
b1.data.materials.append(make_mat("Bldg1", (0.8, 0.2, 0.2, 1)))
# Asul (Kanana)
bpy.ops.mesh.primitive_cube_add(size=2, location=(4, 4, 2))
b2 = bpy.context.active_object
b2.scale = (1.5, 1, 4)
b2.data.materials.append(make_mat("Bldg2", (0.2, 0.4, 0.8, 1)))
# Dilaw (Kaliwa sa baba)
bpy.ops.mesh.primitive_cube_add(size=2, location=(-4, -3, 1))
b3 = bpy.context.active_object
b3.scale = (1, 1.5, 2)
b3.data.materials.append(make_mat("Bldg3", (0.8, 0.8, 0.2, 1)))

# 5. Ilaw (Araw)
bpy.ops.object.light_add(type='SUN', location=(5, 5, 10))
bpy.context.active_object.data.energy = 3.0

# 6. Camera (Aerial View)
bpy.ops.object.camera_add(location=(15, -15, 12))
camera = bpy.context.active_object
camera.rotation_euler = (math.radians(60), 0, math.radians(45))
bpy.context.scene.camera = camera

# 7. I-animate ang Camera (Dahan-dahang pag-galaw)
camera.location = (15, -15, 12)
camera.keyframe_insert(data_path="location", frame=1)
camera.location = (-10, -15, 12) # Gagalaw pakanan
camera.keyframe_insert(data_path="location", frame=300)

# 8. Render Settings
scene = bpy.context.scene
scene.render.engine = 'CYCLES'
scene.cycles.samples = 16 
scene.render.resolution_x = 640
scene.render.resolution_y = 360
scene.render.fps = 30
scene.frame_start = 1
scene.frame_end = 300

# 9. Output
scene.render.image_settings.file_format = 'FFMPEG'
scene.render.ffmpeg.format = 'MPEG4'
scene.render.ffmpeg.codec = 'H264'
scene.render.filepath = os.path.abspath('output.mp4')

# 10. Simulan ang render
bpy.ops.render.render(animation=True)
