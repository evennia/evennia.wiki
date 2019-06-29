
**Source:** [evennia/server/models.py#L0](https://github.com/evennia/evennia/blob/master/evennia/server/models.py#L0) | **[^up](evennia.server)**

-------------------

Server Configuration flags

This holds persistent server configuration flags.

Config values should usually be set through the
manager's conf() method.

-------------------

**Module global variables**

*No variables found.*

-------------------

**Module functions**

*No functions in this module.*

-------------------

 **Module classes** (classes defined in this module are _**bold**_)

- Manager
  - [ServerConfigManager](evennia.server.manager#serverconfigmanager)
- [SharedMemoryModel](evennia.utils.idmapper.models#sharedmemorymodel)
  - [WeakSharedMemoryModel](evennia.utils.idmapper.models#weaksharedmemorymodel)
    - _**[ServerConfig](evennia.server.models#serverconfig)**_

-------------------

*No functions found.*

-------------------

## ServerConfig
[[src](https://github.com/evennia/evennia/blob/master/evennia/server/models.py#L27)]


 *On-the fly storage of global settings.*

 *Properties defined on ServerConfig:*

  - key: Main identifier
  - value: Value stored in key. This is a pickled storage.


#### ServerConfig.key
 
 *Getter. Allows for value = self.key*

#### ServerConfig.pk
 


#### ServerConfig.value
 
 *Getter. Allows for value = self.value*


### ServerConfig.`__init__`
[[src](https://github.com/evennia/evennia/blob/master/evennia/.vienv-0.9/lib/python3.7/site-packages/django/db/models/base.py#L385)]

```python
__init__(self, *args, **kwargs)
```


 *Initialize self.  See help(type(self)) for accurate signature.*









