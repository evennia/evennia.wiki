
**Source:** [evennia/commands/default/cmdset_player.py#L0](https://github.com/evennia/evennia/blob/master/evennia/commands/default/cmdset_player.py#L0) | **[^up](evennia.commands.default)**

-------------------

> This is the cmdset for Player (OOC) commands.  These are
> stored on the Player object and should thus be able to handle getting
> a Player object as caller rather than a Character.
> 
> Note - in order for session-rerouting (in MULTISESSION_MODE=2) to
> function, all commands in this cmdset should use the self.msg()
> command method rather than caller.msg().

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

**Source:** [evennia/commands/default/cmdset_player.py#L17](https://github.com/evennia/evennia/blob/master/evennia/commands/default/cmdset_player.py#L17)

> Implements the player command set.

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





### PlayerCmdSet.at_cmdset_creation

```python
at_cmdset_creation(self)
```
**Source:** [evennia/commands/default/cmdset_player.py#L25](https://github.com/evennia/evennia/blob/master/evennia/commands/default/cmdset_player.py#L25)

> Populates the cmdset





