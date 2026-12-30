import pathlib
import rdflib
from vocab_management import NAMESPACES

# Manage examples
# Currently, this script does:
# Examples are RDF but without any prefixes in the file
# Read the example as plain text, manually add all possible
# namespaces, and then add them to an RDF graph
# Serialise them with the prefix declarations
# RDFLib handles all the namespaces and serialisations

# Possible future uses of this file
# Ensure example files are synctactically correct
# Create index of which concepts / extensions are in which example

INPUT = pathlib.Path("../examples")
OUTPUT = pathlib.Path("../examples")

# create all possible prefixes
prefixes = {
    ":": "https://example.org/",
    "exD": "https://example.org/org-D/",
    "exC": "https://example.org/org-C/",
    "exB": "https://example.org/org-B/",
    "exA": "https://example.org/org-A/",
    "ex": "https://example.org/",
    **{k: v for k, v in NAMESPACES.items()}
}
prefix_text = "".join(
    f"@prefix {prefix}: <{uri}> .\n"
    for prefix, uri in prefixes.items())

# iterate over each example and rewrite the file
for example in INPUT.rglob("*.ttl"):
    # print(f"Example: {example}")
    content = example.read_text(encoding="utf-8")
    content = prefix_text + content
    g = rdflib.Graph()
    g.parse(data=content, format="turtle")
    output_file = OUTPUT / example.relative_to(INPUT)
    g.serialize(destination=output_file, format="turtle")
