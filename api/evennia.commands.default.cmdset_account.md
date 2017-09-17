
**Source:** [evennia/commands/default/cmdset_account.py#L0](https://github.com/evennia/evennia/blob/master/evennia/commands/default/cmdset_account.py#L0) | **[^up](evennia.commands.default)**

-------------------

This is the cmdset for Account (OOC) commands.  These are
stored on the Account object and should thus be able to handle getting
an Account object as caller rather than a Character.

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
    - _**[AccountCmdSet](evennia.commands.default.cmdset_account#accountcmdset)**_

-------------------

*No functions found.*

-------------------

## AccountCmdSet
[[src](https://github.com/evennia/evennia/blob/master/evennia/commands/default/cmdset_account.py#L17)]


 > Implements the account command set.



### AccountCmdSet.`__init__`
[[src](https://github.com/evennia/evennia/blob/master/evennia/commands/cmdset.py#L165)]

```python
__init__(self, cmdsetobj=None, key=None)
```


 > Creates a new CmdSet instance.

#### Args:
 - **cmdsetobj** (Session, Account, Object, optional):  This is the database object
  to which this particular instance of cmdset is related. It
  is often a character but may also be a regular object, Account
  or Session.
 - **key** (str, optional):  The idenfier for this cmdset. This
  helps if wanting to selectively remov cmdsets.





### AccountCmdSet.at_cmdset_creation
[[src](https://github.com/evennia/evennia/blob/master/evennia/commands/default/cmdset_account.py#L25)]

```python
at_cmdset_creation(self)
```


 > Populates the cmdset





