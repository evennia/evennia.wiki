
**Source:** [evennia/commands/cmdhandler.py#L0](https://github.com/evennia/evennia/blob/master/evennia/commands/cmdhandler.py#L0) | **[^up](evennia.commands)**

-------------------

Command handler

This module contains the infrastructure for accepting commands on the
command line. The processing of a command works as follows:

1. The calling object (caller) is analyzed based on its callertype.
2. Cmdsets are gathered from different sources:
   - channels:  all available channel names are auto-created into a cmdset, to allow
     for giving the channel name and have the following immediately
     sent to the channel. The sending is performed by the CMD_CHANNEL
     system command.
   - object cmdsets: all objects at caller's location are scanned for non-empty
     cmdsets. This includes cmdsets on exits.
   - caller: the caller is searched for its own currently active cmdset.
   - account: lastly the cmdsets defined on caller.account are added.
3. The collected cmdsets are merged together to a combined, current cmdset.
4. If the input string is empty -> check for CMD_NOINPUT command in
   current cmdset or fallback to error message. Exit.
5. The Command Parser is triggered, using the current cmdset to analyze the
   input string for possible command matches.
6. If multiple matches are found -> check for CMD_MULTIMATCH in current
   cmdset, or fallback to error message. Exit.
7. If no match was found -> check for CMD_NOMATCH in current cmdset or
   fallback to error message. Exit.
8. A single match was found. If this is a channel-command (i.e. the
   ommand name is that of a channel), --> check for CMD_CHANNEL in
   current cmdset or use channelhandler default. Exit.
9. At this point we have found a normal command. We assign useful variables to it that
   will be available to the command coder at run-time.
12. We have a unique cmdobject, primed for use. Call all hooks:
   `at_pre_cmd()`, `cmdobj.parse()`, `cmdobj.func()` and finally `at_post_cmd()`.
13. Return deferred that will fire with the return from `cmdobj.func()` (unused by default).

-------------------

**Module global variables**

- **CMD_NOINPUT**
- **CMD_NOMATCH**
- **CMD_MULTIMATCH**
- **CMD_CHANNEL**
- **CMD_LOGINSTART**

-------------------

**Module functions**

- [cmdhandler](evennia.commands.cmdhandler#cmdhandler)
- [get_and_merge_cmdsets](evennia.commands.cmdhandler#get_and_merge_cmdsets)

-------------------

 **Module classes** (classes defined in this module are _**bold**_)

- Exception
  - _**[ErrorReported](evennia.commands.cmdhandler#errorreported)**_
  - _**[ExecSystemCommand](evennia.commands.cmdhandler#execsystemcommand)**_
  - _**[NoCmdSets](evennia.commands.cmdhandler#nocmdsets)**_
  - [InterruptCommand](evennia.commands.command#interruptcommand)
- dict
  - defaultdict
- object
  - chain
- MutableMapping
  - WeakValueDictionary

-------------------

### cmdhandler
[[src](https://github.com/evennia/evennia/blob/master/evennia/.vienv-0.9/lib/python3.7/site-packages/twisted/internet/defer.py#L471)]

```python
cmdhandler(*args, **kwargs)
```


 *This is the main mechanism that handles any string sent to the engine.*

#### Args:
 - **called_by** (Session, Account or Object):  Object from which this
  command was called. which this was called from.  What this is
  depends on the game state.
 - **raw_string** (str):  The command string as given on the command line.
 - **_testing** (bool, optional):  Used for debug purposes and decides if we
  should actually execute the command or not. If True, the
  command instance will be returned.
 - **callertype** (str, optional):  One of "session", "account" or
  "object". These are treated in decending order, so when the
  Session is the caller, it will merge its own cmdset into
  cmdsets from both Account and eventual puppeted Object (and
  cmdsets in its room etc). An Account will only include its own
  cmdset and the Objects and so on. Merge order is the same
  order, so that Object cmdsets are merged in last, giving them
  precendence for same-name and same-prio commands.
 - **session** (Session, optional):  Relevant if callertype is "account" - the session will help
  retrieve the correct cmdsets from puppeted objects.
 - **cmdobj** (Command, optional):  If given a command instance, this will be executed using
  `called_by` as the caller, `raw_string` representing its arguments and (optionally)
  `cmdobj_key` as its input command name. No cmdset lookup will be performed but
  all other options apply as normal. This allows for running a specific Command
  within the command system mechanism.
 - **cmdobj_key** (string, optional):  Used together with `cmdobj` keyword to specify
  which cmdname should be assigned when calling the specified Command instance. This
  is made available as `self.cmdstring` when the Command runs.
  If not given, the command will be assumed to be called as `cmdobj.key`.

#### Kwargs:
 - **kwargs** (any):  other keyword arguments will be assigned as named variables on the
  retrieved command object *before* it is executed. This is unused
  in default Evennia but may be used by code to set custom flags or
  special operating conditions for a command as it executes.

#### Returns:
 - **deferred** (Deferred):  This deferred is fired with the return
value of the command's `func` method.  This is not used in
default Evennia.


### get_and_merge_cmdsets
[[src](https://github.com/evennia/evennia/blob/master/evennia/.vienv-0.9/lib/python3.7/site-packages/twisted/internet/defer.py#L254)]

```python
get_and_merge_cmdsets(*args, **kwargs)
```


 *Gather all relevant cmdsets and merge them.*

#### Args:
 - **caller** (Session, Account or Object):  The entity executing the command. Which
  type of object this is depends on the current game state; for example
  when the user is not logged in, this will be a Session, when being OOC
  it will be an Account and when puppeting an object this will (often) be
  a Character Object. In the end it depends on where the cmdset is stored.
 - **session** (Session or None):  The Session associated with caller, if any.
 - **account** (Account or None):  The calling Account associated with caller, if any.
 - **obj** (Object or None):  The Object associated with caller, if any.
 - **callertype** (str):  This identifies caller as either "account", "object" or "session"
  to avoid having to do this check internally.
 - **raw_string** (str):  The input string. This is only used for error reporting.

#### Returns:
 - **cmdset** (Deferred):  This deferred fires with the merged cmdset
result once merger finishes.

#### Notes:
The cdmsets are merged in order or generality, so that the
Object's cmdset is merged last (and will thus take precedence
over same-named and same-prio commands on Account and Session).



-------------------

## ErrorReported
[[src](https://github.com/evennia/evennia/blob/master/evennia/commands/cmdhandler.py#L244)]


 *Re-raised when a subsructure already reported the error*



### ErrorReported.`__init__`
[[src](https://github.com/evennia/evennia/blob/master/evennia/commands/cmdhandler.py#L247)]

```python
__init__(self, raw_string)
```


 *Initialize self.  See help(type(self)) for accurate signature.*







-------------------

## ExecSystemCommand
[[src](https://github.com/evennia/evennia/blob/master/evennia/commands/cmdhandler.py#L235)]


 *Run a system command*



### ExecSystemCommand.`__init__`
[[src](https://github.com/evennia/evennia/blob/master/evennia/commands/cmdhandler.py#L238)]

```python
__init__(self, syscmd, sysarg)
```


 *Initialize self.  See help(type(self)) for accurate signature.*







-------------------

## NoCmdSets
[[src](https://github.com/evennia/evennia/blob/master/evennia/commands/cmdhandler.py#L230)]


 *No cmdsets found. Critical error.*











