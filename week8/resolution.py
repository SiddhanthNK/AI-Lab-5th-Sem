kb = [
    "Human(x) => Mortal(x)",
    "Man(x) => Human(x)",
    "Man(Socrates)"
]

query = "Mortal(Socrates)"

clauses = [
    ["~Human(x)", "Mortal(x)"],
    ["~Man(x)", "Human(x)"],
    ["Man(Socrates)"],
    ["~Mortal(Socrates)"]
]

def resolve(c1, c2):
    for a in c1:
        for b in c2:
            if a == "~" + b or b == "~" + a:
                new = [x for x in c1 if x != a] + [x for x in c2 if x != b]
                return new
    return None

def prove(clauses):
    while True:
        new_clauses = []
        for i in range(len(clauses)):
            for j in range(i + 1, len(clauses)):
                res = resolve(clauses[i], clauses[j])
                if res is not None:
                    if len(res) == 0:
                        return True
                    if res not in clauses and res not in new_clauses:
                        new_clauses.append(res)
        if not new_clauses:
            return False
        clauses.extend(new_clauses)

if prove(clauses):
    print("Query is proved using Resolution")
else:
    print("Query cannot be proved")