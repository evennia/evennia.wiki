
**Source:** [evennia/utils/gametime.py#L0](https://github.com/evennia/evennia/blob/master/evennia/utils/gametime.py#L0) | **[^up](evennia.utils)**

-------------------


 > The gametime module handles the global passage of time in the mud.

 > It also supplies some useful methods to convert between
 > in-mud time and real-world time as well allows to get the
 > total runtime of the server and the current uptime.

-------------------

**Module global variables**

- **HOUR**
- **MIN**
- **TIMEFACTOR**
- **REAL_MIN**
- **DAY**
- **WEEK**
- **SERVER_STARTTIME**
- **GAMETIME_SCRIPT_NAME**
- **SERVER_RUNTIME**
- **YEAR**
- **MONTH**

-------------------

**Module functions**

- [gametime](evennia.utils.gametime#gametime)
- [gametime_to_realtime](evennia.utils.gametime#gametime_to_realtime)
- [init_gametime](evennia.utils.gametime#init_gametime)
- [realtime_to_gametime](evennia.utils.gametime#realtime_to_gametime)
- [runtime](evennia.utils.gametime#runtime)
- [save](evennia.utils.gametime#save)
- [uptime](evennia.utils.gametime#uptime)

-------------------

 **Module classes**

- [ScriptBase](evennia.scripts.scripts#scriptbase)
  - [DefaultScript](evennia.scripts.scripts#defaultscript)
    - _**[GameTime](evennia.utils.gametime#gametime)**_

_(classes found in this module are **bold**)_

-------------------

### gametime
[[src](https://github.com/evennia/evennia/blob/master/evennia/utils/gametime.py#L126)]

```python
gametime(format=False)
```


 > Get the total gametime of the server since first start (minus downtimes)


### gametime_to_realtime
[[src](https://github.com/evennia/evennia/blob/master/evennia/utils/gametime.py#L134)]

```python
gametime_to_realtime(secs=0, mins=0, hrs=0, days=0, weeks=0, months=0, yrs=0, \
    format=False)
```


 > This method helps to figure out the real-world time it will take until an
 > in-game time has passed. E.g. if an event should take place a month later
 > in-game, you will be able to find the number of real-world seconds this
 > corresponds to (hint: Interval events deal with real life seconds).

 > Example:
gametime_to_realtime(days=2) -> number of seconds in real life from
  now after which 2 in-game days will have passed.


### init_gametime
[[src](https://github.com/evennia/evennia/blob/master/evennia/utils/gametime.py#L173)]

```python
init_gametime()
```


 > This is called once, when the server starts for the very first time.


### realtime_to_gametime
[[src](https://github.com/evennia/evennia/blob/master/evennia/utils/gametime.py#L153)]

```python
realtime_to_gametime(secs=0, mins=0, hrs=0, days=0, weeks=0, months=0, yrs=0, \
    format=False)
```


 > This method calculates how much in-game time a real-world time
 > interval would correspond to. This is usually a lot less interesting
 > than the other way around.

Example:
  realtime_to_gametime(days=2) -> number of game-world seconds
  corresponding to 2 real days.


### runtime
[[src](https://github.com/evennia/evennia/blob/master/evennia/utils/gametime.py#L112)]

```python
runtime(format=False)
```


 > Get the total runtime of the server since first start (minus downtimes)


### save
[[src](https://github.com/evennia/evennia/blob/master/evennia/utils/gametime.py#L76)]

```python
save()
```


 > Force save of time. This is called by server when shutting down/reloading.


### uptime
[[src](https://github.com/evennia/evennia/blob/master/evennia/utils/gametime.py#L119)]

```python
uptime(format=False)
```


 > Get the current uptime of the server since last reload



-------------------

## GameTime
[[src](https://github.com/evennia/evennia/blob/master/evennia/utils/gametime.py#L43)]


 > This script repeatedly saves server times so
 > it can be retrieved after server downtime.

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



### GameTime.at_repeat
[[src](https://github.com/evennia/evennia/blob/master/evennia/utils/gametime.py#L60)]

```python
at_repeat(self)
```


 > Called every minute to update the timers.

### GameTime.at_script_creation
[[src](https://github.com/evennia/evennia/blob/master/evennia/utils/gametime.py#L48)]

```python
at_script_creation(self)
```


 > Setup the script

### GameTime.at_start
[[src](https://github.com/evennia/evennia/blob/master/evennia/utils/gametime.py#L67)]

```python
at_start(self)
```


 > This is called once every server restart.
 > We reset the up time and load the relevant
 > times.





