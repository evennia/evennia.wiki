
----------------
|[evennia/scripts/scripts.py#L0](https://github.com/evennia/evennia/blob/master/evennia/scripts/scripts.py#L0) | **[^up](evennia.scripts)** |
----------------

(_**bold**_ classes are found in this module)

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

-------------------

> This module contains the base Script class that all
> scripts are inheriting from.
> 
> It also defines a few common scripts.

-------------------

## CheckSessions

--------
|[evennia/scripts/scripts.py#L545](https://github.com/evennia/evennia/blob/master/evennia/scripts/scripts.py#L545)|
--------

> Check sessions regularly.

### `__init__`

```python
__init__(self, *args, **kwargs)
```
--------
|[evennia/typeclasses/models.py#L174](https://github.com/evennia/evennia/blob/master/evennia/typeclasses/models.py#L174)|
--------

> This is the main function of the typeclass system -
> to dynamically re-apply a class based on the
> db_typeclass_path rather than use the one in the model.





### CheckSessions.at_first_save

```python
at_first_save(self)
```
--------
|[evennia/scripts/scripts.py#L431](https://github.com/evennia/evennia/blob/master/evennia/scripts/scripts.py#L431)|
--------

> This is called after very first time this object is saved.
> Generally, you don't need to overload this, but only the hooks
> called by this method.

### CheckSessions.at_init

```python
at_init(self)
```
--------
|[evennia/scripts/scripts.py#L341](https://github.com/evennia/evennia/blob/master/evennia/scripts/scripts.py#L341)|
--------

> called when typeclass re-caches. Usually not used for scripts.

### CheckSessions.at_repeat

```python
at_repeat(self)
```
--------
|[evennia/scripts/scripts.py#L554](https://github.com/evennia/evennia/blob/master/evennia/scripts/scripts.py#L554)|
--------

> called every 60 seconds

### CheckSessions.at_script_creation

```python
at_script_creation(self)
```
--------
|[evennia/scripts/scripts.py#L547](https://github.com/evennia/evennia/blob/master/evennia/scripts/scripts.py#L547)|
--------

> Setup the script

### CheckSessions.at_server_reload

```python
at_server_reload(self)
```
--------
|[evennia/scripts/scripts.py#L511](https://github.com/evennia/evennia/blob/master/evennia/scripts/scripts.py#L511)|
--------

> This hook is called whenever the server is shutting down for
> restart/reboot. If you want to, for example, save non-persistent
> properties across a restart, this is the place to do it.

### CheckSessions.at_server_shutdown

```python
at_server_shutdown(self)
```
--------
|[evennia/scripts/scripts.py#L519](https://github.com/evennia/evennia/blob/master/evennia/scripts/scripts.py#L519)|
--------

> This hook is called whenever the server is shutting down fully
> (i.e. not for a restart).

### CheckSessions.at_start

```python
at_start(self)
```
--------
|[evennia/scripts/scripts.py#L489](https://github.com/evennia/evennia/blob/master/evennia/scripts/scripts.py#L489)|
--------

> Called whenever the script is started, which for persistent
> scripts is at least once every server start. It will also be called
> when starting again after a pause (such as after a server reload)

### CheckSessions.at_stop

```python
at_stop(self)
```
--------
|[evennia/scripts/scripts.py#L504](https://github.com/evennia/evennia/blob/master/evennia/scripts/scripts.py#L504)|
--------

> Called whenever when it's time for this script to stop
> (either because is_valid returned False or it runs out of iterations)

### CheckSessions.force_repeat

```python
force_repeat(self)
```
--------
|[evennia/scripts/scripts.py#L310](https://github.com/evennia/evennia/blob/master/evennia/scripts/scripts.py#L310)|
--------

> Fire a premature triggering of the script callback. This
> will reset the timer and count down repeats as if the script
> had fired normally.

### CheckSessions.is_valid

```python
is_valid(self)
```
--------
|[evennia/scripts/scripts.py#L481](https://github.com/evennia/evennia/blob/master/evennia/scripts/scripts.py#L481)|
--------

> Is called to check if the script is valid to run at this time.
> Should return a boolean. The method is assumed to collect all needed
> information from its related self.obj.

### CheckSessions.pause

```python
pause(self)
```
--------
|[evennia/scripts/scripts.py#L280](https://github.com/evennia/evennia/blob/master/evennia/scripts/scripts.py#L280)|
--------

> This stops a running script and stores its active state.
> It WILL NOT call that at_stop() hook.

### CheckSessions.remaining_repeats

```python
remaining_repeats(self)
```
--------
|[evennia/scripts/scripts.py#L209](https://github.com/evennia/evennia/blob/master/evennia/scripts/scripts.py#L209)|
--------

> Get the number of returning repeats. Returns None if unlimited repeats.

### CheckSessions.start

```python
start(self, force_restart=False)
```
--------
|[evennia/scripts/scripts.py#L215](https://github.com/evennia/evennia/blob/master/evennia/scripts/scripts.py#L215)|
--------

> Called every time the script is started (for
> persistent scripts, this is usually once every server start)
> 
> force_restart - if True, will always restart the script, regardless
>   of if it has started before.
> 
> returns 0 or 1 to indicated the script has been started or not.
>   Used in counting.

### CheckSessions.stop

```python
stop(self, kill=False)
```
--------
|[evennia/scripts/scripts.py#L257](https://github.com/evennia/evennia/blob/master/evennia/scripts/scripts.py#L257)|
--------

> Called to stop the script from running.
> This also deletes the script.
> 
> kill - don't call finishing hooks.

### CheckSessions.time_until_next_repeat

```python
time_until_next_repeat(self)
```
--------
|[evennia/scripts/scripts.py#L193](https://github.com/evennia/evennia/blob/master/evennia/scripts/scripts.py#L193)|
--------

> Returns the time in seconds until the script will be
> run again. If this is not a stepping script, returns None.
> This is not used in any way by the script's stepping
> system; it's only here for the user to be able to
> check in on their scripts and when they will next be run.

### CheckSessions.unpause

```python
unpause(self)
```
--------
|[evennia/scripts/scripts.py#L294](https://github.com/evennia/evennia/blob/master/evennia/scripts/scripts.py#L294)|
--------

> Restart a paused script. This WILL call the at_start() hook.



-------------------

## DefaultScript

--------
|[evennia/scripts/scripts.py#L349](https://github.com/evennia/evennia/blob/master/evennia/scripts/scripts.py#L349)|
--------

> This is the base TypeClass for all Scripts. Scripts describe events,
> timers and states in game, they can have a time component or describe
> a state that changes under certain conditions.
> 
> Script API:
> 
> * Available properties (only available on initiated Typeclass objects)
> 
> key (string) - name of object
> name (string)- same as key
> aliases (list of strings) - aliases to the object. Will be saved to
> database as AliasDB entries but returned as strings.
> dbref (int, read-only) - unique #id-number. Also "id" can be used.
> date_created (string) - time stamp of object creation
> permissions (list of strings) - list of permission strings
> 
> desc (string)      - optional description of script, shown in listings
> obj (Object)       - optional object that this script is connected to
>   and acts on (set automatically
>   by obj.scripts.add())
> interval (int)     - how often script should run, in seconds.
>   <=0 turns off ticker
> start_delay (bool) - if the script should start repeating right
>   away or wait self.interval seconds
> repeats (int)      - how many times the script should repeat before
>   stopping. <=0 means infinite repeats
> persistent (bool)  - if script should survive a server shutdown or not
> is_active (bool)   - if script is currently running
> 
> * Handlers
> 
> locks - lock-handler: use locks.add() to add new lock strings
> db - attribute-handler: store/retrieve database attributes on this
>   self.db.myattr=val, val=self.db.myattr
> ndb - non-persistent attribute handler: same as db but does not
>   create a database entry when storing data
> 
> * Helper methods
> 
> start() - start script (this usually happens automatically at creation
>   and obj.script.add() etc)
> stop()  - stop script, and delete it
> pause() - put the script on hold, until unpause() is called. If script
>   is persistent, the pause state will survive a shutdown.
> unpause() - restart a previously paused script. The script will
>   continue as if it was never paused.
> force_repeat() - force-step the script, regardless of how much remains
>   until next step. This counts like a normal firing in all ways.
> time_until_next_repeat() - if a timed script (interval>0), returns
>   time until next tick
> remaining_repeats() - number of repeats remaining, if limited
> 
> * Hook methods
> 
> at_script_creation() - called only once, when an object of this
>   class is first created.
> is_valid() - is called to check if the script is valid to be running
>   at the current time. If is_valid() returns False, the
>   running script is stopped and removed from the game. You
>   can use this to check state changes (i.e. an script
>   tracking some combat stats at regular intervals is only
>   valid to run while there is actual combat going on).
>   at_start() - Called every time the script is started, which for
>   persistent scripts is at least once every server start.
>   Note that this is unaffected by self.delay_start, which
>   only delays the first call to at_repeat(). It will also
>   be called after a pause, to allow for setting up the script.
>   at_repeat() - Called every self.interval seconds. It will be called
>   immediately upon launch unless self.delay_start is True,
>   which will delay the first call of this method by
>   self.interval seconds. If self.interval<=0, this method
>   will never be called.
>   at_stop() - Called as the script object is stopped and is about to
>   be removed from the game, e.g. because is_valid()
>   returned False or self.stop() was called manually.
>   at_server_reload() - Called when server reloads. Can be used to save
>   temporary variables you want should survive a reload.
>   at_server_shutdown() - called at a full server shutdown.

### `__init__`

```python
__init__(self, *args, **kwargs)
```
--------
|[evennia/typeclasses/models.py#L174](https://github.com/evennia/evennia/blob/master/evennia/typeclasses/models.py#L174)|
--------

> This is the main function of the typeclass system -
> to dynamically re-apply a class based on the
> db_typeclass_path rather than use the one in the model.





### DefaultScript.at_first_save

```python
at_first_save(self)
```
--------
|[evennia/scripts/scripts.py#L431](https://github.com/evennia/evennia/blob/master/evennia/scripts/scripts.py#L431)|
--------

> This is called after very first time this object is saved.
> Generally, you don't need to overload this, but only the hooks
> called by this method.

### DefaultScript.at_init

```python
at_init(self)
```
--------
|[evennia/scripts/scripts.py#L341](https://github.com/evennia/evennia/blob/master/evennia/scripts/scripts.py#L341)|
--------

> called when typeclass re-caches. Usually not used for scripts.

### DefaultScript.at_repeat

```python
at_repeat(self)
```
--------
|[evennia/scripts/scripts.py#L497](https://github.com/evennia/evennia/blob/master/evennia/scripts/scripts.py#L497)|
--------

> Called repeatedly if this Script is set to repeat
> regularly.

### DefaultScript.at_script_creation

```python
at_script_creation(self)
```
--------
|[evennia/scripts/scripts.py#L475](https://github.com/evennia/evennia/blob/master/evennia/scripts/scripts.py#L475)|
--------

> Only called once, by the create function.

### DefaultScript.at_server_reload

```python
at_server_reload(self)
```
--------
|[evennia/scripts/scripts.py#L511](https://github.com/evennia/evennia/blob/master/evennia/scripts/scripts.py#L511)|
--------

> This hook is called whenever the server is shutting down for
> restart/reboot. If you want to, for example, save non-persistent
> properties across a restart, this is the place to do it.

### DefaultScript.at_server_shutdown

```python
at_server_shutdown(self)
```
--------
|[evennia/scripts/scripts.py#L519](https://github.com/evennia/evennia/blob/master/evennia/scripts/scripts.py#L519)|
--------

> This hook is called whenever the server is shutting down fully
> (i.e. not for a restart).

### DefaultScript.at_start

```python
at_start(self)
```
--------
|[evennia/scripts/scripts.py#L489](https://github.com/evennia/evennia/blob/master/evennia/scripts/scripts.py#L489)|
--------

> Called whenever the script is started, which for persistent
> scripts is at least once every server start. It will also be called
> when starting again after a pause (such as after a server reload)

### DefaultScript.at_stop

```python
at_stop(self)
```
--------
|[evennia/scripts/scripts.py#L504](https://github.com/evennia/evennia/blob/master/evennia/scripts/scripts.py#L504)|
--------

> Called whenever when it's time for this script to stop
> (either because is_valid returned False or it runs out of iterations)

### DefaultScript.force_repeat

```python
force_repeat(self)
```
--------
|[evennia/scripts/scripts.py#L310](https://github.com/evennia/evennia/blob/master/evennia/scripts/scripts.py#L310)|
--------

> Fire a premature triggering of the script callback. This
> will reset the timer and count down repeats as if the script
> had fired normally.

### DefaultScript.is_valid

```python
is_valid(self)
```
--------
|[evennia/scripts/scripts.py#L481](https://github.com/evennia/evennia/blob/master/evennia/scripts/scripts.py#L481)|
--------

> Is called to check if the script is valid to run at this time.
> Should return a boolean. The method is assumed to collect all needed
> information from its related self.obj.

### DefaultScript.pause

```python
pause(self)
```
--------
|[evennia/scripts/scripts.py#L280](https://github.com/evennia/evennia/blob/master/evennia/scripts/scripts.py#L280)|
--------

> This stops a running script and stores its active state.
> It WILL NOT call that at_stop() hook.

### DefaultScript.remaining_repeats

```python
remaining_repeats(self)
```
--------
|[evennia/scripts/scripts.py#L209](https://github.com/evennia/evennia/blob/master/evennia/scripts/scripts.py#L209)|
--------

> Get the number of returning repeats. Returns None if unlimited repeats.

### DefaultScript.start

```python
start(self, force_restart=False)
```
--------
|[evennia/scripts/scripts.py#L215](https://github.com/evennia/evennia/blob/master/evennia/scripts/scripts.py#L215)|
--------

> Called every time the script is started (for
> persistent scripts, this is usually once every server start)
> 
> force_restart - if True, will always restart the script, regardless
>   of if it has started before.
> 
> returns 0 or 1 to indicated the script has been started or not.
>   Used in counting.

### DefaultScript.stop

```python
stop(self, kill=False)
```
--------
|[evennia/scripts/scripts.py#L257](https://github.com/evennia/evennia/blob/master/evennia/scripts/scripts.py#L257)|
--------

> Called to stop the script from running.
> This also deletes the script.
> 
> kill - don't call finishing hooks.

### DefaultScript.time_until_next_repeat

```python
time_until_next_repeat(self)
```
--------
|[evennia/scripts/scripts.py#L193](https://github.com/evennia/evennia/blob/master/evennia/scripts/scripts.py#L193)|
--------

> Returns the time in seconds until the script will be
> run again. If this is not a stepping script, returns None.
> This is not used in any way by the script's stepping
> system; it's only here for the user to be able to
> check in on their scripts and when they will next be run.

### DefaultScript.unpause

```python
unpause(self)
```
--------
|[evennia/scripts/scripts.py#L294](https://github.com/evennia/evennia/blob/master/evennia/scripts/scripts.py#L294)|
--------

> Restart a paused script. This WILL call the at_start() hook.



-------------------

## DoNothing

--------
|[evennia/scripts/scripts.py#L529](https://github.com/evennia/evennia/blob/master/evennia/scripts/scripts.py#L529)|
--------

> An script that does nothing. Used as default fallback.

### `__init__`

```python
__init__(self, *args, **kwargs)
```
--------
|[evennia/typeclasses/models.py#L174](https://github.com/evennia/evennia/blob/master/evennia/typeclasses/models.py#L174)|
--------

> This is the main function of the typeclass system -
> to dynamically re-apply a class based on the
> db_typeclass_path rather than use the one in the model.





### DoNothing.at_first_save

```python
at_first_save(self)
```
--------
|[evennia/scripts/scripts.py#L431](https://github.com/evennia/evennia/blob/master/evennia/scripts/scripts.py#L431)|
--------

> This is called after very first time this object is saved.
> Generally, you don't need to overload this, but only the hooks
> called by this method.

### DoNothing.at_init

```python
at_init(self)
```
--------
|[evennia/scripts/scripts.py#L341](https://github.com/evennia/evennia/blob/master/evennia/scripts/scripts.py#L341)|
--------

> called when typeclass re-caches. Usually not used for scripts.

### DoNothing.at_repeat

```python
at_repeat(self)
```
--------
|[evennia/scripts/scripts.py#L497](https://github.com/evennia/evennia/blob/master/evennia/scripts/scripts.py#L497)|
--------

> Called repeatedly if this Script is set to repeat
> regularly.

### DoNothing.at_script_creation

```python
at_script_creation(self)
```
--------
|[evennia/scripts/scripts.py#L531](https://github.com/evennia/evennia/blob/master/evennia/scripts/scripts.py#L531)|
--------

> Setup the script

### DoNothing.at_server_reload

```python
at_server_reload(self)
```
--------
|[evennia/scripts/scripts.py#L511](https://github.com/evennia/evennia/blob/master/evennia/scripts/scripts.py#L511)|
--------

> This hook is called whenever the server is shutting down for
> restart/reboot. If you want to, for example, save non-persistent
> properties across a restart, this is the place to do it.

### DoNothing.at_server_shutdown

```python
at_server_shutdown(self)
```
--------
|[evennia/scripts/scripts.py#L519](https://github.com/evennia/evennia/blob/master/evennia/scripts/scripts.py#L519)|
--------

> This hook is called whenever the server is shutting down fully
> (i.e. not for a restart).

### DoNothing.at_start

```python
at_start(self)
```
--------
|[evennia/scripts/scripts.py#L489](https://github.com/evennia/evennia/blob/master/evennia/scripts/scripts.py#L489)|
--------

> Called whenever the script is started, which for persistent
> scripts is at least once every server start. It will also be called
> when starting again after a pause (such as after a server reload)

### DoNothing.at_stop

```python
at_stop(self)
```
--------
|[evennia/scripts/scripts.py#L504](https://github.com/evennia/evennia/blob/master/evennia/scripts/scripts.py#L504)|
--------

> Called whenever when it's time for this script to stop
> (either because is_valid returned False or it runs out of iterations)

### DoNothing.force_repeat

```python
force_repeat(self)
```
--------
|[evennia/scripts/scripts.py#L310](https://github.com/evennia/evennia/blob/master/evennia/scripts/scripts.py#L310)|
--------

> Fire a premature triggering of the script callback. This
> will reset the timer and count down repeats as if the script
> had fired normally.

### DoNothing.is_valid

```python
is_valid(self)
```
--------
|[evennia/scripts/scripts.py#L481](https://github.com/evennia/evennia/blob/master/evennia/scripts/scripts.py#L481)|
--------

> Is called to check if the script is valid to run at this time.
> Should return a boolean. The method is assumed to collect all needed
> information from its related self.obj.

### DoNothing.pause

```python
pause(self)
```
--------
|[evennia/scripts/scripts.py#L280](https://github.com/evennia/evennia/blob/master/evennia/scripts/scripts.py#L280)|
--------

> This stops a running script and stores its active state.
> It WILL NOT call that at_stop() hook.

### DoNothing.remaining_repeats

```python
remaining_repeats(self)
```
--------
|[evennia/scripts/scripts.py#L209](https://github.com/evennia/evennia/blob/master/evennia/scripts/scripts.py#L209)|
--------

> Get the number of returning repeats. Returns None if unlimited repeats.

### DoNothing.start

```python
start(self, force_restart=False)
```
--------
|[evennia/scripts/scripts.py#L215](https://github.com/evennia/evennia/blob/master/evennia/scripts/scripts.py#L215)|
--------

> Called every time the script is started (for
> persistent scripts, this is usually once every server start)
> 
> force_restart - if True, will always restart the script, regardless
>   of if it has started before.
> 
> returns 0 or 1 to indicated the script has been started or not.
>   Used in counting.

### DoNothing.stop

```python
stop(self, kill=False)
```
--------
|[evennia/scripts/scripts.py#L257](https://github.com/evennia/evennia/blob/master/evennia/scripts/scripts.py#L257)|
--------

> Called to stop the script from running.
> This also deletes the script.
> 
> kill - don't call finishing hooks.

### DoNothing.time_until_next_repeat

```python
time_until_next_repeat(self)
```
--------
|[evennia/scripts/scripts.py#L193](https://github.com/evennia/evennia/blob/master/evennia/scripts/scripts.py#L193)|
--------

> Returns the time in seconds until the script will be
> run again. If this is not a stepping script, returns None.
> This is not used in any way by the script's stepping
> system; it's only here for the user to be able to
> check in on their scripts and when they will next be run.

### DoNothing.unpause

```python
unpause(self)
```
--------
|[evennia/scripts/scripts.py#L294](https://github.com/evennia/evennia/blob/master/evennia/scripts/scripts.py#L294)|
--------

> Restart a paused script. This WILL call the at_start() hook.



-------------------

## ExtendedLoopingCall

--------
|[evennia/scripts/scripts.py#L24](https://github.com/evennia/evennia/blob/master/evennia/scripts/scripts.py#L24)|
--------

> LoopingCall that can start at a delay different
> than self.interval.





### ExtendedLoopingCall.force_repeat

```python
force_repeat(self)
```
--------
|[evennia/scripts/scripts.py#L90](https://github.com/evennia/evennia/blob/master/evennia/scripts/scripts.py#L90)|
--------

> Force-fire the callback

### ExtendedLoopingCall.next_call_time

```python
next_call_time(self)
```
--------
|[evennia/scripts/scripts.py#L99](https://github.com/evennia/evennia/blob/master/evennia/scripts/scripts.py#L99)|
--------

> Return the time in seconds until the next call. This takes
> start_delay into account.

### ExtendedLoopingCall.start

```python
start(self, interval, now=True, start_delay=None, count_start=0)
```
--------
|[evennia/scripts/scripts.py#L32](https://github.com/evennia/evennia/blob/master/evennia/scripts/scripts.py#L32)|
--------

> Start running function every interval seconds.
> 
> This overloads the LoopingCall default by offering
> the start_delay keyword and ability to repeat.
> 
> start_delay: The number of seconds before starting.
>   If None, wait interval seconds. Only
>   valid is now is False.
> repeat_start: the task will track how many times it has run.
>   this will change where it starts counting from.
>   Note that as opposed to Twisted's inbuild
>   counter, this will count also if force_repeat()
>   was called (so it will not just count the number
>   of interval seconds since start).



-------------------

## ScriptBase

--------
|[evennia/scripts/scripts.py#L112](https://github.com/evennia/evennia/blob/master/evennia/scripts/scripts.py#L112)|
--------

> Base class for scripts. Don't inherit from this, inherit
> from the class 'Script'  instead.

### `__init__`

```python
__init__(self, *args, **kwargs)
```
--------
|[evennia/typeclasses/models.py#L174](https://github.com/evennia/evennia/blob/master/evennia/typeclasses/models.py#L174)|
--------

> This is the main function of the typeclass system -
> to dynamically re-apply a class based on the
> db_typeclass_path rather than use the one in the model.





### ScriptBase.at_init

```python
at_init(self)
```
--------
|[evennia/scripts/scripts.py#L341](https://github.com/evennia/evennia/blob/master/evennia/scripts/scripts.py#L341)|
--------

> called when typeclass re-caches. Usually not used for scripts.

### ScriptBase.at_repeat

```python
at_repeat(self)
```
--------
|[evennia/scripts/scripts.py#L337](https://github.com/evennia/evennia/blob/master/evennia/scripts/scripts.py#L337)|
--------

> placeholder

### ScriptBase.at_script_creation

```python
at_script_creation(self)
```
--------
|[evennia/scripts/scripts.py#L321](https://github.com/evennia/evennia/blob/master/evennia/scripts/scripts.py#L321)|
--------

> placeholder

### ScriptBase.at_start

```python
at_start(self)
```
--------
|[evennia/scripts/scripts.py#L329](https://github.com/evennia/evennia/blob/master/evennia/scripts/scripts.py#L329)|
--------

> placeholder.

### ScriptBase.at_stop

```python
at_stop(self)
```
--------
|[evennia/scripts/scripts.py#L333](https://github.com/evennia/evennia/blob/master/evennia/scripts/scripts.py#L333)|
--------

> placeholder

### ScriptBase.force_repeat

```python
force_repeat(self)
```
--------
|[evennia/scripts/scripts.py#L310](https://github.com/evennia/evennia/blob/master/evennia/scripts/scripts.py#L310)|
--------

> Fire a premature triggering of the script callback. This
> will reset the timer and count down repeats as if the script
> had fired normally.

### ScriptBase.is_valid

```python
is_valid(self)
```
--------
|[evennia/scripts/scripts.py#L325](https://github.com/evennia/evennia/blob/master/evennia/scripts/scripts.py#L325)|
--------

> placeholder

### ScriptBase.pause

```python
pause(self)
```
--------
|[evennia/scripts/scripts.py#L280](https://github.com/evennia/evennia/blob/master/evennia/scripts/scripts.py#L280)|
--------

> This stops a running script and stores its active state.
> It WILL NOT call that at_stop() hook.

### ScriptBase.remaining_repeats

```python
remaining_repeats(self)
```
--------
|[evennia/scripts/scripts.py#L209](https://github.com/evennia/evennia/blob/master/evennia/scripts/scripts.py#L209)|
--------

> Get the number of returning repeats. Returns None if unlimited repeats.

### ScriptBase.start

```python
start(self, force_restart=False)
```
--------
|[evennia/scripts/scripts.py#L215](https://github.com/evennia/evennia/blob/master/evennia/scripts/scripts.py#L215)|
--------

> Called every time the script is started (for
> persistent scripts, this is usually once every server start)
> 
> force_restart - if True, will always restart the script, regardless
>   of if it has started before.
> 
> returns 0 or 1 to indicated the script has been started or not.
>   Used in counting.

### ScriptBase.stop

```python
stop(self, kill=False)
```
--------
|[evennia/scripts/scripts.py#L257](https://github.com/evennia/evennia/blob/master/evennia/scripts/scripts.py#L257)|
--------

> Called to stop the script from running.
> This also deletes the script.
> 
> kill - don't call finishing hooks.

### ScriptBase.time_until_next_repeat

```python
time_until_next_repeat(self)
```
--------
|[evennia/scripts/scripts.py#L193](https://github.com/evennia/evennia/blob/master/evennia/scripts/scripts.py#L193)|
--------

> Returns the time in seconds until the script will be
> run again. If this is not a stepping script, returns None.
> This is not used in any way by the script's stepping
> system; it's only here for the user to be able to
> check in on their scripts and when they will next be run.

### ScriptBase.unpause

```python
unpause(self)
```
--------
|[evennia/scripts/scripts.py#L294](https://github.com/evennia/evennia/blob/master/evennia/scripts/scripts.py#L294)|
--------

> Restart a paused script. This WILL call the at_start() hook.



-------------------

## Store

--------
|[evennia/scripts/scripts.py#L537](https://github.com/evennia/evennia/blob/master/evennia/scripts/scripts.py#L537)|
--------

> Simple storage script

### `__init__`

```python
__init__(self, *args, **kwargs)
```
--------
|[evennia/typeclasses/models.py#L174](https://github.com/evennia/evennia/blob/master/evennia/typeclasses/models.py#L174)|
--------

> This is the main function of the typeclass system -
> to dynamically re-apply a class based on the
> db_typeclass_path rather than use the one in the model.





### Store.at_first_save

```python
at_first_save(self)
```
--------
|[evennia/scripts/scripts.py#L431](https://github.com/evennia/evennia/blob/master/evennia/scripts/scripts.py#L431)|
--------

> This is called after very first time this object is saved.
> Generally, you don't need to overload this, but only the hooks
> called by this method.

### Store.at_init

```python
at_init(self)
```
--------
|[evennia/scripts/scripts.py#L341](https://github.com/evennia/evennia/blob/master/evennia/scripts/scripts.py#L341)|
--------

> called when typeclass re-caches. Usually not used for scripts.

### Store.at_repeat

```python
at_repeat(self)
```
--------
|[evennia/scripts/scripts.py#L497](https://github.com/evennia/evennia/blob/master/evennia/scripts/scripts.py#L497)|
--------

> Called repeatedly if this Script is set to repeat
> regularly.

### Store.at_script_creation

```python
at_script_creation(self)
```
--------
|[evennia/scripts/scripts.py#L539](https://github.com/evennia/evennia/blob/master/evennia/scripts/scripts.py#L539)|
--------

> Setup the script

### Store.at_server_reload

```python
at_server_reload(self)
```
--------
|[evennia/scripts/scripts.py#L511](https://github.com/evennia/evennia/blob/master/evennia/scripts/scripts.py#L511)|
--------

> This hook is called whenever the server is shutting down for
> restart/reboot. If you want to, for example, save non-persistent
> properties across a restart, this is the place to do it.

### Store.at_server_shutdown

```python
at_server_shutdown(self)
```
--------
|[evennia/scripts/scripts.py#L519](https://github.com/evennia/evennia/blob/master/evennia/scripts/scripts.py#L519)|
--------

> This hook is called whenever the server is shutting down fully
> (i.e. not for a restart).

### Store.at_start

```python
at_start(self)
```
--------
|[evennia/scripts/scripts.py#L489](https://github.com/evennia/evennia/blob/master/evennia/scripts/scripts.py#L489)|
--------

> Called whenever the script is started, which for persistent
> scripts is at least once every server start. It will also be called
> when starting again after a pause (such as after a server reload)

### Store.at_stop

```python
at_stop(self)
```
--------
|[evennia/scripts/scripts.py#L504](https://github.com/evennia/evennia/blob/master/evennia/scripts/scripts.py#L504)|
--------

> Called whenever when it's time for this script to stop
> (either because is_valid returned False or it runs out of iterations)

### Store.force_repeat

```python
force_repeat(self)
```
--------
|[evennia/scripts/scripts.py#L310](https://github.com/evennia/evennia/blob/master/evennia/scripts/scripts.py#L310)|
--------

> Fire a premature triggering of the script callback. This
> will reset the timer and count down repeats as if the script
> had fired normally.

### Store.is_valid

```python
is_valid(self)
```
--------
|[evennia/scripts/scripts.py#L481](https://github.com/evennia/evennia/blob/master/evennia/scripts/scripts.py#L481)|
--------

> Is called to check if the script is valid to run at this time.
> Should return a boolean. The method is assumed to collect all needed
> information from its related self.obj.

### Store.pause

```python
pause(self)
```
--------
|[evennia/scripts/scripts.py#L280](https://github.com/evennia/evennia/blob/master/evennia/scripts/scripts.py#L280)|
--------

> This stops a running script and stores its active state.
> It WILL NOT call that at_stop() hook.

### Store.remaining_repeats

```python
remaining_repeats(self)
```
--------
|[evennia/scripts/scripts.py#L209](https://github.com/evennia/evennia/blob/master/evennia/scripts/scripts.py#L209)|
--------

> Get the number of returning repeats. Returns None if unlimited repeats.

### Store.start

```python
start(self, force_restart=False)
```
--------
|[evennia/scripts/scripts.py#L215](https://github.com/evennia/evennia/blob/master/evennia/scripts/scripts.py#L215)|
--------

> Called every time the script is started (for
> persistent scripts, this is usually once every server start)
> 
> force_restart - if True, will always restart the script, regardless
>   of if it has started before.
> 
> returns 0 or 1 to indicated the script has been started or not.
>   Used in counting.

### Store.stop

```python
stop(self, kill=False)
```
--------
|[evennia/scripts/scripts.py#L257](https://github.com/evennia/evennia/blob/master/evennia/scripts/scripts.py#L257)|
--------

> Called to stop the script from running.
> This also deletes the script.
> 
> kill - don't call finishing hooks.

### Store.time_until_next_repeat

```python
time_until_next_repeat(self)
```
--------
|[evennia/scripts/scripts.py#L193](https://github.com/evennia/evennia/blob/master/evennia/scripts/scripts.py#L193)|
--------

> Returns the time in seconds until the script will be
> run again. If this is not a stepping script, returns None.
> This is not used in any way by the script's stepping
> system; it's only here for the user to be able to
> check in on their scripts and when they will next be run.

### Store.unpause

```python
unpause(self)
```
--------
|[evennia/scripts/scripts.py#L294](https://github.com/evennia/evennia/blob/master/evennia/scripts/scripts.py#L294)|
--------

> Restart a paused script. This WILL call the at_start() hook.



-------------------

## ValidateChannelHandler

--------
|[evennia/scripts/scripts.py#L597](https://github.com/evennia/evennia/blob/master/evennia/scripts/scripts.py#L597)|
--------

> Update the channelhandler to make sure it's in sync.

### `__init__`

```python
__init__(self, *args, **kwargs)
```
--------
|[evennia/typeclasses/models.py#L174](https://github.com/evennia/evennia/blob/master/evennia/typeclasses/models.py#L174)|
--------

> This is the main function of the typeclass system -
> to dynamically re-apply a class based on the
> db_typeclass_path rather than use the one in the model.





### ValidateChannelHandler.at_first_save

```python
at_first_save(self)
```
--------
|[evennia/scripts/scripts.py#L431](https://github.com/evennia/evennia/blob/master/evennia/scripts/scripts.py#L431)|
--------

> This is called after very first time this object is saved.
> Generally, you don't need to overload this, but only the hooks
> called by this method.

### ValidateChannelHandler.at_init

```python
at_init(self)
```
--------
|[evennia/scripts/scripts.py#L341](https://github.com/evennia/evennia/blob/master/evennia/scripts/scripts.py#L341)|
--------

> called when typeclass re-caches. Usually not used for scripts.

### ValidateChannelHandler.at_repeat

```python
at_repeat(self)
```
--------
|[evennia/scripts/scripts.py#L606](https://github.com/evennia/evennia/blob/master/evennia/scripts/scripts.py#L606)|
--------

> called every hour+

### ValidateChannelHandler.at_script_creation

```python
at_script_creation(self)
```
--------
|[evennia/scripts/scripts.py#L599](https://github.com/evennia/evennia/blob/master/evennia/scripts/scripts.py#L599)|
--------

> Setup the script

### ValidateChannelHandler.at_server_reload

```python
at_server_reload(self)
```
--------
|[evennia/scripts/scripts.py#L511](https://github.com/evennia/evennia/blob/master/evennia/scripts/scripts.py#L511)|
--------

> This hook is called whenever the server is shutting down for
> restart/reboot. If you want to, for example, save non-persistent
> properties across a restart, this is the place to do it.

### ValidateChannelHandler.at_server_shutdown

```python
at_server_shutdown(self)
```
--------
|[evennia/scripts/scripts.py#L519](https://github.com/evennia/evennia/blob/master/evennia/scripts/scripts.py#L519)|
--------

> This hook is called whenever the server is shutting down fully
> (i.e. not for a restart).

### ValidateChannelHandler.at_start

```python
at_start(self)
```
--------
|[evennia/scripts/scripts.py#L489](https://github.com/evennia/evennia/blob/master/evennia/scripts/scripts.py#L489)|
--------

> Called whenever the script is started, which for persistent
> scripts is at least once every server start. It will also be called
> when starting again after a pause (such as after a server reload)

### ValidateChannelHandler.at_stop

```python
at_stop(self)
```
--------
|[evennia/scripts/scripts.py#L504](https://github.com/evennia/evennia/blob/master/evennia/scripts/scripts.py#L504)|
--------

> Called whenever when it's time for this script to stop
> (either because is_valid returned False or it runs out of iterations)

### ValidateChannelHandler.force_repeat

```python
force_repeat(self)
```
--------
|[evennia/scripts/scripts.py#L310](https://github.com/evennia/evennia/blob/master/evennia/scripts/scripts.py#L310)|
--------

> Fire a premature triggering of the script callback. This
> will reset the timer and count down repeats as if the script
> had fired normally.

### ValidateChannelHandler.is_valid

```python
is_valid(self)
```
--------
|[evennia/scripts/scripts.py#L481](https://github.com/evennia/evennia/blob/master/evennia/scripts/scripts.py#L481)|
--------

> Is called to check if the script is valid to run at this time.
> Should return a boolean. The method is assumed to collect all needed
> information from its related self.obj.

### ValidateChannelHandler.pause

```python
pause(self)
```
--------
|[evennia/scripts/scripts.py#L280](https://github.com/evennia/evennia/blob/master/evennia/scripts/scripts.py#L280)|
--------

> This stops a running script and stores its active state.
> It WILL NOT call that at_stop() hook.

### ValidateChannelHandler.remaining_repeats

```python
remaining_repeats(self)
```
--------
|[evennia/scripts/scripts.py#L209](https://github.com/evennia/evennia/blob/master/evennia/scripts/scripts.py#L209)|
--------

> Get the number of returning repeats. Returns None if unlimited repeats.

### ValidateChannelHandler.start

```python
start(self, force_restart=False)
```
--------
|[evennia/scripts/scripts.py#L215](https://github.com/evennia/evennia/blob/master/evennia/scripts/scripts.py#L215)|
--------

> Called every time the script is started (for
> persistent scripts, this is usually once every server start)
> 
> force_restart - if True, will always restart the script, regardless
>   of if it has started before.
> 
> returns 0 or 1 to indicated the script has been started or not.
>   Used in counting.

### ValidateChannelHandler.stop

```python
stop(self, kill=False)
```
--------
|[evennia/scripts/scripts.py#L257](https://github.com/evennia/evennia/blob/master/evennia/scripts/scripts.py#L257)|
--------

> Called to stop the script from running.
> This also deletes the script.
> 
> kill - don't call finishing hooks.

### ValidateChannelHandler.time_until_next_repeat

```python
time_until_next_repeat(self)
```
--------
|[evennia/scripts/scripts.py#L193](https://github.com/evennia/evennia/blob/master/evennia/scripts/scripts.py#L193)|
--------

> Returns the time in seconds until the script will be
> run again. If this is not a stepping script, returns None.
> This is not used in any way by the script's stepping
> system; it's only here for the user to be able to
> check in on their scripts and when they will next be run.

### ValidateChannelHandler.unpause

```python
unpause(self)
```
--------
|[evennia/scripts/scripts.py#L294](https://github.com/evennia/evennia/blob/master/evennia/scripts/scripts.py#L294)|
--------

> Restart a paused script. This WILL call the at_start() hook.



-------------------

## ValidateIdmapperCache

--------
|[evennia/scripts/scripts.py#L565](https://github.com/evennia/evennia/blob/master/evennia/scripts/scripts.py#L565)|
--------

> Check memory use of idmapper cache

### `__init__`

```python
__init__(self, *args, **kwargs)
```
--------
|[evennia/typeclasses/models.py#L174](https://github.com/evennia/evennia/blob/master/evennia/typeclasses/models.py#L174)|
--------

> This is the main function of the typeclass system -
> to dynamically re-apply a class based on the
> db_typeclass_path rather than use the one in the model.





### ValidateIdmapperCache.at_first_save

```python
at_first_save(self)
```
--------
|[evennia/scripts/scripts.py#L431](https://github.com/evennia/evennia/blob/master/evennia/scripts/scripts.py#L431)|
--------

> This is called after very first time this object is saved.
> Generally, you don't need to overload this, but only the hooks
> called by this method.

### ValidateIdmapperCache.at_init

```python
at_init(self)
```
--------
|[evennia/scripts/scripts.py#L341](https://github.com/evennia/evennia/blob/master/evennia/scripts/scripts.py#L341)|
--------

> called when typeclass re-caches. Usually not used for scripts.

### ValidateIdmapperCache.at_repeat

```python
at_repeat(self)
```
--------
|[evennia/scripts/scripts.py#L575](https://github.com/evennia/evennia/blob/master/evennia/scripts/scripts.py#L575)|
--------

> Called every ~5 mins

### ValidateIdmapperCache.at_script_creation

```python
at_script_creation(self)
```
--------
|[evennia/scripts/scripts.py#L569](https://github.com/evennia/evennia/blob/master/evennia/scripts/scripts.py#L569)|
--------

> 

### ValidateIdmapperCache.at_server_reload

```python
at_server_reload(self)
```
--------
|[evennia/scripts/scripts.py#L511](https://github.com/evennia/evennia/blob/master/evennia/scripts/scripts.py#L511)|
--------

> This hook is called whenever the server is shutting down for
> restart/reboot. If you want to, for example, save non-persistent
> properties across a restart, this is the place to do it.

### ValidateIdmapperCache.at_server_shutdown

```python
at_server_shutdown(self)
```
--------
|[evennia/scripts/scripts.py#L519](https://github.com/evennia/evennia/blob/master/evennia/scripts/scripts.py#L519)|
--------

> This hook is called whenever the server is shutting down fully
> (i.e. not for a restart).

### ValidateIdmapperCache.at_start

```python
at_start(self)
```
--------
|[evennia/scripts/scripts.py#L489](https://github.com/evennia/evennia/blob/master/evennia/scripts/scripts.py#L489)|
--------

> Called whenever the script is started, which for persistent
> scripts is at least once every server start. It will also be called
> when starting again after a pause (such as after a server reload)

### ValidateIdmapperCache.at_stop

```python
at_stop(self)
```
--------
|[evennia/scripts/scripts.py#L504](https://github.com/evennia/evennia/blob/master/evennia/scripts/scripts.py#L504)|
--------

> Called whenever when it's time for this script to stop
> (either because is_valid returned False or it runs out of iterations)

### ValidateIdmapperCache.force_repeat

```python
force_repeat(self)
```
--------
|[evennia/scripts/scripts.py#L310](https://github.com/evennia/evennia/blob/master/evennia/scripts/scripts.py#L310)|
--------

> Fire a premature triggering of the script callback. This
> will reset the timer and count down repeats as if the script
> had fired normally.

### ValidateIdmapperCache.is_valid

```python
is_valid(self)
```
--------
|[evennia/scripts/scripts.py#L481](https://github.com/evennia/evennia/blob/master/evennia/scripts/scripts.py#L481)|
--------

> Is called to check if the script is valid to run at this time.
> Should return a boolean. The method is assumed to collect all needed
> information from its related self.obj.

### ValidateIdmapperCache.pause

```python
pause(self)
```
--------
|[evennia/scripts/scripts.py#L280](https://github.com/evennia/evennia/blob/master/evennia/scripts/scripts.py#L280)|
--------

> This stops a running script and stores its active state.
> It WILL NOT call that at_stop() hook.

### ValidateIdmapperCache.remaining_repeats

```python
remaining_repeats(self)
```
--------
|[evennia/scripts/scripts.py#L209](https://github.com/evennia/evennia/blob/master/evennia/scripts/scripts.py#L209)|
--------

> Get the number of returning repeats. Returns None if unlimited repeats.

### ValidateIdmapperCache.start

```python
start(self, force_restart=False)
```
--------
|[evennia/scripts/scripts.py#L215](https://github.com/evennia/evennia/blob/master/evennia/scripts/scripts.py#L215)|
--------

> Called every time the script is started (for
> persistent scripts, this is usually once every server start)
> 
> force_restart - if True, will always restart the script, regardless
>   of if it has started before.
> 
> returns 0 or 1 to indicated the script has been started or not.
>   Used in counting.

### ValidateIdmapperCache.stop

```python
stop(self, kill=False)
```
--------
|[evennia/scripts/scripts.py#L257](https://github.com/evennia/evennia/blob/master/evennia/scripts/scripts.py#L257)|
--------

> Called to stop the script from running.
> This also deletes the script.
> 
> kill - don't call finishing hooks.

### ValidateIdmapperCache.time_until_next_repeat

```python
time_until_next_repeat(self)
```
--------
|[evennia/scripts/scripts.py#L193](https://github.com/evennia/evennia/blob/master/evennia/scripts/scripts.py#L193)|
--------

> Returns the time in seconds until the script will be
> run again. If this is not a stepping script, returns None.
> This is not used in any way by the script's stepping
> system; it's only here for the user to be able to
> check in on their scripts and when they will next be run.

### ValidateIdmapperCache.unpause

```python
unpause(self)
```
--------
|[evennia/scripts/scripts.py#L294](https://github.com/evennia/evennia/blob/master/evennia/scripts/scripts.py#L294)|
--------

> Restart a paused script. This WILL call the at_start() hook.



-------------------

## ValidateScripts

--------
|[evennia/scripts/scripts.py#L582](https://github.com/evennia/evennia/blob/master/evennia/scripts/scripts.py#L582)|
--------

> Check script validation regularly

### `__init__`

```python
__init__(self, *args, **kwargs)
```
--------
|[evennia/typeclasses/models.py#L174](https://github.com/evennia/evennia/blob/master/evennia/typeclasses/models.py#L174)|
--------

> This is the main function of the typeclass system -
> to dynamically re-apply a class based on the
> db_typeclass_path rather than use the one in the model.





### ValidateScripts.at_first_save

```python
at_first_save(self)
```
--------
|[evennia/scripts/scripts.py#L431](https://github.com/evennia/evennia/blob/master/evennia/scripts/scripts.py#L431)|
--------

> This is called after very first time this object is saved.
> Generally, you don't need to overload this, but only the hooks
> called by this method.

### ValidateScripts.at_init

```python
at_init(self)
```
--------
|[evennia/scripts/scripts.py#L341](https://github.com/evennia/evennia/blob/master/evennia/scripts/scripts.py#L341)|
--------

> called when typeclass re-caches. Usually not used for scripts.

### ValidateScripts.at_repeat

```python
at_repeat(self)
```
--------
|[evennia/scripts/scripts.py#L591](https://github.com/evennia/evennia/blob/master/evennia/scripts/scripts.py#L591)|
--------

> called every hour

### ValidateScripts.at_script_creation

```python
at_script_creation(self)
```
--------
|[evennia/scripts/scripts.py#L584](https://github.com/evennia/evennia/blob/master/evennia/scripts/scripts.py#L584)|
--------

> Setup the script

### ValidateScripts.at_server_reload

```python
at_server_reload(self)
```
--------
|[evennia/scripts/scripts.py#L511](https://github.com/evennia/evennia/blob/master/evennia/scripts/scripts.py#L511)|
--------

> This hook is called whenever the server is shutting down for
> restart/reboot. If you want to, for example, save non-persistent
> properties across a restart, this is the place to do it.

### ValidateScripts.at_server_shutdown

```python
at_server_shutdown(self)
```
--------
|[evennia/scripts/scripts.py#L519](https://github.com/evennia/evennia/blob/master/evennia/scripts/scripts.py#L519)|
--------

> This hook is called whenever the server is shutting down fully
> (i.e. not for a restart).

### ValidateScripts.at_start

```python
at_start(self)
```
--------
|[evennia/scripts/scripts.py#L489](https://github.com/evennia/evennia/blob/master/evennia/scripts/scripts.py#L489)|
--------

> Called whenever the script is started, which for persistent
> scripts is at least once every server start. It will also be called
> when starting again after a pause (such as after a server reload)

### ValidateScripts.at_stop

```python
at_stop(self)
```
--------
|[evennia/scripts/scripts.py#L504](https://github.com/evennia/evennia/blob/master/evennia/scripts/scripts.py#L504)|
--------

> Called whenever when it's time for this script to stop
> (either because is_valid returned False or it runs out of iterations)

### ValidateScripts.force_repeat

```python
force_repeat(self)
```
--------
|[evennia/scripts/scripts.py#L310](https://github.com/evennia/evennia/blob/master/evennia/scripts/scripts.py#L310)|
--------

> Fire a premature triggering of the script callback. This
> will reset the timer and count down repeats as if the script
> had fired normally.

### ValidateScripts.is_valid

```python
is_valid(self)
```
--------
|[evennia/scripts/scripts.py#L481](https://github.com/evennia/evennia/blob/master/evennia/scripts/scripts.py#L481)|
--------

> Is called to check if the script is valid to run at this time.
> Should return a boolean. The method is assumed to collect all needed
> information from its related self.obj.

### ValidateScripts.pause

```python
pause(self)
```
--------
|[evennia/scripts/scripts.py#L280](https://github.com/evennia/evennia/blob/master/evennia/scripts/scripts.py#L280)|
--------

> This stops a running script and stores its active state.
> It WILL NOT call that at_stop() hook.

### ValidateScripts.remaining_repeats

```python
remaining_repeats(self)
```
--------
|[evennia/scripts/scripts.py#L209](https://github.com/evennia/evennia/blob/master/evennia/scripts/scripts.py#L209)|
--------

> Get the number of returning repeats. Returns None if unlimited repeats.

### ValidateScripts.start

```python
start(self, force_restart=False)
```
--------
|[evennia/scripts/scripts.py#L215](https://github.com/evennia/evennia/blob/master/evennia/scripts/scripts.py#L215)|
--------

> Called every time the script is started (for
> persistent scripts, this is usually once every server start)
> 
> force_restart - if True, will always restart the script, regardless
>   of if it has started before.
> 
> returns 0 or 1 to indicated the script has been started or not.
>   Used in counting.

### ValidateScripts.stop

```python
stop(self, kill=False)
```
--------
|[evennia/scripts/scripts.py#L257](https://github.com/evennia/evennia/blob/master/evennia/scripts/scripts.py#L257)|
--------

> Called to stop the script from running.
> This also deletes the script.
> 
> kill - don't call finishing hooks.

### ValidateScripts.time_until_next_repeat

```python
time_until_next_repeat(self)
```
--------
|[evennia/scripts/scripts.py#L193](https://github.com/evennia/evennia/blob/master/evennia/scripts/scripts.py#L193)|
--------

> Returns the time in seconds until the script will be
> run again. If this is not a stepping script, returns None.
> This is not used in any way by the script's stepping
> system; it's only here for the user to be able to
> check in on their scripts and when they will next be run.

### ValidateScripts.unpause

```python
unpause(self)
```
--------
|[evennia/scripts/scripts.py#L294](https://github.com/evennia/evennia/blob/master/evennia/scripts/scripts.py#L294)|
--------

> Restart a paused script. This WILL call the at_start() hook.





