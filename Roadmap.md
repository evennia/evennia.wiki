[](A tentative list of future Evennia milestones)

*Please note that this road map is tentative and may be prone to change. See the [Issue Tracker](https://github.com/evennia/evennia/issues?q=is%3Aopen) for the current issues.* 

Listed here are large features planned to supplement Evennia's core functionality. Bugs and minor refactoring as well as contribs in the works by various developers are generally not covered here.

## Web expansion milestone

This concerns development of the Evennia web presence. 
 
1. ~~[#553](https://github.com/evennia/evennia/issues/553) Resolve web customization issues~~
1. [#533](https://github.com/evennia/evennia/issues/533) Make a more convenient Player/Character creation web interface 
1. Expand the web client with a customizable UI

## `contrib/` cleanup milestone

 * **Add unittests to all contribs** - this is maybe even more important than doing it for core, since contribs are not used regularly and may thus drift out of sync with core development. 
 *  [#588](https://github.com/evennia/evennia/issues/588) **Rework the Tutorial world** into using the latest Evennia features. While a contrib, the TutorialWorld is recommended from the default Limbo desc and is something new users will commonly try out first. Keeping it in good working condition and in sync with modern Evennia is important.

## PyPi package milestone

This concerns development towards an Evennia Pypi package, to allow for (eventually) `pip install evennia`.

 1. [#529](https://github.com/evennia/evennia/issues/529) **Refactor Attribute/Tag handlers** - this is an internal structure change that leads to more logical code.  
 1. [#208](https://github.com/evennia/evennia/issues/208) **Add GMCP** - OOB protocol, to supplement the already supported MSDP.
 1. ~~[#207](https://github.com/evennia/evennia/issues/207) **Add MXP/inline text format**~~ - telnet text decoration protocol. Note that there is also a suggestion for a more extensive dynamic text formatting protocol (see [#502](https://github.com/evennia/evennia/issues/502)); it may be that MXP could in principle support this as well but it would need to be examined just how "modern" MXP actually is for a Python implementation not limited to telnet. 
 1. [#206](https://github.com/evennia/evennia/issues/206) **Add MSP** - backwards support for music/sounds. This should normally be handled by GMCP/MSDP but MSP is a common backwards compatible backup. 
 1. [#120](https://github.com/evennia/evennia/issues/120) **Add more unittests** - this involves unittests for *at least* the main packages in `src/`
 1. **Move to a dev/stable release cycle**, using two GIT branches. Versioning scheme is not determined at this point. 
 1. An evennia **Pypi release package** for "stable" releases. 


*To be continued ...*