[](Connecting your game to a twitter account.)
[Twitter](http://en.wikipedia.org/wiki/twitter) is an online social networking service that enables users to send and read short 140-character messages called "tweets". Following is a short tutorial explaining how to enable a command in Evennia to Tweet to an existing Twitter account.

<wiki:toc max_depth="3" />


## Configuring Twitter

To configure Twitter, you will need to login to twitter and register an App at the [Twitter Dev Site](https://apps.twitter.com/).  Make sure you enable access to at least write tweets!

Once you do so, you will need both API and Access Tokens/Secrets

## Getting the Environment Ready

In your dev environment, run pip install python-twitter

## The basic tweet command in a nutshell
Ensure you add this to your imports at the top of the file you're adding the command into
```python
import twitter
```

Then add your command in:

```python
class CmdTweet(Command):
    """
    Tweets a message under the MU* registered twitter account
    Usage: 
      tweet <message>
          
    """

    key = "tweet"
    help_category = "mush"

    def func(self):
        "This performs the actual command"
        errmsg = "You must supply a tweet."
        if not self.args:
            self.caller.msg(errmsg)      
            return
            
        api = twitter.Api(consumer_key='api_key',
                          consumer_secret='apy_secret',
                          access_token_key='access_token_key',
                          access_token_secret='access_token_secret')
        
        api.PostUpdate(self.args)
```

If you're not sure how to add this command to your players/characters, please read [Adding Command Tutorial](https://github.com/evennia/evennia/wiki/Adding%20Command%20Tutorial).  Be sure to substitute your API/Access keys and secrets into the appropriate places.

## Tweet Away

Simply tweet <message> and you will find it posted onto your Twitter account

## Next Steps

This shows only a basic tweet setup, other things to do could be:
* Limiting the number of characters
* Adding the character name to the tweet
* Adding locks to limit tweet access
* Error checking logins/posting
* etc.
