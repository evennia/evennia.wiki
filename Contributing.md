[](How to help out in the development of Evennia.)

Wanna help out? Great! Here's how. 

## Spreading the word

Even if you are not keen on working on the server code yourself, just spreading the word is a big help - it will help attract more people which leads to more feedback, motivation and interest. Rating and writing a review on places like [ohloh][ohloh], talk about what you do in a blog post or in mud forums, that kind of thing.

## Donations

Evennia is an un-funded, open-source project and any monetary donations you want to offer are completely voluntary. See it as a way of announcing that you appreciate the work done! The best way to support Evennia is to become an [Evennia patron][patron].  A patron donates a (usually small) sum every month to show continued support.  If this is not your thing you can also show your appreciation via a [one-time donation][donate] (this is a PayPal link but you don't need PayPal yourself). 

## Help with Documentation

Evennia depends heavily on good documentation and we are always looking for extra eyes and hands to improve it. Even small things such as fixing typos are a great help!

The documentation is a wiki and as long as you have a GitHub account you can edit it. It can be a good idea to discuss in the chat or forums if you want to add new pages/tutorials. Otherwise, it goes a long way just pointing out wiki errors so we can fix them (in an Issue or just over chat/forum). You can also commit wiki changes over GIT - you will fork that along with the main repo as described below.

## Contributing through a forked repository

We always need more eyes and hands on the code. Even if you don't feel confident with tackling any major bugs or features, just correcting typos, adjusting formatting or simply using the thing helps us a lot in improving things.

The most elegant way to contribute code to Evennia is to use GitHub to create a *fork* of the Evennia repository and make your changes to that. Refer to the [Forking Evennia][forking] version control instructions for detailed instructions. 

Once you have a fork set up, you can not only work on your own game in a separate branch, you can also commit your fixes to Evennia itself (make separate branches for Evennia additions too (don't push changes from your `master` branch), it will make your own life a lot easier). If you have a change that you think is suitable for the main Evennia repository, you issue a [Pull Request][pullrequest]. This will let Evennia devs know you have stuff to share.
 
## Contributing with Patches

To help with Evennia development it's recommended to do so using a fork repository as described above. But for small, well isolated fixes you are also welcome to submit your suggested Evennia fixes/addendums as a [patch][patch].

You can include your patch in an Issue or a Mailing list post. Please avoid pasting the full patch text directly in your post though, best is to use a site like [Pastebin](http://pastebin.com/) and just supply the link. 

## Contributing with Contribs

While Evennia's core is pretty much game-agnostic, Evennia comes with a `contrib/` directory. This contains game systems that are more specialized or useful only to certain types of games. Users are welcome to contribute their own code to the `contrib/` directory. Such contributions should always happen via a Forked repository as described above.

* If you are unsure about if your idea/code is suitable as a contrib, *ask the devs before putting any work into it*. This can also be a good idea in order to not duplicate efforts and discuss implementation details. 
* If your code is intended *primarily* as an example or shows a concept/principle rather than a working system, it is probably not something for contrib. Instead we would be happy if you present this code in the wiki as part of a new tutorial! 
* The code should be contained within a single Python module if possible. If your contribution is bigger and it makes sense we can group multiple modules in its own subfolder.
* The code must be well documented, including comments as well as a header describing what the user should do to include the contribution into their game.
* The code itself should follow Evennia's [Code style guidelines][codestyle].
* Within the scope of your contribution, try to make it as general as possible and isolated so it can be easily dropped into use. Limit the amount of game-style-specific code if you can.  Assume your code will be applied to a very different game than you had in mind when creating it. 
* To make the licensing situation clear we assume all contributions are released with the same [license as Evennia](Licensing). If this is not possible for some reason, talk to us and we'll handle it on a case-by-case basis.
* Be ready for getting feedback and to be asked to make corrections before your code can potentially be accepted into Evennia proper. We are, for example, unlikely to accept contribs that require large modifications of the game directory structure. We don't guarantee that all contribs will be merged either - merging means that we accept the responsibility of maintaining it and this may sometimes be beyond our manpower.  If not accepted for merger we will of course link to your repository externally so people can find and use it. 
* While it's at the current time *not strictly* required, it's a big help if your contribution is covered by [unit tests](Unit Tests). Having unit tests will both help to make your code more stable and make sure small changes does not break it without it being noticed, it will also help us test its functionality and merge it quicker. If you contribution is a single module, you can add your unit tests to `evennia/contribs/tests.py`. If your contribution is bigger and in its own sub-directory you could just put the tests in your own `tests.py` file (Evennia will find it automatically). 

[ohloh]: http://www.ohloh.net/p/evennia
[patron]: https://www.patreon.com/griatch
[donate]: https://www.paypal.com/en/cgi-bin/webscr?cmd=_flow&SESSION=TWy_epDPSWqNr4UJCOtVWxl-pO1X1jbKiv_-UBBFWIuVDEZxC0M_2pM6ywO&dispatch=5885d80a13c0db1f8e263663d3faee8d66f31424b43e9a70645c907a6cbd8fb4
[forking]: https://github.com/evennia/evennia/wiki/Version-Control#wiki-forking-from-evennia
[pullrequest]: https://github.com/evennia/evennia/pulls
[patch]: https://secure.wikimedia.org/wikipedia/en/wiki/Patch_%28computing%29 
[codestyle]: https://github.com/evennia/evennia/blob/master/CODING_STYLE.md 
