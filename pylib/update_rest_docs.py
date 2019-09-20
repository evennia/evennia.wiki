#!/usr/bin/python
# -*- coding: utf-8 -*-

"""
Converts the markdown-files in the repo ro ReST
format, for use by e.g. ReadTheDocs or for
output to PDF.
"""

import glob, re
import subprocess
import time
from os.path import sep

PANDOC_EXE = "pandoc"
OUTDIR = ".." + sep + "sphinx"
WIKI_DIR = ".."

def create_index(full=True):
    """
    Build index file
    """

    now = time.strftime("%A %B %d, %Y, at %H:%M (GMT+1)")
    index = \
    """
Introduction
------------

This is the manual of `Evennia`_, the open source Python MU\* creation system.
You should hopefully find all you need to know about coding with, extending and
using the code base among these pages.  If you have further questions you are
welcome to ask them in the `Developer online chat`_ or, if you don't have time
to hang around for an answer, on the `Mailing list`_.

Please note that this ReadTheDocs version of the documentation is
auto-converted from the original documentation found in the `Evennia wiki`_. It
represents the wiki as it looked on *{now}*.

The converted version is supplied as a service for those wanting to have access
to the documentation in an offline format, on their tablet or printed on paper.
The conversion unfortunately means that there are occational conversion
artifacts. Notably inter-documentation links and images may not work. This
should hopefully not affect readability or understanding, but is something to
keep in mind.
""".format(now=now)

    toc = """
.. _Evennia: http://www.evennia.com
.. _Evennia wiki: https://github.com/evennia/evennia/wiki
.. _Developer online chat: http://webchat.freenode.net/?channels=evennia&uio=MT1mYWxzZSY5PXRydWUmMTE9MTk1JjEyPXRydWUbb
.. _Mailing list: https://groups.google.com/forum/#!forum/evennia


.. toctree::
   :maxdepth: 2

   Evennia-Introduction
   How-To-Get-And-Give-Help
   Contributing
   Soft-Code
   Using-MUX-as-a-Standard
   Game-Planning



Installation and setup
----------------------

This chapter helps with installing and managing the server itself as well as figuring out where things go.

.. toctree::
   :maxdepth: 2

   Getting-Started
   Start-Stop-Reload
   Choosing-An-SQL-Server
   Apache-Config
   Updating-Your-Game
   Server-Conf
   Online-Setup


Admin Documentation
-------------------

This chapter is aimed at game administrators – the higher-ups that possess shell access and are responsible for managing the game.

.. toctree::
   :maxdepth: 2

   Banning
   IRC
   IMC2
   RSS
   Text-Encodings
   Internationalization
   Client-Support-Grid


Builder Documentation
---------------------

This chapter contains information useful to world builders and designers.

.. toctree::
   :maxdepth: 2

   Building-Quickstart
   TextTags
   Building-Permissions
   Connection-Screen
   Batch-Processors
   Batch-Command-Processor
   Batch-Code-Processor
   Spawner
   Tutorial-World-Introduction


Developer Basics
----------------

This chapter gives an introduction to coding with Evennia.

.. toctree::
   :maxdepth: 2

   Coding-Introduction
   Execute-Python-Code
   Quirks
   Licensing


Server Components
-----------------

This chapter details the inner workings of Evennia. It is useful both for game developers and for developers working on Evennia itself.


.. toctree::
   :maxdepth: 2

   ev-API
   Directory-Overview

   Server-Conf
   Portal-And-Server
   Sessions
   Messagepath
   OOB
   Inputfuncs
   Custom-Protocols

   Commands
   Command-Sets

   Typeclasses
   Objects
   Scripts
   Accounts
   Communications
   Signals

   Attributes
   Nicks
   Tags

   Locks
   Help-System
   TickerHandler
   MonitorHandler
   Spawner
   EvMenu
   EvMore
   EvEditor

   Web-Features


Coding utilities
----------------

This chapter explains various coding utilities and coding practices useful for working with Evennia.

.. toctree ::
   :maxdepth: 2

   New-Models
   Coding-Utils
   Version-Control
   Profiling

   Unit-Testing
   Setting-up-PyCharm
   Using-Travis
   Async-Process


Tutorials
---------

This chapter holds tutorials and step-by-step instructions on various Evennia topics.

.. toctree::
   :maxdepth: 2

   Python-basic-introduction
   Python-basic-introduction-part-two

   Version-Control

   First-Steps-Coding
   Tutorial-for-basic-MUSH-like-game

   Adding-Command-Tutorial
   Adding-Object-Typeclass-Tutorial
   Tutorial:-Searching-For-Objects

   Command-Prompt
   Tutorial:--Aggressive-NPCs
   Tutorial:--NPC's-listening
   Tutorial:--Vehicles
   NPC-shop-Tutorial

   Static-In-Game-Map
   Dynamic-In-Game-Map

   Implementing-a-game-rule-system
   Turn-based-Combat-System
   Evennia-for-roleplaying-sessions

   Command-Prompt
   Zones
   Command-Duration
   Command-Cooldown
   Mass-and-weight-for-objects
   Default-Exit-Errors
   Tutorial:-Tweeting-Game-Stats
   Gametime-Tutorial
   Coordinates

   Dialogues-in-events
   A-voice-operated-elevator-using-events

   Add-a-simple-new-web-page
   Web-Tutorial

   Web-Character-View-Tutorial
   Help-System-Tutorial
   Add-a-wiki-on-your-website
   Web-Character-Generation

   Bootstrap-&-Evennia
   Bootstrap-Components-and-Utilities

   Evennia-for-Diku-Users
   Evennia-for-MUSH-Users


Appendix
--------

This chapter groups various extra resources and pieces of information.

.. toctree::
   :maxdepth: 2

   Links
   Default-Command-Help
   Evennia-Devel

    """

    if full:
        return index + toc
    else:
        return toc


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
    proc = subprocess.Popen([PANDOC_EXE, '--from=markdown_github', '--to=rst',
                             '--reference-links','--smart','--toc'],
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
            print("converting %s -> %s" % (filename, outfile))
            with open(filename) as f:
                markdown_text = f.read()
                if markdown_text.startswith("[]"):
                    markdown_text = "\n".join(markdown_text.split("\n")[1:])
                # fix references
                markdown_text = relink_references(markdown_text)

                # put a title at the front
                markdown_text = add_title(markdown_text, name)

                # convert from markdown to reST
                rest_text = call_pandoc(markdown_text.encode("utf-8"))
            # make a special conversion of Home.md, renaming
            # it index.rst and adding the rst-needed toctree
            # to the end of it
            if name == "Home":
                print("      Home.md -> index.rst")
                outfile = "%s%s%s" % (OUTDIR, sep, "index.rst")

                rest_text = create_index().encode('utf-8')

            with open(outfile, "w") as f:
                f.write(rest_text.decode("utf-8"))

if __name__ == "__main__":
    md2rst()
