#
#
# This creates a Google wiki page for all default commands with __doc__ strings.
#
# Import this from a Django-aware shell, then call run_update.
#
#

import os, sys, collections, glob
from os.path import dirname, abspath, sep

EVROOT = "%s%s%s" % (dirname(dirname(abspath(__file__))), sep, "evennia-trunk")
EVGAME = "%s%s%s" % (EVROOT, sep, "game")
sys.path.insert(0, EVROOT)
sys.path.insert(1, EVGAME)
os.environ['DJANGO_SETTINGS_MODULE'] = 'game.settings'

from src.commands.default import cmdset_character, cmdset_player, cmdset_unloggedin
from src.utils.utils import all_from_module, mod_import
from django.conf import settings

SRC = settings.SRC_DIR

HEADER = \
"""[](Auto-generated list of default Evennia commands)

*This wiki page is auto-generated. Do not modify, your changes will be lost.*

The commands are ordered after their given help category, which often (but not always) match a module in `src/commands/default`. So
for example, the code for a command in the "General" category is most likely to be found in `src/commands/default/general.py`.
Note that this is not correct for some commands though - Player-level commands sit in `src/commands/default/player.py` and still belongs
to the "General" help category.

The full set of available commands (all three sub-sets above) currently contains {ncommands} commands in {nfiles} source files.
More information about how commands work can be found in the [[Command|Commands]] documentation.

<wiki:toc max_depth="3" />

"""

FILE_CATEGORY = \
"""## `{filename}`

[[View Source|https://github.com/evennia/evennia/tree/master/src/commands/default/{filename}]]

"""

ENTRY = \
"""### {cmdkey} ({cmdclassname})

Belongs to the [[Command Set|Command Sets]] {cmdsetname} ({cmdsetclassname}).

- `key` = `{cmdkey}`
- `aliases` = `{aliases}`
- [[Locks]] = `{locks}`
- [[help_category|Help System]] = `{help_category}`
- [[Auto-help|Help System]] (`__doc__ string`) =

```
    {docstring}
```

"""



def get_command_docs(directory="commands/default/"):
    """
    Loads all commands from their locations
    """
    directory = SRC + sep + directory
    print "directory set to %s" % directory
    NOUSE = ("muxcommand.py", "syscommands.py", "tests.py")

    cmddict = collections.defaultdict(list)
    for filename in glob.glob(directory + sep + "*.py"):
        fname = filename.split(sep)[-1]

        if fname.startswith("cmdset_") or \
                fname.startswith("_") or fname in NOUSE:
            continue

        print "reading %s ..." % fname

        module = mod_import(filename)
        allist = module.__all__
        props = all_from_module(module)

        for cls in props.values():
            if not callable(cls): continue
            clsname = cls.__name__
            if not clsname in allist: continue
            key = cls.key
            doc = cls.__doc__.strip('\n')
            aliases = cls.__dict__.get("aliases", "<None>")
            locks = cls.__dict__.get("locks", "cmd:all()")
            help_category = cls.__dict__.get("help_category", "General").capitalize()
            cmddict[filename].append({"key":key, "clsname":clsname, "aliases":aliases, "fname":fname,
                                      "locks":locks, "help_category":help_category, "doc":doc})
    return cmddict

def get_cmdset_contents():
    """
    Creates a mapping {CmdClassName:setname}
    """
    sets = [cmdset_character.CharacterCmdSet(),
            cmdset_unloggedin.UnloggedinCmdSet(),
            cmdset_player.PlayerCmdSet()]

    setdict = collections.defaultdict(list)
    for cmdset in sets:
        cmdset_classname = cmdset.__class__.__name__
        cmdset_key = cmdset.key

        for cmd in cmdset.commands:
            cmdclass_name = cmd.__class__.__name__
            setdict[cmdclass_name] = {"key":cmdset_key, "clsname":cmdset_classname}

    return setdict

def write_wiki_page(cmddict, setdict, filename="Default-Command-Help.md"):
    """
    Write a properly formatted wiki page
    """
    string = HEADER.format(ncommands=(sum([len(clist) for clist in cmddict.values()])),
                           nfiles=len(cmddict))

    for fname, cmdlist in sorted(cmddict.items()):
        shortfile = fname.split(sep)[-1]
        string += FILE_CATEGORY.format(filename=shortfile)

        for cmdinfo in sorted(cmdlist, key=lambda info: info["key"]):
            cmdclsname = cmdinfo["clsname"]
            cmdsetinfo = setdict.get(cmdclsname, {"key":"<Unknown>", "clsname":"<Unknown>"})
            string += ENTRY.format(cmdkey=cmdinfo["key"], cmdclassname=cmdinfo["clsname"],
                                   cmdsetname=cmdsetinfo["key"], cmdsetclassname=cmdsetinfo["clsname"],
                                   aliases=cmdinfo["aliases"],
                                   locks=cmdinfo["locks"], help_category=cmdinfo["help_category"],
                                   docstring=cmdinfo["doc"])
    with open(filename, 'w') as f:
        print "writing %s ..." % filename
        f.write(string)

def run_update():
    fname = "Default-Command-Help.md"

    cmd_dict = get_command_docs()
    print "... obtained command docs."

    set_dict = get_cmdset_contents()
    print "... obtained cmdset contents."

    ncmd = sum([len(clist) for clist in cmd_dict.values()])
    ncat = len(cmd_dict)
    print "... parsed %i commands in %i files." % (ncmd, ncat)

    write_wiki_page(cmd_dict, set_dict, filename=fname)
    print "... Sucessfully re-created %s" % fname

if __name__ == "__main__":
    print "running update ..."
    run_update()


