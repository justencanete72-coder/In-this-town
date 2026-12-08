import bpy
import math
import os

# 1. Linisin ang default scene
bpy.ops.object.select_all(action='SELECT')
bpy.ops.object.delete(use_global=False)

# 2. Gumawa ng Cube
bpy.ops.mesh.primitive_cube_add(size=2, location=(0, 0, 1))
cube = bpy.context.active_object

# 3. I-animate ang Cube (iikot ng 360 degrees)
cube.rotation_euler = (0, 0, 0)
cube.keyframe_insert(data_path="rotation_euler", frame=1)
cube.rotation_euler = (0, 0, math.radians(360))
cube.keyframe_insert(data_path="rotation_euler", frame=300)

# 4. Maglagay ng Camera at Ilaw
bpy.ops.object.camera_add(location=(7, -7, 5))
camera = bpy.context.active_object
camera.rotation_euler = (math.radians(60), 0, math.radians(45))
bpy.context.scene.camera = camera
bpy.ops.object.light_add(type='SUN', location=(5, 5, 10))

# 5. Settings ng Video (10 seconds, 30fps = 300 frames)
scene = bpy.context.scene
scene.render.engine = 'CYCLES' # Ginawa nating CYCLES para iwas crash
scene.cycles.samples = 16      # Mabilis na render (16 samples lang)

scene.render.resolution_x = 640
scene.render.resolution_y = 360
scene.render.fps = 30
scene.frame_start = 1
scene.frame_end = 300

# 6. Output Settings (MP4)
scene.render.image_settings.file_format = 'FFMPEG'
scene.render.ffmpeg.format = 'MPEG4'
scene.render.ffmpeg.codec = 'H264'
scene.render.filepath = os.path.abspath('output.mp4')

# 7. Simulan ang Render
bpy.ops.render.render(animation=True)
