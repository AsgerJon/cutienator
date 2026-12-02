"""
CutiePy is the third example program of cutienator: an editor of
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
  comment, duplicate, delete and move lines, names offered to finish a
  word, the selection grown and shrunk by the parts of the code,
  Alt+Shift+Right and Alt+Shift+Left, and the headers of the blocks
  the top of the view is in kept at the top, a click going to them.
- The problems of a file found as it is typed, by Python's own 'ast':
  what Python refuses, and imports, variables and code never used, a
  name hiding a built-in and more, and the rules of PEP 8 by their codes,
  as 'E302'; each inspection crossed off or on, by its name and what it
  means, on the page Inspections of the settings; drawn as wavy lines,
  listed in a panel, gone to by F2. Unused imports removed by one
  command; a name renamed in a file.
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
  by a click and put back by Ctrl+Alt+Z; the whole of them against the
  last commit by Ctrl+Alt+D; the branch in the status bar.
- Color schemes, as PyCharm's: Cute Dark and Cute Light, each color of
  code and of the editor set by a swatch or its value, bold and italic
  for each kind of code, a font of code, a sample that shows it at
  once; a scheme changed keeps its name and is restored by a button,
  and Save As keeps one of your own.
- Settings, Ctrl+Alt+S: the style of code, indentation, tab width,
  line length, blank lines and spaces, which Reformat Code, Ctrl+Alt+L,
  brings a file to, with a sample that shows it as it is set; actions
  on save, as PyCharm has them: the imports never used taken out, the
  notice of copyright and license put in or its year brought up to
  date, the code reformatted, the spaces at the ends of lines taken
  away, one line break at the end; auto-save, once typing stops for
  a while and when CutiePy loses the focus; and the keymap, each
  command of the menus found by its name or its keys and given the
  keys pressed, taken from any other command that had them.
- Code offered by a language model on this machine, as LM Studio
  serves Qwen2.5-Coder: gray after the cursor once typing stops, Tab
  takes it, Ctrl+Right its next word, Ctrl+Alt+Right the rest of its
  line, Esc drops it; the model shown in the status bar. What is
  taken and still stands half a minute later is remembered, and the model
  is shown those most like the code it is asked about. CutiePy runs the
  model itself where asked, 0.5B, 1.5B, 7B at Q4_K_M or 7B at Q8_0
  ('ManagedPins'). The panel AI Chat, Alt+Shift+C, asks that model, or
  an instruct model of its own, 1.5B or 7B, run in a second server and
  downloaded at the first question ('AiChatPanel').
- Run configurations, Alt+Shift+F10: a script with arguments, a working
  folder, more of the environment and a Python of its own, kept by name
  and edited in a dialog; Run Again runs the one run last.
- A local history, Alt+Shift+H: a version of a file kept at each save,
  and the file as it was before CutiePy first wrote it; each shown
  with what differs from the editor now, and put back as one step to
  undo.
- A folder open as a project of a kind, Python or other: its files and
  folders marked for their roles (the license, which every project
  needs, the readme, the guide for contributors, what git ignores; for
  Python the sources, the tests, pyproject.toml, environment.yml and
  requirements.txt), made from their first texts, kept in
  .cutiepy/project.json; its environment of Python made by conda or
  mamba from conda-forge, or by venv, or a Python of the user's own,
  which its runs use; see 'ProjectFile' and 'EnvironmentManager'.
- What the environment of the project can import, scanned by its own
  Python without running the packages, see 'EnvironmentIndex': the
  imports Alt+Enter offers and the names completion offers after a
  package and in its imports. File > Dependencies: the packages the
  code imports, installed or not, listed or not, requirements.txt and
  environment.yml written from them, and what they list installed; the
  language model shown the packages and their names, see
  'DependencyFinder'.
- The style of the house, the group House Style of the inspections and
  its profile, see 'HouseStyle': the future import, one class to a file,
  no em-dash, the section banners, private names of two words or more,
  docstrings on one line where they fit, 'Optional' and 'Union' for
  'X | Y'; Alt+Enter fixes them, moves a class to a file of its own
  ('ClassMover'), arranges a class under its banners and writes a
  docstring from a signature ('HouseStyleFixes'); Code > Rewrap
  Docstring.
- Tests, the panel Tests: run by the project's own Python with pytest,
  or unittest where it has none ('TestAgent'), all, those that failed,
  those chosen, or the one at the cursor, Ctrl+Shift+F10; a triangle in
  the gutter at each test runs it and shows how it last went; coverage,
  of the branches by coverage.py where installed, else of the lines,
  as bars in the gutter and a table by file ('TestResults').
- More of PyCharm: Surround With, Ctrl+Alt+T ('CodeSurrounder'); Inline
  Variable, Ctrl+Alt+N ('VariableInliner'); live templates, a word and
  Tab, as 'main' or 'iter', their fields walked by Tab, the user's own
  on the page Live Templates of the settings ('LiveTemplates');
  Parameter Info, Ctrl+P ('CallFinder'); Type Hierarchy, Ctrl+H, and
  Call Hierarchy, Ctrl+Alt+H ('HierarchyFinder'); Replace in Files,
  Ctrl+Shift+R ('FileReplacer'), Find in Files reading the files open
  as typed; Profile File, the slowest functions of a run under Python's
  profiler ('ProfileAgent', 'ProfileResults').
- Run File on Remote Machine, Ctrl+Alt+F10: the project copied by
  rsync to a machine of the settings, page Remote, and the file run
  there by ssh, its output in the panel Run and Stop stopping it there;
  the machine may be an instance of Google Cloud, started first where
  it is stopped, and stopped after the run where asked ('RemoteRun').
- Rituals, in a checkout of cutienator: the mouse on the name of a
  ritual shows the function of Qt it calls, its sigil and how it stands
  on Linux, macOS on Apple silicon and on Intel, and Windows by the
  newest scrolls of the four horsemen ('ScrollReader'); Ctrl+B goes
  between a cute method and its ritual; Go to Ritual, Ctrl+Alt+B, Go to
  Sigil, Ctrl+Alt+G, and Ritual Status, Ctrl+Alt+Shift+R, take the
  rituals of the method at the cursor ('RitualFinder', 'RitualDialog').
- Git, Ctrl+K: the files changed, checked and committed with a message
  or amending the last commit, rolled back, their diffs; the log; the
  branch against the one it follows, fetched, pulled and pushed in the
  panel Run; branches made, switched and deleted; remotes added; a
  repository made or cloned; the changed files colored in the tree. The
  page of the branch on GitHub, GitLab, Bitbucket or another host, a
  pull request asked for, a repository made on GitHub, by GitHub's gh
  where it is installed, else in the browser; see 'GitRepository' and
  'GitHost'.
- The files open, the folder, the breakpoints, the bookmarks and the
  settings remembered from one run to the next; the panels and the
  windows too, where they were and how large, on Wayland by the
  compositor's session of them, see 'WaylandSession'.

How to run it
-------------

From the root of the repository. The target files of QtCore, QtGui,
QtWidgets and QtNetwork must be built on the machine first, once:

  PYTHONPATH=src python bin/check_summon.py report.txt \\
      QtCore QtGui QtWidgets QtNetwork
  PYTHONPATH=src python -m examples.cutie_py [FOLDER]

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
from ._import_finder import ImportFinder
from ._editor_group import EditorGroup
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
from ._local_history import LocalHistory
from ._ai_completion import AiCompletion
from ._ai_memory import AiMemory
from ._diff_highlighter import DiffHighlighter
from ._diff_dialog import DiffDialog
from ._local_history_dialog import LocalHistoryDialog
from ._run_config import RunConfig
from ._run_config_dialog import RunConfigDialog
from ._ide_window import IdeWindow
from ._project_maker import ProjectMaker
from ._new_project_dialog import NewProjectDialog
from ._start_window import StartWindow
from ._ide_launcher import IdeLauncher
from ._wayland_session import WaylandSession
from ._panel_dock import PanelDock
from ._former_name import FormerName
from ._project_role import ProjectRole
from ._project_kind import ProjectKind
from ._project_file import ProjectFile
from ._project_templates import ProjectTemplates
from ._environment_manager import EnvironmentManager
from ._project_files_model import ProjectFilesModel
from ._project_dialog import ProjectDialog
from ._git_file_state import GitFileState
from ._git_commit import GitCommit
from ._git_repository import GitRepository
from ._git_host import GitHost
from ._git_panel import GitPanel
from ._environment_index import EnvironmentIndex
from ._dependency_finder import DependencyFinder
from ._dependency_dialog import DependencyDialog
from ._house_style import HouseStyle
from ._house_style_fixes import HouseStyleFixes
from ._class_mover import ClassMover
from ._test_results import TestResults
from ._test_finder import TestFinder
from ._test_panel import TestPanel
from ._ritual_finder import RitualFinder
from ._scroll_reader import ScrollReader
from ._remote_run import RemoteRun
from ._code_surrounder import CodeSurrounder
from ._variable_inliner import VariableInliner
from ._live_templates import LiveTemplates
from ._template_session import TemplateSession
from ._call_finder import CallFinder
from ._hierarchy_finder import HierarchyFinder
from ._hierarchy_dialog import HierarchyDialog
from ._file_replacer import FileReplacer
from ._profile_agent import ProfileAgent
from ._profile_results import ProfileResults
from ._profile_dialog import ProfileDialog
from ._ritual_facts import RitualFacts
from ._ritual_dialog import RitualDialog
from ._worktoy_reader import WorktoyReader
from ._breakpoint_dialog import BreakpointDialog
from ._project_rename import ProjectRename
from ._rename_dialog import RenameDialog
from ._code_extractor import CodeExtractor
from ._terminal_screen import TerminalScreen
from ._terminal_session import TerminalSession
from ._terminal_panel import TerminalPanel
from ._ai_chat import AiChat
from ._ai_chat_panel import AiChatPanel
from ._three_way_merge import ThreeWayMerge
from ._merge_dialog import MergeDialog
from ._signature_changer import SignatureChanger

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Optional

__all__ = [
    'TextUnits', 'PythonLexer', 'Problem', 'OutlineEntry', 'CodeAnalysis',
    'FuzzyMatch', 'TextSearch', 'SearchHit', 'FileSearch', 'ProjectIndex',
    'CompletionSource', 'ImportCleaner', 'ImportFinder', 'EditorGroup',
    'CodeFormatter', 'CopyrightNotice',
    'Session', 'NavigationHistory', 'IdeSettings',
    'CodeStyle', 'PythonHighlighter', 'FoldRanges', 'BracketMatcher',
    'EditActions', 'LineMarks', 'GitChanges', 'LineGutter', 'CodeEditor',
    'IdeIcons', 'WelcomeView', 'TabStrip', 'EditorTabs', 'FindBar',
    'ProjectTree', 'StructurePanel', 'ProblemsPanel', 'NameSearch',
    'FindPanel', 'ScriptRunner', 'OutputView', 'RunPanel', 'QuickPicker',
    'DebugSession', 'DebugPanel', 'Breadcrumbs', 'DocFinder', 'SaveActions',
    'SettingsDialog', 'LocalHistory', 'AiCompletion', 'AiMemory',
    'DiffHighlighter',
    'DiffDialog',
    'LocalHistoryDialog', 'RunConfig', 'RunConfigDialog', 'IdeWindow',
    'ProjectMaker', 'NewProjectDialog', 'StartWindow', 'IdeLauncher',
    'WaylandSession', 'PanelDock', 'FormerName', 'ProjectRole',
    'ProjectKind', 'ProjectFile', 'ProjectTemplates', 'EnvironmentManager',
    'ProjectFilesModel', 'ProjectDialog', 'GitFileState', 'GitCommit',
    'GitRepository', 'GitHost', 'GitPanel', 'EnvironmentIndex',
    'DependencyFinder', 'DependencyDialog', 'HouseStyle',
    'HouseStyleFixes', 'ClassMover', 'TestResults', 'TestFinder',
    'TestPanel', 'RitualFinder', 'ScrollReader', 'RitualFacts',
    'RitualDialog', 'WorktoyReader', 'BreakpointDialog', 'ProjectRename',
    'RenameDialog', 'CodeExtractor', 'TerminalScreen', 'TerminalSession',
    'TerminalPanel', 'AiChat', 'AiChatPanel', 'ThreeWayMerge', 'MergeDialog',
    'SignatureChanger', 'RemoteRun', 'CodeSurrounder', 'VariableInliner',
    'LiveTemplates', 'TemplateSession', 'CallFinder',
    'HierarchyFinder', 'HierarchyDialog', 'FileReplacer',
    'ProfileAgent', 'ProfileResults', 'ProfileDialog',
    'main',
]


def main(folder: Optional[str] = None) -> int:
  """Begins CutiePy on a folder given, else with its start window, or
  the last project where the setting 'startWindow' is off, see
  'IdeLauncher'; gives what the loop of events of Qt ended with. On
  Wayland the compositor's session of its windows is resumed, see
  'WaylandSession'. What it kept as Cute IDE, its former name, is moved
  to its own folders first, see 'FormerName'."""
  import sys
  from cutienator.QtWidgets import QApplication
  FormerName.moveFolders()
  wayland = WaylandSession()
  app = QApplication(wayland.getArguments(sys.argv))
  wayland.keepId(app)
  Theme.apply(app)
  launcher = IdeLauncher()
  launcher.begin(folder)
  return QApplication.exec()
