
**Source:** [evennia/commands/default/cmdset_player.py#L0](https://github.com/evennia/evennia/blob/master/evennia/commands/default/cmdset_player.py#L0) | **[^up](evennia.commands.default)**

-------------------

This is the cmdset for Player (OOC) commands.  These are
stored on the Player object and should thus be able to handle getting
a Player object as caller rather than a Character.

Note - in order for session-rerouting (in MULTISESSION_MODE=2) to
function, all commands in this cmdset should use the self.msg()
command method rather than caller.msg().

-------------------

**Module global variables**



-------------------

**Module functions**



-------------------

 **Module classes**

- object (_builtin_)
  - [CmdSet](evennia.commands.cmdset#cmdset)
    - _**[PlayerCmdSet](evennia.commands.default.cmdset_player#playercmdset)**_

_(classes found in this module are **bold**)_

-------------------



-------------------

## PlayerCmdSet
[[src](https://github.com/evennia/evennia/blob/master/evennia/commands/default/cmdset_player.py#L17)]


 > Implements the player command set.

('PlayerCmdSet', '### PlayerCmdSet.`__init__`\n[[src](https://github.com/evennia/evennia/blob/master/evennia/commands/cmdset.py#L143)]\n\n```python\n`__init__`(self, cmdsetobj=None, key=None)\n```\n\n\n > Creates a new CmdSet instance.\n\n > cmdsetobj - this is the database object to which this particular\n  instance of cmdset is related. It is often a character but\n  may also be a regular object.\n\n')





### PlayerCmdSet.at_cmdset_creation
[[src](https://github.com/evennia/evennia/blob/master/evennia/commands/default/cmdset_player.py#L25)]

```python
at_cmdset_creation(self)
```


 > Populates the cmdset





