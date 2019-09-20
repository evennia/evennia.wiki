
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

- dict
  - defaultdict
- object
  - _**[MonitorHandler](evennia.scripts.monitorhandler#monitorhandler)**_
- [WeakSharedMemoryModel](evennia.utils.idmapper.models#weaksharedmemorymodel)
  - [ServerConfig](evennia.server.models#serverconfig)

-------------------

*No functions found.*

-------------------

## MonitorHandler
[[src](https://github.com/evennia/evennia/blob/master/evennia/scripts/monitorhandler.py#L26)]


 *This is a resource singleton that allows for registering*
 *callbacks for when a field or Attribute is updated (saved).*



### MonitorHandler.`__init__`
[[src](https://github.com/evennia/evennia/blob/master/evennia/scripts/monitorhandler.py#L32)]

```python
__init__(self)
```


 *Initialize the handler.*









