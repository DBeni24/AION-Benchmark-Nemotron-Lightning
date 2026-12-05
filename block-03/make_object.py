import bpy
import bmesh
from math import pi

def create_robot():
    """Create a blue, two-axle, four-wheeled robot vehicle based on object_reference.png.
    
    Object details from reference image:
    - Dark charcoal gray body (#2c3540)
    - Cyan window in cabin (#5ad1ff)
    - Medium blue main body (#1b60b0)
    - Two wheel assemblies (dark gray outer #1c212b, medium gray inner #9da4b0)
    - Four wheels: FL, FR, RL, RR
    - Vehicle is centered horizontally
    """
    # Clean up scene
    bpy.ops.object.select_all(action='SELECT')
    bpy.ops.object.delete()
    
    # Create main body (medium blue)
    bpy.ops.mesh.primitive_cube_add(size=2, location=(0, 0, 1))
    body = bpy.context.active_object
    body.name = "body"
    body.scale = (2, 1, 0.5)
    # Medium blue color
    body.data.materials.append(create_material((0.1, 0.38, 0.69)))  # #1b60b0
    
    # Create cabin (dark charcoal on top)
    bpy.ops.mesh.primitive_cube_add(size=1, location=(0, 0, 2.25))
    cabin = bpy.context.active_object
    cabin.name = "cabin"
    cabin.scale = (1.5, 1, 0.8)
    cabin.data.materials.append(create_material((0.17, 0.2, 0.25)))  # #2c3540
    
    # Add window to cabin (cyan)
    bpy.ops.mesh.primitive_cube_add(size=0.6, location=(0, 0, 2.5))
    window = bpy.context.active_object
    window.name = "window"
    window.scale = (0.8, 0.4, 0.2)
    window.data.materials.append(create_material((0.34, 0.82, 1.0)))  # #5ad1ff
    
    # Create wheels (4 wheels)
    wheel_positions = [
        (-1.5, -0.5, 0.25),  # wheel_FL
        (1.5, -0.5, 0.25),   # wheel_FR
        (-1.5, 0.5, 0.25),   # wheel_RL
        (1.5, 0.5, 0.25),    # wheel_RR
    ]
    
    wheel_names = ["wheel_FL", "wheel_FR", "wheel_RL", "wheel_RR"]
    
    for i, (pos, name) in enumerate(zip(wheel_positions, wheel_names)):
        # Outer wheel circle (dark gray)
        bpy.ops.mesh.primitive_cylinder_add(radius=0.4, depth=0.2, location=pos)
        wheel_outer = bpy.context.active_object
        wheel_outer.name = name
        wheel_outer.data.materials.append(create_material((0.1, 0.13, 0.17)))  # #1c212b
        
        # Inner wheel circle (medium gray)
        bpy.ops.mesh.primitive_cylinder_add(radius=0.2, depth=0.2, location=(pos[0], pos[1], pos[2] + 0.1))
        wheel_inner = bpy.context.active_object
        wheel_inner.name = name + "_inner"
        wheel_inner.data.materials.append(create_material((0.65, 0.65, 0.75)))  # #9da4b0
    
    # Create sensor
    bpy.ops.mesh.primitive_uv_sphere_add(radius=0.15, location=(0, 0, 2.6))
    sensor = bpy.context.active_object
    sensor.name = "sensor"
    sensor.data.materials.append(create_material((1.0, 0.0, 0.0)))  # red sensor
    
    return {"body": body, "cabin": cabin, "window": window, "sensor": sensor}

def create_material(color):
    """Create a material with the given RGB color tuple."""
    mat = bpy.data.materials.new(name="mat")
    mat.diffuse_color = (*color, 1.0)
    return mat

if __name__ == "__main__":
    create_robot()