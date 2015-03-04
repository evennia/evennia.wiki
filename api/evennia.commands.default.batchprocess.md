
**Source:** [evennia/commands/default/batchprocess.py#L0](https://github.com/evennia/evennia/blob/master/evennia/commands/default/batchprocess.py#L0) | **[^up](evennia.commands.default)**

-------------------

> Batch processors
> 
> These commands implements the 'batch-command' and 'batch-code'
> processors, using the functionality in evennia.utils.batchprocessors.
> They allow for offline world-building.
> 
> Batch-command is the simpler system. This reads a file (*.ev)
> containing a list of in-game commands and executes them in sequence as
> if they had been entered in the game (including permission checks
> etc).
> 
> Batch-code is a full-fledged python code interpreter that reads blocks
> of python code (*.py) and executes them in sequence. This allows for
> much more power than Batch-command, but requires knowing Python and
> the Evennia API.  It is also a severe security risk and should
> therefore always be limited to superusers only.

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

```python
batch_cmd_exec(caller=None)
```
**Source:** [evennia/commands/default/batchprocess.py#L110](https://github.com/evennia/evennia/blob/master/evennia/commands/default/batchprocess.py#L110)

> Helper function for executing a single batch-command entry


### batch_code_exec

```python
batch_code_exec(caller=None)
```
**Source:** [evennia/commands/default/batchprocess.py#L126](https://github.com/evennia/evennia/blob/master/evennia/commands/default/batchprocess.py#L126)

> Helper function for executing a single batch-code entry


### format_code

```python
format_code(entry=None)
```
**Source:** [evennia/commands/default/batchprocess.py#L100](https://github.com/evennia/evennia/blob/master/evennia/commands/default/batchprocess.py#L100)

> Formats the viewing of code and errors


### format_header

```python
format_header(caller, entry=None)
```
**Source:** [evennia/commands/default/batchprocess.py#L83](https://github.com/evennia/evennia/blob/master/evennia/commands/default/batchprocess.py#L83)

> Formats a header


### purge_processor

```python
purge_processor(caller=None)
```
**Source:** [evennia/commands/default/batchprocess.py#L185](https://github.com/evennia/evennia/blob/master/evennia/commands/default/batchprocess.py#L185)

> This purges all effects running
> on the caller.


### show_curr

```python
show_curr(caller, showall=False)
```
**Source:** [evennia/commands/default/batchprocess.py#L162](https://github.com/evennia/evennia/blob/master/evennia/commands/default/batchprocess.py#L162)

> Show the current position in stack


### step_pointer

```python
step_pointer(caller, step=1)
```
**Source:** [evennia/commands/default/batchprocess.py#L144](https://github.com/evennia/evennia/blob/master/evennia/commands/default/batchprocess.py#L144)

> Step in stack, returning the item located.
> 
> stackptr - current position in stack
> stack - the stack of units
> step - how many steps to move from stackptr



-------------------

## BatchInteractiveCmdSet

**Source:** [evennia/commands/default/batchprocess.py#L815](https://github.com/evennia/evennia/blob/master/evennia/commands/default/batchprocess.py#L815)

> The cmdset for the interactive batch processor mode.

### `__init__`

```python
__init__(self, cmdsetobj=None, key=None)
```
**Source:** [evennia/commands/cmdset.py#L143](https://github.com/evennia/evennia/blob/master/evennia/commands/cmdset.py#L143)

> Creates a new CmdSet instance.
> 
> cmdsetobj - this is the database object to which this particular
>   instance of cmdset is related. It is often a character but
>   may also be a regular object.





### BatchInteractiveCmdSet.at_cmdset_creation

```python
at_cmdset_creation(self)
```
**Source:** [evennia/commands/default/batchprocess.py#L822](https://github.com/evennia/evennia/blob/master/evennia/commands/default/batchprocess.py#L822)

> init the cmdset



-------------------

## BatchSafeCmdSet

**Source:** [evennia/commands/default/batchprocess.py#L801](https://github.com/evennia/evennia/blob/master/evennia/commands/default/batchprocess.py#L801)

> The base cmdset for the batch processor.
> This sets a 'safe' @abort command that will
> always be available to get out of everything.

### `__init__`

```python
__init__(self, cmdsetobj=None, key=None)
```
**Source:** [evennia/commands/cmdset.py#L143](https://github.com/evennia/evennia/blob/master/evennia/commands/cmdset.py#L143)

> Creates a new CmdSet instance.
> 
> cmdsetobj - this is the database object to which this particular
>   instance of cmdset is related. It is often a character but
>   may also be a regular object.





### BatchSafeCmdSet.at_cmdset_creation

```python
at_cmdset_creation(self)
```
**Source:** [evennia/commands/default/batchprocess.py#L810](https://github.com/evennia/evennia/blob/master/evennia/commands/default/batchprocess.py#L810)

> Init the cmdset



-------------------

## CmdBatchCode

**Source:** [evennia/commands/default/batchprocess.py#L310](https://github.com/evennia/evennia/blob/master/evennia/commands/default/batchprocess.py#L310)

> build from batch-code file
> 
> Usage:
> @batchcode[/interactive] <python path to file>
> 
> Switch:
>   interactive - this mode will offer more control when
>   executing the batch file, like stepping,
>   skipping, reloading etc.
>   debug - auto-delete all objects that has been marked as
>   deletable in the script file (see example files for
>   syntax). This is useful so as to to not leave multiple
>   object copies behind when testing out the script.
> 
> Runs batches of commands from a batch-code text file (*.py).

### `__init__`

```python
__init__(self, **kwargs)
```
**Source:** [evennia/commands/command.py#L152](https://github.com/evennia/evennia/blob/master/evennia/commands/command.py#L152)

> the lockhandler works the same as for objects.
> optional kwargs will be set as properties on the Command at runtime,
> overloading evential same-named class properties.





### CmdBatchCode.func

```python
func(self)
```
**Source:** [evennia/commands/default/batchprocess.py#L334](https://github.com/evennia/evennia/blob/master/evennia/commands/default/batchprocess.py#L334)

> Starts the processor.



-------------------

## CmdBatchCommands

**Source:** [evennia/commands/default/batchprocess.py#L207](https://github.com/evennia/evennia/blob/master/evennia/commands/default/batchprocess.py#L207)

> build from batch-command file
> 
> Usage:
> @batchcommands[/interactive] <python.path.to.file>
> 
> Switch:
>   interactive - this mode will offer more control when
>   executing the batch file, like stepping,
>   skipping, reloading etc.
> 
> Runs batches of commands from a batch-cmd text file (*.ev).

### `__init__`

```python
__init__(self, **kwargs)
```
**Source:** [evennia/commands/command.py#L152](https://github.com/evennia/evennia/blob/master/evennia/commands/command.py#L152)

> the lockhandler works the same as for objects.
> optional kwargs will be set as properties on the Command at runtime,
> overloading evential same-named class properties.





### CmdBatchCommands.func

```python
func(self)
```
**Source:** [evennia/commands/default/batchprocess.py#L227](https://github.com/evennia/evennia/blob/master/evennia/commands/default/batchprocess.py#L227)

> Starts the processor.



-------------------

## CmdStateAbort

**Source:** [evennia/commands/default/batchprocess.py#L421](https://github.com/evennia/evennia/blob/master/evennia/commands/default/batchprocess.py#L421)

> @abort
> 
> This is a safety feature. It force-ejects us out of the processor and to
> the default cmdset, regardless of what current cmdset the processor might
> have put us in (e.g. when testing buggy scripts etc).

### `__init__`

```python
__init__(self, **kwargs)
```
**Source:** [evennia/commands/command.py#L152](https://github.com/evennia/evennia/blob/master/evennia/commands/command.py#L152)

> the lockhandler works the same as for objects.
> optional kwargs will be set as properties on the Command at runtime,
> overloading evential same-named class properties.





### CmdStateAbort.func

```python
func(self)
```
**Source:** [evennia/commands/default/batchprocess.py#L433](https://github.com/evennia/evennia/blob/master/evennia/commands/default/batchprocess.py#L433)

> Exit back to default.



-------------------

## CmdStateBB

**Source:** [evennia/commands/default/batchprocess.py#L561](https://github.com/evennia/evennia/blob/master/evennia/commands/default/batchprocess.py#L561)

> bb
> 
> Backwards to previous command. No commands
> are executed.

### `__init__`

```python
__init__(self, **kwargs)
```
**Source:** [evennia/commands/command.py#L152](https://github.com/evennia/evennia/blob/master/evennia/commands/command.py#L152)

> the lockhandler works the same as for objects.
> optional kwargs will be set as properties on the Command at runtime,
> overloading evential same-named class properties.





### CmdStateBB.func

```python
func(self)
```
**Source:** [evennia/commands/default/batchprocess.py#L572](https://github.com/evennia/evennia/blob/master/evennia/commands/default/batchprocess.py#L572)

> 



-------------------

## CmdStateBL

**Source:** [evennia/commands/default/batchprocess.py#L583](https://github.com/evennia/evennia/blob/master/evennia/commands/default/batchprocess.py#L583)

> bl
> 
> Backwards to previous command, viewing its full
> source. No commands are executed.

### `__init__`

```python
__init__(self, **kwargs)
```
**Source:** [evennia/commands/command.py#L152](https://github.com/evennia/evennia/blob/master/evennia/commands/command.py#L152)

> the lockhandler works the same as for objects.
> optional kwargs will be set as properties on the Command at runtime,
> overloading evential same-named class properties.





### CmdStateBL.func

```python
func(self)
```
**Source:** [evennia/commands/default/batchprocess.py#L594](https://github.com/evennia/evennia/blob/master/evennia/commands/default/batchprocess.py#L594)

> 



-------------------

## CmdStateCC

**Source:** [evennia/commands/default/batchprocess.py#L663](https://github.com/evennia/evennia/blob/master/evennia/commands/default/batchprocess.py#L663)

> cc
> 
> Continue to process all remaining
> commands.

### `__init__`

```python
__init__(self, **kwargs)
```
**Source:** [evennia/commands/command.py#L152](https://github.com/evennia/evennia/blob/master/evennia/commands/command.py#L152)

> the lockhandler works the same as for objects.
> optional kwargs will be set as properties on the Command at runtime,
> overloading evential same-named class properties.





### CmdStateCC.func

```python
func(self)
```
**Source:** [evennia/commands/default/batchprocess.py#L674](https://github.com/evennia/evennia/blob/master/evennia/commands/default/batchprocess.py#L674)

> 



-------------------

## CmdStateHH

**Source:** [evennia/commands/default/batchprocess.py#L758](https://github.com/evennia/evennia/blob/master/evennia/commands/default/batchprocess.py#L758)

> Help command

### `__init__`

```python
__init__(self, **kwargs)
```
**Source:** [evennia/commands/command.py#L152](https://github.com/evennia/evennia/blob/master/evennia/commands/command.py#L152)

> the lockhandler works the same as for objects.
> optional kwargs will be set as properties on the Command at runtime,
> overloading evential same-named class properties.





### CmdStateHH.func

```python
func(self)
```
**Source:** [evennia/commands/default/batchprocess.py#L765](https://github.com/evennia/evennia/blob/master/evennia/commands/default/batchprocess.py#L765)

> 



-------------------

## CmdStateJJ

**Source:** [evennia/commands/default/batchprocess.py#L695](https://github.com/evennia/evennia/blob/master/evennia/commands/default/batchprocess.py#L695)

> jj <command number>
> 
> Jump to specific command number

### `__init__`

```python
__init__(self, **kwargs)
```
**Source:** [evennia/commands/command.py#L152](https://github.com/evennia/evennia/blob/master/evennia/commands/command.py#L152)

> the lockhandler works the same as for objects.
> optional kwargs will be set as properties on the Command at runtime,
> overloading evential same-named class properties.





### CmdStateJJ.func

```python
func(self)
```
**Source:** [evennia/commands/default/batchprocess.py#L705](https://github.com/evennia/evennia/blob/master/evennia/commands/default/batchprocess.py#L705)

> 



-------------------

## CmdStateJL

**Source:** [evennia/commands/default/batchprocess.py#L719](https://github.com/evennia/evennia/blob/master/evennia/commands/default/batchprocess.py#L719)

> jl <command number>
> 
> Jump to specific command number and view its full source.

### `__init__`

```python
__init__(self, **kwargs)
```
**Source:** [evennia/commands/command.py#L152](https://github.com/evennia/evennia/blob/master/evennia/commands/command.py#L152)

> the lockhandler works the same as for objects.
> optional kwargs will be set as properties on the Command at runtime,
> overloading evential same-named class properties.





### CmdStateJL.func

```python
func(self)
```
**Source:** [evennia/commands/default/batchprocess.py#L729](https://github.com/evennia/evennia/blob/master/evennia/commands/default/batchprocess.py#L729)

> 



-------------------

## CmdStateLL

**Source:** [evennia/commands/default/batchprocess.py#L439](https://github.com/evennia/evennia/blob/master/evennia/commands/default/batchprocess.py#L439)

> ll
> 
> Look at the full source for the current
> command definition.

### `__init__`

```python
__init__(self, **kwargs)
```
**Source:** [evennia/commands/command.py#L152](https://github.com/evennia/evennia/blob/master/evennia/commands/command.py#L152)

> the lockhandler works the same as for objects.
> optional kwargs will be set as properties on the Command at runtime,
> overloading evential same-named class properties.





### CmdStateLL.func

```python
func(self)
```
**Source:** [evennia/commands/default/batchprocess.py#L450](https://github.com/evennia/evennia/blob/master/evennia/commands/default/batchprocess.py#L450)

> 



-------------------

## CmdStateNL

**Source:** [evennia/commands/default/batchprocess.py#L539](https://github.com/evennia/evennia/blob/master/evennia/commands/default/batchprocess.py#L539)

> nl
> 
> Go to next command, viewing its full source.
> No commands are executed.

### `__init__`

```python
__init__(self, **kwargs)
```
**Source:** [evennia/commands/command.py#L152](https://github.com/evennia/evennia/blob/master/evennia/commands/command.py#L152)

> the lockhandler works the same as for objects.
> optional kwargs will be set as properties on the Command at runtime,
> overloading evential same-named class properties.





### CmdStateNL.func

```python
func(self)
```
**Source:** [evennia/commands/default/batchprocess.py#L550](https://github.com/evennia/evennia/blob/master/evennia/commands/default/batchprocess.py#L550)

> 



-------------------

## CmdStateNN

**Source:** [evennia/commands/default/batchprocess.py#L518](https://github.com/evennia/evennia/blob/master/evennia/commands/default/batchprocess.py#L518)

> nn
> 
> Go to next command. No commands are executed.

### `__init__`

```python
__init__(self, **kwargs)
```
**Source:** [evennia/commands/command.py#L152](https://github.com/evennia/evennia/blob/master/evennia/commands/command.py#L152)

> the lockhandler works the same as for objects.
> optional kwargs will be set as properties on the Command at runtime,
> overloading evential same-named class properties.





### CmdStateNN.func

```python
func(self)
```
**Source:** [evennia/commands/default/batchprocess.py#L528](https://github.com/evennia/evennia/blob/master/evennia/commands/default/batchprocess.py#L528)

> 



-------------------

## CmdStatePP

**Source:** [evennia/commands/default/batchprocess.py#L453](https://github.com/evennia/evennia/blob/master/evennia/commands/default/batchprocess.py#L453)

> pp
> 
> Process the currently shown command definition.

### `__init__`

```python
__init__(self, **kwargs)
```
**Source:** [evennia/commands/command.py#L152](https://github.com/evennia/evennia/blob/master/evennia/commands/command.py#L152)

> the lockhandler works the same as for objects.
> optional kwargs will be set as properties on the Command at runtime,
> overloading evential same-named class properties.





### CmdStatePP.func

```python
func(self)
```
**Source:** [evennia/commands/default/batchprocess.py#L463](https://github.com/evennia/evennia/blob/master/evennia/commands/default/batchprocess.py#L463)

> This checks which type of processor we are running.



-------------------

## CmdStateQQ

**Source:** [evennia/commands/default/batchprocess.py#L743](https://github.com/evennia/evennia/blob/master/evennia/commands/default/batchprocess.py#L743)

> qq
> 
> Quit the batchprocessor.

### `__init__`

```python
__init__(self, **kwargs)
```
**Source:** [evennia/commands/command.py#L152](https://github.com/evennia/evennia/blob/master/evennia/commands/command.py#L152)

> the lockhandler works the same as for objects.
> optional kwargs will be set as properties on the Command at runtime,
> overloading evential same-named class properties.





### CmdStateQQ.func

```python
func(self)
```
**Source:** [evennia/commands/default/batchprocess.py#L753](https://github.com/evennia/evennia/blob/master/evennia/commands/default/batchprocess.py#L753)

> 



-------------------

## CmdStateRR

**Source:** [evennia/commands/default/batchprocess.py#L474](https://github.com/evennia/evennia/blob/master/evennia/commands/default/batchprocess.py#L474)

> rr
> 
> Reload the batch file, keeping the current
> position in it.

### `__init__`

```python
__init__(self, **kwargs)
```
**Source:** [evennia/commands/command.py#L152](https://github.com/evennia/evennia/blob/master/evennia/commands/command.py#L152)

> the lockhandler works the same as for objects.
> optional kwargs will be set as properties on the Command at runtime,
> overloading evential same-named class properties.





### CmdStateRR.func

```python
func(self)
```
**Source:** [evennia/commands/default/batchprocess.py#L485](https://github.com/evennia/evennia/blob/master/evennia/commands/default/batchprocess.py#L485)

> 



-------------------

## CmdStateRRR

**Source:** [evennia/commands/default/batchprocess.py#L496](https://github.com/evennia/evennia/blob/master/evennia/commands/default/batchprocess.py#L496)

> rrr
> 
> Reload the batch file, starting over
> from the beginning.

### `__init__`

```python
__init__(self, **kwargs)
```
**Source:** [evennia/commands/command.py#L152](https://github.com/evennia/evennia/blob/master/evennia/commands/command.py#L152)

> the lockhandler works the same as for objects.
> optional kwargs will be set as properties on the Command at runtime,
> overloading evential same-named class properties.





### CmdStateRRR.func

```python
func(self)
```
**Source:** [evennia/commands/default/batchprocess.py#L507](https://github.com/evennia/evennia/blob/master/evennia/commands/default/batchprocess.py#L507)

> 



-------------------

## CmdStateSL

**Source:** [evennia/commands/default/batchprocess.py#L634](https://github.com/evennia/evennia/blob/master/evennia/commands/default/batchprocess.py#L634)

> sl [steps]
> 
> Process current command, then step to the next
> one, viewing its full source. If steps is given,
> process this many commands.

### `__init__`

```python
__init__(self, **kwargs)
```
**Source:** [evennia/commands/command.py#L152](https://github.com/evennia/evennia/blob/master/evennia/commands/command.py#L152)

> the lockhandler works the same as for objects.
> optional kwargs will be set as properties on the Command at runtime,
> overloading evential same-named class properties.





### CmdStateSL.func

```python
func(self)
```
**Source:** [evennia/commands/default/batchprocess.py#L646](https://github.com/evennia/evennia/blob/master/evennia/commands/default/batchprocess.py#L646)

> 



-------------------

## CmdStateSS

**Source:** [evennia/commands/default/batchprocess.py#L605](https://github.com/evennia/evennia/blob/master/evennia/commands/default/batchprocess.py#L605)

> ss [steps]
> 
> Process current command, then step to the next
> one. If steps is given,
> process this many commands.

### `__init__`

```python
__init__(self, **kwargs)
```
**Source:** [evennia/commands/command.py#L152](https://github.com/evennia/evennia/blob/master/evennia/commands/command.py#L152)

> the lockhandler works the same as for objects.
> optional kwargs will be set as properties on the Command at runtime,
> overloading evential same-named class properties.





### CmdStateSS.func

```python
func(self)
```
**Source:** [evennia/commands/default/batchprocess.py#L617](https://github.com/evennia/evennia/blob/master/evennia/commands/default/batchprocess.py#L617)

> 





