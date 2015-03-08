
**Source:** [evennia/commands/default/cmdset_unloggedin.py#L0](https://github.com/evennia/evennia/blob/master/evennia/commands/default/cmdset_unloggedin.py#L0) | **[^up](evennia.commands.default)**

-------------------

This module describes the unlogged state of the default game.
The setting STATE_UNLOGGED should be set to the python path
of the state instance in this module.

-------------------

**Module global variables**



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
[[src](https://github.com/evennia/evennia/blob/master/evennia/commands/default/cmdset_unloggedin.py#L10)]


 > Sets up the unlogged cmdset.

('UnloggedinCmdSet', '### UnloggedinCmdSet.`__init__`\n[[src](https://github.com/evennia/evennia/blob/master/evennia/commands/cmdset.py#L143)]\n\n```python\n`__init__`(self, cmdsetobj=None, key=None)\n```\n\n\n > Creates a new CmdSet instance.\n\n > cmdsetobj - this is the database object to which this particular\n  instance of cmdset is related. It is often a character but\n  may also be a regular object.\n\n')





### UnloggedinCmdSet.at_cmdset_creation
[[src](https://github.com/evennia/evennia/blob/master/evennia/commands/default/cmdset_unloggedin.py#L17)]

```python
at_cmdset_creation(self)
```


 > Populate the cmdset





