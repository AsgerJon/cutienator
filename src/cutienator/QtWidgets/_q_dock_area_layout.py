"""
QDockAreaLayout binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtWidgets/6.12.0/QtWidgets/private/qdockarealayout_p.h, Qt 6.12.0. Changes
#  made here are lost.
#
#  Qt means QDockAreaLayout to be private: it declares the class in a header
#  it calls private. cutienator does not care. Qt hands objects of the class
#  out all the same, and a class we are handed is a class we have.
from __future__ import annotations

import ctypes
from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.waitaminute import TypeException

from ..cute import CuteMixin, MetaCute, WAIT
from ..occult import Rituals
from ..QtCore import QList, QSet

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Never, Optional, Tuple

  from ..QtCore import QRect
  from . import QDockAreaLayoutInfo, QDockAreaLayoutItem, QDockWidget
  from . import QLayoutItem, QMainWindow, QWidget
else:
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  QDockWidget = WAIT['QDockWidget']
  QMainWindow = WAIT['QMainWindow']
  QRect = WAIT['QRect']
  QWidget = WAIT['QWidget']

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class QDockAreaLayout(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's QDockAreaLayout: a plain Python object standing in
  front of one C++ QDockAreaLayout.

  C++ hands a QDockAreaLayout around as a copy, so every C++ QDockAreaLayout
  behind a cute one is Python's own: it is removed, by the ritual named in
  '__delete_ritual__', when the cute object goes.

  What exists
  -----------

  Every function of Qt's QDockAreaLayout that has a ritual and that Python
  can call so far, 14 names in all: 'isValid', 'constrainedRect',
  'indexOfPlaceHolder', 'indexOf', 'item', 'info', 'separatorRect', 'unplug',
  'remove', 'clear', 'itemAt', 'deleteAllLayoutItems', 'keepSize',
  'usedSeparatorWidgets'. It can be made from Python, in 2 ways; see
  '__init__'. The data members of Qt's QDockAreaLayout that Python can read
  are attributes, 7 in all: 'rect', 'centralWidgetItem', 'mainWindow',
  'centralWidgetRect', 'sep', 'fallbackToSizeHints', 'separatorWidgets'; see
  the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'const QDockAreaLayoutInfo *QDockAreaLayout::info(const QList<int>
    &path) const': takes in Python what 'QDockAreaLayoutInfo
    *QDockAreaLayout::info(const QList<int> &path)' takes.
  - Qt's 'QDockAreaLayout::~QDockAreaLayout()': the destructor: Python
    removes its C++ QDockAreaLayout by it, and has no other use for it.

  What has no ritual
  ------------------

  31 of the 50 functions Qt declares: 11 leans on 'QDockWidgetGroupWindow; 5
  leans on 'QDockAreaLayoutInfo; 4 leans on 'lcQpaDockWidgets()', which Qt's
  source does not mark for use from outside Qt and has no code for that could
  be taken; 3 Qt's library has no name for it, and its code in Qt's source
  does not compile apart from its file; 3 leans on 'QSize QDockAreaLayout; 3
  leans on 'QDockAreaLayout; 1 a template; 1 leans on
  'operator<<(QDataStream&, QMainWindowLayoutState.

  What to expect
  --------------

  - The C++ QDockAreaLayout is created at the first use, not by
    'QDockAreaLayout(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a QDockAreaLayout back gives a copy the ritual made for
    Python, in a new cute QDockAreaLayout.
  - Each name of Qt's QDockAreaLayout that has no cute function yet,
    'addDockWidget', 'apply', 'findSeparator', 'fitLayout', 'gapIndex',
    'gapRect', 'getGrid', 'insertGap', 'itemRect', 'minimumSize',
    'minimumStableSize', 'paintSeparators', 'plug', 'removePlaceHolder',
    'resizeDocks', 'restoreDockWidget', 'restoreState', 'saveState',
    'separatorMove', 'separatorRegion', 'setGrid', 'sizeHint', 'size_helper',
    'splitDockWidget', 'styleChangedEvent', 'tabifyDockWidget', 'takeAt',
    'updateSeparatorWidgets', 'usedTabBars', holds a function that raises
    'NotImplementedError', and its docstring says why.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @staticmethod
  @overload(QRect, QWidget)
  @overload(QRect, NoneType)
  def constrainedRect(rect: QRect, widget: Optional[QWidget]) -> QRect:
    """
    Calls Qt's 'QRect QDockAreaLayout::constrainedRect(QRect rect, QWidget
    *widget)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qdockarealayout.html#constrainedRect

    Parameters
    ----------

    rect : QRect
      Passed on as a value: Qt reads the C++ QRect, which stays Python's own.

    widget : Optional[QWidget]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    Returns
    -------

    QRect
      A new cute QRect around the copy Qt gave back. Python owns it.
    """
    #  QRect QDockAreaLayout::constrainedRect(QRect rect, QWidget *widget)
    address = Rituals.callFrom(
        'QtWidgets',
        'ritual_ZN15QDockAreaLayout15constrainedRectE5QRectP7QWidget',
        CuteMixin._valueOf(rect), CuteMixin._addressOf(widget),
    )
    from ..QtCore import QRect
    return QRect._cuteOwning(address)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QDockAreaLayout'

  #  What C++ makes a QDockAreaLayout of, unasked, where a QDockAreaLayout is
  #  taken: the one argument of each constructor Qt does not declare
  #  'explicit'. A call given one of these where a QDockAreaLayout is taken
  #  makes one of it; see 'CuteSpace'.
  __implicit_from__ = ('QMainWindow',)

  #  Qt's '~QDockAreaLayout()'. Naming it makes this a value class: Python
  #  owns every C++ QDockAreaLayout behind a cute one, and removes it by this
  #  ritual.
  __delete_ritual__ = 'ritual_ZN15QDockAreaLayoutD1Ev'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QDockAreaLayout, each read and written by
  #  rituals of its own. A member that is a value of a class is read in
  #  place: what reading it gives stands for the member itself, so a change
  #  made through it changes this object, as in C++. One that cannot be
  #  changed has no function writing it, and writing it is refused.
  rect = Field()
  centralWidgetItem = Field()
  mainWindow = Field()
  centralWidgetRect = Field()
  sep = Field()
  fallbackToSizeHints = Field()
  separatorWidgets = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @rect.GET
  def _getRect(self) -> QRect:
    """
    Reads Qt's data member 'QRect QDockAreaLayout::rect' in place: what it
    gives stands for the member itself, and a change made through it changes
    this QDockAreaLayout. It keeps this object alive while it is held.
    """
    #  reads the data member QRect QDockAreaLayout::rect
    address = self.uglySide.call('ritual_get_15QDockAreaLayout4rect')
    from ..QtCore import QRect
    return QRect._cuteInside(address, self)

  @centralWidgetItem.GET
  def _getCentralWidgetItem(self) -> Optional[QLayoutItem]:
    """
    Reads Qt's data member 'QLayoutItem *
    QDockAreaLayout::centralWidgetItem'.
    """
    #  reads the data member QLayoutItem * QDockAreaLayout::centralWidgetItem
    address = self.uglySide.call(
        'ritual_get_15QDockAreaLayout17centralWidgetItem',
    )
    from . import QLayoutItem
    return QLayoutItem._cuteAt(address)

  @mainWindow.GET
  def _getMainWindow(self) -> Optional[QMainWindow]:
    """
    Reads Qt's data member 'QMainWindow * QDockAreaLayout::mainWindow'.
    """
    #  reads the data member QMainWindow * QDockAreaLayout::mainWindow
    address = self.uglySide.call('ritual_get_15QDockAreaLayout10mainWindow')
    from . import QMainWindow
    return QMainWindow._cuteAt(address)

  @centralWidgetRect.GET
  def _getCentralWidgetRect(self) -> QRect:
    """
    Reads Qt's data member 'QRect QDockAreaLayout::centralWidgetRect' in
    place: what it gives stands for the member itself, and a change made
    through it changes this QDockAreaLayout. It keeps this object alive while
    it is held.
    """
    #  reads the data member QRect QDockAreaLayout::centralWidgetRect
    address = self.uglySide.call(
        'ritual_get_15QDockAreaLayout17centralWidgetRect',
    )
    from ..QtCore import QRect
    return QRect._cuteInside(address, self)

  @sep.GET
  def _getSep(self) -> int:
    """
    Reads Qt's data member 'int QDockAreaLayout::sep'.
    """
    #  reads the data member int QDockAreaLayout::sep
    return self.uglySide.call('ritual_get_15QDockAreaLayout3sep')

  @fallbackToSizeHints.GET
  def _getFallbackToSizeHints(self) -> bool:
    """
    Reads Qt's data member 'bool QDockAreaLayout::fallbackToSizeHints'.
    """
    #  reads the data member bool QDockAreaLayout::fallbackToSizeHints
    return self.uglySide.call(
        'ritual_get_15QDockAreaLayout19fallbackToSizeHints',
    )

  @separatorWidgets.GET
  def _getSeparatorWidgets(self) -> QList[QWidget]:
    """
    Reads Qt's data member 'QList<QWidget *>
    QDockAreaLayout::separatorWidgets' in place: what it gives stands for the
    member itself, and a change made through it changes this QDockAreaLayout.
    It keeps this object alive while it is held.
    """
    #  reads the data member QList<QWidget *>
    #      QDockAreaLayout::separatorWidgets
    address = self.uglySide.call(
        'ritual_get_15QDockAreaLayout16separatorWidgets',
    )
    from . import QWidget
    return QList[QWidget]._cuteInside(address, self)

  def isValid(self) -> bool:
    """
    Calls Qt's 'bool QDockAreaLayout::isValid() const'.

    Qt's own words: https://doc.qt.io/qt-6/qdockarealayout.html#isValid
    """
    #  bool QDockAreaLayout::isValid() const
    return self.uglySide.call('ritual_ZNK15QDockAreaLayout7isValidEv')

  @overload(str)
  def indexOfPlaceHolder(self, objectName: str) -> QList[int]:
    """
    Calls Qt's 'QList<int> QDockAreaLayout::indexOfPlaceHolder(const QString
    &objectName) const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qdockarealayout.html#indexOfPlaceHolder

    Parameters
    ----------

    objectName : str
      Passed on as it is: a QString is made of it for the call.

    Returns
    -------

    QList[int]
      A new cute list around the copy Qt gave back. Python owns it.
    """
    #  QList<int> QDockAreaLayout::indexOfPlaceHolder(const QString
    #      &objectName) const
    address = self.uglySide.call(
        'ritual_ZNK15QDockAreaLayout18indexOfPlaceHolderERK7QString',
        objectName,
    )
    return QList[int]._cuteOwning(address)

  @overload(QWidget)
  @overload(NoneType)
  def indexOf(self, dockWidget: Optional[QWidget]) -> QList[int]:
    """
    Calls Qt's 'QList<int> QDockAreaLayout::indexOf(const QWidget
    *dockWidget) const'.

    Qt's own words: https://doc.qt.io/qt-6/qdockarealayout.html#indexOf

    Parameters
    ----------

    dockWidget : Optional[QWidget]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    Returns
    -------

    QList[int]
      A new cute list around the copy Qt gave back. Python owns it.
    """
    #  QList<int> QDockAreaLayout::indexOf(const QWidget *dockWidget) const
    address = self.uglySide.call(
        'ritual_ZNK15QDockAreaLayout7indexOfEPK7QWidget',
        self._addressOf(dockWidget),
    )
    return QList[int]._cuteOwning(address)

  @overload(int)
  def separatorRect(self, index: int) -> QRect:
    """
    Calls Qt's 'QRect QDockAreaLayout::separatorRect(int index) const'.

    Qt's own words: https://doc.qt.io/qt-6/qdockarealayout.html#separatorRect

    Parameters
    ----------

    index : int
      Passed on as it is.

    Returns
    -------

    QRect
      A new cute QRect around the copy Qt gave back. Python owns it.
    """
    #  QRect QDockAreaLayout::separatorRect(int index) const
    address = self.uglySide.call(
        'ritual_ZNK15QDockAreaLayout13separatorRectEi', index,
    )
    from ..QtCore import QRect
    return QRect._cuteOwning(address)

  @overload(int)
  def itemAt(self, index: int) -> Tuple[Optional[QLayoutItem], int]:
    """
    Calls Qt's 'QLayoutItem *QDockAreaLayout::itemAt(int *x, int index)
    const'.

    Qt's own words: https://doc.qt.io/qt-6/qdockarealayout.html#itemAt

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
    #  QLayoutItem *QDockAreaLayout::itemAt(int *x, int index) const
    x = ctypes.c_int()
    address = self.uglySide.call(
        'ritual_ZNK15QDockAreaLayout6itemAtEPii', ctypes.addressof(x), index,
    )
    from . import QLayoutItem
    given = QLayoutItem._cuteAt(address)
    return given, x.value

  def usedSeparatorWidgets(self) -> QSet[QWidget]:
    """
    Calls Qt's 'QSet<QWidget *> QDockAreaLayout::usedSeparatorWidgets()
    const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qdockarealayout.html#usedSeparatorWidgets

    Returns
    -------

    QSet[QWidget]
      A new cute set around the copy Qt gave back. Python owns it.
    """
    #  QSet<QWidget *> QDockAreaLayout::usedSeparatorWidgets() const
    address = self.uglySide.call(
        'ritual_ZNK15QDockAreaLayout20usedSeparatorWidgetsEv',
    )
    from . import QWidget
    return QSet[QWidget]._cuteOwning(address)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @rect.SET
  def _setRect(self, value: QRect) -> None:
    """
    Writes Qt's data member 'QRect QDockAreaLayout::rect'. Anything but what
    the member holds is refused with 'TypeException'.
    """
    from ..QtCore import QRect
    if not isinstance(value, QRect):
      raise TypeException('rect', value, QRect)
    #  writes the data member QRect QDockAreaLayout::rect
    self.uglySide.call(
        'ritual_set_15QDockAreaLayout4rect', self._valueOf(value),
    )

  @centralWidgetItem.SET
  def _setCentralWidgetItem(self, value: QLayoutItem) -> None:
    """
    Writes Qt's data member 'QLayoutItem *
    QDockAreaLayout::centralWidgetItem'. Anything but what the member holds
    is refused with 'TypeException'.
    """
    from . import QLayoutItem
    if not isinstance(value, (QLayoutItem, NoneType)):
      raise TypeException('centralWidgetItem', value, QLayoutItem, NoneType)
    #  writes the data member QLayoutItem *
    #      QDockAreaLayout::centralWidgetItem
    self.uglySide.call(
        'ritual_set_15QDockAreaLayout17centralWidgetItem',
        self._addressOf(value, 'QLayoutItem'),
    )

  @mainWindow.SET
  def _setMainWindow(self, value: QMainWindow) -> None:
    """
    Writes Qt's data member 'QMainWindow * QDockAreaLayout::mainWindow'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    from . import QMainWindow
    if not isinstance(value, (QMainWindow, NoneType)):
      raise TypeException('mainWindow', value, QMainWindow, NoneType)
    #  writes the data member QMainWindow * QDockAreaLayout::mainWindow
    self.uglySide.call(
        'ritual_set_15QDockAreaLayout10mainWindow', self._addressOf(value),
    )

  @centralWidgetRect.SET
  def _setCentralWidgetRect(self, value: QRect) -> None:
    """
    Writes Qt's data member 'QRect QDockAreaLayout::centralWidgetRect'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    from ..QtCore import QRect
    if not isinstance(value, QRect):
      raise TypeException('centralWidgetRect', value, QRect)
    #  writes the data member QRect QDockAreaLayout::centralWidgetRect
    self.uglySide.call(
        'ritual_set_15QDockAreaLayout17centralWidgetRect',
        self._valueOf(value),
    )

  @sep.SET
  def _setSep(self, value: int) -> None:
    """
    Writes Qt's data member 'int QDockAreaLayout::sep'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('sep', value, int)
    #  writes the data member int QDockAreaLayout::sep
    self.uglySide.call('ritual_set_15QDockAreaLayout3sep', value)

  @fallbackToSizeHints.SET
  def _setFallbackToSizeHints(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool QDockAreaLayout::fallbackToSizeHints'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('fallbackToSizeHints', value, bool)
    #  writes the data member bool QDockAreaLayout::fallbackToSizeHints
    self.uglySide.call(
        'ritual_set_15QDockAreaLayout19fallbackToSizeHints', value,
    )

  @separatorWidgets.SET
  def _setSeparatorWidgets(self, value: QList[QWidget]) -> None:
    """
    Writes Qt's data member 'QList<QWidget *>
    QDockAreaLayout::separatorWidgets'. Anything but what the member holds is
    refused with 'TypeException'.
    """
    from . import QWidget
    if isinstance(value, (list, tuple)):
      value = QList[QWidget](value)
    if not isinstance(value, QList[QWidget]):
      raise TypeException('separatorWidgets', value, QList[QWidget])
    #  writes the data member QList<QWidget *>
    #      QDockAreaLayout::separatorWidgets
    self.uglySide.call(
        'ritual_set_15QDockAreaLayout16separatorWidgets',
        self._valueOf(value),
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __copy__(self) -> QDockAreaLayout:
    """
    Gives a new QDockAreaLayout made by Qt's copy constructor: a C++
    QDockAreaLayout of its own, which Python owns, holding what this one
    holds.
    """
    return QDockAreaLayout(self)

  def __deepcopy__(self, memo: dict) -> QDockAreaLayout:
    """As '__copy__': C++ copies a QDockAreaLayout whole."""
    return QDockAreaLayout(self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload(QMainWindow)
  @overload(NoneType)
  def __init__(self, win: Optional[QMainWindow]) -> None:
    """
    Notes what was given, for Qt's
    'QDockAreaLayout::QDockAreaLayout(QMainWindow *win)', which is called at
    the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qdockarealayout.html#QDockAreaLayout

    Parameters
    ----------

    win : Optional[QMainWindow]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  QDockAreaLayout::QDockAreaLayout(QMainWindow *win)
    self._noteCreation(QDockAreaLayout, lambda: Rituals.callFrom(
        'QtWidgets', 'ritual_ZN15QDockAreaLayoutC1EP11QMainWindow',
        self._addressOf(win),
    ))

  @overload(THIS)
  def __init__(self, other: QDockAreaLayout) -> None:
    """
    Notes what was given, for Qt's 'QDockAreaLayout::QDockAreaLayout(const
    QDockAreaLayout &other)', which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qdockarealayout.html#QDockAreaLayout

    Parameters
    ----------

    other : QDockAreaLayout
      Passed on as a value: Qt reads the C++ QDockAreaLayout, which stays
      Python's own.
    """
    #  QDockAreaLayout::QDockAreaLayout(const QDockAreaLayout &other)
    self._noteCreation(QDockAreaLayout, lambda: Rituals.callFrom(
        'QtWidgets', 'ritual_ZN15QDockAreaLayoutC1ERKS_',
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

  @overload(QList[int])
  def item(self, path: QList[int]) -> Optional[QDockAreaLayoutItem]:
    """
    Calls Qt's 'QDockAreaLayoutItem &QDockAreaLayout::item(const QList<int>
    &path)'.

    Qt's own words: https://doc.qt.io/qt-6/qdockarealayout.html#item

    Parameters
    ----------

    path : QList[int]
      Passed on as a list of Qt: Qt reads the C++ list, which stays Python's
      own. A list or tuple of Python is made into one first, and refused when
      an element does not fit.

    Returns
    -------

    Optional[QDockAreaLayoutItem]
      The cute object standing for Qt's own object, which Qt keeps owning.
      None when Qt gave back no object.
    """
    #  QDockAreaLayoutItem &QDockAreaLayout::item(const QList<int> &path)
    address = self.uglySide.call(
        'ritual_ZN15QDockAreaLayout4itemERK5QListIiE', self._valueOf(path),
    )
    from . import QDockAreaLayoutItem
    return QDockAreaLayoutItem._cuteAt(address)

  @overload(QList[int])
  def info(self, path: QList[int]) -> Optional[QDockAreaLayoutInfo]:
    """
    Calls Qt's 'QDockAreaLayoutInfo *QDockAreaLayout::info(const QList<int>
    &path)'.

    Qt's own words: https://doc.qt.io/qt-6/qdockarealayout.html#info

    Parameters
    ----------

    path : QList[int]
      Passed on as a list of Qt: Qt reads the C++ list, which stays Python's
      own. A list or tuple of Python is made into one first, and refused when
      an element does not fit.

    Returns
    -------

    Optional[QDockAreaLayoutInfo]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QDockAreaLayoutInfo *QDockAreaLayout::info(const QList<int> &path)
    address = self.uglySide.call(
        'ritual_ZN15QDockAreaLayout4infoERK5QListIiE', self._valueOf(path),
    )
    from . import QDockAreaLayoutInfo
    return QDockAreaLayoutInfo._cuteAt(address)

  @overload(QWidget)
  @overload(NoneType)
  def info(self, widget: Optional[QWidget]) -> Optional[QDockAreaLayoutInfo]:
    """
    Calls Qt's 'QDockAreaLayoutInfo *QDockAreaLayout::info(QWidget *widget)'.

    Qt's own words: https://doc.qt.io/qt-6/qdockarealayout.html#info

    Parameters
    ----------

    widget : Optional[QWidget]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    Returns
    -------

    Optional[QDockAreaLayoutInfo]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QDockAreaLayoutInfo *QDockAreaLayout::info(QWidget *widget)
    address = self.uglySide.call(
        'ritual_ZN15QDockAreaLayout4infoEP7QWidget', self._addressOf(widget),
    )
    from . import QDockAreaLayoutInfo
    return QDockAreaLayoutInfo._cuteAt(address)

  @overload(QList[int])
  def unplug(self, path: QList[int]) -> Optional[QLayoutItem]:
    """
    Calls Qt's 'QLayoutItem *QDockAreaLayout::unplug(const QList<int>
    &path)'.

    Qt's own words: https://doc.qt.io/qt-6/qdockarealayout.html#unplug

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
    #  QLayoutItem *QDockAreaLayout::unplug(const QList<int> &path)
    address = self.uglySide.call(
        'ritual_ZN15QDockAreaLayout6unplugERK5QListIiE', self._valueOf(path),
    )
    from . import QLayoutItem
    return QLayoutItem._cuteAt(address)

  @overload(QList[int])
  def remove(self, path: QList[int]) -> None:
    """
    Calls Qt's 'void QDockAreaLayout::remove(const QList<int> &path)'.

    Qt's own words: https://doc.qt.io/qt-6/qdockarealayout.html#remove

    Parameters
    ----------

    path : QList[int]
      Passed on as a list of Qt: Qt reads the C++ list, which stays Python's
      own. A list or tuple of Python is made into one first, and refused when
      an element does not fit.
    """
    #  void QDockAreaLayout::remove(const QList<int> &path)
    self.uglySide.call(
        'ritual_ZN15QDockAreaLayout6removeERK5QListIiE', self._valueOf(path),
    )

  def clear(self) -> None:
    """
    Calls Qt's 'void QDockAreaLayout::clear()'.

    Qt's own words: https://doc.qt.io/qt-6/qdockarealayout.html#clear
    """
    #  void QDockAreaLayout::clear()
    self.uglySide.call('ritual_ZN15QDockAreaLayout5clearEv')

  def deleteAllLayoutItems(self) -> None:
    """
    Calls Qt's 'void QDockAreaLayout::deleteAllLayoutItems()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qdockarealayout.html#deleteAllLayoutItems
    """
    #  void QDockAreaLayout::deleteAllLayoutItems()
    self.uglySide.call('ritual_ZN15QDockAreaLayout20deleteAllLayoutItemsEv')

  @overload(QDockWidget)
  @overload(NoneType)
  def keepSize(self, w: Optional[QDockWidget]) -> None:
    """
    Calls Qt's 'void QDockAreaLayout::keepSize(QDockWidget *w)'.

    Qt's own words: https://doc.qt.io/qt-6/qdockarealayout.html#keepSize

    Parameters
    ----------

    w : Optional[QDockWidget]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QDockAreaLayout::keepSize(QDockWidget *w)
    self.uglySide.call(
        'ritual_ZN15QDockAreaLayout8keepSizeEP11QDockWidget',
        self._addressOf(w),
    )

  @staticmethod
  def addDockWidget(*__, **_) -> Never:
    """
    Qt's 'void QDockAreaLayout::addDockWidget(QInternal::DockPosition pos,
    QDockWidget *dockWidget, Qt::Orientation orientation)': leans on
    'QDockWidgetGroupWindow::staticMetaObject', which Qt's source does not
    mark for use from outside Qt and has no code for that could be taken.
    """
    raise NotImplementedError(
        "'QDockAreaLayout.addDockWidget' has no cute function yet. Qt's "
        "'void QDockAreaLayout::addDockWidget(QInternal::DockPosition pos, "
        "QDockWidget *dockWidget, Qt::Orientation orientation)': leans on "
        "'QDockWidgetGroupWindow::staticMetaObject', which Qt's source does "
        "not mark for use from outside Qt and has no code for that could be "
        "taken.")

  @staticmethod
  def apply(*__, **_) -> Never:
    """
    Qt's 'void QDockAreaLayout::apply(QWidgetAnimator::AnimationRule rule)':
    Qt's library has no name for it, and its code in Qt's source does not
    compile apart from its file: use of undeclared identifier
    'qt_mainwindow_layout'.
    """
    raise NotImplementedError(
        "'QDockAreaLayout.apply' has no cute function yet. Qt's 'void "
        "QDockAreaLayout::apply(QWidgetAnimator::AnimationRule rule)': Qt's "
        "library has no name for it, and its code in Qt's source does not "
        "compile apart from its file: use of undeclared identifier "
        "'qt_mainwindow_layout'.")

  @staticmethod
  def findSeparator(*__, **_) -> Never:
    """
    Qt's 'QList<int> QDockAreaLayout::findSeparator(const QPoint &pos)
    const': leans on 'QDockAreaLayoutInfo::separatorRect(int) const', which
    Qt's source does not mark for use from outside Qt and has no code for
    that could be taken.
    """
    raise NotImplementedError(
        "'QDockAreaLayout.findSeparator' has no cute function yet. Qt's "
        "'QList<int> QDockAreaLayout::findSeparator(const QPoint &pos) "
        "const': leans on 'QDockAreaLayoutInfo::separatorRect(int) const', "
        "which Qt's source does not mark for use from outside Qt and has no "
        "code for that could be taken.")

  @staticmethod
  def fitLayout(*__, **_) -> Never:
    """
    Qt's 'void QDockAreaLayout::fitLayout()': leans on
    'QDockAreaLayout::getGrid(QList<QLayoutStruct>*, QList<QLayoutStruct>*)',
    which Qt's source does not mark for use from outside Qt and has no code
    for that could be taken.
    """
    raise NotImplementedError(
        "'QDockAreaLayout.fitLayout' has no cute function yet. Qt's 'void "
        "QDockAreaLayout::fitLayout()': leans on "
        "'QDockAreaLayout::getGrid(QList<QLayoutStruct>*, "
        "QList<QLayoutStruct>*)', which Qt's source does not mark for use "
        "from outside Qt and has no code for that could be taken.")

  @staticmethod
  def gapIndex(*__, **_) -> Never:
    """
    Qt's 'QList<int> QDockAreaLayout::gapIndex(const QPoint &pos, bool
    disallowTabs) const': leans on 'lcQpaDockWidgets()', which Qt's source
    does not mark for use from outside Qt and has no code for that could be
    taken.
    """
    raise NotImplementedError(
        "'QDockAreaLayout.gapIndex' has no cute function yet. Qt's "
        "'QList<int> QDockAreaLayout::gapIndex(const QPoint &pos, bool "
        "disallowTabs) const': leans on 'lcQpaDockWidgets()', which Qt's "
        "source does not mark for use from outside Qt and has no code for "
        "that could be taken.")

  @staticmethod
  def gapRect(*__, **_) -> Never:
    """
    - Qt's 'QRect QDockAreaLayout::gapRect(QInternal::DockPosition dockPos)
      const': leans on 'lcQpaDockWidgets()', which Qt's source does not mark
      for use from outside Qt and has no code for that could be taken.
    - Qt's 'QRect QDockAreaLayout::gapRect(const QList<int> &path) const':
      leans on 'QDockWidgetGroupWindow::staticMetaObject', which Qt's source
      does not mark for use from outside Qt and has no code for that could be
      taken.
    """
    raise NotImplementedError(
        "'QDockAreaLayout.gapRect' has no cute function yet. Qt's 'QRect "
        "QDockAreaLayout::gapRect(QInternal::DockPosition dockPos) const': "
        "leans on 'lcQpaDockWidgets()', which Qt's source does not mark for "
        "use from outside Qt and has no code for that could be taken. Qt's "
        "'QRect QDockAreaLayout::gapRect(const QList<int> &path) const': "
        "leans on 'QDockWidgetGroupWindow::staticMetaObject', which Qt's "
        "source does not mark for use from outside Qt and has no code for "
        "that could be taken.")

  @staticmethod
  def getGrid(*__, **_) -> Never:
    """
    Qt's 'void QDockAreaLayout::getGrid(QList<QLayoutStruct>
    *ver_struct_list, QList<QLayoutStruct> *hor_struct_list)': Qt's library
    has no name for it, and its code in Qt's source does not compile apart
    from its file: no matching function for call to 'qMax'.
    """
    raise NotImplementedError(
        "'QDockAreaLayout.getGrid' has no cute function yet. Qt's 'void "
        "QDockAreaLayout::getGrid(QList<QLayoutStruct> *ver_struct_list, "
        "QList<QLayoutStruct> *hor_struct_list)': Qt's library has no name "
        "for it, and its code in Qt's source does not compile apart from "
        "its file: no matching function for call to 'qMax'.")

  @staticmethod
  def insertGap(*__, **_) -> Never:
    """
    Qt's 'bool QDockAreaLayout::insertGap(const QList<int> &path, QLayoutItem
    *dockWidgetItem)': leans on 'lcQpaDockWidgets()', which Qt's source does
    not mark for use from outside Qt and has no code for that could be taken.
    """
    raise NotImplementedError(
        "'QDockAreaLayout.insertGap' has no cute function yet. Qt's 'bool "
        "QDockAreaLayout::insertGap(const QList<int> &path, QLayoutItem "
        "*dockWidgetItem)': leans on 'lcQpaDockWidgets()', which Qt's "
        "source does not mark for use from outside Qt and has no code for "
        "that could be taken.")

  @staticmethod
  def itemRect(*__, **_) -> Never:
    """
    Qt's 'QRect QDockAreaLayout::itemRect(const QList<int> &path) const':
    leans on 'QDockWidgetGroupWindow::staticMetaObject', which Qt's source
    does not mark for use from outside Qt and has no code for that could be
    taken.
    """
    raise NotImplementedError(
        "'QDockAreaLayout.itemRect' has no cute function yet. Qt's 'QRect "
        "QDockAreaLayout::itemRect(const QList<int> &path) const': leans on "
        "'QDockWidgetGroupWindow::staticMetaObject', which Qt's source does "
        "not mark for use from outside Qt and has no code for that could be "
        "taken.")

  @staticmethod
  def minimumSize(*__, **_) -> Never:
    """
    Qt's 'QSize QDockAreaLayout::minimumSize() const': leans on 'QSize
    QDockAreaLayout::size_helper<QSize (QDockAreaLayoutInfo::*)() const,
    QSize (QLayoutItem::*)() const>(QSize (QDockAreaLayoutInfo::*)() const,
    QSize (QLayoutItem::*)() const) const', which Qt's source does not mark
    for use from outside Qt and has no code for that could be taken.
    """
    raise NotImplementedError(
        "'QDockAreaLayout.minimumSize' has no cute function yet. Qt's "
        "'QSize QDockAreaLayout::minimumSize() const': leans on 'QSize "
        "QDockAreaLayout::size_helper<QSize (QDockAreaLayoutInfo::*)() "
        "const, QSize (QLayoutItem::*)() const>(QSize "
        "(QDockAreaLayoutInfo::*)() const, QSize (QLayoutItem::*)() const) "
        "const', which Qt's source does not mark for use from outside Qt "
        "and has no code for that could be taken.")

  @staticmethod
  def minimumStableSize(*__, **_) -> Never:
    """
    Qt's 'QSize QDockAreaLayout::minimumStableSize() const': leans on 'QSize
    QDockAreaLayout::size_helper<QSize (QDockAreaLayoutInfo::*)() const,
    QSize (QLayoutItem::*)() const>(QSize (QDockAreaLayoutInfo::*)() const,
    QSize (QLayoutItem::*)() const) const', which Qt's source does not mark
    for use from outside Qt and has no code for that could be taken.
    """
    raise NotImplementedError(
        "'QDockAreaLayout.minimumStableSize' has no cute function yet. Qt's "
        "'QSize QDockAreaLayout::minimumStableSize() const': leans on "
        "'QSize QDockAreaLayout::size_helper<QSize "
        "(QDockAreaLayoutInfo::*)() const, QSize (QLayoutItem::*)() "
        "const>(QSize (QDockAreaLayoutInfo::*)() const, QSize "
        "(QLayoutItem::*)() const) const', which Qt's source does not mark "
        "for use from outside Qt and has no code for that could be taken.")

  @staticmethod
  def paintSeparators(*__, **_) -> Never:
    """
    Qt's 'void QDockAreaLayout::paintSeparators(QPainter *p, QWidget *widget,
    const QRegion &clip, const QPoint &mouse) const': leans on
    'QDockAreaLayoutInfo::separatorRect(int) const', which Qt's source does
    not mark for use from outside Qt and has no code for that could be taken.
    """
    raise NotImplementedError(
        "'QDockAreaLayout.paintSeparators' has no cute function yet. Qt's "
        "'void QDockAreaLayout::paintSeparators(QPainter *p, QWidget "
        "*widget, const QRegion &clip, const QPoint &mouse) const': leans "
        "on 'QDockAreaLayoutInfo::separatorRect(int) const', which Qt's "
        "source does not mark for use from outside Qt and has no code for "
        "that could be taken.")

  @staticmethod
  def plug(*__, **_) -> Never:
    """
    Qt's 'QLayoutItem *QDockAreaLayout::plug(const QList<int> &path)': leans
    on 'QDockWidgetGroupWindow::staticMetaObject', which Qt's source does not
    mark for use from outside Qt and has no code for that could be taken.
    """
    raise NotImplementedError(
        "'QDockAreaLayout.plug' has no cute function yet. Qt's 'QLayoutItem "
        "*QDockAreaLayout::plug(const QList<int> &path)': leans on "
        "'QDockWidgetGroupWindow::staticMetaObject', which Qt's source does "
        "not mark for use from outside Qt and has no code for that could be "
        "taken.")

  @staticmethod
  def removePlaceHolder(*__, **_) -> Never:
    """
    Qt's 'void QDockAreaLayout::removePlaceHolder(const QString &name)':
    leans on 'QDockWidgetGroupWindow::staticMetaObject', which Qt's source
    does not mark for use from outside Qt and has no code for that could be
    taken.
    """
    raise NotImplementedError(
        "'QDockAreaLayout.removePlaceHolder' has no cute function yet. Qt's "
        "'void QDockAreaLayout::removePlaceHolder(const QString &name)': "
        "leans on 'QDockWidgetGroupWindow::staticMetaObject', which Qt's "
        "source does not mark for use from outside Qt and has no code for "
        "that could be taken.")

  @staticmethod
  def resizeDocks(*__, **_) -> Never:
    """
    Qt's 'void QDockAreaLayout::resizeDocks(const QList<QDockWidget *>
    &docks, const QList<int> &sizes, Qt::Orientation o)': leans on
    'QDockWidgetGroupWindow::staticMetaObject', which Qt's source does not
    mark for use from outside Qt and has no code for that could be taken.
    """
    raise NotImplementedError(
        "'QDockAreaLayout.resizeDocks' has no cute function yet. Qt's 'void "
        "QDockAreaLayout::resizeDocks(const QList<QDockWidget *> &docks, "
        "const QList<int> &sizes, Qt::Orientation o)': leans on "
        "'QDockWidgetGroupWindow::staticMetaObject', which Qt's source does "
        "not mark for use from outside Qt and has no code for that could be "
        "taken.")

  @staticmethod
  def restoreDockWidget(*__, **_) -> Never:
    """
    Qt's 'bool QDockAreaLayout::restoreDockWidget(QDockWidget *dockWidget)':
    leans on 'QDockWidgetGroupWindow::staticMetaObject', which Qt's source
    does not mark for use from outside Qt and has no code for that could be
    taken.
    """
    raise NotImplementedError(
        "'QDockAreaLayout.restoreDockWidget' has no cute function yet. Qt's "
        "'bool QDockAreaLayout::restoreDockWidget(QDockWidget "
        "*dockWidget)': leans on "
        "'QDockWidgetGroupWindow::staticMetaObject', which Qt's source does "
        "not mark for use from outside Qt and has no code for that could be "
        "taken.")

  @staticmethod
  def restoreState(*__, **_) -> Never:
    """
    Qt's 'bool QDockAreaLayout::restoreState(QDataStream &stream, const
    QList<QDockWidget *> &_dockWidgets, QInternal::CallMode callMode)': leans
    on 'QDockAreaLayoutInfo::restoreState(QDataStream&, QList<QDockWidget*>&,
    QInternal::CallMode)', which Qt's source does not mark for use from
    outside Qt and has no code for that could be taken.
    """
    raise NotImplementedError(
        "'QDockAreaLayout.restoreState' has no cute function yet. Qt's "
        "'bool QDockAreaLayout::restoreState(QDataStream &stream, const "
        "QList<QDockWidget *> &_dockWidgets, QInternal::CallMode "
        "callMode)': leans on "
        "'QDockAreaLayoutInfo::restoreState(QDataStream&, "
        "QList<QDockWidget*>&, QInternal::CallMode)', which Qt's source "
        "does not mark for use from outside Qt and has no code for that "
        "could be taken.")

  @staticmethod
  def saveState(*__, **_) -> Never:
    """
    Qt's 'void QDockAreaLayout::saveState(QDataStream &stream) const': leans
    on 'operator<<(QDataStream&, QMainWindowLayoutState::StateMarkers)',
    which Qt's source does not mark for use from outside Qt and has no code
    for that could be taken.
    """
    raise NotImplementedError(
        "'QDockAreaLayout.saveState' has no cute function yet. Qt's 'void "
        "QDockAreaLayout::saveState(QDataStream &stream) const': leans on "
        "'operator<<(QDataStream&, QMainWindowLayoutState::StateMarkers)', "
        "which Qt's source does not mark for use from outside Qt and has no "
        "code for that could be taken.")

  @staticmethod
  def separatorMove(*__, **_) -> Never:
    """
    Qt's 'int QDockAreaLayout::separatorMove(const QList<int> &separator,
    const QPoint &origin, const QPoint &dest)': leans on
    'QDockAreaLayout::apply(QWidgetAnimator::AnimationRule)', which Qt's
    source does not mark for use from outside Qt and has no code for that
    could be taken.
    """
    raise NotImplementedError(
        "'QDockAreaLayout.separatorMove' has no cute function yet. Qt's "
        "'int QDockAreaLayout::separatorMove(const QList<int> &separator, "
        "const QPoint &origin, const QPoint &dest)': leans on "
        "'QDockAreaLayout::apply(QWidgetAnimator::AnimationRule)', which "
        "Qt's source does not mark for use from outside Qt and has no code "
        "for that could be taken.")

  @staticmethod
  def separatorRegion(*__, **_) -> Never:
    """
    Qt's 'QRegion QDockAreaLayout::separatorRegion() const': leans on
    'QDockAreaLayoutInfo::separatorRect(int) const', which Qt's source does
    not mark for use from outside Qt and has no code for that could be taken.
    """
    raise NotImplementedError(
        "'QDockAreaLayout.separatorRegion' has no cute function yet. Qt's "
        "'QRegion QDockAreaLayout::separatorRegion() const': leans on "
        "'QDockAreaLayoutInfo::separatorRect(int) const', which Qt's source "
        "does not mark for use from outside Qt and has no code for that "
        "could be taken.")

  @staticmethod
  def setGrid(*__, **_) -> Never:
    """
    Qt's 'void QDockAreaLayout::setGrid(QList<QLayoutStruct>
    *ver_struct_list, QList<QLayoutStruct> *hor_struct_list)': leans on
    'QDockWidgetGroupWindow::staticMetaObject', which Qt's source does not
    mark for use from outside Qt and has no code for that could be taken.
    """
    raise NotImplementedError(
        "'QDockAreaLayout.setGrid' has no cute function yet. Qt's 'void "
        "QDockAreaLayout::setGrid(QList<QLayoutStruct> *ver_struct_list, "
        "QList<QLayoutStruct> *hor_struct_list)': leans on "
        "'QDockWidgetGroupWindow::staticMetaObject', which Qt's source does "
        "not mark for use from outside Qt and has no code for that could be "
        "taken.")

  @staticmethod
  def sizeHint(*__, **_) -> Never:
    """
    Qt's 'QSize QDockAreaLayout::sizeHint() const': leans on 'QSize
    QDockAreaLayout::size_helper<QSize (QDockAreaLayoutInfo::*)() const,
    QSize (QLayoutItem::*)() const>(QSize (QDockAreaLayoutInfo::*)() const,
    QSize (QLayoutItem::*)() const) const', which Qt's source does not mark
    for use from outside Qt and has no code for that could be taken.
    """
    raise NotImplementedError(
        "'QDockAreaLayout.sizeHint' has no cute function yet. Qt's 'QSize "
        "QDockAreaLayout::sizeHint() const': leans on 'QSize "
        "QDockAreaLayout::size_helper<QSize (QDockAreaLayoutInfo::*)() "
        "const, QSize (QLayoutItem::*)() const>(QSize "
        "(QDockAreaLayoutInfo::*)() const, QSize (QLayoutItem::*)() const) "
        "const', which Qt's source does not mark for use from outside Qt "
        "and has no code for that could be taken.")

  @staticmethod
  def size_helper(*__, **_) -> Never:
    """
    Qt's 'QDockAreaLayout::size_helper': a template: a pattern and no single
    function.
    """
    raise NotImplementedError(
        "'QDockAreaLayout.size_helper' has no cute function yet. Qt's "
        "'QDockAreaLayout::size_helper': a template: a pattern and no "
        "single function.")

  @staticmethod
  def splitDockWidget(*__, **_) -> Never:
    """
    Qt's 'void QDockAreaLayout::splitDockWidget(QDockWidget *after,
    QDockWidget *dockWidget, Qt::Orientation orientation)': leans on
    'QDockWidgetGroupWindow::staticMetaObject', which Qt's source does not
    mark for use from outside Qt and has no code for that could be taken.
    """
    raise NotImplementedError(
        "'QDockAreaLayout.splitDockWidget' has no cute function yet. Qt's "
        "'void QDockAreaLayout::splitDockWidget(QDockWidget *after, "
        "QDockWidget *dockWidget, Qt::Orientation orientation)': leans on "
        "'QDockWidgetGroupWindow::staticMetaObject', which Qt's source does "
        "not mark for use from outside Qt and has no code for that could be "
        "taken.")

  @staticmethod
  def styleChangedEvent(*__, **_) -> Never:
    """
    Qt's 'void QDockAreaLayout::styleChangedEvent()': leans on
    'QDockAreaLayout::getGrid(QList<QLayoutStruct>*, QList<QLayoutStruct>*)',
    which Qt's source does not mark for use from outside Qt and has no code
    for that could be taken.
    """
    raise NotImplementedError(
        "'QDockAreaLayout.styleChangedEvent' has no cute function yet. Qt's "
        "'void QDockAreaLayout::styleChangedEvent()': leans on "
        "'QDockAreaLayout::getGrid(QList<QLayoutStruct>*, "
        "QList<QLayoutStruct>*)', which Qt's source does not mark for use "
        "from outside Qt and has no code for that could be taken.")

  @staticmethod
  def tabifyDockWidget(*__, **_) -> Never:
    """
    Qt's 'void QDockAreaLayout::tabifyDockWidget(QDockWidget *first,
    QDockWidget *second)': leans on
    'QDockWidgetGroupWindow::staticMetaObject', which Qt's source does not
    mark for use from outside Qt and has no code for that could be taken.
    """
    raise NotImplementedError(
        "'QDockAreaLayout.tabifyDockWidget' has no cute function yet. Qt's "
        "'void QDockAreaLayout::tabifyDockWidget(QDockWidget *first, "
        "QDockWidget *second)': leans on "
        "'QDockWidgetGroupWindow::staticMetaObject', which Qt's source does "
        "not mark for use from outside Qt and has no code for that could be "
        "taken.")

  @staticmethod
  def takeAt(*__, **_) -> Never:
    """
    Qt's 'QLayoutItem *QDockAreaLayout::takeAt(int *x, int index)': leans on
    'lcQpaDockWidgets()', which Qt's source does not mark for use from
    outside Qt and has no code for that could be taken.
    """
    raise NotImplementedError(
        "'QDockAreaLayout.takeAt' has no cute function yet. Qt's "
        "'QLayoutItem *QDockAreaLayout::takeAt(int *x, int index)': leans "
        "on 'lcQpaDockWidgets()', which Qt's source does not mark for use "
        "from outside Qt and has no code for that could be taken.")

  @staticmethod
  def updateSeparatorWidgets(*__, **_) -> Never:
    """
    Qt's 'void QDockAreaLayout::updateSeparatorWidgets() const': Qt's library
    has no name for it, and its code in Qt's source does not compile apart
    from its file: use of undeclared identifier 'qt_mainwindow_layout'.
    """
    raise NotImplementedError(
        "'QDockAreaLayout.updateSeparatorWidgets' has no cute function yet. "
        "Qt's 'void QDockAreaLayout::updateSeparatorWidgets() const': Qt's "
        "library has no name for it, and its code in Qt's source does not "
        "compile apart from its file: use of undeclared identifier "
        "'qt_mainwindow_layout'.")

  @staticmethod
  def usedTabBars(*__, **_) -> Never:
    """
    Qt's 'QSet<QTabBar *> QDockAreaLayout::usedTabBars() const': leans on
    'QDockWidgetGroupWindow::staticMetaObject', which Qt's source does not
    mark for use from outside Qt and has no code for that could be taken.
    """
    raise NotImplementedError(
        "'QDockAreaLayout.usedTabBars' has no cute function yet. Qt's "
        "'QSet<QTabBar *> QDockAreaLayout::usedTabBars() const': leans on "
        "'QDockWidgetGroupWindow::staticMetaObject', which Qt's source does "
        "not mark for use from outside Qt and has no code for that could be "
        "taken.")
