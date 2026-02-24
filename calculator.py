import ast
import re
from stack import Stack

class Calculator:
    """
    Evaluates mathematical expressions involving scalars and arrays.
    Supports basic arithmetic: +, -, *, /, and parentheses.
    Supported literals: numbers, arrays (e.g., [1, 2, 3]).
    """
    
    PRECEDENCE = {'+': 1, '-': 1, '*': 2, '/': 2}
    
    def __init__(self):
        self._operators = Stack()
        self._operands = Stack()

    def _apply_operator(self, op, b, a):
        """Applies an operator to two operands (a and b)."""
        if isinstance(a, list) or isinstance(b, list):
            return self._apply_array_op(op, a, b)
        
        if op == '+': return a + b
        if op == '-': return a - b
        if op == '*': return a * b
        if op == '/': 
            if b == 0: raise ValueError("Division by zero")
            return a / b
        raise ValueError(f"Unknown operator: {op}")

    def _apply_array_op(self, op, a, b):
        """Handles element-wise operations for arrays."""
        if op == '+':
            if not (isinstance(a, list) and isinstance(b, list)) or len(a) != len(b):
                raise ValueError("Array addition requires same-length arrays")
            return [x + y for x, y in zip(a, b)]
        if op == '-':
            if not (isinstance(a, list) and isinstance(b, list)) or len(a) != len(b):
                raise ValueError("Array subtraction requires same-length arrays")
            return [x - y for x, y in zip(a, b)]
        if op == '*':
            # Scalar-array or array-array
            if isinstance(a, list) and isinstance(b, list):
                if len(a) != len(b): raise ValueError("Array multiplication requires same-length arrays")
                return [x * y for x, y in zip(a, b)]
            elif isinstance(a, list):
                return [x * b for x in a]
            else: # b is list
                return [a * y for y in b]
        if op == '/':
            if isinstance(a, list) and isinstance(b, list):
                if len(a) != len(b): raise ValueError("Array division requires same-length arrays")
                return [x / y for x, y in zip(a, b)]
            elif isinstance(a, list):
                return [x / b for x in a]
            else: # b is list
                raise ValueError("Cannot divide scalar by array")
        raise ValueError(f"Unknown operator: {op}")

    def tokenize(self, expression):
        """Splits the expression into tokens (numbers, operators, brackets, arrays)."""
        # This regex handles numbers, operators, brackets, and array literals
        # Regex explanation:
        # \[\s*(?:\d+(?:\.\d+)?(?:\s*,\s*\d+(?:\.\d+)?)*)?\s*\] -> Match array literal [1, 2, 3]
        # \d+(?:\.\d+)? -> Match floats or ints
        # [+\-*/()] -> Match operators or parentheses
        tokens = re.findall(r'\[[^\]]*\]|\d+(?:\.\d+)?|[+\-*/()]', expression)
        return [t.strip() for t in tokens if t.strip()]

    def evaluate(self, expression):
        """Evaluates an infix expression."""
        tokens = self.tokenize(expression)
        
        self._operators = Stack()
        self._operands = Stack()

        for token in tokens:
            if token.startswith('['):
                # Parse array literal using ast.literal_eval for safety
                self._operands.push(ast.literal_eval(token))
            elif re.match(r'^\d+(?:\.\d+)?$', token):
                self._operands.push(float(token) if '.' in token else int(token))
            elif token == '(':
                self._operators.push(token)
            elif token == ')':
                while not self._operators.is_empty() and self._operators.peek() != '(':
                    self._process_top_operator()
                self._operators.pop() # Remove '('
            elif token in self.PRECEDENCE:
                while (not self._operators.is_empty() and 
                       self._operators.peek() != '(' and
                       self.PRECEDENCE.get(self._operators.peek(), 0) >= self.PRECEDENCE[token]):
                    self._process_top_operator()
                self._operators.push(token)
        
        while not self._operators.is_empty():
            self._process_top_operator()
            
        return self._operands.pop()

    def _process_top_operator(self):
        op = self._operators.pop()
        b = self._operands.pop()
        a = self._operands.pop()
        result = self._apply_operator(op, b, a)
        self._operands.push(result)
