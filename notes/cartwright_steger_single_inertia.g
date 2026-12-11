# Run with gap -q notes/cartwright_steger_single_inertia.g.
# Input words from Cartwright--Steger, arXiv:1701.02452, section 3.

OrderByCosets := function(group, meridian)
    local quotient, table;
    quotient := SimplifiedFpGroup(group / [meridian]);
    if Length(GeneratorsOfGroup(quotient)) = 0 then
        return 1;
    fi;
    table := CosetTableFromGensAndRels(FreeGeneratorsOfFpGroup(quotient),
        RelatorsOfFpGroup(quotient), [] : max := 500000, silent := true);
    if table = fail then
        Error("coset enumeration did not complete");
    fi;
    return Length(table[1]);
end;;

F := FreeGroup("u", "v", "b");;
u := F.1;; v := F.2;; b := F.3;;
G := F / [u^3, v^4, b^3, (u*v)^2*(v*u)^(-2),
    Comm(v,b), (b*u*v)^3, (b*u*v*u)^2*v];;
u := G.1;; v := G.2;; b := G.3;; j := (u*v)^2;;
ambient := [v^2, j^6, (b*u^-1)^2, u, j^4, u*j^4, b*u*v];;
ambientOrders := List(ambient, t -> OrderByCosets(G,t));;
Print("Ambient orders: ", ambientOrders, "\n");
if ambientOrders <> [216,55296,12,1,6048,24,1] then
    Error("ambient orders differ");
fi;

a1 := v*u*v^-1*j^4*b*u*v*j^2;;
a2 := v^2*u*b*u*v^-1*u*v^2*j;;
a3 := u^-1*v^2*u*j^9*b*v^-1*u*v^-1*j^8;;
gens := [a1,a2,a3,j^4];;
normalizer := Subgroup(G,gens);;
if Index(G,normalizer) <> 288 then Error("unexpected index"); fi;
# The supplied generators define normalizer, as required by the NC method.
K := Image(IsomorphismFpGroupByGeneratorsNC(normalizer,gens,"a"));;
A := K.1;; B := K.2;; C := K.3;; J := K.4;;
meridians := [
    J, B*A^-2*C^-3*A^-1*J, B^2*A*C*A^-1*J,
    B^2*A*C^3*J, J^-1*A*J^-1, J^-1*(A*B^3)*J*B*A*B^-2*A^-1*J,
    C^3*A^2*C^3*J, J*A^-1*B^-1, B*A^-1*J
];;
normalizerOrders := List(meridians, t -> OrderByCosets(K,t));;
Print("Normalizer orders: ", normalizerOrders, "\n");
if normalizerOrders <> [21,21,21,3,3,3,3,3,3] then
    Error("normalizer orders differ");
fi;
QUIT;
