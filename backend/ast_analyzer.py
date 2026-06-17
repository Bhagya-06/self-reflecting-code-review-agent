import ast
from typing import List, Dict, Any, Set


class Analyzer(ast.NodeVisitor):
    def __init__(self):
        self.assigned: Set[str] = set()
        self.used: Set[str] = set()
        self.func_defs: Dict[str, int] = {}
        self.findings: List[Dict[str, Any]] = []
        self.current_nesting = 0
        self.max_nesting = 0

    def visit_Assign(self, node: ast.Assign):
        for target in node.targets:
            if isinstance(target, ast.Name):
                self.assigned.add(target.id)
        self.generic_visit(node)

    def visit_Name(self, node: ast.Name):
        if isinstance(node.ctx, ast.Load):
            self.used.add(node.id)
        self.generic_visit(node)

    def visit_FunctionDef(self, node: ast.FunctionDef):
        name = node.name
        self.func_defs[name] = self.func_defs.get(name, 0) + 1

        # docstring
        if ast.get_docstring(node) is None:
            self.findings.append({
                "type": "missing_docstring",
                "message": f"Function '{name}' is missing a docstring.",
                "lineno": node.lineno,
                "severity": "low",
            })

        # Check mutable defaults
        for default in node.args.defaults:
            if isinstance(default, (ast.List, ast.Dict, ast.Set)):
                self.findings.append({
                    "type": "mutable_default",
                    "message": f"Function '{name}' has a mutable default argument.",
                    "lineno": node.lineno,
                    "severity": "high",
                })

        # function length
        try:
            start = node.lineno
            end = node.end_lineno
            length = end - start + 1
            if length > 80:
                self.findings.append({
                    "type": "excessive_function_length",
                    "message": f"Function '{name}' is {length} lines long (>{80}). Consider refactoring.",
                    "lineno": node.lineno,
                    "severity": "medium",
                })
        except AttributeError:
            pass

        # nesting depth
        self.current_nesting += 1
        self.max_nesting = max(self.max_nesting, self.current_nesting)
        self.generic_visit(node)
        self.current_nesting -= 1

    def visit_ExceptHandler(self, node: ast.ExceptHandler):
        # bare except or broad exception
        if node.type is None:
            self.findings.append({
                "type": "bare_except",
                "message": "Empty or bare except detected. Avoid catching all exceptions.",
                "lineno": getattr(node, "lineno", None),
                "severity": "high",
            })
        elif isinstance(node.type, ast.Name) and node.type.id == 'Exception':
            self.findings.append({
                "type": "broad_exception",
                "message": "Catching 'Exception' is broad and may hide bugs.",
                "lineno": getattr(node, "lineno", None),
                "severity": "medium",
            })

        # empty except body
        if len(node.body) == 0 or all(isinstance(n, ast.Pass) for n in node.body):
            self.findings.append({
                "type": "empty_except",
                "message": "Except block is empty or contains only 'pass'. Handle exceptions explicitly.",
                "lineno": getattr(node, "lineno", None),
                "severity": "high",
            })

        self.generic_visit(node)

    def visit_Call(self, node: ast.Call):
        # eval usage
        if isinstance(node.func, ast.Name) and node.func.id == 'eval':
            self.findings.append({
                "type": "use_of_eval",
                "message": "Use of eval() detected — this can be dangerous.",
                "lineno": node.lineno,
                "severity": "high",
            })
        self.generic_visit(node)


def analyze_code(code: str) -> Dict[str, Any]:
    syntax_errors = []
    ast_findings = []

    try:
        tree = ast.parse(code)
    except SyntaxError as e:
        syntax_errors.append({
            "message": str(e),
            "lineno": e.lineno,
            "offset": e.offset,
        })
        return {"syntax_errors": syntax_errors, "ast_findings": ast_findings}

    analyzer = Analyzer()
    analyzer.visit(tree)

    # unused variables
    unused = analyzer.assigned - analyzer.used
    for name in sorted(unused):
        analyzer.findings.append({
            "type": "unused_variable",
            "message": f"Variable '{name}' appears to be assigned but unused.",
            "lineno": None,
            "severity": "low",
        })

    # duplicate function definitions
    for name, count in analyzer.func_defs.items():
        if count > 1:
            analyzer.findings.append({
                "type": "duplicate_function",
                "message": f"Function '{name}' defined {count} times.",
                "lineno": None,
                "severity": "medium",
            })

    # excessive nesting
    if analyzer.max_nesting > 4:
        analyzer.findings.append({
            "type": "excessive_nesting",
            "message": f"Max nesting depth is {analyzer.max_nesting}. Consider simplifying nested blocks.",
            "lineno": None,
            "severity": "medium",
        })

    ast_findings = analyzer.findings

    return {"syntax_errors": syntax_errors, "ast_findings": ast_findings}
