
**Source:** [evennia/scripts/scripts.py#L0](https://github.com/evennia/evennia/blob/master/evennia/scripts/scripts.py#L0) | **[^up](evennia.scripts)**

-------------------


 > This module contains the base Script class that all
 > scripts are inheriting from.

 > It also defines a few common scripts.

-------------------

**Module global variables**



-------------------

**Module functions**



-------------------

 **Module classes**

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
        - _**[CheckSessions](evennia.scripts.scripts#checksessions)**_
        - _**[DoNothing](evennia.scripts.scripts#donothing)**_
        - _**[Store](evennia.scripts.scripts#store)**_
        - _**[ValidateChannelHandler](evennia.scripts.scripts#validatechannelhandler)**_
        - _**[ValidateIdmapperCache](evennia.scripts.scripts#validateidmappercache)**_
        - _**[ValidateScripts](evennia.scripts.scripts#validatescripts)**_
- [SharedMemoryModelBase](evennia.utils.idmapper.models#sharedmemorymodelbase)
  - [TypeclassBase](evennia.typeclasses.models#typeclassbase)
- Deferred

_(classes found in this module are **bold**)_

-------------------



-------------------

## CheckSessions
[[src](https://github.com/evennia/evennia/blob/master/evennia/scripts/scripts.py#L545)]


 > Check sessions regularly.

### `__init__`
[[src](https://github.com/evennia/evennia/blob/master/evennia/typeclasses/models.py#L174)]

```python
__init__(self, *args, **kwargs)
```


 > This is the main function of the typeclass system -
 > to dynamically re-apply a class based on the
 > db_typeclass_path rather than use the one in the model.




 - **date_created**
 - **db**
 - **db_attributes**
 - **db_obj**
 - **db_player**
 - **db_tags**
 - **dbid**
 - **dbref**
 - **desc**
 - **interval**
 - **is_active**
 - **key**
 - **lock_storage**
 - **name**
 - **ndb**
 - **obj**
 - **object**
 - **persistent**
 - **pk**
 - **player**
 - **repeats**
 - **start_delay**
 - **typeclass_path**



### CheckSessions.at_first_save
[[src](https://github.com/evennia/evennia/blob/master/evennia/scripts/scripts.py#L431)]

```python
at_first_save(self)
```


 > This is called after very first time this object is saved.
 > Generally, you don't need to overload this, but only the hooks
 > called by this method.

### CheckSessions.at_init
[[src](https://github.com/evennia/evennia/blob/master/evennia/scripts/scripts.py#L341)]

```python
at_init(self)
```


 > called when typeclass re-caches. Usually not used for scripts.

### CheckSessions.at_repeat
[[src](https://github.com/evennia/evennia/blob/master/evennia/scripts/scripts.py#L554)]

```python
at_repeat(self)
```


 > called every 60 seconds

### CheckSessions.at_script_creation
[[src](https://github.com/evennia/evennia/blob/master/evennia/scripts/scripts.py#L547)]

```python
at_script_creation(self)
```


 > Setup the script

### CheckSessions.at_server_reload
[[src](https://github.com/evennia/evennia/blob/master/evennia/scripts/scripts.py#L511)]

```python
at_server_reload(self)
```


 > This hook is called whenever the server is shutting down for
 > restart/reboot. If you want to, for example, save non-persistent
 > properties across a restart, this is the place to do it.

### CheckSessions.at_server_shutdown
[[src](https://github.com/evennia/evennia/blob/master/evennia/scripts/scripts.py#L519)]

```python
at_server_shutdown(self)
```


 > This hook is called whenever the server is shutting down fully
 > (i.e. not for a restart).

### CheckSessions.at_start
[[src](https://github.com/evennia/evennia/blob/master/evennia/scripts/scripts.py#L489)]

```python
at_start(self)
```


 > Called whenever the script is started, which for persistent
 > scripts is at least once every server start. It will also be called
 > when starting again after a pause (such as after a server reload)

### CheckSessions.at_stop
[[src](https://github.com/evennia/evennia/blob/master/evennia/scripts/scripts.py#L504)]

```python
at_stop(self)
```


 > Called whenever when it's time for this script to stop
 > (either because is_valid returned False or it runs out of iterations)

### CheckSessions.force_repeat
[[src](https://github.com/evennia/evennia/blob/master/evennia/scripts/scripts.py#L310)]

```python
force_repeat(self)
```


 > Fire a premature triggering of the script callback. This
 > will reset the timer and count down repeats as if the script
 > had fired normally.

### CheckSessions.is_valid
[[src](https://github.com/evennia/evennia/blob/master/evennia/scripts/scripts.py#L481)]

```python
is_valid(self)
```


 > Is called to check if the script is valid to run at this time.
 > Should return a boolean. The method is assumed to collect all needed
 > information from its related self.obj.

### CheckSessions.pause
[[src](https://github.com/evennia/evennia/blob/master/evennia/scripts/scripts.py#L280)]

```python
pause(self)
```


 > This stops a running script and stores its active state.
 > It WILL NOT call that at_stop() hook.

### CheckSessions.remaining_repeats
[[src](https://github.com/evennia/evennia/blob/master/evennia/scripts/scripts.py#L209)]

```python
remaining_repeats(self)
```


 > Get the number of returning repeats. Returns None if unlimited repeats.

### CheckSessions.start
[[src](https://github.com/evennia/evennia/blob/master/evennia/scripts/scripts.py#L215)]

```python
start(self, force_restart=False)
```


 > Called every time the script is started (for
 > persistent scripts, this is usually once every server start)

 > force_restart - if True, will always restart the script, regardless
  of if it has started before.

 > returns 0 or 1 to indicated the script has been started or not.
  Used in counting.

### CheckSessions.stop
[[src](https://github.com/evennia/evennia/blob/master/evennia/scripts/scripts.py#L257)]

```python
stop(self, kill=False)
```


 > Called to stop the script from running.
 > This also deletes the script.

 > kill - don't call finishing hooks.

### CheckSessions.time_until_next_repeat
[[src](https://github.com/evennia/evennia/blob/master/evennia/scripts/scripts.py#L193)]

```python
time_until_next_repeat(self)
```


 > Returns the time in seconds until the script will be
 > run again. If this is not a stepping script, returns None.
 > This is not used in any way by the script's stepping
 > system; it's only here for the user to be able to
 > check in on their scripts and when they will next be run.

### CheckSessions.unpause
[[src](https://github.com/evennia/evennia/blob/master/evennia/scripts/scripts.py#L294)]

```python
unpause(self)
```


 > Restart a paused script. This WILL call the at_start() hook.



-------------------

## DefaultScript
[[src](https://github.com/evennia/evennia/blob/master/evennia/scripts/scripts.py#L349)]


 > This is the base TypeClass for all Scripts. Scripts describe events,
 > timers and states in game, they can have a time component or describe
 > a state that changes under certain conditions.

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
  by obj.scripts.add())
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

### `__init__`
[[src](https://github.com/evennia/evennia/blob/master/evennia/typeclasses/models.py#L174)]

```python
__init__(self, *args, **kwargs)
```


 > This is the main function of the typeclass system -
 > to dynamically re-apply a class based on the
 > db_typeclass_path rather than use the one in the model.




 - **date_created**
 - **db**
 - **db_attributes**
 - **db_obj**
 - **db_player**
 - **db_tags**
 - **dbid**
 - **dbref**
 - **desc**
 - **interval**
 - **is_active**
 - **key**
 - **lock_storage**
 - **name**
 - **ndb**
 - **obj**
 - **object**
 - **persistent**
 - **pk**
 - **player**
 - **repeats**
 - **start_delay**
 - **typeclass_path**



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
[[src](https://github.com/evennia/evennia/blob/master/evennia/scripts/scripts.py#L280)]

```python
pause(self)
```


 > This stops a running script and stores its active state.
 > It WILL NOT call that at_stop() hook.

### DefaultScript.remaining_repeats
[[src](https://github.com/evennia/evennia/blob/master/evennia/scripts/scripts.py#L209)]

```python
remaining_repeats(self)
```


 > Get the number of returning repeats. Returns None if unlimited repeats.

### DefaultScript.start
[[src](https://github.com/evennia/evennia/blob/master/evennia/scripts/scripts.py#L215)]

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
[[src](https://github.com/evennia/evennia/blob/master/evennia/scripts/scripts.py#L257)]

```python
stop(self, kill=False)
```


 > Called to stop the script from running.
 > This also deletes the script.

 > kill - don't call finishing hooks.

### DefaultScript.time_until_next_repeat
[[src](https://github.com/evennia/evennia/blob/master/evennia/scripts/scripts.py#L193)]

```python
time_until_next_repeat(self)
```


 > Returns the time in seconds until the script will be
 > run again. If this is not a stepping script, returns None.
 > This is not used in any way by the script's stepping
 > system; it's only here for the user to be able to
 > check in on their scripts and when they will next be run.

### DefaultScript.unpause
[[src](https://github.com/evennia/evennia/blob/master/evennia/scripts/scripts.py#L294)]

```python
unpause(self)
```


 > Restart a paused script. This WILL call the at_start() hook.



-------------------

## DoNothing
[[src](https://github.com/evennia/evennia/blob/master/evennia/scripts/scripts.py#L529)]


 > An script that does nothing. Used as default fallback.

### `__init__`
[[src](https://github.com/evennia/evennia/blob/master/evennia/typeclasses/models.py#L174)]

```python
__init__(self, *args, **kwargs)
```


 > This is the main function of the typeclass system -
 > to dynamically re-apply a class based on the
 > db_typeclass_path rather than use the one in the model.




 - **date_created**
 - **db**
 - **db_attributes**
 - **db_obj**
 - **db_player**
 - **db_tags**
 - **dbid**
 - **dbref**
 - **desc**
 - **interval**
 - **is_active**
 - **key**
 - **lock_storage**
 - **name**
 - **ndb**
 - **obj**
 - **object**
 - **persistent**
 - **pk**
 - **player**
 - **repeats**
 - **start_delay**
 - **typeclass_path**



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
[[src](https://github.com/evennia/evennia/blob/master/evennia/scripts/scripts.py#L280)]

```python
pause(self)
```


 > This stops a running script and stores its active state.
 > It WILL NOT call that at_stop() hook.

### DoNothing.remaining_repeats
[[src](https://github.com/evennia/evennia/blob/master/evennia/scripts/scripts.py#L209)]

```python
remaining_repeats(self)
```


 > Get the number of returning repeats. Returns None if unlimited repeats.

### DoNothing.start
[[src](https://github.com/evennia/evennia/blob/master/evennia/scripts/scripts.py#L215)]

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
[[src](https://github.com/evennia/evennia/blob/master/evennia/scripts/scripts.py#L257)]

```python
stop(self, kill=False)
```


 > Called to stop the script from running.
 > This also deletes the script.

 > kill - don't call finishing hooks.

### DoNothing.time_until_next_repeat
[[src](https://github.com/evennia/evennia/blob/master/evennia/scripts/scripts.py#L193)]

```python
time_until_next_repeat(self)
```


 > Returns the time in seconds until the script will be
 > run again. If this is not a stepping script, returns None.
 > This is not used in any way by the script's stepping
 > system; it's only here for the user to be able to
 > check in on their scripts and when they will next be run.

### DoNothing.unpause
[[src](https://github.com/evennia/evennia/blob/master/evennia/scripts/scripts.py#L294)]

```python
unpause(self)
```


 > Restart a paused script. This WILL call the at_start() hook.



-------------------

## ExtendedLoopingCall
[[src](https://github.com/evennia/evennia/blob/master/evennia/scripts/scripts.py#L24)]


 > LoopingCall that can start at a delay different
 > than self.interval.







### ExtendedLoopingCall.force_repeat
[[src](https://github.com/evennia/evennia/blob/master/evennia/scripts/scripts.py#L90)]

```python
force_repeat(self)
```


 > Force-fire the callback

### ExtendedLoopingCall.next_call_time
[[src](https://github.com/evennia/evennia/blob/master/evennia/scripts/scripts.py#L99)]

```python
next_call_time(self)
```


 > Return the time in seconds until the next call. This takes
 > start_delay into account.

### ExtendedLoopingCall.start
[[src](https://github.com/evennia/evennia/blob/master/evennia/scripts/scripts.py#L32)]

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
[[src](https://github.com/evennia/evennia/blob/master/evennia/scripts/scripts.py#L112)]


 > Base class for scripts. Don't inherit from this, inherit
 > from the class 'Script'  instead.

### `__init__`
[[src](https://github.com/evennia/evennia/blob/master/evennia/typeclasses/models.py#L174)]

```python
__init__(self, *args, **kwargs)
```


 > This is the main function of the typeclass system -
 > to dynamically re-apply a class based on the
 > db_typeclass_path rather than use the one in the model.




 - **date_created**
 - **db**
 - **db_attributes**
 - **db_obj**
 - **db_player**
 - **db_tags**
 - **dbid**
 - **dbref**
 - **desc**
 - **interval**
 - **is_active**
 - **key**
 - **lock_storage**
 - **name**
 - **ndb**
 - **obj**
 - **object**
 - **persistent**
 - **pk**
 - **player**
 - **repeats**
 - **start_delay**
 - **typeclass_path**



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
[[src](https://github.com/evennia/evennia/blob/master/evennia/scripts/scripts.py#L280)]

```python
pause(self)
```


 > This stops a running script and stores its active state.
 > It WILL NOT call that at_stop() hook.

### ScriptBase.remaining_repeats
[[src](https://github.com/evennia/evennia/blob/master/evennia/scripts/scripts.py#L209)]

```python
remaining_repeats(self)
```


 > Get the number of returning repeats. Returns None if unlimited repeats.

### ScriptBase.start
[[src](https://github.com/evennia/evennia/blob/master/evennia/scripts/scripts.py#L215)]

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
[[src](https://github.com/evennia/evennia/blob/master/evennia/scripts/scripts.py#L257)]

```python
stop(self, kill=False)
```


 > Called to stop the script from running.
 > This also deletes the script.

 > kill - don't call finishing hooks.

### ScriptBase.time_until_next_repeat
[[src](https://github.com/evennia/evennia/blob/master/evennia/scripts/scripts.py#L193)]

```python
time_until_next_repeat(self)
```


 > Returns the time in seconds until the script will be
 > run again. If this is not a stepping script, returns None.
 > This is not used in any way by the script's stepping
 > system; it's only here for the user to be able to
 > check in on their scripts and when they will next be run.

### ScriptBase.unpause
[[src](https://github.com/evennia/evennia/blob/master/evennia/scripts/scripts.py#L294)]

```python
unpause(self)
```


 > Restart a paused script. This WILL call the at_start() hook.



-------------------

## Store
[[src](https://github.com/evennia/evennia/blob/master/evennia/scripts/scripts.py#L537)]


 > Simple storage script

### `__init__`
[[src](https://github.com/evennia/evennia/blob/master/evennia/typeclasses/models.py#L174)]

```python
__init__(self, *args, **kwargs)
```


 > This is the main function of the typeclass system -
 > to dynamically re-apply a class based on the
 > db_typeclass_path rather than use the one in the model.




 - **date_created**
 - **db**
 - **db_attributes**
 - **db_obj**
 - **db_player**
 - **db_tags**
 - **dbid**
 - **dbref**
 - **desc**
 - **interval**
 - **is_active**
 - **key**
 - **lock_storage**
 - **name**
 - **ndb**
 - **obj**
 - **object**
 - **persistent**
 - **pk**
 - **player**
 - **repeats**
 - **start_delay**
 - **typeclass_path**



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
[[src](https://github.com/evennia/evennia/blob/master/evennia/scripts/scripts.py#L280)]

```python
pause(self)
```


 > This stops a running script and stores its active state.
 > It WILL NOT call that at_stop() hook.

### Store.remaining_repeats
[[src](https://github.com/evennia/evennia/blob/master/evennia/scripts/scripts.py#L209)]

```python
remaining_repeats(self)
```


 > Get the number of returning repeats. Returns None if unlimited repeats.

### Store.start
[[src](https://github.com/evennia/evennia/blob/master/evennia/scripts/scripts.py#L215)]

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
[[src](https://github.com/evennia/evennia/blob/master/evennia/scripts/scripts.py#L257)]

```python
stop(self, kill=False)
```


 > Called to stop the script from running.
 > This also deletes the script.

 > kill - don't call finishing hooks.

### Store.time_until_next_repeat
[[src](https://github.com/evennia/evennia/blob/master/evennia/scripts/scripts.py#L193)]

```python
time_until_next_repeat(self)
```


 > Returns the time in seconds until the script will be
 > run again. If this is not a stepping script, returns None.
 > This is not used in any way by the script's stepping
 > system; it's only here for the user to be able to
 > check in on their scripts and when they will next be run.

### Store.unpause
[[src](https://github.com/evennia/evennia/blob/master/evennia/scripts/scripts.py#L294)]

```python
unpause(self)
```


 > Restart a paused script. This WILL call the at_start() hook.



-------------------

## ValidateChannelHandler
[[src](https://github.com/evennia/evennia/blob/master/evennia/scripts/scripts.py#L597)]


 > Update the channelhandler to make sure it's in sync.

### `__init__`
[[src](https://github.com/evennia/evennia/blob/master/evennia/typeclasses/models.py#L174)]

```python
__init__(self, *args, **kwargs)
```


 > This is the main function of the typeclass system -
 > to dynamically re-apply a class based on the
 > db_typeclass_path rather than use the one in the model.




 - **date_created**
 - **db**
 - **db_attributes**
 - **db_obj**
 - **db_player**
 - **db_tags**
 - **dbid**
 - **dbref**
 - **desc**
 - **interval**
 - **is_active**
 - **key**
 - **lock_storage**
 - **name**
 - **ndb**
 - **obj**
 - **object**
 - **persistent**
 - **pk**
 - **player**
 - **repeats**
 - **start_delay**
 - **typeclass_path**



### ValidateChannelHandler.at_first_save
[[src](https://github.com/evennia/evennia/blob/master/evennia/scripts/scripts.py#L431)]

```python
at_first_save(self)
```


 > This is called after very first time this object is saved.
 > Generally, you don't need to overload this, but only the hooks
 > called by this method.

### ValidateChannelHandler.at_init
[[src](https://github.com/evennia/evennia/blob/master/evennia/scripts/scripts.py#L341)]

```python
at_init(self)
```


 > called when typeclass re-caches. Usually not used for scripts.

### ValidateChannelHandler.at_repeat
[[src](https://github.com/evennia/evennia/blob/master/evennia/scripts/scripts.py#L606)]

```python
at_repeat(self)
```


 > called every hour+

### ValidateChannelHandler.at_script_creation
[[src](https://github.com/evennia/evennia/blob/master/evennia/scripts/scripts.py#L599)]

```python
at_script_creation(self)
```


 > Setup the script

### ValidateChannelHandler.at_server_reload
[[src](https://github.com/evennia/evennia/blob/master/evennia/scripts/scripts.py#L511)]

```python
at_server_reload(self)
```


 > This hook is called whenever the server is shutting down for
 > restart/reboot. If you want to, for example, save non-persistent
 > properties across a restart, this is the place to do it.

### ValidateChannelHandler.at_server_shutdown
[[src](https://github.com/evennia/evennia/blob/master/evennia/scripts/scripts.py#L519)]

```python
at_server_shutdown(self)
```


 > This hook is called whenever the server is shutting down fully
 > (i.e. not for a restart).

### ValidateChannelHandler.at_start
[[src](https://github.com/evennia/evennia/blob/master/evennia/scripts/scripts.py#L489)]

```python
at_start(self)
```


 > Called whenever the script is started, which for persistent
 > scripts is at least once every server start. It will also be called
 > when starting again after a pause (such as after a server reload)

### ValidateChannelHandler.at_stop
[[src](https://github.com/evennia/evennia/blob/master/evennia/scripts/scripts.py#L504)]

```python
at_stop(self)
```


 > Called whenever when it's time for this script to stop
 > (either because is_valid returned False or it runs out of iterations)

### ValidateChannelHandler.force_repeat
[[src](https://github.com/evennia/evennia/blob/master/evennia/scripts/scripts.py#L310)]

```python
force_repeat(self)
```


 > Fire a premature triggering of the script callback. This
 > will reset the timer and count down repeats as if the script
 > had fired normally.

### ValidateChannelHandler.is_valid
[[src](https://github.com/evennia/evennia/blob/master/evennia/scripts/scripts.py#L481)]

```python
is_valid(self)
```


 > Is called to check if the script is valid to run at this time.
 > Should return a boolean. The method is assumed to collect all needed
 > information from its related self.obj.

### ValidateChannelHandler.pause
[[src](https://github.com/evennia/evennia/blob/master/evennia/scripts/scripts.py#L280)]

```python
pause(self)
```


 > This stops a running script and stores its active state.
 > It WILL NOT call that at_stop() hook.

### ValidateChannelHandler.remaining_repeats
[[src](https://github.com/evennia/evennia/blob/master/evennia/scripts/scripts.py#L209)]

```python
remaining_repeats(self)
```


 > Get the number of returning repeats. Returns None if unlimited repeats.

### ValidateChannelHandler.start
[[src](https://github.com/evennia/evennia/blob/master/evennia/scripts/scripts.py#L215)]

```python
start(self, force_restart=False)
```


 > Called every time the script is started (for
 > persistent scripts, this is usually once every server start)

 > force_restart - if True, will always restart the script, regardless
  of if it has started before.

 > returns 0 or 1 to indicated the script has been started or not.
  Used in counting.

### ValidateChannelHandler.stop
[[src](https://github.com/evennia/evennia/blob/master/evennia/scripts/scripts.py#L257)]

```python
stop(self, kill=False)
```


 > Called to stop the script from running.
 > This also deletes the script.

 > kill - don't call finishing hooks.

### ValidateChannelHandler.time_until_next_repeat
[[src](https://github.com/evennia/evennia/blob/master/evennia/scripts/scripts.py#L193)]

```python
time_until_next_repeat(self)
```


 > Returns the time in seconds until the script will be
 > run again. If this is not a stepping script, returns None.
 > This is not used in any way by the script's stepping
 > system; it's only here for the user to be able to
 > check in on their scripts and when they will next be run.

### ValidateChannelHandler.unpause
[[src](https://github.com/evennia/evennia/blob/master/evennia/scripts/scripts.py#L294)]

```python
unpause(self)
```


 > Restart a paused script. This WILL call the at_start() hook.



-------------------

## ValidateIdmapperCache
[[src](https://github.com/evennia/evennia/blob/master/evennia/scripts/scripts.py#L565)]


 > Check memory use of idmapper cache

### `__init__`
[[src](https://github.com/evennia/evennia/blob/master/evennia/typeclasses/models.py#L174)]

```python
__init__(self, *args, **kwargs)
```


 > This is the main function of the typeclass system -
 > to dynamically re-apply a class based on the
 > db_typeclass_path rather than use the one in the model.




 - **date_created**
 - **db**
 - **db_attributes**
 - **db_obj**
 - **db_player**
 - **db_tags**
 - **dbid**
 - **dbref**
 - **desc**
 - **interval**
 - **is_active**
 - **key**
 - **lock_storage**
 - **name**
 - **ndb**
 - **obj**
 - **object**
 - **persistent**
 - **pk**
 - **player**
 - **repeats**
 - **start_delay**
 - **typeclass_path**



### ValidateIdmapperCache.at_first_save
[[src](https://github.com/evennia/evennia/blob/master/evennia/scripts/scripts.py#L431)]

```python
at_first_save(self)
```


 > This is called after very first time this object is saved.
 > Generally, you don't need to overload this, but only the hooks
 > called by this method.

### ValidateIdmapperCache.at_init
[[src](https://github.com/evennia/evennia/blob/master/evennia/scripts/scripts.py#L341)]

```python
at_init(self)
```


 > called when typeclass re-caches. Usually not used for scripts.

### ValidateIdmapperCache.at_repeat
[[src](https://github.com/evennia/evennia/blob/master/evennia/scripts/scripts.py#L575)]

```python
at_repeat(self)
```


 > Called every ~5 mins

### ValidateIdmapperCache.at_script_creation
[[src](https://github.com/evennia/evennia/blob/master/evennia/scripts/scripts.py#L569)]

```python
at_script_creation(self)
```




### ValidateIdmapperCache.at_server_reload
[[src](https://github.com/evennia/evennia/blob/master/evennia/scripts/scripts.py#L511)]

```python
at_server_reload(self)
```


 > This hook is called whenever the server is shutting down for
 > restart/reboot. If you want to, for example, save non-persistent
 > properties across a restart, this is the place to do it.

### ValidateIdmapperCache.at_server_shutdown
[[src](https://github.com/evennia/evennia/blob/master/evennia/scripts/scripts.py#L519)]

```python
at_server_shutdown(self)
```


 > This hook is called whenever the server is shutting down fully
 > (i.e. not for a restart).

### ValidateIdmapperCache.at_start
[[src](https://github.com/evennia/evennia/blob/master/evennia/scripts/scripts.py#L489)]

```python
at_start(self)
```


 > Called whenever the script is started, which for persistent
 > scripts is at least once every server start. It will also be called
 > when starting again after a pause (such as after a server reload)

### ValidateIdmapperCache.at_stop
[[src](https://github.com/evennia/evennia/blob/master/evennia/scripts/scripts.py#L504)]

```python
at_stop(self)
```


 > Called whenever when it's time for this script to stop
 > (either because is_valid returned False or it runs out of iterations)

### ValidateIdmapperCache.force_repeat
[[src](https://github.com/evennia/evennia/blob/master/evennia/scripts/scripts.py#L310)]

```python
force_repeat(self)
```


 > Fire a premature triggering of the script callback. This
 > will reset the timer and count down repeats as if the script
 > had fired normally.

### ValidateIdmapperCache.is_valid
[[src](https://github.com/evennia/evennia/blob/master/evennia/scripts/scripts.py#L481)]

```python
is_valid(self)
```


 > Is called to check if the script is valid to run at this time.
 > Should return a boolean. The method is assumed to collect all needed
 > information from its related self.obj.

### ValidateIdmapperCache.pause
[[src](https://github.com/evennia/evennia/blob/master/evennia/scripts/scripts.py#L280)]

```python
pause(self)
```


 > This stops a running script and stores its active state.
 > It WILL NOT call that at_stop() hook.

### ValidateIdmapperCache.remaining_repeats
[[src](https://github.com/evennia/evennia/blob/master/evennia/scripts/scripts.py#L209)]

```python
remaining_repeats(self)
```


 > Get the number of returning repeats. Returns None if unlimited repeats.

### ValidateIdmapperCache.start
[[src](https://github.com/evennia/evennia/blob/master/evennia/scripts/scripts.py#L215)]

```python
start(self, force_restart=False)
```


 > Called every time the script is started (for
 > persistent scripts, this is usually once every server start)

 > force_restart - if True, will always restart the script, regardless
  of if it has started before.

 > returns 0 or 1 to indicated the script has been started or not.
  Used in counting.

### ValidateIdmapperCache.stop
[[src](https://github.com/evennia/evennia/blob/master/evennia/scripts/scripts.py#L257)]

```python
stop(self, kill=False)
```


 > Called to stop the script from running.
 > This also deletes the script.

 > kill - don't call finishing hooks.

### ValidateIdmapperCache.time_until_next_repeat
[[src](https://github.com/evennia/evennia/blob/master/evennia/scripts/scripts.py#L193)]

```python
time_until_next_repeat(self)
```


 > Returns the time in seconds until the script will be
 > run again. If this is not a stepping script, returns None.
 > This is not used in any way by the script's stepping
 > system; it's only here for the user to be able to
 > check in on their scripts and when they will next be run.

### ValidateIdmapperCache.unpause
[[src](https://github.com/evennia/evennia/blob/master/evennia/scripts/scripts.py#L294)]

```python
unpause(self)
```


 > Restart a paused script. This WILL call the at_start() hook.



-------------------

## ValidateScripts
[[src](https://github.com/evennia/evennia/blob/master/evennia/scripts/scripts.py#L582)]


 > Check script validation regularly

### `__init__`
[[src](https://github.com/evennia/evennia/blob/master/evennia/typeclasses/models.py#L174)]

```python
__init__(self, *args, **kwargs)
```


 > This is the main function of the typeclass system -
 > to dynamically re-apply a class based on the
 > db_typeclass_path rather than use the one in the model.




 - **date_created**
 - **db**
 - **db_attributes**
 - **db_obj**
 - **db_player**
 - **db_tags**
 - **dbid**
 - **dbref**
 - **desc**
 - **interval**
 - **is_active**
 - **key**
 - **lock_storage**
 - **name**
 - **ndb**
 - **obj**
 - **object**
 - **persistent**
 - **pk**
 - **player**
 - **repeats**
 - **start_delay**
 - **typeclass_path**



### ValidateScripts.at_first_save
[[src](https://github.com/evennia/evennia/blob/master/evennia/scripts/scripts.py#L431)]

```python
at_first_save(self)
```


 > This is called after very first time this object is saved.
 > Generally, you don't need to overload this, but only the hooks
 > called by this method.

### ValidateScripts.at_init
[[src](https://github.com/evennia/evennia/blob/master/evennia/scripts/scripts.py#L341)]

```python
at_init(self)
```


 > called when typeclass re-caches. Usually not used for scripts.

### ValidateScripts.at_repeat
[[src](https://github.com/evennia/evennia/blob/master/evennia/scripts/scripts.py#L591)]

```python
at_repeat(self)
```


 > called every hour

### ValidateScripts.at_script_creation
[[src](https://github.com/evennia/evennia/blob/master/evennia/scripts/scripts.py#L584)]

```python
at_script_creation(self)
```


 > Setup the script

### ValidateScripts.at_server_reload
[[src](https://github.com/evennia/evennia/blob/master/evennia/scripts/scripts.py#L511)]

```python
at_server_reload(self)
```


 > This hook is called whenever the server is shutting down for
 > restart/reboot. If you want to, for example, save non-persistent
 > properties across a restart, this is the place to do it.

### ValidateScripts.at_server_shutdown
[[src](https://github.com/evennia/evennia/blob/master/evennia/scripts/scripts.py#L519)]

```python
at_server_shutdown(self)
```


 > This hook is called whenever the server is shutting down fully
 > (i.e. not for a restart).

### ValidateScripts.at_start
[[src](https://github.com/evennia/evennia/blob/master/evennia/scripts/scripts.py#L489)]

```python
at_start(self)
```


 > Called whenever the script is started, which for persistent
 > scripts is at least once every server start. It will also be called
 > when starting again after a pause (such as after a server reload)

### ValidateScripts.at_stop
[[src](https://github.com/evennia/evennia/blob/master/evennia/scripts/scripts.py#L504)]

```python
at_stop(self)
```


 > Called whenever when it's time for this script to stop
 > (either because is_valid returned False or it runs out of iterations)

### ValidateScripts.force_repeat
[[src](https://github.com/evennia/evennia/blob/master/evennia/scripts/scripts.py#L310)]

```python
force_repeat(self)
```


 > Fire a premature triggering of the script callback. This
 > will reset the timer and count down repeats as if the script
 > had fired normally.

### ValidateScripts.is_valid
[[src](https://github.com/evennia/evennia/blob/master/evennia/scripts/scripts.py#L481)]

```python
is_valid(self)
```


 > Is called to check if the script is valid to run at this time.
 > Should return a boolean. The method is assumed to collect all needed
 > information from its related self.obj.

### ValidateScripts.pause
[[src](https://github.com/evennia/evennia/blob/master/evennia/scripts/scripts.py#L280)]

```python
pause(self)
```


 > This stops a running script and stores its active state.
 > It WILL NOT call that at_stop() hook.

### ValidateScripts.remaining_repeats
[[src](https://github.com/evennia/evennia/blob/master/evennia/scripts/scripts.py#L209)]

```python
remaining_repeats(self)
```


 > Get the number of returning repeats. Returns None if unlimited repeats.

### ValidateScripts.start
[[src](https://github.com/evennia/evennia/blob/master/evennia/scripts/scripts.py#L215)]

```python
start(self, force_restart=False)
```


 > Called every time the script is started (for
 > persistent scripts, this is usually once every server start)

 > force_restart - if True, will always restart the script, regardless
  of if it has started before.

 > returns 0 or 1 to indicated the script has been started or not.
  Used in counting.

### ValidateScripts.stop
[[src](https://github.com/evennia/evennia/blob/master/evennia/scripts/scripts.py#L257)]

```python
stop(self, kill=False)
```


 > Called to stop the script from running.
 > This also deletes the script.

 > kill - don't call finishing hooks.

### ValidateScripts.time_until_next_repeat
[[src](https://github.com/evennia/evennia/blob/master/evennia/scripts/scripts.py#L193)]

```python
time_until_next_repeat(self)
```


 > Returns the time in seconds until the script will be
 > run again. If this is not a stepping script, returns None.
 > This is not used in any way by the script's stepping
 > system; it's only here for the user to be able to
 > check in on their scripts and when they will next be run.

### ValidateScripts.unpause
[[src](https://github.com/evennia/evennia/blob/master/evennia/scripts/scripts.py#L294)]

```python
unpause(self)
```


 > Restart a paused script. This WILL call the at_start() hook.





