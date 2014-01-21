# Various tutorials

# Evennia Tutorials

This is a summary of Evennia documentation available on a step-by-step or tutorial-like format. Before continuing (and especially before you start to code or build) it's strongly recommended that you read the [[Coding Introduction|Evennia coding introduction]] as well as the [[Game Planning|Planning your own game]] page. 

The main resource for coders is the [[Developer Central|Developer Central]] - refer to that if a tutorial refers to a feature you are not familiar with.

## Building

- [[Building Quickstart|Tutorial: Building Quick-start]]
- More building details are found in the [[Builder Docs|Builder Docs]].

## Code Examples

Some prefer to start from reading full-fledged examples to get a feel for how things all hangs together.
- [Making a simple MUSH-like game from scratch](BasicMUSHLike) starts from a new Evennia install and builds a small but functioning MUSH. Note that his is a long tutorial that expects you to yourself read up on new concepts and features as they are presented.
- [The Tutorial World](http://code.google.com/p/evennia/wiki/TutorialWorldIntroduction) is a full (if small) solo-adventure game that comes with the Evennia distribution.
- See also the `contrib/` folder and the `example/` subdirectories inside the various folders of `game/gamesrc/`.

## Coding basics

These are how to set things up, code and use some basic features. 

- [[Adding Command Tutorial|Tutorial: Adding a new default command]]
- [[Adding Object Typeclass Tutorial|Tutorial: Adding new Object typeclasses and defaults]]
 
 
## Specific Implementation ideas

These tutorials answers some often asked how-to questions and known stumbling blocks.

- [[Default Exit Errors|Different message when trying a non-existent exit]]
- [[Removing Colour|Tutorial: Removing Colour from your game (typeclass method overloading)]]
- [[Command Prompt|Tutorial: Adding a Command prompt]]
- [[Zones|Tutorial: Creating a Zoning system]]
- [[Command Cooldown|Hints: Implementing cooldowns for commands]]
- [[Command Duration|Hints: Designing commands that take time to finish]]
- [[Ticker Scripts|Hints: Ticker Scripts]]