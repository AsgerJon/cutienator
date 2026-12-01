"""LineGutter is the strip at the left of an editor of CutiePy: the
breakpoints and bookmarks, the numbers of the lines, the marks of
problems and of changes, the arrows that fold."""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
from __future__ import annotations

from typing import TYPE_CHECKING

from cutienator.QtCore import QPointF, QRectF, QSize, Qt
from cutienator.QtGui import QBrush, QPainter, QPainterPath, QPen
from cutienator.QtWidgets import QToolTip, QWidget

from ..cute_kit import Theme
from ._code_style import CodeStyle
from ._fold_ranges import FoldRanges

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Dict, Optional

  from cutienator.QtGui import QMouseEvent, QPaintEvent, QWheelEvent

  from ._code_editor import CodeEditor


class LineGutter(QWidget):
  """
  The strip at the left of a 'CodeEditor', from the left: a mark of
  the color of the worst problem on a line; a red dot at each
  breakpoint, with a hole where it has a condition, a diamond where it
  logs a message, a yellow arrow at the line the debugger stopped at, and a
  ribbon at each bookmark; in a file of tests, a triangle at each test,
  green, red where it failed last, orange where it raised, gray where it
  was skipped, hollow before it ran; the number of each line shown, the
  line of the cursor brighter; a thin bar at each line the last run of
  the tests measured, green where it ran, red where it never did,
  orange where a branch of it was never taken; a bar at each line
  changed since git's last commit, green when added, blue when changed,
  and a gray wedge where lines were taken out; and an arrow at each line
  that folds, down when open and right when folded.

  A click left of the numbers sets a breakpoint, or takes it away, and
  a right click there asks for its condition and its message; on
  the triangle of a test, shows what can be done with it, see
  'CodeEditor.showTestMenu'; on a mark of a change, shows the lines as
  the commit has them; on an arrow, folds or unfolds; on a number,
  selects the line. Resting on a breakpoint, a triangle or a bar of the
  coverage says what it means. The editor
  draws it again when it scrolls or changes, from 'scrollContentsBy'
  and its own 'poll'; Qt would tell by the signal 'updateRequest'.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  MARKS = 20
  TESTS = 14
  COVER = 5
  CHANGE = 6
  FOLD = 14
  #  The color of the theme of each outcome of a test, and of each mark
  #  of coverage.
  OUTCOME_COLORS = {'passed': 'green', 'failed': 'red', 'error': 'orange',
                    'skipped': 'muted'}
  COVER_COLORS = {'covered': 'green', 'missed': 'red', 'partial': 'orange'}

  #  Fallback Variables

  #  Private Variables
  __gutter_editor__ = None

  #  Public Variables

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def getEditor(self) -> CodeEditor:
    """Gives the editor."""
    return self.__gutter_editor__

  def getWidthNeeded(self) -> int:
    """Gives how wide the strip must be for the numbers of the lines."""
    digits = max(3, len(str(self.getEditor().blockCount())))
    return int(self.MARKS + self._getTestsWidth() + digits * (
        CodeStyle.getAdvance()) + 6 + self.COVER + self.CHANGE + self.FOLD)

  def _getTestsWidth(self) -> int:
    """Gives how wide the column of the tests is: none in a file with no
    tests."""
    return self.TESTS if self.getEditor().hasTests() else 0

  def _findArea(self, across: float) -> str:
    """Gives the part of the strip at a distance from its left:
    'marks', 'tests', 'numbers', 'cover', 'change' or 'fold'."""
    if across < self.MARKS:
      return 'marks'
    if across < self.MARKS + self._getTestsWidth():
      return 'tests'
    if across >= self.width() - self.FOLD - 4:
      return 'fold'
    if across >= self.width() - self.FOLD - self.CHANGE - 4:
      return 'change'
    if across >= self.width() - self.FOLD - self.CHANGE - self.COVER - 4:
      return 'cover'
    return 'numbers'

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __init__(self, editor: CodeEditor) -> None:
    """The strip of an editor, a child of it."""
    super().__init__(editor)
    self.__gutter_editor__ = editor
    self.setCursor(Qt.CursorShape.ArrowCursor)
    self.setMouseTracking(True)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  DOMAIN SPECIFIC  # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def _drawArrow(self, painter: QPainter, top: float, height: float,
                 folded: bool) -> None:
    """Draws the arrow of a line that folds."""
    middle = self.width() - self.FOLD / 2 - 2
    down = top + height / 2
    path = QPainterPath()
    if folded:
      path.moveTo(QPointF(middle - 2.5, down - 4.5))
      path.lineTo(QPointF(middle + 3, down))
      path.lineTo(QPointF(middle - 2.5, down + 4.5))
    else:
      path.moveTo(QPointF(middle - 4.5, down - 2.5))
      path.lineTo(QPointF(middle + 4.5, down - 2.5))
      path.lineTo(QPointF(middle, down + 3))
    path.closeSubpath()
    painter.fillPath(path, QBrush(CodeStyle.getColor('fold')))

  def _drawMarks(self, painter: QPainter, top: float, height: float,
                 breakpoint: Optional[Dict[str, str]], bookmark: bool,
                 here: bool) -> None:
    """Draws the marks left of the number of a line: its breakpoint, a
    dot, with a hole where it has a condition, a diamond where it logs;
    its bookmark; and the arrow of the debugger stopped at it."""
    middle = top + height / 2
    if bookmark:
      path = QPainterPath()
      path.moveTo(QPointF(self.MARKS - 6, top + 2))
      path.lineTo(QPointF(self.MARKS - 1, top + 2))
      path.lineTo(QPointF(self.MARKS - 1, top + height - 2))
      path.lineTo(QPointF(self.MARKS - 3.5, top + height - 5))
      path.lineTo(QPointF(self.MARKS - 6, top + height - 2))
      path.closeSubpath()
      painter.fillPath(path, QBrush(CodeStyle.getColor('bookmark')))
    if breakpoint is not None:
      radius = min(5.0, height / 2 - 1)
      painter.setPen(Qt.PenStyle.NoPen)
      painter.setBrush(QBrush(CodeStyle.getColor('breakpoint')))
      if breakpoint.get('log'):
        path = QPainterPath()
        path.moveTo(QPointF(10, middle - radius - 1))
        path.lineTo(QPointF(11 + radius, middle))
        path.lineTo(QPointF(10, middle + radius + 1))
        path.lineTo(QPointF(9 - radius, middle))
        path.closeSubpath()
        painter.drawPath(path)
      else:
        painter.drawEllipse(QRectF(10 - radius, middle - radius,
                                   2 * radius, 2 * radius))
      if breakpoint.get('condition'):
        painter.setBrush(QBrush(CodeStyle.getColor('gutter')))
        inner = radius / 2.2
        painter.drawEllipse(QRectF(10 - inner, middle - inner, 2 * inner,
                                   2 * inner))
    if here:
      path = QPainterPath()
      path.moveTo(QPointF(4, middle - 3))
      path.lineTo(QPointF(10, middle - 3))
      path.lineTo(QPointF(10, middle - 6))
      path.lineTo(QPointF(16, middle))
      path.lineTo(QPointF(10, middle + 6))
      path.lineTo(QPointF(10, middle + 3))
      path.lineTo(QPointF(4, middle + 3))
      path.closeSubpath()
      painter.fillPath(path, QBrush(CodeStyle.getColor('execution mark')))

  def _drawTest(self, painter: QPainter, top: float, height: float,
                outcome: Optional[str]) -> None:
    """Draws the triangle of a test: filled in the color of its last
    outcome, hollow and green before it ran."""
    left, middle = self.MARKS + 2, top + height / 2
    size = min(5.0, height / 2 - 1)
    path = QPainterPath()
    path.moveTo(QPointF(left, middle - size))
    path.lineTo(QPointF(left + 1.6 * size, middle))
    path.lineTo(QPointF(left, middle + size))
    path.closeSubpath()
    color = Theme.getColor(self.OUTCOME_COLORS.get(outcome or '',
                                                   'green'))
    if outcome:
      painter.fillPath(path, QBrush(color))
    else:
      pen = QPen(color)
      pen.setWidthF(1.4)
      painter.setPen(pen)
      painter.setBrush(Qt.BrushStyle.NoBrush)
      painter.drawPath(path)

  def _drawCover(self, painter: QPainter, top: float, height: float,
                 mark: str) -> None:
    """Draws the bar of the coverage of a line."""
    left = self.width() - self.FOLD - self.CHANGE - self.COVER - 2
    painter.fillRect(QRectF(left, top, 3, height), Theme.getColor(
        self.COVER_COLORS[mark], 200))

  def _findLine(self, down: float) -> Optional[int]:
    """Gives the line, from 0, at a height of the strip, or None."""
    editor = self.getEditor()
    height = editor.getLineHeight()
    for _, top, number, _ in editor.findVisibleLines():
      if top <= down < top + height:
        return number
    return None

  def _drawChange(self, painter: QPainter, top: float, height: float,
                  kind: str) -> None:
    """Draws the mark of a change on a line: a bar for a line added or
    changed, a wedge at its top for lines taken out before it."""
    left = self.width() - self.FOLD - self.CHANGE - 2
    color = CodeStyle.getColor(kind)
    if kind != 'deleted':
      painter.fillRect(QRectF(left, top, 3, height), color)
      return
    path = QPainterPath()
    path.moveTo(QPointF(left, top - 4))
    path.lineTo(QPointF(left + 5, top))
    path.lineTo(QPointF(left, top + 4))
    path.closeSubpath()
    painter.fillPath(path, color)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  OPTIONAL METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  REQUIRED METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  PARENT METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def sizeHint(self) -> QSize:
    """As wide as the numbers need."""
    return QSize(self.getWidthNeeded(), 0)

  def paintEvent(self, event: QPaintEvent) -> None:
    """Draws the numbers, the marks and the arrows of the lines seen, and
    over them the numbers of the lines the editor keeps at its top; see
    'CodeEditor.findStickyLines'."""
    editor = self.getEditor()
    painter = QPainter(self)
    painter.setRenderHint(QPainter.RenderHint.Antialiasing)
    painter.fillRect(QRectF(0, 0, self.width(), self.height()),
                     CodeStyle.getColor('gutter'))
    painter.setFont(CodeStyle.getFont())
    current = editor.textCursor().blockNumber()
    marks = editor.getProblemMarks()
    breakpoints = set(editor.getBreakpoints().getLines())
    settings = {line - 1: setting for line, setting in (
        editor.getBreakpointSettings().items())}
    bookmarks = set(editor.getBookmarks().getLines())
    here = editor.getExecutionLine()
    changes = editor.getChangeMarks()
    tests = editor.getTestMarks()
    covers = editor.getCoverageMarks()
    height = editor.getLineHeight()
    left = self.MARKS + self._getTestsWidth()
    right = self.width() - self.FOLD - self.CHANGE - self.COVER - 6
    flags = Qt.AlignmentFlag.AlignRight | Qt.AlignmentFlag.AlignVCenter
    dim, bright = (CodeStyle.getColor('number area'),
                   CodeStyle.getColor('current number'))
    for block, top, number, text in editor.findVisibleLines():
      painter.setPen(bright if number == current else dim)
      painter.drawText(QRectF(left, top, right - left, height),
                       flags, str(number + 1))
      if number in tests:
        self._drawTest(painter, top, height, tests[number][2])
      if number in covers:
        self._drawCover(painter, top, height, covers[number])
      severity = marks.get(number + 1)
      if severity is not None:
        painter.fillRect(QRectF(1, top + 2, 3, height - 4),
                         CodeStyle.getColor(severity))
      if number in breakpoints or number in bookmarks or number == here:
        self._drawMarks(painter, top, height, settings.get(number, {}) if (
            number in breakpoints) else None, number in bookmarks,
                        number == here)
      if number in changes:
        self._drawChange(painter, top, height, changes[number])
      if text.strip() and FoldRanges.isFoldable(block):
        self._drawArrow(painter, top, height, FoldRanges.isFolded(block))
    sticky = editor.findStickyLines()
    for row, number in enumerate(sticky):
      top = row * height
      painter.fillRect(QRectF(0, top, self.width(), height),
                       CodeStyle.getColor('gutter'))
      painter.setPen(bright if number == current else dim)
      painter.drawText(QRectF(left, top, right - left, height),
                       flags, str(number + 1))
    if sticky:
      painter.setPen(CodeStyle.getColor('fold'))
      line = len(sticky) * height - 0.5
      painter.drawLine(QPointF(0, line), QPointF(self.width(), line))
    painter.end()

  def mousePressEvent(self, event: QMouseEvent) -> None:
    """Sets or takes away a breakpoint left of the numbers, a right
    click editing its condition and message instead; shows a
    change at its mark; folds or unfolds at an arrow; selects the line
    at a number."""
    editor = self.getEditor()
    point = event.position()
    height = editor.getLineHeight()
    area = self._findArea(point.x())
    for block, top, number, text in editor.findVisibleLines():
      if not top <= point.y() < top + height:
        continue
      if area == 'marks' and (
          event.button() is Qt.MouseButton.RightButton):
        editor.askBreakpoint(number)
      elif area == 'marks':
        editor.toggleBreakpoint(number)
      elif area == 'tests' and number in editor.getTestMarks():
        editor.showTestMenu(number, event.globalPosition().toPoint())
      elif area == 'fold' and FoldRanges.isFoldable(block):
        editor.toggleFold(block)
      elif area == 'change' and number in editor.getChangeMarks():
        editor.showChange(number, event.globalPosition().toPoint())
      else:
        editor.selectLine(number)
      return

  def mouseMoveEvent(self, event: QMouseEvent) -> None:
    """Says what the breakpoint, the triangle of a test or the bar of
    the coverage under the mouse means."""
    editor = self.getEditor()
    point = event.position()
    number = self._findLine(point.y())
    area = self._findArea(point.x())
    words = ''
    if number is not None and area == 'marks':
      words = editor.describeBreakpoint(number)
    elif number is not None and area == 'tests':
      mark = editor.getTestMarks().get(number)
      if mark is not None:
        words = "Run '%s'%s" % (mark[1], '; last run: %s' % mark[2]
                                if mark[2] else '')
    elif number is not None and area == 'cover':
      words = editor.describeCoverage(number)
    if words:
      QToolTip.showText(event.globalPosition().toPoint(), words, self)
    else:
      QToolTip.hideText()

  def wheelEvent(self, event: QWheelEvent) -> None:
    """Scrolls the editor."""
    self.getEditor().wheelEvent(event)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  PUBLIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
