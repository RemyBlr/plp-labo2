# Craft

## Description

Craft est un langage qui vient du crafting de Minecraft, on défini un inventaire de ressources et des recettes, et on écrit des programmes qui fabriquent des objets.

## Paradigme

Craft est impératif. Les instructions s'exécutent dans l'ordre et modifient des variables et l'inventaire.

Il est aussi procédural avec des fonctions qu'on définit et qu'on appelle.

Il y a aussi une partie orientée règles, une recette décrit comment transformer les ressources, et l'instruction `craft` l'applique.

## Syntaxe

Les identifiants commencent par une lettre et peuvent contenir des lettres, des chiffres et `_`.

Les entiers sont des suites de chiffres et les chaînes s'écrivent entre guillemets droits.

```
program     = { statement | statement } ;
statement = inventory | recipe | function ;

inventory   = "inventory", "[", resource, { ",", resource }, "]", "." ;
resource    = identifier, ":", integer ;

recipe      = "recipe", identifier, "[", materials, "=>", materials, "]", "." ;
materials   = integer, identifier, { "+", integer, identifier } ;
ingredient  = integer, identifier ;

function    = "def", identifier, "[", [ parameters ], "]", "=>", expression, "." ;
parameters  = identifier, { ",", identifier } ;

statement  = let_stmt | assign_stmt | print_stmt | craft_stmt | if_stmt | times_stmt | while_stmt ;
let_stmt     = "let", identifier, "<-", expression, "." ;
assign_stmt  = identifier, "<-", expression, "." ;
print_stmt   = "print", expression, "." ;
craft_stmt   = "craft", identifier, "." ;

if_stmt      = "?", expression, block, [ ":", ( block | if_stmt ) ] ;
times_stmt   = "[", expression, "]", "times", block ;
while_stmt   = "while", expression, block ;

block        = "{", { statement }, "}" ;

expression   = or_expr, [ "?", expression, ":", expression ] ;
or_expr     = and_expr, { "or", and_expr } ;
and_expr    = not_expr, { "and", not_expr } ;
not_expr    = "not", not_expr | comparison ;

comparison   = additive, [ op_comp, additive ] ;
op_comp      = "==" | "!=" | "<" | "<=" | ">" | ">=" ;
additive     = multiplicative, { ( "+" | "-" ), multiplicative } ;
multiplicative = primary, { ( "*" | "/" | "%" ), primary } ;

primary   = integer
          | string
          | "true" | "false"
          | "#", identifier
          | "ready", "(", identifier, ")"
          | identifier, "(", [ arguments ], ")"
          | identifier
          | "(", expression, ")" ;

arguments    = expression, { ",", expression } ;

identifier   = letter, { letter | digit | "_" } ;
integer      = digit, { digit } ;
string       = '"', { character - '"' | "\", ( '"' | "\" | "n" ) }, '"' ;
comment      = "//", { character - newline } ;
```

## Typage

Le typage est dynamique. Il y a trois types: entiers (positif ou nul), booléens et String.

## Modèle d'exécution

Craft est interprété. L'interpréteur sera écrit en Python (biblio standard seulement). Il comprendra un lexer, un parser qui produit un AST, un analyseur sémantique, l'interpréteur lui-même et un REPL.

## Règles sémantiques

- Une ressource, une variable ou une recette doit être déclarée avant d'être utilisée
- `#nom` donne la quantité de ressource `nom` dans l'inventaire
- `ready(recette)` vaut `true` si l'inventaire contient tous les matériaux pour créer la recette
- `craft recette` retire les matériaux de l'inventaire et ajoute les objets produits
- Si une ressource manque, `craft` lève une erreur et l'inventaire reste inchangé.

## Exemple

```text
inventory [
    log: 2,
    plank: 0,
    stick: 0,
    cobblestone: 6,
    pickaxe: 0
].

recipe planks [
    1 log => 4 plank
].

recipe sticks [
    2 plank => 4 stick
].

recipe cobble_pickaxe [
    3 cobblestone + 2 stick => 1 pickaxe
].

[2] times {
    craft planks.
}

? ready(sticks) {
    craft sticks.
}

while ready(cobble_pickaxe) {
    craft cobble_pickaxe.
}

def missing [target, current] => target - current.

print #pickaxe.
print missing(5, #pickaxe).
```

Résultat :

```text
2
3
```

Deux bûches donnent 8 planches, et 2 planches pour avoir 4 bâtons. La boucle `while` fabrique des pioches tant qu'il reste assez de pierre et de bâtons, soit deux pioches. Il en manque 3 pour en avoir 5 au total.

## Extensions si temps dispo

- Fabriquer automatiquement les ressources intermédiaires qui manquent
- Ajouter des stations de fabrication, comme l'établi, le four, l'enclume, etc.
