"""CodeEditor is the editor of one file in CutiePy."""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
from __future__ import annotations

import bisect
import difflib
import html
import os
import re
import stat
import tempfile
import time
import tokenize
from collections import Counter
from typing import TYPE_CHECKING

from worktoy.waitaminute import MissingVariable

from cutienator.QtCore import QEvent, QPointF, QRect, QRectF, Qt
from cutienator.QtGui import QColor, QFontMetricsF, QKeyEvent, QKeySequence
from cutienator.QtGui import QPainter, QPainterPath, QPalette, QPen
from cutienator.QtGui import QGuiApplication, QTextCursor
from cutienator.QtWidgets import QFrame, QMenu, QPlainTextEdit, QToolTip
from cutienator.QtWidgets import QWidget

from ..cute_kit import Row, RowList
from ._bracket_matcher import BracketMatcher
from ._code_analysis import CodeAnalysis
from ._code_style import CodeStyle
from ._completion_source import CompletionSource
from ._edit_actions import EditActions
from ._fold_ranges import FoldRanges
from ._line_regions import LineRegions
from ._live_templates import LiveTemplates
from ._git_changes import GitChanges
from ._ide_settings import IdeSettings
from ._line_gutter import LineGutter
from ._line_marks import LineMarks
from ._problem import Problem
from ._python_highlighter import PythonHighlighter
from ._python_lexer import PythonLexer
from ._selection_steps import SelectionSteps
from ._template_session import TemplateSession
from ._test_finder import TestFinder
from ._text_units import TextUnits

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Any, Callable, Dict, List, Optional, Tuple

  from cutienator.QtCore import QPoint, QTimerEvent
  from cutienator.QtGui import QFocusEvent, QMouseEvent
  from cutienator.QtGui import QPaintEvent, QResizeEvent, QTextBlock
  from cutienator.QtGui import QWheelEvent

  from ._environment_index import EnvironmentIndex

  Line = Tuple[QTextBlock, float, int, str]
  Edit = Tuple[int, int, Optional[List[str]]]
  Settings = Dict[int, Dict[str, str]]


class CodeEditor(QPlainTextEdit):
  """
  The editor of one file: a 'QPlainTextEdit' that does not wrap lines,
  in the font of 'CodeStyle', with a 'LineGutter' at its left. A file of
  Python is colored by a 'PythonHighlighter'. It draws, under the text,
  the line of the cursor, the guides of indentation, the other places
  of the name at the cursor, what the find bar found, the partner of
  the bracket at the cursor and the right margin; over the text, a wavy
  line under each problem, and a box at the end of each line folded.

  Keys: Return indents the new line; Tab and Shift+Tab indent; Home
  goes to the code of the line; brackets and quotes come in pairs, by
  AltGr too (see 'findTyped');
  Backspace takes back a unit of indentation; Ctrl+Space, a '.' or two
  letters of a name offer names to finish it (see 'CompletionSource');
  Ctrl and a click go to where the name is defined; Extend Selection
  and Shrink Selection grow and shrink the selection by the parts of
  the code, see 'SelectionSteps'. What a language
  model offers: Tab takes all of it, Esc drops it, and the keys of
  'setSuggestionKeys' take its next word or the rest of its line, the
  rest staying offered; while it shows, those keys go before a command
  of the menus that has them too. Tab after the word of a live template
  makes it into the template, and Tab, or Return, then goes from one of
  its fields to the next, Shift+Tab back, Esc leaving them; see
  'LiveTemplates'.

  The editor keeps the breakpoints and the bookmarks of its lines, as
  'LineMarks', so they stay with their lines as the text is edited, a
  breakpoint with its condition and its message to log, if any; the
  line the debugger stopped at, drawn across the editor; and the
  changes since git's last commit, as 'GitChanges', which the window
  finds again as typing pauses.

  'createTwin' gives another editor of the same document, as a split of
  the editors shows a file twice: what is typed in one shows in the
  other, with one history to undo; the file, its problems, marks and
  changes are theirs together, and set in one is set in all (see
  'getFamily'); each has its own cursor, scroll and find. Folding is the
  document's, so a fold shows in both.

  cutienator has no signals yet: Qt would tell of a change of the text
  by 'textChanged', of the cursor by 'cursorPositionChanged'. The window
  calls 'poll' instead, on a timer, and the editor compares the
  revision of the document and the place of the cursor with those it
  knew.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @staticmethod
  def findWordEnd(text: str) -> int:
    """Gives how much of what the model offers its next word is: the
    spaces and line breaks before it, and a name or a number, or a run
    of other signs, as '(' or '):'; all of it when only spaces are
    left."""
    found = re.match(r'\s*(?:\w+|[^\w\s]+)', text)
    return len(text) if found is None else found.end()

  @staticmethod
  def findLineEnd(text: str) -> int:
    """Gives how much of what the model offers is the rest of the line
    it begins on, the line break after it left out; when it begins with
    a line break, the next line, the break included."""
    end = text.find('\n', 1 if text.startswith('\n') else 0)
    return len(text) if end < 0 else end

  @staticmethod
  def findPressedKeys(event: QKeyEvent) -> str:
    """Gives the keys of a key event in Qt's portable text, as the keymap
    has them, as 'Ctrl+Right'; the keypad is no part of them."""
    combined = event.keyCombination().toCombined()
    return QKeySequence(combined).toString().replace('Num+', '')

  @staticmethod
  def findTyped(event: QKeyEvent) -> str:
    """
    Gives the character a key event types, or '' for none: one with
    neither Ctrl nor Alt, or a sign that is no letter or digit with Alt.
    AltGr, which types '{', '[', '@' and '|' on many keyboards, comes as
    Alt on some systems and as Ctrl+Alt on Windows; a letter or a digit
    with Alt or Ctrl is a command.
    """
    text = event.text()
    if len(text) != 1 or not text.isprintable():
      return ''
    keys = event.modifiers()
    ctrl = bool(keys & Qt.KeyboardModifier.ControlModifier)
    alt = bool(keys & Qt.KeyboardModifier.AltModifier)
    if not (ctrl or alt) or (alt and not text.isalnum()):
      return text
    return ''

  @staticmethod
  def readStamp(path: str) -> Optional[Tuple[int, int]]:
    """Gives the time of change and the size of a file, or None when it
    is not there."""
    try:
      info = os.stat(path)
    except OSError:
      return None
    return info.st_mtime_ns, info.st_size

  @staticmethod
  def findIndentUnit(text: str, fallback: Optional[str] = '    '
                     ) -> Optional[str]:
    """Gives the unit of indentation a text uses most: tabs, or two,
    four or eight spaces; the fallback, four spaces unless another is
    given, when it does not tell."""
    steps, tabs, before = Counter(), 0, 0
    for line in text.split('\n'):
      if not line.strip():
        continue
      if line.startswith('\t'):
        tabs += 1
        continue
      depth = len(line) - len(line.lstrip(' '))
      if depth > before:
        steps[depth - before] += 1
      before = depth
    if tabs > sum(steps.values()):
      return '\t'
    for step, _ in steps.most_common():
      if step in (2, 4, 8):
        return ' ' * step
    return fallback

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  PYTHON_SUFFIXES = ('.py', '.pyw', '.pyi')
  BADGES = {
      'class': ('C', 'cyan'), 'function': ('f', 'blue'),
      'method': ('m', 'blue'), 'variable': ('v', 'yellow'),
      'parameter': ('p', 'orange'), 'module': ('M', 'green'),
      'attribute': ('a', 'yellow'), 'builtin': ('b', 'violet'),
      'keyword': ('k', 'highlight'), 'word': ('w', 'muted'),
  }

  #  What is of the file and not of a view of it: given by one editor of
  #  a family to the others whenever it changes; see '_shareFile'.
  SHARED = ('__editor_path__', '__untitled_name__', '__line_ending__',
            '__disk_stamp__', '__indent_unit__', '__editor_highlighter__',
            '__editor_analysis__', '__parsed_analysis__',
            '__problem_lines__', '__editor_breakpoints__',
            '__editor_bookmarks__', '__execution_line__',
            '__editor_changes__', '__change_marks__')

  #  Fallback Variables

  #  Private Variables
  __editor_path__ = None
  __untitled_name__ = None
  __line_ending__ = '\n'
  __disk_stamp__ = None
  __indent_unit__ = '    '
  __editor_gutter__ = None
  __editor_highlighter__ = None
  __editor_analysis__ = None
  __editor_environment__ = None
  #  What gives the folders the imports of the file are found in.
  __roots_action__ = None
  #  What gives the live templates in use, by word, and the fields of the
  #  one being filled in; see 'LiveTemplates' and 'TemplateSession'.
  __template_source__ = None
  __template_session__ = None
  __parsed_analysis__ = None
  __problem_lines__ = None
  __find_spans__ = None
  __find_current__ = -1
  __known_cursor__ = None
  __known_revision__ = None
  __bracket_pair__ = None
  __completion_list__ = None
  __completion_start__ = None
  __completion_all__ = None
  __fold_boxes__ = None
  __definition_action__ = None
  __escape_action__ = None
  #  What a language model offers to go on with, where the cursor was,
  #  at what revision of the text; see 'getSuggestion'.
  __ai_text__ = None
  __ai_place__ = None
  __ai_revision__ = None
  #  Whether what is offered is the rest of a suggestion partly taken.
  __ai_taken__ = False
  #  The keys taking the next word and the rest of the line offered.
  __word_keys__ = ''
  __line_keys__ = ''
  __accept_action__ = None
  #  The selections Extend Selection grew from, and the one it made.
  __selection_steps__ = None
  __selection_grown__ = None
  #  The most lines of the blocks the top of the view is in drawn at the
  #  top, those found for a first line and revision, and where each is
  #  drawn, for a click; see 'findStickyLines'.
  __sticky_count__ = 5
  __sticky_key__ = None
  __sticky_lines__ = None
  __sticky_rows__ = None
  #  The kind of each line, for its background, and the revision of the
  #  text it was read at; see 'findRegions'.
  __region_kinds__ = None
  __region_revision__ = None
  #  The blocks and spans of 'findBlocks', and the revision and module
  #  name they were read at.
  __editor_blocks__ = None
  __blocks_key__ = None
  __zoom_action__ = None
  __breakpoint_action__ = None
  __breakpoint_edit_action__ = None
  __editor_breakpoints__ = None
  __editor_bookmarks__ = None
  __execution_line__ = None
  __editor_changes__ = None
  __change_marks__ = None
  #  The tests of the file and the run of one, see 'getTestMarks': the
  #  root of the project, the last outcome of each test by its id, the
  #  marks found and what they were found of, and the function asked to
  #  run a test.
  __test_root__ = None
  __test_outcomes__ = None
  __test_marks__ = None
  __test_key__ = None
  __run_test_action__ = None
  #  Python keeps the menu of a test, or Qt's calls of its actions would
  #  find them gone.
  __test_menu__ = None
  #  The coverage of the file by the last run that measured it, by line
  #  from 1, the function saying it of a line, and the revision of the
  #  text it was told of: an edit since hides it.
  __coverage_marks__ = None
  __coverage_words__ = None
  __coverage_revision__ = None
  __editor_settings__ = None
  #  The editors showing this editor's document, itself among them, one
  #  list they share; see 'createTwin'.
  __editor_family__ = None
  __focus_action__ = None
  #  The text the last 'copyText' or 'cutText' with no selection took,
  #  a whole line, for 'pasteText' to know it; of every editor.
  __line_clip__ = None
  #  The name the mouse rests on: where it begins, in Qt's units, where
  #  the mouse is on the screen, since when, and the problems there; and
  #  the same when its tip is shown; see 'getHover'.
  __hover_spot__ = None
  __hover_shown__ = None

  #  Public Variables

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def getFamily(self) -> List[CodeEditor]:
    """Gives the editors showing this editor's document, itself among
    them, in the order they were made."""
    if self.__editor_family__ is None:
      self.__editor_family__ = [self]
    return list(self.__editor_family__)

  def getHover(self) -> Optional[Tuple[int, QPoint, float, List[str]]]:
    """Gives the name the mouse rests on and its tip is not shown for
    yet: where the name begins, in Qt's units, where the mouse is on the
    screen, since when, by 'time.perf_counter', and the messages of the
    problems there; or None."""
    spot = self.__hover_spot__
    return None if spot is None or spot is self.__hover_shown__ else spot

  def getPath(self) -> Optional[str]:
    """Gives the path of the file, or None for a file not saved yet."""
    return self.__editor_path__

  def getTitle(self) -> str:
    """Gives the name of the file, or its name until it is saved."""
    if self.__editor_path__ is not None:
      return os.path.basename(self.__editor_path__)
    return self.__untitled_name__ or 'Untitled'

  def getKey(self) -> str:
    """Gives what tells the file from the others: its path, or its name
    until it is saved."""
    return self.__editor_path__ or self.getTitle()

  def isPython(self) -> bool:
    """Tells whether the file is Python: by its suffix, and a file not
    saved yet is."""
    if self.__editor_path__ is None:
      return True
    return self.__editor_path__.endswith(self.PYTHON_SUFFIXES)

  def isModified(self) -> bool:
    """Tells whether the text changed since it was opened or saved."""
    return self.document().isModified()

  def getIndentUnit(self) -> str:
    """Gives the unit of indentation."""
    return self.__indent_unit__

  def getLineEnding(self) -> str:
    """Gives the end of line the file is saved with."""
    return self.__line_ending__

  def getAnalysis(self) -> Optional[CodeAnalysis]:
    """Gives what was last found of the text, or None."""
    return self.__editor_analysis__

  def getParsedAnalysis(self) -> Optional[CodeAnalysis]:
    """Gives what was found of the text the last time Python took it,
    for names to offer while it does not."""
    return self.__parsed_analysis__

  def getProblemMarks(self) -> Dict[int, str]:
    """Gives the worst severity of the problems of each line; a line
    with only problems not highlighted has no mark."""
    marks = {}
    order = ('weak', 'warning', 'error')
    for line, problems in (self.__problem_lines__ or {}).items():
      shown = [p.getSeverity() for p in problems
               if p.getSeverity() != Problem.INFO]
      if shown:
        marks[line] = max(shown, key=order.index)
    return marks

  def getProblemsAt(self, line: int, column: int) -> List[Problem]:
    """Gives the problems over a column, in characters, of a line."""
    return [p for p in (self.__problem_lines__ or {}).get(line, ())
            if p.getColumn() <= column <= p.getColumn() + p.getLength()]

  def getBreakpoints(self) -> LineMarks:
    """Gives the lines of the breakpoints."""
    return self.__editor_breakpoints__

  def getBreakpointLines(self) -> List[int]:
    """Gives the lines of the breakpoints, from 1, as the debugger takes
    them."""
    return [line + 1 for line in self.__editor_breakpoints__.getLines()]

  def getBookmarks(self) -> LineMarks:
    """Gives the lines of the bookmarks."""
    return self.__editor_bookmarks__

  def getExecutionLine(self) -> Optional[int]:
    """Gives the line, from 0, the debugger stopped at, or None."""
    return self.__execution_line__

  def getChanges(self) -> Optional[GitChanges]:
    """Gives the changes since git's last commit, or None when the file
    is not in it."""
    return self.__editor_changes__

  def getChangeMarks(self) -> Dict[int, str]:
    """Gives the mark of each line changed since git's last commit."""
    return self.__change_marks__ or {}

  def getTestMarks(self) -> Dict[int, Tuple[str, str, Optional[str]]]:
    """Gives the tests of the file, see 'TestFinder', by their line
    from 0: each its id, its title, and its outcome when it last ran, or
    None; found again when the text, the file or the root changed."""
    key = (self.document().revision(), self.getPath(), self.__test_root__)
    if key != self.__test_key__:
      found = {}
      path = self.getPath()
      if path is not None and self.isPython():
        for line, identity, title in TestFinder.findTests(
            self.toPlainText(), path, self.__test_root__):
          found[line - 1] = (identity, title)
      self.__test_marks__, self.__test_key__ = found, key
    outcomes = self.__test_outcomes__ or {}
    return {line: (identity, title, outcomes.get(identity))
            for line, (identity, title) in self.__test_marks__.items()}

  def hasTests(self) -> bool:
    """Tells whether the file has tests to mark in the gutter."""
    return bool(self.getTestMarks())

  def getCoverageMarks(self) -> Dict[int, str]:
    """Gives the coverage of each line, from 0, by the last run that
    measured it: 'covered', 'missed' or 'partial'; none once the text
    was edited since."""
    if self.__coverage_revision__ != self.document().revision():
      return {}
    return {line - 1: mark
            for line, mark in (self.__coverage_marks__ or {}).items()}

  def describeCoverage(self, line: int) -> str:
    """Says how the last run covered a line, from 0, or nothing."""
    if line not in self.getCoverageMarks() or (
        self.__coverage_words__ is None):
      return ''
    return self.__coverage_words__(line + 1)

  def getGutter(self) -> LineGutter:
    """Gives the strip of line numbers."""
    if self.__editor_gutter__ is None:
      self.__editor_gutter__ = LineGutter(self)
    return self.__editor_gutter__

  def getLineHeight(self) -> float:
    """Gives how high a line is."""
    height = self.blockBoundingRect(self.firstVisibleBlock()).height()
    return height if height > 0 else CodeStyle.getAdvance() * 2

  def getCursorPlace(self) -> Tuple[int, int]:
    """Gives the line of the cursor, from 1, and its column, in
    characters from 1."""
    text, column = EditActions.getColumn(self)
    return self.textCursor().blockNumber() + 1, column + 1

  def getSelectedText(self) -> str:
    """Gives the text selected, with plain ends of line."""
    return self.textCursor().selectedText().replace(' ', '\n')

  def getWordAt(self, position: int) -> Optional[Tuple[int, int, str]]:
    """Gives where the name at a position begins and ends, in Qt's
    units, and the name, or None."""
    block = self.document().findBlock(position)
    text = block.text()
    column = TextUnits.fromUnits(text, position - block.position())
    for match in re.finditer(r'[^\W\d]\w*', text):
      if match.start() <= column <= match.end():
        return (block.position() + TextUnits.toUnits(text, match.start()),
                block.position() + TextUnits.toUnits(text, match.end()),
                match.group())
    return None

  def getMatchCount(self) -> int:
    """Gives how many places the find bar found."""
    return len(self.__find_spans__ or ())

  def isChangedOnDisk(self) -> bool:
    """Tells whether the file changed on the disk since it was read or
    written here."""
    if self.__editor_path__ is None:
      return False
    return self.readStamp(self.__editor_path__) != self.__disk_stamp__

  def findRegions(self) -> Optional[List[str]]:
    """Gives the kind of each line, as 'class' or 'docstring', for the
    background the color scheme gives it, read again when the text
    changed; see 'LineRegions'. None when the scheme gives no kind a
    background, or for a file not of Python. While Python cannot read
    the text, as with a bracket not yet closed, the kinds read last
    stay."""
    if not self.isPython() or (not CodeStyle.hasRegions() and (
        CodeStyle.getSchemePack() is None)):
      return None
    revision = self.document().revision()
    if revision != self.__region_revision__:
      self.__region_revision__ = revision
      try:
        self.__region_kinds__ = LineRegions.findKinds(self.toPlainText())
      except (tokenize.TokenError, SyntaxError):
        pass
    return self.__region_kinds__

  def getModuleName(self) -> str:
    """Gives the name of the file's module, as the names of what a
    window of the scheme in a folder belongs to begin: its name without
    '.py', or its folder's for '__init__.py'; the name it has until it
    is saved."""
    stem = os.path.splitext(self.getTitle())[0]
    if stem == '__init__' and self.__editor_path__ is not None:
      return os.path.basename(os.path.dirname(self.__editor_path__))
    return stem

  def findBlocks(self) -> Optional[Tuple[List[Tuple[str, ...]],
                                         List[Tuple[str, int, int, str]]]]:
    """Gives the blocks each line stands in and the spans of the
    docstrings and bodies, see 'LineRegions.findBlocks', read again
    when the text changed; None while the color scheme is none in a
    folder, or for a file not of Python. While Python cannot read the
    text, those read last stay; None before any was read."""
    if not self.isPython() or CodeStyle.getSchemePack() is None:
      return None
    key = (self.document().revision(), self.getModuleName())
    if key != self.__blocks_key__:
      self.__blocks_key__ = key
      try:
        self.__editor_blocks__ = LineRegions.findBlocks(
            self.toPlainText(), key[1])
      except (SyntaxError, ValueError):
        pass
    return self.__editor_blocks__

  def findLineFill(self, line: int, kind: str
                   ) -> Optional[Tuple[str, Dict[str, Any]]]:
    """Gives the kind or block whose fill of the scheme in a folder a
    line takes, and the fill, see 'SchemePack.findFill'; None where the
    scheme gives it none, or the scheme is none in a folder."""
    pack = CodeStyle.getSchemePack()
    found = self.findBlocks()
    if pack is None or found is None:
      return None
    blocks = found[0]
    chain = blocks[line] if line < len(blocks) else ('module',)
    return pack.findFill(kind, chain)

  def findSpan(self, line: int, kind: str
               ) -> Optional[Tuple[str, int, int, str]]:
    """Gives the innermost span of a kind, as 'docstring', a line stands
    in, None where it stands in none."""
    found = self.findBlocks()
    span = None
    for one in (found[1] if found is not None else ()):
      if one[0] == kind and one[1] <= line <= one[2]:
        span = one
    return span

  def findStickyLines(self) -> List[int]:
    """Gives the numbers, from 0, of the lines drawn at the top of the
    view: the headers of the blocks the first line seen is in, as a
    'class', a 'def', an 'if' or a 'for', the outermost first, at most
    as many as the settings say, the innermost kept."""
    first = self.firstVisibleBlock()
    count = self.__sticky_count__
    if count <= 0 or not first.isValid() or first.blockNumber() == 0:
      return []
    key = (first.blockNumber(), self.document().revision(), count)
    if key == self.__sticky_key__:
      return list(self.__sticky_lines__)
    want, block = None, first
    while block.isValid() and want is None:
      want = FoldRanges.indentOf(block.text())
      block = block.next()
    headers, block = [], first.previous()
    header = re.compile(r'\s*(async\s+)?(class|def|if|elif|else|for|'
                        r'while|with|try|except|finally|match|case)\b')
    while block.isValid() and want:
      indent = FoldRanges.indentOf(block.text())
      if indent is not None and indent < want:
        if header.match(block.text()):
          headers.append(block.blockNumber())
        want = indent
      block = block.previous()
    found = headers[::-1][-count:]
    self.__sticky_key__, self.__sticky_lines__ = key, found
    return list(found)

  def findVisibleLines(self) -> List[Line]:
    """Gives the lines seen, each its block, the top of its line in the
    viewport, its number from 0 and its text."""
    lines = []
    block = self.firstVisibleBlock()
    if not block.isValid():
      return lines
    offset = self.contentOffset()
    top = self.blockBoundingGeometry(block).translated(offset).top()
    height = self.getLineHeight()
    bottom = self.viewport().height()
    while block.isValid() and top <= bottom:
      if block.isVisible():
        lines.append((block, top, block.blockNumber(), block.text()))
        top += height
      block = block.next()
    return lines

  def _getCompletionList(self) -> RowList:
    """Gives the list of names offered, a child of the viewport."""
    if self.__completion_list__ is None:
      listed = RowList(self.viewport())
      listed.setFocusPolicy(Qt.FocusPolicy.NoFocus)
      listed.setSingleClick(True)
      listed.setFrameShape(QFrame.Shape.Box)
      listed.setChooseAction(self._acceptCompletion)
      listed.hide()
      self.__completion_list__ = listed
    return self.__completion_list__

  def getSuggestion(self) -> Optional[str]:
    """Gives what a language model offers to go on with at the cursor,
    or None: there is none, or the cursor moved, or the text changed, or
    text is selected, since it was offered."""
    if self.__ai_text__ is None:
      return None
    cursor = self.textCursor()
    if cursor.hasSelection() or cursor.position() != self.__ai_place__ or (
        self.document().revision() != self.__ai_revision__):
      return None
    return self.__ai_text__

  def isCompleting(self) -> bool:
    """Tells whether names are offered."""
    listed = self.__completion_list__
    return listed is not None and listed.isVisible()

  def _findX(self, text: str, column: int, block: QTextBlock,
             left: float) -> float:
    """Gives where a column, in characters, of a line is in the
    viewport: counted from the left of the text in a line of plain
    characters, asked of Qt in one with tabs or wide characters."""
    head = text[:column]
    if '\t' not in head and head.isascii():
      return left + column * CodeStyle.getAdvance()
    cursor = QTextCursor(self.document())
    cursor.setPosition(block.position() + TextUnits.toUnits(text, column))
    return float(self.cursorRect(cursor).left())

  def _getLeft(self) -> float:
    """Gives where the text of a line begins in the viewport."""
    return self.contentOffset().x() + self.document().documentMargin()

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def markHoverShown(self) -> None:
    """Notes that the tip of the name the mouse rests on is shown."""
    self.__hover_shown__ = self.__hover_spot__

  def clearHover(self) -> None:
    """Forgets the name the mouse rested on, and hides its tip, as after
    a key, a scroll or the mouse leaving."""
    if self.__hover_shown__ is not None:
      QToolTip.hideText()
    self.__hover_spot__ = None
    self.__hover_shown__ = None

  def setFocusAction(self, action: Callable[[CodeEditor], None]) -> None:
    """Sets the function told, with the editor, that it took the keys."""
    self.__focus_action__ = action

  def setPath(self, path: str) -> None:
    """Sets the path of the file, as after it is saved somewhere else,
    and colors it as Python if its suffix says so."""
    self.__editor_path__ = os.path.abspath(path)
    self._setupHighlighter()
    self._shareFile()

  def setUntitledName(self, name: str) -> None:
    """Sets the name of the file until it is saved."""
    self.__untitled_name__ = name
    self._shareFile()

  def setIndentUnit(self, unit: str) -> None:
    """Sets the unit of indentation."""
    self.__indent_unit__ = unit
    self.setTabStopDistance(CodeStyle.getAdvance() * (
        self.getSettings().get('tabWidth')))

  def getSettings(self) -> IdeSettings:
    """Gives the settings the editor follows."""
    if self.__editor_settings__ is None:
      self.__editor_settings__ = IdeSettings()
    return self.__editor_settings__

  def setEnvironment(self, environment: Optional[EnvironmentIndex]) -> None:
    """Sets what the environment of the project can import, which the
    completion offers, see 'CompletionSource'."""
    self.__editor_environment__ = environment

  def setRootsAction(self, action: Callable[[], List[str]]) -> None:
    """Sets what gives the folders the imports of the file are found
    in, which the completion follows; see 'WorktoyReader'."""
    self.__roots_action__ = action

  def setTemplateSource(self, source: Callable[[], Dict[str, str]]
                        ) -> None:
    """Sets what gives the live templates in use, their bodies by
    word, which Tab after the word expands; see 'LiveTemplates'."""
    self.__template_source__ = source

  def getTemplateSession(self) -> Optional[TemplateSession]:
    """Gives the fields of the template being filled in, or None."""
    return self.__template_session__

  def expandTemplate(self) -> bool:
    """Makes the word before the cursor, where it is the word of a live
    template, into the template, its first field selected, and tells
    whether it did; in a file of Python, with nothing selected."""
    cursor = self.textCursor()
    if cursor.hasSelection() or self.__template_source__ is None or (
        not self.isPython()):
      return False
    block = cursor.block()
    line = block.text()
    column = TextUnits.fromUnits(line, cursor.positionInBlock())
    word = LiveTemplates.findWord(line[:column], line[column:])
    if word is None:
      return False
    body = self.__template_source__().get(word)
    if not body:
      return False
    indent = line[:len(line) - len(line.lstrip())]
    try:
      made, stops, end = LiveTemplates.expand(body, indent,
                                              self.__indent_unit__)
    except ValueError:
      return False
    start = block.position() + TextUnits.toUnits(line,
                                                 column - len(word))
    cursor.beginEditBlock()
    cursor.setPosition(start)
    cursor.setPosition(block.position() + TextUnits.toUnits(line, column),
                       QTextCursor.MoveMode.KeepAnchor)
    cursor.insertText(made)
    cursor.endEditBlock()
    session = TemplateSession(
        self.document(), [(name, start + TextUnits.toUnits(made, first),
                           start + TextUnits.toUnits(made, last))
                          for name, first, last in stops],
        start + TextUnits.toUnits(made, end))
    if session.isEmpty():
      session.finish(self)
      self.__template_session__ = None
    else:
      session.select(self)
      self.__template_session__ = session
    return True

  def getEnvironment(self) -> Optional[EnvironmentIndex]:
    """Gives what the environment of the project can import, or None."""
    return self.__editor_environment__

  def applySettings(self, settings: IdeSettings) -> None:
    """Follows settings: the indentation of the text, when it has one
    and the settings say to keep it, else the style's; how wide a tab is
    drawn; where the margin is."""
    self.__editor_settings__ = settings
    self.__sticky_count__ = settings.get('stickyLines')
    found = self.findIndentUnit(self.toPlainText(), None)
    if found is None or not settings.get('detectIndent'):
      found = settings.getIndentUnit()
    self.setIndentUnit(found)
    self.viewport().update()

  def setAnalysis(self, analysis: CodeAnalysis) -> None:
    """Sets what was found of the text, and draws its problems."""
    self.__editor_analysis__ = analysis
    if analysis.isParsed():
      self.__parsed_analysis__ = analysis
    lines = {}
    for problem in analysis.getProblems():
      lines.setdefault(problem.getLine(), []).append(problem)
    self.__problem_lines__ = lines
    self.viewport().update()
    self.getGutter().update()
    self._shareFile()

  def setMatches(self, spans: List[Tuple[int, int]], current: int) -> None:
    """Sets the places the find bar found, in Qt's units, and the one
    chosen, to draw them."""
    self.__find_spans__ = list(spans)
    self.__find_current__ = current
    self.viewport().update()

  def setDefinitionAction(self, action: Callable[[Any, int], None]
                          ) -> None:
    """Sets the function Ctrl and a click call, with the editor and the
    position clicked."""
    self.__definition_action__ = action

  def setAcceptAction(self, action: Callable[
      [CodeEditor, int, int, str, bool], None]) -> None:
    """Sets the function told when a suggestion of the model is taken,
    or a part of it: the editor, where the text put in begins and ends,
    in Qt's units, the text, and whether it goes on a suggestion partly
    taken before."""
    self.__accept_action__ = action

  def setSuggestionKeys(self, word: str, line: str) -> None:
    """Sets the keys that take the next word and the rest of the line of
    what the model offers, in Qt's portable text, '' for none."""
    self.__word_keys__ = word
    self.__line_keys__ = line

  def setEscapeAction(self, action: Callable[[], None]) -> None:
    """Sets the function Escape calls when no names are offered."""
    self.__escape_action__ = action

  def setZoomAction(self, action: Callable[[int], None]) -> None:
    """Sets the function Ctrl and the wheel call, with +1 or -1."""
    self.__zoom_action__ = action

  def setBreakpointAction(self, action: Callable[[Any], None]) -> None:
    """Sets the function told, with the editor, that its breakpoints
    changed."""
    self.__breakpoint_action__ = action

  def setExecutionLine(self, line: Optional[int]) -> None:
    """Sets the line, from 0, the debugger stopped at, or None."""
    if line != self.__execution_line__:
      self.__execution_line__ = line
      self.viewport().update()
      self.getGutter().update()
      self._shareFile()

  def setChanges(self, changes: Optional[GitChanges]) -> None:
    """Sets the changes since git's last commit, or None."""
    self.__editor_changes__ = changes
    marks = {} if changes is None else changes.getMarks()
    if marks != self.__change_marks__:
      self.__change_marks__ = marks
      self.getGutter().update()
    self._shareFile()

  def applyColors(self) -> None:
    """Takes the colors of the scheme of 'CodeStyle': the ground, the
    text and the selection, and the code highlighted again."""
    palette = self.palette()
    for role, name in ((QPalette.ColorRole.Base, 'background'),
                       (QPalette.ColorRole.Text, 'text'),
                       (QPalette.ColorRole.Highlight, 'selection'),
                       (QPalette.ColorRole.HighlightedText,
                        'selected text')):
      palette.setColor(role, CodeStyle.getColor(name))
    self.setPalette(palette)
    if self.__editor_highlighter__ is not None:
      self.__editor_highlighter__.rehighlight()
    self.viewport().update()
    self.getGutter().update()

  def applyStyle(self) -> None:
    """Takes the font of 'CodeStyle', as after a zoom."""
    self.setFont(CodeStyle.getFont())
    self.document().setDefaultFont(CodeStyle.getFont())
    self.setIndentUnit(self.__indent_unit__)
    self._placeGutter()
    self.getGutter().update()
    self._getCompletionList().setFont(self.font())

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def _shareFile(self) -> None:
    """Gives the other editors of the family what is of the file, see
    'SHARED', and has them drawn again."""
    family = self.getFamily()
    if len(family) < 2:
      return
    for other in family:
      if other is self:
        continue
      for name in self.SHARED:
        setattr(other, name, getattr(self, name))
      other.viewport().update()
      other.getGutter().update()

  def _noteCursor(self) -> None:
    """The cursor moved: shows its line if folded, finds the partner of
    its bracket, and draws again."""
    cursor = self.textCursor()
    self.__known_cursor__ = (cursor.position(), cursor.anchor())
    block = cursor.block()
    if not block.isVisible():
      self.ensureShown(block)
    self.__bracket_pair__ = BracketMatcher.findPair(
        self.document(), cursor.position(), self.isPython())
    self.viewport().update()
    self.getGutter().update()

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __init__(self, parent: Optional[QWidget] = None) -> None:
    """An empty editor of a file of Python not saved yet."""
    super().__init__(parent)
    self.setFrameShape(QFrame.Shape.NoFrame)
    self.setLineWrapMode(QPlainTextEdit.LineWrapMode.NoWrap)
    self.setCenterOnScroll(True)
    self.setCursorWidth(2)
    self.viewport().setMouseTracking(True)
    palette = self.palette()
    palette.setColor(QPalette.ColorRole.Highlight,
                     CodeStyle.getColor('occurrence'))
    palette.setColor(QPalette.ColorRole.HighlightedText,
                     CodeStyle.getColor('text'))
    self.setPalette(palette)
    self.__editor_breakpoints__ = LineMarks(self.document())
    self.__editor_bookmarks__ = LineMarks(self.document())
    self._setupHighlighter()
    self.applyStyle()

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  DOMAIN SPECIFIC  # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def _setupHighlighter(self) -> None:
    """Colors the document as Python, or stops, by the kind of file."""
    if self.isPython() and self.__editor_highlighter__ is None:
      self.__editor_highlighter__ = PythonHighlighter(self.document())
    elif not self.isPython() and self.__editor_highlighter__ is not None:
      self.__editor_highlighter__.setDocument(None)
      self.__editor_highlighter__ = None

  def _placeGutter(self) -> None:
    """Gives the gutter its width at the left of the viewport."""
    gutter = self.getGutter()
    width = gutter.getWidthNeeded()
    self.setViewportMargins(width, 0, 0, 0)
    rect = self.contentsRect()
    gutter.setGeometry(QRect(rect.left(), rect.top(), width, rect.height()))

  def _drawUnder(self, painter: QPainter, lines: List[Line]) -> None:
    """Draws what lies under the text: the background of the kind of
    each line, see 'findRegions', the line of the cursor, the guides,
    the places of the name, what was found, the brackets and the
    margin."""
    width = self.viewport().width()
    height = self.getLineHeight()
    left = self._getLeft()
    advance = CodeStyle.getAdvance()
    cursor = self.textCursor()
    kinds = self.findRegions()
    if kinds:
      for block, top, line, text in lines:
        kind = kinds[line] if line < len(kinds) else 'code'
        rect = QRectF(0, top, width, height)
        found = self.findLineFill(line, kind)
        if found is None:
          color = CodeStyle.getRegionColor(kind)
          if color is not None:
            painter.fillRect(rect, color)
          continue
        name, fill = found
        if 'color' in fill:
          painter.fillRect(rect, QColor(*fill['color']))
        elif 'image' in fill:
          self._drawPicture(painter, rect, line, fill)
        else:
          span = self.findSpan(line, name)
          if span is not None:
            self._drawWindow(painter, rect, span, fill)
    if not cursor.hasSelection():
      number = cursor.blockNumber()
      for block, top, line, text in lines:
        if line == number:
          painter.fillRect(QRectF(0, top, width, height),
                           CodeStyle.getColor('current line'))
    for block, top, line, text in lines:
      if line == self.__execution_line__:
        painter.fillRect(QRectF(0, top, width, height),
                         CodeStyle.getColor('execution'))
    self._drawGuides(painter, lines, left, height)
    if not cursor.hasSelection():
      self._drawOccurrences(painter, lines, cursor, left, height)
    self._drawFound(painter, lines, left, height)
    pair = self.__bracket_pair__
    if pair is not None:
      document = self.document()
      for position in pair:
        block = document.findBlock(position)
        for seen, top, line, text in lines:
          if line == block.blockNumber():
            column = TextUnits.fromUnits(text, position - block.position())
            x = self._findX(text, column, block, left)
            painter.fillRect(QRectF(x, top, advance, height),
                             CodeStyle.getColor('bracket', 90))
    margin = left + self.getSettings().get('maxLineLength') * advance
    painter.setPen(CodeStyle.getColor('margin'))
    painter.drawLine(QPointF(margin, 0), QPointF(margin,
                                                 self.viewport().height()))

  def _drawPicture(self, painter: QPainter, rect: QRectF, line: int,
                   fill: Dict[str, Any]) -> None:
    """Draws a picture of the scheme in a folder faint behind a line:
    repeated down and across the document, scrolling with it, for
    'tile'; spread over the view and held still, for 'fixed'."""
    painter.save()
    painter.setClipRect(rect)
    painter.setOpacity(fill['opacity'])
    if fill['mode'] == 'tile':
      #  The place in the picture at the line's left end: the line's
      #  place in the document, so the picture scrolls with the text.
      picture = CodeStyle.getPicture(fill['image'])
      painter.drawTiledPixmap(rect, picture, QPointF(
          self.horizontalScrollBar().value() % picture.width(),
          line * self.getLineHeight() % picture.height()))
    else:
      view = self.viewport()
      picture = CodeStyle.getCoverPicture(fill['image'], view.width(),
                                          view.height())
      painter.drawPixmap(rect, picture, rect)
    painter.restore()

  def _drawWindow(self, painter: QPainter, rect: QRectF,
                  span: Tuple[str, int, int, str],
                  fill: Dict[str, Any]) -> None:
    """
    Draws behind a line of a docstring or a body its window into the
    picture granted to what it belongs to, see 'ArtDistributor'.

    The picture stands still in the view: it covers the whole view, by
    its proportions, its middle kept, and stays where it is as the text
    scrolls; the lines of the span are a window sliding over it, each
    showing the part of the picture behind it.
    """
    pack = CodeStyle.getSchemePack()
    folder = pack.getFolder()
    names = [os.path.relpath(path, folder)
             for path in pack.getPool(fill['window'])]
    granted = CodeStyle.getArtDistributor().grant(
        pack.getName(), fill['window'], span[3], names)
    view = self.viewport()
    picture = CodeStyle.getCoverPicture(os.path.join(folder, granted),
                                        view.width(), view.height())
    painter.save()
    painter.setClipRect(rect)
    painter.setOpacity(fill['opacity'])
    painter.drawPixmap(QPointF(0, 0), picture)
    painter.restore()

  def _drawGuides(self, painter: QPainter, lines: List[Line], left: float,
                  height: float) -> None:
    """Draws a thin line down at each level of indentation."""
    unit = max(1, len(self.__indent_unit__.expandtabs(8)))
    advance = CodeStyle.getAdvance()
    depths = [FoldRanges.indentOf(text) for _, _, _, text in lines]
    painter.setPen(CodeStyle.getColor('guide'))
    for index, (block, top, line, text) in enumerate(lines):
      depth = depths[index]
      if depth is None:
        before = next((d for d in reversed(depths[:index])
                       if d is not None), 0)
        after = next((d for d in depths[index + 1:] if d is not None), 0)
        depth = min(before, after)
      for column in range(0, depth, unit):
        x = int(left + column * advance) + 0.5
        painter.drawLine(QPointF(x, top), QPointF(x, top + height))

  def _drawOccurrences(self, painter: QPainter, lines: List[Line],
                       cursor: QTextCursor, left: float,
                       height: float) -> None:
    """Lights the other places of the name at the cursor."""
    found = self.getWordAt(cursor.position())
    if found is None or len(found[2]) < 2:
      return
    word = found[2]
    if word in PythonLexer.KEYWORDS:
      return
    pattern = re.compile(r'(?<!\w)%s(?!\w)' % re.escape(word))
    color = CodeStyle.getColor('occurrence', 150)
    advance = CodeStyle.getAdvance()
    for block, top, line, text in lines:
      if word not in text:
        continue
      for match in pattern.finditer(text):
        x = self._findX(text, match.start(), block, left)
        painter.fillRect(QRectF(x, top, advance * len(word), height),
                         color)

  def _drawFound(self, painter: QPainter, lines: List[Line], left: float,
                 height: float) -> None:
    """Lights what the find bar found in the lines seen."""
    spans = self.__find_spans__
    if not spans or not lines:
      return
    first = lines[0][0].position()
    last = lines[-1][0].position() + lines[-1][0].length()
    index = max(0, bisect.bisect_left(spans, (first, first)) - 1)
    while index < len(spans) and spans[index][0] < last:
      start, end = spans[index]
      for block, top, line, text in lines:
        position = block.position()
        if position <= start < position + block.length():
          column = TextUnits.fromUnits(text, start - position)
          stop = TextUnits.fromUnits(text, min(end, position
                                               + block.length() - 1)
                                     - position)
          x = self._findX(text, column, block, left)
          x2 = self._findX(text, stop, block, left)
          name = 'current match' if index == self.__find_current__ else (
              'match')
          painter.fillRect(QRectF(x, top, max(2.0, x2 - x), height),
                           CodeStyle.getColor(name, 110))
      index += 1

  def _drawOver(self, painter: QPainter, lines: List[Line]) -> None:
    """Draws what lies over the text: the wavy lines of problems and the
    boxes of lines folded."""
    left = self._getLeft()
    height = self.getLineHeight()
    advance = CodeStyle.getAdvance()
    problems = self.__problem_lines__ or {}
    boxes = []
    for block, top, line, text in lines:
      for problem in problems.get(line + 1, ()):
        if problem.getSeverity() == Problem.INFO:
          continue
        column = min(problem.getColumn(), max(0, len(text) - 1))
        end = min(len(text), column + problem.getLength())
        x = self._findX(text, column, block, left)
        x2 = max(x + advance, self._findX(text, max(end, column + 1),
                                          block, left))
        self._drawWave(painter, x, x2, top + height - 2,
                       CodeStyle.getColor(problem.getSeverity()))
      if FoldRanges.isFolded(block):
        x = self._findX(text, len(text), block, left) + advance
        box = QRectF(x, top + 2, advance * 3 + 8, height - 4)
        painter.setPen(CodeStyle.getColor('fold'))
        painter.setBrush(CodeStyle.getColor('gutter'))
        painter.drawRoundedRect(box, 3, 3)
        painter.drawText(box, Qt.AlignmentFlag.AlignCenter, '...')
        boxes.append((box, line))
    self.__fold_boxes__ = boxes

  @staticmethod
  def _drawWave(painter: QPainter, start: float, end: float, down: float,
                color: Any) -> None:
    """Draws a wavy line from one place to another."""
    path = QPainterPath()
    path.moveTo(QPointF(start, down))
    x, up = start, True
    while x < end:
      x = min(end, x + 2.0)
      path.lineTo(QPointF(x, down - 1.5 if up else down))
      up = not up
    painter.setBrush(Qt.BrushStyle.NoBrush)
    painter.setPen(QPen(color, 1.0))
    painter.drawPath(path)

  def _showCompletion(self, explicit: bool) -> None:
    """Offers names for the word at the cursor: always when asked by
    Ctrl+Space, after a dot or two letters when typed, never in a string
    or a comment unless asked."""
    text, column = EditActions.getColumn(self)
    start, typed, owner = CompletionSource.findPrefix(text, column)
    if not explicit:
      if owner is None and len(typed) < 2:
        self._hideCompletion()
        return
      if self.isPython() and self._isInWords(text, column):
        return
    analysis = self.__parsed_analysis__ or self.__editor_analysis__
    line = self.textCursor().blockNumber() + 1
    block = self.textCursor().block()
    self.__completion_all__ = CompletionSource.complete(
        analysis, self.toPlainText(), owner, line,
        self.__editor_environment__, text[:start], self.__editor_path__,
        () if self.__roots_action__ is None else self.__roots_action__())
    self.__completion_start__ = block.position() + TextUnits.toUnits(
        text, start)
    self._updateCompletion()

  def _isInWords(self, text: str, column: int) -> bool:
    """Tells whether a column of a line is in a string or a comment."""
    before = self.textCursor().block().previous()
    state = before.userState() if before.isValid() else 0
    for start, length, kind in PythonLexer.lex(text, max(0, state))[0]:
      if kind in ('string', 'comment') and start < column <= start + length:
        return True
    return False

  def _updateCompletion(self) -> None:
    """Shows the names that match what is typed since the word began,
    under the cursor, or hides them when none match."""
    if self.__completion_all__ is None:
      return
    cursor = self.textCursor()
    start = self.__completion_start__
    block = cursor.block()
    if cursor.position() < start or start < block.position():
      self._hideCompletion()
      return
    text = block.text()
    typed = text[TextUnits.fromUnits(text, start - block.position()):
                 TextUnits.fromUnits(text, cursor.positionInBlock())]
    if typed and not re.fullmatch(r'[^\W\d]\w*', typed):
      self._hideCompletion()
      return
    found = CompletionSource.filter(self.__completion_all__, typed)
    if not found or (len(found) == 1 and found[0][0] == typed):
      self._hideCompletion()
      return
    rows = [Row(name, detail, self.BADGES.get(kind, ('?', 'muted')),
                (name, kind)) for name, kind, detail in found]
    listed = self._getCompletionList()
    listed.setRows(rows)
    advance = CodeStyle.getAdvance()
    longest = max(len(name) + len(detail) for name, _, detail in found[:50])
    width = int(min(560, max(280, longest * advance + 90)))
    height = min(10, len(rows)) * listed.getRowHeight() + (
        2 * listed.frameWidth())
    place = self.cursorRect(cursor)
    x = place.left() - int(len(typed) * advance) - 30
    y = place.bottom() + 3
    if y + height > self.viewport().height() and place.top() > height:
      y = place.top() - height - 3
    x = max(0, min(x, self.viewport().width() - width))
    listed.setGeometry(QRect(x, y, width, height))
    listed.show()
    listed.raise_()

  def _acceptCompletion(self, row: Optional[Row] = None) -> None:
    """Puts the name chosen in the place of what is typed."""
    row = row or self._getCompletionList().getCurrent()
    if row is None:
      return
    cursor = self.textCursor()
    cursor.setPosition(self.__completion_start__,
                       QTextCursor.MoveMode.KeepAnchor)
    cursor.insertText(row.getPayload()[0])
    self.setTextCursor(cursor)
    self._hideCompletion()

  def _hideCompletion(self) -> None:
    """Hides the names offered."""
    self.__completion_all__ = None
    if self.__completion_list__ is not None:
      self.__completion_list__.hide()

  def _afterType(self, text: str) -> None:
    """After a key: notes the cursor, and offers names or updates
    them; what the model offered stays as far as the key typed it."""
    self._noteCursor()
    self._typeThrough(text)
    if self.isCompleting():
      self._updateCompletion()
    elif self.getSuggestion() is not None:
      #  The names would take Tab from what the model offers; Ctrl+Space
      #  still shows them.
      return
    elif text and (text == '.' or re.fullmatch(r'\w', text)):
      if text != '.' or self.isPython():
        self._showCompletion(False)

  def _handleCompletionKey(self, event: QKeyEvent) -> bool:
    """Takes the keys that move in the names offered and choose one,
    and tells whether it took the key; Tab after the word of a live
    template makes the template instead."""
    key, Key = event.key(), Qt.Key
    listed = self._getCompletionList()
    steps = {Key.Key_Up.value: -1, Key.Key_Down.value: 1,
             Key.Key_PageUp.value: -9, Key.Key_PageDown.value: 9}
    if key in steps:
      listed.moveCurrent(steps[key])
      return True
    if key == Key.Key_Tab.value and self.expandTemplate():
      self._hideCompletion()
      return True
    if key in (Key.Key_Return.value, Key.Key_Enter.value, Key.Key_Tab.value):
      self._acceptCompletion()
      return True
    if key == Key.Key_Escape.value:
      self._hideCompletion()
      return True
    return False

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  OPTIONAL METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  REQUIRED METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  PARENT METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def event(self, event: QEvent) -> bool:
    """While the model offers code, takes the keys of its next word and
    of the rest of its line before a command of the menus that has them
    too, as Forward has Ctrl+Alt+Right: Qt asks the editor first, by a
    'ShortcutOverride', and then gives them to 'keyPressEvent'."""
    if self.__ai_text__ is not None and (
        event.type() is QEvent.Type.ShortcutOverride) and isinstance(
        event, QKeyEvent) and self.getSuggestion() is not None:
      pressed = self.findPressedKeys(event)
      if pressed and pressed in (self.__word_keys__, self.__line_keys__):
        event.accept()
        return True
    return super().event(event)

  def keyPressEvent(self, event: QKeyEvent) -> None:
    """The smart keys of the editor, see the class; after them the view
    scrolls no more than it takes to show the cursor, but by a page for
    Page Up and Page Down."""
    Key, Standard = Qt.Key, QKeySequence.StandardKey
    self.clearHover()
    keys = event.modifiers() & ~Qt.KeyboardModifier.KeypadModifier
    bar = self.verticalScrollBar()
    if keys == Qt.KeyboardModifier.ControlModifier and event.key() in (
        Key.Key_Up.value, Key.Key_Down.value):
      self._hideCompletion()
      step = 1 if event.key() == Key.Key_Down.value else -1
      bar.setValue(bar.value() + step)
      return
    for standard, action in ((Standard.Cut, self.cutText),
                             (Standard.Copy, self.copyText),
                             (Standard.Paste, self.pasteText)):
      if event.matches(standard):
        before = bar.value()
        action()
        self._afterType('')
        self._scrollLess(before)
        return
    before = bar.value()
    self._pressKey(event)
    if event.key() not in (Key.Key_PageUp.value, Key.Key_PageDown.value):
      self._scrollLess(before)

  def _pressKey(self, event: QKeyEvent) -> None:
    """The smart keys of the editor; see the class."""
    key, Key = event.key(), Qt.Key
    keys = event.modifiers()
    ctrl = bool(keys & Qt.KeyboardModifier.ControlModifier)
    shift = bool(keys & Qt.KeyboardModifier.ShiftModifier)
    alt = bool(keys & Qt.KeyboardModifier.AltModifier)
    unit, python = self.__indent_unit__, self.isPython()
    if self.isCompleting() and self._handleCompletionKey(event):
      return
    if self.getSuggestion() is not None:
      pressed = self.findPressedKeys(event)
      if pressed and pressed == self.__word_keys__:
        self.acceptSuggestedWord()
        return
      if pressed and pressed == self.__line_keys__:
        self.acceptSuggestedLine()
        return
    if self.getSuggestion() is not None and not (ctrl or alt):
      if key == Key.Key_Tab.value and not shift:
        self.acceptSuggestion()
        self._afterType('')
        return
      if key == Key.Key_Escape.value:
        self.clearSuggestion()
        return
    session = self.__template_session__
    if session is not None and not (ctrl or alt):
      if key in (Key.Key_Tab.value, Key.Key_Return.value,
                 Key.Key_Enter.value) and not shift:
        if not session.step(self, 1):
          self.__template_session__ = None
        self._afterType('')
        return
      if key == Key.Key_Backtab.value:
        session.step(self, -1)
        return
      if key == Key.Key_Escape.value:
        session.leave()
        self.__template_session__ = None
        return
    if key == Key.Key_Space.value and ctrl:
      self._showCompletion(True)
      return
    if key == Key.Key_Escape.value:
      if self.__escape_action__ is not None:
        self.__escape_action__()
      return
    if key in (Key.Key_Return.value, Key.Key_Enter.value) and not (
        ctrl or alt):
      if shift:
        self.moveCursor(QTextCursor.MoveOperation.EndOfBlock)
      EditActions.newline(self, unit, python)
      self._afterType('')
      return
    if key == Key.Key_Tab.value and not ctrl and self.expandTemplate():
      self._afterType('')
      return
    if key == Key.Key_Tab.value and not ctrl:
      first, last = EditActions.findLines(self)
      if self.textCursor().hasSelection() and last > first:
        EditActions.indentLines(self, unit)
      else:
        EditActions.insertIndent(self, unit)
      self._afterType('')
      return
    if key == Key.Key_Backtab.value:
      EditActions.unindentLines(self, unit)
      self._afterType('')
      return
    if key == Key.Key_Backspace.value and not (ctrl or alt or shift):
      if EditActions.backspace(self, unit):
        self._afterType('')
        return
    if key == Key.Key_Home.value and not ctrl:
      EditActions.smartHome(self, shift)
      self._afterType('')
      return
    text = self.findTyped(event)
    if text and EditActions.typePair(self, text):
      self._afterType(text)
      return
    super().keyPressEvent(event)
    self._afterType(text)

  def mousePressEvent(self, event: QMouseEvent) -> None:
    """Unfolds at a box of a fold; with Ctrl, goes to where the name
    clicked is defined; else places the cursor. A template being filled
    in is left as it is."""
    self._hideCompletion()
    self.__template_session__ = None
    point = event.position()
    for top, bottom, line in self.__sticky_rows__ or ():
      if top <= point.y() < bottom:
        self.goTo(line + 1, 0, 0, False)
        self._noteCursor()
        return
    for box, line in self.__fold_boxes__ or ():
      if box.contains(point):
        self.toggleFold(self.document().findBlockByNumber(line))
        return
    super().mousePressEvent(event)
    self._noteCursor()
    ctrl = event.modifiers() & Qt.KeyboardModifier.ControlModifier
    if ctrl and event.button() is Qt.MouseButton.LeftButton:
      if self.__definition_action__ is not None:
        self.__definition_action__(self, self.textCursor().position())

  def mouseReleaseEvent(self, event: QMouseEvent) -> None:
    """Notes the cursor after a selection by the mouse."""
    super().mouseReleaseEvent(event)
    self._noteCursor()

  def mouseMoveEvent(self, event: QMouseEvent) -> None:
    """Selects while a button is held, the view scrolling a line at a
    time past its edge; else tells the problem under the mouse in a
    tip."""
    before = self.verticalScrollBar().value()
    super().mouseMoveEvent(event)
    if event.buttons() & Qt.MouseButton.LeftButton:
      self._scrollLess(before)
      return
    point = event.position()
    cursor = self.cursorForPosition(point.toPoint())
    block = cursor.block()
    text = block.text()
    column = TextUnits.fromUnits(text, cursor.positionInBlock())
    problems = self.getProblemsAt(block.blockNumber() + 1, column)
    if problems:
      QToolTip.showText(event.globalPosition().toPoint(),
                        '\n'.join(p.getMessage() for p in problems), self)
    elif self.__hover_shown__ is None:
      QToolTip.hideText()
    word = self.getWordAt(cursor.position())
    start = None if word is None or column >= len(text) else word[0]
    held = self.__hover_spot__
    if start is None:
      self.__hover_spot__ = None
      self.__hover_shown__ = None
    elif held is None or held[0] != start:
      self.__hover_spot__ = (start, event.globalPosition().toPoint(),
                             time.perf_counter(), [
                                 p.getMessage() for p in problems])
      self.__hover_shown__ = None

  def leaveEvent(self, event: QEvent) -> None:
    """The mouse left: nothing is hovered."""
    self.clearHover()
    super().leaveEvent(event)

  def wheelEvent(self, event: QWheelEvent) -> None:
    """Zooms with Ctrl held; else scrolls."""
    self._hideCompletion()
    self.clearHover()
    if event.modifiers() & Qt.KeyboardModifier.ControlModifier:
      if self.__zoom_action__ is not None:
        self.__zoom_action__(1 if event.angleDelta().y() > 0 else -1)
      return
    super().wheelEvent(event)

  def focusInEvent(self, event: QFocusEvent) -> None:
    """Tells the function of focus that the editor took the keys."""
    super().focusInEvent(event)
    if self.__focus_action__ is not None:
      self.__focus_action__(self)

  def focusOutEvent(self, event: QFocusEvent) -> None:
    """Hides the names offered."""
    self._hideCompletion()
    super().focusOutEvent(event)

  def timerEvent(self, event: QTimerEvent) -> None:
    """Qt's timers: of the cursor's blink, and of the scroll while the
    mouse selects past the edge of the view, a line at a time."""
    before = self.verticalScrollBar().value()
    super().timerEvent(event)
    self._scrollLess(before)

  def resizeEvent(self, event: QResizeEvent) -> None:
    """Keeps the gutter as high as the editor."""
    super().resizeEvent(event)
    self._placeGutter()

  def scrollContentsBy(self, dx: int, dy: int) -> None:
    """Scrolls, and the gutter with it. Qt moves what is drawn already
    and draws only the strip scrolled into view; with the pictures of a
    scheme in a folder the whole view is drawn again, as a picture of a
    window stands still in the view while the text moves over it."""
    super().scrollContentsBy(dx, dy)
    if CodeStyle.getSchemePack() is not None:
      self.viewport().update()
    self.getGutter().update()
    self._hideCompletion()

  def paintEvent(self, event: QPaintEvent) -> None:
    """Draws under the text, has Qt draw the text, and draws over it."""
    lines = self.findVisibleLines()
    painter = QPainter(self.viewport())
    self._drawUnder(painter, lines)
    painter.end()
    super().paintEvent(event)
    painter = QPainter(self.viewport())
    painter.setRenderHint(QPainter.RenderHint.Antialiasing)
    self._drawOver(painter, lines)
    suggestion = self.getSuggestion()
    if suggestion:
      self._drawSuggestion(painter, suggestion)
    self._drawSticky(painter)
    painter.end()

  def _drawSticky(self, painter: QPainter) -> None:
    """Draws the lines of 'findStickyLines' at the top of the view, as
    the highlighter colors them, over a ground of their own, with a
    line under them."""
    rows = []
    numbers = self.findStickyLines()
    if numbers:
      height = self.getLineHeight()
      width = self.viewport().width()
      x = self.contentOffset().x()
      bottom = height * len(numbers)
      painter.fillRect(QRectF(0, 0, width, bottom),
                       CodeStyle.getColor('gutter'))
      document = self.document()
      kinds = self.findRegions() or []
      for row, number in enumerate(numbers):
        top = row * height
        if number < len(kinds):
          found = self.findLineFill(number, kinds[number])
          if found is None:
            color = CodeStyle.getRegionColor(kinds[number])
          else:
            color = (QColor(*found[1]['color']) if 'color' in found[1]
                     else None)
          if color is not None:
            painter.fillRect(QRectF(0, top, width, height), color)
        layout = document.findBlockByNumber(number).layout()
        layout.draw(painter, QPointF(x, top), [])
        rows.append((top, top + height, number))
      painter.setPen(CodeStyle.getColor('fold'))
      line = bottom - 0.5
      painter.drawLine(QPointF(0, line), QPointF(width, line))
    self.__sticky_rows__ = rows

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  PUBLIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def complete(self) -> None:
    """Offers names to finish the word at the cursor, as Ctrl+Space
    does."""
    self._showCompletion(True)

  def extendSelection(self) -> bool:
    """Grows the selection to the smallest part of the code that holds
    it and is larger; see 'SelectionSteps'. Tells whether it grew."""
    cursor = self.textCursor()
    here = (cursor.selectionStart(), cursor.selectionEnd())
    if here != self.__selection_grown__:
      self.__selection_steps__ = []
    text = self.toPlainText()
    start = TextUnits.fromUnits(text, here[0])
    end = TextUnits.fromUnits(text, here[1])
    first, last = SelectionSteps.findLarger(text, start, end)
    if (first, last) == (start, end):
      return False
    self.__selection_steps__.append(here)
    self._selectUnits(TextUnits.toUnits(text, first),
                      TextUnits.toUnits(text, last))
    return True

  def shrinkSelection(self) -> bool:
    """Gives back the selection Extend Selection grew the one shown from;
    tells whether there was one. A selection made otherwise is left."""
    cursor = self.textCursor()
    here = (cursor.selectionStart(), cursor.selectionEnd())
    if here != self.__selection_grown__ or not self.__selection_steps__:
      return False
    self._selectUnits(*self.__selection_steps__.pop())
    return True

  def _selectUnits(self, start: int, end: int) -> None:
    """Selects from a place to another, in Qt's units, the cursor at the
    end, and keeps it as the selection grown."""
    cursor = self.textCursor()
    cursor.setPosition(start)
    cursor.setPosition(end, QTextCursor.MoveMode.KeepAnchor)
    self.setTextCursor(cursor)
    self.__selection_grown__ = (start, end)
    self._noteCursor()

  def setSuggestion(self, text: str) -> None:
    """Shows what a language model offers to go on with at the cursor,
    gray, after it; Tab takes it, Esc drops it, and typing what it
    begins with keeps the rest."""
    self.__ai_text__ = text
    self.__ai_taken__ = False
    self.__ai_place__ = self.textCursor().position()
    self.__ai_revision__ = self.document().revision()
    self.viewport().update()

  def clearSuggestion(self) -> None:
    """Drops what the model offered."""
    self.__ai_taken__ = False
    if self.__ai_text__ is not None:
      self.__ai_text__ = None
      self.viewport().update()

  def acceptSuggestion(self) -> bool:
    """Puts what the model offered at the cursor, as one step to undo;
    tells whether there was any."""
    return self._takeSuggestion(None)

  def acceptSuggestedWord(self) -> bool:
    """Puts the next word of what the model offered at the cursor, as
    one step to undo, the rest staying offered; see 'findWordEnd'. Tells
    whether there was any."""
    return self._takeSuggestion(self.findWordEnd)

  def acceptSuggestedLine(self) -> bool:
    """Puts the rest of the line of what the model offered at the
    cursor, as one step to undo, the rest staying offered; see
    'findLineEnd'. Tells whether there was any."""
    return self._takeSuggestion(self.findLineEnd)

  def _takeSuggestion(self, findEnd: Optional[Callable[[str], int]]
                      ) -> bool:
    """Puts what the model offered at the cursor, as much as a function
    finds, or all of it for None, as one step to undo; offers the rest,
    and tells the function of 'setAcceptAction'. Tells whether there was
    any."""
    text = self.getSuggestion()
    continued = self.__ai_taken__
    self.clearSuggestion()
    if not text:
      return False
    count = len(text) if findEnd is None else findEnd(text)
    taken, rest = text[:count], text[count:]
    cursor = self.textCursor()
    start = cursor.position()
    cursor.beginEditBlock()
    cursor.insertText(taken)
    cursor.endEditBlock()
    self.setTextCursor(cursor)
    if rest:
      self.setSuggestion(rest)
      self.__ai_taken__ = True
    if self.__accept_action__ is not None:
      self.__accept_action__(self, start, cursor.position(), taken,
                             continued)
    return True

  def _typeThrough(self, text: str) -> None:
    """After a key typed what the model offered begins with, the rest of
    it stays offered; after any other key, it goes."""
    offered = self.__ai_text__
    if offered is None:
      return
    units = len(text.encode('utf-16-le')) // 2
    cursor = self.textCursor()
    if text and offered.startswith(text) and len(offered) > len(text) and (
        not cursor.hasSelection()) and (
        cursor.position() == self.__ai_place__ + units):
      self.__ai_text__ = offered[len(text):]
      self.__ai_place__ = cursor.position()
      self.__ai_revision__ = self.document().revision()
      return
    self.clearSuggestion()

  def _drawSuggestion(self, painter: QPainter, text: str) -> None:
    """Draws what the model offers: its first line gray after the
    cursor, the lines after it in a box under the line of the cursor."""
    shown = text.replace('\t', ' ' * self.getSettings().get('tabWidth'))
    first, *rest = shown.split('\n')
    place = self.cursorRect()
    height = self.getLineHeight()
    metrics = QFontMetricsF(self.font())
    painter.setFont(self.font())
    painter.setPen(CodeStyle.getColor('weak'))
    if first:
      painter.drawText(QPointF(place.left() + 1, place.top()
                               + metrics.ascent()), first)
    if not rest:
      return
    left = self._getLeft()
    advance = CodeStyle.getAdvance()
    widest = max(len(line) for line in rest)
    box = QRectF(left - 2, place.top() + height, widest * advance + 12,
                 len(rest) * height + 4)
    painter.setPen(CodeStyle.getColor('margin'))
    painter.setBrush(CodeStyle.getColor('current line', 240))
    painter.drawRoundedRect(box, 3, 3)
    painter.setPen(CodeStyle.getColor('weak'))
    for index, line in enumerate(rest):
      painter.drawText(QPointF(left + 4, box.top() + 2 + index * height
                               + metrics.ascent()), line)

  def _scrollLess(self, before: int) -> None:
    """
    Where the view scrolled from a line at the top since, scrolls it
    back as far as the cursor stays shown: to the cursor's line at the
    top when it is above, or at the bottom when below.

    The editor lets the view scroll past the end of the text until the
    last line is at the top, as Qt does with 'centerOnScroll'; which also
    has Qt put the cursor in the middle of the view each time it leaves
    it. This takes that back.
    """
    bar = self.verticalScrollBar()
    now = bar.value()
    if now == before:
      return
    line = self.textCursor().block().firstLineNumber()
    rows = max(int(self.viewport().height() // self.getLineHeight()), 1)
    if line < before:
      wanted = line
    elif line > before + rows - 1:
      wanted = line - rows + 1
    else:
      wanted = before
    if wanted != now:
      bar.setValue(wanted)

  def _findLineSpan(self) -> Tuple[int, int, str]:
    """Gives where the line of the cursor begins and ends in Qt's units,
    its line break counted, the one before it for the last line, and its
    text with a line break."""
    block = self.textCursor().block()
    start = block.position()
    end = start + block.length()
    if not block.next().isValid():
      end -= 1
      if block.previous().isValid():
        start -= 1
    return start, end, block.text() + '\n'

  def copyText(self) -> None:
    """Copies the selection; with none, the line of the cursor, with its
    line break, which 'pasteText' then puts above a line."""
    cursor = self.textCursor()
    if cursor.hasSelection():
      self.copy()
      return
    text = self._findLineSpan()[2]
    QGuiApplication.clipboard().setText(text)
    CodeEditor.__line_clip__ = text

  def cutText(self) -> None:
    """Cuts the selection; with none, the line of the cursor, with its
    line break, the cursor kept at its column on the line that takes its
    place."""
    cursor = self.textCursor()
    if cursor.hasSelection():
      self.cut()
      return
    start, end, text = self._findLineSpan()
    column = cursor.positionInBlock()
    QGuiApplication.clipboard().setText(text)
    CodeEditor.__line_clip__ = text
    editing = QTextCursor(self.document())
    editing.setPosition(start)
    editing.setPosition(end, QTextCursor.MoveMode.KeepAnchor)
    editing.removeSelectedText()
    block = editing.block()
    cursor = QTextCursor(block)
    cursor.setPosition(block.position() + min(column, block.length() - 1))
    self.setTextCursor(cursor)

  def pasteText(self) -> None:
    """Pastes; a line 'copyText' or 'cutText' took with no selection goes
    above the line of the cursor, the cursor staying at its place."""
    cursor = self.textCursor()
    text = QGuiApplication.clipboard().text()
    if cursor.hasSelection() or not text or (
        text != CodeEditor.__line_clip__):
      self.paste()
      return
    held = cursor.position()
    editing = QTextCursor(self.document())
    editing.setPosition(cursor.block().position())
    editing.insertText(text)
    cursor.setPosition(held + len(text.encode('utf-16-le')) // 2)
    self.setTextCursor(cursor)

  def createTwin(self) -> CodeEditor:
    """Gives a new editor of this editor's document, in its family, at
    the same place; see the class."""
    twin = type(self)()
    twin.setDocument(self.document())
    self.getFamily()
    self.__editor_family__.append(twin)
    twin.__editor_family__ = self.__editor_family__
    for name in self.SHARED:
      setattr(twin, name, getattr(self, name))
    twin.applySettings(self.getSettings())
    twin.applyStyle()
    cursor = twin.textCursor()
    cursor.setPosition(self.textCursor().position())
    twin.setTextCursor(cursor)
    twin.poll()
    return twin

  def leaveFamily(self) -> None:
    """Takes the editor out of its family, as before it is closed; the
    document goes to one that stays, so it lives on with it."""
    family = self.__editor_family__
    if family is None or len(family) < 2:
      return
    family.remove(self)
    self.__editor_family__ = [self]
    self.document().setParent(family[0])

  def loadFile(self, path: str) -> None:
    """
    Reads a file of UTF-8 into the editor.

    Raises
    ------

    OSError
      The file cannot be read.
    UnicodeDecodeError
      The file is not UTF-8.
    """
    with open(path, 'rb') as file:
      data = file.read()
    text = data.decode('utf-8')
    self.__line_ending__ = '\r\n' if '\r\n' in text else '\n'
    self.setPath(path)
    self.setPlainText(text.replace('\r\n', '\n'))
    self.document().setModified(False)
    self.__disk_stamp__ = self.readStamp(self.__editor_path__)
    self.applySettings(self.getSettings())
    self._noteCursor()
    self._shareFile()

  def saveFile(self, path: Optional[str] = None) -> None:
    """
    Writes the text to its file, or to a path given, in one step, with
    the end of line it was read with.

    Raises
    ------

    MissingVariable
      The file has no path yet and none is given.
    OSError
      The file cannot be written.
    """
    target = os.path.abspath(path) if path else self.__editor_path__
    if target is None:
      raise MissingVariable(self, '__editor_path__', str)
    text = self.toPlainText()
    if self.__line_ending__ != '\n':
      text = text.replace('\n', self.__line_ending__)
    folder = os.path.dirname(target)
    mode = None
    if os.path.exists(target):
      mode = stat.S_IMODE(os.stat(target).st_mode)
    handle, temporary = tempfile.mkstemp(dir=folder, suffix='.part')
    with os.fdopen(handle, 'wb') as file:
      file.write(text.encode('utf-8'))
    if mode is not None:
      os.chmod(temporary, mode)
    os.replace(temporary, target)
    if target != self.__editor_path__:
      self.setPath(target)
    self.document().setModified(False)
    self.__disk_stamp__ = self.readStamp(target)
    self._shareFile()

  def reloadFile(self) -> None:
    """Reads the file again, as after it changed on the disk, as one
    step to undo, the cursor kept at its line and column."""
    with open(self.__editor_path__, 'rb') as file:
      text = file.read().decode('utf-8').replace('\r\n', '\n')
    self.__disk_stamp__ = self.readStamp(self.__editor_path__)
    self._shareFile()
    if text == self.toPlainText():
      self.document().setModified(False)
      return
    line, column = self.getCursorPlace()
    kept = [(marks, marks.getLines()) for marks in (
        self.__editor_breakpoints__, self.__editor_bookmarks__)]
    cursor = QTextCursor(self.document())
    cursor.beginEditBlock()
    cursor.select(QTextCursor.SelectionType.Document)
    cursor.insertText(text)
    cursor.endEditBlock()
    for marks, lines in kept:
      marks.setLines(lines)
    self.document().setModified(False)
    self.goTo(line, column - 1, center=False)

  def poll(self) -> bool:
    """Notes what changed since the last time: the cursor, or the text;
    tells whether the text changed."""
    cursor = self.textCursor()
    revision = self.document().revision()
    changed = revision != self.__known_revision__
    if changed:
      self.__known_revision__ = revision
      self._placeGutter()
    if changed or (cursor.position(), cursor.anchor()) != (
        self.__known_cursor__):
      self._noteCursor()
    return changed

  def goTo(self, line: int, column: int = 0, length: int = 0,
           center: bool = True) -> None:
    """Puts the cursor at a line, from 1, and a column, in characters,
    selecting a length after it, unfolding the line if folded."""
    document = self.document()
    block = document.findBlockByNumber(max(0, line - 1))
    if not block.isValid():
      block = document.lastBlock()
    text = block.text()
    column = max(0, min(column, len(text)))
    cursor = self.textCursor()
    cursor.setPosition(block.position() + TextUnits.toUnits(text, column))
    if length:
      end = min(len(text), column + length)
      cursor.setPosition(block.position() + TextUnits.toUnits(text, end),
                         QTextCursor.MoveMode.KeepAnchor)
    self.ensureShown(block)
    self.setTextCursor(cursor)
    if center:
      self.centerCursor()
    self._noteCursor()

  def selectLine(self, number: int) -> None:
    """Selects a line, from 0, with its end."""
    block = self.document().findBlockByNumber(number)
    cursor = self.textCursor()
    cursor.setPosition(block.position())
    following = block.next()
    end = following.position() if following.isValid() else (
        block.position() + block.length() - 1)
    cursor.setPosition(end, QTextCursor.MoveMode.KeepAnchor)
    self.setTextCursor(cursor)
    self._noteCursor()

  def ensureShown(self, block: QTextBlock) -> None:
    """Unfolds the folds a line is hidden in."""
    while not block.isVisible():
      header = block.previous()
      while header.isValid() and not header.isVisible():
        header = header.previous()
      if not header.isValid():
        return
      FoldRanges.unfold(self.document(), header)
    self.viewport().update()

  def toggleFold(self, block: QTextBlock) -> None:
    """Folds the lines under a line, or unfolds them."""
    document = self.document()
    if FoldRanges.isFolded(block):
      FoldRanges.unfold(document, block)
    elif FoldRanges.fold(document, block):
      cursor = self.textCursor()
      if not cursor.block().isVisible():
        cursor.setPosition(block.position() + block.length() - 1)
        self.setTextCursor(cursor)
    self._afterFold()

  def foldHere(self) -> None:
    """Folds the line of the cursor, or the line its line is under."""
    block = self.textCursor().block()
    if not (FoldRanges.isFoldable(block) and not FoldRanges.isFolded(
        block)):
      depth = FoldRanges.indentOf(block.text()) or 0
      while block.isValid():
        block = block.previous()
        if not block.isValid():
          return
        own = FoldRanges.indentOf(block.text())
        if own is not None and own < depth:
          break
    if FoldRanges.fold(self.document(), block):
      cursor = self.textCursor()
      cursor.setPosition(block.position() + block.length() - 1)
      self.setTextCursor(cursor)
    self._afterFold()

  def unfoldHere(self) -> None:
    """Unfolds the line of the cursor."""
    FoldRanges.unfold(self.document(), self.textCursor().block())
    self._afterFold()

  def foldEverything(self) -> None:
    """Folds every line that folds."""
    FoldRanges.foldAll(self.document())
    cursor = self.textCursor()
    block = cursor.block()
    while not block.isVisible():
      block = block.previous()
    cursor.setPosition(block.position())
    self.setTextCursor(cursor)
    self._afterFold()

  def unfoldEverything(self) -> None:
    """Unfolds every line."""
    FoldRanges.unfoldAll(self.document())
    self._afterFold()

  def _afterFold(self) -> None:
    """Draws again after folding."""
    self.viewport().update()
    self.getGutter().update()
    self.ensureCursorVisible()
    self._noteCursor()

  def renameName(self, old: str, new: str) -> int:
    """
    Gives every place of a name the new name, names in strings and
    comments left alone, as one step to undo; tells how many.

    Raises
    ------

    tokenize.TokenError
      The text does not end its brackets or strings.
    IndentationError
      The text is not indented as Python must be.
    """
    places = CodeAnalysis.findNameTokens(self.toPlainText(), old)
    document = self.document()
    cursor = QTextCursor(document)
    cursor.beginEditBlock()
    for line, column in reversed(places):
      block = document.findBlockByNumber(line - 1)
      text = block.text()
      start = block.position() + TextUnits.toUnits(text, column)
      cursor.setPosition(start)
      cursor.setPosition(start + TextUnits.toUnits(old, len(old)),
                         QTextCursor.MoveMode.KeepAnchor)
      cursor.insertText(new)
    cursor.endEditBlock()
    return len(places)

  def applyLineEdits(self, edits: List[Edit]) -> None:
    """Makes edits of whole lines, from the last line up, as one step to
    undo: each the first and last line, from 1, and the lines in their
    place, or None where they go."""
    document = self.document()
    cursor = QTextCursor(document)
    cursor.beginEditBlock()
    for first, last, lines in edits:
      start = document.findBlockByNumber(first - 1)
      end = document.findBlockByNumber(last - 1)
      if lines is None and end.next().isValid():
        cursor.setPosition(start.position())
        cursor.setPosition(end.next().position(),
                           QTextCursor.MoveMode.KeepAnchor)
        cursor.removeSelectedText()
        continue
      cursor.setPosition(start.position())
      cursor.setPosition(end.position() + end.length() - 1,
                         QTextCursor.MoveMode.KeepAnchor)
      cursor.insertText('' if lines is None else '\n'.join(lines))
    cursor.endEditBlock()

  def setTestRoot(self, root: Optional[str]) -> None:
    """Sets the root of the project the ids of the tests are given
    from."""
    self.__test_root__ = root
    self._placeGutter()
    self.getGutter().update()

  def setTestOutcomes(self, outcomes: Dict[str, str]) -> None:
    """Sets the last outcome of each test, by its id."""
    self.__test_outcomes__ = dict(outcomes)
    self._placeGutter()
    self.getGutter().update()

  def setRunTestAction(self, action: Callable[[str, bool], None]) -> None:
    """Sets the function asked to run a test by its id, with coverage
    or not."""
    self.__run_test_action__ = action

  def setCoverage(self, marks: Dict[int, str],
                  words: Optional[Callable[[int], str]] = None) -> None:
    """Sets the coverage of the lines, from 1, of the text as it is,
    and the function saying it of a line; none clears it."""
    self.__coverage_marks__ = dict(marks)
    self.__coverage_words__ = words
    self.__coverage_revision__ = self.document().revision()
    self.getGutter().update()

  def runTest(self, line: int, coverage: bool = False) -> bool:
    """Asks to run the test marked at a line, from 0; tells whether
    there is one."""
    marks = self.getTestMarks()
    if line not in marks or self.__run_test_action__ is None:
      return False
    self.__run_test_action__(marks[line][0], coverage)
    return True

  def findTestAround(self, line: int) -> Optional[int]:
    """Gives the line, from 0, of the test a line is in: the nearest
    marked at or above it, indented no deeper; None where none is."""
    marks = self.getTestMarks()
    document = self.document()
    for number in sorted((mark for mark in marks if mark <= line),
                         reverse=True):
      text = document.findBlockByNumber(number).text()
      indent = len(text) - len(text.lstrip())
      inside = True
      for between in range(number + 1, line + 1):
        row = document.findBlockByNumber(between).text()
        if row.strip() and len(row) - len(row.lstrip()) <= indent:
          inside = False
          break
      if inside:
        return number
    return None

  def showTestMenu(self, line: int, point: QPoint) -> None:
    """Shows what can be done with the test marked at a line, from 0:
    run it, run it measuring coverage, or set a breakpoint there."""
    marks = self.getTestMarks()
    if line not in marks:
      return
    _, title, outcome = marks[line]
    menu = QMenu(self)
    menu.addAction("Run '%s'" % title).triggered.connect(
        lambda *_: self.runTest(line))
    menu.addAction("Run '%s' With Coverage" % title).triggered.connect(
        lambda *_: self.runTest(line, True))
    menu.addSeparator()
    menu.addAction('Toggle Breakpoint').triggered.connect(
        lambda *_: self.toggleBreakpoint(line))
    if outcome:
      menu.setToolTip('Last run: %s' % outcome)
    self.__test_menu__ = menu
    menu.popup(point)

  def toggleBreakpoint(self, line: int) -> bool:
    """Sets a breakpoint at a line, from 0, or takes it away; tells
    whether it is set now."""
    now = self.__editor_breakpoints__.toggleLine(line)
    self.getGutter().update()
    self._shareFile()
    if self.__breakpoint_action__ is not None:
      self.__breakpoint_action__(self)
    return now

  def setBreakpointLines(self, lines: List[int],
                         settings: Optional[Settings] = None) -> None:
    """Sets the breakpoints at lines from 1, and no others, with the
    condition and the message to log of those that have them, by their
    lines from 1; see 'getBreakpointSettings'."""
    marks = self.__editor_breakpoints__
    marks.setLines(line - 1 for line in lines)
    for line, setting in (settings or {}).items():
      kept = self._cleanSetting(setting)
      if kept and marks.hasLine(int(line) - 1):
        marks.setData(int(line) - 1, kept)
    self.getGutter().update()
    self._shareFile()
    if self.__breakpoint_action__ is not None:
      self.__breakpoint_action__(self)

  @staticmethod
  def _cleanSetting(setting: Optional[Dict[str, str]]
                    ) -> Optional[Dict[str, str]]:
    """Gives the condition and the message to log of a breakpoint, only
    those not empty, or None where neither is."""
    kept = {key: str(value).strip() for key, value in (
        setting or {}).items() if key in ('condition', 'log') and str(
        value).strip()}
    return kept or None

  def getBreakpointSettings(self) -> Settings:
    """Gives the condition, 'condition', and the message to log,
    'log', of each breakpoint that has either, by its line from 1: a
    breakpoint with a condition stops only where it holds; one with a
    message writes it, its braces filled in as an f-string's, and does
    not stop."""
    return {line + 1: dict(data) for line, data in (
        self.__editor_breakpoints__.getDataByLine().items())}

  def editBreakpoint(self, line: int, condition: str, log: str) -> None:
    """Sets a breakpoint at a line, from 0, where none is, with a
    condition and a message to log, either '' for none."""
    marks = self.__editor_breakpoints__
    if not marks.hasLine(line) and not marks.addLine(line):
      return
    marks.setData(line, self._cleanSetting({'condition': condition,
                                            'log': log}))
    self.getGutter().update()
    self._shareFile()
    if self.__breakpoint_action__ is not None:
      self.__breakpoint_action__(self)

  def describeBreakpoint(self, line: int) -> str:
    """Says what the breakpoint at a line, from 0, does, for its tip;
    '' where none is."""
    marks = self.__editor_breakpoints__
    if not marks.hasLine(line):
      return ''
    setting = marks.getData(line) or {}
    words = ['Breakpoint']
    if setting.get('condition'):
      words.append('when %s' % setting['condition'])
    if setting.get('log'):
      words.append('logs %r and goes on' % setting['log'])
    return ', '.join(words) + '. Right-click edits it.'

  def setBreakpointEditAction(self, action: Callable[[Any, int], None]
                              ) -> None:
    """Sets what edits the breakpoint at a line, from 0, given the
    editor and the line, as a right click on the gutter asks."""
    self.__breakpoint_edit_action__ = action

  def askBreakpoint(self, line: int) -> None:
    """Asks for the condition and the message of the breakpoint at a
    line, from 0, by the function set for it."""
    if self.__breakpoint_edit_action__ is not None:
      self.__breakpoint_edit_action__(self, line)

  def toggleBookmark(self, line: int) -> bool:
    """Sets a bookmark at a line, from 0, or takes it away; tells whether
    it is set now."""
    now = self.__editor_bookmarks__.toggleLine(line)
    self.getGutter().update()
    self._shareFile()
    return now

  def showChange(self, line: int, point: QPoint) -> None:
    """Shows, in a tip at a point, the lines of the change at a line,
    from 0, as git's last commit has them."""
    changes = self.__editor_changes__
    hunk = None if changes is None else changes.findHunk(line)
    if hunk is None:
      return
    committed = changes.getCommittedLines(hunk)
    if committed:
      text = '<pre>%s</pre>' % html.escape('\n'.join(committed[:30]))
      if len(committed) > 30:
        text += '... and %d lines more' % (len(committed) - 30)
      title = 'Before the change:'
    else:
      text, title = '', 'Added since the last commit.'
    QToolTip.showText(point, '<b>%s</b>%s<i>Ctrl+Alt+Z puts it back.</i>' % (
        title, text), self)

  def revertChange(self) -> bool:
    """Puts the change at the cursor back as git's last commit has it,
    as one step to undo; tells whether there was one."""
    changes = self.__editor_changes__
    line = self.textCursor().blockNumber()
    hunk = None if changes is None else changes.findHunk(line)
    if hunk is None:
      return False
    lines = self.toPlainText().split('\n')
    first, last, replaced = changes.createRevert(hunk, lines)
    self.applyLineEdits([(first, last, replaced)])
    self.goTo(first, 0, center=False)
    return True

  def stepChange(self, step: int) -> bool:
    """Goes to the next change after the line of the cursor, or before
    it, round the end; tells whether there is one."""
    changes = self.__editor_changes__
    if changes is None or not len(changes):
      return False
    starts = sorted({hunk[3] for hunk in changes.getHunks()})
    line = self.textCursor().blockNumber()
    if step > 0:
      chosen = next((s for s in starts if s > line), starts[0])
    else:
      chosen = next((s for s in reversed(starts) if s < line), starts[-1])
    count = self.document().blockCount()
    self.goTo(min(chosen, count - 1) + 1)
    return True

  def replaceText(self, text: str) -> None:
    """Puts a text in the place of the editor's as one step to undo,
    changing only the lines that differ, so the marks of the others stay
    with them; the cursor stays at its line, and in a line that changed,
    after as many characters that are not spaces as it was."""
    old, new = self.toPlainText().split('\n'), text.split('\n')
    if old == new:
      return
    cursor = self.textCursor()
    line = cursor.blockNumber()
    before = TextUnits.fromUnits(old[line], cursor.positionInBlock())
    hunks = difflib.SequenceMatcher(None, old, new,
                                    autojunk=False).get_opcodes()
    target, column = line, before
    for kind, first, end, start, stop in hunks:
      if first <= line < end:
        if kind == 'equal':
          target = start + line - first
        else:
          target = self._findSameLine(old[line], new, start, stop,
                                      line - first)
          if target < len(new):
            column = self._findSameColumn(old[line], new[target], before)
        break
    document = self.document()
    editing = QTextCursor(document)
    editing.beginEditBlock()
    for kind, first, end, start, stop in reversed(hunks):
      if kind == 'equal':
        continue
      self._replaceLines(editing, first, end, new[start:stop])
    editing.endEditBlock()
    target = max(0, min(target, document.blockCount() - 1))
    self.goTo(target + 1, column, center=False)

  @staticmethod
  def _findSameLine(old: str, new: List[str], start: int, stop: int,
                    offset: int) -> int:
    """Gives the line, from 0, of the lines from one to before another of
    a new text, that is an old line but for its spaces, the nearest to
    where the old line was among them; else the line at that place."""
    wanted = ''.join(old.split())
    same = [index for index in range(start, stop)
            if wanted and ''.join(new[index].split()) == wanted]
    if same:
      return min(same, key=lambda index: abs(index - start - offset))
    return min(start + offset, max(start, stop - 1))

  @staticmethod
  def _findSameColumn(old: str, new: str, column: int) -> int:
    """Gives the column of a new line after as many characters that are
    not spaces as an old line has before a column."""
    wanted = len(''.join(old[:column].split()))
    if not wanted:
      return len(new) - len(new.lstrip())
    seen = 0
    for index, character in enumerate(new):
      if not character.isspace():
        seen += 1
        if seen == wanted:
          return index + 1
    return len(new)

  def _replaceLines(self, editing: QTextCursor, first: int, end: int,
                    lines: List[str]) -> None:
    """Puts lines in the place of the lines from one, from 0, to before
    another, of the document, with a cursor editing it."""
    document = self.document()
    count = document.blockCount()
    if first == end:
      if first < count:
        editing.setPosition(document.findBlockByNumber(first).position())
        editing.insertText('\n'.join(lines) + '\n')
      else:
        last = document.lastBlock()
        editing.setPosition(last.position() + last.length() - 1)
        editing.insertText('\n' + '\n'.join(lines))
      return
    start = document.findBlockByNumber(first)
    stop = document.findBlockByNumber(end - 1)
    if not lines:
      if stop.next().isValid():
        editing.setPosition(start.position())
        editing.setPosition(stop.next().position(),
                            QTextCursor.MoveMode.KeepAnchor)
      else:
        previous = start.previous()
        editing.setPosition(previous.position() + previous.length() - 1
                            if previous.isValid() else start.position())
        editing.setPosition(stop.position() + stop.length() - 1,
                            QTextCursor.MoveMode.KeepAnchor)
      editing.removeSelectedText()
      return
    editing.setPosition(start.position())
    editing.setPosition(stop.position() + stop.length() - 1,
                        QTextCursor.MoveMode.KeepAnchor)
    editing.insertText('\n'.join(lines))
