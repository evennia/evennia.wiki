One of the most sought after features in a MUD is normally having a dynamic over head in-game map. There is a great tutorial of how to create a [Static In-Game](https://github.com/evennia/evennia/wiki/Implementing-an-Overhead-In-Game-Map) map. However this tutorial allows a map to be dynamically generated as rooms are built.

There are at least two requirements needed before this tutorial to work. The structure of your mud has to follow a logical layout. Evennia does support game layouts to be as creative and 'logically' impossible by having rooms lead within rooms and all other sorts of possible ways for a character to traverse through your mud. However this tutorial only focuses, for simplicity, on the original cardinal directions [N, S, E, W, ]. The second requirement is rooms must be connected and linked together for the map to generated correctly. Vanilla Evennia comes with a admin command [@tunnel](https://github.com/evennia/evennia/wiki/Default-Command-Help#tunnel-cmdtunnel) that allows a user to create rooms (cardinally), however additional work must be done so that rooms that already exist are linked up to other existing rooms. Once you have a framework of rooms that easily resemble a grid then a map can be generated dynamically and effortlessly. 

Before getting into the code of how to implement this into your mud, it is beneficial to understand and conceptualize the idea of how this is going to work. The idea can be analogous to a worm that simply starts at your current position and 'walks' outward mapping. Making note of where this 'worm' has been and where it is going to go. After the Worm has seen a new room it maps it to a grid and simply repeats the process up to a specified radius where then the worm stops looking. A last important note is that our goal is to be able to create a system where its easily callable and not complicated. Therefore we will wrap this entire code into a custom class - not typeclass- as this doesn't use any core objects from evennia itself.

To begin we are going to create something that looks like this as shown when you type 'look':


    Hallway

          [.]   [.]
          [@][.][.][.][.]
          [.]   [.]   [.]

    The distant echoes of the forgotten
    wail throughout the empty halls.

    Exits: North, East, South

Your current location is defined by the '@' while the '[.]'s are simply other rooms that the worm has seen since departing from your location.

To begin we have to create an empty grid and define some symbols. The dimensions of this grid is very important because we always want a odd number for the width x length. The reason for this is that a 'middle' or 'median' is exactly a single spot as opposed to an even number where the median lays between two spots We also assuming 'mygame' is your main game folder.

Let's begin by defining the symbols that will be representing locations on the map...
```
#mygame/world/map.py

SYMBOLS = {
    	'you' : '[@]',
	    'SECT_INSIDE': '[.]'
}
```


The next step it to start building the custom class Map that will act as a storage for all appropriate methods.

```
#mygame/world/map.py

class Map(object):

    def __init__(self, ch, max_width=9, max_length=9):
        self.ch = ch
        self.max_width = max_width
        self.max_length = max_length
        self.worm_has_mapped = {}
        self.curX = None
        self.curY = None
```

We begin by creating the custom map object that, when initialized, it contains some important variables.

`self.ch` is simply my habits from Diku days this is the same as evennias `self.caller` this is, normally, your character object.

`self.max_*` are the two variables that determine the max width x length of the map that will be generated.

` self.worm_has_mapped` building off the analogy above this dictionary will store all rooms the Worm has mapped as well as its relative position within the grid. This is the most important variable as it acts as a 'checker' and 'address book' that is able to tell us where the worm has been and what it has mapped so far.

`self.curX/Y` these points will work together and act like a 'pointer' on the grid (don't confuse the term pointer with C pointers). These pointers will essentially represent the worms current location on the grid itself.

Before any sort of mapping can actually be done we need to create an empty grid first and do some sanity checks on it by using the following methods.

```
#mygame/world/map.py

class Map(object):
    ...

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
    # this method simply checks the grid to make sure the both max_l and max_w
    #  are odd numbers.
    return True if self.max_length % 2 != 0 or self.max_width % 2 != 0\
        else False
```

Now that we have created an empty grid for the Worm to draw on, we can now focus on replacing the relevant grid positions with appropriate stuff.

Before getting into that there is actually a science behind all this called 'Graph Traversing'. Which is essentially exactly the same analogy as the Worm.. In Pseudo code what we are trying to accomplish is this:

```
def draw_room_on_map(room, max_distance):
    self.draw(room)

    if max_distance == 0:
        return

    for exit in room.exits:
        if self.has_drawn(exit.destination): continue
        self.draw_room_on_map(exit.destination, max_distance - 1)
```

The beauty of Python is that our actual code of doing this doesn't differ much if at all from this Pseudo code example.

`max_distance` is a variable indicating to our Worm how many rooms AWAY from your current location will it map. Obviously the larger the number the more time it will take if your current location has many many rooms around you.

The first major hurdle here is what value do we use for 'max_distance'. Well here you can go two ways. If you want to develop a system where the map is fixed throughout then simple remember that if your max_length and max_width is 9 that means you can only go 4 spaces away if you are situated right in the middle. For our current example if you mean to stick with max_l/w at 9 that means your max_distance must be 4. If you don't follow this eventually you will get an IndexError because the worm is trying to map a room that doesn't exist on your grid.

To visually prove this:

```
[.][.][.][.][@][.][.][.][.]
 4  3  2  1  0  1  2  3  4   
```

If you want a more dynamic approach to change your max_distance as your width/length changes it becomes a simple algebraic linear relationship which I will not bore you with, but its simply:

`max_distance = (min(max_width, max_length) -1) / 2`

Now we can start to fill our Map object with some methods. We are still missing a few methods that are very important:

* `self.draw(self, room) # responsible for actually drawing room to grid`
* `self.get_all_room_exits(self, room) # returns a list of all the exits found in a room.`
* `self.has_drawn(self, room) # checks to see if the room has been mapped and worm has already been here.`
* `self.median(self, number) # a simple utility method that finds the median from 0, n`
* `self.update_pos(self, room, exit_name) # updates the worms physical position by reassigning self.curX/Y accordingly`
* `self.start_loc_on_grid(self) # the very first initial draw on the grid representing your location in the middle of the grid`
* 'self.show_map # after everything is done convert the map into a readable string`

and the main method that brings it all together

* `self.draw_room_on_map(self, room, max_distance) # does the hard work of our code.`


Now that we have acknowledged all the methods that will be used in our map generation let's refine our inital __init__(self) to pass some conditional statements then lead on in to our initial map generation.


```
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
            # we actually have to store the grid into variable
            self.grid = self.create_grid()
            self.draw_room_on_map(ch.location, ((min(max_width, max_length) -1 ) / 2)

```

Here we check to see if the parameters for the grid is okay then we create an empty canvas of the grid then we start the mapping with our initial location as the first room!

As mentioned above, the code for the `self.draw_room_on_map()` is not much different than the Pseudo code. The method is shown below:

```
def draw_room_on_map(self, room, max_distance):
    self.draw(room)

    if max_distance == 0:
        return

    for exit in self.get_all_room_exits(room):
        if self.has_drawn(exit.destination): continue

        # this setup doesn't support exits that are 'up' or 'down' it makes the map all funky
        # it would be a great project if someone else want to implement it! 
        # so if it encounters an exit named that.. simply skip it
        if exit.name.lower == 'up' or exit.name.lower() == 'down': continue
        self.update_pos(room, exit.name.lower())
        self.draw_room_on_map(exit.destination, max_distance - 1)
```

The first thing the Worm does is draw your current location in self.draw. Lets define that...


```
#mygame/word/map.py

def draw(self, room):
    # draw initial ch location on map first!
    if room == self.ch.location:
        self.start_loc_on_grid()
        self.worm_has_mapped[room] = [self.curX, self.curY]
   
    # map all other rooms
    self.worm_has_mapped[room] = [self.curX, self.curY]
    
    self.grid[self.curX][self.curY] = SYMBOLS[room.db.sector_type]
    # here if you defined an attribute on a room that exists in
    # your SYMBOLS dictionary is will update accordingly.   
```

In `self.start_loc_on_grid()`:

```
def median(self, num):
    lst = sorted(range(0, num))
    n = len(lst)
    m = n -1
    return (lst[n/2] + lst[m/2]) / 2.0

def start_loc_on_grid(self):
    x = self.median(self.max_width)
    y = self.median(self.max_length)
    x, y = int(x), int(y) # they are floats by default, can't index lists with float types

    self.grid[x][y] = SYMBOLS['you']
    self.curX, self.curY = x, y # updating worms current location
```


After it has drawn the current map it checks to see if the max_distance is 0 which since this is the inital start phase it is not.

It moves on to check for all exits in the room. Lets define `self.get_all_room_exits()`

```
def self.get_all_room_exits(self, room):
    # this method you have to be careful depending on your mud set up and what objects contain the
    # stuff.destination.. say for example you have an object laying in room that is a portal and has
    # a destination to it.. this method will pick it up and add it to the list where eventually the worm
    # will try to map it and cause all sorts of fun things.

    room_exits = []
    for stuff in room.contents:
        if stuff.destination:
            room_exits.append(stuff)
    return room_exits
```

Now for inside the iteration once we have each individual exit in the room. The first thing it does is check if the room the Worm is in has been mapped already.. lets define that...


```
def has_drawn(self, room):
    return True if room in self.worm_has_mapped.keys() else False
```

Next comes the important part. if has_drawn returns a False that means the worm has found a room that hasn't been mapped and essentially 'moves there', the self.curX/Y sort of lags behind, so we have to make sure to keep that update to date and how the pointers should move depending on the worms course of action defined in `self.update_pos()`

```
def update_pos(self, room, exit_name):
    # this ensures the pointer variables always stays up to date to where the worm is currently at.
   self.curX, self.curY = self.worm_has_mapped[room][0], self.worm_has_mapped[room][1]

    # now we have to actually move the pointer variables depending on which 'exit' it found
    if exit_name == 'east':
        self.curY += 1
    elif exit_name == 'west':
        self.curY -= 1
    elif exit_name == 'north':
        self.curX -= 1
    elif exit_name == 'south':
        self.curX += 1
```

Once it updates the position of the worm and pointers it feeds the new room back into the original draw_room_on_map() and starts the process all over again..

That is essentially the entire thing. The final method is to bring it all together and make a nice presentational string out of it using the `self.show_map()`

```
def show_map(self):
    map_string = ""
    for row in self.grid:
        map_string += " ".join(row)
        map_string += "\n"

    return map_string
```
Now to call it the map and generate it, it is as simple as:


```
#mygame/typeclasses/rooms.py

from evennia import DefaultRoom
from world.map import Map

class Room(DefaultRoom):
    
    def return_appearance(self, looker):
        ...
        looker.msg("%s" % Map(looker).show_map)
```

Obviously this method of generating maps doesn't take into account of any doors or exits that are hidden.. etc.. but hopefully it serves as a good base to start with. Like previously mentioned, it is very important to have a solid foundation on rooms before implementing this. You can try this on vanilla evennia by using @tunnel and essentially you can just create a long straight/edgy non-looping rooms that will show on your in-game map. 

Some other things you can do is implement this into a physical command.. that displays with a larger radius, and you can even make a legend for it.

Below is the whole map.py for your reference:

```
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
            # we actually have to store the grid into variable
            self.grid = self.create_grid()
            self.draw_room_on_map(ch.location, ((min(max_width, max_length) -1 ) / 2)
    
    def update_pos(self, room, exit_name):
        # this ensures the pointer variables always stays up to date to where the worm is currently at.
        self.curX, self.curY = self.worm_has_mapped[room][0], self.worm_has_mapped[room][1]

        # now we have to actually move the pointer variables depending on which 'exit' it found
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

            # this setup doesn't support exits that are 'up' or 'down' it makes the map all funky
            # it would be a great project if someone else want to implement it! 
            # so if it encounters an exit named that.. simply skip it
            if exit.name.lower == 'up' or exit.name.lower() == 'down': continue
            self.update_pos(room, exit.name.lower())
            self.draw_room_on_map(exit.destination, max_distance - 1)

    def draw(self, room):
        # draw initial ch location on map first!
        if room == self.ch.location:
            self.start_loc_on_grid()
            self.worm_has_mapped[room] = [self.curX, self.curY]
   
        # map all other rooms
        self.worm_has_mapped[room] = [self.curX, self.curY]
    
        self.grid[self.curX][self.curY] = SYMBOLS[room.db.sector_type]
        # here if you defined an attribute on a room that exists in
        # your SYMBOLS dictionary is will update accordingly.


    def median(self, num):
        lst = sorted(range(0, num))
        n = len(lst)
        m = n -1
        return (lst[n/2] + lst[m/2]) / 2.0
   
    def start_loc_on_grid(self):
        x = self.median(self.max_width)
        y = self.median(self.max_length)
        x, y = int(x), int(y) # they are floats by default, can't index lists with float types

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
        # this method simply checks the grid to make sure the both max_l and max_w are odd numbers
        return True if self.max_length % 2 != 0 or self.max_width % 2 != 0 else False


    def self.get_all_room_exits(self, room):
        # this method you have to be careful depending on your mud set up and what objects contain the
        # stuff.destination.. say for example you have an object laying in room that is a portal and has
        # a destination to it.. this method will pick it up and add it to the list where eventually the worm
        # will try to map it and cause all sorts of fun things.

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
```