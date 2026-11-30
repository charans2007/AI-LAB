
from itertools import count

# FOL Resolution Algorithm
# True = Negated, False = Positive

print("Name: Charan S")
print("USN: 1WN24CS070")
print("FIRST ORDER LOGIC - RESOLUTION")

# Knowledge Base in CNF
KB = [

    # John likes all foods
    [(True, "Food", ("?x",)),
     (False, "Likes", ("John", "?x"))],

    # Apple and vegetables are food
    [(False, "Food", ("Apple",))],
    [(False, "Food", ("Vegetables",))],

    # Eats(x,y) and NotKilled(x) -> Food(y)
    [(True, "Eats", ("?x", "?y")),
     (True, "NotKilled", ("?x",)),
     (False, "Food", ("?y",))],

    # Anil eats peanuts and is alive
    [(False, "Eats", ("Anil", "Peanuts"))],
    [(False, "Alive", ("Anil",))],

    # Harry eats everything Anil eats
    [(True, "Eats", ("Anil", "?x")),
     (False, "Eats", ("Harry", "?x"))],

    # Alive -> NotKilled
    [(True, "Alive", ("?x",)),
     (False, "NotKilled", ("?x",))],

    # NotKilled -> Alive
    [(True, "NotKilled", ("?x",)),
     (False, "Alive", ("?x",))]
]

# Negated query: John does not like peanuts
QUERY = [(True, "Likes", ("John", "Peanuts"))]

counter = count()

# Apply substitution
def apply(x, sub):
    while x in sub:
        x = sub[x]
    return x


# Unification
def unify(a, b, sub):
    a = apply(a, sub)
    b = apply(b, sub)

    if a == b:
        return sub

    if a.startswith("?"):
        sub[a] = b
        return sub

    if b.startswith("?"):
        sub[b] = a
        return sub

    return None


# Standardize variables apart
def standardize(clause):
    name = str(next(counter))
    sub = {}

    for neg, pred, args in clause:
        for arg in args:
            if arg.startswith("?"):
                sub[arg] = "?" + name + arg[1:]

    return [
        (neg, pred, tuple(sub.get(a, a) for a in args))
        for neg, pred, args in clause
    ]


# Apply substitution to a clause
def substitute(clause, sub):
    return [
        (neg, pred, tuple(apply(a, sub) for a in args))
        for neg, pred, args in clause
    ]


# Resolution operation
def resolve(c1, c2):
    c1 = standardize(c1)
    c2 = standardize(c2)

    for i, l1 in enumerate(c1):
        for j, l2 in enumerate(c2):

            n1, p1, a1 = l1
            n2, p2, a2 = l2

            # Check complementary literals
            if n1 != n2 and p1 == p2 and len(a1) == len(a2):

                sub = {}

                for a, b in zip(a1, a2):
                    sub = unify(a, b, sub)

                    if sub is None:
                        break

                if sub is not None:

                    result = substitute(
                        c1[:i] + c1[i+1:] +
                        c2[:j] + c2[j+1:],
                        sub
                    )

                    # Remove duplicate literals
                    result = list(dict.fromkeys(result))

                    yield result


# Generate canonical clause key
def key(clause):
    sub = {}
    result = []

    for neg, pred, args in clause:
        new_args = []

        for a in args:
            if a.startswith("?"):
                if a not in sub:
                    sub[a] = "?V" + str(len(sub))
                a = sub[a]

            new_args.append(a)

        result.append((neg, pred, tuple(new_args)))

    return tuple(sorted(result))


# Resolution using set of support
def resolution(KB, QUERY):

    all_clauses = list(KB)
    support = [QUERY]

    known = {key(c) for c in KB}
    known.add(key(QUERY))

    all_clauses.append(QUERY)

    processed = set()

    while support:

        current = support.pop(0)

        for other in list(all_clauses):

            if key(current) == key(other):
                continue

            pair = tuple(sorted((key(current), key(other))))

            if pair in processed:
                continue

            processed.add(pair)

            for result in resolve(current, other):

                # Empty clause means contradiction
                if not result:
                    print("\nEmpty clause obtained!")
                    print("Query proved successfully!")
                    print("John likes Peanuts: TRUE")
                    print("\nName: Charan S")
                    print("USN: 1WN24CS070")
                    return True

                k = key(result)

                if k not in known:
                    known.add(k)
                    all_clauses.append(result)
                    support.append(result)

    print("\nProof failed")
    return False


# Execute resolution
resolution(KB, QUERY)
