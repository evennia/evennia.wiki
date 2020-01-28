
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

- object
  - [CmdSet](evennia.commands.cmdset#cmdset)
    - _**[EvEditorCmdSet](evennia.utils.eveditor#eveditorcmdset)**_
    - _**[SaveYesNoCmdSet](evennia.utils.eveditor#saveyesnocmdset)**_
  - [Command](evennia.commands.command#command)
    - _**[CmdEditorBase](evennia.utils.eveditor#cmdeditorbase)**_
      - _**[CmdEditorGroup](evennia.utils.eveditor#cmdeditorgroup)**_
      - _**[CmdLineInput](evennia.utils.eveditor#cmdlineinput)**_
    - _**[CmdSaveYesNo](evennia.utils.eveditor#cmdsaveyesno)**_
  - _**[EvEditor](evennia.utils.eveditor#eveditor)**_

-------------------

*No functions found.*

-------------------

## CmdEditorBase
[[src](https://github.com/evennia/evennia/blob/master/evennia/utils/eveditor.py#L218)]


 *Base parent for editor commands*



### CmdEditorBase.`__init__`
[[src](https://github.com/evennia/evennia/blob/master/evennia/commands/command.py#L167)]

```python
__init__(self, **kwargs)
```


 *The lockhandler works the same as for objects.*
 *optional kwargs will be set as properties on the Command at runtime,*
 *overloading evential same-named class properties.*







-------------------

## CmdEditorGroup
[[src](https://github.com/evennia/evennia/blob/master/evennia/utils/eveditor.py#L395)]


 *Commands for the editor*



### CmdEditorGroup.`__init__`
[[src](https://github.com/evennia/evennia/blob/master/evennia/commands/command.py#L167)]

```python
__init__(self, **kwargs)
```


 *The lockhandler works the same as for objects.*
 *optional kwargs will be set as properties on the Command at runtime,*
 *overloading evential same-named class properties.*







-------------------

## CmdLineInput
[[src](https://github.com/evennia/evennia/blob/master/evennia/utils/eveditor.py#L355)]


 *No command match - Inputs line of text into buffer.*



### CmdLineInput.`__init__`
[[src](https://github.com/evennia/evennia/blob/master/evennia/commands/command.py#L167)]

```python
__init__(self, **kwargs)
```


 *The lockhandler works the same as for objects.*
 *optional kwargs will be set as properties on the Command at runtime,*
 *overloading evential same-named class properties.*







-------------------

## CmdSaveYesNo
[[src](https://github.com/evennia/evennia/blob/master/evennia/utils/eveditor.py#L172)]


 *Save the editor state on quit. This catches*
 *nomatches (defaults to Yes), and avoid saves only if*
 *command was given specifically as "no" or "n".*



### CmdSaveYesNo.`__init__`
[[src](https://github.com/evennia/evennia/blob/master/evennia/commands/command.py#L167)]

```python
__init__(self, **kwargs)
```


 *The lockhandler works the same as for objects.*
 *optional kwargs will be set as properties on the Command at runtime,*
 *overloading evential same-named class properties.*







-------------------

## EvEditor
[[src](https://github.com/evennia/evennia/blob/master/evennia/utils/eveditor.py#L755)]


 *This defines a line editor object. It creates all relevant commands*
 *and tracks the current state of the buffer. It also cleans up after*
 *itself.*



### EvEditor.`__init__`
[[src](https://github.com/evennia/evennia/blob/master/evennia/utils/eveditor.py#L763)]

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







-------------------

## EvEditorCmdSet
[[src](https://github.com/evennia/evennia/blob/master/evennia/utils/eveditor.py#L737)]


 *CmdSet for the editor commands*



### EvEditorCmdSet.`__init__`
[[src](https://github.com/evennia/evennia/blob/master/evennia/commands/cmdset.py#L174)]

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







-------------------

## SaveYesNoCmdSet
[[src](https://github.com/evennia/evennia/blob/master/evennia/utils/eveditor.py#L199)]


 *Stores the yesno question*



### SaveYesNoCmdSet.`__init__`
[[src](https://github.com/evennia/evennia/blob/master/evennia/commands/cmdset.py#L174)]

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









