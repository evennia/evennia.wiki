
----------------
|[evennia/server/oobhandler.py#L0](https://github.com/evennia/evennia/blob/master/evennia/server/oobhandler.py#L0) | **[^up](evennia.server)** |
----------------

(_**bold**_ classes are found in this module)

   - dict (_builtin_)
     - defaultdict
   - object (_builtin_)
     - [TickerHandler](evennia.scripts.tickerhandler#tickerhandler)
       - _**[OOBHandler](evennia.server.oobhandler#oobhandler)**_
     - _**[OOBAtRepeater](evennia.server.oobhandler#oobatrepeater)**_
     - _**[OOBFieldMonitor](evennia.server.oobhandler#oobfieldmonitor)**_
   - [WeakSharedMemoryModel](evennia.utils.idmapper.models#weaksharedmemorymodel)
     - [ServerConfig](evennia.server.models#serverconfig)

-------------------

> OOBHandler - Out Of Band Handler
> 
> The OOBHandler.execute_cmd is called by the sessionhandler when it
> detects an `oob` keyword in the outgoing data (usually called via
> `msg(oob=...)`
> 
> How this works is that the handler executes an oobfunction, which is
> defined in a user-supplied module. This function can then make use of
> the oobhandler's functionality to return data, register a monitor on
> an object's properties or start a repeating action.

-------------------

## OOBAtRepeater

--------
|[evennia/server/oobhandler.py#L117](https://github.com/evennia/evennia/blob/master/evennia/server/oobhandler.py#L117)|
--------

> This object is created and used by the `OOBHandler.repeat` method.
> It will be assigned to a target object as a custom variable, e.g.:
> 
> `obj._oob_ECHO_every_20s_for_sessid_1 = AtRepater()`
> 
> It will be called every interval seconds by the OOBHandler,
> triggering whatever OOB function it is set to use.







-------------------

## OOBFieldMonitor

--------
|[evennia/server/oobhandler.py#L53](https://github.com/evennia/evennia/blob/master/evennia/server/oobhandler.py#L53)|
--------

> This object should be stored on the
> tracked object as "_oob_at_<fieldname>_postsave".
> the update() method w ill be called by the
> save mechanism, which in turn will call the
> user-customizable func()

### `__init__`

```python
__init__(self, obj=None)
```
--------
|[evennia/server/oobhandler.py#L61](https://github.com/evennia/evennia/blob/master/evennia/server/oobhandler.py#L61)|
--------

> This initializes the monitor with the object it sits on.
> 
> #### Args:
>  - **obj** (Object):  object handler is defined on.





### OOBFieldMonitor.add

```python
add(self, sessid, oobfuncname=None, *args, **kwargs)
```
--------
|[evennia/server/oobhandler.py#L83](https://github.com/evennia/evennia/blob/master/evennia/server/oobhandler.py#L83)|
--------

> Add a specific tracking callback to monitor
> 
> #### Args:
>  - **sessid** (int):  Session id
>  - **oobfuncname** (str):  oob command to call when field updates
> args,kwargs: arguments to pass to oob commjand
> 
> #### Notes:
> Each sessid may have a list of (oobfuncname, args, kwargs)
> tuples, all of which will be executed when the
> field updates.

### OOBFieldMonitor.remove

```python
remove(self, sessid, oobfuncname=None)
```
--------
|[evennia/server/oobhandler.py#L99](https://github.com/evennia/evennia/blob/master/evennia/server/oobhandler.py#L99)|
--------

> Remove a subscribing session from the monitor
> 
> #### Args:
>  - **sessid** (int):  Session id
> Keyword Args:
>  - **oobfuncname** (str, optional):  Only delete this cmdname.
>   If not given, delete all.



-------------------

## OOBHandler

--------
|[evennia/server/oobhandler.py#L136](https://github.com/evennia/evennia/blob/master/evennia/server/oobhandler.py#L136)|
--------

> The OOBHandler manages all server-side OOB functionality

### `__init__`

```python
__init__(self, *args, **kwargs)
```
--------
|[evennia/server/oobhandler.py#L141](https://github.com/evennia/evennia/blob/master/evennia/server/oobhandler.py#L141)|
--------

> 





### OOBHandler.add_attribute_monitor

```python
add_attribute_monitor(self, obj, sessid, attr_name, oobfuncname=None, *args, **kwargs)
```
--------
|[evennia/server/oobhandler.py#L333](https://github.com/evennia/evennia/blob/master/evennia/server/oobhandler.py#L333)|
--------

> Monitor the changes of an Attribute on an object. Will trigger when
> the Attribute's `db_value` field updates.
> 
> #### Args:
>  - **obj** (Object):  Object with the Attribute to monitor.
>  - **sessid** (int):  Session id of monitoring Session.
>  - **attr_name** (str):  Name (key) of Attribute to monitor.
>  - **oobfuncname** (str):  OOB function to call when Attribute updates.

### OOBHandler.add_field_monitor

```python
add_field_monitor(self, obj, sessid, field_name, oobfuncname=None, *args, **kwargs)
```
--------
|[evennia/server/oobhandler.py#L278](https://github.com/evennia/evennia/blob/master/evennia/server/oobhandler.py#L278)|
--------

> Add a monitor tracking a database field
> 
> #### Args:
>  - **obj** (Object):  The object who'se field is to be monitored
>  - **sessid** (int):  Session if of the session monitoring
>  - **field_name** (str):  Name of database field to monitor. The db_* can optionally
>   be skipped (it will be automatically appended if missing)
>  - **oobfuncname** (str):  OOB function to call when field changes
> 
> #### Notes:
> When the field updates the given oobfunction will be called as
> 
>   `oobfuncname(session, fieldname, obj, *args, **kwargs)`
> 
> where `fieldname` is the name of the monitored field and
> `obj` is the object on which the field sits. From this you
> can also easily get the new field value if you want.

### OOBHandler.add_repeater

```python
add_repeater(self, obj, sessid, oobfuncname, interval=20, *args, **kwargs)
```
--------
|[evennia/server/oobhandler.py#L234](https://github.com/evennia/evennia/blob/master/evennia/server/oobhandler.py#L234)|
--------

> Set an oob function to be repeatedly called.
> 
> #### Args:
>   obj (Object) - the object on which to register the repeat
>   sessid (int) - session id of the session registering
>   oobfuncname (str) - oob function name to call every interval seconds
>   interval (int, optional) - interval to call oobfunc, in seconds
> #### Notes:
>   *args, **kwargs are used as extra arguments to the oobfunc.

### OOBHandler.execute_cmd

```python
execute_cmd(self, session, oobfuncname=None, *args, **kwargs)
```
--------
|[evennia/server/oobhandler.py#L392](https://github.com/evennia/evennia/blob/master/evennia/server/oobhandler.py#L392)|
--------

> Execute an oob command
> 
> #### Args:
>  - **session** (Session or int):   Session or Session.sessid calling
>   the oob command
>  - **oobfuncname** (str):  The name of the oob command (case sensitive)
> 
> #### Notes:
> If the oobfuncname is a valid oob function, `args` and
> `kwargs` are passed into the oob command.

### OOBHandler.get_all_monitors

```python
get_all_monitors(self, sessid=None)
```
--------
|[evennia/server/oobhandler.py#L371](https://github.com/evennia/evennia/blob/master/evennia/server/oobhandler.py#L371)|
--------

> Get the names of all variables this session is tracking.
> 
> #### Args:
>  - **sessid** (id):  Session id of monitoring Session
> #### Returns:
> stored monitors (tuple): A list of tuples
> `(obj, fieldname, args, kwargs)` representing all
> the monitoring the Session with the given sessid is doing.

### OOBHandler.remove_attribute_monitor

```python
remove_attribute_monitor(self, obj, sessid, attr_name, oobfuncname=None)
```
--------
|[evennia/server/oobhandler.py#L353](https://github.com/evennia/evennia/blob/master/evennia/server/oobhandler.py#L353)|
--------

> Deactivate tracking for a given object's Attribute
> 
> #### Args:
>  - **obj** (Object):  Object monitored.
>  - **sessid** (int):  Session id of monitoring Session.
>  - **attr_name** (str):  Name of Attribute monitored.
>  - **oobfuncname** (str):  OOB function name called when Attribute updates.

### OOBHandler.remove_field_monitor

```python
remove_field_monitor(self, obj, sessid, field_name, oobfuncname=None)
```
--------
|[evennia/server/oobhandler.py#L306](https://github.com/evennia/evennia/blob/master/evennia/server/oobhandler.py#L306)|
--------

> Un-tracks a database field
> 
> #### Args:
>  - **obj** (Object):  Entity with the monitored field
>  - **sessid** (int):  Session id of session that monitors
>  - **field_name** (str):  database field monitored (the db_* can optionally be
>   skipped (it will be auto-appended if missing)
>  - **oobfuncname** (str, optional):  OOB command to call on that field
> 
> #### Notes:
> When the Attributes db_value updates the given oobfunction
> will be called as
> 
>   `oobfuncname(session, fieldname, obj, *args, **kwargs)`
> 
> where `fieldname` is the name of the monitored field and
> `obj` is the object on which the field sits. From this you
> can also easily get the new field value if you want.

### OOBHandler.remove_repeater

```python
remove_repeater(self, obj, sessid, oobfuncname, interval=20)
```
--------
|[evennia/server/oobhandler.py#L257](https://github.com/evennia/evennia/blob/master/evennia/server/oobhandler.py#L257)|
--------

> Remove the repeatedly calling oob function
> 
> #### Args:
>  - **obj** (Object):  The object on which the repeater sits
>  - **sessid** (int):  Session id of the Session that registered the repeater
>  - **oobfuncname** (str):  Name of oob function to call at repeat
>  - **interval** (int, optional):  Number of seconds between repeats

### OOBHandler.restore

```python
restore(self)
```
--------
|[evennia/server/oobhandler.py#L203](https://github.com/evennia/evennia/blob/master/evennia/server/oobhandler.py#L203)|
--------

> Called when the handler recovers after a Server reload. Called
> by the Server process as part of the reload upstart. Here we
> overload the tickerhandler's restore method completely to make
> sure we correctly re-apply and re-initialize the correct
> monitor and repeater objecth on all saved objects.

### OOBHandler.save

```python
save(self)
```
--------
|[evennia/server/oobhandler.py#L188](https://github.com/evennia/evennia/blob/master/evennia/server/oobhandler.py#L188)|
--------

> Handles saving of the OOBHandler data when the server reloads.
> Called from the Server process.





