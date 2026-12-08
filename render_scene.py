import bpy
import math

# Clear default scene
bpy.ops.object.select_all(action='SELECT')
bpy.ops.object.delete(use_global=False)

# Add a cube
bpy.ops.mesh.primitive_cube_add(size=2, location=(0, 0, 1))
cube = bpy.context.active_object

# Add keyframe animation: rotate 360 degrees
cube.rotation_euler = (0, 0, 0)
cube.keyframe_insert(data_path="rotation_euler", frame=1)
cube.rotation_euler = (0, 0, math.radians(360))
cube.keyframe_insert(data_path="rotation_euler", frame=300)

# Add camera
bpy.ops.object.camera_add(location=(7, -7, 5))
camera = bpy.context.active_object
camera.rotation_euler = (math.radians(60), 0, math.radians(45))
bpy.context.scene.camera = camera

# Add light
bpy.ops.object.light_add(type='SUN', location=(5, 5, 10))

# Render settings: 10 seconds, 30fps = 300 frames
scene = bpy.context.scene
scene.render.engine = 'BLENDER_EEVEE_NEXT'  # Blender 4.4 gamit ang bagong EEVEE
scene.render.resolution_x = 640   # Maliit para mabilis, mainam para sa test
scene.render.resolution_y = 360
scene.render.fps = 30
scene.frame_start = 1
scene.frame_end = 300
scene.render.filepath = '/github/workspace/output.mp4'
scene.render.image_settings.file_format = 'FFMPEG'
scene.render.ffmpeg.format = 'MPEG4'
scene.render.ffmpeg.codec = 'H264'

# Render
bpy.ops.render.render(animation=True)
