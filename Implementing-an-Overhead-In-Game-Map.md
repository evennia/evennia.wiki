> This tutorial is still under development.

This tutorial will provide an example implementation of a simple but flexible overhead in-game map system.

## Example
```
crossroads(#3)
↑╚∞╝↑                                                                                       
≈↑│↑∩  The merger of two roads. A single lamp post dimly illuminates the lonely crossroads. 
O─O─O  To the north looms a mighty castle. To the south the glow of a campfire can be seen. 
≈↑│↑∩  To the east lie a wall of mountains and to the west the dull roar of the open sea.   
↑▲O▲↑                                                                                       
                                                                                             
Exits: north(#8), east(#9), south(#10), west(#11)
```

## Tutorial Overview
As we progress through this tutorial we will move through different levels of complexity until we reach our desired result, testing our progress as we go. This mirrors one style of development where tasks are broken down and tackled in bite sized chunks, simplifying the development and error checking process. The tutorial will progress in the following steps:

- Planning our game map.
- Making a map object for the player to read.
- Building our game areas with [batchcode](https://github.com/evennia/evennia/wiki/Batch-Processors), and
- Creating our map code.

To minimise errors, I suggest beginning the tutorial with a fresh game project [(from step 8 onwards)](https://github.com/evennia/evennia/wiki/Getting%20Started).

##Planning our Map
Let's begin with the fun part! Maps in MUDs come in many different shapes and sizes. Some appear as just boxes connected by lines. Others have complex graphics that are external to the game itself. For this exercise, I've borrowed the ASCII pallet from our friends over at Dwarf Fortress to create what is hopefully a readily understood landscape:

```
≈≈↑↑↑↑↑∩∩
≈≈↑╔═╗↑∩∩   Places the player can visit are indicated by "O".
≈≈↑║O║↑∩∩ 
≈≈↑╚∞╝↑∩∩   Up the top is a castle visitable by the player.
≈≈≈↑│↑∩∩∩
≈≈O─O─O⌂∩   To the right is a cottage and to the left the beach.
≈≈≈↑│↑∩∩∩
≈≈↑▲O▲↑∩∩   And down the bottom is a camp site with tents.
≈≈↑↑▲↑↑∩∩
≈≈↑↑↑↑↑∩∩
```
A game map has many considerations depending on the game play style and requirements. I intend our game to display a 5 by 5 map of the area surrounding the player so I've made sure to account for 2 squares around every visitable location.

Lets see how our map looks in-game!

## Creating a Map Object
We'll use this opportunity to introduce batchcode. Batchcode is an immensely powerful tool which allows you to build a blueprint of your game piecemeal which you can then load in, saving a lot of time compared to manually world-building in-game. Batchcode is so powerful it should be reserved only for yourself, the superuser. We will use this later to build our game area but for now we'll use it to build a map we can load in where ever we go!

`mygame/world/batchcode_map.py`
```Python
# -*- coding: utf-8 -*-

#CODE

from evennia import create_object
from evennia import DefaultObject

Map = create_object(DefaultObject, key="Map", location=caller.location)

Map.db.desc = """
≈≈↑↑↑↑↑∩∩
≈≈↑╔═╗↑∩∩
≈≈↑║O║↑∩∩
≈≈↑╚∞╝↑∩∩
≈≈≈↑│↑∩∩∩
≈≈O─O─O⌂∩
≈≈≈↑│↑∩∩∩
≈≈↑▲O▲↑∩∩
≈≈↑↑▲↑↑∩∩
≈≈↑↑↑↑↑∩∩
"""

caller.msg("A map appears out of thin air and falls to the ground.")
```
Log into your game project as the superuser. We can now summon our map with the command `@batchcode batchcode_map`.

You can now view the map by using `look map`. Let's take it with the `get map` command. We'll need it in case we get lost!

## Laying the Foundations
We've just used batchcode to create an object we might need for our adventures but now we're all mapped up with no where to go! Let's use batchcode to build a game area based on our map. We have 5 areas outlined: a castle, a cottage, a campsite, a coastal beach and the crossroads which connects them.

`mygame/world/batchcode_world.py`
```Python
# -*- coding: utf-8 -*-

#CODE

from evennia import create_object, search_object
from typeclasses import rooms, exits

#We begin by creating our rooms which we'll detail later.
centre = create_object(rooms.Room, key="crossroads")
north = create_object(rooms.Room, key="castle")
east = create_object(rooms.Room, key="cottage")
south = create_object(rooms.Room, key="camp")
west = create_object(rooms.Room, key="coast")

#This is where we set up the cross roads.
centre.db.desc = """
The merger of two roads. A single lamp post dimly illuminates the lonely crossroads.
To the north looms a mighty castle. To the south the glow of a campfire can be seen.
To the east lie a wall of mountains and to the west the dull roar of the open sea.
"""

centre_north = create_object(exits.Exit, key="north", aliases=["n"], location=centre, destination=north)
centre_east = create_object(exits.Exit, key="east", aliases=["e"], location=centre, destination=east)
centre_south = create_object(exits.Exit, key="south", aliases=["s"], location=centre, destination=south)
centre_west = create_object(exits.Exit, key="west", aliases=["w"], location=centre, destination=west)

#This is where we set up the northern castle.
north.db.desc = "An impressive castle surrounds you. There might be a princess in one of these towers."
north_south = create_object(exits.Exit, key="south", aliases=["s"], location=north, destination=centre)

#This is where we set up the eastern cottage.
east.db.desc = "A cosy cottage nestled among mountains stretching east as far as the eye can see."
east_west = create_object(exits.Exit, key="west", aliases=["w"], location=east, destination=centre)

#This is where we set up the southern camp.
south.db.desc = "Surrounding a clearing are a number of tribal tents and at their centre a roaring fire."
south_north = create_object(exits.Exit, key="north", aliases=["n"], location=south, destination=centre)

#This is where we set up the western coast.
west.db.desc = "The dark forest halts to a sandy beach. The sound of crashing waves calms the soul."
west_east = create_object(exits.Exit, key="east", aliases=["e"], location=west, destination=centre)

#Lastly, lets make an entrance to our world from the Limbo room.
limbo = search_object('Limbo')[0]
limbo_exit = create_object(exits.Exit, key="enter world", aliases=["enter"], location=limbo, destination=centre)
```

Apply the batch code with `@batchcode batchcode_world`

We now have a nice mini-world to explore. Remember if you get lost you can use your map! But what we really want is a mini-map to display whenever we move to a room or use the `look` command. We could manually enter it into the description of every room like we did our map object description but some MUDs have 16,000 rooms! If we then changed our map we would have to manually alter each of those rooms again. What we want instead is one central module to hold our map for our maps and rooms to reference. One place to change is much better than 16,000 after all.

## Map Module
To be able to cut our map into parts for our mini-map, we'll need to put it in a format which allows us to do that easily. Luckily, python allows us to treat strings as lists of characters allowing us to pick out the characters we need.

`mygame/world/map_method.py`
```Python
# -*- coding: utf-8 -*-

#Our map split into rows as items in a list.
#Accessing it looks like this coordinates[5][5]
world_map = [
#012345678 X Y
"≈≈↑↑↑↑↑∩∩",#0
"≈≈↑╔═╗↑∩∩",#1
"≈≈↑║O║↑∩∩",#2
"≈≈↑╚∞╝↑∩∩",#3
"≈≈≈↑│↑∩∩∩",#4
"≈≈O─O─O⌂∩",#5
"≈≈≈↑│↑∩∩∩",#6
"≈≈↑▲O▲↑∩∩",#7
"≈≈↑↑▲↑↑∩∩",#8
"≈≈↑↑↑↑↑∩∩"]#9

#This allows UTF-8 charcters to be handled cleanly.
coordinates = [character.decode('UTF-8') if isinstance(character, basestring) 
                else character for character in world_map]

def return_map():
    
    map = ""
    
    #For each row in our map, add it to map
    for valuey in coordinates:
        map += valuey
        map += "\n"
    
    return map

def return_minimap(x, y, radius = 2):

    map = ""
    
    #For each row we need, add the characters we need.
    for valuey in coordinates[y-radius:y+radius+1]:
        for valuex in valuey[x-radius:x+radius+1]:
            map += valuex
        map += "\n"
    
    return map
```

With our map_module set up, let's replace our hardcoded map in our map batchcode with a reference to our map module:

`mygame\world\batchcode_map.py`
```Python

#CODE

from evennia import create_object
from evennia import DefaultObject
from world import map_method

Map = create_object(DefaultObject, key="Map", location=caller.location)

Map.db.desc = map_method.return_map()

caller.msg("A map appears out of thin air and falls to the ground.")
```

Now that this works, let's use the return_minimap method to include a minimap in our room descriptions. To make our minimap and room description play nice we'll use the Evennia EvTable to keep those two elements separate.

`mygame\world\batchcode_world.py`
```Python
#Add to imports
from evennia.utils import evtable
from world import map_method

...

#Replace the descriptions with the below code.
#The cross roads.
centre.db.desc = evtable.EvTable(map_method.return_minimap(4,5), 
                            "The merger of two roads. A single lamp post dimly illuminates the lonely crossroads. To the north looms a mighty castle. To the south the glow of a campfire can be seen. To the east lie a wall of mountains and to the west the dull roar of the open sea.", 
                            border=None)
centre.db.desc.reformat_column(1, width=70)

...

#The northern castle.
north.db.desc = evtable.EvTable(map_method.return_minimap(4,2), 
                                "An impressive castle surrounds you. There might be a princess in one of these towers.", 
                                border=None)
north.db.desc.reformat_column(1, width=70)   

...

#The eastern cottage.
east.db.desc = evtable.EvTable(map_method.return_minimap(6,5), 
                                "A cosy cottage nestled among mountains stretching east as far as the eye can see.", 
                                border=None)
east.db.desc.reformat_column(1, width=70)

...

#The southern camp.
south.db.desc = evtable.EvTable(map_method.return_minimap(4,7), 
                                "Surrounding a clearing are a number of tribal tents and at their centre a roaring fire.", 
                                border=None)
south.db.desc.reformat_column(1, width=70)

...

#The western coast.
west.db.desc = evtable.EvTable(map_method.return_minimap(2,5), 
                                "The dark forest halts to a sandy beach. The sound of crashing waves calms the soul.", 
                                border=None)
west.db.desc.reformat_column(1, width=70)
```

Before we run our new batchcode, if you are anything like me you would have something like 100 maps lying around and 3-4 different versions of our rooms extending from limbo. Let's wipe it all and start with a clean slate. In Command Prompt you can run `evennia flush` to clear the database and start anew. It won't reset dbref values however, so if you are at #100 it will start from there. Alternatively you can navigate to `mygame/server` and delete the `evennia.db3` file. Now in the Command Prompt use `evennia migrate` to have a freshly made database.

Log in to evennia and run `@batchcode batchcode_world`