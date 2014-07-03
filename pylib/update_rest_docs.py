#!/usr/bin/python
# -*- coding: utf-8 -*-

"""
Converts the markdown-files in the repo ro ReST
format, for use by e.g. ReadTheDocs or for
output to PDF.
"""

import glob, re
import subprocess
from os.path import sep

PANDOC_EXE = "pandoc"
OUTDIR = ".." + sep + "sphinx"
WIKI_DIR = ".."

def create_index():
    """
    Build index file
    """

    index = \
    """
Introduction
------------

.. toctree::
   :hidden:
   :glob:

    Home
    Evennia-Introduction
    Getting-Help
    Getting-Started
    How-To-Get-And-Give-Help
    Screenshot
    Soft-Code


Admin Documentation
-------------------

.. toctree::
   :hidden:
   :glob:

   Administrative-Docs
   Apache-Config
   Banning
   Choosing-An-SQL-Server
    Connection-Screen
    Contributing
    IMC2
    Internationalization
    IRC
    Online-Setup
    RSS
    Start-Stop-Reload
    Text-Encodings
    The-Settings-File
    Updating-Your-Game


Builder Documentation
---------------------

.. toctree::
   :hidden:
   :glob:

   Batch-Code-Processor
   Batch-Command-Processor
   Batch-Processors
   Builder-Docs
   Building-Permissions
   Building-Quickstart
    Default-Command-Help


Developer Documentation
-----------------------

.. toctree::
   :hidden:
   :glob:


   Async-Process
   Attributes
   Caches
   Coding-Introduction
   Coding-Utils
   Colours
    Command-Sets
    Commands
    Communications
    Developer-Central
    Directory-Overview
    ev-API
    Evennia-Devel
    Execute-Python-Code
    Game-Planning
    Help-System
    Licensing
    Locks
    New-Models
    Nicks
    Objects
    OOB
    Players
    Portal-And-Server
    Portal-Sessions-and-Protocols
    Profiling
    Quirks
    Scripts
    Server-Conf
    Session-Protocols
    Sessions
    Spawner
    Tags
    TickerHandler
    Typeclasses
    Unit-Testing
    Using-MUX-as-a-Standard
    Version-Control
    Web-Features

Tutorials
---------

.. toctree::
   :hidden:
   :glob:

   Adding-Command-Tutorial
   Adding-Object-Typeclass-Tutorial
   Command-Cooldown
   Command-Duration
   Command-Prompt
    Default-Exit-Errors
    F-Steps-Coding
    Implementing-a-game-rule-system
    Manually-Configuring-Colour
    Ticker-Scripts
    Tutorial-for-basic-MUSH-like-game
    Tutorials
    Tutorial-World-Introduction
    Weather-Tutorial
    Web-Character-View-Tutorial
    Web-Tutorial
    Zones

Appendix
--------

.. toctree::
   :hidden:
   :glob:

    Links
    Wiki-Index
    Workshop-Default-Game
    Workshop
    """
    return index

#INDEX = \
#"""
#
#.. toctree::
#   :hidden:
#   :glob:
#
#   *
#"""

# find the link
RE_LINK = re.compile(r"\[(.+?)\]\((.+?)\)", re.MULTILINE)

def _prepare_link_map():
    # get all available filenames.
    filenames = glob.glob(WIKI_DIR + sep + "*.md")
    fnames = [fname.rsplit(".",1)[0].rsplit(sep)[-1] for fname in filenames]

    # make html file names and tie them to the file names
    hnames = ["%s.html" % fname for fname in fnames]
    fnames_map = dict((fname, hnames[i]) for i, fname in enumerate(fnames))

    # we need to match also filenames with spaces in them
    fnames_space = [re.sub(r"\-", " ", fname) for fname in fnames]
    fnames_map.update(dict((fname, hnames[i]) for i, fname in enumerate(fnames_space)))
    return fnames_map

LINK_MAP = _prepare_link_map()

def relink_references(markdown_text):
    """
    We must rewrite all wiki internal references. Pandoc knows
    nothing about the overall structure, so we must pre-empt
    the creation of html files down the line.
    """
    def repl(match):
        "Match function to send to re.sub"
        address = match.group(2)
        html = LINK_MAP.get(address, address)
        return "[%s](%s)" % (match.group(1), html)
    return RE_LINK.sub(repl, markdown_text)

def add_title(markdown_text, title):
    """
    The wiki is not using top-level sections since it looks bad with the title. But this
    messes up sphinx, where the title is NOT displayed. So we add the title as a top-level
    section header, removing - separators as we go.
    """
    title = title.replace("-", " ")
    return "# %s \n\n %s" % (title, markdown_text)

def call_pandoc(markdownstring):
    "Start pandoc and feed it data"
    proc = subprocess.Popen([PANDOC_EXE, '--from=markdown_github', '--to=rst', '--reference-links','--smart','--toc'],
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

    with open("%s%sindex.rst" % (OUTDIR, sep), "w") as f:
        f.write(create_index())
    for filename in glob.glob(WIKI_DIR + sep + "*.md"):
        name = filename.rsplit(".", 1)[0].rsplit(sep)[-1]
        if not name.startswith("_"):
            outfile = "%s%s%s.rst" % (OUTDIR, sep, name)
            print "converting %s -> %s" % (filename, outfile)
            with open(filename) as f:
                markdown_text = f.read()
                if markdown_text.startswith("[]"):
                    markdown_text = "\n".join(markdown_text.split("\n")[1:])
                # fix references
                markdown_text = relink_references(markdown_text)

                # put a title at the front
                markdown_text = add_title(markdown_text, name)

                # convert from markdown to reST
                rest_text = call_pandoc(markdown_text)

            # make a special conversion of Home.md, renaming
            # it index.rst and adding the rst-needed toctree
            # to the end of it
            #if name == "Home":
            #    print "      Home.md -> index.rst"
            #    outfile = "%s%s%s" % (OUTDIR, sep, "index.rst")
            #    rest_text = rest_text + INDEX

            with open(outfile, "w") as f:
                f.write(rest_text)

if __name__ == "__main__":
    md2rst()

