
**Source:** [evennia/server/oob_cmds.py#L0](https://github.com/evennia/evennia/blob/master/evennia/server/oob_cmds.py#L0) | **[^up](evennia.server)**

-------------------

> Out-of-band default plugin commands available for OOB handler.
> 
> This module implements commands as defined by the MSDP standard
> (http://tintin.sourceforge.net/msdp/), but is independent of the
> actual transfer protocol (webclient, MSDP, GMCP etc). It also
> implements several OOB commands unique to Evennia (both some
> external and some for testing)
> 
> The available OOB commands can be extended by changing
> 
>   `settings.OOB_PLUGIN_MODULES`
> 
> This module must contain a global dictionary CMD_MAP. This is a
> dictionary that maps the call available in the OOB call to a function
> in this module (this allows you to map multiple oob cmdnames to a
> single actual Python function, for example).
> 
> For example, if the OOB strings received looks like this:
> 
>   MDSP.LISTEN [desc, key]         # GMCP (wrapping to MSDP)
>   LISTEN ARRAY VAL desc VAL key   # MSDP
> 
> and CMD_MAP = {"LISTEN", listen} then this would result in a call to a
> function "listen" in this module, with the arguments *("desc", "key").
> 
> oob functions have the following call signature:
> 
>   function(session, *args, **kwargs)
> 
> where session is the active session and *args, **kwargs are extra
> arguments sent with the oob command.
> 
> A function mapped to the key "oob_error" will retrieve error strings
> if it is defined. It will get the error message as its 1st argument.
> 
>   oob_error(session, error, *args, **kwargs)
> 
> This allows for customizing error handling.
> 
> Data is usually returned to the user via a return OOB call:
> 
>   session.msg(oob=(oobcmdname, (args,), {kwargs}))
> 
> Oobcmdnames (like "MSDP.LISTEN" / "LISTEN" above) are case-sensitive.
> Note that args, kwargs must be iterable. Non-iterables will be
> interpreted as a new command name (you can send multiple oob commands
> with one msg() call))
> 
> Evennia introduces two internal extensions to MSDP, and that is the
> MSDP_ARRAY and MSDP_TABLE commands. These are never sent across the
> wire to the client (so this is fully compliant with the MSDP
> protocol), but tells the Evennia OOB Protocol that you want to send a
> "bare" array or table to the client, without prepending any command
> name.

-------------------

**Module functions**

- [oob_echo](evennia.server.oob_cmds#oob_echo)
- [oob_error](evennia.server.oob_cmds#oob_error)
- [oob_list](evennia.server.oob_cmds#oob_list)
- [oob_repeat](evennia.server.oob_cmds#oob_repeat)
- [oob_report](evennia.server.oob_cmds#oob_report)
- [oob_return_attribute_report](evennia.server.oob_cmds#oob_return_attribute_report)
- [oob_return_field_report](evennia.server.oob_cmds#oob_return_field_report)
- [oob_send](evennia.server.oob_cmds#oob_send)
- [oob_unrepeat](evennia.server.oob_cmds#oob_unrepeat)
- [oob_unreport](evennia.server.oob_cmds#oob_unreport)

-------------------

 **Module classes**



_(classes found in this module are **bold**)_

-------------------

### oob_echo

```python
oob_echo(session=None, *args, **kwargs)
```
**Source:** [evennia/server/oob_cmds.py#L94](https://github.com/evennia/evennia/blob/master/evennia/server/oob_cmds.py#L94)

> Test echo function. Echoes args, kwargs sent to it.
> 
> #### Args:
>  - **session** (Session):  The Session to receive the echo.
>  - **args** (list of str):  Echo text.
>  - **kwargs** (dict of str, optional):  Keyed echo text


### oob_error

```python
oob_error(session, errmsg=None, *args, **kwargs)
```
**Source:** [evennia/server/oob_cmds.py#L77](https://github.com/evennia/evennia/blob/master/evennia/server/oob_cmds.py#L77)

> Error handling method. Error messages are relayed here.
> 
> #### Args:
>  - **session** (Session):  The session to receive the error
>  - **errmsg** (str):  The failure message
> 
> A function with this name is special and is also called by the
> oobhandler when an error occurs already at the execution stage
> (such as the oob function not being recognized or having the wrong
> args etc). Call this from other oob functions to centralize error
> management.


### oob_list

```python
oob_list(session, mode=None, *args, **kwargs)
```
**Source:** [evennia/server/oob_cmds.py#L311](https://github.com/evennia/evennia/blob/master/evennia/server/oob_cmds.py#L311)

> Called with the `LIST <MODE>`  MSDP command.
> 
> #### Args:
>  - **session** (Session):  The Session asking for the information
>  - **mode** (str):  The available properties. One of
>   "COMMANDS"               Request an array of commands supported
>   by the server.
>   "LISTS"                  Request an array of lists supported
>   by the server.
>   "CONFIGURABLE_VARIABLES" Request an array of variables the client
>   can configure.
>   "REPORTABLE_VARIABLES"   Request an array of variables the server
>   will report.
>   "REPORTED_VARIABLES"     Request an array of variables currently
>   being reported.
>   "SENDABLE_VARIABLES"     Request an array of variables the server
>   will send.
> #### Examples:
> oob in: LIST COMMANDS
> oob out: (COMMANDS, (SEND, REPORT, LIST, ...)


### oob_repeat

```python
oob_repeat(session, oobfuncname, interval=None, *args, **kwargs)
```
**Source:** [evennia/server/oob_cmds.py#L107](https://github.com/evennia/evennia/blob/master/evennia/server/oob_cmds.py#L107)

> Called as REPEAT <oobfunc> <interval> <args>
> Repeats a given OOB command with a certain frequency.
> 
> #### Args:
>  - **session** (Session):  Session creating the repeat
>  - **oobfuncname** (str):  OOB function called every interval seconds
>  - **interval** (int):  Interval of repeat, in seconds.
> 
> #### Notes:
> The command checks so that it cannot repeat itself.


### oob_report

```python
oob_report(session=None, *args, **kwargs)
```
**Source:** [evennia/server/oob_cmds.py#L220](https://github.com/evennia/evennia/blob/master/evennia/server/oob_cmds.py#L220)

> Called with the `REPORT PROPNAME` MSDP command.
> Monitors the changes of given property name. Assumes reporting
> happens on an objcet controlled by the session.
> 
> #### Args:
>  - **session** (Session):  The Session doing the monitoring. The
>   property is assumed to sit on the entity currently
>   controlled by the Session. If puppeting, this is an
>   Object, otherwise the object will be the Player the
>   Session belongs to.
>  - **args** (str or list):  One or more property names to monitor changes in.
>   If a name starts with `db_`, the property is assumed to
>   be a field, otherwise an Attribute of the given name will
>   be monitored (if it exists).
> 
> #### Notes:
> When the property updates, the monitor will send a MSDP_ARRAY
> to the session of the form `(SEND, fieldname, new_value)`
> #### Examples:
> ("REPORT", "CHARACTER_NAME")
> ("MSDP_TABLE", "CHARACTER_NAME", "Amanda")


### oob_return_attribute_report

```python
oob_return_attribute_report(session, fieldname, obj=None, *args, **kwargs)
```
**Source:** [evennia/server/oob_cmds.py#L276](https://github.com/evennia/evennia/blob/master/evennia/server/oob_cmds.py#L276)

> This is a helper command called by the monitor when an Attribute
> changes. We need to handle this a little differently from fields
> since we are generally not interested in the field  name (it's
> always db_value for Attributes) but the Attribute's name.
> 
> This command is not part of the official MSDP specification but is
> a callback used by the monitor to format the result before sending
> it on.


### oob_return_field_report

```python
oob_return_field_report(session, fieldname, obj=None, *args, **kwargs)
```
**Source:** [evennia/server/oob_cmds.py#L265](https://github.com/evennia/evennia/blob/master/evennia/server/oob_cmds.py#L265)

> This is a helper command called by the monitor when fieldname
> changes. It is not part of the official MSDP specification but is
> a callback used by the monitor to format the result before sending
> it on.


### oob_send

```python
oob_send(session=None, *args, **kwargs)
```
**Source:** [evennia/server/oob_cmds.py#L178](https://github.com/evennia/evennia/blob/master/evennia/server/oob_cmds.py#L178)

> Called with the SEND MSDP command.
> This function directly returns the value of the given variable to
> the session. It assumes the object on which the variable sits
> belongs to the session.
> 
> #### Args:
>  - **session** (Session):  Session object
>  - **args** (str):  any number of properties to return. These
>   must belong to the OOB_SENDABLE dictionary.
> #### Examples:
> oob input: ("SEND", "CHARACTER_NAME", "SERVERNAME")
> oob output: ("MSDP_TABLE", "CHARACTER_NAME", "Amanda",
>   "SERVERNAME", "Evennia")


### oob_unrepeat

```python
oob_unrepeat(session, oobfuncname, interval=None)
```
**Source:** [evennia/server/oob_cmds.py#L132](https://github.com/evennia/evennia/blob/master/evennia/server/oob_cmds.py#L132)

> Called with UNREPEAT <oobfunc> <interval>
> Disable repeating callback.
> 
> #### Args:
>  - **session** (Session):  Session controlling the repeater
>  - **oobfuncname** (str):  OOB function called every interval seconds
>  - **interval** (int):  Interval of repeater, in seconds.
> 
> #### Notes:
> The command checks so that it cannot repeat itself.


### oob_unreport

```python
oob_unreport(session=None, *args, **kwargs)
```
**Source:** [evennia/server/oob_cmds.py#L292](https://github.com/evennia/evennia/blob/master/evennia/server/oob_cmds.py#L292)

> This removes tracking for the given data.





