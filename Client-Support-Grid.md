This grid tries to gather Evennia-specific knowledge about the various clients and protocols used with Evennia. For now it's just a semi-empty template. Everyone's welcome to report their findings.

##### Legend: 

 - Name: The name of the client. 
 - Protocol: Which of Evennia's supported protocols are used: Telnet, Telnet+SSL, Websockets, AJAX/COMET or SSH
 - Versions: Which version or range of versions were tested
 - Comments: Any comments or quirks on using this client with Evennia. If it was tested with an much older version of Evennia, it should be noted here too.

### Client Grid

Name                   |    Protocol      | Versions | Comments
-----------------------|:----------------:|:----------:|--------------------
[Evennia webclient][1] | Websockets/AJAX  | 0.6  | [any client issues][2]
[tintin++][3]          | Telnet           | 2.0+ | No MXP support
[tinyfugue][4]         | Telnet           | 5.0+ | No UTF-8 support
[MUSHclient][5]        | Telnet           | 4.94 | NAWS reports full text area
[Zmud][6]              | Telnet           | 7.21 | ?            
[Cmud][7]              | Telnet           | 3    | ?    

[1]: https://github.com/evennia/evennia/wiki/Web%20features#web-client
[2]: https://github.com/evennia/evennia/issues?utf8=%E2%9C%93&q=client+status%3Dopen+]
[3]: http://tintin.sourceforge.net/
[4]: http://tinyfugue.sourceforge.net/
[5]: http://mushclient.com/
[6]: http://forums.zuggsoft.com/index.php?page=4&action=file&file_id=65
[7]: http://forums.zuggsoft.com/index.php?page=4&action=category&cat_id=11