"""Read the pinned Blender single-channel EXRs. Python 3, NumPy, FFmpeg."""
from pathlib import Path
import sys, subprocess, struct, hashlib, zlib, json
import numpy as np

REV = '697ec10761e4b73ef51ae42a02022d0348a05ce8'
ROOT = 'production/pilot-preproduction/results/E01-S006-control-frames-v2/frames/depth/'
BLOBS = {64:'76f4ae31964bdee7b914d7f29e35670f2d9ac34e',240:'659af8af09351b8527a206e89c53db69a9deb701',416:'ea38f076908827567a94f84a5576a3172680b12e'}

def require(value, message):
    if not value:
        raise ValueError(message)

def read_header(raw):
    require(raw[:8] == b'v/1\x01\x02\0\0\0', 'not scanline EXR v2')
    pos = 8
    attrs = {}
    while raw[pos]:
        end = raw.index(0,pos)
        name = raw[pos:end].decode()
        pos = raw.index(0,end+1)+1
        size, = struct.unpack_from('<I',raw,pos)
        pos += 4
        attrs[name] = (pos,raw[pos:pos+size])
        pos += size
    return attrs,pos+1

def check_zip(raw, table):
    # Independently undo OpenEXR ZIP prediction and byte shuffling.
    blocks = []
    for i,offset in enumerate(struct.unpack_from('<30Q',raw,table)):
        y,size = struct.unpack_from('<iI',raw,offset)
        require(y == i*16, 'row order')
        part = raw[offset+8:offset+8+size]
        expected = 16*832*4
        if size == expected:
            blocks.append(part)
            continue
        diff = np.frombuffer(zlib.decompress(part),dtype='u1')
        require(diff.size == expected, 'block length')
        values = np.cumsum(diff-128,dtype=np.uint8)+128
        blocks.append(values.reshape(2,-1).T.tobytes())
    return b''.join(blocks)

def decode(path,frame):
    raw = path.read_bytes()
    oid = hashlib.sha1(b'blob %d\0'%len(raw)+raw).hexdigest()
    require(oid == BLOBS[frame], 'wrong input '+str(path))
    attrs,table = read_header(raw)
    offset,channels = attrs['channels']
    require(channels == b'V\0'+struct.pack('<IIII',2,0,1,1)+b'\0','expected V float32')
    require(attrs['compression'][1]==b'\x03' and attrs['lineOrder'][1]==b'\0','expected ZIP')
    require(int(attrs['Frame'][1])==frame,'wrong frame')
    require(struct.unpack('<4i',attrs['dataWindow'][1])==(0,0,831,479),'window')
    # Change only the channel name in memory for FFmpeg's grayscale decoder.
    buf = raw[:offset]+b'Y'+raw[offset+1:]
    pixels = subprocess.check_output(['ffmpeg','-v','error','-xerror','-f','image2pipe','-frame_size',str(len(buf)),'-c:v','exr',
        '-i','pipe:0','-pix_fmt','grayf32le','-f','rawvideo','pipe:1'],input=buf)
    require(pixels == check_zip(raw,table),'decoder mismatch')
    require(path.read_bytes()==raw,'source changed')
    return np.frombuffer(pixels,dtype='<f4').reshape(480,832)

if __name__=='__main__':
    arrays = {}
    stats = {}
    for frame in BLOBS:
        key = f'frame_{frame:06}'
        a = decode(Path(sys.argv[1])/(key+'.exr'),frame)
        require(np.isfinite(a).all() and (a>0).all(),'invalid depth')
        arrays[key] = a
        stats[key] = dict(blob=BLOBS[frame], shape=list(a.shape),
            min=float(a.min()),median=float(np.median(a.astype(float))),max=float(a.max()),
            unique=int(np.unique(a).size),finite_positive=int(a.size),
            raw_sha256=hashlib.sha256(a.tobytes()).hexdigest())
    np.savez_compressed('depth.npz',**arrays)
    with np.load('depth.npz',allow_pickle=False) as saved:
        for key,a in arrays.items():
            require(saved[key].tobytes()==a.tobytes(),'roundtrip')
    Path('depth.json').write_text(json.dumps(dict(repo='Murkin1980/AI-serial-v2',revision=REV,
        directory=ROOT,channel='V',dtype='<f4',units='unconfirmed',mask='unconfirmed',
        verification='FFmpeg = ZIP = NPZ, bitwise',frames=stats),indent=2)+'\n')
    print('PASS',sum(a.size for a in arrays.values()),'float32 samples')
