
**Source:** [evennia/contrib/barter.py#L0](https://github.com/evennia/evennia/blob/master/evennia/contrib/barter.py#L0) | **[^up](evennia.contrib)**

-------------------

Barter system

Evennia contribution - Griatch 2012


This implements a full barter system - a way for players to safely
trade items between each other using code rather than simple free-form
talking.  The advantage of this is increased buy/sell safety but it
also streamlines the process and makes it faster when doing many
transactions (since goods are automatically exchanged once both
agree).

This system is primarily intended for a barter economy, but can easily
be used in a monetary economy as well -- just let the "goods" on one
side be coin objects (this is more flexible than a simple "buy"
command since you can mix coins and goods in your trade).

In this module, a "barter" is generally referred to as a "trade".


- Trade example

A trade (barter) action works like this: A and B are the parties.

1) opening a trade

A: trade B: Hi, I have a nice extra sword. You wanna trade?
B sees: A says: "Hi, I have a nice extra sword. You wanna trade?"
   A wants to trade with you. Enter 'trade A <emote>' to accept.
B: trade A: Hm, I could use a good sword ...
A sees: B says: "Hm, I could use a good sword ...
   B accepts the trade. Use 'trade help' for aid.
B sees: You are now trading with A. Use 'trade help' for aid.

2) negotiating

A: offer sword: This is a nice sword. I would need some rations in trade.
B sees: A says: "This is a nice sword. I would need some rations in trade."
   [A offers Sword of might.]
B evalute sword
B sees: <Sword's description and possibly stats>
B: offer ration: This is a prime ration.
A sees: B says: "These is a prime ration."
  [B offers iron ration]
A: say Hey, this is a nice sword, I need something more for it.
B sees: A says: "Hey this is a nice sword, I need something more for it."
B: offer sword,apple: Alright. I will also include a magic apple. That's my last offer.
A sees: B says: "Alright, I will also include a magic apple. That's my last offer."
  [B offers iron ration and magic apple]
A accept: You are killing me here, but alright.
B sees: A says: "You are killing me here, but alright."
  [A accepts your offer. You must now also accept.]
B accept: Good, nice making business with you.
  You accept the deal. Deal is made and goods changed hands.
A sees: B says: "Good, nice making business with you."
  B accepts the deal. Deal is made and goods changed hands.

At this point the trading system is exited and the negotiated items
are automatically exchanged between the parties. In this example B was
the only one changing their offer, but also A could have changed their
offer until the two parties found something they could agree on. The
emotes are optional but useful for RP-heavy worlds.

- Technical info

The trade is implemented by use of a TradeHandler. This object is a
common place for storing the current status of negotiations. It is
created on the object initiating the trade, and also stored on the
other party once that party agrees to trade. The trade request times
out after a certain time - this is handled by a Script. Once trade
starts, the CmdsetTrade cmdset is initiated on both parties along with
the commands relevant for the trading.

- Ideas for NPC bartering:

This module is primarily intended for trade between two players. But
it can also in principle be used for a player negotiating with an
AI-controlled NPC. If the NPC uses normal commands they can use it
directly -- but more efficient is to have the NPC object send its
replies directly through the tradehandler to the player. One may want
to add some functionality to the decline command, so players can
decline specific objects in the NPC offer (decline <object>) and allow
the AI to maybe offer something else and make it into a proper
barter.  Along with an AI that "needs" things or has some sort of
personality in the trading, this can make bartering with NPCs at least
moderately more interesting than just plain 'buy'.

- Installation:

Just import the CmdTrade command into (for example) the default
cmdset. This will make the trade (or barter) command available
in-game.

-------------------

**Module global variables**

- **TRADE_TIMEOUT**

-------------------

**Module functions**

*No functions in this module.*

-------------------

 **Module classes** (classes defined in this module are _**bold**_)

- object (_builtin_)
  - [CmdSet](evennia.commands.cmdset#cmdset)
    - _**[CmdsetTrade](evennia.contrib.barter#cmdsettrade)**_
  - [Command](evennia.commands.command#command)
    - _**[CmdTrade](evennia.contrib.barter#cmdtrade)**_
    - _**[CmdTradeBase](evennia.contrib.barter#cmdtradebase)**_
      - _**[CmdAccept](evennia.contrib.barter#cmdaccept)**_
      - _**[CmdDecline](evennia.contrib.barter#cmddecline)**_
      - _**[CmdEvaluate](evennia.contrib.barter#cmdevaluate)**_
      - _**[CmdFinish](evennia.contrib.barter#cmdfinish)**_
      - _**[CmdOffer](evennia.contrib.barter#cmdoffer)**_
      - _**[CmdStatus](evennia.contrib.barter#cmdstatus)**_
      - _**[CmdTradeHelp](evennia.contrib.barter#cmdtradehelp)**_
  - _**[TradeHandler](evennia.contrib.barter#tradehandler)**_
- [ScriptBase](evennia.scripts.scripts#scriptbase)
  - [DefaultScript](evennia.scripts.scripts#defaultscript)
    - _**[TradeTimeout](evennia.contrib.barter#tradetimeout)**_

-------------------

*No functions found.*

-------------------

## CmdAccept
[[src](https://github.com/evennia/evennia/blob/master/evennia/contrib/barter.py#L508)]


 > accept the standing offer

 > Usage:
  accept [:emote]
  agreee [:emote]

 > This will accept the current offer. The other party must also accept
 > for the deal to go through. You can use the 'decline' command to change
 > your mind as long as the other party has not yet accepted. You can inspect
 > the current offer using the 'offers' command.



### CmdAccept.`__init__`
[[src](https://github.com/evennia/evennia/blob/master/evennia/commands/command.py#L152)]

```python
__init__(self, **kwargs)
```


 > The lockhandler works the same as for objects.
 > optional kwargs will be set as properties on the Command at runtime,
 > overloading evential same-named class properties.





### CmdAccept.func
[[src](https://github.com/evennia/evennia/blob/master/evennia/contrib/barter.py#L526)]

```python
func(self)
```


 > accept the offer

### CmdAccept.parse
[[src](https://github.com/evennia/evennia/blob/master/evennia/contrib/barter.py#L387)]

```python
parse(self)
```


 > Parse the relevant parts and make it easily
 > available to the command



-------------------

## CmdDecline
[[src](https://github.com/evennia/evennia/blob/master/evennia/contrib/barter.py#L544)]


 > decline the standing offer

 > Usage:
  decline [:emote]

 > This will decline a previously 'accept'ed offer (so this allows you to
 > change your mind). You can only use this as long as the other party
 > has not yet accepted the deal. Also, changing the offer will automatically
 > decline the old offer.



### CmdDecline.`__init__`
[[src](https://github.com/evennia/evennia/blob/master/evennia/commands/command.py#L152)]

```python
__init__(self, **kwargs)
```


 > The lockhandler works the same as for objects.
 > optional kwargs will be set as properties on the Command at runtime,
 > overloading evential same-named class properties.





### CmdDecline.func
[[src](https://github.com/evennia/evennia/blob/master/evennia/contrib/barter.py#L560)]

```python
func(self)
```


 > decline the offer

### CmdDecline.parse
[[src](https://github.com/evennia/evennia/blob/master/evennia/contrib/barter.py#L387)]

```python
parse(self)
```


 > Parse the relevant parts and make it easily
 > available to the command



-------------------

## CmdEvaluate
[[src](https://github.com/evennia/evennia/blob/master/evennia/contrib/barter.py#L587)]


 > evaluate objects on offer

 > Usage:
  evaluate <offered object>

 > This allows you to examine any object currently on offer, to
 > determine if it's worth your while.



### CmdEvaluate.`__init__`
[[src](https://github.com/evennia/evennia/blob/master/evennia/commands/command.py#L152)]

```python
__init__(self, **kwargs)
```


 > The lockhandler works the same as for objects.
 > optional kwargs will be set as properties on the Command at runtime,
 > overloading evential same-named class properties.





### CmdEvaluate.func
[[src](https://github.com/evennia/evennia/blob/master/evennia/contrib/barter.py#L602)]

```python
func(self)
```


 > evaluate an object

### CmdEvaluate.parse
[[src](https://github.com/evennia/evennia/blob/master/evennia/contrib/barter.py#L387)]

```python
parse(self)
```


 > Parse the relevant parts and make it easily
 > available to the command



-------------------

## CmdFinish
[[src](https://github.com/evennia/evennia/blob/master/evennia/contrib/barter.py#L676)]


 > end the trade prematurely

 > Usage:
  end trade [:say]
  finish trade [:say]

 > This ends the trade prematurely. No trade will take place.



### CmdFinish.`__init__`
[[src](https://github.com/evennia/evennia/blob/master/evennia/commands/command.py#L152)]

```python
__init__(self, **kwargs)
```


 > The lockhandler works the same as for objects.
 > optional kwargs will be set as properties on the Command at runtime,
 > overloading evential same-named class properties.





### CmdFinish.func
[[src](https://github.com/evennia/evennia/blob/master/evennia/contrib/barter.py#L692)]

```python
func(self)
```


 > end trade

### CmdFinish.parse
[[src](https://github.com/evennia/evennia/blob/master/evennia/contrib/barter.py#L387)]

```python
parse(self)
```


 > Parse the relevant parts and make it easily
 > available to the command



-------------------

## CmdOffer
[[src](https://github.com/evennia/evennia/blob/master/evennia/contrib/barter.py#L461)]


 > offer one or more items in trade.

 > Usage:
  offer <object> [, object2, ...][:emote]

 > Offer objects in trade. This will replace the currently
 > standing offer.



### CmdOffer.`__init__`
[[src](https://github.com/evennia/evennia/blob/master/evennia/commands/command.py#L152)]

```python
__init__(self, **kwargs)
```


 > The lockhandler works the same as for objects.
 > optional kwargs will be set as properties on the Command at runtime,
 > overloading evential same-named class properties.





### CmdOffer.func
[[src](https://github.com/evennia/evennia/blob/master/evennia/contrib/barter.py#L475)]

```python
func(self)
```


 > implement the offer

### CmdOffer.parse
[[src](https://github.com/evennia/evennia/blob/master/evennia/contrib/barter.py#L387)]

```python
parse(self)
```


 > Parse the relevant parts and make it easily
 > available to the command



-------------------

## CmdStatus
[[src](https://github.com/evennia/evennia/blob/master/evennia/contrib/barter.py#L625)]


 > show a list of the current deal

 > Usage:
  status
  deal
  offers

 > Shows the currently suggested offers on each sides of the deal. To
 > accept the current deal, use the 'accept' command. Use 'offer' to
 > change your deal. You might also want to use 'say', 'emote' etc to
 > try to influence the other part in the deal.



### CmdStatus.`__init__`
[[src](https://github.com/evennia/evennia/blob/master/evennia/commands/command.py#L152)]

```python
__init__(self, **kwargs)
```


 > The lockhandler works the same as for objects.
 > optional kwargs will be set as properties on the Command at runtime,
 > overloading evential same-named class properties.





### CmdStatus.func
[[src](https://github.com/evennia/evennia/blob/master/evennia/contrib/barter.py#L644)]

```python
func(self)
```


 > Show the current deal

### CmdStatus.parse
[[src](https://github.com/evennia/evennia/blob/master/evennia/contrib/barter.py#L387)]

```python
parse(self)
```


 > Parse the relevant parts and make it easily
 > available to the command



-------------------

## CmdTrade
[[src](https://github.com/evennia/evennia/blob/master/evennia/contrib/barter.py#L723)]


 > Initiate trade with another party

 > Usage:
  trade <other party> [:say]
  trade <other party> accept [:say]
  trade <other party> decline [:say]

 > Initiate trade with another party. The other party needs to repeat
 > this command with trade accept/decline within a minute in order to
 > properly initiate the trade action. You can use the decline option
 > yourself if you want to retract an already suggested trade. The
 > optional say part works like the say command and allows you to add
 > info to your choice.



### CmdTrade.`__init__`
[[src](https://github.com/evennia/evennia/blob/master/evennia/commands/command.py#L152)]

```python
__init__(self, **kwargs)
```


 > The lockhandler works the same as for objects.
 > optional kwargs will be set as properties on the Command at runtime,
 > overloading evential same-named class properties.





### CmdTrade.func
[[src](https://github.com/evennia/evennia/blob/master/evennia/contrib/barter.py#L744)]

```python
func(self)
```


 > Initiate trade



-------------------

## CmdTradeBase
[[src](https://github.com/evennia/evennia/blob/master/evennia/contrib/barter.py#L382)]


 > Base command for Trade commands to inherit from. Implements the
 > custom parsing.



### CmdTradeBase.`__init__`
[[src](https://github.com/evennia/evennia/blob/master/evennia/commands/command.py#L152)]

```python
__init__(self, **kwargs)
```


 > The lockhandler works the same as for objects.
 > optional kwargs will be set as properties on the Command at runtime,
 > overloading evential same-named class properties.





### CmdTradeBase.parse
[[src](https://github.com/evennia/evennia/blob/master/evennia/contrib/barter.py#L387)]

```python
parse(self)
```


 > Parse the relevant parts and make it easily
 > available to the command



-------------------

## CmdTradeHelp
[[src](https://github.com/evennia/evennia/blob/master/evennia/contrib/barter.py#L415)]


 > help command for the trade system.

 > Usage:
  trade help

 > Displays help for the trade commands.



### CmdTradeHelp.`__init__`
[[src](https://github.com/evennia/evennia/blob/master/evennia/commands/command.py#L152)]

```python
__init__(self, **kwargs)
```


 > The lockhandler works the same as for objects.
 > optional kwargs will be set as properties on the Command at runtime,
 > overloading evential same-named class properties.





### CmdTradeHelp.func
[[src](https://github.com/evennia/evennia/blob/master/evennia/contrib/barter.py#L429)]

```python
func(self)
```


 > Show the help

### CmdTradeHelp.parse
[[src](https://github.com/evennia/evennia/blob/master/evennia/contrib/barter.py#L387)]

```python
parse(self)
```


 > Parse the relevant parts and make it easily
 > available to the command



-------------------

## CmdsetTrade
[[src](https://github.com/evennia/evennia/blob/master/evennia/contrib/barter.py#L702)]


 > This cmdset is added when trade is initated. It is handled by the
 > trade event handler.



### CmdsetTrade.`__init__`
[[src](https://github.com/evennia/evennia/blob/master/evennia/commands/cmdset.py#L165)]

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





### CmdsetTrade.at_cmdset_creation
[[src](https://github.com/evennia/evennia/blob/master/evennia/contrib/barter.py#L709)]

```python
at_cmdset_creation(self)
```


 > Called when cmdset is created



-------------------

## TradeHandler
[[src](https://github.com/evennia/evennia/blob/master/evennia/contrib/barter.py#L132)]


 > Objects of this class handles the ongoing trade, notably storing the current
 > offers from each side and wether both have accepted or not.



### TradeHandler.`__init__`
[[src](https://github.com/evennia/evennia/blob/master/evennia/contrib/barter.py#L137)]

```python
__init__(self, partA, partB)
```


 > Initializes the trade. This is called when part A tries to
 > initiate a trade with part B. The trade will not start until
 > part B repeats this command (B will then call the self.join()
 > command)

#### Args:
 - **partA** (object):  The party trying to start barter.
 - **partB** (object):  The party asked to barter.

#### Notes:
We also store the back-reference from the respective party
to this object.





### TradeHandler.accept
[[src](https://github.com/evennia/evennia/blob/master/evennia/contrib/barter.py#L291)]

```python
accept(self, party)
```


 > Accept the current offer.

#### Args:
 - **party** (object):  The party accepting the deal.

#### Returns:
 - **result** (object):  `True` if this closes the deal, `False`
  otherwise

#### Notes:
This will only close the deal if both parties have
accepted independently. This is done by calling the
`finish()` method.

### TradeHandler.decline
[[src](https://github.com/evennia/evennia/blob/master/evennia/contrib/barter.py#L317)]

```python
decline(self, party)
```


 > Decline the offer (or change one's mind).

#### Args:
 - **party** (object):  Party declining the deal.

#### Returns:
 - **did_decline** (bool):  `True` if there was really an
  `accepted` status to change, `False` otherwise.

#### Notes:
If previously having used the `accept` command, this
function will only work as long as the other party has not
yet accepted.

### TradeHandler.finish
[[src](https://github.com/evennia/evennia/blob/master/evennia/contrib/barter.py#L348)]

```python
finish(self, force=False)
```


 > Conclude trade - move all offers and clean up

#### Args:
 - **force** (bool, optional):  Force cleanup regardless of if the
  trade was accepted or not (if not, no goods will change
  hands but trading will stop anyway)

### TradeHandler.get_other
[[src](https://github.com/evennia/evennia/blob/master/evennia/contrib/barter.py#L185)]

```python
get_other(self, party)
```


 > Returns the other party of the trade

#### Args:
 - **partyX** (object):  One of the parties of the negotiation

#### Returns:
 - **partyY** (object):  The other party, not partyX.

### TradeHandler.join
[[src](https://github.com/evennia/evennia/blob/master/evennia/contrib/barter.py#L202)]

```python
join(self, partB)
```


 > This is used once B decides to join the trade

#### Args:
 - **partB** (object):  The party accepting the barter.

### TradeHandler.list
[[src](https://github.com/evennia/evennia/blob/master/evennia/contrib/barter.py#L253)]

```python
list(self)
```


 > List current offers.

#### Returns:
 - **offers** (tuple):  A tuple with two lists, (A_offers, B_offers).

### TradeHandler.msg
[[src](https://github.com/evennia/evennia/blob/master/evennia/contrib/barter.py#L166)]

```python
msg(self, party, string)
```


 > Relay a message to the other party. This allows the calling
 > command to not have to worry about which party they are in the
 > handler.

#### Args:
 - **party** (object):  One of partA or B. The method will figure
  out which is which.
 - **string** (str):  Text to send.

### TradeHandler.offer
[[src](https://github.com/evennia/evennia/blob/master/evennia/contrib/barter.py#L231)]

```python
offer(self, party, *args)
```


 > Change the current standing offer. We leave it up to the
 > command to do the actual checks that the offer consists
 > of real, valid, objects.

#### Args:
 - **party** (object):  Who is making the offer
 - **args** (objects or str):  Offerings.

### TradeHandler.search
[[src](https://github.com/evennia/evennia/blob/master/evennia/contrib/barter.py#L263)]

```python
search(self, offername)
```


 > Search current offers.

#### Args:
 - **offername** (str or int):  Object to search for, or its index in
  the list of offered items.

#### Returns:
 - **offer** (object):  An object on offer, based on the search criterion.

### TradeHandler.unjoin
[[src](https://github.com/evennia/evennia/blob/master/evennia/contrib/barter.py#L218)]

```python
unjoin(self, partB)
```


 > This is used if B decides not to join the trade.

#### Args:
 - **partB** (object):  The party leaving the barter.



-------------------

## TradeTimeout
[[src](https://github.com/evennia/evennia/blob/master/evennia/contrib/barter.py#L102)]


 > This times out the trade request, in case player B did not reply in time.


#### TradeTimeout.date_created
 
 > A wrapper for getting database field `db_date_created`.

#### TradeTimeout.db
 
 > Attribute handler wrapper. Allows for the syntax
  obj.db.attrname = value
  and
  value = obj.db.attrname
  and
  del obj.db.attrname
  and
  all_attr = obj.db.all() (unless there is an attribute
  named 'all', in which case that will be returned instead).

#### TradeTimeout.dbid
 
 > Caches and returns the unique id of the object.
 > Use this instead of self.id, which is not cached.

#### TradeTimeout.dbref
 
 > Returns the object's dbref on the form #NN.

#### TradeTimeout.desc
 
 > A wrapper for getting database field `db_desc`.

#### TradeTimeout.interval
 
 > A wrapper for getting database field `db_interval`.

#### TradeTimeout.is_active
 
 > A wrapper for getting database field `db_is_active`.

#### TradeTimeout.key
 
 > A wrapper for getting database field `db_key`.

#### TradeTimeout.lock_storage
 
 > A wrapper for getting database field `db_lock_storage`.

#### TradeTimeout.name
 


#### TradeTimeout.ndb
 
 > A non-attr_obj store (ndb: NonDataBase). Everything stored
 > to this is guaranteed to be cleared when a server is shutdown.
 > Syntax is same as for the _get_db_holder() method and
 > property, e.g. obj.ndb.attr = value etc.

#### TradeTimeout.obj
 
 > Property wrapper that homogenizes access to either the
 > db_player or db_obj field, using the same object property
 > name.

#### TradeTimeout.object
 
 > Property wrapper that homogenizes access to either the
 > db_player or db_obj field, using the same object property
 > name.

#### TradeTimeout.persistent
 
 > A wrapper for getting database field `db_persistent`.

#### TradeTimeout.pk
 


#### TradeTimeout.player
 
 > A wrapper for getting database field `db_player`.

#### TradeTimeout.repeats
 
 > A wrapper for getting database field `db_repeats`.

#### TradeTimeout.start_delay
 
 > A wrapper for getting database field `db_start_delay`.

#### TradeTimeout.typeclass_path
 
 > A wrapper for getting database field `db_typeclass_path`.


### TradeTimeout.`__init__`
[[src](https://github.com/evennia/evennia/blob/master/evennia/typeclasses/models.py#L199)]

```python
__init__(self, *args, **kwargs)
```


 > The `__init__` method of typeclasses is the core operational
 > code of the typeclass system, where it dynamically re-applies
 > a class based on the db_typeclass_path database field rather
 > than use the one in the model.

#### Args:
  Passed through to parent.

#### Kwargs:
  Passed through to parent.

#### Notes:
  The loading mechanism will attempt the following steps:

  1. Attempt to load typeclass given on command line
  2. Attempt to load typeclass stored in db_typeclass_path
  3. Attempt to load `__settingsclasspath__`, which is by the
  default classes defined to be the respective user-set
  base typeclass settings, like `BASE_OBJECT_TYPECLASS`.
  4. Attempt to load `__defaultclasspath__`, which is the
  base classes in the library, like DefaultObject etc.
  5. If everything else fails, use the database model.

  Normal operation is to load successfully at either step 1
  or 2 depending on how the class was called. Tracebacks
  will be logged for every step the loader must take beyond
  2.





### TradeTimeout.at_repeat
[[src](https://github.com/evennia/evennia/blob/master/evennia/contrib/barter.py#L117)]

```python
at_repeat(self)
```


 > called once

### TradeTimeout.at_script_creation
[[src](https://github.com/evennia/evennia/blob/master/evennia/contrib/barter.py#L106)]

```python
at_script_creation(self)
```


 > Called when script is first created

### TradeTimeout.is_valid
[[src](https://github.com/evennia/evennia/blob/master/evennia/contrib/barter.py#L125)]

```python
is_valid(self)
```


 > Only valid if the trade has not yet started





