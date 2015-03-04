
----------------
|[evennia/utils/gametime.py#L0](https://github.com/evennia/evennia/blob/master/evennia/utils/gametime.py#L0) | **[^up](evennia.utils)** |
----------------

(_**bold**_ classes are found in this module)

   - [ScriptBase](evennia.scripts.scripts#scriptbase)
     - [DefaultScript](evennia.scripts.scripts#defaultscript)
       - _**[GameTime](evennia.utils.gametime#gametime)**_

-------------------

> The gametime module handles the global passage of time in the mud.
> 
> It also supplies some useful methods to convert between
> in-mud time and real-world time as well allows to get the
> total runtime of the server and the current uptime.

-------------------

## GameTime

--------
|[evennia/utils/gametime.py#L43](https://github.com/evennia/evennia/blob/master/evennia/utils/gametime.py#L43)|
--------

> This script repeatedly saves server times so
> it can be retrieved after server downtime.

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





### GameTime.at_repeat

```python
at_repeat(self)
```
--------
|[evennia/utils/gametime.py#L60](https://github.com/evennia/evennia/blob/master/evennia/utils/gametime.py#L60)|
--------

> Called every minute to update the timers.

### GameTime.at_script_creation

```python
at_script_creation(self)
```
--------
|[evennia/utils/gametime.py#L48](https://github.com/evennia/evennia/blob/master/evennia/utils/gametime.py#L48)|
--------

> Setup the script

### GameTime.at_start

```python
at_start(self)
```
--------
|[evennia/utils/gametime.py#L67](https://github.com/evennia/evennia/blob/master/evennia/utils/gametime.py#L67)|
--------

> This is called once every server restart.
> We reset the up time and load the relevant
> times.





