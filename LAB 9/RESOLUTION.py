Python 3.13.9 (tags/v3.13.9:8183fa5, Oct 14 2025, 14:09:13) [MSC v.1944 64 bit (AMD64)] on win32
Enter "help" below or click "Help" above for more information.

# ==================================================
# BMS COLLEGE OF ENGINEERING
# Artificial Intelligence Lab - Week 9
# Experiment: First Order Logic using Resolution
# Name: Charan S.
# USN: 1WN24CS070
# ==================================================

print("================================================")
print("          BMS COLLEGE OF ENGINEERING")
print("          ARTIFICIAL INTELLIGENCE LAB")
print("================================================")
print("Name : Charan S.")
print("USN  : 1WN24CS070")
print("Experiment: First Order Logic using Resolution")
print("================================================\n")


# 1. KNOWLEDGE BASE (CNF CLAUSES)

# Literal format:
# (True/False, Predicate, Arguments)
# True = Positive literal
# False = Negative literal

KB = [
    [(False, "Food", ("x",)),
     (True, "Likes", ("John", "x"))],

    [(True, "Food", ("Apple",))],

    [(True, "Food", ("Vegetables",))],

    [(False, "Eats", ("y", "z")),
     (True, "Killed", ("y",)),
     (True, "Food", ("z",))],

    [(True, "Eats", ("Anil", "Peanuts"))],

    [(True, "Alive", ("Anil",))],

    [(False, "Eats", ("Anil", "w")),
     (True, "Eats", ("Harry", "w"))],

    [(False, "Alive", ("g",)),
     (False, "Killed", ("g",))],

    [(True, "Killed", ("k",)),
     (True, "Alive", ("k",))]
]


# 2. NEGATED QUERY

query = [
    (False, "Likes", ("John", "Peanuts"))
]


# 3. UNIFICATION

def is_variable(x):
    return x[0].islower()


def substitute(term, subst):
    while is_variable(term) and term in subst:
        term = subst[term]
    return term


def unify(x, y, subst):
    x = substitute(x, subst)
    y = substitute(y, subst)

    if x == y:
        return True

    if is_variable(x):
        subst[x] = y
        return True

    if is_variable(y):
        subst[y] = x
        return True

    return False


# 4. APPLY SUBSTITUTION

def apply_substitution(literal, subst):
    sign, predicate, args = literal

    new_args = tuple(
        substitute(arg, subst) for arg in args
    )

    return (sign, predicate, new_args)


# 5. RESOLUTION

def resolve(c1, c2):

    for i, l1 in enumerate(c1):
        for j, l2 in enumerate(c2):

            if (l1[0] != l2[0] and
                l1[1] == l2[1] and
                len(l1[2]) == len(l2[2])):

                subst = {}
                success = True

                for a, b in zip(l1[2], l2[2]):
                    if not unify(a, b, subst):
                        success = False
                        break

                if success:

                    remaining = (
                        c1[:i] + c1[i+1:] +
                        c2[:j] + c2[j+1:]
                    )

                    result = [
                        apply_substitution(lit, subst)
                        for lit in remaining
                    ]

                    return result, subst

    return None, None


# 6. DISPLAY CLAUSES

def display_clause(clause):

    if not clause:
        return "{}"

    result = []

    for sign, predicate, args in clause:

        text = predicate + "(" + ", ".join(args) + ")"

        if not sign:
            text = "NOT " + text

        result.append(text)

    return " OR ".join(result)


# 7. PROVE QUERY USING RESOLUTION

print("KNOWLEDGE BASE:")
print("----------------")

for i, clause in enumerate(KB, 1):
    print("C" + str(i) + ":", display_clause(clause))

print("\nNEGATED QUERY:")
print(display_clause(query))


# STEP 1

print("\nSTEP 1:")
r1, s1 = resolve(query, KB[0])

print("Resolving negated query with C1")
print("Substitution:", s1)
print("Result:", display_clause(r1))


# STEP 2

print("\nSTEP 2:")
r2, s2 = resolve(KB[3], KB[4])

print("Resolving C4 with C5")
print("Substitution:", s2)
print("Result:", display_clause(r2))


# STEP 3

print("\nSTEP 3:")
r3, s3 = resolve(r1, r2)

... print("Resolving Step 1 with Step 2")
... print("Substitution:", s3)
... print("Result:", display_clause(r3))
... 
... 
... # STEP 4
... 
... print("\nSTEP 4:")
... r4, s4 = resolve(KB[7], r3)
... 
... print("Resolving C8 with Step 3")
... print("Substitution:", s4)
... print("Result:", display_clause(r4))
... 
... 
... # STEP 5
... 
... print("\nSTEP 5:")
... r5, s5 = resolve(r4, KB[5])
... 
... print("Resolving Step 4 with C6")
... print("Substitution:", s5)
... print("Result:", display_clause(r5))
... 
... 
... # 8. FINAL RESULT
... 
... print("\n================================================")
... 
... if r5 == []:
...     print("Empty clause obtained: {}")
...     print("QUERY PROVED SUCCESSFULLY!")
...     print("John likes Peanuts.")
... else:
...     print("Query could not be proved.")
... 
... print("================================================")
... print("Name: Charan S. | USN: 1WN24CS070")
... print("================================================")
