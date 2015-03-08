
**Source:** [evennia/commands/cmdhandler.py#L0](https://github.com/evennia/evennia/blob/master/evennia/commands/cmdhandler.py#L0) | **[^up](evennia.commands)**

-------------------

Command handler

This module contains the infrastructure for accepting commands on the
command line. The process is as follows:

1) The calling object (caller) inputs a string and triggers the command parsing system.
2) The system checks the state of the caller - loggedin or not
3) If no command string was supplied, we search the merged cmdset for system command CMD_NOINPUT
   and branches to execute that.  --> Finished
4) Cmdsets are gathered from different sources (in order of dropping priority):
           channels - all available channel names are auto-created into a cmdset, to allow
                  for giving the channel name and have the following immediately
                  sent to the channel. The sending is performed by the CMD_CHANNEL
                  system command.
           object cmdsets - all objects at caller's location are scanned for non-empty
                  cmdsets. This includes cmdsets on exits.
           caller - the caller is searched for its own currently active cmdset.
           player - lastly the cmdsets defined on caller.player are added.
5) All the gathered cmdsets (if more than one) are merged into one using the cmdset priority rules.
6) If merged cmdset is empty, raise NoCmdSet exception (this should not happen, at least the
   player should have a default cmdset available at all times). --> Finished
7) The raw input string is parsed using the parser defined by settings.COMMAND_PARSER. It
   uses the available commands from the merged cmdset to know which commands to look for and
   returns one or many matches.
8)   If match list is empty, branch to system command CMD_NOMATCH --> Finished
9)   If match list has more than one element, branch to system command CMD_MULTIMATCH --> Finished
10) A single match was found. If this is a channel-command (i.e. the command name is that of a channel),
    branch to CMD_CHANNEL --> Finished
11) At this point we have found a normal command. We assign useful variables to it that
    will be available to the command coder at run-time.
12) We have a unique cmdobject, primed for use. Call all hooks:
    at_pre_cmd(), cmdobj.parse(), cmdobj.func() and finally at_post_cmd().

-------------------

**Module global variables**

- **CMD_NOINPUT**
- **CMD_MULTIMATCH**
- **CMD_LOGINSTART**
- **CMD_NOMATCH**
- **CMD_CHANNEL**

-------------------

**Module functions**

- [cmdhandler](evennia.commands.cmdhandler#cmdhandler)
- [get_and_merge_cmdsets](evennia.commands.cmdhandler#get_and_merge_cmdsets)

-------------------

 **Module classes**

- UserDict
  - WeakValueDictionary
- Exception
  - _**[ErrorReported](evennia.commands.cmdhandler#errorreported)**_
  - _**[ExecSystemCommand](evennia.commands.cmdhandler#execsystemcommand)**_
  - _**[NoCmdSets](evennia.commands.cmdhandler#nocmdsets)**_

_(classes found in this module are **bold**)_

-------------------

### cmdhandler
[[src](https://github.com/evennia/evennia/blob/master/evennia/commands/cmdhandler/cmdhandler#L1241)]

```python
cmdhandler(*args, **kwargs)
```


 > This is the main function to handle any string sent to the engine.

 > called_by - object on which this was called from. This is either a Session, a Player or an Object.
 > raw_string - the command string given on the command line
 > _testing - if we should actually execute the command or not.
  if True, the command instance will be returned instead.
 > callertype - this is one of "session", "player" or "object", in decending
  order. So when the Session is the caller, it will merge its
  own cmdset into cmdsets from both Player and eventual puppeted
  Object (and cmdsets in its room etc). A Player will only
  include its own cmdset and the Objects and so on. Merge order
  is the same order, so that Object cmdsets are merged in last,
  giving them precendence for same-name and same-prio commands.
 > sessid - Relevant if callertype is "player" - the session id will help
  retrieve the correct cmdsets from puppeted objects.
 > **kwargs - other keyword arguments will be assigned as named variables on the
  retrieved command object *before* it is executed. This is unuesed
  in default Evennia but may be used by code to set custom flags or
  special operating conditions for a command as it executes.

 > Note that this function returns a deferred!


### get_and_merge_cmdsets
[[src](https://github.com/evennia/evennia/blob/master/evennia/commands/cmdhandler/get_and_merge_cmdsets#L1241)]

```python
get_and_merge_cmdsets(*args, **kwargs)
```


 > Gather all relevant cmdsets and merge them.

 > callertype is one of "session", "player" or "object" dependin
 > on which level the cmdhandler is invoked. Session includes the
 > cmdsets available to Session, Player and its eventual puppeted Object.
 > Player-level include cmdsets on Player and Object, while calling
 > the handler on an Object only includes cmdsets on itself.

 > The cdmsets are merged in order generality, so that the Object's
 > cmdset is merged last (and will thus take precedence over
 > same-named and same-prio commands on Player and Session).

 > Note that this function returns a deferred!



-------------------

## ErrorReported
[[src](https://github.com/evennia/evennia/blob/master/evennia/commands/cmdhandler.py#L120)]


 > Re-raised when a subsructure already reported the error




 - **args**
 - **message**





-------------------

## ExecSystemCommand
[[src](https://github.com/evennia/evennia/blob/master/evennia/commands/cmdhandler.py#L113)]


 > Run a system command

('ExecSystemCommand', '### ExecSystemCommand.`__init__`\n[[src](https://github.com/evennia/evennia/blob/master/evennia/commands/cmdhandler.py#L115)]\n\n```python\n`__init__`(self, syscmd, sysarg=None)\n```\n\n\n\n\n')


 - **args**
 - **message**





-------------------

## NoCmdSets
[[src](https://github.com/evennia/evennia/blob/master/evennia/commands/cmdhandler.py#L108)]


 > No cmdsets found. Critical error.




 - **args**
 - **message**







