
**Source:** [evennia/scripts/monitorhandler.py#L0](https://github.com/evennia/evennia/blob/master/evennia/scripts/monitorhandler.py#L0) | **[^up](evennia.scripts)**

-------------------

Monitors - catch changes to model fields and Attributes.

The MONITOR_HANDLER singleton from this module offers the following
functionality:

- Field-monitor - track a object's specific database field and perform
    an action whenever that field *changes* for whatever reason.
- Attribute-monitor tracks an object's specific Attribute and perform
    an action whenever that Attribute *changes* for whatever reason.

-------------------

**Module global variables**

- **MONITOR_HANDLER**

-------------------

**Module functions**

*No functions in this module.*

-------------------

 **Module classes** (classes defined in this module are _**bold**_)

- dict (_builtin_)
  - defaultdict
- object (_builtin_)
  - newobject
    - _**[MonitorHandler](evennia.scripts.monitorhandler#monitorhandler)**_
- [WeakSharedMemoryModel](evennia.utils.idmapper.models#weaksharedmemorymodel)
  - [ServerConfig](evennia.server.models#serverconfig)

-------------------

*No functions found.*

-------------------

## MonitorHandler
[[src](https://github.com/evennia/evennia/blob/master/evennia/scripts/monitorhandler.py#L27)]


 > This is a resource singleton that allows for registering
 > callbacks for when a field or Attribute is updated (saved).



### MonitorHandler.`__init__`
[[src](https://github.com/evennia/evennia/blob/master/evennia/scripts/monitorhandler.py#L33)]

```python
__init__(self)
```


 > Initialize the handler.





### MonitorHandler.add
[[src](https://github.com/evennia/evennia/blob/master/evennia/scripts/monitorhandler.py#L110)]

```python
add(self, obj, fieldname, callback, idstring="", persistent=False, **kwargs)
```


 > Add monitoring to a given field or Attribute. A field must
 > be specified with the full db_* name or it will be assumed
 > to be an Attribute (so `db_key`, not just `key`).

#### Args:
 - **obj** (Typeclassed Entity):  The entity on which to monitor a
  field or Attribute.
 - **fieldname** (str):  Name of field (db_*) or Attribute to monitor.
 - **callback** (callable):  A callable on the form `callable(**kwargs),
  where kwargs holds keys fieldname and obj.
 - **idstring** (str, optional):  An id to separate this monitor from other monitors
  of the same field and object.
 - **persistent** (bool, optional):  If False, the monitor will survive
  a server reload but not a cold restart. This is default.

#### Kwargs:
 - **session** (Session):  If this keyword is given, the monitorhandler will
  correctly analyze it and remove the monitor if after a reload/reboot
  the session is no longer valid.
 - **any** (any):  Any other kwargs are passed on to the callback. Remember that
  all kwargs must be possible to pickle!

### MonitorHandler.all
[[src](https://github.com/evennia/evennia/blob/master/evennia/scripts/monitorhandler.py#L175)]

```python
all(self)
```


 > List all monitors.

#### Returns:
 - **monitors** (list):  The handled monitors.

### MonitorHandler.at_update
[[src](https://github.com/evennia/evennia/blob/master/evennia/scripts/monitorhandler.py#L93)]

```python
at_update(self, obj, fieldname)
```


 > Called by the field as it saves.

### MonitorHandler.clear
[[src](https://github.com/evennia/evennia/blob/master/evennia/scripts/monitorhandler.py#L169)]

```python
clear(self)
```


 > Delete all monitors.

### MonitorHandler.remove
[[src](https://github.com/evennia/evennia/blob/master/evennia/scripts/monitorhandler.py#L155)]

```python
remove(self, obj, fieldname, idstring="")
```


 > Remove a monitor.

### MonitorHandler.restore
[[src](https://github.com/evennia/evennia/blob/master/evennia/scripts/monitorhandler.py#L59)]

```python
restore(self, server_reload=True)
```


 > Restore our monitors after a reload. This is called
 > by the server process.

#### Args:
 - **server_reload** (bool, optional):  If this is False, it means
  the server went through a cold reboot and all
  non-persistent tickers must be killed.

### MonitorHandler.save
[[src](https://github.com/evennia/evennia/blob/master/evennia/scripts/monitorhandler.py#L40)]

```python
save(self)
```


 > Store our monitors to the database. This is called
 > by the server process.

 > Since dbserialize can't handle defaultdicts, we convert to an
 > intermediary save format ((obj,fieldname, idstring, callback, kwargs), ...)





