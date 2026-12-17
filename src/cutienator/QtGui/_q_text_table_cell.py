"""
QTextTableCell binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtGui/qtexttable.h, Qt 6.12.0. Changes made here are lost, save '__doc__',
#  'begin', 'end', '__init__', written by hand on 2026-12-17, and 'isValid',
#  '__eq__', '__ne__', '_findPlace', '_sayGone', '__doc__', written by hand
#  on 2026-12-17, and kept by hand; see bin/dev_tooling/by_hand.txt.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.dispatch import overload

from ..cute import MetaCute, WAIT
from ..occult import Rituals
from . import QTextFrame
from ._text_part import TextPart

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Any

  from . import QTextCharFormat, QTextCursor
else:
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  QTextCharFormat = WAIT['QTextCharFormat']


class QTextTableCell(TextPart, metaclass=MetaCute):
  """
  The cute side of Qt's QTextTableCell: a plain Python object standing in
  front of one C++ QTextTableCell.

  C++ hands a QTextTableCell around as a copy, so every C++ QTextTableCell
  behind a cute one is Python's own: it is removed, by the ritual named in
  '__delete_ritual__', when the cute object goes.

  What exists
  -----------

  Every function of Qt's QTextTableCell that has a ritual and that Python can
  call so far, 16 names in all: 'setFormat', 'format', 'row', 'column',
  'rowSpan', 'columnSpan', 'isValid', 'firstCursorPosition',
  'lastCursorPosition', 'firstPosition', 'lastPosition', '__eq__', '__ne__',
  'begin', 'end', 'tableCellFormatIndex'. It can be made from Python, in 2
  ways; see '__init__'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QTextTableCell::~QTextTableCell()': the destructor: Python removes
    its C++ QTextTableCell by it, and has no other use for it.
  - Qt's 'QTextTableCell &QTextTableCell::operator=(const QTextTableCell
    &o)': assignment: Python binds a name and has no operator for it.

  What has no ritual
  ------------------

  1 of the 21 functions Qt declares: 1 not a gap.

  What to expect
  --------------

  - The C++ QTextTableCell is created by 'QTextTableCell(...)' at once where
    it is handed a cute object, a list, a map or memory, which Qt reads as it
    is then, as C++ does; else at the first use.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a QTextTableCell back gives a copy the ritual made for
    Python, in a new cute QTextTableCell.
  - It goes with its document, which it holds; see 'TextPart'. Where Qt
    removes the table or the document, each use raises 'RuntimeError', and
    nothing reaches C++. Written by hand on 2026-12-17.
  - Where its row or column is removed, 'isValid()' says False, and every
    other use but '==' and a copy raises 'RuntimeError'; so for a cell that
    is none, as 'table.cellAt(9, 9)' gives it of a smaller table, where Qt
    ends the program. A cell that only moved goes on.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QTextTableCell'

  #  Qt's '~QTextTableCell()'. Naming it makes this a value class: Python
  #  owns every C++ QTextTableCell behind a cute one, and removes it by this
  #  ritual.
  __delete_ritual__ = 'ritual_ZN14QTextTableCellD1Ev'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def format(self) -> QTextCharFormat:
    """
    Calls Qt's 'QTextCharFormat QTextTableCell::format() const'.

    Qt's own words: https://doc.qt.io/qt-6/qtexttablecell.html#format

    Returns
    -------

    QTextCharFormat
      A new cute QTextCharFormat around the copy Qt gave back. Python owns
      it.
    """
    #  QTextCharFormat QTextTableCell::format() const
    address = self.uglySide.call('ritual_ZNK14QTextTableCell6formatEv')
    from . import QTextCharFormat
    return QTextCharFormat._cuteOwning(address)

  def row(self) -> int:
    """
    Calls Qt's 'int QTextTableCell::row() const'.

    Qt's own words: https://doc.qt.io/qt-6/qtexttablecell.html#row
    """
    #  int QTextTableCell::row() const
    return self.uglySide.call('ritual_ZNK14QTextTableCell3rowEv')

  def column(self) -> int:
    """
    Calls Qt's 'int QTextTableCell::column() const'.

    Qt's own words: https://doc.qt.io/qt-6/qtexttablecell.html#column
    """
    #  int QTextTableCell::column() const
    return self.uglySide.call('ritual_ZNK14QTextTableCell6columnEv')

  def rowSpan(self) -> int:
    """
    Calls Qt's 'int QTextTableCell::rowSpan() const'.

    Qt's own words: https://doc.qt.io/qt-6/qtexttablecell.html#rowSpan
    """
    #  int QTextTableCell::rowSpan() const
    return self.uglySide.call('ritual_ZNK14QTextTableCell7rowSpanEv')

  def columnSpan(self) -> int:
    """
    Calls Qt's 'int QTextTableCell::columnSpan() const'.

    Qt's own words: https://doc.qt.io/qt-6/qtexttablecell.html#columnSpan
    """
    #  int QTextTableCell::columnSpan() const
    return self.uglySide.call('ritual_ZNK14QTextTableCell10columnSpanEv')

  def isValid(self) -> bool:
    """
    Calls Qt's 'bool QTextTableCell::isValid() const', once the cell was
    found in its table; False where its row or column was removed, which Qt
    alone does not notice.

    Qt's own words: https://doc.qt.io/qt-6/qtexttablecell.html#isValid
    """
    #  bool QTextTableCell::isValid() const
    return self._isThere() and self._getBareSide().call(
        'ritual_ZNK14QTextTableCell7isValidEv')

  def firstCursorPosition(self) -> QTextCursor:
    """
    Calls Qt's 'QTextCursor QTextTableCell::firstCursorPosition() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qtexttablecell.html#firstCursorPosition

    Returns
    -------

    QTextCursor
      A new cute QTextCursor around the copy Qt gave back. Python owns it.
    """
    #  QTextCursor QTextTableCell::firstCursorPosition() const
    address = self.uglySide.call(
        'ritual_ZNK14QTextTableCell19firstCursorPositionEv',
    )
    from . import QTextCursor
    return QTextCursor._cuteOwning(address)

  def lastCursorPosition(self) -> QTextCursor:
    """
    Calls Qt's 'QTextCursor QTextTableCell::lastCursorPosition() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qtexttablecell.html#lastCursorPosition

    Returns
    -------

    QTextCursor
      A new cute QTextCursor around the copy Qt gave back. Python owns it.
    """
    #  QTextCursor QTextTableCell::lastCursorPosition() const
    address = self.uglySide.call(
        'ritual_ZNK14QTextTableCell18lastCursorPositionEv',
    )
    from . import QTextCursor
    return QTextCursor._cuteOwning(address)

  def firstPosition(self) -> int:
    """
    Calls Qt's 'int QTextTableCell::firstPosition() const'.

    Qt's own words: https://doc.qt.io/qt-6/qtexttablecell.html#firstPosition
    """
    #  int QTextTableCell::firstPosition() const
    return self.uglySide.call('ritual_ZNK14QTextTableCell13firstPositionEv')

  def lastPosition(self) -> int:
    """
    Calls Qt's 'int QTextTableCell::lastPosition() const'.

    Qt's own words: https://doc.qt.io/qt-6/qtexttablecell.html#lastPosition
    """
    #  int QTextTableCell::lastPosition() const
    return self.uglySide.call('ritual_ZNK14QTextTableCell12lastPositionEv')

  def begin(self) -> QTextFrame.iterator:
    """
    Calls Qt's 'QTextFrame::iterator QTextTableCell::begin() const'.

    Qt's own words: https://doc.qt.io/qt-6/qtexttablecell.html#begin

    Returns
    -------

    QTextFrame.iterator
      A new cute QTextFrame::iterator around the copy Qt gave back. Python
      owns it.
    """
    #  QTextFrame::iterator QTextTableCell::begin() const
    address = self.uglySide.call('ritual_ZNK14QTextTableCell5beginEv')
    return QTextFrame.iterator._cuteIn(
        address, *self.__goes_with__, cell=self)

  def end(self) -> QTextFrame.iterator:
    """
    Calls Qt's 'QTextFrame::iterator QTextTableCell::end() const'.

    Qt's own words: https://doc.qt.io/qt-6/qtexttablecell.html#end

    Returns
    -------

    QTextFrame.iterator
      A new cute QTextFrame::iterator around the copy Qt gave back. Python
      owns it.
    """
    #  QTextFrame::iterator QTextTableCell::end() const
    address = self.uglySide.call('ritual_ZNK14QTextTableCell3endEv')
    return QTextFrame.iterator._cuteIn(
        address, *self.__goes_with__, cell=self)

  def tableCellFormatIndex(self) -> int:
    """
    Calls Qt's 'int QTextTableCell::tableCellFormatIndex() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qtexttablecell.html#tableCellFormatIndex
    """
    #  int QTextTableCell::tableCellFormatIndex() const
    return self.uglySide.call(
        'ritual_ZNK14QTextTableCell20tableCellFormatIndexEv',
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload(QTextCharFormat)
  def setFormat(self, format: QTextCharFormat) -> None:
    """
    Calls Qt's 'void QTextTableCell::setFormat(const QTextCharFormat
    &format)'.

    Qt's own words: https://doc.qt.io/qt-6/qtexttablecell.html#setFormat

    Parameters
    ----------

    format : QTextCharFormat
      Passed on as a value: Qt reads the C++ QTextCharFormat, which stays
      Python's own.
    """
    #  void QTextTableCell::setFormat(const QTextCharFormat &format)
    self.uglySide.call(
        'ritual_ZN14QTextTableCell9setFormatERK15QTextCharFormat',
        self._valueOf(format),
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def _findPlace(self, ugly: Any) -> bool:
    """
    Looks for the cell in its table, as 'TextPart._findPlace'. A cell that is
    none, as 'table.cellAt(9, 9)' gives it of a smaller table, is nowhere: Qt
    ends the program where it is asked anything but 'isValid()'. Written by
    hand on 2026-12-17.
    """
    if self.__goes_with__:
      table = self.__goes_with__[-1].__ugly_side__.getAddress()
      return self._notePlace(ugly.call(
          'ritual_cute_text_cell_find', table, self.__place_found__ or 0))
    return False

  def _sayGone(self) -> str:
    """Gives the words for a cell that is none, else those of 'TextPart'.
    Written by hand on 2026-12-17."""
    if self._getBareSide().call('ritual_ZNK14QTextTableCell7isValidEv'):
      return super()._sayGone()
    return ("This 'QTextTableCell' is none, as 'isValid()' says: the table "
            "has no cell where it was asked for one.")

  def __copy__(self) -> QTextTableCell:
    """
    Gives a new QTextTableCell made by Qt's copy constructor: a C++
    QTextTableCell of its own, which Python owns, holding what this one
    holds.
    """
    return QTextTableCell(self)

  def __deepcopy__(self, memo: dict) -> QTextTableCell:
    """As '__copy__': C++ copies a QTextTableCell whole."""
    return QTextTableCell(self)

  @overload(THIS)
  def __eq__(self, other: QTextTableCell) -> bool:
    """
    Calls Qt's 'bool QTextTableCell::operator==(const QTextTableCell &other)
    const'.

    Qt's own words: https://doc.qt.io/qt-6/qtexttablecell.html#operator==

    Parameters
    ----------

    other : QTextTableCell
      Passed on as a value: Qt reads the C++ QTextTableCell, which stays
      Python's own.
    """
    #  bool QTextTableCell::operator==(const QTextTableCell &other) const
    return self._compareBare('ritual_ZNK14QTextTableCelleqERKS_', other)

  @overload.fallback
  def __eq__(self, *args: object) -> object:
    """
    Tells Python that no function of this name takes what it was
    handed, with Python's own word for it. Python then asks the
    other side of the operator.
    """
    return NotImplemented

  @overload(THIS)
  def __ne__(self, other: QTextTableCell) -> bool:
    """
    Calls Qt's 'bool QTextTableCell::operator!=(const QTextTableCell &other)
    const'.

    Qt's own words: https://doc.qt.io/qt-6/qtexttablecell.html#operator!=

    Parameters
    ----------

    other : QTextTableCell
      Passed on as a value: Qt reads the C++ QTextTableCell, which stays
      Python's own.
    """
    #  bool QTextTableCell::operator!=(const QTextTableCell &other) const
    return self._compareBare('ritual_ZNK14QTextTableCellneERKS_', other)

  @overload.fallback
  def __ne__(self, *args: object) -> object:
    """
    Tells Python that no function of this name takes what it was
    handed, with Python's own word for it. Python then asks the
    other side of the operator.
    """
    return NotImplemented

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload()
  def __init__(self) -> None:
    """
    Notes what was given, for Qt's 'QTextTableCell::QTextTableCell()', which
    is called at the first use.

    Qt's own words: https://doc.qt.io/qt-6/qtexttablecell.html#QTextTableCell
    """
    #  QTextTableCell::QTextTableCell()
    self._noteCreation(QTextTableCell, lambda: Rituals.callFrom(
        'QtGui', 'ritual_ZN14QTextTableCellC1Ev',
    ))

  @overload(THIS)
  def __init__(self, o: QTextTableCell) -> None:
    """
    Calls Qt's 'QTextTableCell::QTextTableCell(const QTextTableCell &o)' at
    once, as C++ does: Qt reads what it is handed as it is now.

    Qt's own words: https://doc.qt.io/qt-6/qtexttablecell.html#QTextTableCell

    Parameters
    ----------

    o : QTextTableCell
      Passed on as a value: Qt reads the C++ QTextTableCell, which stays
      Python's own.
    """
    self._copyPlace(o)
    #  QTextTableCell::QTextTableCell(const QTextTableCell &o)
    self._noteCreation(QTextTableCell, lambda: Rituals.callFrom(
        'QtGui', 'ritual_ZN14QTextTableCellC1ERKS_',
        o._getBareSide().getAddress(),
    ))
    self._getBareSide()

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
