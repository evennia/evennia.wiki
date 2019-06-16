"""
Builds a wiki index by manually parsing all wiki files.

Run this when new pages have been added.
"""
import glob


def create_index(outfile):
    index = []
    for filename in glob.glob("../*.md"):
        with open(filename) as f:
            # read wiki comment
            fname = filename.split("/",1)[-1]
            if not fname.startswith("_"):
                fname = fname.rsplit(".", 1)[0]
                name = fname.capitalize().replace("-", " ")
                first_line = f.readline()
                if first_line.strip().startswith("[]"):
                    print(first_line)
                    description = first_line.lstrip("[]").strip().lstrip("(")[:-1]
                else:
                    if filename == outfile:
                        description = "This very index."
                    else:
                        description = "A page about %s." % name
                index.append((name, fname, description))
            f.close()

    # output

    string = """

*This wiki index is automatically generated. Do not modify, your changes will be lost.*

## A-Z

There are %s entries in the wiki.
""" % len(index)
    for name, filename, description in sorted(index, key=lambda p:p[0]):
        template = "- [%s](%s) - %s"
        #print(template % (name, filename, description))
        string += "\n" + template % (name, filename, description)

    with open(outfile, "w") as f:
        f.write(string)
    print("... wrote to %s." % outfile)


def add_toc():
    """
    Adds a toc to wiki pages. This toc is a nested
    list. It marks itself with

    [](toc)
       ...
    [](/toc)

    to allow the system to remove the old toc when
    updating a page.
    """
    pass


if __name__ == "__main__":
    create_index("../Wiki-Index.md")
