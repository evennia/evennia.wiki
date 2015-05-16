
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

- [at_multimatch_cmd](evennia.commands.cmdparser#at_multimatch_cmd)
- [at_multimatch_input](evennia.commands.cmdparser#at_multimatch_input)
- [at_search_result](evennia.commands.cmdparser#at_search_result)
- [cmdparser](evennia.commands.cmdparser#cmdparser)

-------------------

 **Module classes** (classes defined in this module are _**bold**_)

*No classes in this module.*

-------------------

### at_multimatch_cmd
[[src](https://github.com/evennia/evennia/blob/master/evennia/commands/cmdparser.py#L276)]

```python
at_multimatch_cmd(caller, matches)
```


 > Format multiple command matches to a useful error.

#### Args:
 - **caller** (Object):  Calling object.
 - **matches** (list):  A list of matchtuples `(num, Command)`.

#### Returns:
 - **formatted** (str):  A nicely formatted string, including
  eventual errors.


### at_multimatch_input
[[src](https://github.com/evennia/evennia/blob/master/evennia/commands/cmdparser.py#L219)]

```python
at_multimatch_input(ostring)
```


 > Parse number-identifiers.

 > This parser will be called by the engine when a user supplies
 > a search term. The search term must be analyzed to determine
 > if the user wants to differentiate between multiple matches
 > (usually found during a previous search).

#### Args:
 - **ostring** (str):  The search criterion. The parser will specifically
  understand input on a form like `2-object` to separate
  multimatches from each other.

#### Returns:
 - **selection** (tuple):   This  is on the form (index, ostring).

#### Notes:
This method should separate out any identifiers from the search
string used to differentiate between same-named objects. The
result should be a tuple (index, search_string) where the index
gives which match among multiple matches should be used (1 being
the lowest number, rather than 0 as in Python).

This will be parsed to (2, "object") and, if applicable, will tell
the engine to pick the second from a list of same-named matches of
objects called "object".

#### Example:
  > look
You see: ball, ball, ball and ball.
  > get ball
There where multiple matches for ball:
  1-ball
  2-ball
  3-ball
  4-ball
  > get 3-ball
  You get the ball.


### at_search_result
[[src](https://github.com/evennia/evennia/blob/master/evennia/commands/cmdparser.py#L144)]

```python
at_search_result(msg_obj, ostring, results, global_search=False, \
    nofound_string=None, multimatch_string=None, quiet=False)
```


 > Called by search methods after a result of any type has been found.
 > Takes a search result (a list) and formats eventual errors.

#### Args:
 - **msg_obj** (Object):  Object to receive feedback.
 - **ostring** (str):  Original search string
 - **results** (list):  List of found matches (0, 1 or more)
 - **global_search** (bool, optional):  I this was a global_search or not (if it
  is, there might be an idea of supplying dbrefs instead of only
  numbers)
 - **nofound_string** (str, optional):  Custom string for not-found error message.
 - **multimatch_string** (str, optional):  Custom string for multimatch error header
 - **quiet** (bool, optional):  Work normally, but don't echo to caller, just return the
  results.

#### Returns:
 - **result** (Object or None):  The filtered object. If None, it suggests a
  nofound/multimatch error and the error message was sent directly to `msg_obj`. If
  the `multimatch_strin` was not given, the multimatch error will be returned as

  ```
  1-object
  2-object
  3-object
  etc
  ```


### cmdparser
[[src](https://github.com/evennia/evennia/blob/master/evennia/commands/cmdparser.py#L12)]

```python
cmdparser(raw_string, cmdset, caller, match_index=None)
```


 > This function is called by the cmdhandler once it has
 > gathered and merged all valid cmdsets valid for this particular parsing.

#### Args:
 - **raw_string** (str):  The unparsed text entered by the caller.
 - **cmdset** (CmdSet):  The merged, currently valid cmdset
 - **caller** (Session, Player or Object):  The caller triggering this parsing.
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

