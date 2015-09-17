*Note: This tutorial is a work in progress. It's not complete or tested and should not be used yet!*

This tutorial will describe how to make an automatic-running NPC shop location for your room. We will make use of the [EvMenu](EvMenu) system to present shoppers with a menu where they can buy things from the store's stock.  

The basic premise of our shop is that it extends over two rooms - a public "front" room open to the shop's customers and a locked "store room" where the shop's owner keeps the wares the shop should be able to sell. We will tie our shop system to the "front" shop room. We aim for the following features: 
 - The user should be able to use a command `browse` or `buy` to start browsing the wares. The available wares are dynamically determined from the contents of the store room. Anything in the store room is considered possible to purchase. 
 - All shop options will be presented as menus. 
 - A customer should be able to inspect the items in the store (i.e. the equivalent of doing a `look` on them.
 - We will use "gold" as an example currency. To determine cost, the system will look for an Attribute `gold_value` on the items in the store room. If not found, a fixed base value will be assumed. The wealth of the customer we assume to be defined as an Attribute `gold` on the Character. If not set, they have no gold and can't buy anything. 
 - When the customer makes a purchase, the system will check the `gold_value` of the goods and compare it to the `gold` Attribute of the customer. If enough gold is available, this will be deducted and the goods transferred from the store room to the inventory of the customer. 

### The shop menu 

We want to show a simple menu to the customer to easily list and buy items in the store. For this we will use Evennia's [EvMenu](EvMenu) utility. If you are not familiar with EvMenu, you should familiarize yourself first. 

The menu will have three possible screens. First is a welcome screen you get when you enter a shop and use the `browse` or `buy` command: 

```
*** Welcome to ye Old Sword shop! *** 
   Things for sale: 
1. A rusty sword (5 gold)
2. A sword with a leather handle (10 gold)
3. Excalibur (100 gold)
   Enter 1-3 to inspect/buy or 'buy 1-3' to buy directly.
```

When you make a selection you will get a new screen for that particular item:

```
You inspect A rusty sword:

This is an old weapon maybe found in some armory of a
long-time disbanded army. It is rusty and in bad condition.

1. Buy A rusty sword (5 gold)
2. Look at something else.
```

... and that's all we need from the shop interface. 

(To be continued)
