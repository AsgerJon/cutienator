"""
QToolBarAreaLayoutInfo binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtWidgets/6.12.0/QtWidgets/private/qtoolbararealayout_p.h, Qt 6.12.0.
#  Changes made here are lost.
#
#  Qt means QToolBarAreaLayoutInfo to be private: it declares the class in a
#  header it calls private. cutienator does not care. Qt hands objects of the
#  class out all the same, and a class we are handed is a class we have.
from __future__ import annotations

import ctypes
from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.waitaminute import TypeException

from ..cute import CuteMixin, MetaCute, WAIT
from ..occult import Rituals
from ..QtCore import Qt, QInternal, QList

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Never, Optional, Tuple

  from ..QtCore import QPoint, QRect, QSize
  from . import QLayoutItem, QToolBar
else:
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  QLayoutItem = WAIT['QLayoutItem']
  QPoint = WAIT['QPoint']
  QToolBar = WAIT['QToolBar']

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class QToolBarAreaLayoutInfo(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's QToolBarAreaLayoutInfo: a plain Python object
  standing in front of one C++ QToolBarAreaLayoutInfo.

  C++ hands a QToolBarAreaLayoutInfo around as a copy, so every C++
  QToolBarAreaLayoutInfo behind a cute one is Python's own: it is removed, by
  the ritual named in '__delete_ritual__', when the cute object goes.

  What exists
  -----------

  Every function of Qt's QToolBarAreaLayoutInfo that has a ritual and that
  Python can call so far, 12 names in all: 'sizeHint', 'minimumSize',
  'insertToolBar', 'insertItem', 'removeToolBar', 'insertToolBarBreak',
  'removeToolBarBreak', 'gapIndex', 'insertGap', 'clear', 'itemRect',
  'distance'. It can be made from Python, in 2 ways; see '__init__'. The data
  members of Qt's QToolBarAreaLayoutInfo that Python can read are attributes,
  5 in all: 'lines', 'rect', 'o', 'dockPos', 'dirty'; see the section
  'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QToolBarAreaLayoutInfo::~QToolBarAreaLayoutInfo()': the destructor:
    Python removes its C++ QToolBarAreaLayoutInfo by it, and has no other use
    for it.

  What has no ritual
  ------------------

  2 of the 17 functions Qt declares: 2 leans on 'QToolBarLayout.

  What to expect
  --------------

  - The C++ QToolBarAreaLayoutInfo is created at the first use, not by
    'QToolBarAreaLayoutInfo(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a QToolBarAreaLayoutInfo back gives a copy the ritual
    made for Python, in a new cute QToolBarAreaLayoutInfo.
  - Each name of Qt's QToolBarAreaLayoutInfo that has no cute function yet,
    'fitLayout', 'moveToolBar', holds a function that raises
    'NotImplementedError', and its docstring says why.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QToolBarAreaLayoutInfo'

  #  What C++ makes a QToolBarAreaLayoutInfo of, unasked, where a
  #  QToolBarAreaLayoutInfo is taken: the one argument of each constructor Qt
  #  does not declare 'explicit'. A call given one of these where a
  #  QToolBarAreaLayoutInfo is taken makes one of it; see 'CuteSpace'.
  __implicit_from__ = ('QInternal.DockPosition',)

  #  Qt's '~QToolBarAreaLayoutInfo()'. Naming it makes this a value class:
  #  Python owns every C++ QToolBarAreaLayoutInfo behind a cute one, and
  #  removes it by this ritual.
  __delete_ritual__ = 'ritual_ZN22QToolBarAreaLayoutInfoD1Ev'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QToolBarAreaLayoutInfo, each read and written
  #  by rituals of its own. A member that is a value of a class is read in
  #  place: what reading it gives stands for the member itself, so a change
  #  made through it changes this object, as in C++. One that cannot be
  #  changed has no function writing it, and writing it is refused.
  lines = Field()
  rect = Field()
  o = Field()
  dockPos = Field()
  dirty = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @lines.GET
  def _getLines(self) -> QList[QToolBarAreaLayoutLine]:
    """
    Reads Qt's data member 'QList<QToolBarAreaLayoutLine>
    QToolBarAreaLayoutInfo::lines' in place: what it gives stands for the
    member itself, and a change made through it changes this
    QToolBarAreaLayoutInfo. It keeps this object alive while it is held.
    """
    #  reads the data member QList<QToolBarAreaLayoutLine>
    #      QToolBarAreaLayoutInfo::lines
    address = self.uglySide.call('ritual_get_22QToolBarAreaLayoutInfo5lines')
    from . import QToolBarAreaLayoutLine
    return QList[QToolBarAreaLayoutLine]._cuteInside(address, self)

  @rect.GET
  def _getRect(self) -> QRect:
    """
    Reads Qt's data member 'QRect QToolBarAreaLayoutInfo::rect' in place:
    what it gives stands for the member itself, and a change made through it
    changes this QToolBarAreaLayoutInfo. It keeps this object alive while it
    is held.
    """
    #  reads the data member QRect QToolBarAreaLayoutInfo::rect
    address = self.uglySide.call('ritual_get_22QToolBarAreaLayoutInfo4rect')
    from ..QtCore import QRect
    return QRect._cuteInside(address, self)

  @o.GET
  def _getO(self) -> Qt.Orientation:
    """
    Reads Qt's data member 'Qt::Orientation QToolBarAreaLayoutInfo::o'.
    """
    #  reads the data member Qt::Orientation QToolBarAreaLayoutInfo::o
    return Qt.Orientation(self.uglySide.call(
        'ritual_get_22QToolBarAreaLayoutInfo1o',
    ))

  @dockPos.GET
  def _getDockPos(self) -> QInternal.DockPosition:
    """
    Reads Qt's data member 'QInternal::DockPosition
    QToolBarAreaLayoutInfo::dockPos'.
    """
    #  reads the data member QInternal::DockPosition
    #      QToolBarAreaLayoutInfo::dockPos
    return QInternal.DockPosition(self.uglySide.call(
        'ritual_get_22QToolBarAreaLayoutInfo7dockPos',
    ))

  @dirty.GET
  def _getDirty(self) -> bool:
    """
    Reads Qt's data member 'bool QToolBarAreaLayoutInfo::dirty'.
    """
    #  reads the data member bool QToolBarAreaLayoutInfo::dirty
    return self.uglySide.call('ritual_get_22QToolBarAreaLayoutInfo5dirty')

  def sizeHint(self) -> QSize:
    """
    Calls Qt's 'QSize QToolBarAreaLayoutInfo::sizeHint() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qtoolbararealayoutinfo.html#sizeHint

    Returns
    -------

    QSize
      A new cute QSize around the copy Qt gave back. Python owns it.
    """
    #  QSize QToolBarAreaLayoutInfo::sizeHint() const
    address = self.uglySide.call(
        'ritual_ZNK22QToolBarAreaLayoutInfo8sizeHintEv',
    )
    from ..QtCore import QSize
    return QSize._cuteOwning(address)

  def minimumSize(self) -> QSize:
    """
    Calls Qt's 'QSize QToolBarAreaLayoutInfo::minimumSize() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qtoolbararealayoutinfo.html#minimumSize

    Returns
    -------

    QSize
      A new cute QSize around the copy Qt gave back. Python owns it.
    """
    #  QSize QToolBarAreaLayoutInfo::minimumSize() const
    address = self.uglySide.call(
        'ritual_ZNK22QToolBarAreaLayoutInfo11minimumSizeEv',
    )
    from ..QtCore import QSize
    return QSize._cuteOwning(address)

  @overload(QPoint)
  def gapIndex(self, pos: QPoint) -> Tuple[QList[int], int]:
    """
    Calls Qt's 'QList<int> QToolBarAreaLayoutInfo::gapIndex(const QPoint
    &pos, int *maxDistance) const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qtoolbararealayoutinfo.html#gapIndex

    Parameters
    ----------

    pos : QPoint
      Passed on as a value: Qt reads the C++ QPoint, which stays Python's
      own.

    Returns
    -------

    Tuple[QList[int], int]
      A new cute list around the copy Qt gave back. Python owns it. Then what
      Qt left in 'maxDistance'.
    """
    #  QList<int> QToolBarAreaLayoutInfo::gapIndex(const QPoint &pos, int
    #      *maxDistance) const
    maxDistance = ctypes.c_int()
    address = self.uglySide.call(
        'ritual_ZNK22QToolBarAreaLayoutInfo8gapIndexERK6QPointPi',
        self._valueOf(pos), ctypes.addressof(maxDistance),
    )
    given = QList[int]._cuteOwning(address)
    return given, maxDistance.value

  @overload(QList[int])
  def itemRect(self, path: QList[int]) -> QRect:
    """
    Calls Qt's 'QRect QToolBarAreaLayoutInfo::itemRect(const QList<int>
    &path) const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qtoolbararealayoutinfo.html#itemRect

    Parameters
    ----------

    path : QList[int]
      Passed on as a list of Qt: Qt reads the C++ list, which stays Python's
      own. A list or tuple of Python is made into one first, and refused when
      an element does not fit.

    Returns
    -------

    QRect
      A new cute QRect around the copy Qt gave back. Python owns it.
    """
    #  QRect QToolBarAreaLayoutInfo::itemRect(const QList<int> &path) const
    address = self.uglySide.call(
        'ritual_ZNK22QToolBarAreaLayoutInfo8itemRectERK5QListIiE',
        self._valueOf(path),
    )
    from ..QtCore import QRect
    return QRect._cuteOwning(address)

  @overload(QPoint)
  def distance(self, pos: QPoint) -> int:
    """
    Calls Qt's 'int QToolBarAreaLayoutInfo::distance(const QPoint &pos)
    const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qtoolbararealayoutinfo.html#distance

    Parameters
    ----------

    pos : QPoint
      Passed on as a value: Qt reads the C++ QPoint, which stays Python's
      own.
    """
    #  int QToolBarAreaLayoutInfo::distance(const QPoint &pos) const
    return self.uglySide.call(
        'ritual_ZNK22QToolBarAreaLayoutInfo8distanceERK6QPoint',
        self._valueOf(pos),
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @lines.SET
  def _setLines(self, value: QList[QToolBarAreaLayoutLine]) -> None:
    """
    Writes Qt's data member 'QList<QToolBarAreaLayoutLine>
    QToolBarAreaLayoutInfo::lines'. Anything but what the member holds is
    refused with 'TypeException'.
    """
    from . import QToolBarAreaLayoutLine
    if isinstance(value, (list, tuple)):
      value = QList[QToolBarAreaLayoutLine](value)
    if not isinstance(value, QList[QToolBarAreaLayoutLine]):
      raise TypeException('lines', value, QList[QToolBarAreaLayoutLine])
    #  writes the data member QList<QToolBarAreaLayoutLine>
    #      QToolBarAreaLayoutInfo::lines
    self.uglySide.call(
        'ritual_set_22QToolBarAreaLayoutInfo5lines', self._valueOf(value),
    )

  @rect.SET
  def _setRect(self, value: QRect) -> None:
    """
    Writes Qt's data member 'QRect QToolBarAreaLayoutInfo::rect'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    from ..QtCore import QRect
    if not isinstance(value, QRect):
      raise TypeException('rect', value, QRect)
    #  writes the data member QRect QToolBarAreaLayoutInfo::rect
    self.uglySide.call(
        'ritual_set_22QToolBarAreaLayoutInfo4rect', self._valueOf(value),
    )

  @o.SET
  def _setO(self, value: Qt.Orientation) -> None:
    """
    Writes Qt's data member 'Qt::Orientation QToolBarAreaLayoutInfo::o'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, Qt.Orientation):
      raise TypeException('o', value, Qt.Orientation)
    #  writes the data member Qt::Orientation QToolBarAreaLayoutInfo::o
    self.uglySide.call('ritual_set_22QToolBarAreaLayoutInfo1o', value.value)

  @dockPos.SET
  def _setDockPos(self, value: QInternal.DockPosition) -> None:
    """
    Writes Qt's data member 'QInternal::DockPosition
    QToolBarAreaLayoutInfo::dockPos'. Anything but what the member holds is
    refused with 'TypeException'.
    """
    if not isinstance(value, QInternal.DockPosition):
      raise TypeException('dockPos', value, QInternal.DockPosition)
    #  writes the data member QInternal::DockPosition
    #      QToolBarAreaLayoutInfo::dockPos
    self.uglySide.call(
        'ritual_set_22QToolBarAreaLayoutInfo7dockPos', value.value,
    )

  @dirty.SET
  def _setDirty(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool QToolBarAreaLayoutInfo::dirty'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('dirty', value, bool)
    #  writes the data member bool QToolBarAreaLayoutInfo::dirty
    self.uglySide.call('ritual_set_22QToolBarAreaLayoutInfo5dirty', value)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __copy__(self) -> QToolBarAreaLayoutInfo:
    """
    Gives a new QToolBarAreaLayoutInfo made by Qt's copy constructor: a C++
    QToolBarAreaLayoutInfo of its own, which Python owns, holding what this
    one holds.
    """
    return QToolBarAreaLayoutInfo(self)

  def __deepcopy__(self, memo: dict) -> QToolBarAreaLayoutInfo:
    """As '__copy__': C++ copies a QToolBarAreaLayoutInfo whole."""
    return QToolBarAreaLayoutInfo(self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload()
  @overload(QInternal.DockPosition)
  def __init__(
      self,
      pos: QInternal.DockPosition = QInternal.DockPosition.TopDock,
  ) -> None:
    """
    Notes what was given, for Qt's
    'QToolBarAreaLayoutInfo::QToolBarAreaLayoutInfo(QInternal::DockPosition
    pos)', which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qtoolbararealayoutinfo.html#QToolBarAreaLayoutInfo

    Parameters
    ----------

    pos : QInternal.DockPosition
      Passed on as its number. May be left out, as in Qt: it is then
      QInternal.DockPosition.TopDock.
    """
    #  QToolBarAreaLayoutInfo::QToolBarAreaLayoutInfo(QInternal::DockPosition
    #      pos)
    self._noteCreation(QToolBarAreaLayoutInfo, lambda: Rituals.callFrom(
        'QtWidgets',
        'ritual_ZN22QToolBarAreaLayoutInfoC1EN9QInternal12DockPositionE',
        pos.value,
    ))

  @overload(THIS)
  def __init__(self, other: QToolBarAreaLayoutInfo) -> None:
    """
    Notes what was given, for Qt's
    'QToolBarAreaLayoutInfo::QToolBarAreaLayoutInfo(const
    QToolBarAreaLayoutInfo &other)', which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qtoolbararealayoutinfo.html#QToolBarAreaLayoutInfo

    Parameters
    ----------

    other : QToolBarAreaLayoutInfo
      Passed on as a value: Qt reads the C++ QToolBarAreaLayoutInfo, which
      stays Python's own.
    """
    #  QToolBarAreaLayoutInfo::QToolBarAreaLayoutInfo(const
    #      QToolBarAreaLayoutInfo &other)
    self._noteCreation(QToolBarAreaLayoutInfo, lambda: Rituals.callFrom(
        'QtWidgets', 'ritual_ZN22QToolBarAreaLayoutInfoC1ERKS_',
        self._valueOf(other),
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

  @overload(QToolBar, QToolBar)
  @overload(QToolBar, NoneType)
  @overload(NoneType, QToolBar)
  @overload(NoneType, NoneType)
  def insertToolBar(
      self,
      before: Optional[QToolBar],
      toolBar: Optional[QToolBar],
  ) -> Optional[QLayoutItem]:
    """
    Calls Qt's 'QLayoutItem *QToolBarAreaLayoutInfo::insertToolBar(QToolBar
    *before, QToolBar *toolBar)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qtoolbararealayoutinfo.html#insertToolBar

    Parameters
    ----------

    before : Optional[QToolBar]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    toolBar : Optional[QToolBar]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    Returns
    -------

    Optional[QLayoutItem]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QLayoutItem *QToolBarAreaLayoutInfo::insertToolBar(QToolBar *before,
    #      QToolBar *toolBar)
    address = self.uglySide.call(
        'ritual_ZN22QToolBarAreaLayoutInfo13insertToolBarEP8QToolBarS1_',
        self._addressOf(before), self._addressOf(toolBar),
    )
    from . import QLayoutItem
    return QLayoutItem._cuteAt(address)

  @overload(QToolBar, QLayoutItem)
  @overload(QToolBar, NoneType)
  @overload(NoneType, QLayoutItem)
  @overload(NoneType, NoneType)
  def insertItem(
      self,
      before: Optional[QToolBar],
      item: Optional[QLayoutItem],
  ) -> None:
    """
    Calls Qt's 'void QToolBarAreaLayoutInfo::insertItem(QToolBar *before,
    QLayoutItem *item)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qtoolbararealayoutinfo.html#insertItem

    Parameters
    ----------

    before : Optional[QToolBar]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    item : Optional[QLayoutItem]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QToolBarAreaLayoutInfo::insertItem(QToolBar *before, QLayoutItem
    #      *item)
    self.uglySide.call(
        'ritual_ZN22QToolBarAreaLayoutInfo10insertItemEP8QToolBarP11QLayout'
        'Item',
        self._addressOf(before), self._addressOf(item, 'QLayoutItem'),
    )

  @overload(QToolBar)
  @overload(NoneType)
  def removeToolBar(self, toolBar: Optional[QToolBar]) -> None:
    """
    Calls Qt's 'void QToolBarAreaLayoutInfo::removeToolBar(QToolBar
    *toolBar)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qtoolbararealayoutinfo.html#removeToolBar

    Parameters
    ----------

    toolBar : Optional[QToolBar]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QToolBarAreaLayoutInfo::removeToolBar(QToolBar *toolBar)
    self.uglySide.call(
        'ritual_ZN22QToolBarAreaLayoutInfo13removeToolBarEP8QToolBar',
        self._addressOf(toolBar),
    )

  @overload(QToolBar)
  @overload(NoneType)
  def insertToolBarBreak(self, before: Optional[QToolBar]) -> None:
    """
    Calls Qt's 'void QToolBarAreaLayoutInfo::insertToolBarBreak(QToolBar
    *before)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qtoolbararealayoutinfo.html#insertToolBarBreak

    Parameters
    ----------

    before : Optional[QToolBar]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QToolBarAreaLayoutInfo::insertToolBarBreak(QToolBar *before)
    self.uglySide.call(
        'ritual_ZN22QToolBarAreaLayoutInfo18insertToolBarBreakEP8QToolBar',
        self._addressOf(before),
    )

  @overload(QToolBar)
  @overload(NoneType)
  def removeToolBarBreak(self, before: Optional[QToolBar]) -> None:
    """
    Calls Qt's 'void QToolBarAreaLayoutInfo::removeToolBarBreak(QToolBar
    *before)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qtoolbararealayoutinfo.html#removeToolBarBreak

    Parameters
    ----------

    before : Optional[QToolBar]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QToolBarAreaLayoutInfo::removeToolBarBreak(QToolBar *before)
    self.uglySide.call(
        'ritual_ZN22QToolBarAreaLayoutInfo18removeToolBarBreakEP8QToolBar',
        self._addressOf(before),
    )

  @overload(QList[int], QLayoutItem)
  @overload(QList[int], NoneType)
  def insertGap(self, path: QList[int], item: Optional[QLayoutItem]) -> bool:
    """
    Calls Qt's 'bool QToolBarAreaLayoutInfo::insertGap(const QList<int>
    &path, QLayoutItem *item)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qtoolbararealayoutinfo.html#insertGap

    Parameters
    ----------

    path : QList[int]
      Passed on as a list of Qt: Qt reads the C++ list, which stays Python's
      own. A list or tuple of Python is made into one first, and refused when
      an element does not fit.

    item : Optional[QLayoutItem]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  bool QToolBarAreaLayoutInfo::insertGap(const QList<int> &path,
    #      QLayoutItem *item)
    return self.uglySide.call(
        'ritual_ZN22QToolBarAreaLayoutInfo9insertGapERK5QListIiEP11QLayoutI'
        'tem',
        self._valueOf(path), self._addressOf(item, 'QLayoutItem'),
    )

  def clear(self) -> None:
    """
    Calls Qt's 'void QToolBarAreaLayoutInfo::clear()'.

    Qt's own words: https://doc.qt.io/qt-6/qtoolbararealayoutinfo.html#clear
    """
    #  void QToolBarAreaLayoutInfo::clear()
    self.uglySide.call('ritual_ZN22QToolBarAreaLayoutInfo5clearEv')

  @staticmethod
  def fitLayout(*__, **_) -> Never:
    """
    Qt's 'void QToolBarAreaLayoutInfo::fitLayout()': leans on
    'QToolBarLayout::staticMetaObject', which Qt's source does not mark for
    use from outside Qt and has no code for that could be taken.
    """
    raise NotImplementedError(
        "'QToolBarAreaLayoutInfo.fitLayout' has no cute function yet. Qt's "
        "'void QToolBarAreaLayoutInfo::fitLayout()': leans on "
        "'QToolBarLayout::staticMetaObject', which Qt's source does not "
        "mark for use from outside Qt and has no code for that could be "
        "taken.")

  @staticmethod
  def moveToolBar(*__, **_) -> Never:
    """
    Qt's 'void QToolBarAreaLayoutInfo::moveToolBar(QToolBar *toolbar, int
    pos)': leans on 'QToolBarLayout::staticMetaObject', which Qt's source
    does not mark for use from outside Qt and has no code for that could be
    taken.
    """
    raise NotImplementedError(
        "'QToolBarAreaLayoutInfo.moveToolBar' has no cute function yet. "
        "Qt's 'void QToolBarAreaLayoutInfo::moveToolBar(QToolBar *toolbar, "
        "int pos)': leans on 'QToolBarLayout::staticMetaObject', which Qt's "
        "source does not mark for use from outside Qt and has no code for "
        "that could be taken.")
