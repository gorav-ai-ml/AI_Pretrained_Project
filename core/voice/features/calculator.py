
import ast
import operator
import math
import re


class Calculator:

    def __init__(self):

        self.operations = {
            ast.Add: operator.add,
            ast.Sub: operator.sub,
            ast.Mult: operator.mul,
            ast.Div: operator.truediv,
            ast.Pow: operator.pow,
            ast.Mod: operator.mod
        }

        self.words = {
            "plus": "+",
            "add": "+",
            "added to": "+",
            "minus": "-",
            "subtract": "-",
            "multiplied by": "*",
            "multiply": "*",
            "times": "*",
            "into": "*",
            "divided by": "/",
            "divide": "/",
            "over": "/",
            "mod": "%",
            "power": "**",
            "to the power of": "**"
        }

    # Convert spoken maths into expression
    def convert_voice_input(self, text):

        expression = text.lower().strip()

        expression = expression.replace("×", "*")
        expression = expression.replace("÷", "/")

        for word, symbol in sorted(
            self.words.items(),
            key=lambda item: len(item[0]),
            reverse=True
        ):

            expression = re.sub(
                rf"\b{re.escape(word)}\b",
                symbol,
                expression
            )

        expression = expression.replace("what is", "")
        expression = expression.replace("calculate", "")
        expression = expression.replace("kitna hota hai", "")

        expression = re.sub(
            r"[^0-9+\-*/%.() ]",
            "",
            expression
        )

        return expression.strip()

    # Calculate expression
    def calculate(self, expression):

        try:

            expression = expression.replace("^", "**")

            tree = ast.parse(
                expression,
                mode="eval"
            )

            result = self._evaluate(tree.body)

            if isinstance(result, float):
                if not math.isfinite(result):
                    return "Result valid nahi hai."

            return result

        except ZeroDivisionError:
            return "Zero se divide nahi kar sakte."

        except Exception:
            return "Calculation nahi ho payi. Expression check karo."

    # Safe mathematical evaluation
    def _evaluate(self, node):

        if isinstance(node, ast.Constant):

            if type(node.value) in (int, float):
                return node.value

        if isinstance(node, ast.BinOp):

            operation = self.operations.get(
                type(node.op)
            )

            if operation:

                left = self._evaluate(node.left)
                right = self._evaluate(node.right)

                if (
                    type(node.op) is ast.Pow
                    and abs(right) > 100
                ):
                    raise ValueError("Power limit exceeded.")

                result = operation(left, right)

                if isinstance(result, complex):
                    raise ValueError("Complex results not supported.")

                if abs(result) > 1e100:
                    raise ValueError("Result too large.")

                return result

        if isinstance(node, ast.UnaryOp):

            value = self._evaluate(node.operand)

            if isinstance(node.op, ast.UAdd):
                return value

            if isinstance(node.op, ast.USub):
                return -value

        raise ValueError("Invalid calculation")
