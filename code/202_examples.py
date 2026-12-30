import pathlib
import rdflib
from vocab_management import NAMESPACES
import logging
import os

# ----------------------------
# Examples management
# -P given an example ID, add prefixes to the file
# ----------------------------

logging.basicConfig(
    level=logging.DEBUG, format='%(levelname)s - %(funcName)s :: %(lineno)d - %(message)s')
DEBUG = logging.debug
INFO = logging.info

prefixes = None


def _fix_prefix(example):
    '''fix prefix in given example file'''
    # ensure file exists
    if not example.startswith('E'):
        raise Exception(f"{example} is not a valid example ID")
    path = f'../examples/{example}.ttl'
    try:
        assert os.path.isfile(path)
    except AssertionError as E:
        raise AssertionError(f"path {path} is invalid")

    # load prefixes if needed
    global prefixes
    if prefixes is None:
        _ = {
            ":": "https://example.org/",
            "exD": "https://example.org/org-D/",
            "exC": "https://example.org/org-C/",
            "exB": "https://example.org/org-B/",
            "exA": "https://example.org/org-A/",
            "ex": "https://example.org/",
            **{k: v for k, v in NAMESPACES.items()},
            }
        prefixes = "".join(
            f"@prefix {prefix}: <{uri}> .\n"
            for prefix, uri in _.items())

    # ensure file does not already have prefixes (in which case, return)
    with open(path, 'r', encoding="utf-8") as fd:
        if fd.readline().startswith("@prefix"):
            INFO(f"{example} already contains prefixes ... SKIPPING")
            return
        # write prefix to the file
        fd.seek(0)
        content = prefixes + fd.read()
    # write the example file with the prefixes
    g = rdflib.Graph()
    g.parse(data=content, format="turtle")
    with open(path, 'w', encoding="utf-8") as fd:
        g.serialize(destination=path, format="turtle")
    INFO(f"Wrote {path}")


# == script ==
if __name__ == '__main__':
    import argparse
    parser = argparse.ArgumentParser()
    parser.add_argument('-P', '--prefix', nargs='+', help="add prefixes to specified examples")
    args = parser.parse_args()

    if args.prefix:
        examples = [s.strip() for s in args.prefix[0].split(',')]
        INFO(f'Adding prefixes to {examples}')
        for example in examples:
            _fix_prefix(example)
