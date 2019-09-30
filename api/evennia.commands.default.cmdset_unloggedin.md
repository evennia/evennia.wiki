
**Source:** [evennia/commands/default/cmdset_unloggedin.py#L0](https://github.com/evennia/evennia/blob/master/evennia/commands/default/cmdset_unloggedin.py#L0) | **[^up](evennia.commands.default)**

-------------------

This module describes the unlogged state of the default game.
The setting STATE_UNLOGGED should be set to the python path
of the state instance in this module.

-------------------

**Module global variables**

*No variables found.*

-------------------

**Module functions**

*No functions in this module.*

-------------------

 **Module classes** (classes defined in this module are _**bold**_)

- object
  - [CmdSet](evennia.commands.cmdset#cmdset)
    - _**[UnloggedinCmdSet](evennia.commands.default.cmdset_unloggedin#unloggedincmdset)**_

-------------------

*No functions found.*

-------------------

## UnloggedinCmdSet
[[src](https://github.com/evennia/evennia/blob/master/evennia/commands/default/cmdset_unloggedin.py#L10)]


 *Sets up the unlogged cmdset.*



### UnloggedinCmdSet.`__init__`
[[src](https://github.com/evennia/evennia/blob/master/evennia/commands/cmdset.py#L174)]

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









