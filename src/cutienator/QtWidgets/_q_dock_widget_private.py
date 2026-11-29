"""
QDockWidgetPrivate binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtWidgets/6.12.0/QtWidgets/private/qdockwidget_p.h, Qt 6.12.0. Changes
#  made here are lost.
#
#  Qt means QDockWidgetPrivate to be private: it declares the class in a
#  header it calls private. cutienator does not care. Qt hands objects of the
#  class out all the same, and a class we are handed is a class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.keenum import Kee
from worktoy.waitaminute import TypeException

from ..cute import CuteFlags, CuteNum, WAIT
from ..occult import Rituals
from ..QtCore import Qt, QInternal
from . import QDockWidget, QTabWidget, QWidgetPrivate

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Never, Optional

  from ..QtGui import QResizeEvent
else:
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  QResizeEvent = WAIT['QResizeEvent']

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class QDockWidgetPrivate(QWidgetPrivate):
  """
  The cute side of Qt's QDockWidgetPrivate: a plain Python object standing in
  front of one C++ QDockWidgetPrivate.

  It is built on the cute 'QWidgetPrivate', as Qt's QDockWidgetPrivate is
  built on Qt's QWidgetPrivate, and has everything that class has.

  What exists
  -----------

  Every function of Qt's QDockWidgetPrivate that has a ritual and that Python
  can call so far, 5 names in all: 'q_func', 'toggleView', 'toggleTopLevel',
  'toDockWidgetArea', 'recalculatePressPos'. It can be made from Python, in 1
  way; see '__init__'. The data members of Qt's QDockWidgetPrivate that
  Python can read are attributes, 10 in all: 'tabPosition', 'features',
  'allowedAreas', 'font', 'toggleViewAction', 'undockedGeometry',
  'fixedWindowTitle', 'dockedWindowTitle', 'closed', 'resizer'; see the
  section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'const QDockWidget *QDockWidgetPrivate::q_func() const': takes in
    Python what 'QDockWidget *QDockWidgetPrivate::q_func()' takes.
  - Qt's 'reads the data member DragState * QDockWidgetPrivate::state': gives
    'QDockWidgetPrivate::DragState', which has no cute class yet.

  What has no ritual
  ------------------

  18 of the 25 functions Qt declares: 13 Qt's library has no name for it, and
  its code in Qt's source does not compile apart from its file; 3 leans on
  'QDockWidgetPrivate; 1 leans on 'QDockWidgetGroupWindow; 1 leans on
  'QWidgetResizeHandler.

  What to expect
  --------------

  - The C++ QDockWidgetPrivate is created at the first use, not by
    'QDockWidgetPrivate(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++ QDockWidgetPrivate.
  - Each name of Qt's QDockWidgetPrivate that has no cute function yet,
    'endDrag', 'initDrag', 'isAnimating', 'isTabbed',
    'mouseDoubleClickEvent', 'mouseMoveEvent', 'mousePressEvent',
    'mouseReleaseEvent', 'moveEvent', 'nonClientAreaMouseEvent', 'plug',
    'setFloating', 'setResizerActive', 'setWindowState', 'startDrag',
    'unplug', 'updateButtons', holds a function that raises
    'NotImplementedError', and its docstring says why.
  """

  #  The enums Qt writes inside QDockWidgetPrivate, each a class in here as
  #  in C++, and the names Qt has for the combinations of its flags enums.

  class DragScope(CuteNum, scoped=True):
    """
    The enum 'QDockWidgetPrivate::DragScope' of Qt, with the 2 names Qt gives
    in it. C++ keeps these names inside the enum, so the class that holds the
    enum does not have them.
    """

    Group = Kee[int](0)
    Widget = Kee[int](1)

  class EndDragMode(CuteNum, scoped=True):
    """
    The enum 'QDockWidgetPrivate::EndDragMode' of Qt, with the 2 names Qt
    gives in it. C++ keeps these names inside the enum, so the class that
    holds the enum does not have them.
    """

    LocationChange = Kee[int](0)
    Abort = Kee[int](1)

  class WindowState(CuteFlags, scoped=True):
    """
    The flags enum 'QDockWidgetPrivate::WindowState' of Qt, with the 2 names
    Qt gives in it. Qt names the type of its combinations
    'QDockWidgetPrivate::WindowStates'. C++ keeps these names inside the
    enum, so the class that holds the enum does not have them.
    """

    Unplug = 0x1
    Floating = 0x2

  WindowStates = WindowState

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @staticmethod
  @overload(QInternal.DockPosition)
  def toDockWidgetArea(pos: QInternal.DockPosition) -> Qt.DockWidgetArea:
    """
    Calls Qt's 'Qt::DockWidgetArea
    QDockWidgetPrivate::toDockWidgetArea(QInternal::DockPosition pos)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qdockwidgetprivate.html#toDockWidgetArea

    Parameters
    ----------

    pos : QInternal.DockPosition
      Passed on as its number.

    Returns
    -------

    Qt.DockWidgetArea
      The member standing for the number Qt gave back. For a number Qt gives
      no name it is the member without a name that
      'Qt.DockWidgetArea(number)' gives.
    """
    #  Qt::DockWidgetArea
    #      QDockWidgetPrivate::toDockWidgetArea(QInternal::DockPosition pos)
    return Qt.DockWidgetArea(Rituals.call(
        'ritual_ZN18QDockWidgetPrivate16toDockWidgetAreaEN9QInternal12DockP'
        'ositionE',
        pos.value,
    ))

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QDockWidgetPrivate'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QDockWidgetPrivate, each read and written by
  #  rituals of its own. A member that is a value of a class is read in
  #  place: what reading it gives stands for the member itself, so a change
  #  made through it changes this object, as in C++. One that cannot be
  #  changed has no function writing it, and writing it is refused.
  tabPosition = Field()
  features = Field()
  allowedAreas = Field()
  font = Field()
  toggleViewAction = Field()
  undockedGeometry = Field()
  fixedWindowTitle = Field()
  dockedWindowTitle = Field()
  closed = Field()
  resizer = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @tabPosition.GET
  def _getTabPosition(self) -> QTabWidget.TabPosition:
    """
    Reads Qt's data member 'QTabWidget::TabPosition
    QDockWidgetPrivate::tabPosition'.
    """
    #  reads the data member QTabWidget::TabPosition
    #      QDockWidgetPrivate::tabPosition
    return QTabWidget.TabPosition(self.uglySide.call(
        'ritual_get_18QDockWidgetPrivate11tabPosition',
    ))

  @features.GET
  def _getFeatures(self) -> QDockWidget.DockWidgetFeatures:
    """
    Reads Qt's data member 'QDockWidget::DockWidgetFeatures
    QDockWidgetPrivate::features'.
    """
    #  reads the data member QDockWidget::DockWidgetFeatures
    #      QDockWidgetPrivate::features
    return QDockWidget.DockWidgetFeatures(self.uglySide.call(
        'ritual_get_18QDockWidgetPrivate8features',
    ))

  @allowedAreas.GET
  def _getAllowedAreas(self) -> Qt.DockWidgetAreas:
    """
    Reads Qt's data member 'Qt::DockWidgetAreas
    QDockWidgetPrivate::allowedAreas'.
    """
    #  reads the data member Qt::DockWidgetAreas
    #      QDockWidgetPrivate::allowedAreas
    return Qt.DockWidgetAreas(self.uglySide.call(
        'ritual_get_18QDockWidgetPrivate12allowedAreas',
    ))

  @font.GET
  def _getFont(self) -> QFont:
    """
    Reads Qt's data member 'QFont QDockWidgetPrivate::font' in place: what it
    gives stands for the member itself, and a change made through it changes
    this QDockWidgetPrivate. It keeps this object alive while it is held.
    """
    #  reads the data member QFont QDockWidgetPrivate::font
    address = self.uglySide.call('ritual_get_18QDockWidgetPrivate4font')
    from ..QtGui import QFont
    return QFont._cuteInside(address, self)

  @toggleViewAction.GET
  def _getToggleViewAction(self) -> Optional[QAction]:
    """
    Reads Qt's data member 'QAction * QDockWidgetPrivate::toggleViewAction'.
    """
    #  reads the data member QAction * QDockWidgetPrivate::toggleViewAction
    address = self.uglySide.call(
        'ritual_get_18QDockWidgetPrivate16toggleViewAction',
    )
    from ..QtGui import QAction
    return QAction._cuteAt(address)

  @undockedGeometry.GET
  def _getUndockedGeometry(self) -> QRect:
    """
    Reads Qt's data member 'QRect QDockWidgetPrivate::undockedGeometry' in
    place: what it gives stands for the member itself, and a change made
    through it changes this QDockWidgetPrivate. It keeps this object alive
    while it is held.
    """
    #  reads the data member QRect QDockWidgetPrivate::undockedGeometry
    address = self.uglySide.call(
        'ritual_get_18QDockWidgetPrivate16undockedGeometry',
    )
    from ..QtCore import QRect
    return QRect._cuteInside(address, self)

  @fixedWindowTitle.GET
  def _getFixedWindowTitle(self) -> str:
    """
    Reads Qt's data member 'QString QDockWidgetPrivate::fixedWindowTitle'.
    """
    #  reads the data member QString QDockWidgetPrivate::fixedWindowTitle
    return self.uglySide.call(
        'ritual_get_18QDockWidgetPrivate16fixedWindowTitle',
    )

  @dockedWindowTitle.GET
  def _getDockedWindowTitle(self) -> str:
    """
    Reads Qt's data member 'QString QDockWidgetPrivate::dockedWindowTitle'.
    """
    #  reads the data member QString QDockWidgetPrivate::dockedWindowTitle
    return self.uglySide.call(
        'ritual_get_18QDockWidgetPrivate17dockedWindowTitle',
    )

  @closed.GET
  def _getClosed(self) -> bool:
    """
    Reads Qt's data member 'bool QDockWidgetPrivate::closed'.
    """
    #  reads the data member bool QDockWidgetPrivate::closed
    return self.uglySide.call('ritual_get_18QDockWidgetPrivate6closed')

  @resizer.GET
  def _getResizer(self) -> Optional[QWidgetResizeHandler]:
    """
    Reads Qt's data member 'QWidgetResizeHandler *
    QDockWidgetPrivate::resizer'.
    """
    #  reads the data member QWidgetResizeHandler *
    #      QDockWidgetPrivate::resizer
    address = self.uglySide.call('ritual_get_18QDockWidgetPrivate7resizer')
    from . import QWidgetResizeHandler
    return QWidgetResizeHandler._cuteAt(address)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @tabPosition.SET
  def _setTabPosition(self, value: QTabWidget.TabPosition) -> None:
    """
    Writes Qt's data member 'QTabWidget::TabPosition
    QDockWidgetPrivate::tabPosition'. Anything but what the member holds is
    refused with 'TypeException'.
    """
    if not isinstance(value, QTabWidget.TabPosition):
      raise TypeException('tabPosition', value, QTabWidget.TabPosition)
    #  writes the data member QTabWidget::TabPosition
    #      QDockWidgetPrivate::tabPosition
    self.uglySide.call(
        'ritual_set_18QDockWidgetPrivate11tabPosition', value.value,
    )

  @features.SET
  def _setFeatures(self, value: QDockWidget.DockWidgetFeatures) -> None:
    """
    Writes Qt's data member 'QDockWidget::DockWidgetFeatures
    QDockWidgetPrivate::features'. Anything but what the member holds is
    refused with 'TypeException'.
    """
    if not isinstance(value, QDockWidget.DockWidgetFeatures):
      raise TypeException('features', value, QDockWidget.DockWidgetFeatures)
    #  writes the data member QDockWidget::DockWidgetFeatures
    #      QDockWidgetPrivate::features
    self.uglySide.call(
        'ritual_set_18QDockWidgetPrivate8features', value.value,
    )

  @allowedAreas.SET
  def _setAllowedAreas(self, value: Qt.DockWidgetAreas) -> None:
    """
    Writes Qt's data member 'Qt::DockWidgetAreas
    QDockWidgetPrivate::allowedAreas'. Anything but what the member holds is
    refused with 'TypeException'.
    """
    if not isinstance(value, Qt.DockWidgetAreas):
      raise TypeException('allowedAreas', value, Qt.DockWidgetAreas)
    #  writes the data member Qt::DockWidgetAreas
    #      QDockWidgetPrivate::allowedAreas
    self.uglySide.call(
        'ritual_set_18QDockWidgetPrivate12allowedAreas', value.value,
    )

  @font.SET
  def _setFont(self, value: QFont) -> None:
    """
    Writes Qt's data member 'QFont QDockWidgetPrivate::font'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    from ..QtGui import QFont
    if not isinstance(value, QFont):
      raise TypeException('font', value, QFont)
    #  writes the data member QFont QDockWidgetPrivate::font
    self.uglySide.call(
        'ritual_set_18QDockWidgetPrivate4font', self._valueOf(value),
    )

  @toggleViewAction.SET
  def _setToggleViewAction(self, value: QAction) -> None:
    """
    Writes Qt's data member 'QAction * QDockWidgetPrivate::toggleViewAction'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    from ..QtGui import QAction
    if not isinstance(value, (QAction, NoneType)):
      raise TypeException('toggleViewAction', value, QAction, NoneType)
    #  writes the data member QAction * QDockWidgetPrivate::toggleViewAction
    self.uglySide.call(
        'ritual_set_18QDockWidgetPrivate16toggleViewAction',
        self._addressOf(value),
    )

  @undockedGeometry.SET
  def _setUndockedGeometry(self, value: QRect) -> None:
    """
    Writes Qt's data member 'QRect QDockWidgetPrivate::undockedGeometry'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    from ..QtCore import QRect
    if not isinstance(value, QRect):
      raise TypeException('undockedGeometry', value, QRect)
    #  writes the data member QRect QDockWidgetPrivate::undockedGeometry
    self.uglySide.call(
        'ritual_set_18QDockWidgetPrivate16undockedGeometry',
        self._valueOf(value),
    )

  @fixedWindowTitle.SET
  def _setFixedWindowTitle(self, value: str) -> None:
    """
    Writes Qt's data member 'QString QDockWidgetPrivate::fixedWindowTitle'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, str):
      raise TypeException('fixedWindowTitle', value, str)
    #  writes the data member QString QDockWidgetPrivate::fixedWindowTitle
    self.uglySide.call(
        'ritual_set_18QDockWidgetPrivate16fixedWindowTitle', value,
    )

  @dockedWindowTitle.SET
  def _setDockedWindowTitle(self, value: str) -> None:
    """
    Writes Qt's data member 'QString QDockWidgetPrivate::dockedWindowTitle'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, str):
      raise TypeException('dockedWindowTitle', value, str)
    #  writes the data member QString QDockWidgetPrivate::dockedWindowTitle
    self.uglySide.call(
        'ritual_set_18QDockWidgetPrivate17dockedWindowTitle', value,
    )

  @closed.SET
  def _setClosed(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool QDockWidgetPrivate::closed'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('closed', value, bool)
    #  writes the data member bool QDockWidgetPrivate::closed
    self.uglySide.call('ritual_set_18QDockWidgetPrivate6closed', value)

  @resizer.SET
  def _setResizer(self, value: QWidgetResizeHandler) -> None:
    """
    Writes Qt's data member 'QWidgetResizeHandler *
    QDockWidgetPrivate::resizer'. Anything but what the member holds is
    refused with 'TypeException'.
    """
    from . import QWidgetResizeHandler
    if not isinstance(value, (QWidgetResizeHandler, NoneType)):
      raise TypeException('resizer', value, QWidgetResizeHandler, NoneType)
    #  writes the data member QWidgetResizeHandler *
    #      QDockWidgetPrivate::resizer
    self.uglySide.call(
        'ritual_set_18QDockWidgetPrivate7resizer', self._addressOf(value),
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload()
  def __init__(self) -> None:
    """
    Notes what was given, for Qt's
    'QDockWidgetPrivate::QDockWidgetPrivate()', which is called at the first
    use.

    Qt's own words:
    https://doc.qt.io/qt-6/qdockwidgetprivate.html#QDockWidgetPrivate
    """
    #  QDockWidgetPrivate::QDockWidgetPrivate()
    self._noteCreation(QDockWidgetPrivate, lambda: Rituals.call(
        'ritual_ZN18QDockWidgetPrivateC1Ev',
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

  def q_func(self) -> Optional[QDockWidget]:
    """
    Calls Qt's 'QDockWidget *QDockWidgetPrivate::q_func()'.

    Qt's own words: https://doc.qt.io/qt-6/qdockwidgetprivate.html#q_func

    Returns
    -------

    Optional[QDockWidget]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QDockWidget *QDockWidgetPrivate::q_func()
    address = self.uglySide.call('ritual_ZN18QDockWidgetPrivate6q_funcEv')
    return QDockWidget._cuteAt(address)

  @overload(bool)
  def toggleView(self, b: bool) -> None:
    """
    Calls Qt's 'void QDockWidgetPrivate::toggleView(bool a0)'.

    Qt's own words: https://doc.qt.io/qt-6/qdockwidgetprivate.html#toggleView

    Parameters
    ----------

    b : bool
      Passed on as it is.
    """
    #  void QDockWidgetPrivate::toggleView(bool a0)
    self.uglySide.call('ritual_ZN18QDockWidgetPrivate10toggleViewEb', b)

  def toggleTopLevel(self) -> None:
    """
    Calls Qt's 'void QDockWidgetPrivate::toggleTopLevel()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qdockwidgetprivate.html#toggleTopLevel
    """
    #  void QDockWidgetPrivate::toggleTopLevel()
    self.uglySide.call('ritual_ZN18QDockWidgetPrivate14toggleTopLevelEv')

  @overload(QResizeEvent)
  @overload(NoneType)
  def recalculatePressPos(self, event: Optional[QResizeEvent]) -> None:
    """
    Calls Qt's 'void QDockWidgetPrivate::recalculatePressPos(QResizeEvent
    *event)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qdockwidgetprivate.html#recalculatePressPos

    Parameters
    ----------

    event : Optional[QResizeEvent]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QDockWidgetPrivate::recalculatePressPos(QResizeEvent *event)
    self.uglySide.call(
        'ritual_ZN18QDockWidgetPrivate19recalculatePressPosEP12QResizeEvent',
        self._addressOf(event),
    )

  @staticmethod
  def endDrag(*__, **_) -> Never:
    """
    Qt's 'void QDockWidgetPrivate::endDrag(EndDragMode mode)': Qt's library
    has no name for it, and its code in Qt's source does not compile apart
    from its file: use of undeclared identifier 'qt_mainwindow_layout'.
    """
    raise NotImplementedError(
        "'QDockWidgetPrivate.endDrag' has no cute function yet. Qt's 'void "
        "QDockWidgetPrivate::endDrag(EndDragMode mode)': Qt's library has "
        "no name for it, and its code in Qt's source does not compile apart "
        "from its file: use of undeclared identifier 'qt_mainwindow_layout'."
    )

  @staticmethod
  def initDrag(*__, **_) -> Never:
    """
    Qt's 'void QDockWidgetPrivate::initDrag(const QPoint &pos, bool nca)':
    Qt's library has no name for it, and its code in Qt's source does not
    compile apart from its file: use of undeclared identifier
    'qt_mainwindow_layout_from_dock'.
    """
    raise NotImplementedError(
        "'QDockWidgetPrivate.initDrag' has no cute function yet. Qt's 'void "
        "QDockWidgetPrivate::initDrag(const QPoint &pos, bool nca)': Qt's "
        "library has no name for it, and its code in Qt's source does not "
        "compile apart from its file: use of undeclared identifier "
        "'qt_mainwindow_layout_from_dock'.")

  @staticmethod
  def isAnimating(*__, **_) -> Never:
    """
    Qt's 'bool QDockWidgetPrivate::isAnimating() const': Qt's library has no
    name for it, and its code in Qt's source does not compile apart from its
    file: use of undeclared identifier 'qt_mainwindow_layout_from_dock'.
    """
    raise NotImplementedError(
        "'QDockWidgetPrivate.isAnimating' has no cute function yet. Qt's "
        "'bool QDockWidgetPrivate::isAnimating() const': Qt's library has "
        "no name for it, and its code in Qt's source does not compile apart "
        "from its file: use of undeclared identifier "
        "'qt_mainwindow_layout_from_dock'.")

  @staticmethod
  def isTabbed(*__, **_) -> Never:
    """
    Qt's 'bool QDockWidgetPrivate::isTabbed() const': Qt's library has no
    name for it, and its code in Qt's source does not compile apart from its
    file: use of undeclared identifier 'qt_mainwindow_layout_from_dock'.
    """
    raise NotImplementedError(
        "'QDockWidgetPrivate.isTabbed' has no cute function yet. Qt's 'bool "
        "QDockWidgetPrivate::isTabbed() const': Qt's library has no name "
        "for it, and its code in Qt's source does not compile apart from "
        "its file: use of undeclared identifier "
        "'qt_mainwindow_layout_from_dock'.")

  @staticmethod
  def mouseDoubleClickEvent(*__, **_) -> Never:
    """
    Qt's 'bool QDockWidgetPrivate::mouseDoubleClickEvent(QMouseEvent
    *event)': Qt's library has no name for it, and its code in Qt's source
    does not compile apart from its file: use of undeclared identifier
    'hasFeature'.
    """
    raise NotImplementedError(
        "'QDockWidgetPrivate.mouseDoubleClickEvent' has no cute function "
        "yet. Qt's 'bool "
        "QDockWidgetPrivate::mouseDoubleClickEvent(QMouseEvent *event)': "
        "Qt's library has no name for it, and its code in Qt's source does "
        "not compile apart from its file: use of undeclared identifier "
        "'hasFeature'.")

  @staticmethod
  def mouseMoveEvent(*__, **_) -> Never:
    """
    Qt's 'bool QDockWidgetPrivate::mouseMoveEvent(QMouseEvent *event)': Qt's
    library has no name for it, and its code in Qt's source does not compile
    apart from its file: use of undeclared identifier
    'qt_mainwindow_layout_from_dock'; did you mean 'mainwindow_from_dock'?.
    """
    raise NotImplementedError(
        "'QDockWidgetPrivate.mouseMoveEvent' has no cute function yet. Qt's "
        "'bool QDockWidgetPrivate::mouseMoveEvent(QMouseEvent *event)': "
        "Qt's library has no name for it, and its code in Qt's source does "
        "not compile apart from its file: use of undeclared identifier "
        "'qt_mainwindow_layout_from_dock'; did you mean "
        "'mainwindow_from_dock'?.")

  @staticmethod
  def mousePressEvent(*__, **_) -> Never:
    """
    Qt's 'bool QDockWidgetPrivate::mousePressEvent(QMouseEvent *event)': Qt's
    library has no name for it, and its code in Qt's source does not compile
    apart from its file: use of undeclared identifier 'hasFeature'.
    """
    raise NotImplementedError(
        "'QDockWidgetPrivate.mousePressEvent' has no cute function yet. "
        "Qt's 'bool QDockWidgetPrivate::mousePressEvent(QMouseEvent "
        "*event)': Qt's library has no name for it, and its code in Qt's "
        "source does not compile apart from its file: use of undeclared "
        "identifier 'hasFeature'.")

  @staticmethod
  def mouseReleaseEvent(*__, **_) -> Never:
    """
    Qt's 'bool QDockWidgetPrivate::mouseReleaseEvent(QMouseEvent *event)':
    leans on 'QDockWidgetPrivate::endDrag(QDockWidgetPrivate::EndDragMode)',
    which Qt's source does not mark for use from outside Qt and has no code
    for that could be taken.
    """
    raise NotImplementedError(
        "'QDockWidgetPrivate.mouseReleaseEvent' has no cute function yet. "
        "Qt's 'bool QDockWidgetPrivate::mouseReleaseEvent(QMouseEvent "
        "*event)': leans on "
        "'QDockWidgetPrivate::endDrag(QDockWidgetPrivate::EndDragMode)', "
        "which Qt's source does not mark for use from outside Qt and has no "
        "code for that could be taken.")

  @staticmethod
  def moveEvent(*__, **_) -> Never:
    """
    Qt's 'void QDockWidgetPrivate::moveEvent(QMoveEvent *event)': Qt's
    library has no name for it, and its code in Qt's source does not compile
    apart from its file: use of undeclared identifier
    'qt_mainwindow_layout_from_dock'.
    """
    raise NotImplementedError(
        "'QDockWidgetPrivate.moveEvent' has no cute function yet. Qt's "
        "'void QDockWidgetPrivate::moveEvent(QMoveEvent *event)': Qt's "
        "library has no name for it, and its code in Qt's source does not "
        "compile apart from its file: use of undeclared identifier "
        "'qt_mainwindow_layout_from_dock'.")

  @staticmethod
  def nonClientAreaMouseEvent(*__, **_) -> Never:
    """
    Qt's 'void QDockWidgetPrivate::nonClientAreaMouseEvent(QMouseEvent
    *event)': Qt's library has no name for it, and its code in Qt's source
    does not compile apart from its file: use of undeclared identifier
    'hasFeature'.
    """
    raise NotImplementedError(
        "'QDockWidgetPrivate.nonClientAreaMouseEvent' has no cute function "
        "yet. Qt's 'void "
        "QDockWidgetPrivate::nonClientAreaMouseEvent(QMouseEvent *event)': "
        "Qt's library has no name for it, and its code in Qt's source does "
        "not compile apart from its file: use of undeclared identifier "
        "'hasFeature'.")

  @staticmethod
  def plug(*__, **_) -> Never:
    """
    Qt's 'void QDockWidgetPrivate::plug(const QRect &rect)': leans on
    'QDockWidgetPrivate::setWindowState(QFlags<QDockWidgetPrivate::
    WindowState>, QRect const&)', which Qt's source does not mark for use
    from outside Qt and has no code for that could be taken.
    """
    raise NotImplementedError(
        "'QDockWidgetPrivate.plug' has no cute function yet. Qt's 'void "
        "QDockWidgetPrivate::plug(const QRect &rect)': leans on "
        "'QDockWidgetPrivate::setWindowState(QFlags<QDockWidgetPrivate::Wind"
        "owState>, QRect const&)', which Qt's source does not mark for use "
        "from outside Qt and has no code for that could be taken.")

  @staticmethod
  def setFloating(*__, **_) -> Never:
    """
    Qt's 'void QDockWidgetPrivate::setFloating(bool floating)': leans on
    'QDockWidgetGroupWindow::staticMetaObject', which Qt's source does not
    mark for use from outside Qt and has no code for that could be taken.
    """
    raise NotImplementedError(
        "'QDockWidgetPrivate.setFloating' has no cute function yet. Qt's "
        "'void QDockWidgetPrivate::setFloating(bool floating)': leans on "
        "'QDockWidgetGroupWindow::staticMetaObject', which Qt's source does "
        "not mark for use from outside Qt and has no code for that could be "
        "taken.")

  @staticmethod
  def setResizerActive(*__, **_) -> Never:
    """
    Qt's 'void QDockWidgetPrivate::setResizerActive(bool active)': leans on
    'QWidgetResizeHandler::QWidgetResizeHandler(QWidget*, QWidget*)', which
    Qt's source does not mark for use from outside Qt and has no code for
    that could be taken.
    """
    raise NotImplementedError(
        "'QDockWidgetPrivate.setResizerActive' has no cute function yet. "
        "Qt's 'void QDockWidgetPrivate::setResizerActive(bool active)': "
        "leans on 'QWidgetResizeHandler::QWidgetResizeHandler(QWidget*, "
        "QWidget*)', which Qt's source does not mark for use from outside "
        "Qt and has no code for that could be taken.")

  @staticmethod
  def setWindowState(*__, **_) -> Never:
    """
    Qt's 'void QDockWidgetPrivate::setWindowState(WindowStates states, const
    QRect &rect)': Qt's library has no name for it, and its code in Qt's
    source does not compile apart from its file: use of undeclared identifier
    'qt_mainwindow_layout_from_dock'.
    """
    raise NotImplementedError(
        "'QDockWidgetPrivate.setWindowState' has no cute function yet. Qt's "
        "'void QDockWidgetPrivate::setWindowState(WindowStates states, "
        "const QRect &rect)': Qt's library has no name for it, and its code "
        "in Qt's source does not compile apart from its file: use of "
        "undeclared identifier 'qt_mainwindow_layout_from_dock'.")

  @staticmethod
  def startDrag(*__, **_) -> Never:
    """
    Qt's 'void QDockWidgetPrivate::startDrag(DragScope scope)': Qt's library
    has no name for it, and its code in Qt's source does not compile apart
    from its file: use of undeclared identifier
    'qt_mainwindow_layout_from_dock'.
    """
    raise NotImplementedError(
        "'QDockWidgetPrivate.startDrag' has no cute function yet. Qt's "
        "'void QDockWidgetPrivate::startDrag(DragScope scope)': Qt's "
        "library has no name for it, and its code in Qt's source does not "
        "compile apart from its file: use of undeclared identifier "
        "'qt_mainwindow_layout_from_dock'.")

  @staticmethod
  def unplug(*__, **_) -> Never:
    """
    Qt's 'void QDockWidgetPrivate::unplug(const QRect &rect)': leans on
    'QDockWidgetPrivate::setWindowState(QFlags<QDockWidgetPrivate::
    WindowState>, QRect const&)', which Qt's source does not mark for use
    from outside Qt and has no code for that could be taken.
    """
    raise NotImplementedError(
        "'QDockWidgetPrivate.unplug' has no cute function yet. Qt's 'void "
        "QDockWidgetPrivate::unplug(const QRect &rect)': leans on "
        "'QDockWidgetPrivate::setWindowState(QFlags<QDockWidgetPrivate::Wind"
        "owState>, QRect const&)', which Qt's source does not mark for use "
        "from outside Qt and has no code for that could be taken.")

  @staticmethod
  def updateButtons(*__, **_) -> Never:
    """
    Qt's 'void QDockWidgetPrivate::updateButtons()': Qt's library has no name
    for it, and its code in Qt's source does not compile apart from its file:
    use of undeclared identifier 'hasFeature'.
    """
    raise NotImplementedError(
        "'QDockWidgetPrivate.updateButtons' has no cute function yet. Qt's "
        "'void QDockWidgetPrivate::updateButtons()': Qt's library has no "
        "name for it, and its code in Qt's source does not compile apart "
        "from its file: use of undeclared identifier 'hasFeature'.")
