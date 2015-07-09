*Under construction*

The EvMenu utility class is located in [evennia/utils/evmenu.py](https://github.com/evennia/evennia/blob/master/evennia/utils/evmenu.py) and allows to easily add interactive menus to the game. 

A menu consists of two components, a Python module with functions, each representing a node in the menu tree, an instance of `evennia.utils.evmenu.EvMenu` initiated with the path to said module.

### The Menu nodes

A menu consists of series of *menu nodes* that the user moves between by entering choices from a list tied to each node. *All* global-level functions in that module, whose name does not start with `_`, will be considered to be menu nodes. The name of the functions are the lookup-names of the nodes. Classes and other variables will be ignored, meaning you can define the nodes together with Commands (like the one starting the menu in the first place). The menu node functions must be on one of the following forms: 

```python
def menunodename(caller):
    # code
    return text, options

def menunodename2(caller, raw_input):
    # code
    return text, options  
```

Each function  can have either one or two arguments depending on what data you need in that node - the menu mechanism will analyze the function before calling it to make sure to always call it correctly. 

 - `caller` (Object or Player): The object using the menu - usually a Character.
 - `raw_input` (str): The raw input string entered on the *previous* node (that is, the command entered to get to this node. On the starting-node of the menu, this will be an empty string. 

Each function must return two variables, 

 - `text` (str or tuple): This text will be displayed when the user reaches this node. If this is a tuple, then the first element of the tuple will be considered the displayed text and the second the help-text to display when the user enters the `help` command on this node. 
- `options` (tuple or dict): This is a tuple of dictionaries, one dictionary for each option made available at this node. If only one option is available, the tuple can be skipped. The dictionary has the following possible keys: 
 - `key` (str or tuple): This text will be shown as the the option's "name" and the user can enter this key  to select that option. If this is given as a tuple, the first entry in the tuple will act as the displayed key and the others as aliases to that entry. Make sure all aliases are unique to that option! If no `key` is given, the option will automatically be numbered `1..N` (in fact, the user will always be able to use the number, also if not given). If the key (or one of its aliases) is set to `"_default"`, this option will be used if no other option matches. There should only be one `_default` per set of options.
 - `desc` (str): This is a longer description shown to the right of the `key` in the option list. 
 - `goto` (str): This is a node identifier (function name) to go to if this node is selected. 
 - `exec` (str or callable): When selecting this option, this will be executed *first*, before the `goto` brings the user to the next node. If a string, the string should point to the name of a valid menu node. This will be executed (but its return values are not used). If a callable, this should accept either one or two arguments, like a menu node. 


#### The creation of the menu 

```python
EvMenu(caller, menu_module_path,
         startnode="start",
         cmdset_mergetype="Replace", cmdset_priority=1,
         allow_quit=True, cmd_on_quit="look")
```

 - `caller` is a reference to the object using the menu. This object will get a new [CmdSet](CmdSet) assigned to it, for handling the menu. 
 - `menu_module_path` is a python path to a module with menu-node functions. It will use all global-level functions (only) in this module as menu-nodes. It can also point back to the same module where `EvMenu` is defined 
 - `startnode` is a 

This is usually put into a [Command](Commands) to kick the menu into gear:

```python
from evennia import Command
from evennia.utils.evmenu import EvMenu

class CmdStartMenu(Command)
```