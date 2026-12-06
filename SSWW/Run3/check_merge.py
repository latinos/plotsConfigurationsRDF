import sys, collections, ROOT
ROOT.gROOT.SetBatch(True)

f = ROOT.TFile.Open(sys.argv[1])
if not f or f.IsZombie():
    sys.exit("cannot open " + sys.argv[1])

def leaves(d, path=""):
    """Yield (path, dir) for every directory that has no subdirectory."""
    subdirs = [k for k in d.GetListOfKeys() if k.GetClassName().startswith("TDirectory")]
    if not subdirs and path:
        yield path.rstrip("/"), d
    for k in subdirs:
        yield from leaves(k.ReadObj(), path + k.GetName() + "/")

rows = {}
for path, d in leaves(f):
    names = {k.GetName() for k in d.GetListOfKeys() if k.GetName().startswith("histo_")}
    # nominal = no Up/Down variation suffix
    rows[path] = {n for n in names if not n.endswith(("Up", "Down"))}

print(f"{len(rows)} cut/variable folders in {sys.argv[1]}")
if not rows:
    sys.exit("-> the file has no folders at all: this is not a usable merge output")

union = set().union(*rows.values())
groups = collections.defaultdict(list)
for path, nominal in rows.items():
    groups[frozenset(union - nominal)].append(path)

for missing, paths in sorted(groups.items(), key=lambda x: -len(x[1])):
    if not missing:
        print(f"\n{len(paths)} folders complete ({len(union)} nominal histograms each)")
    else:
        label = "EMPTY" if len(missing) == len(union) else "missing " + ", ".join(sorted(missing))
        print(f"\n{len(paths)} folders {label}:")
        for p in sorted(paths)[:5]:
            print("   ", p)
        if len(paths) > 5:
            print(f"    ... and {len(paths) - 5} more")