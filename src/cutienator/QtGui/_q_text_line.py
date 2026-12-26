"""
QTextLine binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtGui/qtextlayout.h, Qt 6.12.0. Changes made here are lost, save
#  '__text_layout__', 'rect', 'x', 'y', 'width', 'ascent', 'descent',
#  'height', 'leading', 'leadingIncluded', 'naturalTextWidth',
#  'horizontalAdvance', 'naturalTextRect', 'cursorToX', 'xToCursor',
#  'position', 'textStart', 'textLength', 'glyphRuns', 'setLeadingIncluded',
#  'setLineWidth', 'setNumColumns', 'setPosition', 'draw', '__init__',
#  '_cuteOf', '_requireLine', written by hand on 2026-12-17, and
#  'setNumColumns', written by hand on 2026-12-18, and 'cursorToX', written
#  by hand on 2026-12-26 (the ledger's P349), and kept by hand; see
#  bin/dev_tooling/by_hand.txt.
from __future__ import annotations

import ctypes
from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.dispatch import overload
from worktoy.keenum import Kee

from ..cute import CuteMixin, CuteNum, MetaCute, WAIT
from ..occult import Rituals
from ..QtCore import QList
from . import QTextLayout

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Tuple

  from ..QtCore import QPointF, QRectF
  from . import QGlyphRun, QPainter, QTextLayout
else:
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  QPainter = WAIT['QPainter']
  QPointF = WAIT['QPointF']


class QTextLine(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's QTextLine: a plain Python object standing in front of
  one C++ QTextLine.

  C++ hands a QTextLine around as a copy, so every C++ QTextLine behind a
  cute one is Python's own: it is removed, by the ritual named in
  '__delete_ritual__', when the cute object goes.

  What exists
  -----------

  Every function of Qt's QTextLine that has a ritual and that Python can call
  so far, 25 names in all: 'isValid', 'rect', 'x', 'y', 'width', 'ascent',
  'descent', 'height', 'leading', 'setLeadingIncluded', 'leadingIncluded',
  'naturalTextWidth', 'horizontalAdvance', 'naturalTextRect', 'cursorToX',
  'xToCursor', 'setLineWidth', 'setNumColumns', 'setPosition', 'position',
  'textStart', 'textLength', 'lineNumber', 'draw', 'glyphRuns'. It can be
  made from Python, in 2 ways; see '__init__'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QTextLine::~QTextLine()': the destructor: Python removes its C++
    QTextLine by it, and has no other use for it.

  What has no ritual
  ------------------

  3 of the 34 functions Qt declares: 3 not a gap.

  What to expect
  --------------

  - The C++ QTextLine is created by 'QTextLine(...)' at once where it is
    handed a cute object, a list, a map or memory, which Qt reads as it is
    then, as C++ does; else at the first use.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken where Qt takes an object by its address, or text as C has
    it, and is passed on as nothing. Whether Qt can do with nothing there is
    as in C++; where it is known to end the program, as for an event, None is
    refused.
  - A function giving a QTextLine back gives a copy the ritual made for
    Python, in a new cute QTextLine.
  """

  #  The enums Qt writes inside QTextLine, each a class in here as in C++,
  #  and the names Qt has for the combinations of its flags enums.

  class CursorPosition(CuteNum):
    """
    The enum 'QTextLine::CursorPosition' of Qt, with the 2 names Qt gives in
    it.
    """

    CursorBetweenCharacters = Kee[int](0)
    CursorOnCharacter = Kee[int](1)

  class Edge(CuteNum):
    """The enum 'QTextLine::Edge' of Qt, with the 2 names Qt gives in it."""

    Leading = Kee[int](0)
    Trailing = Kee[int](1)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QTextLine'

  #  Qt's '~QTextLine()'. Naming it makes this a value class: Python owns
  #  every C++ QTextLine behind a cute one, and removes it by this ritual.
  __delete_ritual__ = 'ritual_ZN9QTextLineD1Ev'

  #  Fallback Variables

  #  Private Variables
  #  The cute layout the line is of, which the line holds; see '_cuteOf'.
  __text_layout__ = None

  #  Public Variables

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def isValid(self) -> bool:
    """
    Calls Qt's 'bool QTextLine::isValid() const'.

    Qt's own words: https://doc.qt.io/qt-6/qtextline.html#isValid
    """
    #  bool QTextLine::isValid() const
    return self.uglySide.call('ritual_ZNK9QTextLine7isValidEv')

  def rect(self) -> QRectF:
    """
    Calls Qt's 'QRectF QTextLine::rect() const'.

    Qt's own words: https://doc.qt.io/qt-6/qtextline.html#rect

    Returns
    -------

    QRectF
      A new cute QRectF around the copy Qt gave back. Python owns it.

    Raises
    ------

    RuntimeError
      There is no such line, or no longer; see '_requireLine'.
    """
    #  QRectF QTextLine::rect() const
    self._requireLine()
    address = self.uglySide.call('ritual_ZNK9QTextLine4rectEv')
    from ..QtCore import QRectF
    return QRectF._cuteOwning(address)

  def x(self) -> float:
    """
    Calls Qt's 'qreal QTextLine::x() const'.

    Qt's own words: https://doc.qt.io/qt-6/qtextline.html#x

    Raises
    ------

    RuntimeError
      There is no such line, or no longer; see '_requireLine'.
    """
    #  qreal QTextLine::x() const
    self._requireLine()
    return self.uglySide.call('ritual_ZNK9QTextLine1xEv')

  def y(self) -> float:
    """
    Calls Qt's 'qreal QTextLine::y() const'.

    Qt's own words: https://doc.qt.io/qt-6/qtextline.html#y

    Raises
    ------

    RuntimeError
      There is no such line, or no longer; see '_requireLine'.
    """
    #  qreal QTextLine::y() const
    self._requireLine()
    return self.uglySide.call('ritual_ZNK9QTextLine1yEv')

  def width(self) -> float:
    """
    Calls Qt's 'qreal QTextLine::width() const'.

    Qt's own words: https://doc.qt.io/qt-6/qtextline.html#width

    Raises
    ------

    RuntimeError
      There is no such line, or no longer; see '_requireLine'.
    """
    #  qreal QTextLine::width() const
    self._requireLine()
    return self.uglySide.call('ritual_ZNK9QTextLine5widthEv')

  def ascent(self) -> float:
    """
    Calls Qt's 'qreal QTextLine::ascent() const'.

    Qt's own words: https://doc.qt.io/qt-6/qtextline.html#ascent

    Raises
    ------

    RuntimeError
      There is no such line, or no longer; see '_requireLine'.
    """
    #  qreal QTextLine::ascent() const
    self._requireLine()
    return self.uglySide.call('ritual_ZNK9QTextLine6ascentEv')

  def descent(self) -> float:
    """
    Calls Qt's 'qreal QTextLine::descent() const'.

    Qt's own words: https://doc.qt.io/qt-6/qtextline.html#descent

    Raises
    ------

    RuntimeError
      There is no such line, or no longer; see '_requireLine'.
    """
    #  qreal QTextLine::descent() const
    self._requireLine()
    return self.uglySide.call('ritual_ZNK9QTextLine7descentEv')

  def height(self) -> float:
    """
    Calls Qt's 'qreal QTextLine::height() const'.

    Qt's own words: https://doc.qt.io/qt-6/qtextline.html#height

    Raises
    ------

    RuntimeError
      There is no such line, or no longer; see '_requireLine'.
    """
    #  qreal QTextLine::height() const
    self._requireLine()
    return self.uglySide.call('ritual_ZNK9QTextLine6heightEv')

  def leading(self) -> float:
    """
    Calls Qt's 'qreal QTextLine::leading() const'.

    Qt's own words: https://doc.qt.io/qt-6/qtextline.html#leading

    Raises
    ------

    RuntimeError
      There is no such line, or no longer; see '_requireLine'.
    """
    #  qreal QTextLine::leading() const
    self._requireLine()
    return self.uglySide.call('ritual_ZNK9QTextLine7leadingEv')

  def leadingIncluded(self) -> bool:
    """
    Calls Qt's 'bool QTextLine::leadingIncluded() const'.

    Qt's own words: https://doc.qt.io/qt-6/qtextline.html#leadingIncluded

    Raises
    ------

    RuntimeError
      There is no such line, or no longer; see '_requireLine'.
    """
    #  bool QTextLine::leadingIncluded() const
    self._requireLine()
    return self.uglySide.call('ritual_ZNK9QTextLine15leadingIncludedEv')

  def naturalTextWidth(self) -> float:
    """
    Calls Qt's 'qreal QTextLine::naturalTextWidth() const'.

    Qt's own words: https://doc.qt.io/qt-6/qtextline.html#naturalTextWidth

    Raises
    ------

    RuntimeError
      There is no such line, or no longer; see '_requireLine'.
    """
    #  qreal QTextLine::naturalTextWidth() const
    self._requireLine()
    return self.uglySide.call('ritual_ZNK9QTextLine16naturalTextWidthEv')

  def horizontalAdvance(self) -> float:
    """
    Calls Qt's 'qreal QTextLine::horizontalAdvance() const'.

    Qt's own words: https://doc.qt.io/qt-6/qtextline.html#horizontalAdvance

    Raises
    ------

    RuntimeError
      There is no such line, or no longer; see '_requireLine'.
    """
    #  qreal QTextLine::horizontalAdvance() const
    self._requireLine()
    return self.uglySide.call('ritual_ZNK9QTextLine17horizontalAdvanceEv')

  def naturalTextRect(self) -> QRectF:
    """
    Calls Qt's 'QRectF QTextLine::naturalTextRect() const'.

    Qt's own words: https://doc.qt.io/qt-6/qtextline.html#naturalTextRect

    Returns
    -------

    QRectF
      A new cute QRectF around the copy Qt gave back. Python owns it.

    Raises
    ------

    RuntimeError
      There is no such line, or no longer; see '_requireLine'.
    """
    #  QRectF QTextLine::naturalTextRect() const
    self._requireLine()
    address = self.uglySide.call('ritual_ZNK9QTextLine15naturalTextRectEv')
    from ..QtCore import QRectF
    return QRectF._cuteOwning(address)

  @overload()
  @overload(Edge)
  def cursorToX(self, edge: Edge = Edge.Leading) -> Tuple[float, int]:
    """
    Calls Qt's 'qreal QTextLine::cursorToX(int *cursorPos, Edge edge) const'.

    Qt's own words: https://doc.qt.io/qt-6/qtextline.html#cursorToX

    Parameters
    ----------

    edge : Edge
      Passed on as its number. May be left out, as in Qt: it is then
      Edge.Leading.

    Returns
    -------

    Tuple[float, int]
      What Qt gave back. Then what Qt left in 'cursorPos'.

    Raises
    ------

    RuntimeError
      There is no such line, or no longer; see '_requireLine'.
    """
    #  qreal QTextLine::cursorToX(int *cursorPos, Edge edge) const
    self._requireLine()
    cursorPos = ctypes.c_int()
    given = self.uglySide.call(
        'ritual_ZNK9QTextLine9cursorToXEPiNS_4EdgeE',
        ctypes.addressof(cursorPos), edge.value,
    )
    return given, cursorPos.value

  @overload(int)
  @overload(int, Edge)
  def cursorToX(self, cursorPos: int, edge: Edge = Edge.Leading) -> float:
    """
    Calls Qt's 'qreal QTextLine::cursorToX(int cursorPos, Edge edge) const'.

    Qt's own words: https://doc.qt.io/qt-6/qtextline.html#cursorToX

    Parameters
    ----------

    cursorPos : int
      Passed on as it is.

    edge : Edge
      Passed on as its number. May be left out, as in Qt: it is then
      Edge.Leading.

    Raises
    ------

    RuntimeError
      There is no such line, or no longer; see '_requireLine'.
    """
    #  qreal QTextLine::cursorToX(int cursorPos, Edge edge) const
    self._requireLine()
    return self.uglySide.call(
        'ritual_ZNK9QTextLine9cursorToXEiNS_4EdgeE', cursorPos, edge.value,
    )

  @overload(ctypes.c_int)
  @overload(ctypes.c_int, Edge)
  def cursorToX(
      self,
      cursorPos: ctypes.c_int,
      edge: Edge = Edge.Leading,
  ) -> float:
    """
    Calls Qt's 'qreal QTextLine::cursorToX(int *cursorPos, Edge edge) const',
    which reads the place and writes the one it took there: the nearest one a
    cursor can stand at. Written by hand on 2026-12-26 (the ledger's P349).

    at = ctypes.c_int(2)
    x = line.cursorToX(at)
    taken = at.value

    Qt's own words: https://doc.qt.io/qt-6/qtextline.html#cursorToX

    Parameters
    ----------

    cursorPos : ctypes.c_int
      Read and written, as '&at' in C++.

    edge : Edge
      Passed on as its number. May be left out, as in Qt: it is then
      Edge.Leading.

    Raises
    ------

    RuntimeError
      There is no such line, or no longer; see '_requireLine'.
    """
    #  qreal QTextLine::cursorToX(int *cursorPos, Edge edge) const
    self._requireLine()
    return self.uglySide.call(
        'ritual_ZNK9QTextLine9cursorToXEPiNS_4EdgeE',
        ctypes.addressof(cursorPos), edge.value,
    )

  @overload(float)
  @overload(float, CursorPosition)
  def xToCursor(
      self,
      x: float,
      cpos: CursorPosition = CursorPosition.CursorBetweenCharacters,
  ) -> int:
    """
    Calls Qt's 'int QTextLine::xToCursor(qreal x, CursorPosition a1) const'.

    Qt's own words: https://doc.qt.io/qt-6/qtextline.html#xToCursor

    Parameters
    ----------

    x : float
      Passed on as it is.

    cpos : CursorPosition
      Passed on as its number. May be left out, as in Qt: it is then
      CursorPosition.CursorBetweenCharacters.

    Raises
    ------

    RuntimeError
      There is no such line, or no longer; see '_requireLine'.
    """
    #  int QTextLine::xToCursor(qreal x, CursorPosition a1) const
    self._requireLine()
    return self.uglySide.call(
        'ritual_ZNK9QTextLine9xToCursorEdNS_14CursorPositionE',
        x, cpos.value,
    )

  def position(self) -> QPointF:
    """
    Calls Qt's 'QPointF QTextLine::position() const'.

    Qt's own words: https://doc.qt.io/qt-6/qtextline.html#position

    Returns
    -------

    QPointF
      A new cute QPointF around the copy Qt gave back. Python owns it.

    Raises
    ------

    RuntimeError
      There is no such line, or no longer; see '_requireLine'.
    """
    #  QPointF QTextLine::position() const
    self._requireLine()
    address = self.uglySide.call('ritual_ZNK9QTextLine8positionEv')
    from ..QtCore import QPointF
    return QPointF._cuteOwning(address)

  def textStart(self) -> int:
    """
    Calls Qt's 'int QTextLine::textStart() const'.

    Qt's own words: https://doc.qt.io/qt-6/qtextline.html#textStart

    Raises
    ------

    RuntimeError
      There is no such line, or no longer; see '_requireLine'.
    """
    #  int QTextLine::textStart() const
    self._requireLine()
    return self.uglySide.call('ritual_ZNK9QTextLine9textStartEv')

  def textLength(self) -> int:
    """
    Calls Qt's 'int QTextLine::textLength() const'.

    Qt's own words: https://doc.qt.io/qt-6/qtextline.html#textLength

    Raises
    ------

    RuntimeError
      There is no such line, or no longer; see '_requireLine'.
    """
    #  int QTextLine::textLength() const
    self._requireLine()
    return self.uglySide.call('ritual_ZNK9QTextLine10textLengthEv')

  def lineNumber(self) -> int:
    """
    Calls Qt's 'int QTextLine::lineNumber() const'.

    Qt's own words: https://doc.qt.io/qt-6/qtextline.html#lineNumber
    """
    #  int QTextLine::lineNumber() const
    return self.uglySide.call('ritual_ZNK9QTextLine10lineNumberEv')

  @overload(int, int, QTextLayout.GlyphRunRetrievalFlags)
  def glyphRuns(
      self,
      from_: int,
      length: int,
      flags: QTextLayout.GlyphRunRetrievalFlags,
  ) -> QList[QGlyphRun]:
    """
    Calls Qt's 'QList<QGlyphRun> QTextLine::glyphRuns(int from, int length,
    QTextLayout::GlyphRunRetrievalFlags flags) const'.

    Qt's own words: https://doc.qt.io/qt-6/qtextline.html#glyphRuns

    Parameters
    ----------

    from_ : int
      Passed on as it is.

    length : int
      Passed on as it is.

    flags : QTextLayout.GlyphRunRetrievalFlags
      Passed on as its number.

    Returns
    -------

    QList[QGlyphRun]
      A new cute list around the copy Qt gave back. Python owns it.

    Raises
    ------

    RuntimeError
      There is no such line, or no longer; see '_requireLine'.
    """
    #  QList<QGlyphRun> QTextLine::glyphRuns(int from, int length,
    #      QTextLayout::GlyphRunRetrievalFlags flags) const
    self._requireLine()
    address = self.uglySide.call(
        'ritual_ZNK9QTextLine9glyphRunsEii6QFlagsIN11QTextLayout21GlyphRunR'
        'etrievalFlagEE',
        from_, length, flags.value,
    )
    from . import QGlyphRun
    return QList[QGlyphRun]._cuteOwning(address)

  @overload()
  @overload(int)
  @overload(int, int)
  def glyphRuns(self, from_: int = -1, length: int = -1) -> QList[QGlyphRun]:
    """
    Calls Qt's 'QList<QGlyphRun> QTextLine::glyphRuns(int from, int length)
    const'.

    Qt's own words: https://doc.qt.io/qt-6/qtextline.html#glyphRuns

    Parameters
    ----------

    from_ : int
      Passed on as it is. May be left out, as in Qt: it is then -1.

    length : int
      Passed on as it is. May be left out, as in Qt: it is then -1.

    Returns
    -------

    QList[QGlyphRun]
      A new cute list around the copy Qt gave back. Python owns it.

    Raises
    ------

    RuntimeError
      There is no such line, or no longer; see '_requireLine'.
    """
    #  QList<QGlyphRun> QTextLine::glyphRuns(int from, int length) const
    self._requireLine()
    address = self.uglySide.call(
        'ritual_ZNK9QTextLine9glyphRunsEii', from_, length,
    )
    from . import QGlyphRun
    return QList[QGlyphRun]._cuteOwning(address)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload(bool)
  def setLeadingIncluded(self, included: bool) -> None:
    """
    Calls Qt's 'void QTextLine::setLeadingIncluded(bool included)'.

    Qt's own words: https://doc.qt.io/qt-6/qtextline.html#setLeadingIncluded

    Parameters
    ----------

    included : bool
      Passed on as it is.

    Raises
    ------

    RuntimeError
      There is no such line, or no longer; see '_requireLine'.
    """
    #  void QTextLine::setLeadingIncluded(bool included)
    self._requireLine()
    self.uglySide.call('ritual_ZN9QTextLine18setLeadingIncludedEb', included)

  @overload(float)
  def setLineWidth(self, width: float) -> None:
    """
    Calls Qt's 'void QTextLine::setLineWidth(qreal width)'.

    Qt's own words: https://doc.qt.io/qt-6/qtextline.html#setLineWidth

    Parameters
    ----------

    width : float
      Passed on as it is.

    Raises
    ------

    RuntimeError
      There is no such line, or no longer; see '_requireLine'.
    """
    #  void QTextLine::setLineWidth(qreal width)
    self._requireLine()
    self.uglySide.call('ritual_ZN9QTextLine12setLineWidthEd', width)

  @overload(int)
  def setNumColumns(self, columns: int) -> None:
    """
    Calls Qt's 'void QTextLine::setNumColumns(int columns)'.

    Qt's own words: https://doc.qt.io/qt-6/qtextline.html#setNumColumns

    Parameters
    ----------

    columns : int
      Passed on as it is.

    Raises
    ------

    RuntimeError
      There is no such line, or no longer; see '_requireLine'. Or its layout
      is not being laid out: Qt lays out a line between 'beginLayout' and
      'endLayout' of its QTextLayout, and reads what is gone after them.
    """
    #  void QTextLine::setNumColumns(int columns)
    self._requireLine()
    self.__text_layout__._requireLaying()
    self.uglySide.call('ritual_ZN9QTextLine13setNumColumnsEi', columns)

  @overload(int, float)
  def setNumColumns(self, columns: int, alignmentWidth: float) -> None:
    """
    Calls Qt's 'void QTextLine::setNumColumns(int columns, qreal
    alignmentWidth)'.

    Qt's own words: https://doc.qt.io/qt-6/qtextline.html#setNumColumns

    Parameters
    ----------

    columns : int
      Passed on as it is.

    alignmentWidth : float
      Passed on as it is.

    Raises
    ------

    RuntimeError
      There is no such line, or no longer; see '_requireLine'. Or its layout
      is not being laid out: Qt lays out a line between 'beginLayout' and
      'endLayout' of its QTextLayout, and reads what is gone after them.
    """
    #  void QTextLine::setNumColumns(int columns, qreal alignmentWidth)
    self._requireLine()
    self.__text_layout__._requireLaying()
    self.uglySide.call(
        'ritual_ZN9QTextLine13setNumColumnsEid', columns, alignmentWidth,
    )

  @overload(QPointF)
  def setPosition(self, pos: QPointF) -> None:
    """
    Calls Qt's 'void QTextLine::setPosition(const QPointF &pos)'.

    Qt's own words: https://doc.qt.io/qt-6/qtextline.html#setPosition

    Parameters
    ----------

    pos : QPointF
      Passed on as a value: Qt reads the C++ QPointF, which stays Python's
      own.

    Raises
    ------

    RuntimeError
      There is no such line, or no longer; see '_requireLine'.
    """
    #  void QTextLine::setPosition(const QPointF &pos)
    self._requireLine()
    self.uglySide.call(
        'ritual_ZN9QTextLine11setPositionERK7QPointF', self._valueOf(pos),
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @classmethod
  def _cuteOf(cls, address: int, layout: QTextLayout) -> QTextLine:
    """
    Gives the new cute object standing for a line of a layout. Written by
    hand on 2026-12-17.

    Parameters
    ----------

    address : int
      What the function of the layout gave back: a copy made for Python.

    layout : QTextLayout
      The layout asked, which the line holds: in C++ a line is a number and
      the address of its layout, and reads the layout whenever it is asked.

    Returns
    -------

    QTextLine
      The cute object. Python owns the copy.
    """
    cuteSide = cls._cuteOwning(address)
    cuteSide.__text_layout__ = layout
    return cuteSide

  def _requireLine(self) -> None:
    """
    Looks whether the line is there, before a function of Qt that reads it
    without a look and would end the program. Written by hand on 2026-12-17.

    Raises
    ------

    RuntimeError
      The object stands for no line, as 'isValid()' says: one made by
      'QTextLine()', what 'createLine()' gives after the last line, and what
      'lineAt' gives for a number there is none of. Or its layout has no such
      line any more, as after 'clearLayout' or another text. Or Qt has
      removed the layout, with its block of text.
    """
    layout = self.__text_layout__
    state = 1
    if layout is not None:
      state = self.__ugly_side__.call(
          'ritual_cute_text_line_state', layout._getUglySide().getAddress())
    if state == 1:
      raise RuntimeError("This QTextLine stands for no line: 'isValid()' is "
                         "False.")
    if state == 2:
      infoSpec = "The QTextLayout has no line %d: it has %d."
      raise RuntimeError(infoSpec % (self.lineNumber(), layout.lineCount()))

  def __copy__(self) -> QTextLine:
    """
    Gives a new QTextLine made by Qt's copy constructor: a C++ QTextLine of
    its own, which Python owns, holding what this one holds.
    """
    return QTextLine(self)

  def __deepcopy__(self, memo: dict) -> QTextLine:
    """As '__copy__': C++ copies a QTextLine whole."""
    return QTextLine(self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload()
  def __init__(self) -> None:
    """
    Notes what was given, for Qt's 'QTextLine::QTextLine()', which is called
    at the first use.

    Qt's own words: https://doc.qt.io/qt-6/qtextline.html#QTextLine
    """
    #  QTextLine::QTextLine()
    self._noteCreation(QTextLine, lambda: Rituals.callFrom(
        'QtGui', 'ritual_ZN9QTextLineC1Ev',
    ))

  @overload(THIS)
  def __init__(self, other: QTextLine) -> None:
    """
    Calls Qt's 'QTextLine::QTextLine(const QTextLine &other)' at once, as C++
    does: Qt reads what it is handed as it is now.

    Qt's own words: https://doc.qt.io/qt-6/qtextline.html#QTextLine

    Parameters
    ----------

    other : QTextLine
      Passed on as a value: Qt reads the C++ QTextLine, which stays Python's
      own.
    """
    self.__text_layout__ = other.__text_layout__
    #  QTextLine::QTextLine(const QTextLine &other)
    self._noteCreation(QTextLine, lambda: Rituals.callFrom(
        'QtGui', 'ritual_ZN9QTextLineC1ERKS_', self._valueOf(other),
    ))
    self._getUglySide()

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  DOMAIN SPECIFIC  # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  OPTIONAL METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  REQUIRED METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  PARENT METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  PUBLIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload(QPainter, QPointF)
  def draw(self, painter: QPainter, position: QPointF) -> None:
    """
    Calls Qt's 'void QTextLine::draw(QPainter *painter, const QPointF
    &position) const'.

    Qt's own words: https://doc.qt.io/qt-6/qtextline.html#draw

    Parameters
    ----------

    painter : QPainter
      Passed on as the address of its C++ object.

    position : QPointF
      Passed on as a value: Qt reads the C++ QPointF, which stays Python's
      own.

    Raises
    ------

    RuntimeError
      There is no such line, or no longer; see '_requireLine'.
    """
    #  void QTextLine::draw(QPainter *painter, const QPointF &position) const
    self._requireLine()
    self.uglySide.call(
        'ritual_ZNK9QTextLine4drawEP8QPainterRK7QPointF',
        self._addressOf(painter), self._valueOf(position),
    )
