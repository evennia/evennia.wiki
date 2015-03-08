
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

 **Module classes**

- object (_builtin_)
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

_(classes found in this module are **bold**)_

-------------------

### batch_cmd_exec
[[src](https://github.com/evennia/evennia/blob/master/evennia/commands/default/batchprocess.py#L110)]

```python
batch_cmd_exec(caller=None)
```


 > Helper function for executing a single batch-command entry


### batch_code_exec
[[src](https://github.com/evennia/evennia/blob/master/evennia/commands/default/batchprocess.py#L126)]

```python
batch_code_exec(caller=None)
```


 > Helper function for executing a single batch-code entry


### format_code
[[src](https://github.com/evennia/evennia/blob/master/evennia/commands/default/batchprocess.py#L100)]

```python
format_code(entry=None)
```


 > Formats the viewing of code and errors


### format_header
[[src](https://github.com/evennia/evennia/blob/master/evennia/commands/default/batchprocess.py#L83)]

```python
format_header(caller, entry=None)
```


 > Formats a header


### purge_processor
[[src](https://github.com/evennia/evennia/blob/master/evennia/commands/default/batchprocess.py#L185)]

```python
purge_processor(caller=None)
```


 > This purges all effects running
 > on the caller.


### show_curr
[[src](https://github.com/evennia/evennia/blob/master/evennia/commands/default/batchprocess.py#L162)]

```python
show_curr(caller, showall=False)
```


 > Show the current position in stack


### step_pointer
[[src](https://github.com/evennia/evennia/blob/master/evennia/commands/default/batchprocess.py#L144)]

```python
step_pointer(caller, step=1)
```


 > Step in stack, returning the item located.

 > stackptr - current position in stack
 > stack - the stack of units
 > step - how many steps to move from stackptr



-------------------

## BatchInteractiveCmdSet
[[src](https://github.com/evennia/evennia/blob/master/evennia/commands/default/batchprocess.py#L815)]


 > The cmdset for the interactive batch processor mode.

('BatchInteractiveCmdSet', '### BatchInteractiveCmdSet.`__init__`\n[[src](https://github.com/evennia/evennia/blob/master/evennia/commands/cmdset.py#L143)]\n\n```python\n`__init__`(self, cmdsetobj=None, key=None)\n```\n\n\n > Creates a new CmdSet instance.\n\n > cmdsetobj - this is the database object to which this particular\n  instance of cmdset is related. It is often a character but\n  may also be a regular object.\n\n')





### BatchInteractiveCmdSet.at_cmdset_creation
[[src](https://github.com/evennia/evennia/blob/master/evennia/commands/default/batchprocess.py#L822)]

```python
at_cmdset_creation(self)
```


 > init the cmdset



-------------------

## BatchSafeCmdSet
[[src](https://github.com/evennia/evennia/blob/master/evennia/commands/default/batchprocess.py#L801)]


 > The base cmdset for the batch processor.
 > This sets a 'safe' @abort command that will
 > always be available to get out of everything.

('BatchSafeCmdSet', '### BatchSafeCmdSet.`__init__`\n[[src](https://github.com/evennia/evennia/blob/master/evennia/commands/cmdset.py#L143)]\n\n```python\n`__init__`(self, cmdsetobj=None, key=None)\n```\n\n\n > Creates a new CmdSet instance.\n\n > cmdsetobj - this is the database object to which this particular\n  instance of cmdset is related. It is often a character but\n  may also be a regular object.\n\n')





### BatchSafeCmdSet.at_cmdset_creation
[[src](https://github.com/evennia/evennia/blob/master/evennia/commands/default/batchprocess.py#L810)]

```python
at_cmdset_creation(self)
```


 > Init the cmdset



-------------------

## CmdBatchCode
[[src](https://github.com/evennia/evennia/blob/master/evennia/commands/default/batchprocess.py#L310)]


 > build from batch-code file

 > Usage:
@batchcode[/interactive] <python path to file>

 > Switch:
  interactive - this mode will offer more control when
  executing the batch file, like stepping,
  skipping, reloading etc.
  debug - auto-delete all objects that has been marked as
  deletable in the script file (see example files for
  syntax). This is useful so as to to not leave multiple
  object copies behind when testing out the script.

 > Runs batches of commands from a batch-code text file (*.py).

('CmdBatchCode', '### CmdBatchCode.`__init__`\n[[src](https://github.com/evennia/evennia/blob/master/evennia/commands/command.py#L152)]\n\n```python\n`__init__`(self, **kwargs)\n```\n\n\n > the lockhandler works the same as for objects.\n > optional kwargs will be set as properties on the Command at runtime,\n > overloading evential same-named class properties.\n\n')





### CmdBatchCode.func
[[src](https://github.com/evennia/evennia/blob/master/evennia/commands/default/batchprocess.py#L334)]

```python
func(self)
```


 > Starts the processor.



-------------------

## CmdBatchCommands
[[src](https://github.com/evennia/evennia/blob/master/evennia/commands/default/batchprocess.py#L207)]


 > build from batch-command file

 > Usage:
@batchcommands[/interactive] <python.path.to.file>

 > Switch:
  interactive - this mode will offer more control when
  executing the batch file, like stepping,
  skipping, reloading etc.

 > Runs batches of commands from a batch-cmd text file (*.ev).

('CmdBatchCommands', '### CmdBatchCommands.`__init__`\n[[src](https://github.com/evennia/evennia/blob/master/evennia/commands/command.py#L152)]\n\n```python\n`__init__`(self, **kwargs)\n```\n\n\n > the lockhandler works the same as for objects.\n > optional kwargs will be set as properties on the Command at runtime,\n > overloading evential same-named class properties.\n\n')





### CmdBatchCommands.func
[[src](https://github.com/evennia/evennia/blob/master/evennia/commands/default/batchprocess.py#L227)]

```python
func(self)
```


 > Starts the processor.



-------------------

## CmdStateAbort
[[src](https://github.com/evennia/evennia/blob/master/evennia/commands/default/batchprocess.py#L421)]


 > @abort

 > This is a safety feature. It force-ejects us out of the processor and to
 > the default cmdset, regardless of what current cmdset the processor might
 > have put us in (e.g. when testing buggy scripts etc).

('CmdStateAbort', '### CmdStateAbort.`__init__`\n[[src](https://github.com/evennia/evennia/blob/master/evennia/commands/command.py#L152)]\n\n```python\n`__init__`(self, **kwargs)\n```\n\n\n > the lockhandler works the same as for objects.\n > optional kwargs will be set as properties on the Command at runtime,\n > overloading evential same-named class properties.\n\n')





### CmdStateAbort.func
[[src](https://github.com/evennia/evennia/blob/master/evennia/commands/default/batchprocess.py#L433)]

```python
func(self)
```


 > Exit back to default.



-------------------

## CmdStateBB
[[src](https://github.com/evennia/evennia/blob/master/evennia/commands/default/batchprocess.py#L561)]


 > bb

 > Backwards to previous command. No commands
 > are executed.

('CmdStateBB', '### CmdStateBB.`__init__`\n[[src](https://github.com/evennia/evennia/blob/master/evennia/commands/command.py#L152)]\n\n```python\n`__init__`(self, **kwargs)\n```\n\n\n > the lockhandler works the same as for objects.\n > optional kwargs will be set as properties on the Command at runtime,\n > overloading evential same-named class properties.\n\n')





### CmdStateBB.func
[[src](https://github.com/evennia/evennia/blob/master/evennia/commands/default/batchprocess.py#L572)]

```python
func(self)
```






-------------------

## CmdStateBL
[[src](https://github.com/evennia/evennia/blob/master/evennia/commands/default/batchprocess.py#L583)]


 > bl

 > Backwards to previous command, viewing its full
 > source. No commands are executed.

('CmdStateBL', '### CmdStateBL.`__init__`\n[[src](https://github.com/evennia/evennia/blob/master/evennia/commands/command.py#L152)]\n\n```python\n`__init__`(self, **kwargs)\n```\n\n\n > the lockhandler works the same as for objects.\n > optional kwargs will be set as properties on the Command at runtime,\n > overloading evential same-named class properties.\n\n')





### CmdStateBL.func
[[src](https://github.com/evennia/evennia/blob/master/evennia/commands/default/batchprocess.py#L594)]

```python
func(self)
```






-------------------

## CmdStateCC
[[src](https://github.com/evennia/evennia/blob/master/evennia/commands/default/batchprocess.py#L663)]


 > cc

 > Continue to process all remaining
 > commands.

('CmdStateCC', '### CmdStateCC.`__init__`\n[[src](https://github.com/evennia/evennia/blob/master/evennia/commands/command.py#L152)]\n\n```python\n`__init__`(self, **kwargs)\n```\n\n\n > the lockhandler works the same as for objects.\n > optional kwargs will be set as properties on the Command at runtime,\n > overloading evential same-named class properties.\n\n')





### CmdStateCC.func
[[src](https://github.com/evennia/evennia/blob/master/evennia/commands/default/batchprocess.py#L674)]

```python
func(self)
```






-------------------

## CmdStateHH
[[src](https://github.com/evennia/evennia/blob/master/evennia/commands/default/batchprocess.py#L758)]


 > Help command

('CmdStateHH', '### CmdStateHH.`__init__`\n[[src](https://github.com/evennia/evennia/blob/master/evennia/commands/command.py#L152)]\n\n```python\n`__init__`(self, **kwargs)\n```\n\n\n > the lockhandler works the same as for objects.\n > optional kwargs will be set as properties on the Command at runtime,\n > overloading evential same-named class properties.\n\n')





### CmdStateHH.func
[[src](https://github.com/evennia/evennia/blob/master/evennia/commands/default/batchprocess.py#L765)]

```python
func(self)
```






-------------------

## CmdStateJJ
[[src](https://github.com/evennia/evennia/blob/master/evennia/commands/default/batchprocess.py#L695)]


 > jj <command number>

 > Jump to specific command number

('CmdStateJJ', '### CmdStateJJ.`__init__`\n[[src](https://github.com/evennia/evennia/blob/master/evennia/commands/command.py#L152)]\n\n```python\n`__init__`(self, **kwargs)\n```\n\n\n > the lockhandler works the same as for objects.\n > optional kwargs will be set as properties on the Command at runtime,\n > overloading evential same-named class properties.\n\n')





### CmdStateJJ.func
[[src](https://github.com/evennia/evennia/blob/master/evennia/commands/default/batchprocess.py#L705)]

```python
func(self)
```






-------------------

## CmdStateJL
[[src](https://github.com/evennia/evennia/blob/master/evennia/commands/default/batchprocess.py#L719)]


 > jl <command number>

 > Jump to specific command number and view its full source.

('CmdStateJL', '### CmdStateJL.`__init__`\n[[src](https://github.com/evennia/evennia/blob/master/evennia/commands/command.py#L152)]\n\n```python\n`__init__`(self, **kwargs)\n```\n\n\n > the lockhandler works the same as for objects.\n > optional kwargs will be set as properties on the Command at runtime,\n > overloading evential same-named class properties.\n\n')





### CmdStateJL.func
[[src](https://github.com/evennia/evennia/blob/master/evennia/commands/default/batchprocess.py#L729)]

```python
func(self)
```






-------------------

## CmdStateLL
[[src](https://github.com/evennia/evennia/blob/master/evennia/commands/default/batchprocess.py#L439)]


 > ll

 > Look at the full source for the current
 > command definition.

('CmdStateLL', '### CmdStateLL.`__init__`\n[[src](https://github.com/evennia/evennia/blob/master/evennia/commands/command.py#L152)]\n\n```python\n`__init__`(self, **kwargs)\n```\n\n\n > the lockhandler works the same as for objects.\n > optional kwargs will be set as properties on the Command at runtime,\n > overloading evential same-named class properties.\n\n')





### CmdStateLL.func
[[src](https://github.com/evennia/evennia/blob/master/evennia/commands/default/batchprocess.py#L450)]

```python
func(self)
```






-------------------

## CmdStateNL
[[src](https://github.com/evennia/evennia/blob/master/evennia/commands/default/batchprocess.py#L539)]


 > nl

 > Go to next command, viewing its full source.
 > No commands are executed.

('CmdStateNL', '### CmdStateNL.`__init__`\n[[src](https://github.com/evennia/evennia/blob/master/evennia/commands/command.py#L152)]\n\n```python\n`__init__`(self, **kwargs)\n```\n\n\n > the lockhandler works the same as for objects.\n > optional kwargs will be set as properties on the Command at runtime,\n > overloading evential same-named class properties.\n\n')





### CmdStateNL.func
[[src](https://github.com/evennia/evennia/blob/master/evennia/commands/default/batchprocess.py#L550)]

```python
func(self)
```






-------------------

## CmdStateNN
[[src](https://github.com/evennia/evennia/blob/master/evennia/commands/default/batchprocess.py#L518)]


 > nn

 > Go to next command. No commands are executed.

('CmdStateNN', '### CmdStateNN.`__init__`\n[[src](https://github.com/evennia/evennia/blob/master/evennia/commands/command.py#L152)]\n\n```python\n`__init__`(self, **kwargs)\n```\n\n\n > the lockhandler works the same as for objects.\n > optional kwargs will be set as properties on the Command at runtime,\n > overloading evential same-named class properties.\n\n')





### CmdStateNN.func
[[src](https://github.com/evennia/evennia/blob/master/evennia/commands/default/batchprocess.py#L528)]

```python
func(self)
```






-------------------

## CmdStatePP
[[src](https://github.com/evennia/evennia/blob/master/evennia/commands/default/batchprocess.py#L453)]


 > pp

 > Process the currently shown command definition.

('CmdStatePP', '### CmdStatePP.`__init__`\n[[src](https://github.com/evennia/evennia/blob/master/evennia/commands/command.py#L152)]\n\n```python\n`__init__`(self, **kwargs)\n```\n\n\n > the lockhandler works the same as for objects.\n > optional kwargs will be set as properties on the Command at runtime,\n > overloading evential same-named class properties.\n\n')





### CmdStatePP.func
[[src](https://github.com/evennia/evennia/blob/master/evennia/commands/default/batchprocess.py#L463)]

```python
func(self)
```


 > This checks which type of processor we are running.



-------------------

## CmdStateQQ
[[src](https://github.com/evennia/evennia/blob/master/evennia/commands/default/batchprocess.py#L743)]


 > qq

 > Quit the batchprocessor.

('CmdStateQQ', '### CmdStateQQ.`__init__`\n[[src](https://github.com/evennia/evennia/blob/master/evennia/commands/command.py#L152)]\n\n```python\n`__init__`(self, **kwargs)\n```\n\n\n > the lockhandler works the same as for objects.\n > optional kwargs will be set as properties on the Command at runtime,\n > overloading evential same-named class properties.\n\n')





### CmdStateQQ.func
[[src](https://github.com/evennia/evennia/blob/master/evennia/commands/default/batchprocess.py#L753)]

```python
func(self)
```






-------------------

## CmdStateRR
[[src](https://github.com/evennia/evennia/blob/master/evennia/commands/default/batchprocess.py#L474)]


 > rr

 > Reload the batch file, keeping the current
 > position in it.

('CmdStateRR', '### CmdStateRR.`__init__`\n[[src](https://github.com/evennia/evennia/blob/master/evennia/commands/command.py#L152)]\n\n```python\n`__init__`(self, **kwargs)\n```\n\n\n > the lockhandler works the same as for objects.\n > optional kwargs will be set as properties on the Command at runtime,\n > overloading evential same-named class properties.\n\n')





### CmdStateRR.func
[[src](https://github.com/evennia/evennia/blob/master/evennia/commands/default/batchprocess.py#L485)]

```python
func(self)
```






-------------------

## CmdStateRRR
[[src](https://github.com/evennia/evennia/blob/master/evennia/commands/default/batchprocess.py#L496)]


 > rrr

 > Reload the batch file, starting over
 > from the beginning.

('CmdStateRRR', '### CmdStateRRR.`__init__`\n[[src](https://github.com/evennia/evennia/blob/master/evennia/commands/command.py#L152)]\n\n```python\n`__init__`(self, **kwargs)\n```\n\n\n > the lockhandler works the same as for objects.\n > optional kwargs will be set as properties on the Command at runtime,\n > overloading evential same-named class properties.\n\n')





### CmdStateRRR.func
[[src](https://github.com/evennia/evennia/blob/master/evennia/commands/default/batchprocess.py#L507)]

```python
func(self)
```






-------------------

## CmdStateSL
[[src](https://github.com/evennia/evennia/blob/master/evennia/commands/default/batchprocess.py#L634)]


 > sl [steps]

 > Process current command, then step to the next
 > one, viewing its full source. If steps is given,
 > process this many commands.

('CmdStateSL', '### CmdStateSL.`__init__`\n[[src](https://github.com/evennia/evennia/blob/master/evennia/commands/command.py#L152)]\n\n```python\n`__init__`(self, **kwargs)\n```\n\n\n > the lockhandler works the same as for objects.\n > optional kwargs will be set as properties on the Command at runtime,\n > overloading evential same-named class properties.\n\n')





### CmdStateSL.func
[[src](https://github.com/evennia/evennia/blob/master/evennia/commands/default/batchprocess.py#L646)]

```python
func(self)
```






-------------------

## CmdStateSS
[[src](https://github.com/evennia/evennia/blob/master/evennia/commands/default/batchprocess.py#L605)]


 > ss [steps]

 > Process current command, then step to the next
 > one. If steps is given,
 > process this many commands.

('CmdStateSS', '### CmdStateSS.`__init__`\n[[src](https://github.com/evennia/evennia/blob/master/evennia/commands/command.py#L152)]\n\n```python\n`__init__`(self, **kwargs)\n```\n\n\n > the lockhandler works the same as for objects.\n > optional kwargs will be set as properties on the Command at runtime,\n > overloading evential same-named class properties.\n\n')





### CmdStateSS.func
[[src](https://github.com/evennia/evennia/blob/master/evennia/commands/default/batchprocess.py#L617)]

```python
func(self)
```








