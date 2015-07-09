[](Main hub for all technical developer and coding information.)

This page serves as a central nexus for useful information regarding coding using the Evennia codebase or developing the codebase itself.  Everyone is welcome to [help out](Contributing)! If you have any questions, please feel free to ask them in the [Forum/Discussion Group][group]. If you want more docs on a particular issue, consider filling out our [online form][online-form] and tell us! Bugs should be reported to the [Issue tracker][issues]. You can find more links to Evennia resources from the [Links](Links) page.

### General Evennia development information

- [Introduction to coding with Evennia](Coding Introduction)
- [Evennia Licensing FAQ](Licensing)
- [Contributing to Evennia](Contributing)
- [Code Style Guide](https://github.com/evennia/evennia/blob/master/CODING_STYLE.md) (Important!)
- [Policy for 'MUX-like' default commands](Using MUX As a Standard)
- [Setting up a Git environment for coding](Version Control)
- [Getting started with Travis and Github for continuous integration testing](Using Travis)
- [Planning your own Evennia game](Game Planning)
- [First steps coding Evennia](First Steps Coding)
- [Translating Evennia](Internationalization#translating-evennia)
- [Evennia Quirks](Quirks) to keep in mind.

### Evennia API

- [Directory Overview](Directory Overview)
- [evennia - the flat API](Evennia-API)
  - [Running and Testing Python code](Execute Python Code)

#### Core components

- [Server and Portal](Portal and Server)
  - [Adding new Portal/Server protocols](Custom-Protocols)
  - [Sessions](Sessions)
  - [Configuration and module plugins](Server Conf)
 - [Out-of-band communication](OOB)
 - [Adding new database models](New Models)
 - [Running and writing unit tests](Unit Testing)
 - [Profiler](Profiling) 

#### Commands

- [Command System](Command System)
  - [Commands](Commands) 
  - [Command Sets](Command Sets)
  - [Command Auto-help](Help-System#command-auto-help-system)

#### Typeclasses and related concepts

- [General about Typeclasses](Typeclasses)
  - [Attributes](Attributes)
  - [Nicks](Nicks)
  - [Tags](Tags)
    - [Tags for Aliases and Permissions](Tags#using-aliases-and-permissions)
- [Objects](Objects)
  - [Characters](Objects#Characters)
  - [Rooms](Objects#Rooms)
  - [Exits](Objects#Exits)
- [Players](Players)
- [Communications](Communications)
  - [Channels](https://github.com/evennia/evennia/wiki/Communications#channels)
- [Scripts](Scripts)
  - [TickerHandler](TickerHandler)

#### Other systems

- [Locks](Locks)
   - [Permissions](Locks#Permissions)
- [Help System](Help System)
- [Web](Web features)
- [Utils](Coding Utils)
  - [Game time](Coding-Utils#game-time)
  - [Game Menus](EvMenu) (EvMenu)
  - [Text paging/scrolling](EvMore) (EvMore)
  - [Text Line Editor](EvEditor) (EvEditor)
  - [Text Tables](https://github.com/evennia/evennia/wiki/evennia.utils.evtable) (EvTable)
  - [Text Form generation](https://github.com/evennia/evennia/wiki/evennia.utils.evform) (EvForm)
  - [Spawner](Spawner)
  - [Inlinefuncs](TextTags#inline-functions)
  - [Asynchronous execution](Async Process)

### Developer brainstorms and whitepages

- [Roadmap](Roadmap), a tentative list of future major features
- [Change log](Evennia Devel) of big Evennia updates over time


[group]: https://groups.google.com/forum/#!forum/evennia
[online-form]: https://docs.google.com/spreadsheet/viewform?hl=en_US&formkey=dGN0VlJXMWpCT3VHaHpscDEzY1RoZGc6MQ#gid=0 
[issues]: https://github.com/evennia/evennia/issues
