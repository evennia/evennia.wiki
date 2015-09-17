*Note: This tutorial is a work in progress. It's not complete or tested and should not be used yet!*

This tutorial will describe how to make an automatic-running NPC shop location for your room. We will make use of the [EvMenu](EvMenu) system to present shoppers with a menu where they can buy things from the store's stock.  

The basic premise of our shop is that it extends over two rooms - a public "front" room open to the shop's customers and a locked "store room" where the shop's owner keeps the wares the shop should be able to sell. We will tie our shop system to the "front" shop room. We aim for the following features: 
 - The front store room should have an Attribute `storeroom` that points to the store room containing wares you can buy. 
 - Inside the store, the customer should have a command `browse` or `buy`. This will open a menu listing all stores available to buy - these are all objects residing in the store room. 
 - A customer should be able to inspect the items in the store (i.e. the equivalent of doing a `look` on them.
 - We will use "gold" as an example currency. To determine cost, the system will look for an Attribute `gold_value` on the items in the store room. If not found, a fixed base value will be assumed. The wealth of the customer we assume to be defined as an Attribute `gold` on the Character. If not set, they have no gold and can't buy anything. 
 - When the customer makes a purchase, the system will check the `gold_value` of the goods and compare it to the `gold` Attribute of the customer. If enough gold is available, this will be deducted and the goods transferred from the store room to the inventory of the customer. 

### The shop menu 

We want to show a simple menu to the customer to easily list and buy items in the store. For this we will use Evennia's [EvMenu](EvMenu) utility. If you are not familiar with EvMenu, you should familiarize yourself first. 

#### Designing the menu

The shopping menu's design is straightforward and EvMenu will handle most work for us. First we want the main screen. You get this when you enter a shop and use the `browse` or `buy` command: 

```
*** Welcome to ye Old Sword shop! *** 
   Things for sale (choose 1-3 to inspect, quit to exit): 
1. A rusty sword (5 gold)
2. A sword with a leather handle (10 gold)
3. Excalibur (100 gold) 

```

There are only three items to buy in this example but the menu should expand to however many items are needed. When you make a selection you will get a new screen showing the options for that particular item:

```
You inspect A rusty sword:

This is an old weapon maybe once found in the armory of a
long since disbanded army. It is rusty and in bad condition.

1. Buy A rusty sword (5 gold)
2. Look for something else.
```

Finally, when you buy something, a brief message should pop up:

```
You pay 5 gold and purchase A rusty sword!
```
or
```
You cannot afford 5 gold for A rusty sword!
```
After this you should be back to the top level of the shopping menu again and can continue browsing.  

#### Coding the menu

For compactness we will make our shop all in one module, `mygame/typeclasses/npcshop.py`. In this we start to create the first menu node. This is a global function in the module, just the way EvMenu wants it: 

```python
# mygame/typeclasses/npcshop.py

from evennia.utils import evmenu

# The menu "front page"

def menunode_shopfront(caller): 
    
    shopname = caller.location.key     
    wares = caller.location.db.storeroom.contents  

    text = "*** Welcome to %s! ***\n" % shopname    
    if wares:
           text += "   Things for sale (choose 1-%i to inspect), quit to exit:" % len(wares)
    else:
           text += "   There is nothings for sale. Use quit to exit."      

    options = []
    for ware in wares:
        # add an option for every ware in store
        options.append({"desc": "%s (%s gold)" % 
                             (ware.key, ware.db_gold_value or 1,
                        "goto": "menunode_inspect_and_buy"}) 
    return text, options  
```

We make a few assumptions here. Firstly, we expect the caller to inside the shop when accessing the menu, so we can get to the shop room via `caller.location`. We use the location's `key` as the name of the shop (seems reasonable). 

We also assume that the store front room will have an Attribute `storeroom` pointing to the shop's storage location. We need to actually remember to add this Attribute when we build our store later! We use this Attribute to get the contents of the store room (our "wares"). We loop over them to build up the menu's options. Note that *all options point to the same menu node* called `inspect_and_buy`! We do this because we can't know before hand how many objects are going to be for sale so we can't create "fixed" nodes for all possibilities. Finally we return the text and options to display to the user, as EvMenu requires us to do. 

Next, let's make the `inspect_and_buy` menu node.

```python

```

(To be continued)
