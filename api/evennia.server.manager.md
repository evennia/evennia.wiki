
**Source:** [evennia/server/manager.py#L0](https://github.com/evennia/evennia/blob/master/evennia/server/manager.py#L0) | **[^up](evennia.server)**

-------------------

> Custom manager for ServerConfig objects.

-------------------

**Module functions**



-------------------

 **Module classes**

- Manager
  - _**[ServerConfigManager](evennia.server.manager#serverconfigmanager)**_

_(classes found in this module are **bold**)_

-------------------



-------------------

## ServerConfigManager

**Source:** [evennia/server/manager.py#L7](https://github.com/evennia/evennia/blob/master/evennia/server/manager.py#L7)

> This ServerConfigManager implements methods for searching
> and manipulating ServerConfigs directly from the database.
> 
> These methods will all return database objects
> (or QuerySets) directly.
> 
> ServerConfigs are used to store certain persistent settings for the
> server at run-time.
> 
> Evennia-specific:
> conf





### ServerConfigManager.conf

```python
conf(self, key=None, value=None, delete=False, default=None)
```
**Source:** [evennia/server/manager.py#L22](https://github.com/evennia/evennia/blob/master/evennia/server/manager.py#L22)

> Access and manipulate config values

### ServerConfigManager.get_mysql_db_version

```python
get_mysql_db_version(self)
```
**Source:** [evennia/server/manager.py#L44](https://github.com/evennia/evennia/blob/master/evennia/server/manager.py#L44)

> This is a helper method for getting the version string
> of a mysql database.





