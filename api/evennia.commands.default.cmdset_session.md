
**Source:** [evennia/commands/default/cmdset_session.py#L0](https://github.com/evennia/evennia/blob/master/evennia/commands/default/cmdset_session.py#L0) | **[^up](evennia.commands.default)**

-------------------

> This module stores session-level commands.

-------------------

**Module functions**



-------------------

 **Module classes**

- object (_builtin_)
  - [CmdSet](evennia.commands.cmdset#cmdset)
    - _**[SessionCmdSet](evennia.commands.default.cmdset_session#sessioncmdset)**_

_(classes found in this module are **bold**)_

-------------------



-------------------

## SessionCmdSet

**Source:** [evennia/commands/default/cmdset_session.py#L7](https://github.com/evennia/evennia/blob/master/evennia/commands/default/cmdset_session.py#L7)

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





### SessionCmdSet.at_cmdset_creation

```python
at_cmdset_creation(self)
```
**Source:** [evennia/commands/default/cmdset_session.py#L14](https://github.com/evennia/evennia/blob/master/evennia/commands/default/cmdset_session.py#L14)

> Populate the cmdset





