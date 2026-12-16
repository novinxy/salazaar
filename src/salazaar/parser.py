import ast

import sys

if sys.version_info < (3, 14):
    from ast import _Unparser as Unparser
else:
    from _ast_unparse import Unparser

from salazaar.extra_types import Empty, RawString, Comment

DEFINITIONS = (ast.FunctionDef, ast.AsyncFunctionDef, ast.ClassDef)


class Parser(Unparser):
    _skip_next_newline = False

    def traverse(self, node):
        if not isinstance(node, list):
            return super().traverse(node)

        for index, item in enumerate(node):
            previous = node[index - 1] if index > 0 else None

            # Keep leading comments glued to the definition they describe: the blank line that the
            # unparser puts before a definition is moved above its comment block instead.
            if isinstance(item, DEFINITIONS) and isinstance(previous, Comment):
                self._skip_next_newline = True
            elif isinstance(item, Comment) and not isinstance(previous, Comment):
                following = next((n for n in node[index:] if not isinstance(n, Comment)), None)
                if isinstance(following, DEFINITIONS):
                    self.maybe_newline()

            super().traverse(item)

    def maybe_newline(self):
        if self._skip_next_newline:
            self._skip_next_newline = False
            return
        super().maybe_newline()

    def visit_RawString(self, raw_string: RawString):
        self.write(f"r'{raw_string.value}'")

    def visit_Comment(self, comment: Comment):
        self.maybe_newline()
        self.write("    " * self._indent + f"# {comment.value.strip()}")

    def visit_Empty(self, _: Empty):
        pass

    def unparse(self, node: ast.AST):
        return self.visit(ast.fix_missing_locations(node))
