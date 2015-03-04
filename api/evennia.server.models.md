
([evennia/server/models.py#L0](https://github.com/evennia/evennia/blob/master/evennia/server/models.py#L0))

Server Configuration flags

This holds persistent server configuration flags.

Config values should usually be set through the
manager's conf() method.

## module inheritance tree
(_**bold**_ classes are found in this module)

   - [Manager](django.db.models.manager#Manager)
     - [ServerConfigManager](evennia.server.manager#ServerConfigManager)
   - [SharedMemoryModel](evennia.utils.idmapper.models#SharedMemoryModel)
     - [WeakSharedMemoryModel](evennia.utils.idmapper.models#WeakSharedMemoryModel)
       - _**[ServerConfig](evennia.server.models#ServerConfig)**_


## ServerConfig

([evennia/server/models.py#L28](https://github.com/evennia/evennia/blob/master/evennia/server/models.py#L28))

On-the fly storage of global settings.

Properties defined on ServerConfig:
  key - main identifier
  value - value stored in key. This is a pickled storage.






### ServerConfig.store

```python
store(self, key, value=None)
```

([evennia/server/models.py#L113](https://github.com/evennia/evennia/blob/master/evennia/server/models.py#L113))

Wrap the storage (handles pickling)




