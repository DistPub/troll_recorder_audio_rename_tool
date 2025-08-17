import os
import plistlib
import shutil
from datetime import datetime
from pathlib import Path


def scan_dir(dir_path):
    ret = []
    with os.scandir(dir_path) as it:
        for entry in it:
            if not entry.is_dir():
                continue
            file_path, file_name = generate_file_name(Path(entry))
            ret.append((file_path, file_name))

    return ret

def get_user_plist_name(file):
    with open(file, 'rb') as f:
        data = plistlib.load(f)
        return data.get('MarkName')

def get_manifest_plist_name(file):
    with open(file, 'rb') as f:
        data = plistlib.load(f)
        return data['PrimaryCall']['ContactName']

def get_manifest_plist_time(file):
    with open(file, 'rb') as f:
        data = plistlib.load(f)
        ts = data['CreatedAt']
        dt = datetime.fromtimestamp(ts)
        return dt.strftime('%Y%m%d%H%M%S')

def generate_file_name(dir_path):
    user_def = dir_path / 'user.plist'
    name = None
    if user_def.exists():
        name = get_user_plist_name(user_def)
        if name and len(name) > 12:
            name = name[:-12]

    if not name:
        name = get_manifest_plist_name(dir_path / 'manifest.plist')

    time = get_manifest_plist_time(dir_path / 'manifest.plist')
    file = dir_path / 'audio.mixed.m4a'
    return file, f'{name}{time}.m4a'


def copy_file_to(data, destination):
    for file_path, file_name in data:
        shutil.copy(file_path, destination / file_name)


if __name__ == '__main__':
    with os.scandir('/Users/smite/Desktop/录音') as it:
        for entry in it:
            if not entry.is_dir():
                continue
            copy_file_to(scan_dir(entry), Path('/Users/smite/Desktop/yunpan'))