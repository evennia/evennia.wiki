
**Source:** [evennia/contrib/lineeditor.py#L0](https://github.com/evennia/evennia/blob/master/evennia/contrib/lineeditor.py#L0) | **[^up](evennia.contrib)**

-------------------

Evennia Line Editor

Contribution - Griatch 2011

This implements an advanced line editor for editing longer texts
in-game. The editor mimics the command mechanisms of the VI editor as
far as possible.

Features of the editor:
    undo/redo.
    edit/replace on any line of the buffer.
    search&replace text anywhere in buffer.
    formatting of buffer, or selection, to certain width + indentations.
    allow to echo the input or not, depending on your client.


Whereas the editor is intended to be called from other commands that
requires more elaborate text editing of data, there is also a
stand-alone editor command for editing Attributes at the end of this
module. To use it just import and add it to your default `cmdset`.

-------------------

**Module global variables**

- **CMD_NOINPUT**
- **CMD_NOMATCH**
- **RE_GROUP**

-------------------

**Module functions**

*No functions in this module.*

-------------------

 **Module classes** (classes defined in this module are _**bold**_)

- object (_builtin_)
  - [CmdSet](evennia.commands.cmdset#cmdset)
    - _**[EditorCmdSet](evennia.contrib.lineeditor#editorcmdset)**_
  - [Command](evennia.commands.command#command)
    - _**[CmdEditor](evennia.contrib.lineeditor#cmdeditor)**_
    - _**[CmdEditorBase](evennia.contrib.lineeditor#cmdeditorbase)**_
      - _**[CmdEditorGroup](evennia.contrib.lineeditor#cmdeditorgroup)**_
      - _**[CmdLineInput](evennia.contrib.lineeditor#cmdlineinput)**_
  - _**[LineEditor](evennia.contrib.lineeditor#lineeditor)**_

-------------------

*No functions found.*

-------------------

## CmdEditor
[[src](https://github.com/evennia/evennia/blob/master/evennia/contrib/lineeditor.py#L631)]


 > Start editor

 > Usage:
  @editor <obj>/<attr>

 > This will start Evennia's powerful line editor to edit an
 > Attribute. The editor has a host of commands on its own. Use :h
 > for a list of commands.



### CmdEditor.`__init__`
[[src](https://github.com/evennia/evennia/blob/master/evennia/commands/command.py#L152)]

```python
__init__(self, **kwargs)
```


 > the lockhandler works the same as for objects.
 > optional kwargs will be set as properties on the Command at runtime,
 > overloading evential same-named class properties.





### CmdEditor.func
[[src](https://github.com/evennia/evennia/blob/master/evennia/contrib/lineeditor.py#L649)]

```python
func(self)
```


 > setup and start the editor



-------------------

## CmdEditorBase
[[src](https://github.com/evennia/evennia/blob/master/evennia/contrib/lineeditor.py#L37)]


 > Base parent for editor commands



### CmdEditorBase.`__init__`
[[src](https://github.com/evennia/evennia/blob/master/evennia/commands/command.py#L152)]

```python
__init__(self, **kwargs)
```


 > the lockhandler works the same as for objects.
 > optional kwargs will be set as properties on the Command at runtime,
 > overloading evential same-named class properties.





### CmdEditorBase.func
[[src](https://github.com/evennia/evennia/blob/master/evennia/contrib/lineeditor.py#L142)]

```python
func(self)
```


 > Implements the Editor commands

### CmdEditorBase.parse
[[src](https://github.com/evennia/evennia/blob/master/evennia/contrib/lineeditor.py#L47)]

```python
parse(self)
```


 > Handles pre-parsing

 > Editor commands are on the form
 - ****: cmd [li] [w] [txt]

 > Where all arguments are optional.
li  - line number (int), starting from 1. This could also
  be a range given as <l>:<l>.
w   - word(s) (string), could be encased in quotes.
txt - extra text (string), could be encased in quotes.



-------------------

## CmdEditorGroup
[[src](https://github.com/evennia/evennia/blob/master/evennia/contrib/lineeditor.py#L170)]


 > Commands for the editor



### CmdEditorGroup.`__init__`
[[src](https://github.com/evennia/evennia/blob/master/evennia/commands/command.py#L152)]

```python
__init__(self, **kwargs)
```


 > the lockhandler works the same as for objects.
 > optional kwargs will be set as properties on the Command at runtime,
 > overloading evential same-named class properties.





### CmdEditorGroup.func
[[src](https://github.com/evennia/evennia/blob/master/evennia/contrib/lineeditor.py#L180)]

```python
func(self)
```


 > This command handles all the in-editor :-style commands. Since
 > each command is small and very limited, this makes for a more
 > efficient presentation.

### CmdEditorGroup.parse
[[src](https://github.com/evennia/evennia/blob/master/evennia/contrib/lineeditor.py#L47)]

```python
parse(self)
```


 > Handles pre-parsing

 > Editor commands are on the form
 - ****: cmd [li] [w] [txt]

 > Where all arguments are optional.
li  - line number (int), starting from 1. This could also
  be a range given as <l>:<l>.
w   - word(s) (string), could be encased in quotes.
txt - extra text (string), could be encased in quotes.



-------------------

## CmdLineInput
[[src](https://github.com/evennia/evennia/blob/master/evennia/contrib/lineeditor.py#L147)]


 > No command match - Inputs line of text into buffer.



### CmdLineInput.`__init__`
[[src](https://github.com/evennia/evennia/blob/master/evennia/commands/command.py#L152)]

```python
__init__(self, **kwargs)
```


 > the lockhandler works the same as for objects.
 > optional kwargs will be set as properties on the Command at runtime,
 > overloading evential same-named class properties.





### CmdLineInput.func
[[src](https://github.com/evennia/evennia/blob/master/evennia/contrib/lineeditor.py#L154)]

```python
func(self)
```


 > Adds the line without any formatting changes.

### CmdLineInput.parse
[[src](https://github.com/evennia/evennia/blob/master/evennia/contrib/lineeditor.py#L47)]

```python
parse(self)
```


 > Handles pre-parsing

 > Editor commands are on the form
 - ****: cmd [li] [w] [txt]

 > Where all arguments are optional.
li  - line number (int), starting from 1. This could also
  be a range given as <l>:<l>.
w   - word(s) (string), could be encased in quotes.
txt - extra text (string), could be encased in quotes.



-------------------

## EditorCmdSet
[[src](https://github.com/evennia/evennia/blob/master/evennia/contrib/lineeditor.py#L392)]


 > CmdSet for the editor commands



### EditorCmdSet.`__init__`
[[src](https://github.com/evennia/evennia/blob/master/evennia/commands/cmdset.py#L143)]

```python
__init__(self, cmdsetobj=None, key=None)
```


 > Creates a new CmdSet instance.

 > cmdsetobj - this is the database object to which this particular
  instance of cmdset is related. It is often a character but
  may also be a regular object.







-------------------

## LineEditor
[[src](https://github.com/evennia/evennia/blob/master/evennia/contrib/lineeditor.py#L398)]


 > This defines a line editor object. It creates all relevant commands
 > and tracks the current state of the buffer. It also cleans up after
 > itself.



### LineEditor.`__init__`
[[src](https://github.com/evennia/evennia/blob/master/evennia/contrib/lineeditor.py#L405)]

```python
__init__(self, caller, loadfunc=None, loadfunc_args=None, savefunc=None, \
    savefunc_args=None, quitfunc=None, quitfunc_args=None, key="")
```


 > caller - who is using the editor.

 > loadfunc - this will be called as `func(*loadfunc_args)` when the
  editor is first started, e.g. for pre-loading text into it.
 > loadfunc_args - optional tuple of arguments to supply to `loadfunc`.
 > savefunc - this will be called as `func(*savefunc_args)` when the
  save-command is given and is used to actually determine
  where/how result is saved. It should return `True` if save
  was successful and also handle any feedback to the user.
 > savefunc_args - optional tuple of arguments to supply to `savefunc`.
 > quitfunc - this will optionally be called as `func(*quitfunc_args)`
  when the editor is exited. If defined, it should handle
  all wanted feedback to the user.
 > quitfunc_args - optional tuple of arguments to supply to `quitfunc`.

 > key = an optional key for naming this session (such as which attribute
  is being edited).





### LineEditor.display_buffer
[[src](https://github.com/evennia/evennia/blob/master/evennia/contrib/lineeditor.py#L552)]

```python
display_buffer(self, buf=None, offset=0, linenums=True)
```


 > This displays the line editor buffer, or selected parts of it.

 > If `buf` is set and is not the full buffer, `offset` should define
 > the starting line number, to get the linenum display right.

### LineEditor.display_help
[[src](https://github.com/evennia/evennia/blob/master/evennia/contrib/lineeditor.py#L579)]

```python
display_help(self)
```


 > Shows the help entry for the editor.

### LineEditor.quit
[[src](https://github.com/evennia/evennia/blob/master/evennia/contrib/lineeditor.py#L496)]

```python
quit(self)
```


 > Cleanly exit the editor.

### LineEditor.save_buffer
[[src](https://github.com/evennia/evennia/blob/master/evennia/contrib/lineeditor.py#L513)]

```python
save_buffer(self)
```


 > Saves the content of the buffer. The 'quitting' argument is a bool
 > indicating whether or not the editor intends to exit after saving.

### LineEditor.update_buffer
[[src](https://github.com/evennia/evennia/blob/master/evennia/contrib/lineeditor.py#L483)]

```python
update_buffer(self, buf)
```


 > This should be called when the buffer has been changed somehow.
 > It will handle unsaved flag and undo updating.

### LineEditor.update_undo
[[src](https://github.com/evennia/evennia/blob/master/evennia/contrib/lineeditor.py#L531)]

```python
update_undo(self, step=None)
```


 > This updates the undo position.





