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
COUNT = 0

# the normal [[link
RE_REF = re.compile(r"\[\[(.+?)\|(.+?)\]\]", re.MULTILINE)
RE_SIMPLE_REF = re.compile(r"\[\[(.+?)\]\]", re.MULTILINE)

RE_LINK = re.compile(r"\[(.*?)]\((.+?)\)")

def convert_links():
    "Wade through all files and convert the links"

    for filename in glob.glob(WIKI_PATH + sep + "*.md"):

        name = filename.split(sep)[-1]
        if not name.startswith("_"):
            print("converting links in %s ..." % filename)
            with open(filename) as f:
                text = f.read()

            text = RE_REF.sub(r"[\1](\2)", text)
            text = RE_SIMPLE_REF.sub(r"[\1](\1)", text)

            with open(filename, 'w') as f:
                f.write(text)


def _sub_to_commonmark(match):
    "Add spaces"
    global COUNT
    m1, m2 = match.groups()
    if " " in m2:
        COUNT += 1
    return "[%s](%s)" % (m1, "-".join(m2.split()))


def convert_links2():
    """
    Convert all links to abide to CommonMark on github. This means converting from
    [wikitext](Wiki Page) to [wikitext](Wiki-Page)
    """
    print("Converting to CommonMark")
    for filename in glob.glob(WIKI_PATH + sep + "*.md"):
        name = filename.split(sep)[-1]
        if not name.startswith("_"):
            print("converting links in %s ..." % filename)
            with open(filename) as f:
                text = f.read()

            text = RE_LINK.sub(_sub_to_commonmark, text)

            with open(filename, 'w') as f:
                f.write(text)
    print "Converted %s links." % COUNT


if __name__ == "__main__":
    print("This has already been done once, it probably doesn't need to be done again.")
    #convert_links()
    convert_links2()
