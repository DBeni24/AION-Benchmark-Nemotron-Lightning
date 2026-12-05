import bpy
import bmesh
from math import pi, sin, cos

def create_stylized_face():
    """Create a stylized human face based on face_reference.png.
    
    Face details from reference image:
    - Warm peach head oval (#D49A74)
    - White eyes with dark blue pupils (#2C3540)
    - Centered horizontal mouth (#6D2B31)
    - Animated blink and mouth movement
    - 1-48 frames at 24 fps
    - Separate mesh for head, eyes, mouth
    """
    # Clean up scene
    bpy.ops.object.select_all(action='SELECT')
    bpy.ops.object.delete()
    
    # Create head (warm peach oval)
    bpy.ops.mesh.primitive_uv_sphere_add(radius=1.5, location=(0, 0, 0))
    head = bpy.context.active_object
    head.name = "head"
    head.data.materials.append(create_material((0.83, 0.6, 0.46)))  # #D49A74 warm peach
    
    # Create eye_L
    bpy.ops.mesh.primitive_uv_sphere_add(radius=0.2, location=(-0.4, 0.3, 0.8))
    eye_L = bpy.context.active_object
    eye_L.name = "eye_L"
    eye_L.data.materials.append(create_material((1.0, 1.0, 1.0)))  # white sclera
    
    # Create pupil_L
    bpy.ops.mesh.primitive_uv_sphere_add(radius=0.08, location=(-0.4, 0.3, 0.85))
    pupil_L = bpy.context.active_object
    pupil_L.name = "pupil_L"
    pupil_L.data.materials.append(create_material((0.15, 0.23, 0.32)))  # #2C3540 dark blue-gray
    
    # Create eye_R
    bpy.ops.mesh.primitive_uv_sphere_add(radius=0.2, location=(0.4, 0.3, 0.8))
    eye_R = bpy.context.active_object
    eye_R.name = "eye_R"
    eye_R.data.materials.append(create_material((1.0, 1.0, 1.0)))
    
    # Create pupil_R
    bpy.ops.mesh.primitive_uv_sphere_add(radius=0.08, location=(0.4, 0.3, 0.85))
    pupil_R = bpy.context.active_object
    pupil_R.name = "pupil_R"
    pupil_R.data.materials.append(create_material((0.15, 0.23, 0.32)))
    
    # Create mouth (horizontal compressed oval)
    bpy.ops.mesh.primitive_uv_sphere_add(radius=0.1, location=(0, -0.2, 0.1))
    mouth = bpy.context.active_object
    mouth.name = "mouth"
    mouth.data.materials.append(create_material((0.43, 0.16, 0.19)))  # #6D2B31 maroon
    # Make it flatter
    mouth.scale = (1.5, 0.5, 1)
    
    # Create animation: blink and mouth movement
    # Animation over 48 frames at 24 fps = 2 seconds
    frame_count = 48
    fps = 24
    
    # Set up keyframes for blink (eyes close and open)
    for eye in [eye_L, eye_R]:
        eye.keyframe_insert(data_path="location", frame=1)
        # Blink: move eye downward to simulate closing
        eye.keyframe_insert(data_path="location", frame=12, location=eye.location - (0, 0, 0.3))
        # Open back
        eye.keyframe_insert(data_path="location", frame=24, location=eye.location)
        # Close again
        eye.keyframe_insert(data_path="location", frame=36, location=eye.location - (0, 0, 0.3))
        # Open final
        eye.keyframe_insert(data_path="location", frame=48, location=eye.location)
    
    # Keyframes for mouth movement
    # Mouth opens and closes
    mouth.keyframe_insert(data_path="scale", frame=1, value=(1.5, 0.5, 1))
    mouth.keyframe_insert(data_path="scale", frame=12, value=(1.5, 0.8, 1))  # opens
    mouth.keyframe_insert(data_path="scale", frame=24, value=(1.5, 0.5, 1))  # closes
    mouth.keyframe_insert(data_path="scale", frame=36, value=(1.5, 0.8, 1))  # opens
    mouth.keyframe_insert(data_path="scale", frame=48, value=(1.5, 0.5, 1))  # closes
    
    return {"head": head, "eye_L": eye_L, "pupil_L": pupil_L, 
            "eye_R": eye_R, "pupil_R": pupil_R, "mouth": mouth}

def create_material(color):
    """Create a material with the given RGB color tuple."""
    mat = bpy.data.materials.new(name="mat")
    mat.diffuse_color = (*color, 1.0)
    return mat

if __name__ == "__main__":
    create_stylized_face()