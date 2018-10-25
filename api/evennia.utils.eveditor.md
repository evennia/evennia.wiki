
**Source:** [evennia/utils/eveditor.py#L0](https://github.com/evennia/evennia/blob/master/evennia/utils/eveditor.py#L0) | **[^up](evennia.utils)**

-------------------

EvEditor (Evennia Line Editor)

This implements an advanced line editor for editing longer texts
in-game. The editor mimics the command mechanisms of the "VI" editor
(a famous line-by-line editor) as far as reasonable.

Features of the editor:

 - undo/redo.
 - edit/replace on any line of the buffer.
 - search&replace text anywhere in buffer.
 - formatting of buffer, or selection, to certain width + indentations.
 - allow to echo the input or not, depending on your client.

To use the editor, just import EvEditor from this module
and initialize it:

    from evennia.utils.eveditor import EvEditor

    EvEditor(caller, loadfunc=None, savefunc=None, quitfunc=None, key="", persistent=True)

 - caller is the user of the editor, the one to see all feedback.
 - loadfunc(caller) is called when the editor is first launched; the
   return from this function is loaded as the starting buffer in the
   editor.
 - safefunc(caller, buffer) is called with the current buffer when
   saving in the editor. The function should return True/False depending
   on if the saving was successful or not.
 - quitfunc(caller) is called when the editor exits. If this is given,
   no automatic quit messages will be given.
 - key is an optional identifier for the editing session, to be
   displayed in the editor.
 - persistent means the editor state will be saved to the database making it
   survive a server reload. Note that using this mode, the load- save-
   and quit-funcs must all be possible to pickle - notable unusable
   callables are class methods and functions defined inside other
   functions. With persistent=False, no such restriction exists.
 - code set to True activates features on the EvEditor to enter Python code.

In addition, the EvEditor can be used to enter Python source code,
and offers basic handling of indentation.

-------------------

**Module global variables**

*No variables found.*

-------------------

**Module functions**

*No functions in this module.*

-------------------

 **Module classes** (classes defined in this module are _**bold**_)

- object (_builtin_)
  - [CmdSet](evennia.commands.cmdset#cmdset)
    - _**[EvEditorCmdSet](evennia.utils.eveditor#eveditorcmdset)**_
    - _**[SaveYesNoCmdSet](evennia.utils.eveditor#saveyesnocmdset)**_
  - [Command](evennia.commands.command#command)
    - _**[CmdEditorBase](evennia.utils.eveditor#cmdeditorbase)**_
      - _**[CmdEditorGroup](evennia.utils.eveditor#cmdeditorgroup)**_
      - _**[CmdLineInput](evennia.utils.eveditor#cmdlineinput)**_
    - _**[CmdSaveYesNo](evennia.utils.eveditor#cmdsaveyesno)**_
  - newobject
    - _**[EvEditor](evennia.utils.eveditor#eveditor)**_

-------------------

*No functions found.*

-------------------

## CmdEditorBase
[[src](https://github.com/evennia/evennia/blob/master/evennia/utils/eveditor.py#L214)]


 *Base parent for editor commands*



### CmdEditorBase.`__init__`
[[src](https://github.com/evennia/evennia/blob/master/evennia/commands/command.py#L164)]

```python
__init__(self, **kwargs)
```


 *The lockhandler works the same as for objects.*
 *optional kwargs will be set as properties on the Command at runtime,*
 *overloading evential same-named class properties.*





### CmdEditorBase.parse
[[src](https://github.com/evennia/evennia/blob/master/evennia/utils/eveditor.py#L223)]

```python
parse(self)
```


 *Handles pre-parsing*

 *Editor commands are on the form*
 - ****: cmd [li] [w] [txt]

 *Where all arguments are optional.*
li  - line number (int), starting from 1. This could also
  be a range given as <l>:<l>.
w   - word(s) (string), could be encased in quotes.
txt - extra text (string), could be encased in quotes.



-------------------

## CmdEditorGroup
[[src](https://github.com/evennia/evennia/blob/master/evennia/utils/eveditor.py#L386)]


 *Commands for the editor*



### CmdEditorGroup.`__init__`
[[src](https://github.com/evennia/evennia/blob/master/evennia/commands/command.py#L164)]

```python
__init__(self, **kwargs)
```


 *The lockhandler works the same as for objects.*
 *optional kwargs will be set as properties on the Command at runtime,*
 *overloading evential same-named class properties.*





### CmdEditorGroup.func
[[src](https://github.com/evennia/evennia/blob/master/evennia/utils/eveditor.py#L397)]

```python
func(self)
```


 *This command handles all the in-editor :-style commands. Since*
 *each command is small and very limited, this makes for a more*
 *efficient presentation.*

### CmdEditorGroup.parse
[[src](https://github.com/evennia/evennia/blob/master/evennia/utils/eveditor.py#L223)]

```python
parse(self)
```


 *Handles pre-parsing*

 *Editor commands are on the form*
 - ****: cmd [li] [w] [txt]

 *Where all arguments are optional.*
li  - line number (int), starting from 1. This could also
  be a range given as <l>:<l>.
w   - word(s) (string), could be encased in quotes.
txt - extra text (string), could be encased in quotes.



-------------------

## CmdLineInput
[[src](https://github.com/evennia/evennia/blob/master/evennia/utils/eveditor.py#L346)]


 *No command match - Inputs line of text into buffer.*



### CmdLineInput.`__init__`
[[src](https://github.com/evennia/evennia/blob/master/evennia/commands/command.py#L164)]

```python
__init__(self, **kwargs)
```


 *The lockhandler works the same as for objects.*
 *optional kwargs will be set as properties on the Command at runtime,*
 *overloading evential same-named class properties.*





### CmdLineInput.func
[[src](https://github.com/evennia/evennia/blob/master/evennia/utils/eveditor.py#L353)]

```python
func(self)
```


 *Adds the line without any formatting changes.*

 *If the editor handles code, it might add automatic*
 *indentation.*

### CmdLineInput.parse
[[src](https://github.com/evennia/evennia/blob/master/evennia/utils/eveditor.py#L223)]

```python
parse(self)
```


 *Handles pre-parsing*

 *Editor commands are on the form*
 - ****: cmd [li] [w] [txt]

 *Where all arguments are optional.*
li  - line number (int), starting from 1. This could also
  be a range given as <l>:<l>.
w   - word(s) (string), could be encased in quotes.
txt - extra text (string), could be encased in quotes.



-------------------

## CmdSaveYesNo
[[src](https://github.com/evennia/evennia/blob/master/evennia/utils/eveditor.py#L171)]


 *Save the editor state on quit. This catches*
 *nomatches (defaults to Yes), and avoid saves only if*
 *command was given specifically as "no" or "n".*



### CmdSaveYesNo.`__init__`
[[src](https://github.com/evennia/evennia/blob/master/evennia/commands/command.py#L164)]

```python
__init__(self, **kwargs)
```


 *The lockhandler works the same as for objects.*
 *optional kwargs will be set as properties on the Command at runtime,*
 *overloading evential same-named class properties.*





### CmdSaveYesNo.func
[[src](https://github.com/evennia/evennia/blob/master/evennia/utils/eveditor.py#L182)]

```python
func(self)
```


 *Implement the yes/no choice.*



-------------------

## EvEditor
[[src](https://github.com/evennia/evennia/blob/master/evennia/utils/eveditor.py#L692)]


 *This defines a line editor object. It creates all relevant commands*
 *and tracks the current state of the buffer. It also cleans up after*
 *itself.*



### EvEditor.`__init__`
[[src](https://github.com/evennia/evennia/blob/master/evennia/utils/eveditor.py#L700)]

```python
__init__(self, caller, loadfunc=None, savefunc=None, quitfunc=None, key="", \
    persistent=False, codefunc=False)
```


 *Launches a full in-game line editor, mimicking the functionality of VIM.*

#### Args:
 - **caller** (Object):  Who is using the editor.
 - **loadfunc** (callable, optional):  This will be called as
  `loadfunc(caller)` when the editor is first started. Its
  return will be used as the editor's starting buffer.
 - **savefunc** (callable, optional):  This will be called as
  `savefunc(caller, buffer)` when the save-command is given and
  is used to actually determine where/how result is saved.
  It should return `True` if save was successful and also
  handle any feedback to the user.
 - **quitfunc** (callable, optional):  This will optionally be
  called as `quitfunc(caller)` when the editor is
  exited. If defined, it should handle all wanted feedback
  to the user.
 - **quitfunc_args** (tuple, optional):  Optional tuple of arguments to
  supply to `quitfunc`.
 - **key** (str, optional):  An optional key for naming this
  session and make it unique from other editing sessions.
 - **persistent** (bool, optional):  Make the editor survive a reboot. Note
  that if this is set, all callables must be possible to pickle
 - **codefunc** (bool, optional):  If given, will run the editor in code mode.
  This will be called as `codefunc(caller, buf)`.

#### Notes:
In persistent mode, all the input callables (savefunc etc)
must be possible to be *pickled*, this excludes e.g.
callables that are class methods or functions defined
dynamically or as part of another function. In
non-persistent mode no such restrictions exist.





### EvEditor.decrease_indent
[[src](https://github.com/evennia/evennia/blob/master/evennia/utils/eveditor.py#L989)]

```python
decrease_indent(self)
```


 *Decrease automatic indentation by 1 level.*

### EvEditor.deduce_indent
[[src](https://github.com/evennia/evennia/blob/master/evennia/utils/eveditor.py#L953)]

```python
deduce_indent(self, line, buffer)
```


 *Try to deduce the level of indentation of the given line.*

### EvEditor.display_buffer
[[src](https://github.com/evennia/evennia/blob/master/evennia/utils/eveditor.py#L907)]

```python
display_buffer(self, buf=None, offset=0, linenums=True, \
    options={'raw': False})
```


 *This displays the line editor buffer, or selected parts of it.*

#### Args:
 - **buf** (str, optional):  The buffer or part of buffer to display.
 - **offset** (int, optional):  If `buf` is set and is not the full buffer,
  `offset` should define the actual starting line number, to
  get the linenum display right.
 - **linenums** (bool, optional):  Show line numbers in buffer.
 - **options**:  raw (bool, optional): Tell protocol to not parse
  formatting information.

### EvEditor.display_help
[[src](https://github.com/evennia/evennia/blob/master/evennia/utils/eveditor.py#L942)]

```python
display_help(self)
```


 *Shows the help entry for the editor.*

### EvEditor.get_buffer
[[src](https://github.com/evennia/evennia/blob/master/evennia/utils/eveditor.py#L811)]

```python
get_buffer(self)
```


 *Return:*
 - **buffer** (str):  The current buffer.

### EvEditor.increase_indent
[[src](https://github.com/evennia/evennia/blob/master/evennia/utils/eveditor.py#L996)]

```python
increase_indent(self)
```


 *Increase automatic indentation by 1 level.*

### EvEditor.load_buffer
[[src](https://github.com/evennia/evennia/blob/master/evennia/utils/eveditor.py#L797)]

```python
load_buffer(self)
```


 *Load the buffer using the load function hook.*

### EvEditor.quit
[[src](https://github.com/evennia/evennia/blob/master/evennia/utils/eveditor.py#L840)]

```python
quit(self)
```


 *Cleanly exit the editor.*

### EvEditor.save_buffer
[[src](https://github.com/evennia/evennia/blob/master/evennia/utils/eveditor.py#L856)]

```python
save_buffer(self)
```


 *Saves the content of the buffer.*

### EvEditor.swap_autoindent
[[src](https://github.com/evennia/evennia/blob/master/evennia/utils/eveditor.py#L1003)]

```python
swap_autoindent(self)
```


 *Swap automatic indentation on or off.*

### EvEditor.update_buffer
[[src](https://github.com/evennia/evennia/blob/master/evennia/utils/eveditor.py#L819)]

```python
update_buffer(self, buf)
```


 *This should be called when the buffer has been changed*
 *somehow.  It will handle unsaved flag and undo updating.*

#### Args:
 - **buf** (str):  The text to update the buffer with.

### EvEditor.update_undo
[[src](https://github.com/evennia/evennia/blob/master/evennia/utils/eveditor.py#L875)]

```python
update_undo(self, step=None)
```


 *This updates the undo position.*

#### Args:
 - **step** (int, optional):  The amount of steps
  to progress the undo position to. This
  may be a negative value for undo and
  a positive value for redo.



-------------------

## EvEditorCmdSet
[[src](https://github.com/evennia/evennia/blob/master/evennia/utils/eveditor.py#L676)]


 *CmdSet for the editor commands*



### EvEditorCmdSet.`__init__`
[[src](https://github.com/evennia/evennia/blob/master/evennia/commands/cmdset.py#L165)]

```python
__init__(self, cmdsetobj=None, key=None)
```


 *Creates a new CmdSet instance.*

#### Args:
 - **cmdsetobj** (Session, Account, Object, optional):  This is the database object
  to which this particular instance of cmdset is related. It
  is often a character but may also be a regular object, Account
  or Session.
 - **key** (str, optional):  The idenfier for this cmdset. This
  helps if wanting to selectively remov cmdsets.





### EvEditorCmdSet.at_cmdset_creation
[[src](https://github.com/evennia/evennia/blob/master/evennia/utils/eveditor.py#L681)]

```python
at_cmdset_creation(self)
```






-------------------

## SaveYesNoCmdSet
[[src](https://github.com/evennia/evennia/blob/master/evennia/utils/eveditor.py#L197)]


 *Stores the yesno question*



### SaveYesNoCmdSet.`__init__`
[[src](https://github.com/evennia/evennia/blob/master/evennia/commands/cmdset.py#L165)]

```python
__init__(self, cmdsetobj=None, key=None)
```


 *Creates a new CmdSet instance.*

#### Args:
 - **cmdsetobj** (Session, Account, Object, optional):  This is the database object
  to which this particular instance of cmdset is related. It
  is often a character but may also be a regular object, Account
  or Session.
 - **key** (str, optional):  The idenfier for this cmdset. This
  helps if wanting to selectively remov cmdsets.





### SaveYesNoCmdSet.at_cmdset_creation
[[src](https://github.com/evennia/evennia/blob/master/evennia/utils/eveditor.py#L203)]

```python
at_cmdset_creation(self)
```


 *at cmdset creation*





