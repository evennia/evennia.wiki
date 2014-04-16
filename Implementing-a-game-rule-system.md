[](Tutorial giving ideas about creating a game rule system)

* NOTE: This page is work in progress. * 

Most Evennia games will want to implement some sort of rule system. 

The simplest way to create an online roleplaying game (at least from a code perspective) is to simply grab a paperback RPG rule book, get a staff of game masters together and start to run scenes with players logging in. They can roll their dice in front of their computers and tell the players their results. This works fine as long as you have staff willing to stay online to service people with enthusiasm all the time. 

In reality you will probably need to also add some *coded systems*, that is, let the computer do some of the heavy lifting. A first thing is to add an online dice-roller so everyone can see that rolls are made fairly (this also allows players to roll without any risk of cheating). Somewhere at this level you find the most bare-bones MUSHes.

The advantage of a coded system is that if the rules are fair, the computer is too - it makes no judgement calls and holds no personal grudges (and cannot be accused of holding any). Also, the computer doesn't need to sleep and can always be online regardless of when a player logs on. The drawback is that it is not flexible and won't understand most things that humans may come up with in role play. So many roleplay-heavy MUDs combine the two - they add coded systems for mechanics-heavy things like combat but leave roleplay mostly to freeform, overseen by staff-gamemasters.

On the far other side of the scale are finally less/no roleplay-focused games, where game mechanics (and thus player fairness) is forefront and all things that matter are coded systems. These are everything from hack-and-slash muds to various tactical simulations. 

So your first decision needs to be just what type of rule system you are aiming for. This tutorial will try to give some ideas for how to organize the "coded" part of your system, however big that may be. 

## Coded systems

Coded systems come in two main flavors:

 1. Rule *resolution* mechanics. This usually means the computer equivalence of "die rolls".
 1. Rule *enforcement* mechanics. These use the resolution mechanics to actually follow the rules - that is a successful "hit roll" actually leads to the target taking damage, you gaining experience and your weapon getting worn down - all happening automatically without any human intervention. Same enforcement may decide that you are too weak to lift a stone, too clumsy to open a lock but handsome enough to get a discount from the store clerk. 
