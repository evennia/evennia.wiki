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

This is the manual of `Evennia`_, the open source Python MU\* creation
system. You should hopefully find all you need to know about coding
with, extending and using the code base among these pages. You can
`Search`_ the documentation as well as browse all pages alphabetically
in the `Index`_. If you have trouble with unclear documentation, please
get in contact on our mailing list, over `IRC`_ or by filling in our
quick `online form`_ and tell us so - maybe more details or a new
tutorial is needed!

The documentation is divided into several main categories. If you are
new, it might be an idea to browse the sections in the order they are
listed or to jump right on to the `Tutorials`_. If you get stuck or feel
the urge to help improve things, see the section on `How To Get And Give
Help`_.

.. toctree::

   Evennia-Introduction
   How-To-Get-And-Give-Help
   Contributing
   Soft-Code
   Using-MUX-as-a-Standard

.. _Evennia: http://www.evennia.com
.. _Search: Search|https://www.google.com/cse/publicurl?cx=010440404980795145992:6ztkvqc46je
.. _Index: Wiki-Index.html
.. _mailing list: https://groups.google.com/forum/#%21forum/evennia
.. _IRC: http://tinyurl.com/p22oofg


Installation and setup
----------------------

This chapter helps with installing and managing the server itself as well as figuring out where things go.

.. toctree::

   Getting-Started
   Start-Stop-Reload
   Choosing-An-SQL-Server
   Apache-Config
   Updating-Your-Game
   The-Settings-File
   Online-Setup


Admin Documentation
-------------------

   This chapter is aimed at game administrators – the higher-ups that possess shell access and are responsible for managing the game.

.. toctree::

   Banning
   IRC
   IMC2
   RSS
   Text-Encodings
   Internationalization


Builder Documentation
---------------------

This chapter contains information useful to world builders.

.. toctree::

   Building-Quickstart
   Colours
   Connection-Screen
   Batch-Processors
   Batch-Command-Processor
   Batch-Code-Processor
   Building-Permissions


Developer Documentation
-----------------------

This chapter details the inner workings of Evennia. It is useful both for game developers and for developers working on Evennia itself.

.. toctree::

   Coding-Introduction
   Game-Planning
   Version-Control
   Quirks
   Licensing


Server Components
-----------------

This chapter outline the technical components of Evennia.

.. toctree::

   ev-API
   Directory-Overview
   Server-Conf
   Portal-And-Server
   Sessions
   Session-Protocols
   Commands
   Command-Sets

   Typeclasses
   Objects
   Scripts
   Players
   Communications
   Attributes

   Locks
   Help-System
   Nicks
   Tags
   Portal-Sessions-and-Protocols
   Caches
   Web-Features
   TickerHandler
   Spawner
   OOB


Coding utilities
----------------

This chapter holds various coding utilities useful for working with Evennia.

.. toctree ::

   New-Models
   Execute-Python-Code
   Profiling
   Unit-Testing
   Coding-Utils
   Async-Process


Tutorials
---------

This chapter holds tutorials and step-by-step instructions on various Evennia topics.

.. toctree::

   First-Steps-Coding
   Tutorial-for-basic-MUSH-like-game

   Adding-Command-Tutorial
   Adding-Object-Typeclass-Tutorial
   Tutorial-World-Introduction
   Command-Duration
   Command-Prompt
   Default-Exit-Errors
   Implementing-a-game-rule-system
   Manually-Configuring-Colour
   Ticker-Scripts
   Weather-Tutorial
   Zones
   Web-Tutorial
   Web-Character-View-Tutorial


Appendix
--------

.. toctree::

   Links
   Default-Command-Help
   Evennia-Devel
    """
    return index


# Unused:
# Home
# Admin-Documentation
# Builder-Docs
# Developer-Central
# Tutorials
# Screenshot
# Workshop-Default-Game
# Workshop
# Wiki-Index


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

            with open(outfile, "w") as f:
                f.write(rest_text)

if __name__ == "__main__":
    md2rst()

