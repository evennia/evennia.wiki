#
#
# This creates a Google wiki page for all default commands with __doc__ strings.
#
# Import this from a Django-aware shell, then call run_update.
#
#

import os, sys, collections
from os.path import dirname, abspath, sep

EVROOT = dirname(dirname(dirname(dirname(dirname(abspath(__file__))))))
EVGAME = "%s%s%s" % (EVROOT, sep, "game")
sys.path.insert(0, EVROOT)
sys.path.insert(1, EVGAME)
os.environ['DJANGO_SETTINGS_MODULE'] = 'game.settings'

from src.commands.default import cmdset_character, cmdset_player, cmdset_unloggedin

HEADER = \
"""#summary Auto-generated list of default Evennia commands

= Commands in Evennia's default command set =

_Note: This wiki page is auto-generated from the current status of the code base and should not be edited manually._

The commands are ordered after their given help category, which should usually match a module in `src/commands/default`. So
for example, the code for a command in the "General" category is most likely to be found in `src/commands/default/general.py`.

The commands that make up the default [Commands#Command_Sets command set] are divided into three sub-sets after which
objects they are defined on.
 * A _Player Command_ is a command in the PlayerCmdset, available only on Players, not on Objects/Characters. Since Players control Characters, the Player and Character cmdsets are normally merged together and the difference is not noticeable. Use e.g. the `@ooc` command to disconnect from the current character and see only the Player cmdset. Same-keyed command on the Character has higher priority than its Player equivalent, allowing to overload the OOC commands on a per-Character basis.
 * An _Unloggedin Command_ sits in !UnloggedinCmdset. They are specific to the login screen, before the session (User) has authenticated.
 * All other commands are _On-Character_ commands, commands defined in !CharacterCmdset and available in the game.

The full set of available commands (all three sub-sets above) currently contains %i commands in %i categories. More information about
how commands work can be found in the [Commands Command] documentation.

<wiki:toc max_depth="3" />

"""
CATEGORY = \
"""== %s ==
[https://code.google.com/p/evennia/source/browse/src/commands/default/%s.py Link to Python module]
"""

ENTRY = \
"""=== %s%s ===
 * `key` = `%s`
 * `aliases` = `%s`
 * [Locks locks] = `%s`
 * [HelpSystem help_category] = `%s`
 * [HelpSystem#Auto-help_system Auto-help] (`__doc__ string`) =
{{{
%s
}}}
"""

def get_command_docs(sets):
    """
    Extract all commands from the command set
    """
    cmddict = collections.defaultdict(list)
    for iset, cmdset in enumerate(sets):
        for command in cmdset.commands:
            key = command.key
            aliases = command.__class__.__dict__.get("aliases", None)
            if not aliases: aliases = ["<None>"]
            locks = command.__class__.__dict__.get("locks", None)
            if not locks: locks = "<No access>"
            help_category = command.__class__.__dict__.get("help_category", "General").capitalize()
            extra = ""
            if iset == 1:
                # we are in the unloggedin set.
                help_category = "Unloggedin"
                extra = " (Unloggedin command)"
            elif iset == 2:
                # we are in the Player cmdset.
                extra = " (Player command)"
            cmddict[help_category].append((key, aliases, locks, help_category, command.__doc__, extra))
    return cmddict

def write_wiki_page(cmddict, filename="DefaultCommandHelp.wiki"):
    """
    Write a properly formatted wiki page
    """
    string = HEADER % (sum([len(clist) for clist in cmddict.values()]), len(cmddict))
    for help_category, cmdlist in sorted(cmddict.items()):
        string += CATEGORY % (help_category, help_category.lower())
        for cmdtup in sorted(cmdlist, key=lambda tup: tup[0]):
            string += ENTRY % (cmdtup[0], cmdtup[5], cmdtup[0], ", ".join(list(cmdtup[1])), cmdtup[2],
                               cmdtup[3], cmdtup[4].strip('\n'))
    wfile = open(filename, 'w')
    wfile.write(string)
    wfile.close()

def run_update():
    fname = "DefaultCommandHelp.wiki"
    sets = [cmdset_character.CharacterCmdSet(),
            cmdset_unloggedin.UnloggedinCmdSet(),
            cmdset_player.PlayerCmdSet()]
    print "... obtained default cmdsets"
    cmd_dict = get_command_docs(sets)
    ncmd = sum([len(clist) for clist in cmd_dict.values()])
    ncat = len(cmd_dict)
    cats = ", ".join(cmd_dict.keys())
    print "... parsed %i commands in %i categories. (%s)" % (ncmd, ncat, cats)
    write_wiki_page(cmd_dict, filename=fname)
    print "... Sucessfully re-created %s" % fname

if __name__ == "__main__":
    print "running update ..."
    run_update()


