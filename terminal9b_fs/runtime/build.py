"""Build a private userspace emulator and an in-memory guest from pinned packages."""
import gzip
import os
from pathlib import Path
import stat
import sys
import tarfile

root = Path(__file__).resolve().parent
os.chdir(root)
host = root / 'host'
archives = sorted(Path('packages').glob('*.apk'))


def emulator():
    for subdir in ['lib', 'rom']:
        (host / subdir).mkdir(parents=True, exist_ok=True)
    for pkg in archives:
        with tarfile.open(pkg, 'r:gz', ignore_zeros=True) as tar:
            for item in tar:
                name = Path(item.name)
                if str(name) == 'usr/bin/qemu-system-x86_64':
                    dest = host / 'qemu'
                elif str(name) == 'boot/vmlinuz-virt':
                    dest = host / 'kernel'
                elif str(name.parent) in ('usr/share/qemu', 'usr/share/seabios') and name.suffix in ('.bin', '.rom'):
                    dest = host / 'rom' / name.name
                elif str(name.parent) in ('usr/lib', 'lib') and '.so' in name.name:
                    dest = host / 'lib' / name.name
                else:
                    continue
                if dest.is_symlink():
                    dest.unlink()
                if item.issym():
                    dest.symlink_to(Path(item.linkname).name)
                elif item.isfile() or item.islnk():
                    dest.write_bytes(tar.extractfile(item).read())
                    dest.chmod(0o700 if dest.name in ('qemu','ld-musl-x86_64.so.1') else 0o600)
                if dest.name == 'kernel':
                    break


def initramfs():
    entries = {}
    def add(name, mode, data=b'', major=0, minor=0):
        name = str(Path(name))
        if name == '.':
            return
        if name.startswith('/') or '..' in Path(name).parts:
            raise ValueError(name)
        for parent in reversed(Path(name).parents):
            if str(parent) != '.':
                entries.setdefault(str(parent), (stat.S_IFDIR|0o755,b'',0,0))
        entries[name] = (mode, data, major, minor)

    include = ('bash-', 'python3-3.', 'libbz2-', 'libexpat-', 'libffi-', 'libgcc-',
               'libstdc++-', 'gdbm-', 'mpdecimal-', 'sqlite-libs-', 'xz-libs-',
               'libncursesw-', 'libpanelw-', 'readline-', 'ncurses-terminfo-base-')
    for pkg in [Path('minirootfs.tar.gz')] + [p for p in archives if p.name.startswith(include)]:
        with tarfile.open(pkg, 'r:gz', ignore_zeros=True) as tar:
            for m in tar:
                name = str(Path(m.name))
                if name.startswith('.') or '__pycache__' in name:
                    continue
                if m.isdir():
                    add(name, stat.S_IFDIR | (m.mode & 0o755))
                elif m.issym():
                    add(name, stat.S_IFLNK | 0o777, m.linkname.encode())
                elif m.isfile() or m.islnk():
                    add(name, stat.S_IFREG | (m.mode & 0o755), tar.extractfile(m).read())
    add('dev/console', stat.S_IFCHR|0o600, b'', 5, 1)
    add('usr/bin/python', stat.S_IFLNK|0o777, b'python3')
    add('init', stat.S_IFREG|0o700, Path('init').read_bytes())
    add('supervisor.py', stat.S_IFREG|0o700, Path('supervisor.py').read_bytes())
    add('usr/local/bin/place', stat.S_IFREG|0o755, Path('../guest/place').read_bytes())
    for file in sorted(Path('../guest').glob('*.py')):
        add('game/'+file.name, stat.S_IFREG|0o644, file.read_bytes())
    add('TRAILER!!!',0)
    with gzip.GzipFile(host / 'game.cpio.gz', 'wb', compresslevel=3, mtime=0) as out:
        def padded(data):
            out.write(data + bytes((-len(data))%4))
        for inode, (name, (mode, data, major, minor)) in enumerate(entries.items(), 1):
            key = name.encode()+b'\0'
            fields = (inode,mode,0,0,1,0,len(data),0,0,major,minor,len(key),0)
            padded(b'070701'+''.join('%08x'%v for v in fields).encode()+key)
            padded(data)


if __name__ == '__main__':
    if '--emulator' in sys.argv:
        emulator()
    else:
        initramfs()
