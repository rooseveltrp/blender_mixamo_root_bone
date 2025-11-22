bl_info = {
    "name": "Mixamo Root Bone",
    "author": "Roosevelt Purification",
    "version": (1, 0),
    "blender": (4, 4, 0),
    "location": "View3D > UI > Mixamo",
    "description": "Adds a root bone to Mixamo rigs",
    "warning": "",
    "doc_url": "",
    "category": "Rigging",
}

import bpy
import math

class OBJECT_OT_add_mixamo_root(bpy.types.Operator):
    """Add a root bone to the active Mixamo armature"""
    bl_idname = "object.add_mixamo_root"
    bl_label = "Add Root Bone"
    bl_options = {'REGISTER', 'UNDO'}

    def execute(self, context):
        obj = context.active_object
        
        # Check if object is an armature
        if not obj or obj.type != 'ARMATURE':
            self.report({'ERROR'}, "Active object is not an armature")
            return {'CANCELLED'}
        
        # Switch to Edit Mode
        bpy.ops.object.mode_set(mode='EDIT')
        edit_bones = obj.data.edit_bones
        
        # Check for mixamorig:Hips
        hips_name = "mixamorig:Hips"
        if hips_name not in edit_bones:
            # Try searching for just "Hips" or other common variants if mixamorig prefix is missing
            if "Hips" in edit_bones:
                hips_name = "Hips"
            else:
                bpy.ops.object.mode_set(mode='OBJECT')
                self.report({'ERROR'}, f"Could not find '{hips_name}' bone")
                return {'CANCELLED'}
        
        hips_bone = edit_bones[hips_name]
        
        # Check if root already exists
        if "root" in edit_bones:
            root_bone = edit_bones["root"]
            # Check if hips is already parented to root
            if hips_bone.parent == root_bone:
                bpy.ops.object.mode_set(mode='OBJECT')
                self.report({'INFO'}, "Root bone already exists and is parent of Hips")
                return {'FINISHED'}
        else:
            # Create root bone
            root_bone = edit_bones.new("root")
            root_bone.head = (0, 0, 0)
            root_bone.tail = (0, 0, 10) # Small tail up Z axis
            root_bone.roll = 0
        
        # Parent Hips to Root
        hips_bone.parent = root_bone
        
        # Return to Object Mode
        bpy.ops.object.mode_set(mode='OBJECT')
        
        self.report({'INFO'}, "Root bone added successfully")
        return {'FINISHED'}

class VIEW3D_PT_mixamo_root(bpy.types.Panel):
    """Creates a Panel in the Object properties window"""
    bl_label = "Mixamo Root"
    bl_idname = "VIEW3D_PT_mixamo_root"
    bl_space_type = 'VIEW_3D'
    bl_region_type = 'UI'
    bl_category = "Mixamo"

    def draw(self, context):
        layout = self.layout
        obj = context.active_object

        row = layout.row()
        row.operator("object.add_mixamo_root")

def register():
    bpy.utils.register_class(OBJECT_OT_add_mixamo_root)
    bpy.utils.register_class(VIEW3D_PT_mixamo_root)

def unregister():
    bpy.utils.unregister_class(OBJECT_OT_add_mixamo_root)
    bpy.utils.unregister_class(VIEW3D_PT_mixamo_root)

if __name__ == "__main__":
    register()
