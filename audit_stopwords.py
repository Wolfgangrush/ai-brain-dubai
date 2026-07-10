import ast


def extract_set(path, var):
    with open(path) as f:
        tree = ast.parse(f.read())
    for node in ast.walk(tree):
        if isinstance(node, ast.Assign):
            for tgt in node.targets:
                if isinstance(tgt, ast.Name) and tgt.id == var:
                    return {elt.value for elt in node.value.elts}
    return None


ed = extract_set(
    "/Users/rushikeshmahajan/Desktop/AIO/lawtech-resources/ai-brain-dubai/ailawfirm_dubai/entity_detector.py",
    "STOPWORDS",
)
dl = extract_set(
    "/Users/rushikeshmahajan/Desktop/AIO/lawtech-resources/ai-brain-dubai/ailawfirm_dubai/dialect.py",
    "_STOP_WORDS",
)

print("entity_detector STOPWORDS size:", len(ed))
print("dialect _STOP_WORDS size:", len(dl))
print("intersection size:", len(ed & dl))
print("only in entity_detector:", sorted(ed - dl))
print("only in dialect:", sorted(dl - ed))
print("union size:", len(ed | dl))
print("contains like:", "like" in (ed | dl))
print("sorted union:")
for w in sorted(ed | dl):
    print(repr(w))