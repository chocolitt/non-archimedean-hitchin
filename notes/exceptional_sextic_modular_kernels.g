# Run with GAP 4.14: gap -q -b exceptional_sextic_modular_kernels.g
# Akyol--Degtyarev, Geography of irreducible plane sextics, (2.2)--(2.3).

BraidRelator := function(a, b, n)
    local k;
    k := QuoInt(n, 2);
    if IsEvenInt(n) then
        return (a*b)^k / (b*a)^k;
    fi;
    return ((a*b)^k*a) / ((b*a)^k*b);
end;;

LiftedGenerators := function(a, b)
    return [a/b, a*(a/b)/a];
end;;

CheckKernel := function(label, F, rels, images)
    local generators, a, b, basis, identity, relation, value, table,
          permutations, action, quotientRelators, kernel;
    generators := GeneratorsOfGroup(F);
    a := generators[1];
    b := generators[2];
    basis := LiftedGenerators(a, b);
    identity := IdentityMat(2);
    for relation in rels do
        value := MappedWord(relation, generators, images);
        if value <> identity and value <> -identity then
            Error("A relator fails in PSL(2,Z)");
        fi;
    od;
    table := CosetTableFromGensAndRels(generators, rels, basis
                                      : max := 400000, silent := true);
    if table = fail or Length(table[1]) <> 1536 then
        Error("The index-1536 coset enumeration did not complete");
    fi;
    permutations := List([1..Length(generators)], i -> PermList(table[2*i-1]));
    action := Group(permutations);
    quotientRelators := [BraidRelator(a, b, 3), (a*b)^3];
    if Length(generators) = 3 then
        Add(quotientRelators, generators[3]/a);
    fi;
    kernel := NormalClosure(action, Subgroup(action,
        List(quotientRelators, w -> MappedWord(w, generators, permutations))));
    if Size(kernel) <> 256 or IdGroup(kernel) <> [256,55682] then
        Error("Kernel identification failed");
    fi;
    Print(label, ": index ", Length(table[1]), ", kernel ", IdGroup(kernel),
          ", center ", Size(Center(kernel)),
          ", derived subgroup ", Size(DerivedSubgroup(kernel)), "\n");
end;;

upper := [[1,1],[0,1]];;
lower := [[1,0],[-1,1]];;
F := FreeGroup("a","b");; a := F.1;; b := F.2;;
modularRels := [BraidRelator(a,b,3), (a*b)^3];;
baseTable := CosetTableFromGensAndRels([a,b], modularRels, LiftedGenerators(a,b));;
if Length(baseTable[1]) <> 6 then Error("The modular subgroup index is wrong"); fi;

d := a*b;; halfTwist := a*b*a;; auxiliary := a*b^2;;
rels := [halfTwist^3/(b*a*b), BraidRelator(b,d*a/d,5),
         BraidRelator(a,b*a/b,6), BraidRelator(b,auxiliary*a/auxiliary,3)];;
CheckKernel("L(5,6,3)", F, rels, [upper,lower]);

F := FreeGroup("a","b","c");; a := F.1;; b := F.2;; c := F.3;;
rels := [(a*b*c)^4/(a*b)^3];;
left := a;; right := b;;
for lengthOfBraid in [6,5,3,3,5,6] do
    Add(rels, BraidRelator(right,c,lengthOfBraid));
    nextLeft := left*right/left;
    right := left;
    left := nextLeft;
od;
CheckKernel("G(6,5,3,3,5,6)", F, rels, [upper,lower,upper]);
QUIT;
