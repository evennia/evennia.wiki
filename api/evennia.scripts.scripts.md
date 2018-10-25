
**Source:** [evennia/scripts/scripts.py#L0](https://github.com/evennia/evennia/blob/master/evennia/scripts/scripts.py#L0) | **[^up](evennia.scripts)**

-------------------

This module defines Scripts, out-of-character entities that can store
data both on themselves and on other objects while also having the
ability to run timers.

-------------------

**Module global variables**

- **SCRIPT_FLUSH_TIMERS**
- **FLUSHING_INSTANCES**

-------------------

**Module functions**

- [restart_scripts_after_flush](evennia.scripts.scripts#restart_scripts_after_flush)

-------------------

 **Module classes** (classes defined in this module are _**bold**_)

- object (_builtin_)
  - LoopingCall
    - _**[ExtendedLoopingCall](evennia.scripts.scripts#extendedloopingcall)**_
- [ScriptDBManager](evennia.scripts.manager#scriptdbmanager)
  - [ScriptManager](evennia.scripts.manager#scriptmanager)
- [TypeclassManager](evennia.typeclasses.managers#typeclassmanager)
  - [ScriptManager](evennia.scripts.manager#scriptmanager)
- [TypedObject](evennia.typeclasses.models#typedobject)
  - [ScriptDB](evennia.scripts.models#scriptdb)
    - _**[ScriptBase](evennia.scripts.scripts#scriptbase)**_
      - _**[DefaultScript](evennia.scripts.scripts#defaultscript)**_
        - _**[DoNothing](evennia.scripts.scripts#donothing)**_
        - _**[Store](evennia.scripts.scripts#store)**_
- [SharedMemoryModelBase](evennia.utils.idmapper.models#sharedmemorymodelbase)
  - [TypeclassBase](evennia.typeclasses.models#typeclassbase)
- Exception
  - ObjectDoesNotExist
- Deferred

-------------------

### restart_scripts_after_flush
[[src](https://github.com/evennia/evennia/blob/master/evennia/scripts/scripts.py#L25)]

```python
restart_scripts_after_flush()
```


 *After instances are flushed, validate scripts so they're not dead for a long period of time*



-------------------

## DefaultScript
[[src](https://github.com/evennia/evennia/blob/master/evennia/scripts/scripts.py#L319)]


 *This is the base TypeClass for all Scripts. Scripts describe*
 *events, timers and states in game, they can have a time component*
 *or describe a state that changes under certain conditions.*


#### DefaultScript.account
 
 *A wrapper for getting database field `db_account`.*

#### DefaultScript.date_created
 
 *A wrapper for getting database field `db_date_created`.*

#### DefaultScript.db
 
 *Attribute handler wrapper. Allows for the syntax*
  obj.db.attrname = value
  and
  value = obj.db.attrname
  and
  del obj.db.attrname
  and
  all_attr = obj.db.all() (unless there is an attribute
  named 'all', in which case that will be returned instead).

#### DefaultScript.dbid
 
 *Caches and returns the unique id of the object.*
 *Use this instead of self.id, which is not cached.*

#### DefaultScript.dbref
 
 *Returns the object's dbref on the form #NN.*

#### DefaultScript.desc
 
 *A wrapper for getting database field `db_desc`.*

#### DefaultScript.interval
 
 *A wrapper for getting database field `db_interval`.*

#### DefaultScript.is_active
 
 *A wrapper for getting database field `db_is_active`.*

#### DefaultScript.key
 


#### DefaultScript.lock_storage
 
 *A wrapper for getting database field `db_lock_storage`.*

#### DefaultScript.name
 


#### DefaultScript.ndb
 
 *A non-attr_obj store (ndb: NonDataBase). Everything stored*
 *to this is guaranteed to be cleared when a server is shutdown.*
 *Syntax is same as for the _get_db_holder() method and*
 *property, e.g. obj.ndb.attr = value etc.*

#### DefaultScript.obj
 
 *Property wrapper that homogenizes access to either the*
 *db_account or db_obj field, using the same object property*
 *name.*

#### DefaultScript.object
 
 *Property wrapper that homogenizes access to either the*
 *db_account or db_obj field, using the same object property*
 *name.*

#### DefaultScript.persistent
 
 *A wrapper for getting database field `db_persistent`.*

#### DefaultScript.pk
 


#### DefaultScript.repeats
 
 *A wrapper for getting database field `db_repeats`.*

#### DefaultScript.start_delay
 
 *A wrapper for getting database field `db_start_delay`.*

#### DefaultScript.typeclass_path
 
 *A wrapper for getting database field `db_typeclass_path`.*


### DefaultScript.`__init__`
[[src](https://github.com/evennia/evennia/blob/master/evennia/typeclasses/models.py#L230)]

```python
__init__(self, *args, **kwargs)
```


 *The `__init__` method of typeclasses is the core operational*
 *code of the typeclass system, where it dynamically re-applies*
 *a class based on the db_typeclass_path database field rather*
 *than use the one in the model.*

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





### DefaultScript.at_first_save
[[src](https://github.com/evennia/evennia/blob/master/evennia/scripts/scripts.py#L251)]

```python
at_first_save(self, **kwargs)
```


 *This is called after very first time this object is saved.*
 *Generally, you don't need to overload this, but only the hooks*
 *called by this method.*

#### Args:
  **kwargs (dict): Arbitrary, optional arguments for users
  overriding the call (unused by default).

### DefaultScript.at_idmapper_flush
[[src](https://github.com/evennia/evennia/blob/master/evennia/scripts/scripts.py#L398)]

```python
at_idmapper_flush(self)
```


 *If we're flushing this object, make sure the LoopingCall is gone too*

### DefaultScript.at_repeat
[[src](https://github.com/evennia/evennia/blob/master/evennia/scripts/scripts.py#L646)]

```python
at_repeat(self, **kwargs)
```


 *Called repeatedly if this Script is set to repeat regularly.*

#### Args:
  **kwargs (dict): Arbitrary, optional arguments for users
  overriding the call (unused by default).

### DefaultScript.at_script_creation
[[src](https://github.com/evennia/evennia/blob/master/evennia/scripts/scripts.py#L353)]

```python
at_script_creation(self)
```


 *Only called once, when script is first created.*

### DefaultScript.at_server_reload
[[src](https://github.com/evennia/evennia/blob/master/evennia/scripts/scripts.py#L669)]

```python
at_server_reload(self)
```


 *This hook is called whenever the server is shutting down for*
 *restart/reboot. If you want to, for example, save*
 *non-persistent properties across a restart, this is the place*
 *to do it.*

### DefaultScript.at_server_shutdown
[[src](https://github.com/evennia/evennia/blob/master/evennia/scripts/scripts.py#L678)]

```python
at_server_shutdown(self)
```


 *This hook is called whenever the server is shutting down fully*
 *(i.e. not for a restart).*

### DefaultScript.at_start
[[src](https://github.com/evennia/evennia/blob/master/evennia/scripts/scripts.py#L632)]

```python
at_start(self, **kwargs)
```


 *Called whenever the script is started, which for persistent*
 *scripts is at least once every server start. It will also be*
 *called when starting again after a pause (such as after a*
 *server reload)*

#### Args:
  **kwargs (dict): Arbitrary, optional arguments for users
  overriding the call (unused by default).

### DefaultScript.at_stop
[[src](https://github.com/evennia/evennia/blob/master/evennia/scripts/scripts.py#L657)]

```python
at_stop(self, **kwargs)
```


 *Called whenever when it's time for this script to stop (either*
 *because is_valid returned False or it runs out of iterations)*

 *Args*
  **kwargs (dict): Arbitrary, optional arguments for users
  overriding the call (unused by default).

### DefaultScript.create
[[src](https://github.com/evennia/evennia/blob/master/evennia/scripts/scripts.py#L327)]

```python
create(cls, key, **kwargs)
```


 *Provides a passthrough interface to the utils.create_script() function.*

#### Args:
 - **key** (str):  Name of the new object.

#### Returns:
 - **object** (Object):  A newly created object of the given typeclass.
 - **errors** (list):  A list of errors in string form, if any.

### DefaultScript.force_repeat
[[src](https://github.com/evennia/evennia/blob/master/evennia/scripts/scripts.py#L613)]

```python
force_repeat(self)
```


 *Fire a premature triggering of the script callback. This*
 *will reset the timer and count down repeats as if the script*
 *had fired normally.*

### DefaultScript.is_valid
[[src](https://github.com/evennia/evennia/blob/master/evennia/scripts/scripts.py#L623)]

```python
is_valid(self)
```


 *Is called to check if the script is valid to run at this time.*
 *Should return a boolean. The method is assumed to collect all*
 *needed information from its related self.obj.*

### DefaultScript.pause
[[src](https://github.com/evennia/evennia/blob/master/evennia/scripts/scripts.py#L509)]

```python
pause(self, manual_pause=True)
```


 *This stops a running script and stores its active state.*
 *It WILL NOT call the `at_stop()` hook.*

### DefaultScript.remaining_repeats
[[src](https://github.com/evennia/evennia/blob/master/evennia/scripts/scripts.py#L383)]

```python
remaining_repeats(self)
```


 *Get the number of returning repeats for limited Scripts.*

#### Returns:
 - **remaining** (int or `None`):  The number of repeats
  remaining until the Script stops. Returns `None`
  if it has unlimited repeats.

### DefaultScript.reset_callcount
[[src](https://github.com/evennia/evennia/blob/master/evennia/scripts/scripts.py#L597)]

```python
reset_callcount(self, value=0)
```


 *Reset the count of the number of calls done.*

#### Args:
 - **value** (int, optional):  The repeat value to reset to. Default
  is to set it all the way back to 0.

#### Notes:
This is only useful if repeats != 0.

### DefaultScript.restart
[[src](https://github.com/evennia/evennia/blob/master/evennia/scripts/scripts.py#L562)]

```python
restart(self, interval=None, repeats=None, start_delay=None)
```


 *Restarts an already existing/running Script from the*
 *beginning, optionally using different settings. This will*
 *first call the stop hooks, and then the start hooks again.*

#### Args:
 - **interval** (int, optional):  Allows for changing the interval
  of the Script. Given in seconds.  if `None`, will use the
  already stored interval.
 - **repeats** (int, optional):  The number of repeats. If unset, will
  use the previous setting.
 - **start_delay** (bool, optional):  If we should wait `interval` seconds
  before starting or not. If `None`, re-use the previous setting.

### DefaultScript.start
[[src](https://github.com/evennia/evennia/blob/master/evennia/scripts/scripts.py#L419)]

```python
start(self, force_restart=False)
```


 *Called every time the script is started (for persistent*
 *scripts, this is usually once every server start)*

#### Args:
 - **force_restart** (bool, optional):  Normally an already
  started script will not be started again. if
  `force_restart=True`, the script will always restart
  the script, regardless of if it has started before.

#### Returns:
 - **result** (int):  0 or 1 depending on if the script successfully
  started or not. Used in counting.

### DefaultScript.stop
[[src](https://github.com/evennia/evennia/blob/master/evennia/scripts/scripts.py#L480)]

```python
stop(self, kill=False)
```


 *Called to stop the script from running.  This also deletes the*
 *script.*

#### Args:
 - **kill** (bool, optional):  - Stop the script without
  calling any relevant script hooks.

#### Returns:
 - **result** (int):  0 if the script failed to stop, 1 otherwise.
  Used in counting.

### DefaultScript.time_until_next_repeat
[[src](https://github.com/evennia/evennia/blob/master/evennia/scripts/scripts.py#L361)]

```python
time_until_next_repeat(self)
```


 *Get time until the script fires it `at_repeat` hook again.*

#### Returns:
 - **next** (int):  Time in seconds until the script runs again.
  If not a timed script, return `None`.

#### Notes:
This hook is not used in any way by the script's stepping
system; it's only here for the user to be able to check in
on their scripts and when they will next be run.

### DefaultScript.unpause
[[src](https://github.com/evennia/evennia/blob/master/evennia/scripts/scripts.py#L525)]

```python
unpause(self, manual_unpause=True)
```


 *Restart a paused script. This WILL call the `at_start()` hook.*

#### Args:
 - **manual_unpause** (bool, optional):  This is False if unpause is
  called by the server reload/reset mechanism.
#### Returns:
 - **result** (bool):  True if unpause was triggered, False otherwise.

#### Raises:
 - **RuntimeError**:  If trying to automatically resart this script
  (usually after a reset/reload), but it was manually paused,
  and so should not the auto-unpaused.



-------------------

## DoNothing
[[src](https://github.com/evennia/evennia/blob/master/evennia/scripts/scripts.py#L688)]


 *A script that does nothing. Used as default fallback.*


#### DoNothing.account
 
 *A wrapper for getting database field `db_account`.*

#### DoNothing.date_created
 
 *A wrapper for getting database field `db_date_created`.*

#### DoNothing.db
 
 *Attribute handler wrapper. Allows for the syntax*
  obj.db.attrname = value
  and
  value = obj.db.attrname
  and
  del obj.db.attrname
  and
  all_attr = obj.db.all() (unless there is an attribute
  named 'all', in which case that will be returned instead).

#### DoNothing.dbid
 
 *Caches and returns the unique id of the object.*
 *Use this instead of self.id, which is not cached.*

#### DoNothing.dbref
 
 *Returns the object's dbref on the form #NN.*

#### DoNothing.desc
 
 *A wrapper for getting database field `db_desc`.*

#### DoNothing.interval
 
 *A wrapper for getting database field `db_interval`.*

#### DoNothing.is_active
 
 *A wrapper for getting database field `db_is_active`.*

#### DoNothing.key
 


#### DoNothing.lock_storage
 
 *A wrapper for getting database field `db_lock_storage`.*

#### DoNothing.name
 


#### DoNothing.ndb
 
 *A non-attr_obj store (ndb: NonDataBase). Everything stored*
 *to this is guaranteed to be cleared when a server is shutdown.*
 *Syntax is same as for the _get_db_holder() method and*
 *property, e.g. obj.ndb.attr = value etc.*

#### DoNothing.obj
 
 *Property wrapper that homogenizes access to either the*
 *db_account or db_obj field, using the same object property*
 *name.*

#### DoNothing.object
 
 *Property wrapper that homogenizes access to either the*
 *db_account or db_obj field, using the same object property*
 *name.*

#### DoNothing.persistent
 
 *A wrapper for getting database field `db_persistent`.*

#### DoNothing.pk
 


#### DoNothing.repeats
 
 *A wrapper for getting database field `db_repeats`.*

#### DoNothing.start_delay
 
 *A wrapper for getting database field `db_start_delay`.*

#### DoNothing.typeclass_path
 
 *A wrapper for getting database field `db_typeclass_path`.*


### DoNothing.`__init__`
[[src](https://github.com/evennia/evennia/blob/master/evennia/typeclasses/models.py#L230)]

```python
__init__(self, *args, **kwargs)
```


 *The `__init__` method of typeclasses is the core operational*
 *code of the typeclass system, where it dynamically re-applies*
 *a class based on the db_typeclass_path database field rather*
 *than use the one in the model.*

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





### DoNothing.at_first_save
[[src](https://github.com/evennia/evennia/blob/master/evennia/scripts/scripts.py#L251)]

```python
at_first_save(self, **kwargs)
```


 *This is called after very first time this object is saved.*
 *Generally, you don't need to overload this, but only the hooks*
 *called by this method.*

#### Args:
  **kwargs (dict): Arbitrary, optional arguments for users
  overriding the call (unused by default).

### DoNothing.at_idmapper_flush
[[src](https://github.com/evennia/evennia/blob/master/evennia/scripts/scripts.py#L398)]

```python
at_idmapper_flush(self)
```


 *If we're flushing this object, make sure the LoopingCall is gone too*

### DoNothing.at_repeat
[[src](https://github.com/evennia/evennia/blob/master/evennia/scripts/scripts.py#L646)]

```python
at_repeat(self, **kwargs)
```


 *Called repeatedly if this Script is set to repeat regularly.*

#### Args:
  **kwargs (dict): Arbitrary, optional arguments for users
  overriding the call (unused by default).

### DoNothing.at_script_creation
[[src](https://github.com/evennia/evennia/blob/master/evennia/scripts/scripts.py#L693)]

```python
at_script_creation(self)
```


 *Setup the script*

### DoNothing.at_server_reload
[[src](https://github.com/evennia/evennia/blob/master/evennia/scripts/scripts.py#L669)]

```python
at_server_reload(self)
```


 *This hook is called whenever the server is shutting down for*
 *restart/reboot. If you want to, for example, save*
 *non-persistent properties across a restart, this is the place*
 *to do it.*

### DoNothing.at_server_shutdown
[[src](https://github.com/evennia/evennia/blob/master/evennia/scripts/scripts.py#L678)]

```python
at_server_shutdown(self)
```


 *This hook is called whenever the server is shutting down fully*
 *(i.e. not for a restart).*

### DoNothing.at_start
[[src](https://github.com/evennia/evennia/blob/master/evennia/scripts/scripts.py#L632)]

```python
at_start(self, **kwargs)
```


 *Called whenever the script is started, which for persistent*
 *scripts is at least once every server start. It will also be*
 *called when starting again after a pause (such as after a*
 *server reload)*

#### Args:
  **kwargs (dict): Arbitrary, optional arguments for users
  overriding the call (unused by default).

### DoNothing.at_stop
[[src](https://github.com/evennia/evennia/blob/master/evennia/scripts/scripts.py#L657)]

```python
at_stop(self, **kwargs)
```


 *Called whenever when it's time for this script to stop (either*
 *because is_valid returned False or it runs out of iterations)*

 *Args*
  **kwargs (dict): Arbitrary, optional arguments for users
  overriding the call (unused by default).

### DoNothing.create
[[src](https://github.com/evennia/evennia/blob/master/evennia/scripts/scripts.py#L327)]

```python
create(cls, key, **kwargs)
```


 *Provides a passthrough interface to the utils.create_script() function.*

#### Args:
 - **key** (str):  Name of the new object.

#### Returns:
 - **object** (Object):  A newly created object of the given typeclass.
 - **errors** (list):  A list of errors in string form, if any.

### DoNothing.force_repeat
[[src](https://github.com/evennia/evennia/blob/master/evennia/scripts/scripts.py#L613)]

```python
force_repeat(self)
```


 *Fire a premature triggering of the script callback. This*
 *will reset the timer and count down repeats as if the script*
 *had fired normally.*

### DoNothing.is_valid
[[src](https://github.com/evennia/evennia/blob/master/evennia/scripts/scripts.py#L623)]

```python
is_valid(self)
```


 *Is called to check if the script is valid to run at this time.*
 *Should return a boolean. The method is assumed to collect all*
 *needed information from its related self.obj.*

### DoNothing.pause
[[src](https://github.com/evennia/evennia/blob/master/evennia/scripts/scripts.py#L509)]

```python
pause(self, manual_pause=True)
```


 *This stops a running script and stores its active state.*
 *It WILL NOT call the `at_stop()` hook.*

### DoNothing.remaining_repeats
[[src](https://github.com/evennia/evennia/blob/master/evennia/scripts/scripts.py#L383)]

```python
remaining_repeats(self)
```


 *Get the number of returning repeats for limited Scripts.*

#### Returns:
 - **remaining** (int or `None`):  The number of repeats
  remaining until the Script stops. Returns `None`
  if it has unlimited repeats.

### DoNothing.reset_callcount
[[src](https://github.com/evennia/evennia/blob/master/evennia/scripts/scripts.py#L597)]

```python
reset_callcount(self, value=0)
```


 *Reset the count of the number of calls done.*

#### Args:
 - **value** (int, optional):  The repeat value to reset to. Default
  is to set it all the way back to 0.

#### Notes:
This is only useful if repeats != 0.

### DoNothing.restart
[[src](https://github.com/evennia/evennia/blob/master/evennia/scripts/scripts.py#L562)]

```python
restart(self, interval=None, repeats=None, start_delay=None)
```


 *Restarts an already existing/running Script from the*
 *beginning, optionally using different settings. This will*
 *first call the stop hooks, and then the start hooks again.*

#### Args:
 - **interval** (int, optional):  Allows for changing the interval
  of the Script. Given in seconds.  if `None`, will use the
  already stored interval.
 - **repeats** (int, optional):  The number of repeats. If unset, will
  use the previous setting.
 - **start_delay** (bool, optional):  If we should wait `interval` seconds
  before starting or not. If `None`, re-use the previous setting.

### DoNothing.start
[[src](https://github.com/evennia/evennia/blob/master/evennia/scripts/scripts.py#L419)]

```python
start(self, force_restart=False)
```


 *Called every time the script is started (for persistent*
 *scripts, this is usually once every server start)*

#### Args:
 - **force_restart** (bool, optional):  Normally an already
  started script will not be started again. if
  `force_restart=True`, the script will always restart
  the script, regardless of if it has started before.

#### Returns:
 - **result** (int):  0 or 1 depending on if the script successfully
  started or not. Used in counting.

### DoNothing.stop
[[src](https://github.com/evennia/evennia/blob/master/evennia/scripts/scripts.py#L480)]

```python
stop(self, kill=False)
```


 *Called to stop the script from running.  This also deletes the*
 *script.*

#### Args:
 - **kill** (bool, optional):  - Stop the script without
  calling any relevant script hooks.

#### Returns:
 - **result** (int):  0 if the script failed to stop, 1 otherwise.
  Used in counting.

### DoNothing.time_until_next_repeat
[[src](https://github.com/evennia/evennia/blob/master/evennia/scripts/scripts.py#L361)]

```python
time_until_next_repeat(self)
```


 *Get time until the script fires it `at_repeat` hook again.*

#### Returns:
 - **next** (int):  Time in seconds until the script runs again.
  If not a timed script, return `None`.

#### Notes:
This hook is not used in any way by the script's stepping
system; it's only here for the user to be able to check in
on their scripts and when they will next be run.

### DoNothing.unpause
[[src](https://github.com/evennia/evennia/blob/master/evennia/scripts/scripts.py#L525)]

```python
unpause(self, manual_unpause=True)
```


 *Restart a paused script. This WILL call the `at_start()` hook.*

#### Args:
 - **manual_unpause** (bool, optional):  This is False if unpause is
  called by the server reload/reset mechanism.
#### Returns:
 - **result** (bool):  True if unpause was triggered, False otherwise.

#### Raises:
 - **RuntimeError**:  If trying to automatically resart this script
  (usually after a reset/reload), but it was manually paused,
  and so should not the auto-unpaused.



-------------------

## ExtendedLoopingCall
[[src](https://github.com/evennia/evennia/blob/master/evennia/scripts/scripts.py#L32)]


 *LoopingCall that can start at a delay different*
 *than `self.interval`.*


#### ExtendedLoopingCall.deferred
 
 *DEPRECATED. L{Deferred} fired when loop stops or fails.*

 *Use the L{Deferred} returned by L{LoopingCall.start}.*


### ExtendedLoopingCall.`__init__`
[[src](https://github.com/evennia/evennia/blob/master/evennia/.vienv2.7/local/lib/python2.7/site-packages/twisted/internet/task.py#L68)]

```python
__init__(self, f, *a, **kw)
```








### ExtendedLoopingCall.force_repeat
[[src](https://github.com/evennia/evennia/blob/master/evennia/scripts/scripts.py#L113)]

```python
force_repeat(self)
```


 *Force-fire the callback*

#### Raises:
 - **AssertionError**:  When trying to force a task that is not
  running.

### ExtendedLoopingCall.next_call_time
[[src](https://github.com/evennia/evennia/blob/master/evennia/scripts/scripts.py#L129)]

```python
next_call_time(self)
```


 *Get the next call time. This also takes the eventual effect*
 *of start_delay into account.*

#### Returns:
 - **next** (int or None):  The time in seconds until the next call. This
  takes `start_delay` into account. Returns `None` if
  the task is not running.

### ExtendedLoopingCall.start
[[src](https://github.com/evennia/evennia/blob/master/evennia/scripts/scripts.py#L41)]

```python
start(self, interval, now=True, start_delay=None, count_start=0)
```


 *Start running function every interval seconds.*

 *This overloads the LoopingCall default by offering the*
 *start_delay keyword and ability to repeat.*

#### Args:
 - **interval** (int):  Repeat interval in seconds.
 - **now** (bool, optional):  Whether to start immediately or after
  `start_delay` seconds.
 - **start_delay** (int):  The number of seconds before starting.
  If None, wait interval seconds. Only valid if `now` is `False`.
  It is used as a way to start with a variable start time
  after a pause.
 - **count_start** (int):  Number of repeats to start at. The  count
  goes up every time the system repeats. This is used to
  implement something repeating `N` number of times etc.

#### Raises:
 - **AssertError**:  if trying to start a task which is already running.
 - **ValueError**:  If interval is set to an invalid value < 0.

#### Notes:
As opposed to Twisted's inbuilt count mechanism, this
system will count also if force_repeat() was called rather
than just the number of `interval` seconds since the start.
This allows us to force-step through a limited number of
steps if we want.



-------------------

## ScriptBase
[[src](https://github.com/evennia/evennia/blob/master/evennia/scripts/scripts.py#L147)]


 *Base class for scripts. Don't inherit from this, inherit from the*
 *class `DefaultScript` below instead.*


#### ScriptBase.account
 
 *A wrapper for getting database field `db_account`.*

#### ScriptBase.date_created
 
 *A wrapper for getting database field `db_date_created`.*

#### ScriptBase.db
 
 *Attribute handler wrapper. Allows for the syntax*
  obj.db.attrname = value
  and
  value = obj.db.attrname
  and
  del obj.db.attrname
  and
  all_attr = obj.db.all() (unless there is an attribute
  named 'all', in which case that will be returned instead).

#### ScriptBase.dbid
 
 *Caches and returns the unique id of the object.*
 *Use this instead of self.id, which is not cached.*

#### ScriptBase.dbref
 
 *Returns the object's dbref on the form #NN.*

#### ScriptBase.desc
 
 *A wrapper for getting database field `db_desc`.*

#### ScriptBase.interval
 
 *A wrapper for getting database field `db_interval`.*

#### ScriptBase.is_active
 
 *A wrapper for getting database field `db_is_active`.*

#### ScriptBase.key
 


#### ScriptBase.lock_storage
 
 *A wrapper for getting database field `db_lock_storage`.*

#### ScriptBase.name
 


#### ScriptBase.ndb
 
 *A non-attr_obj store (ndb: NonDataBase). Everything stored*
 *to this is guaranteed to be cleared when a server is shutdown.*
 *Syntax is same as for the _get_db_holder() method and*
 *property, e.g. obj.ndb.attr = value etc.*

#### ScriptBase.obj
 
 *Property wrapper that homogenizes access to either the*
 *db_account or db_obj field, using the same object property*
 *name.*

#### ScriptBase.object
 
 *Property wrapper that homogenizes access to either the*
 *db_account or db_obj field, using the same object property*
 *name.*

#### ScriptBase.persistent
 
 *A wrapper for getting database field `db_persistent`.*

#### ScriptBase.pk
 


#### ScriptBase.repeats
 
 *A wrapper for getting database field `db_repeats`.*

#### ScriptBase.start_delay
 
 *A wrapper for getting database field `db_start_delay`.*

#### ScriptBase.typeclass_path
 
 *A wrapper for getting database field `db_typeclass_path`.*


### ScriptBase.`__init__`
[[src](https://github.com/evennia/evennia/blob/master/evennia/typeclasses/models.py#L230)]

```python
__init__(self, *args, **kwargs)
```


 *The `__init__` method of typeclasses is the core operational*
 *code of the typeclass system, where it dynamically re-applies*
 *a class based on the db_typeclass_path database field rather*
 *than use the one in the model.*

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





### ScriptBase.at_first_save
[[src](https://github.com/evennia/evennia/blob/master/evennia/scripts/scripts.py#L251)]

```python
at_first_save(self, **kwargs)
```


 *This is called after very first time this object is saved.*
 *Generally, you don't need to overload this, but only the hooks*
 *called by this method.*

#### Args:
  **kwargs (dict): Arbitrary, optional arguments for users
  overriding the call (unused by default).

### ScriptBase.at_script_creation
[[src](https://github.com/evennia/evennia/blob/master/evennia/scripts/scripts.py#L244)]

```python
at_script_creation(self)
```


 *Should be overridden in child.*



-------------------

## Store
[[src](https://github.com/evennia/evennia/blob/master/evennia/scripts/scripts.py#L701)]


 *Simple storage script*


#### Store.account
 
 *A wrapper for getting database field `db_account`.*

#### Store.date_created
 
 *A wrapper for getting database field `db_date_created`.*

#### Store.db
 
 *Attribute handler wrapper. Allows for the syntax*
  obj.db.attrname = value
  and
  value = obj.db.attrname
  and
  del obj.db.attrname
  and
  all_attr = obj.db.all() (unless there is an attribute
  named 'all', in which case that will be returned instead).

#### Store.dbid
 
 *Caches and returns the unique id of the object.*
 *Use this instead of self.id, which is not cached.*

#### Store.dbref
 
 *Returns the object's dbref on the form #NN.*

#### Store.desc
 
 *A wrapper for getting database field `db_desc`.*

#### Store.interval
 
 *A wrapper for getting database field `db_interval`.*

#### Store.is_active
 
 *A wrapper for getting database field `db_is_active`.*

#### Store.key
 


#### Store.lock_storage
 
 *A wrapper for getting database field `db_lock_storage`.*

#### Store.name
 


#### Store.ndb
 
 *A non-attr_obj store (ndb: NonDataBase). Everything stored*
 *to this is guaranteed to be cleared when a server is shutdown.*
 *Syntax is same as for the _get_db_holder() method and*
 *property, e.g. obj.ndb.attr = value etc.*

#### Store.obj
 
 *Property wrapper that homogenizes access to either the*
 *db_account or db_obj field, using the same object property*
 *name.*

#### Store.object
 
 *Property wrapper that homogenizes access to either the*
 *db_account or db_obj field, using the same object property*
 *name.*

#### Store.persistent
 
 *A wrapper for getting database field `db_persistent`.*

#### Store.pk
 


#### Store.repeats
 
 *A wrapper for getting database field `db_repeats`.*

#### Store.start_delay
 
 *A wrapper for getting database field `db_start_delay`.*

#### Store.typeclass_path
 
 *A wrapper for getting database field `db_typeclass_path`.*


### Store.`__init__`
[[src](https://github.com/evennia/evennia/blob/master/evennia/typeclasses/models.py#L230)]

```python
__init__(self, *args, **kwargs)
```


 *The `__init__` method of typeclasses is the core operational*
 *code of the typeclass system, where it dynamically re-applies*
 *a class based on the db_typeclass_path database field rather*
 *than use the one in the model.*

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





### Store.at_first_save
[[src](https://github.com/evennia/evennia/blob/master/evennia/scripts/scripts.py#L251)]

```python
at_first_save(self, **kwargs)
```


 *This is called after very first time this object is saved.*
 *Generally, you don't need to overload this, but only the hooks*
 *called by this method.*

#### Args:
  **kwargs (dict): Arbitrary, optional arguments for users
  overriding the call (unused by default).

### Store.at_idmapper_flush
[[src](https://github.com/evennia/evennia/blob/master/evennia/scripts/scripts.py#L398)]

```python
at_idmapper_flush(self)
```


 *If we're flushing this object, make sure the LoopingCall is gone too*

### Store.at_repeat
[[src](https://github.com/evennia/evennia/blob/master/evennia/scripts/scripts.py#L646)]

```python
at_repeat(self, **kwargs)
```


 *Called repeatedly if this Script is set to repeat regularly.*

#### Args:
  **kwargs (dict): Arbitrary, optional arguments for users
  overriding the call (unused by default).

### Store.at_script_creation
[[src](https://github.com/evennia/evennia/blob/master/evennia/scripts/scripts.py#L706)]

```python
at_script_creation(self)
```


 *Setup the script*

### Store.at_server_reload
[[src](https://github.com/evennia/evennia/blob/master/evennia/scripts/scripts.py#L669)]

```python
at_server_reload(self)
```


 *This hook is called whenever the server is shutting down for*
 *restart/reboot. If you want to, for example, save*
 *non-persistent properties across a restart, this is the place*
 *to do it.*

### Store.at_server_shutdown
[[src](https://github.com/evennia/evennia/blob/master/evennia/scripts/scripts.py#L678)]

```python
at_server_shutdown(self)
```


 *This hook is called whenever the server is shutting down fully*
 *(i.e. not for a restart).*

### Store.at_start
[[src](https://github.com/evennia/evennia/blob/master/evennia/scripts/scripts.py#L632)]

```python
at_start(self, **kwargs)
```


 *Called whenever the script is started, which for persistent*
 *scripts is at least once every server start. It will also be*
 *called when starting again after a pause (such as after a*
 *server reload)*

#### Args:
  **kwargs (dict): Arbitrary, optional arguments for users
  overriding the call (unused by default).

### Store.at_stop
[[src](https://github.com/evennia/evennia/blob/master/evennia/scripts/scripts.py#L657)]

```python
at_stop(self, **kwargs)
```


 *Called whenever when it's time for this script to stop (either*
 *because is_valid returned False or it runs out of iterations)*

 *Args*
  **kwargs (dict): Arbitrary, optional arguments for users
  overriding the call (unused by default).

### Store.create
[[src](https://github.com/evennia/evennia/blob/master/evennia/scripts/scripts.py#L327)]

```python
create(cls, key, **kwargs)
```


 *Provides a passthrough interface to the utils.create_script() function.*

#### Args:
 - **key** (str):  Name of the new object.

#### Returns:
 - **object** (Object):  A newly created object of the given typeclass.
 - **errors** (list):  A list of errors in string form, if any.

### Store.force_repeat
[[src](https://github.com/evennia/evennia/blob/master/evennia/scripts/scripts.py#L613)]

```python
force_repeat(self)
```


 *Fire a premature triggering of the script callback. This*
 *will reset the timer and count down repeats as if the script*
 *had fired normally.*

### Store.is_valid
[[src](https://github.com/evennia/evennia/blob/master/evennia/scripts/scripts.py#L623)]

```python
is_valid(self)
```


 *Is called to check if the script is valid to run at this time.*
 *Should return a boolean. The method is assumed to collect all*
 *needed information from its related self.obj.*

### Store.pause
[[src](https://github.com/evennia/evennia/blob/master/evennia/scripts/scripts.py#L509)]

```python
pause(self, manual_pause=True)
```


 *This stops a running script and stores its active state.*
 *It WILL NOT call the `at_stop()` hook.*

### Store.remaining_repeats
[[src](https://github.com/evennia/evennia/blob/master/evennia/scripts/scripts.py#L383)]

```python
remaining_repeats(self)
```


 *Get the number of returning repeats for limited Scripts.*

#### Returns:
 - **remaining** (int or `None`):  The number of repeats
  remaining until the Script stops. Returns `None`
  if it has unlimited repeats.

### Store.reset_callcount
[[src](https://github.com/evennia/evennia/blob/master/evennia/scripts/scripts.py#L597)]

```python
reset_callcount(self, value=0)
```


 *Reset the count of the number of calls done.*

#### Args:
 - **value** (int, optional):  The repeat value to reset to. Default
  is to set it all the way back to 0.

#### Notes:
This is only useful if repeats != 0.

### Store.restart
[[src](https://github.com/evennia/evennia/blob/master/evennia/scripts/scripts.py#L562)]

```python
restart(self, interval=None, repeats=None, start_delay=None)
```


 *Restarts an already existing/running Script from the*
 *beginning, optionally using different settings. This will*
 *first call the stop hooks, and then the start hooks again.*

#### Args:
 - **interval** (int, optional):  Allows for changing the interval
  of the Script. Given in seconds.  if `None`, will use the
  already stored interval.
 - **repeats** (int, optional):  The number of repeats. If unset, will
  use the previous setting.
 - **start_delay** (bool, optional):  If we should wait `interval` seconds
  before starting or not. If `None`, re-use the previous setting.

### Store.start
[[src](https://github.com/evennia/evennia/blob/master/evennia/scripts/scripts.py#L419)]

```python
start(self, force_restart=False)
```


 *Called every time the script is started (for persistent*
 *scripts, this is usually once every server start)*

#### Args:
 - **force_restart** (bool, optional):  Normally an already
  started script will not be started again. if
  `force_restart=True`, the script will always restart
  the script, regardless of if it has started before.

#### Returns:
 - **result** (int):  0 or 1 depending on if the script successfully
  started or not. Used in counting.

### Store.stop
[[src](https://github.com/evennia/evennia/blob/master/evennia/scripts/scripts.py#L480)]

```python
stop(self, kill=False)
```


 *Called to stop the script from running.  This also deletes the*
 *script.*

#### Args:
 - **kill** (bool, optional):  - Stop the script without
  calling any relevant script hooks.

#### Returns:
 - **result** (int):  0 if the script failed to stop, 1 otherwise.
  Used in counting.

### Store.time_until_next_repeat
[[src](https://github.com/evennia/evennia/blob/master/evennia/scripts/scripts.py#L361)]

```python
time_until_next_repeat(self)
```


 *Get time until the script fires it `at_repeat` hook again.*

#### Returns:
 - **next** (int):  Time in seconds until the script runs again.
  If not a timed script, return `None`.

#### Notes:
This hook is not used in any way by the script's stepping
system; it's only here for the user to be able to check in
on their scripts and when they will next be run.

### Store.unpause
[[src](https://github.com/evennia/evennia/blob/master/evennia/scripts/scripts.py#L525)]

```python
unpause(self, manual_unpause=True)
```


 *Restart a paused script. This WILL call the `at_start()` hook.*

#### Args:
 - **manual_unpause** (bool, optional):  This is False if unpause is
  called by the server reload/reset mechanism.
#### Returns:
 - **result** (bool):  True if unpause was triggered, False otherwise.

#### Raises:
 - **RuntimeError**:  If trying to automatically resart this script
  (usually after a reset/reload), but it was manually paused,
  and so should not the auto-unpaused.





