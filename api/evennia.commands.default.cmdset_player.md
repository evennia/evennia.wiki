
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

*No variables found.*

-------------------

**Module functions**

*No functions in this module.*

-------------------

 **Module classes** (classes defined in this module are _**bold**_)

- object (_builtin_)
  - [CmdSet](evennia.commands.cmdset#cmdset)
    - _**[PlayerCmdSet](evennia.commands.default.cmdset_player#playercmdset)**_

-------------------

*No functions found.*

-------------------

## PlayerCmdSet
[[src](https://github.com/evennia/evennia/blob/master/evennia/commands/default/cmdset_player.py#L17)]


 > Implements the player command set.



### PlayerCmdSet.`__init__`
[[src](https://github.com/evennia/evennia/blob/master/evennia/commands/cmdset.py#L160)]

```python
__init__(self, cmdsetobj=None, key=None)
```


 > Creates a new CmdSet instance.

#### Args:
 - **cmdsetobj** (Session, Player, Object, optional):  This is the database object
  to which this particular instance of cmdset is related. It
  is often a character but may also be a regular object, Player
  or Session.
 - **key** (str, optional):  The idenfier for this cmdset. This
  helps if wanting to selectively remov cmdsets.





### PlayerCmdSet.at_cmdset_creation
[[src](https://github.com/evennia/evennia/blob/master/evennia/commands/default/cmdset_player.py#L25)]

```python
at_cmdset_creation(self)
```


 > Populates the cmdset





