One of the most sought after features in a MUD is normally having a dynamic over head in-game map. There is a great tutorial of how to create a [Static In-Game](https://github.com/evennia/evennia/wiki/Implementing-an-Overhead-In-Game-Map) map. However this tutorial allows a map to be dynamically generated as rooms are built.

There are at least two requirements needed before this tutorial to work. The structure of your mud has to follow a logical layout. Evennia does support game layouts to be as creative and 'logically' impossible by having rooms lead within rooms and all other sorts of possible ways for a character to traverse through your mud. However this tutorial only focuses, for simplicity, on the original cardinal directions [N, S, E, W, U, D]. The second requirement is rooms must be connected and linked together for the map to generated correctly. Vanilla Evennia comes with a admin command [@tunnel](https://github.com/evennia/evennia/wiki/Default-Command-Help#tunnel-cmdtunnel) that allows a user to create rooms (cardinally), however additional work must be done so that rooms that already exist are linked up to other existing rooms. Once you have a framework of rooms that easily resemble a grid then a map can be generated dynamically and effortlessly. 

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

To begin we have to create an empty grid and define some symbols. The dimensions of this grid is very important because we always want a prime number for the width x length. The reason for this is that a 'middle' or 'median' is exactly a single spot as opposed to an even number where the median lays between two spots We also assuming 'mygame' is your main game folder.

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
        # this method simply checks the grid to make sure the both max_l and max_w are prime numbers
        return True if self.max_length % 2 != 0 or self.max_width % 2 != 0 else False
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
