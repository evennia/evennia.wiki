[](Introduction of Evennia for users of the Diku codebase)

Evennia represents a learning curve for those who used to coding on [Diku](https://en.wikipedia.org/wiki/DikuMUD) type MUDs. The main reason for this learning curve is because you will have to get rid of C programming habits. Once you have hurdled the transition you will be welcomed by a game engine that allows you to spend more time programming the features of your game than trying to fix the bugs that got created by fixing other bugs. All the experienced Diku Coders will occasionally have flashback of memory leaks and random crashes that can be easily avoided in Evennia because of Pythons wonderful error catching system.

### Core Differences

The biggest and main difference between Evennia and any other major mud codebase is that Evennia is written purely in Python, and because Python is an interpreted language if anything doesn't go right in-game it normally doesn't bring the whole mud down. Unlike C favoured muds, even the most minor of bugs can bring an entire game to a standstill. The next big advantage to Evennia is that all game data is stored in a SQL database. Vanilla Diku type engines save everything in flat files which limits the potential of many extended features. 

