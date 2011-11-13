#
#
# This creates a Google wiki page for all default commands with __doc__ strings. 
#
# Import this from a Django-aware shell, then call run_update.
#
#

import os, sys
import imp
print 
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))))))
os.environ['DJANGO_SETTINGS_MODULE'] = 'game.settings'

from src.commands.default import cmdset_default
from src.commands.default import cmdset_unloggedin
from src.commands.default import cmdset_ooc

HEADER = \
"""#summary Auto-generated list of default Evennia commands

= Commands in Evennia's default command set = 

_Note: This wiki page is auto-generated from the current status of the code base and should not be edited manually._

The commands are ordered after their given help category, which should usually match a module in `src/commands/default`. So
for example, the code for a command in the "General" category is most likely to be found in `src/commands/default/general.py`.

The default [Commands#Command_Sets command set] currently contains %i commands in %i categories. More information about 
how commands work can be found in the [Commands Command documentation].

<wiki:toc max_depth="3" />

"""
CATEGORY = \
"""== %s == 
[https://code.google.com/p/evennia/source/browse/src/commands/default/%s.py Link to Python module]
"""

ENTRY = \
"""=== %s ===
 * `key` = `%s`
 * `aliases` = `%s` 
 * [Locks locks] = `%s` 
 * [HelpSystem help_category] = `%s` 
 * [HelpSystem#Auto-help_system Auto-help] (`__doc__ string`) = 
{{{%s}}}
"""

def get_command_docs(sets):
    """
    Extract all commands from the command set
    """
    cmddict = {}
    for iset, cmdset in enumerate(sets):
        for command in cmdset.commands:
            key = command.key    
            aliases = command.__class__.__dict__.get("aliases", None)
            if not aliases: aliases = ["<None>"]
            locks = command.__class__.__dict__.get("locks", None)
            if not locks: locks = "<No access>"
            help_category = command.__class__.__dict__.get("help_category", "General").capitalize()
            if iset == 1:
                # we are in the unloggedin set.
                help_category = "Unloggedin"
            if not help_category in cmddict:
                cmddict[help_category] = [(key, aliases, locks, help_category, command.__doc__)]
            else:
                cmddict[help_category].append((key, aliases, locks, help_category, command.__doc__))
    return cmddict
        
def write_wiki_page(cmddict, filename="DefaultCommandHelp.wiki"):
    """
    Write a properly formatted wiki page
    """
    string = HEADER % (sum([len(clist) for clist in cmddict.values()]), len(cmddict))
    for help_category, cmdlist in sorted(cmddict.items()):
        string += CATEGORY % (help_category, help_category.lower())
        for cmdtup in sorted(cmdlist, key= lambda x: x[0]):
            string += ENTRY % (cmdtup[0], cmdtup[0], ", ".join(list(cmdtup[1])), cmdtup[2], 
                               cmdtup[3], cmdtup[4])
    wfile = open(filename, 'w')
    wfile.write(string)
    wfile.close()

def run_update():
    fname = "DefaultCommandHelp.wiki"
    sets = [cmdset_default.DefaultCmdSet(), cmdset_unloggedin.UnloggedinCmdSet(), cmdset_ooc.OOCCmdSet()]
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


