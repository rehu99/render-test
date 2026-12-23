import bpy, os

OUT = "/app/out"
os.makedirs(OUT, exist_ok=True)

# Clear default scene
bpy.ops.wm.read_factory_settings(use_empty=True)

# Camera
bpy.ops.object.camera_add(location=(0, -6, 3), rotation=(1.1, 0, 0))
bpy.context.scene.camera = bpy.context.object

# Light
bpy.ops.object.light_add(type='SUN', location=(4, -4, 6))
bpy.context.object.data.energy = 3.0

# A simple cube as the "business object"
bpy.ops.mesh.primitive_cube_add(size=2, location=(0, 0, 1))
cube = bpy.context.object

# Render settings: CPU Cycles, small size for a test
scene = bpy.context.scene
scene.render.engine = 'CYCLES'
scene.cycles.device = 'CPU'
scene.cycles.samples = 16
scene.render.resolution_x = 540
scene.render.resolution_y = 960
scene.render.image_settings.file_format = 'PNG'

# 24 frames, cube rotates
scene.frame_start = 1
scene.frame_end = 24
for f in range(1, 25):
    cube.rotation_euler[2] = (f / 24.0) * 3.14159
    cube.keyframe_insert(data_path="rotation_euler", frame=f)
    scene.frame_set(f)
    scene.render.filepath = os.path.join(OUT, f"frame_{f:04d}.png")
    bpy.ops.render.render(write_still=True)

print("RENDER OK")
