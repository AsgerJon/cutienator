"""
QMainWindowLayoutState binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtWidgets/6.12.0/QtWidgets/private/qmainwindowlayout_p.h, Qt 6.12.0.
#  Changes made here are lost.
#
#  Qt means QMainWindowLayoutState to be private: it declares the class in a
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

from ..cute import CuteMixin, CuteNum, MetaCute, WAIT
from ..occult import Rituals

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Never, Optional, Tuple

  from . import QLayoutItem, QWidget
else:
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  QWidget = WAIT['QWidget']

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class QMainWindowLayoutState(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's QMainWindowLayoutState: a plain Python object
  standing in front of one C++ QMainWindowLayoutState.

  C++ hands a QMainWindowLayoutState around as a copy, so every C++
  QMainWindowLayoutState behind a cute one is Python's own: it is removed, by
  the ritual named in '__delete_ritual__', when the cute object goes.

  What exists
  -----------

  Every function of Qt's QMainWindowLayoutState that has a ritual and that
  Python can call so far, 7 names in all: 'deleteCentralWidgetItem',
  'itemAt', 'contains', 'setCentralWidget', 'centralWidget', 'clear',
  'isValid'. It can be made from Python, in 1 way; see '__init__'. The data
  members of Qt's QMainWindowLayoutState that Python can read are attributes,
  4 in all: 'rect', 'mainWindow', 'toolBarAreaLayout', 'dockAreaLayout'; see
  the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QMainWindowLayoutState::~QMainWindowLayoutState()': the destructor:
    Python removes its C++ QMainWindowLayoutState by it, and has no other use
    for it.

  What has no ritual
  ------------------

  24 of the 33 functions Qt declares: 5 leans on 'QDockWidgetGroupWindow; 4
  cannot be called and cannot be called through the meta-object and cannot be
  copied; 4 leans on 'QDockAreaLayoutItem; 3 leans on 'QDockAreaLayout; 3
  leans on 'QSize QDockAreaLayout; 2 leans on 'QToolBarAreaLayout; 1 Qt's
  library has no name for it, and its code in Qt's source does not compile
  apart from its file; 1 leans on 'operator>>(QDataStream&,
  QMainWindowLayoutState; 1 leans on 'lcQpaDockWidgets()', which Qt's source
  does not mark for use from outside Qt and has no code for that could be
  taken.

  What to expect
  --------------

  - The C++ QMainWindowLayoutState is created at the first use, not by
    'QMainWindowLayoutState(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a QMainWindowLayoutState back gives a copy the ritual
    made for Python, in a new cute QMainWindowLayoutState.
  - Each name of Qt's QMainWindowLayoutState that has no cute function yet,
    'apply', 'checkFormat', 'deleteAllLayoutItems', 'fitLayout', 'fits',
    'gapIndex', 'gapRect', 'indexOf', 'insertGap', 'item', 'itemRect',
    'minimumSize', 'plug', 'remove', 'restoreState', 'saveState', 'sizeHint',
    'takeAt', 'unplug', holds a function that raises 'NotImplementedError',
    and its docstring says why.
  """

  #  The enums Qt writes inside QMainWindowLayoutState, each a class in here
  #  as in C++, and the names Qt has for the combinations of its flags enums.

  class StateMarkers(CuteNum, scoped=True):
    """
    The enum 'QMainWindowLayoutState::StateMarkers' of Qt, with the 7 names
    Qt gives in it. C++ keeps these names inside the enum, so the class that
    holds the enum does not have them.
    """

    FloatingDockWidgetTab = Kee[int](249)
    Tab = Kee[int](250)
    Widget = Kee[int](251)
    Sequence = Kee[int](252)
    ToolBarEx = Kee[int](252)
    DockWidget = Kee[int](253)
    ToolBar = Kee[int](254)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QMainWindowLayoutState'

  #  Qt's '~QMainWindowLayoutState()'. Naming it makes this a value class:
  #  Python owns every C++ QMainWindowLayoutState behind a cute one, and
  #  removes it by this ritual.
  __delete_ritual__ = 'ritual_ZN22QMainWindowLayoutStateD1Ev'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QMainWindowLayoutState, each read and written
  #  by rituals of its own. A member that is a value of a class is read in
  #  place: what reading it gives stands for the member itself, so a change
  #  made through it changes this object, as in C++. One that cannot be
  #  changed has no function writing it, and writing it is refused.
  rect = Field()
  mainWindow = Field()
  toolBarAreaLayout = Field()
  dockAreaLayout = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @rect.GET
  def _getRect(self) -> QRect:
    """
    Reads Qt's data member 'QRect QMainWindowLayoutState::rect' in place:
    what it gives stands for the member itself, and a change made through it
    changes this QMainWindowLayoutState. It keeps this object alive while it
    is held.
    """
    #  reads the data member QRect QMainWindowLayoutState::rect
    address = self.uglySide.call('ritual_get_22QMainWindowLayoutState4rect')
    from ..QtCore import QRect
    return QRect._cuteInside(address, self)

  @mainWindow.GET
  def _getMainWindow(self) -> Optional[QMainWindow]:
    """
    Reads Qt's data member 'QMainWindow *
    QMainWindowLayoutState::mainWindow'.
    """
    #  reads the data member QMainWindow * QMainWindowLayoutState::mainWindow
    address = self.uglySide.call(
        'ritual_get_22QMainWindowLayoutState10mainWindow',
    )
    from . import QMainWindow
    return QMainWindow._cuteAt(address)

  @toolBarAreaLayout.GET
  def _getToolBarAreaLayout(self) -> QToolBarAreaLayout:
    """
    Reads Qt's data member 'QToolBarAreaLayout
    QMainWindowLayoutState::toolBarAreaLayout' in place: what it gives stands
    for the member itself, and a change made through it changes this
    QMainWindowLayoutState. It keeps this object alive while it is held.
    """
    #  reads the data member QToolBarAreaLayout
    #      QMainWindowLayoutState::toolBarAreaLayout
    address = self.uglySide.call(
        'ritual_get_22QMainWindowLayoutState17toolBarAreaLayout',
    )
    from . import QToolBarAreaLayout
    return QToolBarAreaLayout._cuteInside(address, self)

  @dockAreaLayout.GET
  def _getDockAreaLayout(self) -> QDockAreaLayout:
    """
    Reads Qt's data member 'QDockAreaLayout
    QMainWindowLayoutState::dockAreaLayout' in place: what it gives stands
    for the member itself, and a change made through it changes this
    QMainWindowLayoutState. It keeps this object alive while it is held.
    """
    #  reads the data member QDockAreaLayout
    #      QMainWindowLayoutState::dockAreaLayout
    address = self.uglySide.call(
        'ritual_get_22QMainWindowLayoutState14dockAreaLayout',
    )
    from . import QDockAreaLayout
    return QDockAreaLayout._cuteInside(address, self)

  @overload(int)
  def itemAt(self, index: int) -> Tuple[Optional[QLayoutItem], int]:
    """
    Calls Qt's 'QLayoutItem *QMainWindowLayoutState::itemAt(int index, int
    *x) const'.

    Qt's own words: https://doc.qt.io/qt-6/qmainwindowlayoutstate.html#itemAt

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
    #  QLayoutItem *QMainWindowLayoutState::itemAt(int index, int *x) const
    x = ctypes.c_int()
    address = self.uglySide.call(
        'ritual_ZNK22QMainWindowLayoutState6itemAtEiPi',
        index, ctypes.addressof(x),
    )
    from . import QLayoutItem
    given = QLayoutItem._cuteAt(address)
    return given, x.value

  @overload(QWidget)
  @overload(NoneType)
  def contains(self, widget: Optional[QWidget]) -> bool:
    """
    Calls Qt's 'bool QMainWindowLayoutState::contains(QWidget *widget)
    const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qmainwindowlayoutstate.html#contains

    Parameters
    ----------

    widget : Optional[QWidget]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  bool QMainWindowLayoutState::contains(QWidget *widget) const
    return self.uglySide.call(
        'ritual_ZNK22QMainWindowLayoutState8containsEP7QWidget',
        self._addressOf(widget),
    )

  def centralWidget(self) -> Optional[QWidget]:
    """
    Calls Qt's 'QWidget *QMainWindowLayoutState::centralWidget() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qmainwindowlayoutstate.html#centralWidget

    Returns
    -------

    Optional[QWidget]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QWidget *QMainWindowLayoutState::centralWidget() const
    address = self.uglySide.call(
        'ritual_ZNK22QMainWindowLayoutState13centralWidgetEv',
    )
    from . import QWidget
    return QWidget._cuteAt(address)

  def isValid(self) -> bool:
    """
    Calls Qt's 'bool QMainWindowLayoutState::isValid() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qmainwindowlayoutstate.html#isValid
    """
    #  bool QMainWindowLayoutState::isValid() const
    return self.uglySide.call('ritual_ZNK22QMainWindowLayoutState7isValidEv')

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @rect.SET
  def _setRect(self, value: QRect) -> None:
    """
    Writes Qt's data member 'QRect QMainWindowLayoutState::rect'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    from ..QtCore import QRect
    if not isinstance(value, QRect):
      raise TypeException('rect', value, QRect)
    #  writes the data member QRect QMainWindowLayoutState::rect
    self.uglySide.call(
        'ritual_set_22QMainWindowLayoutState4rect', self._valueOf(value),
    )

  @mainWindow.SET
  def _setMainWindow(self, value: QMainWindow) -> None:
    """
    Writes Qt's data member 'QMainWindow *
    QMainWindowLayoutState::mainWindow'. Anything but what the member holds
    is refused with 'TypeException'.
    """
    from . import QMainWindow
    if not isinstance(value, (QMainWindow, NoneType)):
      raise TypeException('mainWindow', value, QMainWindow, NoneType)
    #  writes the data member QMainWindow *
    #      QMainWindowLayoutState::mainWindow
    self.uglySide.call(
        'ritual_set_22QMainWindowLayoutState10mainWindow',
        self._addressOf(value),
    )

  @toolBarAreaLayout.SET
  def _setToolBarAreaLayout(self, value: QToolBarAreaLayout) -> None:
    """
    Writes Qt's data member 'QToolBarAreaLayout
    QMainWindowLayoutState::toolBarAreaLayout'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    from . import QToolBarAreaLayout
    if not isinstance(value, QToolBarAreaLayout):
      raise TypeException('toolBarAreaLayout', value, QToolBarAreaLayout)
    #  writes the data member QToolBarAreaLayout
    #      QMainWindowLayoutState::toolBarAreaLayout
    self.uglySide.call(
        'ritual_set_22QMainWindowLayoutState17toolBarAreaLayout',
        self._valueOf(value),
    )

  @dockAreaLayout.SET
  def _setDockAreaLayout(self, value: QDockAreaLayout) -> None:
    """
    Writes Qt's data member 'QDockAreaLayout
    QMainWindowLayoutState::dockAreaLayout'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    from . import QDockAreaLayout
    if not isinstance(value, QDockAreaLayout):
      raise TypeException('dockAreaLayout', value, QDockAreaLayout)
    #  writes the data member QDockAreaLayout
    #      QMainWindowLayoutState::dockAreaLayout
    self.uglySide.call(
        'ritual_set_22QMainWindowLayoutState14dockAreaLayout',
        self._valueOf(value),
    )

  @overload(QWidget)
  @overload(NoneType)
  def setCentralWidget(self, widget: Optional[QWidget]) -> None:
    """
    Calls Qt's 'void QMainWindowLayoutState::setCentralWidget(QWidget
    *widget)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qmainwindowlayoutstate.html#setCentralWidget

    Parameters
    ----------

    widget : Optional[QWidget]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QMainWindowLayoutState::setCentralWidget(QWidget *widget)
    self.uglySide.call(
        'ritual_ZN22QMainWindowLayoutState16setCentralWidgetEP7QWidget',
        self._addressOf(widget),
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __copy__(self) -> QMainWindowLayoutState:
    """
    Gives a new QMainWindowLayoutState made by Qt's copy constructor: a C++
    QMainWindowLayoutState of its own, which Python owns, holding what this
    one holds.
    """
    return QMainWindowLayoutState(self)

  def __deepcopy__(self, memo: dict) -> QMainWindowLayoutState:
    """As '__copy__': C++ copies a QMainWindowLayoutState whole."""
    return QMainWindowLayoutState(self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload(THIS)
  def __init__(self, other: QMainWindowLayoutState) -> None:
    """
    Notes what was given, for Qt's
    'QMainWindowLayoutState::QMainWindowLayoutState(const
    QMainWindowLayoutState &other)', which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qmainwindowlayoutstate.html#QMainWindowLayoutState

    Parameters
    ----------

    other : QMainWindowLayoutState
      Passed on as a value: Qt reads the C++ QMainWindowLayoutState, which
      stays Python's own.
    """
    #  QMainWindowLayoutState::QMainWindowLayoutState(const
    #      QMainWindowLayoutState &other)
    self._noteCreation(QMainWindowLayoutState, lambda: Rituals.call(
        'ritual_ZN22QMainWindowLayoutStateC1ERKS_', self._valueOf(other),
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

  def deleteCentralWidgetItem(self) -> None:
    """
    Calls Qt's 'void QMainWindowLayoutState::deleteCentralWidgetItem()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qmainwindowlayoutstate.html
    """
    #  void QMainWindowLayoutState::deleteCentralWidgetItem()
    self.uglySide.call(
        'ritual_ZN22QMainWindowLayoutState23deleteCentralWidgetItemEv',
    )

  def clear(self) -> None:
    """
    Calls Qt's 'void QMainWindowLayoutState::clear()'.

    Qt's own words: https://doc.qt.io/qt-6/qmainwindowlayoutstate.html#clear
    """
    #  void QMainWindowLayoutState::clear()
    self.uglySide.call('ritual_ZN22QMainWindowLayoutState5clearEv')

  @staticmethod
  def apply(*__, **_) -> Never:
    """
    Qt's 'void QMainWindowLayoutState::apply(QWidgetAnimator::AnimationRule
    rule)': leans on
    'QDockAreaLayout::apply(QWidgetAnimator::AnimationRule)', which Qt's
    source does not mark for use from outside Qt and has no code for that
    could be taken.
    """
    raise NotImplementedError(
        "'QMainWindowLayoutState.apply' has no cute function yet. Qt's "
        "'void QMainWindowLayoutState::apply(QWidgetAnimator::AnimationRule "
        "rule)': leans on "
        "'QDockAreaLayout::apply(QWidgetAnimator::AnimationRule)', which "
        "Qt's source does not mark for use from outside Qt and has no code "
        "for that could be taken.")

  @staticmethod
  def checkFormat(*__, **_) -> Never:
    """
    Qt's 'bool QMainWindowLayoutState::checkFormat(QDataStream &stream)':
    leans on 'operator>>(QDataStream&,
    QMainWindowLayoutState::StateMarkers&)', which Qt's source does not mark
    for use from outside Qt and has no code for that could be taken.
    """
    raise NotImplementedError(
        "'QMainWindowLayoutState.checkFormat' has no cute function yet. "
        "Qt's 'bool QMainWindowLayoutState::checkFormat(QDataStream "
        "&stream)': leans on 'operator>>(QDataStream&, "
        "QMainWindowLayoutState::StateMarkers&)', which Qt's source does "
        "not mark for use from outside Qt and has no code for that could be "
        "taken.")

  @staticmethod
  def deleteAllLayoutItems(*__, **_) -> Never:
    """
    Qt's 'void QMainWindowLayoutState::deleteAllLayoutItems()': leans on
    'QDockAreaLayoutItem::QDockAreaLayoutItem(QDockAreaLayoutItem const&)',
    which Qt's source does not mark for use from outside Qt and has no code
    for that could be taken.
    """
    raise NotImplementedError(
        "'QMainWindowLayoutState.deleteAllLayoutItems' has no cute function "
        "yet. Qt's 'void QMainWindowLayoutState::deleteAllLayoutItems()': "
        "leans on "
        "'QDockAreaLayoutItem::QDockAreaLayoutItem(QDockAreaLayoutItem "
        "const&)', which Qt's source does not mark for use from outside Qt "
        "and has no code for that could be taken.")

  @staticmethod
  def fitLayout(*__, **_) -> Never:
    """
    Qt's 'void QMainWindowLayoutState::fitLayout()': leans on
    'QDockAreaLayout::getGrid(QList<QLayoutStruct>*, QList<QLayoutStruct>*)',
    which Qt's source does not mark for use from outside Qt and has no code
    for that could be taken.
    """
    raise NotImplementedError(
        "'QMainWindowLayoutState.fitLayout' has no cute function yet. Qt's "
        "'void QMainWindowLayoutState::fitLayout()': leans on "
        "'QDockAreaLayout::getGrid(QList<QLayoutStruct>*, "
        "QList<QLayoutStruct>*)', which Qt's source does not mark for use "
        "from outside Qt and has no code for that could be taken.")

  @staticmethod
  def fits(*__, **_) -> Never:
    """
    Qt's 'bool QMainWindowLayoutState::fits() const': leans on 'QSize
    QDockAreaLayout::size_helper<QSize (QDockAreaLayoutInfo::*)() const,
    QSize (QLayoutItem::*)() const>(QSize (QDockAreaLayoutInfo::*)() const,
    QSize (QLayoutItem::*)() const) const', which Qt's source does not mark
    for use from outside Qt and has no code for that could be taken.
    """
    raise NotImplementedError(
        "'QMainWindowLayoutState.fits' has no cute function yet. Qt's 'bool "
        "QMainWindowLayoutState::fits() const': leans on 'QSize "
        "QDockAreaLayout::size_helper<QSize (QDockAreaLayoutInfo::*)() "
        "const, QSize (QLayoutItem::*)() const>(QSize "
        "(QDockAreaLayoutInfo::*)() const, QSize (QLayoutItem::*)() const) "
        "const', which Qt's source does not mark for use from outside Qt "
        "and has no code for that could be taken.")

  @staticmethod
  def gapIndex(*__, **_) -> Never:
    """
    Qt's 'QList<int> QMainWindowLayoutState::gapIndex(QWidget *widget, const
    QPoint &pos) const': leans on 'QDockWidgetGroupWindow::staticMetaObject',
    which Qt's source does not mark for use from outside Qt and has no code
    for that could be taken.
    """
    raise NotImplementedError(
        "'QMainWindowLayoutState.gapIndex' has no cute function yet. Qt's "
        "'QList<int> QMainWindowLayoutState::gapIndex(QWidget *widget, "
        "const QPoint &pos) const': leans on "
        "'QDockWidgetGroupWindow::staticMetaObject', which Qt's source does "
        "not mark for use from outside Qt and has no code for that could be "
        "taken.")

  @staticmethod
  def gapRect(*__, **_) -> Never:
    """
    Qt's 'QRect QMainWindowLayoutState::gapRect(const QList<int> &path)
    const': leans on 'QDockAreaLayout::gapRect(QList<int> const&) const',
    which Qt's source does not mark for use from outside Qt and has no code
    for that could be taken.
    """
    raise NotImplementedError(
        "'QMainWindowLayoutState.gapRect' has no cute function yet. Qt's "
        "'QRect QMainWindowLayoutState::gapRect(const QList<int> &path) "
        "const': leans on 'QDockAreaLayout::gapRect(QList<int> const&) "
        "const', which Qt's source does not mark for use from outside Qt "
        "and has no code for that could be taken.")

  @staticmethod
  def indexOf(*__, **_) -> Never:
    """
    Qt's 'QList<int> QMainWindowLayoutState::indexOf(QWidget *widget) const':
    leans on 'QDockWidgetGroupWindow::staticMetaObject', which Qt's source
    does not mark for use from outside Qt and has no code for that could be
    taken.
    """
    raise NotImplementedError(
        "'QMainWindowLayoutState.indexOf' has no cute function yet. Qt's "
        "'QList<int> QMainWindowLayoutState::indexOf(QWidget *widget) "
        "const': leans on 'QDockWidgetGroupWindow::staticMetaObject', which "
        "Qt's source does not mark for use from outside Qt and has no code "
        "for that could be taken.")

  @staticmethod
  def insertGap(*__, **_) -> Never:
    """
    Qt's 'bool QMainWindowLayoutState::insertGap(const QList<int> &path,
    QLayoutItem *item)': leans on 'QDockWidgetGroupWindow::staticMetaObject',
    which Qt's source does not mark for use from outside Qt and has no code
    for that could be taken.
    """
    raise NotImplementedError(
        "'QMainWindowLayoutState.insertGap' has no cute function yet. Qt's "
        "'bool QMainWindowLayoutState::insertGap(const QList<int> &path, "
        "QLayoutItem *item)': leans on "
        "'QDockWidgetGroupWindow::staticMetaObject', which Qt's source does "
        "not mark for use from outside Qt and has no code for that could be "
        "taken.")

  @staticmethod
  def item(*__, **_) -> Never:
    """
    Qt's 'QLayoutItem *QMainWindowLayoutState::item(const QList<int> &path)':
    leans on 'QDockAreaLayoutItem::QDockAreaLayoutItem(QDockAreaLayoutItem
    const&)', which Qt's source does not mark for use from outside Qt and has
    no code for that could be taken.
    """
    raise NotImplementedError(
        "'QMainWindowLayoutState.item' has no cute function yet. Qt's "
        "'QLayoutItem *QMainWindowLayoutState::item(const QList<int> "
        "&path)': leans on "
        "'QDockAreaLayoutItem::QDockAreaLayoutItem(QDockAreaLayoutItem "
        "const&)', which Qt's source does not mark for use from outside Qt "
        "and has no code for that could be taken.")

  @staticmethod
  def itemRect(*__, **_) -> Never:
    """
    Qt's 'QRect QMainWindowLayoutState::itemRect(const QList<int> &path)
    const': leans on 'QDockWidgetGroupWindow::staticMetaObject', which Qt's
    source does not mark for use from outside Qt and has no code for that
    could be taken.
    """
    raise NotImplementedError(
        "'QMainWindowLayoutState.itemRect' has no cute function yet. Qt's "
        "'QRect QMainWindowLayoutState::itemRect(const QList<int> &path) "
        "const': leans on 'QDockWidgetGroupWindow::staticMetaObject', which "
        "Qt's source does not mark for use from outside Qt and has no code "
        "for that could be taken.")

  @staticmethod
  def minimumSize(*__, **_) -> Never:
    """
    Qt's 'QSize QMainWindowLayoutState::minimumSize() const': leans on 'QSize
    QDockAreaLayout::size_helper<QSize (QDockAreaLayoutInfo::*)() const,
    QSize (QLayoutItem::*)() const>(QSize (QDockAreaLayoutInfo::*)() const,
    QSize (QLayoutItem::*)() const) const', which Qt's source does not mark
    for use from outside Qt and has no code for that could be taken.
    """
    raise NotImplementedError(
        "'QMainWindowLayoutState.minimumSize' has no cute function yet. "
        "Qt's 'QSize QMainWindowLayoutState::minimumSize() const': leans on "
        "'QSize QDockAreaLayout::size_helper<QSize "
        "(QDockAreaLayoutInfo::*)() const, QSize (QLayoutItem::*)() "
        "const>(QSize (QDockAreaLayoutInfo::*)() const, QSize "
        "(QLayoutItem::*)() const) const', which Qt's source does not mark "
        "for use from outside Qt and has no code for that could be taken.")

  @staticmethod
  def plug(*__, **_) -> Never:
    """
    Qt's 'QLayoutItem *QMainWindowLayoutState::plug(const QList<int> &path)':
    leans on 'QDockAreaLayoutItem::QDockAreaLayoutItem(QDockAreaLayoutItem
    const&)', which Qt's source does not mark for use from outside Qt and has
    no code for that could be taken.
    """
    raise NotImplementedError(
        "'QMainWindowLayoutState.plug' has no cute function yet. Qt's "
        "'QLayoutItem *QMainWindowLayoutState::plug(const QList<int> "
        "&path)': leans on "
        "'QDockAreaLayoutItem::QDockAreaLayoutItem(QDockAreaLayoutItem "
        "const&)', which Qt's source does not mark for use from outside Qt "
        "and has no code for that could be taken.")

  @staticmethod
  def remove(*__, **_) -> Never:
    """
    - Qt's 'void QMainWindowLayoutState::remove(const QList<int> &path)':
      leans on 'QToolBarAreaLayout::remove(QList<int> const&)', which Qt's
      source does not mark for use from outside Qt and has no code for that
      could be taken.
    - Qt's 'void QMainWindowLayoutState::remove(QLayoutItem *item)': leans on
      'QToolBarAreaLayout::remove(QLayoutItem*)', which Qt's source does not
      mark for use from outside Qt and has no code for that could be taken.
    """
    raise NotImplementedError(
        "'QMainWindowLayoutState.remove' has no cute function yet. Qt's "
        "'void QMainWindowLayoutState::remove(const QList<int> &path)': "
        "leans on 'QToolBarAreaLayout::remove(QList<int> const&)', which "
        "Qt's source does not mark for use from outside Qt and has no code "
        "for that could be taken. Qt's 'void "
        "QMainWindowLayoutState::remove(QLayoutItem *item)': leans on "
        "'QToolBarAreaLayout::remove(QLayoutItem*)', which Qt's source does "
        "not mark for use from outside Qt and has no code for that could be "
        "taken.")

  @staticmethod
  def restoreState(*__, **_) -> Never:
    """
    Qt's 'bool QMainWindowLayoutState::restoreState(QDataStream &stream,
    const QMainWindowLayoutState &oldState)': Qt's library has no name for
    it, and its code in Qt's source does not compile apart from its file: use
    of undeclared identifier 'qt_mainwindow_layout'.
    """
    raise NotImplementedError(
        "'QMainWindowLayoutState.restoreState' has no cute function yet. "
        "Qt's 'bool QMainWindowLayoutState::restoreState(QDataStream "
        "&stream, const QMainWindowLayoutState &oldState)': Qt's library "
        "has no name for it, and its code in Qt's source does not compile "
        "apart from its file: use of undeclared identifier "
        "'qt_mainwindow_layout'.")

  @staticmethod
  def saveState(*__, **_) -> Never:
    """
    Qt's 'void QMainWindowLayoutState::saveState(QDataStream &stream) const':
    leans on 'QDockWidgetGroupWindow::staticMetaObject', which Qt's source
    does not mark for use from outside Qt and has no code for that could be
    taken.
    """
    raise NotImplementedError(
        "'QMainWindowLayoutState.saveState' has no cute function yet. Qt's "
        "'void QMainWindowLayoutState::saveState(QDataStream &stream) "
        "const': leans on 'QDockWidgetGroupWindow::staticMetaObject', which "
        "Qt's source does not mark for use from outside Qt and has no code "
        "for that could be taken.")

  @staticmethod
  def sizeHint(*__, **_) -> Never:
    """
    Qt's 'QSize QMainWindowLayoutState::sizeHint() const': leans on 'QSize
    QDockAreaLayout::size_helper<QSize (QDockAreaLayoutInfo::*)() const,
    QSize (QLayoutItem::*)() const>(QSize (QDockAreaLayoutInfo::*)() const,
    QSize (QLayoutItem::*)() const) const', which Qt's source does not mark
    for use from outside Qt and has no code for that could be taken.
    """
    raise NotImplementedError(
        "'QMainWindowLayoutState.sizeHint' has no cute function yet. Qt's "
        "'QSize QMainWindowLayoutState::sizeHint() const': leans on 'QSize "
        "QDockAreaLayout::size_helper<QSize (QDockAreaLayoutInfo::*)() "
        "const, QSize (QLayoutItem::*)() const>(QSize "
        "(QDockAreaLayoutInfo::*)() const, QSize (QLayoutItem::*)() const) "
        "const', which Qt's source does not mark for use from outside Qt "
        "and has no code for that could be taken.")

  @staticmethod
  def takeAt(*__, **_) -> Never:
    """
    Qt's 'QLayoutItem *QMainWindowLayoutState::takeAt(int index, int *x)':
    leans on 'lcQpaDockWidgets()', which Qt's source does not mark for use
    from outside Qt and has no code for that could be taken.
    """
    raise NotImplementedError(
        "'QMainWindowLayoutState.takeAt' has no cute function yet. Qt's "
        "'QLayoutItem *QMainWindowLayoutState::takeAt(int index, int *x)': "
        "leans on 'lcQpaDockWidgets()', which Qt's source does not mark for "
        "use from outside Qt and has no code for that could be taken.")

  @staticmethod
  def unplug(*__, **_) -> Never:
    """
    Qt's 'QLayoutItem *QMainWindowLayoutState::unplug(const QList<int> &path,
    QMainWindowLayoutState *savedState)': leans on
    'QDockAreaLayoutItem::QDockAreaLayoutItem(QDockAreaLayoutItem const&)',
    which Qt's source does not mark for use from outside Qt and has no code
    for that could be taken.
    """
    raise NotImplementedError(
        "'QMainWindowLayoutState.unplug' has no cute function yet. Qt's "
        "'QLayoutItem *QMainWindowLayoutState::unplug(const QList<int> "
        "&path, QMainWindowLayoutState *savedState)': leans on "
        "'QDockAreaLayoutItem::QDockAreaLayoutItem(QDockAreaLayoutItem "
        "const&)', which Qt's source does not mark for use from outside Qt "
        "and has no code for that could be taken.")
