
from __future__ import annotations
from dataclasses import dataclass


# Base nodes

class Node:
    pass


class Statement(Node):
    pass


class Expression(Node):
    pass


@dataclass
class Program(Node):
    statements: list[Statement]


@dataclass
class Block(Node):
    statements: list[Statement]



# Craft-specific nodes

@dataclass
class Resource(Node):
    name: str
    quantity: int


@dataclass
class Inventory(Statement):
    resources: list[Resource]


@dataclass
class Recipe(Statement):
    name: str
    inputs: list[Resource]
    outputs: list[Resource]


@dataclass
class Craft(Statement):
    name: str



# Statements

@dataclass
class Let(Statement):
    name: str
    value: Expression


@dataclass
class Assign(Statement):
    name: str
    value: Expression


@dataclass
class Print(Statement):
    value: Expression


@dataclass
class FunctionDef(Statement):
    name: str
    parameters: list[str]
    body: Expression



# Instructions

@dataclass
class If(Statement):
    condition: Expression
    then_block: Block
    else_branch: Block | If | None = None


@dataclass
class Times(Statement):
    count: Expression
    body: Block


@dataclass
class While(Statement):
    condition: Expression
    body: Block



# Expressions

@dataclass
class Literal(Expression):
    value: int | bool | str


@dataclass
class Variable(Expression):
    name: str


@dataclass
class BinaryOp(Expression):
    left: Expression
    operator: str
    right: Expression


@dataclass
class UnaryOp(Expression):
    operator: str
    operand: Expression


@dataclass
class Ternary(Expression):
    condition: Expression
    true_expr: Expression
    false_expr: Expression


@dataclass
class FunctionCall(Expression):
    name: str
    arguments: list[Expression]


@dataclass
class ResourceCount(Expression):
    name: str


@dataclass
class Ready(Expression):
    name: str
