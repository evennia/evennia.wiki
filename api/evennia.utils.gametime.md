
**Source:** [evennia/utils/gametime.py#L0](https://github.com/evennia/evennia/blob/master/evennia/utils/gametime.py#L0) | **[^up](evennia.utils)**

-------------------

> The gametime module handles the global passage of time in the mud.
> 
> It also supplies some useful methods to convert between
> in-mud time and real-world time as well allows to get the
> total runtime of the server and the current uptime.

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

```python
gametime(format=False)
```
**Source:** [evennia/utils/gametime.py#L126](https://github.com/evennia/evennia/blob/master/evennia/utils/gametime.py#L126)

> Get the total gametime of the server since first start (minus downtimes)


### gametime_to_realtime

```python
gametime_to_realtime(secs=0, mins=0, hrs=0, days=0, weeks=0, months=0, yrs=0, format=False)
```
**Source:** [evennia/utils/gametime.py#L134](https://github.com/evennia/evennia/blob/master/evennia/utils/gametime.py#L134)

> This method helps to figure out the real-world time it will take until an
> in-game time has passed. E.g. if an event should take place a month later
> in-game, you will be able to find the number of real-world seconds this
> corresponds to (hint: Interval events deal with real life seconds).
> 
> Example:
> gametime_to_realtime(days=2) -> number of seconds in real life from
>   now after which 2 in-game days will have passed.


### init_gametime

```python
init_gametime()
```
**Source:** [evennia/utils/gametime.py#L173](https://github.com/evennia/evennia/blob/master/evennia/utils/gametime.py#L173)

> This is called once, when the server starts for the very first time.


### realtime_to_gametime

```python
realtime_to_gametime(secs=0, mins=0, hrs=0, days=0, weeks=0, months=0, yrs=0, format=False)
```
**Source:** [evennia/utils/gametime.py#L153](https://github.com/evennia/evennia/blob/master/evennia/utils/gametime.py#L153)

> This method calculates how much in-game time a real-world time
> interval would correspond to. This is usually a lot less interesting
> than the other way around.
> 
> Example:
>   realtime_to_gametime(days=2) -> number of game-world seconds
>   corresponding to 2 real days.


### runtime

```python
runtime(format=False)
```
**Source:** [evennia/utils/gametime.py#L112](https://github.com/evennia/evennia/blob/master/evennia/utils/gametime.py#L112)

> Get the total runtime of the server since first start (minus downtimes)


### save

```python
save()
```
**Source:** [evennia/utils/gametime.py#L76](https://github.com/evennia/evennia/blob/master/evennia/utils/gametime.py#L76)

> Force save of time. This is called by server when shutting down/reloading.


### uptime

```python
uptime(format=False)
```
**Source:** [evennia/utils/gametime.py#L119](https://github.com/evennia/evennia/blob/master/evennia/utils/gametime.py#L119)

> Get the current uptime of the server since last reload



-------------------

## GameTime

**Source:** [evennia/utils/gametime.py#L43](https://github.com/evennia/evennia/blob/master/evennia/utils/gametime.py#L43)

> This script repeatedly saves server times so
> it can be retrieved after server downtime.

### `__init__`

```python
__init__(self, *args, **kwargs)
```
**Source:** [evennia/typeclasses/models.py#L174](https://github.com/evennia/evennia/blob/master/evennia/typeclasses/models.py#L174)

> This is the main function of the typeclass system -
> to dynamically re-apply a class based on the
> db_typeclass_path rather than use the one in the model.





### GameTime.at_repeat

```python
at_repeat(self)
```
**Source:** [evennia/utils/gametime.py#L60](https://github.com/evennia/evennia/blob/master/evennia/utils/gametime.py#L60)

> Called every minute to update the timers.

### GameTime.at_script_creation

```python
at_script_creation(self)
```
**Source:** [evennia/utils/gametime.py#L48](https://github.com/evennia/evennia/blob/master/evennia/utils/gametime.py#L48)

> Setup the script

### GameTime.at_start

```python
at_start(self)
```
**Source:** [evennia/utils/gametime.py#L67](https://github.com/evennia/evennia/blob/master/evennia/utils/gametime.py#L67)

> This is called once every server restart.
> We reset the up time and load the relevant
> times.





