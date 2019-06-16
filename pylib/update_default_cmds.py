#
# This creates a Google wiki page for all default commands with __doc__ strings.
#
# Import this from a Django-aware shell, then call run_update.
#
#

import os
import sys
import collections
import glob
from os.path import sep, abspath, dirname, join as pathjoin


__all__ = ("run_update")

SRC_ROOT = "https://github.com/evennia/evennia/tree/master/evennia"

# evennia setup --------

OUT_DIR = dirname(dirname(abspath(__file__)))
EV_ROOT = pathjoin(dirname(dirname(dirname(abspath(__file__)))), "evennia")
GAME_DIR = pathjoin(dirname(dirname(dirname(abspath(__file__)))), "mygame")

print("Evennia root: {}, Game dir: {}".format(EV_ROOT, GAME_DIR))

sys.path.insert(1, EV_ROOT)
sys.path.insert(1, GAME_DIR)
os.chdir(GAME_DIR)

os.environ["DJANGO_SETTINGS_MODULE"] = "server.conf.settings"

import django  # noqa
django.setup()


import evennia  # noqa
evennia._init()

# ----- end evennia setup

from evennia.commands.default import (
    cmdset_character, cmdset_account, cmdset_unloggedin, cmdset_session)  # noqa
from evennia.utils.utils import all_from_module, mod_import  # noqa


HEADER = """
[](Auto-generated-listing-of-default-Evennia-commands)

> *This page is auto-generated. Do not modify - your changes will be lost. Report problems to the
[issue tracker](https://github.com/evennia/evennia/issues).*

The full set of default Evennia commands currently contains {ncommands} commands in {nfiles} source
files.  Our policy for adding default commands is outlined [here](Using-Mux-as-a-Standard). More
information about how commands work can be found in the documentation for [Commands](Commands).


"""

TOC = """
## A-Z

{toc}

## A-Z by source file

{toc_files}

## Command details

These are generated from the auto-documentation and are ordered by their source file location in
[evennia/commands/default/](https://github.com/evennia/evennia/tree/master/evennia/commands/default/)

"""

FILE_CATEGORY = """
### `{filename}`

[View {filename} source](https://github.com/evennia/evennia/tree/master/evennia/commands/default/{filename})

"""

ENTRY = """
#### {cmdkey} ({cmdclassname})
```
    {docstring}
```
- **key:** *{cmdkey}*
- **aliases:** {aliases}
- **[locks](Locks):** *"{locks}"*
- **[`help_category`](Help-System):** *"{help_category}"*
- **Source:** class `{cmdclassname}` in [{cmdfile}](https://github.com/evennia/evennia/tree/master/evennia/commands/default/{cmdfile}).
Belongs to command set *'{cmdsetname}'* of class `{cmdsetclassname}` in [{cmdsetfilename}](https://github.com/evennia/evennia/tree/master/evennia/commands/default/{cmdsetfile}).
{extra}
"""


def get_command_docs(directory="commands/default/"):
    """
    Loads all commands from their locations
    """
    directory = os.path.join(os.path.dirname(os.path.abspath(evennia.__file__)), directory)
    print("directory set to %s" % directory)

    NOUSE = ("muxcommand.py", "syscommands.py", "tests.py")

    cmddict = collections.defaultdict(list)
    for filename in glob.glob(directory + sep + "*.py"):
        fname = filename.split(sep)[-1]

        if fname.startswith("cmdset_") or \
                fname.startswith("_") or fname in NOUSE:
            continue

        print("reading %s ..." % fname)

        module = mod_import(filename)
        allist = module.__all__
        props = all_from_module(module)

        for cls in props.values():
            if not callable(cls):
                continue
            clsname = cls.__name__
            if clsname not in allist:
                continue
            key = cls.key
            doc = cls.__doc__.strip('\n').strip()
            aliases = cls.__dict__.get("aliases", "<None>")
            locks = cls.__dict__.get("locks", "cmd:all()")
            help_category = cls.__dict__.get("help_category", "General").capitalize()
            extra = ""
            if key.startswith("__"):
                extra = ("\n*OBS: This is a [[System Command|Commands]]. System "
                         "commands have fixed keys and are called by the server "
                         "in specific situations.*")

            cmddict[filename].append({"key": key,
                                      "clsname": clsname,
                                      "aliases": aliases,
                                      "fname": fname,
                                      "locks": locks,
                                      "help_category": help_category,
                                      "doc": doc,
                                      "extra": extra})
    return cmddict


def get_cmdset_contents():
    """
    Creates a mapping {CmdClassName:setname}
    """
    sets = [(cmdset_character.CharacterCmdSet(), "cmdset_character.py"),
            (cmdset_unloggedin.UnloggedinCmdSet(), "cmdset_unloggedin.py"),
            (cmdset_account.AccountCmdSet(), "cmdset_account.py"),
            (cmdset_session.SessionCmdSet(), "cmdset_session.py")]

    setdict = collections.defaultdict(list)
    for (cmdset, filename) in sets:
        cmdset_classname = cmdset.__class__.__name__
        cmdset_key = cmdset.key

        for cmd in cmdset.commands:
            cmdclass_name = cmd.__class__.__name__
            setdict[cmdclass_name] = {"key": cmdset_key,
                                      "clsname": cmdset_classname,
                                      "fname": filename}

    return setdict


def create_toc(cmddict):
    """
    Creates a TOC list
    """
    toc = []
    wikilink = "https://github.com/evennia/evennia/wiki/Default-Command-Help#wiki-%s-%s"
    for fname, cmdlist in cmddict.items():
        for cmdinfo in cmdlist:
            cmdkey = cmdinfo["key"]
            cmdkey = "`{}`".format(cmdkey) if cmdkey.startswith("_") else cmdkey
            keylink = cmdkey.lower().strip("@").replace("_", "-").replace(" ", "-")
            clsname = cmdinfo["clsname"].lower().replace("_", "-").replace(" ", "-")
            wlink = wikilink % (keylink, clsname)
            doc = cmdinfo["doc"].strip().split("\n")
            shortdoc = " - " + doc[0] if len(doc) > 0 else ""
            toc.append((cmdkey, wlink, shortdoc))
    # restructure into a sorted list
    toc = sorted(toc, key=lambda info: info[0])
    tocstring = "\n".join("- [{}]({}){}".format(*tup) for tup in toc)
    return tocstring


def create_toc_files(cmddict):
    """
    Create a TOC of file categories
    """
    toc = []
    wikilink = "https://github.com/evennia/evennia/wiki/Default-Command-Help#{}"
    for fname in sorted(cmddict):
        shortfile = fname.split(sep)[-1]
        wlink = wikilink.format(shortfile.replace(".", ""))
        toc.append("- [{}]({})".format(shortfile, wlink))
    return "\n".join(toc)


def write_wiki_page(cmddict, setdict, filename="Default-Command-Help.md"):
    """
    Write a properly formatted wiki page
    """
    # create header
    string = HEADER.format(ncommands=(sum([len(clist) for clist in cmddict.values()])),
                           nfiles=len(cmddict))
    # create list of commands with brief explanation
    string += TOC.format(toc=create_toc(cmddict),
                         toc_files=create_toc_files(cmddict))

    # create long list of commands with details
    for fname, cmdlist in sorted(cmddict.items()):
        shortfile = fname.split(sep)[-1]
        string += FILE_CATEGORY.format(filename=shortfile)

        for cmdinfo in sorted(cmdlist, key=lambda info: info["key"]):
            cmdclsname = cmdinfo["clsname"]
            cmdsetinfo = setdict.get(cmdclsname,
                                     {"key": "<Unknown>",
                                      "clsname": "<Unknown>",
                                      "fname": ""})
            aliases = ", ".join("*{}*".format(alias)
                                for alias in cmdinfo["aliases"]),
            aliases = aliases if aliases else ""

            string += ENTRY.format(cmdkey=cmdinfo["key"],
                                   cmdclassname=cmdinfo["clsname"],
                                   cmdsetname=cmdsetinfo["key"],
                                   cmdsetclassname=cmdsetinfo["clsname"],
                                   aliases=", ".join("*{}*".format(alias)
                                                     for alias in cmdinfo["aliases"]),
                                   locks=cmdinfo["locks"],
                                   help_category=cmdinfo["help_category"],
                                   docstring=cmdinfo["doc"].strip(),
                                   cmdfile=shortfile,
                                   cmdsetfilename=cmdsetinfo["fname"].split(sep)[-1],
                                   cmdsetfile=cmdsetinfo["fname"],
                                   extra=cmdinfo["extra"])
    with open(filename, 'w') as f:
        print("writing %s ..." % filename)
        f.write(string)


def run_update():
    fname = pathjoin(OUT_DIR, "Default-Command-Help.md")

    cmd_dict = get_command_docs()
    print("... obtained command docs.")

    set_dict = get_cmdset_contents()
    print("... obtained cmdset contents.")

    ncmd = sum([len(clist) for clist in cmd_dict.values()])
    ncat = len(cmd_dict)
    print("... parsed %i commands in %i files." % (ncmd, ncat))

    write_wiki_page(cmd_dict, set_dict, filename=fname)
    print("... Sucessfully re-created %s" % fname)


if __name__ == "__main__":
    print("running update ...")

    run_update()
