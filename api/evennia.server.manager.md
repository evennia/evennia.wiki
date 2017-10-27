
**Source:** [evennia/server/manager.py#L0](https://github.com/evennia/evennia/blob/master/evennia/server/manager.py#L0) | **[^up](evennia.server)**

-------------------

Custom manager for ServerConfig objects.

-------------------

**Module global variables**

*No variables found.*

-------------------

**Module functions**

*No functions in this module.*

-------------------

 **Module classes** (classes defined in this module are _**bold**_)

- Manager
  - _**[ServerConfigManager](evennia.server.manager#serverconfigmanager)**_

-------------------

*No functions found.*

-------------------

## ServerConfigManager
[[src](https://github.com/evennia/evennia/blob/master/evennia/server/manager.py#L7)]


 > This ServerConfigManager implements methods for searching and
 > manipulating ServerConfigs directly from the database.

 > These methods will all return database objects (or QuerySets)
 > directly.

 > ServerConfigs are used to store certain persistent settings for
 > the server at run-time.


#### ServerConfigManager.db
 



### ServerConfigManager.`__init__`
[[src](https://github.com/evennia/evennia/blob/master/evennia/.vienv_master/local/lib/python2.7/site-packages/django/db/models/manager.py#L29)]

```python
__init__(self)
```








### ServerConfigManager.conf
[[src](https://github.com/evennia/evennia/blob/master/evennia/server/manager.py#L20)]

```python
conf(self, key=None, value=None, delete=False, default=None)
```


 > Add, retrieve and manipulate config values.

#### Args:
 - **key** (str, optional):  Name of config.
 - **value** (str, optional):  Data to store in this config value.
 - **delete** (bool, optional):  If `True`, delete config with `key`.
 - **default** (str, optional):  Use when retrieving a config value
  by a key that does not exist.
#### Returns:
 - **all** (list):  If `key` was not given - all stored config values.
 - **value** (str):  If `key` was given, this is the stored value, or
  `default` if no matching `key` was found.





