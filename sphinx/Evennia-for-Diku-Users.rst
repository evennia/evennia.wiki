Evennia for Diku Users
======================

Evennia represents a learning curve for those who used to code on
`Diku`_ type MUDs. The main reason for this learning curve is because
you will have to get rid of C programming habits. Once you have hurdled
the transition you will be welcomed by a game engine that allows you to
spend more time programming the features of your game than trying to fix
the bugs that got created by fixing other bugs. All the experienced Diku
Coders will occasionally have flashbacks of memory leaks and random
crashes that can be easily avoided in Evennia because of Pythons
wonderful error catching system.

Core Differences
~~~~~~~~~~~~~~~~

The biggest and main difference between Evennia and any other major mud
codebase is that Evennia is written purely in Python, and because Python
is an interpreted language if anything doesn’t go right in-game it
normally doesn’t bring the whole mud down. Unlike C favoured muds, even
the most minor of bugs can bring an entire game to a standstill. Evennia
has all game data is stored in a SQL database, as opposed to, Vanilla
Diku type engines save everything in flat files which limits the
potential of many extended features.

Some Familiar Things
~~~~~~~~~~~~~~~~~~~~

Diku expresses the character object referenced normally by:

``struct char ch*`` then all character-related fields can be accessed by
``ch->``. In Evennia, one must pay attention to what object you are
using, and when you are accessing another through back-handling, that
you are accessing the right object. In Diku C, accessing character
object is normally done by:

.. code:: c

    /* creating pointer of both character and room struct */

    void(struct char ch*, struct room room*){
        int dam;
        if (ROOM_FLAGGED(room, ROOM_LAVA)){
            dam = 100
            ch->damage_taken = dam
        };
    };

As an example for creating Commands in Evennia via the
``from evennia import Command`` the character object that calls the
command is denoted by a class property as ``self.caller``. In this
example ``self.caller`` is essentially the ‘object’ that has called the
Command, but most of the time it is a Player object. For a more familiar
Diku feel, create a variable that becomes the player object as:

.. code:: python

    #mygame/commands/command.py

    from evennia import Command

    class CmdMyCmd(Command):
        """
        This is a Command Evennia Object
        """
        
        [...]

        def func(self):
            ch = self.caller
            # then you can access the player object directly by using the familiar ch.
            ch.msg("...")
            player_name = ch.name
            race = ch.db.race

As mentioned above, care must be taken what specific object you are
working with. If focused on a room object and you need to access the
player object:

.. code:: python

    #mygame/typeclasses/room.py

    from evennia import DefaultRoom

    class MyRoom(DefaultRoom):
        [...]

        def is_player_object(self, object):
            # a test to see if object is a player
            [...]

        def myMethod(self):
            #self.caller would not make any sense, since self refers to the
            # object of 'DefaultRoom', you must find the character obj first:
            for ch in self.contents:
                if self.is_player_object(ch):
                    # now you can access the player object with ch:
                    player_name = ch.name
                    race = ch.db.race

Emulating Evennia to Look and Feel Like A Diku/ROM
--------------------------------------------------

To emulate a Diku Mud on Evennia some work has to be done before hand.
If there is anything that all coders and builders remember from Diku/Rom
days is the presence of VNUMs. Essentially all data was saved in flat
files and indexed by VNUMs for easy access. Evennia has the ability to
emulate VNUMS to the extent of categorising
rooms/mobs/objs/trigger/zones[…] into vnum ranges.

Evennia has objects that are called Scripts. As defined, they are the
‘out of game’ instances that exist within the mud, but never directly
interacted with. Scripts can be used for timers, mob AI, and even a
stand alone databases.

Because of their wonderful structure all mob, room, zone, triggers,
etc.. data can be saved in independently created global scripts.

Here is a sample mob file from a Diku Derived flat file.

.. code:: text

    #0
    mob0~
    mob0~
    mob0
    ~
       Mob0
    ~
    10 0 0 0 0 0 0 0 0 E
    1 20 9 0d0+10 1d2+0
    10 100
    8 8 0
    E
    #1
    Puff dragon fractal~
    Puff~
    Puff the Fractal Dragon is here, contemplating a higher reality.
    ~
       Is that some type of differential curve involving some strange, and unknown
    calculus that she seems to be made out of?  
    ~
    516106 0 0 0 2128 0 0 0 1000 E
    34 9 -10 6d6+340 5d5+5
    340 115600
    8 8 2
    BareHandAttack: 12
    E
    T 95

Each line represents something that the MUD reads in and does something
with it. This isn’t easy to read, but let’s see if we can emulate this
as a dictionary to be stored on a database script created in Evennia.

First, let’s create a global script that does absolutely nothing and
isn’t attached to anything. You can either create this directly in-game
with the @py command or create it in another file to do some checks and
balances if for whatever reason the script needs to be created again.
Progmatically it can be done like so:

.. code:: python

    from evennia import create_script

    mob_db = create_script("typeclasses.scripts.DefaultScript", key="mobdb",
                           persistent=True, obj=None)
    mob_db.db.vnums = {}

Just by creating a simple script object and assigning it a ‘vnums’
attribute as a type dictionary. Next we have to create the mob layout..

.. code:: python

    # vnum : mob_data

    mob_vnum_1 = {
                'key' : 'puff',
                'sdesc' : 'puff the fractal dragon',
                'ldesc' : 'Puff the Fractal Dragon is here, ' \
                          'contemplating a higher reality.',
                'ddesc' : ' Is that some type of differential curve ' \
                          'involving some strange, and unknown calculus ' \
                          'that she seems to be made out of?',
                [...]
            }

    # Then saving it to the data, assuming you have the script obj stored in a variable.
    mob_db.db.vnums[1] = mob_vnum_1

This is a very ‘caveman’ example, but it gets the idea across. You can
use the keys in the ``mob_db.vnums`` to act as the mob vnum while the
rest contains the data..

Much simpler to read and edit. If you plan on taking this route, you
must keep in mind that by default evennia ‘looks’ at different
properties when using the ``look`` command for instance. If you create
an instance of this mob and make its ``self.key = 1``, by default
evennia will say

``Here is : 1``

You must restructure all default commands so that the mud looks at
different properties defined on your mob.

.. _Diku: https://en.wikipedia.org/wiki/DikuMUD
