# Ideas for a future webclient gui

*This is a brainstorming whitepage. Add your own comments in a named section below.*

Relates to the activity happening relating to the [Webclient extensions task #614](https://github.com/evennia/evennia/issues/614).

## Griatch Jan 23, 2017

These are my ideas for the functionality of Evennia's webclient in the (possibly distant) future. It assumes the webclient options have been implemented as per [#1172](https://github.com/evennia/evennia/pull/1172).

![Mockup 1][webclient_mockup_1]

The idea of the GUI is based around *panes* (a "window" feels like something that pops open). These are areas of the window of the type you would see from a javascript library like [Split.js](https://nathancahill.github.io/Split.js/). Each pane has a separator with a handle for resizing it.

Each pane has an icon for opening a dropdown menu (see next mockup image). 

Above image could show the default setup; mimicking the traditional telnet mud client setup. There should be at least one input pane (but you could add multiple). The Input pane has the icon for launching the main webclient options window. *Alternatively the options icon could hover transparently in the upper left, "above" all panes*.

The main webclient options window should have an option for hiding all GUI customization icons (the draggable handles of panes and the dropdown menu) for users who does not want to have to worry about changing things accidentally. Devs not wanting to offer players the ability to customize their client GUIs could maybe just set it up the way they want and then turn the gui controls off on the javascript level.

![Mockup 2][webclient_mockup_2]

The dropdown menu allows for splitting each pane horizontally and vertically.

![Mockup 3][webclient_mockup_3]

Each pane is "tagged" with what data will be sent to it. It could accept more than one type of tagged data. Just which tags are available is different for each game (and should be reported by the server). 

For example, the server could send the return of the "look" command as 

```python
    msg("you see ...", {"pane": "look"})
```

If one (or more) of the panes is set to receive "look" data, all such will go there. If *no* pane is assigned to "look", this text will end up in the pane(s) with the "Unassigned" designation. It might be necessary to enforce that at least one window has the "unassigned" designation in order to not lose output without a clear pane target. By contrast the pane tagged with "All" receives all output regardless of if it is also being sent to other panes.

Another thing that came to mind is logging. It might be an idea to tie a given log file to a specific pane (panes?) to limit spam in the log (it might might be one reason for having a pane with the "All" tag, for those wanting to log *everything*). This could also be set in the dropdown menu or in the webclient options window, maybe.

Comments?

## titeuf87 Jan 23, 2017
That way of splitting panes seems easy to manage while still being powerful at the same time.
It's certainly a lot more flexible than what I had in mind.

This is a quick sketch of what I was thinking about:

```
=====================
Options           [x]
=====================
help:         [popup]
map:       [top left]
channels: [top right]
look:   [main output]
```
But that's not as good as Griatch's proposal.


The panes themselves can work differently depending on the content though:

* channel messages: when someone talks on a channel, the output text needs to be appended to the text already shown.
* inventory: this pane should clear its output every time the inventory is displayed, so old inventory is not displayed. Also what about dropping items? As long as the player doesn't check its inventory then that pane won't be updated, unless more OOB data is added to track the inventory.
* help/look: those pane should probably also clear their content before displaying new content.

logging: do you mean have a "save to log" item in the pane menu?


[webclient_mockup_1]: https://lh3.googleusercontent.com/SRp2ETEJ-brefbRLI9vFMMgZlhR1oSOmTwrY3a3OK2lu4bQyBtTKkfcQ7XaxUA8ghCX0-Mbr6wiUFiAVGUdcPeu1DKsn8GiLftGmtikPM0E4n_sW9dwB2unRXM7YP93W-eqjhz4N0GvFGWsynQVC-275WCMDl3H-gMU2cnB4C0hsUXzqIoHO-cViQY-O4HLokqxtg3c1SpIai8n0iCrx05PvgXaXReJs7qqT29yODofrC7q57Q1ZxzQjiQiP8eJvTzdQPePGds-MUO4wlJcLbs_R20MEHR266JX7WvgnxY4FCoohdhCzCoPOSaxzX-z1bEsBipMyTrUVqUgd5YXt0k0Mr_eEDNkaqAcS2XS5L6JZ6sUakEN-o3nTXnWQljwjxVOmpJs1iO3iIwXb6rrxWO2CExuwF_c6_0oKsF-ehwWW-hsWL-pRhEYYu5DAyXnTIPaUNX1nZ81qsPmY1PAymoBTzrt8YOg7Hj4H5_TOHAU7pHliebsOhaUIjQf3t9t9HiVAKZrTmAQNpc0_tdl_CaYCzOb5pNX3WJhf-EE_MEue9CG_yLXwwzAPM1Wqg7TVtlMzKmwQ0WnZCzLLbJa8EcuWbvmWaH24XARhb01S5BuwSqPeI6Bv=w509-h318-no
[webclient_mockup_2]: https://lh3.googleusercontent.com/9y9I0Kk7X4kCtSK9DKy-HTxOD2SiRakv2QGt9e-hW8HFkBE7TCs-sN8VfKcn2s3qXL8KVzBrvWBfP_BS5o1jy138j4xPy4yI7FgXJcMQaffQW62q4DM-5qZtIzfsyUOQdbgU6kPk9Rg44zyP7-r2d5DL1h8LiiVimPe485e0Uv7X45LghJhZpWl_GFdGw5QrzrElM21k2rsCT74nr1kFFnHSSQUosjZNiGiEq10ymOKulcs2HRvUi_0OuonSYrxkQEwLss6BTwpqPGGF0RAdE5HKhJOdrUSCDq4lsw9LubPfSKROV0Vwkh1WcDRklCsiHJ3z3seuZxAu_mjLkKJVCX-vzhTzWK0YN8HgzsQd-K7QG1SZophMaTtMeTGE5_XdtJgjNg7VlcBjQJjoRhe2JkWD4fvKCQShsqdWj8aMttbA1USitNvFTrAJA1gfKs50UJ5oCBSVjcRwbQ0s3Q5WFyt3BO_ReLce12uH5WiXBxHFkYfNQhNFWsdpJnaMIUBDfkIAJ-DfETU9XTH_7NgkOkQMtjBpf2SHwbocrm-J4vobJy0cr1QWm0ijmxIMZQccFCf8N7V02JJYBWWnbXsljVC_djFggSOZD4tcbXvKaYMYd5P0WNnz=w513-h321-no
[webclient_mockup_3]: https://lh3.googleusercontent.com/EWHSM13WCgNqhzIyXJxH4SPVjVEDuFaGva5zzYQ1BIY8H5VoUEuXnHRmaWEG27tBtAkfLSe-qNaNfO13OQr5Xd2CpbcUpFShq-iWEgCMUE1z4XAQwzWUrwQEE_YDmFlgzrj6jzDC-Vm_KbR-l8OA0dX8JR7OshKeDhd4S1LzP3GhNtLeDlFQRyy04bFwPQ_tCUt2jwwmVL4rtYSWf_m9pZjf-j3JuQC-uEXUZ7N0VH8lRxu7xbLPD2333VtqlmxKOMj4yXhJjOD9LONX-0JaYkFRMcJThIDLJGaMbjStZ7YG6Rp9LC7bsY5Dn86UJKExnl_wA17oA9Jbra_Iy2NBAdHOkY6ijrP_HVR1NNMWcQjxAsJWnQR5RvtPshrNBu7SEomlwfP8khk4u4aKld-HkXGbPNg4uBOmNjYDjT3yaYttzyZr9TmLtnlSuDkcT71rVNmGD8UV8-yvdY1hodSiCQkPHGbd63Lq7dSyiSIb41z9441ZiNWhFuVtX4dO5kYggxdMqPN1MHkTkdlp-qmXTvDXlXRip98mNN4N9H5RsDQuJqzvSec9_-Uu9sm4kON2eW7mqqU0Fpdrn4U2JZr4-I1ehlKSacQMPFMA3UlrLKVFWqBKfB-a=w513-h321-no