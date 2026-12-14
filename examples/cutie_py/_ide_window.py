"""IdeWindow is the window of CutiePy."""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
from __future__ import annotations

import ast
import difflib
import html
import keyword
import os
import subprocess
import sys
import tempfile
import textwrap
import time
import tokenize
from typing import TYPE_CHECKING

from worktoy.waitaminute import MissingVariable

from cutienator.QtCore import QByteArray, Qt, QUrl
from cutienator.QtGui import QDesktopServices, QFontDatabase, QKeySequence
from cutienator.QtGui import QTextCursor
from cutienator.QtWidgets import QApplication, QDockWidget, QFileDialog
from cutienator.QtWidgets import QInputDialog, QLabel, QProgressBar
from cutienator.QtWidgets import QMainWindow, QMessageBox, QToolTip
from cutienator.QtWidgets import QWidget

from ..cute_kit import Command, Menu, Row, SaveQuestion, Theme
from ._panel_dock import PanelDock
from ._dependency_dialog import DependencyDialog
from ._dependency_finder import DependencyFinder
from ._environment_index import EnvironmentIndex
from ._environment_manager import EnvironmentManager
from ._ai_chat_panel import AiChatPanel
from ._ai_completion import AiCompletion
from ._ai_runtime import AiRuntime
from ._art_distributor import ArtDistributor
from ._managed_pins import ManagedPins
from ._merge_dialog import MergeDialog
from ._scheme_pack import SchemePack
from ._ai_memory import AiMemory
from ._history_library import HistoryLibrary
from ._breadcrumbs import Breadcrumbs
from ._call_finder import CallFinder
from ._breakpoint_dialog import BreakpointDialog
from ._class_mover import ClassMover
from ._code_analysis import CodeAnalysis
from ._code_formatter import CodeFormatter
from ._code_editor import CodeEditor
from ._code_extractor import CodeExtractor
from ._code_surrounder import CodeSurrounder
from ._code_style import CodeStyle
from ._color_scheme import ColorScheme
from ._copyright_notice import CopyrightNotice
from ._debug_panel import DebugPanel
from ._diff_dialog import DiffDialog
from ._doc_finder import DocFinder
from ._edit_actions import EditActions
from ._editor_tabs import EditorTabs
from ._find_bar import FindBar
from ._file_replacer import FileReplacer
from ._file_search import FileSearch
from ._find_panel import FindPanel
from ._fuzzy_match import FuzzyMatch
from ._git_changes import GitChanges
from ._git_host import GitHost
from ._git_panel import GitPanel
from ._git_repository import GitRepository
from ._house_style_fixes import HouseStyleFixes
from ._hierarchy_dialog import HierarchyDialog
from ._hierarchy_finder import HierarchyFinder
from ._ide_settings import IdeSettings
from ._ide_icons import IdeIcons
from ._import_cleaner import ImportCleaner
from ._import_finder import ImportFinder
from ._signature_changer import SignatureChanger
from ._signature_finder import SignatureFinder
from ._inspection_panel import InspectionPanel
from ._inspections import Inspections
from ._live_templates import LiveTemplates
from ._local_history import LocalHistory
from ._local_history_dialog import LocalHistoryDialog
from ._name_search import NameSearch
from ._navigation_history import NavigationHistory
from ._problems_panel import ProblemsPanel
from ._profile_dialog import ProfileDialog
from ._profile_results import ProfileResults
from ._project_dialog import ProjectDialog
from ._project_templates import ProjectTemplates
from ._project_file import ProjectFile
from ._project_index import ProjectIndex
from ._project_rename import ProjectRename
from ._project_tree import ProjectTree
from ._quick_fixes import QuickFixes
from ._quick_picker import QuickPicker
from ._remote_run import RemoteRun
from ._rename_dialog import RenameDialog
from ._ritual_dialog import RitualDialog
from ._ritual_facts import RitualFacts
from ._ritual_finder import RitualFinder
from ._run_config import RunConfig
from ._run_config_dialog import RunConfigDialog
from ._run_panel import RunPanel
from ._save_actions import SaveActions
from ._scroll_reader import ScrollReader
from ._session import Session
from ._settings_dialog import SettingsDialog
from ._structure_panel import StructurePanel
from ._suppressions import Suppressions
from ._terminal_panel import TerminalPanel
from ._test_panel import TestPanel
from ._text_units import TextUnits
from ._variable_inliner import VariableInliner

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Any, Callable, Dict, List, Optional, Tuple, Union

  from cutienator.QtGui import QCloseEvent, QDragEnterEvent, QDropEvent
  from cutienator.QtCore import QPoint, QTimerEvent

  from ._problem import Problem
  from ._text_search import TextSearch
  from ._test_results import TestResults

  Keys = Union[str, QKeySequence.StandardKey, None]
  Settings = Dict[str, str]


class IdeWindow(QMainWindow):
  """
  The window of CutiePy: the editors in the middle, under their tabs
  and the find bar, over the breadcrumbs of the cursor; at the left the
  panels Project and Structure, at the right AI Chat, a conversation
  with the language model about the code; at the bottom Run, Debug,
  Console, Terminal, a shell of the user's in the folder open, Find
  and Problems; the menus, and a status bar of the branch of git, the
  line and column of the cursor, the indentation, the problems, and how
  far the index of the folder is.

  The breakpoints and bookmarks of the files open are kept by their
  editors, those of the files closed by the window, and all of them in
  the session. A file run under the debugger, Shift+F9, stops at its
  breakpoints, and the window shows the line in its editor. A
  breakpoint may have a condition, and a message it logs instead of
  stopping, Run > Edit Breakpoint, Ctrl+Shift+F8, or a right click on
  it; the expressions watched show at every stop, Run > Add to Watches
  watching the selection or the name at the cursor.

  The settings, an 'IdeSettings' kept in the session and set in File >
  Settings, Ctrl+Alt+S, are the style of code every editor follows, the
  actions on save run when the user saves, and auto-save: the files
  changed are saved once typing stops for a while, and when CutiePy
  loses the focus, without the actions on save. A save the user asks
  for runs the actions first and only then asks whether the file has
  changes, so Ctrl+S on a file with none still reformats it.

  Alt+Enter, Show Context Actions as PyCharm names it, offers for a
  problem at the cursor the comments that suppress it, turning its
  inspection off, and its settings; see 'findContextActions'.

  In a checkout of cutienator, the rituals: the mouse resting on the
  name of a ritual shows the function of Qt it calls, its sigil, and
  how it stands on each system by the newest scrolls of the four
  horsemen; Ctrl+B on it goes from a cute class to the ritual file and
  from the ritual file to the cute method. Navigate > Go to Ritual,
  Ctrl+Alt+B, and Go to Sigil, Ctrl+Alt+G, take the rituals of the
  method around the cursor; Ritual Status, Ctrl+Alt+Shift+R, shows them
  all; see 'RitualFinder', 'ScrollReader' and 'RitualDialog'.

  cutienator has no signals yet, so the window asks on a timer, every
  'TICK' milliseconds: whether the text of the editor shown changed,
  by its revision, whatever changed it, to find its problems and its
  changes since git's last commit again once typing pauses for 'PAUSE'
  seconds; where its cursor is; whether files changed on the disk, and
  the branch of git, every two seconds; whether it is time to save the
  files by itself, or CutiePy lost the focus; and it reads more of the
  folder into the index, a few milliseconds a tick.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The shape of a question to the model, see 'findAiShape': letters
  #  before the cursor and after it, most tokens, 0 for the setting,
  #  and milliseconds before the line it has is given, 0 for none; on a
  #  GPU, and light, on the processor.
  FULL_SHAPE = (6000, 2000, 0, 0)
  LIGHT_SHAPE = (2000, 400, 32, 1500)
  #  The letters of the packages the project imports a big and a small
  #  model are shown, and the seconds before they are read again.
  PACKAGES_BIG = 12000
  PACKAGES_SMALL = 2500
  PACKAGES_SECONDS = 30.0
  TICK = 100
  PAUSE = 0.35
  #  The commands whose keys the editor takes itself, and only while the
  #  model offers code, before a command of the same keys; see
  #  'CodeEditor.event'.
  SUGGESTION_COMMANDS = ('Accept Suggested Word', 'Accept Suggested Line')
  #  The panels shown when the session has no layout of its own yet.
  SHOWN_PANELS = ('Project', 'Run')
  PANELS = ('Project', 'Structure', 'Run', 'Debug', 'Console', 'Terminal',
            'Find', 'Problems', 'Inspection', 'AI Chat')

  #  Fallback Variables

  #  Private Variables
  __window_session__ = None
  __local_history__ = None
  __window_ai__ = None
  __ai_runtime__ = None
  __ai_memory__ = None
  __history_library__ = None
  #  The server and model the cache was built for by a first question.
  __ai_warmed__ = None
  #  The suggestions taken, waiting to be judged kept or erased.
  __ai_pending__ = None
  #  The shrug shown when no model is found; see 'getShrug'.
  __ai_shrug__ = None
  __ai_asked__ = None
  __ai_typed_at__ = None
  __ai_told__ = None
  #  The model the user was told is slow on the processor, once.
  __light_told__ = None
  __window_index__ = None
  __window_project__ = None
  __git_panel__ = None
  __environment_index__ = None
  __ai_packages__ = None
  __pending_clone__ = None
  __python_told__ = None
  __window_history__ = None
  __window_tabs__ = None
  __find_bar__ = None
  __project_tree__ = None
  __structure_panel__ = None
  __problems_panel__ = None
  __find_panel__ = None
  __inspection_panel__ = None
  __run_panel__ = None
  __console_panel__ = None
  __terminal_panel__ = None
  __chat_panel__ = None
  #  The panel Tests, the last outcome of each test by its id, and the
  #  results of the last run that measured coverage.
  __test_panel__ = None
  __test_outcomes__ = None
  __coverage_results__ = None
  #  The rituals of the project, the scrolls read, by the folder each
  #  was read from, and the dialog of rituals, once shown.
  __ritual_finder__ = None
  __ritual_scrolls__ = None
  __ritual_dialog__ = None
  __window_picker__ = None
  __window_docks__ = None
  __window_commands__ = None
  #  The keys CutiePy gives each command, by its text; see 'keymap'.
  __default_keys__ = None
  #  The color scheme and the font of code the editors were given.
  __applied_look__ = None
  __art_distributor__ = None
  #  The menu View, Color Scheme, its commands, the scheme of each by the
  #  text of the command, and the names of the schemes it was filled
  #  with.
  __scheme_menu__ = None
  __scheme_commands__ = None
  __menu_names__ = None
  #  The fonts of a scheme the user was told the machine has none of.
  __fonts_told__ = None
  __status_labels__ = None
  __ai_progress__ = None
  __ai_reading__ = False
  __timer_id__ = None
  __analysis_due__ = None
  __analyzed_key__ = None
  __disk_checked__ = 0.0
  __last_run__ = None
  __last_config__ = None
  #  Whether what ran last ran on the remote machine, and the command
  #  that stops its instance once the run ends, see 'RemoteRun'.
  __last_remote__ = False
  #  The rich text Parameter Info showed last.
  __parameter_info__ = None
  #  The window of Type Hierarchy and Call Hierarchy.
  __hierarchy_dialog__ = None
  #  What runs the server of the model of the chat, when one is chosen.
  __chat_runtime__ = None
  #  The file the profiler writes to while a run under it goes, and its
  #  title; the window of what it measured.
  __profile_output__ = None
  __profile_title__ = None
  __profile_dialog__ = None
  __remote_stop__ = None
  __asked_paths__ = None
  __recent_menu__ = None
  __recent_commands__ = None
  __console_started__ = False
  __window_busy__ = False
  __debug_panel__ = None
  __window_crumbs__ = None
  __kept_marks__ = None
  __debug_editor__ = None
  __tab_menu__ = None
  #  Whether the panels are laid out as the session has them, so the
  #  layout may be saved; not before 'restoreSession'.
  __layout_ready__ = False
  __close_project_action__ = None
  #  The search for the usages the picker shows, its function of rows,
  #  and how many it had found when last shown; see 'showUsages'.
  __usage_search__ = None
  __usage_provider__ = None
  __usage_count__ = -1
  __last_debug__ = None
  __changes_due__ = None
  __seen_key__ = None
  __edited_at__ = None
  __was_active__ = None

  #  Public Variables

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def getSession(self) -> Session:
    """Gives what is remembered between runs."""
    if self.__window_session__ is None:
      raise MissingVariable(self, '__window_session__', Session)
    return self.__window_session__

  def getLocalHistory(self) -> LocalHistory:
    """Gives the versions kept of the files saved, in the folder
    'history' beside the session file; see 'LocalHistory'."""
    if self.__local_history__ is None:
      history = LocalHistory()
      history.setFolder(os.path.join(
          os.path.dirname(self.getSession().getPath()), 'history'))
      self.__local_history__ = history
    return self.__local_history__

  @classmethod
  def getShrug(cls) -> str:
    """Gives the shrug the status bar shows when no model is found to
    offer code: with 'ツ' where a font of the system has the letters of
    Japanese, else with a face of letters every font has, so that no
    box stands in its place. Qt is asked once."""
    if cls.__ai_shrug__ is None:
      japanese = QFontDatabase.families(QFontDatabase.WritingSystem.Japanese)
      if len(japanese):
        cls.__ai_shrug__ = '\u00af\\_(\u30c4)_/\u00af'
      else:
        cls.__ai_shrug__ = '\u00af\\_(\u00b0_\u00b0)_/\u00af'
    return cls.__ai_shrug__

  def getAiMemory(self) -> AiMemory:
    """Gives the memory of the suggestions taken, in 'ai_memory.jsonl'
    beside the session file; see 'AiMemory'."""
    if self.__ai_memory__ is None:
      memory = AiMemory()
      memory.setPath(os.path.join(
          os.path.dirname(self.getSession().getPath()), 'ai_memory.jsonl'))
      self.__ai_memory__ = memory
    return self.__ai_memory__

  def getAiRuntime(self) -> AiRuntime:
    """Gives what runs the server of the language model, when CutiePy
    runs it itself; see 'AiRuntime'."""
    if self.__ai_runtime__ is None:
      self.__ai_runtime__ = AiRuntime()
    return self.__ai_runtime__

  def getHistoryLibrary(self) -> HistoryLibrary:
    """Gives the library of the suggestions kept the model is shown
    before each question; see 'HistoryLibrary'."""
    if self.__history_library__ is None:
      self.__history_library__ = HistoryLibrary()
    return self.__history_library__

  def findHistory(self) -> List[Tuple[str, str]]:
    """Gives the files the model is shown before the code: the packages
    the project imports, see 'findPackageContext', then the suggestions
    kept, none when it does not learn: together at most 'aiHistoryChars'
    letters, fewer where the context of the model CutiePy runs has no
    room: its tokens for them, at the letters a token the server last
    counted, 'AiCompletion.getLettersPerToken', less a tenth to
    spare."""
    settings = self.getSettings()
    if not settings.get('aiLearn'):
      packages = self.findPackageContext()
      return [('dependencies.py', packages)] if packages else []
    budget = settings.get('aiHistoryChars')
    if settings.get('aiMode') == 'managed':
      room = self.getAiRuntime().countHistoryRoom()
      budget = min(budget, int(
          room * self.getAi().getLettersPerToken() * 0.9))
    packages = self.findPackageContext()
    files = [('dependencies.py', packages)] if packages else []
    budget -= len(packages)
    if budget <= 0:
      return files
    return files + self.getHistoryLibrary().findFiles(
        self.getAiMemory().getKept(), budget)

  def isAiBig(self) -> bool:
    """Tells whether the model asked is a big one, which is shown the
    packages in full: a server of the user's own, or a model of 7B or
    more CutiePy runs on the GPU."""
    settings = self.getSettings()
    if settings.get('aiMode') == 'external':
      return True
    model = settings.get('aiManagedModel')
    return not self.isAiLight() and not model.endswith(('0.5b', '1.5b'))

  def findPackageContext(self) -> str:
    """Gives what the model is shown of the packages the project imports,
    see 'DependencyFinder.writeContext', read again at most every
    'PACKAGES_SECONDS'; '' where the setting is off or nothing is
    known."""
    settings = self.getSettings()
    index = self.__environment_index__
    if not settings.get('aiPackages') or index is None or not (
        index.isReady()) or self.__window_index__ is None:
      return ''
    big = self.isAiBig()
    key = (index.getPython(), big)
    held = self.__ai_packages__
    now = time.monotonic()
    if held is not None and held[0] == key and (
        now - held[1] < self.PACKAGES_SECONDS):
      return held[2]
    budget = self.PACKAGES_BIG if big else self.PACKAGES_SMALL
    text = DependencyFinder.writeContext(self.findDependencyRows(), index,
                                         budget, big)
    self.__ai_packages__ = (key, now, text)
    return text

  def findDependencyRows(self) -> List[Dict[str, Any]]:
    """Gives the packages the project imports or lists, see
    'DependencyFinder.findRows'."""
    project = self.__window_project__
    python = project is not None and project.getKind() == 'python'
    imports = DependencyFinder.readImports(self.getIndex().getFiles(),
                                           self._findCodeFolders())
    return DependencyFinder.findRows(
        imports, self.__environment_index__,
        project.findExisting('pipRequirements') if python else None,
        project.findExisting('condaEnvironment') if python else None)

  def showDependencies(self) -> None:
    """Shows the packages the project imports or lists, see
    'DependencyDialog'; installs what the files list where it asks."""
    project = self.__window_project__
    if project is None or project.getKind() != 'python':
      self.say('Dependencies are of a project of Python: choose its kind '
               'in Project Structure.')
      return
    index = self.__environment_index__
    if not index.isReady():
      self.say('Reading what the environment of the project has...')
      self.refreshEnvironment(force=not index.isScanning(), wait=True)
      if index.isScanning():
        while index.isScanning():
          time.sleep(0.05)
    version = '.'.join((index.getVersion() or '%d.%d' % (
        sys.version_info[:2])).split('.')[:2])
    dialog = DependencyDialog(project, self.findDependencyRows, version,
                              self)
    dialog.exec()
    self.__ai_packages__ = None
    if dialog.isInstallAsked():
      self.setUpEnvironment()

  def isAiLight(self) -> bool:
    """Tells whether the model CutiePy runs runs light, on the
    processor; see 'AiRuntime.isLight'."""
    return self.getSettings().get('aiMode') == 'managed' and (
        self.getAiRuntime().isLight())

  def findAiShape(self) -> Tuple[int, int, int, int]:
    """Gives how a question to the model is shaped: the letters of code
    before the cursor and after it, the most tokens it writes, 0 for the
    setting, and the milliseconds after which it gives the line it has,
    0 for none. Light, on the processor, all are small, as each letter
    the model reads there costs: see 'LIGHT_SHAPE'."""
    if self.isAiLight():
      before, after, tokens, limit = self.LIGHT_SHAPE
      return before, after, min(tokens, self.getSettings().get(
          'aiMaxTokens')), limit
    return self.FULL_SHAPE

  def getAi(self) -> AiCompletion:
    """Gives what asks a language model how to go on with the code,
    made at first use from the settings."""
    if self.__window_ai__ is None:
      self.__window_ai__ = AiCompletion()
      self._applyAiSettings(self.getSettings())
    return self.__window_ai__

  def getIndex(self) -> ProjectIndex:
    """Gives the index of the folder open."""
    if self.__window_index__ is None:
      raise MissingVariable(self, '__window_index__', ProjectIndex)
    return self.__window_index__

  def getFolder(self) -> str:
    """Gives the folder open."""
    return self.getIndex().getRoot()

  def getProject(self) -> Optional[ProjectFile]:
    """Gives the project of the folder open, see 'ProjectFile', or None
    before a folder is open."""
    return self.__window_project__

  def findPython(self, chosen: str = '') -> str:
    """Gives the Python a run uses: one chosen, as by a configuration of
    runs; else that of the project, see 'EnvironmentManager'; else the
    one CutiePy runs on, told once where the project's is not made."""
    if chosen:
      return chosen
    project = self.__window_project__
    if project is None or project.getKind() != 'python':
      return sys.executable
    python = EnvironmentManager.findInterpreter(project)
    if python is not None:
      return python
    if self.__python_told__ != project.getRoot():
      self.__python_told__ = project.getRoot()
      self.say('The environment of the project is not made yet, so it '
               "runs with CutiePy's Python: File > Set Up Environment.")
    return sys.executable

  def findProjectPython(self) -> str:
    """Gives the Python of the project, see 'findPython', told nothing
    where it is not made: CutiePy's own then."""
    project = self.__window_project__
    if project is not None and project.getKind() == 'python':
      python = EnvironmentManager.findInterpreter(project)
      if python is not None:
        return python
    return sys.executable

  def getEnvironmentIndex(self) -> Optional[EnvironmentIndex]:
    """Gives what the environment of the project can import, see
    'EnvironmentIndex', or None before a folder is open."""
    return self.__environment_index__

  def refreshEnvironment(self, force: bool = False,
                         wait: bool = False) -> bool:
    """Scans the environment of the project again where it changed, or
    where 'force' asks, in a thread of its own, or here with 'wait';
    tells whether a scan started."""
    index = self.__environment_index__
    if index is None:
      return False
    return index.refresh(self.findProjectPython(),
                         self._createRunEnvironment([]), wait, force,
                         self._findCodeFolders())

  def _findCodeFolders(self) -> List[str]:
    """Gives the folders of the project's own code, which CutiePy reads
    itself: the folder and its sources."""
    folders = [self.getFolder(), os.path.join(self.getFolder(), 'src')]
    if self.findSources() is not None:
      folders.append(self.findSources())
    return folders

  def findSources(self) -> Optional[str]:
    """Gives the folder of the sources of the project, where it is
    there, else None."""
    project = self.__window_project__
    if project is None or project.getKind() != 'python':
      return None
    return project.findExisting('sources')

  def _createRunEnvironment(self, roots: List[str]) -> Dict[str, str]:
    """Gives the environment of a run, see '_createEnvironment', with the
    variables of the environment of the project, see
    'EnvironmentManager.writeEnvironment'."""
    environment = self._createEnvironment(roots)
    project = self.__window_project__
    if project is None or project.getKind() != 'python':
      return environment
    return EnvironmentManager.writeEnvironment(project, environment)

  def getTabs(self) -> EditorTabs:
    """Gives the editors and their tabs."""
    return self.__window_tabs__

  def getCurrent(self) -> Optional[CodeEditor]:
    """Gives the editor shown, or None."""
    return self.__window_tabs__.getCurrent()

  def getFindBar(self) -> FindBar:
    """Gives the find bar."""
    return self.__find_bar__

  def getProjectTree(self) -> ProjectTree:
    """Gives the tree of files."""
    return self.__project_tree__

  def getStructurePanel(self) -> StructurePanel:
    """Gives the outline."""
    return self.__structure_panel__

  def getProblemsPanel(self) -> ProblemsPanel:
    """Gives the list of problems."""
    return self.__problems_panel__

  def getInspectionPanel(self) -> InspectionPanel:
    """Gives the panel of Inspect Code."""
    return self.__inspection_panel__

  def getFindPanel(self) -> FindPanel:
    """Gives Find in Files."""
    return self.__find_panel__

  def getRunPanel(self) -> RunPanel:
    """Gives the panel of runs."""
    return self.__run_panel__

  def getTestPanel(self) -> TestPanel:
    """Gives the panel of the tests."""
    return self.__test_panel__

  def getChatPanel(self) -> AiChatPanel:
    """Gives the panel AI Chat."""
    return self.__chat_panel__

  def getTerminalPanel(self) -> TerminalPanel:
    """Gives the terminal."""
    return self.__terminal_panel__

  def getConsolePanel(self) -> RunPanel:
    """Gives the console."""
    return self.__console_panel__

  def getDebugPanel(self) -> DebugPanel:
    """Gives the panel of the debugger."""
    return self.__debug_panel__

  def getRituals(self) -> Optional[RitualFinder]:
    """Gives the rituals of the folder open, see 'RitualFinder', or None
    where it is no checkout of cutienator."""
    root = None if self.__window_index__ is None else (
        self.__window_index__.getRoot())
    folder = RitualFinder.findRitualFolder(root)
    if folder is None:
      return None
    held = self.__ritual_finder__
    if held is None or held.getRitualFolder() != os.path.abspath(folder):
      self.__ritual_finder__ = RitualFinder(folder)
    return self.__ritual_finder__

  def getScrolls(self, again: bool = False) -> Optional[ScrollReader]:
    """Gives the scrolls of the four horsemen, see 'ScrollReader': from
    the folder of the setting 'scrollsFolder', else the newest in the
    folder open; None where none are. They are read once, and again
    when asked."""
    folder = self.getSettings().get('scrollsFolder') or (
        ScrollReader.findScrollFolder(None if self.__window_index__ is None
                                      else self.__window_index__.getRoot()))
    if not folder or not os.path.isdir(folder):
      return None
    held = self.__ritual_scrolls__
    if again or held is None or held.getFolder() != os.path.abspath(
        folder):
      self.__ritual_scrolls__ = ScrollReader(folder)
    return self.__ritual_scrolls__

  def getSettings(self) -> IdeSettings:
    """Gives the settings the user chose."""
    return self.getSession().getSettings()

  def getBreadcrumbs(self) -> Breadcrumbs:
    """Gives the breadcrumbs of the cursor."""
    return self.__window_crumbs__

  def collectMarks(self, kind: str) -> Dict[str, List[int]]:
    """Gives the lines, from 1, of the breakpoints, or of the bookmarks,
    of every file: of the files open as their editors have them now."""
    marks = dict(self.__kept_marks__[kind])
    for editor in self.__window_tabs__.getEditors():
      path = editor.getPath()
      if path is None:
        continue
      lines = self._readMarks(editor, kind)
      if lines:
        marks[path] = lines
      else:
        marks.pop(path, None)
    return marks

  def collectBreakpointSettings(self) -> Dict[str, Dict[int, Settings]]:
    """Gives the condition and the message to log of each breakpoint
    that has them, by file and line from 1: of the files open as their
    editors have them now."""
    settings = dict(self.__kept_marks__['settings'])
    for editor in self.__window_tabs__.getEditors():
      path = editor.getPath()
      if path is None:
        continue
      found = editor.getBreakpointSettings()
      if found:
        settings[path] = found
      else:
        settings.pop(path, None)
    return settings

  @staticmethod
  def _readMarks(editor: CodeEditor, kind: str) -> List[int]:
    """Gives the lines, from 1, of the breakpoints or the bookmarks of
    an editor."""
    if kind == 'breakpoints':
      return editor.getBreakpointLines()
    return [line + 1 for line in editor.getBookmarks().getLines()]

  def getPicker(self) -> QuickPicker:
    """Gives the picker."""
    return self.__window_picker__

  def getDock(self, name: str) -> QDockWidget:
    """Gives the dock of a panel by its name, as 'Run'."""
    return self.__window_docks__[name]

  def getCommand(self, text: str) -> Command:
    """Gives a command of the menus by its text, without '&'."""
    return self.__window_commands__[text]

  def getCommands(self) -> Dict[str, Command]:
    """Gives every command of the menus by its text."""
    return dict(self.__window_commands__)

  def getDefaultKeys(self) -> Dict[str, str]:
    """Gives the keys CutiePy gives each command of the menus, by its
    text, in Qt's portable text, '' for none, in the order of the
    menus; the keymap of the settings changes them."""
    return dict(self.__default_keys__)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def setSettings(self, settings: IdeSettings) -> None:
    """Sets the settings the user chose: every editor follows them, and
    the session keeps them."""
    self.getSession().setSettings(settings)
    self._applyAiSettings(settings)
    runtime = self.__chat_runtime__
    if runtime is not None and not settings.get('aiChatModel'):
      runtime.cancelDownload()
      runtime.stop()
    self._applyKeymap(settings)
    self._applyLook(settings)
    for editor in self.__window_tabs__.getViews():
      editor.applySettings(settings)
      if not settings.get('aiComplete'):
        editor.clearSuggestion()
      if editor.isPython():
        self.__analysis_due__ = 0.0
    self.__analyzed_key__ = None
    if self.__window_index__ is not None:
      self._saveSession()

  def setSession(self, session: Session) -> None:
    """Sets what is remembered between runs."""
    self.__window_session__ = session
    self.__kept_marks__ = {'breakpoints': session.getBreakpoints(),
                           'bookmarks': session.getBookmarks(),
                           'settings': session.getBreakpointSettings()}
    CodeStyle.setFontSize(session.getFontSize())

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def _noteEditor(self, editor: Optional[CodeEditor]) -> None:
    """The editor shown changed: its outline, problems and place."""
    if editor is None or not editor.isPython():
      self.__structure_panel__.setAnalysis(None)
      self.__problems_panel__.setProblems(None)
    else:
      analysis = editor.getAnalysis()
      if analysis is None:
        self.__analysis_due__ = 0.0
      else:
        self._showAnalysis(analysis)
    if editor is not None and editor.getPath() is not None:
      self.__project_tree__.selectPath(editor.getPath())
      self._refreshChanges(editor)
    self.__find_bar__.refresh(True)
    self._showPlace()

  def _noteBreakpoints(self, editor: CodeEditor) -> None:
    """The breakpoints of an editor changed: the program debugged is
    told."""
    path = editor.getPath()
    if path is not None:
      self.__debug_panel__.sendBreaks(path, editor.getBreakpointLines(),
                                      editor.getBreakpointSettings())

  def _noteClosed(self, editor: CodeEditor) -> None:
    """An editor closes: the window keeps its marks."""
    path = editor.getPath()
    if path is None:
      return
    for kind in ('breakpoints', 'bookmarks'):
      lines = self._readMarks(editor, kind)
      if lines:
        self.__kept_marks__[kind][path] = lines
      else:
        self.__kept_marks__[kind].pop(path, None)
    settings = editor.getBreakpointSettings()
    if settings:
      self.__kept_marks__['settings'][path] = settings
    else:
      self.__kept_marks__['settings'].pop(path, None)
    if self.__debug_editor__ in editor.getFamily():
      self.__debug_editor__ = None

  def _noteFileChange(self, kind: str, path: str,
                      new: Optional[str]) -> None:
    """The tree made, renamed or removed a file or folder: the index and
    the editors follow."""
    index = self.getIndex()
    tabs = self.__window_tabs__
    inside = path.rstrip(os.sep) + os.sep
    if kind == 'created':
      if os.path.isfile(path):
        index.noteCreated(path)
      return
    index.noteRemoved(path)
    for editor in tabs.getEditors():
      known = editor.getPath()
      if known is None or not (known == path or known.startswith(inside)):
        continue
      if kind == 'renamed':
        editor.setPath(new + known[len(path):])
        tabs.renameKey(editor)
        index.noteCreated(editor.getPath())
      else:
        for view in editor.getFamily():
          tabs.closeEditor(view, ask=False)
        self.__window_history__.forget(known)
    if kind == 'renamed' and os.path.isdir(new):
      self.__window_index__ = ProjectIndex(self.getFolder())

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __init__(self, parent: Optional[QWidget] = None) -> None:
    """An empty window; 'setSession' and 'build' make it."""
    super().__init__(parent)
    self.__window_history__ = NavigationHistory()
    self.__window_commands__ = {}
    self.__default_keys__ = {}
    self.__window_docks__ = {}
    self.__status_labels__ = {}
    self.__asked_paths__ = set()
    self.__recent_commands__ = []

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  DOMAIN SPECIFIC  # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def build(self) -> None:
    """Makes the editors, the panels, the menus and the status bar, and
    starts the timer."""
    self.setWindowIcon(IdeIcons.createAppIcon())
    self.setWindowTitle('CutiePy')
    tabs = EditorTabs()
    tabs.setPrepareAction(self._prepareEditor)
    tabs.setCurrentAction(self._noteEditor)
    tabs.setCloseQuestion(self._askToClose)
    tabs.setClosedAction(self._noteClosed)
    tabs.setMenuAction(self._showTabMenu)
    findBar = FindBar()
    findBar.setEditorSource(tabs.getCurrent)
    tabs.getLayout().insertWidget(0, findBar)
    crumbs = Breadcrumbs()
    crumbs.setPlaceAction(lambda line: self._goInCurrent(line, 0))
    tabs.getLayout().addWidget(crumbs)
    self.__window_crumbs__ = crumbs
    self.setCentralWidget(tabs)
    self.__window_tabs__, self.__find_bar__ = tabs, findBar
    self._buildPanels()
    refused = self.loadSchemes()
    self._buildMenus()
    self._buildStatus()
    if refused:
      self.say('Color schemes left out: %s' % ' '.join(refused))
    self._applyKeymap(self.getSettings())
    self._applyLook(self.getSettings())
    self.__window_picker__ = QuickPicker(self)
    self.setAcceptDrops(True)
    self.__timer_id__ = self.startTimer(self.TICK)
    #  Before the window is first shown, Qt counts the panels hidden
    #  in its least width, about 1650 pixels, until it is laid out.
    self.layout().activate()
    self.resize(1400, 900)

  def _buildPanels(self) -> None:
    """Makes the panels and puts them in docks at the left and the
    bottom."""
    tree = ProjectTree()
    tree.setOpenAction(self.openFile)
    tree.setChangeAction(self._noteFileChange)
    tree.setMarkAction(self._markRole)
    structure = StructurePanel()
    structure.setGoAction(lambda line, column: self._goInCurrent(
        line, column))
    problems = ProblemsPanel()
    problems.setGoAction(self._goInCurrent)
    finder = FindPanel()
    finder.setFilesSource(lambda: self.getIndex().getFiles())
    finder.setRelativeSource(lambda path: self.getIndex().getRelative(path))
    finder.setOpenAction(self.openAt)
    finder.setReplaceAction(self._replaceInFiles)
    finder.setTextsSource(self._findOpenTexts)
    inspector = InspectionPanel()
    inspector.setRelativeSource(lambda path: self.getIndex().getRelative(
        path))
    inspector.setOpenAction(self.openAt)
    inspector.setSettingsSource(self.getSettings)
    inspector.setTextSource(self._findOpenText)
    self.__inspection_panel__ = inspector
    run = RunPanel(False)
    run.setAgainAction(self.runAgain)
    run.setFinishAction(self._noteRunFinish)
    run.setOpenAction(self.openAt)
    tests = TestPanel()
    tests.setRunAction(self.runTests)
    tests.setOpenAction(self.openAt)
    tests.setResultsAction(self._showTestResults)
    self.__test_panel__ = tests
    console = RunPanel(True)
    console.setAgainAction(self.restartConsole)
    console.setOpenAction(self.openAt)
    git = GitPanel()
    git.setRunAction(self._runGit)
    git.setDiffAction(self._showDiffText)
    git.setSayAction(self.say)
    git.setCreateAction(self.createRepository)
    git.setPushAction(self.pushBranch)
    self.__git_panel__ = git
    debug = DebugPanel()
    debug.setPlaceAction(self.openAt)
    debug.setStopAction(self._showStop)
    debug.setAgainAction(self.debugAgain)
    if self.__window_session__ is not None:
      debug.setWatches(self.getSession().getWatches())
    self.__debug_panel__ = debug
    self.__project_tree__, self.__structure_panel__ = tree, structure
    self.__problems_panel__, self.__find_panel__ = problems, finder
    self.__run_panel__, self.__console_panel__ = run, console
    terminal = TerminalPanel()
    terminal.setStartAction(self.restartTerminal)
    self.__terminal_panel__ = terminal
    chat = AiChatPanel()
    chat.setServerAction(self._findChatServer)
    chat.setContextAction(self._findChatContext)
    chat.setInsertAction(self._insertCode)
    self.__chat_panel__ = chat
    left, bottom = (Qt.DockWidgetArea.LeftDockWidgetArea,
                    Qt.DockWidgetArea.BottomDockWidgetArea)
    right = Qt.DockWidgetArea.RightDockWidgetArea
    for name, widget, area in (('Project', tree, left),
                               ('Structure', structure, left),
                               ('Git', git, left),
                               ('Run', run, bottom),
                               ('Tests', tests, bottom),
                               ('Debug', debug, bottom),
                               ('Console', console, bottom),
                               ('Terminal', terminal, bottom),
                               ('AI Chat', chat, right),
                               ('Find', finder, bottom),
                               ('Problems', problems, bottom),
                               ('Inspection', inspector, bottom)):
      self._addDock(name, widget, area)
    docks = self.__window_docks__
    self.tabifyDockWidget(docks['Project'], docks['Structure'])
    self.tabifyDockWidget(docks['Project'], docks['Git'])
    for name in ('Tests', 'Debug', 'Console', 'Terminal', 'Find',
                 'Problems', 'Inspection'):
      self.tabifyDockWidget(docks['Run'], docks[name])
    for name, dock in docks.items():
      if name not in self.SHOWN_PANELS:
        dock.hide()
    docks['Project'].raise_()
    docks['Run'].raise_()

  def _addDock(self, name: str, widget: QWidget,
               area: Qt.DockWidgetArea) -> None:
    """Puts a panel in a dock of a name at a side."""
    dock = PanelDock(name, self)
    dock.setObjectName(name)
    Feature = QDockWidget.DockWidgetFeature
    dock.setFeatures(Feature.DockWidgetMovable | Feature.DockWidgetClosable
                     | Feature.DockWidgetFloatable)
    dock.setWidget(widget)
    self.addDockWidget(area, dock)
    self.__window_docks__[name] = dock

  def _addMenu(self, title: str, owner: Optional[Menu] = None) -> Menu:
    """Puts a menu of a title on the menu bar, or in another menu."""
    menu = Menu(title, self)
    if owner is None:
      self.menuBar().addMenu(menu)
    else:
      owner.addMenu(menu)
    return menu

  def _addCommand(self, menu: Menu, text: str, keys: Keys,
                  action: Callable[[], Any]) -> Command:
    """Puts a command in a menu: its text, its keys or None, and the
    function it runs."""
    command = Command(text, self)
    if keys is not None:
      command.setShortcut(QKeySequence(keys))
    command.setAction(action)
    menu.addAction(command)
    name = text.replace('&', '')
    self.__window_commands__[name] = command
    self.__default_keys__[name] = command.shortcut().toString()
    return command

  def _applyLook(self, settings: IdeSettings) -> None:
    """Gives code the color scheme the settings choose, in every
    editor, when it differs from the one it has, with the pictures and
    the font of code of the scheme where it is one in a folder, or made
    from one, see 'ColorScheme.getPack' and 'ColorScheme.getFonts'; the
    fixed font of the system for another, or where the machine has none
    of the scheme's fonts. A scheme that cannot be read is told of in
    the status bar, and the one in use kept."""
    name, saved = settings.get('colorScheme'), settings.get('colorSchemes')
    pack = CodeStyle.getSchemePack()
    try:
      scheme = ColorScheme.getScheme(name, saved)
      pack = ColorScheme.getPack(name, saved)
    except (KeyError, ValueError) as refusal:
      self.say('The color scheme is kept: %s' % refusal)
      scheme = CodeStyle.getScheme()
    fonts = ColorScheme.getFonts(name, saved) if pack else ()
    family = CodeStyle.findFamily(fonts)
    if fonts and not family and self.__fonts_told__ != fonts:
      self.__fonts_told__ = fonts
      self.say("This machine has none of the fonts of '%s' (%s): the "
               "fixed font of the system is used." % (name, ', '.join(
                   fonts)))
    if tuple(ColorScheme.getNames(saved)) != self.__menu_names__:
      self.fillSchemeMenu()
    self._checkScheme(name)
    key = (scheme, family, None if pack is None else pack.getFolder())
    if key == self.__applied_look__:
      return
    CodeStyle.setArtDistributor(self.getArtDistributor())
    CodeStyle.setSchemePack(pack)
    CodeStyle.setScheme(scheme)
    CodeStyle.setFontFamily(family)
    self.__applied_look__ = key
    if self.__window_tabs__ is None:
      return
    for editor in self.__window_tabs__.getViews():
      editor.applyStyle()
      editor.applyColors()

  def getSchemeFolders(self) -> List[str]:
    """Gives the folders the schemes in folders are found in: CutiePy's
    own, 'schemes' beside its code, then the user's, 'schemes' beside the
    session file, whose scheme of a name replaces CutiePy's."""
    return [os.path.join(os.path.dirname(os.path.abspath(__file__)),
                         'schemes'),
            os.path.join(os.path.dirname(self.getSession().getPath()),
                         'schemes')]

  def loadSchemes(self) -> List[str]:
    """Reads the schemes in the folders of 'getSchemeFolders' and gives
    them to 'ColorScheme', by the names they give themselves; gives why
    each folder that holds no scheme that can be read is left out, the
    others read."""
    packs, refused = {}, []
    for folder in SchemePack.findFolders(*self.getSchemeFolders()).values():
      try:
        pack = SchemePack.load(folder)
        if pack.getName() in ColorScheme.PRESETS:
          raise ValueError("%s has the name '%s', which a scheme CutiePy "
                           "comes with has." % (folder, pack.getName()))
      except ValueError as refusal:
        refused.append(str(refusal))
        continue
      packs[pack.getName()] = pack
    ColorScheme.setPacks(packs)
    return refused

  def chooseScheme(self, name: str) -> None:
    """Sets the color scheme of a name in the settings, so every editor
    shows it at once, its pictures too, and the session keeps it."""
    self.setSettings(self.getSettings().replace(colorScheme=name))
    pack = ColorScheme.getPacks().get(name)
    self.say('Color scheme: %s%s.' % (name, (
        ', by %s' % pack.getAuthor()) if pack is not None and (
        pack.getAuthor()) else ''))

  def fillSchemeMenu(self) -> None:
    """Fills the menu View, Color Scheme anew: each scheme there is, see
    'ColorScheme.getNames', checked where it is the one in use, and
    'Reload Color Schemes', which reads the schemes in folders again.
    Each is a command, found by Find Action too."""
    menu = self.__scheme_menu__
    if menu is None:
      return
    reload = 'Reload Color Schemes'
    for text in list(self.__scheme_commands__ or {}) + [reload]:
      self.__window_commands__.pop(text, None)
      self.__default_keys__.pop(text, None)
    menu.clear()
    commands = {}
    saved = self.getSettings().get('colorSchemes')
    names = ColorScheme.getNames(saved)
    for number, name in enumerate(names):
      if number in (len(ColorScheme.PRESETS), len(ColorScheme.PRESETS)
                    + len(ColorScheme.getPacks())):
        menu.addSeparator()
      text = 'Color Scheme: %s' % name
      command = self._addCommand(
          menu, text, None, lambda name=name: self.chooseScheme(name))
      command.setCheckable(True)
      commands[text] = (name, command)
    menu.addSeparator()
    self._addCommand(menu, reload, None, self.reloadSchemes)
    self.__scheme_commands__ = commands
    self.__menu_names__ = tuple(names)
    self._checkScheme(self.getSettings().get('colorScheme'))

  def reloadSchemes(self) -> None:
    """Reads the schemes in folders again, as after one was put in or
    changed, fills the menu again and shows the scheme in use anew; a
    folder that cannot be read is told of."""
    refused = self.loadSchemes()
    self.fillSchemeMenu()
    self.__applied_look__ = None
    self._applyLook(self.getSettings())
    count = len(ColorScheme.getPacks())
    self.say('%d color scheme%s in folders, in %s.' % (
        count, '' if count == 1 else 's',
        ' and '.join(self.getSchemeFolders())))
    if refused:
      self._warn('Color Schemes', 'Left out:\n\n%s' % '\n\n'.join(
          refused))

  def _checkScheme(self, name: str) -> None:
    """Checks in the menu of color schemes the one of a name, and no
    other."""
    for schemeName, command in (self.__scheme_commands__ or {}).values():
      command.setChecked(schemeName == name)

  def getArtDistributor(self) -> ArtDistributor:
    """Gives what grants the windows of a scheme in a folder their
    pictures, kept in 'art.json' beside the session file; see
    'ArtDistributor'."""
    if self.__art_distributor__ is None:
      distributor = ArtDistributor()
      distributor.setPath(os.path.join(
          os.path.dirname(self.getSession().getPath()), 'art.json'))
      self.__art_distributor__ = distributor
    return self.__art_distributor__

  def _giveSuggestionKeys(self, editor: CodeEditor) -> None:
    """Gives an editor the keys of the commands that take the next word
    and the rest of the line of what the model offers."""
    word, line = (self.__window_commands__[name].shortcut().toString()
                  for name in self.SUGGESTION_COMMANDS)
    editor.setSuggestionKeys(word, line)

  def _applyKeymap(self, settings: IdeSettings) -> None:
    """Gives each command of the menus the keys the keymap of the
    settings gives it, or its own, and tells in the status bar of the
    commands the keymap names that the menus have not."""
    keymap = settings.get('keymap')
    for name, command in self.__window_commands__.items():
      keys = keymap.get(name, self.__default_keys__[name])
      if command.shortcut().toString() != keys:
        command.setShortcut(QKeySequence.fromString(keys))
    for editor in self.__window_tabs__.getViews():
      self._giveSuggestionKeys(editor)
    unknown = sorted(set(keymap) - set(self.__window_commands__))
    if unknown:
      self.say('The keymap names commands the menus have not: %s.' % (
          ', '.join(unknown)))

  def _withEditor(self, action: Callable[[CodeEditor], Any]
                  ) -> Callable[[], None]:
    """Gives a function that calls an action with the editor shown, if
    there is one, and notes what it changed."""
    def run() -> None:
      editor = self.getCurrent()
      if editor is not None:
        action(editor)
        editor.poll()
    return run

  def _buildMenus(self) -> None:
    """Makes the menus and their commands."""
    add, edit = self._addCommand, self._withEditor
    Standard = QKeySequence.StandardKey
    menu = self._addMenu('&File')
    add(menu, '&New File', Standard.New, self.newFile)
    add(menu, '&Open File...', Standard.Open, self.openFileDialog)
    add(menu, 'Open &Folder...', None, self.openFolderDialog)
    add(menu, 'Close Pro&ject', None, self.closeProject)
    add(menu, 'Project Str&ucture...', 'Ctrl+Alt+Shift+P',
        self.openProjectStructure)
    add(menu, 'Set &Up Environment', None, self.setUpEnvironment)
    add(menu, '&Dependencies...', None, self.showDependencies)
    self.__recent_menu__ = self._addMenu('Open &Recent', menu)
    menu.addSeparator()
    add(menu, '&Save', Standard.Save, self.save)
    add(menu, 'Save &As...', 'Shift+Ctrl+S', self.saveAs)
    add(menu, 'Save A&ll', 'Ctrl+Alt+Shift+S', self.saveAll)
    add(menu, 'Local &History...', 'Alt+Shift+H', self.showLocalHistory)
    menu.addSeparator()
    add(menu, '&Close Tab', 'Ctrl+W', self.closeCurrent)
    add(menu, 'Close &Other Tabs', None, self.closeOthers)
    add(menu, 'Close All Ta&bs', None, self.closeAll)
    add(menu, 'Se&ttings...', 'Ctrl+Alt+S', self.openSettings)
    add(menu, '&Quit', Standard.Quit, self.close)
    menu = self._addMenu('&Edit')
    add(menu, '&Undo', None, edit(lambda e: e.undo()))
    add(menu, '&Redo', None, edit(lambda e: e.redo()))
    menu.addSeparator()
    add(menu, 'Cu&t', None, edit(lambda e: e.cutText()))
    add(menu, '&Copy', None, edit(lambda e: e.copyText()))
    add(menu, '&Paste', None, edit(lambda e: e.pasteText()))
    add(menu, 'Select &All', None, edit(lambda e: e.selectAll()))
    menu.addSeparator()
    add(menu, '&Find...', 'Ctrl+F', lambda: self.openFind(False))
    add(menu, 'R&eplace...', 'Ctrl+R', lambda: self.openFind(True))
    add(menu, 'Find &Next', 'F3', self.__find_bar__.findNext)
    add(menu, 'Find Pre&vious', 'Shift+F3', self.__find_bar__.findPrevious)
    add(menu, 'Find in F&iles...', 'Ctrl+Shift+F', self.findInFiles)
    add(menu, 'Replace in Fi&les...', 'Ctrl+Shift+R', self.replaceInFiles)
    add(menu, 'Find TO&DO', None, self.findTodos)
    menu.addSeparator()
    add(menu, 'Co&mment Lines', 'Ctrl+/', edit(EditActions.toggleComment))
    add(menu, 'D&uplicate', 'Ctrl+D', edit(EditActions.duplicate))
    add(menu, 'De&lete Lines', 'Ctrl+Y', edit(EditActions.deleteLines))
    add(menu, 'Move Lines U&p', 'Alt+Shift+Up', edit(
        lambda e: EditActions.moveLines(e, True)))
    add(menu, 'Move Lines Do&wn', 'Alt+Shift+Down', edit(
        lambda e: EditActions.moveLines(e, False)))
    add(menu, 'C&omplete', None, edit(lambda e: e.complete()))
    add(menu, 'E&xtend Selection', 'Alt+Shift+Right',
        edit(lambda e: e.extendSelection()))
    add(menu, 'Shrin&k Selection', 'Alt+Shift+Left',
        edit(lambda e: e.shrinkSelection()))
    for text, keys, take in (
        ('Accept &Suggested Word', 'Ctrl+Right',
         lambda e: e.acceptSuggestedWord()),
        ('Accept Suggested Line', 'Ctrl+Alt+Right',
         lambda e: e.acceptSuggestedLine())):
      command = add(menu, text, keys, edit(take))
      #  Its keys reach the editor; the menu only shows them.
      command.setShortcutContext(Qt.ShortcutContext.WidgetShortcut)
    menu = self._addMenu('&Code')
    add(menu, '&Rename...', 'Shift+F6', self.renameName)
    add(menu, 'Extract &Variable...', 'Ctrl+Alt+V', self.extractVariable)
    add(menu, 'Extract &Method...', 'Ctrl+Alt+M', self.extractMethod)
    add(menu, 'Change Si&gnature...', 'Ctrl+F6', self.changeSignature)
    add(menu, '&Inline Variable', 'Ctrl+Alt+N', self.inlineVariable)
    add(menu, 'Surround &With...', 'Ctrl+Alt+T', self.surroundWith)
    add(menu, 'Ask AI About the Selection', None, self.askAboutSelection)
    add(menu, 'Find &Usages', 'Alt+F7', self.findUsages)
    add(menu, 'Parameter In&fo', 'Ctrl+P', self.showParameterInfo)
    add(menu, 'Quick &Documentation', 'F1', self.quickDocumentation)
    add(menu, 'Remove &Unused Imports', 'Ctrl+Alt+O',
        self.removeUnusedImports)
    add(menu, 'Reformat C&ode', 'Ctrl+Alt+L', self.reformatCode)
    add(menu, 'Rewrap &Docstring', None, self.rewrapDocstring)
    add(menu, 'Show Context &Actions', 'Alt+Return',
        self.showContextActions)
    add(menu, '&Inspect Code...', None, self.inspectCode)
    add(menu, 'Update Copyright &Notice', None, self.updateNotice)
    add(menu, 'Download AI &Model', None, self.downloadAiModel)
    menu.addSeparator()
    add(menu, '&Fold', 'Ctrl+-', edit(lambda e: e.foldHere()))
    add(menu, '&Unfold', 'Ctrl+=', edit(lambda e: e.unfoldHere()))
    add(menu, 'Fold &All', 'Ctrl+Shift+-', edit(
        lambda e: e.foldEverything()))
    add(menu, 'Unfold A&ll', 'Ctrl+Shift+=', edit(
        lambda e: e.unfoldEverything()))
    menu.addSeparator()
    add(menu, '&Next Problem', 'F2', lambda: self.stepProblem(1))
    add(menu, '&Previous Problem', 'Shift+F2', lambda: self.stepProblem(-1))
    menu.addSeparator()
    add(menu, 'Next &Change', 'Ctrl+Alt+Shift+Down',
        lambda: self.stepChange(1))
    add(menu, 'Previous C&hange', 'Ctrl+Alt+Shift+Up',
        lambda: self.stepChange(-1))
    add(menu, 'Re&vert Change', 'Ctrl+Alt+Z', self.revertChange)
    add(menu, 'Show &Diff with HEAD', 'Ctrl+Alt+D', self.showDiffWithHead)
    menu = self._addMenu('&Navigate')
    add(menu, 'Go to &File...', 'Ctrl+Shift+N', self.goToFile)
    add(menu, 'Go to &Symbol...', 'Ctrl+Alt+Shift+N', self.goToSymbol)
    add(menu, '&Type Hierarchy', 'Ctrl+H', self.showTypeHierarchy)
    add(menu, 'C&all Hierarchy', 'Ctrl+Alt+H', self.showCallHierarchy)
    add(menu, 'Go to &Line...', 'Ctrl+G', self.goToLine)
    add(menu, 'Go to &Definition', 'Ctrl+B', self.goToDefinition)
    add(menu, '&Recent Files...', 'Ctrl+E', self.showRecentFiles)
    menu.addSeparator()
    add(menu, '&Back', 'Ctrl+Alt+Left', self.goBack)
    add(menu, 'F&orward', 'Ctrl+Alt+Right', self.goForward)
    add(menu, 'Ne&xt Tab', 'Alt+Right', lambda: self.__window_tabs__.stepTab(
        1))
    add(menu, 'Pre&vious Tab', 'Alt+Left',
        lambda: self.__window_tabs__.stepTab(-1))
    add(menu, 'Select in &Project', 'Alt+F1', self.selectInProject)
    menu.addSeparator()
    add(menu, 'Toggle Book&mark', 'F11', self.toggleBookmark)
    add(menu, 'Show Boo&kmarks...', 'Shift+F11', self.showBookmarks)
    menu.addSeparator()
    add(menu, 'Go to R&itual', 'Ctrl+Alt+B', self.goToRitual)
    add(menu, 'Go to Si&gil', 'Ctrl+Alt+G', self.goToSigil)
    add(menu, 'Ritual S&tatus...', 'Ctrl+Alt+Shift+R',
        self.showRitualStatus)
    menu = self._addMenu('&Run')
    add(menu, '&Run File', 'Shift+F10', self.runFile)
    add(menu, 'Run &Again', 'Ctrl+F5', self.runAgain)
    add(menu, 'Run File on Re&mote Machine', 'Ctrl+Alt+F10',
        self.runFileRemote)
    add(menu, 'Pro&file File', None, self.profileFile)
    add(menu, 'Run &Configuration...', 'Alt+Shift+F10',
        self.pickRunConfig)
    add(menu, 'Edit Con&figurations...', None, self.editRunConfigs)
    add(menu, '&Stop', 'Ctrl+F2', self.stopRun)
    menu.addSeparator()
    add(menu, 'Run &Test at Cursor', 'Ctrl+Shift+F10',
        self.runTestAtCursor)
    add(menu, 'Run Test at Cursor With Co&verage', None,
        lambda: self.runTestAtCursor(True))
    add(menu, 'Run All T&ests', None, lambda: self.runTests([]))
    add(menu, 'Run All Tests &With Coverage', None,
        lambda: self.runTests([], True))
    add(menu, 'Rerun &Failed Tests', None, self.rerunFailedTests)
    add(menu, 'Clear Covera&ge', None, self.clearCoverage)
    menu.addSeparator()
    add(menu, '&Debug File', 'Shift+F9', self.debugFile)
    add(menu, 'Res&ume', 'F9', self.__debug_panel__.resume)
    add(menu, '&Pause', None, self.__debug_panel__.pause)
    add(menu, 'Step &Over', 'F8', self.__debug_panel__.stepOver)
    add(menu, 'Step &Into', 'F7', self.__debug_panel__.stepInto)
    add(menu, 'Step Ou&t', 'Shift+F8', self.__debug_panel__.stepOut)
    add(menu, 'Toggle &Breakpoint', 'Ctrl+F8', self.toggleBreakpoint)
    add(menu, 'Edit Breakpoi&nt...', 'Ctrl+Shift+F8', self.editBreakpoint)
    add(menu, 'Clear All Breakpoints', None, self.clearBreakpoints)
    add(menu, 'Add to &Watches', None, self.addWatch)
    menu.addSeparator()
    add(menu, 'Run Selection in &Console', 'Alt+Shift+E', self.runSelection)
    add(menu, 'Restart C&onsole', None, self.restartConsole)
    menu = self._addMenu('&Git')
    add(menu, '&Commit...', 'Ctrl+K', self.showCommit)
    add(menu, '&Push', 'Ctrl+Shift+K', self.pushBranch)
    add(menu, 'P&ull', 'Ctrl+T', self.pullBranch)
    add(menu, '&Fetch', None, self.fetchRemotes)
    menu.addSeparator()
    add(menu, '&New Branch...', None, self.newBranch)
    add(menu, '&Switch Branch...', None, self.switchBranch)
    add(menu, '&Delete Branch...', None, self.deleteBranch)
    add(menu, 'Show &Log', None, self.showLog)
    add(menu, 'Resolve &Conflicts...', None, self.resolveConflicts)
    menu.addSeparator()
    add(menu, 'Create Git &Repository', None, self.createRepository)
    add(menu, '&Add Remote...', None, self.addRemote)
    add(menu, 'Get from &Version Control...', None,
        self.getFromVersionControl)
    menu.addSeparator()
    add(menu, '&Open on Host', None, self.openOnHost)
    add(menu, 'Create Pull &Request', None, self.createPullRequest)
    add(menu, 'Create Repository on &GitHub...', None,
        self.createOnGitHub)
    menu = self._addMenu('&View')
    add(menu, 'Find &Action...', 'Ctrl+Shift+A', self.findAction)
    menu.addSeparator()
    for number, name in (('1', 'Project'), ('7', 'Structure'),
                         ('4', 'Run'), ('5', 'Debug'), ('8', 'Console'),
                         ('3', 'Find'), ('6', 'Problems')):
      add(menu, '&%s Panel' % name, 'Alt+%s' % number,
          lambda name=name: self.togglePanel(name))
    add(menu, 'I&nspection Panel', None,
        lambda: self.togglePanel('Inspection'))
    add(menu, '&Terminal Panel', 'Alt+F12',
        lambda: self.togglePanel('Terminal'))
    add(menu, 'AI &Chat Panel', 'Alt+Shift+C',
        lambda: self.togglePanel('AI Chat'))
    menu.addSeparator()
    add(menu, '&Bigger Font', 'Ctrl+Alt+=', lambda: self.zoom(1))
    add(menu, '&Smaller Font', 'Ctrl+Alt+-', lambda: self.zoom(-1))
    add(menu, '&Reset Font', 'Ctrl+Alt+0', lambda: self.zoom(0))
    menu.addSeparator()
    self.__scheme_menu__ = self._addMenu('Color &Scheme', menu)
    self.fillSchemeMenu()
    menu = self._addMenu('&Window')
    tabs = self.__window_tabs__
    add(menu, 'Split &Right', None, lambda: self.splitEditor('right'))
    add(menu, 'Split &Down', None, lambda: self.splitEditor('down'))
    add(menu, 'Split and Move R&ight', None,
        lambda: self.splitAndMove('right'))
    add(menu, 'Split and Move Do&wn', None,
        lambda: self.splitAndMove('down'))
    add(menu, 'Move to &Opposite Group', None, self.moveToOpposite)
    add(menu, '&Unsplit', None, self.unsplit)
    add(menu, 'Unsplit &All', None, self.unsplitAll)
    menu.addSeparator()
    add(menu, 'Go to &Next Splitter', None, lambda: tabs.stepGroup(1))
    add(menu, 'Go to &Previous Splitter', None, lambda: tabs.stepGroup(-1))
    menu = self._addMenu('&Help')
    add(menu, '&About CutiePy', None, self.showAbout)

  def _buildStatus(self) -> None:
    """Makes the labels of the status bar, and the bar of the progress
    of the AI completion before its label, hidden until it has
    something to show."""
    bar = self.statusBar()
    for name in ('project', 'ai', 'branch', 'index', 'problems', 'kind',
                 'indent', 'ending', 'place'):
      if name == 'ai':
        progress = QProgressBar()
        progress.setFixedWidth(120)
        progress.setMaximumHeight(self.fontMetrics().height())
        progress.setTextVisible(True)
        progress.hide()
        bar.addPermanentWidget(progress)
        self.__ai_progress__ = progress
      label = QLabel()
      label.setContentsMargins(8, 0, 8, 0)
      bar.addPermanentWidget(label)
      self.__status_labels__[name] = label

  def _setStatus(self, name: str, text: str) -> None:
    """Shows a text in a label of the status bar, if it changed."""
    label = self.__status_labels__[name]
    if label.text() != text:
      label.setText(text)

  def getAiProgress(self) -> QProgressBar:
    """Gives the bar of the status bar that shows how far the AI
    completion is: downloading, loading or reading the code."""
    return self.__ai_progress__

  def _showAiProgress(self, share: Optional[Tuple[int, int]]) -> None:
    """Shows in the status bar how far the AI completion is: a share
    done of a total, as MB of a download; (0, 0) for a busy bar, as
    while the model loads; None hides the bar."""
    progress = self.__ai_progress__
    if share is None:
      if not progress.isHidden():
        progress.hide()
      return
    done, total = share
    if (progress.minimum(), progress.maximum()) != (0, total):
      progress.setRange(0, total)
    if total and progress.value() != done:
      progress.setValue(done)
    if progress.isHidden():
      progress.show()

  def say(self, text: str) -> None:
    """Shows a message in the status bar for a while."""
    self.statusBar().showMessage(text, 6000)

  def _showPlace(self) -> None:
    """Shows the line and column of the cursor, and what the file is."""
    editor = self.getCurrent()
    if editor is None:
      for name in ('place', 'indent', 'ending', 'kind', 'problems'):
        self._setStatus(name, '')
      return
    line, column = editor.getCursorPlace()
    chosen = len(editor.getSelectedText())
    place = 'Ln %d, Col %d' % (line, column)
    if chosen:
      place += ' (%d chars)' % chosen
    self._setStatus('place', place)
    unit = editor.getIndentUnit()
    self._setStatus('indent', 'Tabs' if unit == '\t' else (
        '%d spaces' % len(unit)))
    self._setStatus('ending', 'CRLF' if editor.getLineEnding() == '\r\n'
                    else 'LF')
    self._setStatus('kind', 'Python' if editor.isPython() else 'Text')

  def _showAnalysis(self, analysis: CodeAnalysis) -> None:
    """Shows what was found of the file shown in the panels."""
    problems = analysis.getProblems()
    self.__structure_panel__.setAnalysis(analysis)
    self.__problems_panel__.setProblems(problems)
    count = len(problems)
    self.getDock('Problems').setWindowTitle(
        'Problems (%d)' % count if count else 'Problems')
    errors = sum(1 for p in problems if p.getSeverity() == 'error')
    if errors:
      text = '%d errors, %d other problems' % (errors, count - errors)
    else:
      text = '%d problem%s' % (count, '' if count == 1 else 's') if (
          count) else 'No problems'
    self._setStatus('problems', text)

  def _analyze(self, editor: CodeEditor) -> None:
    """Finds the problems and outline of the text of an editor."""
    self.__analysis_due__ = None
    if not editor.isPython():
      return
    self.__analyzed_key__ = (id(editor), editor.document().revision())
    name = editor.getPath() or editor.getTitle()
    unit = editor.getIndentUnit()
    analysis = CodeAnalysis.analyze(
        editor.toPlainText(), name, self.getSettings(),
        None if unit == '\t' else len(unit))
    editor.setAnalysis(analysis)
    self._showAnalysis(analysis)

  def _prepareEditor(self, editor: CodeEditor) -> None:
    """Makes a new editor ready: its actions and its style."""
    editor.setDefinitionAction(self._goToDefinitionAt)
    editor.setEscapeAction(self._escape)
    editor.setAcceptAction(self._noteAccepted)
    self._giveSuggestionKeys(editor)
    editor.setZoomAction(self.zoom)
    editor.setEnvironment(self.__environment_index__)
    editor.setRootsAction(lambda: self._findImportRoots(editor))
    editor.setTemplateSource(lambda: LiveTemplates.collect(
        self.getSettings().get('liveTemplates')))
    editor.applySettings(self.getSettings())
    editor.applyStyle()
    editor.applyColors()
    path = editor.getPath()
    if path is not None and len(editor.getFamily()) == 1:
      kept = self.__kept_marks__
      editor.getBookmarks().setLines(
          line - 1 for line in kept['bookmarks'].get(path, ()))
      editor.setBreakpointLines(kept['breakpoints'].get(path, ()),
                                kept['settings'].get(path))
    editor.setBreakpointAction(self._noteBreakpoints)
    editor.setBreakpointEditAction(self._askBreakpoint)
    self._giveTests(editor)

  def _giveTests(self, editor: CodeEditor) -> None:
    """Tells an editor the root its tests are named from, their last
    outcomes, how to run one, and the coverage of its file by the last
    run that measured it."""
    index = self.__window_index__
    editor.setTestRoot(index.getRoot() if index is not None else None)
    editor.setTestOutcomes(self.__test_outcomes__ or {})
    editor.setRunTestAction(lambda identity, coverage: self.runTests(
        [identity], coverage))
    results, path = self.__coverage_results__, editor.getPath()
    if results is not None and path is not None and not (
        editor.isModified()):
      editor.setCoverage(
          results.findCoverageMarks(path),
          lambda line, path=path: results.describeLine(path, line))

  def _escape(self) -> None:
    """Escape in the editor closes the find bar."""
    if self.__find_bar__.isVisible():
      self.__find_bar__.closeBar()

  def _askToClose(self, editor: CodeEditor) -> bool:
    """Asks whether to save an editor before it closes; tells whether
    it may close."""
    answer = SaveQuestion.ask(self, 'Close %s' % editor.getTitle(),
                              "'%s' is not saved." % editor.getTitle(),
                              'Save', "Don't Save")
    if answer == SaveQuestion.SAVE:
      return self.saveEditor(editor)
    return answer == SaveQuestion.DROP

  def _warn(self, title: str, text: str) -> None:
    """Shows a warning."""
    QMessageBox.warning(self, title, text)

  def _notePlace(self) -> None:
    """Notes where the cursor is before a jump, to go back."""
    editor = self.getCurrent()
    if editor is not None:
      self.__window_history__.note(editor.getKey(),
                                   editor.textCursor().position())

  def _goInCurrent(self, line: int, column: int, length: int = 0) -> None:
    """Goes to a place in the editor shown."""
    editor = self.getCurrent()
    if editor is None:
      return
    self._notePlace()
    editor.goTo(line, column, length)
    editor.setFocus()

  def _goToPlace(self, place: Tuple[str, int]) -> None:
    """Goes to a place noted: a file and a position in it."""
    key, position = place
    editor = self.__window_tabs__.findKey(key)
    if editor is not None:
      self.__window_tabs__.setCurrent(editor)
    elif os.path.isfile(key):
      editor = self.openFile(key)
    if editor is None:
      return
    cursor = editor.textCursor()
    cursor.setPosition(min(position, editor.document().characterCount() - 1))
    editor.ensureShown(cursor.block())
    editor.setTextCursor(cursor)
    editor.centerCursor()
    editor.poll()

  def _planRun(self, path: str) -> Tuple[List[str], str, List[str], str]:
    """Gives how to run a file of Python: the arguments of Python, the
    folder to run in, the folders to put on the path of imports, and a
    title. A file inside a package, a folder with '__init__.py', runs as
    a module of it, 'python -m', from the folder above the package, so
    its relative imports work; any other file runs as a script in its own
    folder."""
    folder = os.path.dirname(path)
    parts = [os.path.splitext(os.path.basename(path))[0]]
    while os.path.isfile(os.path.join(folder, '__init__.py')):
      parts.insert(0, os.path.basename(folder))
      folder = os.path.dirname(folder)
    roots = [folder, self.getFolder()]
    roots += [os.path.join(root, 'src') for root in roots]
    sources = self.findSources()
    if sources is not None:
      roots.insert(2, sources)
    if len(parts) > 1:
      if parts[-1] == '__main__':
        parts.pop()
      module = '.'.join(parts)
      return ['-u', '-m', module], folder, roots, module
    return ['-u', path], folder, roots, os.path.basename(path)

  @staticmethod
  def _createEnvironment(roots: List[str]) -> Dict[str, str]:
    """Gives the environment of a run: this one, with folders put first
    on the path of imports, and Python told to write at once, in
    UTF-8."""
    environment = dict(os.environ)
    paths = []
    for root in roots:
      if os.path.isdir(root) and root not in paths:
        paths.append(root)
    if environment.get('PYTHONPATH'):
      paths.append(environment['PYTHONPATH'])
    environment['PYTHONPATH'] = os.pathsep.join(paths)
    environment['PYTHONUNBUFFERED'] = '1'
    environment['PYTHONIOENCODING'] = 'utf-8'
    return environment

  def _showPanel(self, name: str) -> None:
    """Shows a panel in front of the others in its dock."""
    dock = self.getDock(name)
    dock.show()
    dock.raise_()

  def _findModuleFile(self, module: str, level: int,
                      here: Optional[str]) -> Optional[str]:
    """Gives the file of a module of the folder open, by the folders a
    run puts on the path, or of a relative import, or None."""
    parts = module.split('.') if module else []
    bases = []
    if level and here is not None:
      base = os.path.dirname(here)
      for _ in range(level - 1):
        base = os.path.dirname(base)
      bases.append(base)
    elif here is not None:
      bases.extend(self._planRun(here)[2])
    else:
      bases.append(self.getFolder())
    for base in bases:
      stem = os.path.join(base, *parts) if parts else base
      for candidate in (stem + '.py', os.path.join(stem, '__init__.py')):
        if os.path.isfile(candidate):
          return candidate
    return None

  def _goToDefinitionAt(self, editor: CodeEditor, position: int) -> None:
    """Goes to where the name at a position is defined: in the file, in
    the module it is imported from, or anywhere in the folder."""
    found = editor.getWordAt(position)
    if found is None:
      self.say('No name at the cursor.')
      return
    ritual = self._findRitualAt(editor, position)
    if ritual is not None and self.getRituals() is not None:
      path = editor.getPath() or ''
      self._goToRitualName(ritual, RitualFinder.guessPart(path), (
          'cute' if path.endswith(('.cpp', '.mm')) else 'ritual'))
      return
    word = found[2]
    analysis = editor.getParsedAnalysis() or editor.getAnalysis()
    block = editor.document().findBlock(position)
    line = block.blockNumber() + 1
    column = TextUnits.fromUnits(block.text(), found[0] - block.position())
    if analysis is not None and any(
        place[0] == line and place[1] == column
        for place in analysis.getDefinitions(word)) and (
        word not in analysis.getImports()):
      self.showUsages(editor, word, found[0])
      return
    if analysis is not None and word in analysis.getImports():
      place = self._findImportedPlace(editor, word)
      if place is not None:
        self.openAt(*place)
        return
    if analysis is not None:
      places = [p for p in analysis.getDefinitions(word) if p[0] != line]
      if places:
        self._goInCurrent(places[0][0], places[0][1], len(word))
        return
    symbols = self.getIndex().findSymbols(word)
    if len(symbols) == 1:
      self.openAt(symbols[0][2], symbols[0][3])
    elif symbols:
      self.__window_picker__.showPicker(
          'Definitions of %s' % word,
          lambda text: self._describeSymbols(symbols, text),
          lambda row: self.openAt(*row.getPayload()))
    else:
      self.say("No definition of '%s' found." % word)

  def _getRoots(self, editor: CodeEditor) -> List[str]:
    """Gives the folders a run of an editor's file puts on the path, or
    the folder open for a file not saved yet."""
    here = editor.getPath()
    if here is None:
      return [self.getFolder()]
    return self._planRun(here)[2]

  def _findImportRoots(self, editor: CodeEditor) -> List[str]:
    """Gives the folders the imports of an editor's file are found in,
    none before a folder is open."""
    if self.__window_index__ is None:
      return []
    return self._getRoots(editor)

  def _findImportedPlace(self, editor: CodeEditor, word: str
                         ) -> Optional[Tuple[str, int]]:
    """Gives the file and line that define a name an import of an
    editor's file brings, through the imports that bring it on, in the
    folder open or installed; the module's file for a module; or
    None."""
    analysis = editor.getParsedAnalysis() or editor.getAnalysis()
    if analysis is None or word not in analysis.getImports():
      return None
    module, name, level = analysis.getImports()[word]
    here, roots = editor.getPath(), self._getRoots(editor)
    target = SignatureFinder.findModule(module, level, here, roots)
    if name is not None and target is not None:
      place = SignatureFinder.findPlace(target, name, roots)
      if place is not None:
        return place
    if name is not None:
      module = '%s.%s' % (module, name) if module else name
      found = SignatureFinder.findModule(module, level, here, roots)
      target = found or target
    return None if target is None else (target, 1)

  def describeName(self, editor: CodeEditor, position: int
                   ) -> Optional[str]:
    """Gives the rich text of the tip of the class or function whose
    name is at a position of an editor: what it accepts, see
    'SignatureFinder', where it is, and its doc; or None for another
    name, or one not found."""
    found = editor.getWordAt(position)
    if found is None:
      return None
    ritual = self._findRitualAt(editor, position)
    if ritual is not None and self.getRituals() is not None:
      return RitualFacts.writeTip(RitualFacts.collect(
          self.getRituals(), self.getScrolls(), ritual,
          RitualFinder.guessPart(editor.getPath())), ritual)
    described, place = self._findDescribed(editor, found[2])
    if described is None:
      return None
    return SignatureFinder.describeHtml(described, place)

  def _findDescribed(self, editor: CodeEditor, word: str
                     ) -> Tuple[Optional[Dict[str, Any]], str]:
    """Gives what 'SignatureFinder' tells of the class or function of
    a name, from an import of an editor's file, a definition in it, the
    builtins or the files of the folder, and where it is; None and ''
    for a name not found."""
    analysis = editor.getParsedAnalysis() or editor.getAnalysis()
    index = self.__window_index__
    described, place = None, ''
    if analysis is not None and word in analysis.getImports():
      where = self._findImportedPlace(editor, word)
      if where is not None:
        described = SignatureFinder.describe(where[0], word if (
            analysis.getImports()[word][1] is None) else (
            analysis.getImports()[word][1]), where[1])
        place = '%s:%d' % (self._showPath(where[0]), where[1])
    elif analysis is not None and analysis.getDefinitions(word):
      for line, _ in analysis.getDefinitions(word):
        described = SignatureFinder.describe(
            editor.getPath() or '', word, line, editor.toPlainText())
        if described is not None:
          place = '%s:%d' % (editor.getTitle(), line)
          break
    elif DocFinder.findBuiltin(word) is not None:
      head, doc, _ = DocFinder.findBuiltin(word)
      described = {'head': head, 'signatures': [], 'line': None,
                   'doc': doc.strip().split('\n\n')[0]}
      place = 'built in'
    elif index is not None:
      for symbol in index.findSymbols(word):
        described = SignatureFinder.describe(symbol[2], word, symbol[3])
        if described is not None:
          place = '%s:%d' % (index.getRelative(symbol[2]), symbol[3])
          break
    return described, place

  def showParameterInfo(self) -> None:
    """Shows, in a tip over the call the cursor is inside, what its
    function accepts, the parameter of the argument at the cursor bold;
    see 'CallFinder'."""
    editor = self.getCurrent()
    if editor is None or not editor.isPython():
      return
    text = editor.toPlainText()
    place = TextUnits.fromUnits(text, editor.textCursor().position())
    call = CallFinder.findCall(text, place)
    if call is None:
      self.say('The cursor is in no call.')
      return
    name, index, word, opened = call
    described, _ = self._findDescribed(editor, name)
    if described is None:
      #  A method of a class of the file, which the definitions of the
      #  file at its top do not hold; the line being written, a call not
      #  closed yet, read as 'pass', so the rest parses.
      lines = text.split('\n')
      number = text.count('\n', 0, place)
      line = lines[number]
      lines[number] = line[:len(line) - len(line.lstrip())] + 'pass'
      described = SignatureFinder.describe(editor.getPath() or '', name,
                                           None, '\n'.join(lines))
    signatures = [] if described is None else described['signatures']
    if described is not None and not signatures and '(' in (
        described['head']):
      signatures = [described['head']]
    if not signatures:
      self.say("What '%s' accepts is not found." % name)
      return
    shown = CallFinder.writeHtml(signatures, index, word)
    cursor = editor.textCursor()
    cursor.setPosition(TextUnits.toUnits(text, opened))
    point = editor.viewport().mapToGlobal(editor.cursorRect(
        cursor).bottomLeft())
    self.__parameter_info__ = shown
    QToolTip.showText(point, shown, editor)

  def getHierarchyDialog(self) -> HierarchyDialog:
    """Gives the window of the hierarchies, made once."""
    if self.__hierarchy_dialog__ is None:
      dialog = HierarchyDialog(self)
      dialog.setOpenAction(lambda path, line: self.openAt(path, line))
      self.__hierarchy_dialog__ = dialog
    return self.__hierarchy_dialog__

  def _readProjectTexts(self, editor: CodeEditor) -> Dict[str, str]:
    """Gives the texts of the files of Python of the folder, an
    editor's as it has it, for the hierarchies."""
    texts = self._readTexts('')
    if editor.getPath() is not None and editor.isPython():
      texts[os.path.abspath(editor.getPath())] = editor.toPlainText()
    return texts

  def _findHierarchyName(self, editor: CodeEditor, names: List[str],
                         classes: bool) -> Optional[str]:
    """Gives the name at the cursor where it is one of the names
    given, else the class, or function, the cursor is in."""
    found = editor.getWordAt(editor.textCursor().position())
    if found is not None and found[2] in names:
      return found[2]
    return HierarchyFinder.findEnclosing(
        editor.toPlainText(), editor.textCursor().blockNumber() + 1,
        classes)

  def showTypeHierarchy(self) -> None:
    """Shows the parents and the children of the class at the cursor,
    or the class it is in; see 'HierarchyFinder'."""
    editor = self.getCurrent()
    if editor is None or not editor.isPython():
      return
    texts = self._readProjectTexts(editor)
    names = [one[0] for one in HierarchyFinder.readClasses(texts)]
    name = self._findHierarchyName(editor, names, True)
    if name is None:
      self.say('The cursor is on no class, nor in one.')
      return
    here = None if editor.getPath() is None else os.path.abspath(
        editor.getPath())
    try:
      rows = HierarchyFinder.writeTypeRows(texts, name, here)
    except ValueError as refusal:
      self.say(str(refusal))
      return
    dialog = self.getHierarchyDialog()
    dialog.showRows('Type Hierarchy', "The hierarchy of the class '%s'" %
                    name, rows)
    dialog.show()
    dialog.raise_()

  def showCallHierarchy(self) -> None:
    """Shows who calls the function at the cursor, or the function it
    is in, and who calls those; see 'HierarchyFinder'."""
    editor = self.getCurrent()
    if editor is None or not editor.isPython():
      return
    texts = self._readProjectTexts(editor)
    analysis = editor.getParsedAnalysis() or editor.getAnalysis()
    names = [] if analysis is None else list(analysis.getNames())
    found = editor.getWordAt(editor.textCursor().position())
    word = None if found is None else found[2]
    if word is not None and HierarchyFinder.findCallers(texts, word):
      names.append(word)
    name = self._findHierarchyName(editor, names, False)
    if name is None:
      self.say('The cursor is on no function, nor in one.')
      return
    dialog = self.getHierarchyDialog()
    dialog.showRows('Call Hierarchy', "Who calls '%s'" % name,
                    HierarchyFinder.writeCallRows(texts, name))
    dialog.show()
    dialog.raise_()

  def getParameterInfo(self) -> Optional[str]:
    """Gives the rich text Parameter Info showed last, or None."""
    return self.__parameter_info__

  def _showPath(self, path: str) -> str:
    """Gives a path from the folder open, or as it is when outside it."""
    folder = self.__window_index__ and self.getFolder()
    if folder and os.path.abspath(path).startswith(
        os.path.abspath(folder) + os.sep):
      return os.path.relpath(path, folder)
    return path

  def _tickHover(self, editor: CodeEditor, now: float) -> None:
    """Shows the tip of the class or function the mouse rests on, once
    it rested for the delay of the settings."""
    settings = self.getSettings()
    spot = editor.getHover()
    if spot is None or not settings.get('hoverDocs') or (
        now - spot[2] < settings.get('hoverDelay') / 1000.0):
      return
    editor.markHoverShown()
    text = self.describeName(editor, spot[0])
    if text is None:
      return
    problems = ''.join('<span style="color:#ff6b6b">%s</span><br>' % (
        html.escape(message)) for message in spot[3])
    QToolTip.showText(spot[1], problems + text, editor)

  def showUsages(self, editor: CodeEditor, word: str,
                 position: int) -> None:
    """Shows, in a small window under a name, the places of the files of
    Python of the folder that use it, as they are found; the one chosen
    opens. The place at the position is left out."""
    if self.__window_index__ is None:
      return
    block = editor.document().findBlock(position)
    skipped = (editor.getPath(), block.blockNumber() + 1,
               TextUnits.fromUnits(block.text(),
                                   position - block.position()))
    files = [path for path in self.getIndex().getFiles()
             if path.endswith('.py')]
    search = FileSearch(files, NameSearch(word))
    self.__usage_search__ = search
    index = self.getIndex()

    def provide(text: str) -> List[Row]:
      """Gives the rows of the usages found so far that match a text."""
      rows = []
      for hit in search.getHits():
        if (hit.getPath(), hit.getLine(), hit.getColumn()) == skipped:
          continue
        where = '%s:%d' % (index.getRelative(hit.getPath()), hit.getLine())
        shown = hit.getText().strip()
        if text and text.lower() not in (shown + ' ' + where).lower():
          continue
        rows.append(Row(shown, where, ('U', 'cyan'), (
            hit.getPath(), hit.getLine(), hit.getColumn(),
            hit.getLength())))
      return rows

    self.__usage_provider__ = provide
    cursor = editor.textCursor()
    cursor.setPosition(position)
    point = editor.viewport().mapToGlobal(
        editor.cursorRect(cursor).bottomLeft())
    self.__usage_count__ = -1
    self.__window_picker__.showPicker(
        'Usages of %s' % word, provide,
        lambda row: self.openAt(*row.getPayload()), place=point)
    self._tickUsages()

  def _tickUsages(self) -> None:
    """Searches on for the usages shown, and shows those found."""
    search = self.__usage_search__
    picker = self.__window_picker__
    if search is None:
      return
    if not picker.isVisible() or (
        picker.getProvider() is not self.__usage_provider__):
      self.__usage_search__ = None
      return
    if not search.isDone():
      search.step(0.03)
    count = len(search.getHits())
    if count != self.__usage_count__:
      self.__usage_count__ = count
      picker.refresh()
    if search.isDone():
      self.say('%d usage%s found in %d files.' % (
          max(count - 1, 0), '' if count == 2 else 's',
          search.getSearched()))
      self.__usage_search__ = None

  def _describeSymbols(self, symbols: List[Tuple[str, str, str, int]],
                       text: str) -> List[Row]:
    """Gives the rows of symbols that match a text, the best first."""
    badges = {'class': ('C', 'cyan'), 'function': ('f', 'blue'),
              'method': ('m', 'blue')}
    index = self.getIndex()
    scored = []
    for name, kind, path, line in symbols:
      score = FuzzyMatch.score(text, name)
      if score is None:
        continue
      scored.append((-score[0], name, Row(
          name, '%s:%d' % (index.getRelative(path), line), badges[kind],
          (path, line), places=score[1])))
    scored.sort(key=lambda item: item[:2])
    return [row for _, _, row in scored[:200]]

  def _findFiles(self, text: str) -> List[Row]:
    """Gives the rows of the files of the folder that match a text, the
    best first; the files opened last when nothing is typed."""
    index = self.getIndex()
    if not text:
      recent = [p for p in self.getSession().getRecentFiles()
                if os.path.isfile(p)]
      return [self._describeFile(path, ()) for path in recent]
    pattern = FuzzyMatch.createFilter(text)
    scored = []
    for path in index.getFiles():
      name = os.path.basename(path)
      if pattern.search(name):
        score = FuzzyMatch.score(text, name)
        if score is not None:
          scored.append((-score[0], len(path), path, score[1]))
          continue
      relative = index.getRelative(path)
      if pattern.search(relative):
        score = FuzzyMatch.score(text, relative)
        if score is not None:
          scored.append((40 - score[0], len(path), path, ()))
    scored.sort(key=lambda item: item[:3])
    return [self._describeFile(path, places)
            for _, _, path, places in scored[:200]]

  def _describeFile(self, path: str, places: Any) -> Row:
    """Gives the row of a file: its name and its folder."""
    index = self.getIndex()
    folder = os.path.dirname(index.getRelative(path))
    badge = ('P', 'green') if path.endswith('.py') else ('F', 'muted')
    return Row(os.path.basename(path), folder or '.', badge, path,
               places=places)

  def _findActions(self, text: str) -> List[Row]:
    """Gives the rows of the commands that match a text."""
    scored = []
    for name, command in self.__window_commands__.items():
      score = FuzzyMatch.score(text, name)
      if score is None:
        continue
      keys = command.shortcut().toString()
      scored.append((-score[0], name, Row(name.rstrip('.'), keys,
                                          ('A', 'violet'), command,
                                          places=score[1])))
    scored.sort(key=lambda item: item[:2])
    return [row for _, _, row in scored]

  def _rebuildRecent(self) -> None:
    """Fills the menu of folders opened before."""
    menu = self.__recent_menu__
    menu.clear()
    self.__recent_commands__ = []
    for folder in self.getSession().getRecentFolders():
      command = Command(folder, menu)
      command.setAction(lambda folder=folder: self.openFolder(folder))
      menu.addAction(command)
      self.__recent_commands__.append(command)

  def _checkDisk(self) -> None:
    """Reads again the files changed on the disk and not here; asks
    about those changed in both places."""
    for editor in self.__window_tabs__.getEditors():
      path = editor.getPath()
      if path is None or not editor.isChangedOnDisk():
        continue
      if not os.path.exists(path):
        if path not in self.__asked_paths__:
          self.__asked_paths__.add(path)
          self.say("'%s' is gone from the disk." % os.path.basename(path))
        continue
      if not editor.isModified():
        editor.reloadFile()
        self.say("Read '%s' again: it changed on the disk." % (
            os.path.basename(path)))
        continue
      if path in self.__asked_paths__:
        continue
      self.__asked_paths__.add(path)
      box = QMessageBox(self)
      box.setIcon(QMessageBox.Icon.Question)
      box.setWindowTitle('Changed on Disk')
      box.setText("'%s' changed on the disk, and here." % (
          os.path.basename(path)))
      Role = QMessageBox.ButtonRole
      box.addButton('Read from Disk', Role.DestructiveRole)
      keep = box.addButton('Keep Mine', Role.RejectRole)
      box.setDefaultButton(keep)
      box.setEscapeButton(keep)
      box.exec()
      if box.clickedButton() is not None and box.buttonRole(
          box.clickedButton()) is Role.DestructiveRole:
        editor.reloadFile()

  def _saveSession(self) -> None:
    """Writes what to remember: the files open and where."""
    session = self.getSession()
    files = [(editor.getPath(), editor.textCursor().position())
             for editor in self.__window_tabs__.getEditors()
             if editor.getPath() is not None]
    current = self.getCurrent()
    session.setFiles(files, None if current is None else current.getPath())
    record = self.__window_tabs__.getRecord()
    session.setSplit(record if len(record['groups']) > 1 else None)
    if self.__layout_ready__:
      session.setLayout(self._readLayout())
    session.setFontSize(CodeStyle.getFontSize())
    session.setBreakpoints(self.collectMarks('breakpoints'))
    session.setBreakpointSettings(self.collectBreakpointSettings())
    session.setWatches(self.__debug_panel__.getWatches())
    session.setBookmarks(self.collectMarks('bookmarks'))
    try:
      session.save()
    except OSError as refusal:
      self._warn('Session', 'CutiePy could not write %s: %s' % (
          session.getPath(), refusal))

  def _refreshChanges(self, editor: CodeEditor) -> None:
    """Finds the changes of an editor's file since git's last commit."""
    self.__changes_due__ = None
    path = editor.getPath()
    committed = None if path is None else GitChanges.readCommitted(path)
    if committed is None:
      editor.setChanges(None)
      return
    editor.setChanges(GitChanges(committed,
                                 editor.toPlainText().split('\n')))

  def _applyAiSettings(self, settings: IdeSettings) -> None:
    """Gives the settings of the completion by a language model to what
    asks it."""
    if self.__window_ai__ is None:
      return
    if settings.get('aiMode') == 'external':
      self.__window_ai__.setServer(settings.get('aiServer'),
                                   settings.get('aiModel'))
    self.__window_ai__.setMaxTokens(settings.get('aiMaxTokens'))

  def _tickAi(self, editor: CodeEditor, now: float) -> None:
    """One look at the completion by a language model: an answer come
    is offered in the editor, if the editor is as it was when asked; and
    once typing stops for a while, at the end of a line, the model is
    asked. The model found, or why none is, shows in the status bar."""
    settings = self.getSettings()
    self._judgeAccepted(now)
    runtime = self.getAiRuntime()
    if not settings.get('aiComplete'):
      if runtime.isRunning():
        runtime.stop()
      self._showAi(None, '')
      return
    ai = self.getAi()
    if settings.get('aiMode') == 'managed':
      runtime.setChoice(settings.get('aiManagedModel'),
                        settings.get('aiGpu'))
      state, detail = runtime.poll()
      if state != 'ready':
        self._showRuntime(state, detail)
        return
      ai.setServer(runtime.getServer(), runtime.getModel(),
                   runtime.getApiKey())
      model = runtime.getModel()
      if runtime.isLight() and model != ManagedPins.CPU_MODEL and (
          self.__light_told__ != model):
        self.__light_told__ = model
        self.say('%s runs on the processor here, which is slow for it: '
                 'without a GPU, %s is recommended (Settings, AI '
                 'Completion).' % (model, ManagedPins.CPU_MODEL))
    else:
      if runtime.isRunning():
        runtime.stop()
      ai.setServer(settings.get('aiServer'), settings.get('aiModel'))
    answer = ai.poll()
    here = (id(editor), editor.document().revision(),
            editor.textCursor().position())
    if answer is not None:
      state, tag, text = answer
      if state == 'done' and tag == here and text.strip():
        editor.setSuggestion(text)
      elif state == 'retry':
        #  Too long for the model: asked again, with less history.
        self.__ai_asked__ = None
        if tag == 'warm':
          self.__ai_warmed__ = None
      elif state == 'failed' and self.__ai_told__ != text:
        self.__ai_told__ = text
        self.say('AI completion: %s' % text)
    model = ai.getModel()
    if model is None and not ai.getDownReason() and (
        settings.get('aiMode') == 'managed'):
      #  Ready, but not yet asked for its model: loading still.
      self._showRuntime('starting', 'Asking the server for its model')
    else:
      self._showAi(model, ai.getDownReason())
    if model is not None and not ai.isWaiting() and (
        self.__ai_warmed__ != (ai.getServer(), model)):
      self._warmAi(editor)
      return
    typed = self.__ai_typed_at__
    if model is None or ai.isWaiting() or typed is None or (
        now - typed < settings.get('aiDelay') / 1000.0):
      return
    cursor = editor.textCursor()
    if here == self.__ai_asked__ or cursor.hasSelection() or (
        editor.isCompleting() or editor.getSuggestion() is not None):
      return
    block = cursor.block()
    if block.text()[cursor.positionInBlock():].strip():
      #  Only at the end of a line: a suggestion drawn in the middle of
      #  one would cover the text after the cursor.
      return
    text = editor.toPlainText()
    place = self._findIndex(text, cursor.position())
    sizeBefore, sizeAfter, tokens, limit = self.findAiShape()
    before, after = AiCompletion.cutWindow(text, place, sizeBefore,
                                           sizeAfter)
    if ai.ask(before, after, here, self.findHistory(),
              editor.getPath() or '', tokens, 0, limit):
      self.__ai_asked__ = here

  def _warmAi(self, editor: CodeEditor) -> None:
    """Asks the model once, as soon as it is found, about the code at
    the cursor, the answer dropped: the server reads the library of what
    the user kept and the code into its cache before the user types, as
    comp1337 does at the start. One token is asked: the reading is what
    counts; and it may take 'AiCompletion.WARM_TIMEOUT', as reading the
    whole library without a GPU takes a while."""
    ai = self.getAi()
    self.__ai_warmed__ = (ai.getServer(), ai.getModel())
    self.__ai_reading__ = True
    text = editor.toPlainText()
    place = self._findIndex(text, editor.textCursor().position())
    sizeBefore, sizeAfter = self.findAiShape()[:2]
    before, after = AiCompletion.cutWindow(text, place, sizeBefore,
                                           sizeAfter)
    ai.ask(before, after, 'warm', self.findHistory(),
           editor.getPath() or '', 1, AiCompletion.WARM_TIMEOUT)

  def _noteAccepted(self, editor: CodeEditor, start: int, end: int,
                    text: str, continued: bool) -> None:
    """A suggestion of the model was taken, or a part of it: where it
    stands is followed through the edits after, and after 'aiKeepSeconds'
    it is judged; see '_judgeAccepted'. A part that goes on a suggestion
    partly taken before joins it, as one suggestion taken, while that is
    not judged yet."""
    if not self.getSettings().get('aiLearn'):
      return
    whole = editor.toPlainText()
    if continued:
      for one in reversed(self.__ai_pending__ or []):
        if one['editor'] is editor:
          tracker = one['tracker']
          tracker.setPosition(tracker.selectionStart())
          tracker.setPosition(end, QTextCursor.MoveMode.KeepAnchor)
          one['offered'] += text
          one['after'] = whole[self._findIndex(whole, end):]
          one['at'] = time.perf_counter()
          return
    tracker = QTextCursor(editor.document())
    tracker.setPosition(start)
    tracker.setPosition(end, QTextCursor.MoveMode.KeepAnchor)
    #  What is typed right after it is no part of it.
    tracker.setKeepPositionOnInsert(True)
    pending = self.__ai_pending__ or []
    pending.append(dict(
        editor=editor, tracker=tracker, offered=text,
        before=whole[:self._findIndex(whole, start)],
        after=whole[self._findIndex(whole, end):],
        at=time.perf_counter(), path=editor.getPath(),
        model=self.getAi().getModel()))
    self.__ai_pending__ = pending

  def _judgeAccepted(self, now: float) -> None:
    """Judges each suggestion taken 'aiKeepSeconds' ago: kept, when
    what stands where it was put is it, or it changed a little; erased,
    when it was undone or deleted, or changed past knowing; and has the
    memory remember it. One whose editor was closed is let go."""
    pending = self.__ai_pending__
    if not pending:
      return
    wait = self.getSettings().get('aiKeepSeconds')
    editors = self.__window_tabs__.getViews()
    waiting = []
    for one in pending:
      if now - one['at'] < wait:
        waiting.append(one)
        continue
      if one['editor'] not in editors:
        continue
      stood = one['tracker'].selectedText().replace('\u2029', '\n')
      likeness = difflib.SequenceMatcher(None, one['offered'], stood).ratio()
      outcome = 'kept' if stood.strip() and likeness >= 0.5 else 'erased'
      try:
        self.getAiMemory().record(
            outcome, one['path'], one['model'], one['before'],
            one['offered'], stood if outcome == 'kept' else '',
            one['after'])
      except OSError as refusal:
        self.say('The suggestion taken cannot be remembered: %s' % refusal)
    self.__ai_pending__ = waiting

  def _showRuntime(self, state: str, detail: str) -> None:
    """Shows in the status bar what the server CutiePy runs itself
    does while it is not ready, and tells once in the status bar when
    it needs a download or failed."""
    label = self.__status_labels__['ai']
    model = self.getAiRuntime().getModel()
    if state == 'missing':
      text, tip = 'AI: \u2193', (
          'AI completion needs llama-server and %s: %s. Nothing is '
          'downloaded until you ask: Code, Download AI Model, or the '
          'settings, Ctrl+Alt+S.' % (model, detail))
      told = tip
    elif state == 'downloading':
      text, tip, told = 'AI: downloading', (
          'Downloading llama-server and %s: %s.' % (model, detail)), None
    elif state == 'starting':
      text, tip, told = 'AI: loading', 'Loading %s: %s.' % (
          model, detail), None
    else:
      text, tip = 'AI: %s' % self.getShrug(), (
          'No model to offer code: %s' % detail)
      told = 'AI completion: %s' % detail
    self._setStatus('ai', text)
    if label.toolTip() != tip:
      label.setToolTip(tip)
    if state == 'downloading':
      done, total = self.getAiRuntime().getDownloadShare()
      self._showAiProgress((done // 1000000, max(1, total // 1000000)))
      self.__ai_progress__.setFormat('%p%')
    elif state == 'starting':
      self._showAiProgress((0, 0))
    else:
      self._showAiProgress(None)
    if told is not None and self.__ai_told__ != told:
      self.__ai_told__ = told
      self.say(told)

  def downloadAiModel(self) -> None:
    """Downloads llama-server and the model the settings choose, for Cute
    IDE to run itself; the status bar shows how far it is."""
    settings = self.getSettings()
    runtime = self.getAiRuntime()
    model = settings.get('aiManagedModel')
    if runtime.isDownloading():
      self.say('The language model is being downloaded already.')
      return
    try:
      pending = runtime.countPending(model)
      if not pending:
        self.say('%s is downloaded already.' % model)
        return
      runtime.download(model)
    except ValueError as refusal:
      self._warn('Download AI Model', str(refusal))
      return
    self.say('Downloading llama-server and %s: %d MB.' % (
        model, -(-pending // 1000000)))

  def _showAi(self, model: Optional[str], why: str) -> None:
    """Shows in the status bar the model asked for code, or, where none
    is found to ask, a shrug, and why in its tip; nothing while the
    completion is off or the server is still being found."""
    label = self.__status_labels__['ai']
    reading = model is not None and self.__ai_warmed__ == (
        self.getAi().getServer(), model) and self.getAi().isWaiting() and (
            self.__ai_reading__)
    if not reading:
      self.__ai_reading__ = False
    self._showAiProgress((0, 0) if reading else None)
    if reading:
      self._setStatus('ai', 'AI: reading the code')
      tip = ('%s reads the code and the suggestions kept into its cache, '
             'once, before it offers code.' % model)
    elif model is not None:
      self._setStatus('ai', 'AI: %s' % model)
      tip = 'Code is offered by %s, at %s.' % (model,
                                               self.getAi().getServer())
      if self.isAiLight():
        tip += (' It runs light, on the processor: %d threads, below '
                'your other programs, small questions.' % (
                    AiRuntime.findThreads()))
        if self.getAiRuntime().getModel() != ManagedPins.CPU_MODEL:
          tip += (' Without a GPU, %s is recommended: about a second a '
                  'key.' % ManagedPins.CPU_MODEL)
      if self.getSettings().get('aiLearn'):
        tip += (' It is shown the suggestions you kept before each '
                'question: %d kept so far.' % (
                    self.getAiMemory().countKept()))
    elif why:
      self._setStatus('ai', 'AI: %s' % self.getShrug())
      tip = ('No model to offer code: %s. The server, %s, is asked again '
             'every minute; see the settings, Ctrl+Alt+S.' % (
                 why, self.getAi().getServer()))
    else:
      self._setStatus('ai', '')
      tip = ''
    if label.toolTip() != tip:
      label.setToolTip(tip)

  @staticmethod
  def _findIndex(text: str, units: int) -> int:
    """Gives the index in a text of Python of a place Qt counts in its
    units of 16 bits."""
    if text.isascii():
      return units
    count = 0
    for index, letter in enumerate(text):
      if count >= units:
        return index
      count += 2 if ord(letter) > 0xFFFF else 1
    return len(text)

  def showDiffWithHead(self) -> None:
    """Shows what differs between the file shown, as the editor has it,
    and git's last commit."""
    editor = self.getCurrent()
    path = None if editor is None else editor.getPath()
    committed = None if path is None else GitChanges.readCommitted(path)
    if committed is None:
      self.say('git has no commit of this file.')
      return
    now = editor.toPlainText()
    lines = difflib.unified_diff(
        '\n'.join(committed).splitlines(True), now.splitlines(True),
        'HEAD', 'in the editor')
    text = ''.join(
        line if line.endswith('\n') else line + '\n' for line in lines)
    if not text:
      self.say("'%s' has no changes since git's last commit." % (
          editor.getTitle()))
      return
    dialog = DiffDialog(self)
    dialog.setWindowTitle('Diff with HEAD')
    dialog.setTitle("'%s' against git's last commit, HEAD" % (
        editor.getTitle()))
    dialog.setDiff(text)
    dialog.exec()
    dialog.deleteLater()

  def _showBranch(self) -> None:
    """Shows the branch of git of the folder open, if it is in a
    repository."""
    if self.__window_index__ is None:
      return
    branch = GitChanges.readBranch(self.getFolder())
    self._setStatus('branch', '' if branch is None else 'git: %s' % branch)

  def _showStop(self, path: Optional[str], line: int) -> None:
    """Shows the line the program debugged stopped at, in its editor;
    or, without a path, that it goes on."""
    known = self.__debug_editor__
    if known is not None and known in self.__window_tabs__.getViews():
      known.setExecutionLine(None)
      self.__debug_editor__ = None
    if path is None or not os.path.isfile(path):
      return
    self.openAt(path, line)
    editor = self.__window_tabs__.findEditor(path)
    if editor is not None:
      editor.setExecutionLine(line - 1)
      self.__debug_editor__ = editor

  def _runSaveActions(self, editor: CodeEditor, path: str) -> List[str]:
    """Runs the actions on save of the settings on an editor about to be
    saved at a path; gives what to say of what was done, and of what was
    not."""
    settings = self.getSettings()
    year = time.localtime().tm_year
    actions = SaveActions(settings, '', year)
    if not actions.isWanted():
      return []
    if settings.get('noticeOnSave'):
      actions = SaveActions(settings, SaveActions.findAuthor(path), year)
    python = path.endswith(CodeEditor.PYTHON_SUFFIXES)
    text, done, refused = actions.apply(editor.toPlainText(), path, python)
    if text != editor.toPlainText():
      editor.replaceText(text)
      editor.applySettings(settings)
      editor.poll()
    said = []
    if done:
      said.append('First %s.' % ', '.join(done))
    said.extend(refused)
    return said

  def _noteActive(self, active: bool) -> None:
    """Notes whether CutiePy has the focus; when it loses it to another
    program, the files changed are saved, if the settings say so."""
    was = self.__was_active__
    self.__was_active__ = active
    if was and not active and self.getSettings().get('autoSaveFocus'):
      self.autoSave()

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  OPTIONAL METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  REQUIRED METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  PARENT METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def timerEvent(self, event: QTimerEvent) -> None:
    """Asks what changed; see the class."""
    if self.__window_busy__:
      return
    self.__window_busy__ = True
    try:
      self._tick()
    finally:
      self.__window_busy__ = False

  def _tick(self) -> None:
    """One look at what changed."""
    now = time.perf_counter()
    editor = self.getCurrent()
    tabs = self.__window_tabs__
    if editor is not None:
      changed = editor.poll()
      key = (id(editor), editor.document().revision())
      seen = self.__seen_key__
      if changed or (seen is not None and seen[0] == key[0] and (
          seen != key)):
        self.__analysis_due__ = now + self.PAUSE
        self.__changes_due__ = now + self.PAUSE
        self.__edited_at__ = now
        self.__ai_typed_at__ = now
      self.__seen_key__ = key
      due = self.__analysis_due__
      if due is not None and now >= due and key != self.__analyzed_key__:
        self._analyze(editor)
      elif due is not None and key == self.__analyzed_key__:
        self.__analysis_due__ = None
      if self.__changes_due__ is not None and now >= self.__changes_due__:
        self._refreshChanges(editor)
      self._showPlace()
      line = editor.getCursorPlace()[0]
      self.__structure_panel__.follow(line)
      self.__window_crumbs__.setCrumbs(Breadcrumbs.findCrumbs(
          editor.getTitle(), editor.getParsedAnalysis() or (
              editor.getAnalysis()), line))
      self._tickAi(editor, now)
      self._tickHover(editor, now)
    else:
      self.__window_crumbs__.setCrumbs([])
    for shown in tabs.getShown():
      if shown is not editor:
        shown.poll()
        self._tickHover(shown, now)
    self._tickUsages()
    tabs.updateTitles()
    self.__find_bar__.refresh()
    if self.__window_index__ is not None:
      index = self.__window_index__
      if not index.isDone():
        index.step(0.012)
      self._setStatus('index', index.describe())
    settings = self.getSettings()
    edited = self.__edited_at__
    if edited is not None and settings.get('autoSaveIdle') and (
        now - edited >= settings.get('autoSaveSeconds')):
      self.__edited_at__ = None
      self.autoSave()
    self._noteActive(QApplication.applicationState()
                     is Qt.ApplicationState.ApplicationActive)
    if now - self.__disk_checked__ > 2.0:
      self.__disk_checked__ = now
      self._checkDisk()
      if editor is not None:
        self._refreshChanges(editor)
      self._showBranch()
      self._refreshGit()

  def closeEvent(self, event: QCloseEvent) -> None:
    """Asks to save what is not saved, stops the programs running, and
    writes the session."""
    unsaved = [e for e in self.__window_tabs__.getEditors()
               if e.isModified()]
    if unsaved:
      if len(unsaved) == 1:
        text = "'%s' is not saved." % unsaved[0].getTitle()
      else:
        text = '%d files are not saved.' % len(unsaved)
      answer = SaveQuestion.ask(self, 'Exit', text, 'Save All and Exit',
                                'Exit Without Saving')
      if answer == SaveQuestion.CANCEL:
        event.ignore()
        return
      if answer == SaveQuestion.SAVE:
        for editor in unsaved:
          if not self.saveEditor(editor):
            event.ignore()
            return
    self.__run_panel__.stop()
    self.__debug_panel__.stop()
    self.__console_panel__.stop()
    self.__terminal_panel__.stop()
    self.__chat_panel__.stop()
    if self.__chat_runtime__ is not None:
      self.__chat_runtime__.cancelDownload()
      self.__chat_runtime__.stop()
    if self.__ai_runtime__ is not None:
      self.__ai_runtime__.cancelDownload()
      self.__ai_runtime__.stop()
    if self.__window_index__ is not None:
      self._saveSession()
    if self.__timer_id__ is not None:
      self.killTimer(self.__timer_id__)
      self.__timer_id__ = None
    event.accept()

  def dragEnterEvent(self, event: QDragEnterEvent) -> None:
    """Takes a drag of files."""
    if event.mimeData().hasUrls():
      event.acceptProposedAction()

  def dragMoveEvent(self, event: QDragEnterEvent) -> None:
    """Takes a drag of files over the window."""
    if event.mimeData().hasUrls():
      event.acceptProposedAction()

  def dropEvent(self, event: QDropEvent) -> None:
    """Opens the files dropped, or the folder."""
    for url in event.mimeData().urls():
      path = url.toLocalFile()
      if os.path.isdir(path):
        self.openFolder(path)
      elif os.path.isfile(path):
        self.openFile(path)
    event.acceptProposedAction()

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  PUBLIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def openFolder(self, folder: str, restore: bool = False) -> bool:
    """Opens a folder, the files open before closed, asking to save
    them; with 'restore', opens the files of the session again. Tells
    whether it opened."""
    folder = os.path.abspath(folder)
    if not os.path.isdir(folder):
      self._warn('Open Folder', "'%s' is not a folder." % folder)
      return False
    tabs = self.__window_tabs__
    if self.__window_index__ is not None:
      for editor in tabs.getViews():
        if not tabs.closeEditor(editor):
          return False
      self._saveSession()
    session = self.getSession()
    GitChanges.forget()
    self.__window_index__ = ProjectIndex(folder)
    self.__project_tree__.setRoot(folder)
    self._loadProject(folder)
    self.__git_panel__.setFolder(folder)
    self._showGitInTree()
    self.setWindowTitle('%s - CutiePy' % os.path.basename(folder))
    split = session.getSplit() if restore else None
    if split is not None:
      tabs.setRecord(split, self._openQuietly)
    elif restore:
      for path, position in session.getFiles():
        if not os.path.isfile(path):
          continue
        editor = self.openFile(path)
        if editor is not None:
          self._goToPlace((path, position))
      current = session.getCurrent()
      if current is not None and tabs.findEditor(current) is not None:
        tabs.setCurrent(tabs.findEditor(current))
    session.setFolder(folder)
    self._rebuildRecent()
    self._saveSession()
    self._showBranch()
    return True

  def _restoreLayout(self) -> None:
    """Puts the panels and the window as the session saved them: which
    panels are shown, where and how large, and the window's size and
    place; with none saved, the panels of 'SHOWN_PANELS' are shown."""
    layout = self.getSession().getLayout()
    if layout is None:
      return
    state, geometry = (QByteArray.fromBase64(QByteArray(layout[key]))
                       for key in ('state', 'geometry'))
    restored = self.restoreState(state)
    self.layout().activate()
    if not restored or not self.restoreGeometry(geometry):
      self.say('The panels are as at first: the layout the session '
               'kept could not be read.')

  def _readLayout(self) -> Dict[str, str]:
    """Gives the panels and the window as Qt saves them, each as base64
    text, as the session keeps them."""
    return {'state': bytes(self.saveState().toBase64()).decode(),
            'geometry': bytes(self.saveGeometry().toBase64()).decode()}

  def setCloseProjectAction(self, action: Callable[[], bool]) -> None:
    """Sets the function Close Project calls, which closes the window
    and shows the start window, see 'IdeLauncher'."""
    self.__close_project_action__ = action

  def closeProject(self) -> None:
    """Closes the project, as the function of 'setCloseProjectAction'
    does; without one, closes the window."""
    if self.__close_project_action__ is not None:
      self.__close_project_action__()
    else:
      self.close()

  def restoreSession(self, folder: Optional[str] = None) -> None:
    """Lays out the panels as the session kept them, see
    '_restoreLayout'; opens a folder, or the folder of the session, or
    the folder Python runs in, with its files open when it is the folder
    of the session; and starts the Console when it is shown."""
    session = self.getSession()
    self._restoreLayout()
    self.__layout_ready__ = True
    chosen = folder or session.getFolder() or os.getcwd()
    if not os.path.isdir(chosen):
      chosen = os.getcwd()
    same = session.getFolder() is not None and os.path.abspath(
        chosen) == os.path.abspath(session.getFolder())
    self.openFolder(chosen, same)
    if not self.getDock('Console').isHidden() and (
        not self.__console_started__):
      self.restartConsole()

  def openFile(self, path: str) -> Optional[CodeEditor]:
    """Shows a file in an editor, opening it if it is not; gives the
    editor, or None when it cannot be read."""
    try:
      editor = self.__window_tabs__.openFile(path)
    except (OSError, UnicodeDecodeError) as refusal:
      self._warn('Open File', "CutiePy cannot open '%s': %s" % (
          path, refusal))
      return None
    self.getSession().noteFile(editor.getPath())
    self.__project_tree__.selectPath(editor.getPath())
    return editor

  def _openQuietly(self, path: str) -> Optional[CodeEditor]:
    """Opens a file the session had open, or None when it is gone."""
    return self.openFile(path) if os.path.isfile(path) else None

  def openAt(self, path: str, line: int, column: int = 0,
             length: int = 0) -> None:
    """Opens a file at a line and column, a length selected after it."""
    if not os.path.isabs(path):
      path = os.path.join(self.getFolder(), path)
    self._notePlace()
    editor = self.openFile(path)
    if editor is not None:
      editor.goTo(line, column, length)
      editor.setFocus()

  def newFile(self) -> None:
    """Opens an editor of a new file."""
    self.__window_tabs__.newFile()

  def openFileDialog(self) -> None:
    """Asks for a file and opens it."""
    path = QFileDialog.getOpenFileName(self, 'Open File', self.getFolder())
    if path:
      self.openFile(path)

  def _loadProject(self, folder: str) -> None:
    """Reads the project of a folder, see 'ProjectFile'; a project file
    CutiePy cannot read is told, and the project guessed instead."""
    try:
      project = ProjectFile.load(folder)
    except ValueError as refusal:
      self._warn('Project', '%s The project is guessed from its files '
                 'until Project Structure saves it anew.' % refusal)
      project = ProjectFile(folder)
      project.guess()
    self.__window_project__ = project
    self.__python_told__ = None
    self.__project_tree__.setProject(project)
    self.__environment_index__ = EnvironmentIndex(folder)
    for editor in self.__window_tabs__.getEditors():
      editor.setEnvironment(self.__environment_index__)
    self.refreshEnvironment()
    self._showProjectProblems()

  def _showProjectProblems(self, tell: bool = False) -> None:
    """Shows in the status bar, in red, what the project needs and
    lacks, as its license; with 'tell', says it too."""
    project = self.__window_project__
    missing = project.findMissing() if project is not None else []
    label = self.__status_labels__['project']
    if not missing:
      self._setStatus('project', '')
      label.setToolTip('')
      return
    names = ', '.join(role.getPath() for role in missing)
    self._setStatus('project', 'No %s' % names)
    label.setStyleSheet('color: %s; font-weight: bold' % Theme.getColor(
        'red').name())
    words = ('The project needs %s: File > Project Structure, '
             'Ctrl+Alt+Shift+P, makes it.' % ', '.join(
                 '%s (%s)' % (role.getLabel(), role.getPath())
                 for role in missing))
    label.setToolTip(words)
    if tell:
      self.say(words)

  def _markRole(self, key: str, path: Optional[str]) -> None:
    """Marks a path for a role of the project, or takes the mark away
    for None, and keeps it in the project file."""
    project = self.__window_project__
    if project is None:
      return
    try:
      if path is None:
        project.clearRole(key)
      else:
        project.markRole(key, path)
      project.save()
    except (ValueError, KeyError, OSError) as refusal:
      self._warn('Mark As', str(refusal))
    self._showProjectProblems()

  def openProjectStructure(self) -> None:
    """Shows the structure of the project, see 'ProjectDialog'; keeps
    what it changed, and makes the environment where it asks to."""
    project = self.__window_project__
    if project is None:
      self.say('Open a folder first.')
      return
    dialog = ProjectDialog(project, self)
    dialog.exec()
    if not dialog.isAccepted():
      self.__project_tree__.viewport().update()
      self._showProjectProblems()
      return
    project.setRecord(dialog.getProject().getRecord())
    try:
      project.save()
    except OSError as refusal:
      self._warn('Project Structure', 'The project file cannot be '
                 'written: %s' % refusal)
    self.__python_told__ = None
    self.__project_tree__.setProject(project)
    self._showProjectProblems()
    if dialog.isSetupAsked():
      self.setUpEnvironment()

  def setUpEnvironment(self) -> None:
    """Makes or updates the environment of the project in the panel
    Run, see 'EnvironmentManager.planSetup'."""
    project = self.__window_project__
    if project is None:
      self.say('Open a folder first.')
      return
    try:
      steps = EnvironmentManager.planSetup(project)
    except ValueError as refusal:
      self._warn('Set Up Environment', str(refusal))
      return
    if not steps:
      self.say('The environment is made, and nothing is to install.')
      return
    program, arguments = EnvironmentManager.writeCommand(steps)
    self._showPanel('Run')
    try:
      self.__run_panel__.run(program, arguments, project.getRoot(),
                             dict(os.environ), 'Set up the environment')
    except OSError as refusal:
      self._warn('Set Up Environment', str(refusal))
    self.__python_told__ = None

  def getGitPanel(self) -> GitPanel:
    """Gives the panel Git."""
    return self.__git_panel__

  def openUrl(self, url: str) -> None:
    """Opens a page in the browser of the system."""
    QDesktopServices.openUrl(QUrl(url))

  def _findRepository(self, tell: bool = True) -> Optional[GitRepository]:
    """Gives the repository of the folder open; where there is none,
    says so with 'tell', and gives None."""
    git = self.__git_panel__
    git.refresh()
    repository = git.getRepository()
    if repository is None and tell:
      self.say('The folder is in no repository of git: Git > Create Git '
               'Repository makes one.')
    return repository

  def resolveConflicts(self) -> None:
    """Resolves the conflicts a merge of git left: the file in conflict,
    or one chosen of them, in a 'MergeDialog'."""
    repository = self._findRepository()
    if repository is None:
      return
    try:
      conflicts = repository.readConflicts()
    except OSError as refusal:
      self._warn('Resolve Conflicts', str(refusal))
      return
    if not conflicts:
      self.say('No file is in conflict.')
    elif len(conflicts) == 1:
      self._resolveFile(repository, conflicts[0])
    else:
      rows = [Row(os.path.basename(path), self._showPath(path),
                  ('U', 'red'), path) for path in conflicts]
      self.__window_picker__.showPicker(
          'Files in conflict', lambda text: [
              row for row in rows if text.lower() in row.getDetail()
              .lower()], lambda row: self._resolveFile(
              repository, row.getPayload()))

  def _resolveFile(self, repository: GitRepository, path: str) -> None:
    """Shows the conflicts of one file to resolve, and writes what is
    accepted."""
    versions = [repository.readStage(path, stage) or '' for stage in (
        1, 2, 3)]
    dialog = MergeDialog(self._showPath(path), *versions, parent=self)
    if dialog.exec():
      self.applyMerge(repository, path, dialog.getResult())

  def applyMerge(self, repository: GitRepository, path: str,
                 text: str) -> None:
    """Writes the result of resolving a file, through its editor where
    it is open, and stages it, the conflict resolved, unless markers of
    a conflict are still in it."""
    editor = self.__window_tabs__.findEditor(path)
    try:
      if editor is not None:
        editor.replaceText(text)
        if not self.saveEditor(editor, False):
          return
      else:
        with open(path, 'w', encoding='utf-8') as file:
          file.write(text)
    except OSError as refusal:
      self._warn('Resolve Conflicts', str(refusal))
      return
    if '<<<<<<< ' in text or '>>>>>>> ' in text:
      self.say('%s is written; markers of a conflict are still in it, so '
               'it is not staged.' % os.path.basename(path))
      return
    try:
      repository.stage([path])
    except OSError as refusal:
      self._warn('Resolve Conflicts', str(refusal))
      return
    self._refreshGit()
    self.say('%s is resolved and staged.' % os.path.basename(path))

  def _refreshGit(self) -> None:
    """Reads the repository anew for the panel Git and the colors of the
    tree of files, and follows a clone running."""
    pending = self.__pending_clone__
    if pending is not None and not self.__run_panel__.isRunning():
      self.__pending_clone__ = None
      if os.path.isdir(os.path.join(pending, '.git')):
        self.openFolder(pending)
        self.say('Cloned into %s.' % pending)
        return
      self.say('The clone did not finish: see the panel Run.')
    if self.__window_index__ is None:
      return
    self.__git_panel__.refresh()
    self._showGitInTree()
    self.refreshEnvironment()

  def _showGitInTree(self) -> None:
    """Gives the tree of files the changes git tells, to draw."""
    repository = self.__git_panel__.getRepository()
    states = {}
    if repository is not None:
      top = repository.getTop()
      for state in self.__git_panel__.getStates():
        path = os.path.normpath(os.path.join(top, state.getPath()))
        states[path] = state.getKind()
    tree = self.__project_tree__
    if tree.getModel().setGitStates(states):
      tree.viewport().update()

  def _runGit(self, command: List[str], title: str) -> None:
    """Runs a command that reaches a remote, as git or gh, in the panel
    Run, at the top of the repository."""
    repository = self._findRepository(False)
    folder = repository.getTop() if repository else self.getFolder()
    self._showPanel('Run')
    try:
      self.__run_panel__.run(command[0], command[1:], folder,
                             GitRepository.findNetworkEnvironment(), title)
    except OSError as refusal:
      self._warn(title, str(refusal))

  def _showDiffText(self, title: str, text: str) -> None:
    """Shows the text of a diff in a dialog."""
    dialog = DiffDialog(self)
    dialog.setTitle(title)
    dialog.setDiff(text or '(no changes)')
    dialog.exec()

  def showCommit(self) -> None:
    """Shows the panel Git at its changes, the message ready to type."""
    self._showPanel('Git')
    git = self.__git_panel__
    git.refresh()
    if git.isRepository():
      git.getMessageField().setFocus()

  def showLog(self) -> None:
    """Shows the panel Git at its log."""
    self._showPanel('Git')
    self.__git_panel__.refresh()

  def pushBranch(self) -> None:
    """Pushes the branch checked out, in the panel Run; one that follows
    none is pushed to a branch of its name, which it then follows."""
    repository = self._findRepository()
    if repository is None:
      return
    try:
      command = repository.planPush()
    except (ValueError, OSError) as refusal:
      self._warn('Push', str(refusal))
      return
    self._runGit(command, 'git push')

  def pullBranch(self) -> None:
    """Brings the branch up to the one it follows, in the panel Run."""
    if self._findRepository() is not None:
      self.__git_panel__.pull()

  def fetchRemotes(self) -> None:
    """Fetches every remote, in the panel Run."""
    if self._findRepository() is not None:
      self.__git_panel__.fetch()

  def newBranch(self) -> None:
    """Asks for the name of a branch, makes it and switches to it."""
    repository = self._findRepository()
    if repository is None:
      return
    name, ok = QInputDialog.getText(self, 'New Branch', 'Name:')
    name = name.strip()
    if not ok or not name:
      return
    try:
      repository.createBranch(name)
    except OSError as refusal:
      self._warn('New Branch', str(refusal))
      return
    self._afterGit('Switched to the new branch %s.' % name)

  def switchBranch(self) -> None:
    """Asks for a branch, local or of a remote, and switches to it."""
    repository = self._findRepository()
    if repository is None:
      return
    local, remote = repository.readBranches()
    names = local + remote
    if not names:
      self.say('The repository has no branch yet: commit first.')
      return
    current = repository.readBranch()
    name, ok = QInputDialog.getItem(
        self, 'Switch Branch', 'Branch:', names,
        names.index(current) if current in names else 0, False)
    if not ok or not name or name == current:
      return
    try:
      repository.switchBranch(name)
    except OSError as refusal:
      self._warn('Switch Branch', str(refusal))
      return
    self._afterGit('Switched to %s.' % name)

  def deleteBranch(self) -> None:
    """Asks for a local branch, not the one checked out, and deletes
    it; one not merged after asking again."""
    repository = self._findRepository()
    if repository is None:
      return
    current = repository.readBranch()
    names = [name for name in repository.readBranches()[0]
             if name != current]
    if not names:
      self.say('There is no other local branch to delete.')
      return
    name, ok = QInputDialog.getItem(self, 'Delete Branch', 'Branch:',
                                    names, 0, False)
    if not ok or not name:
      return
    try:
      repository.deleteBranch(name)
    except OSError as refusal:
      answer = QMessageBox.question(
          self, 'Delete Branch', '%s\n\nDelete it anyway, its commits '
          'not merged lost?' % refusal)
      if answer != QMessageBox.StandardButton.Yes:
        return
      try:
        repository.deleteBranch(name, True)
      except OSError as again:
        self._warn('Delete Branch', str(again))
        return
    self._afterGit('Deleted the branch %s.' % name)

  def addRemote(self) -> None:
    """Asks for the name and the address of a remote, and adds it."""
    repository = self._findRepository()
    if repository is None:
      return
    name, ok = QInputDialog.getText(self, 'Add Remote', 'Name:',
                                    text='origin')
    if not ok or not name.strip():
      return
    url, ok = QInputDialog.getText(
        self, 'Add Remote', 'Address, as https://github.com/you/name.git '
        'or git@github.com:you/name.git:')
    if not ok or not url.strip():
      return
    try:
      repository.addRemote(name.strip(), url.strip())
    except OSError as refusal:
      self._warn('Add Remote', str(refusal))
      return
    self._afterGit('Added the remote %s: Git > Push sends the branch to '
                   'it.' % name.strip())

  def _afterGit(self, words: str) -> None:
    """Reads the repository anew after a change, and says what was
    done."""
    self.__git_panel__.refresh()
    self._showGitInTree()
    self._showBranch()
    for editor in self.__window_tabs__.getEditors():
      self._refreshChanges(editor)
    self.say(words)

  def createRepository(self) -> None:
    """Makes a repository of git in the folder open, with the file of
    what git ignores the project has, made where it lacks one."""
    if self.__window_index__ is None:
      self.say('Open a folder first.')
      return
    if not GitRepository.hasGit():
      self._warn('Create Git Repository', 'git is not installed: '
                 'https://git-scm.com/downloads.')
      return
    folder = self.getFolder()
    if GitRepository.findTop(folder) is not None:
      self.say('The folder is in a repository already.')
      return
    project = self.__window_project__
    try:
      if project is not None:
        ProjectTemplates.makeFile(project.findRolePath('gitignore'),
                                  'gitignore', os.path.basename(folder))
      GitRepository.init(folder)
    except OSError as refusal:
      self._warn('Create Git Repository', str(refusal))
      return
    self._afterGit('Made a repository of git, of the branch main.')

  def getFromVersionControl(self) -> None:
    """Asks for the address of a repository and a folder to put it in,
    clones it in the panel Run, and opens it once cloned."""
    if not GitRepository.hasGit():
      self._warn('Get from Version Control', 'git is not installed: '
                 'https://git-scm.com/downloads.')
      return
    url, ok = QInputDialog.getText(
        self, 'Get from Version Control', 'Address of the repository:')
    url = url.strip()
    if not ok or not url:
      return
    read = GitHost.readAddress(url)
    name = os.path.basename(read[1] if read else url.rstrip('/'))
    if name.endswith('.git'):
      name = name[:-4]
    place = QFileDialog.getExistingDirectory(
        self, 'Clone Into', os.path.dirname(self.getFolder()) if (
            self.__window_index__ is not None) else os.path.expanduser(
                '~'))
    if not place:
      return
    target = os.path.join(place, name or 'repository')
    if os.path.exists(target):
      self._warn('Get from Version Control', "'%s' is there already."
                 % target)
      return
    self.__pending_clone__ = target
    self._showPanel('Run')
    command = GitRepository.planClone(url, target)
    try:
      self.__run_panel__.run(command[0], command[1:], place,
                             GitRepository.findNetworkEnvironment(),
                             'git clone')
    except OSError as refusal:
      self.__pending_clone__ = None
      self._warn('Get from Version Control', str(refusal))

  def _findRemote(self, repository: GitRepository
                  ) -> Optional[Tuple[str, str]]:
    """Gives the remote the branch follows, else 'origin', else the
    first, with its address; None where there is none, said."""
    remotes = repository.readRemotes()
    if not remotes:
      self.say('The repository has no remote: Git > Add Remote, or '
               'Create Repository on GitHub.')
      return None
    tracking = repository.readTracking()
    name = tracking[0].split('/', 1)[0] if tracking else None
    if name not in remotes:
      name = 'origin' if 'origin' in remotes else sorted(remotes)[0]
    return name, remotes[name]

  def openOnHost(self) -> None:
    """Opens the page of the branch on the host of its remote."""
    repository = self._findRepository()
    found = None if repository is None else self._findRemote(repository)
    if found is None:
      return
    branch = repository.readBranch()
    url = GitHost.findBranchUrl(found[1], branch) if branch else (
        GitHost.findWebUrl(found[1]))
    if url is None:
      self.say("The remote %s is no host's: %s." % found)
      return
    self.openUrl(url)

  def createPullRequest(self) -> None:
    """Asks for the branch to be merged: by gh on GitHub where it is
    installed, else on the page of the host, in the browser."""
    repository = self._findRepository()
    found = None if repository is None else self._findRemote(repository)
    if found is None:
      return
    branch = repository.readBranch()
    if branch is None:
      self.say('HEAD is detached: switch to a branch first.')
      return
    if repository.readTracking() is None:
      self.say('Push the branch first, Git > Push: the host has it not.')
      return
    if GitHost.hasGh() and GitHost.findName(found[1]) == 'GitHub':
      self._runGit(GitHost.planPullRequest(), 'gh pr create')
      return
    url = GitHost.findRequestUrl(found[1], branch)
    if url is None:
      self.say("The remote %s is no host's: %s." % found)
      return
    self.openUrl(url)

  def createOnGitHub(self) -> None:
    """Makes a repository on GitHub of the project and pushes to it, by
    gh; without gh, opens GitHub's page that makes one."""
    repository = self._findRepository()
    if repository is None:
      return
    if 'origin' in repository.readRemotes():
      self.say('The repository has a remote origin already.')
      return
    if not GitHost.hasGh():
      self.openUrl(GitHost.NEW_REPOSITORY)
      self.say('Make the repository on the page, then Git > Add Remote '
               'with its address, and Git > Push. With GitHub\'s program '
               'gh installed and signed in, CutiePy does it all.')
      return
    if not repository.hasCommits():
      self.say('Commit first: GitHub is given the commits there are.')
      return
    choice, ok = QInputDialog.getItem(
        self, 'Create Repository on GitHub', 'Who may see it:',
        ['Private', 'Public'], 0, False)
    if not ok:
      return
    name = os.path.basename(repository.getTop())
    self._runGit(GitHost.planCreateRepository(name, choice == 'Private'),
                 'gh repo create')

  def openFolderDialog(self) -> None:
    """Asks for a folder and opens it."""
    folder = QFileDialog.getExistingDirectory(self, 'Open Folder',
                                              self.getFolder())
    if folder:
      self.openFolder(folder)

  def saveEditor(self, editor: CodeEditor, actions: bool = True,
                 auto: bool = False) -> bool:
    """
    Saves an editor, asking for a path when it has none; tells whether
    it is saved.

    The actions on save run first, unless told not to, and only then is
    it asked whether there is anything to save: a file with no changes
    that the actions change, as one that needs a reformat, is written,
    and one they leave as it is, is not. An auto-save runs no actions,
    leaves a file with no path, and tells of a failure in the status bar.
    """
    if editor.getPath() is None:
      if auto:
        return False
      return self.saveEditorAs(editor, actions)
    said = []
    if actions and not auto:
      said = self._runSaveActions(editor, editor.getPath())
    if not editor.isModified():
      if not auto:
        self.say(' '.join(["'%s' has no changes to save." % (
            editor.getTitle())] + said))
      return True
    self._keepVersion(editor, editor.getPath(), None)
    try:
      editor.saveFile()
    except OSError as refusal:
      if auto:
        self.say('Auto-save could not save %s: %s' % (editor.getPath(),
                                                       refusal))
        return False
      self._warn('Save', 'CutiePy cannot save %s: %s' % (editor.getPath(),
                                                          refusal))
      return False
    self._keepVersion(editor, editor.getPath(), 'auto-save' if auto else (
        'save'))
    if editor.getPath().endswith('.py'):
      self.getIndex().noteFile(editor.getPath())
    self._refreshChanges(editor)
    self.__window_tabs__.updateTitles()
    if not auto:
      self.say(' '.join(["Saved '%s'." % editor.getTitle()] + said))
    return True

  def saveEditorAs(self, editor: CodeEditor, actions: bool = True) -> bool:
    """Asks for a path and saves an editor there, first running the
    actions on save, unless told not to; tells whether it saved."""
    start = editor.getPath() or os.path.join(self.getFolder(),
                                             editor.getTitle() + '.py')
    path = QFileDialog.getSaveFileName(self, 'Save As', start)
    if not path:
      return False
    said = self._runSaveActions(editor, path) if actions else []
    self._keepVersion(editor, path, None)
    try:
      editor.saveFile(path)
    except OSError as refusal:
      self._warn('Save As', 'CutiePy cannot save %s: %s' % (path, refusal))
      return False
    self._keepVersion(editor, path, 'save')
    self.__window_tabs__.renameKey(editor)
    self.getIndex().noteCreated(editor.getPath())
    self.getSession().noteFile(editor.getPath())
    self.say(' '.join(["Saved '%s'." % editor.getTitle()] + said))
    return True

  def save(self) -> None:
    """Saves the editor shown, its actions on save first, even when it
    has no changes; see 'saveEditor'."""
    editor = self.getCurrent()
    if editor is not None:
      self.saveEditor(editor)

  def saveAs(self) -> None:
    """Saves the editor shown somewhere else."""
    editor = self.getCurrent()
    if editor is not None:
      self.saveEditorAs(editor)

  def saveAll(self) -> None:
    """Saves every editor, each its actions on save first, even one with
    no changes, which is written only if they changed it; see
    'saveEditor'. A file not saved yet with nothing in it is left."""
    written = unchanged = 0
    for editor in self.__window_tabs__.getEditors():
      path = editor.getPath()
      if path is None and not editor.isModified():
        continue
      stamp = None if path is None else CodeEditor.readStamp(path)
      if not self.saveEditor(editor):
        return
      if stamp is None or CodeEditor.readStamp(editor.getPath()) != stamp:
        written += 1
      else:
        unchanged += 1
    self.say('Saved all: %d written, %d with no changes.' % (written,
                                                             unchanged))

  def closeCurrent(self) -> None:
    """Closes the editor shown, asking first if it is not saved."""
    editor = self.getCurrent()
    if editor is not None:
      self.__window_tabs__.closeEditor(editor)

  def closeOthers(self) -> None:
    """Closes the other tabs of the group of the editor shown, asking
    first of those not saved."""
    editor = self.getCurrent()
    if editor is not None:
      self.__window_tabs__.closeOthers(editor)

  def closeAll(self) -> None:
    """Closes every tab of every group, asking first of the files not
    saved; stops at the first the user keeps."""
    tabs = self.__window_tabs__
    for editor in tabs.getViews():
      if not tabs.closeEditor(editor):
        return

  def splitEditor(self, orientation: str) -> None:
    """Shows the file shown again in a new group, at the right of its
    group or under it, by 'right' or 'down'."""
    if self.__window_tabs__.split(orientation) is None:
      self.say('No file is open to split.')

  def splitAndMove(self, orientation: str) -> None:
    """Moves the file shown into a new group, at the right of its group
    or under it, by 'right' or 'down'."""
    if not self.__window_tabs__.splitAndMove(orientation):
      self.say('Split and Move needs another tab in the group.')

  def moveToOpposite(self) -> None:
    """Moves the file shown into the next group."""
    if not self.__window_tabs__.moveToOpposite():
      self.say('Move to Opposite Group needs two groups.')

  def unsplit(self) -> None:
    """Moves the tabs of the active group into the one next to it."""
    if not self.__window_tabs__.unsplit():
      self.say('The editors are not split.')

  def unsplitAll(self) -> None:
    """Moves every tab into one group."""
    if not self.__window_tabs__.unsplitAll():
      self.say('The editors are not split.')

  def _showTabMenu(self, editor: CodeEditor, point: QPoint) -> None:
    """Shows the menu of a tab clicked by the right button, its editor
    shown: the commands that close tabs and split the editors."""
    menu = self.__tab_menu__
    if menu is None:
      menu = Menu(self)
      commands = self.__window_commands__
      for name in ('Close Tab', 'Close Other Tabs', 'Close All Tabs', '',
                   'Split Right', 'Split Down', 'Split and Move Right',
                   'Split and Move Down', 'Move to Opposite Group',
                   'Unsplit', 'Unsplit All', '', 'Select in Project'):
        if name:
          menu.addAction(commands[name])
        else:
          menu.addSeparator()
      self.__tab_menu__ = menu
    split = len(self.__window_tabs__.getGroups()) > 1
    for name in ('Move to Opposite Group', 'Unsplit', 'Unsplit All'):
      self.__window_commands__[name].setEnabled(split)
    menu.exec(point)
    for name in ('Move to Opposite Group', 'Unsplit', 'Unsplit All'):
      self.__window_commands__[name].setEnabled(True)

  def openFind(self, replace: bool) -> None:
    """Opens the find bar, with the replacement or without."""
    if self.getCurrent() is not None:
      self.__find_bar__.openBar(replace)

  def findInFiles(self, replacing: bool = False) -> None:
    """Shows Find in Files, with the text selected to find; with the
    field of what to put in its place too, for Replace in Files."""
    finder = self.__find_panel__
    finder.setReplaceMode(replacing)
    editor = self.getCurrent()
    self._showPanel('Find')
    if editor is not None:
      chosen = editor.getSelectedText()
      if chosen and '\n' not in chosen:
        finder.setQuery(chosen)
        finder.start()
    finder.focusQuery()

  def replaceInFiles(self) -> None:
    """Shows Replace in Files: Find in Files with the field of what to
    put in place of each place found."""
    self.findInFiles(True)

  def _replaceInFiles(self, search: TextSearch, replacement: str,
                      paths: List[str]) -> None:
    """Replaces each place a search finds in the files it found in:
    in the editors of the files open, as one step to undo each; in the
    files closed, on the disk, a version kept in the local history
    first. Then searches again, to show what is left."""
    try:
      FileReplacer.checkReplacement(search, replacement)
    except ValueError as refusal:
      self._warn('Replace in Files', str(refusal))
      return
    total, files = 0, 0
    for path in paths:
      editor = self.__window_tabs__.findEditor(path)
      try:
        if editor is not None:
          text, count = FileReplacer.replaceText(
              editor.toPlainText(), search, replacement)
          if count:
            editor.replaceText(text)
            editor.poll()
        else:
          with open(path, encoding='utf-8') as file:
            old = file.read()
          text, count = FileReplacer.replaceText(old, search, replacement)
          if count:
            self.getLocalHistory().record(path, old, 'disk')
            with open(path, 'w', encoding='utf-8') as file:
              file.write(text)
      except (OSError, UnicodeDecodeError) as refusal:
        self._warn('Replace in Files', 'Nothing was replaced in %s: %s' % (
            path, refusal))
        continue
      if count:
        total, files = total + count, files + 1
    self.say('Replaced %d place%s in %d file%s.' % (
        total, '' if total == 1 else 's', files, '' if files == 1 else 's'))
    self.__find_panel__.start()

  def findTodos(self) -> None:
    """Finds the TODO and FIXME notes of every file."""
    finder = self.__find_panel__
    finder.setQuery(r'\b(TODO|FIXME)\b', True)
    self._showPanel('Find')
    finder.start()

  def renameName(self) -> None:
    """Renames the name at the cursor: in the file alone where no other
    file of the folder has it, asking for the new name; else across the
    folder, showing every place first, see 'RenameDialog'."""
    editor = self.getCurrent()
    if editor is None or not editor.isPython():
      return
    found = editor.getWordAt(editor.textCursor().position())
    if found is None:
      self.say('No name at the cursor to rename.')
      return
    old = found[2]
    places = self.findRenamePlaces(editor, old)
    if editor.getPath() is not None and any(
        place['path'] != editor.getPath() for place in places):
      dialog = RenameDialog(old, places, self.getFolder(), self)
      dialog.setPlaceAction(lambda path, line, column: self.openAt(
          path, line, column, len(old)))
      if dialog.exec():
        self.applyRename(old, dialog.getNewName(), dialog.getChosen())
      return
    new, ok = QInputDialog.getText(self, 'Rename', "New name of '%s':" % old,
                                   text=old)
    new = new.strip()
    if not ok or new == old:
      return
    if not new.isidentifier() or keyword.iskeyword(new):
      self._warn('Rename', "'%s' is not a name in Python." % new)
      return
    try:
      count = editor.renameName(old, new)
    except (tokenize.TokenError, SyntaxError) as refusal:
      self._warn('Rename', 'The file is not whole Python yet: %s' % refusal)
      return
    editor.poll()
    self.say("Renamed '%s' to '%s' in %d places." % (old, new, count))

  def _readTexts(self, name: str) -> Dict[str, str]:
    """Gives the texts of the files of Python of the folder that hold a
    word, those open as their editors have them, the others as on the
    disk."""
    texts, opened = {}, {}
    for editor in self.__window_tabs__.getEditors():
      if editor.getPath() is not None and editor.isPython():
        opened[os.path.abspath(editor.getPath())] = editor.toPlainText()
    files = [] if self.__window_index__ is None else [
        path for path in self.getIndex().getFiles() if path.endswith('.py')]
    for path in set(files) | set(opened):
      path = os.path.abspath(path)
      if path in opened:
        text = opened[path]
      else:
        try:
          with open(path, encoding='utf-8') as file:
            text = file.read()
        except (OSError, UnicodeDecodeError):
          continue
      if name in text:
        texts[path] = text
    return texts

  def findRenamePlaces(self, editor: CodeEditor, old: str
                       ) -> List[Dict[str, Any]]:
    """Gives every place of a name in the files of Python of the folder,
    with whether a rename from an editor's file should change it; see
    'ProjectRename'."""
    texts = self._readTexts(old)
    here = os.path.abspath(editor.getPath()) if editor.getPath() else ''
    texts[here] = editor.toPlainText()
    return ProjectRename.findPlaces(texts, old, here)

  def applyRename(self, old: str, new: str,
                  places: List[Dict[str, Any]]) -> None:
    """Gives the places chosen of a name the new name: in the editors of
    the files open, as one step to undo each; in the files closed, on
    the disk, a version kept in the local history first."""
    if not new.isidentifier() or keyword.iskeyword(new):
      self._warn('Rename', "'%s' is not a name in Python." % new)
      return
    byPath = {}
    for place in places:
      byPath.setdefault(place['path'], []).append(place)
    changed = 0
    for path, chosen in byPath.items():
      editor = self.__window_tabs__.findEditor(path)
      try:
        if editor is not None:
          text = ProjectRename.applyPlaces(editor.toPlainText(), chosen,
                                           old, new)
          editor.replaceText(text)
          editor.poll()
        else:
          with open(path, encoding='utf-8') as file:
            text = file.read()
          self.getLocalHistory().record(path, text, 'disk')
          text = ProjectRename.applyPlaces(text, chosen, old, new)
          with open(path, 'w', encoding='utf-8') as file:
            file.write(text)
      except (OSError, ValueError) as refusal:
        self._warn('Rename', "'%s' was not renamed in %s: %s" % (
            old, path, refusal))
        continue
      changed += len(chosen)
    self.say("Renamed '%s' to '%s' in %d places of %d files." % (
        old, new, changed, len(byPath)))

  def changeSignature(self, spec: Optional[str] = None) -> None:
    """Changes the parameters of the function at the cursor as written,
    asked for when not given, and its calls in the folder to match; see
    'SignatureChanger'."""
    editor = self.getCurrent()
    if editor is None or not editor.isPython() or editor.getPath() is None:
      return
    line = editor.textCursor().blockNumber() + 1
    try:
      function = SignatureChanger.readFunction(editor.toPlainText(), line)
    except ValueError as refusal:
      self.say(str(refusal))
      return
    if spec is None:
      spec, ok = QInputDialog.getText(
          self, 'Change Signature', "Parameters of '%s', 'old as new' to "
          'rename:' % function['name'], text=SignatureChanger
          .writeParameters(None, function['parameters']))
      if not ok:
        return
    here = os.path.abspath(editor.getPath())
    texts = self._readTexts(function['name'])
    texts[here] = editor.toPlainText()
    try:
      changed, count, left = SignatureChanger.change(texts, here, line,
                                                     spec)
    except ValueError as refusal:
      self._warn('Change Signature', str(refusal))
      return
    for path, text in changed.items():
      target = self.__window_tabs__.findEditor(path)
      try:
        if target is not None:
          target.replaceText(text)
          target.poll()
          continue
        with open(path, encoding='utf-8') as file:
          self.getLocalHistory().record(path, file.read(), 'disk')
        with open(path, 'w', encoding='utf-8') as file:
          file.write(text)
      except OSError as refusal:
        self._warn('Change Signature', '%s was not changed: %s' % (
            path, refusal))
    words = "Changed '%s' and %d calls." % (function['name'], count)
    if left:
      words += ' Left as they are: %s.' % ', '.join(
          '%s:%s' % (self._showPath(one.rsplit(':', 1)[0]),
                     one.rsplit(':', 1)[1]) for one in left)
    self.say(words)

  def _askName(self, title: str, text: str) -> Optional[str]:
    """Asks for a name, or gives None."""
    name, ok = QInputDialog.getText(self, title, text)
    return name.strip() if ok and name.strip() else None

  def extractVariable(self, name: Optional[str] = None) -> None:
    """Takes the expression selected out into a variable of a name,
    asked for when not given, bound on the line before; see
    'CodeExtractor'."""
    editor = self.getCurrent()
    if editor is None or not editor.isPython():
      return
    cursor = editor.textCursor()
    if not cursor.hasSelection():
      self.say('Select the expression to take out into a variable.')
      return
    if name is None:
      name = self._askName('Extract Variable', 'Name of the variable:')
      if name is None:
        return
    text = editor.toPlainText()
    start = TextUnits.fromUnits(text, cursor.selectionStart())
    end = TextUnits.fromUnits(text, cursor.selectionEnd())
    try:
      changed, place = CodeExtractor.extractVariable(text, start, end, name)
    except ValueError as refusal:
      self.say(str(refusal))
      return
    editor.replaceText(changed)
    cursor = editor.textCursor()
    cursor.setPosition(TextUnits.toUnits(changed, place))
    editor.setTextCursor(cursor)
    editor.poll()
    self.say("Took the expression out into '%s'." % name)

  def extractMethod(self, name: Optional[str] = None) -> None:
    """Takes the lines selected out into a function of a name, asked for
    when not given; see 'CodeExtractor'."""
    editor = self.getCurrent()
    if editor is None or not editor.isPython():
      return
    cursor = editor.textCursor()
    if not cursor.hasSelection():
      self.say('Select the lines to take out into a method.')
      return
    document = editor.document()
    first = document.findBlock(cursor.selectionStart()).blockNumber() + 1
    block = document.findBlock(cursor.selectionEnd())
    last = block.blockNumber() + 1
    if cursor.selectionEnd() == block.position() and last > first:
      last -= 1
    if name is None:
      name = self._askName('Extract Method', 'Name of the method:')
      if name is None:
        return
    try:
      changed, called = CodeExtractor.extractMethod(
          editor.toPlainText(), first, last, name,
          self.getSettings().getIndentUnit())
    except ValueError as refusal:
      self.say(str(refusal))
      return
    editor.replaceText(changed)
    editor.goTo(first, len(called) - len(called.lstrip()))
    editor.poll()
    self.say("Took lines %d to %d out into '%s'." % (first, last, name))

  def surroundWith(self, key: Optional[str] = None) -> None:
    """Puts the lines selected, or the line of the cursor, inside a
    statement, or the expression selected inside a call, of the shape of
    a key, chosen in a picker where none is given; see
    'CodeSurrounder'."""
    editor = self.getCurrent()
    if editor is None or not editor.isPython():
      return
    cursor = editor.textCursor()
    text = editor.toPlainText()
    start = TextUnits.fromUnits(text, cursor.selectionStart())
    end = TextUnits.fromUnits(text, cursor.selectionEnd())
    lineStart = text.rfind('\n', 0, start) + 1
    lineEnd = text.find('\n', end)
    lineEnd = len(text) if lineEnd < 0 else lineEnd
    lines = start == end or '\n' in text[start:end].rstrip('\n') or (
        text[lineStart:lineEnd].strip() == text[start:end].strip())
    if key is None:
      rows = [Row(label, payload=shape) for shape, label in
              CodeSurrounder.findLabels(lines)]

      def provide(typed: str) -> List[Row]:
        return [row for row in rows
                if typed.lower() in row.getText().lower()]

      self.__window_picker__.showPicker(
          'Surround With', provide,
          lambda row: self.surroundWith(row.getPayload()))
      return
    try:
      if lines:
        document = editor.document()
        first = document.findBlock(
            cursor.selectionStart()).blockNumber() + 1
        block = document.findBlock(cursor.selectionEnd())
        last = block.blockNumber() + 1
        if cursor.hasSelection() and last > first and (
            cursor.selectionEnd() == block.position()):
          last -= 1
        changed, (line, column, after) = CodeSurrounder.surroundLines(
            text, first, last, key, self.getSettings().getIndentUnit())
      else:
        changed, (begin, finish) = CodeSurrounder.surroundExpression(
            text, start, end, key)
        line = changed.count('\n', 0, begin) + 1
        column = begin - (changed.rfind('\n', 0, begin) + 1)
        after = column + finish - begin
    except ValueError as refusal:
      self.say(str(refusal))
      return
    editor.replaceText(changed)
    editor.goTo(line, column, after - column, False)
    editor.poll()

  def inlineVariable(self) -> None:
    """Puts the value of the variable at the cursor in place of each
    use of it, and takes its assignment away; see 'VariableInliner'."""
    editor = self.getCurrent()
    if editor is None or not editor.isPython():
      return
    line, column = editor.getCursorPlace()
    try:
      changed, count, name = VariableInliner.inline(
          editor.toPlainText(), line, column - 1)
    except ValueError as refusal:
      self.say(str(refusal))
      return
    editor.replaceText(changed)
    editor.goTo(min(line, changed.count('\n') + 1), 0, 0, False)
    editor.poll()
    self.say("Put the value of '%s' in place of %d use%s." % (
        name, count, '' if count == 1 else 's'))

  def removeUnusedImports(self) -> None:
    """Takes the imports never used out of the file shown."""
    editor = self.getCurrent()
    if editor is None or not editor.isPython():
      return
    text = editor.toPlainText()
    analysis = CodeAnalysis.analyze(text, editor.getPath() or 'x.py')
    if not analysis.isParsed():
      self.say('Python does not take the file as it is.')
      return
    edits = ImportCleaner.createEdits(text, analysis)
    if not edits:
      self.say('No imports to remove.')
      return
    editor.applyLineEdits(edits)
    editor.poll()
    self.say('Removed the unused imports of %d lines.' % len(edits))

  def findContextActions(self, editor: CodeEditor) -> List[Row]:
    """
    Gives what Alt+Enter offers at the cursor of an editor, for each
    problem an inspection found there, or on the cursor's line when none
    is under it: first its fixes, see 'QuickFixes', with Rename for a
    name that hides a built-in or reads as a digit, Remove All Unused
    Imports for an import, and the imports 'ImportFinder' finds for an
    unresolved reference; then the comments that suppress it, for its
    line, its statement, function, class or file, as 'Suppressions'
    writes them; turning its inspection off in the profile in use; and
    the settings of its inspection. Each row holds the function that
    does it.
    """
    analysis = editor.getAnalysis()
    if analysis is None or not analysis.isParsed():
      return []
    line, column = editor.getCursorPlace()
    problems = editor.getProblemsAt(line, column - 1) or [
        problem for problem in analysis.getProblems()
        if problem.getLine() == line]
    text = editor.toPlainText()
    try:
      tree = ast.parse(text)
    except SyntaxError:
      return []
    fixes, rows, seen = [], [], set()
    settings = self.getSettings()
    for problem in problems:
      key = problem.getKey()
      if key is None or key in seen:
        continue
      seen.add(key)
      for fixTitle, maker in QuickFixes.findFixes(text, problem, settings):
        fixes.append(Row(fixTitle, key, ('F', 'green'), lambda maker=(
            maker), fixTitle=fixTitle: self._applyFix(editor, maker,
                                                      fixTitle)))
      if key in ('shadowedBuiltin', 'E741'):
        fixes.append(Row('Rename...', key, ('F', 'green'),
                         lambda problem=problem: self._renameAt(
                             editor, problem)))
      if key == 'oneClassPerFile' and editor.getPath():
        fixes.append(Row('Move the Class to a File of Its Own', key,
                         ('F', 'green'), lambda problem=problem: (
                             self._moveClass(editor, problem))))
      if key == 'unusedImport':
        fixes.append(Row('Remove All Unused Imports', key, ('F', 'green'),
                         self.removeUnusedImports))
      if key == 'unresolvedReference':
        fixes.extend(self._findImportRows(editor, problem))
      title = Inspections.getEntry(key)[2]
      name = Inspections.getSuppressName(key)
      for scope, _ in Suppressions.findScopes(tree, problem):
        written = '# noqa: %s' % key if scope == 'line' else (
            '# noinspection %s' % name)
        rows.append(Row(
            'Suppress for %s' % scope, written,
            ('S', 'cyan'), lambda problem=problem, scope=scope: (
                self._suppress(editor, problem, scope))))
      rows.append(Row("Disable Inspection '%s'" % title, key,
                      ('D', 'orange'), lambda key=key: (
                          self._disableInspection(key))))
      rows.append(Row("Edit Inspection Settings of '%s'" % title, key,
                      ('E', 'violet'), lambda key=key: (
                          self.openSettings(key))))
    return fixes + rows

  def _findImportRows(self, editor: CodeEditor, problem: Problem
                      ) -> List[Row]:
    """Gives the rows of Alt+Enter that import a name no scope binds,
    each as 'ImportFinder' finds and writes it."""
    row = editor.toPlainText().split('\n')[problem.getLine() - 1]
    name = row[problem.getColumn():problem.getColumn() + problem.getLength()]
    if not name.isidentifier():
      return []
    symbols = [] if self.__window_index__ is None else (
        self.__window_index__.getSymbols())
    rows = []
    for statement in ImportFinder.findImports(
        name, editor.getPath(), symbols, self.__environment_index__):
      rows.append(Row(statement, "Import '%s'" % name, ('I', 'green'),
                      lambda statement=statement: self._applyFix(
                          editor, lambda: ImportFinder.addImport(
                              editor.toPlainText(), statement),
                          statement)))
    return rows

  def _applyFix(self, editor: CodeEditor, maker: Callable[[], str],
                title: str) -> None:
    """Puts in the text a quick fix makes, as one step to undo."""
    try:
      text = maker()
    except (ValueError, RuntimeError, SyntaxError) as refusal:
      self.say(str(refusal))
      return
    if text == editor.toPlainText():
      self.say('Nothing to change.')
      return
    editor.replaceText(text)
    editor.poll()
    self.say('%s: done.' % title)

  def _moveClass(self, editor: CodeEditor, problem: Problem) -> None:
    """Moves the class of a problem to a file of its own beside the file
    of the editor, opens the new file, and leaves the editor's file with
    what stays, as one step to undo."""
    path = editor.getPath()
    line = editor.toPlainText().split('\n')[problem.getLine() - 1]
    name = line[problem.getColumn():problem.getColumn() + (
        problem.getLength())]
    try:
      left, newPath, written = ClassMover.move(
          editor.toPlainText(), path, name,
          self.getSettings().get('maxLineLength'))
    except ValueError as refusal:
      self.say(str(refusal))
      return
    with open(newPath, 'w', encoding='utf-8') as file:
      file.write(written)
    editor.replaceText(left)
    editor.poll()
    self.openFile(newPath)
    self.say("'%s' moved to '%s'; Ctrl+Alt+O takes out the imports the "
             'file no longer needs.' % (name, os.path.basename(newPath)))

  def rewrapDocstring(self) -> None:
    """Rewraps the docstring at the cursor to the width of Code Style,
    as one step to undo."""
    editor = self.getCurrent()
    if editor is None or not editor.isPython():
      return
    line, _ = editor.getCursorPlace()
    text = HouseStyleFixes.rewrapDocstring(
        editor.toPlainText(), line, self.getSettings().get('maxLineLength'))
    if text is None:
      self.say('No docstring in triple double quotes at the cursor.')
      return
    if text == editor.toPlainText():
      self.say('The docstring is wrapped already.')
      return
    editor.replaceText(text)
    editor.poll()
    self.say('Rewrapped the docstring.')

  def _renameAt(self, editor: CodeEditor, problem: Problem) -> None:
    """Puts the cursor on the name of a problem and asks for its new
    name."""
    editor.goTo(problem.getLine(), problem.getColumn())
    self.renameName()

  def findInspectScopes(self) -> List[Row]:
    """Gives the scopes Inspect Code offers, as PyCharm's: the whole
    project, the file shown, and the folder of the file shown; each row
    holds the scope's title and its files."""
    files = self.getIndex().getFiles()
    rows = [Row('Whole Project', '%d files' % sum(
        1 for path in files if path.endswith('.py')), ('P', 'cyan'),
        ('Whole Project', files))]
    editor = self.getCurrent()
    path = None if editor is None else editor.getPath()
    if path is not None and path.endswith('.py'):
      name = os.path.basename(path)
      rows.append(Row("File '%s'" % name, '', ('F', 'cyan'),
                      ("File '%s'" % name, [path])))
      folder = os.path.dirname(path)
      inside = InspectionPanel.findFolderFiles(files, folder)
      shown = self.getIndex().getRelative(folder) or folder
      rows.append(Row("Folder '%s'" % shown, '%d files' % sum(
          1 for one in inside if one.endswith('.py')), ('D', 'cyan'),
          ("Folder '%s'" % shown, inside)))
    return rows

  def inspectCode(self) -> None:
    """Asks what to inspect, and inspects it in the panel Inspection,
    with the profile of inspections in use."""
    rows = self.findInspectScopes()

    def provide(text: str) -> List[Row]:
      return [row for row in rows if FuzzyMatch.score(
          text, row.getText()) is not None]

    self.__window_picker__.showPicker(
        'Inspect Code: %s' % self.getSettings().get('inspectionProfile'),
        provide, lambda row: self.startInspection(*row.getPayload()))

  def _findOpenText(self, path: str) -> Optional[str]:
    """Gives the text of a file open in an editor, as typed, or None
    for a file not open."""
    editor = self.__window_tabs__.findEditor(path)
    return None if editor is None else editor.toPlainText()

  def _findOpenTexts(self) -> Dict[str, str]:
    """Gives the texts of the files open in editors, as typed, by their
    paths."""
    return {editor.getPath(): editor.toPlainText()
            for editor in self.__window_tabs__.getEditors()
            if editor.getPath() is not None}

  def startInspection(self, title: str, files: List[str]) -> None:
    """Inspects files in the panel Inspection, and shows it."""
    self.__inspection_panel__.start(title, files)
    self._showPanel('Inspection')

  def showContextActions(self) -> None:
    """Shows what Alt+Enter offers at the cursor, under the cursor; see
    'findContextActions'."""
    editor = self.getCurrent()
    if editor is None or not editor.isPython():
      return
    rows = self.findContextActions(editor)
    if not rows:
      self.say('No problem at the cursor.')
      return

    def provide(text: str) -> List[Row]:
      return [row for row in rows if FuzzyMatch.score(
          text, row.getText()) is not None]

    place = editor.viewport().mapToGlobal(editor.cursorRect().bottomLeft())
    self.__window_picker__.showPicker(
        'Context Actions', provide, lambda row: row.getPayload()(),
        place=place)

  def _suppress(self, editor: CodeEditor, problem: Problem,
                scope: str) -> None:
    """Writes the comment that suppresses a problem in a scope, as one
    step to undo."""
    text = editor.toPlainText()
    try:
      edit = Suppressions.createEdit(text, ast.parse(text), problem, scope)
    except (SyntaxError, ValueError) as refusal:
      self.say(str(refusal))
      return
    editor.applyLineEdits([edit])
    editor.poll()
    self.say('Suppressed for the %s.' % scope)

  def _disableInspection(self, key: str) -> None:
    """Turns an inspection off in the profile of inspections in use."""
    settings = self.getSettings()
    name = settings.get('inspectionProfile')
    profiles = settings.get('inspectionProfiles')
    profiles[name] = Inspections.changeProfile(
        Inspections.findProfile(profiles, name), key, 'on', False)
    self.setSettings(settings.replace(inspectionProfiles=profiles))
    self.say("'%s' is off in the profile '%s'." % (
        Inspections.getEntry(key)[2], name))

  def stepProblem(self, step: int) -> None:
    """Goes to the next problem after the cursor, or before it."""
    editor = self.getCurrent()
    analysis = None if editor is None else editor.getAnalysis()
    if analysis is None or not analysis.getProblems():
      self.say('No problems.')
      return
    problems = analysis.getProblems()
    line, column = editor.getCursorPlace()
    here = (line, column - 1)
    places = [(p.getLine(), p.getColumn()) for p in problems]
    if step > 0:
      chosen = next((i for i, place in enumerate(places) if place > here), 0)
    else:
      chosen = next((i for i in range(len(places) - 1, -1, -1)
                     if places[i] < here), len(places) - 1)
    problem = problems[chosen]
    editor.goTo(problem.getLine(), problem.getColumn(), problem.getLength())
    self.say(problem.getMessage())

  def goToFile(self) -> None:
    """Shows the picker of the files of the folder."""
    self.__window_picker__.showPicker(
        'Go to File', self._findFiles,
        lambda row: self.openFile(row.getPayload()))

  def goToSymbol(self) -> None:
    """Shows the picker of the classes and functions of the folder."""
    symbols = self.getIndex().getSymbols()
    self.__window_picker__.showPicker(
        'Go to Symbol', lambda text: self._describeSymbols(symbols, text),
        lambda row: self.openAt(*row.getPayload()))

  def findAction(self) -> None:
    """Shows the picker of the commands of the menus."""
    self.__window_picker__.showPicker(
        'Find Action', self._findActions,
        lambda row: row.getPayload().run())

  def showRecentFiles(self) -> None:
    """Shows the picker of the files opened last."""
    def provide(text: str) -> List[Row]:
      found = []
      for path in self.getSession().getRecentFiles():
        score = FuzzyMatch.score(text, os.path.basename(path))
        if score is not None and os.path.isfile(path):
          found.append(self._describeFile(path, score[1]))
      return found
    self.__window_picker__.showPicker(
        'Recent Files', provide, lambda row: self.openFile(row.getPayload()))

  def goToLine(self) -> None:
    """Asks for a line and goes to it."""
    editor = self.getCurrent()
    if editor is None:
      return
    count = editor.document().blockCount()
    line, ok = QInputDialog.getInt(self, 'Go to Line',
                                   'Line, 1 to %d:' % count,
                                   editor.getCursorPlace()[0], 1, count)
    if ok:
      self._goInCurrent(line, 0)

  def goToDefinition(self) -> None:
    """Goes to where the name at the cursor is defined."""
    editor = self.getCurrent()
    if editor is not None:
      self._goToDefinitionAt(editor, editor.textCursor().position())

  def goBack(self) -> None:
    """Goes back to where the cursor was before the last jump."""
    editor = self.getCurrent()
    key = '' if editor is None else editor.getKey()
    position = 0 if editor is None else editor.textCursor().position()
    place = self.__window_history__.back(key, position)
    if place is not None:
      self._goToPlace(place)

  def goForward(self) -> None:
    """Goes forward again, after going back."""
    editor = self.getCurrent()
    key = '' if editor is None else editor.getKey()
    position = 0 if editor is None else editor.textCursor().position()
    place = self.__window_history__.forward(key, position)
    if place is not None:
      self._goToPlace(place)

  def _findRitualAt(self, editor: CodeEditor, position: int
                    ) -> Optional[str]:
    """Gives the name of the ritual at a position of an editor, whole
    where the code of Python splits it over lines, or None."""
    found = editor.getWordAt(position)
    if found is None or not RitualFinder.isRitualName(found[2]):
      return None
    if not editor.isPython():
      return found[2]
    block = editor.document().findBlock(position)
    column = TextUnits.fromUnits(block.text(), position - block.position())
    return RitualFinder.findNameAt(editor.toPlainText(),
                                   block.blockNumber() + 1, column, found[2])

  def _findRitualsHere(self, editor: CodeEditor) -> List[str]:
    """Gives the rituals at the cursor of an editor: the one under it,
    else in the code of Python those the method around it calls, else
    in a ritual file or a sigil file the one it lies in."""
    position = editor.textCursor().position()
    ritual = self._findRitualAt(editor, position)
    if ritual is not None:
      return [ritual]
    line = editor.textCursor().blockNumber() + 1
    if editor.isPython():
      return RitualFinder.findNamesIn(editor.toPlainText(), line)
    ritual = RitualFinder.findNameAbove(editor.toPlainText(), line)
    return [] if ritual is None else [ritual]

  def _goToRitualName(self, ritual: str, part: Optional[str],
                      kind: str) -> None:
    """Goes to a ritual: to where its ritual file defines it, 'ritual',
    where its sigil file lists it, 'sigil', or to the cute method that
    calls it, 'cute'; a picker where there are several."""
    finder = self.getRituals()
    found = RitualFacts.collect(finder, None, ritual, part)
    if not found:
      self.say("No sigil file lists '%s'." % ritual)
      return
    places = []
    for facts in found:
      if kind == 'sigil':
        places.append((facts['sigilFile'], facts['sigilLine'], 0,
                       facts['part']))
      elif kind == 'ritual' and facts['line'] is not None:
        places.append((facts['ritualFile'], facts['line'],
                       facts['column'], facts['part']))
      elif kind == 'cute':
        for path, line, where in finder.findUses(ritual, [facts['part']]):
          places.append((path, line, 0, where or facts['part']))
    if not places:
      self.say("'%s' is %s." % (ritual, {
          'ritual': 'defined in no ritual file',
          'cute': 'called by no cute class'}.get(kind, 'listed nowhere')))
    elif len(places) == 1:
      self.openAt(*places[0][:3])
    else:
      rows = [Row(where, '%s:%d' % (os.path.basename(path), line),
                  ('R', 'green'), (path, line, column))
              for path, line, column, where in places]
      self.__window_picker__.showPicker(
          'Places of %s' % ritual,
          lambda text: [row for row in rows if text.lower() in (
              row.getText() + ' ' + row.getDetail()).lower()],
          lambda row: self.openAt(*row.getPayload()))

  def _goToRituals(self, kind: str) -> None:
    """Goes to the ritual, or the sigil, of the rituals at the cursor;
    a picker of them where there are several."""
    editor = self.getCurrent()
    if editor is None:
      return
    if self.getRituals() is None:
      self.say('The folder open is no checkout of cutienator: no ritual '
               'folder is in it.')
      return
    rituals = self._findRitualsHere(editor)
    part = RitualFinder.guessPart(editor.getPath())
    if not rituals:
      self.say('No ritual at the cursor, nor in the method around it.')
    elif len(rituals) == 1:
      self._goToRitualName(rituals[0], part, kind)
    else:
      found = []
      for ritual in rituals:
        found.extend(RitualFacts.collect(self.getRituals(),
                                         self.getScrolls(), ritual, part))
      rows = [Row(facts['signature'] or facts['name'],
                  RitualFacts.writeMarks(facts),
                  RitualDialog.findBadge(facts), facts['name'])
              for facts in found]
      self.__window_picker__.showPicker(
          'Rituals of the method', lambda text: [
              row for row in rows if text.lower() in (
                  row.getText() + ' ' + row.getPayload()).lower()],
          lambda row: self._goToRitualName(row.getPayload(), part, kind))

  def goToRitual(self) -> None:
    """Goes to where the ritual file defines the ritual at the cursor,
    or one of those the method around it calls."""
    self._goToRituals('ritual')

  def goToSigil(self) -> None:
    """Goes to where the sigil file lists the ritual at the cursor, or
    one of those the method around it calls."""
    self._goToRituals('sigil')

  def chooseScrolls(self) -> Optional[ScrollReader]:
    """Asks for the folder of the scrolls of the four horsemen, their zip
    files or the folders they were unpacked into, keeps it in the
    settings, and gives them read; None where none was chosen."""
    start = self.getSettings().get('scrollsFolder') or (
        '' if self.__window_index__ is None else self.getFolder())
    folder = QFileDialog.getExistingDirectory(self, 'Scrolls', start)
    if not folder:
      return None
    self.setSettings(self.getSettings().replace(scrollsFolder=folder))
    scrolls = self.getScrolls(True)
    if scrolls is None or not scrolls.getSystems():
      self.say("No scroll of the four horsemen is in '%s'." % folder)
    return scrolls

  def showRitualStatus(self) -> None:
    """Shows the rituals at the cursor, or those the method around it
    calls, and how each stands on each system; see 'RitualDialog'."""
    editor = self.getCurrent()
    finder = self.getRituals()
    if editor is None or finder is None:
      self.say('The folder open is no checkout of cutienator: no ritual '
               'folder is in it.')
      return
    rituals = self._findRitualsHere(editor)
    if not rituals:
      self.say('No ritual at the cursor, nor in the method around it.')
      return
    dialog = self.__ritual_dialog__
    if dialog is None:
      dialog = RitualDialog(self)
      dialog.setOpenAction(lambda path, line, column: self.openAt(
          path, line, column))
      dialog.setScrollsAction(self.chooseScrolls)
      self.__ritual_dialog__ = dialog
    dialog.setFinder(finder)
    dialog.setScrolls(self.getScrolls(True))
    title = os.path.basename(editor.getPath() or editor.getTitle())
    line = editor.textCursor().blockNumber() + 1
    dialog.showRituals(rituals, RitualFinder.guessPart(editor.getPath()),
                       '%d ritual%s at %s:%d' % (
                           len(rituals), '' if len(rituals) == 1 else 's',
                           title, line))
    dialog.show()
    dialog.raise_()

  def selectInProject(self) -> None:
    """Shows the file of the editor shown in the tree of files."""
    editor = self.getCurrent()
    self._showPanel('Project')
    if editor is not None and editor.getPath() is not None:
      self.__project_tree__.selectPath(editor.getPath())
    self.__project_tree__.setFocus()

  def runFile(self) -> None:
    """Saves the file shown and runs it with the Python of CutiePy;
    see '_planRun'."""
    editor = self.getCurrent()
    if editor is None:
      return
    if (editor.isModified() or editor.getPath() is None) and (
        not self.saveEditor(editor, False)):
      return
    self._runPath(editor.getPath())

  def _runPath(self, path: str) -> None:
    """Runs a file of Python in the panel Run."""
    arguments, folder, roots, title = self._planRun(path)
    self._showPanel('Run')
    try:
      self.__run_panel__.run(self.findPython(), arguments, folder,
                             self._createRunEnvironment(roots), title)
    except OSError as refusal:
      self._warn('Run', str(refusal))
      return
    self.__last_run__ = path
    self.__last_config__ = None
    self.__last_remote__ = False

  def runFileRemote(self) -> None:
    """Saves the file shown and runs it on the remote machine of the
    settings; see 'RemoteRun'."""
    editor = self.getCurrent()
    if editor is None:
      return
    if (editor.isModified() or editor.getPath() is None) and (
        not self.saveEditor(editor, False)):
      return
    self._runRemote(editor.getPath())

  def _runRemote(self, path: str) -> None:
    """Runs a file of Python on the remote machine, in the panel Run,
    as Run File runs it here."""
    arguments, folder, roots, title = self._planRun(path)
    settings = self.getSettings()
    project = self.getFolder()
    try:
      RemoteRun.checkTools(settings)
      script = RemoteRun.writeScript(settings, project, arguments, folder,
                                     roots, title)
    except (OSError, ValueError) as refusal:
      self._warn('Run on Remote Machine', str(refusal))
      return
    where = RemoteRun.describe(settings)
    self._showPanel('Run')
    try:
      self.__run_panel__.run(
          'sh', ['-c', script, 'cutiepy-remote'], project,
          dict(os.environ), '%s on %s' % (title, where),
          'Running %s on %s' % (title, where))
    except OSError as refusal:
      self._warn('Run on Remote Machine', str(refusal))
      return
    self.__remote_stop__ = RemoteRun.writeStop(settings)
    self.__last_run__ = path
    self.__last_config__ = None
    self.__last_remote__ = True

  def profileFile(self) -> None:
    """Saves the file shown and runs it under Python's profiler, as Run
    File runs it, in the panel Run; once it ends, shows what the
    profiler measured; see 'ProfileAgent'."""
    editor = self.getCurrent()
    if editor is None:
      return
    if (editor.isModified() or editor.getPath() is None) and (
        not self.saveEditor(editor, False)):
      return
    arguments, folder, roots, title = self._planRun(editor.getPath())
    handle, out = tempfile.mkstemp(prefix='cutiepy_profile_',
                                   suffix='.json')
    os.close(handle)
    agent = os.path.join(os.path.dirname(os.path.abspath(__file__)),
                         '_profile_agent.py')
    self._showPanel('Run')
    try:
      self.__run_panel__.run(
          self.findPython(), ['-u', agent, out] + arguments[1:], folder,
          self._createRunEnvironment(roots), 'Profile %s' % title,
          'Profiling %s' % title)
    except OSError as refusal:
      os.remove(out)
      self._warn('Profile', str(refusal))
      return
    self.__profile_output__, self.__profile_title__ = out, title
    self.__remote_stop__ = None

  def getProfileDialog(self) -> ProfileDialog:
    """Gives the window of what the profiler measured, made once."""
    if self.__profile_dialog__ is None:
      dialog = ProfileDialog(self)
      dialog.setOpenAction(lambda path, line: self.openAt(path, line))
      self.__profile_dialog__ = dialog
    return self.__profile_dialog__

  def _showProfile(self) -> None:
    """Shows what the profiler measured of the run that ended, and
    deletes the file it wrote."""
    out, self.__profile_output__ = self.__profile_output__, None
    try:
      results = ProfileResults.load(out)
    except ValueError as refusal:
      self.say(str(refusal))
      return
    finally:
      if os.path.exists(out):
        os.remove(out)
    dialog = self.getProfileDialog()
    dialog.showResults(self.__profile_title__, results, self.getFolder())
    dialog.show()
    dialog.raise_()

  def _noteRunFinish(self, code: int, crashed: bool) -> None:
    """Shows what the profiler measured where the run was under it;
    stops the instance of a run on the remote machine once the run
    ends, where the settings ask it, without waiting for it."""
    if self.__profile_output__ is not None:
      self._showProfile()
    command, self.__remote_stop__ = self.__remote_stop__, None
    if command is None:
      return
    try:
      subprocess.Popen(command, stdin=subprocess.DEVNULL,
                       stdout=subprocess.DEVNULL,
                       stderr=subprocess.DEVNULL)
    except OSError as refusal:
      self._warn('Run on Remote Machine', 'The instance was not stopped: '
                 '%s' % refusal)
      return
    self.say('Stopping the instance %s.' % command[4])

  def runTests(self, ids: List[str], coverage: bool = False) -> None:
    """Saves the files changed and runs the tests the ids name, all
    where none, with the Python and the environment of the project, in
    the panel Tests; measuring coverage where asked."""
    for editor in self.__window_tabs__.getEditors():
      if editor.getPath() is not None and editor.isModified() and (
          not self.saveEditor(editor, False)):
        return
    root = self.getFolder()
    roots = [root, os.path.join(root, 'src')]
    sources = self.findSources()
    if sources:
      roots.insert(1, sources)
    self._showPanel('Tests')
    try:
      self.__test_panel__.start(self.findPython(), root, ids, coverage,
                                self._createRunEnvironment(roots))
    except OSError as refusal:
      self._warn('Tests', str(refusal))
      return
    self.say('Running %s%s.' % (
        'all the tests' if not ids else ids[0] if len(ids) == 1 else
        '%d tests' % len(ids), ' measuring coverage' if coverage else ''))

  def runTestAtCursor(self, coverage: bool = False) -> None:
    """Runs the test the cursor is in, or the tests of the file where
    it is in none; says so where the file has none."""
    editor = self.getCurrent()
    if editor is None:
      return
    line, _ = editor.getCursorPlace()
    around = editor.findTestAround(line - 1)
    if around is not None:
      editor.runTest(around, coverage)
      return
    marks = editor.getTestMarks()
    if not marks:
      self.say('No tests in this file: their files are named test_*.py '
               'or *_test.py.')
      return
    relative = marks[min(marks)][0].split('::')[0]
    self.runTests([relative], coverage)

  def rerunFailedTests(self) -> None:
    """Runs again the tests that failed or raised last time."""
    results = self.__test_panel__.getResults()
    if results is None or not results.getFailedIds():
      self.say('No test failed last time.')
      return
    self.runTests(results.getFailedIds())

  def clearCoverage(self) -> None:
    """Takes the marks of coverage away from the editors."""
    self.__coverage_results__ = None
    for editor in self.__window_tabs__.getEditors():
      editor.setCoverage({})
    self.say('Coverage cleared.')

  def _showTestResults(self, results: TestResults) -> None:
    """Gives the editors what a run told: the outcomes of the tests,
    and, at the end of a run that measured it, the coverage."""
    outcomes = dict(self.__test_outcomes__ or {})
    outcomes.update(results.getOutcomesById())
    self.__test_outcomes__ = outcomes
    if results.isDone() and results.hasCoverage():
      self.__coverage_results__ = results
    for editor in self.__window_tabs__.getEditors():
      self._giveTests(editor)
    if results.isDone():
      counts = results.getCounts()
      bad = counts['failed'] + counts['error']
      self.say('Tests: %d passed%s.' % (counts['passed'], ', %d failed'
                                        % bad if bad else ''))

  def runAgain(self) -> None:
    """Runs again what ran last, the file or the run configuration,
    saved first."""
    if self.__last_config__ is not None:
      for config in self.getSession().getRunConfigs():
        if config.getName() == self.__last_config__:
          self.runConfig(config)
          return
    path = self.__last_run__
    if path is None:
      self.runFile()
      return
    editor = self.__window_tabs__.findEditor(path)
    if editor is not None and editor.isModified():
      if not self.saveEditor(editor, False):
        return
    if self.__last_remote__:
      self._runRemote(path)
      return
    self._runPath(path)

  def runConfig(self, config: RunConfig) -> None:
    """Runs a run configuration in the panel Run: its script as Run File
    runs it, saved first where it is open and changed, with its
    arguments after, in its folder where it has one, with its
    environment added, by its Python where it names one."""
    script = os.path.abspath(config.getScript())
    if not os.path.isfile(script):
      self._warn('Run', "'%s' runs %s, which is no file." % (
          config.getName(), script))
      return
    editor = self.__window_tabs__.findEditor(script)
    if editor is not None and editor.isModified():
      if not self.saveEditor(editor, False):
        return
    arguments, folder, roots, title = self._planRun(script)
    try:
      arguments = [*arguments, *config.getArguments()]
      added = config.getEnvironment()
    except ValueError as refusal:
      self._warn('Run', "'%s': %s" % (config.getName(), refusal))
      return
    environment = self._createRunEnvironment(roots)
    environment.update(added)
    folder = config.getFolder() or folder
    self._showPanel('Run')
    try:
      self.__run_panel__.run(self.findPython(config.getPython()),
                             arguments, folder, environment,
                             '%s: %s' % (config.getName(), title))
    except OSError as refusal:
      self._warn('Run', str(refusal))
      return
    self.__last_run__ = script
    self.__last_config__ = config.getName()
    self.__last_remote__ = False

  def pickRunConfig(self) -> None:
    """Shows the picker of the run configurations, and runs the one
    chosen; with none kept, the dialog that makes them."""
    configs = self.getSession().getRunConfigs()
    if not configs:
      self.editRunConfigs()
      return

    def provide(text: str) -> List[Row]:
      found = []
      for config in configs:
        score = FuzzyMatch.score(text, config.getName())
        if score is not None:
          found.append((score[0], Row(config.getName(), config.describe(),
                                      payload=config, places=score[1])))
      return [row for _, row in sorted(found, key=lambda pair: -pair[0])]

    self.__window_picker__.showPicker(
        'Run Configuration', provide,
        lambda row: self.runConfig(row.getPayload()))

  def editRunConfigs(self) -> None:
    """Shows the run configurations to edit, and keeps them when OK
    closes the dialog."""
    dialog = RunConfigDialog(self)
    dialog.setConfigs(self.getSession().getRunConfigs())
    editor = self.getCurrent()
    if editor is not None and editor.getPath() is not None:
      dialog.setSuggestedScript(editor.getPath())
    dialog.exec()
    configs = dialog.getAcceptedConfigs()
    dialog.deleteLater()
    if configs is None:
      return
    self.getSession().setRunConfigs(configs)
    self._saveSession()
    self.say('%d run configurations kept.' % len(configs))

  def stopRun(self) -> None:
    """Stops the program run, and the program debugged."""
    self.__run_panel__.stop()
    self.__debug_panel__.stop()

  def getChatRuntime(self) -> AiRuntime:
    """Gives what runs the server of the model of the chat, when one is
    chosen, beside the completion's, sharing its downloads; see
    'AiRuntime'."""
    if self.__chat_runtime__ is None:
      runtime = AiRuntime()
      runtime.setInstall(self.getAiRuntime().getInstall())
      runtime.setLogName('chat-server.log')
      self.__chat_runtime__ = runtime
    return self.__chat_runtime__

  def _findChatServer(self) -> Tuple[str, Any]:
    """Gives the panel AI Chat its server, see 'AiChatPanel': that of
    the completion, where no model of the chat is chosen; else the
    chat's own, downloaded at the first question and started."""
    settings = self.getSettings()
    chosen = settings.get('aiChatModel')
    if not chosen:
      ai = self.getAi()
      if not ai.isReady():
        return 'failed', ('No model is ready: turn AI completion on in '
                          'the settings, Ctrl+Alt+S, choose a model for '
                          'AI Chat there, or name a server of your own.')
      return 'ready', (ai.getServer(), ai.getModel(), ai.getKey())
    runtime = self.getChatRuntime()
    runtime.setChoice(chosen, settings.get('aiGpu'))
    state, detail = runtime.poll()
    if state == 'ready':
      return 'ready', (runtime.getServer(), runtime.getModel(),
                       runtime.getApiKey())
    if state == 'missing':
      if self.getAiRuntime().isDownloading():
        return 'waiting', 'The model of the completion downloads first'
      try:
        runtime.download()
      except (RuntimeError, ValueError) as refusal:
        return 'failed', 'The model of the chat was not downloaded: %s' % (
            refusal,)
      return 'waiting', 'Downloading %s, %s' % (chosen, detail)
    if state in ('downloading', 'starting'):
      return 'waiting', '%s: %s' % (state.capitalize(), detail)
    return 'failed', 'The model of the chat failed: %s' % detail

  def _findChatContext(self) -> Tuple[str, str, str]:
    """Gives the path of the file shown, its text and the text
    selected, for the panel AI Chat."""
    editor = self.getCurrent()
    if editor is None:
      return '', '', ''
    path = editor.getPath()
    shown = self._showPath(path) if path else editor.getTitle()
    return shown, editor.toPlainText(), editor.getSelectedText()

  def _insertCode(self, code: str) -> None:
    """Puts code at the cursor of the editor shown, in the place of the
    selection, as one step to undo."""
    editor = self.getCurrent()
    if editor is None:
      self.say('No editor to put the code in.')
      return
    editor.insertPlainText(code)
    editor.setFocus()
    self.say('Put the code of the answer at the cursor.')

  def askAboutSelection(self) -> None:
    """Shows the panel AI Chat to ask about the text selected, shown to
    the model."""
    self._showPanel('AI Chat')
    self.__chat_panel__.setShowSelection(True)
    self.__chat_panel__.getInput().setFocus()

  def restartTerminal(self) -> None:
    """Starts a shell in the terminal, in the folder open, with the
    environment of a run, the folder of the project's Python first on
    the path, so 'python' is the project's."""
    folder = os.getcwd() if self.__window_index__ is None else (
        self.getFolder())
    environment = self._createRunEnvironment([folder])
    python = os.path.dirname(self.findPython())
    environment['PATH'] = os.pathsep.join(
        [python] + [one for one in environment.get('PATH', '').split(
            os.pathsep) if one and one != python])
    self._showPanel('Terminal')
    try:
      self.__terminal_panel__.start(folder, environment)
    except OSError as refusal:
      self._warn('Terminal', str(refusal))
      return
    self.__terminal_panel__.setFocus()

  def restartConsole(self) -> None:
    """Starts Python's prompt in the console, again if it runs."""
    folder = self.getFolder()
    roots = [folder, os.path.join(folder, 'src')]
    if self.findSources() is not None:
      roots.insert(1, self.findSources())
    self._showPanel('Console')
    try:
      self.__console_panel__.run(self.findPython(), ['-i', '-q', '-u'],
                                 folder, self._createRunEnvironment(roots),
                                 'Python console')
    except OSError as refusal:
      self._warn('Console', str(refusal))
      return
    self.__console_started__ = True

  def runSelection(self) -> None:
    """Sends the lines selected, or the line of the cursor, to the
    console, starting it if needed."""
    editor = self.getCurrent()
    if editor is None:
      return
    code = editor.getSelectedText() or editor.textCursor().block().text()
    if not self.__console_panel__.isRunning():
      self.restartConsole()
    self._showPanel('Console')
    self.__console_panel__.sendCode(textwrap.dedent(code))

  def togglePanel(self, name: str) -> None:
    """Shows a panel and gives it the keys, or hides it when it has
    them."""
    dock = self.getDock(name)
    focus = QApplication.focusWidget()
    widget = dock.widget()
    if dock.isVisible() and focus is not None and (
        widget is focus or widget.isAncestorOf(focus)):
      dock.hide()
      editor = self.getCurrent()
      if editor is not None:
        editor.setFocus()
      return
    self._showPanel(name)
    if name == 'Console' and not self.__console_started__:
      self.restartConsole()
    if name == 'Terminal' and not self.__terminal_panel__.isRunning():
      self.restartTerminal()
    if name in ('Run', 'Debug', 'Console'):
      widget.getInput().setFocus()
    elif name == 'Find':
      widget.focusQuery()
    else:
      widget.setFocus()

  def zoom(self, step: int) -> None:
    """Makes the font of code a point bigger, or smaller, or as it was
    at first, by 0."""
    size = CodeStyle.getFontSize() + step if step else Session.FONT_SIZE
    CodeStyle.setFontSize(size)
    for editor in self.__window_tabs__.getViews():
      editor.applyStyle()
    for panel in (self.__run_panel__, self.__console_panel__):
      panel.getOutput().applyStyle()
      panel.getInput().setFont(CodeStyle.getFont())
    self.__debug_panel__.applyStyle()
    self.__terminal_panel__.applyStyle()
    self.__chat_panel__.applyStyle()
    self.getSession().setFontSize(CodeStyle.getFontSize())
    self.say('Font of code: %.1f points' % CodeStyle.getFontSize())

  def showAbout(self) -> None:
    """Tells what CutiePy is."""
    QMessageBox.about(self, 'About CutiePy', (
        '<b>CutiePy</b><p>An editor of Python with the tools of an IDE, '
        'written in Python on cutienator, an example of it.</p>'
        '<p>Find Action, Ctrl+Shift+A, lists every command and its '
        'keys.</p>'))

  def debugFile(self) -> None:
    """Saves the file shown and runs it under the debugger, as 'runFile'
    runs it; it stops at the breakpoints of every file."""
    editor = self.getCurrent()
    if editor is None:
      return
    if (editor.isModified() or editor.getPath() is None) and (
        not self.saveEditor(editor, False)):
      return
    self._debugPath(editor.getPath())

  def _debugPath(self, path: str) -> None:
    """Runs a file of Python in the panel Debug."""
    arguments, folder, roots, title = self._planRun(path)
    if arguments[:1] == ['-u']:
      arguments = arguments[1:]
    self._showPanel('Debug')
    try:
      self.__debug_panel__.debug(self.findPython(), arguments, folder,
                                 self._createRunEnvironment(roots),
                                 self.collectMarks('breakpoints'), title,
                                 self.collectBreakpointSettings())
    except OSError as refusal:
      self._warn('Debug', str(refusal))
      return
    self.__last_debug__ = path

  def debugAgain(self) -> None:
    """Debugs the file debugged last again, saved first."""
    path = self.__last_debug__
    if path is None:
      self.debugFile()
      return
    editor = self.__window_tabs__.findEditor(path)
    if editor is not None and editor.isModified():
      if not self.saveEditor(editor, False):
        return
    self._debugPath(path)

  def toggleBreakpoint(self) -> None:
    """Sets a breakpoint at the line of the cursor, or takes it away."""
    editor = self.getCurrent()
    if editor is not None:
      line = editor.textCursor().blockNumber()
      now = editor.toggleBreakpoint(line)
      self.say('Breakpoint %s at line %d.' % ('set' if now else 'taken away',
                                               line + 1))

  def editBreakpoint(self) -> None:
    """Asks for the condition and the message of the breakpoint at the
    line of the cursor, setting one there where none is."""
    editor = self.getCurrent()
    if editor is not None:
      self._askBreakpoint(editor, editor.textCursor().blockNumber())

  def _askBreakpoint(self, editor: CodeEditor, line: int) -> None:
    """Asks for the condition and the message of the breakpoint at a
    line of an editor, from 0; see 'BreakpointDialog'."""
    dialog = BreakpointDialog('%s, line %d' % (editor.getTitle(), line + 1),
                              self)
    dialog.setSetting(editor.getBreakpointSettings().get(line + 1))
    if dialog.exec():
      self.applyBreakpointDialog(editor, line, dialog)

  def applyBreakpointDialog(self, editor: CodeEditor, line: int,
                            dialog: BreakpointDialog) -> None:
    """Does what a dialog of a breakpoint accepted says: the breakpoint
    at a line, from 0, taken away, or set with its condition and
    message."""
    if dialog.isRemoved():
      if editor.getBreakpoints().hasLine(line):
        editor.toggleBreakpoint(line)
      self.say('Breakpoint taken away at line %d.' % (line + 1))
      return
    editor.editBreakpoint(line, dialog.getCondition(), dialog.getLog())
    self.say(editor.describeBreakpoint(line).replace(
        ' Right-click edits it.', ''))

  def addWatch(self) -> None:
    """Watches the text selected, or the name at the cursor, in the
    debugger; see 'DebugPanel'."""
    editor = self.getCurrent()
    if editor is None:
      return
    text = editor.getSelectedText().strip()
    if not text or '\n' in text:
      found = editor.getWordAt(editor.textCursor().position())
      text = '' if found is None else found[2]
    if not text:
      self.say('Nothing to watch: select an expression, or put the cursor '
               'on a name.')
      return
    self.__debug_panel__.addWatch(text)
    self.say("Watching '%s'." % text)

  def clearBreakpoints(self) -> None:
    """Takes every breakpoint away, of the files open and closed."""
    debug = self.__debug_panel__
    for path in self.__kept_marks__['breakpoints']:
      debug.sendBreaks(path, [])
    self.__kept_marks__['breakpoints'] = {}
    self.__kept_marks__['settings'] = {}
    for editor in self.__window_tabs__.getEditors():
      if editor.getBreakpointLines():
        editor.setBreakpointLines([])
    self.say('Every breakpoint is taken away.')

  def toggleBookmark(self) -> None:
    """Sets a bookmark at the line of the cursor, or takes it away."""
    editor = self.getCurrent()
    if editor is not None:
      line = editor.textCursor().blockNumber()
      now = editor.toggleBookmark(line)
      self.say('Bookmark %s at line %d.' % ('set' if now else 'taken away',
                                             line + 1))

  def _findBookmarks(self, text: str) -> List[Row]:
    """Gives the rows of the bookmarks that match a text, by the text of
    their lines or the names of their files."""
    rows = []
    index = self.getIndex()
    for path, lines in sorted(self.collectMarks('bookmarks').items()):
      editor = self.__window_tabs__.findEditor(path)
      try:
        if editor is not None:
          texts = editor.toPlainText().split('\n')
        else:
          with open(path, 'rb') as file:
            texts = file.read().decode('utf-8', 'replace').split('\n')
      except OSError:
        continue
      for line in lines:
        shown = texts[line - 1].strip() if line <= len(texts) else ''
        place = '%s:%d' % (index.getRelative(path), line)
        score = FuzzyMatch.score(text, shown) or FuzzyMatch.score(text,
                                                                  place)
        if text and score is None:
          continue
        rows.append(Row(shown or '(empty line)', place, ('B', 'cyan'),
                        (path, line)))
    return rows

  def showBookmarks(self) -> None:
    """Shows the picker of the bookmarks of every file."""
    if not self.collectMarks('bookmarks'):
      self.say('No bookmarks: F11 sets one at the line of the cursor.')
      return
    self.__window_picker__.showPicker(
        'Bookmarks', self._findBookmarks,
        lambda row: self.openAt(*row.getPayload()))

  def findUsages(self) -> None:
    """Finds every place of the name at the cursor in the files of
    Python of the folder."""
    editor = self.getCurrent()
    if editor is None:
      return
    found = editor.getWordAt(editor.textCursor().position())
    if found is None:
      self.say('No name at the cursor.')
      return
    self._showPanel('Find')
    self.__find_panel__.findUsages(found[2])

  def _findDocumentation(self, editor: CodeEditor, word: str
                         ) -> Optional[Tuple[Any, str]]:
    """Gives what defines a name at the cursor of an editor, and where:
    in the module it is imported from, in the file, among the names of
    Python, or anywhere in the folder."""
    analysis = editor.getParsedAnalysis() or editor.getAnalysis()
    here = editor.getPath()
    index = self.getIndex()
    if analysis is not None and word in analysis.getImports():
      module, name, level = analysis.getImports()[word]
      target = self._findModuleFile(module, level, here)
      if name is not None and target is None:
        target = self._findModuleFile('%s.%s' % (module, name), level, here)
        name = None
      if target is not None:
        found = DocFinder.findInFile(target, name)
        if found is not None:
          return found, index.getRelative(target)
      return None
    if analysis is not None and analysis.getDefinitions(word):
      line = analysis.getDefinitions(word)[0][0]
      found = DocFinder.findInText(editor.toPlainText(), word, line)
      if found is not None:
        return found, '%s:%d' % (editor.getTitle(), line)
    found = DocFinder.findBuiltin(word)
    if found is not None:
      return found, 'built in'
    for symbol in index.findSymbols(word):
      found = DocFinder.findInFile(symbol[2], word)
      if found is not None:
        return found, '%s:%d' % (index.getRelative(symbol[2]), symbol[3])
    return None

  def quickDocumentation(self) -> None:
    """Shows, in a tip at the cursor, how the name at it is defined and
    its docstring."""
    editor = self.getCurrent()
    if editor is None:
      return
    found = editor.getWordAt(editor.textCursor().position())
    if found is None:
      self.say('No name at the cursor.')
      return
    documented = self._findDocumentation(editor, found[2])
    if documented is None:
      self.say("No definition of '%s' found." % found[2])
      return
    rect = editor.cursorRect()
    point = editor.viewport().mapToGlobal(rect.bottomLeft())
    QToolTip.showText(point, DocFinder.describeHtml(*documented), editor)

  def revertChange(self) -> None:
    """Puts the change at the cursor back as git's last commit has it."""
    editor = self.getCurrent()
    if editor is None:
      return
    if not editor.revertChange():
      self.say('No change at the cursor.')
      return
    editor.poll()
    self._refreshChanges(editor)
    self.say('Put the change back as the last commit has it.')

  def stepChange(self, step: int) -> None:
    """Goes to the next change since git's last commit, or the one
    before."""
    editor = self.getCurrent()
    if editor is not None and not editor.stepChange(step):
      self.say('No changes since the last commit.')

  def autoSave(self) -> int:
    """Saves the files changed that have a path, without the actions on
    save, as CutiePy does by itself; tells how many it saved."""
    saved = 0
    for editor in self.__window_tabs__.getEditors():
      if editor.isModified() and editor.getPath() is not None:
        if self.saveEditor(editor, False, True):
          saved += 1
    if saved:
      self.say('Auto-saved %d file%s.' % (saved, '' if saved == 1 else 's'))
    return saved

  def _keepVersion(self, editor: CodeEditor, path: str,
                   why: Optional[str]) -> None:
    """Keeps a version of a file in the local history: with no reason,
    before it is first written, the file as it is on the disk, where the
    history has none of it yet; else the text of the editor, for the
    reason given. A version that cannot be kept is told of in the status
    bar, and the save goes on."""
    history = self.getLocalHistory()
    try:
      if why is not None:
        history.record(path, editor.toPlainText(), why)
      elif os.path.isfile(path) and not history.hasVersions(path):
        with open(path, encoding='utf-8') as file:
          history.record(path, file.read().replace('\r\n', '\n'), 'disk')
    except (OSError, UnicodeDecodeError) as refusal:
      self.say('The local history cannot keep %s: %s' % (path, refusal))

  def showLocalHistory(self) -> None:
    """Shows the versions kept of the file shown, and puts the one chosen
    back in the editor, as one step to undo, after keeping the text the
    editor has as a version of its own."""
    editor = self.getCurrent()
    if editor is None or editor.getPath() is None:
      self.say('The local history keeps files that are saved.')
      return
    history = self.getLocalHistory()
    dialog = LocalHistoryDialog(self)
    dialog.setHistory(history)
    dialog.setEditor(editor)
    dialog.exec()
    stamp = dialog.getChosenStamp()
    dialog.deleteLater()
    if stamp is None:
      return
    path = editor.getPath()
    text = history.readVersion(path, stamp)
    self._keepVersion(editor, path, 'revert')
    editor.replaceText(text)
    self.say('Put back the version of %s kept %s.' % (
        editor.getTitle(), LocalHistoryDialog.showStamp(stamp)))

  def openSettings(self, inspection: Optional[str] = None) -> None:
    """Shows the settings, on the page of an inspection when one is
    given by its key, and keeps what is set when OK closes them."""
    dialog = SettingsDialog(self.getSettings(), self)
    dialog.setCommands(self.getDefaultKeys())
    dialog.setSuggestionCommands(self.SUGGESTION_COMMANDS)
    dialog.setAiRuntime(self.getAiRuntime())
    dialog.setAiMemory(self.getAiMemory())
    if inspection is not None:
      dialog.showInspection(inspection)
    dialog.exec()
    if dialog.isAccepted():
      self.setSettings(dialog.createSettings())
      self.say('Settings kept.')
    dialog.deleteLater()

  def reformatCode(self) -> None:
    """Reformats the file shown to the style of the settings, as one step
    to undo."""
    editor = self.getCurrent()
    if editor is None or not editor.isPython():
      return
    try:
      text = CodeFormatter(self.getSettings()).reformat(editor.toPlainText())
    except (ValueError, RuntimeError) as refusal:
      self.say(str(refusal))
      return
    if text == editor.toPlainText():
      self.say('The file is in the style already.')
      return
    editor.replaceText(text)
    editor.applySettings(self.getSettings())
    editor.poll()
    self.say('Reformatted to the style.')

  def updateNotice(self) -> None:
    """Puts the notice of copyright and license of the settings in the
    file shown, or brings its year up to date."""
    editor = self.getCurrent()
    if editor is None or not editor.isPython():
      return
    settings = self.getSettings()
    path = editor.getPath() or os.path.join(self.getFolder(),
                                            editor.getTitle() + '.py')
    notice = CopyrightNotice(settings.get('noticeText'),
                             SaveActions.findAuthor(path),
                             time.localtime().tm_year,
                             settings.get('noticeAtTop'))
    text = notice.apply(editor.toPlainText(), os.path.basename(path))
    if text == editor.toPlainText():
      self.say('The notice is up to date.')
      return
    editor.replaceText(text)
    editor.poll()
    self.say('Put in the notice.')
