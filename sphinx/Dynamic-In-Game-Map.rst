Dynamic In Game Map
===================

Introduction
------------

An often desired feature in a MUD is to show an in-game map to help
navigation. The `Static in-game map`_ tutorial solves this by creating a
*static* map, meaning the map is pre-drawn once and for all - the rooms
are then created to match that map. When walking around, parts of the
map is then cut out and displayed next to the room description.

In this tutorial we’ll instead do it the other way around; We will
dynamically draw the map based on the relationships we find between
already existing rooms.

The grid of rooms
-----------------

There are at least two requirements needed for this tutorial to work.

#. The structure of your mud has to follow a logical layout. Evennia
   supports the layout of your world to be ‘logically’ impossible with
   rooms looping to themselves or exits leading to the other side of the
   map. Exits can also be named anything, from “jumping out the window”
   to “into the fifth dimension”. For simplicity, this tutorial assumes
   you can only move in the cardinal directions [N, E, S, W].
#. Rooms must be connected and linked together for the map to generated
   correctly. Vanilla Evennia comes with a admin command `@tunnel`_ that
   allows a user to create rooms in the cardinal directions, but
   additional work is needed to assure that rooms are connected. For
   example, if you ``@tunnel`` east and then immediately back west
   you’ll find that you have created two completely stand-alone rooms,
   so care is needed if you want to create a “logical” layout. In this
   tutorial we assume you have such a grid of rooms that we can generate
   the map from.

Concept
-------

Before getting into the code, it is beneficial to understand and
conceptualize how this is going to work. The idea is analogous to a worm
that starts at your current position and ‘walks’ outward from it,
mapping its route as it goes. Once it has traveled a pre-set distance it
stops and starts over in another direction. An important note is that we
want system which is easily callable and not too complicated. Therefore
we will wrap this entire code into a custom Python class - not a
typeclass- as this doesn’t use any core objects from evennia itself.

We are going to create something that displays like this when you type
‘look’:

::

    Hallway

          [.]   [.]
          [@][.][.][.][.]
          [.]   [.]   [.]

    The distant echoes of the forgotten
    wail throughout the empty halls.

    Exits: North, East, South

Your current location is defined by the ‘@’ while the ’[.]’s are simply
other rooms that the “worm” has seen since departing from your location.

Setting up the map display
--------------------------

First we must define the components we will use to display the map.
First we define the two symbols we will use for the map. These will
correlate to an Attribute stored on the room. We also set up a symbol
for when there is no such Attribute on the Room (like when you try out
the map on an existing set of rooms). Assuming your game folder is named
``mygame``, we create this code in ``mygame/world/map.py.``

.. code:: python

    # mygame/world/map.py

    # the symbol is identified with a key "sector_type" on the 
    # Room. Keys None and "you" must always exist. 
    SYMBOLS = {
            None : ' . ', # for rooms without sector_type Attribute 
            'you' : '[@]',
        'SECT_INSIDE': '[.]'
    }

The next step we start building the custom class ``Map``. It will hold
all methods we’ll need.

.. code:: python

    # mygame/world/map.py

    class Map(object):

        def __init__(self, ch, max_width=9, max_length=9):
            self.ch = ch
            self.max_width = max_width
            self.max_length = max_length
            self.worm_has_mapped = {}
            self.curX = None
            self.curY = None

-  ``self.ch`` is inspired by Diku and is the same as evennias
   ``self.caller``, normally your Character object.
-  ``self.max_width/length`` determine the max width and length of the
   map that will be generated. Note that it’s important that these
   variables are set to *odd* numbers to make sure the display area has
   a center point.
-  ``self.worm_has_mapped`` is building off the worm analogy above. This
   dictionary will store all rooms the “worm” has mapped as well as its
   relative position within the grid. This is the most important
   variable as it acts as a ‘checker’ and ‘address book’ that is able to
   tell us where the worm has been and what it has mapped so far.
-  ``self.curX/Y`` are coordinates representing the worm’s current
   location on the grid.

Before any sort of mapping can actually be done we need to create an
empty display area and do some sanity checks on it by using the
following methods.

.. code:: python

    # mygame/world/map.py

    class Map(object):
        ...

        def create_grid(self):
            # This method simply creates an empty grid/display area
            # with the specified variables from __init__(self):
            board = []
            for row in range(self.max_width):
                board.append([])
                for column in range(self.max_length):
                    board[row].append('   ')
            return board

        def check_grid(self):
            # this method simply checks the grid to make sure 
            # that both max_l and max_w are odd numbers.
            return True if self.max_length % 2 != 0 or self.max_width % 2 != 0\
                else False

Before we can set our worm on its way, there is actually a science
behind all this called ‘Graph Traversing’. In Pseudo code what we are
trying to accomplish is this:

.. code:: python

    # pseudo code

    def draw_room_on_map(room, max_distance):
        self.draw(room)

        if max_distance == 0:
            return

        for exit in room.exits:
            if self.has_drawn(exit.destination): continue
            self.draw_room_on_map(exit.destination, max_distance - 1)

The beauty of Python is that our actual code of doing this doesn’t
differ much if at all from this Pseudo code example.

-  ``max_distance`` is a variable indicating to our Worm how many rooms
   AWAY from your current location will it map. Obviously the larger the
   number the more time it will take if your current location has many
   many rooms around you.

The first hurdle here is what value to use for ‘max\_distance’.

If you want to develop a system where the map is fixed throughout then
simple remember that if you are placed in the center and ``max_length``
and ``max_width`` are ``9``, then the worm can only go ``4`` spaces in
either direction.

::

    [.][.][.][.][@][.][.][.][.]
     4  3  2  1  0  1  2  3  4   

In this tutorial we’ve used ``9`` for the width and height of the
display grid, so ``max_distance`` must be ``4``. If you set a larger
value you’ll end up with an ``IndexError`` because the worm is trying to
map a room outside your display area.

    Alternatively, the max\_distance can be set dynamically based on the
    size of the display area. As your width/length changes it becomes a
    simple algebraic linear relationship which is simply
    ``max_distance = (min(max_width, max_length) -1) / 2``.

Building the mapper
-------------------

Now we can start to fill our Map object with some methods. We are still
missing a few methods that are very important:

-  ``self.draw(self, room)`` - responsible for actually drawing room to
   grid.
-  ``self.get_all_room_exits(self, room)`` - eturns a list of all the
   exits found in a room.
-  ``self.has_drawn(self, room)`` - checks to see if the room has been
   mapped and worm has already been here.
-  ``self.median(self, number)`` - a simple utility method that finds
   the median (middle point) from 0, n
-  ``self.update_pos(self, room, exit_name)`` - updates the worm’s
   physical position by reassigning self.curX/Y. .accordingly
-  ``self.start_loc_on_grid(self)`` - the very first initial draw on the
   grid representing your location in the middle of the grid
-  ’self.show\_map\ ``- after everything is done convert the map into a readable string``
-  ``self.draw_room_on_map(self, room, max_distance)`` - the main method
   that ties it all together.\`

Now that we know which methods we need, let’s refine our initial
``__init__(self)`` to pass some conditional statements and set it up to
start building the display.

.. code:: python

    #mygame/world/map.py

    class Map(object):

        def __init__(self, ch, max_width=9, max_length=9):
            self.ch = ch
            self.max_width = max_width
            self.max_length = max_length
            self.worm_has_mapped = {}
            self.curX = None
            self.curY = None

            if self.check_grid():
                # we have to store the grid into a variable
                self.grid = self.create_grid()
                # we use the algebraic relationship
                self.draw_room_on_map(ch.location, 
                                      ((min(max_width, max_length) -1 ) / 2)

Here we check to see if the parameters for the grid are okay, then we
create an empty canvas and map our initial location as the first room!

As mentioned above, the code for the ``self.draw_room_on_map()`` is not
much different than the Pseudo code. The method is shown below:

.. code:: python

    def draw_room_on_map(self, room, max_distance):
        self.draw(room)

        if max_distance == 0:
            return

        for exit in self.get_all_room_exits(room):
            if self.has_drawn(exit.destination): continue

            # this setup doesn't support exits that are 'up' or 'down' it 
            # makes the map all funky. So if it encounters an exit named up/down 
            # it simply skips it. It would be a great project if someone want 
            # to implement it!         
            if exit.name.lower == 'up' or exit.name.lower() == 'down': continue
            self.update_pos(room, exit.name.lower())
            self.draw_room_on_map(exit.destination, max_distance - 1)

The first thing the “worm” does is to draw your current location in
``self.draw``. Lets define that…

.. code:: python

    #mygame/word/map.py

    def draw(self, room):
        # draw initial ch location on map first!
        if room == self.ch.location:
            self.start_loc_on_grid()
            self.worm_has_mapped[room] = [self.curX, self.curY]
        else:
            # map all other rooms
            self.worm_has_mapped[room] = [self.curX, self.curY]
            # this will use the sector_type Attribute or None if not set.
            self.grid[self.curX][self.curY] = SYMBOLS[room.db.sector_type]

In ``self.start_loc_on_grid()``:

.. code:: python

    def median(self, num):
        lst = sorted(range(0, num))
        n = len(lst)
        m = n -1
        return (lst[n/2] + lst[m/2]) / 2.0

    def start_loc_on_grid(self):
        x = self.median(self.max_width)
        y = self.median(self.max_length)
        # x and y are floats by default, can't index lists with float types
        x, y = int(x), int(y) 

        self.grid[x][y] = SYMBOLS['you']
        self.curX, self.curY = x, y # updating worms current location

After the system has drawn the current map it checks to see if the
max\_distance is 0 which since this is the inital start phase it is not.

Next it moves on to check for all exits in the room. Lets define
``self.get_all_room_exits()``.

.. code:: python

    def self.get_all_room_exits(self, room):
        # this method you have to be careful with, depending on your 
        # mud set up and what objects have 'destination' defined.
        # Say for example you have a magical mirror object lying in a 
        # room, with a destination set - this method will pick it up 
        # and add it to the list of places the worm will try to map.
        # It can cause all sorts of strange behaviors.

        room_exits = []
        for stuff in room.contents:
            if stuff.destination:
                room_exits.append(stuff)
        return room_exits

Now for inside the iteration once we have each individual exit in the
room. The first thing it does is check if the room the Worm is in has
been mapped already.. lets define that…

.. code:: python

    def has_drawn(self, room):
        return True if room in self.worm_has_mapped.keys() else False

If ``has_drawn`` returns ``False`` that means the worm has found a room
that hasn’t been mapped yet. It will then ‘move’ there. The self.curX/Y
sort of lags behind, so we have to make sure to track the position of
the worm; we do this in ``self.update_pos()`` below.

.. code:: python

    def update_pos(self, room, exit_name):
        # this ensures the coordinates stays up to date 
        # to where the worm is currently at.
        self.curX, self.curY = \
          self.worm_has_mapped[room][0], self.worm_has_mapped[room][1]

        # now we have to actually move the pointer 
        # variables depending on which 'exit' it found
        if exit_name == 'east':
            self.curY += 1
        elif exit_name == 'west':
            self.curY -= 1
        elif exit_name == 'north':
            self.curX -= 1
        elif exit_name == 'south':
            self.curX += 1

Once the system updates the position of the worm it feeds the new room
back into the original ``draw_room_on_map()`` and starts the process all
over again..

That is essentially the entire thing. The final method is to bring it
all together and make a nice presentational string out of it using the
``self.show_map()`` method.

.. code:: python

    def show_map(self):
        map_string = ""
        for row in self.grid:
            map_string += " ".join(row)
            map_string += "\n"

        return map_string

Using the map
-------------

In order for the map to get triggered we store it on the Room typeclass.
If we put it in ``return_appearance`` we will get the map back every
time we look at the room.

.. code:: python

    #mygame/typeclasses/rooms.py

    from evennia import DefaultRoom
    from world.map import Map

    class Room(DefaultRoom):
        
        def return_appearance(self, looker):
            # [...]
            string = "%s\n" % Map(looker).show_map()
            # Add the room description under the map     
            string += "\n{c%s{n\n" % self.get_display_name(looker)
            # [other existing code that adds the room contents etc to the string] 
            return string 

Obviously this method of generating maps doesn’t take into account of
any doors or exits that are hidden.. etc.. but hopefully it serves as a
good base to start with. Like previously mentioned, it is very important
to have a solid foundation on rooms before implementing this. You can
try this on vanilla evennia by using @tunnel and essentially you can
just create a long straight/edgy non-looping rooms that will show on
your in-game map.

The above example will display the map above the room description. You
could also use an `EvTable`_ to place description and map next to each
other. Some other things you can do is to have a `Command`_ that
displays with a larger radius, maybe with a legend and other features.

Below is the whole map.py for your reference:

.. code:: python

    #mygame/world/map.py

    # These are keys set with the Attribute sector_type on the room.
    # The keys None and "you" must always exist.
    SYMBOLS = {
        None : ' . ',  # for rooms without a sector_type attr
        'you' : '[@]',
        'SECT_INSIDE': '[.]'
    }

    class Map(object):

        def __init__(self, ch, max_width=9, max_length=9):
            self.ch = ch
            self.max_width = max_width
            self.max_length = max_length
            self.worm_has_mapped = {}
            self.curX = None
            self.curY = None

            if self.check_grid():
                # we actually have to store the grid into variable
                self.grid = self.create_grid()
                self.draw_room_on_map(ch.location, 
                                     ((min(max_width, max_length) -1 ) / 2))
        
        def update_pos(self, room, exit_name):
            # this ensures the pointer variables always 
            # stays up to date to where the worm is currently at.
            self.curX, self.curY = \
               self.worm_has_mapped[room][0], self.worm_has_mapped[room][1]

            # now we have to actually move the pointer 
            # variables depending on which 'exit' it found
            if exit_name == 'east':
                self.curY += 1
            elif exit_name == 'west':
                self.curY -= 1
            elif exit_name == 'north':
                self.curX -= 1
            elif exit_name == 'south':
                self.curX += 1

        def draw_room_on_map(self, room, max_distance):
            self.draw(room)

            if max_distance == 0:
                return

            for exit in self.get_all_room_exits(room):
                if self.has_drawn(exit.destination): continue
            
                # this setup doesn't support exits that are 'up' or 'down' it 
                # makes the map all funky. So if it encounters an exit named up/down 
                # it simply skips it. It would be a great project if someone want 
                # to implement it! 
                if exit.name.lower == 'up' or exit.name.lower() == 'down': continue
                self.update_pos(room, exit.name.lower())
                self.draw_room_on_map(exit.destination, max_distance - 1)

        def draw(self, room):
            # draw initial ch location on map first!
            if room == self.ch.location:
                self.start_loc_on_grid()
                self.worm_has_mapped[room] = [self.curX, self.curY]
            else:
                # map all other rooms
                self.worm_has_mapped[room] = [self.curX, self.curY]
                # this will use the sector_type Attribute or None if not set.
                self.grid[self.curX][self.curY] = SYMBOLS[room.db.sector_type]      

        def median(self, num):
            lst = sorted(range(0, num))
            n = len(lst)
            m = n -1
            return (lst[n/2] + lst[m/2]) / 2.0
       
        def start_loc_on_grid(self):
            x = self.median(self.max_width)
            y = self.median(self.max_length)
            # x and y are floats by default, can't index lists with float types
            x, y = int(x), int(y) 

            self.grid[x][y] = SYMBOLS['you']
            self.curX, self.curY = x, y # updating worms current location
         

        def has_drawn(self, room):
            return True if room in self.worm_has_mapped.keys() else False


        def create_grid(self):
            # This method simply creates an empty grid 
            # with the specified variables from __init__(self):
            board = []
            for row in range(self.max_width):
                board.append([])
                for column in range(self.max_length):
                    board[row].append('   ')
            return board

        def check_grid(self):
            # this method simply checks the grid to make sure 
            # both max_l and max_w are odd numbers
            return True if self.max_length % 2 != 0 or \
                        self.max_width % 2 != 0 else False


        def get_all_room_exits(self, room):
            # this method you have to be careful with, depending on your 
            # mud set up and what objects have 'destination' defined.
            # Say for example you have a magical mirror object lying in a 
            # room, with a destination set - this method will pick it up 
            # and add it to the list of places the worm will try to map.
            # It can cause all sorts of strange behaviors.

            room_exits = []
            for stuff in room.contents:
                if stuff.destination:
                    room_exits.append(stuff)
            return room_exits


        def show_map(self):
            map_string = ""
            for row in self.grid:
                map_string += " ".join(row)
                map_string += "\n"

            return map_string

.. _Static in-game map: Static-In-Game-Map.html
.. _@tunnel: https://github.com/evennia/evennia/wiki/Default-Command-Help#tunnel-cmdtunnel
.. _EvTable: https://github.com/evennia/evennia/wiki/evennia.utils.evtable
.. _Command: Commands.html
