For clarification, most of what is presented here has been referenced from the Official Github Help documents, which can be located [here](https://help.github.com/articles/set-up-git#platform-all).  The instructions have been formatted and condensed, and relate directly to working with Evennia.

# Setting up Git

If you haven't already, you will need to install Git on your platform. You can find expanded instructions for installation [here](http://git-scm.com/book/en/Getting-Started-Installing-Git). The basic commands for installation on Linux platforms are as follows, in your terminal of choice:
<br>
<br>
**Fedora Linux**<br>
`$ yum install git-core`<br>
<br>
**Debian Linux** _(Ubuntu, Linux Mint, etc.)_<br>
`$ apt-get install git`<br>
<br>
Mac and Windows platforms use other methods for installation. For Windows, it is best recommended to use [Git for Windows](http://msysgit.github.io/). Mac platforms other two methods for installation, one via MacPorts, which you can find out about [here](http://git-scm.com/book/en/Getting-Started-Installing-Git#Installing-on-Mac), or you can use the [Git OSX Installer](http://code.google.com/p/git-osx-installer).
<br><br>
To avoid a common issue later, we need to set up a couple settings. We need to tell Git our username and e-mail address, so that the code we commit later will be properly attributed to whomever submitted it.

**Sets the default name for git to use when you commit**  
`git config --global user.name "Your Name Here"`

**Sets the default email for git to use when you commit**  
`git config --global user.email "your_email@example.com"`

# Forking from Evennia

The first step after you've set up git on the machine you'll be coding from is to fork from the main Evennia repository.  At the top of [this page](), click the "Fork" button, as it appears below.  
![](https://github-images.s3.amazonaws.com/help/bootcamp/Bootcamp-Fork.png)
  
A fork will be a clone of the main repository that you can make your own commits and changes to, and from this fork you will be able to submit pull requests to the main repository for merging.

