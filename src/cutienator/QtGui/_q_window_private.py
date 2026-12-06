"""
QWindowPrivate binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtGui/6.12.0/QtGui/private/qwindow_p.h, Qt 6.12.0. Changes made here are
#  lost.
#
#  Qt means QWindowPrivate to be private: it declares the class in a header
#  it calls private. cutienator does not care. Qt hands objects of the class
#  out all the same, and a class we are handed is a class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.keenum import Kee
from worktoy.waitaminute import TypeException

from ..cute import CuteMixin, CuteNum, WAIT
from ..occult import Rituals
from ..QtCore import Qt, QtPrivate_6_12_0, QObjectPrivate
from . import QSurface, QWindow

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Never, Optional

  from ..QtCore import QEvent, QPoint, QRect, QRectF
  from . import QCursor, QMouseEvent, QPalette, QScreen
else:
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  QCursor = WAIT['QCursor']
  QEvent = WAIT['QEvent']
  QMouseEvent = WAIT['QMouseEvent']
  QRect = WAIT['QRect']
  QRectF = WAIT['QRectF']
  QScreen = WAIT['QScreen']

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class QWindowPrivate(QObjectPrivate):
  """
  The cute side of Qt's QWindowPrivate: a plain Python object standing in
  front of one C++ QWindowPrivate.

  It is built on the cute 'QObjectPrivate', as Qt's QWindowPrivate is built
  on Qt's QObjectPrivate, and has everything that class has.

  What exists
  -----------

  Every function of Qt's QWindowPrivate that has a ritual and that Python can
  call so far, 33 names in all: 'q_func', 'init', 'setCursor', 'applyCursor',
  'globalPosition', 'topLevelWindow', 'eventReceiver', 'windowPalette',
  'setVisible', 'updateVisibility', '_q_clearAlert', 'updateSiblingPosition',
  'windowRecreationRequired', 'create', 'destroy', 'setTopLevelScreen',
  'connectToScreen', 'disconnectFromScreen', 'emitScreenChangedRecursion',
  'screenForGeometry', 'setTransientParent', 'clearFocusObject',
  'setFocusToTarget', 'closestAcceptableGeometry',
  'participatesInLastWindowClosed', 'treatAsVisible',
  'maybeSynthesizeContextMenuEvent', 'forwardToPopup', 'isPopup',
  'setAutomaticPositionAndResizeEnabled', 'updateDevicePixelRatio', 'get',
  'effectiveState'. It can be made from Python, in 1 way; see '__init__'. The
  data members of Qt's QWindowPrivate that Python can read are attributes, 38
  in all: 'surfaceType', 'windowFlags', 'parentWindow', 'platformWindow',
  'visible', 'visibilityOnDestroy', 'exposed', 'inClose', 'requestedFormat',
  'windowTitle', 'windowFilePath', 'windowIcon', 'geometry',
  'devicePixelRatio', 'windowState', 'visibility', 'resizeEventPending',
  'receivedExpose', 'positionPolicy', 'positionAutomatic', 'resizeAutomatic',
  'contentOrientation', 'opacity', 'mask', 'minimumSize', 'maximumSize',
  'baseSize', 'sizeIncrement', 'modality', 'blockedByModalWindow',
  'updateRequestPending', 'transientParentPropertySet', 'transientParent',
  'topLevelScreen', 'cursor', 'hasCursor', 'lastComposeTime',
  'vulkanInstance'; see the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'const QWindow *QWindowPrivate::q_func() const': takes in Python
    what 'QWindow *QWindowPrivate::q_func()' takes.
  - Qt's 'QWindowPrivate::~QWindowPrivate()': the destructor: Python never
    removes a C++ QWindowPrivate.
  - Qt's 'void QWindowPrivate::setMinOrMaxSize(QSize *oldSizeMember, const
    QSize &size, qxp::function_ref<void ()> funcWidthChanged,
    qxp::function_ref<void ()> funcHeightChanged)': takes a type Python has
    no way to hand over yet.
  - Qt's 'writes the data member QWindow::SurfaceType
    QWindowPrivate::surfaceType': names the enum 'QWindow::SurfaceType',
    whose class cannot be named here.
  - Qt's 'writes the data member QPointer<QWindow>
    QWindowPrivate::transientParent': a data member of a type Python has no
    way to hand over yet.
  - Qt's 'writes the data member QPointer<QScreen>
    QWindowPrivate::topLevelScreen': a data member of a type Python has no
    way to hand over yet.

  What has no ritual
  ------------------

  3 of the 40 functions Qt declares: 3 not a gap.

  What to expect
  --------------

  - The C++ QWindowPrivate is created at the first use, not by
    'QWindowPrivate(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++ QWindowPrivate.
  - Each name of Qt's QWindowPrivate that has no cute function yet,
    'setMinOrMaxSize', holds a function that raises 'NotImplementedError',
    and its docstring says why.
  """

  #  The enums Qt writes inside QWindowPrivate, each a class in here as in
  #  C++, and the names Qt has for the combinations of its flags enums.

  class FocusTarget(CuteNum, scoped=True):
    """
    The enum 'QWindowPrivate::FocusTarget' of Qt, with the 5 names Qt gives
    in it. C++ keeps these names inside the enum, so the class that holds the
    enum does not have them.
    """

    First = Kee[int](0)
    Last = Kee[int](1)
    Current = Kee[int](2)
    Next = Kee[int](3)
    Prev = Kee[int](4)

  class PositionPolicy(CuteNum):
    """
    The enum 'QWindowPrivate::PositionPolicy' of Qt, with the 2 names Qt
    gives in it.
    """

    WindowFrameInclusive = Kee[int](0)
    WindowFrameExclusive = Kee[int](1)

  class SiblingPosition(CuteNum):
    """
    The enum 'QWindowPrivate::SiblingPosition' of Qt, with the 2 names Qt
    gives in it.
    """

    PositionTop = Kee[int](0)
    PositionBottom = Kee[int](1)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @staticmethod
  @overload(QWindow)
  @overload(NoneType)
  def get(window: Optional[QWindow]) -> Optional[QWindowPrivate]:
    """
    Calls Qt's 'QWindowPrivate *QWindowPrivate::get(QWindow *window)'.

    Qt's own words: https://doc.qt.io/qt-6/qwindowprivate.html#get

    Parameters
    ----------

    window : Optional[QWindow]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    Returns
    -------

    Optional[QWindowPrivate]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QWindowPrivate *QWindowPrivate::get(QWindow *window)
    address = Rituals.callFrom(
        'QtGui', 'ritual_ZN14QWindowPrivate3getEP7QWindow',
        CuteMixin._addressOf(window),
    )
    return QWindowPrivate._cuteAt(address)

  @staticmethod
  @overload(Qt.WindowStates)
  def effectiveState(state: Qt.WindowStates) -> Qt.WindowState:
    """
    Calls Qt's 'Qt::WindowState
    QWindowPrivate::effectiveState(Qt::WindowStates a0)'.

    Qt's own words: https://doc.qt.io/qt-6/qwindowprivate.html#effectiveState

    Parameters
    ----------

    state : Qt.WindowStates
      Passed on as its number.

    Returns
    -------

    Qt.WindowState
      The member standing for the number Qt gave back. For a number Qt gives
      no name it is the member without a name that 'Qt.WindowState(number)'
      gives.
    """
    #  Qt::WindowState QWindowPrivate::effectiveState(Qt::WindowStates a0)
    return Qt.WindowState(Rituals.callFrom(
        'QtGui',
        'ritual_ZN14QWindowPrivate14effectiveStateE6QFlagsIN2Qt11WindowStat'
        'eEE',
        state.value,
    ))

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QWindowPrivate'

  #  What C++ makes a QWindowPrivate of, unasked, where a QWindowPrivate is
  #  taken: the one argument of each constructor Qt does not declare
  #  'explicit'. A call given one of these where a QWindowPrivate is taken
  #  makes one of it; see 'CuteSpace'.
  __implicit_from__ = ('QtPrivate_6_12_0',)

  #  A C++ QWindowPrivate Python makes is of a Cute++ class, in which Python
  #  can take functions over. This ritual hands one over; see
  #  'CuteMixin._takeOver'.
  __take_ritual__ = 'ritual_take_QWindowPrivate'

  #  The functions Qt calls itself that QWindowPrivate is the first to
  #  declare. A class of a program built on it can write one anew, and Qt
  #  then calls that. For each name: the key C++ knows the function by, what
  #  it gives, and what it takes.
  __virtual_functions__ = {
      'eventReceiver': (
          ('_ZN14QWindowPrivate13eventReceiverEv',
           ('address', 'address', 'QtGui:QWindow'),
           ()),
      ),
      'windowPalette': (
          ('_ZNK14QWindowPrivate13windowPaletteEv',
           ('address', 'value', 'QtGui:QPalette'),
           ()),
      ),
      'setVisible': (
          ('_ZN14QWindowPrivate10setVisibleEb',
           ('nothing', 'nothing', ''),
           (
               ('bool', 'number', ''),
           )),
      ),
      'clearFocusObject': (
          ('_ZN14QWindowPrivate16clearFocusObjectEv',
           ('nothing', 'nothing', ''),
           ()),
      ),
      'setFocusToTarget': (
          ('_ZN14QWindowPrivate16setFocusToTargetENS_11FocusTargetEN2Qt11Fo'
           'cusReasonE',
           ('nothing', 'nothing', ''),
           (
               ('int', 'enum', 'QtGui:QWindowPrivate.FocusTarget'),
               ('int', 'enum', 'QtCore:Qt.FocusReason'),
           )),
      ),
      'closestAcceptableGeometry': (
          ('_ZNK14QWindowPrivate25closestAcceptableGeometryERK6QRectF',
           ('address', 'value', 'QtCore:QRectF'),
           (
               ('address', 'value', 'QtCore:QRectF'),
           )),
      ),
      'participatesInLastWindowClosed': (
          ('_ZNK14QWindowPrivate30participatesInLastWindowClosedEv',
           ('bool', 'number', ''),
           ()),
      ),
      'treatAsVisible': (
          ('_ZNK14QWindowPrivate14treatAsVisibleEv',
           ('bool', 'number', ''),
           ()),
      ),
      'maybeSynthesizeContextMenuEvent': (
          ('_ZN14QWindowPrivate31maybeSynthesizeContextMenuEventEP11QMouseE'
           'vent',
           ('nothing', 'nothing', ''),
           (
               ('address', 'address', 'QtGui:QMouseEvent'),
           )),
      ),
  }

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QWindowPrivate, each read and written by
  #  rituals of its own. A member that is a value of a class is read in
  #  place: what reading it gives stands for the member itself, so a change
  #  made through it changes this object, as in C++. One that cannot be
  #  changed has no function writing it, and writing it is refused.
  surfaceType = Field()
  windowFlags = Field()
  parentWindow = Field()
  platformWindow = Field()
  visible = Field()
  visibilityOnDestroy = Field()
  exposed = Field()
  inClose = Field()
  requestedFormat = Field()
  windowTitle = Field()
  windowFilePath = Field()
  windowIcon = Field()
  geometry = Field()
  devicePixelRatio = Field()
  windowState = Field()
  visibility = Field()
  resizeEventPending = Field()
  receivedExpose = Field()
  positionPolicy = Field()
  positionAutomatic = Field()
  resizeAutomatic = Field()
  contentOrientation = Field()
  opacity = Field()
  mask = Field()
  minimumSize = Field()
  maximumSize = Field()
  baseSize = Field()
  sizeIncrement = Field()
  modality = Field()
  blockedByModalWindow = Field()
  updateRequestPending = Field()
  transientParentPropertySet = Field()
  transientParent = Field()
  topLevelScreen = Field()
  cursor = Field()
  hasCursor = Field()
  lastComposeTime = Field()
  vulkanInstance = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @surfaceType.GET
  def _getSurfaceType(self) -> QSurface.SurfaceType:
    """
    Reads Qt's data member 'QWindow::SurfaceType
    QWindowPrivate::surfaceType'.
    """
    #  reads the data member QWindow::SurfaceType QWindowPrivate::surfaceType
    return QSurface.SurfaceType(self.uglySide.call(
        'ritual_get_14QWindowPrivate11surfaceType',
    ))

  @windowFlags.GET
  def _getWindowFlags(self) -> Qt.WindowFlags:
    """
    Reads Qt's data member 'Qt::WindowFlags QWindowPrivate::windowFlags'.
    """
    #  reads the data member Qt::WindowFlags QWindowPrivate::windowFlags
    return Qt.WindowFlags(self.uglySide.call(
        'ritual_get_14QWindowPrivate11windowFlags',
    ))

  @parentWindow.GET
  def _getParentWindow(self) -> Optional[QWindow]:
    """
    Reads Qt's data member 'QWindow * QWindowPrivate::parentWindow'.
    """
    #  reads the data member QWindow * QWindowPrivate::parentWindow
    address = self.uglySide.call('ritual_get_14QWindowPrivate12parentWindow')
    return QWindow._cuteAt(address)

  @platformWindow.GET
  def _getPlatformWindow(self) -> Optional[QPlatformWindow]:
    """
    Reads Qt's data member 'QPlatformWindow *
    QWindowPrivate::platformWindow'.
    """
    #  reads the data member QPlatformWindow * QWindowPrivate::platformWindow
    address = self.uglySide.call(
        'ritual_get_14QWindowPrivate14platformWindow',
    )
    from . import QPlatformWindow
    return QPlatformWindow._cuteAt(address)

  @visible.GET
  def _getVisible(self) -> bool:
    """
    Reads Qt's data member 'bool QWindowPrivate::visible'.
    """
    #  reads the data member bool QWindowPrivate::visible
    return self.uglySide.call('ritual_get_14QWindowPrivate7visible')

  @visibilityOnDestroy.GET
  def _getVisibilityOnDestroy(self) -> bool:
    """
    Reads Qt's data member 'bool QWindowPrivate::visibilityOnDestroy'.
    """
    #  reads the data member bool QWindowPrivate::visibilityOnDestroy
    return self.uglySide.call(
        'ritual_get_14QWindowPrivate19visibilityOnDestroy',
    )

  @exposed.GET
  def _getExposed(self) -> bool:
    """
    Reads Qt's data member 'bool QWindowPrivate::exposed'.
    """
    #  reads the data member bool QWindowPrivate::exposed
    return self.uglySide.call('ritual_get_14QWindowPrivate7exposed')

  @inClose.GET
  def _getInClose(self) -> bool:
    """
    Reads Qt's data member 'bool QWindowPrivate::inClose'.
    """
    #  reads the data member bool QWindowPrivate::inClose
    return self.uglySide.call('ritual_get_14QWindowPrivate7inClose')

  @requestedFormat.GET
  def _getRequestedFormat(self) -> QSurfaceFormat:
    """
    Reads Qt's data member 'QSurfaceFormat QWindowPrivate::requestedFormat'
    in place: what it gives stands for the member itself, and a change made
    through it changes this QWindowPrivate. It keeps this object alive while
    it is held.
    """
    #  reads the data member QSurfaceFormat QWindowPrivate::requestedFormat
    address = self.uglySide.call(
        'ritual_get_14QWindowPrivate15requestedFormat',
    )
    from . import QSurfaceFormat
    return QSurfaceFormat._cuteInside(address, self)

  @windowTitle.GET
  def _getWindowTitle(self) -> str:
    """
    Reads Qt's data member 'QString QWindowPrivate::windowTitle'.
    """
    #  reads the data member QString QWindowPrivate::windowTitle
    return self.uglySide.call('ritual_get_14QWindowPrivate11windowTitle')

  @windowFilePath.GET
  def _getWindowFilePath(self) -> str:
    """
    Reads Qt's data member 'QString QWindowPrivate::windowFilePath'.
    """
    #  reads the data member QString QWindowPrivate::windowFilePath
    return self.uglySide.call('ritual_get_14QWindowPrivate14windowFilePath')

  @windowIcon.GET
  def _getWindowIcon(self) -> QIcon:
    """
    Reads Qt's data member 'QIcon QWindowPrivate::windowIcon' in place: what
    it gives stands for the member itself, and a change made through it
    changes this QWindowPrivate. It keeps this object alive while it is held.
    """
    #  reads the data member QIcon QWindowPrivate::windowIcon
    address = self.uglySide.call('ritual_get_14QWindowPrivate10windowIcon')
    from . import QIcon
    return QIcon._cuteInside(address, self)

  @geometry.GET
  def _getGeometry(self) -> QRect:
    """
    Reads Qt's data member 'QRect QWindowPrivate::geometry' in place: what it
    gives stands for the member itself, and a change made through it changes
    this QWindowPrivate. It keeps this object alive while it is held.
    """
    #  reads the data member QRect QWindowPrivate::geometry
    address = self.uglySide.call('ritual_get_14QWindowPrivate8geometry')
    from ..QtCore import QRect
    return QRect._cuteInside(address, self)

  @devicePixelRatio.GET
  def _getDevicePixelRatio(self) -> float:
    """
    Reads Qt's data member 'qreal QWindowPrivate::devicePixelRatio'.
    """
    #  reads the data member qreal QWindowPrivate::devicePixelRatio
    return self.uglySide.call(
        'ritual_get_14QWindowPrivate16devicePixelRatio',
    )

  @windowState.GET
  def _getWindowState(self) -> Qt.WindowStates:
    """
    Reads Qt's data member 'Qt::WindowStates QWindowPrivate::windowState'.
    """
    #  reads the data member Qt::WindowStates QWindowPrivate::windowState
    return Qt.WindowStates(self.uglySide.call(
        'ritual_get_14QWindowPrivate11windowState',
    ))

  @visibility.GET
  def _getVisibility(self) -> QWindow.Visibility:
    """
    Reads Qt's data member 'QWindow::Visibility QWindowPrivate::visibility'.
    """
    #  reads the data member QWindow::Visibility QWindowPrivate::visibility
    return QWindow.Visibility(self.uglySide.call(
        'ritual_get_14QWindowPrivate10visibility',
    ))

  @resizeEventPending.GET
  def _getResizeEventPending(self) -> bool:
    """
    Reads Qt's data member 'bool QWindowPrivate::resizeEventPending'.
    """
    #  reads the data member bool QWindowPrivate::resizeEventPending
    return self.uglySide.call(
        'ritual_get_14QWindowPrivate18resizeEventPending',
    )

  @receivedExpose.GET
  def _getReceivedExpose(self) -> bool:
    """
    Reads Qt's data member 'bool QWindowPrivate::receivedExpose'.
    """
    #  reads the data member bool QWindowPrivate::receivedExpose
    return self.uglySide.call('ritual_get_14QWindowPrivate14receivedExpose')

  @positionPolicy.GET
  def _getPositionPolicy(self) -> PositionPolicy:
    """
    Reads Qt's data member 'QWindowPrivate::PositionPolicy
    QWindowPrivate::positionPolicy'.
    """
    #  reads the data member PositionPolicy QWindowPrivate::positionPolicy
    return QWindowPrivate.PositionPolicy(self.uglySide.call(
        'ritual_get_14QWindowPrivate14positionPolicy',
    ))

  @positionAutomatic.GET
  def _getPositionAutomatic(self) -> bool:
    """
    Reads Qt's data member 'bool QWindowPrivate::positionAutomatic'.
    """
    #  reads the data member bool QWindowPrivate::positionAutomatic
    return self.uglySide.call(
        'ritual_get_14QWindowPrivate17positionAutomatic',
    )

  @resizeAutomatic.GET
  def _getResizeAutomatic(self) -> bool:
    """
    Reads Qt's data member 'bool QWindowPrivate::resizeAutomatic'.
    """
    #  reads the data member bool QWindowPrivate::resizeAutomatic
    return self.uglySide.call('ritual_get_14QWindowPrivate15resizeAutomatic')

  @contentOrientation.GET
  def _getContentOrientation(self) -> Qt.ScreenOrientation:
    """
    Reads Qt's data member 'Qt::ScreenOrientation
    QWindowPrivate::contentOrientation'.
    """
    #  reads the data member Qt::ScreenOrientation
    #      QWindowPrivate::contentOrientation
    return Qt.ScreenOrientation(self.uglySide.call(
        'ritual_get_14QWindowPrivate18contentOrientation',
    ))

  @opacity.GET
  def _getOpacity(self) -> float:
    """
    Reads Qt's data member 'qreal QWindowPrivate::opacity'.
    """
    #  reads the data member qreal QWindowPrivate::opacity
    return self.uglySide.call('ritual_get_14QWindowPrivate7opacity')

  @mask.GET
  def _getMask(self) -> QRegion:
    """
    Reads Qt's data member 'QRegion QWindowPrivate::mask' in place: what it
    gives stands for the member itself, and a change made through it changes
    this QWindowPrivate. It keeps this object alive while it is held.
    """
    #  reads the data member QRegion QWindowPrivate::mask
    address = self.uglySide.call('ritual_get_14QWindowPrivate4mask')
    from . import QRegion
    return QRegion._cuteInside(address, self)

  @minimumSize.GET
  def _getMinimumSize(self) -> QSize:
    """
    Reads Qt's data member 'QSize QWindowPrivate::minimumSize' in place: what
    it gives stands for the member itself, and a change made through it
    changes this QWindowPrivate. It keeps this object alive while it is held.
    """
    #  reads the data member QSize QWindowPrivate::minimumSize
    address = self.uglySide.call('ritual_get_14QWindowPrivate11minimumSize')
    from ..QtCore import QSize
    return QSize._cuteInside(address, self)

  @maximumSize.GET
  def _getMaximumSize(self) -> QSize:
    """
    Reads Qt's data member 'QSize QWindowPrivate::maximumSize' in place: what
    it gives stands for the member itself, and a change made through it
    changes this QWindowPrivate. It keeps this object alive while it is held.
    """
    #  reads the data member QSize QWindowPrivate::maximumSize
    address = self.uglySide.call('ritual_get_14QWindowPrivate11maximumSize')
    from ..QtCore import QSize
    return QSize._cuteInside(address, self)

  @baseSize.GET
  def _getBaseSize(self) -> QSize:
    """
    Reads Qt's data member 'QSize QWindowPrivate::baseSize' in place: what it
    gives stands for the member itself, and a change made through it changes
    this QWindowPrivate. It keeps this object alive while it is held.
    """
    #  reads the data member QSize QWindowPrivate::baseSize
    address = self.uglySide.call('ritual_get_14QWindowPrivate8baseSize')
    from ..QtCore import QSize
    return QSize._cuteInside(address, self)

  @sizeIncrement.GET
  def _getSizeIncrement(self) -> QSize:
    """
    Reads Qt's data member 'QSize QWindowPrivate::sizeIncrement' in place:
    what it gives stands for the member itself, and a change made through it
    changes this QWindowPrivate. It keeps this object alive while it is held.
    """
    #  reads the data member QSize QWindowPrivate::sizeIncrement
    address = self.uglySide.call(
        'ritual_get_14QWindowPrivate13sizeIncrement',
    )
    from ..QtCore import QSize
    return QSize._cuteInside(address, self)

  @modality.GET
  def _getModality(self) -> Qt.WindowModality:
    """
    Reads Qt's data member 'Qt::WindowModality QWindowPrivate::modality'.
    """
    #  reads the data member Qt::WindowModality QWindowPrivate::modality
    return Qt.WindowModality(self.uglySide.call(
        'ritual_get_14QWindowPrivate8modality',
    ))

  @blockedByModalWindow.GET
  def _getBlockedByModalWindow(self) -> bool:
    """
    Reads Qt's data member 'bool QWindowPrivate::blockedByModalWindow'.
    """
    #  reads the data member bool QWindowPrivate::blockedByModalWindow
    return self.uglySide.call(
        'ritual_get_14QWindowPrivate20blockedByModalWindow',
    )

  @updateRequestPending.GET
  def _getUpdateRequestPending(self) -> bool:
    """
    Reads Qt's data member 'bool QWindowPrivate::updateRequestPending'.
    """
    #  reads the data member bool QWindowPrivate::updateRequestPending
    return self.uglySide.call(
        'ritual_get_14QWindowPrivate20updateRequestPending',
    )

  @transientParentPropertySet.GET
  def _getTransientParentPropertySet(self) -> bool:
    """
    Reads Qt's data member 'bool QWindowPrivate::transientParentPropertySet'.
    """
    #  reads the data member bool QWindowPrivate::transientParentPropertySet
    return self.uglySide.call(
        'ritual_get_14QWindowPrivate26transientParentPropertySet',
    )

  @transientParent.GET
  def _getTransientParent(self) -> Optional[QWindow]:
    """
    Reads Qt's data member 'QPointer<QWindow>
    QWindowPrivate::transientParent'.
    """
    #  reads the data member QPointer<QWindow>
    #      QWindowPrivate::transientParent
    address = self.uglySide.call(
        'ritual_get_14QWindowPrivate15transientParent',
    )
    return QWindow._cuteAt(address)

  @topLevelScreen.GET
  def _getTopLevelScreen(self) -> Optional[QScreen]:
    """
    Reads Qt's data member 'QPointer<QScreen>
    QWindowPrivate::topLevelScreen'.
    """
    #  reads the data member QPointer<QScreen> QWindowPrivate::topLevelScreen
    address = self.uglySide.call(
        'ritual_get_14QWindowPrivate14topLevelScreen',
    )
    from . import QScreen
    return QScreen._cuteAt(address)

  @cursor.GET
  def _getCursor(self) -> QCursor:
    """
    Reads Qt's data member 'QCursor QWindowPrivate::cursor' in place: what it
    gives stands for the member itself, and a change made through it changes
    this QWindowPrivate. It keeps this object alive while it is held.
    """
    #  reads the data member QCursor QWindowPrivate::cursor
    address = self.uglySide.call('ritual_get_14QWindowPrivate6cursor')
    from . import QCursor
    return QCursor._cuteInside(address, self)

  @hasCursor.GET
  def _getHasCursor(self) -> bool:
    """
    Reads Qt's data member 'bool QWindowPrivate::hasCursor'.
    """
    #  reads the data member bool QWindowPrivate::hasCursor
    return self.uglySide.call('ritual_get_14QWindowPrivate9hasCursor')

  @lastComposeTime.GET
  def _getLastComposeTime(self) -> QElapsedTimer:
    """
    Reads Qt's data member 'QElapsedTimer QWindowPrivate::lastComposeTime' in
    place: what it gives stands for the member itself, and a change made
    through it changes this QWindowPrivate. It keeps this object alive while
    it is held.
    """
    #  reads the data member QElapsedTimer QWindowPrivate::lastComposeTime
    address = self.uglySide.call(
        'ritual_get_14QWindowPrivate15lastComposeTime',
    )
    from ..QtCore import QElapsedTimer
    return QElapsedTimer._cuteInside(address, self)

  @vulkanInstance.GET
  def _getVulkanInstance(self) -> Optional[QVulkanInstance]:
    """
    Reads Qt's data member 'QVulkanInstance *
    QWindowPrivate::vulkanInstance'.
    """
    #  reads the data member QVulkanInstance * QWindowPrivate::vulkanInstance
    address = self.uglySide.call(
        'ritual_get_14QWindowPrivate14vulkanInstance',
    )
    from . import QVulkanInstance
    return QVulkanInstance._cuteAt(address)

  def globalPosition(self) -> QPoint:
    """
    Calls Qt's 'QPoint QWindowPrivate::globalPosition() const'.

    Qt's own words: https://doc.qt.io/qt-6/qwindowprivate.html#globalPosition

    Returns
    -------

    QPoint
      A new cute QPoint around the copy Qt gave back. Python owns it.
    """
    #  QPoint QWindowPrivate::globalPosition() const
    address = self.uglySide.call(
        'ritual_ZNK14QWindowPrivate14globalPositionEv',
    )
    from ..QtCore import QPoint
    return QPoint._cuteOwning(address)

  @overload()
  @overload(QWindow.AncestorMode)
  def topLevelWindow(
      self,
      mode: QWindow.AncestorMode = QWindow.AncestorMode.IncludeTransients,
  ) -> Optional[QWindow]:
    """
    Calls Qt's 'QWindow *QWindowPrivate::topLevelWindow(QWindow::AncestorMode
    mode) const'.

    Qt's own words: https://doc.qt.io/qt-6/qwindowprivate.html#topLevelWindow

    Parameters
    ----------

    mode : QWindow.AncestorMode
      Passed on as its number. May be left out, as in Qt: it is then
      QWindow.AncestorMode.IncludeTransients.

    Returns
    -------

    Optional[QWindow]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QWindow *QWindowPrivate::topLevelWindow(QWindow::AncestorMode mode)
    #      const
    address = self.uglySide.call(
        'ritual_ZNK14QWindowPrivate14topLevelWindowEN7QWindow12AncestorMode'
        'E',
        mode.value,
    )
    return QWindow._cuteAt(address)

  def windowPalette(self) -> QPalette:
    """
    Calls Qt's 'QPalette QWindowPrivate::windowPalette() const'.

    Qt's own words: https://doc.qt.io/qt-6/qwindowprivate.html#windowPalette

    Returns
    -------

    QPalette
      A new cute QPalette around the copy Qt gave back. Python owns it.
    """
    #  QPalette QWindowPrivate::windowPalette() const
    ritual = 'ritual_ZNK14QWindowPrivate13windowPaletteEv'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZNK14QWindowPrivate13windowPaletteEv'
    address = self.uglySide.call(ritual)
    from . import QPalette
    return QPalette._cuteOwning(address)

  @overload(QScreen)
  @overload(NoneType)
  def windowRecreationRequired(self, newScreen: Optional[QScreen]) -> bool:
    """
    Calls Qt's 'bool QWindowPrivate::windowRecreationRequired(QScreen
    *newScreen) const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qwindowprivate.html#windowRecreationRequired

    Parameters
    ----------

    newScreen : Optional[QScreen]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  bool QWindowPrivate::windowRecreationRequired(QScreen *newScreen)
    #      const
    return self.uglySide.call(
        'ritual_ZNK14QWindowPrivate24windowRecreationRequiredEP7QScreen',
        self._addressOf(newScreen),
    )

  @overload(QRect)
  def screenForGeometry(self, rect: QRect) -> Optional[QScreen]:
    """
    Calls Qt's 'QScreen *QWindowPrivate::screenForGeometry(const QRect &rect)
    const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qwindowprivate.html#screenForGeometry

    Parameters
    ----------

    rect : QRect
      Passed on as a value: Qt reads the C++ QRect, which stays Python's own.

    Returns
    -------

    Optional[QScreen]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QScreen *QWindowPrivate::screenForGeometry(const QRect &rect) const
    address = self.uglySide.call(
        'ritual_ZNK14QWindowPrivate17screenForGeometryERK5QRect',
        self._valueOf(rect),
    )
    from . import QScreen
    return QScreen._cuteAt(address)

  @overload(QRectF)
  def closestAcceptableGeometry(self, rect: QRectF) -> QRectF:
    """
    Calls Qt's 'QRectF QWindowPrivate::closestAcceptableGeometry(const QRectF
    &rect) const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qwindowprivate.html#closestAcceptableGeometry

    Parameters
    ----------

    rect : QRectF
      Passed on as a value: Qt reads the C++ QRectF, which stays Python's
      own.

    Returns
    -------

    QRectF
      A new cute QRectF around the copy Qt gave back. Python owns it.
    """
    #  QRectF QWindowPrivate::closestAcceptableGeometry(const QRectF &rect)
    #      const
    ritual = (
        'ritual_ZNK14QWindowPrivate25closestAcceptableGeometryERK6QRectF')
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZNK14QWindowPrivate25closestAcceptableGeometryERK6QRe'
          'ctF')
    address = self.uglySide.call(ritual, self._valueOf(rect))
    from ..QtCore import QRectF
    return QRectF._cuteOwning(address)

  def participatesInLastWindowClosed(self) -> bool:
    """
    Calls Qt's 'bool QWindowPrivate::participatesInLastWindowClosed() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qwindowprivate.html#participatesInLastWindowClosed
    """
    #  bool QWindowPrivate::participatesInLastWindowClosed() const
    ritual = 'ritual_ZNK14QWindowPrivate30participatesInLastWindowClosedEv'
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZNK14QWindowPrivate30participatesInLastWindowClosedEv')
    return self.uglySide.call(ritual)

  def treatAsVisible(self) -> bool:
    """
    Calls Qt's 'bool QWindowPrivate::treatAsVisible() const'.

    Qt's own words: https://doc.qt.io/qt-6/qwindowprivate.html#treatAsVisible
    """
    #  bool QWindowPrivate::treatAsVisible() const
    ritual = 'ritual_ZNK14QWindowPrivate14treatAsVisibleEv'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZNK14QWindowPrivate14treatAsVisibleEv'
    return self.uglySide.call(ritual)

  def isPopup(self) -> bool:
    """
    Calls Qt's 'bool QWindowPrivate::isPopup() const'.

    Qt's own words: https://doc.qt.io/qt-6/qwindowprivate.html#isPopup
    """
    #  bool QWindowPrivate::isPopup() const
    return self.uglySide.call('ritual_ZNK14QWindowPrivate7isPopupEv')

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @windowFlags.SET
  def _setWindowFlags(self, value: Qt.WindowFlags) -> None:
    """
    Writes Qt's data member 'Qt::WindowFlags QWindowPrivate::windowFlags'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, Qt.WindowFlags):
      raise TypeException('windowFlags', value, Qt.WindowFlags)
    #  writes the data member Qt::WindowFlags QWindowPrivate::windowFlags
    self.uglySide.call(
        'ritual_set_14QWindowPrivate11windowFlags', value.value,
    )

  @parentWindow.SET
  def _setParentWindow(self, value: QWindow) -> None:
    """
    Writes Qt's data member 'QWindow * QWindowPrivate::parentWindow'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (QWindow, NoneType)):
      raise TypeException('parentWindow', value, QWindow, NoneType)
    #  writes the data member QWindow * QWindowPrivate::parentWindow
    self.uglySide.call(
        'ritual_set_14QWindowPrivate12parentWindow', self._addressOf(value),
    )

  @platformWindow.SET
  def _setPlatformWindow(self, value: QPlatformWindow) -> None:
    """
    Writes Qt's data member 'QPlatformWindow *
    QWindowPrivate::platformWindow'. Anything but what the member holds is
    refused with 'TypeException'.
    """
    from . import QPlatformWindow
    if not isinstance(value, (QPlatformWindow, NoneType)):
      raise TypeException('platformWindow', value, QPlatformWindow, NoneType)
    #  writes the data member QPlatformWindow *
    #      QWindowPrivate::platformWindow
    self.uglySide.call(
        'ritual_set_14QWindowPrivate14platformWindow',
        self._addressOf(value),
    )

  @visible.SET
  def _setVisible(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool QWindowPrivate::visible'. Anything but what
    the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('visible', value, bool)
    #  writes the data member bool QWindowPrivate::visible
    self.uglySide.call('ritual_set_14QWindowPrivate7visible', value)

  @visibilityOnDestroy.SET
  def _setVisibilityOnDestroy(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool QWindowPrivate::visibilityOnDestroy'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('visibilityOnDestroy', value, bool)
    #  writes the data member bool QWindowPrivate::visibilityOnDestroy
    self.uglySide.call(
        'ritual_set_14QWindowPrivate19visibilityOnDestroy', value,
    )

  @exposed.SET
  def _setExposed(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool QWindowPrivate::exposed'. Anything but what
    the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('exposed', value, bool)
    #  writes the data member bool QWindowPrivate::exposed
    self.uglySide.call('ritual_set_14QWindowPrivate7exposed', value)

  @inClose.SET
  def _setInClose(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool QWindowPrivate::inClose'. Anything but what
    the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('inClose', value, bool)
    #  writes the data member bool QWindowPrivate::inClose
    self.uglySide.call('ritual_set_14QWindowPrivate7inClose', value)

  @requestedFormat.SET
  def _setRequestedFormat(self, value: QSurfaceFormat) -> None:
    """
    Writes Qt's data member 'QSurfaceFormat QWindowPrivate::requestedFormat'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    from . import QSurfaceFormat
    if not isinstance(value, QSurfaceFormat):
      raise TypeException('requestedFormat', value, QSurfaceFormat)
    #  writes the data member QSurfaceFormat QWindowPrivate::requestedFormat
    self.uglySide.call(
        'ritual_set_14QWindowPrivate15requestedFormat', self._valueOf(value),
    )

  @windowTitle.SET
  def _setWindowTitle(self, value: str) -> None:
    """
    Writes Qt's data member 'QString QWindowPrivate::windowTitle'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, str):
      raise TypeException('windowTitle', value, str)
    #  writes the data member QString QWindowPrivate::windowTitle
    self.uglySide.call('ritual_set_14QWindowPrivate11windowTitle', value)

  @windowFilePath.SET
  def _setWindowFilePath(self, value: str) -> None:
    """
    Writes Qt's data member 'QString QWindowPrivate::windowFilePath'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, str):
      raise TypeException('windowFilePath', value, str)
    #  writes the data member QString QWindowPrivate::windowFilePath
    self.uglySide.call('ritual_set_14QWindowPrivate14windowFilePath', value)

  @windowIcon.SET
  def _setWindowIcon(self, value: QIcon) -> None:
    """
    Writes Qt's data member 'QIcon QWindowPrivate::windowIcon'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    from . import QIcon
    if not isinstance(value, QIcon):
      raise TypeException('windowIcon', value, QIcon)
    #  writes the data member QIcon QWindowPrivate::windowIcon
    self.uglySide.call(
        'ritual_set_14QWindowPrivate10windowIcon', self._valueOf(value),
    )

  @geometry.SET
  def _setGeometry(self, value: QRect) -> None:
    """
    Writes Qt's data member 'QRect QWindowPrivate::geometry'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    from ..QtCore import QRect
    if not isinstance(value, QRect):
      raise TypeException('geometry', value, QRect)
    #  writes the data member QRect QWindowPrivate::geometry
    self.uglySide.call(
        'ritual_set_14QWindowPrivate8geometry', self._valueOf(value),
    )

  @devicePixelRatio.SET
  def _setDevicePixelRatio(self, value: float) -> None:
    """
    Writes Qt's data member 'qreal QWindowPrivate::devicePixelRatio'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (int, float)):
      raise TypeException('devicePixelRatio', value, int, float)
    #  writes the data member qreal QWindowPrivate::devicePixelRatio
    self.uglySide.call(
        'ritual_set_14QWindowPrivate16devicePixelRatio', value,
    )

  @windowState.SET
  def _setWindowState(self, value: Qt.WindowStates) -> None:
    """
    Writes Qt's data member 'Qt::WindowStates QWindowPrivate::windowState'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, Qt.WindowStates):
      raise TypeException('windowState', value, Qt.WindowStates)
    #  writes the data member Qt::WindowStates QWindowPrivate::windowState
    self.uglySide.call(
        'ritual_set_14QWindowPrivate11windowState', value.value,
    )

  @visibility.SET
  def _setVisibility(self, value: QWindow.Visibility) -> None:
    """
    Writes Qt's data member 'QWindow::Visibility QWindowPrivate::visibility'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, QWindow.Visibility):
      raise TypeException('visibility', value, QWindow.Visibility)
    #  writes the data member QWindow::Visibility QWindowPrivate::visibility
    self.uglySide.call(
        'ritual_set_14QWindowPrivate10visibility', value.value,
    )

  @resizeEventPending.SET
  def _setResizeEventPending(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool QWindowPrivate::resizeEventPending'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('resizeEventPending', value, bool)
    #  writes the data member bool QWindowPrivate::resizeEventPending
    self.uglySide.call(
        'ritual_set_14QWindowPrivate18resizeEventPending', value,
    )

  @receivedExpose.SET
  def _setReceivedExpose(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool QWindowPrivate::receivedExpose'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('receivedExpose', value, bool)
    #  writes the data member bool QWindowPrivate::receivedExpose
    self.uglySide.call('ritual_set_14QWindowPrivate14receivedExpose', value)

  @positionPolicy.SET
  def _setPositionPolicy(self, value: PositionPolicy) -> None:
    """
    Writes Qt's data member 'QWindowPrivate::PositionPolicy
    QWindowPrivate::positionPolicy'. Anything but what the member holds is
    refused with 'TypeException'.
    """
    if not isinstance(value, QWindowPrivate.PositionPolicy):
      raise TypeException(
          'positionPolicy', value, QWindowPrivate.PositionPolicy)
    #  writes the data member PositionPolicy QWindowPrivate::positionPolicy
    self.uglySide.call(
        'ritual_set_14QWindowPrivate14positionPolicy', value.value,
    )

  @positionAutomatic.SET
  def _setPositionAutomatic(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool QWindowPrivate::positionAutomatic'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('positionAutomatic', value, bool)
    #  writes the data member bool QWindowPrivate::positionAutomatic
    self.uglySide.call(
        'ritual_set_14QWindowPrivate17positionAutomatic', value,
    )

  @resizeAutomatic.SET
  def _setResizeAutomatic(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool QWindowPrivate::resizeAutomatic'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('resizeAutomatic', value, bool)
    #  writes the data member bool QWindowPrivate::resizeAutomatic
    self.uglySide.call('ritual_set_14QWindowPrivate15resizeAutomatic', value)

  @contentOrientation.SET
  def _setContentOrientation(self, value: Qt.ScreenOrientation) -> None:
    """
    Writes Qt's data member 'Qt::ScreenOrientation
    QWindowPrivate::contentOrientation'. Anything but what the member holds
    is refused with 'TypeException'.
    """
    if not isinstance(value, Qt.ScreenOrientation):
      raise TypeException('contentOrientation', value, Qt.ScreenOrientation)
    #  writes the data member Qt::ScreenOrientation
    #      QWindowPrivate::contentOrientation
    self.uglySide.call(
        'ritual_set_14QWindowPrivate18contentOrientation', value.value,
    )

  @opacity.SET
  def _setOpacity(self, value: float) -> None:
    """
    Writes Qt's data member 'qreal QWindowPrivate::opacity'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (int, float)):
      raise TypeException('opacity', value, int, float)
    #  writes the data member qreal QWindowPrivate::opacity
    self.uglySide.call('ritual_set_14QWindowPrivate7opacity', value)

  @mask.SET
  def _setMask(self, value: QRegion) -> None:
    """
    Writes Qt's data member 'QRegion QWindowPrivate::mask'. Anything but what
    the member holds is refused with 'TypeException'.
    """
    from . import QRegion
    if not isinstance(value, QRegion):
      raise TypeException('mask', value, QRegion)
    #  writes the data member QRegion QWindowPrivate::mask
    self.uglySide.call(
        'ritual_set_14QWindowPrivate4mask', self._valueOf(value),
    )

  @minimumSize.SET
  def _setMinimumSize(self, value: QSize) -> None:
    """
    Writes Qt's data member 'QSize QWindowPrivate::minimumSize'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    from ..QtCore import QSize
    if not isinstance(value, QSize):
      raise TypeException('minimumSize', value, QSize)
    #  writes the data member QSize QWindowPrivate::minimumSize
    self.uglySide.call(
        'ritual_set_14QWindowPrivate11minimumSize', self._valueOf(value),
    )

  @maximumSize.SET
  def _setMaximumSize(self, value: QSize) -> None:
    """
    Writes Qt's data member 'QSize QWindowPrivate::maximumSize'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    from ..QtCore import QSize
    if not isinstance(value, QSize):
      raise TypeException('maximumSize', value, QSize)
    #  writes the data member QSize QWindowPrivate::maximumSize
    self.uglySide.call(
        'ritual_set_14QWindowPrivate11maximumSize', self._valueOf(value),
    )

  @baseSize.SET
  def _setBaseSize(self, value: QSize) -> None:
    """
    Writes Qt's data member 'QSize QWindowPrivate::baseSize'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    from ..QtCore import QSize
    if not isinstance(value, QSize):
      raise TypeException('baseSize', value, QSize)
    #  writes the data member QSize QWindowPrivate::baseSize
    self.uglySide.call(
        'ritual_set_14QWindowPrivate8baseSize', self._valueOf(value),
    )

  @sizeIncrement.SET
  def _setSizeIncrement(self, value: QSize) -> None:
    """
    Writes Qt's data member 'QSize QWindowPrivate::sizeIncrement'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    from ..QtCore import QSize
    if not isinstance(value, QSize):
      raise TypeException('sizeIncrement', value, QSize)
    #  writes the data member QSize QWindowPrivate::sizeIncrement
    self.uglySide.call(
        'ritual_set_14QWindowPrivate13sizeIncrement', self._valueOf(value),
    )

  @modality.SET
  def _setModality(self, value: Qt.WindowModality) -> None:
    """
    Writes Qt's data member 'Qt::WindowModality QWindowPrivate::modality'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, Qt.WindowModality):
      raise TypeException('modality', value, Qt.WindowModality)
    #  writes the data member Qt::WindowModality QWindowPrivate::modality
    self.uglySide.call('ritual_set_14QWindowPrivate8modality', value.value)

  @blockedByModalWindow.SET
  def _setBlockedByModalWindow(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool QWindowPrivate::blockedByModalWindow'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('blockedByModalWindow', value, bool)
    #  writes the data member bool QWindowPrivate::blockedByModalWindow
    self.uglySide.call(
        'ritual_set_14QWindowPrivate20blockedByModalWindow', value,
    )

  @updateRequestPending.SET
  def _setUpdateRequestPending(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool QWindowPrivate::updateRequestPending'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('updateRequestPending', value, bool)
    #  writes the data member bool QWindowPrivate::updateRequestPending
    self.uglySide.call(
        'ritual_set_14QWindowPrivate20updateRequestPending', value,
    )

  @transientParentPropertySet.SET
  def _setTransientParentPropertySet(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool
    QWindowPrivate::transientParentPropertySet'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('transientParentPropertySet', value, bool)
    #  writes the data member bool QWindowPrivate::transientParentPropertySet
    self.uglySide.call(
        'ritual_set_14QWindowPrivate26transientParentPropertySet', value,
    )

  @cursor.SET
  def _setCursor(self, value: QCursor) -> None:
    """
    Writes Qt's data member 'QCursor QWindowPrivate::cursor'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    from . import QCursor
    if not isinstance(value, QCursor):
      raise TypeException('cursor', value, QCursor)
    #  writes the data member QCursor QWindowPrivate::cursor
    self.uglySide.call(
        'ritual_set_14QWindowPrivate6cursor', self._valueOf(value),
    )

  @hasCursor.SET
  def _setHasCursor(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool QWindowPrivate::hasCursor'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('hasCursor', value, bool)
    #  writes the data member bool QWindowPrivate::hasCursor
    self.uglySide.call('ritual_set_14QWindowPrivate9hasCursor', value)

  @lastComposeTime.SET
  def _setLastComposeTime(self, value: QElapsedTimer) -> None:
    """
    Writes Qt's data member 'QElapsedTimer QWindowPrivate::lastComposeTime'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    from ..QtCore import QElapsedTimer
    if not isinstance(value, QElapsedTimer):
      raise TypeException('lastComposeTime', value, QElapsedTimer)
    #  writes the data member QElapsedTimer QWindowPrivate::lastComposeTime
    self.uglySide.call(
        'ritual_set_14QWindowPrivate15lastComposeTime', self._valueOf(value),
    )

  @vulkanInstance.SET
  def _setVulkanInstance(self, value: QVulkanInstance) -> None:
    """
    Writes Qt's data member 'QVulkanInstance *
    QWindowPrivate::vulkanInstance'. Anything but what the member holds is
    refused with 'TypeException'.
    """
    from . import QVulkanInstance
    if not isinstance(value, (QVulkanInstance, NoneType)):
      raise TypeException('vulkanInstance', value, QVulkanInstance, NoneType)
    #  writes the data member QVulkanInstance *
    #      QWindowPrivate::vulkanInstance
    self.uglySide.call(
        'ritual_set_14QWindowPrivate14vulkanInstance',
        self._addressOf(value),
    )

  @overload()
  @overload(QCursor)
  @overload(NoneType)
  def setCursor(self, c: Optional[QCursor] = None) -> None:
    """
    Calls Qt's 'void QWindowPrivate::setCursor(const QCursor *c)'.

    Qt's own words: https://doc.qt.io/qt-6/qwindowprivate.html#setCursor

    Parameters
    ----------

    c : Optional[QCursor]
      Passed on as the address of its C++ object. None is passed on as no
      object. May be left out, as in Qt: it is then None.
    """
    #  void QWindowPrivate::setCursor(const QCursor *c)
    self.uglySide.call(
        'ritual_ZN14QWindowPrivate9setCursorEPK7QCursor', self._addressOf(c),
    )

  @overload(bool)
  def setVisible(self, visible: bool) -> None:
    """
    Calls Qt's 'void QWindowPrivate::setVisible(bool visible)'.

    Qt's own words: https://doc.qt.io/qt-6/qwindowprivate.html#setVisible

    Parameters
    ----------

    visible : bool
      Passed on as it is.
    """
    #  void QWindowPrivate::setVisible(bool visible)
    ritual = 'ritual_ZN14QWindowPrivate10setVisibleEb'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZN14QWindowPrivate10setVisibleEb'
    self.uglySide.call(ritual, visible)

  @overload(QScreen, bool)
  @overload(NoneType, bool)
  def setTopLevelScreen(
      self,
      newScreen: Optional[QScreen],
      recreate: bool,
  ) -> None:
    """
    Calls Qt's 'void QWindowPrivate::setTopLevelScreen(QScreen *newScreen,
    bool recreate)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qwindowprivate.html#setTopLevelScreen

    Parameters
    ----------

    newScreen : Optional[QScreen]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    recreate : bool
      Passed on as it is.
    """
    #  void QWindowPrivate::setTopLevelScreen(QScreen *newScreen, bool
    #      recreate)
    self.uglySide.call(
        'ritual_ZN14QWindowPrivate17setTopLevelScreenEP7QScreenb',
        self._addressOf(newScreen), recreate,
    )

  @overload(QWindow)
  @overload(NoneType)
  def setTransientParent(self, parent: Optional[QWindow]) -> None:
    """
    Calls Qt's 'void QWindowPrivate::setTransientParent(QWindow *parent)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qwindowprivate.html#setTransientParent

    Parameters
    ----------

    parent : Optional[QWindow]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QWindowPrivate::setTransientParent(QWindow *parent)
    self.uglySide.call(
        'ritual_ZN14QWindowPrivate18setTransientParentEP7QWindow',
        self._addressOf(parent),
    )

  @overload(FocusTarget, Qt.FocusReason)
  def setFocusToTarget(self, a0: FocusTarget, a1: Qt.FocusReason) -> None:
    """
    Calls Qt's 'void QWindowPrivate::setFocusToTarget(FocusTarget a0,
    Qt::FocusReason a1)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qwindowprivate.html#setFocusToTarget

    Parameters
    ----------

    a0 : FocusTarget
      Passed on as its number.

    a1 : Qt.FocusReason
      Passed on as its number.
    """
    #  void QWindowPrivate::setFocusToTarget(FocusTarget a0, Qt::FocusReason
    #      a1)
    ritual = (
        'ritual_ZN14QWindowPrivate16setFocusToTargetENS_11FocusTargetEN2Qt1'
        '1FocusReasonE')
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZN14QWindowPrivate16setFocusToTargetENS_11FocusTarget'
          'EN2Qt11FocusReasonE')
    self.uglySide.call(ritual, a0.value, a1.value)

  @overload(bool)
  def setAutomaticPositionAndResizeEnabled(self, a: bool) -> None:
    """
    Calls Qt's 'void
    QWindowPrivate::setAutomaticPositionAndResizeEnabled(bool a)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qwindowprivate.html

    Parameters
    ----------

    a : bool
      Passed on as it is.
    """
    #  void QWindowPrivate::setAutomaticPositionAndResizeEnabled(bool a)
    self.uglySide.call(
        'ritual_ZN14QWindowPrivate36setAutomaticPositionAndResizeEnabledEb',
        a,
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
  @overload(QtPrivate_6_12_0)
  def __init__(
      self,
      version: QtPrivate_6_12_0 = QtPrivate_6_12_0.QObjectPrivateVersion,
  ) -> None:
    """
    Notes what was given, for Qt's
    'QWindowPrivate::QWindowPrivate(decltype(QObjectPrivateVersion)
    version)', which is called at the first use.

    Qt's own words: https://doc.qt.io/qt-6/qwindowprivate.html#QWindowPrivate

    Parameters
    ----------

    version : QtPrivate_6_12_0
      Passed on as its number. May be left out, as in Qt: it is then
      QtPrivate_6_12_0.QObjectPrivateVersion.
    """
    #  QWindowPrivate::QWindowPrivate(decltype(QObjectPrivateVersion)
    #      version)
    self._noteCreation(QWindowPrivate, lambda: Rituals.callFrom(
        'QtGui', 'ritual_ZN14QWindowPrivateC1E16QtPrivate_6_12_0',
        version.value,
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

  def q_func(self) -> Optional[QWindow]:
    """
    Calls Qt's 'QWindow *QWindowPrivate::q_func()'.

    Qt's own words: https://doc.qt.io/qt-6/qwindowprivate.html#q_func

    Returns
    -------

    Optional[QWindow]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QWindow *QWindowPrivate::q_func()
    address = self.uglySide.call('ritual_ZN14QWindowPrivate6q_funcEv')
    return QWindow._cuteAt(address)

  @overload(QWindow)
  @overload(NoneType)
  @overload(QWindow, QScreen)
  @overload(QWindow, NoneType)
  @overload(NoneType, QScreen)
  @overload(NoneType, NoneType)
  def init(
      self,
      parent: Optional[QWindow],
      targetScreen: Optional[QScreen] = None,
  ) -> None:
    """
    Calls Qt's 'void QWindowPrivate::init(QWindow *parent, QScreen
    *targetScreen)'.

    Qt's own words: https://doc.qt.io/qt-6/qwindowprivate.html#init

    Parameters
    ----------

    parent : Optional[QWindow]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    targetScreen : Optional[QScreen]
      Passed on as the address of its C++ object. None is passed on as no
      object. May be left out, as in Qt: it is then None.
    """
    #  void QWindowPrivate::init(QWindow *parent, QScreen *targetScreen)
    self.uglySide.call(
        'ritual_ZN14QWindowPrivate4initEP7QWindowP7QScreen',
        self._addressOf(parent), self._addressOf(targetScreen),
    )

  def applyCursor(self) -> bool:
    """
    Calls Qt's 'bool QWindowPrivate::applyCursor()'.

    Qt's own words: https://doc.qt.io/qt-6/qwindowprivate.html#applyCursor
    """
    #  bool QWindowPrivate::applyCursor()
    return self.uglySide.call('ritual_ZN14QWindowPrivate11applyCursorEv')

  def eventReceiver(self) -> Optional[QWindow]:
    """
    Calls Qt's 'QWindow *QWindowPrivate::eventReceiver()'.

    Qt's own words: https://doc.qt.io/qt-6/qwindowprivate.html#eventReceiver

    Returns
    -------

    Optional[QWindow]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QWindow *QWindowPrivate::eventReceiver()
    ritual = 'ritual_ZN14QWindowPrivate13eventReceiverEv'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZN14QWindowPrivate13eventReceiverEv'
    address = self.uglySide.call(ritual)
    return QWindow._cuteAt(address)

  def updateVisibility(self) -> None:
    """
    Calls Qt's 'void QWindowPrivate::updateVisibility()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qwindowprivate.html#updateVisibility
    """
    #  void QWindowPrivate::updateVisibility()
    self.uglySide.call('ritual_ZN14QWindowPrivate16updateVisibilityEv')

  def _q_clearAlert(self) -> None:
    """
    Calls Qt's 'void QWindowPrivate::_q_clearAlert()'.

    Qt's own words: https://doc.qt.io/qt-6/qwindowprivate.html#_q_clearAlert
    """
    #  void QWindowPrivate::_q_clearAlert()
    self.uglySide.call('ritual_ZN14QWindowPrivate13_q_clearAlertEv')

  @overload(SiblingPosition)
  def updateSiblingPosition(self, position: SiblingPosition) -> None:
    """
    Calls Qt's 'void QWindowPrivate::updateSiblingPosition(SiblingPosition
    a0)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qwindowprivate.html#updateSiblingPosition

    Parameters
    ----------

    position : SiblingPosition
      Passed on as its number.
    """
    #  void QWindowPrivate::updateSiblingPosition(SiblingPosition a0)
    self.uglySide.call(
        'ritual_ZN14QWindowPrivate21updateSiblingPositionENS_15SiblingPosit'
        'ionE',
        position.value,
    )

  @overload(bool)
  def create(self, recursive: bool) -> None:
    """
    Calls Qt's 'void QWindowPrivate::create(bool recursive)'.

    Qt's own words: https://doc.qt.io/qt-6/qwindowprivate.html#create

    Parameters
    ----------

    recursive : bool
      Passed on as it is.
    """
    #  void QWindowPrivate::create(bool recursive)
    self.uglySide.call('ritual_ZN14QWindowPrivate6createEb', recursive)

  def destroy(self) -> None:
    """
    Calls Qt's 'void QWindowPrivate::destroy()'.

    Qt's own words: https://doc.qt.io/qt-6/qwindowprivate.html#destroy
    """
    #  void QWindowPrivate::destroy()
    self.uglySide.call('ritual_ZN14QWindowPrivate7destroyEv')

  @overload(QScreen)
  @overload(NoneType)
  def connectToScreen(self, topLevelScreen: Optional[QScreen]) -> None:
    """
    Calls Qt's 'void QWindowPrivate::connectToScreen(QScreen
    *topLevelScreen)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qwindowprivate.html#connectToScreen

    Parameters
    ----------

    topLevelScreen : Optional[QScreen]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QWindowPrivate::connectToScreen(QScreen *topLevelScreen)
    self.uglySide.call(
        'ritual_ZN14QWindowPrivate15connectToScreenEP7QScreen',
        self._addressOf(topLevelScreen),
    )

  def disconnectFromScreen(self) -> None:
    """
    Calls Qt's 'void QWindowPrivate::disconnectFromScreen()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qwindowprivate.html#disconnectFromScreen
    """
    #  void QWindowPrivate::disconnectFromScreen()
    self.uglySide.call('ritual_ZN14QWindowPrivate20disconnectFromScreenEv')

  @overload(QScreen)
  @overload(NoneType)
  def emitScreenChangedRecursion(self, newScreen: Optional[QScreen]) -> None:
    """
    Calls Qt's 'void QWindowPrivate::emitScreenChangedRecursion(QScreen
    *newScreen)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qwindowprivate.html#emitScreenChangedRecursion

    Parameters
    ----------

    newScreen : Optional[QScreen]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QWindowPrivate::emitScreenChangedRecursion(QScreen *newScreen)
    self.uglySide.call(
        'ritual_ZN14QWindowPrivate26emitScreenChangedRecursionEP7QScreen',
        self._addressOf(newScreen),
    )

  def clearFocusObject(self) -> None:
    """
    Calls Qt's 'void QWindowPrivate::clearFocusObject()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qwindowprivate.html#clearFocusObject
    """
    #  void QWindowPrivate::clearFocusObject()
    ritual = 'ritual_ZN14QWindowPrivate16clearFocusObjectEv'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZN14QWindowPrivate16clearFocusObjectEv'
    self.uglySide.call(ritual)

  @overload(QMouseEvent)
  @overload(NoneType)
  def maybeSynthesizeContextMenuEvent(
      self,
      event: Optional[QMouseEvent],
  ) -> None:
    """
    Calls Qt's 'void
    QWindowPrivate::maybeSynthesizeContextMenuEvent(QMouseEvent *event)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qwindowprivate.html

    Parameters
    ----------

    event : Optional[QMouseEvent]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QWindowPrivate::maybeSynthesizeContextMenuEvent(QMouseEvent
    #      *event)
    ritual = (
        'ritual_ZN14QWindowPrivate31maybeSynthesizeContextMenuEventEP11QMou'
        'seEvent')
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZN14QWindowPrivate31maybeSynthesizeContextMenuEventEP'
          '11QMouseEvent')
    self.uglySide.call(ritual, self._addressOf(event))

  @overload(QEvent, QWindow)
  @overload(QEvent, NoneType)
  @overload(NoneType, QWindow)
  @overload(NoneType, NoneType)
  def forwardToPopup(
      self,
      event: Optional[QEvent],
      activePopupOnPress: Optional[QWindow],
  ) -> Optional[QWindow]:
    """
    Calls Qt's 'const QWindow *QWindowPrivate::forwardToPopup(QEvent *event,
    const QWindow *activePopupOnPress)'.

    Qt's own words: https://doc.qt.io/qt-6/qwindowprivate.html#forwardToPopup

    Parameters
    ----------

    event : Optional[QEvent]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    activePopupOnPress : Optional[QWindow]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    Returns
    -------

    Optional[QWindow]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  const QWindow *QWindowPrivate::forwardToPopup(QEvent *event, const
    #      QWindow *activePopupOnPress)
    address = self.uglySide.call(
        'ritual_ZN14QWindowPrivate14forwardToPopupEP6QEventPK7QWindow',
        self._addressOf(event), self._addressOf(activePopupOnPress),
    )
    return QWindow._cuteAt(address)

  def updateDevicePixelRatio(self) -> bool:
    """
    Calls Qt's 'bool QWindowPrivate::updateDevicePixelRatio()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qwindowprivate.html#updateDevicePixelRatio
    """
    #  bool QWindowPrivate::updateDevicePixelRatio()
    return self.uglySide.call(
        'ritual_ZN14QWindowPrivate22updateDevicePixelRatioEv',
    )

  @staticmethod
  def setMinOrMaxSize(*__, **_) -> Never:
    """
    Qt's 'void QWindowPrivate::setMinOrMaxSize(QSize *oldSizeMember, const
    QSize &size, qxp::function_ref<void ()> funcWidthChanged,
    qxp::function_ref<void ()> funcHeightChanged)': takes a type Python has
    no way to hand over yet.
    """
    raise NotImplementedError(
        "'QWindowPrivate.setMinOrMaxSize' has no cute function yet. Qt's "
        "'void QWindowPrivate::setMinOrMaxSize(QSize *oldSizeMember, const "
        "QSize &size, qxp::function_ref<void ()> funcWidthChanged, "
        "qxp::function_ref<void ()> funcHeightChanged)': takes a type "
        "Python has no way to hand over yet.")
