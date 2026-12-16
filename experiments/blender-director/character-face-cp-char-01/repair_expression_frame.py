import importlib, bpy
from pathlib import Path
from mathutils import Vector
ROOT=Path(r"C:\Projects\ai-serial-character-face-cp-char-01"); blend=ROOT/"results"/"cp-char-01.11"/"CHARACTER_MASTER_TEMPLATE_V2.blend"; out=ROOT/"results"/"cp-char-01.11"/"expression-grid"/"angry__i4__front.png"
def dyn(s,sym):
    for n in list(__import__('sys').modules):
        if n.endswith(s): return getattr(importlib.import_module(n),sym)
def look(o,t): o.rotation_euler=(Vector(t)-o.location).to_track_quat('-Z','Y').to_euler()
bpy.ops.preferences.addon_enable(module='bl_ext.user_default.mpfb'); bpy.ops.wm.open_mainfile(filepath=str(blend)); Face=dyn('mpfb.services.faceservice','FaceService'); m=bpy.data.objects['CP_CHAR_01_complete_character']; s=bpy.context.scene; s.render.engine='BLENDER_EEVEE_NEXT'; s.render.resolution_x=832; s.render.resolution_y=480; s.render.resolution_percentage=100; s.render.image_settings.file_format='PNG'; s.eevee.taa_render_samples=8; cam=s.camera; cam.location=(0,-2.35,1.65); cam.data.lens=88; look(cam,(0,0,1.52)); Face.clear_expression(m); Face.set_expression(m,{'browDownLeft':.7,'browDownRight':.7,'eyeSquintLeft':.3,'eyeSquintRight':.3,'mouthFrownLeft':.4,'mouthFrownRight':.4}); bpy.context.view_layer.update(); s.render.filepath=str(out); bpy.ops.render.render(write_still=True); print('REPAIRED',out)
