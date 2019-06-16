
**Source:** [evennia/commands/default/batchprocess.py#L0](https://github.com/evennia/evennia/blob/master/evennia/commands/default/batchprocess.py#L0) | **[^up](evennia.commands.default)**

-------------------

Batch processors

These commands implements the 'batch-command' and 'batch-code'
processors, using the functionality in evennia.utils.batchprocessors.
They allow for offline world-building.

Batch-command is the simpler system. This reads a file (*.ev)
containing a list of in-game commands and executes them in sequence as
if they had been entered in the game (including permission checks
etc).

Batch-code is a full-fledged python code interpreter that reads blocks
of python code (*.py) and executes them in sequence. This allows for
much more power than Batch-command, but requires knowing Python and
the Evennia API.  It is also a severe security risk and should
therefore always be limited to superusers only.

-------------------

**Module global variables**

*No variables found.*

-------------------

**Module functions**

- [batch_cmd_exec](evennia.commands.default.batchprocess#batch_cmd_exec)
- [batch_code_exec](evennia.commands.default.batchprocess#batch_code_exec)
- [format_code](evennia.commands.default.batchprocess#format_code)
- [format_header](evennia.commands.default.batchprocess#format_header)
- [purge_processor](evennia.commands.default.batchprocess#purge_processor)
- [show_curr](evennia.commands.default.batchprocess#show_curr)
- [step_pointer](evennia.commands.default.batchprocess#step_pointer)

-------------------

 **Module classes** (classes defined in this module are _**bold**_)

- object
  - range
  - [CmdSet](evennia.commands.cmdset#cmdset)
    - _**[BatchInteractiveCmdSet](evennia.commands.default.batchprocess#batchinteractivecmdset)**_
    - _**[BatchSafeCmdSet](evennia.commands.default.batchprocess#batchsafecmdset)**_
- [Command](evennia.commands.command#command)
  - [MuxCommand](evennia.commands.default.muxcommand#muxcommand)
    - _**[CmdBatchCode](evennia.commands.default.batchprocess#cmdbatchcode)**_
    - _**[CmdBatchCommands](evennia.commands.default.batchprocess#cmdbatchcommands)**_
    - _**[CmdStateAbort](evennia.commands.default.batchprocess#cmdstateabort)**_
    - _**[CmdStateBB](evennia.commands.default.batchprocess#cmdstatebb)**_
    - _**[CmdStateBL](evennia.commands.default.batchprocess#cmdstatebl)**_
    - _**[CmdStateCC](evennia.commands.default.batchprocess#cmdstatecc)**_
    - _**[CmdStateHH](evennia.commands.default.batchprocess#cmdstatehh)**_
    - _**[CmdStateJJ](evennia.commands.default.batchprocess#cmdstatejj)**_
    - _**[CmdStateJL](evennia.commands.default.batchprocess#cmdstatejl)**_
    - _**[CmdStateLL](evennia.commands.default.batchprocess#cmdstatell)**_
    - _**[CmdStateNL](evennia.commands.default.batchprocess#cmdstatenl)**_
    - _**[CmdStateNN](evennia.commands.default.batchprocess#cmdstatenn)**_
    - _**[CmdStatePP](evennia.commands.default.batchprocess#cmdstatepp)**_
    - _**[CmdStateQQ](evennia.commands.default.batchprocess#cmdstateqq)**_
    - _**[CmdStateRR](evennia.commands.default.batchprocess#cmdstaterr)**_
    - _**[CmdStateRRR](evennia.commands.default.batchprocess#cmdstaterrr)**_
    - _**[CmdStateSL](evennia.commands.default.batchprocess#cmdstatesl)**_
    - _**[CmdStateSS](evennia.commands.default.batchprocess#cmdstatess)**_

-------------------

### batch_cmd_exec
[[src](https://github.com/evennia/evennia/blob/master/evennia/commands/default/batchprocess.py#L119)]

```python
batch_cmd_exec(caller)
```


 *Helper function for executing a single batch-command entry*


### batch_code_exec
[[src](https://github.com/evennia/evennia/blob/master/evennia/commands/default/batchprocess.py#L135)]

```python
batch_code_exec(caller)
```


 *Helper function for executing a single batch-code entry*


### format_code
[[src](https://github.com/evennia/evennia/blob/master/evennia/commands/default/batchprocess.py#L109)]

```python
format_code(entry)
```


 *Formats the viewing of code and errors*


### format_header
[[src](https://github.com/evennia/evennia/blob/master/evennia/commands/default/batchprocess.py#L88)]

```python
format_header(caller, entry)
```


 *Formats a header*


### purge_processor
[[src](https://github.com/evennia/evennia/blob/master/evennia/commands/default/batchprocess.py#L194)]

```python
purge_processor(caller)
```


 *This purges all effects running*
 *on the caller.*


### show_curr
[[src](https://github.com/evennia/evennia/blob/master/evennia/commands/default/batchprocess.py#L171)]

```python
show_curr(caller, showall=False)
```


 *Show the current position in stack*


### step_pointer
[[src](https://github.com/evennia/evennia/blob/master/evennia/commands/default/batchprocess.py#L153)]

```python
step_pointer(caller, step=1)
```


 *Step in stack, returning the item located.*

 *stackptr - current position in stack*
 *stack - the stack of units*
 *step - how many steps to move from stackptr*



-------------------

## BatchInteractiveCmdSet
[[src](https://github.com/evennia/evennia/blob/master/evennia/commands/default/batchprocess.py#L845)]


 *The cmdset for the interactive batch processor mode.*



### BatchInteractiveCmdSet.`__init__`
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







-------------------

## BatchSafeCmdSet
[[src](https://github.com/evennia/evennia/blob/master/evennia/commands/default/batchprocess.py#L831)]


 *The base cmdset for the batch processor.*
 *This sets a 'safe' @abort command that will*
 *always be available to get out of everything.*



### BatchSafeCmdSet.`__init__`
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







-------------------

## CmdBatchCode
[[src](https://github.com/evennia/evennia/blob/master/evennia/commands/default/batchprocess.py#L335)]


 *build from batch-code file*

 *Usage:*
@batchcode[/interactive] <python path to file>

 *Switch:*
  interactive - this mode will offer more control when
  executing the batch file, like stepping,
  skipping, reloading etc.
  debug - auto-delete all objects that has been marked as
  deletable in the script file (see example files for
  syntax). This is useful so as to to not leave multiple
  object copies behind when testing out the script.

 *Runs batches of commands from a batch-code text file (*.py).*



### CmdBatchCode.`__init__`
[[src](https://github.com/evennia/evennia/blob/master/evennia/commands/command.py#L171)]

```python
__init__(self, **kwargs)
```


 *The lockhandler works the same as for objects.*
 *optional kwargs will be set as properties on the Command at runtime,*
 *overloading evential same-named class properties.*







-------------------

## CmdBatchCommands
[[src](https://github.com/evennia/evennia/blob/master/evennia/commands/default/batchprocess.py#L223)]


 *build from batch-command file*

 *Usage:*
@batchcommands[/interactive] <python.path.to.file>

 *Switch:*
  interactive - this mode will offer more control when
  executing the batch file, like stepping,
  skipping, reloading etc.

 *Runs batches of commands from a batch-cmd text file (*.ev).*



### CmdBatchCommands.`__init__`
[[src](https://github.com/evennia/evennia/blob/master/evennia/commands/command.py#L171)]

```python
__init__(self, **kwargs)
```


 *The lockhandler works the same as for objects.*
 *optional kwargs will be set as properties on the Command at runtime,*
 *overloading evential same-named class properties.*







-------------------

## CmdStateAbort
[[src](https://github.com/evennia/evennia/blob/master/evennia/commands/default/batchprocess.py#L453)]


 *@abort*

 *This is a safety feature. It force-ejects us out of the processor and to*
 *the default cmdset, regardless of what current cmdset the processor might*
 *have put us in (e.g. when testing buggy scripts etc).*



### CmdStateAbort.`__init__`
[[src](https://github.com/evennia/evennia/blob/master/evennia/commands/command.py#L171)]

```python
__init__(self, **kwargs)
```


 *The lockhandler works the same as for objects.*
 *optional kwargs will be set as properties on the Command at runtime,*
 *overloading evential same-named class properties.*







-------------------

## CmdStateBB
[[src](https://github.com/evennia/evennia/blob/master/evennia/commands/default/batchprocess.py#L594)]


 *bb*

 *Backwards to previous command. No commands*
 *are executed.*



### CmdStateBB.`__init__`
[[src](https://github.com/evennia/evennia/blob/master/evennia/commands/command.py#L171)]

```python
__init__(self, **kwargs)
```


 *The lockhandler works the same as for objects.*
 *optional kwargs will be set as properties on the Command at runtime,*
 *overloading evential same-named class properties.*







-------------------

## CmdStateBL
[[src](https://github.com/evennia/evennia/blob/master/evennia/commands/default/batchprocess.py#L616)]


 *bl*

 *Backwards to previous command, viewing its full*
 *source. No commands are executed.*



### CmdStateBL.`__init__`
[[src](https://github.com/evennia/evennia/blob/master/evennia/commands/command.py#L171)]

```python
__init__(self, **kwargs)
```


 *The lockhandler works the same as for objects.*
 *optional kwargs will be set as properties on the Command at runtime,*
 *overloading evential same-named class properties.*







-------------------

## CmdStateCC
[[src](https://github.com/evennia/evennia/blob/master/evennia/commands/default/batchprocess.py#L696)]


 *cc*

 *Continue to process all remaining*
 *commands.*



### CmdStateCC.`__init__`
[[src](https://github.com/evennia/evennia/blob/master/evennia/commands/command.py#L171)]

```python
__init__(self, **kwargs)
```


 *The lockhandler works the same as for objects.*
 *optional kwargs will be set as properties on the Command at runtime,*
 *overloading evential same-named class properties.*







-------------------

## CmdStateHH
[[src](https://github.com/evennia/evennia/blob/master/evennia/commands/default/batchprocess.py#L788)]


 *Help command*



### CmdStateHH.`__init__`
[[src](https://github.com/evennia/evennia/blob/master/evennia/commands/command.py#L171)]

```python
__init__(self, **kwargs)
```


 *The lockhandler works the same as for objects.*
 *optional kwargs will be set as properties on the Command at runtime,*
 *overloading evential same-named class properties.*







-------------------

## CmdStateJJ
[[src](https://github.com/evennia/evennia/blob/master/evennia/commands/default/batchprocess.py#L725)]


 *jj <command number>*

 *Jump to specific command number*



### CmdStateJJ.`__init__`
[[src](https://github.com/evennia/evennia/blob/master/evennia/commands/command.py#L171)]

```python
__init__(self, **kwargs)
```


 *The lockhandler works the same as for objects.*
 *optional kwargs will be set as properties on the Command at runtime,*
 *overloading evential same-named class properties.*







-------------------

## CmdStateJL
[[src](https://github.com/evennia/evennia/blob/master/evennia/commands/default/batchprocess.py#L749)]


 *jl <command number>*

 *Jump to specific command number and view its full source.*



### CmdStateJL.`__init__`
[[src](https://github.com/evennia/evennia/blob/master/evennia/commands/command.py#L171)]

```python
__init__(self, **kwargs)
```


 *The lockhandler works the same as for objects.*
 *optional kwargs will be set as properties on the Command at runtime,*
 *overloading evential same-named class properties.*







-------------------

## CmdStateLL
[[src](https://github.com/evennia/evennia/blob/master/evennia/commands/default/batchprocess.py#L471)]


 *ll*

 *Look at the full source for the current*
 *command definition.*



### CmdStateLL.`__init__`
[[src](https://github.com/evennia/evennia/blob/master/evennia/commands/command.py#L171)]

```python
__init__(self, **kwargs)
```


 *The lockhandler works the same as for objects.*
 *optional kwargs will be set as properties on the Command at runtime,*
 *overloading evential same-named class properties.*







-------------------

## CmdStateNL
[[src](https://github.com/evennia/evennia/blob/master/evennia/commands/default/batchprocess.py#L572)]


 *nl*

 *Go to next command, viewing its full source.*
 *No commands are executed.*



### CmdStateNL.`__init__`
[[src](https://github.com/evennia/evennia/blob/master/evennia/commands/command.py#L171)]

```python
__init__(self, **kwargs)
```


 *The lockhandler works the same as for objects.*
 *optional kwargs will be set as properties on the Command at runtime,*
 *overloading evential same-named class properties.*







-------------------

## CmdStateNN
[[src](https://github.com/evennia/evennia/blob/master/evennia/commands/default/batchprocess.py#L551)]


 *nn*

 *Go to next command. No commands are executed.*



### CmdStateNN.`__init__`
[[src](https://github.com/evennia/evennia/blob/master/evennia/commands/command.py#L171)]

```python
__init__(self, **kwargs)
```


 *The lockhandler works the same as for objects.*
 *optional kwargs will be set as properties on the Command at runtime,*
 *overloading evential same-named class properties.*







-------------------

## CmdStatePP
[[src](https://github.com/evennia/evennia/blob/master/evennia/commands/default/batchprocess.py#L486)]


 *pp*

 *Process the currently shown command definition.*



### CmdStatePP.`__init__`
[[src](https://github.com/evennia/evennia/blob/master/evennia/commands/command.py#L171)]

```python
__init__(self, **kwargs)
```


 *The lockhandler works the same as for objects.*
 *optional kwargs will be set as properties on the Command at runtime,*
 *overloading evential same-named class properties.*







-------------------

## CmdStateQQ
[[src](https://github.com/evennia/evennia/blob/master/evennia/commands/default/batchprocess.py#L773)]


 *qq*

 *Quit the batchprocessor.*



### CmdStateQQ.`__init__`
[[src](https://github.com/evennia/evennia/blob/master/evennia/commands/command.py#L171)]

```python
__init__(self, **kwargs)
```


 *The lockhandler works the same as for objects.*
 *optional kwargs will be set as properties on the Command at runtime,*
 *overloading evential same-named class properties.*







-------------------

## CmdStateRR
[[src](https://github.com/evennia/evennia/blob/master/evennia/commands/default/batchprocess.py#L507)]


 *rr*

 *Reload the batch file, keeping the current*
 *position in it.*



### CmdStateRR.`__init__`
[[src](https://github.com/evennia/evennia/blob/master/evennia/commands/command.py#L171)]

```python
__init__(self, **kwargs)
```


 *The lockhandler works the same as for objects.*
 *optional kwargs will be set as properties on the Command at runtime,*
 *overloading evential same-named class properties.*







-------------------

## CmdStateRRR
[[src](https://github.com/evennia/evennia/blob/master/evennia/commands/default/batchprocess.py#L529)]


 *rrr*

 *Reload the batch file, starting over*
 *from the beginning.*



### CmdStateRRR.`__init__`
[[src](https://github.com/evennia/evennia/blob/master/evennia/commands/command.py#L171)]

```python
__init__(self, **kwargs)
```


 *The lockhandler works the same as for objects.*
 *optional kwargs will be set as properties on the Command at runtime,*
 *overloading evential same-named class properties.*







-------------------

## CmdStateSL
[[src](https://github.com/evennia/evennia/blob/master/evennia/commands/default/batchprocess.py#L667)]


 *sl [steps]*

 *Process current command, then step to the next*
 *one, viewing its full source. If steps is given,*
 *process this many commands.*



### CmdStateSL.`__init__`
[[src](https://github.com/evennia/evennia/blob/master/evennia/commands/command.py#L171)]

```python
__init__(self, **kwargs)
```


 *The lockhandler works the same as for objects.*
 *optional kwargs will be set as properties on the Command at runtime,*
 *overloading evential same-named class properties.*







-------------------

## CmdStateSS
[[src](https://github.com/evennia/evennia/blob/master/evennia/commands/default/batchprocess.py#L638)]


 *ss [steps]*

 *Process current command, then step to the next*
 *one. If steps is given,*
 *process this many commands.*



### CmdStateSS.`__init__`
[[src](https://github.com/evennia/evennia/blob/master/evennia/commands/command.py#L171)]

```python
__init__(self, **kwargs)
```


 *The lockhandler works the same as for objects.*
 *optional kwargs will be set as properties on the Command at runtime,*
 *overloading evential same-named class properties.*









