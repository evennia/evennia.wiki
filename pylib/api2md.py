"""
Parse a module and output correct Markdown autodocs for github wiki

The section management used for markdown as as follows:

----------

Doc string

## Global classes or functions

### Methods on classes

#### Args,Kwargs,Notes etc in docstring

----------
"""

import os
import re
import importlib
import inspect
from inspect import getdoc, getargspec, getsourcefile, getsourcelines, getmembers

_RE_BLOCKSTART = re.compile(r"(Args:|Arguments:|Kwargs:|Keyword Arguments:|Returns:|Notes:|Examples:)", re.IGNORECASE)
_RE_ARGSTART = re.compile(r"(\w*?)\s*?\((.*?)\):(.*)", re.IGNORECASE)

#
# String templates
#

_FUNC = \
"""
{section} {header}

```python
{funcname}({args}{kwargs}{vargs}{vkwargs})
```

({path})

{doc}
"""

_CLASS = \
"""
{section} {header}

({path})

{doc}

{init}

{handlers}

{methods}

"""

_MODULE = \
"""
{section} {header}

({path})

{doc}

{tree}

{classes}

"""

#
# Functions
#

def tofile(path, outpath="."):
    """
    Import a module path and create an api doc from it

    Args:
        path (str): Python path to module.
    """
    mod = importlib.import_module(path)
    modname = mod.__name__
    mdfile = "API-%s.md" % modname.replace(".","_")

    with open(os.path.join(outpath, mdfile), "w") as f:
        f.write(module2md(mod, mdfile, depth=1))
    print "wrote %s." % mdfile

def getsourcepath(obj):
    """
    Create a path string with line info for
    using in a markdown link
    """
    path = getsourcefile(obj)
    pre, post = path.rsplit("evennia/", 1)
    lineno = getsourcelines(obj)[1]
    return "evennia/" + post + "#L%s" % lineno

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

    Args/Arguments
    Kwargs/Keyword arguments
    Returns
    Raises
    Notes
    Examples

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
            out.append("%s %s" % (section, line))
        elif indent > blockindent:
            if _RE_ARGSTART.match(line):
                # start of new argument
                out.append(" "*blockindent + " - " + _RE_ARGSTART.sub(r"**\1** (\2): \3", line))
                argindent = indent
            elif indent > argindent:
                out.append(" "*(blockindent + 2) + line)
            else:
                out.append(line)
        else:
            # free text
            out.append(line)

    return "\n".join(out)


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
    path = "[%s](https://github.com/evennia/evennia/blob/master/%s)" % (path, path)
    doc = doc2md(func, depth+1)
    args, kwargs = [], []
    spec = getargspec(func)
    vargsname, kwargsname = spec.varargs, spec.keywords
    vargs, defaults = list(makeiter(spec.args)), list(makeiter(spec.defaults))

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
                default = "%s" % default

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
        if args or kwargs or vargs:
            kwargsname = ", " + kwargsname

    # build the signature
    string = _FUNC.format(section=section,
                          header=header,
                          funcname=funcname,
                          args= args or "",
                          kwargs= kwargs or "",
                          vargs= vargsname or "",
                          vkwargs= kwargsname or "",
                          path=path,
                          doc=doc)
    return string


def class2md(cls, depth=2):
    """
    Take a class and create markdown text to document it, its
    methods and variables.

    """

    section = "#" * depth
    subsection = "#" * (depth + 1)
    clsname = cls.__name__
    modname = cls.__module__
    header = clsname
    path = getsourcepath(cls)
    path = "[%s](https://github.com/evennia/evennia/blob/master/%s)" % (path, path)
    doc = doc2md(cls)
    init = func2md(cls.__init__)
    handlers = []
    for name, obj in getmembers(cls, inspect.ismethoddescriptor):
        if not name.startswith("_") and hasattr(obj, "__module__") and obj.__module__ == modname:
            handlers.append("\n%s Handler: `%s.%s`" % (subsection, clsname, name))
    methods = []
    for name, obj in getmembers(cls, inspect.ismethod):
        if not name.startswith("_") and hasattr(obj, "__module__") and obj.__module__ == modname and name not in handlers:
            methods.append(func2md(obj, clsname=clsname, depth=depth+1))

    string = _CLASS.format(section=section,
                          header=header,
                          path=path,
                          doc=doc,
                          init=init,
                          handlers="".join(handlers),
                          methods="".join(methods))
    return string


def module2md(module, filename, depth=1):
    """
    Take an imported module object and create a Markdown page
    from it.

    """
    section = "#" * depth
    modname = module.__name__
    header = modname
    path = getsourcepath(module)
    path = "[%s](https://github.com/evennia/evennia/blob/master/%s)" % (path, path)
    doc = doc2md(module)
    filename = filename.rsplit(".md", 1)[0]
    tree = []
    classes = []
    for name, obj in getmembers(module, inspect.isclass):
        if not name.startswith("_") and hasattr(obj, "__module__") and obj.__module__ == modname:
            tree.append("\n - [%s](%s#%s)" % (name, filename, name))
            classes.append(class2md(obj))

    string = _MODULE.format(section=section,
                            header=header,
                            path=path,
                            doc=doc,
                            tree="".join(tree),
                            classes="".join(classes))
    return string


