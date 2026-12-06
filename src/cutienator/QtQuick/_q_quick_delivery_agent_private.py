"""
QQuickDeliveryAgentPrivate binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtQuick/6.12.0/QtQuick/private/qquickdeliveryagent_p_p.h, Qt 6.12.0.
#  Changes made here are lost.
#
#  Qt means QQuickDeliveryAgentPrivate to be private: it declares the class
#  in a header it calls private. cutienator does not care. Qt hands objects
#  of the class out all the same, and a class we are handed is a class we
#  have.
from __future__ import annotations

import ctypes
from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.keenum import Kee
from worktoy.waitaminute import TypeException

from ..cute import CuteMixin, CuteFlags, CuteNum, MetaCute, WAIT
from ..occult import Rituals
from ..QtCore import Qt, QEvent, QList, QObjectPrivate
from ..QtGui import QPointingDevice, QPointingDevicePrivate
from . import QQuickDeliveryAgent

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Never, Optional

  from ..QtCore import QObject, QPoint, QPointF
  from ..QtGui import QContextMenuEvent, QDragMoveEvent, QEventPoint
  from ..QtGui import QInputDevice, QKeyEvent, QMouseEvent
  from ..QtGui import QMutableSinglePointEvent, QPointerEvent, QTouchEvent
  from ..QtGui import QVector2D
  from . import QQuickDragGrabber, QQuickItem, QQuickPointingDeviceExtra
  from . import QQuickWindow
else:
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  QContextMenuEvent = WAIT['QContextMenuEvent']
  QDragMoveEvent = WAIT['QDragMoveEvent']
  QEventPoint = WAIT['QEventPoint']
  QInputDevice = WAIT['QInputDevice']
  QKeyEvent = WAIT['QKeyEvent']
  QMouseEvent = WAIT['QMouseEvent']
  QMutableSinglePointEvent = WAIT['QMutableSinglePointEvent']
  QObject = WAIT['QObject']
  QPoint = WAIT['QPoint']
  QPointF = WAIT['QPointF']
  QPointerEvent = WAIT['QPointerEvent']
  QQuickDragGrabber = WAIT['QQuickDragGrabber']
  QQuickItem = WAIT['QQuickItem']
  QQuickWindow = WAIT['QQuickWindow']
  QTouchEvent = WAIT['QTouchEvent']
  QVector2D = WAIT['QVector2D']

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class QQuickDeliveryAgentPrivate(QObjectPrivate):
  """
  The cute side of Qt's QQuickDeliveryAgentPrivate: a plain Python object
  standing in front of one C++ QQuickDeliveryAgentPrivate.

  It is built on the cute 'QObjectPrivate', as Qt's
  QQuickDeliveryAgentPrivate is built on Qt's QObjectPrivate, and has
  everything that class has.

  What exists
  -----------

  Every function of Qt's QQuickDeliveryAgentPrivate that has a ritual and
  that Python can call so far, 66 names in all: 'q_func', 'deliverKeyEvent',
  'setFocusInScope', 'clearFocusInScope', 'notifyFocusChangesRecur',
  'clearFocusObject', 'updateFocusItemTransform', 'focusTargetItem',
  'currentOrItemDeliveryAgent', 'isDeliveringTouchAsMouse',
  'cancelTouchMouseSynthesis', 'checkIfDoubleTapped',
  'resetIfDoubleTapPrevented', 'mousePointData', 'eventInDelivery',
  'deliverTouchAsMouse', 'translateTouchEvent', 'removeGrabber',
  'clearGrabbers', 'onGrabChanged', 'clonePointerEvent',
  'sendFilteredMouseEvent', 'sendFilteredPointerEvent',
  'sendFilteredPointerEventImpl', 'deliverSinglePointEventUntilAccepted',
  'handleTouchEvent', 'handleMouseEvent', 'compressTouchEvent',
  'flushFrameSynchronousEvents', 'deliverDelayedTouchEvent',
  'handleWindowDeactivate', 'handleWindowHidden', 'allUpdatedPointsAccepted',
  'localizePointerEvent', 'exclusiveGrabbers', 'anyPointGrabbed',
  'allPointsGrabbed', 'isMouseEvent', 'isMouseOrWheelEvent', 'isHoverEvent',
  'isTouchEvent', 'isTabletEvent', 'isEventFromMouseOrTouchpad',
  'isSynthMouse', 'isWithinDoubleClickInterval', 'isWithinDoubleTapDistance',
  'isSinglePointDevice', 'deviceExtra', 'touchToMouseEvent',
  'ensureDeviceConnected', 'deliverPointerEvent', 'deliverTouchCancelEvent',
  'deliverPressOrReleaseEvent', 'deliverUpdatedPoints',
  'deliverMatchingPointsToItem', 'pointerTargets', 'mergePointerTargets',
  'deliverHoverEvent', 'deliverHoverEventRecursive',
  'deliverHoverEventToItem', 'sendHoverEvent', 'clearHover',
  'deliverDragEvent', 'dragOverThreshold', 'contextMenuTargets',
  'deliverContextMenuEvent'. It can be made from Python, in 1 way; see
  '__init__'. The data members of Qt's QQuickDeliveryAgentPrivate that Python
  can read are attributes, 22 in all: 'rootItem', 'activeFocusItem',
  'dragGrabber', 'lastUngrabbed', 'hasFiltered', 'skipDelivery',
  'currentHoverId', 'lastWheelEventAccepted', 'compressedTouchCount',
  'allowChildEventFiltering', 'hoveredLeafItemFound', 'isSubsceneAgent',
  'frameSynchronousHoverInterval', 'frameSynchronousHoverTimer',
  'lastFocusReason', 'pointerEventRecursionGuard', 'touchMouseId',
  'touchMouseDevice', 'touchMousePressTimestamp', 'touchMousePressPos',
  'sceneTransform', 'lastMousePosition'; see the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'const QQuickDeliveryAgent *QQuickDeliveryAgentPrivate::q_func()
    const': takes in Python what 'QQuickDeliveryAgent
    *QQuickDeliveryAgentPrivate::q_func()' takes.
  - Qt's 'QQuickDeliveryAgentPrivate::~QQuickDeliveryAgentPrivate()': the
    destructor: Python never removes a C++ QQuickDeliveryAgentPrivate.
  - Qt's 'void QQuickDeliveryAgentPrivate::deliverToPassiveGrabbers(const
    QList<QPointer<QObject>> &passiveGrabbers, QPointerEvent *pointerEvent)':
    names 'QList<QPointer<QObject>>', which has no cute class yet.
  - Qt's 'QList<QQuickItem *>
    QQuickDeliveryAgentPrivate::eventTargets(QQuickItem *a0, const QEvent
    *event, int pointId, QPointF localPos, QPointF scenePos,
    qxp::function_ref<std::optional<bool> (QQuickItem *, const QEvent *)>
    predicate) const': takes a type Python has no way to hand over yet.
  - Qt's 'void QQuickDeliveryAgentPrivate::eventTargetsAppend(QQuickItem *a0,
    const QEvent *event, int pointId, QPointF localPos, QPointF scenePos,
    qxp::function_ref<std::optional<bool> (QQuickItem *, const QEvent *)>
    predicate, QList<QQuickItem *> &targets) const': takes a type Python has
    no way to hand over yet.
  - Qt's 'reads the data member HoverItems
    QQuickDeliveryAgentPrivate::hoverItems': a list of
    'QQuickDeliveryAgentPrivate::HoverItemState', whose class has no rituals
    of that list, so its cute class makes no kind of list of it.

  What has no ritual
  ------------------

  1 of the 76 functions Qt declares: 1 cannot be called and cannot be called
  through the meta-object and cannot be copied.

  What to expect
  --------------

  - The C++ QQuickDeliveryAgentPrivate is created at the first use, not by
    'QQuickDeliveryAgentPrivate(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++ QQuickDeliveryAgentPrivate.
  - Each name of Qt's QQuickDeliveryAgentPrivate that has no cute function
    yet, 'deliverToPassiveGrabbers', 'eventTargets', 'eventTargetsAppend',
    'isHoveringMoveEvent', holds a function that raises
    'NotImplementedError', and its docstring says why.
  """

  #  The enums Qt writes inside QQuickDeliveryAgentPrivate, each a class in
  #  here as in C++, and the names Qt has for the combinations of its flags
  #  enums.

  class FocusOption(CuteFlags):
    """
    The flags enum 'QQuickDeliveryAgentPrivate::FocusOption' of Qt, with the
    2 names Qt gives in it. Qt names the type of its combinations
    'QQuickDeliveryAgentPrivate::FocusOptions'.
    """

    DontChangeFocusProperty = 0x1
    DontChangeSubFocusItem = 0x2

  FocusOptions = FocusOption

  class HoverChange(CuteNum, scoped=True):
    """
    The enum 'QQuickDeliveryAgentPrivate::HoverChange' of Qt, with the 2
    names Qt gives in it. C++ keeps these names inside the enum, so the class
    that holds the enum does not have them.
    """

    Clear = Kee[int](0)
    Set = Kee[int](1)

  #  The classes Qt writes inside QQuickDeliveryAgentPrivate, each a class in
  #  here as in C++.

  class HoverItemState(CuteMixin, metaclass=MetaCute):
    """
    The cute side of Qt's QQuickDeliveryAgentPrivate::HoverItemState: a plain
    Python object standing in front of one C++
    QQuickDeliveryAgentPrivate::HoverItemState.

    C++ hands a QQuickDeliveryAgentPrivate::HoverItemState around as a copy,
    so every C++ QQuickDeliveryAgentPrivate::HoverItemState behind a cute one
    is Python's own: it is removed, by the ritual named in
    '__delete_ritual__', when the cute object goes.

    What exists
    -----------

    No function of Qt's QQuickDeliveryAgentPrivate::HoverItemState yet. It
    can be made from Python, in 2 ways; see '__init__'. The data members of
    Qt's QQuickDeliveryAgentPrivate::HoverItemState that Python can read are
    attributes, 2 in all: 'item', 'hoverId'; see the section 'NAMESPACE'.

    What has a ritual and is left out, and why
    ------------------------------------------

    - Qt's 'QQuickDeliveryAgentPrivate::HoverItemState::~HoverItemState()':
      the destructor: Python removes its C++
      QQuickDeliveryAgentPrivate::HoverItemState by it, and has no other use
      for it.
    - Qt's 'writes the data member QPointer<QQuickItem>
      QQuickDeliveryAgentPrivate::HoverItemState::item': a data member of a
      type Python has no way to hand over yet.

    What to expect
    --------------

    - The C++ QQuickDeliveryAgentPrivate::HoverItemState is created at the
      first use, not by 'QQuickDeliveryAgentPrivate::HoverItemState(...)'.
    - A wrong argument is refused in Python, with 'DispatchException', and
      never reaches C++.
    - None is taken wherever Qt takes an object by its address, or text as C
      has it, and is passed on as nothing. Whether Qt can do with nothing
      there is as in C++.
    - A function giving a QQuickDeliveryAgentPrivate::HoverItemState back
      gives a copy the ritual made for Python, in a new cute
      QQuickDeliveryAgentPrivate::HoverItemState.
    """

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    #  Class Variables
    #  The class of Qt this class stands for.
    __qt_class__ = 'QQuickDeliveryAgentPrivate::HoverItemState'

    #  Qt's '~QQuickDeliveryAgentPrivate::HoverItemState()'. Naming it makes
    #  this a value class: Python owns every C++
    #  QQuickDeliveryAgentPrivate::HoverItemState behind a cute one, and
    #  removes it by this ritual.
    __delete_ritual__ = (
        'ritual_ZN26QQuickDeliveryAgentPrivate14HoverItemStateD1Ev')

    #  Fallback Variables

    #  Private Variables

    #  Public Variables
    #  The data members of Qt's QQuickDeliveryAgentPrivate::HoverItemState,
    #  each read and written by rituals of its own. A member that is a value
    #  of a class is read in place: what reading it gives stands for the
    #  member itself, so a change made through it changes this object, as in
    #  C++. One that cannot be changed has no function writing it, and
    #  writing it is refused.
    item = Field()
    hoverId = Field()

    #  Virtual Variables

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @item.GET
    def _getItem(self) -> Optional[QQuickItem]:
      """
      Reads Qt's data member 'QPointer<QQuickItem>
      QQuickDeliveryAgentPrivate::HoverItemState::item'.
      """
      #  reads the data member QPointer<QQuickItem>
      #      QQuickDeliveryAgentPrivate::HoverItemState::item
      address = self.uglySide.call(
          'ritual_get_26QQuickDeliveryAgentPrivate14HoverItemState4item',
      )
      from . import QQuickItem
      return QQuickItem._cuteAt(address)

    @hoverId.GET
    def _getHoverId(self) -> int:
      """
      Reads Qt's data member 'uint
      QQuickDeliveryAgentPrivate::HoverItemState::hoverId'.
      """
      #  reads the data member uint
      #      QQuickDeliveryAgentPrivate::HoverItemState::hoverId
      return self.uglySide.call(
          'ritual_get_26QQuickDeliveryAgentPrivate14HoverItemState7hoverId',
      )

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @hoverId.SET
    def _setHoverId(self, value: int) -> None:
      """
      Writes Qt's data member 'uint
      QQuickDeliveryAgentPrivate::HoverItemState::hoverId'. Anything but what
      the member holds is refused with 'TypeException'.
      """
      if not isinstance(value, int):
        raise TypeException('hoverId', value, int)
      #  writes the data member uint
      #      QQuickDeliveryAgentPrivate::HoverItemState::hoverId
      self.uglySide.call(
          'ritual_set_26QQuickDeliveryAgentPrivate14HoverItemState7hoverId',
          value,
      )

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    def __copy__(self) -> HoverItemState:
      """
      Gives a new QQuickDeliveryAgentPrivate::HoverItemState made by Qt's
      copy constructor: a C++ QQuickDeliveryAgentPrivate::HoverItemState of
      its own, which Python owns, holding what this one holds.
      """
      return QQuickDeliveryAgentPrivate.HoverItemState(self)

    def __deepcopy__(self, memo: dict) -> HoverItemState:
      """As '__copy__': C++ copies a QQuickDeliveryAgentPrivate::HoverItemState whole."""
      return QQuickDeliveryAgentPrivate.HoverItemState(self)

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @overload()
    def __init__(self) -> None:
      """
      Notes what was given, for Qt's
      'QQuickDeliveryAgentPrivate::HoverItemState::HoverItemState()', which
      is called at the first use.

      Qt's own words:
      https://doc.qt.io/qt-6/qquickdeliveryagentprivate-hoveritemstate.html
      """
      #  QQuickDeliveryAgentPrivate::HoverItemState::HoverItemState()
      self._noteCreation(
          QQuickDeliveryAgentPrivate.HoverItemState,
          lambda: Rituals.callFrom(
              'QtQuick',
              'ritual_ZN26QQuickDeliveryAgentPrivate14HoverItemStateC1Ev',
          ))

    @overload(THIS)
    def __init__(
        self,
        other: QQuickDeliveryAgentPrivate.HoverItemState,
    ) -> None:
      """
      Notes what was given, for Qt's
      'QQuickDeliveryAgentPrivate::HoverItemState::HoverItemState(const
      QQuickDeliveryAgentPrivate::HoverItemState &other)', which is called at
      the first use.

      Qt's own words:
      https://doc.qt.io/qt-6/qquickdeliveryagentprivate-hoveritemstate.html

      Parameters
      ----------

      other : QQuickDeliveryAgentPrivate.HoverItemState
        Passed on as a value: Qt reads the C++
        QQuickDeliveryAgentPrivate::HoverItemState, which stays Python's own.
      """
      #  QQuickDeliveryAgentPrivate::HoverItemState::HoverItemState(const
      #      QQuickDeliveryAgentPrivate::HoverItemState &other)
      self._noteCreation(
          QQuickDeliveryAgentPrivate.HoverItemState,
          lambda: Rituals.callFrom(
              'QtQuick',
              'ritual_ZN26QQuickDeliveryAgentPrivate14HoverItemStateC1ERKS0'
              '_',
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

  @staticmethod
  @overload(object, int, Qt.FocusReason)
  def notifyFocusChangesRecur(
      item: object,
      remaining: int,
      reason: Qt.FocusReason,
  ) -> None:
    """
    Calls Qt's 'void
    QQuickDeliveryAgentPrivate::notifyFocusChangesRecur(QQuickItem **item,
    int remaining, Qt::FocusReason reason)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickdeliveryagentprivate.html

    Parameters
    ----------

    item : object
      Memory Qt writes: a writable object with the buffer protocol, as a
      bytearray, a writable memoryview or an array.array, as large as Qt
      needs: Python cannot know how much Qt writes there. Qt is handed where
      it begins. An int is taken as an address and passed on as it is, and
      None as no address.

    remaining : int
      Passed on as it is.

    reason : Qt.FocusReason
      Passed on as its number.
    """
    #  void QQuickDeliveryAgentPrivate::notifyFocusChangesRecur(QQuickItem
    #      **item, int remaining, Qt::FocusReason reason)
    item = CuteMixin._memoryOf(item, ctypes.c_void_p, True)
    Rituals.callFrom(
        'QtQuick',
        'ritual_ZN26QQuickDeliveryAgentPrivate23notifyFocusChangesRecurEPP1'
        '0QQuickItemiN2Qt11FocusReasonE',
        item[0], remaining, reason.value,
    )

  @staticmethod
  @overload(QQuickItem)
  @overload(NoneType)
  def currentOrItemDeliveryAgent(
      item: Optional[QQuickItem],
  ) -> Optional[QQuickDeliveryAgent]:
    """
    Calls Qt's 'QQuickDeliveryAgent
    *QQuickDeliveryAgentPrivate::currentOrItemDeliveryAgent(const QQuickItem
    *item)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickdeliveryagentprivate.html

    Parameters
    ----------

    item : Optional[QQuickItem]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    Returns
    -------

    Optional[QQuickDeliveryAgent]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QQuickDeliveryAgent
    #      *QQuickDeliveryAgentPrivate::currentOrItemDeliveryAgent(const
    #      QQuickItem *item)
    address = Rituals.callFrom(
        'QtQuick',
        'ritual_ZN26QQuickDeliveryAgentPrivate26currentOrItemDeliveryAgentE'
        'PK10QQuickItem',
        CuteMixin._addressOf(item),
    )
    return QQuickDeliveryAgent._cuteAt(address)

  @staticmethod
  @overload(QTouchEvent)
  @overload(NoneType)
  def translateTouchEvent(touchEvent: Optional[QTouchEvent]) -> None:
    """
    Calls Qt's 'void
    QQuickDeliveryAgentPrivate::translateTouchEvent(QTouchEvent
    *touchEvent)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickdeliveryagentprivate.html

    Parameters
    ----------

    touchEvent : Optional[QTouchEvent]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QQuickDeliveryAgentPrivate::translateTouchEvent(QTouchEvent
    #      *touchEvent)
    Rituals.callFrom(
        'QtQuick',
        'ritual_ZN26QQuickDeliveryAgentPrivate19translateTouchEventEP11QTou'
        'chEvent',
        CuteMixin._addressOf(touchEvent),
    )

  @staticmethod
  @overload(QPointerEvent, QPointF)
  @overload(QPointerEvent, NoneType)
  @overload(NoneType, QPointF)
  @overload(NoneType, NoneType)
  def clonePointerEvent(
      event: Optional[QPointerEvent],
      transformedLocalPos: Optional[QPointF],
  ) -> Optional[QPointerEvent]:
    """
    Calls Qt's 'QPointerEvent
    *QQuickDeliveryAgentPrivate::clonePointerEvent(QPointerEvent *event,
    std::optional<QPointF> transformedLocalPos)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickdeliveryagentprivate.html#clonePointerEvent

    Parameters
    ----------

    event : Optional[QPointerEvent]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    transformedLocalPos : Optional[QPointF]
      Passed on as a value: Qt reads the C++ QPointF, which stays Python's
      own. None is passed on as no value.

    Returns
    -------

    Optional[QPointerEvent]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QPointerEvent
    #      *QQuickDeliveryAgentPrivate::clonePointerEvent(QPointerEvent
    #      *event, std::optional<QPointF> transformedLocalPos)
    address = Rituals.callFrom(
        'QtQuick',
        'ritual_ZN26QQuickDeliveryAgentPrivate17clonePointerEventEP13QPoint'
        'erEventSt8optionalI7QPointFE',
        CuteMixin._addressOf(event), None if transformedLocalPos is None else
        CuteMixin._valueOf(transformedLocalPos, 'QPointF'),
    )
    from ..QtGui import QPointerEvent
    return QPointerEvent._cuteAt(address)

  @staticmethod
  @overload(QPointerEvent, QQuickItem)
  @overload(QPointerEvent, NoneType)
  @overload(NoneType, QQuickItem)
  @overload(NoneType, NoneType)
  def localizePointerEvent(
      ev: Optional[QPointerEvent],
      dest: Optional[QQuickItem],
  ) -> None:
    """
    Calls Qt's 'void
    QQuickDeliveryAgentPrivate::localizePointerEvent(QPointerEvent *ev, const
    QQuickItem *dest)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickdeliveryagentprivate.html

    Parameters
    ----------

    ev : Optional[QPointerEvent]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    dest : Optional[QQuickItem]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QQuickDeliveryAgentPrivate::localizePointerEvent(QPointerEvent
    #      *ev, const QQuickItem *dest)
    Rituals.callFrom(
        'QtQuick',
        'ritual_ZN26QQuickDeliveryAgentPrivate20localizePointerEventEP13QPo'
        'interEventPK10QQuickItem',
        CuteMixin._addressOf(ev), CuteMixin._addressOf(dest),
    )

  @staticmethod
  @overload(QPointerEvent)
  @overload(NoneType)
  def anyPointGrabbed(ev: Optional[QPointerEvent]) -> bool:
    """
    Calls Qt's 'bool QQuickDeliveryAgentPrivate::anyPointGrabbed(const
    QPointerEvent *ev)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickdeliveryagentprivate.html#anyPointGrabbed

    Parameters
    ----------

    ev : Optional[QPointerEvent]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  bool QQuickDeliveryAgentPrivate::anyPointGrabbed(const QPointerEvent
    #      *ev)
    return Rituals.callFrom(
        'QtQuick',
        'ritual_ZN26QQuickDeliveryAgentPrivate15anyPointGrabbedEPK13QPointe'
        'rEvent',
        CuteMixin._addressOf(ev),
    )

  @staticmethod
  @overload(QPointerEvent)
  @overload(NoneType)
  def allPointsGrabbed(ev: Optional[QPointerEvent]) -> bool:
    """
    Calls Qt's 'bool QQuickDeliveryAgentPrivate::allPointsGrabbed(const
    QPointerEvent *ev)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickdeliveryagentprivate.html#allPointsGrabbed

    Parameters
    ----------

    ev : Optional[QPointerEvent]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  bool QQuickDeliveryAgentPrivate::allPointsGrabbed(const QPointerEvent
    #      *ev)
    return Rituals.callFrom(
        'QtQuick',
        'ritual_ZN26QQuickDeliveryAgentPrivate16allPointsGrabbedEPK13QPoint'
        'erEvent',
        CuteMixin._addressOf(ev),
    )

  @staticmethod
  @overload(QPointerEvent)
  @overload(NoneType)
  def isMouseEvent(ev: Optional[QPointerEvent]) -> bool:
    """
    Calls Qt's 'bool QQuickDeliveryAgentPrivate::isMouseEvent(const
    QPointerEvent *ev)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickdeliveryagentprivate.html#isMouseEvent

    Parameters
    ----------

    ev : Optional[QPointerEvent]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  bool QQuickDeliveryAgentPrivate::isMouseEvent(const QPointerEvent *ev)
    return Rituals.callFrom(
        'QtQuick',
        'ritual_ZN26QQuickDeliveryAgentPrivate12isMouseEventEPK13QPointerEv'
        'ent',
        CuteMixin._addressOf(ev),
    )

  @staticmethod
  @overload(QPointerEvent)
  @overload(NoneType)
  def isMouseOrWheelEvent(ev: Optional[QPointerEvent]) -> bool:
    """
    Calls Qt's 'bool QQuickDeliveryAgentPrivate::isMouseOrWheelEvent(const
    QPointerEvent *ev)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickdeliveryagentprivate.html

    Parameters
    ----------

    ev : Optional[QPointerEvent]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  bool QQuickDeliveryAgentPrivate::isMouseOrWheelEvent(const
    #      QPointerEvent *ev)
    return Rituals.callFrom(
        'QtQuick',
        'ritual_ZN26QQuickDeliveryAgentPrivate19isMouseOrWheelEventEPK13QPo'
        'interEvent',
        CuteMixin._addressOf(ev),
    )

  @staticmethod
  @overload(QPointerEvent)
  @overload(NoneType)
  def isHoverEvent(ev: Optional[QPointerEvent]) -> bool:
    """
    Calls Qt's 'bool QQuickDeliveryAgentPrivate::isHoverEvent(const
    QPointerEvent *ev)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickdeliveryagentprivate.html#isHoverEvent

    Parameters
    ----------

    ev : Optional[QPointerEvent]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  bool QQuickDeliveryAgentPrivate::isHoverEvent(const QPointerEvent *ev)
    return Rituals.callFrom(
        'QtQuick',
        'ritual_ZN26QQuickDeliveryAgentPrivate12isHoverEventEPK13QPointerEv'
        'ent',
        CuteMixin._addressOf(ev),
    )

  @staticmethod
  @overload(QPointerEvent)
  @overload(NoneType)
  def isTouchEvent(ev: Optional[QPointerEvent]) -> bool:
    """
    Calls Qt's 'bool QQuickDeliveryAgentPrivate::isTouchEvent(const
    QPointerEvent *ev)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickdeliveryagentprivate.html#isTouchEvent

    Parameters
    ----------

    ev : Optional[QPointerEvent]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  bool QQuickDeliveryAgentPrivate::isTouchEvent(const QPointerEvent *ev)
    return Rituals.callFrom(
        'QtQuick',
        'ritual_ZN26QQuickDeliveryAgentPrivate12isTouchEventEPK13QPointerEv'
        'ent',
        CuteMixin._addressOf(ev),
    )

  @staticmethod
  @overload(QPointerEvent)
  @overload(NoneType)
  def isTabletEvent(ev: Optional[QPointerEvent]) -> bool:
    """
    Calls Qt's 'bool QQuickDeliveryAgentPrivate::isTabletEvent(const
    QPointerEvent *ev)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickdeliveryagentprivate.html#isTabletEvent

    Parameters
    ----------

    ev : Optional[QPointerEvent]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  bool QQuickDeliveryAgentPrivate::isTabletEvent(const QPointerEvent
    #      *ev)
    return Rituals.callFrom(
        'QtQuick',
        'ritual_ZN26QQuickDeliveryAgentPrivate13isTabletEventEPK13QPointerE'
        'vent',
        CuteMixin._addressOf(ev),
    )

  @staticmethod
  @overload(QPointerEvent)
  @overload(NoneType)
  def isEventFromMouseOrTouchpad(ev: Optional[QPointerEvent]) -> bool:
    """
    Calls Qt's 'bool
    QQuickDeliveryAgentPrivate::isEventFromMouseOrTouchpad(const
    QPointerEvent *ev)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickdeliveryagentprivate.html

    Parameters
    ----------

    ev : Optional[QPointerEvent]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  bool QQuickDeliveryAgentPrivate::isEventFromMouseOrTouchpad(const
    #      QPointerEvent *ev)
    return Rituals.callFrom(
        'QtQuick',
        'ritual_ZN26QQuickDeliveryAgentPrivate26isEventFromMouseOrTouchpadE'
        'PK13QPointerEvent',
        CuteMixin._addressOf(ev),
    )

  @staticmethod
  @overload(QPointerEvent)
  @overload(NoneType)
  def isSynthMouse(ev: Optional[QPointerEvent]) -> bool:
    """
    Calls Qt's 'bool QQuickDeliveryAgentPrivate::isSynthMouse(const
    QPointerEvent *ev)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickdeliveryagentprivate.html#isSynthMouse

    Parameters
    ----------

    ev : Optional[QPointerEvent]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  bool QQuickDeliveryAgentPrivate::isSynthMouse(const QPointerEvent *ev)
    return Rituals.callFrom(
        'QtQuick',
        'ritual_ZN26QQuickDeliveryAgentPrivate12isSynthMouseEPK13QPointerEv'
        'ent',
        CuteMixin._addressOf(ev),
    )

  @staticmethod
  @overload(int)
  def isWithinDoubleClickInterval(timeInterval: int) -> bool:
    """
    Calls Qt's 'bool
    QQuickDeliveryAgentPrivate::isWithinDoubleClickInterval(ulong
    timeInterval)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickdeliveryagentprivate.html

    Parameters
    ----------

    timeInterval : int
      Passed on as it is.
    """
    #  bool QQuickDeliveryAgentPrivate::isWithinDoubleClickInterval(ulong
    #      timeInterval)
    return Rituals.callFrom(
        'QtQuick',
        'ritual_ZN26QQuickDeliveryAgentPrivate27isWithinDoubleClickInterval'
        'Em',
        timeInterval,
    )

  @staticmethod
  @overload(QPoint)
  def isWithinDoubleTapDistance(distanceBetweenPresses: QPoint) -> bool:
    """
    Calls Qt's 'bool
    QQuickDeliveryAgentPrivate::isWithinDoubleTapDistance(const QPoint
    &distanceBetweenPresses)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickdeliveryagentprivate.html

    Parameters
    ----------

    distanceBetweenPresses : QPoint
      Passed on as a value: Qt reads the C++ QPoint, which stays Python's
      own.
    """
    #  bool QQuickDeliveryAgentPrivate::isWithinDoubleTapDistance(const
    #      QPoint &distanceBetweenPresses)
    return Rituals.callFrom(
        'QtQuick',
        'ritual_ZN26QQuickDeliveryAgentPrivate25isWithinDoubleTapDistanceER'
        'K6QPoint',
        CuteMixin._valueOf(distanceBetweenPresses),
    )

  @staticmethod
  @overload(QInputDevice)
  @overload(NoneType)
  def isSinglePointDevice(dev: Optional[QInputDevice]) -> bool:
    """
    Calls Qt's 'bool QQuickDeliveryAgentPrivate::isSinglePointDevice(const
    QInputDevice *dev)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickdeliveryagentprivate.html

    Parameters
    ----------

    dev : Optional[QInputDevice]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  bool QQuickDeliveryAgentPrivate::isSinglePointDevice(const
    #      QInputDevice *dev)
    return Rituals.callFrom(
        'QtQuick',
        'ritual_ZN26QQuickDeliveryAgentPrivate19isSinglePointDeviceEPK12QIn'
        'putDevice',
        CuteMixin._addressOf(dev),
    )

  @staticmethod
  @overload(QInputDevice)
  @overload(NoneType)
  def deviceExtra(
      device: Optional[QInputDevice],
  ) -> Optional[QQuickPointingDeviceExtra]:
    """
    Calls Qt's 'QQuickPointingDeviceExtra
    *QQuickDeliveryAgentPrivate::deviceExtra(const QInputDevice *device)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickdeliveryagentprivate.html#deviceExtra

    Parameters
    ----------

    device : Optional[QInputDevice]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    Returns
    -------

    Optional[QQuickPointingDeviceExtra]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QQuickPointingDeviceExtra
    #      *QQuickDeliveryAgentPrivate::deviceExtra(const QInputDevice
    #      *device)
    address = Rituals.callFrom(
        'QtQuick',
        'ritual_ZN26QQuickDeliveryAgentPrivate11deviceExtraEPK12QInputDevic'
        'e',
        CuteMixin._addressOf(device),
    )
    from . import QQuickPointingDeviceExtra
    return QQuickPointingDeviceExtra._cuteAt(address)

  @staticmethod
  @overload(float, Qt.Axis, QMouseEvent)
  @overload(float, Qt.Axis, NoneType)
  @overload(float, Qt.Axis, QMouseEvent, int)
  @overload(float, Qt.Axis, NoneType, int)
  def dragOverThreshold(
      d: float,
      axis: Qt.Axis,
      event: Optional[QMouseEvent],
      startDragThreshold: int = -1,
  ) -> bool:
    """
    Calls Qt's 'bool QQuickDeliveryAgentPrivate::dragOverThreshold(qreal d,
    Qt::Axis axis, QMouseEvent *event, int startDragThreshold)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickdeliveryagentprivate.html#dragOverThreshold

    Parameters
    ----------

    d : float
      Passed on as it is.

    axis : Qt.Axis
      Passed on as its number.

    event : Optional[QMouseEvent]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    startDragThreshold : int
      Passed on as it is. May be left out, as in Qt: it is then -1.
    """
    #  bool QQuickDeliveryAgentPrivate::dragOverThreshold(qreal d, Qt::Axis
    #      axis, QMouseEvent *event, int startDragThreshold)
    return Rituals.callFrom(
        'QtQuick',
        'ritual_ZN26QQuickDeliveryAgentPrivate17dragOverThresholdEdN2Qt4Axi'
        'sEP11QMouseEventi',
        d, axis.value, CuteMixin._addressOf(event), startDragThreshold,
    )

  @staticmethod
  @overload(float, Qt.Axis, QEventPoint)
  @overload(float, Qt.Axis, QEventPoint, int)
  def dragOverThreshold(
      d: float,
      axis: Qt.Axis,
      tp: QEventPoint,
      startDragThreshold: int = -1,
  ) -> bool:
    """
    Calls Qt's 'bool QQuickDeliveryAgentPrivate::dragOverThreshold(qreal d,
    Qt::Axis axis, const QEventPoint &tp, int startDragThreshold)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickdeliveryagentprivate.html#dragOverThreshold

    Parameters
    ----------

    d : float
      Passed on as it is.

    axis : Qt.Axis
      Passed on as its number.

    tp : QEventPoint
      Passed on as a value: Qt reads the C++ QEventPoint, which stays
      Python's own.

    startDragThreshold : int
      Passed on as it is. May be left out, as in Qt: it is then -1.
    """
    #  bool QQuickDeliveryAgentPrivate::dragOverThreshold(qreal d, Qt::Axis
    #      axis, const QEventPoint &tp, int startDragThreshold)
    return Rituals.callFrom(
        'QtQuick',
        'ritual_ZN26QQuickDeliveryAgentPrivate17dragOverThresholdEdN2Qt4Axi'
        'sERK11QEventPointi',
        d, axis.value, CuteMixin._valueOf(tp), startDragThreshold,
    )

  @staticmethod
  @overload(QVector2D)
  def dragOverThreshold(delta: QVector2D) -> bool:
    """
    Calls Qt's 'bool QQuickDeliveryAgentPrivate::dragOverThreshold(QVector2D
    delta)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickdeliveryagentprivate.html#dragOverThreshold

    Parameters
    ----------

    delta : QVector2D
      Passed on as a value: Qt reads the C++ QVector2D, which stays Python's
      own.
    """
    #  bool QQuickDeliveryAgentPrivate::dragOverThreshold(QVector2D delta)
    return Rituals.callFrom(
        'QtQuick',
        'ritual_ZN26QQuickDeliveryAgentPrivate17dragOverThresholdE9QVector2'
        'D',
        CuteMixin._valueOf(delta),
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QQuickDeliveryAgentPrivate'

  #  What C++ makes a QQuickDeliveryAgentPrivate of, unasked, where a
  #  QQuickDeliveryAgentPrivate is taken: the one argument of each
  #  constructor Qt does not declare 'explicit'. A call given one of these
  #  where a QQuickDeliveryAgentPrivate is taken makes one of it; see
  #  'CuteSpace'.
  __implicit_from__ = ('QQuickItem',)

  #  A C++ QQuickDeliveryAgentPrivate Python makes is of a Cute++ class, in
  #  which Python can take functions over. This ritual hands one over; see
  #  'CuteMixin._takeOver'.
  __take_ritual__ = 'ritual_take_QQuickDeliveryAgentPrivate'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QQuickDeliveryAgentPrivate, each read and
  #  written by rituals of its own. A member that is a value of a class is
  #  read in place: what reading it gives stands for the member itself, so a
  #  change made through it changes this object, as in C++. One that cannot
  #  be changed has no function writing it, and writing it is refused.
  rootItem = Field()
  activeFocusItem = Field()
  dragGrabber = Field()
  lastUngrabbed = Field()
  hasFiltered = Field()
  skipDelivery = Field()
  currentHoverId = Field()
  lastWheelEventAccepted = Field()
  compressedTouchCount = Field()
  allowChildEventFiltering = Field()
  hoveredLeafItemFound = Field()
  isSubsceneAgent = Field()
  frameSynchronousHoverInterval = Field()
  frameSynchronousHoverTimer = Field()
  lastFocusReason = Field()
  pointerEventRecursionGuard = Field()
  touchMouseId = Field()
  touchMouseDevice = Field()
  touchMousePressTimestamp = Field()
  touchMousePressPos = Field()
  sceneTransform = Field()
  lastMousePosition = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @rootItem.GET
  def _getRootItem(self) -> Optional[QQuickItem]:
    """
    Reads Qt's data member 'QQuickItem *
    QQuickDeliveryAgentPrivate::rootItem'.
    """
    #  reads the data member QQuickItem *
    #      QQuickDeliveryAgentPrivate::rootItem
    address = self.uglySide.call(
        'ritual_get_26QQuickDeliveryAgentPrivate8rootItem',
    )
    from . import QQuickItem
    return QQuickItem._cuteAt(address)

  @activeFocusItem.GET
  def _getActiveFocusItem(self) -> Optional[QQuickItem]:
    """
    Reads Qt's data member 'QQuickItem *
    QQuickDeliveryAgentPrivate::activeFocusItem'.
    """
    #  reads the data member QQuickItem *
    #      QQuickDeliveryAgentPrivate::activeFocusItem
    address = self.uglySide.call(
        'ritual_get_26QQuickDeliveryAgentPrivate15activeFocusItem',
    )
    from . import QQuickItem
    return QQuickItem._cuteAt(address)

  @dragGrabber.GET
  def _getDragGrabber(self) -> Optional[QQuickDragGrabber]:
    """
    Reads Qt's data member 'QQuickDragGrabber *
    QQuickDeliveryAgentPrivate::dragGrabber'.
    """
    #  reads the data member QQuickDragGrabber *
    #      QQuickDeliveryAgentPrivate::dragGrabber
    address = self.uglySide.call(
        'ritual_get_26QQuickDeliveryAgentPrivate11dragGrabber',
    )
    from . import QQuickDragGrabber
    return QQuickDragGrabber._cuteAt(address)

  @lastUngrabbed.GET
  def _getLastUngrabbed(self) -> Optional[QQuickItem]:
    """
    Reads Qt's data member 'QQuickItem *
    QQuickDeliveryAgentPrivate::lastUngrabbed'.
    """
    #  reads the data member QQuickItem *
    #      QQuickDeliveryAgentPrivate::lastUngrabbed
    address = self.uglySide.call(
        'ritual_get_26QQuickDeliveryAgentPrivate13lastUngrabbed',
    )
    from . import QQuickItem
    return QQuickItem._cuteAt(address)

  @hasFiltered.GET
  def _getHasFiltered(self) -> QList[QQuickItem]:
    """
    Reads Qt's data member 'QList<QQuickItem *>
    QQuickDeliveryAgentPrivate::hasFiltered' in place: what it gives stands
    for the member itself, and a change made through it changes this
    QQuickDeliveryAgentPrivate. It keeps this object alive while it is held.
    """
    #  reads the data member QList<QQuickItem *>
    #      QQuickDeliveryAgentPrivate::hasFiltered
    address = self.uglySide.call(
        'ritual_get_26QQuickDeliveryAgentPrivate11hasFiltered',
    )
    from . import QQuickItem
    return QList[QQuickItem]._cuteInside(address, self)

  @skipDelivery.GET
  def _getSkipDelivery(self) -> QList[QQuickItem]:
    """
    Reads Qt's data member 'QList<QQuickItem *>
    QQuickDeliveryAgentPrivate::skipDelivery' in place: what it gives stands
    for the member itself, and a change made through it changes this
    QQuickDeliveryAgentPrivate. It keeps this object alive while it is held.
    """
    #  reads the data member QList<QQuickItem *>
    #      QQuickDeliveryAgentPrivate::skipDelivery
    address = self.uglySide.call(
        'ritual_get_26QQuickDeliveryAgentPrivate12skipDelivery',
    )
    from . import QQuickItem
    return QList[QQuickItem]._cuteInside(address, self)

  @currentHoverId.GET
  def _getCurrentHoverId(self) -> int:
    """
    Reads Qt's data member 'uint QQuickDeliveryAgentPrivate::currentHoverId'.
    """
    #  reads the data member uint QQuickDeliveryAgentPrivate::currentHoverId
    return self.uglySide.call(
        'ritual_get_26QQuickDeliveryAgentPrivate14currentHoverId',
    )

  @lastWheelEventAccepted.GET
  def _getLastWheelEventAccepted(self) -> int:
    """
    Reads Qt's data member 'uint
    QQuickDeliveryAgentPrivate::lastWheelEventAccepted'.
    """
    #  reads the data member uint
    #      QQuickDeliveryAgentPrivate::lastWheelEventAccepted
    return self.uglySide.call(
        'ritual_get_26QQuickDeliveryAgentPrivate22lastWheelEventAccepted',
    )

  @compressedTouchCount.GET
  def _getCompressedTouchCount(self) -> int:
    """
    Reads Qt's data member 'uchar
    QQuickDeliveryAgentPrivate::compressedTouchCount'.
    """
    #  reads the data member uchar
    #      QQuickDeliveryAgentPrivate::compressedTouchCount
    return self.uglySide.call(
        'ritual_get_26QQuickDeliveryAgentPrivate20compressedTouchCount',
    )

  @allowChildEventFiltering.GET
  def _getAllowChildEventFiltering(self) -> bool:
    """
    Reads Qt's data member 'bool
    QQuickDeliveryAgentPrivate::allowChildEventFiltering'.
    """
    #  reads the data member bool
    #      QQuickDeliveryAgentPrivate::allowChildEventFiltering
    return self.uglySide.call(
        'ritual_get_26QQuickDeliveryAgentPrivate24allowChildEventFiltering',
    )

  @hoveredLeafItemFound.GET
  def _getHoveredLeafItemFound(self) -> bool:
    """
    Reads Qt's data member 'bool
    QQuickDeliveryAgentPrivate::hoveredLeafItemFound'.
    """
    #  reads the data member bool
    #      QQuickDeliveryAgentPrivate::hoveredLeafItemFound
    return self.uglySide.call(
        'ritual_get_26QQuickDeliveryAgentPrivate20hoveredLeafItemFound',
    )

  @isSubsceneAgent.GET
  def _getIsSubsceneAgent(self) -> bool:
    """
    Reads Qt's data member 'bool
    QQuickDeliveryAgentPrivate::isSubsceneAgent'.
    """
    #  reads the data member bool QQuickDeliveryAgentPrivate::isSubsceneAgent
    return self.uglySide.call(
        'ritual_get_26QQuickDeliveryAgentPrivate15isSubsceneAgent',
    )

  @frameSynchronousHoverInterval.GET
  def _getFrameSynchronousHoverInterval(self) -> int:
    """
    Reads Qt's data member 'int
    QQuickDeliveryAgentPrivate::frameSynchronousHoverInterval'.
    """
    #  reads the data member int
    #      QQuickDeliveryAgentPrivate::frameSynchronousHoverInterval
    return self.uglySide.call(
        'ritual_get_26QQuickDeliveryAgentPrivate29frameSynchronousHoverInte'
        'rval',
    )

  @frameSynchronousHoverTimer.GET
  def _getFrameSynchronousHoverTimer(self) -> QElapsedTimer:
    """
    Reads Qt's data member 'QElapsedTimer
    QQuickDeliveryAgentPrivate::frameSynchronousHoverTimer' in place: what it
    gives stands for the member itself, and a change made through it changes
    this QQuickDeliveryAgentPrivate. It keeps this object alive while it is
    held.
    """
    #  reads the data member QElapsedTimer
    #      QQuickDeliveryAgentPrivate::frameSynchronousHoverTimer
    address = self.uglySide.call(
        'ritual_get_26QQuickDeliveryAgentPrivate26frameSynchronousHoverTime'
        'r',
    )
    from ..QtCore import QElapsedTimer
    return QElapsedTimer._cuteInside(address, self)

  @lastFocusReason.GET
  def _getLastFocusReason(self) -> Qt.FocusReason:
    """
    Reads Qt's data member 'Qt::FocusReason
    QQuickDeliveryAgentPrivate::lastFocusReason'.
    """
    #  reads the data member Qt::FocusReason
    #      QQuickDeliveryAgentPrivate::lastFocusReason
    return Qt.FocusReason(self.uglySide.call(
        'ritual_get_26QQuickDeliveryAgentPrivate15lastFocusReason',
    ))

  @pointerEventRecursionGuard.GET
  def _getPointerEventRecursionGuard(self) -> int:
    """
    Reads Qt's data member 'int
    QQuickDeliveryAgentPrivate::pointerEventRecursionGuard'.
    """
    #  reads the data member int
    #      QQuickDeliveryAgentPrivate::pointerEventRecursionGuard
    return self.uglySide.call(
        'ritual_get_26QQuickDeliveryAgentPrivate26pointerEventRecursionGuar'
        'd',
    )

  @touchMouseId.GET
  def _getTouchMouseId(self) -> int:
    """
    Reads Qt's data member 'int QQuickDeliveryAgentPrivate::touchMouseId'.
    """
    #  reads the data member int QQuickDeliveryAgentPrivate::touchMouseId
    return self.uglySide.call(
        'ritual_get_26QQuickDeliveryAgentPrivate12touchMouseId',
    )

  @touchMouseDevice.GET
  def _getTouchMouseDevice(self) -> Optional[QPointingDevice]:
    """
    Reads Qt's data member 'const QPointingDevice *
    QQuickDeliveryAgentPrivate::touchMouseDevice'.
    """
    #  reads the data member const QPointingDevice *
    #      QQuickDeliveryAgentPrivate::touchMouseDevice
    address = self.uglySide.call(
        'ritual_get_26QQuickDeliveryAgentPrivate16touchMouseDevice',
    )
    return QPointingDevice._cuteAt(address)

  @touchMousePressTimestamp.GET
  def _getTouchMousePressTimestamp(self) -> int:
    """
    Reads Qt's data member 'ulong
    QQuickDeliveryAgentPrivate::touchMousePressTimestamp'.
    """
    #  reads the data member ulong
    #      QQuickDeliveryAgentPrivate::touchMousePressTimestamp
    return self.uglySide.call(
        'ritual_get_26QQuickDeliveryAgentPrivate24touchMousePressTimestamp',
    )

  @touchMousePressPos.GET
  def _getTouchMousePressPos(self) -> QPoint:
    """
    Reads Qt's data member 'QPoint
    QQuickDeliveryAgentPrivate::touchMousePressPos' in place: what it gives
    stands for the member itself, and a change made through it changes this
    QQuickDeliveryAgentPrivate. It keeps this object alive while it is held.
    """
    #  reads the data member QPoint
    #      QQuickDeliveryAgentPrivate::touchMousePressPos
    address = self.uglySide.call(
        'ritual_get_26QQuickDeliveryAgentPrivate18touchMousePressPos',
    )
    from ..QtCore import QPoint
    return QPoint._cuteInside(address, self)

  @sceneTransform.GET
  def _getSceneTransform(self) -> Optional[QQuickDeliveryAgent.Transform]:
    """
    Reads Qt's data member 'QQuickDeliveryAgent::Transform *
    QQuickDeliveryAgentPrivate::sceneTransform'.
    """
    #  reads the data member QQuickDeliveryAgent::Transform *
    #      QQuickDeliveryAgentPrivate::sceneTransform
    address = self.uglySide.call(
        'ritual_get_26QQuickDeliveryAgentPrivate14sceneTransform',
    )
    return QQuickDeliveryAgent.Transform._cuteAt(address)

  @lastMousePosition.GET
  def _getLastMousePosition(self) -> QPointF:
    """
    Reads Qt's data member 'QPointF
    QQuickDeliveryAgentPrivate::lastMousePosition' in place: what it gives
    stands for the member itself, and a change made through it changes this
    QQuickDeliveryAgentPrivate. It keeps this object alive while it is held.
    """
    #  reads the data member QPointF
    #      QQuickDeliveryAgentPrivate::lastMousePosition
    address = self.uglySide.call(
        'ritual_get_26QQuickDeliveryAgentPrivate17lastMousePosition',
    )
    from ..QtCore import QPointF
    return QPointF._cuteInside(address, self)

  def focusTargetItem(self) -> Optional[QQuickItem]:
    """
    Calls Qt's 'QQuickItem *QQuickDeliveryAgentPrivate::focusTargetItem()
    const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickdeliveryagentprivate.html#focusTargetItem

    Returns
    -------

    Optional[QQuickItem]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QQuickItem *QQuickDeliveryAgentPrivate::focusTargetItem() const
    address = self.uglySide.call(
        'ritual_ZNK26QQuickDeliveryAgentPrivate15focusTargetItemEv',
    )
    from . import QQuickItem
    return QQuickItem._cuteAt(address)

  def isDeliveringTouchAsMouse(self) -> bool:
    """
    Calls Qt's 'bool QQuickDeliveryAgentPrivate::isDeliveringTouchAsMouse()
    const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickdeliveryagentprivate.html
    """
    #  bool QQuickDeliveryAgentPrivate::isDeliveringTouchAsMouse() const
    return self.uglySide.call(
        'ritual_ZNK26QQuickDeliveryAgentPrivate24isDeliveringTouchAsMouseEv',
    )

  def eventInDelivery(self) -> Optional[QPointerEvent]:
    """
    Calls Qt's 'QPointerEvent *QQuickDeliveryAgentPrivate::eventInDelivery()
    const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickdeliveryagentprivate.html#eventInDelivery

    Returns
    -------

    Optional[QPointerEvent]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QPointerEvent *QQuickDeliveryAgentPrivate::eventInDelivery() const
    address = self.uglySide.call(
        'ritual_ZNK26QQuickDeliveryAgentPrivate15eventInDeliveryEv',
    )
    from ..QtGui import QPointerEvent
    return QPointerEvent._cuteAt(address)

  @overload(QQuickItem, QPointerEvent, QEventPoint, bool, bool)
  @overload(QQuickItem, NoneType, QEventPoint, bool, bool)
  @overload(NoneType, QPointerEvent, QEventPoint, bool, bool)
  @overload(NoneType, NoneType, QEventPoint, bool, bool)
  def pointerTargets(
      self,
      item: Optional[QQuickItem],
      event: Optional[QPointerEvent],
      point: QEventPoint,
      checkMouseButtons: bool,
      checkAcceptsTouch: bool,
  ) -> QList[QQuickItem]:
    """
    Calls Qt's 'QList<QQuickItem *>
    QQuickDeliveryAgentPrivate::pointerTargets(QQuickItem *a0, const
    QPointerEvent *event, const QEventPoint &point, bool checkMouseButtons,
    bool checkAcceptsTouch) const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickdeliveryagentprivate.html#pointerTargets

    Parameters
    ----------

    item : Optional[QQuickItem]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    event : Optional[QPointerEvent]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    point : QEventPoint
      Passed on as a value: Qt reads the C++ QEventPoint, which stays
      Python's own.

    checkMouseButtons : bool
      Passed on as it is.

    checkAcceptsTouch : bool
      Passed on as it is.

    Returns
    -------

    QList[QQuickItem]
      A new cute list around the copy Qt gave back. Python owns it.
    """
    #  QList<QQuickItem *>
    #      QQuickDeliveryAgentPrivate::pointerTargets(QQuickItem *a0, const
    #      QPointerEvent *event, const QEventPoint &point, bool
    #      checkMouseButtons, bool checkAcceptsTouch) const
    address = self.uglySide.call(
        'ritual_ZNK26QQuickDeliveryAgentPrivate14pointerTargetsEP10QQuickIt'
        'emPK13QPointerEventRK11QEventPointbb',
        self._addressOf(item), self._addressOf(event), self._valueOf(point),
        checkMouseButtons, checkAcceptsTouch,
    )
    from . import QQuickItem
    return QList[QQuickItem]._cuteOwning(address)

  @overload(QList[QQuickItem], QList[QQuickItem])
  def mergePointerTargets(
      self,
      list1: QList[QQuickItem],
      list2: QList[QQuickItem],
  ) -> QList[QQuickItem]:
    """
    Calls Qt's 'QList<QQuickItem *>
    QQuickDeliveryAgentPrivate::mergePointerTargets(const QList<QQuickItem *>
    &list1, const QList<QQuickItem *> &list2) const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickdeliveryagentprivate.html

    Parameters
    ----------

    list1 : QList[QQuickItem]
      Passed on as a list of Qt: Qt reads the C++ list, which stays Python's
      own. A list or tuple of Python is made into one first, and refused when
      an element does not fit.

    list2 : QList[QQuickItem]
      Passed on as a list of Qt: Qt reads the C++ list, which stays Python's
      own. A list or tuple of Python is made into one first, and refused when
      an element does not fit.

    Returns
    -------

    QList[QQuickItem]
      A new cute list around the copy Qt gave back. Python owns it.
    """
    #  QList<QQuickItem *>
    #      QQuickDeliveryAgentPrivate::mergePointerTargets(const
    #      QList<QQuickItem *> &list1, const QList<QQuickItem *> &list2)
    #      const
    address = self.uglySide.call(
        'ritual_ZNK26QQuickDeliveryAgentPrivate19mergePointerTargetsERK5QLi'
        'stIP10QQuickItemES5_',
        self._valueOf(list1), self._valueOf(list2),
    )
    from . import QQuickItem
    return QList[QQuickItem]._cuteOwning(address)

  @overload(QQuickItem, QContextMenuEvent)
  @overload(QQuickItem, NoneType)
  @overload(NoneType, QContextMenuEvent)
  @overload(NoneType, NoneType)
  def contextMenuTargets(
      self,
      item: Optional[QQuickItem],
      event: Optional[QContextMenuEvent],
  ) -> QList[QQuickItem]:
    """
    Calls Qt's 'QList<QQuickItem *>
    QQuickDeliveryAgentPrivate::contextMenuTargets(QQuickItem *item, const
    QContextMenuEvent *event) const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickdeliveryagentprivate.html#contextMenuTargets

    Parameters
    ----------

    item : Optional[QQuickItem]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    event : Optional[QContextMenuEvent]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    Returns
    -------

    QList[QQuickItem]
      A new cute list around the copy Qt gave back. Python owns it.
    """
    #  QList<QQuickItem *>
    #      QQuickDeliveryAgentPrivate::contextMenuTargets(QQuickItem *item,
    #      const QContextMenuEvent *event) const
    address = self.uglySide.call(
        'ritual_ZNK26QQuickDeliveryAgentPrivate18contextMenuTargetsEP10QQui'
        'ckItemPK17QContextMenuEvent',
        self._addressOf(item), self._addressOf(event),
    )
    from . import QQuickItem
    return QList[QQuickItem]._cuteOwning(address)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @rootItem.SET
  def _setRootItem(self, value: QQuickItem) -> None:
    """
    Writes Qt's data member 'QQuickItem *
    QQuickDeliveryAgentPrivate::rootItem'. Anything but what the member holds
    is refused with 'TypeException'.
    """
    from . import QQuickItem
    if not isinstance(value, (QQuickItem, NoneType)):
      raise TypeException('rootItem', value, QQuickItem, NoneType)
    #  writes the data member QQuickItem *
    #      QQuickDeliveryAgentPrivate::rootItem
    self.uglySide.call(
        'ritual_set_26QQuickDeliveryAgentPrivate8rootItem',
        self._addressOf(value),
    )

  @activeFocusItem.SET
  def _setActiveFocusItem(self, value: QQuickItem) -> None:
    """
    Writes Qt's data member 'QQuickItem *
    QQuickDeliveryAgentPrivate::activeFocusItem'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    from . import QQuickItem
    if not isinstance(value, (QQuickItem, NoneType)):
      raise TypeException('activeFocusItem', value, QQuickItem, NoneType)
    #  writes the data member QQuickItem *
    #      QQuickDeliveryAgentPrivate::activeFocusItem
    self.uglySide.call(
        'ritual_set_26QQuickDeliveryAgentPrivate15activeFocusItem',
        self._addressOf(value),
    )

  @dragGrabber.SET
  def _setDragGrabber(self, value: QQuickDragGrabber) -> None:
    """
    Writes Qt's data member 'QQuickDragGrabber *
    QQuickDeliveryAgentPrivate::dragGrabber'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    from . import QQuickDragGrabber
    if not isinstance(value, (QQuickDragGrabber, NoneType)):
      raise TypeException('dragGrabber', value, QQuickDragGrabber, NoneType)
    #  writes the data member QQuickDragGrabber *
    #      QQuickDeliveryAgentPrivate::dragGrabber
    self.uglySide.call(
        'ritual_set_26QQuickDeliveryAgentPrivate11dragGrabber',
        self._addressOf(value),
    )

  @lastUngrabbed.SET
  def _setLastUngrabbed(self, value: QQuickItem) -> None:
    """
    Writes Qt's data member 'QQuickItem *
    QQuickDeliveryAgentPrivate::lastUngrabbed'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    from . import QQuickItem
    if not isinstance(value, (QQuickItem, NoneType)):
      raise TypeException('lastUngrabbed', value, QQuickItem, NoneType)
    #  writes the data member QQuickItem *
    #      QQuickDeliveryAgentPrivate::lastUngrabbed
    self.uglySide.call(
        'ritual_set_26QQuickDeliveryAgentPrivate13lastUngrabbed',
        self._addressOf(value),
    )

  @hasFiltered.SET
  def _setHasFiltered(self, value: QList[QQuickItem]) -> None:
    """
    Writes Qt's data member 'QList<QQuickItem *>
    QQuickDeliveryAgentPrivate::hasFiltered'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    from . import QQuickItem
    if isinstance(value, (list, tuple)):
      value = QList[QQuickItem](value)
    if not isinstance(value, QList[QQuickItem]):
      raise TypeException('hasFiltered', value, QList[QQuickItem])
    #  writes the data member QList<QQuickItem *>
    #      QQuickDeliveryAgentPrivate::hasFiltered
    self.uglySide.call(
        'ritual_set_26QQuickDeliveryAgentPrivate11hasFiltered',
        self._valueOf(value),
    )

  @skipDelivery.SET
  def _setSkipDelivery(self, value: QList[QQuickItem]) -> None:
    """
    Writes Qt's data member 'QList<QQuickItem *>
    QQuickDeliveryAgentPrivate::skipDelivery'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    from . import QQuickItem
    if isinstance(value, (list, tuple)):
      value = QList[QQuickItem](value)
    if not isinstance(value, QList[QQuickItem]):
      raise TypeException('skipDelivery', value, QList[QQuickItem])
    #  writes the data member QList<QQuickItem *>
    #      QQuickDeliveryAgentPrivate::skipDelivery
    self.uglySide.call(
        'ritual_set_26QQuickDeliveryAgentPrivate12skipDelivery',
        self._valueOf(value),
    )

  @currentHoverId.SET
  def _setCurrentHoverId(self, value: int) -> None:
    """
    Writes Qt's data member 'uint
    QQuickDeliveryAgentPrivate::currentHoverId'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('currentHoverId', value, int)
    #  writes the data member uint QQuickDeliveryAgentPrivate::currentHoverId
    self.uglySide.call(
        'ritual_set_26QQuickDeliveryAgentPrivate14currentHoverId', value,
    )

  @lastWheelEventAccepted.SET
  def _setLastWheelEventAccepted(self, value: int) -> None:
    """
    Writes Qt's data member 'uint
    QQuickDeliveryAgentPrivate::lastWheelEventAccepted'. Anything but what
    the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('lastWheelEventAccepted', value, int)
    #  writes the data member uint
    #      QQuickDeliveryAgentPrivate::lastWheelEventAccepted
    self.uglySide.call(
        'ritual_set_26QQuickDeliveryAgentPrivate22lastWheelEventAccepted',
        value,
    )

  @compressedTouchCount.SET
  def _setCompressedTouchCount(self, value: int) -> None:
    """
    Writes Qt's data member 'uchar
    QQuickDeliveryAgentPrivate::compressedTouchCount'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('compressedTouchCount', value, int)
    #  writes the data member uchar
    #      QQuickDeliveryAgentPrivate::compressedTouchCount
    self.uglySide.call(
        'ritual_set_26QQuickDeliveryAgentPrivate20compressedTouchCount',
        value,
    )

  @allowChildEventFiltering.SET
  def _setAllowChildEventFiltering(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool
    QQuickDeliveryAgentPrivate::allowChildEventFiltering'. Anything but what
    the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('allowChildEventFiltering', value, bool)
    #  writes the data member bool
    #      QQuickDeliveryAgentPrivate::allowChildEventFiltering
    self.uglySide.call(
        'ritual_set_26QQuickDeliveryAgentPrivate24allowChildEventFiltering',
        value,
    )

  @hoveredLeafItemFound.SET
  def _setHoveredLeafItemFound(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool
    QQuickDeliveryAgentPrivate::hoveredLeafItemFound'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('hoveredLeafItemFound', value, bool)
    #  writes the data member bool
    #      QQuickDeliveryAgentPrivate::hoveredLeafItemFound
    self.uglySide.call(
        'ritual_set_26QQuickDeliveryAgentPrivate20hoveredLeafItemFound',
        value,
    )

  @isSubsceneAgent.SET
  def _setIsSubsceneAgent(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool
    QQuickDeliveryAgentPrivate::isSubsceneAgent'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('isSubsceneAgent', value, bool)
    #  writes the data member bool
    #      QQuickDeliveryAgentPrivate::isSubsceneAgent
    self.uglySide.call(
        'ritual_set_26QQuickDeliveryAgentPrivate15isSubsceneAgent', value,
    )

  @frameSynchronousHoverInterval.SET
  def _setFrameSynchronousHoverInterval(self, value: int) -> None:
    """
    Writes Qt's data member 'int
    QQuickDeliveryAgentPrivate::frameSynchronousHoverInterval'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('frameSynchronousHoverInterval', value, int)
    #  writes the data member int
    #      QQuickDeliveryAgentPrivate::frameSynchronousHoverInterval
    self.uglySide.call(
        'ritual_set_26QQuickDeliveryAgentPrivate29frameSynchronousHoverInte'
        'rval',
        value,
    )

  @frameSynchronousHoverTimer.SET
  def _setFrameSynchronousHoverTimer(self, value: QElapsedTimer) -> None:
    """
    Writes Qt's data member 'QElapsedTimer
    QQuickDeliveryAgentPrivate::frameSynchronousHoverTimer'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    from ..QtCore import QElapsedTimer
    if not isinstance(value, QElapsedTimer):
      raise TypeException('frameSynchronousHoverTimer', value, QElapsedTimer)
    #  writes the data member QElapsedTimer
    #      QQuickDeliveryAgentPrivate::frameSynchronousHoverTimer
    self.uglySide.call(
        'ritual_set_26QQuickDeliveryAgentPrivate26frameSynchronousHoverTime'
        'r',
        self._valueOf(value),
    )

  @lastFocusReason.SET
  def _setLastFocusReason(self, value: Qt.FocusReason) -> None:
    """
    Writes Qt's data member 'Qt::FocusReason
    QQuickDeliveryAgentPrivate::lastFocusReason'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, Qt.FocusReason):
      raise TypeException('lastFocusReason', value, Qt.FocusReason)
    #  writes the data member Qt::FocusReason
    #      QQuickDeliveryAgentPrivate::lastFocusReason
    self.uglySide.call(
        'ritual_set_26QQuickDeliveryAgentPrivate15lastFocusReason',
        value.value,
    )

  @pointerEventRecursionGuard.SET
  def _setPointerEventRecursionGuard(self, value: int) -> None:
    """
    Writes Qt's data member 'int
    QQuickDeliveryAgentPrivate::pointerEventRecursionGuard'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('pointerEventRecursionGuard', value, int)
    #  writes the data member int
    #      QQuickDeliveryAgentPrivate::pointerEventRecursionGuard
    self.uglySide.call(
        'ritual_set_26QQuickDeliveryAgentPrivate26pointerEventRecursionGuar'
        'd',
        value,
    )

  @touchMouseId.SET
  def _setTouchMouseId(self, value: int) -> None:
    """
    Writes Qt's data member 'int QQuickDeliveryAgentPrivate::touchMouseId'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('touchMouseId', value, int)
    #  writes the data member int QQuickDeliveryAgentPrivate::touchMouseId
    self.uglySide.call(
        'ritual_set_26QQuickDeliveryAgentPrivate12touchMouseId', value,
    )

  @touchMouseDevice.SET
  def _setTouchMouseDevice(self, value: QPointingDevice) -> None:
    """
    Writes Qt's data member 'const QPointingDevice *
    QQuickDeliveryAgentPrivate::touchMouseDevice'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (QPointingDevice, NoneType)):
      raise TypeException(
          'touchMouseDevice', value, QPointingDevice, NoneType)
    #  writes the data member const QPointingDevice *
    #      QQuickDeliveryAgentPrivate::touchMouseDevice
    self.uglySide.call(
        'ritual_set_26QQuickDeliveryAgentPrivate16touchMouseDevice',
        self._addressOf(value),
    )

  @touchMousePressTimestamp.SET
  def _setTouchMousePressTimestamp(self, value: int) -> None:
    """
    Writes Qt's data member 'ulong
    QQuickDeliveryAgentPrivate::touchMousePressTimestamp'. Anything but what
    the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('touchMousePressTimestamp', value, int)
    #  writes the data member ulong
    #      QQuickDeliveryAgentPrivate::touchMousePressTimestamp
    self.uglySide.call(
        'ritual_set_26QQuickDeliveryAgentPrivate24touchMousePressTimestamp',
        value,
    )

  @touchMousePressPos.SET
  def _setTouchMousePressPos(self, value: QPoint) -> None:
    """
    Writes Qt's data member 'QPoint
    QQuickDeliveryAgentPrivate::touchMousePressPos'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    from ..QtCore import QPoint
    if not isinstance(value, QPoint):
      raise TypeException('touchMousePressPos', value, QPoint)
    #  writes the data member QPoint
    #      QQuickDeliveryAgentPrivate::touchMousePressPos
    self.uglySide.call(
        'ritual_set_26QQuickDeliveryAgentPrivate18touchMousePressPos',
        self._valueOf(value),
    )

  @sceneTransform.SET
  def _setSceneTransform(self, value: QQuickDeliveryAgent.Transform) -> None:
    """
    Writes Qt's data member 'QQuickDeliveryAgent::Transform *
    QQuickDeliveryAgentPrivate::sceneTransform'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    if not isinstance(value, (QQuickDeliveryAgent.Transform, NoneType)):
      raise TypeException(
          'sceneTransform', value, QQuickDeliveryAgent.Transform, NoneType)
    #  writes the data member QQuickDeliveryAgent::Transform *
    #      QQuickDeliveryAgentPrivate::sceneTransform
    self.uglySide.call(
        'ritual_set_26QQuickDeliveryAgentPrivate14sceneTransform',
        self._addressOf(value),
    )

  @lastMousePosition.SET
  def _setLastMousePosition(self, value: QPointF) -> None:
    """
    Writes Qt's data member 'QPointF
    QQuickDeliveryAgentPrivate::lastMousePosition'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    from ..QtCore import QPointF
    if not isinstance(value, QPointF):
      raise TypeException('lastMousePosition', value, QPointF)
    #  writes the data member QPointF
    #      QQuickDeliveryAgentPrivate::lastMousePosition
    self.uglySide.call(
        'ritual_set_26QQuickDeliveryAgentPrivate17lastMousePosition',
        self._valueOf(value, 'QPointF'),
    )

  @overload(QQuickItem, QQuickItem, Qt.FocusReason)
  @overload(QQuickItem, NoneType, Qt.FocusReason)
  @overload(NoneType, QQuickItem, Qt.FocusReason)
  @overload(NoneType, NoneType, Qt.FocusReason)
  @overload(QQuickItem, QQuickItem, Qt.FocusReason, FocusOptions)
  @overload(QQuickItem, NoneType, Qt.FocusReason, FocusOptions)
  @overload(NoneType, QQuickItem, Qt.FocusReason, FocusOptions)
  @overload(NoneType, NoneType, Qt.FocusReason, FocusOptions)
  def setFocusInScope(
      self,
      scope: Optional[QQuickItem],
      item: Optional[QQuickItem],
      reason: Qt.FocusReason,
      options: FocusOptions = FocusOptions(),
  ) -> None:
    """
    Calls Qt's 'void QQuickDeliveryAgentPrivate::setFocusInScope(QQuickItem
    *scope, QQuickItem *item, Qt::FocusReason reason, FocusOptions a3)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickdeliveryagentprivate.html#setFocusInScope

    Parameters
    ----------

    scope : Optional[QQuickItem]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    item : Optional[QQuickItem]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    reason : Qt.FocusReason
      Passed on as its number.

    options : FocusOptions
      Passed on as its number. May be left out, as in Qt: it is then
      FocusOptions().
    """
    #  void QQuickDeliveryAgentPrivate::setFocusInScope(QQuickItem *scope,
    #      QQuickItem *item, Qt::FocusReason reason, FocusOptions a3)
    self.uglySide.call(
        'ritual_ZN26QQuickDeliveryAgentPrivate15setFocusInScopeEP10QQuickIt'
        'emS1_N2Qt11FocusReasonE6QFlagsINS_11FocusOptionEE',
        self._addressOf(scope), self._addressOf(item), reason.value,
        options.value,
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

  @overload(QQuickItem)
  @overload(NoneType)
  def __init__(self, root: Optional[QQuickItem]) -> None:
    """
    Notes what was given, for Qt's
    'QQuickDeliveryAgentPrivate::QQuickDeliveryAgentPrivate(QQuickItem
    *root)', which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickdeliveryagentprivate.html

    Parameters
    ----------

    root : Optional[QQuickItem]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  QQuickDeliveryAgentPrivate::QQuickDeliveryAgentPrivate(QQuickItem
    #      *root)
    self._noteCreation(QQuickDeliveryAgentPrivate, lambda: Rituals.callFrom(
        'QtQuick', 'ritual_ZN26QQuickDeliveryAgentPrivateC1EP10QQuickItem',
        self._addressOf(root),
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

  def q_func(self) -> Optional[QQuickDeliveryAgent]:
    """
    Calls Qt's 'QQuickDeliveryAgent *QQuickDeliveryAgentPrivate::q_func()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickdeliveryagentprivate.html#q_func

    Returns
    -------

    Optional[QQuickDeliveryAgent]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QQuickDeliveryAgent *QQuickDeliveryAgentPrivate::q_func()
    address = self.uglySide.call(
        'ritual_ZN26QQuickDeliveryAgentPrivate6q_funcEv',
    )
    return QQuickDeliveryAgent._cuteAt(address)

  @overload(QKeyEvent)
  @overload(NoneType)
  def deliverKeyEvent(self, e: Optional[QKeyEvent]) -> None:
    """
    Calls Qt's 'void QQuickDeliveryAgentPrivate::deliverKeyEvent(QKeyEvent
    *e)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickdeliveryagentprivate.html#deliverKeyEvent

    Parameters
    ----------

    e : Optional[QKeyEvent]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QQuickDeliveryAgentPrivate::deliverKeyEvent(QKeyEvent *e)
    self.uglySide.call(
        'ritual_ZN26QQuickDeliveryAgentPrivate15deliverKeyEventEP9QKeyEvent',
        self._addressOf(e),
    )

  @overload(QQuickItem, QQuickItem, Qt.FocusReason)
  @overload(QQuickItem, NoneType, Qt.FocusReason)
  @overload(NoneType, QQuickItem, Qt.FocusReason)
  @overload(NoneType, NoneType, Qt.FocusReason)
  @overload(QQuickItem, QQuickItem, Qt.FocusReason, FocusOptions)
  @overload(QQuickItem, NoneType, Qt.FocusReason, FocusOptions)
  @overload(NoneType, QQuickItem, Qt.FocusReason, FocusOptions)
  @overload(NoneType, NoneType, Qt.FocusReason, FocusOptions)
  def clearFocusInScope(
      self,
      scope: Optional[QQuickItem],
      item: Optional[QQuickItem],
      reason: Qt.FocusReason,
      options: FocusOptions = FocusOptions(),
  ) -> None:
    """
    Calls Qt's 'void QQuickDeliveryAgentPrivate::clearFocusInScope(QQuickItem
    *scope, QQuickItem *item, Qt::FocusReason reason, FocusOptions a3)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickdeliveryagentprivate.html#clearFocusInScope

    Parameters
    ----------

    scope : Optional[QQuickItem]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    item : Optional[QQuickItem]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    reason : Qt.FocusReason
      Passed on as its number.

    options : FocusOptions
      Passed on as its number. May be left out, as in Qt: it is then
      FocusOptions().
    """
    #  void QQuickDeliveryAgentPrivate::clearFocusInScope(QQuickItem *scope,
    #      QQuickItem *item, Qt::FocusReason reason, FocusOptions a3)
    self.uglySide.call(
        'ritual_ZN26QQuickDeliveryAgentPrivate17clearFocusInScopeEP10QQuick'
        'ItemS1_N2Qt11FocusReasonE6QFlagsINS_11FocusOptionEE',
        self._addressOf(scope), self._addressOf(item), reason.value,
        options.value,
    )

  def clearFocusObject(self) -> None:
    """
    Calls Qt's 'void QQuickDeliveryAgentPrivate::clearFocusObject()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickdeliveryagentprivate.html#clearFocusObject
    """
    #  void QQuickDeliveryAgentPrivate::clearFocusObject()
    self.uglySide.call(
        'ritual_ZN26QQuickDeliveryAgentPrivate16clearFocusObjectEv',
    )

  def updateFocusItemTransform(self) -> None:
    """
    Calls Qt's 'void QQuickDeliveryAgentPrivate::updateFocusItemTransform()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickdeliveryagentprivate.html
    """
    #  void QQuickDeliveryAgentPrivate::updateFocusItemTransform()
    self.uglySide.call(
        'ritual_ZN26QQuickDeliveryAgentPrivate24updateFocusItemTransformEv',
    )

  def cancelTouchMouseSynthesis(self) -> None:
    """
    Calls Qt's 'void
    QQuickDeliveryAgentPrivate::cancelTouchMouseSynthesis()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickdeliveryagentprivate.html
    """
    #  void QQuickDeliveryAgentPrivate::cancelTouchMouseSynthesis()
    self.uglySide.call(
        'ritual_ZN26QQuickDeliveryAgentPrivate25cancelTouchMouseSynthesisEv',
    )

  @overload(int, QPoint)
  def checkIfDoubleTapped(
      self,
      newPressEventTimestamp: int,
      newPressPos: QPoint,
  ) -> bool:
    """
    Calls Qt's 'bool QQuickDeliveryAgentPrivate::checkIfDoubleTapped(ulong
    newPressEventTimestamp, const QPoint &newPressPos)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickdeliveryagentprivate.html

    Parameters
    ----------

    newPressEventTimestamp : int
      Passed on as it is.

    newPressPos : QPoint
      Passed on as a value: Qt reads the C++ QPoint, which stays Python's
      own.
    """
    #  bool QQuickDeliveryAgentPrivate::checkIfDoubleTapped(ulong
    #      newPressEventTimestamp, const QPoint &newPressPos)
    return self.uglySide.call(
        'ritual_ZN26QQuickDeliveryAgentPrivate19checkIfDoubleTappedEmRK6QPo'
        'int',
        newPressEventTimestamp, self._valueOf(newPressPos),
    )

  @overload(QEventPoint)
  def resetIfDoubleTapPrevented(self, pressedPoint: QEventPoint) -> None:
    """
    Calls Qt's 'void
    QQuickDeliveryAgentPrivate::resetIfDoubleTapPrevented(const QEventPoint
    &pressedPoint)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickdeliveryagentprivate.html

    Parameters
    ----------

    pressedPoint : QEventPoint
      Passed on as a value: Qt reads the C++ QEventPoint, which stays
      Python's own.
    """
    #  void QQuickDeliveryAgentPrivate::resetIfDoubleTapPrevented(const
    #      QEventPoint &pressedPoint)
    self.uglySide.call(
        'ritual_ZN26QQuickDeliveryAgentPrivate25resetIfDoubleTapPreventedER'
        'K11QEventPoint',
        self._valueOf(pressedPoint),
    )

  def mousePointData(
      self,
  ) -> Optional[QPointingDevicePrivate.EventPointData]:
    """
    Calls Qt's 'QPointingDevicePrivate::EventPointData
    *QQuickDeliveryAgentPrivate::mousePointData()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickdeliveryagentprivate.html#mousePointData

    Returns
    -------

    Optional[QPointingDevicePrivate.EventPointData]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QPointingDevicePrivate::EventPointData
    #      *QQuickDeliveryAgentPrivate::mousePointData()
    address = self.uglySide.call(
        'ritual_ZN26QQuickDeliveryAgentPrivate14mousePointDataEv',
    )
    return QPointingDevicePrivate.EventPointData._cuteAt(address)

  @overload(QQuickItem, QTouchEvent)
  @overload(QQuickItem, NoneType)
  @overload(NoneType, QTouchEvent)
  @overload(NoneType, NoneType)
  def deliverTouchAsMouse(
      self,
      item: Optional[QQuickItem],
      pointerEvent: Optional[QTouchEvent],
  ) -> bool:
    """
    Calls Qt's 'bool
    QQuickDeliveryAgentPrivate::deliverTouchAsMouse(QQuickItem *item,
    QTouchEvent *pointerEvent)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickdeliveryagentprivate.html

    Parameters
    ----------

    item : Optional[QQuickItem]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    pointerEvent : Optional[QTouchEvent]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  bool QQuickDeliveryAgentPrivate::deliverTouchAsMouse(QQuickItem *item,
    #      QTouchEvent *pointerEvent)
    return self.uglySide.call(
        'ritual_ZN26QQuickDeliveryAgentPrivate19deliverTouchAsMouseEP10QQui'
        'ckItemP11QTouchEvent',
        self._addressOf(item), self._addressOf(pointerEvent),
    )

  @overload(QQuickItem)
  @overload(NoneType)
  @overload(QQuickItem, bool)
  @overload(NoneType, bool)
  @overload(QQuickItem, bool, bool)
  @overload(NoneType, bool, bool)
  @overload(QQuickItem, bool, bool, bool)
  @overload(NoneType, bool, bool, bool)
  def removeGrabber(
      self,
      grabber: Optional[QQuickItem],
      mouse: bool = True,
      touch: bool = True,
      cancel: bool = False,
  ) -> None:
    """
    Calls Qt's 'void QQuickDeliveryAgentPrivate::removeGrabber(QQuickItem
    *grabber, bool mouse, bool touch, bool cancel)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickdeliveryagentprivate.html#removeGrabber

    Parameters
    ----------

    grabber : Optional[QQuickItem]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    mouse : bool
      Passed on as it is. May be left out, as in Qt: it is then True.

    touch : bool
      Passed on as it is. May be left out, as in Qt: it is then True.

    cancel : bool
      Passed on as it is. May be left out, as in Qt: it is then False.
    """
    #  void QQuickDeliveryAgentPrivate::removeGrabber(QQuickItem *grabber,
    #      bool mouse, bool touch, bool cancel)
    self.uglySide.call(
        'ritual_ZN26QQuickDeliveryAgentPrivate13removeGrabberEP10QQuickItem'
        'bbb',
        self._addressOf(grabber), mouse, touch, cancel,
    )

  @overload(QPointerEvent)
  @overload(NoneType)
  def clearGrabbers(self, pointerEvent: Optional[QPointerEvent]) -> None:
    """
    Calls Qt's 'void QQuickDeliveryAgentPrivate::clearGrabbers(QPointerEvent
    *pointerEvent)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickdeliveryagentprivate.html#clearGrabbers

    Parameters
    ----------

    pointerEvent : Optional[QPointerEvent]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QQuickDeliveryAgentPrivate::clearGrabbers(QPointerEvent
    #      *pointerEvent)
    self.uglySide.call(
        'ritual_ZN26QQuickDeliveryAgentPrivate13clearGrabbersEP13QPointerEv'
        'ent',
        self._addressOf(pointerEvent),
    )

  @overload(
      QObject, QPointingDevice.GrabTransition, QPointerEvent, QEventPoint,
  )
  @overload(QObject, QPointingDevice.GrabTransition, NoneType, QEventPoint)
  @overload(
      NoneType, QPointingDevice.GrabTransition, QPointerEvent, QEventPoint,
  )
  @overload(NoneType, QPointingDevice.GrabTransition, NoneType, QEventPoint)
  def onGrabChanged(
      self,
      grabber: Optional[QObject],
      transition: QPointingDevice.GrabTransition,
      event: Optional[QPointerEvent],
      point: QEventPoint,
  ) -> None:
    """
    Calls Qt's 'void QQuickDeliveryAgentPrivate::onGrabChanged(QObject
    *grabber, QPointingDevice::GrabTransition transition, const QPointerEvent
    *event, const QEventPoint &point)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickdeliveryagentprivate.html#onGrabChanged

    Parameters
    ----------

    grabber : Optional[QObject]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    transition : QPointingDevice.GrabTransition
      Passed on as its number.

    event : Optional[QPointerEvent]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    point : QEventPoint
      Passed on as a value: Qt reads the C++ QEventPoint, which stays
      Python's own.
    """
    #  void QQuickDeliveryAgentPrivate::onGrabChanged(QObject *grabber,
    #      QPointingDevice::GrabTransition transition, const QPointerEvent
    #      *event, const QEventPoint &point)
    self.uglySide.call(
        'ritual_ZN26QQuickDeliveryAgentPrivate13onGrabChangedEP7QObjectN15Q'
        'PointingDevice14GrabTransitionEPK13QPointerEventRK11QEventPoint',
        self._addressOf(grabber, 'QObject'), transition.value,
        self._addressOf(event), self._valueOf(point),
    )

  @overload(QEvent, QQuickItem, QQuickItem)
  @overload(QEvent, QQuickItem, NoneType)
  @overload(QEvent, NoneType, QQuickItem)
  @overload(QEvent, NoneType, NoneType)
  @overload(NoneType, QQuickItem, QQuickItem)
  @overload(NoneType, QQuickItem, NoneType)
  @overload(NoneType, NoneType, QQuickItem)
  @overload(NoneType, NoneType, NoneType)
  def sendFilteredMouseEvent(
      self,
      event: Optional[QEvent],
      receiver: Optional[QQuickItem],
      filteringParent: Optional[QQuickItem],
  ) -> bool:
    """
    Calls Qt's 'bool
    QQuickDeliveryAgentPrivate::sendFilteredMouseEvent(QEvent *event,
    QQuickItem *receiver, QQuickItem *filteringParent)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickdeliveryagentprivate.html

    Parameters
    ----------

    event : Optional[QEvent]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    receiver : Optional[QQuickItem]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    filteringParent : Optional[QQuickItem]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  bool QQuickDeliveryAgentPrivate::sendFilteredMouseEvent(QEvent *event,
    #      QQuickItem *receiver, QQuickItem *filteringParent)
    return self.uglySide.call(
        'ritual_ZN26QQuickDeliveryAgentPrivate22sendFilteredMouseEventEP6QE'
        'ventP10QQuickItemS3_',
        self._addressOf(event), self._addressOf(receiver),
        self._addressOf(filteringParent),
    )

  @overload(QPointerEvent, QQuickItem)
  @overload(QPointerEvent, NoneType)
  @overload(NoneType, QQuickItem)
  @overload(NoneType, NoneType)
  @overload(QPointerEvent, QQuickItem, QQuickItem)
  @overload(QPointerEvent, QQuickItem, NoneType)
  @overload(QPointerEvent, NoneType, QQuickItem)
  @overload(QPointerEvent, NoneType, NoneType)
  @overload(NoneType, QQuickItem, QQuickItem)
  @overload(NoneType, QQuickItem, NoneType)
  @overload(NoneType, NoneType, QQuickItem)
  @overload(NoneType, NoneType, NoneType)
  def sendFilteredPointerEvent(
      self,
      event: Optional[QPointerEvent],
      receiver: Optional[QQuickItem],
      filteringParent: Optional[QQuickItem] = None,
  ) -> bool:
    """
    Calls Qt's 'bool
    QQuickDeliveryAgentPrivate::sendFilteredPointerEvent(QPointerEvent
    *event, QQuickItem *receiver, QQuickItem *filteringParent)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickdeliveryagentprivate.html

    Parameters
    ----------

    event : Optional[QPointerEvent]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    receiver : Optional[QQuickItem]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    filteringParent : Optional[QQuickItem]
      Passed on as the address of its C++ object. None is passed on as no
      object. May be left out, as in Qt: it is then None.
    """
    #  bool
    #      QQuickDeliveryAgentPrivate::sendFilteredPointerEvent(QPointerEvent
    #      *event, QQuickItem *receiver, QQuickItem *filteringParent)
    return self.uglySide.call(
        'ritual_ZN26QQuickDeliveryAgentPrivate24sendFilteredPointerEventEP1'
        '3QPointerEventP10QQuickItemS3_',
        self._addressOf(event), self._addressOf(receiver),
        self._addressOf(filteringParent),
    )

  @overload(QPointerEvent, QQuickItem, QQuickItem)
  @overload(QPointerEvent, QQuickItem, NoneType)
  @overload(QPointerEvent, NoneType, QQuickItem)
  @overload(QPointerEvent, NoneType, NoneType)
  @overload(NoneType, QQuickItem, QQuickItem)
  @overload(NoneType, QQuickItem, NoneType)
  @overload(NoneType, NoneType, QQuickItem)
  @overload(NoneType, NoneType, NoneType)
  def sendFilteredPointerEventImpl(
      self,
      event: Optional[QPointerEvent],
      receiver: Optional[QQuickItem],
      filteringParent: Optional[QQuickItem],
  ) -> bool:
    """
    Calls Qt's 'bool
    QQuickDeliveryAgentPrivate::sendFilteredPointerEventImpl(QPointerEvent
    *event, QQuickItem *receiver, QQuickItem *filteringParent)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickdeliveryagentprivate.html

    Parameters
    ----------

    event : Optional[QPointerEvent]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    receiver : Optional[QQuickItem]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    filteringParent : Optional[QQuickItem]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  bool QQuickDeliveryAgentPrivate::sendFilteredPointerEventImpl(
    #      QPointerEvent *event, QQuickItem *receiver, QQuickItem
    #      *filteringParent)
    return self.uglySide.call(
        'ritual_ZN26QQuickDeliveryAgentPrivate28sendFilteredPointerEventImp'
        'lEP13QPointerEventP10QQuickItemS3_',
        self._addressOf(event), self._addressOf(receiver),
        self._addressOf(filteringParent),
    )

  @overload(QPointerEvent)
  @overload(NoneType)
  def deliverSinglePointEventUntilAccepted(
      self,
      event: Optional[QPointerEvent],
  ) -> bool:
    """
    Calls Qt's 'bool
    QQuickDeliveryAgentPrivate::deliverSinglePointEventUntilAccepted(
    QPointerEvent *a0)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickdeliveryagentprivate.html

    Parameters
    ----------

    event : Optional[QPointerEvent]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  bool QQuickDeliveryAgentPrivate::deliverSinglePointEventUntilAccepted(
    #      QPointerEvent *a0)
    return self.uglySide.call(
        'ritual_ZN26QQuickDeliveryAgentPrivate36deliverSinglePointEventUnti'
        'lAcceptedEP13QPointerEvent',
        self._addressOf(event),
    )

  @overload(QTouchEvent)
  @overload(NoneType)
  def handleTouchEvent(self, event: Optional[QTouchEvent]) -> None:
    """
    Calls Qt's 'void QQuickDeliveryAgentPrivate::handleTouchEvent(QTouchEvent
    *a0)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickdeliveryagentprivate.html#handleTouchEvent

    Parameters
    ----------

    event : Optional[QTouchEvent]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QQuickDeliveryAgentPrivate::handleTouchEvent(QTouchEvent *a0)
    self.uglySide.call(
        'ritual_ZN26QQuickDeliveryAgentPrivate16handleTouchEventEP11QTouchE'
        'vent',
        self._addressOf(event),
    )

  @overload(QMouseEvent)
  @overload(NoneType)
  def handleMouseEvent(self, event: Optional[QMouseEvent]) -> None:
    """
    Calls Qt's 'void QQuickDeliveryAgentPrivate::handleMouseEvent(QMouseEvent
    *a0)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickdeliveryagentprivate.html#handleMouseEvent

    Parameters
    ----------

    event : Optional[QMouseEvent]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QQuickDeliveryAgentPrivate::handleMouseEvent(QMouseEvent *a0)
    self.uglySide.call(
        'ritual_ZN26QQuickDeliveryAgentPrivate16handleMouseEventEP11QMouseE'
        'vent',
        self._addressOf(event),
    )

  @overload(QTouchEvent)
  @overload(NoneType)
  def compressTouchEvent(self, event: Optional[QTouchEvent]) -> bool:
    """
    Calls Qt's 'bool
    QQuickDeliveryAgentPrivate::compressTouchEvent(QTouchEvent *a0)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickdeliveryagentprivate.html#compressTouchEvent

    Parameters
    ----------

    event : Optional[QTouchEvent]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  bool QQuickDeliveryAgentPrivate::compressTouchEvent(QTouchEvent *a0)
    return self.uglySide.call(
        'ritual_ZN26QQuickDeliveryAgentPrivate18compressTouchEventEP11QTouc'
        'hEvent',
        self._addressOf(event),
    )

  @overload(QQuickWindow)
  @overload(NoneType)
  def flushFrameSynchronousEvents(self, win: Optional[QQuickWindow]) -> None:
    """
    Calls Qt's 'void
    QQuickDeliveryAgentPrivate::flushFrameSynchronousEvents(QQuickWindow
    *win)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickdeliveryagentprivate.html

    Parameters
    ----------

    win : Optional[QQuickWindow]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QQuickDeliveryAgentPrivate::flushFrameSynchronousEvents(
    #      QQuickWindow *win)
    self.uglySide.call(
        'ritual_ZN26QQuickDeliveryAgentPrivate27flushFrameSynchronousEvents'
        'EP12QQuickWindow',
        self._addressOf(win),
    )

  def deliverDelayedTouchEvent(self) -> None:
    """
    Calls Qt's 'void QQuickDeliveryAgentPrivate::deliverDelayedTouchEvent()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickdeliveryagentprivate.html
    """
    #  void QQuickDeliveryAgentPrivate::deliverDelayedTouchEvent()
    self.uglySide.call(
        'ritual_ZN26QQuickDeliveryAgentPrivate24deliverDelayedTouchEventEv',
    )

  @overload(QQuickWindow)
  @overload(NoneType)
  def handleWindowDeactivate(self, win: Optional[QQuickWindow]) -> None:
    """
    Calls Qt's 'void
    QQuickDeliveryAgentPrivate::handleWindowDeactivate(QQuickWindow *win)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickdeliveryagentprivate.html

    Parameters
    ----------

    win : Optional[QQuickWindow]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QQuickDeliveryAgentPrivate::handleWindowDeactivate(QQuickWindow
    #      *win)
    self.uglySide.call(
        'ritual_ZN26QQuickDeliveryAgentPrivate22handleWindowDeactivateEP12Q'
        'QuickWindow',
        self._addressOf(win),
    )

  @overload(QQuickWindow)
  @overload(NoneType)
  def handleWindowHidden(self, win: Optional[QQuickWindow]) -> None:
    """
    Calls Qt's 'void
    QQuickDeliveryAgentPrivate::handleWindowHidden(QQuickWindow *win)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickdeliveryagentprivate.html#handleWindowHidden

    Parameters
    ----------

    win : Optional[QQuickWindow]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QQuickDeliveryAgentPrivate::handleWindowHidden(QQuickWindow *win)
    self.uglySide.call(
        'ritual_ZN26QQuickDeliveryAgentPrivate18handleWindowHiddenEP12QQuic'
        'kWindow',
        self._addressOf(win),
    )

  @overload(QPointerEvent)
  @overload(NoneType)
  def allUpdatedPointsAccepted(self, ev: Optional[QPointerEvent]) -> bool:
    """
    Calls Qt's 'bool
    QQuickDeliveryAgentPrivate::allUpdatedPointsAccepted(const QPointerEvent
    *ev)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickdeliveryagentprivate.html

    Parameters
    ----------

    ev : Optional[QPointerEvent]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  bool QQuickDeliveryAgentPrivate::allUpdatedPointsAccepted(const
    #      QPointerEvent *ev)
    return self.uglySide.call(
        'ritual_ZN26QQuickDeliveryAgentPrivate24allUpdatedPointsAcceptedEPK'
        '13QPointerEvent',
        self._addressOf(ev),
    )

  @overload(QPointerEvent)
  @overload(NoneType)
  def exclusiveGrabbers(self, ev: Optional[QPointerEvent]) -> QList[QObject]:
    """
    Calls Qt's 'QList<QObject *>
    QQuickDeliveryAgentPrivate::exclusiveGrabbers(QPointerEvent *ev)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickdeliveryagentprivate.html#exclusiveGrabbers

    Parameters
    ----------

    ev : Optional[QPointerEvent]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    Returns
    -------

    QList[QObject]
      A new cute list around the copy Qt gave back. Python owns it.
    """
    #  QList<QObject *>
    #      QQuickDeliveryAgentPrivate::exclusiveGrabbers(QPointerEvent *ev)
    address = self.uglySide.call(
        'ritual_ZN26QQuickDeliveryAgentPrivate17exclusiveGrabbersEP13QPoint'
        'erEvent',
        self._addressOf(ev),
    )
    from ..QtCore import QObject
    return QList[QObject]._cuteOwning(address)

  @overload(QEvent.Type, QEventPoint, QTouchEvent, QMutableSinglePointEvent)
  @overload(QEvent.Type, QEventPoint, QTouchEvent, NoneType)
  @overload(QEvent.Type, QEventPoint, NoneType, QMutableSinglePointEvent)
  @overload(QEvent.Type, QEventPoint, NoneType, NoneType)
  def touchToMouseEvent(
      self,
      type: QEvent.Type,
      p: QEventPoint,
      touchEvent: Optional[QTouchEvent],
      mouseEvent: Optional[QMutableSinglePointEvent],
  ) -> None:
    """
    Calls Qt's 'void
    QQuickDeliveryAgentPrivate::touchToMouseEvent(QEvent::Type type, const
    QEventPoint &p, const QTouchEvent *touchEvent, QMutableSinglePointEvent
    *mouseEvent)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickdeliveryagentprivate.html#touchToMouseEvent

    Parameters
    ----------

    type : QEvent.Type
      Passed on as its number.

    p : QEventPoint
      Passed on as a value: Qt reads the C++ QEventPoint, which stays
      Python's own.

    touchEvent : Optional[QTouchEvent]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    mouseEvent : Optional[QMutableSinglePointEvent]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QQuickDeliveryAgentPrivate::touchToMouseEvent(QEvent::Type type,
    #      const QEventPoint &p, const QTouchEvent *touchEvent,
    #      QMutableSinglePointEvent *mouseEvent)
    self.uglySide.call(
        'ritual_ZN26QQuickDeliveryAgentPrivate17touchToMouseEventEN6QEvent4'
        'TypeERK11QEventPointPK11QTouchEventP24QMutableSinglePointEvent',
        type.value, self._valueOf(p), self._addressOf(touchEvent),
        self._addressOf(mouseEvent),
    )

  @overload(QPointingDevice)
  @overload(NoneType)
  def ensureDeviceConnected(self, dev: Optional[QPointingDevice]) -> None:
    """
    Calls Qt's 'void QQuickDeliveryAgentPrivate::ensureDeviceConnected(const
    QPointingDevice *dev)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickdeliveryagentprivate.html

    Parameters
    ----------

    dev : Optional[QPointingDevice]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QQuickDeliveryAgentPrivate::ensureDeviceConnected(const
    #      QPointingDevice *dev)
    self.uglySide.call(
        'ritual_ZN26QQuickDeliveryAgentPrivate21ensureDeviceConnectedEPK15Q'
        'PointingDevice',
        self._addressOf(dev),
    )

  @overload(QPointerEvent)
  @overload(NoneType)
  def deliverPointerEvent(self, event: Optional[QPointerEvent]) -> None:
    """
    Calls Qt's 'void
    QQuickDeliveryAgentPrivate::deliverPointerEvent(QPointerEvent *a0)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickdeliveryagentprivate.html

    Parameters
    ----------

    event : Optional[QPointerEvent]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QQuickDeliveryAgentPrivate::deliverPointerEvent(QPointerEvent
    #      *a0)
    self.uglySide.call(
        'ritual_ZN26QQuickDeliveryAgentPrivate19deliverPointerEventEP13QPoi'
        'nterEvent',
        self._addressOf(event),
    )

  @overload(QTouchEvent)
  @overload(NoneType)
  def deliverTouchCancelEvent(self, event: Optional[QTouchEvent]) -> bool:
    """
    Calls Qt's 'bool
    QQuickDeliveryAgentPrivate::deliverTouchCancelEvent(QTouchEvent *a0)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickdeliveryagentprivate.html

    Parameters
    ----------

    event : Optional[QTouchEvent]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  bool QQuickDeliveryAgentPrivate::deliverTouchCancelEvent(QTouchEvent
    #      *a0)
    return self.uglySide.call(
        'ritual_ZN26QQuickDeliveryAgentPrivate23deliverTouchCancelEventEP11'
        'QTouchEvent',
        self._addressOf(event),
    )

  @overload(QPointerEvent)
  @overload(NoneType)
  @overload(QPointerEvent, bool)
  @overload(NoneType, bool)
  def deliverPressOrReleaseEvent(
      self,
      event: Optional[QPointerEvent],
      handlersOnly: bool = False,
  ) -> bool:
    """
    Calls Qt's 'bool
    QQuickDeliveryAgentPrivate::deliverPressOrReleaseEvent(QPointerEvent *a0,
    bool handlersOnly)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickdeliveryagentprivate.html

    Parameters
    ----------

    event : Optional[QPointerEvent]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    handlersOnly : bool
      Passed on as it is. May be left out, as in Qt: it is then False.
    """
    #  bool QQuickDeliveryAgentPrivate::deliverPressOrReleaseEvent(
    #      QPointerEvent *a0, bool handlersOnly)
    return self.uglySide.call(
        'ritual_ZN26QQuickDeliveryAgentPrivate26deliverPressOrReleaseEventE'
        'P13QPointerEventb',
        self._addressOf(event), handlersOnly,
    )

  @overload(QPointerEvent)
  @overload(NoneType)
  def deliverUpdatedPoints(self, event: Optional[QPointerEvent]) -> None:
    """
    Calls Qt's 'void
    QQuickDeliveryAgentPrivate::deliverUpdatedPoints(QPointerEvent *event)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickdeliveryagentprivate.html

    Parameters
    ----------

    event : Optional[QPointerEvent]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QQuickDeliveryAgentPrivate::deliverUpdatedPoints(QPointerEvent
    #      *event)
    self.uglySide.call(
        'ritual_ZN26QQuickDeliveryAgentPrivate20deliverUpdatedPointsEP13QPo'
        'interEvent',
        self._addressOf(event),
    )

  @overload(QQuickItem, bool, QPointerEvent)
  @overload(QQuickItem, bool, NoneType)
  @overload(NoneType, bool, QPointerEvent)
  @overload(NoneType, bool, NoneType)
  @overload(QQuickItem, bool, QPointerEvent, bool)
  @overload(QQuickItem, bool, NoneType, bool)
  @overload(NoneType, bool, QPointerEvent, bool)
  @overload(NoneType, bool, NoneType, bool)
  def deliverMatchingPointsToItem(
      self,
      item: Optional[QQuickItem],
      isGrabber: bool,
      pointerEvent: Optional[QPointerEvent],
      handlersOnly: bool = False,
  ) -> None:
    """
    Calls Qt's 'void
    QQuickDeliveryAgentPrivate::deliverMatchingPointsToItem(QQuickItem *item,
    bool isGrabber, QPointerEvent *pointerEvent, bool handlersOnly)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickdeliveryagentprivate.html

    Parameters
    ----------

    item : Optional[QQuickItem]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    isGrabber : bool
      Passed on as it is.

    pointerEvent : Optional[QPointerEvent]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    handlersOnly : bool
      Passed on as it is. May be left out, as in Qt: it is then False.
    """
    #  void
    #      QQuickDeliveryAgentPrivate::deliverMatchingPointsToItem(QQuickItem
    #      *item, bool isGrabber, QPointerEvent *pointerEvent, bool
    #      handlersOnly)
    self.uglySide.call(
        'ritual_ZN26QQuickDeliveryAgentPrivate27deliverMatchingPointsToItem'
        'EP10QQuickItembP13QPointerEventb',
        self._addressOf(item), isGrabber, self._addressOf(pointerEvent),
        handlersOnly,
    )

  @overload(QPointF, QPointF, Qt.KeyboardModifiers, int)
  def deliverHoverEvent(
      self,
      scenePos: QPointF,
      lastScenePos: QPointF,
      modifiers: Qt.KeyboardModifiers,
      timestamp: int,
  ) -> bool:
    """
    Calls Qt's 'bool QQuickDeliveryAgentPrivate::deliverHoverEvent(const
    QPointF &scenePos, const QPointF &lastScenePos, Qt::KeyboardModifiers
    modifiers, ulong timestamp)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickdeliveryagentprivate.html#deliverHoverEvent

    Parameters
    ----------

    scenePos : QPointF
      Passed on as a value: Qt reads the C++ QPointF, which stays Python's
      own.

    lastScenePos : QPointF
      Passed on as a value: Qt reads the C++ QPointF, which stays Python's
      own.

    modifiers : Qt.KeyboardModifiers
      Passed on as its number.

    timestamp : int
      Passed on as it is.
    """
    #  bool QQuickDeliveryAgentPrivate::deliverHoverEvent(const QPointF
    #      &scenePos, const QPointF &lastScenePos, Qt::KeyboardModifiers
    #      modifiers, ulong timestamp)
    return self.uglySide.call(
        'ritual_ZN26QQuickDeliveryAgentPrivate17deliverHoverEventERK7QPoint'
        'FS2_6QFlagsIN2Qt16KeyboardModifierEEm',
        self._valueOf(scenePos, 'QPointF'), self._valueOf(lastScenePos,
        'QPointF'), modifiers.value, timestamp,
    )

  @overload(
      QQuickItem, QPointF, QPointF, QPointF, QPointF, Qt.KeyboardModifiers,
      int,
  )
  @overload(
      NoneType, QPointF, QPointF, QPointF, QPointF, Qt.KeyboardModifiers,
      int,
  )
  def deliverHoverEventRecursive(
      self,
      item: Optional[QQuickItem],
      localPos: QPointF,
      scenePos: QPointF,
      lastScenePos: QPointF,
      globalPos: QPointF,
      modifiers: Qt.KeyboardModifiers,
      timestamp: int,
  ) -> bool:
    """
    Calls Qt's 'bool
    QQuickDeliveryAgentPrivate::deliverHoverEventRecursive(QQuickItem *a0,
    const QPointF &localPos, const QPointF &scenePos, const QPointF
    &lastScenePos, const QPointF &globalPos, Qt::KeyboardModifiers modifiers,
    ulong timestamp)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickdeliveryagentprivate.html

    Parameters
    ----------

    item : Optional[QQuickItem]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    localPos : QPointF
      Passed on as a value: Qt reads the C++ QPointF, which stays Python's
      own.

    scenePos : QPointF
      Passed on as a value: Qt reads the C++ QPointF, which stays Python's
      own.

    lastScenePos : QPointF
      Passed on as a value: Qt reads the C++ QPointF, which stays Python's
      own.

    globalPos : QPointF
      Passed on as a value: Qt reads the C++ QPointF, which stays Python's
      own.

    modifiers : Qt.KeyboardModifiers
      Passed on as its number.

    timestamp : int
      Passed on as it is.
    """
    #  bool QQuickDeliveryAgentPrivate::deliverHoverEventRecursive(QQuickItem
    #      *a0, const QPointF &localPos, const QPointF &scenePos, const
    #      QPointF &lastScenePos, const QPointF &globalPos,
    #      Qt::KeyboardModifiers modifiers, ulong timestamp)
    return self.uglySide.call(
        'ritual_ZN26QQuickDeliveryAgentPrivate26deliverHoverEventRecursiveE'
        'P10QQuickItemRK7QPointFS4_S4_S4_6QFlagsIN2Qt16KeyboardModifierEEm',
        self._addressOf(item), self._valueOf(localPos, 'QPointF'),
        self._valueOf(scenePos, 'QPointF'), self._valueOf(lastScenePos,
        'QPointF'), self._valueOf(globalPos, 'QPointF'), modifiers.value,
        timestamp,
    )

  @overload(
      QQuickItem, QPointF, QPointF, QPointF, QPointF, Qt.KeyboardModifiers,
      int, HoverChange,
  )
  @overload(
      NoneType, QPointF, QPointF, QPointF, QPointF, Qt.KeyboardModifiers,
      int, HoverChange,
  )
  def deliverHoverEventToItem(
      self,
      item: Optional[QQuickItem],
      localPos: QPointF,
      scenePos: QPointF,
      lastScenePos: QPointF,
      globalPos: QPointF,
      modifiers: Qt.KeyboardModifiers,
      timestamp: int,
      hoverChange: HoverChange,
  ) -> bool:
    """
    Calls Qt's 'bool
    QQuickDeliveryAgentPrivate::deliverHoverEventToItem(QQuickItem *item,
    const QPointF &localPos, const QPointF &scenePos, const QPointF
    &lastScenePos, const QPointF &globalPos, Qt::KeyboardModifiers modifiers,
    ulong timestamp, HoverChange hoverChange)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickdeliveryagentprivate.html

    Parameters
    ----------

    item : Optional[QQuickItem]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    localPos : QPointF
      Passed on as a value: Qt reads the C++ QPointF, which stays Python's
      own.

    scenePos : QPointF
      Passed on as a value: Qt reads the C++ QPointF, which stays Python's
      own.

    lastScenePos : QPointF
      Passed on as a value: Qt reads the C++ QPointF, which stays Python's
      own.

    globalPos : QPointF
      Passed on as a value: Qt reads the C++ QPointF, which stays Python's
      own.

    modifiers : Qt.KeyboardModifiers
      Passed on as its number.

    timestamp : int
      Passed on as it is.

    hoverChange : HoverChange
      Passed on as its number.
    """
    #  bool QQuickDeliveryAgentPrivate::deliverHoverEventToItem(QQuickItem
    #      *item, const QPointF &localPos, const QPointF &scenePos, const
    #      QPointF &lastScenePos, const QPointF &globalPos,
    #      Qt::KeyboardModifiers modifiers, ulong timestamp, HoverChange
    #      hoverChange)
    return self.uglySide.call(
        'ritual_ZN26QQuickDeliveryAgentPrivate23deliverHoverEventToItemEP10'
        'QQuickItemRK7QPointFS4_S4_S4_6QFlagsIN2Qt16KeyboardModifierEEmNS_1'
        '1HoverChangeE',
        self._addressOf(item), self._valueOf(localPos, 'QPointF'),
        self._valueOf(scenePos, 'QPointF'), self._valueOf(lastScenePos,
        'QPointF'), self._valueOf(globalPos, 'QPointF'), modifiers.value,
        timestamp, hoverChange.value,
    )

  @overload(
      QEvent.Type, QQuickItem, QPointF, QPointF, QPointF, QPointF,
      Qt.KeyboardModifiers, int,
  )
  @overload(
      QEvent.Type, NoneType, QPointF, QPointF, QPointF, QPointF,
      Qt.KeyboardModifiers, int,
  )
  def sendHoverEvent(
      self,
      type: QEvent.Type,
      item: Optional[QQuickItem],
      localPos: QPointF,
      scenePos: QPointF,
      lastScenePos: QPointF,
      globalPos: QPointF,
      modifiers: Qt.KeyboardModifiers,
      timestamp: int,
  ) -> bool:
    """
    Calls Qt's 'bool QQuickDeliveryAgentPrivate::sendHoverEvent(QEvent::Type
    a0, QQuickItem *a1, const QPointF &localPos, const QPointF &scenePos,
    const QPointF &lastScenePos, const QPointF &globalPos,
    Qt::KeyboardModifiers modifiers, ulong timestamp)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickdeliveryagentprivate.html#sendHoverEvent

    Parameters
    ----------

    type : QEvent.Type
      Passed on as its number.

    item : Optional[QQuickItem]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    localPos : QPointF
      Passed on as a value: Qt reads the C++ QPointF, which stays Python's
      own.

    scenePos : QPointF
      Passed on as a value: Qt reads the C++ QPointF, which stays Python's
      own.

    lastScenePos : QPointF
      Passed on as a value: Qt reads the C++ QPointF, which stays Python's
      own.

    globalPos : QPointF
      Passed on as a value: Qt reads the C++ QPointF, which stays Python's
      own.

    modifiers : Qt.KeyboardModifiers
      Passed on as its number.

    timestamp : int
      Passed on as it is.
    """
    #  bool QQuickDeliveryAgentPrivate::sendHoverEvent(QEvent::Type a0,
    #      QQuickItem *a1, const QPointF &localPos, const QPointF &scenePos,
    #      const QPointF &lastScenePos, const QPointF &globalPos,
    #      Qt::KeyboardModifiers modifiers, ulong timestamp)
    return self.uglySide.call(
        'ritual_ZN26QQuickDeliveryAgentPrivate14sendHoverEventEN6QEvent4Typ'
        'eEP10QQuickItemRK7QPointFS6_S6_S6_6QFlagsIN2Qt16KeyboardModifierEE'
        'm',
        type.value, self._addressOf(item), self._valueOf(localPos,
        'QPointF'), self._valueOf(scenePos, 'QPointF'),
        self._valueOf(lastScenePos, 'QPointF'), self._valueOf(globalPos,
        'QPointF'), modifiers.value, timestamp,
    )

  @overload()
  @overload(int)
  def clearHover(self, timestamp: int = 0) -> bool:
    """
    Calls Qt's 'bool QQuickDeliveryAgentPrivate::clearHover(ulong
    timestamp)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickdeliveryagentprivate.html#clearHover

    Parameters
    ----------

    timestamp : int
      Passed on as it is. May be left out, as in Qt: it is then 0.
    """
    #  bool QQuickDeliveryAgentPrivate::clearHover(ulong timestamp)
    return self.uglySide.call(
        'ritual_ZN26QQuickDeliveryAgentPrivate10clearHoverEm', timestamp,
    )

  @overload(QQuickDragGrabber, QEvent)
  @overload(QQuickDragGrabber, NoneType)
  @overload(NoneType, QEvent)
  @overload(NoneType, NoneType)
  def deliverDragEvent(
      self,
      grabber: Optional[QQuickDragGrabber],
      event: Optional[QEvent],
  ) -> None:
    """
    Calls Qt's 'void
    QQuickDeliveryAgentPrivate::deliverDragEvent(QQuickDragGrabber *a0,
    QEvent *a1)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickdeliveryagentprivate.html#deliverDragEvent

    Parameters
    ----------

    grabber : Optional[QQuickDragGrabber]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    event : Optional[QEvent]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QQuickDeliveryAgentPrivate::deliverDragEvent(QQuickDragGrabber
    #      *a0, QEvent *a1)
    self.uglySide.call(
        'ritual_ZN26QQuickDeliveryAgentPrivate16deliverDragEventEP17QQuickD'
        'ragGrabberP6QEvent',
        self._addressOf(grabber), self._addressOf(event),
    )

  @overload(QQuickDragGrabber, QQuickItem, QDragMoveEvent)
  @overload(QQuickDragGrabber, QQuickItem, NoneType)
  @overload(QQuickDragGrabber, NoneType, QDragMoveEvent)
  @overload(QQuickDragGrabber, NoneType, NoneType)
  @overload(NoneType, QQuickItem, QDragMoveEvent)
  @overload(NoneType, QQuickItem, NoneType)
  @overload(NoneType, NoneType, QDragMoveEvent)
  @overload(NoneType, NoneType, NoneType)
  @overload(QQuickDragGrabber, QQuickItem, QDragMoveEvent, object)
  @overload(QQuickDragGrabber, QQuickItem, NoneType, object)
  @overload(QQuickDragGrabber, NoneType, QDragMoveEvent, object)
  @overload(QQuickDragGrabber, NoneType, NoneType, object)
  @overload(NoneType, QQuickItem, QDragMoveEvent, object)
  @overload(NoneType, QQuickItem, NoneType, object)
  @overload(NoneType, NoneType, QDragMoveEvent, object)
  @overload(NoneType, NoneType, NoneType, object)
  @overload(QQuickDragGrabber, QQuickItem, QDragMoveEvent, object, QObject)
  @overload(QQuickDragGrabber, QQuickItem, QDragMoveEvent, object, NoneType)
  @overload(QQuickDragGrabber, QQuickItem, NoneType, object, QObject)
  @overload(QQuickDragGrabber, QQuickItem, NoneType, object, NoneType)
  @overload(QQuickDragGrabber, NoneType, QDragMoveEvent, object, QObject)
  @overload(QQuickDragGrabber, NoneType, QDragMoveEvent, object, NoneType)
  @overload(QQuickDragGrabber, NoneType, NoneType, object, QObject)
  @overload(QQuickDragGrabber, NoneType, NoneType, object, NoneType)
  @overload(NoneType, QQuickItem, QDragMoveEvent, object, QObject)
  @overload(NoneType, QQuickItem, QDragMoveEvent, object, NoneType)
  @overload(NoneType, QQuickItem, NoneType, object, QObject)
  @overload(NoneType, QQuickItem, NoneType, object, NoneType)
  @overload(NoneType, NoneType, QDragMoveEvent, object, QObject)
  @overload(NoneType, NoneType, QDragMoveEvent, object, NoneType)
  @overload(NoneType, NoneType, NoneType, object, QObject)
  @overload(NoneType, NoneType, NoneType, object, NoneType)
  def deliverDragEvent(
      self,
      grabber: Optional[QQuickDragGrabber],
      item: Optional[QQuickItem],
      event: Optional[QDragMoveEvent],
      currentGrabItems: object = None,
      formerTarget: Optional[QObject] = None,
  ) -> bool:
    """
    Calls Qt's 'bool
    QQuickDeliveryAgentPrivate::deliverDragEvent(QQuickDragGrabber *a0,
    QQuickItem *a1, QDragMoveEvent *a2, QVarLengthArray<QQuickItem *, 64>
    *currentGrabItems, QObject *formerTarget)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickdeliveryagentprivate.html#deliverDragEvent

    Parameters
    ----------

    grabber : Optional[QQuickDragGrabber]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    item : Optional[QQuickItem]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    event : Optional[QDragMoveEvent]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    currentGrabItems : object
      Memory Qt writes: a writable object with the buffer protocol, as a
      bytearray, a writable memoryview or an array.array, as large as Qt
      needs: Python cannot know how much Qt writes there. Qt is handed where
      it begins. An int is taken as an address and passed on as it is, and
      None as no address. May be left out, as in Qt: it is then None.

    formerTarget : Optional[QObject]
      Passed on as the address of its C++ object. None is passed on as no
      object. May be left out, as in Qt: it is then None.
    """
    #  bool QQuickDeliveryAgentPrivate::deliverDragEvent(QQuickDragGrabber
    #      *a0, QQuickItem *a1, QDragMoveEvent *a2,
    #      QVarLengthArray<QQuickItem *, 64> *currentGrabItems, QObject
    #      *formerTarget)
    currentGrabItems = self._memoryOf(
        currentGrabItems, ctypes.c_void_p, True)
    return self.uglySide.call(
        'ritual_ZN26QQuickDeliveryAgentPrivate16deliverDragEventEP17QQuickD'
        'ragGrabberP10QQuickItemP14QDragMoveEventP15QVarLengthArrayIS3_Lx64'
        'EEP7QObject',
        self._addressOf(grabber), self._addressOf(item),
        self._addressOf(event), currentGrabItems[0],
        self._addressOf(formerTarget, 'QObject'),
    )

  @overload(QContextMenuEvent)
  @overload(NoneType)
  def deliverContextMenuEvent(
      self,
      event: Optional[QContextMenuEvent],
  ) -> None:
    """
    Calls Qt's 'void
    QQuickDeliveryAgentPrivate::deliverContextMenuEvent(QContextMenuEvent
    *event)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickdeliveryagentprivate.html

    Parameters
    ----------

    event : Optional[QContextMenuEvent]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QQuickDeliveryAgentPrivate::deliverContextMenuEvent(
    #      QContextMenuEvent *event)
    self.uglySide.call(
        'ritual_ZN26QQuickDeliveryAgentPrivate23deliverContextMenuEventEP17'
        'QContextMenuEvent',
        self._addressOf(event),
    )

  @staticmethod
  def deliverToPassiveGrabbers(*__, **_) -> Never:
    """
    Qt's 'void QQuickDeliveryAgentPrivate::deliverToPassiveGrabbers(const
    QList<QPointer<QObject>> &passiveGrabbers, QPointerEvent *pointerEvent)':
    names 'QList<QPointer<QObject>>', which has no cute class yet.
    """
    raise NotImplementedError(
        "'QQuickDeliveryAgentPrivate.deliverToPassiveGrabbers' has no cute "
        "function yet. Qt's 'void "
        "QQuickDeliveryAgentPrivate::deliverToPassiveGrabbers(const "
        "QList<QPointer<QObject>> &passiveGrabbers, QPointerEvent "
        "*pointerEvent)': names 'QList<QPointer<QObject>>', which has no "
        "cute class yet.")

  @staticmethod
  def eventTargets(*__, **_) -> Never:
    """
    Qt's 'QList<QQuickItem *>
    QQuickDeliveryAgentPrivate::eventTargets(QQuickItem *a0, const QEvent
    *event, int pointId, QPointF localPos, QPointF scenePos,
    qxp::function_ref<std::optional<bool> (QQuickItem *, const QEvent *)>
    predicate) const': takes a type Python has no way to hand over yet.
    """
    raise NotImplementedError(
        "'QQuickDeliveryAgentPrivate.eventTargets' has no cute function "
        "yet. Qt's 'QList<QQuickItem *> "
        "QQuickDeliveryAgentPrivate::eventTargets(QQuickItem *a0, const "
        "QEvent *event, int pointId, QPointF localPos, QPointF scenePos, "
        "qxp::function_ref<std::optional<bool> (QQuickItem *, const QEvent "
        "*)> predicate) const': takes a type Python has no way to hand over "
        "yet.")

  @staticmethod
  def eventTargetsAppend(*__, **_) -> Never:
    """
    Qt's 'void QQuickDeliveryAgentPrivate::eventTargetsAppend(QQuickItem *a0,
    const QEvent *event, int pointId, QPointF localPos, QPointF scenePos,
    qxp::function_ref<std::optional<bool> (QQuickItem *, const QEvent *)>
    predicate, QList<QQuickItem *> &targets) const': takes a type Python has
    no way to hand over yet.
    """
    raise NotImplementedError(
        "'QQuickDeliveryAgentPrivate.eventTargetsAppend' has no cute "
        "function yet. Qt's 'void "
        "QQuickDeliveryAgentPrivate::eventTargetsAppend(QQuickItem *a0, "
        "const QEvent *event, int pointId, QPointF localPos, QPointF "
        "scenePos, qxp::function_ref<std::optional<bool> (QQuickItem *, "
        "const QEvent *)> predicate, QList<QQuickItem *> &targets) const': "
        "takes a type Python has no way to hand over yet.")

  @staticmethod
  def isHoveringMoveEvent(*__, **_) -> Never:
    """
    Qt's 'bool QQuickDeliveryAgentPrivate::isHoveringMoveEvent(const
    QPointerEvent *ev)': cannot be called and cannot be called through the
    meta-object and cannot be copied: no header file has its code, Qt's
    source does not mark it or its class for use from outside Qt or writes it
    'inline' or nowhere, and it is no signal, slot or invokable function
    giving back nothing, of a class built on QObject, and Qt's source has no
    code for it that could be told from the rest.
    """
    raise NotImplementedError(
        "'QQuickDeliveryAgentPrivate.isHoveringMoveEvent' has no cute "
        "function yet. Qt's 'bool "
        "QQuickDeliveryAgentPrivate::isHoveringMoveEvent(const "
        "QPointerEvent *ev)': cannot be called and cannot be called through "
        "the meta-object and cannot be copied: no header file has its code, "
        "Qt's source does not mark it or its class for use from outside Qt "
        "or writes it 'inline' or nowhere, and it is no signal, slot or "
        "invokable function giving back nothing, of a class built on "
        "QObject, and Qt's source has no code for it that could be told "
        "from the rest.")
