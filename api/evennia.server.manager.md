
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


 > This ServerConfigManager implements methods for searching
 > and manipulating ServerConfigs directly from the database.

 > These methods will all return database objects
 > (or QuerySets) directly.

 > ServerConfigs are used to store certain persistent settings for the
 > server at run-time.

 > Evennia-specific:
 > conf


#### ServerConfigManager.db
 







### ServerConfigManager.conf
[[src](https://github.com/evennia/evennia/blob/master/evennia/server/manager.py#L22)]

```python
conf(self, key=None, value=None, delete=False, default=None)
```


 > Access and manipulate config values

### ServerConfigManager.get_mysql_db_version
[[src](https://github.com/evennia/evennia/blob/master/evennia/server/manager.py#L44)]

```python
get_mysql_db_version(self)
```


 > This is a helper method for getting the version string
 > of a mysql database.





