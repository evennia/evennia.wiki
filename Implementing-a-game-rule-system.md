[](Tutorial giving ideas about creating a game rule system)

*NOTE: This page is work in progress.* 

Most Evennia games will want to implement some sort of rule system. 

The simplest way to create an online roleplaying game (at least from a code perspective) is to simply grab a paperback RPG rule book, get a staff of game masters together and start to run scenes with players logging in. They can roll their dice in front of their computers and tell the players their results. This works fine as long as you have staff willing to stay online to service people with enthusiasm all the time. 

In reality you will probably need to also add some *coded systems*, that is, let the computer do some of the heavy lifting. A first thing is to add an online dice-roller so everyone can see that rolls are made fairly (this also allows players to roll without any risk of cheating). Somewhere at this level you find the most bare-bones MUSHes.

The advantage of a coded system is that if the rules are fair, the computer is too - it makes no judgement calls and holds no personal grudges (and cannot be accused of holding any). Also, the computer doesn't need to sleep and can always be online regardless of when a player logs on. The drawback is that it is not flexible and won't understand most things that humans may come up with in role play. So many roleplay-heavy MUDs combine the two - they add coded systems for mechanics-heavy things like combat but leave roleplay mostly to freeform, overseen by staff-gamemasters.

On the far other side of the scale are finally less/no roleplay-focused games, where game mechanics (and thus player fairness) is forefront and all things that matter are coded systems. These are everything from hack-and-slash muds to various tactical simulations. 

So your first decision needs to be just what type of rule system you are aiming for. This tutorial will try to give some ideas for how to organize the "coded" part of your system, however big that may be. 

## Overall system infrastructure

We strongly recommend that you code your rule system as stand-alone as possible. That is, don't spread your skill check code, race bonus calculation, die modifiers or what have you all over your game.

- Put everything that you would need to look up in a rule book into a module in `game/gamesrc/world`. Hide away as much of the actual rules as you can. Think of it as a black box, or a representation of an all-knowing game master.Doing it this way makes it easier to change and update things in one place later.
- Store only the minimum stuff you need with each game object. That is, if your Characters need values for Health, a list of skills etc, store only that on the Character. You can choose to either store things as individual [Attributes](Attributes), like `character.db.STR` and `character.db.Hunting_skill`, or you can use some custom storage method, like a dictionary `character.db.skills = {"Hunting:34, "Fishing":20, ...}`. Which is the better depends on your game and the complexity of your systems. 
- Make a clear [API](http://en.wikipedia.org/wiki/Application_programming_interface) into your rules. That is, make methods/functions that you feed with, say, your Character and which skill you want to check, and which then spits back out the result. That is, you want something similar to this: 
        
    ```python
        from game.gamesrc.world import rules
        result = rules.roll_skill(character, "hunting")
        result = rules.roll_challenge(character1, character2, "swords")
    ```

You might need to make these functions more or less complex depending on your game. For example the properties of the room might matter to the outcome of a roll (if the room is dark, burning etc). Establishing just what you need to send into your game mechanic module is a great way to also get a feel for what you need to add to your engine. 

## Coded systems

Coded systems (that is, the stuff inside your "black box") come in two main flavors:

 1. Rule *resolution* mechanics. This usually means the computer equivalence of "die rolls" and how they are compared with skills or against other rolls.
 1. Rule *enforcement* mechanics. These use the resolution mechanics to actually follow the rules - that is a successful "hit roll" actually leads to the target taking damage, you gaining experience and your weapon getting worn down - all happening automatically without any human intervention. Same enforcement may decide that you are too weak to lift a stone, too clumsy to open a lock but handsome enough to get a discount from the store clerk. 

### Rule resolution 

Inspired by tabletop roleplaying games, most game systems mimic some sort of die mechanic. To this end Evennia offers a full and generic [dice roller](https://github.com/evennia/evennia/blob/master/contrib/dice.py) in its `contrib` folder. For custom implementations, Python offers many ways to randomize a result using its in-built `random` module. No matter how it's implemented we will in this text refer to the action of determining an outcome as a "roll". 

### Rule enforcement

In a freeform system, the result of the roll is just compared with values and people (or the game master) just agree on what it means. In a coded system the result now needs to handled. There are many things that may happen as a result of rule enforcement: 

- Health may be added or deducted. This may effect the character in various ways.
- Experience may need to be added, and if a level-based system is used, the player might need to be informed they have increased a level.
- Room-wide effects need to be reported to the room, possibly affecting everyone in the room.


## Example of Rule module

Here is a simple example of a rule module. This is what we assume about our simple example game:
- Characters have only four numerical values:
 - Their `level`, which starts at 1.
 - A skill `combat`, which determines how good they are at hitting things. Between 1 and 100. 
 - Their Strength, `STR`, which determine how much damage they do. Between 1 and 100.
 - Their Health points, `HP`, which starts at 100.
- When a Character reaches HP 0, they are presumed "defeated". Their HP is reset and they get a failure message (as a stand-in for death code).  
- Abilities are stored as simple Attributes on the Character.
- "Rolls" are done by rolling a 100-sided die. If the result is below the `combat` value, it's a success and damage is rolled. Damage is rolled as a six-sided die + the value of `STR` (for this example we ignore weapons and assume `STR` is all that matters).
- Every successful `attack` roll gives 1 experience point (`XP`). Every time the number of `XP` reaches `(level + 1) ** 2`, `attack` goes up by 2 points and `STR` by one (this is a stand-in for a real progression system). 

### Character

The Character typeclass is simple. 

```python
from random import randint
from ev import Character as BaseCharacter

class Character(BaseCharacter):
    """
    Custom rule-restricted character. We randomize
    the initial skill and ability values bettween 1-10.
    """
    def at_object_creation(self):
        "Called only when first created"
        self.db.level = 1 
        self.db.HP = 100
        self.db.STR = randint(1, 10)
        self.db.combat = randint(1, 10)
```

### Rule module

This is a module `game/gamesrc/world/rules.py`. 

```python
from src.random import randint

def roll_hit():
    "Roll 1d100"
    return randint(1, 100)

def roll_dmg():
    "Roll 1d6"
    return randint(1, 6)

def check_defeat(character):
    "Checks if a character is 'defeated'."
    if character.db.HP <= 0:
       character.msg("You fall down, defeated!")
       character.db.HP = 100

def add_XP(character, amount):
    "Add XP to character, tracking level increases."
    character.db.XP += amount
    if character.db.XP >= (character.db.level + 1) ** 2:
        character.db.level += 1
        character.db.STR += 1
        character.db.combat += 2
        character.msg("You are now level %i!" % character.db.level)
        
def skill_combat(*args):
    """
    This determines outcome of combat. The one who
    rolls under their combat skill AND higher than
    their opponent's roll hits. 
    """     
    char1, char2 = args
    roll1, roll2 = roll_hit(), roll_hit()        
    failtext = "You are hit by %s for %i damage!"
    wintext = "You hit %s for %i damage!"
    if char1.db.combat >= roll1 > roll2:
        # char 1 hits
        dmg = roll_dmg() + char1.db.STR
        char1.msg(wintext % (char2, dmg))
        add_XP(char1, 1)
        char2.msg(failtext % (char1, dmg))
        char2.db.HP -= dmg
        check_defeat(char2) 
    elif char2.db.combat >= roll2 > roll1:
        # char 2 hits
        dmg = roll_dmg() + char2.db.STR
        char1.msg(failtext % (char2, dmg))
        char1.db.HP -= dmg
        check_defeat(char1)
        char2.msg(wintext % (char1, dmg))       
        add_XP(char2, 1) 
    else:
        # a draw
        drawtext = "Neither of you can find an opening."
        char1.msg(drawtext)
        char2.msg(drawtext)    

SKILLS = {"combat": skill_combat}

def roll_challenge(character1, character2, skillname):
    """
    Determine the outcome of a skill challenge between
    two characters based on the skillname given. 
    """
    if skillname in SKILLS:
        SKILLS.get(skillname)(character1, character2)
    else: 
        raise RunTimeError("Skillname %s not found." % skillname)
```

These few functions implement the entirety of our simple rule system. We have a function to check the "defeat" condition and reset the `HP` back to 100 again. We define a generic "skill" function. Multiple skills could all be added with the same signature; our `SKILLS` dictionary makes it easy to look up the skills regardless of what their actual functions are called. Finally, the access function `roll_challenge` just picks the skill and gets the result. 

In this example, the skill function actually does a lot - it not only rolls results, it also informs everyone of their results via `character.msg()` calls. 

Here is an example of usage in a game command: 

```python
from ev import Command
from game.gamesrc.world import rules

class CmdAttack(Command):
    """
    attack an opponent
    
    Usage:
      attack <target>

    This will attack a target in the same room, dealing 
    damage with your bare hands. 
    """
    def func(self):
        "Implementing combat"

        if not self.args:
            caller = self.caller
            caller.msg("You need to pick a target to attack.")
            return

        character1 = caller
        character2 = caller.search(self.args)

        rules.roll_challenge(character1, character2, "combat")
```
Note how simple the command becomes and how generic you can make it. It becomes simple to offer any number of Combat commands by just extending this functionality. And if you ever decided to, say, roll some other dice to determine hit chance, you don't have to change anything in your commands, but only inside your rules module. 