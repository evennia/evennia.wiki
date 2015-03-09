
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
[[src](https://github.com/evennia/evennia/blob/master/evennia/scripts/scripts.py#L347)]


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


#### date_created
 
 > A wrapper for getting database field `db_date_created`.

#### db
 
 > Attribute handler wrapper. Allows for the syntax
  obj.db.attrname = value
  and
  value = obj.db.attrname
  and
  del obj.db.attrname
  and
  all_attr = obj.db.all() (unless there is an attribute
  named 'all', in which case that will be returned instead).

#### dbid
 
 > Caches and returns the unique id of the object.
 > Use this instead of self.id, which is not cached.

#### dbref
 
 > Returns the object's dbref on the form #NN.

#### desc
 
 > A wrapper for getting database field `db_desc`.

#### interval
 
 > A wrapper for getting database field `db_interval`.

#### is_active
 
 > A wrapper for getting database field `db_is_active`.

#### key
 
 > A wrapper for getting database field `db_key`.

#### lock_storage
 
 > A wrapper for getting database field `db_lock_storage`.

#### name
 


#### ndb
 
 > A non-attr_obj store (ndb: NonDataBase). Everything stored
 > to this is guaranteed to be cleared when a server is shutdown.
 > Syntax is same as for the _get_db_holder() method and
 > property, e.g. obj.ndb.attr = value etc.

#### obj
 
 > property wrapper that homogenizes access to either
 > the db_player or db_obj field, using the same obj
 > property name

#### object
 
 > property wrapper that homogenizes access to either
 > the db_player or db_obj field, using the same obj
 > property name

#### persistent
 
 > A wrapper for getting database field `db_persistent`.

#### pk
 


#### player
 
 > A wrapper for getting database field `db_player`.

#### repeats
 
 > A wrapper for getting database field `db_repeats`.

#### start_delay
 
 > A wrapper for getting database field `db_start_delay`.

#### typeclass_path
 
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
[[src](https://github.com/evennia/evennia/blob/master/evennia/scripts/scripts.py#L429)]

```python
at_first_save(self)
```


 > This is called after very first time this object is saved.
 > Generally, you don't need to overload this, but only the hooks
 > called by this method.

### DefaultScript.at_init
[[src](https://github.com/evennia/evennia/blob/master/evennia/scripts/scripts.py#L339)]

```python
at_init(self)
```


 > called when typeclass re-caches. Usually not used for scripts.

### DefaultScript.at_repeat
[[src](https://github.com/evennia/evennia/blob/master/evennia/scripts/scripts.py#L495)]

```python
at_repeat(self)
```


 > Called repeatedly if this Script is set to repeat
 > regularly.

### DefaultScript.at_script_creation
[[src](https://github.com/evennia/evennia/blob/master/evennia/scripts/scripts.py#L473)]

```python
at_script_creation(self)
```


 > Only called once, by the create function.

### DefaultScript.at_server_reload
[[src](https://github.com/evennia/evennia/blob/master/evennia/scripts/scripts.py#L509)]

```python
at_server_reload(self)
```


 > This hook is called whenever the server is shutting down for
 > restart/reboot. If you want to, for example, save non-persistent
 > properties across a restart, this is the place to do it.

### DefaultScript.at_server_shutdown
[[src](https://github.com/evennia/evennia/blob/master/evennia/scripts/scripts.py#L517)]

```python
at_server_shutdown(self)
```


 > This hook is called whenever the server is shutting down fully
 > (i.e. not for a restart).

### DefaultScript.at_start
[[src](https://github.com/evennia/evennia/blob/master/evennia/scripts/scripts.py#L487)]

```python
at_start(self)
```


 > Called whenever the script is started, which for persistent
 > scripts is at least once every server start. It will also be called
 > when starting again after a pause (such as after a server reload)

### DefaultScript.at_stop
[[src](https://github.com/evennia/evennia/blob/master/evennia/scripts/scripts.py#L502)]

```python
at_stop(self)
```


 > Called whenever when it's time for this script to stop
 > (either because is_valid returned False or it runs out of iterations)

### DefaultScript.force_repeat
[[src](https://github.com/evennia/evennia/blob/master/evennia/scripts/scripts.py#L308)]

```python
force_repeat(self)
```


 > Fire a premature triggering of the script callback. This
 > will reset the timer and count down repeats as if the script
 > had fired normally.

### DefaultScript.is_valid
[[src](https://github.com/evennia/evennia/blob/master/evennia/scripts/scripts.py#L479)]

```python
is_valid(self)
```


 > Is called to check if the script is valid to run at this time.
 > Should return a boolean. The method is assumed to collect all needed
 > information from its related self.obj.

### DefaultScript.pause
[[src](https://github.com/evennia/evennia/blob/master/evennia/scripts/scripts.py#L278)]

```python
pause(self)
```


 > This stops a running script and stores its active state.
 > It WILL NOT call the `at_stop()` hook.

### DefaultScript.remaining_repeats
[[src](https://github.com/evennia/evennia/blob/master/evennia/scripts/scripts.py#L207)]

```python
remaining_repeats(self)
```


 > Get the number of returning repeats. Returns `None` if unlimited repeats.

### DefaultScript.start
[[src](https://github.com/evennia/evennia/blob/master/evennia/scripts/scripts.py#L213)]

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
[[src](https://github.com/evennia/evennia/blob/master/evennia/scripts/scripts.py#L255)]

```python
stop(self, kill=False)
```


 > Called to stop the script from running.
 > This also deletes the script.

 > kill - don't call finishing hooks.

### DefaultScript.time_until_next_repeat
[[src](https://github.com/evennia/evennia/blob/master/evennia/scripts/scripts.py#L191)]

```python
time_until_next_repeat(self)
```


 > Returns the time in seconds until the script will be
 > run again. If this is not a stepping script, returns `None`.
 > This is not used in any way by the script's stepping
 > system; it's only here for the user to be able to
 > check in on their scripts and when they will next be run.

### DefaultScript.unpause
[[src](https://github.com/evennia/evennia/blob/master/evennia/scripts/scripts.py#L292)]

```python
unpause(self)
```


 > Restart a paused script. This WILL call the `at_start()` hook.



-------------------

## DoNothing
[[src](https://github.com/evennia/evennia/blob/master/evennia/scripts/scripts.py#L527)]


 > An script that does nothing. Used as default fallback.


#### date_created
 
 > A wrapper for getting database field `db_date_created`.

#### db
 
 > Attribute handler wrapper. Allows for the syntax
  obj.db.attrname = value
  and
  value = obj.db.attrname
  and
  del obj.db.attrname
  and
  all_attr = obj.db.all() (unless there is an attribute
  named 'all', in which case that will be returned instead).

#### dbid
 
 > Caches and returns the unique id of the object.
 > Use this instead of self.id, which is not cached.

#### dbref
 
 > Returns the object's dbref on the form #NN.

#### desc
 
 > A wrapper for getting database field `db_desc`.

#### interval
 
 > A wrapper for getting database field `db_interval`.

#### is_active
 
 > A wrapper for getting database field `db_is_active`.

#### key
 
 > A wrapper for getting database field `db_key`.

#### lock_storage
 
 > A wrapper for getting database field `db_lock_storage`.

#### name
 


#### ndb
 
 > A non-attr_obj store (ndb: NonDataBase). Everything stored
 > to this is guaranteed to be cleared when a server is shutdown.
 > Syntax is same as for the _get_db_holder() method and
 > property, e.g. obj.ndb.attr = value etc.

#### obj
 
 > property wrapper that homogenizes access to either
 > the db_player or db_obj field, using the same obj
 > property name

#### object
 
 > property wrapper that homogenizes access to either
 > the db_player or db_obj field, using the same obj
 > property name

#### persistent
 
 > A wrapper for getting database field `db_persistent`.

#### pk
 


#### player
 
 > A wrapper for getting database field `db_player`.

#### repeats
 
 > A wrapper for getting database field `db_repeats`.

#### start_delay
 
 > A wrapper for getting database field `db_start_delay`.

#### typeclass_path
 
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
[[src](https://github.com/evennia/evennia/blob/master/evennia/scripts/scripts.py#L429)]

```python
at_first_save(self)
```


 > This is called after very first time this object is saved.
 > Generally, you don't need to overload this, but only the hooks
 > called by this method.

### DoNothing.at_init
[[src](https://github.com/evennia/evennia/blob/master/evennia/scripts/scripts.py#L339)]

```python
at_init(self)
```


 > called when typeclass re-caches. Usually not used for scripts.

### DoNothing.at_repeat
[[src](https://github.com/evennia/evennia/blob/master/evennia/scripts/scripts.py#L495)]

```python
at_repeat(self)
```


 > Called repeatedly if this Script is set to repeat
 > regularly.

### DoNothing.at_script_creation
[[src](https://github.com/evennia/evennia/blob/master/evennia/scripts/scripts.py#L529)]

```python
at_script_creation(self)
```


 > Setup the script

### DoNothing.at_server_reload
[[src](https://github.com/evennia/evennia/blob/master/evennia/scripts/scripts.py#L509)]

```python
at_server_reload(self)
```


 > This hook is called whenever the server is shutting down for
 > restart/reboot. If you want to, for example, save non-persistent
 > properties across a restart, this is the place to do it.

### DoNothing.at_server_shutdown
[[src](https://github.com/evennia/evennia/blob/master/evennia/scripts/scripts.py#L517)]

```python
at_server_shutdown(self)
```


 > This hook is called whenever the server is shutting down fully
 > (i.e. not for a restart).

### DoNothing.at_start
[[src](https://github.com/evennia/evennia/blob/master/evennia/scripts/scripts.py#L487)]

```python
at_start(self)
```


 > Called whenever the script is started, which for persistent
 > scripts is at least once every server start. It will also be called
 > when starting again after a pause (such as after a server reload)

### DoNothing.at_stop
[[src](https://github.com/evennia/evennia/blob/master/evennia/scripts/scripts.py#L502)]

```python
at_stop(self)
```


 > Called whenever when it's time for this script to stop
 > (either because is_valid returned False or it runs out of iterations)

### DoNothing.force_repeat
[[src](https://github.com/evennia/evennia/blob/master/evennia/scripts/scripts.py#L308)]

```python
force_repeat(self)
```


 > Fire a premature triggering of the script callback. This
 > will reset the timer and count down repeats as if the script
 > had fired normally.

### DoNothing.is_valid
[[src](https://github.com/evennia/evennia/blob/master/evennia/scripts/scripts.py#L479)]

```python
is_valid(self)
```


 > Is called to check if the script is valid to run at this time.
 > Should return a boolean. The method is assumed to collect all needed
 > information from its related self.obj.

### DoNothing.pause
[[src](https://github.com/evennia/evennia/blob/master/evennia/scripts/scripts.py#L278)]

```python
pause(self)
```


 > This stops a running script and stores its active state.
 > It WILL NOT call the `at_stop()` hook.

### DoNothing.remaining_repeats
[[src](https://github.com/evennia/evennia/blob/master/evennia/scripts/scripts.py#L207)]

```python
remaining_repeats(self)
```


 > Get the number of returning repeats. Returns `None` if unlimited repeats.

### DoNothing.start
[[src](https://github.com/evennia/evennia/blob/master/evennia/scripts/scripts.py#L213)]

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
[[src](https://github.com/evennia/evennia/blob/master/evennia/scripts/scripts.py#L255)]

```python
stop(self, kill=False)
```


 > Called to stop the script from running.
 > This also deletes the script.

 > kill - don't call finishing hooks.

### DoNothing.time_until_next_repeat
[[src](https://github.com/evennia/evennia/blob/master/evennia/scripts/scripts.py#L191)]

```python
time_until_next_repeat(self)
```


 > Returns the time in seconds until the script will be
 > run again. If this is not a stepping script, returns `None`.
 > This is not used in any way by the script's stepping
 > system; it's only here for the user to be able to
 > check in on their scripts and when they will next be run.

### DoNothing.unpause
[[src](https://github.com/evennia/evennia/blob/master/evennia/scripts/scripts.py#L292)]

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


#### date_created
 
 > A wrapper for getting database field `db_date_created`.

#### db
 
 > Attribute handler wrapper. Allows for the syntax
  obj.db.attrname = value
  and
  value = obj.db.attrname
  and
  del obj.db.attrname
  and
  all_attr = obj.db.all() (unless there is an attribute
  named 'all', in which case that will be returned instead).

#### dbid
 
 > Caches and returns the unique id of the object.
 > Use this instead of self.id, which is not cached.

#### dbref
 
 > Returns the object's dbref on the form #NN.

#### desc
 
 > A wrapper for getting database field `db_desc`.

#### interval
 
 > A wrapper for getting database field `db_interval`.

#### is_active
 
 > A wrapper for getting database field `db_is_active`.

#### key
 
 > A wrapper for getting database field `db_key`.

#### lock_storage
 
 > A wrapper for getting database field `db_lock_storage`.

#### name
 


#### ndb
 
 > A non-attr_obj store (ndb: NonDataBase). Everything stored
 > to this is guaranteed to be cleared when a server is shutdown.
 > Syntax is same as for the _get_db_holder() method and
 > property, e.g. obj.ndb.attr = value etc.

#### obj
 
 > property wrapper that homogenizes access to either
 > the db_player or db_obj field, using the same obj
 > property name

#### object
 
 > property wrapper that homogenizes access to either
 > the db_player or db_obj field, using the same obj
 > property name

#### persistent
 
 > A wrapper for getting database field `db_persistent`.

#### pk
 


#### player
 
 > A wrapper for getting database field `db_player`.

#### repeats
 
 > A wrapper for getting database field `db_repeats`.

#### start_delay
 
 > A wrapper for getting database field `db_start_delay`.

#### typeclass_path
 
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
[[src](https://github.com/evennia/evennia/blob/master/evennia/scripts/scripts.py#L339)]

```python
at_init(self)
```


 > called when typeclass re-caches. Usually not used for scripts.

### ScriptBase.at_repeat
[[src](https://github.com/evennia/evennia/blob/master/evennia/scripts/scripts.py#L335)]

```python
at_repeat(self)
```


 > placeholder

### ScriptBase.at_script_creation
[[src](https://github.com/evennia/evennia/blob/master/evennia/scripts/scripts.py#L319)]

```python
at_script_creation(self)
```


 > placeholder

### ScriptBase.at_start
[[src](https://github.com/evennia/evennia/blob/master/evennia/scripts/scripts.py#L327)]

```python
at_start(self)
```


 > placeholder.

### ScriptBase.at_stop
[[src](https://github.com/evennia/evennia/blob/master/evennia/scripts/scripts.py#L331)]

```python
at_stop(self)
```


 > placeholder

### ScriptBase.force_repeat
[[src](https://github.com/evennia/evennia/blob/master/evennia/scripts/scripts.py#L308)]

```python
force_repeat(self)
```


 > Fire a premature triggering of the script callback. This
 > will reset the timer and count down repeats as if the script
 > had fired normally.

### ScriptBase.is_valid
[[src](https://github.com/evennia/evennia/blob/master/evennia/scripts/scripts.py#L323)]

```python
is_valid(self)
```


 > placeholder

### ScriptBase.pause
[[src](https://github.com/evennia/evennia/blob/master/evennia/scripts/scripts.py#L278)]

```python
pause(self)
```


 > This stops a running script and stores its active state.
 > It WILL NOT call the `at_stop()` hook.

### ScriptBase.remaining_repeats
[[src](https://github.com/evennia/evennia/blob/master/evennia/scripts/scripts.py#L207)]

```python
remaining_repeats(self)
```


 > Get the number of returning repeats. Returns `None` if unlimited repeats.

### ScriptBase.start
[[src](https://github.com/evennia/evennia/blob/master/evennia/scripts/scripts.py#L213)]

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
[[src](https://github.com/evennia/evennia/blob/master/evennia/scripts/scripts.py#L255)]

```python
stop(self, kill=False)
```


 > Called to stop the script from running.
 > This also deletes the script.

 > kill - don't call finishing hooks.

### ScriptBase.time_until_next_repeat
[[src](https://github.com/evennia/evennia/blob/master/evennia/scripts/scripts.py#L191)]

```python
time_until_next_repeat(self)
```


 > Returns the time in seconds until the script will be
 > run again. If this is not a stepping script, returns `None`.
 > This is not used in any way by the script's stepping
 > system; it's only here for the user to be able to
 > check in on their scripts and when they will next be run.

### ScriptBase.unpause
[[src](https://github.com/evennia/evennia/blob/master/evennia/scripts/scripts.py#L292)]

```python
unpause(self)
```


 > Restart a paused script. This WILL call the `at_start()` hook.



-------------------

## Store
[[src](https://github.com/evennia/evennia/blob/master/evennia/scripts/scripts.py#L535)]


 > Simple storage script


#### date_created
 
 > A wrapper for getting database field `db_date_created`.

#### db
 
 > Attribute handler wrapper. Allows for the syntax
  obj.db.attrname = value
  and
  value = obj.db.attrname
  and
  del obj.db.attrname
  and
  all_attr = obj.db.all() (unless there is an attribute
  named 'all', in which case that will be returned instead).

#### dbid
 
 > Caches and returns the unique id of the object.
 > Use this instead of self.id, which is not cached.

#### dbref
 
 > Returns the object's dbref on the form #NN.

#### desc
 
 > A wrapper for getting database field `db_desc`.

#### interval
 
 > A wrapper for getting database field `db_interval`.

#### is_active
 
 > A wrapper for getting database field `db_is_active`.

#### key
 
 > A wrapper for getting database field `db_key`.

#### lock_storage
 
 > A wrapper for getting database field `db_lock_storage`.

#### name
 


#### ndb
 
 > A non-attr_obj store (ndb: NonDataBase). Everything stored
 > to this is guaranteed to be cleared when a server is shutdown.
 > Syntax is same as for the _get_db_holder() method and
 > property, e.g. obj.ndb.attr = value etc.

#### obj
 
 > property wrapper that homogenizes access to either
 > the db_player or db_obj field, using the same obj
 > property name

#### object
 
 > property wrapper that homogenizes access to either
 > the db_player or db_obj field, using the same obj
 > property name

#### persistent
 
 > A wrapper for getting database field `db_persistent`.

#### pk
 


#### player
 
 > A wrapper for getting database field `db_player`.

#### repeats
 
 > A wrapper for getting database field `db_repeats`.

#### start_delay
 
 > A wrapper for getting database field `db_start_delay`.

#### typeclass_path
 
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
[[src](https://github.com/evennia/evennia/blob/master/evennia/scripts/scripts.py#L429)]

```python
at_first_save(self)
```


 > This is called after very first time this object is saved.
 > Generally, you don't need to overload this, but only the hooks
 > called by this method.

### Store.at_init
[[src](https://github.com/evennia/evennia/blob/master/evennia/scripts/scripts.py#L339)]

```python
at_init(self)
```


 > called when typeclass re-caches. Usually not used for scripts.

### Store.at_repeat
[[src](https://github.com/evennia/evennia/blob/master/evennia/scripts/scripts.py#L495)]

```python
at_repeat(self)
```


 > Called repeatedly if this Script is set to repeat
 > regularly.

### Store.at_script_creation
[[src](https://github.com/evennia/evennia/blob/master/evennia/scripts/scripts.py#L537)]

```python
at_script_creation(self)
```


 > Setup the script

### Store.at_server_reload
[[src](https://github.com/evennia/evennia/blob/master/evennia/scripts/scripts.py#L509)]

```python
at_server_reload(self)
```


 > This hook is called whenever the server is shutting down for
 > restart/reboot. If you want to, for example, save non-persistent
 > properties across a restart, this is the place to do it.

### Store.at_server_shutdown
[[src](https://github.com/evennia/evennia/blob/master/evennia/scripts/scripts.py#L517)]

```python
at_server_shutdown(self)
```


 > This hook is called whenever the server is shutting down fully
 > (i.e. not for a restart).

### Store.at_start
[[src](https://github.com/evennia/evennia/blob/master/evennia/scripts/scripts.py#L487)]

```python
at_start(self)
```


 > Called whenever the script is started, which for persistent
 > scripts is at least once every server start. It will also be called
 > when starting again after a pause (such as after a server reload)

### Store.at_stop
[[src](https://github.com/evennia/evennia/blob/master/evennia/scripts/scripts.py#L502)]

```python
at_stop(self)
```


 > Called whenever when it's time for this script to stop
 > (either because is_valid returned False or it runs out of iterations)

### Store.force_repeat
[[src](https://github.com/evennia/evennia/blob/master/evennia/scripts/scripts.py#L308)]

```python
force_repeat(self)
```


 > Fire a premature triggering of the script callback. This
 > will reset the timer and count down repeats as if the script
 > had fired normally.

### Store.is_valid
[[src](https://github.com/evennia/evennia/blob/master/evennia/scripts/scripts.py#L479)]

```python
is_valid(self)
```


 > Is called to check if the script is valid to run at this time.
 > Should return a boolean. The method is assumed to collect all needed
 > information from its related self.obj.

### Store.pause
[[src](https://github.com/evennia/evennia/blob/master/evennia/scripts/scripts.py#L278)]

```python
pause(self)
```


 > This stops a running script and stores its active state.
 > It WILL NOT call the `at_stop()` hook.

### Store.remaining_repeats
[[src](https://github.com/evennia/evennia/blob/master/evennia/scripts/scripts.py#L207)]

```python
remaining_repeats(self)
```


 > Get the number of returning repeats. Returns `None` if unlimited repeats.

### Store.start
[[src](https://github.com/evennia/evennia/blob/master/evennia/scripts/scripts.py#L213)]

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
[[src](https://github.com/evennia/evennia/blob/master/evennia/scripts/scripts.py#L255)]

```python
stop(self, kill=False)
```


 > Called to stop the script from running.
 > This also deletes the script.

 > kill - don't call finishing hooks.

### Store.time_until_next_repeat
[[src](https://github.com/evennia/evennia/blob/master/evennia/scripts/scripts.py#L191)]

```python
time_until_next_repeat(self)
```


 > Returns the time in seconds until the script will be
 > run again. If this is not a stepping script, returns `None`.
 > This is not used in any way by the script's stepping
 > system; it's only here for the user to be able to
 > check in on their scripts and when they will next be run.

### Store.unpause
[[src](https://github.com/evennia/evennia/blob/master/evennia/scripts/scripts.py#L292)]

```python
unpause(self)
```


 > Restart a paused script. This WILL call the `at_start()` hook.





