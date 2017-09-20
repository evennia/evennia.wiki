
**Source:** [evennia/commands/cmdparser.py#L0](https://github.com/evennia/evennia/blob/master/evennia/commands/cmdparser.py#L0) | **[^up](evennia.commands)**

-------------------

The default command parser. Use your own by assigning
`settings.COMMAND_PARSER` to a Python path to a module containing the
replacing cmdparser function. The replacement parser must accept the
same inputs as the default one.

-------------------

**Module global variables**

*No variables found.*

-------------------

**Module functions**

- [cmdparser](evennia.commands.cmdparser#cmdparser)

-------------------

 **Module classes** (classes defined in this module are _**bold**_)

*No classes in this module.*

-------------------

### cmdparser
[[src](https://github.com/evennia/evennia/blob/master/evennia/commands/cmdparser.py#L18)]

```python
cmdparser(raw_string, cmdset, caller, match_index=None)
```


 > This function is called by the cmdhandler once it has
 > gathered and merged all valid cmdsets valid for this particular parsing.

#### Args:
 - **raw_string** (str):  The unparsed text entered by the caller.
 - **cmdset** (CmdSet):  The merged, currently valid cmdset
 - **caller** (Session, Account or Object):  The caller triggering this parsing.
 - **match_index** (int, optional):  Index to pick a given match in a
  list of same-named command matches. If this is given, it suggests
  this is not the first time this function was called: normally
  the first run resulted in a multimatch, and the index is given
  to select between the results for the second run.

#### Notes:
The cmdparser understand the following command combinations (where
[] marks optional parts.

```
[cmdname[ cmdname2 cmdname3 ...] [the rest]
```

A command may consist of any number of space-separated words of any
length, and contain any character. It may also be empty.

The parser makes use of the cmdset to find command candidates. The
parser return a list of matches. Each match is a tuple with its
first three elements being the parsed cmdname (lower case),
the remaining arguments, and the matched cmdobject from the cmdset.



*No classes found*

