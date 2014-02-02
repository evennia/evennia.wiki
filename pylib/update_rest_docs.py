"""
Converts the markdown-files in the repo ro ReST
format, for use by e.g. ReadTheDocs or for
output to PDF.
"""

import glob
import subprocess
from os.path import sep

PANDOC_EXE = "pandoc"
OUTDIR = ".." + sep + "sphinx"
WIKI_DIR = ".."

INDEX = \
"""

Indices and tables
==================

* :ref:`genindex`
* :ref:`modindex`
* :ref:`search`

Alphabetical Index
==================

.. toctree::
   :titlesonly:

%s
"""

def call_pandoc(markdownstring):
    "Start pandoc and feed it data"
    proc = subprocess.Popen([PANDOC_EXE, '--from=markdown_github', '--to=rst', '--reference-links'],
                         stdin=subprocess.PIPE, stdout=subprocess.PIPE)
    return proc.communicate(markdownstring)[0]

def md2rst():
    """
    Convert markdown pages to rst files
    """

    # prepare the toctree entries to insert in Home.md
    toctree = []
    for filename in glob.glob(WIKI_DIR + sep + "*.md"):
        name = filename.rsplit(".", 1)[0].rsplit(sep)[-1]
        if not name.startswith("_"):
            toctree.append(name)
    toctree = sorted(toctree)
    toctree = "\n".join("   %s" % name for name in toctree)

    for filename in glob.glob(WIKI_DIR + sep + "*.md"):
        name = filename.rsplit(".", 1)[0].rsplit(sep)[-1]
        if not name.startswith("_"):
            outfile = "%s%s%s.rst" % (OUTDIR, sep, name)
            print "converting %s -> %s" % (filename, outfile)
            with open(filename) as f:
                markdown_text = f.read()
                if markdown_text.startswith("[]"):
                    markdown_text = "\n".join(markdown_text.split("\n")[1:])
                rest_text = call_pandoc(markdown_text)

            # make a special conversion of Home.md, renaming
            # it index.rst and adding the rst-needed toctree
            # to the end of it
            if name == "Home":
                print "      Home.md -> index.rst"
                outfile = "%s%s%s" % (OUTDIR, sep, "index.rst")
                rest_text = rest_text + INDEX % toctree

            with open(outfile, "w") as f:
                f.write(rest_text)

if __name__ == "__main__":
    md2rst()

