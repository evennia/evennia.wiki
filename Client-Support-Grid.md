This grid tries to gather Evennia-specific knowledge about the various clients and protocols used with Evennia. For now it's just a semi-empty template. Everyone's welcome to report their findings.

##### Legend: 

 - Name: The name of the client. If it's only available for a specific OS, it can be noted here too.
 - Protocol: Which of Evennia's supported protocols are used: Telnet (including Telnet+SSL), WS (Websockets), AJAX (AJAX/COMET) or SSH
 - Versios: Which version or range of versions were tested
 - Support: A subjective *OK*/*BAD*, or *UNTESTED*. Any help with testing is appreciated!
 - Comments: Any comments or quirks on using this client with Evennia should also be added here. If it was tested with an much older version of Evennia, it should be noted here too. 

### Client Grid

Name                   | Protocol| Version  | Support |  Comments
-----------------------|:----------------:|:----------:|:-------:|-------------
[Evennia webclient][1] | WS/AJAX | 0.6  | *OK* | [current client issues][2]
[tintin++][3]          | Telnet  | 2.0+ | *OK* | No MXP support
[tinyfugue][4]         | Telnet  | 5.0+ | *OK* | No UTF-8 support
[MUSHclient][5](Win)   | Telnet  | 4.94 | *OK* | NAWS reports full text area
[Zmud][6](Win)         | Telnet  | 7.21 | *UNTESTED* |             
[Cmud][7](Win)         | Telnet  | 3    | *UNTESTED* |  
[Potato][8]            | Telnet  | 2.0  | *UNTESTED* |
[Mudlet][9]            | Telnet  | 3.0+ | *UNTESTED* |
[SimpleMU][10](Win)    | Telnet  | full | *UNTESTED* | Discontinued. NAWS reports pixel size.
[Atlantis][11](Mac)    | Telnet  | 0.9.9.4 | *UNTESTED* |
[GMUD][12]             | Telnet  | 0.0.1 | *BAD* | Can't handle any telnet handshakes
[BeipMU][13](Win)      | Telnet  | 3.0.250 | *OK* | No MXP support, No UTF-8 support
[MudRammer][14](IOS)   | Telnet  | 1.8.7 | *UNTESTED* |
[MUDMaster][15](IOS)   | Telnet  | 1.3.1 | *UNTESTED* |
[BlowTorch][16](Andr)  | Telnet  | 1.1.3 | *UNTESTED* |


[1]: https://github.com/evennia/evennia/wiki/Web%20features#web-client
[2]: https://github.com/evennia/evennia/issues?utf8=%E2%9C%93&q=client+status%3Dopen+]
[3]: http://tintin.sourceforge.net/
[4]: http://tinyfugue.sourceforge.net/
[5]: http://mushclient.com/
[6]: http://forums.zuggsoft.com/index.php?page=4&action=file&file_id=65
[7]: http://forums.zuggsoft.com/index.php?page=4&action=category&cat_id=11
[8]: http://www.potatomushclient.com/
[9]: http://www.mudlet.org/
[10]: https://archive.org/details/tucows_196173_SimpleMU_MU_Client
[11]: http://www.riverdark.net/atlantis/
[12]: https://sourceforge.net/projects/g-mud/
[13]: http://www.beipmu.com/
[14]: https://itunes.apple.com/us/app/mudrammer-a-modern-mud-client/id597157072?mt=8
[15]: https://itunes.apple.com/us/app/mudmaster/id341160033?mt=8
[16]: http://bt.happygoatstudios.com/