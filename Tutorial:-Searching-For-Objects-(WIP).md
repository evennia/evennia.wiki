[](Searching-For-Objects.)

Say you have a [command](Commands), and you want it to do something to a target. You might be wondering how you retrieve that target in code, and that's where Evennia's search utilies come in. In the most common case, you'll often use the search method of the Character or Account typeclasses.

## Searching By a Character

```python
from evennia import default_cmds


class CmdPoke(default_cmds.MuxCommand):
    """
    Pokes someone.

    Usage: poke <target>
    """
    key = "poke"

    def func(self):
        """Executes poke command"""
        target = self.caller.search(self.args)  # calls the search method in the caller character
        if not target:  # a 'falsy' value will evaluate to False for 'if' checks
            # we didn't find anyone, but search let the caller know. We'll just return, since we're done
            return
        # we found a target! we'll do stuff to them.
        target.msg("You have been poked by %s." % self.caller)
        self.caller.msg("You have poked %s." % target)
```
By default, the search method of a Character will attempt to find a unique object match for the string sent to it (`self.args`, in this case, which is the arguments passed to the command by the player) in the surroundings of the Character - the room or their inventory. If there is no match found, the return value (which is assigned to `target`) will be `None`, and a failure message will be sent to the Character. If there's not a unique match, `None` will again be returned, and a different error message will be sent asking them to disambiguate the multimatch. By default, this setting is with a number and dash preceding the name of the object: `character.search("2-pink unicorn")` will try to find the second pink unicorn in their room.

The search command has many [arguments](https://github.com/evennia/evennia/wiki/evennia.objects.objects#defaultcharactersearch) that allow you to refine the search, such as by designating the location to search in or only matching specific typeclasses. 

Now let's look at slightly more complicated cases.

## Searching Using utils.search

Sometimes you will want to find something that isn't tied to the search methods of a character or account. In these cases, Evennia provides a [utility module with a number of search functions](https://github.com/evennia/evennia/wiki/evennia.utils.search). For example, suppose you want a command that will display to a player all the rooms that are tagged as a 'hangout', for people to gather by.

```python
from evennia import default_cmds
from evennia.utils.search import search_tag

class CmdListHangouts(default_cmds.MuxCommand):
    """Lists hangouts"""
    key = "hangouts"

    def func(self):
        """Executes 'hangouts' command"""
        hangouts = search_tag(key="hangout", category="location tags")
        self.caller.msg("Hangouts available: %s" % ", ".join(str(ob) for ob in hangouts))
```

## Queries in Django

This is an advanced topic.

Evennia's search methods are very good and should be sufficient for the vast majority of situations. But eventually you might be finding yourself trying to figure out how to get searches for unusual circumstances, such as all characters who aren't in rooms tagged as hangouts but who do have the lycanthrope tag and whose names start with a vowel, but not with 'Ab', and only if they have 3 or more objects in their inventory. Enter [django's querysets](https://docs.djangoproject.com/en/1.11/ref/models/querysets/). To start with, a QuerySet is an object that's a higher-level representation of an SQL query, both in what commands you execute and what it returns. Evennia's search methods are themselves an even higher level wrapper around Django's queries, and many search methods return querysets. Let's take the lycanthrope example above one step at a time.

Querysets can either be objects which represent rows in a database table or lists of values derived from those rows. Queries usually use the 'manager' object of a class, which by convention is the `.objects` attribute of a class. For example, a query of Accounts that contain the letter 'a' could be: 
`result = AccountDB.objects.filter(username__contains='a')`. The `filter` method of a manager takes arguments that allow you to define the query, and you can continue to refine the query by calling additional methods until you evaluate the queryset, causing the query to be executed and return a result. For example, if you have the result above, you could, without causing the queryset to be evaluated yet, as it to get rid of matches that contain the letter 'e by:
`result = result.exclude(username__contains='e')`

Although Characters, Exits, Rooms, and other children of DefaultObject all shared the same underlying database table, Evennia provides a shortcut to do more specific queries only for those typeclasses. For example, for characters whose names start with 'A', you might do: `Character.objects.filter(db_key__startswith="A")`. If you pass more than one keyword argument, the query is an AND relationship where all those things must be true for the objects it returns. For example, if we want to also limit that search to characters with the lycanthrope tag, we might do:
`qs = Character.objects.filter(db_key__startswith="A", db_tags__db_key="Lycanthrope")`. That will return all Characters with the Lycanthrope tag whose key starts with the letter A. To exclude those in rooms tagged as hangouts, we might do: `qs = qs.exclude(db_location__db_tags__db_key="hangout")`.

### Complex Queries
But what if you want to have a query where something can be any of several requirements, and not have to satisfy all of them? Enter Django's Complex Query object, [Q](https://docs.djangoproject.com/en/1.11/topics/db/queries/#complex-lookups-with-q-objects). Q() objects take what would resembles a normal keyword query as its arguments, and then can be chained together with set operations: `|` for OR, `&` for AND, and preceded with `~` for NOT.

*to be continued*