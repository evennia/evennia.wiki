"""
Parse a module and output correct Markdown autodocs for github wiki

To use, import this module from an evennia-aware shell.
With ipython:

cd <initialized game folder>
evennia shell
cd <evennia.wiki>/pylib
import api2md
api2md.api2md()

The updated *.md files will appear in <evennia.wiki>/api/.

"""

import os
import re
import sys
import textwrap
import inspect
from inspect import (getdoc, getargspec, getsourcefile,
                     getsourcelines, getmembers, getclasstree)

from os.path import sep, abspath, dirname, join as pathjoin

# evennia setup --------

OUT_DIR = pathjoin(dirname(dirname(abspath(__file__))), "api")
EV_ROOT = pathjoin(dirname(dirname(dirname(abspath(__file__)))), "evennia")
GAME_DIR = pathjoin(dirname(dirname(dirname(abspath(__file__)))), "mygame")

print("Evennia root: {}, Game dir: {}".format(EV_ROOT, GAME_DIR))

sys.path.insert(1, EV_ROOT)
sys.path.insert(1, GAME_DIR)
os.chdir(GAME_DIR)

os.environ["DJANGO_SETTINGS_MODULE"] = "server.conf.settings"

import django  # noqa
django.setup()


import evennia  # noqa
evennia._init()

# ----- end evennia setup

_RE_BLOCKSTART = re.compile(r"(Args:|Arg:|Kwargs:|Returns:|Yields:"
                            r"|Kwargs:|Raises:|Notes:|Note:|Examples:|Example:)", re.IGNORECASE)
_RE_ARGSTART = re.compile(r"(\w*?)\s*?\((.*?)\):(.*)", re.IGNORECASE)
_RE_EXCSTART = re.compile(r"(\w*?):(.*)", re.IGNORECASE)

#
# String templates
#

_FUNC = \
"""{section} {header}
[{path}]

```python
{funcdef}
```

{doc}

"""

_CLASS = \
"""-------------------

{section} {header}
[{path}]

{doc}

{variables}

{init}

{handlers}

{methods}

"""

_MODULE = \
"""
**Source:** {path} | {up}

-------------------

{doc}

-------------------

**Module global variables**

{variables}

-------------------

**Module functions**

{functree}

-------------------

 **Module classes** (classes defined in this module are _**bold**_)

{clstree}

-------------------

{functions}

{classes}

"""

_PACKAGE = \
"""
**Source:** {path} | {up}

-------------------

{doc}

-----------------

**Modules**

{tree}

"""


_FLAT_API = """
### Search functions

- [evennia.search_account](evennia.accounts.manager#accountdbmanagersearch_account)
- [evennia.search_object](evennia.objects.manager#objectdbmanagersearch_object)
- [evennia.search_object_by_tag](evennia.utils.search#search_object_by_tag)
- [evennia.search_script](evennia.scripts.manager#scriptdbmanagersearch_script)
- [evennia.search_channel](evennia.comms.managers#channeldbmanagersearch_channel)
- [evennia.search_message](evennia.comms.managers#msgmanagersearch_message)
- [evennia.search_help](evennia.help.manager#helpentrymanagersearch_help)

### Create functions

- [evennia.create_account](evennia.utils.create#create_account)
- [evennia.create_object](evennia.utils.create#create_object)
- [evennia.create_script](evennia.utils.create#create_script)
- [evennia.create_channel](evennia.utils.create#create_channel)
- [evennia.create_help_entry](evennia.utils.create#create_help_entry)
- [evennia.create_message](evennia.utils.create#create_message)

### Typeclasses

- [evennia.Defaultaccount](evennia.accounts.accounts#defaultaccount) - *account account class ([docs](accounts))*
- [evennia.DefaultGuest](evennia.accounts.accounts#defaultguest) - *guest account class*
- [evennia.DefaultObject](evennia.objects.objects#defaultobject) - *base class for all objects ([docs](Objects))*
- [evennia.DefaultCharacter](evennia.objects.objects#defaultcharacter) - *base class for in-game characters ([docs](Objects#character))*
- [evennia.DefaultRoom](evennia.objects.objects#defaultroom) - *base class for rooms ([docs](Objects#room))*
- [evennia.DefaultExit](evennia.objects.objects#defaultexit) - *base class for exits ([docs](Objects#exit))*
- [evennia.DefaultScript](evennia.scripts.scripts#defaultscript) - *base class for OOC-objects/timers ([docs](Scripts))*
- [evennia.DefaultChannel](evennia.comms.comms#defaultchannel) - *base class for in-game channels ([docs](Channels))*

### Commands

- [evennia.Command](evennia.commands.command#command) - *base [Command](Commands) class. See also `evennia.default_cmds.MuxCommand`*
- [evennia.CmdSet](evennia.commands.cmdset#cmdset) - *base [Cmdset](CmdSet) class*
- [evennia.default_cmds](Default-Command-Help) - *access all default command classes as properties*
- [evennia.syscmdkeys](Commands#system-commands) - *access system command keys as properties*
- [evennia.settings](https://github.com/evennia/evennia/blob/master/evennia/settings_default.py) - *all settings (read only, modify by adding to `mygame/server/settings.py`)*

### Utilities

- [evennia.utils.utils](evennia.utils.utils) - *mixed useful utilities*
- [evennia.gametime](evennia.utils.gametime) - *server run- and game time ([docs](Coding-Utils#gametime))*
- [evennia.logger](evennia.utils.logger) - *logging tools*
- [evennia.ansi](evennia.utils.ansi) - *ansi coloring tools*
- [evennia.spawn](evennia.prototypes.spawner#spawn) - *spawn/prototype system ([docs](Spawner))*
- [evennia.lockfuncs](evennia.locks.lockfuncs) - *default lock functions for access control ([docs](Locks))*
- [evennia.EvMenu](evennia.utils.evmenu#evmenu) - *menu system ([docs](EvMenu))*
- [evennia.EvTable](evennia.utils.evtable#evtable) - *text table creater*
- [evennia.EvForm](evennia.utils.evform#evform) - *text form creator*
- [evennia.EvEditor](evennia.utils.eveditor#eveditor) - *in game text line editor ([docs](EvEditor))*

### Global singleton handlers

- [evennia.TICKER_HANDLER](evennia.scripts.tickerhandler) - *allow objects subscribe to tickers ([docs](TickerHandler))*
- [evennia.MONITOR_HANDLER](evennia.scripts.monitorhandler) - *monitor changes ([docs](MonitorHandler))*
- [evennia.CHANNEL_HANDLER](evennia.comms.channelhandler) - *maintains channels*
- [evennia.SESSION_HANDLER](evennia.server.serverhandler) - *manages all sessionsmain session handler*

### Database core models (for more advanced lookups)

- [evennia.ObjectDB](evennia.objects.models#objectdb)
- [evennia.accountDB](evennia.accounts.models#accountdb)
- [evennia.ScriptDB](evennia.scripts.models#scriptdb)
- [evennia.ChannelDB](evennia.channels.models#channeldb)
- [evennia.Msg](evennia.comms.models#msg)
- evennia.managers - *contains shortcuts to all database managers*

### Contributions

- [evennia.contrib](https://github.com/evennia/evennia/blob/master/evennia/contrib/) - *game-specific contributions and plugins* ([docs](https://github.com/evennia/evennia/blob/master/evennia/contrib/README.md))
"""

_API_FRONTPAGE = \
"""# Evennia Library API

*These pages are automatically generated
from sources. Manual changes will be lost.*

## The 'flat' API

The [flat API](Evennia-API) is a set of shortcuts accessible directly from the `evennia`
top-level import. They allow easy access to the most commonly used parts of Evennia in one
flat structure. For a lot more help on usage, see the
[Developer central](Developer Central) and the [Tutorials](Tutorials).

{flat_api_tree}

## Full API

This lists *everything* in the Evennia library, ordered by its
location in the sources. This is good for advanced users and if you
want to look up a specific thing.

{full_api_tree}

"""

#
# Functions
#

def tomdfile(string, filename, outpath="."):
    """
    Import a module path and create an api doc from it

    Args:
        string (str): string with line breaks to write to file.
        filename (str): filename without the .md
    """
    mdfile = "%s.md" % filename
    with open(os.path.join(outpath, mdfile), "w") as f:
        f.write(string)
    print "wrote %s." % mdfile


def parentlink(modname):
    """
    Find parent path to modname by
    cutting away one level up.
    """
    ndots = modname.count(".")
    if not ndots:
        # we are at the root
        parent = "(at top)"
    else:
        parent, rest = modname.rsplit(".", 1)
        parent = "**[^up](%s)**" % mdfilename(parent)
    return parent


def mdfilename(module):
    """
    Calculate the markdown file name (sans the .md) from the module
    name.

    Args:
        module (module or str): Will extract the module name or use
            it straight off.

    """
    if isinstance(module, basestring):
        modfile = module
    else:
        modfile = module.__name__
    mdfile = modfile
    return mdfile


def modtree(package):
    """
    Create a module tree representation with the
    submodules of the given package
    """
    out = []
    indent = 1
    pname = package.__name__
    track = []

    def _recursive(module, out, track, indent):
        modules = getmembers(module, inspect.ismodule)
        modules = [(mname, mod) for mname, mod in modules if mod.__name__.startswith(pname) and mname not in track]
        for mname, mod in modules:
            track.append(mname)
            _recursive(mod, out, track, indent + 2)
        mname = module.__name__
        out.append(" " * indent + "- [%s](%s)" % (mname, mdfilename(mname)))
    _recursive(package, out, track, indent)

    return textwrap.dedent("\n".join(reversed(out)))


def clstree(module):
    """
    Create a class tree representation based on the classes
    in a module

    Args:
        module (module): module storing classes going into the tree.

    """
    modname = module.__name__
    out = []
    indent = 1

    classes = getmembers(module, inspect.isclass)
    tree = getclasstree([t[1] for t in makeiter(classes)])

    def _recursive(node, out, indent):
        if isinstance(node, list):
            # a nesting
            for nod in node:
                _recursive(nod, out, indent + 2)
        else:
            # a class
            cls = node[0]
            cname = cls.__name__
            cfilename = cls.__module__
            if not cfilename == "__builtin__":
                if "evennia" in cls.__module__:
                    if cls.__module__ == modname:
                        # class is defined in this module
                        link = "- _**[%s](%s#%s)**_"
                    else:
                        # include but don't emphasize
                        link = "- [%s](%s#%s)"
                    link = link % (cls.__name__, mdfilename(cfilename.replace(" ", "-")), cname.lower())
                else:
                    link = "- %s" % cname
                out.append(" " * indent + link)
            else:
                out.append(" " * indent + "- %s (_builtin_)" % cname)
    _recursive(tree, out, indent)

    return textwrap.dedent("\n".join(out))


def getsourcepath(obj):
    """
    Create a path string with line info for
    using in a markdown link
    """
    path = getsourcefile(obj)
    if path:
        if not "evennia" in path:
            # this can happen with e.g.
            # inlinefunc-wrapped functions
            if hasattr(obj, "__module__"):
                path = "%s.%s" % (obj.__module__, obj.__name__)
            else:
                path = obj.__name__
            path = path.replace(".", "/")
        pre, post = path.rsplit("evennia/", 1)
        try:
            lineno = "#L%s" % getsourcelines(obj)[1]
        except IOError:
            # no code found
            lineno = ""
        return "evennia/" + post + lineno


def makeiter(obj):
    """
    Make iterable
    """
    return obj if hasattr(obj, '__iter__') else [obj]


def doc2md(func, depth=4):
    """
    Parse docstring (parsed with getdoc) according to Google-style
    formatting and convert to markdown. We support the following
    Google style syntax:

    Args, Kwargs:
        argname (type): text
        freeform text
    Returns, Yields:
        retname (type): text
        freeform text
    Raises:
        exceptiontype: text
        freeform text
    Notes, Examples:
        freeform text

    """
    section = "#" * depth
    doc = getdoc(func) or ""
    blockindent = 0
    argindent = 1
    out = []

    for line in doc.split("\n"):
        indent = len(line) - len(line.lstrip())
        line = line.lstrip()
        if _RE_BLOCKSTART.match(line):
            # start of a new block
            blockindent = indent
            out.append("\n%s %s" % (section, line))
        elif indent > blockindent:
            if _RE_ARGSTART.match(line):
                # start of new argument
                out.append("\n" + " "*blockindent + " - " + _RE_ARGSTART.sub(r"**\1** (\2): \3", line))
                argindent = indent
            elif _RE_EXCSTART.match(line):
                # start of an exception-type block
                out.append("\n" + " "*blockindent + " - " + _RE_EXCSTART.sub(r"**\1**: \2", line))
                argindent = indent
            elif indent > argindent:
                out.append("\n" + " "*(blockindent + 2) + line)
            else:
                out.append("\n" + line)
        elif line:
            # free text
            out.append("\n > " + line)
        else:
            # append empty lines without markers
            out.append("\n" + line)

    return "".join(out)


def func2md(func, clsname="", depth=3):
    """
    Take a function (or method) and document it.

    Args:
        clsname (str, optional): class name to prepend to funcname.
        depth (int, optional): number of ### to append to function name

    """
    section = "#" * depth
    funcname = func.__name__
    escfuncname = "`%s`" % funcname if funcname.startswith("_") else funcname
    header = "%s%s" % ("%s." % clsname if clsname else "", escfuncname)
    path = getsourcepath(func)
    path = "[src](https://github.com/evennia/evennia/blob/master/%s)" % (path,)
    doc = doc2md(func, depth+1)
    args, kwargs = [], []
    spec = getargspec(func)
    vargsname, kwargsname = spec.varargs, spec.keywords
    vargs = list(makeiter(spec.args)) if spec.args else []
    defaults = list(makeiter(spec.defaults)) if spec.defaults else []

    while vargs:
        if vargs and vargs[0] == "self":
            args.append(vargs.pop(0))
        elif len(vargs) > len(defaults):
            args.append(vargs.pop(0))
        else:
            default = defaults.pop(0)
            if isinstance(default, basestring):
                default = "\"%s\"" % default
            else:
                default = "%s" % str(default)

            kwargs.append((vargs.pop(0), default))

    if args:
        args= ", ".join("%s" % arg for arg in args)
    if kwargs:
        kwargs = ", ".join("%s=%s" % kwarg for kwarg in kwargs)
        if args:
            kwargs = ", " + kwargs
    if vargsname:
        vargsname = "*%s" % vargsname
        if args or kwargs:
            vargsname = ", " + vargsname
    if kwargsname:
        kwargsname = "**%s" % kwargsname
        if args or kwargs or vargsname:
            kwargsname = ", " + kwargsname

    _FUNCDEF = "{funcname}({args}{kwargs}{vargs}{vkwargs})"
    funcdef = _FUNCDEF.format(funcname=funcname,
                    args= args or "",
                    kwargs = kwargs or "",
                    vargs = vargsname or "",
                    vkwargs = kwargsname or "")

    # split the function definition if it is too long
    lmax = 65
    if len(funcdef) > lmax:
        # wrap in the args list
        split = funcdef.split("(", 1)
        # we gradually build the string again
        rest = split[1]
        args = rest.split(", ")

        funcname = "(".join(split[:1]) + "("
        lline = len(funcname)
        parts = []
        for arg in args:
            larg = len(arg)
            if larg > lmax - 5:
                # not much to do if arg is so long
                parts.append(arg)
            elif lline + larg > lmax:
                # the next arg is too long, break the line
                parts.append("\\\n    " + arg)
                lline = 0
            else:
                parts.append(arg)
            lline += len(parts[-1])
        funcdef = funcname + ", ".join(parts)

    # build the signature
    string = _FUNC.format(section=section,
                          header=header,
                          funcdef=funcdef,
                          path=path,
                          doc=doc if doc else "*No documentation found.*")

    return string


def class2md(cls, depth=2):
    """
    Take a class and create markdown text to document it, its
    methods and variables.

    """

    section = "#" * depth
    subsection = "#" * (depth + 2)
    clsname = cls.__name__
    modname = cls.__module__
    header = clsname
    path = getsourcepath(cls)
    path = "[src](https://github.com/evennia/evennia/blob/master/%s)" % (path,)
    doc = doc2md(cls)
    try:
        init = func2md(cls.__init__, clsname=clsname)
    except (ValueError, TypeError):
        # this happens if __init__ is outside the evennia repo
        init = ""
    variables = []
    for name, obj in getmembers(cls, lambda a:not(inspect.isroutine(a) or inspect.ismethod(a))):
        if not name.startswith("_") and type(obj) == property:
            comments = doc2md(obj, depth=depth+3) or inspect.getcomments(obj)
            comments = "\n %s" % comments if comments else ""
            variables.append("\n%s %s.%s%s\n" % (subsection, clsname, name, comments))
    handlers = []
    for name, obj in getmembers(cls, inspect.ismethoddescriptor):
        if not name.startswith("_") and hasattr(obj, "__module__") and obj.__module__ == modname:
            handlers.append("\n%s %s.%s\n *Handler*" % (subsection, clsname, name))
    methods = []
    for name, obj in getmembers(cls, inspect.ismethod):
        if not name.startswith("_") and hasattr(obj, "__module__") and obj.__module__ == modname and name not in handlers:
            methods.append(func2md(obj, clsname=clsname, depth=depth+1))

    string = _CLASS.format(section=section,
                          header=header,
                          path=path,
                          doc=doc if doc else "*No documentation found for this class.*",
                          init=init,
                          variables="".join(variables),
                          handlers="".join(handlers),
                          methods="".join(methods))
    return string


def module2md(module, depth=1):
    """
    Take an imported module object and create a Markdown page
    from it.

    """
    modname = module.__name__
    path = getsourcepath(module)
    path = "[%s](https://github.com/evennia/evennia/blob/master/%s)" % (path, path)
    doc = getdoc(module)
    ctree = clstree(module)
    ftree = []
    found = []

    classes = []
    for name, obj in getmembers(module, inspect.isclass):
        # handle classes
        found.append(name)
        if not name.startswith("_") and hasattr(obj, "__module__") and obj.__module__ == modname:
            classes.append(class2md(obj))
    functions = []
    for name, obj in getmembers(module, inspect.isfunction):
        # handle functions
        found.append(name)
        if not name.startswith("_") and  hasattr(obj, "__module__") and obj.__module__ == modname:
            functions.append(func2md(obj))
            ftree.append("- [%s](%s#%s)" % (name, mdfilename(obj.__module__), name.lower()))
    variables = []
    for name, obj in module.__dict__.items():
    #for name, obj in getmembers(module, inspect.isdatadescriptor):
        if not name.startswith("_") and name not in found:
            if hasattr(obj, "__module__") and obj.__module__ != modname:
                continue
            if hasattr(obj, "__name__") and not obj.__name__.startswith(modname):
                continue
            comments = inspect.getcomments(obj)
            comments = ": %s" % comments if comments else ""
            variables.append("- **%s**%s" % (name, comments))

    string = _MODULE.format(path=path,
                            up=parentlink(modname),
                            doc=doc if doc else "*No documentation found for this module.*",
                            clstree="".join(ctree) if ctree else "*No classes in this module.*",
                            functree="\n".join(ftree) if ftree else "*No functions in this module.*",
                            variables="\n".join(variables) if variables else "*No variables found.*",
                            functions="\n".join(functions) if functions else "*No functions found.*",
                            classes="".join(classes) if classes else "*No classes found*")
    return string

def package2md(package, dirname, depth=1):
    """
    Make a package page and link it to sub pages representing the
    modules in the package. Will create md pages for each submodule.

    Will only retrieve modules ONE level down (nested submodules
    need to be assigned as separate packages)
    """
    pname = package.__name__
    path = getsourcepath(package)
    path = "[%s](https://github.com/evennia/evennia/blob/master/%s)" % (path, path)
    doc = getdoc(package)
    tree = modtree(package)
    string = _PACKAGE.format(path=path,
                             up=parentlink(pname),
                             doc=doc if doc else "*No documentation found for this package.*",
                             tree=tree)
    # write package index page
    tomdfile(string, mdfilename(pname), dirname)
    # write subpackage files
    for mname, module in inspect.getmembers(package, inspect.ismodule):
        mpath = module.__name__
        filename = mdfilename(module)
        if not "evennia" in mpath or not mpath.startswith(pname):
            continue
        tomdfile(module2md(module), filename, dirname)


def api2md():
    """
    This is the call function to trigger the generation of the
    documentation. It is customized to Evennia's layout to create
    a sane top-level overview page of all packages/modules.

    """
    dir_name = OUT_DIR
    print("dir_name: {}".format(dir_name))
    filename = "evennia"

    import evennia
    evennia._init()
    from evennia.web import utils as webutils
    from evennia.server import portal, profiling
    from evennia.contrib import tutorial_examples, tutorial_world, egi_client
    from evennia.utils import evmore, evmenu, evform,text2html

    # create the full api - built from full packages
    full_api_packages = (evennia.objects,
                evennia.accounts,
                evennia.scripts,
                evennia.comms,
                evennia.commands,
                evennia.commands.default,
                evennia.help,
                evennia.locks,
                evennia.utils,
                evennia.utils.idmapper,
                evmore,
                evmenu,
                evform, text2html,
                evennia.server,
                portal,
                profiling,
                evennia.web,
                evennia.web.webclient,
                evennia.web.website,
                webutils,
                evennia.typeclasses,
                evennia.prototypes,
                evennia.contrib,
                tutorial_examples,
                tutorial_world,
                egi_client)

    full_api_tree = []
    for package in full_api_packages:
        print " <Package>: ", package
        package2md(package, dir_name, depth=2)
    # create the tree
    for package in full_api_packages:
        if not package.__name__ in ("evennia.web.webclient", "evennia.utils.idmapper"):
            full_api_tree.append(" - [%s](%s)" % (package.__name__, mdfilename(package)))
            full_api_tree.append(modtree(package))


    # write api top file

    string = _API_FRONTPAGE.format(flat_api_tree=_FLAT_API, full_api_tree="\n".join(full_api_tree))
    tomdfile(string, filename, dir_name)


if __name__ == "__main__":
    api2md()
