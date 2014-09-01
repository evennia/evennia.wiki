[](Connecting your game to a twitter account.)
[Twitter](http://en.wikipedia.org/wiki/twitter) is an online social networking service that enables users to send and read short 140-character messages called "tweets". Following is a short tutorial explaining how to enable users to Tweet to an existing Twitter account. 

## Configuring Twitter

You must first have a Twitter account. Log in to twitter and register an App at the [Twitter Dev Site](https://apps.twitter.com/). Make sure you enable access to at least "write" tweets!

To tweet from Evennia you will need both the "API Token" and the "API secret" strings as well as the "Access Token" and "Access Secret" strings.

## Install the twitter python module

To use Twitter you must install the [Twitter](https://pypi.python.org/pypi/twitter) Python module. If you are on Linux you can probably find it as the `python-twitter` package. If you are in a virtual environment or are using `pip` globally you can also get it directly with

```
pip install python-twitter
```

## The basic tweet command in a nutshell

Since Evennia doesn't have a Twitter command out of the box you need to write your own little [Command](Commands) in order to tweet. If you are unsure about how commands work and how to add them, it can be an idea to go through the [Adding a Command Tutorial](https://github.com/evennia/evennia/wiki/Adding%20Command%20Tutorial).

You can create the command in a separate command module (in `game/gamesrc/commands`) or together with other of your custom commands, as you prefer.  

This is how it can look: 

```python
import twitter
from ev import Command

class CmdTweet(Command):
    """
    Tweet a message

    Usage: 
      tweet <message>

    This will send a Twitter tweet to a pre-configured Twitter account.
    A tweet has a maximum length of 140 characters. 
    """

    key = "tweet"
    locks = "cmd:perm(Immortals)"
    help_category = "Comms"

    def func(self):
        "This performs the tweet"
 
        caller = self.caller
        if not self.args:
            caller.msg("Usage: tweet <message>")      
            return
 
        mlen = len(self.args)
        if mlen > 140:
            caller.msg("Your tweet was %i chars long (max 140)." % mlen)
            return

        # here you insert your unique Twitter information
        api = twitter.Api(consumer_key='api_key',
                          consumer_secret='api_secret',
                          access_token_key='access_token_key',
                          access_token_secret='access_token_secret')
        # send the tweet        
        api.PostUpdate(self.args)
```

We default to limiting Tweet access to players with `Immortals`-level access , you may change the [lock](Locks) as you feel is appropriate (changing it to `Players` if you want everyone to be able to tweet, for example). Be sure to substitute your own actual API/Access keys and secrets in the appropriate places. 
Now add this command to your default command set (see the command tutorial if you are unusure how). 

## Tweet Away

Simply use `tweet <message>` and you will find it posted in your Twitter account.

## Next Steps

This shows only a basic tweet setup, other things to do could be:

* Auto-Adding the character name to the tweet
* Changing locks to made tweeting open to more people
* Echo your tweets to an in-game channel
* Error checking logins/posting
* etc.
