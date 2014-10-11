This tutorial explains how you can create vehicles that can move around in your world. The tutorial will explain how to create a train, but this can be equally applied to create other kind of vehicles (cars, planes, boats, spaceships, submarines, ...).

###How it works
Objects in Evennia have an interesting property: you can put any object inside another object. This is most obvious in rooms: a room in Evennia is just a specific type of object that holds other objects (including players).

Our train will be similar: it will be an object in which other objects can get inside.
### Creating our train object
The first step we need to do is create our train object, including a new typeclass.
To do this, create a new file, for instance in `gamesrc/objects/train.py` with the following content:
```python
from ev import Object

class TrainObject(Object):

    def at_object_creation(self):
        #We'll add in code here later.
        pass

```
Now we can create our train in our game:
```
@create/drop train:train.TrainObject
You create a new TrainObject: train.
```
Now this is just an object that doesn't do much yet... but we can already force our way inside it:
```
@ex train
------------------------------------------------------------------------------
Name/key: train (#70)
Typeclass: TrainObject (game.gamesrc.objects.train.TrainObject)
Location: Limbo (#2)
Permissions: Default
Locks:call:true(); control:id(1); delete:id(1) or perm(Wizards); edit:perm(Wizar
ds);
      examine:perm(Builders); get:all(); puppet:pperm(Immortals);
      tell:perm(Wizards); view:all()
Persistent attributes:
 desc = You see nothing special.
------------------------------------------------------------------------------
@tel #70
train
 You see nothing special.
Teleported to train.
@tel limbo
Limbo
 Welcome to your new Evennia-based game. From here you are ready to begin
development. Visit http://evennia.com if you should need help or would like to
participate in community discussions. If you are logged in as User #1 you can
create a demo/tutorial area with '@batchcommand contrib.tutorial_world.build'.
Log out and create a new non-admin account at the login screen to play the
tutorial properly.
Exits: north
You see: train
Teleported to Limbo.
```
###Entering and leaving the train
Using the `@tel`command like shown above is obviously not what we want: normal players will never be able to enter the train!
To fix that we need to create some commands: one for entering the train and another for leaving it again.

Let's create a file in `gamesrc/commands/train.py`:
```python
from ev import Command, CmdSet

class CmdEnterTrain(Command):
    key = "enter train"
    locks = "cmd:all()"

    def func(self):
        train = self.obj
        self.caller.msg("You board the train.")
        self.caller.move_to(train)

class CmdLeaveTrain(Command):
    key = "leave train"
    locks = "cmd:all()"

    def func(self):
        train = self.obj
        parent = train.location
        self.caller.move_to(parent)

class CmdSetTrain(CmdSet):

    def at_cmdset_creation(self):
        self.add(CmdEnterTrain())
        self.add(CmdLeaveTrain())
```
The commands are obvious: CmdEnterTrain moves the location of the player to inside the train and CmdLeaveTrain does the opposite: it moves the player back to the current location of the train (back outside).

To make the commands work we need to add them to our train typeclass:
```python
from ev import Object

from game.gamesrc.commands.train import CmdSetTrain

class TrainObject(Object):

    def at_object_creation(self):
        self.cmdset.add_default(CmdSetTrain)

```

If we now `@reload` our game and reset our train, those commands should work and we can now enter and leave the train:
```
@reload
 Server restarting ...
 ... Server restarted.
@typeclass/force/reset train = train.TrainObject
train updated its existing typeclass (game.gamesrc.objects.train.TrainObject).
Creation hooks were run. All old attributes where deleted before the swap.
enter train
You board the train.
train
leave train
Limbo
 Welcome to your new Evennia-based game. From here you are ready to begin
development. Visit http://evennia.com if you should need help or would like to
participate in community discussions. If you are logged in as User #1 you can
create a demo/tutorial area with '@batchcommand contrib.tutorial_world.build'.
Log out and create a new non-admin account at the login screen to play the
tutorial properly.
Exits: north
You see: train
```
###Locking down the commands
If you have played around a bit, you've probably figured out that you can use `leave train` when outside the train and `enter train` when inside. This doesn't make any sense...so let's go ahead and fix that.
We need to tell Evennia that you can not enter the train when you're already inside or leave the train when you're outside. A possible solution to this is the lock functions: we will lock down the commands so that they can only be called if the player is at the correct location.

Right now we set the lock functions to `cmd:all()`. This means that everyone can run those commands as long as they are in the same room as the train or inside the train. We're going to change this to check the location of the player and act accordingly.

First of all we need to create a new lock function. Evennia comes with many builtin already, but none that we can use. Create a new file in `gamesrc/lockfuncs.py`:
```python
def cmdinside(accessing_obj, accessed_obj, *args, **kwargs):
    return accessed_obj.obj == accessing_obj.location
```
You will also probably need to edit your `settings.py` file:
```python
...
LOCK_FUNC_MODULES = ["src.locks.lockfuncs",
                     "game.gamesrc.lockfuncs"]
...
```

Our new lock function, `cmdinside`, can be used inside of functions. `accessed_obj` is the Command object (in our case this will be `CmdEnterTrain` and `CmdLeaveTrain`. Every command has an `obj` property: this is the owner of the command. Since we added those commands to our train object, the owner will be that train object.
`accessing_obj` is the object that called the command: the player in our case.

What this function do is check that the player's location is the same as the train object. If it is it means the player is inside the train. Otherwise it means the player is somewhere else.

The next step is to actually use this new lock function:
```python
...
class CmdEnterTrain(Command):
    key = "enter train"
    locks = "cmd:not cmdinside()"
...
class CmdLeaveTrain(Command):
    key = "leave train"
    locks = "cmd:cmdinside()"
...
```
Notice how we use the `not` here so that we can use the same `cmdinside` to check if we are inside and outside, without having to create two separate lock functions.

After a `@reload` our commands should be locked down. _But!_ If you're logged in as super user (the first user), then they won't work: the super user ignores lock functions. To still try it you need to `@quell` first.
###Making our train move
Now that we can enter and leave the train, it's time to make it move. There are different things we need to consider for this:
* Who can control your vehicle? The first player to enter it, only players that have a certain "drive" skill, automatically?
* Where should it go? Can the player steer the vehicle to go somewhere else or will it always follow the same route?

For our example train we're going to go with automatic movement through a predefined route. The train will stop for a bit at the start and the end of the route to allow players to enter and leave it.

Go ahead and create some rooms for our train and keep a note of the room id (using the `@ex` command). Next we are going to change our train a bit:
```python
from ev import Object, search_object

from game.gamesrc.commands.train import CmdSetTrain

class TrainObject(Object):

    def at_object_creation(self):
        self.cmdset.add_default(CmdSetTrain)
        self.db.driving = False
        #The direction our train is driving (1 for forward, -1 for backwards)
        self.db.direction = 1
        #The rooms our train will pass through
        self.db.rooms = ["#2", "#47", "#50", "#53", "#56", "#59"]

    def start_driving(self):
        self.db.driving = True

    def stop_driving(self):
        self.db.driving = False

    def goto_next_room(self):
        currentroom = self.location.dbref
        idx = self.db.rooms.index(currentroom) + self.db.direction

        if idx < 0 or idx >= len(self.db.rooms):
            #We reached the end of our path
            self.stop_driving()
            #Reverse the direction of the train
            self.db.direction *= -1
        else:
            roomref = self.db.rooms[idx]
            room = search_object(roomref)[0]
            self.move_to(room)
            self.msg_contents("The train is moving forward to %s." % (room.name, ))

```
We added a lot of code here. Since we changed the `at_object_creation` to add in variables we will have to reset our train object like earlier (using the `@typeclass` command).

We are keeping track of a few different things now: whether the train is moving or standing still, which direction the train is heading to and what rooms the train will pass through.

We also added some functions: one to start moving the train, another to stop and a third that actually moves the train to the next room in the list. Or makes it stop driving if it reaches the last stop.

Let's try it out:
```
@reload
 Server restarting ...
 ... Server restarted.
@typeclass/force/reset train = train.TrainObject
train updated its existing typeclass (game.gamesrc.objects.train.TrainObject).
Creation hooks were run. All old attributes where deleted before the swap.
enter train
You board the train.
train
@py here.goto_next_room()
>>> here.goto_next_room()
The train is moving forward to Following a railroad.
<<< None
```
###Adding in scripts
Now that our train can move, we need to allow it to move on its own, without us having to force it by manually calling the `goto_next_room` method.

To do this we will create two scripts: one script that runs when the train is stopped and is responsible for starting the train after a short moment. The other script will take care of the driving.

Let's make a new file in `gamesrc/scripts/train.py`
```python
from ev import Script

class TrainStoppedScript(Script):
    def at_script_creation(self):
        self.key = "trainstopped"
        self.interval = 30
        self.persistent = True
        self.repeats = 1
        self.start_delay = True

    def at_repeat(self):
        self.obj.start_driving()

    def at_stop(self):
        self.obj.scripts.add(TrainDrivingScript)


class TrainDrivingScript(Script):
    def at_script_creation(self):
        self.key = "traindriving"
        self.interval = 1
        self.persistent = True

    def is_valid(self):
        return self.obj.db.driving

    def at_repeat(self):
        self.obj.goto_next_room()

    def at_stop(self):
        self.obj.scripts.add(TrainStoppedScript)

```

Those scripts works as a state system: when the train is stopped, it waits for 30 seconds and then starts the driving. When the train is driving, it moves to the next room every second.
Both scripts take care of adding the other one once they are done.

As last step we need to link that script to our train, reload the game and reset our train again, and we're ready to ride it around!

```python
class TrainObject(Object):

    def at_object_creation(self):
         ...
        self.scripts.add(TrainStoppedScript)

```

```
@reload
 Server restarting ...
 ... Server restarted.
@typeclass/force/reset train = train.TrainObject
train updated its existing typeclass (game.gamesrc.objects.train.TrainObject).
Creation hooks were run. All old attributes where deleted before the swap.
enter train
You board the train.
train
The train is moving forward to Following a railroad.
The train is moving forward to Following a railroad.
The train is moving forward to Following a railroad.
The train is moving forward to Following a railroad.
The train is moving forward to A station.
leave train
A station
Exits: west
You see: train
```

Our train will stop 30 seconds at each stop and then start riding to the other end.
###Expanding
This train is very basic and still has some flaws. For instance it is possible to enter or leave it in mid-ride.

Some things that can be improved:
* Make it look like a train.
* Have a train conductor that can override the automatic start/stop.
* Have in-between stops between the start- and end station
* Have a railroad track instead of hardcoding the rooms in the train object. The train will follow the track. Some track segments can split to lead to two different rooms and a player can switch the direction to which room it goes.
* Create another kind of vehicle!