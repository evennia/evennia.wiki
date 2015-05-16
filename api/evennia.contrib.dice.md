
**Source:** [evennia/contrib/dice.py#L0](https://github.com/evennia/evennia/blob/master/evennia/contrib/dice.py#L0) | **[^up](evennia.contrib)**

-------------------

Dice - rolls dice for roleplaying, in-game gambling or GM:ing

Evennia contribution - Griatch 2012


This module implements a full-fledged dice-roller and a 'dice' command to
go with it. It uses standard RPG 'd'-syntax (e.g. 2d6 to roll two
six-sided die) and also supports modifiers such as 3d6 + 5.

One can also specify a standard Python operator in order to specify
eventual target numbers and get results in a fair and guaranteed
unbiased way.  For example a GM could (using the dice command) from
the start define the roll as 2d6 < 8 to show that a roll below 8 is
required to succeed. The command will normally echo this result to all
parties (although it also has options for hidden and secret rolls).


Installation:

To use in your code, just import the roll_dice function from this module.

To use  the dice/roll command, just import this module in your custom
cmdset module and add the following line to the end of DefaultCmdSet's
at_cmdset_creation():

   self.add(dice.CmdDice())

After a reload the dice (or roll) command will be available in-game.

-------------------

**Module global variables**

- **RE_COND**
- **RE_MOD**
- **RE_PARTS**

-------------------

**Module functions**

- [roll_dice](evennia.contrib.dice#roll_dice)

-------------------

 **Module classes** (classes defined in this module are _**bold**_)

- object (_builtin_)
  - [CmdSet](evennia.commands.cmdset#cmdset)
    - _**[DiceCmdSet](evennia.contrib.dice#dicecmdset)**_
- [MuxCommand](evennia.commands.default.muxcommand#muxcommand)
  - _**[CmdDice](evennia.contrib.dice#cmddice)**_

-------------------

### roll_dice
[[src](https://github.com/evennia/evennia/blob/master/evennia/contrib/dice.py#L38)]

```python
roll_dice(dicenum, dicetype, modifier=None, conditional=None, \
    return_tuple=False)
```


 > This is a standard dice roller.

 > Input:
dicenum - number of dice to roll (the result to be added)
dicetype - number of sides of the dice to be rolled
modifier - tuple (operator, value), where operator is a character string
  with one of +,-,/ or *. The entire result of the dice rolls will
  be modified by this value.
conditional - tuple (conditional, value), where conditional is a character
  string with one of ==,<,>,>=,<= or !=.
return_tuple - return result as a tuple containing all relevant info
return_tuple - (default False) - return a tuple with all individual roll
  results
 > All input numbers are converted to integers.

#### Returns:
  normally returns the result
  if return_tuple=True, returns a tuple (result, outcome, diff, rolls)
  In this tuple, outcome and diff will be None if conditional is
  not set. rolls is itself a tuple holding all the individual
  rolls in the case of multiple die-rolls.

#### Raises:
  TypeError if non-supported modifiers or conditionals are given.



-------------------

## CmdDice
[[src](https://github.com/evennia/evennia/blob/master/evennia/contrib/dice.py#L100)]


 > roll dice

 > Usage:
  dice[/switch] <nr>d<sides> [modifier] [success condition]

 > Switch:
  hidden - tell the room the roll is being done, but don't show the result
  secret - don't inform the room about neither roll nor result

#### Examples:
  dice 3d6 + 4
  dice 1d100 - 2 < 50

 > This will roll the given number of dice with given sides and modifiers.
 > So e.g. 2d6 + 3 means to 'roll a 6-sided die 2 times and add the result,
 > then add 3 to the total'.
 > Accepted modifiers are +, -, * and /.
 > A success condition is given as normal Python conditionals
 > (<,>,<=,>=,==,!=). So e.g. 2d6 + 3 > 10 means that the roll will succeed
 > only if the final result is above 8. If a success condition is given, the
 > outcome (pass/fail) will be echoed along with how much it succeeded/failed
 > with. The hidden/secret switches will hide all or parts of the roll from
 > everyone but the person rolling.



### CmdDice.`__init__`
[[src](https://github.com/evennia/evennia/blob/master/evennia/commands/command.py#L152)]

```python
__init__(self, **kwargs)
```


 > The lockhandler works the same as for objects.
 > optional kwargs will be set as properties on the Command at runtime,
 > overloading evential same-named class properties.





### CmdDice.func
[[src](https://github.com/evennia/evennia/blob/master/evennia/contrib/dice.py#L131)]

```python
func(self)
```


 > Mostly parsing for calling the dice roller function



-------------------

## DiceCmdSet
[[src](https://github.com/evennia/evennia/blob/master/evennia/contrib/dice.py#L227)]


 > a small cmdset for testing purposes.
 > Add with @py self.cmdset.add("contrib.dice.DiceCmdSet")



### DiceCmdSet.`__init__`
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





### DiceCmdSet.at_cmdset_creation
[[src](https://github.com/evennia/evennia/blob/master/evennia/contrib/dice.py#L232)]

```python
at_cmdset_creation(self)
```


 > Called when set is created





