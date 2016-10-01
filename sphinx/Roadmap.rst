Roadmap
=======

*Please note that this road map is tentative and may be prone to change.
See the `Issue Tracker`_ for the current issues.*

Listed here are large features planned to supplement Evennia’s core
functionality. Bugs and minor refactoring as well as contribs in the
works by various developers are generally not covered here.

Web expansion milestone
-----------------------

This concerns development of the Evennia web presence.

#. [STRIKEOUT:`#553`_ Resolve web customization issues]
#. `#533`_ Make a more convenient Player/Character creation web
   interface
#. `#613`_ Expand the webclient UI and featureset. [STRIKEOUT:Allow the
   UI to be customizable.]

``contrib/`` cleanup milestone
------------------------------

-  **Add unittests to all contribs** - this is maybe even more important
   than doing it for core, since contribs are not used regularly and may
   thus drift out of sync with core development.
-  [STRIKEOUT:`#588`_ **Rework the Tutorial world**] into using the
   latest Evennia features. While a contrib, the TutorialWorld is
   recommended from the default Limbo desc and is something new users
   will commonly try out first. Keeping it in good working condition and
   in sync with modern Evennia is important.

PyPi package milestone
----------------------

This concerns development towards an Evennia Pypi package, to allow for
(eventually) ``pip install evennia``.

#. [STRIKEOUT:`#529`_ **Refactor Attribute/Tag handlers**] - this is an
   internal structure change that leads to more logical code.
#. [STRIKEOUT:`#208`_ **Add GMCP**] - OOB protocol, to supplement the
   already supported MSDP.
#. [STRIKEOUT:`#207`_ **Add MXP/inline text format**] - telnet text
   decoration protocol. Note that there is also a suggestion for a more
   extensive dynamic text formatting protocol (see `#502`_); it may be
   that MXP could in principle support this as well but it would need to
   be examined just how “modern” MXP actually is for a Python
   implementation not limited to telnet.
#. [STRIKEOUT:`#709`_ **Convert docstrings for api2md**] - this means
   converting docs to use “Google-style” formatting, which is both
   readable in-source as well as parseable into pretty output by our own
   api2md converter.
#. [STRIKEOUT:`#604`_ **Game initializer script**] - this will probably
   merge with a general restructuring of the entire package (see next
   section).
#. [STRIKEOUT:**Merge manage.py into evennia.py**] for succinctness
#. `#120`_ **Add more unittests** - this involves unittests for the main
   sub-packages in ``evennia/``
#. [STRIKEOUT:`#846`_ **Establish third-party-client support grid** -
   this will likely lead to updates in handhshake protocol and OOB
   extensions.]
#. Finish `Web expansion milestone`_ in order to present a coherent web
   presence.
#. **Move to a master/stable cycle** with formal releases (probably in a
   “stable” branch). Versioning scheme is not yet determined at this
   point.
#. An evennia **Pypi release package** for “stable” releases.

*To be continued …*

.. _Issue Tracker: https://github.com/evennia/evennia/issues?q=is%3Aopen
.. _#553: https://github.com/evennia/evennia/issues/553
.. _#533: https://github.com/evennia/evennia/issues/533
.. _#613: https://github.com/evennia/evennia/issues/613
.. _#588: https://github.com/evennia/evennia/issues/588
.. _#529: https://github.com/evennia/evennia/issues/529
.. _#208: https://github.com/evennia/evennia/issues/208
.. _#207: https://github.com/evennia/evennia/issues/207
.. _#502: https://github.com/evennia/evennia/issues/502
.. _#709: https://github.com/evennia/evennia/issues/649
.. _#604: https://github.com/evennia/evennia/issues/604
.. _#120: https://github.com/evennia/evennia/issues/120
.. _#846: https://github.com/evennia/evennia/issues/846
.. _Web expansion milestone: https://github.com/evennia/evennia/wiki/Roadmap#Web_expansion_milestone
