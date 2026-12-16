"""Build CP-CHAR-01.9 close-up animation demo from the validated template."""
from pathlib import Path
import bpy
from mathutils import Vector

ROOT = Path(r"C:\Projects\ai-serial-character-face-cp-char-01")
TEMPLATE = ROOT / "results" / "CHARACTER_MASTER_TEMPLATE.blend"
OUT = ROOT / "results" / "animation-demo"
FRAMES = OUT / "control-frames"
OUT.mkdir(parents=True, exist_ok=True); FRAMES.mkdir(parents=True, exist_ok=True)
MESH = "CP_CHAR_01_complete_character"

def look_at(obj, target):
    obj.rotation_euler = (Vector(target) - obj.location).to_track_quat("-Z", "Y").to_euler()

def key_shape(mesh, name, frame, value):
    kb = mesh.data.shape_keys.key_blocks.get(name)
    if kb is None: raise RuntimeError(f"missing shape key {name}")
    kb.value = value; kb.keyframe_insert("value", frame=frame)

def setup():
    scene = bpy.context.scene
    scene.render.engine = "BLENDER_EEVEE_NEXT"
    scene.render.resolution_x = 832; scene.render.resolution_y = 480; scene.render.resolution_percentage = 100
    scene.render.image_settings.file_format = "PNG"; scene.render.image_settings.color_mode = "RGB"; scene.render.fps = 16
    scene.frame_start = 1; scene.frame_end = 240
    scene.world.color = (0.035, 0.035, 0.035)
    cam_data = bpy.data.cameras.get("demo_camera") or bpy.data.cameras.new("demo_camera")
    cam = bpy.data.objects.get("demo_camera") or bpy.data.objects.new("demo_camera", cam_data)
    if cam.name not in scene.objects: scene.collection.objects.link(cam)
    scene.camera = cam; cam.location = (0, -2.35, 1.65); cam.data.lens = 88; look_at(cam, (0, 0, 1.65))
    if not bpy.data.objects.get("demo_key"):
        bpy.ops.object.light_add(type="AREA", location=(-2, -2, 3.5)); key=bpy.context.object; key.name="demo_key"; key.data.energy=500; key.data.size=3; look_at(key,(0,0,1.4))
        bpy.ops.object.light_add(type="AREA", location=(2, -1, 2.2)); fill=bpy.context.object; fill.name="demo_fill"; fill.data.energy=180; fill.data.size=2; look_at(fill,(0,0,1.4))

def animate():
    mesh = bpy.data.objects[MESH]
    sk = mesh.data.shape_keys.key_blocks
    for k in sk: k.value = 0.0
    # Sleeping, waking, looking around, head turn, surprise, mouth-motion demo.
    for name in ("!ex-eyeBlinkLeft", "!ex-eyeBlinkRight"):
        key_shape(mesh, name, 1, 1.0); key_shape(mesh, name, 48, 1.0); key_shape(mesh, name, 80, 0.0)
    for name in ("!ex-eyeLookOutLeft", "!ex-eyeLookOutRight"):
        key_shape(mesh, name, 80, 0.0); key_shape(mesh, name, 112, 0.65); key_shape(mesh, name, 136, -0.45); key_shape(mesh, name, 160, 0.0)
    rig = bpy.data.objects.get("Human.rigify")
    if rig is None: raise RuntimeError("Human.rigify missing")
    head = rig.pose.bones.get("head")
    if head is None: raise RuntimeError("head control missing")
    head.rotation_mode = "XYZ"
    for f, z in ((1,0.0),(112,0.0),(160,0.0),(192,-0.20),(224,0.12),(240,0.12)):
        head.rotation_euler[2] = z; head.keyframe_insert("rotation_euler", frame=f)
    for name, vals in {
        "!ex-browDownLeft": [(1,0.0),(176,0.0),(192,-0.35),(208,0.0)],
        "!ex-jawOpen": [(1,0.0),(200,0.0),(208,0.45),(216,0.12),(224,0.52),(232,0.08),(240,0.0)],
        "!ex-mouthSmileLeft": [(1,0.0),(176,0.0),(192,0.25),(200,0.0),(208,0.20),(216,0.0),(224,0.18),(240,0.0)],
    }.items():
        for f,v in vals: key_shape(mesh,name,f,v)
    bpy.context.scene["demo_status"] = "CONTROL_FRAME_PASS_PENDING"
    bpy.context.scene["lip_sync_status"] = "NOT_CLAIMED_MANUAL_MOUTH_MOTION"

def main():
    bpy.ops.wm.open_mainfile(filepath=str(TEMPLATE)); setup(); animate()
    scene=bpy.context.scene
    scene.render.filepath = str(OUT / "FACIAL_ANIMATION_DEMO.blend")
    bpy.ops.wm.save_as_mainfile(filepath=str(OUT / "FACIAL_ANIMATION_DEMO.blend"))
    for f in (1,48,80,136,192,224,240):
        scene.frame_set(f); scene.render.image_settings.file_format="PNG"; scene.render.filepath=str(FRAMES/f"frame_{f:04d}.png"); bpy.ops.render.render(write_still=True)
    scene["demo_status"]="CONTROL_FRAMES_RENDERED"
    bpy.ops.wm.save_as_mainfile(filepath=str(OUT / "FACIAL_ANIMATION_DEMO.blend"))

if __name__ == "__main__": main()
