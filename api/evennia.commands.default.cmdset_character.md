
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

### CharacterCmdSet.`__init__`
[[src](https://github.com/evennia/evennia/blob/master/evennia/commands/cmdset.py#L143)]

```python
`__init__`(self, cmdsetobj=None, key=None)
```


 > Creates a new CmdSet instance.

 > cmdsetobj - this is the database object to which this particular
  instance of cmdset is related. It is often a character but
  may also be a regular object.







### CharacterCmdSet.at_cmdset_creation
[[src](https://github.com/evennia/evennia/blob/master/evennia/commands/default/cmdset_character.py#L20)]

```python
at_cmdset_creation(self)
```


 > Populates the cmdset





