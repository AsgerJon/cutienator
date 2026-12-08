"""
QMdiSubWindowPrivate binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtWidgets/6.12.0/QtWidgets/private/qmdisubwindow_p.h, Qt 6.12.0. Changes
#  made here are lost.
#
#  Qt means QMdiSubWindowPrivate to be private: it declares the class in a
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
from ..QtCore import Qt
from . import QMdiSubWindow, QStyle, QWidgetPrivate

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Never, Optional, Tuple

  from ..QtCore import QPoint, QRect, QSize
  from ..QtGui import QPalette, QRegion
  from . import QMenuBar, QSizeGrip, QStyleOptionTitleBar
else:
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  QPoint = WAIT['QPoint']
  QRect = WAIT['QRect']
  QSizeGrip = WAIT['QSizeGrip']
  QStyleOptionTitleBar = WAIT['QStyleOptionTitleBar']

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class QMdiSubWindowPrivate(QWidgetPrivate):
  """
  The cute side of Qt's QMdiSubWindowPrivate: a plain Python object standing
  in front of one C++ QMdiSubWindowPrivate.

  It is built on the cute 'QWidgetPrivate', as Qt's QMdiSubWindowPrivate is
  built on Qt's QWidgetPrivate, and has everything that class has.

  What exists
  -----------

  Every function of Qt's QMdiSubWindowPrivate that has a ritual and that
  Python can call so far, 41 names in all: 'q_func',
  '_q_updateStaysOnTopHint', '_q_enterInteractiveMode',
  'leaveInteractiveMode', 'removeBaseWidget', 'initOperationMap',
  'updateCursor', 'updateDirtyRegions', 'updateGeometryConstraints',
  'updateMask', 'setNewGeometry', 'processClickedSubControl', 'getRegion',
  'getOperation', 'titleBarOptions', 'ensureWindowState', 'titleBarHeight',
  'sizeParameters', 'drawTitleBarWhenMaximized', 'menuBar',
  'updateWindowTitle', 'enterRubberBandMode', 'leaveRubberBandMode',
  'desktopPalette', 'setFocusWidget', 'restoreFocus', 'storeFocusWidget',
  'setWindowFlags', 'setEnabled', 'addToSystemMenu', 'iconSize',
  'setSizeGrip', 'setSizeGripVisible', 'originalWindowTitle',
  'originalWindowTitleHelper', 'setNewWindowTitle', 'getSubControl',
  'hasBorder', 'autoRaise', 'isResizeOperation', 'isMoveOperation'. None can
  be made from Python: one comes out of a function of another class that
  gives one back. The data members of Qt's QMdiSubWindowPrivate that Python
  can read are attributes, 38 in all: 'baseWidget', 'restoreFocusWidget',
  'controlContainer', 'sizeGrip', 'rubberBand', 'mousePressPosition',
  'oldGeometry', 'internalMinimumSize', 'userMinimumSize', 'restoreSize',
  'resizeEnabled', 'moveEnabled', 'isInInteractiveMode',
  'isInRubberBandMode', 'isShadeMode', 'ignoreWindowTitleChange',
  'ignoreNextActivationEvent', 'activationEnabled',
  'isShadeRequestFromMinimizeMode', 'isMaximizeMode', 'isWidgetHiddenByUs',
  'isActive', 'isExplicitlyDeactivated', 'keyboardSingleStep',
  'keyboardPageStep', 'currentOperation', 'hoveredSubControl',
  'activeSubControl', 'focusInReason', 'systemMenu', 'options',
  'lastChildWindowTitle', 'titleBarPalette', 'windowTitle', 'font',
  'menuIcon', 'cachedStyleOptions', 'originalTitle'; see the section
  'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'const QMdiSubWindow *QMdiSubWindowPrivate::q_func() const': takes
    in Python what 'QMdiSubWindow *QMdiSubWindowPrivate::q_func()' takes.
  - Qt's 'writes the data member QPointer<QWidget>
    QMdiSubWindowPrivate::baseWidget': a data member of a type Python has no
    way to hand over yet.
  - Qt's 'writes the data member QPointer<QWidget>
    QMdiSubWindowPrivate::restoreFocusWidget': a data member of a type Python
    has no way to hand over yet.
  - Qt's 'writes the data member QPointer<QMdi::ControlContainer>
    QMdiSubWindowPrivate::controlContainer': a data member of a type Python
    has no way to hand over yet.
  - Qt's 'writes the data member QPointer<QSizeGrip>
    QMdiSubWindowPrivate::sizeGrip': a data member of a type Python has no
    way to hand over yet.
  - Qt's 'writes the data member QPointer<QMenu>
    QMdiSubWindowPrivate::systemMenu': a data member of a type Python has no
    way to hand over yet.

  What has no ritual
  ------------------

  12 of the 56 functions Qt declares: 7 leans on 'QMdiSubWindowPrivate; 4
  Qt's library has no name for it, and its code in Qt's source does not
  compile apart from its file; 1 leans on 'QMdi.

  What to expect
  --------------

  - The C++ QMdiSubWindowPrivate is created at the first use, not by
    'QMdiSubWindowPrivate(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++ QMdiSubWindowPrivate.
  - Each name of Qt's QMdiSubWindowPrivate that has no cute function yet,
    '__init__', '_q_processFocusChanged', 'createSystemMenu',
    'removeButtonsFromMenuBar', 'setActive', 'setMaximizeMode',
    'setMinimizeMode', 'setNormalMode', 'showButtonsInMenuBar',
    'updateActions', 'updateInternalWindowTitle', holds a function that
    raises 'NotImplementedError', and its docstring says why.
  """

  #  The enums Qt writes inside QMdiSubWindowPrivate, each a class in here as
  #  in C++, and the names Qt has for the combinations of its flags enums.

  class ChangeFlag(CuteNum):
    """
    The enum 'QMdiSubWindowPrivate::ChangeFlag' of Qt, with the 6 names Qt
    gives in it.
    """

    HMove = Kee[int](1)
    VMove = Kee[int](2)
    HResize = Kee[int](4)
    VResize = Kee[int](8)
    HResizeReverse = Kee[int](16)
    VResizeReverse = Kee[int](32)

  class Operation(CuteNum):
    """
    The enum 'QMdiSubWindowPrivate::Operation' of Qt, with the 10 names Qt
    gives in it.
    """

    NULL = Kee[int](0)
    Move = Kee[int](1)
    TopResize = Kee[int](2)
    BottomResize = Kee[int](3)
    LeftResize = Kee[int](4)
    RightResize = Kee[int](5)
    TopLeftResize = Kee[int](6)
    TopRightResize = Kee[int](7)
    BottomLeftResize = Kee[int](8)
    BottomRightResize = Kee[int](9)

  class WindowStateAction(CuteNum):
    """
    The enum 'QMdiSubWindowPrivate::WindowStateAction' of Qt, with the 8
    names Qt gives in it.
    """

    RestoreAction = Kee[int](0)
    MoveAction = Kee[int](1)
    ResizeAction = Kee[int](2)
    MinimizeAction = Kee[int](3)
    MaximizeAction = Kee[int](4)
    StayOnTopAction = Kee[int](5)
    CloseAction = Kee[int](6)
    NumWindowStateActions = Kee[int](7)

  #  The classes Qt writes inside QMdiSubWindowPrivate, each a class in here
  #  as in C++.

  class OperationInfo(CuteMixin, metaclass=MetaCute):
    """
    The cute side of Qt's QMdiSubWindowPrivate::OperationInfo: a plain Python
    object standing in front of one C++ QMdiSubWindowPrivate::OperationInfo.

    C++ hands a QMdiSubWindowPrivate::OperationInfo around as a copy, so
    every C++ QMdiSubWindowPrivate::OperationInfo behind a cute one is
    Python's own: it is removed, by the ritual named in '__delete_ritual__',
    when the cute object goes.

    What exists
    -----------

    No function of Qt's QMdiSubWindowPrivate::OperationInfo yet. It can be
    made from Python, in 2 ways; see '__init__'. The data members of Qt's
    QMdiSubWindowPrivate::OperationInfo that Python can read are attributes,
    4 in all: 'changeFlags', 'cursorShape', 'region', 'hover'; see the
    section 'NAMESPACE'.

    What has a ritual and is left out, and why
    ------------------------------------------

    - Qt's 'QMdiSubWindowPrivate::OperationInfo::~OperationInfo()': the
      destructor: Python removes its C++ QMdiSubWindowPrivate::OperationInfo
      by it, and has no other use for it.

    What to expect
    --------------

    - The C++ QMdiSubWindowPrivate::OperationInfo is created at the first
      use, not by 'QMdiSubWindowPrivate::OperationInfo(...)'.
    - A wrong argument is refused in Python, with 'DispatchException', and
      never reaches C++.
    - None is taken wherever Qt takes an object by its address, or text as C
      has it, and is passed on as nothing. Whether Qt can do with nothing
      there is as in C++.
    - A function giving a QMdiSubWindowPrivate::OperationInfo back gives a
      copy the ritual made for Python, in a new cute
      QMdiSubWindowPrivate::OperationInfo.
    """

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    #  Class Variables
    #  The class of Qt this class stands for.
    __qt_class__ = 'QMdiSubWindowPrivate::OperationInfo'

    #  Qt's '~QMdiSubWindowPrivate::OperationInfo()'. Naming it makes this a
    #  value class: Python owns every C++ QMdiSubWindowPrivate::OperationInfo
    #  behind a cute one, and removes it by this ritual.
    __delete_ritual__ = 'ritual_ZN20QMdiSubWindowPrivate13OperationInfoD1Ev'

    #  Fallback Variables

    #  Private Variables

    #  Public Variables
    #  The data members of Qt's QMdiSubWindowPrivate::OperationInfo, each
    #  read and written by rituals of its own. A member that is a value of a
    #  class is read in place: what reading it gives stands for the member
    #  itself, so a change made through it changes this object, as in C++.
    #  One that cannot be changed has no function writing it, and writing it
    #  is refused.
    changeFlags = Field()
    cursorShape = Field()
    region = Field()
    hover = Field()

    #  Virtual Variables

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @changeFlags.GET
    def _getChangeFlags(self) -> int:
      """
      Reads Qt's data member 'uint
      QMdiSubWindowPrivate::OperationInfo::changeFlags'.
      """
      #  reads the data member uint
      #      QMdiSubWindowPrivate::OperationInfo::changeFlags
      return self.uglySide.call(
          'ritual_get_20QMdiSubWindowPrivate13OperationInfo11changeFlags',
      )

    @cursorShape.GET
    def _getCursorShape(self) -> Qt.CursorShape:
      """
      Reads Qt's data member 'Qt::CursorShape
      QMdiSubWindowPrivate::OperationInfo::cursorShape'.
      """
      #  reads the data member Qt::CursorShape
      #      QMdiSubWindowPrivate::OperationInfo::cursorShape
      return Qt.CursorShape(self.uglySide.call(
          'ritual_get_20QMdiSubWindowPrivate13OperationInfo11cursorShape',
      ))

    @region.GET
    def _getRegion(self) -> QRegion:
      """
      Reads Qt's data member 'QRegion
      QMdiSubWindowPrivate::OperationInfo::region' in place: what it gives
      stands for the member itself, and a change made through it changes this
      QMdiSubWindowPrivate::OperationInfo. It keeps this object alive while
      it is held.
      """
      #  reads the data member QRegion
      #      QMdiSubWindowPrivate::OperationInfo::region
      address = self.uglySide.call(
          'ritual_get_20QMdiSubWindowPrivate13OperationInfo6region',
      )
      from ..QtGui import QRegion
      return QRegion._cuteInside(address, self)

    @hover.GET
    def _getHover(self) -> bool:
      """
      Reads Qt's data member 'bool
      QMdiSubWindowPrivate::OperationInfo::hover'.
      """
      #  reads the data member bool
      #      QMdiSubWindowPrivate::OperationInfo::hover
      return self.uglySide.call(
          'ritual_get_20QMdiSubWindowPrivate13OperationInfo5hover',
      )

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @changeFlags.SET
    def _setChangeFlags(self, value: int) -> None:
      """
      Writes Qt's data member 'uint
      QMdiSubWindowPrivate::OperationInfo::changeFlags'. Anything but what
      the member holds is refused with 'TypeException'.
      """
      if not isinstance(value, int):
        raise TypeException('changeFlags', value, int)
      #  writes the data member uint
      #      QMdiSubWindowPrivate::OperationInfo::changeFlags
      self.uglySide.call(
          'ritual_set_20QMdiSubWindowPrivate13OperationInfo11changeFlags',
          value,
      )

    @cursorShape.SET
    def _setCursorShape(self, value: Qt.CursorShape) -> None:
      """
      Writes Qt's data member 'Qt::CursorShape
      QMdiSubWindowPrivate::OperationInfo::cursorShape'. Anything but what
      the member holds is refused with 'TypeException'.
      """
      if not isinstance(value, Qt.CursorShape):
        raise TypeException('cursorShape', value, Qt.CursorShape)
      #  writes the data member Qt::CursorShape
      #      QMdiSubWindowPrivate::OperationInfo::cursorShape
      self.uglySide.call(
          'ritual_set_20QMdiSubWindowPrivate13OperationInfo11cursorShape',
          value.value,
      )

    @region.SET
    def _setRegion(self, value: QRegion) -> None:
      """
      Writes Qt's data member 'QRegion
      QMdiSubWindowPrivate::OperationInfo::region'. Anything but what the
      member holds is refused with 'TypeException'.
      """
      from ..QtGui import QRegion
      if not isinstance(value, QRegion):
        raise TypeException('region', value, QRegion)
      #  writes the data member QRegion
      #      QMdiSubWindowPrivate::OperationInfo::region
      self.uglySide.call(
          'ritual_set_20QMdiSubWindowPrivate13OperationInfo6region',
          self._valueOf(value),
      )

    @hover.SET
    def _setHover(self, value: bool) -> None:
      """
      Writes Qt's data member 'bool
      QMdiSubWindowPrivate::OperationInfo::hover'. Anything but what the
      member holds is refused with 'TypeException'.
      """
      if not isinstance(value, bool):
        raise TypeException('hover', value, bool)
      #  writes the data member bool
      #      QMdiSubWindowPrivate::OperationInfo::hover
      self.uglySide.call(
          'ritual_set_20QMdiSubWindowPrivate13OperationInfo5hover', value,
      )

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    def __copy__(self) -> OperationInfo:
      """
      Gives a new QMdiSubWindowPrivate::OperationInfo made by Qt's copy
      constructor: a C++ QMdiSubWindowPrivate::OperationInfo of its own,
      which Python owns, holding what this one holds.
      """
      return QMdiSubWindowPrivate.OperationInfo(self)

    def __deepcopy__(self, memo: dict) -> OperationInfo:
      """As '__copy__': C++ copies a QMdiSubWindowPrivate::OperationInfo whole."""
      return QMdiSubWindowPrivate.OperationInfo(self)

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @overload(int, Qt.CursorShape)
    @overload(int, Qt.CursorShape, bool)
    def __init__(
        self,
        changeFlags: int,
        cursorShape: Qt.CursorShape,
        hover: bool = True,
    ) -> None:
      """
      Notes what was given, for Qt's
      'QMdiSubWindowPrivate::OperationInfo::OperationInfo(uint changeFlags,
      Qt::CursorShape cursorShape, bool hover)', which is called at the first
      use.

      Qt's own words:
      https://doc.qt.io/qt-6/qmdisubwindowprivate-operationinfo.html

      Parameters
      ----------

      changeFlags : int
        Passed on as it is.

      cursorShape : Qt.CursorShape
        Passed on as its number.

      hover : bool
        Passed on as it is. May be left out, as in Qt: it is then True.
      """
      #  QMdiSubWindowPrivate::OperationInfo::OperationInfo(uint changeFlags,
      #      Qt::CursorShape cursorShape, bool hover)
      self._noteCreation(
          QMdiSubWindowPrivate.OperationInfo, lambda: Rituals.callFrom(
              'QtWidgets',
              'ritual_ZN20QMdiSubWindowPrivate13OperationInfoC1EjN2Qt11Curs'
              'orShapeEb',
              changeFlags, cursorShape.value, hover,
          ))

    @overload(THIS)
    def __init__(self, other: QMdiSubWindowPrivate.OperationInfo) -> None:
      """
      Notes what was given, for Qt's
      'QMdiSubWindowPrivate::OperationInfo::OperationInfo(const
      QMdiSubWindowPrivate::OperationInfo &other)', which is called at the
      first use.

      Qt's own words:
      https://doc.qt.io/qt-6/qmdisubwindowprivate-operationinfo.html

      Parameters
      ----------

      other : QMdiSubWindowPrivate.OperationInfo
        Passed on as a value: Qt reads the C++
        QMdiSubWindowPrivate::OperationInfo, which stays Python's own.
      """
      #  QMdiSubWindowPrivate::OperationInfo::OperationInfo(const
      #      QMdiSubWindowPrivate::OperationInfo &other)
      self._noteCreation(
          QMdiSubWindowPrivate.OperationInfo, lambda: Rituals.callFrom(
              'QtWidgets',
              'ritual_ZN20QMdiSubWindowPrivate13OperationInfoC1ERKS0_',
              self._valueOf(other),
          ))

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  DOMAIN SPECIFIC  # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  OPTIONAL METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  REQUIRED METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  PARENT METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  PUBLIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QMdiSubWindowPrivate'

  #  A C++ QMdiSubWindowPrivate Python makes is of a Cute++ class, in which
  #  Python can take functions over. This ritual hands one over; see
  #  'CuteMixin._takeOver'.
  __take_ritual__ = 'ritual_take_QMdiSubWindowPrivate'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QMdiSubWindowPrivate, each read and written by
  #  rituals of its own. A member that is a value of a class is read in
  #  place: what reading it gives stands for the member itself, so a change
  #  made through it changes this object, as in C++. One that cannot be
  #  changed has no function writing it, and writing it is refused.
  baseWidget = Field()
  restoreFocusWidget = Field()
  controlContainer = Field()
  sizeGrip = Field()
  rubberBand = Field()
  mousePressPosition = Field()
  oldGeometry = Field()
  internalMinimumSize = Field()
  userMinimumSize = Field()
  restoreSize = Field()
  resizeEnabled = Field()
  moveEnabled = Field()
  isInInteractiveMode = Field()
  isInRubberBandMode = Field()
  isShadeMode = Field()
  ignoreWindowTitleChange = Field()
  ignoreNextActivationEvent = Field()
  activationEnabled = Field()
  isShadeRequestFromMinimizeMode = Field()
  isMaximizeMode = Field()
  isWidgetHiddenByUs = Field()
  isActive = Field()
  isExplicitlyDeactivated = Field()
  keyboardSingleStep = Field()
  keyboardPageStep = Field()
  currentOperation = Field()
  hoveredSubControl = Field()
  activeSubControl = Field()
  focusInReason = Field()
  systemMenu = Field()
  options = Field()
  lastChildWindowTitle = Field()
  titleBarPalette = Field()
  windowTitle = Field()
  font = Field()
  menuIcon = Field()
  cachedStyleOptions = Field()
  originalTitle = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @baseWidget.GET
  def _getBaseWidget(self) -> Optional[QWidget]:
    """
    Reads Qt's data member 'QPointer<QWidget>
    QMdiSubWindowPrivate::baseWidget'.
    """
    #  reads the data member QPointer<QWidget>
    #      QMdiSubWindowPrivate::baseWidget
    address = self.uglySide.call(
        'ritual_get_20QMdiSubWindowPrivate10baseWidget',
    )
    from . import QWidget
    return QWidget._cuteAt(address)

  @restoreFocusWidget.GET
  def _getRestoreFocusWidget(self) -> Optional[QWidget]:
    """
    Reads Qt's data member 'QPointer<QWidget>
    QMdiSubWindowPrivate::restoreFocusWidget'.
    """
    #  reads the data member QPointer<QWidget>
    #      QMdiSubWindowPrivate::restoreFocusWidget
    address = self.uglySide.call(
        'ritual_get_20QMdiSubWindowPrivate18restoreFocusWidget',
    )
    from . import QWidget
    return QWidget._cuteAt(address)

  @controlContainer.GET
  def _getControlContainer(self) -> Optional[QMdi.ControlContainer]:
    """
    Reads Qt's data member 'QPointer<QMdi::ControlContainer>
    QMdiSubWindowPrivate::controlContainer'.
    """
    #  reads the data member QPointer<QMdi::ControlContainer>
    #      QMdiSubWindowPrivate::controlContainer
    address = self.uglySide.call(
        'ritual_get_20QMdiSubWindowPrivate16controlContainer',
    )
    return QMdi.ControlContainer._cuteAt(address)

  @sizeGrip.GET
  def _getSizeGrip(self) -> Optional[QSizeGrip]:
    """
    Reads Qt's data member 'QPointer<QSizeGrip>
    QMdiSubWindowPrivate::sizeGrip'.
    """
    #  reads the data member QPointer<QSizeGrip>
    #      QMdiSubWindowPrivate::sizeGrip
    address = self.uglySide.call(
        'ritual_get_20QMdiSubWindowPrivate8sizeGrip',
    )
    from . import QSizeGrip
    return QSizeGrip._cuteAt(address)

  @rubberBand.GET
  def _getRubberBand(self) -> Optional[QRubberBand]:
    """
    Reads Qt's data member 'QRubberBand * QMdiSubWindowPrivate::rubberBand'.
    """
    #  reads the data member QRubberBand * QMdiSubWindowPrivate::rubberBand
    address = self.uglySide.call(
        'ritual_get_20QMdiSubWindowPrivate10rubberBand',
    )
    from . import QRubberBand
    return QRubberBand._cuteAt(address)

  @mousePressPosition.GET
  def _getMousePressPosition(self) -> QPoint:
    """
    Reads Qt's data member 'QPoint QMdiSubWindowPrivate::mousePressPosition'
    in place: what it gives stands for the member itself, and a change made
    through it changes this QMdiSubWindowPrivate. It keeps this object alive
    while it is held.
    """
    #  reads the data member QPoint QMdiSubWindowPrivate::mousePressPosition
    address = self.uglySide.call(
        'ritual_get_20QMdiSubWindowPrivate18mousePressPosition',
    )
    from ..QtCore import QPoint
    return QPoint._cuteInside(address, self)

  @oldGeometry.GET
  def _getOldGeometry(self) -> QRect:
    """
    Reads Qt's data member 'QRect QMdiSubWindowPrivate::oldGeometry' in
    place: what it gives stands for the member itself, and a change made
    through it changes this QMdiSubWindowPrivate. It keeps this object alive
    while it is held.
    """
    #  reads the data member QRect QMdiSubWindowPrivate::oldGeometry
    address = self.uglySide.call(
        'ritual_get_20QMdiSubWindowPrivate11oldGeometry',
    )
    from ..QtCore import QRect
    return QRect._cuteInside(address, self)

  @internalMinimumSize.GET
  def _getInternalMinimumSize(self) -> QSize:
    """
    Reads Qt's data member 'QSize QMdiSubWindowPrivate::internalMinimumSize'
    in place: what it gives stands for the member itself, and a change made
    through it changes this QMdiSubWindowPrivate. It keeps this object alive
    while it is held.
    """
    #  reads the data member QSize QMdiSubWindowPrivate::internalMinimumSize
    address = self.uglySide.call(
        'ritual_get_20QMdiSubWindowPrivate19internalMinimumSize',
    )
    from ..QtCore import QSize
    return QSize._cuteInside(address, self)

  @userMinimumSize.GET
  def _getUserMinimumSize(self) -> QSize:
    """
    Reads Qt's data member 'QSize QMdiSubWindowPrivate::userMinimumSize' in
    place: what it gives stands for the member itself, and a change made
    through it changes this QMdiSubWindowPrivate. It keeps this object alive
    while it is held.
    """
    #  reads the data member QSize QMdiSubWindowPrivate::userMinimumSize
    address = self.uglySide.call(
        'ritual_get_20QMdiSubWindowPrivate15userMinimumSize',
    )
    from ..QtCore import QSize
    return QSize._cuteInside(address, self)

  @restoreSize.GET
  def _getRestoreSize(self) -> QSize:
    """
    Reads Qt's data member 'QSize QMdiSubWindowPrivate::restoreSize' in
    place: what it gives stands for the member itself, and a change made
    through it changes this QMdiSubWindowPrivate. It keeps this object alive
    while it is held.
    """
    #  reads the data member QSize QMdiSubWindowPrivate::restoreSize
    address = self.uglySide.call(
        'ritual_get_20QMdiSubWindowPrivate11restoreSize',
    )
    from ..QtCore import QSize
    return QSize._cuteInside(address, self)

  @resizeEnabled.GET
  def _getResizeEnabled(self) -> bool:
    """
    Reads Qt's data member 'bool QMdiSubWindowPrivate::resizeEnabled'.
    """
    #  reads the data member bool QMdiSubWindowPrivate::resizeEnabled
    return self.uglySide.call(
        'ritual_get_20QMdiSubWindowPrivate13resizeEnabled',
    )

  @moveEnabled.GET
  def _getMoveEnabled(self) -> bool:
    """
    Reads Qt's data member 'bool QMdiSubWindowPrivate::moveEnabled'.
    """
    #  reads the data member bool QMdiSubWindowPrivate::moveEnabled
    return self.uglySide.call(
        'ritual_get_20QMdiSubWindowPrivate11moveEnabled',
    )

  @isInInteractiveMode.GET
  def _getIsInInteractiveMode(self) -> bool:
    """
    Reads Qt's data member 'bool QMdiSubWindowPrivate::isInInteractiveMode'.
    """
    #  reads the data member bool QMdiSubWindowPrivate::isInInteractiveMode
    return self.uglySide.call(
        'ritual_get_20QMdiSubWindowPrivate19isInInteractiveMode',
    )

  @isInRubberBandMode.GET
  def _getIsInRubberBandMode(self) -> bool:
    """
    Reads Qt's data member 'bool QMdiSubWindowPrivate::isInRubberBandMode'.
    """
    #  reads the data member bool QMdiSubWindowPrivate::isInRubberBandMode
    return self.uglySide.call(
        'ritual_get_20QMdiSubWindowPrivate18isInRubberBandMode',
    )

  @isShadeMode.GET
  def _getIsShadeMode(self) -> bool:
    """
    Reads Qt's data member 'bool QMdiSubWindowPrivate::isShadeMode'.
    """
    #  reads the data member bool QMdiSubWindowPrivate::isShadeMode
    return self.uglySide.call(
        'ritual_get_20QMdiSubWindowPrivate11isShadeMode',
    )

  @ignoreWindowTitleChange.GET
  def _getIgnoreWindowTitleChange(self) -> bool:
    """
    Reads Qt's data member 'bool
    QMdiSubWindowPrivate::ignoreWindowTitleChange'.
    """
    #  reads the data member bool
    #      QMdiSubWindowPrivate::ignoreWindowTitleChange
    return self.uglySide.call(
        'ritual_get_20QMdiSubWindowPrivate23ignoreWindowTitleChange',
    )

  @ignoreNextActivationEvent.GET
  def _getIgnoreNextActivationEvent(self) -> bool:
    """
    Reads Qt's data member 'bool
    QMdiSubWindowPrivate::ignoreNextActivationEvent'.
    """
    #  reads the data member bool
    #      QMdiSubWindowPrivate::ignoreNextActivationEvent
    return self.uglySide.call(
        'ritual_get_20QMdiSubWindowPrivate25ignoreNextActivationEvent',
    )

  @activationEnabled.GET
  def _getActivationEnabled(self) -> bool:
    """
    Reads Qt's data member 'bool QMdiSubWindowPrivate::activationEnabled'.
    """
    #  reads the data member bool QMdiSubWindowPrivate::activationEnabled
    return self.uglySide.call(
        'ritual_get_20QMdiSubWindowPrivate17activationEnabled',
    )

  @isShadeRequestFromMinimizeMode.GET
  def _getIsShadeRequestFromMinimizeMode(self) -> bool:
    """
    Reads Qt's data member 'bool
    QMdiSubWindowPrivate::isShadeRequestFromMinimizeMode'.
    """
    #  reads the data member bool
    #      QMdiSubWindowPrivate::isShadeRequestFromMinimizeMode
    return self.uglySide.call(
        'ritual_get_20QMdiSubWindowPrivate30isShadeRequestFromMinimizeMode',
    )

  @isMaximizeMode.GET
  def _getIsMaximizeMode(self) -> bool:
    """
    Reads Qt's data member 'bool QMdiSubWindowPrivate::isMaximizeMode'.
    """
    #  reads the data member bool QMdiSubWindowPrivate::isMaximizeMode
    return self.uglySide.call(
        'ritual_get_20QMdiSubWindowPrivate14isMaximizeMode',
    )

  @isWidgetHiddenByUs.GET
  def _getIsWidgetHiddenByUs(self) -> bool:
    """
    Reads Qt's data member 'bool QMdiSubWindowPrivate::isWidgetHiddenByUs'.
    """
    #  reads the data member bool QMdiSubWindowPrivate::isWidgetHiddenByUs
    return self.uglySide.call(
        'ritual_get_20QMdiSubWindowPrivate18isWidgetHiddenByUs',
    )

  @isActive.GET
  def _getIsActive(self) -> bool:
    """
    Reads Qt's data member 'bool QMdiSubWindowPrivate::isActive'.
    """
    #  reads the data member bool QMdiSubWindowPrivate::isActive
    return self.uglySide.call('ritual_get_20QMdiSubWindowPrivate8isActive')

  @isExplicitlyDeactivated.GET
  def _getIsExplicitlyDeactivated(self) -> bool:
    """
    Reads Qt's data member 'bool
    QMdiSubWindowPrivate::isExplicitlyDeactivated'.
    """
    #  reads the data member bool
    #      QMdiSubWindowPrivate::isExplicitlyDeactivated
    return self.uglySide.call(
        'ritual_get_20QMdiSubWindowPrivate23isExplicitlyDeactivated',
    )

  @keyboardSingleStep.GET
  def _getKeyboardSingleStep(self) -> int:
    """
    Reads Qt's data member 'int QMdiSubWindowPrivate::keyboardSingleStep'.
    """
    #  reads the data member int QMdiSubWindowPrivate::keyboardSingleStep
    return self.uglySide.call(
        'ritual_get_20QMdiSubWindowPrivate18keyboardSingleStep',
    )

  @keyboardPageStep.GET
  def _getKeyboardPageStep(self) -> int:
    """
    Reads Qt's data member 'int QMdiSubWindowPrivate::keyboardPageStep'.
    """
    #  reads the data member int QMdiSubWindowPrivate::keyboardPageStep
    return self.uglySide.call(
        'ritual_get_20QMdiSubWindowPrivate16keyboardPageStep',
    )

  @currentOperation.GET
  def _getCurrentOperation(self) -> Operation:
    """
    Reads Qt's data member 'QMdiSubWindowPrivate::Operation
    QMdiSubWindowPrivate::currentOperation'.
    """
    #  reads the data member Operation QMdiSubWindowPrivate::currentOperation
    return QMdiSubWindowPrivate.Operation(self.uglySide.call(
        'ritual_get_20QMdiSubWindowPrivate16currentOperation',
    ))

  @hoveredSubControl.GET
  def _getHoveredSubControl(self) -> QStyle.SubControl:
    """
    Reads Qt's data member 'QStyle::SubControl
    QMdiSubWindowPrivate::hoveredSubControl'.
    """
    #  reads the data member QStyle::SubControl
    #      QMdiSubWindowPrivate::hoveredSubControl
    return QStyle.SubControl(self.uglySide.call(
        'ritual_get_20QMdiSubWindowPrivate17hoveredSubControl',
    ))

  @activeSubControl.GET
  def _getActiveSubControl(self) -> QStyle.SubControl:
    """
    Reads Qt's data member 'QStyle::SubControl
    QMdiSubWindowPrivate::activeSubControl'.
    """
    #  reads the data member QStyle::SubControl
    #      QMdiSubWindowPrivate::activeSubControl
    return QStyle.SubControl(self.uglySide.call(
        'ritual_get_20QMdiSubWindowPrivate16activeSubControl',
    ))

  @focusInReason.GET
  def _getFocusInReason(self) -> Qt.FocusReason:
    """
    Reads Qt's data member 'Qt::FocusReason
    QMdiSubWindowPrivate::focusInReason'.
    """
    #  reads the data member Qt::FocusReason
    #      QMdiSubWindowPrivate::focusInReason
    return Qt.FocusReason(self.uglySide.call(
        'ritual_get_20QMdiSubWindowPrivate13focusInReason',
    ))

  @systemMenu.GET
  def _getSystemMenu(self) -> Optional[QMenu]:
    """
    Reads Qt's data member 'QPointer<QMenu>
    QMdiSubWindowPrivate::systemMenu'.
    """
    #  reads the data member QPointer<QMenu> QMdiSubWindowPrivate::systemMenu
    address = self.uglySide.call(
        'ritual_get_20QMdiSubWindowPrivate10systemMenu',
    )
    from . import QMenu
    return QMenu._cuteAt(address)

  @options.GET
  def _getOptions(self) -> QMdiSubWindow.SubWindowOptions:
    """
    Reads Qt's data member 'QMdiSubWindow::SubWindowOptions
    QMdiSubWindowPrivate::options'.
    """
    #  reads the data member QMdiSubWindow::SubWindowOptions
    #      QMdiSubWindowPrivate::options
    return QMdiSubWindow.SubWindowOptions(self.uglySide.call(
        'ritual_get_20QMdiSubWindowPrivate7options',
    ))

  @lastChildWindowTitle.GET
  def _getLastChildWindowTitle(self) -> str:
    """
    Reads Qt's data member 'QString
    QMdiSubWindowPrivate::lastChildWindowTitle'.
    """
    #  reads the data member QString
    #      QMdiSubWindowPrivate::lastChildWindowTitle
    return self.uglySide.call(
        'ritual_get_20QMdiSubWindowPrivate20lastChildWindowTitle',
    )

  @titleBarPalette.GET
  def _getTitleBarPalette(self) -> QPalette:
    """
    Reads Qt's data member 'QPalette QMdiSubWindowPrivate::titleBarPalette'
    in place: what it gives stands for the member itself, and a change made
    through it changes this QMdiSubWindowPrivate. It keeps this object alive
    while it is held.
    """
    #  reads the data member QPalette QMdiSubWindowPrivate::titleBarPalette
    address = self.uglySide.call(
        'ritual_get_20QMdiSubWindowPrivate15titleBarPalette',
    )
    from ..QtGui import QPalette
    return QPalette._cuteInside(address, self)

  @windowTitle.GET
  def _getWindowTitle(self) -> str:
    """
    Reads Qt's data member 'QString QMdiSubWindowPrivate::windowTitle'.
    """
    #  reads the data member QString QMdiSubWindowPrivate::windowTitle
    return self.uglySide.call(
        'ritual_get_20QMdiSubWindowPrivate11windowTitle',
    )

  @font.GET
  def _getFont(self) -> QFont:
    """
    Reads Qt's data member 'QFont QMdiSubWindowPrivate::font' in place: what
    it gives stands for the member itself, and a change made through it
    changes this QMdiSubWindowPrivate. It keeps this object alive while it is
    held.
    """
    #  reads the data member QFont QMdiSubWindowPrivate::font
    address = self.uglySide.call('ritual_get_20QMdiSubWindowPrivate4font')
    from ..QtGui import QFont
    return QFont._cuteInside(address, self)

  @menuIcon.GET
  def _getMenuIcon(self) -> QIcon:
    """
    Reads Qt's data member 'QIcon QMdiSubWindowPrivate::menuIcon' in place:
    what it gives stands for the member itself, and a change made through it
    changes this QMdiSubWindowPrivate. It keeps this object alive while it is
    held.
    """
    #  reads the data member QIcon QMdiSubWindowPrivate::menuIcon
    address = self.uglySide.call(
        'ritual_get_20QMdiSubWindowPrivate8menuIcon',
    )
    from ..QtGui import QIcon
    return QIcon._cuteInside(address, self)

  @cachedStyleOptions.GET
  def _getCachedStyleOptions(self) -> QStyleOptionTitleBar:
    """
    Reads Qt's data member 'QStyleOptionTitleBar
    QMdiSubWindowPrivate::cachedStyleOptions' in place: what it gives stands
    for the member itself, and a change made through it changes this
    QMdiSubWindowPrivate. It keeps this object alive while it is held.
    """
    #  reads the data member QStyleOptionTitleBar
    #      QMdiSubWindowPrivate::cachedStyleOptions
    address = self.uglySide.call(
        'ritual_get_20QMdiSubWindowPrivate18cachedStyleOptions',
    )
    from . import QStyleOptionTitleBar
    return QStyleOptionTitleBar._cuteInside(address, self)

  @originalTitle.GET
  def _getOriginalTitle(self) -> str:
    """
    Reads Qt's data member 'QString QMdiSubWindowPrivate::originalTitle'.
    """
    #  reads the data member QString QMdiSubWindowPrivate::originalTitle
    return self.uglySide.call(
        'ritual_get_20QMdiSubWindowPrivate13originalTitle',
    )

  @overload(Operation)
  def getRegion(self, operation: Operation) -> QRegion:
    """
    Calls Qt's 'QRegion QMdiSubWindowPrivate::getRegion(Operation operation)
    const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qmdisubwindowprivate.html#getRegion

    Parameters
    ----------

    operation : Operation
      Passed on as its number.

    Returns
    -------

    QRegion
      A new cute QRegion around the copy Qt gave back. Python owns it.
    """
    #  QRegion QMdiSubWindowPrivate::getRegion(Operation operation) const
    address = self.uglySide.call(
        'ritual_ZNK20QMdiSubWindowPrivate9getRegionENS_9OperationE',
        operation.value,
    )
    from ..QtGui import QRegion
    return QRegion._cuteOwning(address)

  @overload(QPoint)
  def getOperation(self, pos: QPoint) -> Operation:
    """
    Calls Qt's 'Operation QMdiSubWindowPrivate::getOperation(const QPoint
    &pos) const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qmdisubwindowprivate.html#getOperation

    Parameters
    ----------

    pos : QPoint
      Passed on as a value: Qt reads the C++ QPoint, which stays Python's
      own.

    Returns
    -------

    Operation
      The member standing for the number Qt gave back. For a number Qt gives
      no name it is the member without a name that 'Operation(number)' gives.
    """
    #  Operation QMdiSubWindowPrivate::getOperation(const QPoint &pos) const
    return QMdiSubWindowPrivate.Operation(self.uglySide.call(
        'ritual_ZNK20QMdiSubWindowPrivate12getOperationERK6QPoint',
        self._valueOf(pos),
    ))

  def titleBarOptions(self) -> QStyleOptionTitleBar:
    """
    Calls Qt's 'QStyleOptionTitleBar QMdiSubWindowPrivate::titleBarOptions()
    const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qmdisubwindowprivate.html#titleBarOptions

    Returns
    -------

    QStyleOptionTitleBar
      A new cute QStyleOptionTitleBar around the copy Qt gave back. Python
      owns it.
    """
    #  QStyleOptionTitleBar QMdiSubWindowPrivate::titleBarOptions() const
    address = self.uglySide.call(
        'ritual_ZNK20QMdiSubWindowPrivate15titleBarOptionsEv',
    )
    from . import QStyleOptionTitleBar
    return QStyleOptionTitleBar._cuteOwning(address)

  @overload(QStyleOptionTitleBar)
  def titleBarHeight(self, options: QStyleOptionTitleBar) -> int:
    """
    Calls Qt's 'int QMdiSubWindowPrivate::titleBarHeight(const
    QStyleOptionTitleBar &options) const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qmdisubwindowprivate.html#titleBarHeight

    Parameters
    ----------

    options : QStyleOptionTitleBar
      Passed on as a value: Qt reads the C++ QStyleOptionTitleBar, which
      stays Python's own.
    """
    #  int QMdiSubWindowPrivate::titleBarHeight(const QStyleOptionTitleBar
    #      &options) const
    return self.uglySide.call(
        'ritual_ZNK20QMdiSubWindowPrivate14titleBarHeightERK20QStyleOptionT'
        'itleBar',
        self._valueOf(options),
    )

  @overload()
  def titleBarHeight(self) -> int:
    """
    Calls Qt's 'int QMdiSubWindowPrivate::titleBarHeight() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qmdisubwindowprivate.html#titleBarHeight
    """
    #  int QMdiSubWindowPrivate::titleBarHeight() const
    return self.uglySide.call(
        'ritual_ZNK20QMdiSubWindowPrivate14titleBarHeightEv',
    )

  def drawTitleBarWhenMaximized(self) -> bool:
    """
    Calls Qt's 'bool QMdiSubWindowPrivate::drawTitleBarWhenMaximized()
    const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qmdisubwindowprivate.html
    """
    #  bool QMdiSubWindowPrivate::drawTitleBarWhenMaximized() const
    return self.uglySide.call(
        'ritual_ZNK20QMdiSubWindowPrivate25drawTitleBarWhenMaximizedEv',
    )

  def menuBar(self) -> Optional[QMenuBar]:
    """
    Calls Qt's 'QMenuBar *QMdiSubWindowPrivate::menuBar() const'.

    Qt's own words: https://doc.qt.io/qt-6/qmdisubwindowprivate.html#menuBar

    Returns
    -------

    Optional[QMenuBar]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QMenuBar *QMdiSubWindowPrivate::menuBar() const
    address = self.uglySide.call(
        'ritual_ZNK20QMdiSubWindowPrivate7menuBarEv',
    )
    from . import QMenuBar
    return QMenuBar._cuteAt(address)

  def desktopPalette(self) -> QPalette:
    """
    Calls Qt's 'QPalette QMdiSubWindowPrivate::desktopPalette() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qmdisubwindowprivate.html#desktopPalette

    Returns
    -------

    QPalette
      A new cute QPalette around the copy Qt gave back. Python owns it.
    """
    #  QPalette QMdiSubWindowPrivate::desktopPalette() const
    address = self.uglySide.call(
        'ritual_ZNK20QMdiSubWindowPrivate14desktopPaletteEv',
    )
    from ..QtGui import QPalette
    return QPalette._cuteOwning(address)

  def iconSize(self) -> QSize:
    """
    Calls Qt's 'QSize QMdiSubWindowPrivate::iconSize() const'.

    Qt's own words: https://doc.qt.io/qt-6/qmdisubwindowprivate.html#iconSize

    Returns
    -------

    QSize
      A new cute QSize around the copy Qt gave back. Python owns it.
    """
    #  QSize QMdiSubWindowPrivate::iconSize() const
    address = self.uglySide.call(
        'ritual_ZNK20QMdiSubWindowPrivate8iconSizeEv',
    )
    from ..QtCore import QSize
    return QSize._cuteOwning(address)

  def originalWindowTitleHelper(self) -> str:
    """
    Calls Qt's 'QString QMdiSubWindowPrivate::originalWindowTitleHelper()
    const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qmdisubwindowprivate.html

    Returns
    -------

    str
      The text Qt gave back.
    """
    #  QString QMdiSubWindowPrivate::originalWindowTitleHelper() const
    return self.uglySide.call(
        'ritual_ZNK20QMdiSubWindowPrivate25originalWindowTitleHelperEv',
    )

  @overload(QPoint)
  def getSubControl(self, pos: QPoint) -> QStyle.SubControl:
    """
    Calls Qt's 'QStyle::SubControl QMdiSubWindowPrivate::getSubControl(const
    QPoint &pos) const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qmdisubwindowprivate.html#getSubControl

    Parameters
    ----------

    pos : QPoint
      Passed on as a value: Qt reads the C++ QPoint, which stays Python's
      own.

    Returns
    -------

    QStyle.SubControl
      The member standing for the number Qt gave back. For a number Qt gives
      no name it is the member without a name that
      'QStyle.SubControl(number)' gives.
    """
    #  QStyle::SubControl QMdiSubWindowPrivate::getSubControl(const QPoint
    #      &pos) const
    return QStyle.SubControl(self.uglySide.call(
        'ritual_ZNK20QMdiSubWindowPrivate13getSubControlERK6QPoint',
        self._valueOf(pos),
    ))

  @overload(QStyleOptionTitleBar)
  def hasBorder(self, options: QStyleOptionTitleBar) -> bool:
    """
    Calls Qt's 'bool QMdiSubWindowPrivate::hasBorder(const
    QStyleOptionTitleBar &options) const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qmdisubwindowprivate.html#hasBorder

    Parameters
    ----------

    options : QStyleOptionTitleBar
      Passed on as a value: Qt reads the C++ QStyleOptionTitleBar, which
      stays Python's own.
    """
    #  bool QMdiSubWindowPrivate::hasBorder(const QStyleOptionTitleBar
    #      &options) const
    return self.uglySide.call(
        'ritual_ZNK20QMdiSubWindowPrivate9hasBorderERK20QStyleOptionTitleBa'
        'r',
        self._valueOf(options),
    )

  def autoRaise(self) -> bool:
    """
    Calls Qt's 'bool QMdiSubWindowPrivate::autoRaise() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qmdisubwindowprivate.html#autoRaise
    """
    #  bool QMdiSubWindowPrivate::autoRaise() const
    return self.uglySide.call('ritual_ZNK20QMdiSubWindowPrivate9autoRaiseEv')

  def isResizeOperation(self) -> bool:
    """
    Calls Qt's 'bool QMdiSubWindowPrivate::isResizeOperation() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qmdisubwindowprivate.html#isResizeOperation
    """
    #  bool QMdiSubWindowPrivate::isResizeOperation() const
    return self.uglySide.call(
        'ritual_ZNK20QMdiSubWindowPrivate17isResizeOperationEv',
    )

  def isMoveOperation(self) -> bool:
    """
    Calls Qt's 'bool QMdiSubWindowPrivate::isMoveOperation() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qmdisubwindowprivate.html#isMoveOperation
    """
    #  bool QMdiSubWindowPrivate::isMoveOperation() const
    return self.uglySide.call(
        'ritual_ZNK20QMdiSubWindowPrivate15isMoveOperationEv',
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @rubberBand.SET
  def _setRubberBand(self, value: QRubberBand) -> None:
    """
    Writes Qt's data member 'QRubberBand * QMdiSubWindowPrivate::rubberBand'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    from . import QRubberBand
    if not isinstance(value, (QRubberBand, NoneType)):
      raise TypeException('rubberBand', value, QRubberBand, NoneType)
    #  writes the data member QRubberBand * QMdiSubWindowPrivate::rubberBand
    self.uglySide.call(
        'ritual_set_20QMdiSubWindowPrivate10rubberBand',
        self._addressOf(value),
    )

  @mousePressPosition.SET
  def _setMousePressPosition(self, value: QPoint) -> None:
    """
    Writes Qt's data member 'QPoint
    QMdiSubWindowPrivate::mousePressPosition'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    from ..QtCore import QPoint
    if not isinstance(value, QPoint):
      raise TypeException('mousePressPosition', value, QPoint)
    #  writes the data member QPoint QMdiSubWindowPrivate::mousePressPosition
    self.uglySide.call(
        'ritual_set_20QMdiSubWindowPrivate18mousePressPosition',
        self._valueOf(value),
    )

  @oldGeometry.SET
  def _setOldGeometry(self, value: QRect) -> None:
    """
    Writes Qt's data member 'QRect QMdiSubWindowPrivate::oldGeometry'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    from ..QtCore import QRect
    if not isinstance(value, QRect):
      raise TypeException('oldGeometry', value, QRect)
    #  writes the data member QRect QMdiSubWindowPrivate::oldGeometry
    self.uglySide.call(
        'ritual_set_20QMdiSubWindowPrivate11oldGeometry',
        self._valueOf(value),
    )

  @internalMinimumSize.SET
  def _setInternalMinimumSize(self, value: QSize) -> None:
    """
    Writes Qt's data member 'QSize
    QMdiSubWindowPrivate::internalMinimumSize'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    from ..QtCore import QSize
    if not isinstance(value, QSize):
      raise TypeException('internalMinimumSize', value, QSize)
    #  writes the data member QSize QMdiSubWindowPrivate::internalMinimumSize
    self.uglySide.call(
        'ritual_set_20QMdiSubWindowPrivate19internalMinimumSize',
        self._valueOf(value),
    )

  @userMinimumSize.SET
  def _setUserMinimumSize(self, value: QSize) -> None:
    """
    Writes Qt's data member 'QSize QMdiSubWindowPrivate::userMinimumSize'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    from ..QtCore import QSize
    if not isinstance(value, QSize):
      raise TypeException('userMinimumSize', value, QSize)
    #  writes the data member QSize QMdiSubWindowPrivate::userMinimumSize
    self.uglySide.call(
        'ritual_set_20QMdiSubWindowPrivate15userMinimumSize',
        self._valueOf(value),
    )

  @restoreSize.SET
  def _setRestoreSize(self, value: QSize) -> None:
    """
    Writes Qt's data member 'QSize QMdiSubWindowPrivate::restoreSize'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    from ..QtCore import QSize
    if not isinstance(value, QSize):
      raise TypeException('restoreSize', value, QSize)
    #  writes the data member QSize QMdiSubWindowPrivate::restoreSize
    self.uglySide.call(
        'ritual_set_20QMdiSubWindowPrivate11restoreSize',
        self._valueOf(value),
    )

  @resizeEnabled.SET
  def _setResizeEnabled(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool QMdiSubWindowPrivate::resizeEnabled'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('resizeEnabled', value, bool)
    #  writes the data member bool QMdiSubWindowPrivate::resizeEnabled
    self.uglySide.call(
        'ritual_set_20QMdiSubWindowPrivate13resizeEnabled', value,
    )

  @moveEnabled.SET
  def _setMoveEnabled(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool QMdiSubWindowPrivate::moveEnabled'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('moveEnabled', value, bool)
    #  writes the data member bool QMdiSubWindowPrivate::moveEnabled
    self.uglySide.call(
        'ritual_set_20QMdiSubWindowPrivate11moveEnabled', value,
    )

  @isInInteractiveMode.SET
  def _setIsInInteractiveMode(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool QMdiSubWindowPrivate::isInInteractiveMode'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('isInInteractiveMode', value, bool)
    #  writes the data member bool QMdiSubWindowPrivate::isInInteractiveMode
    self.uglySide.call(
        'ritual_set_20QMdiSubWindowPrivate19isInInteractiveMode', value,
    )

  @isInRubberBandMode.SET
  def _setIsInRubberBandMode(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool QMdiSubWindowPrivate::isInRubberBandMode'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('isInRubberBandMode', value, bool)
    #  writes the data member bool QMdiSubWindowPrivate::isInRubberBandMode
    self.uglySide.call(
        'ritual_set_20QMdiSubWindowPrivate18isInRubberBandMode', value,
    )

  @isShadeMode.SET
  def _setIsShadeMode(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool QMdiSubWindowPrivate::isShadeMode'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('isShadeMode', value, bool)
    #  writes the data member bool QMdiSubWindowPrivate::isShadeMode
    self.uglySide.call(
        'ritual_set_20QMdiSubWindowPrivate11isShadeMode', value,
    )

  @ignoreWindowTitleChange.SET
  def _setIgnoreWindowTitleChange(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool
    QMdiSubWindowPrivate::ignoreWindowTitleChange'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('ignoreWindowTitleChange', value, bool)
    #  writes the data member bool
    #      QMdiSubWindowPrivate::ignoreWindowTitleChange
    self.uglySide.call(
        'ritual_set_20QMdiSubWindowPrivate23ignoreWindowTitleChange', value,
    )

  @ignoreNextActivationEvent.SET
  def _setIgnoreNextActivationEvent(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool
    QMdiSubWindowPrivate::ignoreNextActivationEvent'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('ignoreNextActivationEvent', value, bool)
    #  writes the data member bool
    #      QMdiSubWindowPrivate::ignoreNextActivationEvent
    self.uglySide.call(
        'ritual_set_20QMdiSubWindowPrivate25ignoreNextActivationEvent',
        value,
    )

  @activationEnabled.SET
  def _setActivationEnabled(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool QMdiSubWindowPrivate::activationEnabled'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('activationEnabled', value, bool)
    #  writes the data member bool QMdiSubWindowPrivate::activationEnabled
    self.uglySide.call(
        'ritual_set_20QMdiSubWindowPrivate17activationEnabled', value,
    )

  @isShadeRequestFromMinimizeMode.SET
  def _setIsShadeRequestFromMinimizeMode(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool
    QMdiSubWindowPrivate::isShadeRequestFromMinimizeMode'. Anything but what
    the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('isShadeRequestFromMinimizeMode', value, bool)
    #  writes the data member bool
    #      QMdiSubWindowPrivate::isShadeRequestFromMinimizeMode
    self.uglySide.call(
        'ritual_set_20QMdiSubWindowPrivate30isShadeRequestFromMinimizeMode',
        value,
    )

  @isMaximizeMode.SET
  def _setIsMaximizeMode(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool QMdiSubWindowPrivate::isMaximizeMode'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('isMaximizeMode', value, bool)
    #  writes the data member bool QMdiSubWindowPrivate::isMaximizeMode
    self.uglySide.call(
        'ritual_set_20QMdiSubWindowPrivate14isMaximizeMode', value,
    )

  @isWidgetHiddenByUs.SET
  def _setIsWidgetHiddenByUs(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool QMdiSubWindowPrivate::isWidgetHiddenByUs'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('isWidgetHiddenByUs', value, bool)
    #  writes the data member bool QMdiSubWindowPrivate::isWidgetHiddenByUs
    self.uglySide.call(
        'ritual_set_20QMdiSubWindowPrivate18isWidgetHiddenByUs', value,
    )

  @isActive.SET
  def _setIsActive(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool QMdiSubWindowPrivate::isActive'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('isActive', value, bool)
    #  writes the data member bool QMdiSubWindowPrivate::isActive
    self.uglySide.call('ritual_set_20QMdiSubWindowPrivate8isActive', value)

  @isExplicitlyDeactivated.SET
  def _setIsExplicitlyDeactivated(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool
    QMdiSubWindowPrivate::isExplicitlyDeactivated'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('isExplicitlyDeactivated', value, bool)
    #  writes the data member bool
    #      QMdiSubWindowPrivate::isExplicitlyDeactivated
    self.uglySide.call(
        'ritual_set_20QMdiSubWindowPrivate23isExplicitlyDeactivated', value,
    )

  @keyboardSingleStep.SET
  def _setKeyboardSingleStep(self, value: int) -> None:
    """
    Writes Qt's data member 'int QMdiSubWindowPrivate::keyboardSingleStep'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('keyboardSingleStep', value, int)
    #  writes the data member int QMdiSubWindowPrivate::keyboardSingleStep
    self.uglySide.call(
        'ritual_set_20QMdiSubWindowPrivate18keyboardSingleStep', value,
    )

  @keyboardPageStep.SET
  def _setKeyboardPageStep(self, value: int) -> None:
    """
    Writes Qt's data member 'int QMdiSubWindowPrivate::keyboardPageStep'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('keyboardPageStep', value, int)
    #  writes the data member int QMdiSubWindowPrivate::keyboardPageStep
    self.uglySide.call(
        'ritual_set_20QMdiSubWindowPrivate16keyboardPageStep', value,
    )

  @currentOperation.SET
  def _setCurrentOperation(self, value: Operation) -> None:
    """
    Writes Qt's data member 'QMdiSubWindowPrivate::Operation
    QMdiSubWindowPrivate::currentOperation'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    if not isinstance(value, QMdiSubWindowPrivate.Operation):
      raise TypeException(
          'currentOperation', value, QMdiSubWindowPrivate.Operation)
    #  writes the data member Operation
    #      QMdiSubWindowPrivate::currentOperation
    self.uglySide.call(
        'ritual_set_20QMdiSubWindowPrivate16currentOperation', value.value,
    )

  @hoveredSubControl.SET
  def _setHoveredSubControl(self, value: QStyle.SubControl) -> None:
    """
    Writes Qt's data member 'QStyle::SubControl
    QMdiSubWindowPrivate::hoveredSubControl'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    if not isinstance(value, QStyle.SubControl):
      raise TypeException('hoveredSubControl', value, QStyle.SubControl)
    #  writes the data member QStyle::SubControl
    #      QMdiSubWindowPrivate::hoveredSubControl
    self.uglySide.call(
        'ritual_set_20QMdiSubWindowPrivate17hoveredSubControl', value.value,
    )

  @activeSubControl.SET
  def _setActiveSubControl(self, value: QStyle.SubControl) -> None:
    """
    Writes Qt's data member 'QStyle::SubControl
    QMdiSubWindowPrivate::activeSubControl'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    if not isinstance(value, QStyle.SubControl):
      raise TypeException('activeSubControl', value, QStyle.SubControl)
    #  writes the data member QStyle::SubControl
    #      QMdiSubWindowPrivate::activeSubControl
    self.uglySide.call(
        'ritual_set_20QMdiSubWindowPrivate16activeSubControl', value.value,
    )

  @focusInReason.SET
  def _setFocusInReason(self, value: Qt.FocusReason) -> None:
    """
    Writes Qt's data member 'Qt::FocusReason
    QMdiSubWindowPrivate::focusInReason'. Anything but what the member holds
    is refused with 'TypeException'.
    """
    if not isinstance(value, Qt.FocusReason):
      raise TypeException('focusInReason', value, Qt.FocusReason)
    #  writes the data member Qt::FocusReason
    #      QMdiSubWindowPrivate::focusInReason
    self.uglySide.call(
        'ritual_set_20QMdiSubWindowPrivate13focusInReason', value.value,
    )

  @options.SET
  def _setOptions(self, value: QMdiSubWindow.SubWindowOptions) -> None:
    """
    Writes Qt's data member 'QMdiSubWindow::SubWindowOptions
    QMdiSubWindowPrivate::options'. Anything but what the member holds is
    refused with 'TypeException'.
    """
    if not isinstance(value, QMdiSubWindow.SubWindowOptions):
      raise TypeException('options', value, QMdiSubWindow.SubWindowOptions)
    #  writes the data member QMdiSubWindow::SubWindowOptions
    #      QMdiSubWindowPrivate::options
    self.uglySide.call(
        'ritual_set_20QMdiSubWindowPrivate7options', value.value,
    )

  @lastChildWindowTitle.SET
  def _setLastChildWindowTitle(self, value: str) -> None:
    """
    Writes Qt's data member 'QString
    QMdiSubWindowPrivate::lastChildWindowTitle'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    if not isinstance(value, str):
      raise TypeException('lastChildWindowTitle', value, str)
    #  writes the data member QString
    #      QMdiSubWindowPrivate::lastChildWindowTitle
    self.uglySide.call(
        'ritual_set_20QMdiSubWindowPrivate20lastChildWindowTitle', value,
    )

  @titleBarPalette.SET
  def _setTitleBarPalette(self, value: QPalette) -> None:
    """
    Writes Qt's data member 'QPalette QMdiSubWindowPrivate::titleBarPalette'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    from ..QtGui import QPalette
    if not isinstance(value, QPalette):
      raise TypeException('titleBarPalette', value, QPalette)
    #  writes the data member QPalette QMdiSubWindowPrivate::titleBarPalette
    self.uglySide.call(
        'ritual_set_20QMdiSubWindowPrivate15titleBarPalette',
        self._valueOf(value),
    )

  @windowTitle.SET
  def _setWindowTitle(self, value: str) -> None:
    """
    Writes Qt's data member 'QString QMdiSubWindowPrivate::windowTitle'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, str):
      raise TypeException('windowTitle', value, str)
    #  writes the data member QString QMdiSubWindowPrivate::windowTitle
    self.uglySide.call(
        'ritual_set_20QMdiSubWindowPrivate11windowTitle', value,
    )

  @font.SET
  def _setFont(self, value: QFont) -> None:
    """
    Writes Qt's data member 'QFont QMdiSubWindowPrivate::font'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    from ..QtGui import QFont
    if not isinstance(value, QFont):
      raise TypeException('font', value, QFont)
    #  writes the data member QFont QMdiSubWindowPrivate::font
    self.uglySide.call(
        'ritual_set_20QMdiSubWindowPrivate4font', self._valueOf(value),
    )

  @menuIcon.SET
  def _setMenuIcon(self, value: QIcon) -> None:
    """
    Writes Qt's data member 'QIcon QMdiSubWindowPrivate::menuIcon'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    from ..QtGui import QIcon
    if not isinstance(value, QIcon):
      raise TypeException('menuIcon', value, QIcon)
    #  writes the data member QIcon QMdiSubWindowPrivate::menuIcon
    self.uglySide.call(
        'ritual_set_20QMdiSubWindowPrivate8menuIcon', self._valueOf(value),
    )

  @cachedStyleOptions.SET
  def _setCachedStyleOptions(self, value: QStyleOptionTitleBar) -> None:
    """
    Writes Qt's data member 'QStyleOptionTitleBar
    QMdiSubWindowPrivate::cachedStyleOptions'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    from . import QStyleOptionTitleBar
    if not isinstance(value, QStyleOptionTitleBar):
      raise TypeException('cachedStyleOptions', value, QStyleOptionTitleBar)
    #  writes the data member QStyleOptionTitleBar
    #      QMdiSubWindowPrivate::cachedStyleOptions
    self.uglySide.call(
        'ritual_set_20QMdiSubWindowPrivate18cachedStyleOptions',
        self._valueOf(value),
    )

  @originalTitle.SET
  def _setOriginalTitle(self, value: str) -> None:
    """
    Writes Qt's data member 'QString QMdiSubWindowPrivate::originalTitle'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, str):
      raise TypeException('originalTitle', value, str)
    #  writes the data member QString QMdiSubWindowPrivate::originalTitle
    self.uglySide.call(
        'ritual_set_20QMdiSubWindowPrivate13originalTitle', value,
    )

  @overload(QPoint)
  def setNewGeometry(self, pos: QPoint) -> None:
    """
    Calls Qt's 'void QMdiSubWindowPrivate::setNewGeometry(const QPoint
    &pos)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qmdisubwindowprivate.html#setNewGeometry

    Parameters
    ----------

    pos : QPoint
      Passed on as a value: Qt reads the C++ QPoint, which stays Python's
      own.
    """
    #  void QMdiSubWindowPrivate::setNewGeometry(const QPoint &pos)
    self.uglySide.call(
        'ritual_ZN20QMdiSubWindowPrivate14setNewGeometryERK6QPoint',
        self._valueOf(pos),
    )

  @overload(QRect)
  @overload(NoneType)
  def setNewGeometry(self, geometry: Optional[QRect]) -> None:
    """
    Calls Qt's 'void QMdiSubWindowPrivate::setNewGeometry(QRect *geometry)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qmdisubwindowprivate.html#setNewGeometry

    Parameters
    ----------

    geometry : Optional[QRect]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QMdiSubWindowPrivate::setNewGeometry(QRect *geometry)
    self.uglySide.call(
        'ritual_ZN20QMdiSubWindowPrivate14setNewGeometryEP5QRect',
        self._addressOf(geometry),
    )

  def setFocusWidget(self) -> None:
    """
    Calls Qt's 'void QMdiSubWindowPrivate::setFocusWidget()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qmdisubwindowprivate.html#setFocusWidget
    """
    #  void QMdiSubWindowPrivate::setFocusWidget()
    self.uglySide.call('ritual_ZN20QMdiSubWindowPrivate14setFocusWidgetEv')

  @overload(Qt.WindowFlags)
  def setWindowFlags(self, windowFlags: Qt.WindowFlags) -> None:
    """
    Calls Qt's 'void QMdiSubWindowPrivate::setWindowFlags(Qt::WindowFlags
    windowFlags)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qmdisubwindowprivate.html#setWindowFlags

    Parameters
    ----------

    windowFlags : Qt.WindowFlags
      Passed on as its number.
    """
    #  void QMdiSubWindowPrivate::setWindowFlags(Qt::WindowFlags windowFlags)
    self.uglySide.call(
        'ritual_ZN20QMdiSubWindowPrivate14setWindowFlagsE6QFlagsIN2Qt10Wind'
        'owTypeEE',
        windowFlags.value,
    )

  @overload(WindowStateAction)
  @overload(WindowStateAction, bool)
  def setEnabled(
      self,
      action: WindowStateAction,
      enable: bool = True,
  ) -> None:
    """
    Calls Qt's 'void QMdiSubWindowPrivate::setEnabled(WindowStateAction a0,
    bool enable)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qmdisubwindowprivate.html#setEnabled

    Parameters
    ----------

    action : WindowStateAction
      Passed on as its number.

    enable : bool
      Passed on as it is. May be left out, as in Qt: it is then True.
    """
    #  void QMdiSubWindowPrivate::setEnabled(WindowStateAction a0, bool
    #      enable)
    self.uglySide.call(
        'ritual_ZN20QMdiSubWindowPrivate10setEnabledENS_17WindowStateAction'
        'Eb',
        action.value, enable,
    )

  @overload(QSizeGrip)
  @overload(NoneType)
  def setSizeGrip(self, sizeGrip: Optional[QSizeGrip]) -> None:
    """
    Calls Qt's 'void QMdiSubWindowPrivate::setSizeGrip(QSizeGrip *sizeGrip)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qmdisubwindowprivate.html#setSizeGrip

    Parameters
    ----------

    sizeGrip : Optional[QSizeGrip]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QMdiSubWindowPrivate::setSizeGrip(QSizeGrip *sizeGrip)
    self.uglySide.call(
        'ritual_ZN20QMdiSubWindowPrivate11setSizeGripEP9QSizeGrip',
        self._addressOf(sizeGrip),
    )

  @overload()
  @overload(bool)
  def setSizeGripVisible(self, visible: bool = True) -> None:
    """
    Calls Qt's 'void QMdiSubWindowPrivate::setSizeGripVisible(bool visible)
    const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qmdisubwindowprivate.html#setSizeGripVisible

    Parameters
    ----------

    visible : bool
      Passed on as it is. May be left out, as in Qt: it is then True.
    """
    #  void QMdiSubWindowPrivate::setSizeGripVisible(bool visible) const
    self.uglySide.call(
        'ritual_ZNK20QMdiSubWindowPrivate18setSizeGripVisibleEb', visible,
    )

  def setNewWindowTitle(self) -> None:
    """
    Calls Qt's 'void QMdiSubWindowPrivate::setNewWindowTitle()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qmdisubwindowprivate.html#setNewWindowTitle
    """
    #  void QMdiSubWindowPrivate::setNewWindowTitle()
    self.uglySide.call(
        'ritual_ZN20QMdiSubWindowPrivate17setNewWindowTitleEv',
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

  @staticmethod
  def __init__(*__, **_) -> Never:
    """
    Qt's 'QMdiSubWindowPrivate::QMdiSubWindowPrivate()': leans on
    'QMdiSubWindowPrivate::setVisible(QMdiSubWindowPrivate::
    WindowStateAction, bool)', which Qt's source does not mark for use from
    outside Qt and has no code for that could be taken.
    """
    raise NotImplementedError(
        "'QMdiSubWindowPrivate.__init__' has no cute function yet. Qt's "
        "'QMdiSubWindowPrivate::QMdiSubWindowPrivate()': leans on "
        "'QMdiSubWindowPrivate::setVisible(QMdiSubWindowPrivate::WindowState"
        "Action, bool)', which Qt's source does not mark for use from "
        "outside Qt and has no code for that could be taken.")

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

  def q_func(self) -> Optional[QMdiSubWindow]:
    """
    Calls Qt's 'QMdiSubWindow *QMdiSubWindowPrivate::q_func()'.

    Qt's own words: https://doc.qt.io/qt-6/qmdisubwindowprivate.html#q_func

    Returns
    -------

    Optional[QMdiSubWindow]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QMdiSubWindow *QMdiSubWindowPrivate::q_func()
    address = self.uglySide.call('ritual_ZN20QMdiSubWindowPrivate6q_funcEv')
    return QMdiSubWindow._cuteAt(address)

  def _q_updateStaysOnTopHint(self) -> None:
    """
    Calls Qt's 'void QMdiSubWindowPrivate::_q_updateStaysOnTopHint()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qmdisubwindowprivate.html#_q_updateStaysOnTopHint
    """
    #  void QMdiSubWindowPrivate::_q_updateStaysOnTopHint()
    self.uglySide.call(
        'ritual_ZN20QMdiSubWindowPrivate23_q_updateStaysOnTopHintEv',
    )

  def _q_enterInteractiveMode(self) -> None:
    """
    Calls Qt's 'void QMdiSubWindowPrivate::_q_enterInteractiveMode()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qmdisubwindowprivate.html#_q_enterInteractiveMode
    """
    #  void QMdiSubWindowPrivate::_q_enterInteractiveMode()
    self.uglySide.call(
        'ritual_ZN20QMdiSubWindowPrivate23_q_enterInteractiveModeEv',
    )

  def leaveInteractiveMode(self) -> None:
    """
    Calls Qt's 'void QMdiSubWindowPrivate::leaveInteractiveMode()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qmdisubwindowprivate.html#leaveInteractiveMode
    """
    #  void QMdiSubWindowPrivate::leaveInteractiveMode()
    self.uglySide.call(
        'ritual_ZN20QMdiSubWindowPrivate20leaveInteractiveModeEv',
    )

  def removeBaseWidget(self) -> None:
    """
    Calls Qt's 'void QMdiSubWindowPrivate::removeBaseWidget()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qmdisubwindowprivate.html#removeBaseWidget
    """
    #  void QMdiSubWindowPrivate::removeBaseWidget()
    self.uglySide.call('ritual_ZN20QMdiSubWindowPrivate16removeBaseWidgetEv')

  def initOperationMap(self) -> None:
    """
    Calls Qt's 'void QMdiSubWindowPrivate::initOperationMap()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qmdisubwindowprivate.html#initOperationMap
    """
    #  void QMdiSubWindowPrivate::initOperationMap()
    self.uglySide.call('ritual_ZN20QMdiSubWindowPrivate16initOperationMapEv')

  def updateCursor(self) -> None:
    """
    Calls Qt's 'void QMdiSubWindowPrivate::updateCursor()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qmdisubwindowprivate.html#updateCursor
    """
    #  void QMdiSubWindowPrivate::updateCursor()
    self.uglySide.call('ritual_ZN20QMdiSubWindowPrivate12updateCursorEv')

  def updateDirtyRegions(self) -> None:
    """
    Calls Qt's 'void QMdiSubWindowPrivate::updateDirtyRegions()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qmdisubwindowprivate.html#updateDirtyRegions
    """
    #  void QMdiSubWindowPrivate::updateDirtyRegions()
    self.uglySide.call(
        'ritual_ZN20QMdiSubWindowPrivate18updateDirtyRegionsEv',
    )

  def updateGeometryConstraints(self) -> None:
    """
    Calls Qt's 'void QMdiSubWindowPrivate::updateGeometryConstraints()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qmdisubwindowprivate.html
    """
    #  void QMdiSubWindowPrivate::updateGeometryConstraints()
    self.uglySide.call(
        'ritual_ZN20QMdiSubWindowPrivate25updateGeometryConstraintsEv',
    )

  def updateMask(self) -> None:
    """
    Calls Qt's 'void QMdiSubWindowPrivate::updateMask()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qmdisubwindowprivate.html#updateMask
    """
    #  void QMdiSubWindowPrivate::updateMask()
    self.uglySide.call('ritual_ZN20QMdiSubWindowPrivate10updateMaskEv')

  def processClickedSubControl(self) -> None:
    """
    Calls Qt's 'void QMdiSubWindowPrivate::processClickedSubControl()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qmdisubwindowprivate.html#processClickedSubControl
    """
    #  void QMdiSubWindowPrivate::processClickedSubControl()
    self.uglySide.call(
        'ritual_ZN20QMdiSubWindowPrivate24processClickedSubControlEv',
    )

  @overload(Qt.WindowState)
  def ensureWindowState(self, state: Qt.WindowState) -> None:
    """
    Calls Qt's 'void QMdiSubWindowPrivate::ensureWindowState(Qt::WindowState
    state)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qmdisubwindowprivate.html#ensureWindowState

    Parameters
    ----------

    state : Qt.WindowState
      Passed on as its number.
    """
    #  void QMdiSubWindowPrivate::ensureWindowState(Qt::WindowState state)
    self.uglySide.call(
        'ritual_ZN20QMdiSubWindowPrivate17ensureWindowStateEN2Qt11WindowSta'
        'teE',
        state.value,
    )

  def sizeParameters(self) -> Tuple[int, int]:
    """
    Calls Qt's 'void QMdiSubWindowPrivate::sizeParameters(int *margin, int
    *minWidth) const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qmdisubwindowprivate.html#sizeParameters

    Returns
    -------

    Tuple[int, int]
      What Qt left in 'margin' and 'minWidth', in that order.
    """
    #  void QMdiSubWindowPrivate::sizeParameters(int *margin, int *minWidth)
    #      const
    margin = ctypes.c_int()
    minWidth = ctypes.c_int()
    self.uglySide.call(
        'ritual_ZNK20QMdiSubWindowPrivate14sizeParametersEPiS0_',
        ctypes.addressof(margin), ctypes.addressof(minWidth),
    )
    return margin.value, minWidth.value

  @overload(bool)
  def updateWindowTitle(self, requestFromChild: bool) -> None:
    """
    Calls Qt's 'void QMdiSubWindowPrivate::updateWindowTitle(bool
    requestFromChild)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qmdisubwindowprivate.html#updateWindowTitle

    Parameters
    ----------

    requestFromChild : bool
      Passed on as it is.
    """
    #  void QMdiSubWindowPrivate::updateWindowTitle(bool requestFromChild)
    self.uglySide.call(
        'ritual_ZN20QMdiSubWindowPrivate17updateWindowTitleEb',
        requestFromChild,
    )

  def enterRubberBandMode(self) -> None:
    """
    Calls Qt's 'void QMdiSubWindowPrivate::enterRubberBandMode()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qmdisubwindowprivate.html#enterRubberBandMode
    """
    #  void QMdiSubWindowPrivate::enterRubberBandMode()
    self.uglySide.call(
        'ritual_ZN20QMdiSubWindowPrivate19enterRubberBandModeEv',
    )

  def leaveRubberBandMode(self) -> None:
    """
    Calls Qt's 'void QMdiSubWindowPrivate::leaveRubberBandMode()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qmdisubwindowprivate.html#leaveRubberBandMode
    """
    #  void QMdiSubWindowPrivate::leaveRubberBandMode()
    self.uglySide.call(
        'ritual_ZN20QMdiSubWindowPrivate19leaveRubberBandModeEv',
    )

  def restoreFocus(self) -> bool:
    """
    Calls Qt's 'bool QMdiSubWindowPrivate::restoreFocus()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qmdisubwindowprivate.html#restoreFocus
    """
    #  bool QMdiSubWindowPrivate::restoreFocus()
    return self.uglySide.call(
        'ritual_ZN20QMdiSubWindowPrivate12restoreFocusEv',
    )

  def storeFocusWidget(self) -> None:
    """
    Calls Qt's 'void QMdiSubWindowPrivate::storeFocusWidget()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qmdisubwindowprivate.html#storeFocusWidget
    """
    #  void QMdiSubWindowPrivate::storeFocusWidget()
    self.uglySide.call('ritual_ZN20QMdiSubWindowPrivate16storeFocusWidgetEv')

  @overload(WindowStateAction, str, str)
  @overload(WindowStateAction, str, NoneType)
  def addToSystemMenu(
      self,
      action: WindowStateAction,
      text: str,
      slot: Optional[str],
  ) -> None:
    """
    Calls Qt's 'void QMdiSubWindowPrivate::addToSystemMenu(WindowStateAction
    a0, const QString &text, const char *slot)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qmdisubwindowprivate.html#addToSystemMenu

    Parameters
    ----------

    action : WindowStateAction
      Passed on as its number.

    text : str
      Passed on as it is: a QString is made of it for the call.

    slot : Optional[str]
      Passed on as the bytes of the text. None is passed on as no text.
    """
    #  void QMdiSubWindowPrivate::addToSystemMenu(WindowStateAction a0, const
    #      QString &text, const char *slot)
    self.uglySide.call(
        'ritual_ZN20QMdiSubWindowPrivate15addToSystemMenuENS_17WindowStateA'
        'ctionERK7QStringPKc',
        action.value, text, self._bytesOf(slot),
    )

  def originalWindowTitle(self) -> str:
    """
    Calls Qt's 'QString QMdiSubWindowPrivate::originalWindowTitle()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qmdisubwindowprivate.html#originalWindowTitle

    Returns
    -------

    str
      The text Qt gave back.
    """
    #  QString QMdiSubWindowPrivate::originalWindowTitle()
    return self.uglySide.call(
        'ritual_ZN20QMdiSubWindowPrivate19originalWindowTitleEv',
    )

  @staticmethod
  def _q_processFocusChanged(*__, **_) -> Never:
    """
    Qt's 'void QMdiSubWindowPrivate::_q_processFocusChanged(QWidget *old,
    QWidget *now)': leans on
    'QMdiSubWindowPrivate::showButtonsInMenuBar(QMenuBar*)', which Qt's
    source does not mark for use from outside Qt and has no code for that
    could be taken.
    """
    raise NotImplementedError(
        "'QMdiSubWindowPrivate._q_processFocusChanged' has no cute function "
        "yet. Qt's 'void "
        "QMdiSubWindowPrivate::_q_processFocusChanged(QWidget *old, QWidget "
        "*now)': leans on "
        "'QMdiSubWindowPrivate::showButtonsInMenuBar(QMenuBar*)', which "
        "Qt's source does not mark for use from outside Qt and has no code "
        "for that could be taken.")

  @staticmethod
  def createSystemMenu(*__, **_) -> Never:
    """
    Qt's 'void QMdiSubWindowPrivate::createSystemMenu()': leans on
    'QMdiSubWindowPrivate::setVisible(QMdiSubWindowPrivate::
    WindowStateAction, bool)', which Qt's source does not mark for use from
    outside Qt and has no code for that could be taken.
    """
    raise NotImplementedError(
        "'QMdiSubWindowPrivate.createSystemMenu' has no cute function yet. "
        "Qt's 'void QMdiSubWindowPrivate::createSystemMenu()': leans on "
        "'QMdiSubWindowPrivate::setVisible(QMdiSubWindowPrivate::WindowState"
        "Action, bool)', which Qt's source does not mark for use from "
        "outside Qt and has no code for that could be taken.")

  @staticmethod
  def removeButtonsFromMenuBar(*__, **_) -> Never:
    """
    Qt's 'void QMdiSubWindowPrivate::removeButtonsFromMenuBar()': leans on
    'QMdi::ControlContainer::removeButtonsFromMenuBar(QMenuBar*)', which Qt's
    source does not mark for use from outside Qt and has no code for that
    could be taken.
    """
    raise NotImplementedError(
        "'QMdiSubWindowPrivate.removeButtonsFromMenuBar' has no cute "
        "function yet. Qt's 'void "
        "QMdiSubWindowPrivate::removeButtonsFromMenuBar()': leans on "
        "'QMdi::ControlContainer::removeButtonsFromMenuBar(QMenuBar*)', "
        "which Qt's source does not mark for use from outside Qt and has no "
        "code for that could be taken.")

  @staticmethod
  def setActive(*__, **_) -> Never:
    """
    Qt's 'void QMdiSubWindowPrivate::setActive(bool activate, bool
    changeFocus)': leans on
    'QMdiSubWindowPrivate::showButtonsInMenuBar(QMenuBar*)', which Qt's
    source does not mark for use from outside Qt and has no code for that
    could be taken.
    """
    raise NotImplementedError(
        "'QMdiSubWindowPrivate.setActive' has no cute function yet. Qt's "
        "'void QMdiSubWindowPrivate::setActive(bool activate, bool "
        "changeFocus)': leans on "
        "'QMdiSubWindowPrivate::showButtonsInMenuBar(QMenuBar*)', which "
        "Qt's source does not mark for use from outside Qt and has no code "
        "for that could be taken.")

  @staticmethod
  def setMaximizeMode(*__, **_) -> Never:
    """
    Qt's 'void QMdiSubWindowPrivate::setMaximizeMode()': Qt's library has no
    name for it, and its code in Qt's source does not compile apart from its
    file: unknown type name 'ControlContainer'; did you mean
    'QMdi::ControlContainer'?.
    """
    raise NotImplementedError(
        "'QMdiSubWindowPrivate.setMaximizeMode' has no cute function yet. "
        "Qt's 'void QMdiSubWindowPrivate::setMaximizeMode()': Qt's library "
        "has no name for it, and its code in Qt's source does not compile "
        "apart from its file: unknown type name 'ControlContainer'; did you "
        "mean 'QMdi::ControlContainer'?.")

  @staticmethod
  def setMinimizeMode(*__, **_) -> Never:
    """
    Qt's 'void QMdiSubWindowPrivate::setMinimizeMode()': leans on
    'QMdiSubWindowPrivate::showButtonsInMenuBar(QMenuBar*)', which Qt's
    source does not mark for use from outside Qt and has no code for that
    could be taken.
    """
    raise NotImplementedError(
        "'QMdiSubWindowPrivate.setMinimizeMode' has no cute function yet. "
        "Qt's 'void QMdiSubWindowPrivate::setMinimizeMode()': leans on "
        "'QMdiSubWindowPrivate::showButtonsInMenuBar(QMenuBar*)', which "
        "Qt's source does not mark for use from outside Qt and has no code "
        "for that could be taken.")

  @staticmethod
  def setNormalMode(*__, **_) -> Never:
    """
    Qt's 'void QMdiSubWindowPrivate::setNormalMode()': leans on
    'QMdiSubWindowPrivate::showButtonsInMenuBar(QMenuBar*)', which Qt's
    source does not mark for use from outside Qt and has no code for that
    could be taken.
    """
    raise NotImplementedError(
        "'QMdiSubWindowPrivate.setNormalMode' has no cute function yet. "
        "Qt's 'void QMdiSubWindowPrivate::setNormalMode()': leans on "
        "'QMdiSubWindowPrivate::showButtonsInMenuBar(QMenuBar*)', which "
        "Qt's source does not mark for use from outside Qt and has no code "
        "for that could be taken.")

  @staticmethod
  def showButtonsInMenuBar(*__, **_) -> Never:
    """
    Qt's 'void QMdiSubWindowPrivate::showButtonsInMenuBar(QMenuBar
    *menuBar)': Qt's library has no name for it, and its code in Qt's source
    does not compile apart from its file: unknown type name
    'ControlContainer'; did you mean 'QMdi::ControlContainer'?.
    """
    raise NotImplementedError(
        "'QMdiSubWindowPrivate.showButtonsInMenuBar' has no cute function "
        "yet. Qt's 'void "
        "QMdiSubWindowPrivate::showButtonsInMenuBar(QMenuBar *menuBar)': "
        "Qt's library has no name for it, and its code in Qt's source does "
        "not compile apart from its file: unknown type name "
        "'ControlContainer'; did you mean 'QMdi::ControlContainer'?.")

  @staticmethod
  def updateActions(*__, **_) -> Never:
    """
    Qt's 'void QMdiSubWindowPrivate::updateActions()': leans on
    'QMdiSubWindowPrivate::setVisible(QMdiSubWindowPrivate::
    WindowStateAction, bool)', which Qt's source does not mark for use from
    outside Qt and has no code for that could be taken.
    """
    raise NotImplementedError(
        "'QMdiSubWindowPrivate.updateActions' has no cute function yet. "
        "Qt's 'void QMdiSubWindowPrivate::updateActions()': leans on "
        "'QMdiSubWindowPrivate::setVisible(QMdiSubWindowPrivate::WindowState"
        "Action, bool)', which Qt's source does not mark for use from "
        "outside Qt and has no code for that could be taken.")

  @staticmethod
  def updateInternalWindowTitle(*__, **_) -> Never:
    """
    Qt's 'void QMdiSubWindowPrivate::updateInternalWindowTitle()': Qt's
    library has no name for it, and its code in Qt's source does not compile
    apart from its file: use of undeclared identifier
    'qt_setWindowTitle_helperHelper'.
    """
    raise NotImplementedError(
        "'QMdiSubWindowPrivate.updateInternalWindowTitle' has no cute "
        "function yet. Qt's 'void "
        "QMdiSubWindowPrivate::updateInternalWindowTitle()': Qt's library "
        "has no name for it, and its code in Qt's source does not compile "
        "apart from its file: use of undeclared identifier "
        "'qt_setWindowTitle_helperHelper'.")
