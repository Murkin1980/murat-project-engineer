"""Render CP-CHAR-01.11D quality controls from the v2 template."""
import importlib, os
from pathlib import Path
import bpy
from mathutils import Vector

ROOT=Path(r"C:\Projects\ai-serial-character-face-cp-char-01"); BLEND=ROOT/"results"/"cp-char-01.11"/"CHARACTER_MASTER_TEMPLATE_V2.blend"; OUT=ROOT/"results"/"cp-char-01.11"/"expression-grid"; OUT.mkdir(exist_ok=True)
MESH="CP_CHAR_01_complete_character"
def dyn(suffix,symbol):
    for n in list(__import__("sys").modules):
        if n.endswith(suffix): return getattr(importlib.import_module(n),symbol)
    raise RuntimeError(suffix)
def look(obj,t): obj.rotation_euler=(Vector(t)-obj.location).to_track_quat("-Z","Y").to_euler()
def main():
    bpy.ops.preferences.addon_enable(module="bl_ext.user_default.mpfb"); bpy.ops.wm.open_mainfile(filepath=str(BLEND)); Face=dyn("mpfb.services.faceservice","FaceService"); mesh=bpy.data.objects[MESH]; s=bpy.context.scene; s.render.engine="BLENDER_EEVEE_NEXT"; s.render.resolution_x=832; s.render.resolution_y=480; s.render.resolution_percentage=100; s.render.image_settings.file_format="PNG"; s.eevee.taa_render_samples=8
    cam=s.camera; presets={
      "neutral":{},"happy":{"cheekSquintLeft":.25,"cheekSquintRight":.25,"mouthSmileLeft":.35,"mouthSmileRight":.35},"sad":{"browInnerUp":.5,"mouthFrownLeft":.6,"mouthFrownRight":.6},"angry":{"browDownLeft":.7,"browDownRight":.7,"eyeSquintLeft":.3,"eyeSquintRight":.3,"mouthFrownLeft":.4,"mouthFrownRight":.4},"fear":{"browInnerUp":.8,"eyeWideLeft":.8,"eyeWideRight":.8,"mouthStretchLeft":.3,"mouthStretchRight":.3,"jawOpen":.2},"surprise":{"browInnerUp":.8,"eyeWideLeft":.8,"eyeWideRight":.8,"jawOpen":.35},"disgust":{"noseSneerLeft":.6,"noseSneerRight":.6,"cheekSquintLeft":.3,"cheekSquintRight":.3,"mouthFrownLeft":.4,"mouthFrownRight":.4},"confused":{"browDownLeft":.5,"browOuterUpRight":.4,"eyeLookInLeft":.2,"mouthLeft":.2},"tired":{"eyeSquintLeft":.4,"eyeSquintRight":.4,"mouthFrownLeft":.2,"mouthFrownRight":.2},"anxious":{"browInnerUp":.4,"browDownLeft":.3,"browDownRight":.3,"eyeWideLeft":.3,"eyeWideRight":.3,"mouthPressLeft":.3,"mouthPressRight":.3},"sleeping":{"eyeBlinkLeft":.95,"eyeBlinkRight":.95,"mouthClose":.2},"waking_up":{"eyeBlinkLeft":.15,"eyeBlinkRight":.15,"browInnerUp":.35,"eyeWideLeft":.25,"eyeWideRight":.25,"jawOpen":.2}}
    views={"front":((0,-2.35,1.65),(0,0,1.52)),"three_quarter":((1.15,-2.05,1.65),(0,0,1.52)),"profile":((2.35,0,1.65),(0,0,1.52))}; intensities=[0,.25,.5,.75,1]
    for vi,(vn,(loc,target)) in enumerate(views.items()):
        cam.location=loc; cam.data.lens=88; look(cam,target)
        for en,values in presets.items():
            for ii,intensity in enumerate(intensities):
                Face.clear_expression(mesh); Face.set_expression(mesh,{k:v*intensity for k,v in values.items()}); bpy.context.view_layer.update(); p=OUT/f"{en}__i{int(ii)}__{vn}.png"; 
                if p.exists() and not (en == "angry" and ii == 4 and vn == "front"): continue
                s.render.filepath=str(p); bpy.ops.render.render(write_still=True)
    print("EXPRESSION_GRID_DONE",len(presets)*len(intensities)*len(views))
if __name__=="__main__": main()
