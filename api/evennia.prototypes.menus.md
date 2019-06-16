
**Source:** [evennia/prototypes/menus.py#L0](https://github.com/evennia/evennia/blob/master/evennia/prototypes/menus.py#L0) | **[^up](evennia.prototypes)**

-------------------

OLC Prototype menu nodes

-------------------

**Module global variables**

*No variables found.*

-------------------

**Module functions**

- [node_apply_diff](evennia.prototypes.menus#node_apply_diff)
- [node_destination](evennia.prototypes.menus#node_destination)
- [node_examine_entity](evennia.prototypes.menus#node_examine_entity)
- [node_home](evennia.prototypes.menus#node_home)
- [node_index](evennia.prototypes.menus#node_index)
- [node_key](evennia.prototypes.menus#node_key)
- [node_location](evennia.prototypes.menus#node_location)
- [node_prototype_desc](evennia.prototypes.menus#node_prototype_desc)
- [node_prototype_key](evennia.prototypes.menus#node_prototype_key)
- [node_prototype_save](evennia.prototypes.menus#node_prototype_save)
- [node_prototype_spawn](evennia.prototypes.menus#node_prototype_spawn)
- [node_validate_prototype](evennia.prototypes.menus#node_validate_prototype)
- [start_olc](evennia.prototypes.menus#start_olc)

-------------------

 **Module classes** (classes defined in this module are _**bold**_)

- Node
  - Q
- [TypedObject](evennia.typeclasses.models#typedobject)
  - [ObjectDB](evennia.objects.models#objectdb)
- newobject
  - [EvMenu](evennia.utils.evmenu#evmenu)
    - _**[OLCMenu](evennia.prototypes.menus#olcmenu)**_

-------------------

### node_apply_diff
[[src](https://github.com/evennia/evennia/blob/master/evennia/prototypes/menus.py#L2049)]

```python
node_apply_diff(caller, **kwargs)
```


 *Offer options for updating objects*


### node_destination
[[src](https://github.com/evennia/evennia/blob/master/evennia/prototypes/menus.py#L1688)]

```python
node_destination(caller)
```





### node_examine_entity
[[src](https://github.com/evennia/evennia/blob/master/evennia/prototypes/menus.py#L401)]

```python
node_examine_entity(caller, raw_string, **kwargs)
```


 *General node to view a text and then return to previous node.  Kwargs should contain "text" for*
 *the text to show and 'back" pointing to the node to return to.*


### node_home
[[src](https://github.com/evennia/evennia/blob/master/evennia/prototypes/menus.py#L1652)]

```python
node_home(caller)
```





### node_index
[[src](https://github.com/evennia/evennia/blob/master/evennia/prototypes/menus.py#L560)]

```python
node_index(caller)
```





### node_key
[[src](https://github.com/evennia/evennia/blob/master/evennia/prototypes/menus.py#L928)]

```python
node_key(caller)
```





### node_location
[[src](https://github.com/evennia/evennia/blob/master/evennia/prototypes/menus.py#L1621)]

```python
node_location(caller)
```





### node_prototype_desc
[[src](https://github.com/evennia/evennia/blob/master/evennia/prototypes/menus.py#L1718)]

```python
node_prototype_desc(caller)
```





### node_prototype_key
[[src](https://github.com/evennia/evennia/blob/master/evennia/prototypes/menus.py#L682)]

```python
node_prototype_key(caller)
```





### node_prototype_save
[[src](https://github.com/evennia/evennia/blob/master/evennia/prototypes/menus.py#L2130)]

```python
node_prototype_save(caller, **kwargs)
```


 *Save prototype to disk *


### node_prototype_spawn
[[src](https://github.com/evennia/evennia/blob/master/evennia/prototypes/menus.py#L2253)]

```python
node_prototype_spawn(caller, **kwargs)
```


 *Submenu for spawning the prototype*


### node_validate_prototype
[[src](https://github.com/evennia/evennia/blob/master/evennia/prototypes/menus.py#L377)]

```python
node_validate_prototype(caller, raw_string, **kwargs)
```


 *General node to view and validate a protototype*


### start_olc
[[src](https://github.com/evennia/evennia/blob/master/evennia/prototypes/menus.py#L2438)]

```python
start_olc(caller, session=None, prototype=None)
```


 *Start menu-driven olc system for prototypes.*

#### Args:
 - **caller** (Object or Account):  The entity starting the menu.
 - **session** (Session, optional):  The individual session to get data.
 - **prototype** (dict, optional):  Given when editing an existing
  prototype rather than creating a new one.



-------------------

## OLCMenu
[[src](https://github.com/evennia/evennia/blob/master/evennia/prototypes/menus.py#L2390)]


 *A custom EvMenu with a different formatting for the options.*



### OLCMenu.`__init__`
[[src](https://github.com/evennia/evennia/blob/master/evennia/utils/evmenu.py#L321)]

```python
__init__(self, caller, menudata, startnode="start", \
    cmdset_mergetype="Replace", cmdset_priority=1, auto_quit=True, \
    auto_look=True, auto_help=True, cmd_on_exit="look", \
    persistent=False, startnode_input="", session=None, debug=False, \
    **kwargs)
```


 *Initialize the menu tree and start the caller onto the first node.*

#### Args:
 - **caller** (Object, Account or Session):  The user of the menu.
 - **menudata** (str, module or dict):  The full or relative path to the module
  holding the menu tree data. All global functions in this module
  whose name doesn't start with '_ ' will be parsed as menu nodes.
  Also the module itself is accepted as input. Finally, a dictionary
  menu tree can be given directly. This must then be a mapping
  `{"nodekey":callable,...}` where `callable` must be called as
  and return the data expected of a menu node. This allows for
  dynamic menu creation.
 - **startnode** (str, optional):  The starting node name in the menufile.
 - **cmdset_mergetype** (str, optional):  'Replace' (default) means the menu
  commands will be exclusive - no other normal commands will
  be usable while the user is in the menu. 'Union' means the
  menu commands will be integrated with the existing commands
  (it will merge with `merge_priority`), if so, make sure that
  the menu's command names don't collide with existing commands
  in an unexpected way. Also the CMD_NOMATCH and CMD_NOINPUT will
  be overloaded by the menu cmdset. Other cmdser mergetypes
  has little purpose for the menu.
 - **cmdset_priority** (int, optional):  The merge priority for the
  menu command set. The default (1) is usually enough for most
  types of menus.
 - **auto_quit** (bool, optional):  Allow user to use "q", "quit" or
  "exit" to leave the menu at any point. Recommended during
  development!
 - **auto_look** (bool, optional):  Automatically make "looK" or "l" to
  re-show the last node. Turning this off means you have to handle
  re-showing nodes yourself, but may be useful if you need to
  use "l" for some other purpose.
 - **auto_help** (bool, optional):  Automatically make "help" or "h" show
  the current help entry for the node. If turned off, eventual
  help must be handled manually, but it may be useful if you
  need 'h' for some other purpose, for example.
 - **cmd_on_exit** (callable, str or None, optional):  When exiting the menu
  (either by reaching a node with no options or by using the
  in-built quit command (activated with `allow_quit`), this
  callback function or command string will be executed.
  The callback function takes two parameters, the caller then the
  EvMenu object. This is called after cleanup is complete.
  Set to None to not call any command.
 - **persistent** (bool, optional):  Make the Menu persistent (i.e. it will
  survive a reload. This will make the Menu cmdset persistent. Use
  with caution - if your menu is buggy you may end up in a state
  you can't get out of! Also note that persistent mode requires
  that all formatters, menu nodes and callables are possible to
  *pickle*. When the server is reloaded, the latest node shown will be completely
  re-run with the same input arguments - so be careful if you are counting
  up some persistent counter or similar - the counter may be run twice if
  reload happens on the node that does that. Note that if `debug` is True,
  this setting is ignored and assumed to be False.
 - **startnode_input** (str or (str, dict), optional):  Send an input text to `startnode` as if
  a user input text from a fictional previous node. If including the dict, this will
  be passed as **kwargs to that node. When the server reloads,
  the latest visited node will be re-run as `node(caller, raw_string, **kwargs)`.
 - **session** (Session, optional):  This is useful when calling EvMenu from an account
  in multisession mode > 2. Note that this session only really relevant
  for the very first display of the first node - after that, EvMenu itself
  will keep the session updated from the command input. So a persistent
  menu will *not* be using this same session anymore after a reload.
 - **debug** (bool, optional):  If set, the 'menudebug' command will be made available
  by default in all nodes of the menu. This will print out the current state of
  the menu. Deactivate for production use! When the debug flag is active, the
  `persistent` flag is deactivated.

#### Kwargs:
 - **any** (any):  All kwargs will become initialization variables on `caller.ndb._menutree`,
  to be available at run.

#### Raises:
 - **EvMenuError**:  If the start/end node is not found in menu tree.

#### Notes:
While running, the menu is stored on the caller as `caller.ndb._menutree`. Also
the current Session (from the Command, so this is still valid in multisession
environments) is available through `caller.ndb._menutree._session`. The `_menutree`
property is a good one for storing intermediary data on between nodes since it
will be automatically deleted when the menu closes.

In persistent mode, all nodes, formatters and callbacks in the menu must be
possible to be *pickled*, this excludes e.g. callables that are class methods
or functions defined dynamically or as part of another function. In
non-persistent mode no such restrictions exist.





### OLCMenu.display_helptext
[[src](https://github.com/evennia/evennia/blob/master/evennia/prototypes/menus.py#L2434)]

```python
display_helptext(self)
```




### OLCMenu.helptext_formatter
[[src](https://github.com/evennia/evennia/blob/master/evennia/prototypes/menus.py#L2428)]

```python
helptext_formatter(self, helptext)
```


 *Show help text*

### OLCMenu.nodetext_formatter
[[src](https://github.com/evennia/evennia/blob/master/evennia/prototypes/menus.py#L2395)]

```python
nodetext_formatter(self, nodetext)
```


 *Format the node text itself.*

### OLCMenu.options_formatter
[[src](https://github.com/evennia/evennia/blob/master/evennia/prototypes/menus.py#L2402)]

```python
options_formatter(self, optionlist)
```


 *Split the options into two blocks - olc options and normal options*





