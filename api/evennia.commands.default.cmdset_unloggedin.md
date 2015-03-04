
**Source:** [evennia/commands/default/cmdset_unloggedin.py#L0](https://github.com/evennia/evennia/blob/master/evennia/commands/default/cmdset_unloggedin.py#L0) | **[^up](evennia.commands.default)**

-------------------

> This module describes the unlogged state of the default game.
> The setting STATE_UNLOGGED should be set to the python path
> of the state instance in this module.

-------------------

**Module functions**



-------------------

 **Module classes**

- object (_builtin_)
  - [CmdSet](evennia.commands.cmdset#cmdset)
    - _**[UnloggedinCmdSet](evennia.commands.default.cmdset_unloggedin#unloggedincmdset)**_

_(classes found in this module are **bold**)_

-------------------



-------------------

## UnloggedinCmdSet

**Source:** [evennia/commands/default/cmdset_unloggedin.py#L10](https://github.com/evennia/evennia/blob/master/evennia/commands/default/cmdset_unloggedin.py#L10)

> Sets up the unlogged cmdset.

### `__init__`

```python
__init__(self, cmdsetobj=None, key=None)
```
**Source:** [evennia/commands/cmdset.py#L143](https://github.com/evennia/evennia/blob/master/evennia/commands/cmdset.py#L143)

> Creates a new CmdSet instance.
> 
> cmdsetobj - this is the database object to which this particular
>   instance of cmdset is related. It is often a character but
>   may also be a regular object.





### UnloggedinCmdSet.at_cmdset_creation

```python
at_cmdset_creation(self)
```
**Source:** [evennia/commands/default/cmdset_unloggedin.py#L17](https://github.com/evennia/evennia/blob/master/evennia/commands/default/cmdset_unloggedin.py#L17)

> Populate the cmdset





