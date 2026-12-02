# First Order Logic Resolution
# Example: All humans are mortal. Socrates is human.
# Prove: Socrates is mortal.

import re
from itertools import combinations

def parse_literal(text):
    text = text.strip()
    negated = text.startswith("~")
    if negated:
        text = text[1:]
    match = re.fullmatch(r"([A-Za-z][A-Za-z0-9_]*)\((.*)\)", text)
    if not match:
        raise ValueError("Invalid literal: " + text)
    predicate, raw_args = match.groups()
    args = tuple(x.strip() for x in raw_args.split(",") if x.strip())
    return (negated, predicate, args)

def format_literal(lit):
    neg, pred, args = lit
    return ("~" if neg else "") + pred + "(" + ",".join(args) + ")"

def is_variable(term):
    return term and term[0].islower()

def apply_substitution(term, subst):
    while term in subst and subst[term] != term:
        term = subst[term]
    return term

def unify_terms(a, b, subst):
    a = apply_substitution(a, subst)
    b = apply_substitution(b, subst)
    if a == b:
        return subst
    if is_variable(a):
        subst[a] = b
        return subst
    if is_variable(b):
        subst[b] = a
        return subst
    return None

def unify_literals(a, b):
    if a[1] != b[1] or len(a[2]) != len(b[2]):
        return None
    subst = {}
    for x, y in zip(a[2], b[2]):
        subst = unify_terms(x, y, subst)
        if subst is None:
            return None
    return subst

def apply_to_literal(lit, subst):
    neg, pred, args = lit
    return (neg, pred, tuple(apply_substitution(x, subst) for x in args))

def standardize(clause, suffix):
    mapping = {}
    result = []
    for lit in clause:
        args = []
        for arg in lit[2]:
            if is_variable(arg):
                mapping.setdefault(arg, arg + suffix)
                args.append(mapping[arg])
            else:
                args.append(arg)
        result.append((lit[0], lit[1], tuple(args)))
    return result

def canonical_clause(clause):
    # Canonicalize variable names so equivalent clauses are recognized.
    mapping = {}
    next_id = 0
    normalized = []
    for neg, pred, args in clause:
        new_args = []
        for arg in args:
            if is_variable(arg):
                if arg not in mapping:
                    mapping[arg] = "v" + str(next_id)
                    next_id += 1
                new_args.append(mapping[arg])
            else:
                new_args.append(arg)
        normalized.append((neg, pred, tuple(new_args)))
    return tuple(sorted(normalized))

def resolve(c1, c2, suffix):
    c1 = standardize(c1, "a" + str(suffix))
    c2 = standardize(c2, "b" + str(suffix))
    resolvents = []
    for i, l1 in enumerate(c1):
        for j, l2 in enumerate(c2):
            if l1[0] == l2[0]:
                continue
            subst = unify_literals(l1, l2)
            if subst is None:
                continue
            remaining = [x for k, x in enumerate(c1) if k != i]
            remaining += [x for k, x in enumerate(c2) if k != j]
            resolvent = [apply_to_literal(x, subst) for x in remaining]
            # Remove duplicate literals.
            unique = []
            for lit in resolvent:
                if lit not in unique:
                    unique.append(lit)
            # Ignore tautologies containing L and ~L.
            literal_set = set(unique)
            tautology = any((not n, p, a) in literal_set for n, p, a in unique)
            if not tautology:
                resolvents.append(unique)
    return resolvents

def resolution(clauses):
    known = {canonical_clause(c) for c in clauses}
    processed_pairs = set()
    step = 1

    while True:
        current = list(clauses)
        added = []

        for i, j in combinations(range(len(current)), 2):
            key = (i, j)
            if key in processed_pairs:
                continue
            processed_pairs.add(key)

            for result in resolve(current[i], current[j], step):
                print("Resolvent:", [format_literal(x) for x in result])
                if not result:
                    print("Empty clause obtained!")
                    return True
                signature = canonical_clause(result)
                if signature not in known:
                    known.add(signature)
                    added.append(result)
            step += 1

        if not added:
            return False
        clauses.extend(added)

# CNF clauses:
# 1. All humans are mortal: ~Human(x) OR Mortal(x)
# 2. Socrates is human: Human(Socrates)
# 3. Negated query: ~Mortal(Socrates)
clauses = [
    [parse_literal("~Human(x)"), parse_literal("Mortal(x)")],
    [parse_literal("Human(Socrates)")],
    [parse_literal("~Mortal(Socrates)")]
]

print("Initial clauses:")
for clause in clauses:
    print([format_literal(x) for x in clause])

print("\nResolution:")
if resolution(clauses):
    print("Query proved: Socrates is mortal.")
else:
    print("Query could not be proved.")
