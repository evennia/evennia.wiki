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

def menunode_shopfront(caller): 
    "This is the top-menu screen."

    shopname = caller.location.key     
    wares = caller.location.db.storeroom.contents  

    text = "*** Welcome to %s! ***\n" % shopname    
    if wares:
        text += "   Things for sale (choose 1-%i to inspect);" \
                " quit to exit:" % len(wares)
    else:
        text += "   There is nothing for sale; quit to exit."      

    options = []
    for ware in wares:
        # add an option for every ware in store
        options.append({"desc": "%s (%s gold)" % 
                             (ware.key, ware.db.gold_value or 1,
                        "goto": "menunode_inspect_and_buy"}) 
    return text, options  
```

We make a few assumptions here. Firstly, we expect the caller to inside the shop when accessing the menu, so we can get to the shop room via `caller.location`. We use the location's `key` as the name of the shop (seems reasonable). 

We also assume that the store front room will have an Attribute `storeroom` pointing to the shop's storage location. We need to actually remember to add this Attribute when we build our store later! We use this Attribute to get the contents of the store room (our "wares"). We loop over them to build up the menu's options. Note that *all options point to the same menu node* called `menunode_inspect_and_buy`! We do this because we can't know before hand how many objects are going to be for sale so we can't create "fixed" nodes for all possibilities. Finally we return the text and options to display to the user, as EvMenu requires us to do. 

Next, let's make the `menunode_inspect_and_buy` function/menu node.

```python
# further down in mygame/typeclasses/npcshop.py

def menunode_inspect_and_buy(caller, raw_input):
    "Sets up the buy menu screen."

    wares = caller.location.db.storeroom.contents
    iware = int(raw_input) - 1
    ware = wares[iware]
    value = ware.db.gold_value or 1
    text = "You inspect %s:\n\n%s" % (ware.key, ware.db.desc)
 
    def buy_ware_result(caller):
        "This will be executed first when choosing to buy."
        if caller.db.gold >= value or 1:
            rtext = "You pay %i gold and purchase %s!" % \
                         (value, ware.key)
            caller.db.gold -= value
            ware.move_to(caller, quiet=True)
         else:  
            rtext = "You cannot afford %i gold for %s!" % \
                          (value, ware.key)
         caller.msg(rtext)

    options = ({"desc": "Buy %s for %s gold" % \
                        (ware.key, ware.db.gold_value or 1),
                "goto": "menunode_shopfront",
                "exec": buy_ware_result},
               {"desc": "Look for something else",
                "goto": "menunode_shopfront"}) 

    return text, options
```

In this menu node we just show the customer the `desc` of the item. In a more elaborate setup you might want to show things like weapon damage and special stats here as well. 

The option to "buy" is a little special since we tell the system to go to back the top of the menu but we also give the `exec` keyword to that option. EvTable will execute the `exec` instruction *before* we go to the top node. In this case we make our own little function `buy_ware_result`. EvMenu will call this like any menu node but it does not need to return anything. We use this dynamically created function to determine if the customer can afford the cost and give proper return messages. That is also where we actually move the purchase into the inventory of the customer. 

#### The commands to start the menu

We could *in principle* launch the shopping menu the moment a customer steps into our room, but this would probably be considered pretty annoying and disruptive for RP games. It's better to create a [Command](Commands) for customers wanting to look around.

```python
# mygame/typeclasses/npcshop.py

from evennia import Command

class CmdBuy(Command):
    """
    Start to do some shopping

    Usage:
      buy
      shop
      browse
    
    This will allow you to browse the wares of the
    current shop and buy items you want.
    """
    key = "buy"
    aliases = ("shop", "browse")

    def func(self):
        "Starts the shop EvMenu instance"        
        evmenu.EvMenu(self.caller, 
                      "typeclasses.npcshop",
                      startnode="menunode_shopfront",
                      allow_quit=True)
```

This command simply initializes the EvMenu with the path this very module - since the only global functions available in this module are our menu nodes, this will work fine. We now just need to put this command in a [CmdSet](Cmdsets) so we can add it correctly to the game: 

```
from evennia import CmdSet

class ShopCmdSet(CmdSet):
    def at_cmdset_creation(self):
        self.add(CmdBuy())
```

### Building the shop

(To be continued)
