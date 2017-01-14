
**Source:** [evennia/utils/gametime.py#L0](https://github.com/evennia/evennia/blob/master/evennia/utils/gametime.py#L0) | **[^up](evennia.utils)**

-------------------

The gametime module handles the global passage of time in the mud.

It also supplies some useful methods to convert between
in-mud time and real-world time as well allows to get the
total runtime of the server and the current uptime.

-------------------

**Module global variables**

- **SERVER_START_TIME**
- **MIN**
- **GAME_TIME_OFFSET**
- **HOUR**
- **TIMEFACTOR**
- **REAL_MIN**
- **DAY**
- **WEEK**
- **SERVER_RUNTIME**
- **YEAR**
- **MONTH**
- **SERVER_RUNTIME_LAST_UPDATED**

-------------------

**Module functions**

- [gametime](evennia.utils.gametime#gametime)
- [gametime_to_realtime](evennia.utils.gametime#gametime_to_realtime)
- [realtime_to_gametime](evennia.utils.gametime#realtime_to_gametime)
- [reset_gametime](evennia.utils.gametime#reset_gametime)
- [runtime](evennia.utils.gametime#runtime)
- [uptime](evennia.utils.gametime#uptime)

-------------------

 **Module classes** (classes defined in this module are _**bold**_)

- [WeakSharedMemoryModel](evennia.utils.idmapper.models#weaksharedmemorymodel)
  - [ServerConfig](evennia.server.models#serverconfig)

-------------------

### gametime
[[src](https://github.com/evennia/evennia/blob/master/evennia/utils/gametime.py#L110)]

```python
gametime(format=False)
```


 > Get the total gametime of the server since first start (minus downtimes)

#### Args:
 - **format** (bool, optional):  Format into time representation.

#### Returns:
 - **time** (float or tuple):  The gametime or the same time split up
  into time units.


### gametime_to_realtime
[[src](https://github.com/evennia/evennia/blob/master/evennia/utils/gametime.py#L141)]

```python
gametime_to_realtime(secs=0, mins=0, hrs=0, days=0, weeks=0, months=0, yrs=0, \
    format=False)
```


 > This method helps to figure out the real-world time it will take until an
 > in-game time has passed. E.g. if an event should take place a month later
 > in-game, you will be able to find the number of real-world seconds this
 > corresponds to (hint: Interval events deal with real life seconds).

#### Kwargs:
 - **times** (int):  The various components of the time.
 - **format** (bool):  Formatting the output.

#### Returns:
 - **time** (float or tuple):  The realtime difference or the same
  time split up into time units.

#### Example:
  gametime_to_realtime(days=2) -> number of seconds in real life from
  now after which 2 in-game days will have passed.


### realtime_to_gametime
[[src](https://github.com/evennia/evennia/blob/master/evennia/utils/gametime.py#L169)]

```python
realtime_to_gametime(secs=0, mins=0, hrs=0, days=0, weeks=0, months=0, yrs=0, \
    format=False)
```


 > This method calculates how much in-game time a real-world time
 > interval would correspond to. This is usually a lot less
 > interesting than the other way around.

#### Kwargs:
 - **times** (int):  The various components of the time.
 - **format** (bool):  Formatting the output.

#### Returns:
 - **time** (float or tuple):  The gametime difference or the same
  time split up into time units.

#### Example:
realtime_to_gametime(days=2) -> number of game-world seconds
   corresponding to 2 real days.


### reset_gametime
[[src](https://github.com/evennia/evennia/blob/master/evennia/utils/gametime.py#L128)]

```python
reset_gametime()
```


 > Resets the game time to make it start from the current time.


### runtime
[[src](https://github.com/evennia/evennia/blob/master/evennia/utils/gametime.py#L73)]

```python
runtime(format=False)
```


 > Get the total runtime of the server since first start (minus
 > downtimes)

#### Args:
 - **format** (bool, optional):  Format into a time representation.

#### Returns:
 - **time** (float or tuple):  The runtime or the same time split up
  into time units.


### uptime
[[src](https://github.com/evennia/evennia/blob/master/evennia/utils/gametime.py#L92)]

```python
uptime(format=False)
```


 > Get the current uptime of the server since last reload

#### Args:
 - **format** (bool, optional):  Format into time representation.

#### Returns:
 - **time** (float or tuple):  The uptime or the same time split up
  into time units.



*No classes found*

