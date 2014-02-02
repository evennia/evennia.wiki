"""
This converts github wiki links on the form

[[text|address]]
[[address]]

to

[text](address)
[address](address)

Because the former form is not understood by
any markdown converters (pandoc, grip etc)
which makes it near impossible to convert the
docs to ReadTheDocs.
"""

import glob, re
from os.path import sep

WIKI_PATH = ".."

# the normal [[link
RE_REF = re.compile(r"\[\[(.+?)\|(.+?)\]\]", re.MULTILINE)
RE_SIMPLE_REF = re.compile(r"\[\[(.+?)\]\]", re.MULTILINE)

def convert_links():
    "Wade through all files and convert the links"

    for filename in glob.glob(WIKI_PATH + sep + "*.md"):

        print "converting links in %s ..." % filename
        with open(filename) as f:
            text = f.read()

        text = RE_REF.sub(r"[\1](\2)", text)
        text = RE_SIMPLE_REF.sub(r"[\1](\1)", text)

        with open(filename, 'w') as f:
            f.write(text)
        return

if __name__ == "__main__":
    convert_links()
