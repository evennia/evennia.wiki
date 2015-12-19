> NOTE: This tutorial is a work in progress and is not finished. It should NOT be used yet. 

This tutorial will explain how to set up a play-by-post tabletop style game using a fresh Evennia server. 

The scenario is thus: You and a bunch of friends want to play a tabletop role playing game online. One of you will be the game master and you are all okay with playing using written text. You want both the ability to role play in real-time (when people happen to be online at the same time) as well as the ability for people to post when they can and catch up on what happened since they were last online. 

This is the functionality we will be needing and using: 

* The ability to make one of you the GM, with special abilities.
* A *Character sheet* that players can create, view and fill in. It can also be locked so only the GM can modify it.
* A *dice roller* mechanism, for whatever type of dice the RPG rules require. 
* *Rooms*, to give a sense of location and to compartmentalize play going on- This means both Character movements from location to location and GM explicitly moving them around.
* Channels, for easily sending text to all subscribing players, regardless of location.
* Player-to-Player messaging capability, including sending to multiple recipients simultaneously, regardless of location. 

So we are basically looking mainly at a chat system with RPG features. Below we will flesh out these components from start to finish.

## Starting out

We will assume you start from scratch. You need Evennia installed, as per the [Getting Started](Getting Started) instructions. Initialize a new game directory with `evennia init <gamedirname>`. In this tutorial we assume your game dir is simply named `mygame`. You can use the default database and keep all other settings to default for now. Familiarize yourself with the `mygame` folder before continuing. You might want to browse the [First Steps Coding](First Steps Coding) tutorial, just to see roughly where things are modified. 

## The Game Master role

### Short version

* Simplest way: Being an admin, just give one player `Wizards` permission using the standard `@perm` command.
* Better but more work: Make a custom command to set/unset the above, while tweaking the Character to show your renewed GM status to the other players.

### The permission hierarchy

Evennia has the following [permission hierarchy](https://github.com/evennia/evennia/wiki/Building%20Permissions#assigning-permissions) out of the box: *Players, PlayerHelpers, Builders, Wizards* and finally *Immortals*. We could change these but then we'd need to update our Default commands to use the changes. We want to keep this simple, so instead we map our different roles on top of this permission ladder. 

1. `Players` are the normal players. 
2. `PlayerHelpers` are like `Players` except they also have the ability to create/edit new help entries. This the GM could grant to players who are willing to help the GM with writing lore or custom logs for everyone. 
3. `Builders` is not used in our case since the GM should be the only world-builder. 
4. `Wizards` is the permission level the GM should have. Wizards can do everything builders can (create/describe rooms etc) but also kick players and grant lower-level permissions. 
5. `Immortals`-level permission would be the administrator of the server, the one with the ability to restart/shutdown the server as well as uplifting Players to `Wizard`. This user is often also the [superuser](https://github.com/evennia/evennia/wiki/Building%20Permissions#the-super-user). 

### How to grant permissions

Only `Immortals` can (by default) change permission level. Only they have access to the `@perm` command: 

```
> @perm Yvonne
Permissions on Yvonne: players

> @perm Yvonne = Wizards
> @perm Yvonne
Permissions on Yvonne: players, wizards

> @perm/del Yvonne = Wizards
> @perm Yvonne
Permissions on Yvonne: players
```

As seen, there is no need to remove the basic `Players` permission when adding the higher permission: the highest will be used and can then be removed. Permission level names are *not* case sensitive. 

> Don't forget that the default permission levels are always plural. So it must be `Wizards`, not `Wizard`. Evennia can work with any type of identifier as a lock, so it won't complain if you enter the wrong one - you will just find the player does not get the access they expect. 

### Optional: Making a GM-granting command

Use of `@perm` works out of the box, but it's really the bare minimum. Would it not be nice if other players could tell at a glance who the GM is? Also, we shouldn't really need to remember that the permission level is called "Wizards". It would be easier if we could just do `@gm <player>` and `@notgm <player>` and at the same time change something make the new GM status apparent.

So let's make this possible. This is what we'll do: 

1. We'll customize the default Character class. If an object of this class has a particular flag, its name will have the string`(GM)` added to the end. 
2. We'll add a new command, for the server admin to assign the GM-flag properly. 

#### Character modification

Let's first start by customizing the Character. We recommend you browse the beginning of the [Player](Players) page to make sure you know how Evennia differentiates between the OOC "Player objects" (not to be confused with the `Players` permission, which is just a string specifying your access) and the IC "Character objects". 

Open `mygame/typeclasses/characters.py` and modify the default `Character` class: 

```python
# in mygame/typeclasses/characters.py

# [...]

class Character(DefaultCharacter):
    # [...]
    def get_display_name(self, looker, **kwargs):
        """
        This method customizes how character names are displayed. We assume
        only permissions of types "Immortals" and "Wizards" require
        special attention.
        """
        name = self.key
        selfplayer = self.player     # will be None if we are not puppeted
        lookplayer = looker.player   #              - " -

        if selfplayer and selfplayer.db.is_gm:
           # A GM. Show name as name(GM)
           name = "%s(GM)" % name

        if lookplayer and \
          lookplayer.permissions.get("Immortals") or lookplayer.db.is_gm:
            # Immortals/GMs see name(#dbref) or name(GM)(#dbref)"
            return "%s(#%s)" % (name, self.id) 
        else:
            return name

```

Above, we change how the Character's name is displayed: If the player controlling this Character is a GM, we attach the string `(GM)` to the Character's name so everyone can tell who's the boss. If we ourselves are Immortals or GM's we will see database ids attached to Characters names, which can help if doing database searches against Characters of exactly the same name. We base the "gm-ingness" on having an flag (an [Attribute](Attributes)) named `is_gm`. We'll make sure new GM's actually get this flag below.  

> **Extra exercise:** This will only show the `(GM)` text on *Characters* puppeted by a GM player, that is, it will show only to those in the same location. If we wanted it to also pop up in, say, `who` listings and channels, we'd need to make a similar change to the `Player` typeclass in `mygame/typeclasses/players.py`. We leave this as an exercise to the reader. **Hint:** In the Player class, "self" would already represent the player object from the onset.

#### New @gm/@ungm command

We will describe in some detail how to create and add an Evennia [command](Commands) here with the hope that we don't need to be as detailed when adding commands in the future. We will build on Evennia's default "mux-like" commands here. 

Open `mygame/commands/command.py` and add a new Command class at the bottom: 

```python
# in mygame/commands/command.py

# [...]

import evennia

class CmdMakeGM(MuxCommand): 
    """
    Change a player's GM status

    Usage:
      @gm <player>
      @ungm <player>

    """
    key = "@gm"
    aliases = "@ungm"
    locks = "cmd:perm(Immortals)"
    help_category = "RP"

    def func(self):
        "Implement the command"
        caller = self.caller

        if not self.args:
            caller.msg("Usage: @gm player or @ungm player")
            return

        playerlist = evennia.search_player(self.args) # returns a list
        if not playerlist:
            caller.msg("Could not find player '%s'" % self.args)
            return
        elif len(playerlist) > 1:
            caller.msg("Multiple matches for '%s': %s" % (self.args, playerlist))
            return
        else:
            player = playerlist[0] 

        if self.cmdstring == "@gm":
            # turn someone into a GM
            if player.permissions.get("Wizards"):
                caller.msg("Player %s is already a GM." % player)
            else:
                player.permissions.add("Wizards")
                caller.msg("Player %s is now a GM." % player)
                player.msg("You are now a GM (changed by %s)." % caller)
                player.character.db.is_gm = True
        else:
            # revoke GM status from someone
            if not player.permissions.get("Wizards"):
                caller.msg("Player %s is not a GM." % player)             
            else:
                player.permissions.remove("Wizards")
                caller.msg("Player %s is no longer a GM." % player)
                player.msg("You are no longer a GM (changed by %s)." % caller)
                del player.character.db.is_gm

```                

All the command does is to locate the player target and assign it the `Wizards` permission if we used `@gm` or revoke it if using the `@unban` command. We also set/unset the `is_gm` Attribute that is expected by our new `Character.get_display_name` method from earlier.

> We could have made this into two separate commands or opted for a syntax like `@gm/revoke <playername>`. Instead we examine how this command was called (stored in `self.cmdstring`) in order to act accordingly. What way to use is more a matter of what is practical than anything. 

To actually make this command available (only to Immortals, due to the lock on it), we add it to the default Player command set. Open the file `mygame/commands/default_cmdsets.py` and find the `PlayerCmdSet` class: 

```python
# mygame/commands/default_cmdsets.py

# [...]
from commands.command import CmdMakeGM

class PlayerCmdSet(default_cmds.PlayerCmdSet):
    # [...]
    def at_cmdset_creation(self):
        # [...]
        self.add(CmdMakeGM())

``` 

Finally, issue the `@reload` command to update the server to your changes. Immortal-level players (or the superuser) should now have the `@gm/@ungm` command available. 

## Character sheet

## Dice roller

## Rooms

## Channels

## PMs 