
**Source:** [evennia/scripts/scripts.py#L0](https://github.com/evennia/evennia/blob/master/evennia/scripts/scripts.py#L0) | **[^up](evennia.scripts)**

-------------------

This module contains the base DefaultScript class that all
scripts are inheriting from.

It also defines a few common scripts.

-------------------

**Module global variables**

*No variables found.*

-------------------

**Module functions**

*No functions in this module.*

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
- Deferred

-------------------

*No functions found.*

-------------------

## DefaultScript
[[src](https://github.com/evennia/evennia/blob/master/evennia/scripts/scripts.py#L349)]


 > This is the base TypeClass for all Scripts. Scripts describe
 > events, timers and states in game, they can have a time component
 > or describe a state that changes under certain conditions.

 > Script API:

 > * Available properties (only available on initiated Typeclass objects)

key (string) - name of object
name (string)- same as key
aliases (list of strings) - aliases to the object. Will be saved to
database as AliasDB entries but returned as strings.
dbref (int, read-only) - unique #id-number. Also "id" can be used.
date_created (string) - time stamp of object creation
permissions (list of strings) - list of permission strings

desc (string)      - optional description of script, shown in listings
obj (Object)       - optional object that this script is connected to
  and acts on (set automatically
  by `obj.scripts.add()`)
interval (int)     - how often script should run, in seconds.
  <=0 turns off ticker
start_delay (bool) - if the script should start repeating right
  away or wait self.interval seconds
repeats (int)      - how many times the script should repeat before
  stopping. <=0 means infinite repeats
persistent (bool)  - if script should survive a server shutdown or not
is_active (bool)   - if script is currently running

 > * Handlers

locks - lock-handler: use locks.add() to add new lock strings
db - attribute-handler: store/retrieve database attributes on this
  self.db.myattr=val, val=self.db.myattr
ndb - non-persistent attribute handler: same as db but does not
  create a database entry when storing data

 > * Helper methods

start() - start script (this usually happens automatically at creation
  and obj.script.add() etc)
stop()  - stop script, and delete it
pause() - put the script on hold, until unpause() is called. If script
  is persistent, the pause state will survive a shutdown.
unpause() - restart a previously paused script. The script will
  continue as if it was never paused.
force_repeat() - force-step the script, regardless of how much remains
  until next step. This counts like a normal firing in all ways.
time_until_next_repeat() - if a timed script (interval>0), returns
  time until next tick
remaining_repeats() - number of repeats remaining, if limited

 > * Hook methods

at_script_creation() - called only once, when an object of this
  class is first created.
is_valid() - is called to check if the script is valid to be running
  at the current time. If is_valid() returns False, the
  running script is stopped and removed from the game. You
  can use this to check state changes (i.e. an script
  tracking some combat stats at regular intervals is only
  valid to run while there is actual combat going on).
  at_start() - Called every time the script is started, which for
  persistent scripts is at least once every server start.
  Note that this is unaffected by self.delay_start, which
  only delays the first call to at_repeat(). It will also
  be called after a pause, to allow for setting up the script.
  at_repeat() - Called every self.interval seconds. It will be called
  immediately upon launch unless self.delay_start is True,
  which will delay the first call of this method by
  self.interval seconds. If self.interval<=0, this method
  will never be called.
  at_stop() - Called as the script object is stopped and is about to
  be removed from the game, e.g. because is_valid()
  returned False or self.stop() was called manually.
  at_server_reload() - Called when server reloads. Can be used to save
  temporary variables you want should survive a reload.
  at_server_shutdown() - called at a full server shutdown.


#### DefaultScript.date_created
 
 > A wrapper for getting database field `db_date_created`.

#### DefaultScript.db
 
 > Attribute handler wrapper. Allows for the syntax
  obj.db.attrname = value
  and
  value = obj.db.attrname
  and
  del obj.db.attrname
  and
  all_attr = obj.db.all() (unless there is an attribute
  named 'all', in which case that will be returned instead).

#### DefaultScript.dbid
 
 > Caches and returns the unique id of the object.
 > Use this instead of self.id, which is not cached.

#### DefaultScript.dbref
 
 > Returns the object's dbref on the form #NN.

#### DefaultScript.desc
 
 > A wrapper for getting database field `db_desc`.

#### DefaultScript.interval
 
 > A wrapper for getting database field `db_interval`.

#### DefaultScript.is_active
 
 > A wrapper for getting database field `db_is_active`.

#### DefaultScript.key
 
 > A wrapper for getting database field `db_key`.

#### DefaultScript.lock_storage
 
 > A wrapper for getting database field `db_lock_storage`.

#### DefaultScript.name
 


#### DefaultScript.ndb
 
 > A non-attr_obj store (ndb: NonDataBase). Everything stored
 > to this is guaranteed to be cleared when a server is shutdown.
 > Syntax is same as for the _get_db_holder() method and
 > property, e.g. obj.ndb.attr = value etc.

#### DefaultScript.obj
 
 > property wrapper that homogenizes access to either
 > the db_player or db_obj field, using the same obj
 > property name

#### DefaultScript.object
 
 > property wrapper that homogenizes access to either
 > the db_player or db_obj field, using the same obj
 > property name

#### DefaultScript.persistent
 
 > A wrapper for getting database field `db_persistent`.

#### DefaultScript.pk
 


#### DefaultScript.player
 
 > A wrapper for getting database field `db_player`.

#### DefaultScript.repeats
 
 > A wrapper for getting database field `db_repeats`.

#### DefaultScript.start_delay
 
 > A wrapper for getting database field `db_start_delay`.

#### DefaultScript.typeclass_path
 
 > A wrapper for getting database field `db_typeclass_path`.


### DefaultScript.`__init__`
[[src](https://github.com/evennia/evennia/blob/master/evennia/typeclasses/models.py#L173)]

```python
__init__(self, *args, **kwargs)
```


 > This is the main function of the typeclass system -
 > to dynamically re-apply a class based on the
 > db_typeclass_path rather than use the one in the model.





### DefaultScript.at_first_save
[[src](https://github.com/evennia/evennia/blob/master/evennia/scripts/scripts.py#L431)]

```python
at_first_save(self)
```


 > This is called after very first time this object is saved.
 > Generally, you don't need to overload this, but only the hooks
 > called by this method.

### DefaultScript.at_init
[[src](https://github.com/evennia/evennia/blob/master/evennia/scripts/scripts.py#L341)]

```python
at_init(self)
```


 > called when typeclass re-caches. Usually not used for scripts.

### DefaultScript.at_repeat
[[src](https://github.com/evennia/evennia/blob/master/evennia/scripts/scripts.py#L497)]

```python
at_repeat(self)
```


 > Called repeatedly if this Script is set to repeat
 > regularly.

### DefaultScript.at_script_creation
[[src](https://github.com/evennia/evennia/blob/master/evennia/scripts/scripts.py#L475)]

```python
at_script_creation(self)
```


 > Only called once, by the create function.

### DefaultScript.at_server_reload
[[src](https://github.com/evennia/evennia/blob/master/evennia/scripts/scripts.py#L511)]

```python
at_server_reload(self)
```


 > This hook is called whenever the server is shutting down for
 > restart/reboot. If you want to, for example, save non-persistent
 > properties across a restart, this is the place to do it.

### DefaultScript.at_server_shutdown
[[src](https://github.com/evennia/evennia/blob/master/evennia/scripts/scripts.py#L519)]

```python
at_server_shutdown(self)
```


 > This hook is called whenever the server is shutting down fully
 > (i.e. not for a restart).

### DefaultScript.at_start
[[src](https://github.com/evennia/evennia/blob/master/evennia/scripts/scripts.py#L489)]

```python
at_start(self)
```


 > Called whenever the script is started, which for persistent
 > scripts is at least once every server start. It will also be called
 > when starting again after a pause (such as after a server reload)

### DefaultScript.at_stop
[[src](https://github.com/evennia/evennia/blob/master/evennia/scripts/scripts.py#L504)]

```python
at_stop(self)
```


 > Called whenever when it's time for this script to stop
 > (either because is_valid returned False or it runs out of iterations)

### DefaultScript.force_repeat
[[src](https://github.com/evennia/evennia/blob/master/evennia/scripts/scripts.py#L310)]

```python
force_repeat(self)
```


 > Fire a premature triggering of the script callback. This
 > will reset the timer and count down repeats as if the script
 > had fired normally.

### DefaultScript.is_valid
[[src](https://github.com/evennia/evennia/blob/master/evennia/scripts/scripts.py#L481)]

```python
is_valid(self)
```


 > Is called to check if the script is valid to run at this time.
 > Should return a boolean. The method is assumed to collect all needed
 > information from its related self.obj.

### DefaultScript.pause
[[src](https://github.com/evennia/evennia/blob/master/evennia/scripts/scripts.py#L279)]

```python
pause(self)
```


 > This stops a running script and stores its active state.
 > It WILL NOT call the `at_stop()` hook.

### DefaultScript.remaining_repeats
[[src](https://github.com/evennia/evennia/blob/master/evennia/scripts/scripts.py#L208)]

```python
remaining_repeats(self)
```


 > Get the number of returning repeats. Returns `None` if unlimited repeats.

### DefaultScript.start
[[src](https://github.com/evennia/evennia/blob/master/evennia/scripts/scripts.py#L214)]

```python
start(self, force_restart=False)
```


 > Called every time the script is started (for
 > persistent scripts, this is usually once every server start)

 > force_restart - if True, will always restart the script, regardless
  of if it has started before.

 > returns 0 or 1 to indicated the script has been started or not.
  Used in counting.

### DefaultScript.stop
[[src](https://github.com/evennia/evennia/blob/master/evennia/scripts/scripts.py#L256)]

```python
stop(self, kill=False)
```


 > Called to stop the script from running.
 > This also deletes the script.

 > kill - don't call finishing hooks.

### DefaultScript.time_until_next_repeat
[[src](https://github.com/evennia/evennia/blob/master/evennia/scripts/scripts.py#L192)]

```python
time_until_next_repeat(self)
```


 > Returns the time in seconds until the script will be
 > run again. If this is not a stepping script, returns `None`.
 > This is not used in any way by the script's stepping
 > system; it's only here for the user to be able to
 > check in on their scripts and when they will next be run.

### DefaultScript.unpause
[[src](https://github.com/evennia/evennia/blob/master/evennia/scripts/scripts.py#L294)]

```python
unpause(self)
```


 > Restart a paused script. This WILL call the `at_start()` hook.



-------------------

## DoNothing
[[src](https://github.com/evennia/evennia/blob/master/evennia/scripts/scripts.py#L529)]


 > An script that does nothing. Used as default fallback.


#### DoNothing.date_created
 
 > A wrapper for getting database field `db_date_created`.

#### DoNothing.db
 
 > Attribute handler wrapper. Allows for the syntax
  obj.db.attrname = value
  and
  value = obj.db.attrname
  and
  del obj.db.attrname
  and
  all_attr = obj.db.all() (unless there is an attribute
  named 'all', in which case that will be returned instead).

#### DoNothing.dbid
 
 > Caches and returns the unique id of the object.
 > Use this instead of self.id, which is not cached.

#### DoNothing.dbref
 
 > Returns the object's dbref on the form #NN.

#### DoNothing.desc
 
 > A wrapper for getting database field `db_desc`.

#### DoNothing.interval
 
 > A wrapper for getting database field `db_interval`.

#### DoNothing.is_active
 
 > A wrapper for getting database field `db_is_active`.

#### DoNothing.key
 
 > A wrapper for getting database field `db_key`.

#### DoNothing.lock_storage
 
 > A wrapper for getting database field `db_lock_storage`.

#### DoNothing.name
 


#### DoNothing.ndb
 
 > A non-attr_obj store (ndb: NonDataBase). Everything stored
 > to this is guaranteed to be cleared when a server is shutdown.
 > Syntax is same as for the _get_db_holder() method and
 > property, e.g. obj.ndb.attr = value etc.

#### DoNothing.obj
 
 > property wrapper that homogenizes access to either
 > the db_player or db_obj field, using the same obj
 > property name

#### DoNothing.object
 
 > property wrapper that homogenizes access to either
 > the db_player or db_obj field, using the same obj
 > property name

#### DoNothing.persistent
 
 > A wrapper for getting database field `db_persistent`.

#### DoNothing.pk
 


#### DoNothing.player
 
 > A wrapper for getting database field `db_player`.

#### DoNothing.repeats
 
 > A wrapper for getting database field `db_repeats`.

#### DoNothing.start_delay
 
 > A wrapper for getting database field `db_start_delay`.

#### DoNothing.typeclass_path
 
 > A wrapper for getting database field `db_typeclass_path`.


### DoNothing.`__init__`
[[src](https://github.com/evennia/evennia/blob/master/evennia/typeclasses/models.py#L173)]

```python
__init__(self, *args, **kwargs)
```


 > This is the main function of the typeclass system -
 > to dynamically re-apply a class based on the
 > db_typeclass_path rather than use the one in the model.





### DoNothing.at_first_save
[[src](https://github.com/evennia/evennia/blob/master/evennia/scripts/scripts.py#L431)]

```python
at_first_save(self)
```


 > This is called after very first time this object is saved.
 > Generally, you don't need to overload this, but only the hooks
 > called by this method.

### DoNothing.at_init
[[src](https://github.com/evennia/evennia/blob/master/evennia/scripts/scripts.py#L341)]

```python
at_init(self)
```


 > called when typeclass re-caches. Usually not used for scripts.

### DoNothing.at_repeat
[[src](https://github.com/evennia/evennia/blob/master/evennia/scripts/scripts.py#L497)]

```python
at_repeat(self)
```


 > Called repeatedly if this Script is set to repeat
 > regularly.

### DoNothing.at_script_creation
[[src](https://github.com/evennia/evennia/blob/master/evennia/scripts/scripts.py#L531)]

```python
at_script_creation(self)
```


 > Setup the script

### DoNothing.at_server_reload
[[src](https://github.com/evennia/evennia/blob/master/evennia/scripts/scripts.py#L511)]

```python
at_server_reload(self)
```


 > This hook is called whenever the server is shutting down for
 > restart/reboot. If you want to, for example, save non-persistent
 > properties across a restart, this is the place to do it.

### DoNothing.at_server_shutdown
[[src](https://github.com/evennia/evennia/blob/master/evennia/scripts/scripts.py#L519)]

```python
at_server_shutdown(self)
```


 > This hook is called whenever the server is shutting down fully
 > (i.e. not for a restart).

### DoNothing.at_start
[[src](https://github.com/evennia/evennia/blob/master/evennia/scripts/scripts.py#L489)]

```python
at_start(self)
```


 > Called whenever the script is started, which for persistent
 > scripts is at least once every server start. It will also be called
 > when starting again after a pause (such as after a server reload)

### DoNothing.at_stop
[[src](https://github.com/evennia/evennia/blob/master/evennia/scripts/scripts.py#L504)]

```python
at_stop(self)
```


 > Called whenever when it's time for this script to stop
 > (either because is_valid returned False or it runs out of iterations)

### DoNothing.force_repeat
[[src](https://github.com/evennia/evennia/blob/master/evennia/scripts/scripts.py#L310)]

```python
force_repeat(self)
```


 > Fire a premature triggering of the script callback. This
 > will reset the timer and count down repeats as if the script
 > had fired normally.

### DoNothing.is_valid
[[src](https://github.com/evennia/evennia/blob/master/evennia/scripts/scripts.py#L481)]

```python
is_valid(self)
```


 > Is called to check if the script is valid to run at this time.
 > Should return a boolean. The method is assumed to collect all needed
 > information from its related self.obj.

### DoNothing.pause
[[src](https://github.com/evennia/evennia/blob/master/evennia/scripts/scripts.py#L279)]

```python
pause(self)
```


 > This stops a running script and stores its active state.
 > It WILL NOT call the `at_stop()` hook.

### DoNothing.remaining_repeats
[[src](https://github.com/evennia/evennia/blob/master/evennia/scripts/scripts.py#L208)]

```python
remaining_repeats(self)
```


 > Get the number of returning repeats. Returns `None` if unlimited repeats.

### DoNothing.start
[[src](https://github.com/evennia/evennia/blob/master/evennia/scripts/scripts.py#L214)]

```python
start(self, force_restart=False)
```


 > Called every time the script is started (for
 > persistent scripts, this is usually once every server start)

 > force_restart - if True, will always restart the script, regardless
  of if it has started before.

 > returns 0 or 1 to indicated the script has been started or not.
  Used in counting.

### DoNothing.stop
[[src](https://github.com/evennia/evennia/blob/master/evennia/scripts/scripts.py#L256)]

```python
stop(self, kill=False)
```


 > Called to stop the script from running.
 > This also deletes the script.

 > kill - don't call finishing hooks.

### DoNothing.time_until_next_repeat
[[src](https://github.com/evennia/evennia/blob/master/evennia/scripts/scripts.py#L192)]

```python
time_until_next_repeat(self)
```


 > Returns the time in seconds until the script will be
 > run again. If this is not a stepping script, returns `None`.
 > This is not used in any way by the script's stepping
 > system; it's only here for the user to be able to
 > check in on their scripts and when they will next be run.

### DoNothing.unpause
[[src](https://github.com/evennia/evennia/blob/master/evennia/scripts/scripts.py#L294)]

```python
unpause(self)
```


 > Restart a paused script. This WILL call the `at_start()` hook.



-------------------

## ExtendedLoopingCall
[[src](https://github.com/evennia/evennia/blob/master/evennia/scripts/scripts.py#L22)]


 > LoopingCall that can start at a delay different
 > than `self.interval`.







### ExtendedLoopingCall.force_repeat
[[src](https://github.com/evennia/evennia/blob/master/evennia/scripts/scripts.py#L88)]

```python
force_repeat(self)
```


 > Force-fire the callback

### ExtendedLoopingCall.next_call_time
[[src](https://github.com/evennia/evennia/blob/master/evennia/scripts/scripts.py#L97)]

```python
next_call_time(self)
```


 > Return the time in seconds until the next call. This takes
 > `start_delay` into account.

### ExtendedLoopingCall.start
[[src](https://github.com/evennia/evennia/blob/master/evennia/scripts/scripts.py#L30)]

```python
start(self, interval, now=True, start_delay=None, count_start=0)
```


 > Start running function every interval seconds.

 > This overloads the LoopingCall default by offering
 > the start_delay keyword and ability to repeat.

 > start_delay: The number of seconds before starting.
  If None, wait interval seconds. Only
  valid is now is False.
 > repeat_start: the task will track how many times it has run.
  this will change where it starts counting from.
  Note that as opposed to Twisted's inbuild
  counter, this will count also if force_repeat()
  was called (so it will not just count the number
  of interval seconds since start).



-------------------

## ScriptBase
[[src](https://github.com/evennia/evennia/blob/master/evennia/scripts/scripts.py#L110)]


 > Base class for scripts. Don't inherit from this, inherit
 > from the class `DefaultScript` below instead.


#### ScriptBase.date_created
 
 > A wrapper for getting database field `db_date_created`.

#### ScriptBase.db
 
 > Attribute handler wrapper. Allows for the syntax
  obj.db.attrname = value
  and
  value = obj.db.attrname
  and
  del obj.db.attrname
  and
  all_attr = obj.db.all() (unless there is an attribute
  named 'all', in which case that will be returned instead).

#### ScriptBase.dbid
 
 > Caches and returns the unique id of the object.
 > Use this instead of self.id, which is not cached.

#### ScriptBase.dbref
 
 > Returns the object's dbref on the form #NN.

#### ScriptBase.desc
 
 > A wrapper for getting database field `db_desc`.

#### ScriptBase.interval
 
 > A wrapper for getting database field `db_interval`.

#### ScriptBase.is_active
 
 > A wrapper for getting database field `db_is_active`.

#### ScriptBase.key
 
 > A wrapper for getting database field `db_key`.

#### ScriptBase.lock_storage
 
 > A wrapper for getting database field `db_lock_storage`.

#### ScriptBase.name
 


#### ScriptBase.ndb
 
 > A non-attr_obj store (ndb: NonDataBase). Everything stored
 > to this is guaranteed to be cleared when a server is shutdown.
 > Syntax is same as for the _get_db_holder() method and
 > property, e.g. obj.ndb.attr = value etc.

#### ScriptBase.obj
 
 > property wrapper that homogenizes access to either
 > the db_player or db_obj field, using the same obj
 > property name

#### ScriptBase.object
 
 > property wrapper that homogenizes access to either
 > the db_player or db_obj field, using the same obj
 > property name

#### ScriptBase.persistent
 
 > A wrapper for getting database field `db_persistent`.

#### ScriptBase.pk
 


#### ScriptBase.player
 
 > A wrapper for getting database field `db_player`.

#### ScriptBase.repeats
 
 > A wrapper for getting database field `db_repeats`.

#### ScriptBase.start_delay
 
 > A wrapper for getting database field `db_start_delay`.

#### ScriptBase.typeclass_path
 
 > A wrapper for getting database field `db_typeclass_path`.


### ScriptBase.`__init__`
[[src](https://github.com/evennia/evennia/blob/master/evennia/typeclasses/models.py#L173)]

```python
__init__(self, *args, **kwargs)
```


 > This is the main function of the typeclass system -
 > to dynamically re-apply a class based on the
 > db_typeclass_path rather than use the one in the model.





### ScriptBase.at_init
[[src](https://github.com/evennia/evennia/blob/master/evennia/scripts/scripts.py#L341)]

```python
at_init(self)
```


 > called when typeclass re-caches. Usually not used for scripts.

### ScriptBase.at_repeat
[[src](https://github.com/evennia/evennia/blob/master/evennia/scripts/scripts.py#L337)]

```python
at_repeat(self)
```


 > placeholder

### ScriptBase.at_script_creation
[[src](https://github.com/evennia/evennia/blob/master/evennia/scripts/scripts.py#L321)]

```python
at_script_creation(self)
```


 > placeholder

### ScriptBase.at_start
[[src](https://github.com/evennia/evennia/blob/master/evennia/scripts/scripts.py#L329)]

```python
at_start(self)
```


 > placeholder.

### ScriptBase.at_stop
[[src](https://github.com/evennia/evennia/blob/master/evennia/scripts/scripts.py#L333)]

```python
at_stop(self)
```


 > placeholder

### ScriptBase.force_repeat
[[src](https://github.com/evennia/evennia/blob/master/evennia/scripts/scripts.py#L310)]

```python
force_repeat(self)
```


 > Fire a premature triggering of the script callback. This
 > will reset the timer and count down repeats as if the script
 > had fired normally.

### ScriptBase.is_valid
[[src](https://github.com/evennia/evennia/blob/master/evennia/scripts/scripts.py#L325)]

```python
is_valid(self)
```


 > placeholder

### ScriptBase.pause
[[src](https://github.com/evennia/evennia/blob/master/evennia/scripts/scripts.py#L279)]

```python
pause(self)
```


 > This stops a running script and stores its active state.
 > It WILL NOT call the `at_stop()` hook.

### ScriptBase.remaining_repeats
[[src](https://github.com/evennia/evennia/blob/master/evennia/scripts/scripts.py#L208)]

```python
remaining_repeats(self)
```


 > Get the number of returning repeats. Returns `None` if unlimited repeats.

### ScriptBase.start
[[src](https://github.com/evennia/evennia/blob/master/evennia/scripts/scripts.py#L214)]

```python
start(self, force_restart=False)
```


 > Called every time the script is started (for
 > persistent scripts, this is usually once every server start)

 > force_restart - if True, will always restart the script, regardless
  of if it has started before.

 > returns 0 or 1 to indicated the script has been started or not.
  Used in counting.

### ScriptBase.stop
[[src](https://github.com/evennia/evennia/blob/master/evennia/scripts/scripts.py#L256)]

```python
stop(self, kill=False)
```


 > Called to stop the script from running.
 > This also deletes the script.

 > kill - don't call finishing hooks.

### ScriptBase.time_until_next_repeat
[[src](https://github.com/evennia/evennia/blob/master/evennia/scripts/scripts.py#L192)]

```python
time_until_next_repeat(self)
```


 > Returns the time in seconds until the script will be
 > run again. If this is not a stepping script, returns `None`.
 > This is not used in any way by the script's stepping
 > system; it's only here for the user to be able to
 > check in on their scripts and when they will next be run.

### ScriptBase.unpause
[[src](https://github.com/evennia/evennia/blob/master/evennia/scripts/scripts.py#L294)]

```python
unpause(self)
```


 > Restart a paused script. This WILL call the `at_start()` hook.



-------------------

## Store
[[src](https://github.com/evennia/evennia/blob/master/evennia/scripts/scripts.py#L537)]


 > Simple storage script


#### Store.date_created
 
 > A wrapper for getting database field `db_date_created`.

#### Store.db
 
 > Attribute handler wrapper. Allows for the syntax
  obj.db.attrname = value
  and
  value = obj.db.attrname
  and
  del obj.db.attrname
  and
  all_attr = obj.db.all() (unless there is an attribute
  named 'all', in which case that will be returned instead).

#### Store.dbid
 
 > Caches and returns the unique id of the object.
 > Use this instead of self.id, which is not cached.

#### Store.dbref
 
 > Returns the object's dbref on the form #NN.

#### Store.desc
 
 > A wrapper for getting database field `db_desc`.

#### Store.interval
 
 > A wrapper for getting database field `db_interval`.

#### Store.is_active
 
 > A wrapper for getting database field `db_is_active`.

#### Store.key
 
 > A wrapper for getting database field `db_key`.

#### Store.lock_storage
 
 > A wrapper for getting database field `db_lock_storage`.

#### Store.name
 


#### Store.ndb
 
 > A non-attr_obj store (ndb: NonDataBase). Everything stored
 > to this is guaranteed to be cleared when a server is shutdown.
 > Syntax is same as for the _get_db_holder() method and
 > property, e.g. obj.ndb.attr = value etc.

#### Store.obj
 
 > property wrapper that homogenizes access to either
 > the db_player or db_obj field, using the same obj
 > property name

#### Store.object
 
 > property wrapper that homogenizes access to either
 > the db_player or db_obj field, using the same obj
 > property name

#### Store.persistent
 
 > A wrapper for getting database field `db_persistent`.

#### Store.pk
 


#### Store.player
 
 > A wrapper for getting database field `db_player`.

#### Store.repeats
 
 > A wrapper for getting database field `db_repeats`.

#### Store.start_delay
 
 > A wrapper for getting database field `db_start_delay`.

#### Store.typeclass_path
 
 > A wrapper for getting database field `db_typeclass_path`.


### Store.`__init__`
[[src](https://github.com/evennia/evennia/blob/master/evennia/typeclasses/models.py#L173)]

```python
__init__(self, *args, **kwargs)
```


 > This is the main function of the typeclass system -
 > to dynamically re-apply a class based on the
 > db_typeclass_path rather than use the one in the model.





### Store.at_first_save
[[src](https://github.com/evennia/evennia/blob/master/evennia/scripts/scripts.py#L431)]

```python
at_first_save(self)
```


 > This is called after very first time this object is saved.
 > Generally, you don't need to overload this, but only the hooks
 > called by this method.

### Store.at_init
[[src](https://github.com/evennia/evennia/blob/master/evennia/scripts/scripts.py#L341)]

```python
at_init(self)
```


 > called when typeclass re-caches. Usually not used for scripts.

### Store.at_repeat
[[src](https://github.com/evennia/evennia/blob/master/evennia/scripts/scripts.py#L497)]

```python
at_repeat(self)
```


 > Called repeatedly if this Script is set to repeat
 > regularly.

### Store.at_script_creation
[[src](https://github.com/evennia/evennia/blob/master/evennia/scripts/scripts.py#L539)]

```python
at_script_creation(self)
```


 > Setup the script

### Store.at_server_reload
[[src](https://github.com/evennia/evennia/blob/master/evennia/scripts/scripts.py#L511)]

```python
at_server_reload(self)
```


 > This hook is called whenever the server is shutting down for
 > restart/reboot. If you want to, for example, save non-persistent
 > properties across a restart, this is the place to do it.

### Store.at_server_shutdown
[[src](https://github.com/evennia/evennia/blob/master/evennia/scripts/scripts.py#L519)]

```python
at_server_shutdown(self)
```


 > This hook is called whenever the server is shutting down fully
 > (i.e. not for a restart).

### Store.at_start
[[src](https://github.com/evennia/evennia/blob/master/evennia/scripts/scripts.py#L489)]

```python
at_start(self)
```


 > Called whenever the script is started, which for persistent
 > scripts is at least once every server start. It will also be called
 > when starting again after a pause (such as after a server reload)

### Store.at_stop
[[src](https://github.com/evennia/evennia/blob/master/evennia/scripts/scripts.py#L504)]

```python
at_stop(self)
```


 > Called whenever when it's time for this script to stop
 > (either because is_valid returned False or it runs out of iterations)

### Store.force_repeat
[[src](https://github.com/evennia/evennia/blob/master/evennia/scripts/scripts.py#L310)]

```python
force_repeat(self)
```


 > Fire a premature triggering of the script callback. This
 > will reset the timer and count down repeats as if the script
 > had fired normally.

### Store.is_valid
[[src](https://github.com/evennia/evennia/blob/master/evennia/scripts/scripts.py#L481)]

```python
is_valid(self)
```


 > Is called to check if the script is valid to run at this time.
 > Should return a boolean. The method is assumed to collect all needed
 > information from its related self.obj.

### Store.pause
[[src](https://github.com/evennia/evennia/blob/master/evennia/scripts/scripts.py#L279)]

```python
pause(self)
```


 > This stops a running script and stores its active state.
 > It WILL NOT call the `at_stop()` hook.

### Store.remaining_repeats
[[src](https://github.com/evennia/evennia/blob/master/evennia/scripts/scripts.py#L208)]

```python
remaining_repeats(self)
```


 > Get the number of returning repeats. Returns `None` if unlimited repeats.

### Store.start
[[src](https://github.com/evennia/evennia/blob/master/evennia/scripts/scripts.py#L214)]

```python
start(self, force_restart=False)
```


 > Called every time the script is started (for
 > persistent scripts, this is usually once every server start)

 > force_restart - if True, will always restart the script, regardless
  of if it has started before.

 > returns 0 or 1 to indicated the script has been started or not.
  Used in counting.

### Store.stop
[[src](https://github.com/evennia/evennia/blob/master/evennia/scripts/scripts.py#L256)]

```python
stop(self, kill=False)
```


 > Called to stop the script from running.
 > This also deletes the script.

 > kill - don't call finishing hooks.

### Store.time_until_next_repeat
[[src](https://github.com/evennia/evennia/blob/master/evennia/scripts/scripts.py#L192)]

```python
time_until_next_repeat(self)
```


 > Returns the time in seconds until the script will be
 > run again. If this is not a stepping script, returns `None`.
 > This is not used in any way by the script's stepping
 > system; it's only here for the user to be able to
 > check in on their scripts and when they will next be run.

### Store.unpause
[[src](https://github.com/evennia/evennia/blob/master/evennia/scripts/scripts.py#L294)]

```python
unpause(self)
```


 > Restart a paused script. This WILL call the `at_start()` hook.





