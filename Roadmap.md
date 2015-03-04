[](A tentative list of future Evennia milestones)

*Please note that this road map is tentative and may be prone to change. See the [Issue Tracker](https://github.com/evennia/evennia/issues?q=is%3Aopen) for the current issues.* 

Listed here are large features planned to supplement Evennia's core functionality. Bugs and minor refactoring as well as contribs in the works by various developers are generally not covered here.

## Web expansion milestone

This concerns development of the Evennia web presence. 
 
1. ~~[#553](https://github.com/evennia/evennia/issues/553) Resolve web customization issues~~
1. [#533](https://github.com/evennia/evennia/issues/533) Make a more convenient Player/Character creation web interface
1. [#613](https://github.com/evennia/evennia/issues/613) Expand the webclient UI and featureset. Allow the UI to be customizable.

## `contrib/` cleanup milestone

 * **Add unittests to all contribs** - this is maybe even more important than doing it for core, since contribs are not used regularly and may thus drift out of sync with core development. 
 *  [#588](https://github.com/evennia/evennia/issues/588) **Rework the Tutorial world** into using the latest Evennia features. While a contrib, the TutorialWorld is recommended from the default Limbo desc and is something new users will commonly try out first. Keeping it in good working condition and in sync with modern Evennia is important.

## PyPi package milestone

This concerns development towards an Evennia Pypi package, to allow for (eventually) `pip install evennia`.

 1. ~~[#529](https://github.com/evennia/evennia/issues/529) **Refactor Attribute/Tag handlers**~~ - this is an internal structure change that leads to more logical code.
 1. [#208](https://github.com/evennia/evennia/issues/208) **Add GMCP** - OOB protocol, to supplement the already supported MSDP.
 1. ~~[#207](https://github.com/evennia/evennia/issues/207) **Add MXP/inline text format**~~ - telnet text decoration protocol. Note that there is also a suggestion for a more extensive dynamic text formatting protocol (see [#502](https://github.com/evennia/evennia/issues/502)); it may be that MXP could in principle support this as well but it would need to be examined just how "modern" MXP actually is for a Python implementation not limited to telnet. 
 1. [#649](https://github.com/evennia/evennia/issues/649) **Convert docstrings to Sphinx-apidoc** - this means converting docs to use Google-style formatting, which is both readable in-source as well as parseable into pretty output but Sphinx.
 1. [#206](https://github.com/evennia/evennia/issues/206) **Add MSP** - backwards support for music/sounds. This should normally be handled by GMCP/MSDP but MSP is a common backwards compatible backup. 
 1. [#120](https://github.com/evennia/evennia/issues/120) **Add more unittests** - this involves unittests for *at least* the main packages in `src/`
 1. [#604](https://github.com/evennia/evennia/issues/604) **Game initializer script** - this will probably merge with a general restructuring of the entire package (see next section). (in devel)
 1. **Merge manage.py into evennia.py** for succinctness (in devel)
 1. **Move to a dev/stable release cycle**, using two GIT branches. Versioning scheme is not determined at this point.  (in devel)
 1. An evennia **Pypi release package** for "stable" releases. 

### Details of package changes

The main package would move the contents of `src/` into the package root and move all `game/gamesrc/*/examples/` content into a new folder `/game_template/`.

```
evennia/
  |_ LICENSE.txt, README.md etc
  |_ __init__.py  [contains ev.py API]
  |_ bin/
     |_ evinit.py
     |_ evennia.py  [merged with manage.py]
     |_ runner.py
     |_ dummyrunner.py
     |_ settings_default.py
  |_ commands/
  |_ comms/
  |_ contrib/
     |_ red_button_examples
     |_ [...]
  |_ help/
  |_ locale/
  |_ locks/
  |_ objects/
  |_ players/
  |_ scripts/
  |_ server/ 
  |_ tests/
  |_ typeclasses/
  |_ utils/
  |_ web/
  |_ game_template/     
     |_ evennia.py  [wrapper calling package program]
     |_ settings.py
     |_ logs/ 
     |_ game/
        |_ commands/
           |_ default_commands.py
           |_ default_cmdsets.py
        |_ conf/
           |_ connection_screens.py
           |_ [...]
        |_ objects/ 
           |_ default_objects.py
        |_ scripts/
           |_ default_scripts.py
        |_ web/
           |_ urls.py
           |_ [...]
        |_ world/
```

When the user installs the evennia package, the root library is stored in a central library location (such as the python install, in the same way as Django/Twisted etc). The `ev` interface was integrated into the root `__init__.py`. 

A new program `evinit` (or `evennia_init`, whatever), becomes available on the system `$PATH`:  

```
$ evinit /home/gamedev/mygame
```

This example will initialize a new evennia game folder at the path `/home/gamedev/mygame`. This is basically a copy of the `game_template` in the install: 

```
mygame
  |_ evennia.py  [wrapper calling package program]
  |_ settings.py
  |_ logs/ 
  |_ game/
     |_ commands/
         |_ default_commands.py
         |_ default_cmdsets.py
     |_ conf/
         |_ connection_screens.py
         |_ [...]
     |_ objects/
         |_ default_objects.py
     |_ scripts/
         |_ default_scripts.py
     |_ web/
         |_ urls.py
         |_ [...]
     |_ world/

```

The system has set defaults for all game entities as part of the initialization. These are copied from the `templates` directory in the evennia install. The `mygame` folder has also been loaded with a pre-filled `settings.py` file that re-links all the default entities into `mygame/game/*` as appropriate. This should also intitialize to properly link to the main evennia library.

From here on, the `settings.py` file can be customized as normal, and one then run `evennia.py migrate` (assuming `manage.py` was merged into the `evennia.py` program) and then `evennia.py -i start` etc as normal to start the game. 

The actual API access would in this case look like this (assuming the `ev.py` functionality was merged into the root `__init__.py`): 

```python
# using __init__.py API
from evennia import Object, utils 
# loading explicitly
from evennia.objects.objects import Object
from evennia.utils import utils

```


*To be continued ...*