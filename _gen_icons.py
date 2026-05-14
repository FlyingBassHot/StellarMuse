import struct, zlib, os

def create_png(path, r, g, b):
    width, height = 48, 48
    raw = b''
    for y in range(height):
        raw += b'\x00' + bytes([r, g, b, 255]) * width

    def chunk(ctype, data):
        c = ctype + data
        return struct.pack('>I', len(data)) + c + struct.pack('>I', zlib.crc32(c) & 0xffffffff)

    ihdr = struct.pack('>IIBBBBB', width, height, 8, 6, 0, 0, 0)
    png = b'\x89PNG\r\n\x1a\n'
    png += chunk(b'IHDR', ihdr)
    png += chunk(b'IDAT', zlib.compress(raw))
    png += chunk(b'IEND', b'')

    with open(path, 'wb') as f:
        f.write(png)

base = r'E:\StellarMuse\ui\src\static'
create_png(os.path.join(base, 'tab-square.png'), 153, 153, 153)
create_png(os.path.join(base, 'tab-square-active.png'), 91, 143, 249)
create_png(os.path.join(base, 'tab-publish.png'), 153, 153, 153)
create_png(os.path.join(base, 'tab-publish-active.png'), 91, 143, 249)
create_png(os.path.join(base, 'tab-profile.png'), 153, 153, 153)
create_png(os.path.join(base, 'tab-profile-active.png'), 91, 143, 249)
print('6 tab icons created')
