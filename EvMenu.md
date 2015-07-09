*Under construction*

The EvMenu utility class is located in [evennia/utils/evmenu.py](https://github.com/evennia/evennia/blob/master/evennia/utils/evmenu.py) and allows to easily add interactive menus to the game. 

### Creating a menu 

A menu consists of two components, a Python module with *menu-node functions* and a call of the `EvMenu` class from `evennia.utils.evmenu`, pointing to that module. A menu-node function has one of the following forms: 

### The Menu nodes

A menu is built by a set of functions stored in the same Python module. All global-level functions in that module, whose name does not start with `_`, will be considered to be menu nodes. Classes and other variables will be ignored, meaning you can define the nodes together with Commands (like the one starting the menu in the first place). The menu node functions must be on one of the following forms: 

```python
def menunodename(caller):
    # code
    return text, options

def menunodename2(caller, raw_input):
    # code
    return text, options  
```

The name of these functions should be unique inside the module - the name is used as the menu-node's unique lookup function. 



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