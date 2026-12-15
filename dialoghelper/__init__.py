"""Helper functions for solveit dialogs

`dialoghelper` provides Python helpers (`dialoghelper.core`) for reading, searching, editing, and managing Solveit dialogs through `rustygate` (over the `rustygate` comm inside a gateway kernel, or plain HTTP to `JUPYGATE_URL` outside one).

For LLM editing workflows, message addressing, and safe edit patterns, read `doc(dialoghelper.solveitskill)`.

Optional extras keep base installs lean: install `dialoghelper[capture]` (`pillow`) for browser screen capture (`dialoghelper.capture`) and `dialoghelper[ast]` (`ast-grep-cli`, `ast-grep-py`) for AST search and rewrite (`ast_py`, `ast_grep`, `msg_ast_replace` in `dialoghelper.utils`)."""

__version__ = "0.2.58"






from .core import *
