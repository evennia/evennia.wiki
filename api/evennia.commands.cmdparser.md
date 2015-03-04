
**Source:** [evennia/commands/cmdparser.py#L0](https://github.com/evennia/evennia/blob/master/evennia/commands/cmdparser.py#L0) | **[^up](evennia.commands)**

-------------------

> The default command parser. Use your own by assigning
> settings.COMMAND_PARSER to a Python path to a module containing the
> replacing cmdparser function. The replacement parser must matches
> on the sme form as the default cmdparser.

-------------------

**Module functions**

- [at_multimatch_cmd](evennia.commands.cmdparser#at_multimatch_cmd)
- [at_multimatch_input](evennia.commands.cmdparser#at_multimatch_input)
- [at_search_result](evennia.commands.cmdparser#at_search_result)
- [cmdparser](evennia.commands.cmdparser#cmdparser)

-------------------

 **Module classes**



_(classes found in this module are **bold**)_

-------------------

### at_multimatch_cmd

```python
at_multimatch_cmd(caller, matches=None)
```
**Source:** [evennia/commands/cmdparser.py#L250](https://github.com/evennia/evennia/blob/master/evennia/commands/cmdparser.py#L250)

> Format multiple command matches to a useful error.


### at_multimatch_input

```python
at_multimatch_input(ostring=None)
```
**Source:** [evennia/commands/cmdparser.py#L196](https://github.com/evennia/evennia/blob/master/evennia/commands/cmdparser.py#L196)

> Parse number-identifiers.
> 
> This parser will be called by the engine when a user supplies
> a search term. The search term must be analyzed to determine
> if the user wants to differentiate between multiple matches
> (usually found during a previous search).
> 
> This method should separate out any identifiers from the search
> string used to differentiate between same-named objects. The
> result should be a tuple (index, search_string) where the index
> gives which match among multiple matches should be used (1 being
> the lowest number, rather than 0 as in Python).
> 
> This parser version will identify search strings on the following
> forms
> 
>   2-object
> 
> This will be parsed to (2, "object") and, if applicable, will tell
> the engine to pick the second from a list of same-named matches of
> objects called "object".
> 
> Ex for use in a game session:
> 
> > look
> You see: ball, ball, ball and ball.
> > get ball
> There where multiple matches for ball:
>   1-ball
>   2-ball
>   3-ball
>   4-ball
> > get 3-ball
> You get the ball.


### at_search_result

```python
at_search_result(msg_obj, ostring, results, global_search=False, nofound_string=None, multimatch_string=None, quiet=False)
```
**Source:** [evennia/commands/cmdparser.py#L125](https://github.com/evennia/evennia/blob/master/evennia/commands/cmdparser.py#L125)

> Called by search methods after a result of any type has been found.
> 
> Takes a search result (a list) and
> formats eventual errors.
> 
> msg_obj - object to receive feedback.
> ostring - original search string
> results - list of found matches (0, 1 or more)
> global_search - if this was a global_search or not
>   (if it is, there might be an idea of supplying
>   dbrefs instead of only numbers)
> nofound_string - optional custom string for not-found error message.
> multimatch_string - optional custom string for multimatch error header
> quiet - work normally, but don't echo to caller, just return the
>   results.
> 
> Multiple matches are returned to the searching object
> as
> 1-object
> 2-object
> 3-object
>   etc


### cmdparser

```python
cmdparser(raw_string, cmdset, caller, match_index=None)
```
**Source:** [evennia/commands/cmdparser.py#L11](https://github.com/evennia/evennia/blob/master/evennia/commands/cmdparser.py#L11)

> This function is called by the cmdhandler once it has
> gathered and merged all valid cmdsets valid for this particular parsing.
> 
> raw_string - the unparsed text entered by the caller.
> cmdset - the merged, currently valid cmdset
> caller - the caller triggering this parsing
> match_index - an optional integer index to pick a given match in a
>   list of same-named command matches.
> 
> The cmdparser understand the following command combinations (where
> [] marks optional parts.
> 
> [cmdname[ cmdname2 cmdname3 ...] [the rest]
> 
> A command may consist of any number of space-separated words of any
> length, and contain any character. It may also be empty.
> 
> The parser makes use of the cmdset to find command candidates. The
> parser return a list of matches. Each match is a tuple with its
> first three elements being the parsed cmdname (lower case),
> the remaining arguments, and the matched cmdobject from the cmdset.





