
**Source:** [evennia/commands/default/cmdset_session.py#L0](https://github.com/evennia/evennia/blob/master/evennia/commands/default/cmdset_session.py#L0) | **[^up](evennia.commands.default)**

-------------------

This module stores session-level commands.

-------------------

**Module global variables**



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
[[src](https://github.com/evennia/evennia/blob/master/evennia/commands/default/cmdset_session.py#L7)]


 > Sets up the unlogged cmdset.

('SessionCmdSet', '### SessionCmdSet.`__init__`\n[[src](https://github.com/evennia/evennia/blob/master/evennia/commands/cmdset.py#L143)]\n\n```python\n`__init__`(self, cmdsetobj=None, key=None)\n```\n\n\n > Creates a new CmdSet instance.\n\n > cmdsetobj - this is the database object to which this particular\n  instance of cmdset is related. It is often a character but\n  may also be a regular object.\n\n')





### SessionCmdSet.at_cmdset_creation
[[src](https://github.com/evennia/evennia/blob/master/evennia/commands/default/cmdset_session.py#L14)]

```python
at_cmdset_creation(self)
```


 > Populate the cmdset





