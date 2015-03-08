
**Source:** [evennia/commands/default/cmdset_character.py#L0](https://github.com/evennia/evennia/blob/master/evennia/commands/default/cmdset_character.py#L0) | **[^up](evennia.commands.default)**

-------------------

This module ties together all the commands default Character objects have
available (i.e. IC commands). Note that some commands, such as
communication-commands are instead put on the player level, in the
Player cmdset. Player commands remain available also to Characters.

-------------------

**Module global variables**



-------------------

**Module functions**



-------------------

 **Module classes**

- object (_builtin_)
  - [CmdSet](evennia.commands.cmdset#cmdset)
    - _**[CharacterCmdSet](evennia.commands.default.cmdset_character#charactercmdset)**_

_(classes found in this module are **bold**)_

-------------------



-------------------

## CharacterCmdSet
[[src](https://github.com/evennia/evennia/blob/master/evennia/commands/default/cmdset_character.py#L13)]


 > Implements the default command set.

('CharacterCmdSet', '### CharacterCmdSet.`__init__`\n[[src](https://github.com/evennia/evennia/blob/master/evennia/commands/cmdset.py#L143)]\n\n```python\n`__init__`(self, cmdsetobj=None, key=None)\n```\n\n\n > Creates a new CmdSet instance.\n\n > cmdsetobj - this is the database object to which this particular\n  instance of cmdset is related. It is often a character but\n  may also be a regular object.\n\n')





### CharacterCmdSet.at_cmdset_creation
[[src](https://github.com/evennia/evennia/blob/master/evennia/commands/default/cmdset_character.py#L20)]

```python
at_cmdset_creation(self)
```


 > Populates the cmdset





