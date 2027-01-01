#!/usr/bin/env python3

import sys
from pathlib import Path
import logging
logging.basicConfig(
    level=logging.DEBUG, format='%(levelname)s - %(funcName)s :: %(lineno)d - %(message)s')
DEBUG = logging.debug
INFO = logging.info
WARNING = "This version is outdated, see latest published version."


def modify_html(filepath):
    with open(filepath, 'r') as file:
        content = file.read()
        if WARNING in content:
            INFO(f"{filepath=} already has warning ... SKIPPING")
            return

    div_code = f'''
        <div style="position: fixed; bottom: 0; left: 0; width: 100%; background-color: #ff3333; color: white; padding: 10px; text-align: center; font-size: 1rem; z-index: 999;">
            {WARNING}
        </div>
        '''

    index = content.find('<h1')
    if index != -1:
        content = content[:index] + div_code + content[index:]

    with open(filepath, 'w') as file:
        file.write(content)
        INFO(f"injected warning into {filepath=}")

if __name__ == "__main__":
    import argparse
    parser = argparse.ArgumentParser()
    # - `-d` will download and extract ALL files
    parser.add_argument('-v', '--version', nargs=1, help="specify version to inject warnings into e.g. 2.4")
    args = parser.parse_args()
    if args.version:
        version = args.version[0].strip()
        # DEBUG(f"{version=}")
        path = Path(f"../{version}")
        # DEBUG(f"{path=}")
        assert path.is_dir()
        INFO(f'Injecting version warnings for v{version}')
        for filepath in path.rglob("*.html"):
            # DEBUG(file)
            modify_html(filepath)
    else:
        parser.print_help()
    