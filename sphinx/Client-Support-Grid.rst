Client Support Grid
===================

This grid tries to gather Evennia-specific knowledge about the various
clients and protocols used. Everyone’s welcome to report their findings.

Legend:
'''''''

-  **Name**: The name of the client. If it’s only available for a
   specific OS, it should be noted here too.
-  **Version**: Which version or range of client versions were tested.
-  **Comments**: Any comments or quirks on using this client with
   Evennia should be added here. Also note if some other protocol than
   Telnet is used (like Websockets, SSH etc).

Client Grid
-----------

+--------------------------+---------------+----------------+
| Name                     | Version       | Comments       |
+==========================+===============+================+
| `Evennia webclient`_     | 0.6           | Uses WS/AJAX.  |
|                          |               | `Current       |
|                          |               | client         |
|                          |               | issues`_       |
+--------------------------+---------------+----------------+
| `tintin++`_              | 2.0+          | No MXP support |
+--------------------------+---------------+----------------+
| `tinyfugue`_             | 5.0+          | No UTF-8       |
|                          |               | support        |
+--------------------------+---------------+----------------+
| `MUSHclient`_\ (Win)     | 4.94          | NAWS reports   |
|                          |               | full text area |
+--------------------------+---------------+----------------+
| `Zmud`_\ (Win)           | 7.21          | *UNTESTED*     |
+--------------------------+---------------+----------------+
| `Cmud`_\ (Win)           | v3            | *UNTESTED*     |
+--------------------------+---------------+----------------+
| `Potato`_                | 2.0.0b16      | No MXP, MCCP   |
|                          |               | support. Win   |
|                          |               | 32bit does not |
|                          |               | understand     |
|                          |               | “localhost”,   |
|                          |               | must use       |
|                          |               | ``127.0.0.1``. |
|                          |               | `Newline       |
|                          |               | issue`_.       |
|                          |               | *Won’t send a  |
|                          |               | single blank   |
|                          |               | line on Enter  |
|                          |               | press.         |
|                          |               | `Mudlet`_ \|   |
|                          |               | 3.4+ \| No     |
|                          |               | known issues.  |
|                          |               | Some older     |
|                          |               | versions       |
|                          |               | showed <> as   |
|                          |               | html under     |
|                          |               | MXP.           |
|                          |               | `SimpleMU`_\ ( |
|                          |               | Win)           |
|                          |               | \| full \|     |
|                          |               | *\ UNTESTED\ * |
|                          |               | .              |
|                          |               | Discontinued.  |
|                          |               | NAWS reports   |
|                          |               | pixel size.    |
|                          |               | `Atlantis`_\ ( |
|                          |               | Mac)           |
|                          |               | \| 0.9.9.4 \|  |
|                          |               | No known       |
|                          |               | issues.        |
|                          |               | `GMUD`_ \|     |
|                          |               | 0.0.1 \| Can’t |
|                          |               | handle any     |
|                          |               | telnet         |
|                          |               | handshakes.    |
|                          |               | Not            |
|                          |               | recommended.   |
|                          |               | `BeipMU`_\ (Wi |
|                          |               | n)             |
|                          |               | \| 3.0.255 \|  |
|                          |               | No MXP/UTF-8   |
|                          |               | support. Best  |
|                          |               | to enable “MUD |
|                          |               | prompt         |
|                          |               | handling”,     |
|                          |               | disable        |
|                          |               | “Handle HTML   |
|                          |               | tags”.         |
|                          |               | `MudRammer`_\  |
|                          |               | (IOS)          |
|                          |               | \| 1.8.7 \|    |
|                          |               | Bad Telnet     |
|                          |               | Protocol       |
|                          |               | compliance:    |
|                          |               | displays       |
|                          |               | spurious       |
|                          |               | characters.    |
|                          |               | `MUDMaster`_\  |
|                          |               | (IOS)          |
|                          |               | \| 1.3.1 \|    |
|                          |               | *\ UNTESTED\*  |
+--------------------------+---------------+----------------+
| `BlowTorch`_\ (Andr)     | 1.1.3         | *Telnet NOP    |
|                          |               | displays as    |
|                          |               | spurious       |
|                          |               | character.     |
|                          |               | `Mukluk`_\ (An |
|                          |               | dr)            |
|                          |               | \|             |
|                          |               | 2015.11.20\|   |
|                          |               | *\ Telnet NOP  |
|                          |               | displays as    |
|                          |               | spurious       |
|                          |               | character. Has |
|                          |               | UTF-8/Emoji    |
|                          |               | support.       |
+--------------------------+---------------+----------------+
| `Gnome-MUD`_\ (Unix)     | 0.11.2        | Telnet         |
|                          |               | handshake      |
|                          |               | errors. First  |
|                          |               | (only) attempt |
|                          |               | at logging in  |
|                          |               | fails.         |
+--------------------------+---------------+----------------+
| `Spyrit`_                | 0.4           | No MXP, OOB    |
|                          |               | support.       |
+--------------------------+---------------+----------------+
| `JamochaMUD`_            | 5.2           | Does not       |
|                          |               | support ANSI   |
|                          |               | within MXP     |
|                          |               | text.          |
+--------------------------+---------------+----------------+
| `DuckClient`_\ (Chrome)  | 4.2           | No MXP         |
|                          |               | support.       |
|                          |               | Displays       |
|                          |               | Telnet         |
|                          |               | Go-Ahead and   |
|                          |               | WILL           |
|                          |               | SUPPRESS-GO-AH |
|                          |               | EAD            |
|                          |               | as ù           |
|                          |               | character.     |
|                          |               | Also seems to  |
|                          |               | run the        |
|                          |               | ``version``    |
|                          |               | command on     |
|                          |               | connection,    |
|                          |               | which will not |
|                          |               | work in        |
|                          |               | ``MULTISESSION |
|                          |               | _MODES``       |
|                          |               | above 1.       |
+--------------------------+---------------+----------------+
| `KildClient`_            | 2.11.1        | No known       |
|                          |               | issues.        |
+--------------------------+---------------+----------------+

Workarounds for client issues:
------------------------------

Issue: Telnet NOP displays as spurious character.
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

Known Clients
^^^^^^^^^^^^^

-  `BlowTorch`_\ (Andr)
-  `Mukluk`_\ (Andr)

Workarounds
^^^^^^^^^^^

-  Set the command in game to ``@option NOPKEEPALIVE=off`` for the
   session, or use the ``/save`` parameter to disable it for that
   Evennian account permanently.
-  Client-side: Set a gag-type trigger on the NOP character to make it
   invisible to the client.

Issue: Won’t send blank line on Enter key press.
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

Known Clients
^^^^^^^^^^^^^

-  `Potato`_

Workaround
^^^^^^^^^^

-  Press Control Enter, then Enter key again to send blank line.

.. _Evennia webclient: https://github.com/evennia/evennia/wiki/Web%20features#web-client
.. _Current client issues: https://github.com/evennia/evennia/issues?utf8=%E2%9C%93&q=client+status%3Dopen+%5D
.. _tintin++: http://tintin.sourceforge.net/
.. _tinyfugue: http://tinyfugue.sourceforge.net/
.. _MUSHclient: http://mushclient.com/
.. _Zmud: http://forums.zuggsoft.com/index.php?page=4&action=file&file_id=65
.. _Cmud: http://forums.zuggsoft.com/index.php?page=4&action=category&cat_id=11
.. _Potato: http://www.potatomushclient.com/
.. _Newline issue: https://github.com/evennia/evennia/issues/1131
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
.. _Spyrit: https://spyrit.ierne.eu.org/
.. _JamochaMUD: http://jamochamud.org/
.. _DuckClient: http://duckclient.com/
.. _KildClient: https://www.kildclient.org/
