import os
import shutil
import zipfile

from vocab_management import DPV_VERSION

# ensure the releases folder exists
if not os.path.exists('../releases'):
    os.makedirs('../releases')
    print('Created releases folder')

# create the release zip from the VERSION folder
shutil.make_archive(
    f'../releases/dpv-v{DPV_VERSION}',
    'zip',
    f'../{DPV_VERSION}')

# add mappings to the release zip
with zipfile.ZipFile(
    f'../releases/dpv-v{DPV_VERSION}.zip', 
    'a', # append
    zipfile.ZIP_DEFLATED) as z:

    for folder in ('mappings', 'schema'):
        for root, dirs, files in os.walk(f'../{folder}'):
            for file in files:
                path = os.path.join(root, file)
                arcname = os.path.relpath(path, os.path.dirname(folder))
                z.write(path, arcname)

print(f'generated ../releases/dpv-v{DPV_VERSION}.zip')