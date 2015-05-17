
**Source:** [evennia/contrib/menusystem.py#L0](https://github.com/evennia/evennia/blob/master/evennia/contrib/menusystem.py#L0) | **[^up](evennia.contrib)**

-------------------

Evennia menu system.

Contribution - Griatch 2011

This module offers the ability for admins to let their game be fully
or partly menu-driven. Menu choices can be numbered or use arbitrary
keys. There are also some formatting options, such a putting options
in one or more columns.

The menu system consists of a MenuTree object populated by MenuNode
objects. Nodes are linked together with automatically created commands
so the player may select and traverse the menu. Each node can display
text and show options, but also execute a callback to act on the
system and the calling object when they are selected.

There is also a simple Yes/No function as well as a one-level choice
function supplied. This will create a one-off Yes/No question or a
one-level choice. These helpers will execute a given callback
depending on which choice was made.

To start a menu, define the nodes of the menu and then add the
following to a command `func` you can call:

```python

menu = MenuTree(self.caller, nodes=(...))
menu.start()

```

This will switch you into menu-mode. See `contrib/menu_login.py` for an
example of usage.


For a simple demonstration, add `CmdMenuTest` from this module to the default cmdset.

-------------------

**Module global variables**

- **CMD_NOMATCH**
- **CMD_NOINPUT**

-------------------

**Module functions**

- [prompt_choice](evennia.contrib.menusystem#prompt_choice)
- [prompt_yesno](evennia.contrib.menusystem#prompt_yesno)

-------------------

 **Module classes** (classes defined in this module are _**bold**_)

- object (_builtin_)
  - instancemethod (_builtin_)
  - [CmdSet](evennia.commands.cmdset#cmdset)
    - _**[MenuCmdSet](evennia.contrib.menusystem#menucmdset)**_
  - [Command](evennia.commands.command#command)
    - _**[CmdMenuNode](evennia.contrib.menusystem#cmdmenunode)**_
    - _**[CmdMenuTest](evennia.contrib.menusystem#cmdmenutest)**_
  - _**[MenuNode](evennia.contrib.menusystem#menunode)**_
  - _**[MenuTree](evennia.contrib.menusystem#menutree)**_
- [CmdLook](evennia.commands.default.general#cmdlook)
  - _**[CmdMenuLook](evennia.contrib.menusystem#cmdmenulook)**_
- [CmdHelp](evennia.commands.default.help#cmdhelp)
  - _**[CmdMenuHelp](evennia.contrib.menusystem#cmdmenuhelp)**_

-------------------

### prompt_choice
[[src](https://github.com/evennia/evennia/blob/master/evennia/contrib/menusystem.py#L497)]

```python
prompt_choice(caller, question="", prompts=None, choicefunc=None, \
    force_choose=False)
```


 > This sets up a simple choice questionnaire. Question will be
 > asked, followed by a series of prompts. Note that this isn't
 > making use of the menu node system but uses the MenuCmdSet.

#### Args:
 - **caller** (object):  The object calling and being offered the choice
 - **question** (str, optional):  Text describing the offered choice
 - **prompts** (list, optional):  List of strings defining the available choises.
 - **choicefunc** (function, optional):  A function called as
  `choicefunc(self)` when a choice is made. Inside this function,
  `self.caller` is available and `self.prompt_index` is the index
  (starting with 0) matching the chosen prompt in the `prompts` list.
force_choose - force user to make a choice

#### Examples:

```python
  def mychoice(self):
  self.caller.msg("Index of choice is %s." % self.prompt_index)

  prompt_choice(caller, "Make a choice:", prompts=["A","B","C"], choicefunc=mychoice)
```

When triggering the above from a command or @py prompt you get the following options:

>>> Make a choice:
  [1] A
  [2] B
  [3] C
<<< 2
>>> Index of choice is 1.


### prompt_yesno
[[src](https://github.com/evennia/evennia/blob/master/evennia/contrib/menusystem.py#L423)]

```python
prompt_yesno(caller, question="", yesfunc=None, nofunc=None, default="N")
```


 > This sets up a simple yes/no questionnaire. Question will be
 > asked, followed by a Y/[N] prompt where the [x] signifies the
 > default selection. Note that this isn't actually making use of the
 > menu node system, but does use the MenuCmdSet.

#### Args:
 - **caller** (Object):  The object triggering the prompt.
 - **question** (str, optional):  The Yes/No question asked.
 - **yesfunc** (function, optional):  Callback for a Yes answer.
 - **nofunc** (functionm optional):  Callback for a No answer.
 - **default** (str, optional):  Default used if caller just hits
  return. Either `"Y"` or `"N"`



-------------------

## CmdMenuHelp
[[src](https://github.com/evennia/evennia/blob/master/evennia/contrib/menusystem.py#L108)]


 > help

 > Usage:
  help

 > Get help specific to the menu, if available. If not,
 > works like the normal help command.



### CmdMenuHelp.`__init__`
[[src](https://github.com/evennia/evennia/blob/master/evennia/commands/command.py#L152)]

```python
__init__(self, **kwargs)
```


 > The lockhandler works the same as for objects.
 > optional kwargs will be set as properties on the Command at runtime,
 > overloading evential same-named class properties.





### CmdMenuHelp.func
[[src](https://github.com/evennia/evennia/blob/master/evennia/contrib/menusystem.py#L123)]

```python
func(self)
```


 > implement the menu help command



-------------------

## CmdMenuLook
[[src](https://github.com/evennia/evennia/blob/master/evennia/contrib/menusystem.py#L80)]


 > ooc look

 > Usage:
  look

 > This is a Menu version of the look command. It will normally show
 > the options available, otherwise works like the normal look
 > command.



### CmdMenuLook.`__init__`
[[src](https://github.com/evennia/evennia/blob/master/evennia/commands/command.py#L152)]

```python
__init__(self, **kwargs)
```


 > The lockhandler works the same as for objects.
 > optional kwargs will be set as properties on the Command at runtime,
 > overloading evential same-named class properties.





### CmdMenuLook.func
[[src](https://github.com/evennia/evennia/blob/master/evennia/contrib/menusystem.py#L96)]

```python
func(self)
```


 > implement the menu look command



-------------------

## CmdMenuNode
[[src](https://github.com/evennia/evennia/blob/master/evennia/contrib/menusystem.py#L56)]


 > Parent for menu selection commands.



### CmdMenuNode.`__init__`
[[src](https://github.com/evennia/evennia/blob/master/evennia/commands/command.py#L152)]

```python
__init__(self, **kwargs)
```


 > The lockhandler works the same as for objects.
 > optional kwargs will be set as properties on the Command at runtime,
 > overloading evential same-named class properties.





### CmdMenuNode.func
[[src](https://github.com/evennia/evennia/blob/master/evennia/contrib/menusystem.py#L68)]

```python
func(self)
```


 > Execute a selection



-------------------

## CmdMenuTest
[[src](https://github.com/evennia/evennia/blob/master/evennia/contrib/menusystem.py#L613)]


 > testing menu module

 > Usage:
  menu
  menu yesno

 > This will test the menu system. The normal operation will produce
 > a small menu tree you can move around in. The 'yesno' option will
 > instead show a one-time yes/no question.



### CmdMenuTest.`__init__`
[[src](https://github.com/evennia/evennia/blob/master/evennia/commands/command.py#L152)]

```python
__init__(self, **kwargs)
```


 > The lockhandler works the same as for objects.
 > optional kwargs will be set as properties on the Command at runtime,
 > overloading evential same-named class properties.





### CmdMenuTest.func
[[src](https://github.com/evennia/evennia/blob/master/evennia/contrib/menusystem.py#L631)]

```python
func(self)
```


 > Testing the menu system



-------------------

## MenuCmdSet
[[src](https://github.com/evennia/evennia/blob/master/evennia/contrib/menusystem.py#L135)]


 > Cmdset for the menu. Will replace all other commands.
 > This always has a few basic commands available.

 > Note that you must always supply a way to exit the
 > cmdset manually!



### MenuCmdSet.`__init__`
[[src](https://github.com/evennia/evennia/blob/master/evennia/commands/cmdset.py#L160)]

```python
__init__(self, cmdsetobj=None, key=None)
```


 > Creates a new CmdSet instance.

#### Args:
 - **cmdsetobj** (Session, Player, Object, optional):  This is the database object
  to which this particular instance of cmdset is related. It
  is often a character but may also be a regular object, Player
  or Session.
 - **key** (str, optional):  The idenfier for this cmdset. This
  helps if wanting to selectively remov cmdsets.





### MenuCmdSet.at_cmdset_creation
[[src](https://github.com/evennia/evennia/blob/master/evennia/contrib/menusystem.py#L151)]

```python
at_cmdset_creation(self)
```


 > populate cmdset



-------------------

## MenuNode
[[src](https://github.com/evennia/evennia/blob/master/evennia/contrib/menusystem.py#L265)]


 > This represents a node in a menu tree. The node will display its
 > textual content and offer menu links to other nodes (the relevant
 > commands are created automatically)



### MenuNode.`__init__`
[[src](https://github.com/evennia/evennia/blob/master/evennia/contrib/menusystem.py#L272)]

```python
__init__(self, key, text="", links=None, linktexts=None, keywords=None, \
    cols=1, helptext=None, selectcmds=None, callback=None, \
    nodefaultcmds=False, separator="")
```


 > Initialize the node.

#### Args:
 - **key** (str):  The unique identifier of this node.
 - **text** (str, optional):  The text that will be displayed at
  top when viewing this node.
#### Kwargs:
 - **links** (list):  A liist of keys for unique menunodes this is connected to.
  The actual keys will not printed - keywords will be
  used (or a number)
linktexts (list)- A list of texts to describe the links. Must
  match order of `links` list if defined. Entries can be
  None to not generate any extra text for a particular
  link.
 - **keywords** (list):  A list of unique keys for choosing links. Must
  match links list. If not given, index numbers will be
  used.  Also individual list entries can be None and
  will be replaed by indices. If CMD_NOMATCH or
  CMD_NOENTRY, no text will be generated to indicate the
  option exists.
 - **cols** (int):  How many columns to use for displaying options.
 - **helptext** (str):  If defined, this is shown when using the help command
  instead of the normal help index.
 - **selectcmds** (list):  A list of custom cmdclasses for
  handling each option.  Must match links list, but some
  entries may be set to None to use default menu cmds.
  The given command's key will be used for the menu list
  entry unless it's CMD_NOMATCH or CMD_NOENTRY, in which
  case no text will be generated. These commands have
  access to self.menutree and so can be used to select
  nodes.
 - **callback** (function):  Function callback. This will be
  called as callback(currentnode) just before this node is
  loaded (i.e. as soon as possible as it's been selected
  from another node).  currentnode.caller is available.
 - **nodefaultcmds** (bool):  If `True`, don't offer the default
  help and look commands in the node
 - **separator** (str):  This string will be put on the line
  between menu nodes.





### MenuNode.init
[[src](https://github.com/evennia/evennia/blob/master/evennia/contrib/menusystem.py#L383)]

```python
init(self, menutree)
```


 > Called by menu tree. Initializes the commands needed by
 > the menutree structure.



-------------------

## MenuTree
[[src](https://github.com/evennia/evennia/blob/master/evennia/contrib/menusystem.py#L160)]


 > The menu tree object holds the full menu structure consisting of
 > MenuNodes. Each node is identified by a unique key.  The tree
 > allows for traversal of nodes as well as entering and exiting the
 > tree as needed. For safety, being in a menu will not survive a
 > server reboot.

 > A menutree has two special node keys given by 'startnode' and
 > 'endnode' arguments. The startnode is where the user will start
 > upon first entering the menu.  The endnode need not actually
 > exist, the moment it is linked to and that link is used, the menu
 > will be exited and cleanups run. The default keys for these are
 > 'START' and 'END' respectively.



### MenuTree.`__init__`
[[src](https://github.com/evennia/evennia/blob/master/evennia/contrib/menusystem.py#L176)]

```python
__init__(self, caller, nodes=None, startnode="START", endnode="END", \
    exec_end="look")
```


 > We specify startnode/endnode so that the system knows where to
 > enter and where to exit the menu tree. If nodes is given, it
 > should be a list of valid node objects to add to the tree.

 > caller (Object): The caller triggering the menu
 > nodes (tuple, optional): A tuple of `MenuNode` objects. This need
  not be in any particular order.
 > startnode (str, optional): The key of the first `MenuNode` to jump
  to when starting the menu. Defaults to "START".
 > endnode (str, optional): The key of the end node. When
  instructed to go to this node (by any means), the menu
  will be gracefully exited. Defaults to "END".
 > exec_end (str, optional): If not `None`, this command name will be executed
  directly after the menu system has been exited. It is
  normally useful for making sure the user realizes their UI
  mode has changed.





### MenuTree.add
[[src](https://github.com/evennia/evennia/blob/master/evennia/contrib/menusystem.py#L213)]

```python
add(self, menunode)
```


 > Add a menu node object to the tree. Each node itself keeps
 > track of which nodes it is connected to.

#### Args:
 - **menunode** (MenuNode):  The node to add.

### MenuTree.goto
[[src](https://github.com/evennia/evennia/blob/master/evennia/contrib/menusystem.py#L223)]

```python
goto(self, key)
```


 > Go to a key in the tree. This sets up the cmdsets on the
 > caller so that they match the choices in that node.

#### Args:
 - **key** (str):  The node-key to go to.

### MenuTree.start
[[src](https://github.com/evennia/evennia/blob/master/evennia/contrib/menusystem.py#L206)]

```python
start(self)
```


 > Initialize the menu and go to the starting node.





