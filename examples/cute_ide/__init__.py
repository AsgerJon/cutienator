"""
Cute IDE is the third example program of cutienator: an editor of
Python with the tools of an IDE, written in Python on the cute classes
of QtCore, QtGui, QtWidgets and QtNetwork. It is an original program of
the kind of the big IDEs, not a copy of any of them.

What it does
------------

- A folder open in a tree of files, which makes, renames and moves
  files and folders to the trash; an index of its files and of the
  classes and functions of its files of Python, read a little at a
  time.
- Editors in tabs, of any text file, Python colored: line numbers,
  folding, the guides of indentation, the line of the cursor, the
  other places of the name at the cursor, the partner of a bracket,
  smart Return, Tab, Home and Backspace, brackets and quotes in pairs,
  comment, duplicate, delete and move lines, and names offered to
  finish a word.
- The problems of a file found as it is typed, by Python's own 'ast':
  what Python refuses, and imports, variables and code never used,
  '== None', bare 'except:' and more; drawn as wavy lines, listed in a
  panel, gone to by F2. Unused imports removed by one command; a name
  renamed in a file.
- The outline of a file, and breadcrumbs under the editor of the
  classes and functions the cursor is in; Go to File, Go to Symbol,
  Find Action and Recent Files, each by a few letters typed; Go to
  Definition, in the file, the module imported, or the folder; Find
  Usages of a name in every file, never in strings or comments; Quick
  Documentation of the name at the cursor, F1; Back and Forward;
  bookmarks, F11, listed by Shift+F11.
- Find and replace in a file, and in every file of the folder.
- A file run with Python, what it writes shown, the lines of a
  traceback as links, input typed to it; Python's own prompt in a
  console, the lines selected sent to it.
- A file debugged, Shift+F9: breakpoints set by a click left of the
  line numbers, or Ctrl+F8; Resume, Pause, Step Over, Into and Out;
  the frames and variables where it stopped, lines of Python evaluated
  there, and a stop where an exception is not caught. The program runs
  under '_debug_agent.py', a script of Python's own 'bdb', which talks
  with the IDE over a socket of QtNetwork; Python runs it, the IDE
  never imports it.
- The changes since git's last commit marked in the gutter, each shown
  by a click and put back by Ctrl+Alt+Z; the branch in the status bar.
- Settings, Ctrl+Alt+S: the style of code, indentation, tab width,
  line length, blank lines and spaces, which Reformat Code, Ctrl+Alt+L,
  brings a file to, with a sample that shows it as it is set; actions
  on save, as PyCharm has them: the imports never used taken out, the
  notice of copyright and license put in or its year brought up to
  date, the code reformatted, the spaces at the ends of lines taken
  away, one line break at the end; and auto-save, once typing stops for
  a while and when Cute IDE loses the focus.
- The files open, the folder, the breakpoints, the bookmarks and the
  settings remembered from one run to the next.

How to run it
-------------

From the root of the repository. The target files of QtCore, QtGui,
QtWidgets and QtNetwork must be built on the machine first, once:

  PYTHONPATH=src python bin/check_summon.py report.txt \\
      QtCore QtGui QtWidgets QtNetwork
  PYTHONPATH=src python -m examples.cute_ide [FOLDER]

What it shows of cutienator
---------------------------

The whole of an editor is Qt's 'QPlainTextEdit', and Python takes part
in it by the functions Qt calls: 'QSyntaxHighlighter.highlightBlock'
colors each line, 'paintEvent' draws under and over the text Qt draws,
'keyPressEvent' makes the smart keys. cutienator has no signals yet,
so the window asks on a timer what Qt would tell by signals: whether
the text changed, where the cursor is, what a program run wrote, what
the debugger told; see 'IdeWindow', 'ScriptRunner' and 'DebugSession'.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
from __future__ import annotations

from typing import TYPE_CHECKING

from ..cute_kit import Theme
from ._text_units import TextUnits
from ._python_lexer import PythonLexer
from ._problem import Problem
from ._outline_entry import OutlineEntry
from ._code_analysis import CodeAnalysis
from ._fuzzy_match import FuzzyMatch
from ._text_search import TextSearch
from ._search_hit import SearchHit
from ._file_search import FileSearch
from ._project_index import ProjectIndex
from ._completion_source import CompletionSource
from ._import_cleaner import ImportCleaner
from ._code_formatter import CodeFormatter
from ._copyright_notice import CopyrightNotice
from ._session import Session
from ._navigation_history import NavigationHistory
from ._ide_settings import IdeSettings
from ._code_style import CodeStyle
from ._python_highlighter import PythonHighlighter
from ._fold_ranges import FoldRanges
from ._bracket_matcher import BracketMatcher
from ._edit_actions import EditActions
from ._line_marks import LineMarks
from ._git_changes import GitChanges
from ._line_gutter import LineGutter
from ._code_editor import CodeEditor
from ._ide_icons import IdeIcons
from ._welcome_view import WelcomeView
from ._tab_strip import TabStrip
from ._editor_tabs import EditorTabs
from ._find_bar import FindBar
from ._project_tree import ProjectTree
from ._structure_panel import StructurePanel
from ._problems_panel import ProblemsPanel
from ._name_search import NameSearch
from ._find_panel import FindPanel
from ._script_runner import ScriptRunner
from ._output_view import OutputView
from ._run_panel import RunPanel
from ._quick_picker import QuickPicker
from ._debug_session import DebugSession
from ._debug_panel import DebugPanel
from ._breadcrumbs import Breadcrumbs
from ._doc_finder import DocFinder
from ._save_actions import SaveActions
from ._settings_dialog import SettingsDialog
from ._ide_window import IdeWindow

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Optional

__all__ = [
    'TextUnits', 'PythonLexer', 'Problem', 'OutlineEntry', 'CodeAnalysis',
    'FuzzyMatch', 'TextSearch', 'SearchHit', 'FileSearch', 'ProjectIndex',
    'CompletionSource', 'ImportCleaner', 'CodeFormatter', 'CopyrightNotice',
    'Session', 'NavigationHistory', 'IdeSettings',
    'CodeStyle', 'PythonHighlighter', 'FoldRanges', 'BracketMatcher',
    'EditActions', 'LineMarks', 'GitChanges', 'LineGutter', 'CodeEditor',
    'IdeIcons', 'WelcomeView', 'TabStrip', 'EditorTabs', 'FindBar',
    'ProjectTree', 'StructurePanel', 'ProblemsPanel', 'NameSearch',
    'FindPanel', 'ScriptRunner', 'OutputView', 'RunPanel', 'QuickPicker',
    'DebugSession', 'DebugPanel', 'Breadcrumbs', 'DocFinder', 'SaveActions',
    'SettingsDialog', 'IdeWindow', 'main',
]


def main(folder: Optional[str] = None) -> int:
  """Opens the window of Cute IDE on a folder, or the folder of the last
  run, or the folder Python runs in, and gives what the loop of events of
  Qt ended with."""
  import sys
  from cutienator.QtWidgets import QApplication
  app = QApplication(sys.argv)
  Theme.apply(app)
  window = IdeWindow()
  window.setSession(Session.load())
  window.build()
  window.restoreSession(folder)
  window.show()
  return QApplication.exec()
