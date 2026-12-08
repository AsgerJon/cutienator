"""
QTextCursorPrivate binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtGui/6.12.0/QtGui/private/qtextcursor_p.h, Qt 6.12.0. Changes made here
#  are lost.
#
#  Qt means QTextCursorPrivate to be private: it declares the class in a
#  header it calls private. cutienator does not care. Qt hands objects of the
#  class out all the same, and a class we are handed is a class we have.
from __future__ import annotations

import ctypes
from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.keenum import Kee
from worktoy.waitaminute import TypeException

from ..cute import CuteMixin, CuteNum, WAIT
from ..occult import Rituals
from ..QtCore import QSet, QSharedData
from . import QTextCursor, QTextDocumentPrivate, QTextUndoCommand

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Optional, Tuple

  from . import QTextBlock, QTextBlockFormat, QTextCharFormat, QTextLayout
  from . import QTextTable
else:
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  QTextBlock = WAIT['QTextBlock']
  QTextBlockFormat = WAIT['QTextBlockFormat']
  QTextCharFormat = WAIT['QTextCharFormat']
  QTextTable = WAIT['QTextTable']

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class QTextCursorPrivate(QSharedData):
  """
  The cute side of Qt's QTextCursorPrivate: a plain Python object standing in
  front of one C++ QTextCursorPrivate.

  It is built on the cute 'QSharedData', as Qt's QTextCursorPrivate is built
  on Qt's QSharedData, and has everything that class has.

  C++ hands a QTextCursorPrivate around as a copy, so every C++
  QTextCursorPrivate behind a cute one is Python's own: it is removed, by the
  ritual named in '__delete_ritual__', when the cute object goes.

  What exists
  -----------

  Every function of Qt's QTextCursorPrivate that has a ritual and that Python
  can call so far, 20 names in all: 'getPrivate', 'adjustPosition',
  'adjustCursor', 'remove', 'clearCells', 'setPosition', 'setX', 'canDelete',
  'insertBlock', 'movePosition', 'block', 'blockFormat', 'blockLayout',
  'complexSelectionTable', 'selectedTableCells', 'setBlockCharFormat',
  'setBlockFormat', 'setCharFormat', 'aboutToRemoveCell', 'fromPosition'. It
  can be made from Python, in 2 ways; see '__init__'. The data members of
  Qt's QTextCursorPrivate that Python can read are attributes, 9 in all:
  'priv', 'x', 'position', 'anchor', 'adjusted_anchor', 'currentCharFormat',
  'visualNavigation', 'keepPositionOnInsert', 'changed'; see the section
  'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QTextCursorPrivate::~QTextCursorPrivate()': the destructor: Python
    removes its C++ QTextCursorPrivate by it, and has no other use for it.

  What to expect
  --------------

  - The C++ QTextCursorPrivate is created at the first use, not by
    'QTextCursorPrivate(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a QTextCursorPrivate back gives a copy the ritual made
    for Python, in a new cute QTextCursorPrivate.
  """

  #  The enums Qt writes inside QTextCursorPrivate, each a class in here as
  #  in C++, and the names Qt has for the combinations of its flags enums.

  class AdjustResult(CuteNum):
    """
    The enum 'QTextCursorPrivate::AdjustResult' of Qt, with the 2 names Qt
    gives in it.
    """

    CursorMoved = Kee[int](0)
    CursorUnchanged = Kee[int](1)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @staticmethod
  @overload(QTextCursor)
  @overload(NoneType)
  def getPrivate(c: Optional[QTextCursor]) -> Optional[QTextCursorPrivate]:
    """
    Calls Qt's 'QTextCursorPrivate
    *QTextCursorPrivate::getPrivate(QTextCursor *c)'.

    Qt's own words: https://doc.qt.io/qt-6/qtextcursorprivate.html#getPrivate

    Parameters
    ----------

    c : Optional[QTextCursor]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    Returns
    -------

    Optional[QTextCursorPrivate]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QTextCursorPrivate *QTextCursorPrivate::getPrivate(QTextCursor *c)
    address = Rituals.callFrom(
        'QtGui', 'ritual_ZN18QTextCursorPrivate10getPrivateEP11QTextCursor',
        CuteMixin._addressOf(c),
    )
    return QTextCursorPrivate._cuteAt(address)

  @staticmethod
  @overload(QTextDocumentPrivate, int)
  @overload(NoneType, int)
  def fromPosition(
      d: Optional[QTextDocumentPrivate],
      pos: int,
  ) -> QTextCursor:
    """
    Calls Qt's 'QTextCursor
    QTextCursorPrivate::fromPosition(QTextDocumentPrivate *d, int pos)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qtextcursorprivate.html#fromPosition

    Parameters
    ----------

    d : Optional[QTextDocumentPrivate]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    pos : int
      Passed on as it is.

    Returns
    -------

    QTextCursor
      A new cute QTextCursor around the copy Qt gave back. Python owns it.
    """
    #  QTextCursor QTextCursorPrivate::fromPosition(QTextDocumentPrivate *d,
    #      int pos)
    address = Rituals.callFrom(
        'QtGui',
        'ritual_ZN18QTextCursorPrivate12fromPositionEP20QTextDocumentPrivat'
        'ei',
        CuteMixin._addressOf(d), pos,
    )
    return QTextCursor._cuteOwning(address)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QTextCursorPrivate'

  #  What C++ makes a QTextCursorPrivate of, unasked, where a
  #  QTextCursorPrivate is taken: the one argument of each constructor Qt
  #  does not declare 'explicit'. A call given one of these where a
  #  QTextCursorPrivate is taken makes one of it; see 'CuteSpace'.
  __implicit_from__ = ('QTextDocumentPrivate',)

  #  Qt's '~QTextCursorPrivate()'. Naming it makes this a value class: Python
  #  owns every C++ QTextCursorPrivate behind a cute one, and removes it by
  #  this ritual.
  __delete_ritual__ = 'ritual_ZN18QTextCursorPrivateD1Ev'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QTextCursorPrivate, each read and written by
  #  rituals of its own. A member that is a value of a class is read in
  #  place: what reading it gives stands for the member itself, so a change
  #  made through it changes this object, as in C++. One that cannot be
  #  changed has no function writing it, and writing it is refused.
  priv = Field()
  x = Field()
  position = Field()
  anchor = Field()
  adjusted_anchor = Field()
  currentCharFormat = Field()
  visualNavigation = Field()
  keepPositionOnInsert = Field()
  changed = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @priv.GET
  def _getPriv(self) -> Optional[QTextDocumentPrivate]:
    """
    Reads Qt's data member 'QTextDocumentPrivate * QTextCursorPrivate::priv'.
    """
    #  reads the data member QTextDocumentPrivate * QTextCursorPrivate::priv
    address = self.uglySide.call('ritual_get_18QTextCursorPrivate4priv')
    return QTextDocumentPrivate._cuteAt(address)

  @x.GET
  def _getX(self) -> float:
    """
    Reads Qt's data member 'qreal QTextCursorPrivate::x'.
    """
    #  reads the data member qreal QTextCursorPrivate::x
    return self.uglySide.call('ritual_get_18QTextCursorPrivate1x')

  @position.GET
  def _getPosition(self) -> int:
    """
    Reads Qt's data member 'int QTextCursorPrivate::position'.
    """
    #  reads the data member int QTextCursorPrivate::position
    return self.uglySide.call('ritual_get_18QTextCursorPrivate8position')

  @anchor.GET
  def _getAnchor(self) -> int:
    """
    Reads Qt's data member 'int QTextCursorPrivate::anchor'.
    """
    #  reads the data member int QTextCursorPrivate::anchor
    return self.uglySide.call('ritual_get_18QTextCursorPrivate6anchor')

  @adjusted_anchor.GET
  def _getAdjusted_anchor(self) -> int:
    """
    Reads Qt's data member 'int QTextCursorPrivate::adjusted_anchor'.
    """
    #  reads the data member int QTextCursorPrivate::adjusted_anchor
    return self.uglySide.call(
        'ritual_get_18QTextCursorPrivate15adjusted_anchor',
    )

  @currentCharFormat.GET
  def _getCurrentCharFormat(self) -> int:
    """
    Reads Qt's data member 'int QTextCursorPrivate::currentCharFormat'.
    """
    #  reads the data member int QTextCursorPrivate::currentCharFormat
    return self.uglySide.call(
        'ritual_get_18QTextCursorPrivate17currentCharFormat',
    )

  @visualNavigation.GET
  def _getVisualNavigation(self) -> int:
    """
    Reads Qt's data member 'uint QTextCursorPrivate::visualNavigation'.
    """
    #  reads the data member uint QTextCursorPrivate::visualNavigation
    return self.uglySide.call(
        'ritual_get_18QTextCursorPrivate16visualNavigation',
    )

  @keepPositionOnInsert.GET
  def _getKeepPositionOnInsert(self) -> int:
    """
    Reads Qt's data member 'uint QTextCursorPrivate::keepPositionOnInsert'.
    """
    #  reads the data member uint QTextCursorPrivate::keepPositionOnInsert
    return self.uglySide.call(
        'ritual_get_18QTextCursorPrivate20keepPositionOnInsert',
    )

  @changed.GET
  def _getChanged(self) -> int:
    """
    Reads Qt's data member 'uint QTextCursorPrivate::changed'.
    """
    #  reads the data member uint QTextCursorPrivate::changed
    return self.uglySide.call('ritual_get_18QTextCursorPrivate7changed')

  @overload(int)
  def canDelete(self, pos: int) -> bool:
    """
    Calls Qt's 'bool QTextCursorPrivate::canDelete(int pos) const'.

    Qt's own words: https://doc.qt.io/qt-6/qtextcursorprivate.html#canDelete

    Parameters
    ----------

    pos : int
      Passed on as it is.
    """
    #  bool QTextCursorPrivate::canDelete(int pos) const
    return self.uglySide.call(
        'ritual_ZNK18QTextCursorPrivate9canDeleteEi', pos,
    )

  def block(self) -> QTextBlock:
    """
    Calls Qt's 'QTextBlock QTextCursorPrivate::block() const'.

    Qt's own words: https://doc.qt.io/qt-6/qtextcursorprivate.html#block

    Returns
    -------

    QTextBlock
      A new cute QTextBlock around the copy Qt gave back. Python owns it.
    """
    #  QTextBlock QTextCursorPrivate::block() const
    address = self.uglySide.call('ritual_ZNK18QTextCursorPrivate5blockEv')
    from . import QTextBlock
    return QTextBlock._cuteOwning(address)

  def blockFormat(self) -> QTextBlockFormat:
    """
    Calls Qt's 'QTextBlockFormat QTextCursorPrivate::blockFormat() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qtextcursorprivate.html#blockFormat

    Returns
    -------

    QTextBlockFormat
      A new cute QTextBlockFormat around the copy Qt gave back. Python owns
      it.
    """
    #  QTextBlockFormat QTextCursorPrivate::blockFormat() const
    address = self.uglySide.call(
        'ritual_ZNK18QTextCursorPrivate11blockFormatEv',
    )
    from . import QTextBlockFormat
    return QTextBlockFormat._cuteOwning(address)

  @overload(QTextBlock)
  def blockLayout(self, block: QTextBlock) -> Optional[QTextLayout]:
    """
    Calls Qt's 'QTextLayout *QTextCursorPrivate::blockLayout(QTextBlock
    &block) const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qtextcursorprivate.html#blockLayout

    Parameters
    ----------

    block : QTextBlock
      Passed on as the address of its C++ object, which Qt reads and may
      change: the change is seen in the object.

    Returns
    -------

    Optional[QTextLayout]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QTextLayout *QTextCursorPrivate::blockLayout(QTextBlock &block) const
    address = self.uglySide.call(
        'ritual_ZNK18QTextCursorPrivate11blockLayoutER10QTextBlock',
        self._addressOf(block),
    )
    from . import QTextLayout
    return QTextLayout._cuteAt(address)

  def complexSelectionTable(self) -> Optional[QTextTable]:
    """
    Calls Qt's 'QTextTable *QTextCursorPrivate::complexSelectionTable()
    const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qtextcursorprivate.html#complexSelectionTable

    Returns
    -------

    Optional[QTextTable]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QTextTable *QTextCursorPrivate::complexSelectionTable() const
    address = self.uglySide.call(
        'ritual_ZNK18QTextCursorPrivate21complexSelectionTableEv',
    )
    from . import QTextTable
    return QTextTable._cuteAt(address)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @priv.SET
  def _setPriv(self, value: QTextDocumentPrivate) -> None:
    """
    Writes Qt's data member 'QTextDocumentPrivate *
    QTextCursorPrivate::priv'. Anything but what the member holds is refused
    with 'TypeException'.
    """
    if not isinstance(value, (QTextDocumentPrivate, NoneType)):
      raise TypeException('priv', value, QTextDocumentPrivate, NoneType)
    #  writes the data member QTextDocumentPrivate * QTextCursorPrivate::priv
    self.uglySide.call(
        'ritual_set_18QTextCursorPrivate4priv', self._addressOf(value),
    )

  @x.SET
  def _setX(self, value: float) -> None:
    """
    Writes Qt's data member 'qreal QTextCursorPrivate::x'. Anything but what
    the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (int, float)):
      raise TypeException('x', value, int, float)
    #  writes the data member qreal QTextCursorPrivate::x
    self.uglySide.call('ritual_set_18QTextCursorPrivate1x', value)

  @position.SET
  def _setPosition(self, value: int) -> None:
    """
    Writes Qt's data member 'int QTextCursorPrivate::position'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('position', value, int)
    #  writes the data member int QTextCursorPrivate::position
    self.uglySide.call('ritual_set_18QTextCursorPrivate8position', value)

  @anchor.SET
  def _setAnchor(self, value: int) -> None:
    """
    Writes Qt's data member 'int QTextCursorPrivate::anchor'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('anchor', value, int)
    #  writes the data member int QTextCursorPrivate::anchor
    self.uglySide.call('ritual_set_18QTextCursorPrivate6anchor', value)

  @adjusted_anchor.SET
  def _setAdjusted_anchor(self, value: int) -> None:
    """
    Writes Qt's data member 'int QTextCursorPrivate::adjusted_anchor'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('adjusted_anchor', value, int)
    #  writes the data member int QTextCursorPrivate::adjusted_anchor
    self.uglySide.call(
        'ritual_set_18QTextCursorPrivate15adjusted_anchor', value,
    )

  @currentCharFormat.SET
  def _setCurrentCharFormat(self, value: int) -> None:
    """
    Writes Qt's data member 'int QTextCursorPrivate::currentCharFormat'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('currentCharFormat', value, int)
    #  writes the data member int QTextCursorPrivate::currentCharFormat
    self.uglySide.call(
        'ritual_set_18QTextCursorPrivate17currentCharFormat', value,
    )

  @visualNavigation.SET
  def _setVisualNavigation(self, value: int) -> None:
    """
    Writes Qt's data member 'uint QTextCursorPrivate::visualNavigation'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('visualNavigation', value, int)
    #  writes the data member uint QTextCursorPrivate::visualNavigation
    self.uglySide.call(
        'ritual_set_18QTextCursorPrivate16visualNavigation', value,
    )

  @keepPositionOnInsert.SET
  def _setKeepPositionOnInsert(self, value: int) -> None:
    """
    Writes Qt's data member 'uint QTextCursorPrivate::keepPositionOnInsert'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('keepPositionOnInsert', value, int)
    #  writes the data member uint QTextCursorPrivate::keepPositionOnInsert
    self.uglySide.call(
        'ritual_set_18QTextCursorPrivate20keepPositionOnInsert', value,
    )

  @changed.SET
  def _setChanged(self, value: int) -> None:
    """
    Writes Qt's data member 'uint QTextCursorPrivate::changed'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('changed', value, int)
    #  writes the data member uint QTextCursorPrivate::changed
    self.uglySide.call('ritual_set_18QTextCursorPrivate7changed', value)

  @overload(int)
  def setPosition(self, newPosition: int) -> bool:
    """
    Calls Qt's 'bool QTextCursorPrivate::setPosition(int newPosition)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qtextcursorprivate.html#setPosition

    Parameters
    ----------

    newPosition : int
      Passed on as it is.
    """
    #  bool QTextCursorPrivate::setPosition(int newPosition)
    return self.uglySide.call(
        'ritual_ZN18QTextCursorPrivate11setPositionEi', newPosition,
    )

  def setX(self) -> None:
    """
    Calls Qt's 'void QTextCursorPrivate::setX()'.

    Qt's own words: https://doc.qt.io/qt-6/qtextcursorprivate.html#setX
    """
    #  void QTextCursorPrivate::setX()
    self.uglySide.call('ritual_ZN18QTextCursorPrivate4setXEv')

  @overload(QTextCharFormat, QTextDocumentPrivate.FormatChangeMode)
  def setBlockCharFormat(
      self,
      format: QTextCharFormat,
      changeMode: QTextDocumentPrivate.FormatChangeMode,
  ) -> None:
    """
    Calls Qt's 'void QTextCursorPrivate::setBlockCharFormat(const
    QTextCharFormat &format, QTextDocumentPrivate::FormatChangeMode
    changeMode)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qtextcursorprivate.html#setBlockCharFormat

    Parameters
    ----------

    format : QTextCharFormat
      Passed on as a value: Qt reads the C++ QTextCharFormat, which stays
      Python's own.

    changeMode : QTextDocumentPrivate.FormatChangeMode
      Passed on as its number.
    """
    #  void QTextCursorPrivate::setBlockCharFormat(const QTextCharFormat
    #      &format, QTextDocumentPrivate::FormatChangeMode changeMode)
    self.uglySide.call(
        'ritual_ZN18QTextCursorPrivate18setBlockCharFormatERK15QTextCharFor'
        'matN20QTextDocumentPrivate16FormatChangeModeE',
        self._valueOf(format), changeMode.value,
    )

  @overload(QTextBlockFormat, QTextDocumentPrivate.FormatChangeMode)
  def setBlockFormat(
      self,
      format: QTextBlockFormat,
      changeMode: QTextDocumentPrivate.FormatChangeMode,
  ) -> None:
    """
    Calls Qt's 'void QTextCursorPrivate::setBlockFormat(const
    QTextBlockFormat &format, QTextDocumentPrivate::FormatChangeMode
    changeMode)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qtextcursorprivate.html#setBlockFormat

    Parameters
    ----------

    format : QTextBlockFormat
      Passed on as a value: Qt reads the C++ QTextBlockFormat, which stays
      Python's own.

    changeMode : QTextDocumentPrivate.FormatChangeMode
      Passed on as its number.
    """
    #  void QTextCursorPrivate::setBlockFormat(const QTextBlockFormat
    #      &format, QTextDocumentPrivate::FormatChangeMode changeMode)
    self.uglySide.call(
        'ritual_ZN18QTextCursorPrivate14setBlockFormatERK16QTextBlockFormat'
        'N20QTextDocumentPrivate16FormatChangeModeE',
        self._valueOf(format), changeMode.value,
    )

  @overload(QTextCharFormat, QTextDocumentPrivate.FormatChangeMode)
  def setCharFormat(
      self,
      format: QTextCharFormat,
      changeMode: QTextDocumentPrivate.FormatChangeMode,
  ) -> None:
    """
    Calls Qt's 'void QTextCursorPrivate::setCharFormat(const QTextCharFormat
    &format, QTextDocumentPrivate::FormatChangeMode changeMode)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qtextcursorprivate.html#setCharFormat

    Parameters
    ----------

    format : QTextCharFormat
      Passed on as a value: Qt reads the C++ QTextCharFormat, which stays
      Python's own.

    changeMode : QTextDocumentPrivate.FormatChangeMode
      Passed on as its number.
    """
    #  void QTextCursorPrivate::setCharFormat(const QTextCharFormat &format,
    #      QTextDocumentPrivate::FormatChangeMode changeMode)
    self.uglySide.call(
        'ritual_ZN18QTextCursorPrivate13setCharFormatERK15QTextCharFormatN2'
        '0QTextDocumentPrivate16FormatChangeModeE',
        self._valueOf(format), changeMode.value,
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __copy__(self) -> QTextCursorPrivate:
    """
    Gives a new QTextCursorPrivate made by Qt's copy constructor: a C++
    QTextCursorPrivate of its own, which Python owns, holding what this one
    holds.
    """
    return QTextCursorPrivate(self)

  def __deepcopy__(self, memo: dict) -> QTextCursorPrivate:
    """As '__copy__': C++ copies a QTextCursorPrivate whole."""
    return QTextCursorPrivate(self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload(QTextDocumentPrivate)
  @overload(NoneType)
  def __init__(self, p: Optional[QTextDocumentPrivate]) -> None:
    """
    Notes what was given, for Qt's
    'QTextCursorPrivate::QTextCursorPrivate(QTextDocumentPrivate *p)', which
    is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qtextcursorprivate.html#QTextCursorPrivate

    Parameters
    ----------

    p : Optional[QTextDocumentPrivate]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  QTextCursorPrivate::QTextCursorPrivate(QTextDocumentPrivate *p)
    self._noteCreation(QTextCursorPrivate, lambda: Rituals.callFrom(
        'QtGui', 'ritual_ZN18QTextCursorPrivateC1EP20QTextDocumentPrivate',
        self._addressOf(p),
    ))

  @overload(THIS)
  def __init__(self, rhs: QTextCursorPrivate) -> None:
    """
    Notes what was given, for Qt's
    'QTextCursorPrivate::QTextCursorPrivate(const QTextCursorPrivate &rhs)',
    which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qtextcursorprivate.html#QTextCursorPrivate

    Parameters
    ----------

    rhs : QTextCursorPrivate
      Passed on as a value: Qt reads the C++ QTextCursorPrivate, which stays
      Python's own.
    """
    #  QTextCursorPrivate::QTextCursorPrivate(const QTextCursorPrivate &rhs)
    self._noteCreation(QTextCursorPrivate, lambda: Rituals.callFrom(
        'QtGui', 'ritual_ZN18QTextCursorPrivateC1ERKS_', self._valueOf(rhs),
    ))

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

  @overload(int, int, QTextUndoCommand.Operation)
  def adjustPosition(
      self,
      positionOfChange: int,
      charsAddedOrRemoved: int,
      op: QTextUndoCommand.Operation,
  ) -> AdjustResult:
    """
    Calls Qt's 'AdjustResult QTextCursorPrivate::adjustPosition(int
    positionOfChange, int charsAddedOrRemoved, QTextUndoCommand::Operation
    op)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qtextcursorprivate.html#adjustPosition

    Parameters
    ----------

    positionOfChange : int
      Passed on as it is.

    charsAddedOrRemoved : int
      Passed on as it is.

    op : QTextUndoCommand.Operation
      Passed on as its number.

    Returns
    -------

    AdjustResult
      The member standing for the number Qt gave back. For a number Qt gives
      no name it is the member without a name that 'AdjustResult(number)'
      gives.
    """
    #  AdjustResult QTextCursorPrivate::adjustPosition(int positionOfChange,
    #      int charsAddedOrRemoved, QTextUndoCommand::Operation op)
    return QTextCursorPrivate.AdjustResult(self.uglySide.call(
        'ritual_ZN18QTextCursorPrivate14adjustPositionEiiN16QTextUndoComman'
        'd9OperationE',
        positionOfChange, charsAddedOrRemoved, op.value,
    ))

  @overload(QTextCursor.MoveOperation)
  def adjustCursor(self, m: QTextCursor.MoveOperation) -> None:
    """
    Calls Qt's 'void
    QTextCursorPrivate::adjustCursor(QTextCursor::MoveOperation m)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qtextcursorprivate.html#adjustCursor

    Parameters
    ----------

    m : QTextCursor.MoveOperation
      Passed on as its number.
    """
    #  void QTextCursorPrivate::adjustCursor(QTextCursor::MoveOperation m)
    self.uglySide.call(
        'ritual_ZN18QTextCursorPrivate12adjustCursorEN11QTextCursor13MoveOp'
        'erationE',
        m.value,
    )

  def remove(self) -> None:
    """
    Calls Qt's 'void QTextCursorPrivate::remove()'.

    Qt's own words: https://doc.qt.io/qt-6/qtextcursorprivate.html#remove
    """
    #  void QTextCursorPrivate::remove()
    self.uglySide.call('ritual_ZN18QTextCursorPrivate6removeEv')

  @overload(QTextTable, int, int, int, int, QTextUndoCommand.Operation)
  @overload(NoneType, int, int, int, int, QTextUndoCommand.Operation)
  def clearCells(
      self,
      table: Optional[QTextTable],
      startRow: int,
      startCol: int,
      numRows: int,
      numCols: int,
      op: QTextUndoCommand.Operation,
  ) -> None:
    """
    Calls Qt's 'void QTextCursorPrivate::clearCells(QTextTable *table, int
    startRow, int startCol, int numRows, int numCols,
    QTextUndoCommand::Operation op)'.

    Qt's own words: https://doc.qt.io/qt-6/qtextcursorprivate.html#clearCells

    Parameters
    ----------

    table : Optional[QTextTable]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    startRow : int
      Passed on as it is.

    startCol : int
      Passed on as it is.

    numRows : int
      Passed on as it is.

    numCols : int
      Passed on as it is.

    op : QTextUndoCommand.Operation
      Passed on as its number.
    """
    #  void QTextCursorPrivate::clearCells(QTextTable *table, int startRow,
    #      int startCol, int numRows, int numCols,
    #      QTextUndoCommand::Operation op)
    self.uglySide.call(
        'ritual_ZN18QTextCursorPrivate10clearCellsEP10QTextTableiiiiN16QTex'
        'tUndoCommand9OperationE',
        self._addressOf(table), startRow, startCol, numRows, numCols,
        op.value,
    )

  @overload(QTextBlockFormat, QTextCharFormat)
  def insertBlock(
      self,
      format: QTextBlockFormat,
      charFormat: QTextCharFormat,
  ) -> None:
    """
    Calls Qt's 'void QTextCursorPrivate::insertBlock(const QTextBlockFormat
    &format, const QTextCharFormat &charFormat)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qtextcursorprivate.html#insertBlock

    Parameters
    ----------

    format : QTextBlockFormat
      Passed on as a value: Qt reads the C++ QTextBlockFormat, which stays
      Python's own.

    charFormat : QTextCharFormat
      Passed on as a value: Qt reads the C++ QTextCharFormat, which stays
      Python's own.
    """
    #  void QTextCursorPrivate::insertBlock(const QTextBlockFormat &format,
    #      const QTextCharFormat &charFormat)
    self.uglySide.call(
        'ritual_ZN18QTextCursorPrivate11insertBlockERK16QTextBlockFormatRK1'
        '5QTextCharFormat',
        self._valueOf(format), self._valueOf(charFormat),
    )

  @overload(QTextCursor.MoveOperation)
  @overload(QTextCursor.MoveOperation, QTextCursor.MoveMode)
  def movePosition(
      self,
      op: QTextCursor.MoveOperation,
      mode: QTextCursor.MoveMode = QTextCursor.MoveMode.MoveAnchor,
  ) -> bool:
    """
    Calls Qt's 'bool
    QTextCursorPrivate::movePosition(QTextCursor::MoveOperation op,
    QTextCursor::MoveMode mode)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qtextcursorprivate.html#movePosition

    Parameters
    ----------

    op : QTextCursor.MoveOperation
      Passed on as its number.

    mode : QTextCursor.MoveMode
      Passed on as its number. May be left out, as in Qt: it is then
      QTextCursor.MoveMode.MoveAnchor.
    """
    #  bool QTextCursorPrivate::movePosition(QTextCursor::MoveOperation op,
    #      QTextCursor::MoveMode mode)
    return self.uglySide.call(
        'ritual_ZN18QTextCursorPrivate12movePositionEN11QTextCursor13MoveOp'
        'erationENS0_8MoveModeE',
        op.value, mode.value,
    )

  def selectedTableCells(self) -> Tuple[int, int, int, int]:
    """
    Calls Qt's 'void QTextCursorPrivate::selectedTableCells(int *firstRow,
    int *numRows, int *firstColumn, int *numColumns) const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qtextcursorprivate.html#selectedTableCells

    Returns
    -------

    Tuple[int, int, int, int]
      What Qt left in 'firstRow', 'numRows', 'firstColumn' and 'numColumns',
      in that order.
    """
    #  void QTextCursorPrivate::selectedTableCells(int *firstRow, int
    #      *numRows, int *firstColumn, int *numColumns) const
    firstRow = ctypes.c_int()
    numRows = ctypes.c_int()
    firstColumn = ctypes.c_int()
    numColumns = ctypes.c_int()
    self.uglySide.call(
        'ritual_ZNK18QTextCursorPrivate18selectedTableCellsEPiS0_S0_S0_',
        ctypes.addressof(firstRow), ctypes.addressof(numRows),
        ctypes.addressof(firstColumn), ctypes.addressof(numColumns),
    )
    return firstRow.value, numRows.value, firstColumn.value, numColumns.value

  @overload(int, int)
  def aboutToRemoveCell(self, from_: int, to: int) -> None:
    """
    Calls Qt's 'void QTextCursorPrivate::aboutToRemoveCell(int from, int
    to)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qtextcursorprivate.html#aboutToRemoveCell

    Parameters
    ----------

    from_ : int
      Passed on as it is.

    to : int
      Passed on as it is.
    """
    #  void QTextCursorPrivate::aboutToRemoveCell(int from, int to)
    self.uglySide.call(
        'ritual_ZN18QTextCursorPrivate17aboutToRemoveCellEii', from_, to,
    )


#  Qt's 'QSet<QTextCursorPrivate *>': the set of QTextCursorPrivate, which
#  'QSet[QTextCursorPrivate]' gives. It is made here, so that there is one as
#  soon as there can be a QTextCursorPrivate.
QSet.createSpecialization(
    QTextCursorPrivate, 'address',
    make='ritual_qset_make_QTextCursorPrivate_ptr',
    add='ritual_qset_add_QTextCursorPrivate_ptr',
    size='ritual_qset_size_QTextCursorPrivate_ptr',
    at='ritual_qset_at_QTextCursorPrivate_ptr',
    drop='ritual_qset_drop_QTextCursorPrivate_ptr',
)
