"""
QTextCursor binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtGui/qtextcursor.h, Qt 6.12.0. Changes made here are lost, save
#  'insertTable', written by hand on 2026-12-18, and 'movePosition', written
#  by hand on 2026-12-18, and '__init__', written by hand on 2026-12-19, and
#  'document', written by hand on 2026-12-22, and '__init__', 'insertImage',
#  written by hand on 2026-12-23, and kept by hand; see
#  bin/dev_tooling/by_hand.txt.
from __future__ import annotations

import ctypes
from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.dispatch import overload
from worktoy.keenum import Kee

from ..cute import CuteMixin, CuteNum, MetaCute, WAIT
from ..occult import Rituals
from . import QTextDocument, QTextFrameFormat, QTextListFormat

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Optional, Tuple

  from . import QImage, QTextBlock, QTextBlockFormat, QTextCharFormat
  from . import QTextDocumentFragment, QTextFrame, QTextImageFormat
  from . import QTextList, QTextTable, QTextTableFormat
else:
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  QImage = WAIT['QImage']
  QTextBlock = WAIT['QTextBlock']
  QTextBlockFormat = WAIT['QTextBlockFormat']
  QTextCharFormat = WAIT['QTextCharFormat']
  QTextDocumentFragment = WAIT['QTextDocumentFragment']
  QTextFrame = WAIT['QTextFrame']
  QTextImageFormat = WAIT['QTextImageFormat']
  QTextTableFormat = WAIT['QTextTableFormat']


class QTextCursor(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's QTextCursor: a plain Python object standing in front
  of one C++ QTextCursor.

  C++ hands a QTextCursor around as a copy, so every C++ QTextCursor behind a
  cute one is Python's own: it is removed, by the ritual named in
  '__delete_ritual__', when the cute object goes.

  What exists
  -----------

  Every function of Qt's QTextCursor that has a ritual and that Python can
  call so far, 65 names in all: 'swap', 'isNull', 'setPosition', 'position',
  'positionInBlock', 'anchor', 'insertText', 'movePosition',
  'visualNavigation', 'setVisualNavigation', 'setVerticalMovementX',
  'verticalMovementX', 'setKeepPositionOnInsert', 'keepPositionOnInsert',
  'deleteChar', 'deletePreviousChar', 'select', 'hasSelection',
  'hasComplexSelection', 'removeSelectedText', 'clearSelection',
  'selectionStart', 'selectionEnd', 'selectedText', 'selection',
  'selectedTableCells', 'block', 'charFormat', 'setCharFormat',
  'mergeCharFormat', 'blockFormat', 'setBlockFormat', 'mergeBlockFormat',
  'blockCharFormat', 'setBlockCharFormat', 'mergeBlockCharFormat',
  'atBlockStart', 'atBlockEnd', 'atStart', 'atEnd', 'insertBlock',
  'insertList', 'createList', 'currentList', 'insertTable', 'currentTable',
  'insertFrame', 'currentFrame', 'insertFragment', 'insertHtml',
  'insertMarkdown', 'insertImage', 'beginEditBlock', 'joinPreviousEditBlock',
  'endEditBlock', '__ne__', '__lt__', '__le__', '__eq__', '__ge__', '__gt__',
  'isCopyOf', 'blockNumber', 'columnNumber', 'document'. It can be made from
  Python, in 5 ways; see '__init__'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QTextCursor &QTextCursor::operator=(QTextCursor &&other)':
    assignment: Python binds a name and has no operator for it.
  - Qt's 'QTextCursor &QTextCursor::operator=(const QTextCursor &other)':
    assignment: Python binds a name and has no operator for it.
  - Qt's 'QTextCursor::~QTextCursor()': the destructor: Python removes its
    C++ QTextCursor by it, and has no other use for it.

  What has no ritual
  ------------------

  2 of the 84 functions Qt declares: 2 not a gap.

  What to expect
  --------------

  - The C++ QTextCursor is created by 'QTextCursor(...)' at once where it is
    handed a cute object, a list, a map or memory, which Qt reads as it is
    then, as C++ does; else at the first use.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken where Qt takes an object by its address, or text as C has
    it, and is passed on as nothing. Whether Qt can do with nothing there is
    as in C++; where it is known to end the program, as for an event, None is
    refused.
  - A function giving a QTextCursor back gives a copy the ritual made for
    Python, in a new cute QTextCursor.
  """

  #  The enums Qt writes inside QTextCursor, each a class in here as in C++,
  #  and the names Qt has for the combinations of its flags enums.

  class MoveMode(CuteNum):
    """
    The enum 'QTextCursor::MoveMode' of Qt, with the 2 names Qt gives in it.
    """

    MoveAnchor = Kee[int](0)
    KeepAnchor = Kee[int](1)

  class MoveOperation(CuteNum):
    """
    The enum 'QTextCursor::MoveOperation' of Qt, with the 25 names Qt gives
    in it.
    """

    NoMove = Kee[int](0)
    Start = Kee[int](1)
    Up = Kee[int](2)
    StartOfLine = Kee[int](3)
    StartOfBlock = Kee[int](4)
    StartOfWord = Kee[int](5)
    PreviousBlock = Kee[int](6)
    PreviousCharacter = Kee[int](7)
    PreviousWord = Kee[int](8)
    Left = Kee[int](9)
    WordLeft = Kee[int](10)
    End = Kee[int](11)
    Down = Kee[int](12)
    EndOfLine = Kee[int](13)
    EndOfWord = Kee[int](14)
    EndOfBlock = Kee[int](15)
    NextBlock = Kee[int](16)
    NextCharacter = Kee[int](17)
    NextWord = Kee[int](18)
    Right = Kee[int](19)
    WordRight = Kee[int](20)
    NextCell = Kee[int](21)
    PreviousCell = Kee[int](22)
    NextRow = Kee[int](23)
    PreviousRow = Kee[int](24)

  class SelectionType(CuteNum):
    """
    The enum 'QTextCursor::SelectionType' of Qt, with the 4 names Qt gives in
    it.
    """

    WordUnderCursor = Kee[int](0)
    LineUnderCursor = Kee[int](1)
    BlockUnderCursor = Kee[int](2)
    Document = Kee[int](3)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QTextCursor'

  #  Qt's '~QTextCursor()'. Naming it makes this a value class: Python owns
  #  every C++ QTextCursor behind a cute one, and removes it by this ritual.
  __delete_ritual__ = 'ritual_ZN11QTextCursorD1Ev'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def isNull(self) -> bool:
    """
    Calls Qt's 'bool QTextCursor::isNull() const'.

    Qt's own words: https://doc.qt.io/qt-6/qtextcursor.html#isNull
    """
    #  bool QTextCursor::isNull() const
    return self.uglySide.call('ritual_ZNK11QTextCursor6isNullEv')

  def position(self) -> int:
    """
    Calls Qt's 'int QTextCursor::position() const'.

    Qt's own words: https://doc.qt.io/qt-6/qtextcursor.html#position
    """
    #  int QTextCursor::position() const
    return self.uglySide.call('ritual_ZNK11QTextCursor8positionEv')

  def positionInBlock(self) -> int:
    """
    Calls Qt's 'int QTextCursor::positionInBlock() const'.

    Qt's own words: https://doc.qt.io/qt-6/qtextcursor.html#positionInBlock
    """
    #  int QTextCursor::positionInBlock() const
    return self.uglySide.call('ritual_ZNK11QTextCursor15positionInBlockEv')

  def anchor(self) -> int:
    """
    Calls Qt's 'int QTextCursor::anchor() const'.

    Qt's own words: https://doc.qt.io/qt-6/qtextcursor.html#anchor
    """
    #  int QTextCursor::anchor() const
    return self.uglySide.call('ritual_ZNK11QTextCursor6anchorEv')

  def visualNavigation(self) -> bool:
    """
    Calls Qt's 'bool QTextCursor::visualNavigation() const'.

    Qt's own words: https://doc.qt.io/qt-6/qtextcursor.html#visualNavigation
    """
    #  bool QTextCursor::visualNavigation() const
    return self.uglySide.call('ritual_ZNK11QTextCursor16visualNavigationEv')

  def verticalMovementX(self) -> int:
    """
    Calls Qt's 'int QTextCursor::verticalMovementX() const'.

    Qt's own words: https://doc.qt.io/qt-6/qtextcursor.html#verticalMovementX
    """
    #  int QTextCursor::verticalMovementX() const
    return self.uglySide.call('ritual_ZNK11QTextCursor17verticalMovementXEv')

  def keepPositionOnInsert(self) -> bool:
    """
    Calls Qt's 'bool QTextCursor::keepPositionOnInsert() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qtextcursor.html#keepPositionOnInsert
    """
    #  bool QTextCursor::keepPositionOnInsert() const
    return self.uglySide.call(
        'ritual_ZNK11QTextCursor20keepPositionOnInsertEv',
    )

  def hasSelection(self) -> bool:
    """
    Calls Qt's 'bool QTextCursor::hasSelection() const'.

    Qt's own words: https://doc.qt.io/qt-6/qtextcursor.html#hasSelection
    """
    #  bool QTextCursor::hasSelection() const
    return self.uglySide.call('ritual_ZNK11QTextCursor12hasSelectionEv')

  def hasComplexSelection(self) -> bool:
    """
    Calls Qt's 'bool QTextCursor::hasComplexSelection() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qtextcursor.html#hasComplexSelection
    """
    #  bool QTextCursor::hasComplexSelection() const
    return self.uglySide.call(
        'ritual_ZNK11QTextCursor19hasComplexSelectionEv',
    )

  def selectionStart(self) -> int:
    """
    Calls Qt's 'int QTextCursor::selectionStart() const'.

    Qt's own words: https://doc.qt.io/qt-6/qtextcursor.html#selectionStart
    """
    #  int QTextCursor::selectionStart() const
    return self.uglySide.call('ritual_ZNK11QTextCursor14selectionStartEv')

  def selectionEnd(self) -> int:
    """
    Calls Qt's 'int QTextCursor::selectionEnd() const'.

    Qt's own words: https://doc.qt.io/qt-6/qtextcursor.html#selectionEnd
    """
    #  int QTextCursor::selectionEnd() const
    return self.uglySide.call('ritual_ZNK11QTextCursor12selectionEndEv')

  def selectedText(self) -> str:
    """
    Calls Qt's 'QString QTextCursor::selectedText() const'.

    Qt's own words: https://doc.qt.io/qt-6/qtextcursor.html#selectedText

    Returns
    -------

    str
      The text Qt gave back.
    """
    #  QString QTextCursor::selectedText() const
    return self.uglySide.call('ritual_ZNK11QTextCursor12selectedTextEv')

  def selection(self) -> QTextDocumentFragment:
    """
    Calls Qt's 'QTextDocumentFragment QTextCursor::selection() const'.

    Qt's own words: https://doc.qt.io/qt-6/qtextcursor.html#selection

    Returns
    -------

    QTextDocumentFragment
      A new cute QTextDocumentFragment around the copy Qt gave back. Python
      owns it.
    """
    #  QTextDocumentFragment QTextCursor::selection() const
    address = self.uglySide.call('ritual_ZNK11QTextCursor9selectionEv')
    from . import QTextDocumentFragment
    return QTextDocumentFragment._cuteOwning(address)

  def block(self) -> QTextBlock:
    """
    Calls Qt's 'QTextBlock QTextCursor::block() const'.

    Qt's own words: https://doc.qt.io/qt-6/qtextcursor.html#block

    Returns
    -------

    QTextBlock
      A new cute QTextBlock around the copy Qt gave back. Python owns it.
    """
    #  QTextBlock QTextCursor::block() const
    address = self.uglySide.call('ritual_ZNK11QTextCursor5blockEv')
    from . import QTextBlock
    return QTextBlock._cuteOwning(address)

  def charFormat(self) -> QTextCharFormat:
    """
    Calls Qt's 'QTextCharFormat QTextCursor::charFormat() const'.

    Qt's own words: https://doc.qt.io/qt-6/qtextcursor.html#charFormat

    Returns
    -------

    QTextCharFormat
      A new cute QTextCharFormat around the copy Qt gave back. Python owns
      it.
    """
    #  QTextCharFormat QTextCursor::charFormat() const
    address = self.uglySide.call('ritual_ZNK11QTextCursor10charFormatEv')
    from . import QTextCharFormat
    return QTextCharFormat._cuteOwning(address)

  def blockFormat(self) -> QTextBlockFormat:
    """
    Calls Qt's 'QTextBlockFormat QTextCursor::blockFormat() const'.

    Qt's own words: https://doc.qt.io/qt-6/qtextcursor.html#blockFormat

    Returns
    -------

    QTextBlockFormat
      A new cute QTextBlockFormat around the copy Qt gave back. Python owns
      it.
    """
    #  QTextBlockFormat QTextCursor::blockFormat() const
    address = self.uglySide.call('ritual_ZNK11QTextCursor11blockFormatEv')
    from . import QTextBlockFormat
    return QTextBlockFormat._cuteOwning(address)

  def blockCharFormat(self) -> QTextCharFormat:
    """
    Calls Qt's 'QTextCharFormat QTextCursor::blockCharFormat() const'.

    Qt's own words: https://doc.qt.io/qt-6/qtextcursor.html#blockCharFormat

    Returns
    -------

    QTextCharFormat
      A new cute QTextCharFormat around the copy Qt gave back. Python owns
      it.
    """
    #  QTextCharFormat QTextCursor::blockCharFormat() const
    address = self.uglySide.call(
        'ritual_ZNK11QTextCursor15blockCharFormatEv',
    )
    from . import QTextCharFormat
    return QTextCharFormat._cuteOwning(address)

  def atBlockStart(self) -> bool:
    """
    Calls Qt's 'bool QTextCursor::atBlockStart() const'.

    Qt's own words: https://doc.qt.io/qt-6/qtextcursor.html#atBlockStart
    """
    #  bool QTextCursor::atBlockStart() const
    return self.uglySide.call('ritual_ZNK11QTextCursor12atBlockStartEv')

  def atBlockEnd(self) -> bool:
    """
    Calls Qt's 'bool QTextCursor::atBlockEnd() const'.

    Qt's own words: https://doc.qt.io/qt-6/qtextcursor.html#atBlockEnd
    """
    #  bool QTextCursor::atBlockEnd() const
    return self.uglySide.call('ritual_ZNK11QTextCursor10atBlockEndEv')

  def atStart(self) -> bool:
    """
    Calls Qt's 'bool QTextCursor::atStart() const'.

    Qt's own words: https://doc.qt.io/qt-6/qtextcursor.html#atStart
    """
    #  bool QTextCursor::atStart() const
    return self.uglySide.call('ritual_ZNK11QTextCursor7atStartEv')

  def atEnd(self) -> bool:
    """
    Calls Qt's 'bool QTextCursor::atEnd() const'.

    Qt's own words: https://doc.qt.io/qt-6/qtextcursor.html#atEnd
    """
    #  bool QTextCursor::atEnd() const
    return self.uglySide.call('ritual_ZNK11QTextCursor5atEndEv')

  def currentList(self) -> Optional[QTextList]:
    """
    Calls Qt's 'QTextList *QTextCursor::currentList() const'.

    Qt's own words: https://doc.qt.io/qt-6/qtextcursor.html#currentList

    Returns
    -------

    Optional[QTextList]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QTextList *QTextCursor::currentList() const
    address = self.uglySide.call('ritual_ZNK11QTextCursor11currentListEv')
    from . import QTextList
    return QTextList._cuteAt(address)

  def currentTable(self) -> Optional[QTextTable]:
    """
    Calls Qt's 'QTextTable *QTextCursor::currentTable() const'.

    Qt's own words: https://doc.qt.io/qt-6/qtextcursor.html#currentTable

    Returns
    -------

    Optional[QTextTable]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QTextTable *QTextCursor::currentTable() const
    address = self.uglySide.call('ritual_ZNK11QTextCursor12currentTableEv')
    from . import QTextTable
    return QTextTable._cuteAt(address)

  def currentFrame(self) -> Optional[QTextFrame]:
    """
    Calls Qt's 'QTextFrame *QTextCursor::currentFrame() const'.

    Qt's own words: https://doc.qt.io/qt-6/qtextcursor.html#currentFrame

    Returns
    -------

    Optional[QTextFrame]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QTextFrame *QTextCursor::currentFrame() const
    address = self.uglySide.call('ritual_ZNK11QTextCursor12currentFrameEv')
    from . import QTextFrame
    return QTextFrame._cuteAt(address)

  @overload(THIS)
  def isCopyOf(self, other: QTextCursor) -> bool:
    """
    Calls Qt's 'bool QTextCursor::isCopyOf(const QTextCursor &other) const'.

    Qt's own words: https://doc.qt.io/qt-6/qtextcursor.html#isCopyOf

    Parameters
    ----------

    other : QTextCursor
      Passed on as a value: Qt reads the C++ QTextCursor, which stays
      Python's own.
    """
    #  bool QTextCursor::isCopyOf(const QTextCursor &other) const
    return self.uglySide.call(
        'ritual_ZNK11QTextCursor8isCopyOfERKS_', self._valueOf(other),
    )

  def blockNumber(self) -> int:
    """
    Calls Qt's 'int QTextCursor::blockNumber() const'.

    Qt's own words: https://doc.qt.io/qt-6/qtextcursor.html#blockNumber
    """
    #  int QTextCursor::blockNumber() const
    return self.uglySide.call('ritual_ZNK11QTextCursor11blockNumberEv')

  def columnNumber(self) -> int:
    """
    Calls Qt's 'int QTextCursor::columnNumber() const'.

    Qt's own words: https://doc.qt.io/qt-6/qtextcursor.html#columnNumber
    """
    #  int QTextCursor::columnNumber() const
    return self.uglySide.call('ritual_ZNK11QTextCursor12columnNumberEv')

  def document(self) -> Optional[QTextDocument]:
    """
    Calls Qt's 'QTextDocument *QTextCursor::document() const'.

    Qt's own words: https://doc.qt.io/qt-6/qtextcursor.html#document

    Returns
    -------

    Optional[QTextDocument]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    if QTextCursor.isNull(self):
      return None
    #  QTextDocument *QTextCursor::document() const
    address = self.uglySide.call('ritual_ZNK11QTextCursor8documentEv')
    return QTextDocument._cuteAt(address)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload(int)
  @overload(int, MoveMode)
  def setPosition(
      self,
      pos: int,
      mode: MoveMode = MoveMode.MoveAnchor,
  ) -> None:
    """
    Calls Qt's 'void QTextCursor::setPosition(int pos, MoveMode mode)'.

    Qt's own words: https://doc.qt.io/qt-6/qtextcursor.html#setPosition

    Parameters
    ----------

    pos : int
      Passed on as it is.

    mode : MoveMode
      Passed on as its number. May be left out, as in Qt: it is then
      MoveMode.MoveAnchor.
    """
    #  void QTextCursor::setPosition(int pos, MoveMode mode)
    self.uglySide.call(
        'ritual_ZN11QTextCursor11setPositionEiNS_8MoveModeE',
        pos, mode.value,
    )

  @overload(bool)
  def setVisualNavigation(self, b: bool) -> None:
    """
    Calls Qt's 'void QTextCursor::setVisualNavigation(bool b)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qtextcursor.html#setVisualNavigation

    Parameters
    ----------

    b : bool
      Passed on as it is.
    """
    #  void QTextCursor::setVisualNavigation(bool b)
    self.uglySide.call('ritual_ZN11QTextCursor19setVisualNavigationEb', b)

  @overload(int)
  def setVerticalMovementX(self, x: int) -> None:
    """
    Calls Qt's 'void QTextCursor::setVerticalMovementX(int x)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qtextcursor.html#setVerticalMovementX

    Parameters
    ----------

    x : int
      Passed on as it is.
    """
    #  void QTextCursor::setVerticalMovementX(int x)
    self.uglySide.call('ritual_ZN11QTextCursor20setVerticalMovementXEi', x)

  @overload(bool)
  def setKeepPositionOnInsert(self, b: bool) -> None:
    """
    Calls Qt's 'void QTextCursor::setKeepPositionOnInsert(bool b)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qtextcursor.html#setKeepPositionOnInsert

    Parameters
    ----------

    b : bool
      Passed on as it is.
    """
    #  void QTextCursor::setKeepPositionOnInsert(bool b)
    self.uglySide.call(
        'ritual_ZN11QTextCursor23setKeepPositionOnInsertEb', b,
    )

  @overload(QTextCharFormat)
  def setCharFormat(self, format: QTextCharFormat) -> None:
    """
    Calls Qt's 'void QTextCursor::setCharFormat(const QTextCharFormat
    &format)'.

    Qt's own words: https://doc.qt.io/qt-6/qtextcursor.html#setCharFormat

    Parameters
    ----------

    format : QTextCharFormat
      Passed on as a value: Qt reads the C++ QTextCharFormat, which stays
      Python's own.
    """
    #  void QTextCursor::setCharFormat(const QTextCharFormat &format)
    self.uglySide.call(
        'ritual_ZN11QTextCursor13setCharFormatERK15QTextCharFormat',
        self._valueOf(format),
    )

  @overload(QTextBlockFormat)
  def setBlockFormat(self, format: QTextBlockFormat) -> None:
    """
    Calls Qt's 'void QTextCursor::setBlockFormat(const QTextBlockFormat
    &format)'.

    Qt's own words: https://doc.qt.io/qt-6/qtextcursor.html#setBlockFormat

    Parameters
    ----------

    format : QTextBlockFormat
      Passed on as a value: Qt reads the C++ QTextBlockFormat, which stays
      Python's own.
    """
    #  void QTextCursor::setBlockFormat(const QTextBlockFormat &format)
    self.uglySide.call(
        'ritual_ZN11QTextCursor14setBlockFormatERK16QTextBlockFormat',
        self._valueOf(format),
    )

  @overload(QTextCharFormat)
  def setBlockCharFormat(self, format: QTextCharFormat) -> None:
    """
    Calls Qt's 'void QTextCursor::setBlockCharFormat(const QTextCharFormat
    &format)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qtextcursor.html#setBlockCharFormat

    Parameters
    ----------

    format : QTextCharFormat
      Passed on as a value: Qt reads the C++ QTextCharFormat, which stays
      Python's own.
    """
    #  void QTextCursor::setBlockCharFormat(const QTextCharFormat &format)
    self.uglySide.call(
        'ritual_ZN11QTextCursor18setBlockCharFormatERK15QTextCharFormat',
        self._valueOf(format),
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __copy__(self) -> QTextCursor:
    """
    Gives a new QTextCursor made by Qt's copy constructor: a C++ QTextCursor
    of its own, which Python owns, holding what this one holds.
    """
    return QTextCursor(self)

  def __deepcopy__(self, memo: dict) -> QTextCursor:
    """As '__copy__': C++ copies a QTextCursor whole."""
    return QTextCursor(self)

  @overload(THIS)
  def __ne__(self, rhs: QTextCursor) -> bool:
    """
    Calls Qt's 'bool QTextCursor::operator!=(const QTextCursor &rhs) const'.

    Qt's own words: https://doc.qt.io/qt-6/qtextcursor.html#operator!=

    Parameters
    ----------

    rhs : QTextCursor
      Passed on as a value: Qt reads the C++ QTextCursor, which stays
      Python's own.
    """
    #  bool QTextCursor::operator!=(const QTextCursor &rhs) const
    return self.uglySide.call(
        'ritual_ZNK11QTextCursorneERKS_', self._valueOf(rhs),
    )

  @overload.fallback
  def __ne__(self, *args: object) -> object:
    """
    Tells Python that no function of this name takes what it was
    handed, with Python's own word for it. Python then asks the
    other side of the operator.
    """
    return NotImplemented

  @overload(THIS)
  def __lt__(self, rhs: QTextCursor) -> bool:
    """
    Calls Qt's 'bool QTextCursor::operator<(const QTextCursor &rhs) const'.

    Qt's own words: https://doc.qt.io/qt-6/qtextcursor.html#operator<

    Parameters
    ----------

    rhs : QTextCursor
      Passed on as a value: Qt reads the C++ QTextCursor, which stays
      Python's own.
    """
    #  bool QTextCursor::operator<(const QTextCursor &rhs) const
    return self.uglySide.call(
        'ritual_ZNK11QTextCursorltERKS_', self._valueOf(rhs),
    )

  @overload.fallback
  def __lt__(self, *args: object) -> object:
    """
    Tells Python that no function of this name takes what it was
    handed, with Python's own word for it. Python then asks the
    other side of the operator.
    """
    return NotImplemented

  @overload(THIS)
  def __le__(self, rhs: QTextCursor) -> bool:
    """
    Calls Qt's 'bool QTextCursor::operator<=(const QTextCursor &rhs) const'.

    Qt's own words: https://doc.qt.io/qt-6/qtextcursor.html#operator<=

    Parameters
    ----------

    rhs : QTextCursor
      Passed on as a value: Qt reads the C++ QTextCursor, which stays
      Python's own.
    """
    #  bool QTextCursor::operator<=(const QTextCursor &rhs) const
    return self.uglySide.call(
        'ritual_ZNK11QTextCursorleERKS_', self._valueOf(rhs),
    )

  @overload.fallback
  def __le__(self, *args: object) -> object:
    """
    Tells Python that no function of this name takes what it was
    handed, with Python's own word for it. Python then asks the
    other side of the operator.
    """
    return NotImplemented

  @overload(THIS)
  def __eq__(self, rhs: QTextCursor) -> bool:
    """
    Calls Qt's 'bool QTextCursor::operator==(const QTextCursor &rhs) const'.

    Qt's own words: https://doc.qt.io/qt-6/qtextcursor.html#operator==

    Parameters
    ----------

    rhs : QTextCursor
      Passed on as a value: Qt reads the C++ QTextCursor, which stays
      Python's own.
    """
    #  bool QTextCursor::operator==(const QTextCursor &rhs) const
    return self.uglySide.call(
        'ritual_ZNK11QTextCursoreqERKS_', self._valueOf(rhs),
    )

  @overload.fallback
  def __eq__(self, *args: object) -> object:
    """
    Tells Python that no function of this name takes what it was
    handed, with Python's own word for it. Python then asks the
    other side of the operator.
    """
    return NotImplemented

  @overload(THIS)
  def __ge__(self, rhs: QTextCursor) -> bool:
    """
    Calls Qt's 'bool QTextCursor::operator>=(const QTextCursor &rhs) const'.

    Qt's own words: https://doc.qt.io/qt-6/qtextcursor.html#operator>=

    Parameters
    ----------

    rhs : QTextCursor
      Passed on as a value: Qt reads the C++ QTextCursor, which stays
      Python's own.
    """
    #  bool QTextCursor::operator>=(const QTextCursor &rhs) const
    return self.uglySide.call(
        'ritual_ZNK11QTextCursorgeERKS_', self._valueOf(rhs),
    )

  @overload.fallback
  def __ge__(self, *args: object) -> object:
    """
    Tells Python that no function of this name takes what it was
    handed, with Python's own word for it. Python then asks the
    other side of the operator.
    """
    return NotImplemented

  @overload(THIS)
  def __gt__(self, rhs: QTextCursor) -> bool:
    """
    Calls Qt's 'bool QTextCursor::operator>(const QTextCursor &rhs) const'.

    Qt's own words: https://doc.qt.io/qt-6/qtextcursor.html#operator>

    Parameters
    ----------

    rhs : QTextCursor
      Passed on as a value: Qt reads the C++ QTextCursor, which stays
      Python's own.
    """
    #  bool QTextCursor::operator>(const QTextCursor &rhs) const
    return self.uglySide.call(
        'ritual_ZNK11QTextCursorgtERKS_', self._valueOf(rhs),
    )

  @overload.fallback
  def __gt__(self, *args: object) -> object:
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
    Notes what was given, for Qt's 'QTextCursor::QTextCursor()', which is
    called at the first use.

    Qt's own words: https://doc.qt.io/qt-6/qtextcursor.html#QTextCursor
    """
    #  QTextCursor::QTextCursor()
    self._noteCreation(QTextCursor, lambda: Rituals.callFrom(
        'QtGui', 'ritual_ZN11QTextCursorC1Ev',
    ))

  @overload(QTextDocument)
  def __init__(self, document: QTextDocument) -> None:
    """
    Calls Qt's 'QTextCursor::QTextCursor(QTextDocument *document)' at once,
    as C++ does: Qt reads what it is handed as it is now.

    Qt's own words: https://doc.qt.io/qt-6/qtextcursor.html#QTextCursor

    Parameters
    ----------

    document : QTextDocument
      Passed on as the address of its C++ object. Qt goes on reading it, so
      the object made holds it for as long as it lives itself; the program
      may let go of it.
    """
    #  QTextCursor::QTextCursor(QTextDocument *document)
    self._noteCreation(QTextCursor, lambda: Rituals.callFrom(
        'QtGui', 'ritual_ZN11QTextCursorC1EP13QTextDocument',
        self._madeOnAddress(document),
    ))
    self._getUglySide()

  @overload(QTextFrame)
  def __init__(self, frame: Optional[QTextFrame]) -> None:
    """
    Calls Qt's 'QTextCursor::QTextCursor(QTextFrame *frame)' at once, as C++
    does: Qt reads what it is handed as it is now.

    Qt's own words: https://doc.qt.io/qt-6/qtextcursor.html#QTextCursor

    Parameters
    ----------

    frame : Optional[QTextFrame]
      Passed on as the address of its C++ object. None is passed on as no
      object. Qt goes on reading it, so the object made holds it for as long
      as it lives itself; the program may let go of it.
    """
    #  QTextCursor::QTextCursor(QTextFrame *frame)
    self._noteCreation(QTextCursor, lambda: Rituals.callFrom(
        'QtGui', 'ritual_ZN11QTextCursorC1EP10QTextFrame',
        self._madeOnAddress(frame),
    ))
    self._getUglySide()

  @overload(QTextBlock)
  def __init__(self, block: QTextBlock) -> None:
    """
    Calls Qt's 'QTextCursor::QTextCursor(const QTextBlock &block)' at once,
    as C++ does: Qt reads what it is handed as it is now.

    Qt's own words: https://doc.qt.io/qt-6/qtextcursor.html#QTextCursor

    Parameters
    ----------

    block : QTextBlock
      Passed on as a value: Qt reads the C++ QTextBlock, which stays Python's
      own.

    Raises
    ------

    ValueError
      The block is of no document.
    """
    #  QTextCursor::QTextCursor(const QTextBlock &block)
    if block.uglySide.call('ritual_ZNK10QTextBlock8documentEv') is None:
      #  By hand on 2026-12-23 (the ledger's P247).
      infoSpec = """This QTextBlock is of no document, and a QTextCursor
      stands in one: ask a QTextDocument for its blocks."""
      raise ValueError(' '.join(infoSpec.split()))
    self._noteCreation(QTextCursor, lambda: Rituals.callFrom(
        'QtGui', 'ritual_ZN11QTextCursorC1ERK10QTextBlock',
        self._valueOf(block),
    ))
    self._getUglySide()

  @overload(THIS)
  def __init__(self, cursor: QTextCursor) -> None:
    """
    Calls Qt's 'QTextCursor::QTextCursor(const QTextCursor &cursor)' at once,
    as C++ does: Qt reads what it is handed as it is now.

    Qt's own words: https://doc.qt.io/qt-6/qtextcursor.html#QTextCursor

    Parameters
    ----------

    cursor : QTextCursor
      Passed on as a value: Qt reads the C++ QTextCursor, which stays
      Python's own.
    """
    #  QTextCursor::QTextCursor(const QTextCursor &cursor)
    self._noteCreation(QTextCursor, lambda: Rituals.callFrom(
        'QtGui', 'ritual_ZN11QTextCursorC1ERKS_', self._valueOf(cursor),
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

  @overload(THIS)
  def swap(self, other: QTextCursor) -> None:
    """
    Calls Qt's 'void QTextCursor::swap(QTextCursor &other)'.

    Qt's own words: https://doc.qt.io/qt-6/qtextcursor.html#swap

    Parameters
    ----------

    other : QTextCursor
      Passed on as the address of its C++ object, which Qt reads and may
      change: the change is seen in the object.
    """
    #  void QTextCursor::swap(QTextCursor &other)
    self.uglySide.call(
        'ritual_ZN11QTextCursor4swapERS_', self._valueOf(other),
    )

  @overload(str)
  def insertText(self, text: str) -> None:
    """
    Calls Qt's 'void QTextCursor::insertText(const QString &text)'.

    Qt's own words: https://doc.qt.io/qt-6/qtextcursor.html#insertText

    Parameters
    ----------

    text : str
      Passed on as it is: a QString is made of it for the call.
    """
    #  void QTextCursor::insertText(const QString &text)
    self.uglySide.call('ritual_ZN11QTextCursor10insertTextERK7QString', text)

  @overload(str, QTextCharFormat)
  def insertText(self, text: str, format: QTextCharFormat) -> None:
    """
    Calls Qt's 'void QTextCursor::insertText(const QString &text, const
    QTextCharFormat &format)'.

    Qt's own words: https://doc.qt.io/qt-6/qtextcursor.html#insertText

    Parameters
    ----------

    text : str
      Passed on as it is: a QString is made of it for the call.

    format : QTextCharFormat
      Passed on as a value: Qt reads the C++ QTextCharFormat, which stays
      Python's own.
    """
    #  void QTextCursor::insertText(const QString &text, const
    #      QTextCharFormat &format)
    self.uglySide.call(
        'ritual_ZN11QTextCursor10insertTextERK7QStringRK15QTextCharFormat',
        text, self._valueOf(format),
    )

  @overload(MoveOperation)
  @overload(MoveOperation, MoveMode)
  @overload(MoveOperation, MoveMode, int)
  def movePosition(
      self,
      op: MoveOperation,
      mode: MoveMode = MoveMode.MoveAnchor,
      n: int = 1,
  ) -> bool:
    """
    Calls Qt's 'bool QTextCursor::movePosition(MoveOperation op, MoveMode a1,
    int n)'.

    Qt's own words: https://doc.qt.io/qt-6/qtextcursor.html#movePosition

    Parameters
    ----------

    op : MoveOperation
      Passed on as its number.

    mode : MoveMode
      Passed on as its number. May be left out, as in Qt: it is then
      MoveMode.MoveAnchor.

    n : int
      How many times; may be left out, as in Qt: it is then 1. For
      MoveOperation.NoMove more than once is cut to once: Qt takes each
      step at a time, and every one answers as the first. And in a hidden
      block with visual navigation, NoMove is made with visual navigation
      off for the call: Qt would look for a visible block by moving NoMove
      again, without end.
    """
    #  bool QTextCursor::movePosition(MoveOperation op, MoveMode a1, int n)
    if op is QTextCursor.MoveOperation.NoMove:
      n = min(n, 1)
      if self.visualNavigation() and not self.block().isVisible():
        self.setVisualNavigation(False)
        try:
          return self.movePosition(op, mode, n)
        finally:
          self.setVisualNavigation(True)
    return self.uglySide.call(
        'ritual_ZN11QTextCursor12movePositionENS_13MoveOperationENS_8MoveMo'
        'deEi',
        op.value, mode.value, n,
    )

  def deleteChar(self) -> None:
    """
    Calls Qt's 'void QTextCursor::deleteChar()'.

    Qt's own words: https://doc.qt.io/qt-6/qtextcursor.html#deleteChar
    """
    #  void QTextCursor::deleteChar()
    self.uglySide.call('ritual_ZN11QTextCursor10deleteCharEv')

  def deletePreviousChar(self) -> None:
    """
    Calls Qt's 'void QTextCursor::deletePreviousChar()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qtextcursor.html#deletePreviousChar
    """
    #  void QTextCursor::deletePreviousChar()
    self.uglySide.call('ritual_ZN11QTextCursor18deletePreviousCharEv')

  @overload(SelectionType)
  def select(self, selection: SelectionType) -> None:
    """
    Calls Qt's 'void QTextCursor::select(SelectionType selection)'.

    Qt's own words: https://doc.qt.io/qt-6/qtextcursor.html#select

    Parameters
    ----------

    selection : SelectionType
      Passed on as its number.
    """
    #  void QTextCursor::select(SelectionType selection)
    self.uglySide.call(
        'ritual_ZN11QTextCursor6selectENS_13SelectionTypeE', selection.value,
    )

  def removeSelectedText(self) -> None:
    """
    Calls Qt's 'void QTextCursor::removeSelectedText()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qtextcursor.html#removeSelectedText
    """
    #  void QTextCursor::removeSelectedText()
    self.uglySide.call('ritual_ZN11QTextCursor18removeSelectedTextEv')

  def clearSelection(self) -> None:
    """
    Calls Qt's 'void QTextCursor::clearSelection()'.

    Qt's own words: https://doc.qt.io/qt-6/qtextcursor.html#clearSelection
    """
    #  void QTextCursor::clearSelection()
    self.uglySide.call('ritual_ZN11QTextCursor14clearSelectionEv')

  def selectedTableCells(self) -> Tuple[int, int, int, int]:
    """
    Calls Qt's 'void QTextCursor::selectedTableCells(int *firstRow, int
    *numRows, int *firstColumn, int *numColumns) const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qtextcursor.html#selectedTableCells

    Returns
    -------

    Tuple[int, int, int, int]
      What Qt left in 'firstRow', 'numRows', 'firstColumn' and 'numColumns',
      in that order.
    """
    #  void QTextCursor::selectedTableCells(int *firstRow, int *numRows, int
    #      *firstColumn, int *numColumns) const
    firstRow = ctypes.c_int()
    numRows = ctypes.c_int()
    firstColumn = ctypes.c_int()
    numColumns = ctypes.c_int()
    self.uglySide.call(
        'ritual_ZNK11QTextCursor18selectedTableCellsEPiS0_S0_S0_',
        ctypes.addressof(firstRow), ctypes.addressof(numRows),
        ctypes.addressof(firstColumn), ctypes.addressof(numColumns),
    )
    return firstRow.value, numRows.value, firstColumn.value, numColumns.value

  @overload(QTextCharFormat)
  def mergeCharFormat(self, modifier: QTextCharFormat) -> None:
    """
    Calls Qt's 'void QTextCursor::mergeCharFormat(const QTextCharFormat
    &modifier)'.

    Qt's own words: https://doc.qt.io/qt-6/qtextcursor.html#mergeCharFormat

    Parameters
    ----------

    modifier : QTextCharFormat
      Passed on as a value: Qt reads the C++ QTextCharFormat, which stays
      Python's own.
    """
    #  void QTextCursor::mergeCharFormat(const QTextCharFormat &modifier)
    self.uglySide.call(
        'ritual_ZN11QTextCursor15mergeCharFormatERK15QTextCharFormat',
        self._valueOf(modifier),
    )

  @overload(QTextBlockFormat)
  def mergeBlockFormat(self, modifier: QTextBlockFormat) -> None:
    """
    Calls Qt's 'void QTextCursor::mergeBlockFormat(const QTextBlockFormat
    &modifier)'.

    Qt's own words: https://doc.qt.io/qt-6/qtextcursor.html#mergeBlockFormat

    Parameters
    ----------

    modifier : QTextBlockFormat
      Passed on as a value: Qt reads the C++ QTextBlockFormat, which stays
      Python's own.
    """
    #  void QTextCursor::mergeBlockFormat(const QTextBlockFormat &modifier)
    self.uglySide.call(
        'ritual_ZN11QTextCursor16mergeBlockFormatERK16QTextBlockFormat',
        self._valueOf(modifier),
    )

  @overload(QTextCharFormat)
  def mergeBlockCharFormat(self, modifier: QTextCharFormat) -> None:
    """
    Calls Qt's 'void QTextCursor::mergeBlockCharFormat(const QTextCharFormat
    &modifier)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qtextcursor.html#mergeBlockCharFormat

    Parameters
    ----------

    modifier : QTextCharFormat
      Passed on as a value: Qt reads the C++ QTextCharFormat, which stays
      Python's own.
    """
    #  void QTextCursor::mergeBlockCharFormat(const QTextCharFormat
    #      &modifier)
    self.uglySide.call(
        'ritual_ZN11QTextCursor20mergeBlockCharFormatERK15QTextCharFormat',
        self._valueOf(modifier),
    )

  @overload()
  def insertBlock(self) -> None:
    """
    Calls Qt's 'void QTextCursor::insertBlock()'.

    Qt's own words: https://doc.qt.io/qt-6/qtextcursor.html#insertBlock
    """
    #  void QTextCursor::insertBlock()
    self.uglySide.call('ritual_ZN11QTextCursor11insertBlockEv')

  @overload(QTextBlockFormat)
  def insertBlock(self, format: QTextBlockFormat) -> None:
    """
    Calls Qt's 'void QTextCursor::insertBlock(const QTextBlockFormat
    &format)'.

    Qt's own words: https://doc.qt.io/qt-6/qtextcursor.html#insertBlock

    Parameters
    ----------

    format : QTextBlockFormat
      Passed on as a value: Qt reads the C++ QTextBlockFormat, which stays
      Python's own.
    """
    #  void QTextCursor::insertBlock(const QTextBlockFormat &format)
    self.uglySide.call(
        'ritual_ZN11QTextCursor11insertBlockERK16QTextBlockFormat',
        self._valueOf(format),
    )

  @overload(QTextBlockFormat, QTextCharFormat)
  def insertBlock(
      self,
      format: QTextBlockFormat,
      charFormat: QTextCharFormat,
  ) -> None:
    """
    Calls Qt's 'void QTextCursor::insertBlock(const QTextBlockFormat &format,
    const QTextCharFormat &charFormat)'.

    Qt's own words: https://doc.qt.io/qt-6/qtextcursor.html#insertBlock

    Parameters
    ----------

    format : QTextBlockFormat
      Passed on as a value: Qt reads the C++ QTextBlockFormat, which stays
      Python's own.

    charFormat : QTextCharFormat
      Passed on as a value: Qt reads the C++ QTextCharFormat, which stays
      Python's own.
    """
    #  void QTextCursor::insertBlock(const QTextBlockFormat &format, const
    #      QTextCharFormat &charFormat)
    self.uglySide.call(
        'ritual_ZN11QTextCursor11insertBlockERK16QTextBlockFormatRK15QTextC'
        'harFormat',
        self._valueOf(format), self._valueOf(charFormat),
    )

  @overload(QTextListFormat)
  def insertList(self, format: QTextListFormat) -> Optional[QTextList]:
    """
    Calls Qt's 'QTextList *QTextCursor::insertList(const QTextListFormat
    &format)'.

    Qt's own words: https://doc.qt.io/qt-6/qtextcursor.html#insertList

    Parameters
    ----------

    format : QTextListFormat
      Passed on as a value: Qt reads the C++ QTextListFormat, which stays
      Python's own.

    Returns
    -------

    Optional[QTextList]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QTextList *QTextCursor::insertList(const QTextListFormat &format)
    address = self.uglySide.call(
        'ritual_ZN11QTextCursor10insertListERK15QTextListFormat',
        self._valueOf(format),
    )
    from . import QTextList
    return QTextList._cuteAt(address)

  @overload(QTextListFormat.Style)
  def insertList(self, style: QTextListFormat.Style) -> Optional[QTextList]:
    """
    Calls Qt's 'QTextList *QTextCursor::insertList(QTextListFormat::Style
    style)'.

    Qt's own words: https://doc.qt.io/qt-6/qtextcursor.html#insertList

    Parameters
    ----------

    style : QTextListFormat.Style
      Passed on as its number.

    Returns
    -------

    Optional[QTextList]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QTextList *QTextCursor::insertList(QTextListFormat::Style style)
    address = self.uglySide.call(
        'ritual_ZN11QTextCursor10insertListEN15QTextListFormat5StyleE',
        style.value,
    )
    from . import QTextList
    return QTextList._cuteAt(address)

  @overload(QTextListFormat)
  def createList(self, format: QTextListFormat) -> Optional[QTextList]:
    """
    Calls Qt's 'QTextList *QTextCursor::createList(const QTextListFormat
    &format)'.

    Qt's own words: https://doc.qt.io/qt-6/qtextcursor.html#createList

    Parameters
    ----------

    format : QTextListFormat
      Passed on as a value: Qt reads the C++ QTextListFormat, which stays
      Python's own.

    Returns
    -------

    Optional[QTextList]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QTextList *QTextCursor::createList(const QTextListFormat &format)
    address = self.uglySide.call(
        'ritual_ZN11QTextCursor10createListERK15QTextListFormat',
        self._valueOf(format),
    )
    from . import QTextList
    return QTextList._cuteAt(address)

  @overload(QTextListFormat.Style)
  def createList(self, style: QTextListFormat.Style) -> Optional[QTextList]:
    """
    Calls Qt's 'QTextList *QTextCursor::createList(QTextListFormat::Style
    style)'.

    Qt's own words: https://doc.qt.io/qt-6/qtextcursor.html#createList

    Parameters
    ----------

    style : QTextListFormat.Style
      Passed on as its number.

    Returns
    -------

    Optional[QTextList]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QTextList *QTextCursor::createList(QTextListFormat::Style style)
    address = self.uglySide.call(
        'ritual_ZN11QTextCursor10createListEN15QTextListFormat5StyleE',
        style.value,
    )
    from . import QTextList
    return QTextList._cuteAt(address)

  @overload(int, int, QTextTableFormat)
  def insertTable(
      self,
      rows: int,
      cols: int,
      format: QTextTableFormat,
  ) -> Optional[QTextTable]:
    """
    Calls Qt's 'QTextTable *QTextCursor::insertTable(int rows, int cols,
    const QTextTableFormat &format)'.

    Qt's own words: https://doc.qt.io/qt-6/qtextcursor.html#insertTable

    Parameters
    ----------

    rows : int
      Passed on as it is.

    cols : int
      Passed on as it is.

    format : QTextTableFormat
      Passed on as a value: Qt reads the C++ QTextTableFormat, which stays
      Python's own.

    Returns
    -------

    Optional[QTextTable]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.

    Raises
    ------

    OverflowError
      There would be more cells than Qt counts in an int.

    MemoryError
      The system has no room for so many cells: C++ would end the program.
    """
    #  QTextTable *QTextCursor::insertTable(int rows, int cols, const
    #      QTextTableFormat &format)
    self._cellsFor(0, rows, cols, 64, 'QTextCursor::insertTable')
    address = self.uglySide.call(
        'ritual_ZN11QTextCursor11insertTableEiiRK16QTextTableFormat',
        rows, cols, self._valueOf(format),
    )
    from . import QTextTable
    return QTextTable._cuteAt(address)

  @overload(int, int)
  def insertTable(self, rows: int, cols: int) -> Optional[QTextTable]:
    """
    Calls Qt's 'QTextTable *QTextCursor::insertTable(int rows, int cols)'.

    Qt's own words: https://doc.qt.io/qt-6/qtextcursor.html#insertTable

    Parameters
    ----------

    rows : int
      Passed on as it is.

    cols : int
      Passed on as it is.

    Returns
    -------

    Optional[QTextTable]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.

    Raises
    ------

    OverflowError
      There would be more cells than Qt counts in an int.

    MemoryError
      The system has no room for so many cells: C++ would end the program.
    """
    #  QTextTable *QTextCursor::insertTable(int rows, int cols)
    self._cellsFor(0, rows, cols, 64, 'QTextCursor::insertTable')
    address = self.uglySide.call(
        'ritual_ZN11QTextCursor11insertTableEii', rows, cols,
    )
    from . import QTextTable
    return QTextTable._cuteAt(address)

  @overload(QTextFrameFormat)
  def insertFrame(self, format: QTextFrameFormat) -> Optional[QTextFrame]:
    """
    Calls Qt's 'QTextFrame *QTextCursor::insertFrame(const QTextFrameFormat
    &format)'.

    Qt's own words: https://doc.qt.io/qt-6/qtextcursor.html#insertFrame

    Parameters
    ----------

    format : QTextFrameFormat
      Passed on as a value: Qt reads the C++ QTextFrameFormat, which stays
      Python's own.

    Returns
    -------

    Optional[QTextFrame]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QTextFrame *QTextCursor::insertFrame(const QTextFrameFormat &format)
    address = self.uglySide.call(
        'ritual_ZN11QTextCursor11insertFrameERK16QTextFrameFormat',
        self._valueOf(format),
    )
    from . import QTextFrame
    return QTextFrame._cuteAt(address)

  @overload(QTextDocumentFragment)
  def insertFragment(self, fragment: QTextDocumentFragment) -> None:
    """
    Calls Qt's 'void QTextCursor::insertFragment(const QTextDocumentFragment
    &fragment)'.

    Qt's own words: https://doc.qt.io/qt-6/qtextcursor.html#insertFragment

    Parameters
    ----------

    fragment : QTextDocumentFragment
      Passed on as a value: Qt reads the C++ QTextDocumentFragment, which
      stays Python's own.
    """
    #  void QTextCursor::insertFragment(const QTextDocumentFragment
    #      &fragment)
    self.uglySide.call(
        'ritual_ZN11QTextCursor14insertFragmentERK21QTextDocumentFragment',
        self._valueOf(fragment),
    )

  @overload(str)
  def insertHtml(self, html: str) -> None:
    """
    Calls Qt's 'void QTextCursor::insertHtml(const QString &html)'.

    Qt's own words: https://doc.qt.io/qt-6/qtextcursor.html#insertHtml

    Parameters
    ----------

    html : str
      Passed on as it is: a QString is made of it for the call.
    """
    #  void QTextCursor::insertHtml(const QString &html)
    self.uglySide.call('ritual_ZN11QTextCursor10insertHtmlERK7QString', html)

  @overload(str)
  @overload(str, QTextDocument.MarkdownFeatures)
  def insertMarkdown(
      self,
      markdown: str,
      features: QTextDocument.MarkdownFeatures = (
          QTextDocument.MarkdownFeatures.MarkdownDialectGitHub),
  ) -> None:
    """
    Calls Qt's 'void QTextCursor::insertMarkdown(const QString &markdown,
    QTextDocument::MarkdownFeatures features)'.

    Qt's own words: https://doc.qt.io/qt-6/qtextcursor.html#insertMarkdown

    Parameters
    ----------

    markdown : str
      Passed on as it is: a QString is made of it for the call.

    features : QTextDocument.MarkdownFeatures
      Passed on as its number. May be left out, as in Qt: it is then
      QTextDocument.MarkdownFeatures.MarkdownDialectGitHub.
    """
    #  void QTextCursor::insertMarkdown(const QString &markdown,
    #      QTextDocument::MarkdownFeatures features)
    self.uglySide.call(
        'ritual_ZN11QTextCursor14insertMarkdownERK7QString6QFlagsIN13QTextD'
        'ocument15MarkdownFeatureEE',
        markdown, features.value,
    )

  @overload(QTextImageFormat, QTextFrameFormat.Position)
  def insertImage(
      self,
      format: QTextImageFormat,
      alignment: QTextFrameFormat.Position,
  ) -> None:
    """
    Calls Qt's 'void QTextCursor::insertImage(const QTextImageFormat &format,
    QTextFrameFormat::Position alignment)'.

    Qt's own words: https://doc.qt.io/qt-6/qtextcursor.html#insertImage

    Parameters
    ----------

    format : QTextImageFormat
      Passed on as a value: Qt reads the C++ QTextImageFormat, which stays
      Python's own.

    alignment : QTextFrameFormat.Position
      Passed on as its number.
    """
    #  void QTextCursor::insertImage(const QTextImageFormat &format,
    #      QTextFrameFormat::Position alignment)
    self.uglySide.call(
        'ritual_ZN11QTextCursor11insertImageERK16QTextImageFormatN16QTextFr'
        'ameFormat8PositionE',
        self._valueOf(format), alignment.value,
    )

  @overload(QTextImageFormat)
  def insertImage(self, format: QTextImageFormat) -> None:
    """
    Calls Qt's 'void QTextCursor::insertImage(const QTextImageFormat
    &format)'.

    Qt's own words: https://doc.qt.io/qt-6/qtextcursor.html#insertImage

    Parameters
    ----------

    format : QTextImageFormat
      Passed on as a value: Qt reads the C++ QTextImageFormat, which stays
      Python's own.
    """
    #  void QTextCursor::insertImage(const QTextImageFormat &format)
    self.uglySide.call(
        'ritual_ZN11QTextCursor11insertImageERK16QTextImageFormat',
        self._valueOf(format),
    )

  @overload(str)
  def insertImage(self, name: str) -> None:
    """
    Calls Qt's 'void QTextCursor::insertImage(const QString &name)'.

    Qt's own words: https://doc.qt.io/qt-6/qtextcursor.html#insertImage

    Parameters
    ----------

    name : str
      Passed on as it is: a QString is made of it for the call.
    """
    #  void QTextCursor::insertImage(const QString &name)
    self.uglySide.call(
        'ritual_ZN11QTextCursor11insertImageERK7QString', name,
    )

  @overload(QImage)
  @overload(QImage, str)
  def insertImage(self, image: QImage, name: Optional[str] = None) -> None:
    """
    Calls Qt's 'void QTextCursor::insertImage(const QImage &image, const
    QString &name)'. A cursor in no document does nothing, as with a name.

    Qt's own words: https://doc.qt.io/qt-6/qtextcursor.html#insertImage

    Parameters
    ----------

    image : QImage
      Passed on as a value: Qt reads the C++ QImage, which stays Python's
      own.

    name : Optional[str]
      Passed on as it is: a QString is made of it for the call. May be left
      out, as in Qt: it is then None, passed on as a null QString, as Qt's
      'QString()' is, which Qt may tell from an empty one.
    """
    #  void QTextCursor::insertImage(const QImage &image, const QString
    #      &name)
    if QTextCursor.isNull(self):
      #  Qt does so with a text and a format, and not with an image. By
      #  hand on 2026-12-23 (the ledger's P247).
      return
    self.uglySide.call(
        'ritual_ZN11QTextCursor11insertImageERK6QImageRK7QString',
        self._valueOf(image), name,
    )

  def beginEditBlock(self) -> None:
    """
    Calls Qt's 'void QTextCursor::beginEditBlock()'.

    Qt's own words: https://doc.qt.io/qt-6/qtextcursor.html#beginEditBlock
    """
    #  void QTextCursor::beginEditBlock()
    self.uglySide.call('ritual_ZN11QTextCursor14beginEditBlockEv')

  def joinPreviousEditBlock(self) -> None:
    """
    Calls Qt's 'void QTextCursor::joinPreviousEditBlock()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qtextcursor.html#joinPreviousEditBlock
    """
    #  void QTextCursor::joinPreviousEditBlock()
    self.uglySide.call('ritual_ZN11QTextCursor21joinPreviousEditBlockEv')

  def endEditBlock(self) -> None:
    """
    Calls Qt's 'void QTextCursor::endEditBlock()'.

    Qt's own words: https://doc.qt.io/qt-6/qtextcursor.html#endEditBlock
    """
    #  void QTextCursor::endEditBlock()
    self.uglySide.call('ritual_ZN11QTextCursor12endEditBlockEv')
