
**Source:** [evennia/utils/gametime.py#L0](https://github.com/evennia/evennia/blob/master/evennia/utils/gametime.py#L0) | **[^up](evennia.utils)**

-------------------

The gametime module handles the global passage of time in the mud.

It also supplies some useful methods to convert between
in-mud time and real-world time as well allows to get the
total runtime of the server and the current uptime.

-------------------

**Module global variables**

- **SERVER_START_TIME**
- **GAME_TIME_OFFSET**
- **IGNORE_DOWNTIMES**
- **TIMEFACTOR**
- **SERVER_RUNTIME**
- **SERVER_RUNTIME_LAST_UPDATED**

-------------------

**Module functions**

- [game_epoch](evennia.utils.gametime#game_epoch)
- [gametime](evennia.utils.gametime#gametime)
- [portal_uptime](evennia.utils.gametime#portal_uptime)
- [real_seconds_until](evennia.utils.gametime#real_seconds_until)
- [reset_gametime](evennia.utils.gametime#reset_gametime)
- [runtime](evennia.utils.gametime#runtime)
- [schedule](evennia.utils.gametime#schedule)
- [server_epoch](evennia.utils.gametime#server_epoch)
- [uptime](evennia.utils.gametime#uptime)

-------------------

 **Module classes** (classes defined in this module are _**bold**_)

- object (_builtin_)
  - timedelta
- date
  - datetime
- [ScriptBase](evennia.scripts.scripts#scriptbase)
  - [DefaultScript](evennia.scripts.scripts#defaultscript)
    - _**[TimeScript](evennia.utils.gametime#timescript)**_
- [WeakSharedMemoryModel](evennia.utils.idmapper.models#weaksharedmemorymodel)
  - [ServerConfig](evennia.server.models#serverconfig)

-------------------

### game_epoch
[[src](https://github.com/evennia/evennia/blob/master/evennia/utils/gametime.py#L121)]

```python
game_epoch()
```


 > Get the game epoch.


### gametime
[[src](https://github.com/evennia/evennia/blob/master/evennia/utils/gametime.py#L130)]

```python
gametime(absolute=False)
```


 > Get the total gametime of the server since first start (minus downtimes)

#### Args:
 - **absolute** (bool, optional):  Get the absolute game time, including
  the epoch. This could be converted to an absolute in-game
  date.

#### Returns:
 - **time** (float):  The gametime as a virtual timestamp.

#### Notes:
If one is using a standard calendar, one could convert the unformatted
return to a date using Python's standard `datetime` module like this:
`datetime.datetime.fromtimestamp(gametime(absolute=True))`


### portal_uptime
[[src](https://github.com/evennia/evennia/blob/master/evennia/utils/gametime.py#L110)]

```python
portal_uptime()
```


 > Get the current uptime of the portal.

#### Returns:
 - **time** (float):  The uptime of the portal.


### real_seconds_until
[[src](https://github.com/evennia/evennia/blob/master/evennia/utils/gametime.py#L156)]

```python
real_seconds_until(sec=None, min=None, hour=None, day=None, month=None, \
    year=None)
```


 > Return the real seconds until game time.

#### Args:
 - **sec** (int or None):  number of absolute seconds.
 - **min** (int or None):  number of absolute minutes.
 - **hour** (int or None):  number of absolute hours.
 - **day** (int or None):  number of absolute days.
 - **month** (int or None):  number of absolute months.
 - **year** (int or None):  number of absolute years.

#### Returns:
The number of real seconds before the given game time is up.

#### Example:
real_seconds_until(hour=5, min=10, sec=0)

If the game time is 5:00, TIME_FACTOR is set to 2 and you ask
the number of seconds until it's 5:10, then this function should
return 300 (5 minutes).


### reset_gametime
[[src](https://github.com/evennia/evennia/blob/master/evennia/utils/gametime.py#L253)]

```python
reset_gametime()
```


 > Resets the game time to make it start from the current time. Note that
 > the epoch set by `settings.TIME_GAME_EPOCH` will still apply.


### runtime
[[src](https://github.com/evennia/evennia/blob/master/evennia/utils/gametime.py#L67)]

```python
runtime()
```


 > Get the total runtime of the server since first start (minus
 > downtimes)

#### Args:
 - **format** (bool, optional):  Format into a time representation.

#### Returns:
 - **time** (float or tuple):  The runtime or the same time split up
  into time units.


### schedule
[[src](https://github.com/evennia/evennia/blob/master/evennia/utils/gametime.py#L210)]

```python
schedule(callback, repeat=False, sec=None, min=None, hour=None, day=None, \
    month=None, year=None)
```


 > Call a callback at a given in-game time.

#### Args:
 - **callback** (function):  The callback function that will be called. Note
  that the callback must be a module-level function, since the script will
  be persistent.
 - **repeat** (bool, optional):  Defines if the callback should be called regularly
  at the specified time.
 - **sec** (int or None):  Number of absolute game seconds at which to run repeat.
 - **min** (int or None):  Number of absolute minutes.
 - **hour** (int or None):  Number of absolute hours.
 - **day** (int or None):  Number of absolute days.
 - **month** (int or None):  Number of absolute months.
 - **year** (int or None):  Number of absolute years.

#### Returns:
 - **script** (Script):  The created Script handling the sceduling.

#### Examples:
schedule(func, min=5, sec=0) # Will call 5 minutes past the next (in-game) hour.
schedule(func, hour=2, min=30, sec=0) # Will call the next (in-game) day at 02:30.


### server_epoch
[[src](https://github.com/evennia/evennia/blob/master/evennia/utils/gametime.py#L83)]

```python
server_epoch()
```


 > Get the server epoch. We may need to calculate this on the fly.


### uptime
[[src](https://github.com/evennia/evennia/blob/master/evennia/utils/gametime.py#L95)]

```python
uptime()
```


 > Get the current uptime of the server since last reload

#### Args:
 - **format** (bool, optional):  Format into time representation.

#### Returns:
 - **time** (float or tuple):  The uptime or the same time split up
  into time units.



-------------------

## TimeScript
[[src](https://github.com/evennia/evennia/blob/master/evennia/utils/gametime.py#L45)]


 > Gametime-sensitive script.


#### TimeScript.account
 
 > A wrapper for getting database field `db_account`.

#### TimeScript.date_created
 
 > A wrapper for getting database field `db_date_created`.

#### TimeScript.db
 
 > Attribute handler wrapper. Allows for the syntax
  obj.db.attrname = value
  and
  value = obj.db.attrname
  and
  del obj.db.attrname
  and
  all_attr = obj.db.all() (unless there is an attribute
  named 'all', in which case that will be returned instead).

#### TimeScript.dbid
 
 > Caches and returns the unique id of the object.
 > Use this instead of self.id, which is not cached.

#### TimeScript.dbref
 
 > Returns the object's dbref on the form #NN.

#### TimeScript.desc
 
 > A wrapper for getting database field `db_desc`.

#### TimeScript.interval
 
 > A wrapper for getting database field `db_interval`.

#### TimeScript.is_active
 
 > A wrapper for getting database field `db_is_active`.

#### TimeScript.key
 


#### TimeScript.lock_storage
 
 > A wrapper for getting database field `db_lock_storage`.

#### TimeScript.name
 


#### TimeScript.ndb
 
 > A non-attr_obj store (ndb: NonDataBase). Everything stored
 > to this is guaranteed to be cleared when a server is shutdown.
 > Syntax is same as for the _get_db_holder() method and
 > property, e.g. obj.ndb.attr = value etc.

#### TimeScript.obj
 
 > Property wrapper that homogenizes access to either the
 > db_account or db_obj field, using the same object property
 > name.

#### TimeScript.object
 
 > Property wrapper that homogenizes access to either the
 > db_account or db_obj field, using the same object property
 > name.

#### TimeScript.persistent
 
 > A wrapper for getting database field `db_persistent`.

#### TimeScript.pk
 


#### TimeScript.repeats
 
 > A wrapper for getting database field `db_repeats`.

#### TimeScript.start_delay
 
 > A wrapper for getting database field `db_start_delay`.

#### TimeScript.typeclass_path
 
 > A wrapper for getting database field `db_typeclass_path`.


### TimeScript.`__init__`
[[src](https://github.com/evennia/evennia/blob/master/evennia/typeclasses/models.py#L230)]

```python
__init__(self, *args, **kwargs)
```


 > The `__init__` method of typeclasses is the core operational
 > code of the typeclass system, where it dynamically re-applies
 > a class based on the db_typeclass_path database field rather
 > than use the one in the model.

#### Args:
  Passed through to parent.

#### Kwargs:
  Passed through to parent.

#### Notes:
  The loading mechanism will attempt the following steps:

  1. Attempt to load typeclass given on command line
  2. Attempt to load typeclass stored in db_typeclass_path
  3. Attempt to load `__settingsclasspath__`, which is by the
  default classes defined to be the respective user-set
  base typeclass settings, like `BASE_OBJECT_TYPECLASS`.
  4. Attempt to load `__defaultclasspath__`, which is the
  base classes in the library, like DefaultObject etc.
  5. If everything else fails, use the database model.

  Normal operation is to load successfully at either step 1
  or 2 depending on how the class was called. Tracebacks
  will be logged for every step the loader must take beyond
  2.





### TimeScript.at_repeat
[[src](https://github.com/evennia/evennia/blob/master/evennia/utils/gametime.py#L55)]

```python
at_repeat(self)
```


 > Call the callback and reset interval.

### TimeScript.at_script_creation
[[src](https://github.com/evennia/evennia/blob/master/evennia/utils/gametime.py#L48)]

```python
at_script_creation(self)
```


 > The script is created.





