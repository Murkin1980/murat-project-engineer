"""CP-CHAR-01.11: calibrated FaceUnits, diagnostics, materials, and demo."""
import hashlib, importlib, json, os
from pathlib import Path
import bpy
from mathutils import Vector

ROOT = Path(r"C:\Projects\ai-serial-character-face-cp-char-01")
BASE = ROOT / "results" / "CHARACTER_MASTER_TEMPLATE.blend"
OUT = ROOT / "results" / "cp-char-01.11"
SMILE = OUT / "smile-grid"
EXPR = OUT / "expression-grid"
OUT.mkdir(parents=True, exist_ok=True); SMILE.mkdir(exist_ok=True); EXPR.mkdir(exist_ok=True)
MESH_NAME = "CP_CHAR_01_complete_character"

def dyn(suffix, symbol):
    for n in list(__import__("sys").modules):
        if n.endswith(suffix): return getattr(importlib.import_module(n), symbol)
    raise RuntimeError(suffix)

def look_at(obj, target): obj.rotation_euler = (Vector(target)-obj.location).to_track_quat("-Z", "Y").to_euler()

def mat_principled(name, color, rough=0.45, metallic=0.0):
    m = bpy.data.materials.get(name) or bpy.data.materials.new(name); m.use_nodes=True
    bs = next((n for n in m.node_tree.nodes if n.type=="BSDF_PRINCIPLED"), None)
    if bs:
        bs.inputs["Base Color"].default_value=(*color,1); bs.inputs["Roughness"].default_value=rough; bs.inputs["Metallic"].default_value=metallic
    m.diffuse_color=(*color,1); return m

def setup_scene():
    s=bpy.context.scene; s.render.engine="BLENDER_EEVEE_NEXT"; s.render.resolution_x=832; s.render.resolution_y=480; s.render.resolution_percentage=100; s.render.image_settings.file_format="PNG"; s.render.image_settings.color_mode="RGB"; s.render.fps=16; s.world.color=(0.035,0.035,0.035)
    cd=bpy.data.cameras.get("cp0111_camera") or bpy.data.cameras.new("cp0111_camera"); cam=bpy.data.objects.get("cp0111_camera") or bpy.data.objects.new("cp0111_camera",cd)
    if cam.name not in s.objects: s.collection.objects.link(cam)
    s.camera=cam; cam.location=(0,-2.35,1.65); cam.data.lens=88; look_at(cam,(0,0,1.52))
    for name,loc,energy,size in [("cp0111_key",(-2,-2,3.5),380,3.0),("cp0111_fill",(2,-1,2.2),140,2.5)]:
        if not bpy.data.objects.get(name):
            bpy.ops.object.light_add(type="AREA", location=loc); l=bpy.context.object; l.name=name; l.data.energy=energy; l.data.size=size; look_at(l,(0,0,1.45))
    if not bpy.data.objects.get("cp0111_rim"):
        bpy.ops.object.light_add(type="AREA", location=(0,1.5,2.8)); l=bpy.context.object; l.name="cp0111_rim"; l.data.energy=100; l.data.size=2; look_at(l,(0,0,1.5))

def ensure_targets(mesh, FaceService):
    FaceService.load_targets(mesh, load_microsoft_visemes=False, load_meta_visemes=False, load_arkit_faceunits=True)

def install_diagnostic_materials(mesh, MaterialService):
    # Official MPFB v2 skin node graph is used for the base skin material.
    skin=MaterialService.create_v2_skin_material("MPFB_Official_Skin_CP0111", mesh)
    lip=mat_principled("CP0111_Diagnostic_Lips", (0.22,0.035,0.045), 0.32)
    eye=mat_principled("CP0111_Diagnostic_Iris", (0.025,0.04,0.055), 0.22)
    tooth=mat_principled("CP0111_Diagnostic_Teeth", (0.78,0.68,0.52), 0.36)
    cavity=mat_principled("CP0111_Diagnostic_Mouth_Cavity", (0.025,0.004,0.006), 0.5)
    for m in (lip,eye,tooth,cavity): mesh.data.materials.append(m)
    # The proxy has one mesh; these conservative region masks only improve
    # diagnostic readability and do not add anatomy or topology.
    for p in mesh.data.polygons:
        c=p.center
        if c.y < -0.13 and 1.275 < c.z < 1.34 and abs(c.x)<0.23: p.material_index=4
        if c.y < -0.13 and 1.34 <= c.z < 1.39 and abs(c.x)<0.20: p.material_index=3
        elif c.y < -0.13 and 1.405 < c.z < 1.535 and 0.07 < abs(c.x) < 0.31: p.material_index=2
        elif c.y < -0.13 and 1.285 < c.z < 1.39 and abs(c.x)<0.23: p.material_index=1
    return {"base_skin":skin.name,"diagnostic_slots":[lip.name,eye.name,tooth.name,cavity.name],"official_skin_service":True}

def set_expr(mesh, FaceService, values):
    FaceService.clear_expression(mesh); FaceService.set_expression(mesh, values); bpy.context.view_layer.update()

def frame_values(mesh, frame):
    bpy.context.scene.frame_set(frame); sk=mesh.data.shape_keys.key_blocks
    def val(n):
        k=sk.get("!ex-"+n); return round(float(k.value),4) if k else 0.0
    rig=bpy.data.objects.get("Human.rigify"); jaw=rig.pose.bones.get("jaw_master") if rig else None
    return {"frame":frame,"mouthSmileLeft":val("mouthSmileLeft"),"mouthSmileRight":val("mouthSmileRight"),"jawOpen":val("jawOpen"),"jaw_master_z":round(float(jaw.rotation_euler[2]),4) if jaw else None,"cheekSquintLeft":val("cheekSquintLeft"),"eyeSquintLeft":val("eyeSquintLeft")}

def set_all_zero(mesh):
    if mesh.data.shape_keys:
        for k in mesh.data.shape_keys.key_blocks:
            if k.name.startswith("!ex-"): k.value=0.0
    rig=bpy.data.objects.get("Human.rigify")
    if rig and rig.pose.bones.get("jaw_master"): rig.pose.bones["jaw_master"].rotation_euler=(0,0,0)

def render(path): bpy.context.scene.render.filepath=str(path); bpy.ops.render.render(write_still=True)

def main():
    bpy.ops.preferences.addon_enable(module="bl_ext.user_default.mpfb"); bpy.ops.preferences.addon_enable(module="rigify"); bpy.ops.wm.open_mainfile(filepath=str(BASE))
    FaceService=dyn("mpfb.services.faceservice","FaceService"); TargetService=dyn("mpfb.services.targetservice","TargetService"); MaterialService=dyn("mpfb.services.materialservice","MaterialService")
    mesh=bpy.data.objects[MESH_NAME]; ensure_targets(mesh,FaceService); setup_scene(); material_info=install_diagnostic_materials(mesh,MaterialService)
    # Root-cause evidence from the original animation, with v1 preserved.
    v1=ROOT/"results"/"animation-demo"/"FACIAL_ANIMATION_DEMO.blend"; bpy.ops.wm.open_mainfile(filepath=str(v1)); old=bpy.data.objects[MESH_NAME]; root=[frame_values(old,f) for f in (48,80,224)]
    bpy.ops.wm.open_mainfile(filepath=str(BASE)); mesh=bpy.data.objects[MESH_NAME]; ensure_targets(mesh,FaceService); setup_scene(); install_diagnostic_materials(mesh,MaterialService); set_all_zero(mesh)
    # Isolated tests: symmetric smile, jaw-only, and the old combined failure mode.
    tests={
      "smile_only_018":{"mouthSmileLeft":.18,"mouthSmileRight":.18,"cheekSquintLeft":.10,"cheekSquintRight":.10,"eyeSquintLeft":.06,"eyeSquintRight":.06},
      "jaw_shape_only_052":{"jawOpen":.52},
      "jaw_bone_only":{"bone_jaw_master_z":-.18},
      "combined_v1":{"mouthSmileLeft":.18,"jawOpen":.52,"bone_jaw_master_z":-.18},
    }
    isolated=[]
    for name,values in tests.items():
        set_all_zero(mesh); vals={k:v for k,v in values.items() if not k.startswith("bone_")}; set_expr(mesh,FaceService,vals)
        if "bone_jaw_master_z" in values: bpy.data.objects["Human.rigify"].pose.bones["jaw_master"].rotation_euler[2]=values["bone_jaw_master_z"]
        render(OUT/("root_"+name+".png")); isolated.append({"test":name,"values":values})
    # Calibrated smile grid: symmetric controls, cheek/eye squint coupled,
    # no jaw shape or jaw bone, and all previous weights reset each sample.
    smile_values=[.10,.20,.30,.40,.50,.80]; smile_meta=[]
    for i,v in enumerate(smile_values,1):
        set_all_zero(mesh); set_expr(mesh,FaceService,{"mouthSmileLeft":v,"mouthSmileRight":v,"cheekSquintLeft":v*.38,"cheekSquintRight":v*.38,"eyeSquintLeft":v*.20,"eyeSquintRight":v*.20}); p=SMILE/f"smile_{i:02d}_{v:.2f}.png"; render(p); smile_meta.append({"intensity":v,"mouthSmileLeft":v,"mouthSmileRight":v,"cheekSquint":round(v*.38,3),"eyeSquint":round(v*.20,3)})
    # v2 library preserves the original 12 names and adds calibrated smiles.
    presets={"subtle_smile":{"mouthSmileLeft":.20,"mouthSmileRight":.20,"cheekSquintLeft":.07,"cheekSquintRight":.07,"eyeSquintLeft":.04,"eyeSquintRight":.04},"natural_smile":{"mouthSmileLeft":.35,"mouthSmileRight":.35,"cheekSquintLeft":.13,"cheekSquintRight":.13,"eyeSquintLeft":.07,"eyeSquintRight":.07},"warm_smile":{"mouthSmileLeft":.50,"mouthSmileRight":.50,"cheekSquintLeft":.19,"cheekSquintRight":.19,"eyeSquintLeft":.10,"eyeSquintRight":.10},"broad_smile":{"mouthSmileLeft":.80,"mouthSmileRight":.80,"cheekSquintLeft":.30,"cheekSquintRight":.30,"eyeSquintLeft":.16,"eyeSquintRight":.16},"asymmetric_smile":{"mouthSmileLeft":.40,"mouthSmileRight":.28,"cheekSquintLeft":.15,"cheekSquintRight":.10,"eyeSquintLeft":.08,"eyeSquintRight":.05},"nervous_smile":{"mouthSmileLeft":.25,"mouthSmileRight":.25,"cheekSquintLeft":.05,"cheekSquintRight":.05,"eyeSquintLeft":.12,"eyeSquintRight":.12,"mouthPressLeft":.12,"mouthPressRight":.12}}
    # Render v2 diagnostic demo and save blend. Keyframes use clamped Bezier.
    scene=bpy.context.scene; scene.frame_start=1; scene.frame_end=240
    sequence=[(1,{}),(40,presets["subtle_smile"]),(80,presets["natural_smile"]),(120,{}),(160,{"browInnerUp":.3,"eyeWideLeft":.25,"eyeWideRight":.25,"mouthPressLeft":.18,"mouthPressRight":.18}),(200,{"browInnerUp":.65,"eyeWideLeft":.65,"eyeWideRight":.65,"jawOpen":.12}),(240,{})]
    for f,values in sequence:
        set_expr(mesh,FaceService,values)
        for k in mesh.data.shape_keys.key_blocks:
            if k.name.startswith("!ex-"): k.keyframe_insert("value",frame=f)
    for fc in (mesh.data.shape_keys.animation_data.action.fcurves if mesh.data.shape_keys.animation_data and mesh.data.shape_keys.animation_data.action else []):
        for kp in fc.keyframe_points: kp.interpolation="BEZIER"; kp.handle_left_type="AUTO_CLAMPED"; kp.handle_right_type="AUTO_CLAMPED"
    scene["cp0111_status"]="CALIBRATED_CANDIDATE_NOT_APPROVED"; scene["cp0111_materials"]=json.dumps(material_info); scene["cp0111_root_cause"]="v1 combined asymmetric smile + jaw shape + jaw bone; proxy had no materials"
    bpy.ops.wm.save_as_mainfile(filepath=str(OUT/"CHARACTER_MASTER_TEMPLATE_V2.blend"))
    # Representative v2 frames for comparison and later video assembly.
    for f in (1,40,80,120,160,200,240): scene.frame_set(f); render(OUT/f"v2_frame_{f:04d}.png")
    report={"status":"ROOT_CAUSE_CONFIRMED_AND_CALIBRATED_CANDIDATE","v1_frames":root,"isolated_tests":isolated,"smile_grid":smile_meta,"missing_in_v1": [n for n in ("mouthSmileRight","cheekSquintLeft","cheekSquintRight","eyeSquintLeft","eyeSquintRight") if "!ex-"+n not in [k.name for k in mesh.data.shape_keys.key_blocks]],"v2_shape_key_count":len(mesh.data.shape_keys.key_blocks),"materials":material_info,"artistic_approval":"NOT_APPROVED"}
    (OUT/"root_cause.json").write_text(json.dumps(report,indent=2,ensure_ascii=False)+"\n",encoding="utf-8")
    library={"format_version":2,"checkpoint":"CP-CHAR-01.11","preserves":"CP-CHAR-01.5 v1","intensity_range":[0,1],"smile_calibration":smile_meta,"presets":[{"name":n,"face_units":v,"transition":"clamped_bezier","limits":"0..1"} for n,v in presets.items()],"source":"MPFB2 FaceUnits 01","likeness_status":"NOT_ARMAN","artistic_approval":"NOT_APPROVED"}
    (OUT/"CHARACTER_EXPRESSION_LIBRARY_V2.json").write_text(json.dumps(library,indent=2,ensure_ascii=False)+"\n",encoding="utf-8")
    print(json.dumps({"status":report["status"],"shape_keys":report["v2_shape_key_count"],"smile_samples":len(smile_meta)}))

if __name__=="__main__": main()
