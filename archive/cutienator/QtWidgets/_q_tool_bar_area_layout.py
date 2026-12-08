"""
QToolBarAreaLayout binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtWidgets/6.12.0/QtWidgets/private/qtoolbararealayout_p.h, Qt 6.12.0.
#  Changes made here are lost.
#
#  Qt means QToolBarAreaLayout to be private: it declares the class in a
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
from ..QtCore import QInternal, QList

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Never, Optional, Tuple

  from ..QtCore import QDataStream, QPoint, QRect, QSize
  from . import QLayoutItem, QMainWindow, QStyleOptionToolBar, QToolBar
  from . import QToolBarAreaLayoutItem, QWidget
else:
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  QDataStream = WAIT['QDataStream']
  QLayoutItem = WAIT['QLayoutItem']
  QMainWindow = WAIT['QMainWindow']
  QPoint = WAIT['QPoint']
  QRect = WAIT['QRect']
  QSize = WAIT['QSize']
  QStyleOptionToolBar = WAIT['QStyleOptionToolBar']
  QToolBar = WAIT['QToolBar']
  QWidget = WAIT['QWidget']

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class QToolBarAreaLayout(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's QToolBarAreaLayout: a plain Python object standing in
  front of one C++ QToolBarAreaLayout.

  C++ hands a QToolBarAreaLayout around as a copy, so every C++
  QToolBarAreaLayout behind a cute one is Python's own: it is removed, by the
  ritual named in '__delete_ritual__', when the cute object goes.

  What exists
  -----------

  Every function of Qt's QToolBarAreaLayout that has a ritual and that Python
  can call so far, 29 names in all: 'minimumSize', 'rectHint', 'sizeHint',
  'itemAt', 'takeAt', 'deleteAllLayoutItems', 'insertToolBar',
  'removeToolBar', 'addToolBar', 'insertToolBarBreak', 'removeToolBarBreak',
  'addToolBarBreak', 'insertItem', 'findToolBar', 'toolBarBreak',
  'getStyleOptionInfo', 'indexOf', 'gapIndex', 'currentGapIndex',
  'insertGap', 'remove', 'clear', 'item', 'itemRect', 'plug', 'unplug',
  'saveState', 'restoreState', 'isEmpty'. It can be made from Python, in 2
  ways; see '__init__'. The data members of Qt's QToolBarAreaLayout that
  Python can read are attributes, 3 in all: 'rect', 'mainWindow', 'visible';
  see the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QToolBarAreaLayout::~QToolBarAreaLayout()': the destructor: Python
    removes its C++ QToolBarAreaLayout by it, and has no other use for it.

  What has no ritual
  ------------------

  3 of the 37 functions Qt declares: 2 leans on 'QToolBarLayout; 1 Qt's
  library has no name for it, and its code in Qt's source does not compile
  apart from its file.

  What to expect
  --------------

  - The C++ QToolBarAreaLayout is created at the first use, not by
    'QToolBarAreaLayout(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a QToolBarAreaLayout back gives a copy the ritual made
    for Python, in a new cute QToolBarAreaLayout.
  - Each name of Qt's QToolBarAreaLayout that has no cute function yet,
    'apply', 'fitLayout', 'moveToolBar', holds a function that raises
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
  __qt_class__ = 'QToolBarAreaLayout'

  #  What C++ makes a QToolBarAreaLayout of, unasked, where a
  #  QToolBarAreaLayout is taken: the one argument of each constructor Qt
  #  does not declare 'explicit'. A call given one of these where a
  #  QToolBarAreaLayout is taken makes one of it; see 'CuteSpace'.
  __implicit_from__ = ('QMainWindow',)

  #  Qt's '~QToolBarAreaLayout()'. Naming it makes this a value class: Python
  #  owns every C++ QToolBarAreaLayout behind a cute one, and removes it by
  #  this ritual.
  __delete_ritual__ = 'ritual_ZN18QToolBarAreaLayoutD1Ev'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QToolBarAreaLayout, each read and written by
  #  rituals of its own. A member that is a value of a class is read in
  #  place: what reading it gives stands for the member itself, so a change
  #  made through it changes this object, as in C++. One that cannot be
  #  changed has no function writing it, and writing it is refused.
  rect = Field()
  mainWindow = Field()
  visible = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @rect.GET
  def _getRect(self) -> QRect:
    """
    Reads Qt's data member 'QRect QToolBarAreaLayout::rect' in place: what it
    gives stands for the member itself, and a change made through it changes
    this QToolBarAreaLayout. It keeps this object alive while it is held.
    """
    #  reads the data member QRect QToolBarAreaLayout::rect
    address = self.uglySide.call('ritual_get_18QToolBarAreaLayout4rect')
    from ..QtCore import QRect
    return QRect._cuteInside(address, self)

  @mainWindow.GET
  def _getMainWindow(self) -> Optional[QMainWindow]:
    """
    Reads Qt's data member 'const QMainWindow *
    QToolBarAreaLayout::mainWindow'.
    """
    #  reads the data member const QMainWindow *
    #      QToolBarAreaLayout::mainWindow
    address = self.uglySide.call(
        'ritual_get_18QToolBarAreaLayout10mainWindow',
    )
    from . import QMainWindow
    return QMainWindow._cuteAt(address)

  @visible.GET
  def _getVisible(self) -> bool:
    """
    Reads Qt's data member 'bool QToolBarAreaLayout::visible'.
    """
    #  reads the data member bool QToolBarAreaLayout::visible
    return self.uglySide.call('ritual_get_18QToolBarAreaLayout7visible')

  @overload(QSize)
  def minimumSize(self, centerMin: QSize) -> QSize:
    """
    Calls Qt's 'QSize QToolBarAreaLayout::minimumSize(const QSize &centerMin)
    const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qtoolbararealayout.html#minimumSize

    Parameters
    ----------

    centerMin : QSize
      Passed on as a value: Qt reads the C++ QSize, which stays Python's own.

    Returns
    -------

    QSize
      A new cute QSize around the copy Qt gave back. Python owns it.
    """
    #  QSize QToolBarAreaLayout::minimumSize(const QSize &centerMin) const
    address = self.uglySide.call(
        'ritual_ZNK18QToolBarAreaLayout11minimumSizeERK5QSize',
        self._valueOf(centerMin),
    )
    from ..QtCore import QSize
    return QSize._cuteOwning(address)

  @overload(QRect)
  def rectHint(self, r: QRect) -> QRect:
    """
    Calls Qt's 'QRect QToolBarAreaLayout::rectHint(const QRect &r) const'.

    Qt's own words: https://doc.qt.io/qt-6/qtoolbararealayout.html#rectHint

    Parameters
    ----------

    r : QRect
      Passed on as a value: Qt reads the C++ QRect, which stays Python's own.

    Returns
    -------

    QRect
      A new cute QRect around the copy Qt gave back. Python owns it.
    """
    #  QRect QToolBarAreaLayout::rectHint(const QRect &r) const
    address = self.uglySide.call(
        'ritual_ZNK18QToolBarAreaLayout8rectHintERK5QRect', self._valueOf(r),
    )
    from ..QtCore import QRect
    return QRect._cuteOwning(address)

  @overload(QSize)
  def sizeHint(self, center: QSize) -> QSize:
    """
    Calls Qt's 'QSize QToolBarAreaLayout::sizeHint(const QSize &center)
    const'.

    Qt's own words: https://doc.qt.io/qt-6/qtoolbararealayout.html#sizeHint

    Parameters
    ----------

    center : QSize
      Passed on as a value: Qt reads the C++ QSize, which stays Python's own.

    Returns
    -------

    QSize
      A new cute QSize around the copy Qt gave back. Python owns it.
    """
    #  QSize QToolBarAreaLayout::sizeHint(const QSize &center) const
    address = self.uglySide.call(
        'ritual_ZNK18QToolBarAreaLayout8sizeHintERK5QSize',
        self._valueOf(center),
    )
    from ..QtCore import QSize
    return QSize._cuteOwning(address)

  @overload(int)
  def itemAt(self, index: int) -> Tuple[Optional[QLayoutItem], int]:
    """
    Calls Qt's 'QLayoutItem *QToolBarAreaLayout::itemAt(int *x, int index)
    const'.

    Qt's own words: https://doc.qt.io/qt-6/qtoolbararealayout.html#itemAt

    Parameters
    ----------

    index : int
      Passed on as it is.

    Returns
    -------

    Tuple[Optional[QLayoutItem], int]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object. Then what Qt left in 'x'.
    """
    #  QLayoutItem *QToolBarAreaLayout::itemAt(int *x, int index) const
    x = ctypes.c_int()
    address = self.uglySide.call(
        'ritual_ZNK18QToolBarAreaLayout6itemAtEPii',
        ctypes.addressof(x), index,
    )
    from . import QLayoutItem
    given = QLayoutItem._cuteAt(address)
    return given, x.value

  @overload(QToolBar)
  @overload(NoneType)
  def findToolBar(
      self,
      toolBar: Optional[QToolBar],
  ) -> Optional[QInternal.DockPosition]:
    """
    Calls Qt's 'std::optional<QInternal::DockPosition>
    QToolBarAreaLayout::findToolBar(const QToolBar *toolBar) const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qtoolbararealayout.html#findToolBar

    Parameters
    ----------

    toolBar : Optional[QToolBar]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    Returns
    -------

    Optional[QInternal.DockPosition]
      The member standing for the number Qt gave back. For a number Qt gives
      no name it is the member without a name that
      'QInternal.DockPosition(number)' gives. None where Qt gave back none.
    """
    #  std::optional<QInternal::DockPosition>
    #      QToolBarAreaLayout::findToolBar(const QToolBar *toolBar) const
    address = self.uglySide.call(
        'ritual_ZNK18QToolBarAreaLayout11findToolBarEPK8QToolBar',
        self._addressOf(toolBar),
    )
    if address is None:
      return None
    found = ctypes.c_longlong.from_address(address).value
    return QInternal.DockPosition(found)

  @overload(QToolBar)
  @overload(NoneType)
  def toolBarBreak(self, toolBar: Optional[QToolBar]) -> bool:
    """
    Calls Qt's 'bool QToolBarAreaLayout::toolBarBreak(QToolBar *toolBar)
    const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qtoolbararealayout.html#toolBarBreak

    Parameters
    ----------

    toolBar : Optional[QToolBar]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  bool QToolBarAreaLayout::toolBarBreak(QToolBar *toolBar) const
    return self.uglySide.call(
        'ritual_ZNK18QToolBarAreaLayout12toolBarBreakEP8QToolBar',
        self._addressOf(toolBar),
    )

  @overload(QWidget)
  @overload(NoneType)
  def indexOf(self, toolBar: Optional[QWidget]) -> QList[int]:
    """
    Calls Qt's 'QList<int> QToolBarAreaLayout::indexOf(QWidget *toolBar)
    const'.

    Qt's own words: https://doc.qt.io/qt-6/qtoolbararealayout.html#indexOf

    Parameters
    ----------

    toolBar : Optional[QWidget]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    Returns
    -------

    QList[int]
      A new cute list around the copy Qt gave back. Python owns it.
    """
    #  QList<int> QToolBarAreaLayout::indexOf(QWidget *toolBar) const
    address = self.uglySide.call(
        'ritual_ZNK18QToolBarAreaLayout7indexOfEP7QWidget',
        self._addressOf(toolBar),
    )
    return QList[int]._cuteOwning(address)

  @overload(QPoint)
  def gapIndex(self, pos: QPoint) -> QList[int]:
    """
    Calls Qt's 'QList<int> QToolBarAreaLayout::gapIndex(const QPoint &pos)
    const'.

    Qt's own words: https://doc.qt.io/qt-6/qtoolbararealayout.html#gapIndex

    Parameters
    ----------

    pos : QPoint
      Passed on as a value: Qt reads the C++ QPoint, which stays Python's
      own.

    Returns
    -------

    QList[int]
      A new cute list around the copy Qt gave back. Python owns it.
    """
    #  QList<int> QToolBarAreaLayout::gapIndex(const QPoint &pos) const
    address = self.uglySide.call(
        'ritual_ZNK18QToolBarAreaLayout8gapIndexERK6QPoint',
        self._valueOf(pos),
    )
    return QList[int]._cuteOwning(address)

  def currentGapIndex(self) -> QList[int]:
    """
    Calls Qt's 'QList<int> QToolBarAreaLayout::currentGapIndex() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qtoolbararealayout.html#currentGapIndex

    Returns
    -------

    QList[int]
      A new cute list around the copy Qt gave back. Python owns it.
    """
    #  QList<int> QToolBarAreaLayout::currentGapIndex() const
    address = self.uglySide.call(
        'ritual_ZNK18QToolBarAreaLayout15currentGapIndexEv',
    )
    return QList[int]._cuteOwning(address)

  @overload(QList[int])
  def itemRect(self, path: QList[int]) -> QRect:
    """
    Calls Qt's 'QRect QToolBarAreaLayout::itemRect(const QList<int> &path)
    const'.

    Qt's own words: https://doc.qt.io/qt-6/qtoolbararealayout.html#itemRect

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
    #  QRect QToolBarAreaLayout::itemRect(const QList<int> &path) const
    address = self.uglySide.call(
        'ritual_ZNK18QToolBarAreaLayout8itemRectERK5QListIiE',
        self._valueOf(path),
    )
    from ..QtCore import QRect
    return QRect._cuteOwning(address)

  def isEmpty(self) -> bool:
    """
    Calls Qt's 'bool QToolBarAreaLayout::isEmpty() const'.

    Qt's own words: https://doc.qt.io/qt-6/qtoolbararealayout.html#isEmpty
    """
    #  bool QToolBarAreaLayout::isEmpty() const
    return self.uglySide.call('ritual_ZNK18QToolBarAreaLayout7isEmptyEv')

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @rect.SET
  def _setRect(self, value: QRect) -> None:
    """
    Writes Qt's data member 'QRect QToolBarAreaLayout::rect'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    from ..QtCore import QRect
    if not isinstance(value, QRect):
      raise TypeException('rect', value, QRect)
    #  writes the data member QRect QToolBarAreaLayout::rect
    self.uglySide.call(
        'ritual_set_18QToolBarAreaLayout4rect', self._valueOf(value),
    )

  @mainWindow.SET
  def _setMainWindow(self, value: QMainWindow) -> None:
    """
    Writes Qt's data member 'const QMainWindow *
    QToolBarAreaLayout::mainWindow'. Anything but what the member holds is
    refused with 'TypeException'.
    """
    from . import QMainWindow
    if not isinstance(value, (QMainWindow, NoneType)):
      raise TypeException('mainWindow', value, QMainWindow, NoneType)
    #  writes the data member const QMainWindow *
    #      QToolBarAreaLayout::mainWindow
    self.uglySide.call(
        'ritual_set_18QToolBarAreaLayout10mainWindow',
        self._addressOf(value),
    )

  @visible.SET
  def _setVisible(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool QToolBarAreaLayout::visible'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('visible', value, bool)
    #  writes the data member bool QToolBarAreaLayout::visible
    self.uglySide.call('ritual_set_18QToolBarAreaLayout7visible', value)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __copy__(self) -> QToolBarAreaLayout:
    """
    Gives a new QToolBarAreaLayout made by Qt's copy constructor: a C++
    QToolBarAreaLayout of its own, which Python owns, holding what this one
    holds.
    """
    return QToolBarAreaLayout(self)

  def __deepcopy__(self, memo: dict) -> QToolBarAreaLayout:
    """As '__copy__': C++ copies a QToolBarAreaLayout whole."""
    return QToolBarAreaLayout(self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload(QMainWindow)
  @overload(NoneType)
  def __init__(self, win: Optional[QMainWindow]) -> None:
    """
    Notes what was given, for Qt's
    'QToolBarAreaLayout::QToolBarAreaLayout(const QMainWindow *win)', which
    is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qtoolbararealayout.html#QToolBarAreaLayout

    Parameters
    ----------

    win : Optional[QMainWindow]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  QToolBarAreaLayout::QToolBarAreaLayout(const QMainWindow *win)
    self._noteCreation(QToolBarAreaLayout, lambda: Rituals.callFrom(
        'QtWidgets', 'ritual_ZN18QToolBarAreaLayoutC1EPK11QMainWindow',
        self._addressOf(win),
    ))

  @overload(THIS)
  def __init__(self, other: QToolBarAreaLayout) -> None:
    """
    Notes what was given, for Qt's
    'QToolBarAreaLayout::QToolBarAreaLayout(const QToolBarAreaLayout
    &other)', which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qtoolbararealayout.html#QToolBarAreaLayout

    Parameters
    ----------

    other : QToolBarAreaLayout
      Passed on as a value: Qt reads the C++ QToolBarAreaLayout, which stays
      Python's own.
    """
    #  QToolBarAreaLayout::QToolBarAreaLayout(const QToolBarAreaLayout
    #      &other)
    self._noteCreation(QToolBarAreaLayout, lambda: Rituals.callFrom(
        'QtWidgets', 'ritual_ZN18QToolBarAreaLayoutC1ERKS_',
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

  @overload(int)
  def takeAt(self, index: int) -> Tuple[Optional[QLayoutItem], int]:
    """
    Calls Qt's 'QLayoutItem *QToolBarAreaLayout::takeAt(int *x, int index)'.

    Qt's own words: https://doc.qt.io/qt-6/qtoolbararealayout.html#takeAt

    Parameters
    ----------

    index : int
      Passed on as it is.

    Returns
    -------

    Tuple[Optional[QLayoutItem], int]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object. Then what Qt left in 'x'.
    """
    #  QLayoutItem *QToolBarAreaLayout::takeAt(int *x, int index)
    x = ctypes.c_int()
    address = self.uglySide.call(
        'ritual_ZN18QToolBarAreaLayout6takeAtEPii',
        ctypes.addressof(x), index,
    )
    from . import QLayoutItem
    given = QLayoutItem._cuteAt(address)
    return given, x.value

  def deleteAllLayoutItems(self) -> None:
    """
    Calls Qt's 'void QToolBarAreaLayout::deleteAllLayoutItems()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qtoolbararealayout.html#deleteAllLayoutItems
    """
    #  void QToolBarAreaLayout::deleteAllLayoutItems()
    self.uglySide.call(
        'ritual_ZN18QToolBarAreaLayout20deleteAllLayoutItemsEv',
    )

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
    Calls Qt's 'QLayoutItem *QToolBarAreaLayout::insertToolBar(QToolBar
    *before, QToolBar *toolBar)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qtoolbararealayout.html#insertToolBar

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
    #  QLayoutItem *QToolBarAreaLayout::insertToolBar(QToolBar *before,
    #      QToolBar *toolBar)
    address = self.uglySide.call(
        'ritual_ZN18QToolBarAreaLayout13insertToolBarEP8QToolBarS1_',
        self._addressOf(before), self._addressOf(toolBar),
    )
    from . import QLayoutItem
    return QLayoutItem._cuteAt(address)

  @overload(QToolBar)
  @overload(NoneType)
  def removeToolBar(self, toolBar: Optional[QToolBar]) -> None:
    """
    Calls Qt's 'void QToolBarAreaLayout::removeToolBar(QToolBar *toolBar)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qtoolbararealayout.html#removeToolBar

    Parameters
    ----------

    toolBar : Optional[QToolBar]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QToolBarAreaLayout::removeToolBar(QToolBar *toolBar)
    self.uglySide.call(
        'ritual_ZN18QToolBarAreaLayout13removeToolBarEP8QToolBar',
        self._addressOf(toolBar),
    )

  @overload(QInternal.DockPosition, QToolBar)
  @overload(QInternal.DockPosition, NoneType)
  def addToolBar(
      self,
      pos: QInternal.DockPosition,
      toolBar: Optional[QToolBar],
  ) -> Optional[QLayoutItem]:
    """
    Calls Qt's 'QLayoutItem
    *QToolBarAreaLayout::addToolBar(QInternal::DockPosition pos, QToolBar
    *toolBar)'.

    Qt's own words: https://doc.qt.io/qt-6/qtoolbararealayout.html#addToolBar

    Parameters
    ----------

    pos : QInternal.DockPosition
      Passed on as its number.

    toolBar : Optional[QToolBar]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    Returns
    -------

    Optional[QLayoutItem]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QLayoutItem *QToolBarAreaLayout::addToolBar(QInternal::DockPosition
    #      pos, QToolBar *toolBar)
    address = self.uglySide.call(
        'ritual_ZN18QToolBarAreaLayout10addToolBarEN9QInternal12DockPositio'
        'nEP8QToolBar',
        pos.value, self._addressOf(toolBar),
    )
    from . import QLayoutItem
    return QLayoutItem._cuteAt(address)

  @overload(QToolBar)
  @overload(NoneType)
  def insertToolBarBreak(self, before: Optional[QToolBar]) -> None:
    """
    Calls Qt's 'void QToolBarAreaLayout::insertToolBarBreak(QToolBar
    *before)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qtoolbararealayout.html#insertToolBarBreak

    Parameters
    ----------

    before : Optional[QToolBar]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QToolBarAreaLayout::insertToolBarBreak(QToolBar *before)
    self.uglySide.call(
        'ritual_ZN18QToolBarAreaLayout18insertToolBarBreakEP8QToolBar',
        self._addressOf(before),
    )

  @overload(QToolBar)
  @overload(NoneType)
  def removeToolBarBreak(self, before: Optional[QToolBar]) -> None:
    """
    Calls Qt's 'void QToolBarAreaLayout::removeToolBarBreak(QToolBar
    *before)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qtoolbararealayout.html#removeToolBarBreak

    Parameters
    ----------

    before : Optional[QToolBar]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QToolBarAreaLayout::removeToolBarBreak(QToolBar *before)
    self.uglySide.call(
        'ritual_ZN18QToolBarAreaLayout18removeToolBarBreakEP8QToolBar',
        self._addressOf(before),
    )

  @overload(QInternal.DockPosition)
  def addToolBarBreak(self, pos: QInternal.DockPosition) -> None:
    """
    Calls Qt's 'void
    QToolBarAreaLayout::addToolBarBreak(QInternal::DockPosition pos)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qtoolbararealayout.html#addToolBarBreak

    Parameters
    ----------

    pos : QInternal.DockPosition
      Passed on as its number.
    """
    #  void QToolBarAreaLayout::addToolBarBreak(QInternal::DockPosition pos)
    self.uglySide.call(
        'ritual_ZN18QToolBarAreaLayout15addToolBarBreakEN9QInternal12DockPo'
        'sitionE',
        pos.value,
    )

  @overload(QInternal.DockPosition, QLayoutItem)
  @overload(QInternal.DockPosition, NoneType)
  def insertItem(
      self,
      pos: QInternal.DockPosition,
      item: Optional[QLayoutItem],
  ) -> None:
    """
    Calls Qt's 'void QToolBarAreaLayout::insertItem(QInternal::DockPosition
    pos, QLayoutItem *item)'.

    Qt's own words: https://doc.qt.io/qt-6/qtoolbararealayout.html#insertItem

    Parameters
    ----------

    pos : QInternal.DockPosition
      Passed on as its number.

    item : Optional[QLayoutItem]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QToolBarAreaLayout::insertItem(QInternal::DockPosition pos,
    #      QLayoutItem *item)
    self.uglySide.call(
        'ritual_ZN18QToolBarAreaLayout10insertItemEN9QInternal12DockPositio'
        'nEP11QLayoutItem',
        pos.value, self._addressOf(item, 'QLayoutItem'),
    )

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
    Calls Qt's 'void QToolBarAreaLayout::insertItem(QToolBar *before,
    QLayoutItem *item)'.

    Qt's own words: https://doc.qt.io/qt-6/qtoolbararealayout.html#insertItem

    Parameters
    ----------

    before : Optional[QToolBar]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    item : Optional[QLayoutItem]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QToolBarAreaLayout::insertItem(QToolBar *before, QLayoutItem
    #      *item)
    self.uglySide.call(
        'ritual_ZN18QToolBarAreaLayout10insertItemEP8QToolBarP11QLayoutItem',
        self._addressOf(before), self._addressOf(item, 'QLayoutItem'),
    )

  @overload(QStyleOptionToolBar, QToolBar)
  @overload(QStyleOptionToolBar, NoneType)
  @overload(NoneType, QToolBar)
  @overload(NoneType, NoneType)
  def getStyleOptionInfo(
      self,
      option: Optional[QStyleOptionToolBar],
      toolBar: Optional[QToolBar],
  ) -> None:
    """
    Calls Qt's 'void
    QToolBarAreaLayout::getStyleOptionInfo(QStyleOptionToolBar *option,
    QToolBar *toolBar) const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qtoolbararealayout.html#getStyleOptionInfo

    Parameters
    ----------

    option : Optional[QStyleOptionToolBar]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    toolBar : Optional[QToolBar]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QToolBarAreaLayout::getStyleOptionInfo(QStyleOptionToolBar
    #      *option, QToolBar *toolBar) const
    self.uglySide.call(
        'ritual_ZNK18QToolBarAreaLayout18getStyleOptionInfoEP19QStyleOption'
        'ToolBarP8QToolBar',
        self._addressOf(option), self._addressOf(toolBar),
    )

  @overload(QList[int], QLayoutItem)
  @overload(QList[int], NoneType)
  def insertGap(self, path: QList[int], item: Optional[QLayoutItem]) -> bool:
    """
    Calls Qt's 'bool QToolBarAreaLayout::insertGap(const QList<int> &path,
    QLayoutItem *item)'.

    Qt's own words: https://doc.qt.io/qt-6/qtoolbararealayout.html#insertGap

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
    #  bool QToolBarAreaLayout::insertGap(const QList<int> &path, QLayoutItem
    #      *item)
    return self.uglySide.call(
        'ritual_ZN18QToolBarAreaLayout9insertGapERK5QListIiEP11QLayoutItem',
        self._valueOf(path), self._addressOf(item, 'QLayoutItem'),
    )

  @overload(QList[int])
  def remove(self, path: QList[int]) -> None:
    """
    Calls Qt's 'void QToolBarAreaLayout::remove(const QList<int> &path)'.

    Qt's own words: https://doc.qt.io/qt-6/qtoolbararealayout.html#remove

    Parameters
    ----------

    path : QList[int]
      Passed on as a list of Qt: Qt reads the C++ list, which stays Python's
      own. A list or tuple of Python is made into one first, and refused when
      an element does not fit.
    """
    #  void QToolBarAreaLayout::remove(const QList<int> &path)
    self.uglySide.call(
        'ritual_ZN18QToolBarAreaLayout6removeERK5QListIiE',
        self._valueOf(path),
    )

  @overload(QLayoutItem)
  @overload(NoneType)
  def remove(self, item: Optional[QLayoutItem]) -> None:
    """
    Calls Qt's 'void QToolBarAreaLayout::remove(QLayoutItem *item)'.

    Qt's own words: https://doc.qt.io/qt-6/qtoolbararealayout.html#remove

    Parameters
    ----------

    item : Optional[QLayoutItem]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QToolBarAreaLayout::remove(QLayoutItem *item)
    self.uglySide.call(
        'ritual_ZN18QToolBarAreaLayout6removeEP11QLayoutItem',
        self._addressOf(item, 'QLayoutItem'),
    )

  def clear(self) -> None:
    """
    Calls Qt's 'void QToolBarAreaLayout::clear()'.

    Qt's own words: https://doc.qt.io/qt-6/qtoolbararealayout.html#clear
    """
    #  void QToolBarAreaLayout::clear()
    self.uglySide.call('ritual_ZN18QToolBarAreaLayout5clearEv')

  @overload(QList[int])
  def item(self, path: QList[int]) -> Optional[QToolBarAreaLayoutItem]:
    """
    Calls Qt's 'QToolBarAreaLayoutItem *QToolBarAreaLayout::item(const
    QList<int> &path)'.

    Qt's own words: https://doc.qt.io/qt-6/qtoolbararealayout.html#item

    Parameters
    ----------

    path : QList[int]
      Passed on as a list of Qt: Qt reads the C++ list, which stays Python's
      own. A list or tuple of Python is made into one first, and refused when
      an element does not fit.

    Returns
    -------

    Optional[QToolBarAreaLayoutItem]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QToolBarAreaLayoutItem *QToolBarAreaLayout::item(const QList<int>
    #      &path)
    address = self.uglySide.call(
        'ritual_ZN18QToolBarAreaLayout4itemERK5QListIiE',
        self._valueOf(path),
    )
    from . import QToolBarAreaLayoutItem
    return QToolBarAreaLayoutItem._cuteAt(address)

  @overload(QList[int])
  def plug(self, path: QList[int]) -> Optional[QLayoutItem]:
    """
    Calls Qt's 'QLayoutItem *QToolBarAreaLayout::plug(const QList<int>
    &path)'.

    Qt's own words: https://doc.qt.io/qt-6/qtoolbararealayout.html#plug

    Parameters
    ----------

    path : QList[int]
      Passed on as a list of Qt: Qt reads the C++ list, which stays Python's
      own. A list or tuple of Python is made into one first, and refused when
      an element does not fit.

    Returns
    -------

    Optional[QLayoutItem]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QLayoutItem *QToolBarAreaLayout::plug(const QList<int> &path)
    address = self.uglySide.call(
        'ritual_ZN18QToolBarAreaLayout4plugERK5QListIiE',
        self._valueOf(path),
    )
    from . import QLayoutItem
    return QLayoutItem._cuteAt(address)

  @overload(QList[int], THIS)
  @overload(QList[int], NoneType)
  def unplug(
      self,
      path: QList[int],
      other: Optional[QToolBarAreaLayout],
  ) -> Optional[QLayoutItem]:
    """
    Calls Qt's 'QLayoutItem *QToolBarAreaLayout::unplug(const QList<int>
    &path, QToolBarAreaLayout *other)'.

    Qt's own words: https://doc.qt.io/qt-6/qtoolbararealayout.html#unplug

    Parameters
    ----------

    path : QList[int]
      Passed on as a list of Qt: Qt reads the C++ list, which stays Python's
      own. A list or tuple of Python is made into one first, and refused when
      an element does not fit.

    other : Optional[QToolBarAreaLayout]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    Returns
    -------

    Optional[QLayoutItem]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QLayoutItem *QToolBarAreaLayout::unplug(const QList<int> &path,
    #      QToolBarAreaLayout *other)
    address = self.uglySide.call(
        'ritual_ZN18QToolBarAreaLayout6unplugERK5QListIiEPS_',
        self._valueOf(path), self._addressOf(other),
    )
    from . import QLayoutItem
    return QLayoutItem._cuteAt(address)

  @overload(QDataStream)
  def saveState(self, stream: QDataStream) -> None:
    """
    Calls Qt's 'void QToolBarAreaLayout::saveState(QDataStream &stream)
    const'.

    Qt's own words: https://doc.qt.io/qt-6/qtoolbararealayout.html#saveState

    Parameters
    ----------

    stream : QDataStream
      Passed on as the address of its C++ object, which Qt reads and may
      change: the change is seen in the object.
    """
    #  void QToolBarAreaLayout::saveState(QDataStream &stream) const
    self.uglySide.call(
        'ritual_ZNK18QToolBarAreaLayout9saveStateER11QDataStream',
        self._addressOf(stream),
    )

  @overload(QDataStream, QList[QToolBar], int, QInternal.CallMode)
  def restoreState(
      self,
      stream: QDataStream,
      toolBars: QList[QToolBar],
      tmarker: int,
      callMode: QInternal.CallMode,
  ) -> bool:
    """
    Calls Qt's 'bool QToolBarAreaLayout::restoreState(QDataStream &stream,
    const QList<QToolBar *> &toolBars, uchar tmarker, QInternal::CallMode
    callMode)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qtoolbararealayout.html#restoreState

    Parameters
    ----------

    stream : QDataStream
      Passed on as the address of its C++ object, which Qt reads and may
      change: the change is seen in the object.

    toolBars : QList[QToolBar]
      Passed on as a list of Qt: Qt reads the C++ list, which stays Python's
      own. A list or tuple of Python is made into one first, and refused when
      an element does not fit.

    tmarker : int
      Passed on as it is.

    callMode : QInternal.CallMode
      Passed on as its number.
    """
    #  bool QToolBarAreaLayout::restoreState(QDataStream &stream, const
    #      QList<QToolBar *> &toolBars, uchar tmarker, QInternal::CallMode
    #      callMode)
    return self.uglySide.call(
        'ritual_ZN18QToolBarAreaLayout12restoreStateER11QDataStreamRK5QList'
        'IP8QToolBarEhN9QInternal8CallModeE',
        self._addressOf(stream), self._valueOf(toolBars), tmarker,
        callMode.value,
    )

  @staticmethod
  def apply(*__, **_) -> Never:
    """
    Qt's 'void QToolBarAreaLayout::apply(QWidgetAnimator::AnimationRule
    rule)': Qt's library has no name for it, and its code in Qt's source does
    not compile apart from its file: use of undeclared identifier
    'qt_mainwindow_layout'.
    """
    raise NotImplementedError(
        "'QToolBarAreaLayout.apply' has no cute function yet. Qt's 'void "
        "QToolBarAreaLayout::apply(QWidgetAnimator::AnimationRule rule)': "
        "Qt's library has no name for it, and its code in Qt's source does "
        "not compile apart from its file: use of undeclared identifier "
        "'qt_mainwindow_layout'.")

  @staticmethod
  def fitLayout(*__, **_) -> Never:
    """
    Qt's 'QRect QToolBarAreaLayout::fitLayout()': leans on
    'QToolBarLayout::staticMetaObject', which Qt's source does not mark for
    use from outside Qt and has no code for that could be taken.
    """
    raise NotImplementedError(
        "'QToolBarAreaLayout.fitLayout' has no cute function yet. Qt's "
        "'QRect QToolBarAreaLayout::fitLayout()': leans on "
        "'QToolBarLayout::staticMetaObject', which Qt's source does not "
        "mark for use from outside Qt and has no code for that could be "
        "taken.")

  @staticmethod
  def moveToolBar(*__, **_) -> Never:
    """
    Qt's 'void QToolBarAreaLayout::moveToolBar(QToolBar *toolbar, int pos)':
    leans on 'QToolBarLayout::staticMetaObject', which Qt's source does not
    mark for use from outside Qt and has no code for that could be taken.
    """
    raise NotImplementedError(
        "'QToolBarAreaLayout.moveToolBar' has no cute function yet. Qt's "
        "'void QToolBarAreaLayout::moveToolBar(QToolBar *toolbar, int "
        "pos)': leans on 'QToolBarLayout::staticMetaObject', which Qt's "
        "source does not mark for use from outside Qt and has no code for "
        "that could be taken.")
