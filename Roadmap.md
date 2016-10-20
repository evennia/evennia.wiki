[](A tentative list of future Evennia milestones)

*Please note that this road map is tentative and may be prone to change. See the [Issue Tracker](https://github.com/evennia/evennia/issues?q=is%3Aopen) for the current issues.* 

Listed here are large features planned to supplement Evennia's core functionality. Bugs and minor refactoring as well as contribs in the works by various developers are generally not covered here.

## Web expansion milestone

This concerns development of the Evennia web presence. 
 
1. ~~[#553](https://github.com/evennia/evennia/issues/553) Resolve web customization issues~~
1. [#533](https://github.com/evennia/evennia/issues/533) Make a more convenient Player/Character creation web interface
1. [#614](https://github.com/evennia/evennia/issues/614) Expand the webclient UI and featureset. ~~Allow the UI to be customizable.~~

## `contrib/` cleanup milestone

 1. [#1105](https://github.com/evennia/evennia/issues/1105) **Add unittests to all contribs** - this is maybe even more important than doing it for core, since contribs are not used regularly and may thus drift out of sync with core development. 
 1. ~~[#588](https://github.com/evennia/evennia/issues/588) **Rework the Tutorial world**~~ into using the latest Evennia features. While a contrib, the TutorialWorld is recommended from the default Limbo desc and is something new users will commonly try out first.  Keeping it in good working condition and in sync with modern Evennia is important.

## API expansion milestone

 1. [#774](https://github.com/evennia/evennia/issues/774) **Expand settings used by unittests** - Make unittest framework possible to run with `gamedir/server/conf/settings.py` rather than only `evennia/settings_default.py`
 1. [#701](https://github.com/evennia/evennia/issues/701) **Enhanced idle connects** - Make idle connect mechanism not affect selected sessions like bots and (optionally) admins.
 1. [#1063](https://github.com/evennia/evennia/issues/701) **Rework webclient auto-logins** - make logout from webclient close connection rather than keep it. 


## PyPi package milestone

This concerns development towards an Evennia Pypi package, to allow for (eventually) `pip install evennia`.

 1. ~~[#529](https://github.com/evennia/evennia/issues/529) **Refactor Attribute/Tag handlers**~~ - this is an internal structure change that leads to more logical code.
 1. ~~[#208](https://github.com/evennia/evennia/issues/208) **Add GMCP**~~ - OOB protocol, to supplement the already supported MSDP.
 1. ~~[#207](https://github.com/evennia/evennia/issues/207) **Add MXP/inline text format**~~ - telnet text decoration protocol. Note that there is also a suggestion for a more extensive dynamic text formatting protocol (see [#502](https://github.com/evennia/evennia/issues/502)); it may be that MXP could in principle support this as well but it would need to be examined just how "modern" MXP actually is for a Python implementation not limited to telnet. 
 1. ~~[#709](https://github.com/evennia/evennia/issues/649) **Convert docstrings for api2md**~~ - this means converting docs to use "Google-style" formatting, which is both readable in-source as well as parseable into pretty output by our own api2md converter. 
 1. ~~[#604](https://github.com/evennia/evennia/issues/604) **Game initializer script**~~ - this will probably merge with a general restructuring of the entire package (see next section).
 1. ~~**Merge manage.py into evennia.py**~~ for succinctness 
 1. [#120](https://github.com/evennia/evennia/issues/120) **Add more unittests** - this involves unittests for the main sub-packages in `evennia/`
 1. ~~[#846](https://github.com/evennia/evennia/issues/846) **Establish third-party-client support grid** - this will likely lead to updates in handhshake protocol and OOB extensions.~~
 1. [#905](https://github.com/evennia/evennia/issues/905) **Update i18n strings** - make the core of Evennia fully covered by internationalization strings.
 1. Finish [Web expansion milestone](https://github.com/evennia/evennia/wiki/Roadmap#Web_expansion_milestone) in order to present a coherent web presence.
 1. Finish [API expansion milestone](https://github.com/evennia/evennia/wiki/Roadmap#API_expansion_milestone)
 1. **Move to a master/stable cycle** with formal releases. Branch- and versioning scheme to be determined.
 1. An evennia **Pypi release package** for "stable" releases. 

*To be continued ...*
