"""
QTextCopyHelper binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtGui/6.12.0/QtGui/private/qtextdocumentfragment_p.h, Qt 6.12.0. Changes
#  made here are lost.
#
#  Qt means QTextCopyHelper to be private: it declares the class in a header
#  it calls private. cutienator does not care. Qt hands objects of the class
#  out all the same, and a class we are handed is a class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.waitaminute import TypeException

from ..cute import CuteMixin, MetaCute, WAIT
from ..occult import Rituals

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Optional

  from . import QTextFormat
else:
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  QTextFormat = WAIT['QTextFormat']

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class QTextCopyHelper(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's QTextCopyHelper: a plain Python object standing in
  front of one C++ QTextCopyHelper.

  C++ hands a QTextCopyHelper around as a copy, so every C++ QTextCopyHelper
  behind a cute one is Python's own: it is removed, by the ritual named in
  '__delete_ritual__', when the cute object goes.

  What exists
  -----------

  Every function of Qt's QTextCopyHelper that has a ritual and that Python
  can call so far, 5 names in all: 'copy', 'appendFragments',
  'appendFragment', 'convertFormatIndex', 'convertFormat'. It can be made
  from Python, in 1 way; see '__init__'. The data members of Qt's
  QTextCopyHelper that Python can read are attributes, 8 in all: 'insertPos',
  'forceCharFormat', 'primaryCharFormatIndex', 'cursor', 'dst', 'src',
  'formatCollection', 'originalText'; see the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QTextCopyHelper::~QTextCopyHelper()': the destructor: Python
    removes its C++ QTextCopyHelper by it, and has no other use for it.

  What has no ritual
  ------------------

  1 of the 9 functions Qt declares: 1 cannot be called and cannot be called
  through the meta-object and cannot be copied.

  What to expect
  --------------

  - The C++ QTextCopyHelper is created at the first use, not by
    'QTextCopyHelper(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a QTextCopyHelper back gives a copy the ritual made for
    Python, in a new cute QTextCopyHelper.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QTextCopyHelper'

  #  Qt's '~QTextCopyHelper()'. Naming it makes this a value class: Python
  #  owns every C++ QTextCopyHelper behind a cute one, and removes it by this
  #  ritual.
  __delete_ritual__ = 'ritual_ZN15QTextCopyHelperD1Ev'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QTextCopyHelper, each read and written by
  #  rituals of its own. A member that is a value of a class is read in
  #  place: what reading it gives stands for the member itself, so a change
  #  made through it changes this object, as in C++. One that cannot be
  #  changed has no function writing it, and writing it is refused.
  insertPos = Field()
  forceCharFormat = Field()
  primaryCharFormatIndex = Field()
  cursor = Field()
  dst = Field()
  src = Field()
  formatCollection = Field()
  originalText = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @insertPos.GET
  def _getInsertPos(self) -> int:
    """
    Reads Qt's data member 'int QTextCopyHelper::insertPos'.
    """
    #  reads the data member int QTextCopyHelper::insertPos
    return self.uglySide.call('ritual_get_15QTextCopyHelper9insertPos')

  @forceCharFormat.GET
  def _getForceCharFormat(self) -> bool:
    """
    Reads Qt's data member 'bool QTextCopyHelper::forceCharFormat'.
    """
    #  reads the data member bool QTextCopyHelper::forceCharFormat
    return self.uglySide.call(
        'ritual_get_15QTextCopyHelper15forceCharFormat',
    )

  @primaryCharFormatIndex.GET
  def _getPrimaryCharFormatIndex(self) -> int:
    """
    Reads Qt's data member 'int QTextCopyHelper::primaryCharFormatIndex'.
    """
    #  reads the data member int QTextCopyHelper::primaryCharFormatIndex
    return self.uglySide.call(
        'ritual_get_15QTextCopyHelper22primaryCharFormatIndex',
    )

  @cursor.GET
  def _getCursor(self) -> QTextCursor:
    """
    Reads Qt's data member 'QTextCursor QTextCopyHelper::cursor' in place:
    what it gives stands for the member itself, and a change made through it
    changes this QTextCopyHelper. It keeps this object alive while it is
    held.
    """
    #  reads the data member QTextCursor QTextCopyHelper::cursor
    address = self.uglySide.call('ritual_get_15QTextCopyHelper6cursor')
    from . import QTextCursor
    return QTextCursor._cuteInside(address, self)

  @dst.GET
  def _getDst(self) -> Optional[QTextDocumentPrivate]:
    """
    Reads Qt's data member 'QTextDocumentPrivate * QTextCopyHelper::dst'.
    """
    #  reads the data member QTextDocumentPrivate * QTextCopyHelper::dst
    address = self.uglySide.call('ritual_get_15QTextCopyHelper3dst')
    from . import QTextDocumentPrivate
    return QTextDocumentPrivate._cuteAt(address)

  @src.GET
  def _getSrc(self) -> Optional[QTextDocumentPrivate]:
    """
    Reads Qt's data member 'QTextDocumentPrivate * QTextCopyHelper::src'.
    """
    #  reads the data member QTextDocumentPrivate * QTextCopyHelper::src
    address = self.uglySide.call('ritual_get_15QTextCopyHelper3src')
    from . import QTextDocumentPrivate
    return QTextDocumentPrivate._cuteAt(address)

  @formatCollection.GET
  def _getFormatCollection(self) -> Optional[QTextFormatCollection]:
    """
    Reads Qt's data member 'QTextFormatCollection &
    QTextCopyHelper::formatCollection'.
    """
    #  reads the data member QTextFormatCollection &
    #      QTextCopyHelper::formatCollection
    address = self.uglySide.call(
        'ritual_get_15QTextCopyHelper16formatCollection',
    )
    from . import QTextFormatCollection
    return QTextFormatCollection._cuteAt(address)

  @originalText.GET
  def _getOriginalText(self) -> str:
    """
    Reads Qt's data member 'QString QTextCopyHelper::originalText'.
    """
    #  reads the data member const QString QTextCopyHelper::originalText
    return self.uglySide.call('ritual_get_15QTextCopyHelper12originalText')

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @insertPos.SET
  def _setInsertPos(self, value: int) -> None:
    """
    Writes Qt's data member 'int QTextCopyHelper::insertPos'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('insertPos', value, int)
    #  writes the data member int QTextCopyHelper::insertPos
    self.uglySide.call('ritual_set_15QTextCopyHelper9insertPos', value)

  @forceCharFormat.SET
  def _setForceCharFormat(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool QTextCopyHelper::forceCharFormat'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('forceCharFormat', value, bool)
    #  writes the data member bool QTextCopyHelper::forceCharFormat
    self.uglySide.call(
        'ritual_set_15QTextCopyHelper15forceCharFormat', value,
    )

  @primaryCharFormatIndex.SET
  def _setPrimaryCharFormatIndex(self, value: int) -> None:
    """
    Writes Qt's data member 'int QTextCopyHelper::primaryCharFormatIndex'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('primaryCharFormatIndex', value, int)
    #  writes the data member int QTextCopyHelper::primaryCharFormatIndex
    self.uglySide.call(
        'ritual_set_15QTextCopyHelper22primaryCharFormatIndex', value,
    )

  @cursor.SET
  def _setCursor(self, value: QTextCursor) -> None:
    """
    Writes Qt's data member 'QTextCursor QTextCopyHelper::cursor'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    from . import QTextCursor
    if not isinstance(value, QTextCursor):
      raise TypeException('cursor', value, QTextCursor)
    #  writes the data member QTextCursor QTextCopyHelper::cursor
    self.uglySide.call(
        'ritual_set_15QTextCopyHelper6cursor', self._valueOf(value),
    )

  @dst.SET
  def _setDst(self, value: QTextDocumentPrivate) -> None:
    """
    Writes Qt's data member 'QTextDocumentPrivate * QTextCopyHelper::dst'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    from . import QTextDocumentPrivate
    if not isinstance(value, (QTextDocumentPrivate, NoneType)):
      raise TypeException('dst', value, QTextDocumentPrivate, NoneType)
    #  writes the data member QTextDocumentPrivate * QTextCopyHelper::dst
    self.uglySide.call(
        'ritual_set_15QTextCopyHelper3dst', self._addressOf(value),
    )

  @src.SET
  def _setSrc(self, value: QTextDocumentPrivate) -> None:
    """
    Writes Qt's data member 'QTextDocumentPrivate * QTextCopyHelper::src'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    from . import QTextDocumentPrivate
    if not isinstance(value, (QTextDocumentPrivate, NoneType)):
      raise TypeException('src', value, QTextDocumentPrivate, NoneType)
    #  writes the data member QTextDocumentPrivate * QTextCopyHelper::src
    self.uglySide.call(
        'ritual_set_15QTextCopyHelper3src', self._addressOf(value),
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __copy__(self) -> QTextCopyHelper:
    """
    Gives a new QTextCopyHelper made by Qt's copy constructor: a C++
    QTextCopyHelper of its own, which Python owns, holding what this one
    holds.
    """
    return QTextCopyHelper(self)

  def __deepcopy__(self, memo: dict) -> QTextCopyHelper:
    """As '__copy__': C++ copies a QTextCopyHelper whole."""
    return QTextCopyHelper(self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload(THIS)
  def __init__(self, other: QTextCopyHelper) -> None:
    """
    Notes what was given, for Qt's 'QTextCopyHelper::QTextCopyHelper(const
    QTextCopyHelper &other)', which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qtextcopyhelper.html#QTextCopyHelper

    Parameters
    ----------

    other : QTextCopyHelper
      Passed on as a value: Qt reads the C++ QTextCopyHelper, which stays
      Python's own.
    """
    #  QTextCopyHelper::QTextCopyHelper(const QTextCopyHelper &other)
    self._noteCreation(QTextCopyHelper, lambda: Rituals.callFrom(
        'QtGui', 'ritual_ZN15QTextCopyHelperC1ERKS_', self._valueOf(other),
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

  def copy(self) -> None:
    """
    Calls Qt's 'void QTextCopyHelper::copy()'.

    Qt's own words: https://doc.qt.io/qt-6/qtextcopyhelper.html#copy
    """
    #  void QTextCopyHelper::copy()
    self.uglySide.call('ritual_ZN15QTextCopyHelper4copyEv')

  @overload(int, int)
  def appendFragments(self, pos: int, endPos: int) -> None:
    """
    Calls Qt's 'void QTextCopyHelper::appendFragments(int pos, int endPos)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qtextcopyhelper.html#appendFragments

    Parameters
    ----------

    pos : int
      Passed on as it is.

    endPos : int
      Passed on as it is.
    """
    #  void QTextCopyHelper::appendFragments(int pos, int endPos)
    self.uglySide.call(
        'ritual_ZN15QTextCopyHelper15appendFragmentsEii', pos, endPos,
    )

  @overload(int, int)
  @overload(int, int, int)
  def appendFragment(
      self,
      pos: int,
      endPos: int,
      objectIndex: int = -1,
  ) -> int:
    """
    Calls Qt's 'int QTextCopyHelper::appendFragment(int pos, int endPos, int
    objectIndex)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qtextcopyhelper.html#appendFragment

    Parameters
    ----------

    pos : int
      Passed on as it is.

    endPos : int
      Passed on as it is.

    objectIndex : int
      Passed on as it is. May be left out, as in Qt: it is then -1.
    """
    #  int QTextCopyHelper::appendFragment(int pos, int endPos, int
    #      objectIndex)
    return self.uglySide.call(
        'ritual_ZN15QTextCopyHelper14appendFragmentEiii',
        pos, endPos, objectIndex,
    )

  @overload(QTextFormat)
  @overload(QTextFormat, int)
  def convertFormatIndex(
      self,
      oldFormat: QTextFormat,
      objectIndexToSet: int = -1,
  ) -> int:
    """
    Calls Qt's 'int QTextCopyHelper::convertFormatIndex(const QTextFormat
    &oldFormat, int objectIndexToSet)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qtextcopyhelper.html#convertFormatIndex

    Parameters
    ----------

    oldFormat : QTextFormat
      Passed on as a value: Qt reads the C++ QTextFormat, which stays
      Python's own.

    objectIndexToSet : int
      Passed on as it is. May be left out, as in Qt: it is then -1.
    """
    #  int QTextCopyHelper::convertFormatIndex(const QTextFormat &oldFormat,
    #      int objectIndexToSet)
    return self.uglySide.call(
        'ritual_ZN15QTextCopyHelper18convertFormatIndexERK11QTextFormati',
        self._valueOf(oldFormat), objectIndexToSet,
    )

  @overload(int)
  @overload(int, int)
  def convertFormatIndex(
      self,
      oldFormatIndex: int,
      objectIndexToSet: int = -1,
  ) -> int:
    """
    Calls Qt's 'int QTextCopyHelper::convertFormatIndex(int oldFormatIndex,
    int objectIndexToSet)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qtextcopyhelper.html#convertFormatIndex

    Parameters
    ----------

    oldFormatIndex : int
      Passed on as it is.

    objectIndexToSet : int
      Passed on as it is. May be left out, as in Qt: it is then -1.
    """
    #  int QTextCopyHelper::convertFormatIndex(int oldFormatIndex, int
    #      objectIndexToSet)
    return self.uglySide.call(
        'ritual_ZN15QTextCopyHelper18convertFormatIndexEii',
        oldFormatIndex, objectIndexToSet,
    )

  @overload(QTextFormat)
  def convertFormat(self, fmt: QTextFormat) -> QTextFormat:
    """
    Calls Qt's 'QTextFormat QTextCopyHelper::convertFormat(const QTextFormat
    &fmt)'.

    Qt's own words: https://doc.qt.io/qt-6/qtextcopyhelper.html#convertFormat

    Parameters
    ----------

    fmt : QTextFormat
      Passed on as a value: Qt reads the C++ QTextFormat, which stays
      Python's own.

    Returns
    -------

    QTextFormat
      A new cute QTextFormat around the copy Qt gave back. Python owns it.
    """
    #  QTextFormat QTextCopyHelper::convertFormat(const QTextFormat &fmt)
    address = self.uglySide.call(
        'ritual_ZN15QTextCopyHelper13convertFormatERK11QTextFormat',
        self._valueOf(fmt),
    )
    from . import QTextFormat
    return QTextFormat._cuteOwning(address)
