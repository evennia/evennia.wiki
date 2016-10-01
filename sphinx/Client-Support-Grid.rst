Client Support Grid
===================

This grid tries to gather Evennia-specific knowledge about the various
clients and protocols used with Evennia. For now it’s just a semi-empty
template. Everyone’s welcome to report their findings.

Legend:
'''''''

-  **Name**: The name of the client. If it’s only available for a
   specific OS, it can be noted here too.
-  **Version**: Which version or range of client versions were tested.
-  **Comments**: Any comments or quirks on using this client with
   Evennia should be added here. Also note if some other protocol than
   Telnet is used (like Websockets, SSH etc).

Client Grid
~~~~~~~~~~~

+------------------------+--------------+-----------------------------------------------------------------------+
| Name                   | Version      | Comments                                                              |
+========================+==============+=======================================================================+
| `Evennia webclient`_   | 0.6          | Uses WS/AJAX. `Current client issues`_                                |
+------------------------+--------------+-----------------------------------------------------------------------+
| `tintin++`_            | 2.0+         | No MXP support                                                        |
+------------------------+--------------+-----------------------------------------------------------------------+
| `tinyfugue`_           | 5.0+         | No UTF-8 support                                                      |
+------------------------+--------------+-----------------------------------------------------------------------+
| `MUSHclient`_\ (Win)   | 4.94         | NAWS reports full text area                                           |
+------------------------+--------------+-----------------------------------------------------------------------+
| `Zmud`_\ (Win)         | 7.21         | *UNTESTED*                                                            |
+------------------------+--------------+-----------------------------------------------------------------------+
| `Cmud`_\ (Win)         | v3           | *UNTESTED*                                                            |
+------------------------+--------------+-----------------------------------------------------------------------+
| `Potato`_              | 2.0          | *UNTESTED*                                                            |
+------------------------+--------------+-----------------------------------------------------------------------+
| `Mudlet`_              | 3.0+         | MXP on by default, but does not render HTML entity codes.             |
+------------------------+--------------+-----------------------------------------------------------------------+
| `SimpleMU`_\ (Win)     | full         | *UNTESTED*. Discontinued. NAWS reports pixel size.                    |
+------------------------+--------------+-----------------------------------------------------------------------+
| `Atlantis`_\ (Mac)     | 0.9.9.4      | *UNTESTED*                                                            |
+------------------------+--------------+-----------------------------------------------------------------------+
| `GMUD`_                | 0.0.1        | Can’t handle any telnet handshakes                                    |
+------------------------+--------------+-----------------------------------------------------------------------+
| `BeipMU`_\ (Win)       | 3.0.250      | No MXP/UTF-8 support                                                  |
+------------------------+--------------+-----------------------------------------------------------------------+
| `MudRammer`_\ (IOS)    | 1.8.7        | Bad Telnet Protocol compliance: displays spurious characters.         |
+------------------------+--------------+-----------------------------------------------------------------------+
| `MUDMaster`_\ (IOS)    | 1.3.1        | *UNTESTED*                                                            |
+------------------------+--------------+-----------------------------------------------------------------------+
| `BlowTorch`_\ (Andr)   | 1.1.3        | *UNTESTED*                                                            |
+------------------------+--------------+-----------------------------------------------------------------------+
| `Mukluk`_\ (Andr)      | 2015.11.20   | Telnet NOP displays as spurious character. Has UTF-8/Emoji support.   |
+------------------------+--------------+-----------------------------------------------------------------------+
| `Gnome-MUD`_\ (Unix)   | 0.11.2       | Telnet handshake errors. First (only) attempt at logging in fails.    |
+------------------------+--------------+-----------------------------------------------------------------------+

.. _Evennia webclient: https://github.com/evennia/evennia/wiki/Web%20features#web-client
.. _Current client issues: https://github.com/evennia/evennia/issues?utf8=%E2%9C%93&q=client+status%3Dopen+]
.. _tintin++: http://tintin.sourceforge.net/
.. _tinyfugue: http://tinyfugue.sourceforge.net/
.. _MUSHclient: http://mushclient.com/
.. _Zmud: http://forums.zuggsoft.com/index.php?page=4&action=file&file_id=65
.. _Cmud: http://forums.zuggsoft.com/index.php?page=4&action=category&cat_id=11
.. _Potato: http://www.potatomushclient.com/
.. _Mudlet: http://www.mudlet.org/
.. _SimpleMU: https://archive.org/details/tucows_196173_SimpleMU_MU_Client
.. _Atlantis: http://www.riverdark.net/atlantis/
.. _GMUD: https://sourceforge.net/projects/g-mud/
.. _BeipMU: http://www.beipmu.com/
.. _MudRammer: https://itunes.apple.com/us/app/mudrammer-a-modern-mud-client/id597157072
.. _MUDMaster: https://itunes.apple.com/us/app/mudmaster/id341160033
.. _BlowTorch: http://bt.happygoatstudios.com/
.. _Mukluk: https://play.google.com/store/apps/details?id=com.crap.mukluk
.. _Gnome-MUD: https://github.com/GNOME/gnome-mud
