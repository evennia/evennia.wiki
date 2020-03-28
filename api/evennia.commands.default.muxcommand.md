
**Source:** [evennia/commands/default/muxcommand.py#L0](https://github.com/evennia/evennia/blob/master/evennia/commands/default/muxcommand.py#L0) | **[^up](evennia.commands.default)**

-------------------

The command template for the default MUX-style command set. There
is also an Account/OOC version that makes sure caller is an Account object.

-------------------

**Module global variables**

*No variables found.*

-------------------

**Module functions**

*No functions in this module.*

-------------------

 **Module classes** (classes defined in this module are _**bold**_)

- object
  - [Command](evennia.commands.command#command)
    - _**[MuxCommand](evennia.commands.default.muxcommand#muxcommand)**_
      - _**[MuxAccountCommand](evennia.commands.default.muxcommand#muxaccountcommand)**_

-------------------

*No functions found.*

-------------------

## MuxAccountCommand
[[src](https://github.com/evennia/evennia/blob/master/evennia/commands/default/muxcommand.py#L261)]


 *This is an on-Account version of the MuxCommand. Since these commands sit*
 *on Accounts rather than on Characters/Objects, we need to check*
 *this in the parser.*

 *Account commands are available also when puppeting a Character, it's*
 *just that they are applied with a lower priority and are always*
 *available, also when disconnected from a character (i.e. "ooc").*

 *This class makes sure that caller is always an Account object, while*
 *creating a new property "character" that is set only if a*
 *character is actually attached to this Account and Session.*



### MuxAccountCommand.`__init__`
[[src](https://github.com/evennia/evennia/blob/master/evennia/commands/command.py#L175)]

```python
__init__(self, **kwargs)
```


 *The lockhandler works the same as for objects.*
 *optional kwargs will be set as properties on the Command at runtime,*
 *overloading evential same-named class properties.*







-------------------

## MuxCommand
[[src](https://github.com/evennia/evennia/blob/master/evennia/commands/default/muxcommand.py#L13)]


 *This sets up the basis for a MUX command. The idea*
 *is that most other Mux-related commands should just*
 *inherit from this and don't have to implement much*
 *parsing of their own unless they do something particularly*
 *advanced.*

 *Note that the class's __doc__ string (this text) is*
 *used by Evennia to create the automatic help entry for*
 *the command, so make sure to document consistently here.*



### MuxCommand.`__init__`
[[src](https://github.com/evennia/evennia/blob/master/evennia/commands/command.py#L175)]

```python
__init__(self, **kwargs)
```


 *The lockhandler works the same as for objects.*
 *optional kwargs will be set as properties on the Command at runtime,*
 *overloading evential same-named class properties.*









