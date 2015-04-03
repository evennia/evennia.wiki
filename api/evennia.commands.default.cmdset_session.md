
**Source:** [evennia/commands/default/cmdset_session.py#L0](https://github.com/evennia/evennia/blob/master/evennia/commands/default/cmdset_session.py#L0) | **[^up](evennia.commands.default)**

-------------------

This module stores session-level commands.

-------------------

**Module global variables**

*No variables found.*

-------------------

**Module functions**

*No functions in this module.*

-------------------

 **Module classes** (classes defined in this module are _**bold**_)

- object (_builtin_)
  - [CmdSet](evennia.commands.cmdset#cmdset)
    - _**[SessionCmdSet](evennia.commands.default.cmdset_session#sessioncmdset)**_

-------------------

*No functions found.*

-------------------

## SessionCmdSet
[[src](https://github.com/evennia/evennia/blob/master/evennia/commands/default/cmdset_session.py#L7)]


 > Sets up the unlogged cmdset.



### SessionCmdSet.`__init__`
[[src](https://github.com/evennia/evennia/blob/master/evennia/commands/cmdset.py#L143)]

```python
__init__(self, cmdsetobj=None, key=None)
```


 > Creates a new CmdSet instance.

 > cmdsetobj - this is the database object to which this particular
  instance of cmdset is related. It is often a character but
  may also be a regular object.





### SessionCmdSet.at_cmdset_creation
[[src](https://github.com/evennia/evennia/blob/master/evennia/commands/default/cmdset_session.py#L14)]

```python
at_cmdset_creation(self)
```


 > Populate the cmdset





