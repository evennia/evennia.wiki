# Evennia Library API

*These pages are automatically generated
from sources. Manual changes will be lost.*

## The 'flat' API

The [flat API](Evennia-API) is a set of shortcuts accessible directly from the `evennia`
top-level import. They allow easy access to the most commonly used parts of Evennia in one
flat structure. For a lot more help on usage, see the
[Developer central](Developer Central) and the [Tutorials](Tutorials).


### Search functions

- [evennia.search_account](evennia.accounts.manager#accountdbmanagersearch_account)
- [evennia.search_object](evennia.objects.manager#objectdbmanagersearch_object)
- [evennia.search_object_by_tag](evennia.utils.search#search_object_by_tag)
- [evennia.search_script](evennia.scripts.manager#scriptdbmanagersearch_script)
- [evennia.search_channel](evennia.comms.managers#channeldbmanagersearch_channel)
- [evennia.search_message](evennia.comms.managers#msgmanagersearch_message)
- [evennia.search_help](evennia.help.manager#helpentrymanagersearch_help)

### Create functions

- [evennia.create_account](evennia.utils.create#create_account)
- [evennia.create_object](evennia.utils.create#create_object)
- [evennia.create_script](evennia.utils.create#create_script)
- [evennia.create_channel](evennia.utils.create#create_channel)
- [evennia.create_help_entry](evennia.utils.create#create_help_entry)
- [evennia.create_message](evennia.utils.create#create_message)

### Typeclasses

- [evennia.Defaultaccount](evennia.accounts.accounts#defaultaccount) - *account account class ([docs](accounts))*
- [evennia.DefaultGuest](evennia.accounts.accounts#defaultguest) - *guest account class*
- [evennia.DefaultObject](evennia.objects.objects#defaultobject) - *base class for all objects ([docs](Objects))*
- [evennia.DefaultCharacter](evennia.objects.objects#defaultcharacter) - *base class for in-game characters ([docs](Objects#character))*
- [evennia.DefaultRoom](evennia.objects.objects#defaultroom) - *base class for rooms ([docs](Objects#room))*
- [evennia.DefaultExit](evennia.objects.objects#defaultexit) - *base class for exits ([docs](Objects#exit))*
- [evennia.DefaultScript](evennia.scripts.scripts#defaultscript) - *base class for OOC-objects/timers ([docs](Scripts))*
- [evennia.DefaultChannel](evennia.comms.comms#defaultchannel) - *base class for in-game channels ([docs](Channels))*

### Commands

- [evennia.Command](evennia.commands.command#command) - *base [Command](Commands) class. See also `evennia.default_cmds.MuxCommand`*
- [evennia.CmdSet](evennia.commands.cmdset#cmdset) - *base [Cmdset](CmdSet) class*
- [evennia.default_cmds](Default-Command-Help) - *access all default command classes as properties*
- [evennia.syscmdkeys](Commands#system-commands) - *access system command keys as properties*
- [evennia.settings](https://github.com/evennia/evennia/blob/master/evennia/settings_default.py) - *all settings (read only, modify by adding to `mygame/server/settings.py`)*

### Utilities

- [evennia.utils.utils](evennia.utils.utils) - *mixed useful utilities*
- [evennia.gametime](evennia.utils.gametime) - *server run- and game time ([docs](Coding-Utils#gametime))*
- [evennia.logger](evennia.utils.logger) - *logging tools*
- [evennia.ansi](evennia.utils.ansi) - *ansi coloring tools*
- [evennia.spawn](evennia.prototypes.spawner#spawn) - *spawn/prototype system ([docs](Spawner))*
- [evennia.lockfuncs](evennia.locks.lockfuncs) - *default lock functions for access control ([docs](Locks))*
- [evennia.EvMenu](evennia.utils.evmenu#evmenu) - *menu system ([docs](EvMenu))*
- [evennia.EvTable](evennia.utils.evtable#evtable) - *text table creater*
- [evennia.EvForm](evennia.utils.evform#evform) - *text form creator*
- [evennia.EvEditor](evennia.utils.eveditor#eveditor) - *in game text line editor ([docs](EvEditor))*

### Global singleton handlers

- [evennia.TICKER_HANDLER](evennia.scripts.tickerhandler) - *allow objects subscribe to tickers ([docs](TickerHandler))*
- [evennia.MONITOR_HANDLER](evennia.scripts.monitorhandler) - *monitor changes ([docs](MonitorHandler))*
- [evennia.CHANNEL_HANDLER](evennia.comms.channelhandler) - *maintains channels*
- [evennia.SESSION_HANDLER](evennia.server.serverhandler) - *manages all sessionsmain session handler*

### Database core models (for more advanced lookups)

- [evennia.ObjectDB](evennia.objects.models#objectdb)
- [evennia.accountDB](evennia.accounts.models#accountdb)
- [evennia.ScriptDB](evennia.scripts.models#scriptdb)
- [evennia.ChannelDB](evennia.channels.models#channeldb)
- [evennia.Msg](evennia.comms.models#msg)
- evennia.managers - *contains shortcuts to all database managers*

### Contributions

- [evennia.contrib](https://github.com/evennia/evennia/blob/master/evennia/contrib/) - *game-specific contributions and plugins* ([docs](https://github.com/evennia/evennia/blob/master/evennia/contrib/README.md))


## Full API

This lists *everything* in the Evennia library, ordered by its
location in the sources. This is good for advanced users and if you
want to look up a specific thing.

 - [evennia.objects](evennia.objects)
- [evennia.objects](evennia.objects)
  - [evennia.objects.objects](evennia.objects.objects)
  - [evennia.objects.models](evennia.objects.models)
  - [evennia.objects.manager](evennia.objects.manager)
  - [evennia.objects.admin](evennia.objects.admin)
 - [evennia.accounts](evennia.accounts)
- [evennia.accounts](evennia.accounts)
  - [evennia.accounts.models](evennia.accounts.models)
  - [evennia.accounts.manager](evennia.accounts.manager)
  - [evennia.accounts.bots](evennia.accounts.bots)
  - [evennia.accounts.admin](evennia.accounts.admin)
  - [evennia.accounts.accounts](evennia.accounts.accounts)
 - [evennia.scripts](evennia.scripts)
- [evennia.scripts](evennia.scripts)
  - [evennia.scripts.tickerhandler](evennia.scripts.tickerhandler)
  - [evennia.scripts.taskhandler](evennia.scripts.taskhandler)
  - [evennia.scripts.scripts](evennia.scripts.scripts)
  - [evennia.scripts.scripthandler](evennia.scripts.scripthandler)
  - [evennia.scripts.monitorhandler](evennia.scripts.monitorhandler)
  - [evennia.scripts.models](evennia.scripts.models)
  - [evennia.scripts.manager](evennia.scripts.manager)
  - [evennia.scripts.admin](evennia.scripts.admin)
 - [evennia.comms](evennia.comms)
- [evennia.comms](evennia.comms)
  - [evennia.comms.models](evennia.comms.models)
  - [evennia.comms.managers](evennia.comms.managers)
  - [evennia.comms.comms](evennia.comms.comms)
  - [evennia.comms.channelhandler](evennia.comms.channelhandler)
  - [evennia.comms.admin](evennia.comms.admin)
 - [evennia.commands](evennia.commands)
- [evennia.commands](evennia.commands)
  - [evennia.commands.default](evennia.commands.default)
    - [evennia.commands.default.unloggedin](evennia.commands.default.unloggedin)
    - [evennia.commands.default.system](evennia.commands.default.system)
    - [evennia.commands.default.muxcommand](evennia.commands.default.muxcommand)
    - [evennia.commands.default.help](evennia.commands.default.help)
    - [evennia.commands.default.general](evennia.commands.default.general)
    - [evennia.commands.default.comms](evennia.commands.default.comms)
    - [evennia.commands.default.cmdset_unloggedin](evennia.commands.default.cmdset_unloggedin)
      - [evennia.commands.default.unloggedin](evennia.commands.default.unloggedin)
    - [evennia.commands.default.cmdset_session](evennia.commands.default.cmdset_session)
    - [evennia.commands.default.cmdset_character](evennia.commands.default.cmdset_character)
    - [evennia.commands.default.cmdset_account](evennia.commands.default.cmdset_account)
      - [evennia.commands.default.system](evennia.commands.default.system)
      - [evennia.commands.default.help](evennia.commands.default.help)
      - [evennia.commands.default.general](evennia.commands.default.general)
      - [evennia.commands.default.comms](evennia.commands.default.comms)
    - [evennia.commands.default.building](evennia.commands.default.building)
    - [evennia.commands.default.batchprocess](evennia.commands.default.batchprocess)
    - [evennia.commands.default.admin](evennia.commands.default.admin)
    - [evennia.commands.default.account](evennia.commands.default.account)
  - [evennia.commands.command](evennia.commands.command)
  - [evennia.commands.cmdsethandler](evennia.commands.cmdsethandler)
  - [evennia.commands.cmdset](evennia.commands.cmdset)
  - [evennia.commands.cmdparser](evennia.commands.cmdparser)
  - [evennia.commands.cmdhandler](evennia.commands.cmdhandler)
 - [evennia.commands.default](evennia.commands.default)
- [evennia.commands.default](evennia.commands.default)
  - [evennia.commands.default.unloggedin](evennia.commands.default.unloggedin)
  - [evennia.commands.default.system](evennia.commands.default.system)
  - [evennia.commands.default.muxcommand](evennia.commands.default.muxcommand)
  - [evennia.commands.default.help](evennia.commands.default.help)
  - [evennia.commands.default.general](evennia.commands.default.general)
  - [evennia.commands.default.comms](evennia.commands.default.comms)
  - [evennia.commands.default.cmdset_unloggedin](evennia.commands.default.cmdset_unloggedin)
    - [evennia.commands.default.unloggedin](evennia.commands.default.unloggedin)
  - [evennia.commands.default.cmdset_session](evennia.commands.default.cmdset_session)
  - [evennia.commands.default.cmdset_character](evennia.commands.default.cmdset_character)
  - [evennia.commands.default.cmdset_account](evennia.commands.default.cmdset_account)
    - [evennia.commands.default.system](evennia.commands.default.system)
    - [evennia.commands.default.help](evennia.commands.default.help)
    - [evennia.commands.default.general](evennia.commands.default.general)
    - [evennia.commands.default.comms](evennia.commands.default.comms)
  - [evennia.commands.default.building](evennia.commands.default.building)
  - [evennia.commands.default.batchprocess](evennia.commands.default.batchprocess)
  - [evennia.commands.default.admin](evennia.commands.default.admin)
  - [evennia.commands.default.account](evennia.commands.default.account)
 - [evennia.help](evennia.help)
- [evennia.help](evennia.help)
  - [evennia.help.models](evennia.help.models)
  - [evennia.help.manager](evennia.help.manager)
  - [evennia.help.admin](evennia.help.admin)
 - [evennia.locks](evennia.locks)
- [evennia.locks](evennia.locks)
  - [evennia.locks.lockhandler](evennia.locks.lockhandler)
  - [evennia.locks.lockfuncs](evennia.locks.lockfuncs)
 - [evennia.utils](evennia.utils)
- [evennia.utils](evennia.utils)
  - [evennia.utils.validatorfuncs](evennia.utils.validatorfuncs)
  - [evennia.utils.utils](evennia.utils.utils)
  - [evennia.utils.text2html](evennia.utils.text2html)
  - [evennia.utils.search](evennia.utils.search)
  - [evennia.utils.picklefield](evennia.utils.picklefield)
  - [evennia.utils.optionhandler](evennia.utils.optionhandler)
  - [evennia.utils.optionclasses](evennia.utils.optionclasses)
    - [evennia.utils.validatorfuncs](evennia.utils.validatorfuncs)
  - [evennia.utils.logger](evennia.utils.logger)
  - [evennia.utils.inlinefuncs](evennia.utils.inlinefuncs)
  - [evennia.utils.idmapper](evennia.utils.idmapper)
    - [evennia.utils.idmapper.models](evennia.utils.idmapper.models)
    - [evennia.utils.idmapper.manager](evennia.utils.idmapper.manager)
  - [evennia.utils.gametime](evennia.utils.gametime)
  - [evennia.utils.evtable](evennia.utils.evtable)
  - [evennia.utils.evmore](evennia.utils.evmore)
  - [evennia.utils.evmenu](evennia.utils.evmenu)
  - [evennia.utils.evform](evennia.utils.evform)
  - [evennia.utils.eveditor](evennia.utils.eveditor)
  - [evennia.utils.dbserialize](evennia.utils.dbserialize)
  - [evennia.utils.create](evennia.utils.create)
  - [evennia.utils.containers](evennia.utils.containers)
  - [evennia.utils.batchprocessors](evennia.utils.batchprocessors)
  - [evennia.utils.ansi](evennia.utils.ansi)
    - [evennia.utils.utils](evennia.utils.utils)
    - [evennia.utils.logger](evennia.utils.logger)
 - [evennia.utils.evmore](evennia.utils.evmore)
- [evennia.utils.evmore](evennia.utils.evmore)
 - [evennia.utils.evmenu](evennia.utils.evmenu)
- [evennia.utils.evmenu](evennia.utils.evmenu)
 - [evennia.utils.evform](evennia.utils.evform)
- [evennia.utils.evform](evennia.utils.evform)
 - [evennia.utils.text2html](evennia.utils.text2html)
- [evennia.utils.text2html](evennia.utils.text2html)
 - [evennia.server](evennia.server)
- [evennia.server](evennia.server)
  - [evennia.server.throttle](evennia.server.throttle)
  - [evennia.server.signals](evennia.server.signals)
  - [evennia.server.sessionhandler](evennia.server.sessionhandler)
  - [evennia.server.profiling](evennia.server.profiling)
  - [evennia.server.portal](evennia.server.portal)
  - [evennia.server.models](evennia.server.models)
  - [evennia.server.manager](evennia.server.manager)
  - [evennia.server.inputfuncs](evennia.server.inputfuncs)
  - [evennia.server.admin](evennia.server.admin)
 - [evennia.server.portal](evennia.server.portal)
- [evennia.server.portal](evennia.server.portal)
 - [evennia.server.profiling](evennia.server.profiling)
- [evennia.server.profiling](evennia.server.profiling)
 - [evennia.web](evennia.web)
- [evennia.web](evennia.web)
  - [evennia.web.website](evennia.web.website)
  - [evennia.web.webclient](evennia.web.webclient)
  - [evennia.web.utils](evennia.web.utils)
 - [evennia.web.website](evennia.web.website)
- [evennia.web.website](evennia.web.website)
 - [evennia.web.utils](evennia.web.utils)
- [evennia.web.utils](evennia.web.utils)
 - [evennia.typeclasses](evennia.typeclasses)
- [evennia.typeclasses](evennia.typeclasses)
  - [evennia.typeclasses.tags](evennia.typeclasses.tags)
  - [evennia.typeclasses.models](evennia.typeclasses.models)
  - [evennia.typeclasses.managers](evennia.typeclasses.managers)
  - [evennia.typeclasses.attributes](evennia.typeclasses.attributes)
  - [evennia.typeclasses.admin](evennia.typeclasses.admin)
 - [evennia.prototypes](evennia.prototypes)
- [evennia.prototypes](evennia.prototypes)
  - [evennia.prototypes.spawner](evennia.prototypes.spawner)
  - [evennia.prototypes.prototypes](evennia.prototypes.prototypes)
  - [evennia.prototypes.protfuncs](evennia.prototypes.protfuncs)
  - [evennia.prototypes.menus](evennia.prototypes.menus)
    - [evennia.prototypes.spawner](evennia.prototypes.spawner)
    - [evennia.prototypes.prototypes](evennia.prototypes.prototypes)
 - [evennia.contrib](evennia.contrib)
- [evennia.contrib](evennia.contrib)
  - [evennia.contrib.tutorial_world](evennia.contrib.tutorial_world)
    - [evennia.contrib.tutorial_world.rooms](evennia.contrib.tutorial_world.rooms)
    - [evennia.contrib.tutorial_world.objects](evennia.contrib.tutorial_world.objects)
    - [evennia.contrib.tutorial_world.mob](evennia.contrib.tutorial_world.mob)
      - [evennia.contrib.tutorial_world.objects](evennia.contrib.tutorial_world.objects)
  - [evennia.contrib.tutorial_examples](evennia.contrib.tutorial_examples)
  - [evennia.contrib.egi_client](evennia.contrib.egi_client)
    - [evennia.contrib.egi_client.service](evennia.contrib.egi_client.service)
    - [evennia.contrib.egi_client.client](evennia.contrib.egi_client.client)
 - [evennia.contrib.tutorial_examples](evennia.contrib.tutorial_examples)
- [evennia.contrib.tutorial_examples](evennia.contrib.tutorial_examples)
 - [evennia.contrib.tutorial_world](evennia.contrib.tutorial_world)
- [evennia.contrib.tutorial_world](evennia.contrib.tutorial_world)
  - [evennia.contrib.tutorial_world.rooms](evennia.contrib.tutorial_world.rooms)
  - [evennia.contrib.tutorial_world.objects](evennia.contrib.tutorial_world.objects)
  - [evennia.contrib.tutorial_world.mob](evennia.contrib.tutorial_world.mob)
    - [evennia.contrib.tutorial_world.objects](evennia.contrib.tutorial_world.objects)
 - [evennia.contrib.egi_client](evennia.contrib.egi_client)
- [evennia.contrib.egi_client](evennia.contrib.egi_client)
  - [evennia.contrib.egi_client.service](evennia.contrib.egi_client.service)
  - [evennia.contrib.egi_client.client](evennia.contrib.egi_client.client)

