"""Read the actual stream, count decoded frames and check presentation timestamps."""
import json, subprocess
from pathlib import Path
def require(condition):
    if not condition:
        raise ValueError("unexpected media")
data = json.loads(subprocess.check_output([
    'ffprobe','-v','error','-show_entries',
    'stream=codec_name,width,height,pix_fmt,avg_frame_rate,duration:frame=pts_time',
    '-of','json','clip.mp4']))
stream, = data['streams']
require([stream[k] for k in ('codec_name','width','height','pix_fmt','avg_frame_rate')]
        == ['h264',832,480,'yuv420p','16/1'])
require(float(stream['duration']) == 1)
require([float(f['pts_time']) for f in data['frames']] == [i/16 for i in range(16)])
raw = subprocess.check_output(['ffmpeg','-v','error','-xerror','-threads','2',
                               '-i','clip.mp4','-f','framemd5','-'])
hashes = [r.split(b',')[-1] for r in raw.splitlines() if not r.startswith(b'#')]
require(len(hashes) == len(set(hashes)) == 16)
Path('probe.json').write_text(json.dumps(data, indent=2)+'\n')
print('PASS', stream, '16 unique frames')
