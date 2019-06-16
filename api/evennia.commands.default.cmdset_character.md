
**Source:** [evennia/commands/default/cmdset_character.py#L0](https://github.com/evennia/evennia/blob/master/evennia/commands/default/cmdset_character.py#L0) | **[^up](evennia.commands.default)**

-------------------

This module ties together all the commands default Character objects have
available (i.e. IC commands). Note that some commands, such as
communication-commands are instead put on the account level, in the
Account cmdset. Account commands remain available also to Characters.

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
    - _**[CharacterCmdSet](evennia.commands.default.cmdset_character#charactercmdset)**_

-------------------

*No functions found.*

-------------------

## CharacterCmdSet
[[src](https://github.com/evennia/evennia/blob/master/evennia/commands/default/cmdset_character.py#L13)]


 *Implements the default command set.*



### CharacterCmdSet.`__init__`
[[src](https://github.com/evennia/evennia/blob/master/evennia/commands/cmdset.py#L165)]

```python
__init__(self, cmdsetobj=None, key=None)
```


 *Creates a new CmdSet instance.*

#### Args:
 - **cmdsetobj** (Session, Account, Object, optional):  This is the database object
  to which this particular instance of cmdset is related. It
  is often a character but may also be a regular object, Account
  or Session.
 - **key** (str, optional):  The idenfier for this cmdset. This
  helps if wanting to selectively remov cmdsets.





### CharacterCmdSet.at_cmdset_creation
[[src](https://github.com/evennia/evennia/blob/master/evennia/commands/default/cmdset_character.py#L20)]

```python
at_cmdset_creation(self)
```


 *Populates the cmdset*





