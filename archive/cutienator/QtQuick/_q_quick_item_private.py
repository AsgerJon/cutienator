"""
QQuickItemPrivate binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtQuick/6.12.0/QtQuick/private/qquickitem_p.h, Qt 6.12.0. Changes made
#  here are lost.
#
#  Qt means QQuickItemPrivate to be private: it declares the class in a
#  header it calls private. cutienator does not care. Qt hands objects of the
#  class out all the same, and a class we are handed is a class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.keenum import Kee
from worktoy.waitaminute import TypeException

from ..cute import CuteMixin, CuteFlags, CuteNum, MetaCute, WAIT
from ..occult import Rituals
from ..QtCore import Qt, QEvent, QList, QObjectPrivate
from ..QtGui import QAccessible
from ..QtQml import QV4
from . import QQuickItem, QtPrivate

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Never, Optional

  from ..QtCore import QMetaObject, QObject, QPoint, QPointF, QRectF
  from ..QtGui import QContextMenuEvent, QCursor, QEventPoint
  from ..QtGui import QInputMethodEvent, QKeyEvent, QLayoutPolicy
  from ..QtGui import QMutableTouchEvent, QPointerEvent, QTouchEvent
  from ..QtGui import QTransform, QVector2D, QWindow
  from . import QQuickAnchorLine, QQuickAnchors, QQuickDefaultClipNode
  from . import QQuickDeliveryAgent, QQuickDeliveryAgentPrivate
  from . import QQuickGeometryChange, QQuickItemChangeListener
  from . import QQuickItemLayer, QQuickPointerHandler, QQuickStateGroup
  from . import QQuickTransform, QQuickWindow, QSGContext, QSGNode
  from . import QSGOpacityNode, QSGRenderContext, QSGRootNode
  from . import QSGTransformNode
else:
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  QContextMenuEvent = WAIT['QContextMenuEvent']
  QEventPoint = WAIT['QEventPoint']
  QInputMethodEvent = WAIT['QInputMethodEvent']
  QKeyEvent = WAIT['QKeyEvent']
  QMetaObject = WAIT['QMetaObject']
  QMutableTouchEvent = WAIT['QMutableTouchEvent']
  QObject = WAIT['QObject']
  QPoint = WAIT['QPoint']
  QPointF = WAIT['QPointF']
  QPointerEvent = WAIT['QPointerEvent']
  QQuickGeometryChange = WAIT['QQuickGeometryChange']
  QQuickItemChangeListener = WAIT['QQuickItemChangeListener']
  QQuickPointerHandler = WAIT['QQuickPointerHandler']
  QQuickTransform = WAIT['QQuickTransform']
  QQuickWindow = WAIT['QQuickWindow']
  QRectF = WAIT['QRectF']
  QTouchEvent = WAIT['QTouchEvent']
  QTransform = WAIT['QTransform']
  QVector2D = WAIT['QVector2D']

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class QQuickItemPrivate(QObjectPrivate):
  """
  The cute side of Qt's QQuickItemPrivate: a plain Python object standing in
  front of one C++ QQuickItemPrivate.

  It is built on the cute 'QObjectPrivate', as Qt's QQuickItemPrivate is
  built on Qt's QObjectPrivate, and has everything that class has. Qt's
  QQuickItemPrivate is built on Qt's
  QQuickPaletteProviderPrivateBase<QQuickItem, QQuickItemPrivate> as well,
  which is not reflected.

  What exists
  -----------

  Every function of Qt's QQuickItemPrivate that has a ritual and that Python
  can call so far, 157 names in all: 'q_func', 'get', 'init', 'state',
  'setState', 'left', 'right', 'horizontalCenter', 'top', 'bottom',
  'verticalCenter', 'baseline', 'layer', 'localizedTouchEvent',
  'hasPointerHandlers', 'hasEnabledHoverHandlers', 'addPointerHandler',
  'removePointerHandler', 'setContextMenu',
  'attachedPropertyPropagator_parent', 'data_append', 'data_count',
  'data_at', 'data_clear', 'data_removeLast', 'resources_at',
  'resources_append', 'resources_count', 'resources_clear',
  'resources_removeLast', 'children_append', 'children_count', 'children_at',
  'children_clear', 'children_removeLast', 'visibleChildren_count',
  'visibleChildren_at', 'transform_count', 'transform_append',
  'transform_at', 'transform_clear', '_q_resourceObjectDeleted',
  '_q_createJSWrapper', 'registerAsContainmentMask', 'anchors',
  'acceptedMouseButtons', 'addItemChangeListener',
  'updateOrAddItemChangeListener', 'removeItemChangeListener',
  'updateOrAddGeometryChangeListener',
  'updateOrRemoveGeometryChangeListener', '_states', 'origin',
  'requestCustomOverlay', 'dirtyToString', 'dirty', 'addToDirtyList',
  'removeFromDirtyList', 'setCulled', 'renderWindow', 'sceneGraphContext',
  'sceneGraphRenderContext', 'paintOrderChildItems', 'addChild',
  'removeChild', 'siblingOrderChanged', 'markSortedChildrenDirty',
  'refWindow', 'derefWindow', 'effectiveDevicePixelRatio',
  'updateSubFocusItem', 'setFocusIfNeeded', 'lastFocusChangeReason',
  'setLastFocusChangeReason', 'windowToItemTransform',
  'itemToWindowTransform', 'itemToParentTransform', 'focusNextPrev',
  'nextTabChildItem', 'prevTabChildItem', 'nextPrevItemInTabFocusChain',
  'canAcceptTabFocus', 'setX', 'xChanged', '_qt_property_x_offset', 'setY',
  'yChanged', '_qt_property_y_offset', 'setWidth', 'widthChanged',
  '_qt_property_width_offset', 'setHeight', 'heightChanged',
  '_qt_property_height_offset', 'widthValid', 'heightValid', 'z', 'scale',
  'rotation', 'opacity', 'setAccessible', 'getImplicitWidth',
  'getImplicitHeight', 'implicitWidthChanged', 'implicitHeightChanged',
  'effectiveAccessibleRole', 'accessibleRole', 'setImplicitAntialiasing',
  'resolveLayoutMirror', 'setImplicitLayoutMirror', 'setLayoutMirror',
  'isMirrored', 'emitChildrenRectChanged', 'computeTransformOrigin',
  'transformChanged', 'adjustedPosForTransform', 'deliveryAgent',
  'deliveryAgentPrivate', 'ensureSubsceneDeliveryAgent', 'deliverKeyEvent',
  'filterKeyEvent', 'deliverInputMethodEvent',
  'deliverShortcutOverrideEvent', 'deliverPointerEvent',
  'anyPointerHandlerWants', 'handlePointerEvent', 'handleContextMenuEvent',
  'setVisible', 'isTransparentForPositioner', 'setTransparentForPositioner',
  'calcEffectiveVisible', 'setEffectiveVisibleRecur', 'calcEffectiveEnable',
  'setEffectiveEnableRecur', 'biggestPointerHandlerMargin',
  'eventHandlingBounds', 'parentFullyContains',
  'effectivelyClipsEventHandlingChildren', 'itemNode', 'childContainerNode',
  'opacityNode', 'clipNode', 'rootNode', 'createTransformNode',
  'refFromEffectItem', 'recursiveRefFromEffectItem', 'derefFromEffectItem',
  'itemChange', 'enableSubtreeChangeNotificationsForParentHierachy',
  'mirrorChange', 'setHasCursorInChild', 'setHasHoverInChild',
  'effectiveCursor', 'effectiveCursorHandler', 'updatePolish',
  'dumpItemTree', 'sizePolicy'. It can be made from Python, in 1 way; see
  '__init__'. The data members of Qt's QQuickItemPrivate that Python can read
  are attributes, 63 in all: '_anchors', 'changeListeners', '_stateGroup',
  'flags', 'widthValidFlag', 'heightValidFlag', 'componentComplete',
  'keepMouse', 'keepTouch', 'hoverEnabled', 'smooth', 'antialiasing',
  'focus', 'activeFocus', 'notifiedFocus', 'notifiedActiveFocus',
  'filtersChildMouseEvents', 'explicitVisible', 'effectiveVisible',
  'explicitEnable', 'effectiveEnable', 'polishScheduled',
  'inheritedLayoutMirror', 'effectiveLayoutMirror', 'isMirrorImplicit',
  'inheritMirrorFromParent', 'inheritMirrorFromItem', 'isAccessible',
  'culled', 'hasCursor', 'subtreeCursorEnabled', 'subtreeHoverEnabled',
  'activeFocusOnTab', 'implicitAntialiasing', 'antialiasingValid',
  'isTabFence', 'replayingPressEvent', 'touchEnabled', 'hasCursorHandler',
  'maybeHasSubsceneDeliveryAgent', 'subtreeTransformChangedEnabled',
  'inDestructor', 'focusReason', 'focusPolicy',
  'eventHandlingChildrenWithinBounds',
  'eventHandlingChildrenWithinBoundsSet', 'customOverlay', 'dirtyAttributes',
  'nextDirtyItem', 'prevDirtyItem', 'window', 'windowRefCount', 'parentItem',
  'childItems', 'sortedChildItems', 'subFocusItem', 'implicitWidth',
  'implicitHeight', 'baselineOffset', 'transforms', 'itemNodeInstance',
  'paintNode', 'szPolicy'; see the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'const QQuickItem *QQuickItemPrivate::q_func() const': takes in
    Python what 'QQuickItem *QQuickItemPrivate::q_func()' takes.
  - Qt's 'const QQuickItemPrivate *QQuickItemPrivate::get(const QQuickItem
    *item)': takes in Python what 'QQuickItemPrivate
    *QQuickItemPrivate::get(QQuickItem *item)' takes.
  - Qt's 'QQuickItemPrivate::~QQuickItemPrivate()': the destructor: Python
    never removes a C++ QQuickItemPrivate.
  - Qt's 'QQmlListProperty<QObject> QQuickItemPrivate::data()': gives a type
    Python has no way to take yet.
  - Qt's 'QQmlListProperty<QObject> QQuickItemPrivate::resources()': gives a
    type Python has no way to take yet.
  - Qt's 'QQmlListProperty<QQuickItem> QQuickItemPrivate::children()': gives
    a type Python has no way to take yet.
  - Qt's 'QQmlListProperty<QQuickItem> QQuickItemPrivate::visibleChildren()':
    gives a type Python has no way to take yet.
  - Qt's 'QQmlListProperty<QQuickState> QQuickItemPrivate::states()': gives a
    type Python has no way to take yet.
  - Qt's 'QQmlListProperty<QQuickTransition>
    QQuickItemPrivate::transitions()': gives a type Python has no way to take
    yet.
  - Qt's 'QDebug &operator<<(QDebug &dbg, QQuickItemPrivate::ChangeTypes
    types)': an operator between other classes, written inside this one.
  - Qt's 'void QQuickItemPrivate::setSizePolicy(const QLayoutPolicy::Policy
    &horizontalPolicy, const QLayoutPolicy::Policy &verticalPolicy)': names
    'QLayoutPolicy::Policy', which has no cute class yet.
  - Qt's 'writes the data member QQuickItem **
    QQuickItemPrivate::prevDirtyItem': a data member of a type Python has no
    way to hand over yet.
  - Qt's 'writes the data member QList<QQuickItem *> *
    QQuickItemPrivate::sortedChildItems': a data member of a type Python has
    no way to hand over yet.
  - Qt's 'writes the data member QPointer<QQuickItem>
    QQuickItemPrivate::subFocusItem': a data member of a type Python has no
    way to hand over yet.

  What has no ritual
  ------------------

  1 of the 170 functions Qt declares: 1 a template.

  What to expect
  --------------

  - The C++ QQuickItemPrivate is created at the first use, not by
    'QQuickItemPrivate(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++ QQuickItemPrivate.
  - Each name of Qt's QQuickItemPrivate that has no cute function yet,
    'data', 'notifyChangeListeners', 'resources', 'setSizePolicy', 'states',
    'transitions', 'visibleChildren', holds a function that raises
    'NotImplementedError', and its docstring says why.
  """

  #  The enums Qt writes inside QQuickItemPrivate, each a class in here as in
  #  C++, and the names Qt has for the combinations of its flags enums.

  class ChangeType(CuteFlags, number='unsigned int'):
    """
    The flags enum 'QQuickItemPrivate::ChangeType' of Qt, with the 15 names
    Qt gives in it. Qt names the type of its combinations
    'QQuickItemPrivate::ChangeTypes'.
    """

    Geometry = 0x1
    SiblingOrder = 0x2
    Visibility = 0x4
    Opacity = 0x8
    Destroyed = 0x10
    Parent = 0x20
    Children = 0x40
    Rotation = 0x80
    ImplicitWidth = 0x100
    ImplicitHeight = 0x200
    Enabled = 0x400
    Focus = 0x800
    Scale = 0x1000
    Matrix = 0x2000
    AllChanges = 0xffffffff

  ChangeTypes = ChangeType

  class DirtyType(CuteNum):
    """
    The enum 'QQuickItemPrivate::DirtyType' of Qt, with the 22 names Qt gives
    in it.
    """

    TransformOrigin = Kee[int](1)
    Transform = Kee[int](2)
    BasicTransform = Kee[int](4)
    Position = Kee[int](8)
    Size = Kee[int](16)
    ZValue = Kee[int](32)
    Content = Kee[int](64)
    Smooth = Kee[int](128)
    OpacityValue = Kee[int](256)
    ChildrenChanged = Kee[int](512)
    ChildrenStackingChanged = Kee[int](1024)
    ParentChanged = Kee[int](2048)
    Clip = Kee[int](4096)
    Window = Kee[int](8192)
    EffectReference = Kee[int](32768)
    Visible = Kee[int](65536)
    HideReference = Kee[int](131072)
    Antialiasing = Kee[int](262144)
    TransformUpdateMask = Kee[int](8207)
    ComplexTransformUpdateMask = Kee[int](8194)
    ContentUpdateMask = Kee[int](270544)
    ChildrenUpdateMask = Kee[int](42496)

  class ExtraDataTag(CuteFlags):
    """
    The flags enum 'QQuickItemPrivate::ExtraDataTag' of Qt, with the 2 names
    Qt gives in it. Qt names the type of its combinations
    'QQuickItemPrivate::ExtraDataTags'.
    """

    NoTag = 0x1
    LeftMouseButtonAccepted = 0x2

  ExtraDataTags = ExtraDataTag

  #  The classes Qt writes inside QQuickItemPrivate, each a class in here as
  #  in C++.

  class ChangeListener(CuteMixin, metaclass=MetaCute):
    """
    The cute side of Qt's QQuickItemPrivate::ChangeListener: a plain Python
    object standing in front of one C++ QQuickItemPrivate::ChangeListener.

    C++ hands a QQuickItemPrivate::ChangeListener around as a copy, so every
    C++ QQuickItemPrivate::ChangeListener behind a cute one is Python's own:
    it is removed, by the ritual named in '__delete_ritual__', when the cute
    object goes.

    What exists
    -----------

    Every function of Qt's QQuickItemPrivate::ChangeListener that has a
    ritual and that Python can call so far, 1 name in all: '__eq__'. It can
    be made from Python, in 2 ways; see '__init__'. The data members of Qt's
    QQuickItemPrivate::ChangeListener that Python can read are attributes, 2
    in all: 'listener', 'gTypes'; see the section 'NAMESPACE'.

    What has a ritual and is left out, and why
    ------------------------------------------

    - Qt's 'QQuickItemPrivate::ChangeListener::ChangeListener(
      QQuickItemChangeListener *l, ChangeTypes t)': names the enum
      'QQuickItemPrivate::ChangeType', whose class cannot be named here.
    - Qt's 'QQuickItemPrivate::ChangeListener::~ChangeListener()': the
      destructor: Python removes its C++ QQuickItemPrivate::ChangeListener by
      it, and has no other use for it.
    - Qt's 'reads the data member ChangeTypes
      QQuickItemPrivate::ChangeListener::types': gives the enum
      'QQuickItemPrivate::ChangeType', whose class cannot be named here.

    What has no ritual
    ------------------

    1 of the 6 functions Qt declares: 1 cannot be called and cannot be called
    through the meta-object and cannot be copied.

    What to expect
    --------------

    - The C++ QQuickItemPrivate::ChangeListener is created at the first use,
      not by 'QQuickItemPrivate::ChangeListener(...)'.
    - A wrong argument is refused in Python, with 'DispatchException', and
      never reaches C++.
    - None is taken wherever Qt takes an object by its address, or text as C
      has it, and is passed on as nothing. Whether Qt can do with nothing
      there is as in C++.
    - A function giving a QQuickItemPrivate::ChangeListener back gives a copy
      the ritual made for Python, in a new cute
      QQuickItemPrivate::ChangeListener.
    """

    #  The cute classes this class names and is not built on. Each waits
    #  until it is made; see 'WAIT'. A type checker reads the imports at the
    #  top of the file instead.
    if not TYPE_CHECKING:
      QQuickGeometryChange = WAIT['QQuickGeometryChange']
      QQuickItemChangeListener = WAIT['QQuickItemChangeListener']

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    #  Class Variables
    #  The class of Qt this class stands for.
    __qt_class__ = 'QQuickItemPrivate::ChangeListener'

    #  Qt's '~QQuickItemPrivate::ChangeListener()'. Naming it makes this a
    #  value class: Python owns every C++ QQuickItemPrivate::ChangeListener
    #  behind a cute one, and removes it by this ritual.
    __delete_ritual__ = 'ritual_ZN17QQuickItemPrivate14ChangeListenerD1Ev'

    #  Fallback Variables

    #  Private Variables

    #  Public Variables
    #  The data members of Qt's QQuickItemPrivate::ChangeListener, each read
    #  and written by rituals of its own. A member that is a value of a class
    #  is read in place: what reading it gives stands for the member itself,
    #  so a change made through it changes this object, as in C++. One that
    #  cannot be changed has no function writing it, and writing it is
    #  refused.
    listener = Field()
    gTypes = Field()

    #  Virtual Variables

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @listener.GET
    def _getListener(self) -> Optional[QQuickItemChangeListener]:
      """
      Reads Qt's data member 'QQuickItemChangeListener *
      QQuickItemPrivate::ChangeListener::listener'.
      """
      #  reads the data member QQuickItemChangeListener *
      #      QQuickItemPrivate::ChangeListener::listener
      address = self.uglySide.call(
          'ritual_get_17QQuickItemPrivate14ChangeListener8listener',
      )
      from . import QQuickItemChangeListener
      return QQuickItemChangeListener._cuteAt(address)

    @gTypes.GET
    def _getGTypes(self) -> QQuickGeometryChange:
      """
      Reads Qt's data member 'QQuickGeometryChange
      QQuickItemPrivate::ChangeListener::gTypes' in place: what it gives
      stands for the member itself, and a change made through it changes this
      QQuickItemPrivate::ChangeListener. It keeps this object alive while it
      is held.
      """
      #  reads the data member QQuickGeometryChange
      #      QQuickItemPrivate::ChangeListener::gTypes
      address = self.uglySide.call(
          'ritual_get_17QQuickItemPrivate14ChangeListener6gTypes',
      )
      from . import QQuickGeometryChange
      return QQuickGeometryChange._cuteInside(address, self)

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @listener.SET
    def _setListener(self, value: QQuickItemChangeListener) -> None:
      """
      Writes Qt's data member 'QQuickItemChangeListener *
      QQuickItemPrivate::ChangeListener::listener'. Anything but what the
      member holds is refused with 'TypeException'.
      """
      from . import QQuickItemChangeListener
      if not isinstance(value, (QQuickItemChangeListener, NoneType)):
        raise TypeException(
            'listener', value, QQuickItemChangeListener, NoneType)
      #  writes the data member QQuickItemChangeListener *
      #      QQuickItemPrivate::ChangeListener::listener
      self.uglySide.call(
          'ritual_set_17QQuickItemPrivate14ChangeListener8listener',
          self._addressOf(value, 'QQuickItemChangeListener'),
      )

    @gTypes.SET
    def _setGTypes(self, value: QQuickGeometryChange) -> None:
      """
      Writes Qt's data member 'QQuickGeometryChange
      QQuickItemPrivate::ChangeListener::gTypes'. Anything but what the
      member holds is refused with 'TypeException'.
      """
      from . import QQuickGeometryChange
      if not isinstance(value, QQuickGeometryChange):
        raise TypeException('gTypes', value, QQuickGeometryChange)
      #  writes the data member QQuickGeometryChange
      #      QQuickItemPrivate::ChangeListener::gTypes
      self.uglySide.call(
          'ritual_set_17QQuickItemPrivate14ChangeListener6gTypes',
          self._valueOf(value),
      )

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    def __copy__(self) -> ChangeListener:
      """
      Gives a new QQuickItemPrivate::ChangeListener made by Qt's copy
      constructor: a C++ QQuickItemPrivate::ChangeListener of its own, which
      Python owns, holding what this one holds.
      """
      return QQuickItemPrivate.ChangeListener(self)

    def __deepcopy__(self, memo: dict) -> ChangeListener:
      """As '__copy__': C++ copies a QQuickItemPrivate::ChangeListener whole."""
      return QQuickItemPrivate.ChangeListener(self)

    @overload(THIS)
    def __eq__(self, other: QQuickItemPrivate.ChangeListener) -> bool:
      """
      Calls Qt's 'bool QQuickItemPrivate::ChangeListener::operator==(const
      ChangeListener &other) const'.

      Qt's own words:
      https://doc.qt.io/qt-6/qquickitemprivate-changelistener.html#operator==

      Parameters
      ----------

      other : QQuickItemPrivate.ChangeListener
        Passed on as a value: Qt reads the C++
        QQuickItemPrivate::ChangeListener, which stays Python's own.
      """
      #  bool QQuickItemPrivate::ChangeListener::operator==(const
      #      ChangeListener &other) const
      return self.uglySide.call(
          'ritual_ZNK17QQuickItemPrivate14ChangeListenereqERKS0_',
          self._valueOf(other),
      )

    @overload.fallback
    def __eq__(self, *args: object) -> object:
      """
      Tells Python that no function of this name takes what it was
      handed, with Python's own word for it. Python then asks the
      other side of the operator.
      """
      return NotImplemented

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @overload(QQuickItemChangeListener, QQuickGeometryChange)
    @overload(NoneType, QQuickGeometryChange)
    def __init__(
        self,
        l: Optional[QQuickItemChangeListener],
        gt: QQuickGeometryChange,
    ) -> None:
      """
      Notes what was given, for Qt's
      'QQuickItemPrivate::ChangeListener::ChangeListener(
      QQuickItemChangeListener *l, QQuickGeometryChange gt)', which is called
      at the first use.

      Qt's own words:
      https://doc.qt.io/qt-6/qquickitemprivate-changelistener.html

      Parameters
      ----------

      l : Optional[QQuickItemChangeListener]
        Passed on as the address of its C++ object. None is passed on as no
        object.

      gt : QQuickGeometryChange
        Passed on as a value: Qt reads the C++ QQuickGeometryChange, which
        stays Python's own.
      """
      #  QQuickItemPrivate::ChangeListener::ChangeListener(
      #      QQuickItemChangeListener *l, QQuickGeometryChange gt)
      self._noteCreation(
          QQuickItemPrivate.ChangeListener, lambda: Rituals.callFrom(
              'QtQuick',
              'ritual_ZN17QQuickItemPrivate14ChangeListenerC1EP24QQuickItem'
              'ChangeListener20QQuickGeometryChange',
              self._addressOf(l, 'QQuickItemChangeListener'),
              self._valueOf(gt),
          ))

    @overload(THIS)
    def __init__(self, other: QQuickItemPrivate.ChangeListener) -> None:
      """
      Notes what was given, for Qt's
      'QQuickItemPrivate::ChangeListener::ChangeListener(const
      QQuickItemPrivate::ChangeListener &other)', which is called at the
      first use.

      Qt's own words:
      https://doc.qt.io/qt-6/qquickitemprivate-changelistener.html

      Parameters
      ----------

      other : QQuickItemPrivate.ChangeListener
        Passed on as a value: Qt reads the C++
        QQuickItemPrivate::ChangeListener, which stays Python's own.
      """
      #  QQuickItemPrivate::ChangeListener::ChangeListener(const
      #      QQuickItemPrivate::ChangeListener &other)
      self._noteCreation(
          QQuickItemPrivate.ChangeListener, lambda: Rituals.callFrom(
              'QtQuick',
              'ritual_ZN17QQuickItemPrivate14ChangeListenerC1ERKS0_',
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

  #  Qt's 'QList<QQuickItemPrivate::ChangeListener>': the list of
  #  QQuickItemPrivate::ChangeListener, which 'QList[ChangeListener]' gives.
  #  It is made here, so that there is one as soon as there can be a
  #  QQuickItemPrivate::ChangeListener.
  QList.createSpecialization(
      ChangeListener, 'value',
      make='ritual_list_make_QQuickItemPrivate__ChangeListener',
      add='ritual_list_add_QQuickItemPrivate__ChangeListener',
      size='ritual_list_size_QQuickItemPrivate__ChangeListener',
      at='ritual_list_at_QQuickItemPrivate__ChangeListener',
      drop='ritual_list_drop_QQuickItemPrivate__ChangeListener',
  )

  class ExtraData(CuteMixin, metaclass=MetaCute):
    """
    The cute side of Qt's QQuickItemPrivate::ExtraData: a plain Python object
    standing in front of one C++ QQuickItemPrivate::ExtraData.

    C++ hands a QQuickItemPrivate::ExtraData around as a copy, so every C++
    QQuickItemPrivate::ExtraData behind a cute one is Python's own: it is
    removed, by the ritual named in '__delete_ritual__', when the cute object
    goes.

    What exists
    -----------

    No function of Qt's QQuickItemPrivate::ExtraData yet. It can be made from
    Python, in 2 ways; see '__init__'. The data members of Qt's
    QQuickItemPrivate::ExtraData that Python can read are attributes, 31 in
    all: 'z', 'scale', 'rotation', 'opacity',
    'biggestPointerHandlerMarginCache', 'contents', 'screenAttached',
    'layoutDirectionAttached', 'enterKeyAttached', 'keyHandler',
    'pointerHandlers', 'contextMenu', 'layer', 'cursor',
    'userTransformOriginPoint', 'effectRefCount', 'hideRefCount',
    'recursiveEffectRefCount', 'maskContainsIndex', 'mask', 'opacityNode',
    'clipNode', 'rootNode', 'subsceneDeliveryAgent', 'resourcesList',
    'acceptedMouseButtons', 'acceptedMouseButtonsWithoutHandlers', 'origin',
    'transparentForPositioner', 'mutabilityGroup', 'mutabilityGroupSet'; see
    the section 'NAMESPACE'.

    What has a ritual and is left out, and why
    ------------------------------------------

    - Qt's 'QQuickItemPrivate::ExtraData::~ExtraData()': the destructor:
      Python removes its C++ QQuickItemPrivate::ExtraData by it, and has no
      other use for it.
    - Qt's 'writes the data member QPointer<QObject>
      QQuickItemPrivate::ExtraData::mask': a data member of a type Python has
      no way to hand over yet.

    What to expect
    --------------

    - The C++ QQuickItemPrivate::ExtraData is created at the first use, not
      by 'QQuickItemPrivate::ExtraData(...)'.
    - A wrong argument is refused in Python, with 'DispatchException', and
      never reaches C++.
    - None is taken wherever Qt takes an object by its address, or text as C
      has it, and is passed on as nothing. Whether Qt can do with nothing
      there is as in C++.
    - A function giving a QQuickItemPrivate::ExtraData back gives a copy the
      ritual made for Python, in a new cute QQuickItemPrivate::ExtraData.
    """

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    #  Class Variables
    #  The class of Qt this class stands for.
    __qt_class__ = 'QQuickItemPrivate::ExtraData'

    #  Qt's '~QQuickItemPrivate::ExtraData()'. Naming it makes this a value
    #  class: Python owns every C++ QQuickItemPrivate::ExtraData behind a
    #  cute one, and removes it by this ritual.
    __delete_ritual__ = 'ritual_ZN17QQuickItemPrivate9ExtraDataD1Ev'

    #  Fallback Variables

    #  Private Variables

    #  Public Variables
    #  The data members of Qt's QQuickItemPrivate::ExtraData, each read and
    #  written by rituals of its own. A member that is a value of a class is
    #  read in place: what reading it gives stands for the member itself, so
    #  a change made through it changes this object, as in C++. One that
    #  cannot be changed has no function writing it, and writing it is
    #  refused.
    z = Field()
    scale = Field()
    rotation = Field()
    opacity = Field()
    biggestPointerHandlerMarginCache = Field()
    contents = Field()
    screenAttached = Field()
    layoutDirectionAttached = Field()
    enterKeyAttached = Field()
    keyHandler = Field()
    pointerHandlers = Field()
    contextMenu = Field()
    layer = Field()
    cursor = Field()
    userTransformOriginPoint = Field()
    effectRefCount = Field()
    hideRefCount = Field()
    recursiveEffectRefCount = Field()
    maskContainsIndex = Field()
    mask = Field()
    opacityNode = Field()
    clipNode = Field()
    rootNode = Field()
    subsceneDeliveryAgent = Field()
    resourcesList = Field()
    acceptedMouseButtons = Field()
    acceptedMouseButtonsWithoutHandlers = Field()
    origin = Field()
    transparentForPositioner = Field()
    mutabilityGroup = Field()
    mutabilityGroupSet = Field()

    #  Virtual Variables

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @z.GET
    def _getZ(self) -> float:
      """
      Reads Qt's data member 'qreal QQuickItemPrivate::ExtraData::z'.
      """
      #  reads the data member qreal QQuickItemPrivate::ExtraData::z
      return self.uglySide.call('ritual_get_17QQuickItemPrivate9ExtraData1z')

    @scale.GET
    def _getScale(self) -> float:
      """
      Reads Qt's data member 'qreal QQuickItemPrivate::ExtraData::scale'.
      """
      #  reads the data member qreal QQuickItemPrivate::ExtraData::scale
      return self.uglySide.call(
          'ritual_get_17QQuickItemPrivate9ExtraData5scale',
      )

    @rotation.GET
    def _getRotation(self) -> float:
      """
      Reads Qt's data member 'qreal QQuickItemPrivate::ExtraData::rotation'.
      """
      #  reads the data member qreal QQuickItemPrivate::ExtraData::rotation
      return self.uglySide.call(
          'ritual_get_17QQuickItemPrivate9ExtraData8rotation',
      )

    @opacity.GET
    def _getOpacity(self) -> float:
      """
      Reads Qt's data member 'qreal QQuickItemPrivate::ExtraData::opacity'.
      """
      #  reads the data member qreal QQuickItemPrivate::ExtraData::opacity
      return self.uglySide.call(
          'ritual_get_17QQuickItemPrivate9ExtraData7opacity',
      )

    @biggestPointerHandlerMarginCache.GET
    def _getBiggestPointerHandlerMarginCache(self) -> float:
      """
      Reads Qt's data member 'qreal
      QQuickItemPrivate::ExtraData::biggestPointerHandlerMarginCache'.
      """
      #  reads the data member qreal
      #      QQuickItemPrivate::ExtraData::biggestPointerHandlerMarginCache
      return self.uglySide.call(
          'ritual_get_17QQuickItemPrivate9ExtraData32biggestPointerHandlerM'
          'arginCache',
      )

    @contents.GET
    def _getContents(self) -> Optional[QQuickContents]:
      """
      Reads Qt's data member 'QQuickContents *
      QQuickItemPrivate::ExtraData::contents'.
      """
      #  reads the data member QQuickContents *
      #      QQuickItemPrivate::ExtraData::contents
      address = self.uglySide.call(
          'ritual_get_17QQuickItemPrivate9ExtraData8contents',
      )
      from . import QQuickContents
      return QQuickContents._cuteAt(address)

    @screenAttached.GET
    def _getScreenAttached(self) -> Optional[QQuickScreenAttached]:
      """
      Reads Qt's data member 'QQuickScreenAttached *
      QQuickItemPrivate::ExtraData::screenAttached'.
      """
      #  reads the data member QQuickScreenAttached *
      #      QQuickItemPrivate::ExtraData::screenAttached
      address = self.uglySide.call(
          'ritual_get_17QQuickItemPrivate9ExtraData14screenAttached',
      )
      from . import QQuickScreenAttached
      return QQuickScreenAttached._cuteAt(address)

    @layoutDirectionAttached.GET
    def _getLayoutDirectionAttached(
        self,
    ) -> Optional[QQuickLayoutMirroringAttached]:
      """
      Reads Qt's data member 'QQuickLayoutMirroringAttached *
      QQuickItemPrivate::ExtraData::layoutDirectionAttached'.
      """
      #  reads the data member QQuickLayoutMirroringAttached *
      #      QQuickItemPrivate::ExtraData::layoutDirectionAttached
      address = self.uglySide.call(
          'ritual_get_17QQuickItemPrivate9ExtraData23layoutDirectionAttache'
          'd',
      )
      from . import QQuickLayoutMirroringAttached
      return QQuickLayoutMirroringAttached._cuteAt(address)

    @enterKeyAttached.GET
    def _getEnterKeyAttached(self) -> Optional[QQuickEnterKeyAttached]:
      """
      Reads Qt's data member 'QQuickEnterKeyAttached *
      QQuickItemPrivate::ExtraData::enterKeyAttached'.
      """
      #  reads the data member QQuickEnterKeyAttached *
      #      QQuickItemPrivate::ExtraData::enterKeyAttached
      address = self.uglySide.call(
          'ritual_get_17QQuickItemPrivate9ExtraData16enterKeyAttached',
      )
      from . import QQuickEnterKeyAttached
      return QQuickEnterKeyAttached._cuteAt(address)

    @keyHandler.GET
    def _getKeyHandler(self) -> Optional[QQuickItemKeyFilter]:
      """
      Reads Qt's data member 'QQuickItemKeyFilter *
      QQuickItemPrivate::ExtraData::keyHandler'.
      """
      #  reads the data member QQuickItemKeyFilter *
      #      QQuickItemPrivate::ExtraData::keyHandler
      address = self.uglySide.call(
          'ritual_get_17QQuickItemPrivate9ExtraData10keyHandler',
      )
      from . import QQuickItemKeyFilter
      return QQuickItemKeyFilter._cuteAt(address)

    @pointerHandlers.GET
    def _getPointerHandlers(self) -> QList[QQuickPointerHandler]:
      """
      Reads Qt's data member 'QList<QQuickPointerHandler *>
      QQuickItemPrivate::ExtraData::pointerHandlers' in place: what it gives
      stands for the member itself, and a change made through it changes this
      QQuickItemPrivate::ExtraData. It keeps this object alive while it is
      held.
      """
      #  reads the data member QList<QQuickPointerHandler *>
      #      QQuickItemPrivate::ExtraData::pointerHandlers
      address = self.uglySide.call(
          'ritual_get_17QQuickItemPrivate9ExtraData15pointerHandlers',
      )
      from . import QQuickPointerHandler
      return QList[QQuickPointerHandler]._cuteInside(address, self)

    @contextMenu.GET
    def _getContextMenu(self) -> Optional[QObject]:
      """
      Reads Qt's data member 'QObject *
      QQuickItemPrivate::ExtraData::contextMenu'.
      """
      #  reads the data member QObject *
      #      QQuickItemPrivate::ExtraData::contextMenu
      address = self.uglySide.call(
          'ritual_get_17QQuickItemPrivate9ExtraData11contextMenu',
      )
      from ..QtCore import QObject
      return QObject._cuteAt(address)

    @layer.GET
    def _getLayer(self) -> Optional[QQuickItemLayer]:
      """
      Reads Qt's data member 'QQuickItemLayer *
      QQuickItemPrivate::ExtraData::layer'.
      """
      #  reads the data member QQuickItemLayer *
      #      QQuickItemPrivate::ExtraData::layer
      address = self.uglySide.call(
          'ritual_get_17QQuickItemPrivate9ExtraData5layer',
      )
      from . import QQuickItemLayer
      return QQuickItemLayer._cuteAt(address)

    @cursor.GET
    def _getCursor(self) -> QCursor:
      """
      Reads Qt's data member 'QCursor QQuickItemPrivate::ExtraData::cursor'
      in place: what it gives stands for the member itself, and a change made
      through it changes this QQuickItemPrivate::ExtraData. It keeps this
      object alive while it is held.
      """
      #  reads the data member QCursor QQuickItemPrivate::ExtraData::cursor
      address = self.uglySide.call(
          'ritual_get_17QQuickItemPrivate9ExtraData6cursor',
      )
      from ..QtGui import QCursor
      return QCursor._cuteInside(address, self)

    @userTransformOriginPoint.GET
    def _getUserTransformOriginPoint(self) -> QPointF:
      """
      Reads Qt's data member 'QPointF
      QQuickItemPrivate::ExtraData::userTransformOriginPoint' in place: what
      it gives stands for the member itself, and a change made through it
      changes this QQuickItemPrivate::ExtraData. It keeps this object alive
      while it is held.
      """
      #  reads the data member QPointF
      #      QQuickItemPrivate::ExtraData::userTransformOriginPoint
      address = self.uglySide.call(
          'ritual_get_17QQuickItemPrivate9ExtraData24userTransformOriginPoi'
          'nt',
      )
      from ..QtCore import QPointF
      return QPointF._cuteInside(address, self)

    @effectRefCount.GET
    def _getEffectRefCount(self) -> int:
      """
      Reads Qt's data member 'int
      QQuickItemPrivate::ExtraData::effectRefCount'.
      """
      #  reads the data member int
      #      QQuickItemPrivate::ExtraData::effectRefCount
      return self.uglySide.call(
          'ritual_get_17QQuickItemPrivate9ExtraData14effectRefCount',
      )

    @hideRefCount.GET
    def _getHideRefCount(self) -> int:
      """
      Reads Qt's data member 'int
      QQuickItemPrivate::ExtraData::hideRefCount'.
      """
      #  reads the data member int QQuickItemPrivate::ExtraData::hideRefCount
      return self.uglySide.call(
          'ritual_get_17QQuickItemPrivate9ExtraData12hideRefCount',
      )

    @recursiveEffectRefCount.GET
    def _getRecursiveEffectRefCount(self) -> int:
      """
      Reads Qt's data member 'int
      QQuickItemPrivate::ExtraData::recursiveEffectRefCount'.
      """
      #  reads the data member int
      #      QQuickItemPrivate::ExtraData::recursiveEffectRefCount
      return self.uglySide.call(
          'ritual_get_17QQuickItemPrivate9ExtraData23recursiveEffectRefCoun'
          't',
      )

    @maskContainsIndex.GET
    def _getMaskContainsIndex(self) -> int:
      """
      Reads Qt's data member 'int
      QQuickItemPrivate::ExtraData::maskContainsIndex'.
      """
      #  reads the data member int
      #      QQuickItemPrivate::ExtraData::maskContainsIndex
      return self.uglySide.call(
          'ritual_get_17QQuickItemPrivate9ExtraData17maskContainsIndex',
      )

    @mask.GET
    def _getMask(self) -> Optional[QObject]:
      """
      Reads Qt's data member 'QPointer<QObject>
      QQuickItemPrivate::ExtraData::mask'.
      """
      #  reads the data member QPointer<QObject>
      #      QQuickItemPrivate::ExtraData::mask
      address = self.uglySide.call(
          'ritual_get_17QQuickItemPrivate9ExtraData4mask',
      )
      from ..QtCore import QObject
      return QObject._cuteAt(address)

    @opacityNode.GET
    def _getOpacityNode(self) -> Optional[QSGOpacityNode]:
      """
      Reads Qt's data member 'QSGOpacityNode *
      QQuickItemPrivate::ExtraData::opacityNode'.
      """
      #  reads the data member QSGOpacityNode *
      #      QQuickItemPrivate::ExtraData::opacityNode
      address = self.uglySide.call(
          'ritual_get_17QQuickItemPrivate9ExtraData11opacityNode',
      )
      from . import QSGOpacityNode
      return QSGOpacityNode._cuteAt(address)

    @clipNode.GET
    def _getClipNode(self) -> Optional[QQuickDefaultClipNode]:
      """
      Reads Qt's data member 'QQuickDefaultClipNode *
      QQuickItemPrivate::ExtraData::clipNode'.
      """
      #  reads the data member QQuickDefaultClipNode *
      #      QQuickItemPrivate::ExtraData::clipNode
      address = self.uglySide.call(
          'ritual_get_17QQuickItemPrivate9ExtraData8clipNode',
      )
      from . import QQuickDefaultClipNode
      return QQuickDefaultClipNode._cuteAt(address)

    @rootNode.GET
    def _getRootNode(self) -> Optional[QSGRootNode]:
      """
      Reads Qt's data member 'QSGRootNode *
      QQuickItemPrivate::ExtraData::rootNode'.
      """
      #  reads the data member QSGRootNode *
      #      QQuickItemPrivate::ExtraData::rootNode
      address = self.uglySide.call(
          'ritual_get_17QQuickItemPrivate9ExtraData8rootNode',
      )
      from . import QSGRootNode
      return QSGRootNode._cuteAt(address)

    @subsceneDeliveryAgent.GET
    def _getSubsceneDeliveryAgent(self) -> Optional[QQuickDeliveryAgent]:
      """
      Reads Qt's data member 'QQuickDeliveryAgent *
      QQuickItemPrivate::ExtraData::subsceneDeliveryAgent'.
      """
      #  reads the data member QQuickDeliveryAgent *
      #      QQuickItemPrivate::ExtraData::subsceneDeliveryAgent
      address = self.uglySide.call(
          'ritual_get_17QQuickItemPrivate9ExtraData21subsceneDeliveryAgent',
      )
      from . import QQuickDeliveryAgent
      return QQuickDeliveryAgent._cuteAt(address)

    @resourcesList.GET
    def _getResourcesList(self) -> QList[QObject]:
      """
      Reads Qt's data member 'QObjectList
      QQuickItemPrivate::ExtraData::resourcesList' in place: what it gives
      stands for the member itself, and a change made through it changes this
      QQuickItemPrivate::ExtraData. It keeps this object alive while it is
      held.
      """
      #  reads the data member QObjectList
      #      QQuickItemPrivate::ExtraData::resourcesList
      address = self.uglySide.call(
          'ritual_get_17QQuickItemPrivate9ExtraData13resourcesList',
      )
      from ..QtCore import QObject
      return QList[QObject]._cuteInside(address, self)

    @acceptedMouseButtons.GET
    def _getAcceptedMouseButtons(self) -> Qt.MouseButtons:
      """
      Reads Qt's data member 'Qt::MouseButtons
      QQuickItemPrivate::ExtraData::acceptedMouseButtons'.
      """
      #  reads the data member Qt::MouseButtons
      #      QQuickItemPrivate::ExtraData::acceptedMouseButtons
      return Qt.MouseButtons(self.uglySide.call(
          'ritual_get_17QQuickItemPrivate9ExtraData20acceptedMouseButtons',
      ))

    @acceptedMouseButtonsWithoutHandlers.GET
    def _getAcceptedMouseButtonsWithoutHandlers(self) -> Qt.MouseButtons:
      """
      Reads Qt's data member 'Qt::MouseButtons
      QQuickItemPrivate::ExtraData::acceptedMouseButtonsWithoutHandlers'.
      """
      #  reads the data member Qt::MouseButtons
      #      QQuickItemPrivate::ExtraData::
      #      acceptedMouseButtonsWithoutHandlers
      return Qt.MouseButtons(self.uglySide.call(
          'ritual_get_17QQuickItemPrivate9ExtraData35acceptedMouseButtonsWi'
          'thoutHandlers',
      ))

    @origin.GET
    def _getOrigin(self) -> int:
      """
      Reads Qt's data member 'uint QQuickItemPrivate::ExtraData::origin'.
      """
      #  reads the data member uint QQuickItemPrivate::ExtraData::origin
      return self.uglySide.call(
          'ritual_get_17QQuickItemPrivate9ExtraData6origin',
      )

    @transparentForPositioner.GET
    def _getTransparentForPositioner(self) -> int:
      """
      Reads Qt's data member 'uint
      QQuickItemPrivate::ExtraData::transparentForPositioner'.
      """
      #  reads the data member uint
      #      QQuickItemPrivate::ExtraData::transparentForPositioner
      return self.uglySide.call(
          'ritual_get_17QQuickItemPrivate9ExtraData24transparentForPosition'
          'er',
      )

    @mutabilityGroup.GET
    def _getMutabilityGroup(self) -> int:
      """
      Reads Qt's data member 'uint
      QQuickItemPrivate::ExtraData::mutabilityGroup'.
      """
      #  reads the data member uint
      #      QQuickItemPrivate::ExtraData::mutabilityGroup
      return self.uglySide.call(
          'ritual_get_17QQuickItemPrivate9ExtraData15mutabilityGroup',
      )

    @mutabilityGroupSet.GET
    def _getMutabilityGroupSet(self) -> int:
      """
      Reads Qt's data member 'uint
      QQuickItemPrivate::ExtraData::mutabilityGroupSet'.
      """
      #  reads the data member uint
      #      QQuickItemPrivate::ExtraData::mutabilityGroupSet
      return self.uglySide.call(
          'ritual_get_17QQuickItemPrivate9ExtraData18mutabilityGroupSet',
      )

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @z.SET
    def _setZ(self, value: float) -> None:
      """
      Writes Qt's data member 'qreal QQuickItemPrivate::ExtraData::z'.
      Anything but what the member holds is refused with 'TypeException'.
      """
      if not isinstance(value, (int, float)):
        raise TypeException('z', value, int, float)
      #  writes the data member qreal QQuickItemPrivate::ExtraData::z
      self.uglySide.call('ritual_set_17QQuickItemPrivate9ExtraData1z', value)

    @scale.SET
    def _setScale(self, value: float) -> None:
      """
      Writes Qt's data member 'qreal QQuickItemPrivate::ExtraData::scale'.
      Anything but what the member holds is refused with 'TypeException'.
      """
      if not isinstance(value, (int, float)):
        raise TypeException('scale', value, int, float)
      #  writes the data member qreal QQuickItemPrivate::ExtraData::scale
      self.uglySide.call(
          'ritual_set_17QQuickItemPrivate9ExtraData5scale', value,
      )

    @rotation.SET
    def _setRotation(self, value: float) -> None:
      """
      Writes Qt's data member 'qreal QQuickItemPrivate::ExtraData::rotation'.
      Anything but what the member holds is refused with 'TypeException'.
      """
      if not isinstance(value, (int, float)):
        raise TypeException('rotation', value, int, float)
      #  writes the data member qreal QQuickItemPrivate::ExtraData::rotation
      self.uglySide.call(
          'ritual_set_17QQuickItemPrivate9ExtraData8rotation', value,
      )

    @opacity.SET
    def _setOpacity(self, value: float) -> None:
      """
      Writes Qt's data member 'qreal QQuickItemPrivate::ExtraData::opacity'.
      Anything but what the member holds is refused with 'TypeException'.
      """
      if not isinstance(value, (int, float)):
        raise TypeException('opacity', value, int, float)
      #  writes the data member qreal QQuickItemPrivate::ExtraData::opacity
      self.uglySide.call(
          'ritual_set_17QQuickItemPrivate9ExtraData7opacity', value,
      )

    @biggestPointerHandlerMarginCache.SET
    def _setBiggestPointerHandlerMarginCache(self, value: float) -> None:
      """
      Writes Qt's data member 'qreal
      QQuickItemPrivate::ExtraData::biggestPointerHandlerMarginCache'.
      Anything but what the member holds is refused with 'TypeException'.
      """
      if not isinstance(value, (int, float)):
        raise TypeException(
            'biggestPointerHandlerMarginCache', value, int, float)
      #  writes the data member qreal
      #      QQuickItemPrivate::ExtraData::biggestPointerHandlerMarginCache
      self.uglySide.call(
          'ritual_set_17QQuickItemPrivate9ExtraData32biggestPointerHandlerM'
          'arginCache',
          value,
      )

    @contents.SET
    def _setContents(self, value: QQuickContents) -> None:
      """
      Writes Qt's data member 'QQuickContents *
      QQuickItemPrivate::ExtraData::contents'. Anything but what the member
      holds is refused with 'TypeException'.
      """
      from . import QQuickContents
      if not isinstance(value, (QQuickContents, NoneType)):
        raise TypeException('contents', value, QQuickContents, NoneType)
      #  writes the data member QQuickContents *
      #      QQuickItemPrivate::ExtraData::contents
      self.uglySide.call(
          'ritual_set_17QQuickItemPrivate9ExtraData8contents',
          self._addressOf(value),
      )

    @screenAttached.SET
    def _setScreenAttached(self, value: QQuickScreenAttached) -> None:
      """
      Writes Qt's data member 'QQuickScreenAttached *
      QQuickItemPrivate::ExtraData::screenAttached'. Anything but what the
      member holds is refused with 'TypeException'.
      """
      from . import QQuickScreenAttached
      if not isinstance(value, (QQuickScreenAttached, NoneType)):
        raise TypeException(
            'screenAttached', value, QQuickScreenAttached, NoneType)
      #  writes the data member QQuickScreenAttached *
      #      QQuickItemPrivate::ExtraData::screenAttached
      self.uglySide.call(
          'ritual_set_17QQuickItemPrivate9ExtraData14screenAttached',
          self._addressOf(value),
      )

    @layoutDirectionAttached.SET
    def _setLayoutDirectionAttached(
        self,
        value: QQuickLayoutMirroringAttached,
    ) -> None:
      """
      Writes Qt's data member 'QQuickLayoutMirroringAttached *
      QQuickItemPrivate::ExtraData::layoutDirectionAttached'. Anything but
      what the member holds is refused with 'TypeException'.
      """
      from . import QQuickLayoutMirroringAttached
      if not isinstance(value, (QQuickLayoutMirroringAttached, NoneType)):
        raise TypeException(
            'layoutDirectionAttached', value, QQuickLayoutMirroringAttached, NoneType)
      #  writes the data member QQuickLayoutMirroringAttached *
      #      QQuickItemPrivate::ExtraData::layoutDirectionAttached
      self.uglySide.call(
          'ritual_set_17QQuickItemPrivate9ExtraData23layoutDirectionAttache'
          'd',
          self._addressOf(value),
      )

    @enterKeyAttached.SET
    def _setEnterKeyAttached(self, value: QQuickEnterKeyAttached) -> None:
      """
      Writes Qt's data member 'QQuickEnterKeyAttached *
      QQuickItemPrivate::ExtraData::enterKeyAttached'. Anything but what the
      member holds is refused with 'TypeException'.
      """
      from . import QQuickEnterKeyAttached
      if not isinstance(value, (QQuickEnterKeyAttached, NoneType)):
        raise TypeException(
            'enterKeyAttached', value, QQuickEnterKeyAttached, NoneType)
      #  writes the data member QQuickEnterKeyAttached *
      #      QQuickItemPrivate::ExtraData::enterKeyAttached
      self.uglySide.call(
          'ritual_set_17QQuickItemPrivate9ExtraData16enterKeyAttached',
          self._addressOf(value),
      )

    @keyHandler.SET
    def _setKeyHandler(self, value: QQuickItemKeyFilter) -> None:
      """
      Writes Qt's data member 'QQuickItemKeyFilter *
      QQuickItemPrivate::ExtraData::keyHandler'. Anything but what the member
      holds is refused with 'TypeException'.
      """
      from . import QQuickItemKeyFilter
      if not isinstance(value, (QQuickItemKeyFilter, NoneType)):
        raise TypeException(
            'keyHandler', value, QQuickItemKeyFilter, NoneType)
      #  writes the data member QQuickItemKeyFilter *
      #      QQuickItemPrivate::ExtraData::keyHandler
      self.uglySide.call(
          'ritual_set_17QQuickItemPrivate9ExtraData10keyHandler',
          self._addressOf(value, 'QQuickItemKeyFilter'),
      )

    @pointerHandlers.SET
    def _setPointerHandlers(
        self,
        value: QList[QQuickPointerHandler],
    ) -> None:
      """
      Writes Qt's data member 'QList<QQuickPointerHandler *>
      QQuickItemPrivate::ExtraData::pointerHandlers'. Anything but what the
      member holds is refused with 'TypeException'.
      """
      from . import QQuickPointerHandler
      if isinstance(value, (list, tuple)):
        value = QList[QQuickPointerHandler](value)
      if not isinstance(value, QList[QQuickPointerHandler]):
        raise TypeException(
            'pointerHandlers', value, QList[QQuickPointerHandler])
      #  writes the data member QList<QQuickPointerHandler *>
      #      QQuickItemPrivate::ExtraData::pointerHandlers
      self.uglySide.call(
          'ritual_set_17QQuickItemPrivate9ExtraData15pointerHandlers',
          self._valueOf(value),
      )

    @contextMenu.SET
    def _setContextMenu(self, value: QObject) -> None:
      """
      Writes Qt's data member 'QObject *
      QQuickItemPrivate::ExtraData::contextMenu'. Anything but what the
      member holds is refused with 'TypeException'.
      """
      from ..QtCore import QObject
      if not isinstance(value, (QObject, NoneType)):
        raise TypeException('contextMenu', value, QObject, NoneType)
      #  writes the data member QObject *
      #      QQuickItemPrivate::ExtraData::contextMenu
      self.uglySide.call(
          'ritual_set_17QQuickItemPrivate9ExtraData11contextMenu',
          self._addressOf(value, 'QObject'),
      )

    @layer.SET
    def _setLayer(self, value: QQuickItemLayer) -> None:
      """
      Writes Qt's data member 'QQuickItemLayer *
      QQuickItemPrivate::ExtraData::layer'. Anything but what the member
      holds is refused with 'TypeException'.
      """
      from . import QQuickItemLayer
      if not isinstance(value, (QQuickItemLayer, NoneType)):
        raise TypeException('layer', value, QQuickItemLayer, NoneType)
      #  writes the data member QQuickItemLayer *
      #      QQuickItemPrivate::ExtraData::layer
      self.uglySide.call(
          'ritual_set_17QQuickItemPrivate9ExtraData5layer',
          self._addressOf(value),
      )

    @cursor.SET
    def _setCursor(self, value: QCursor) -> None:
      """
      Writes Qt's data member 'QCursor QQuickItemPrivate::ExtraData::cursor'.
      Anything but what the member holds is refused with 'TypeException'.
      """
      from ..QtGui import QCursor
      if not isinstance(value, QCursor):
        raise TypeException('cursor', value, QCursor)
      #  writes the data member QCursor QQuickItemPrivate::ExtraData::cursor
      self.uglySide.call(
          'ritual_set_17QQuickItemPrivate9ExtraData6cursor',
          self._valueOf(value),
      )

    @userTransformOriginPoint.SET
    def _setUserTransformOriginPoint(self, value: QPointF) -> None:
      """
      Writes Qt's data member 'QPointF
      QQuickItemPrivate::ExtraData::userTransformOriginPoint'. Anything but
      what the member holds is refused with 'TypeException'.
      """
      from ..QtCore import QPointF
      if not isinstance(value, QPointF):
        raise TypeException('userTransformOriginPoint', value, QPointF)
      #  writes the data member QPointF
      #      QQuickItemPrivate::ExtraData::userTransformOriginPoint
      self.uglySide.call(
          'ritual_set_17QQuickItemPrivate9ExtraData24userTransformOriginPoi'
          'nt',
          self._valueOf(value, 'QPointF'),
      )

    @effectRefCount.SET
    def _setEffectRefCount(self, value: int) -> None:
      """
      Writes Qt's data member 'int
      QQuickItemPrivate::ExtraData::effectRefCount'. Anything but what the
      member holds is refused with 'TypeException'.
      """
      if not isinstance(value, int):
        raise TypeException('effectRefCount', value, int)
      #  writes the data member int
      #      QQuickItemPrivate::ExtraData::effectRefCount
      self.uglySide.call(
          'ritual_set_17QQuickItemPrivate9ExtraData14effectRefCount', value,
      )

    @hideRefCount.SET
    def _setHideRefCount(self, value: int) -> None:
      """
      Writes Qt's data member 'int
      QQuickItemPrivate::ExtraData::hideRefCount'. Anything but what the
      member holds is refused with 'TypeException'.
      """
      if not isinstance(value, int):
        raise TypeException('hideRefCount', value, int)
      #  writes the data member int
      #      QQuickItemPrivate::ExtraData::hideRefCount
      self.uglySide.call(
          'ritual_set_17QQuickItemPrivate9ExtraData12hideRefCount', value,
      )

    @recursiveEffectRefCount.SET
    def _setRecursiveEffectRefCount(self, value: int) -> None:
      """
      Writes Qt's data member 'int
      QQuickItemPrivate::ExtraData::recursiveEffectRefCount'. Anything but
      what the member holds is refused with 'TypeException'.
      """
      if not isinstance(value, int):
        raise TypeException('recursiveEffectRefCount', value, int)
      #  writes the data member int
      #      QQuickItemPrivate::ExtraData::recursiveEffectRefCount
      self.uglySide.call(
          'ritual_set_17QQuickItemPrivate9ExtraData23recursiveEffectRefCoun'
          't',
          value,
      )

    @maskContainsIndex.SET
    def _setMaskContainsIndex(self, value: int) -> None:
      """
      Writes Qt's data member 'int
      QQuickItemPrivate::ExtraData::maskContainsIndex'. Anything but what the
      member holds is refused with 'TypeException'.
      """
      if not isinstance(value, int):
        raise TypeException('maskContainsIndex', value, int)
      #  writes the data member int
      #      QQuickItemPrivate::ExtraData::maskContainsIndex
      self.uglySide.call(
          'ritual_set_17QQuickItemPrivate9ExtraData17maskContainsIndex',
          value,
      )

    @opacityNode.SET
    def _setOpacityNode(self, value: QSGOpacityNode) -> None:
      """
      Writes Qt's data member 'QSGOpacityNode *
      QQuickItemPrivate::ExtraData::opacityNode'. Anything but what the
      member holds is refused with 'TypeException'.
      """
      from . import QSGOpacityNode
      if not isinstance(value, (QSGOpacityNode, NoneType)):
        raise TypeException('opacityNode', value, QSGOpacityNode, NoneType)
      #  writes the data member QSGOpacityNode *
      #      QQuickItemPrivate::ExtraData::opacityNode
      self.uglySide.call(
          'ritual_set_17QQuickItemPrivate9ExtraData11opacityNode',
          self._addressOf(value),
      )

    @clipNode.SET
    def _setClipNode(self, value: QQuickDefaultClipNode) -> None:
      """
      Writes Qt's data member 'QQuickDefaultClipNode *
      QQuickItemPrivate::ExtraData::clipNode'. Anything but what the member
      holds is refused with 'TypeException'.
      """
      from . import QQuickDefaultClipNode
      if not isinstance(value, (QQuickDefaultClipNode, NoneType)):
        raise TypeException(
            'clipNode', value, QQuickDefaultClipNode, NoneType)
      #  writes the data member QQuickDefaultClipNode *
      #      QQuickItemPrivate::ExtraData::clipNode
      self.uglySide.call(
          'ritual_set_17QQuickItemPrivate9ExtraData8clipNode',
          self._addressOf(value),
      )

    @rootNode.SET
    def _setRootNode(self, value: QSGRootNode) -> None:
      """
      Writes Qt's data member 'QSGRootNode *
      QQuickItemPrivate::ExtraData::rootNode'. Anything but what the member
      holds is refused with 'TypeException'.
      """
      from . import QSGRootNode
      if not isinstance(value, (QSGRootNode, NoneType)):
        raise TypeException('rootNode', value, QSGRootNode, NoneType)
      #  writes the data member QSGRootNode *
      #      QQuickItemPrivate::ExtraData::rootNode
      self.uglySide.call(
          'ritual_set_17QQuickItemPrivate9ExtraData8rootNode',
          self._addressOf(value, 'QSGRootNode'),
      )

    @subsceneDeliveryAgent.SET
    def _setSubsceneDeliveryAgent(self, value: QQuickDeliveryAgent) -> None:
      """
      Writes Qt's data member 'QQuickDeliveryAgent *
      QQuickItemPrivate::ExtraData::subsceneDeliveryAgent'. Anything but what
      the member holds is refused with 'TypeException'.
      """
      from . import QQuickDeliveryAgent
      if not isinstance(value, (QQuickDeliveryAgent, NoneType)):
        raise TypeException(
            'subsceneDeliveryAgent', value, QQuickDeliveryAgent, NoneType)
      #  writes the data member QQuickDeliveryAgent *
      #      QQuickItemPrivate::ExtraData::subsceneDeliveryAgent
      self.uglySide.call(
          'ritual_set_17QQuickItemPrivate9ExtraData21subsceneDeliveryAgent',
          self._addressOf(value),
      )

    @resourcesList.SET
    def _setResourcesList(self, value: QList[QObject]) -> None:
      """
      Writes Qt's data member 'QObjectList
      QQuickItemPrivate::ExtraData::resourcesList'. Anything but what the
      member holds is refused with 'TypeException'.
      """
      from ..QtCore import QObject
      if isinstance(value, (list, tuple)):
        value = QList[QObject](value)
      if not isinstance(value, QList[QObject]):
        raise TypeException('resourcesList', value, QList[QObject])
      #  writes the data member QObjectList
      #      QQuickItemPrivate::ExtraData::resourcesList
      self.uglySide.call(
          'ritual_set_17QQuickItemPrivate9ExtraData13resourcesList',
          self._valueOf(value),
      )

    @acceptedMouseButtons.SET
    def _setAcceptedMouseButtons(self, value: Qt.MouseButtons) -> None:
      """
      Writes Qt's data member 'Qt::MouseButtons
      QQuickItemPrivate::ExtraData::acceptedMouseButtons'. Anything but what
      the member holds is refused with 'TypeException'.
      """
      if not isinstance(value, Qt.MouseButtons):
        raise TypeException('acceptedMouseButtons', value, Qt.MouseButtons)
      #  writes the data member Qt::MouseButtons
      #      QQuickItemPrivate::ExtraData::acceptedMouseButtons
      self.uglySide.call(
          'ritual_set_17QQuickItemPrivate9ExtraData20acceptedMouseButtons',
          value.value,
      )

    @acceptedMouseButtonsWithoutHandlers.SET
    def _setAcceptedMouseButtonsWithoutHandlers(
        self,
        value: Qt.MouseButtons,
    ) -> None:
      """
      Writes Qt's data member 'Qt::MouseButtons
      QQuickItemPrivate::ExtraData::acceptedMouseButtonsWithoutHandlers'.
      Anything but what the member holds is refused with 'TypeException'.
      """
      if not isinstance(value, Qt.MouseButtons):
        raise TypeException(
            'acceptedMouseButtonsWithoutHandlers', value, Qt.MouseButtons)
      #  writes the data member Qt::MouseButtons
      #      QQuickItemPrivate::ExtraData::
      #      acceptedMouseButtonsWithoutHandlers
      self.uglySide.call(
          'ritual_set_17QQuickItemPrivate9ExtraData35acceptedMouseButtonsWi'
          'thoutHandlers',
          value.value,
      )

    @origin.SET
    def _setOrigin(self, value: int) -> None:
      """
      Writes Qt's data member 'uint QQuickItemPrivate::ExtraData::origin'.
      Anything but what the member holds is refused with 'TypeException'.
      """
      if not isinstance(value, int):
        raise TypeException('origin', value, int)
      #  writes the data member uint QQuickItemPrivate::ExtraData::origin
      self.uglySide.call(
          'ritual_set_17QQuickItemPrivate9ExtraData6origin', value,
      )

    @transparentForPositioner.SET
    def _setTransparentForPositioner(self, value: int) -> None:
      """
      Writes Qt's data member 'uint
      QQuickItemPrivate::ExtraData::transparentForPositioner'. Anything but
      what the member holds is refused with 'TypeException'.
      """
      if not isinstance(value, int):
        raise TypeException('transparentForPositioner', value, int)
      #  writes the data member uint
      #      QQuickItemPrivate::ExtraData::transparentForPositioner
      self.uglySide.call(
          'ritual_set_17QQuickItemPrivate9ExtraData24transparentForPosition'
          'er',
          value,
      )

    @mutabilityGroup.SET
    def _setMutabilityGroup(self, value: int) -> None:
      """
      Writes Qt's data member 'uint
      QQuickItemPrivate::ExtraData::mutabilityGroup'. Anything but what the
      member holds is refused with 'TypeException'.
      """
      if not isinstance(value, int):
        raise TypeException('mutabilityGroup', value, int)
      #  writes the data member uint
      #      QQuickItemPrivate::ExtraData::mutabilityGroup
      self.uglySide.call(
          'ritual_set_17QQuickItemPrivate9ExtraData15mutabilityGroup', value,
      )

    @mutabilityGroupSet.SET
    def _setMutabilityGroupSet(self, value: int) -> None:
      """
      Writes Qt's data member 'uint
      QQuickItemPrivate::ExtraData::mutabilityGroupSet'. Anything but what
      the member holds is refused with 'TypeException'.
      """
      if not isinstance(value, int):
        raise TypeException('mutabilityGroupSet', value, int)
      #  writes the data member uint
      #      QQuickItemPrivate::ExtraData::mutabilityGroupSet
      self.uglySide.call(
          'ritual_set_17QQuickItemPrivate9ExtraData18mutabilityGroupSet',
          value,
      )

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    def __copy__(self) -> ExtraData:
      """
      Gives a new QQuickItemPrivate::ExtraData made by Qt's copy constructor:
      a C++ QQuickItemPrivate::ExtraData of its own, which Python owns,
      holding what this one holds.
      """
      return QQuickItemPrivate.ExtraData(self)

    def __deepcopy__(self, memo: dict) -> ExtraData:
      """As '__copy__': C++ copies a QQuickItemPrivate::ExtraData whole."""
      return QQuickItemPrivate.ExtraData(self)

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @overload()
    def __init__(self) -> None:
      """
      Notes what was given, for Qt's
      'QQuickItemPrivate::ExtraData::ExtraData()', which is called at the
      first use.

      Qt's own words:
      https://doc.qt.io/qt-6/qquickitemprivate-extradata.html#ExtraData
      """
      #  QQuickItemPrivate::ExtraData::ExtraData()
      self._noteCreation(
          QQuickItemPrivate.ExtraData, lambda: Rituals.callFrom(
              'QtQuick', 'ritual_ZN17QQuickItemPrivate9ExtraDataC1Ev',
          ))

    @overload(THIS)
    def __init__(self, other: QQuickItemPrivate.ExtraData) -> None:
      """
      Notes what was given, for Qt's
      'QQuickItemPrivate::ExtraData::ExtraData(const
      QQuickItemPrivate::ExtraData &other)', which is called at the first
      use.

      Qt's own words:
      https://doc.qt.io/qt-6/qquickitemprivate-extradata.html#ExtraData

      Parameters
      ----------

      other : QQuickItemPrivate.ExtraData
        Passed on as a value: Qt reads the C++ QQuickItemPrivate::ExtraData,
        which stays Python's own.
      """
      #  QQuickItemPrivate::ExtraData::ExtraData(const
      #      QQuickItemPrivate::ExtraData &other)
      self._noteCreation(
          QQuickItemPrivate.ExtraData, lambda: Rituals.callFrom(
              'QtQuick', 'ritual_ZN17QQuickItemPrivate9ExtraDataC1ERKS0_',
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
  @overload(QQuickItem)
  @overload(NoneType)
  def get(item: Optional[QQuickItem]) -> Optional[QQuickItemPrivate]:
    """
    Calls Qt's 'QQuickItemPrivate *QQuickItemPrivate::get(QQuickItem *item)'.

    Qt's own words: https://doc.qt.io/qt-6/qquickitemprivate.html#get

    Parameters
    ----------

    item : Optional[QQuickItem]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    Returns
    -------

    Optional[QQuickItemPrivate]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QQuickItemPrivate *QQuickItemPrivate::get(QQuickItem *item)
    address = Rituals.callFrom(
        'QtQuick', 'ritual_ZN17QQuickItemPrivate3getEP10QQuickItem',
        CuteMixin._addressOf(item),
    )
    return QQuickItemPrivate._cuteAt(address)

  @staticmethod
  @overload(int, QObject)
  @overload(int, NoneType)
  @overload(NoneType, QObject)
  @overload(NoneType, NoneType)
  def data_append(prop: Optional[int], o: Optional[QObject]) -> None:
    """
    Calls Qt's 'void QQuickItemPrivate::data_append(QQmlListProperty<QObject>
    *a0, QObject *a1)'.

    Qt's own words: https://doc.qt.io/qt-6/qquickitemprivate.html#data_append

    Parameters
    ----------

    prop : Optional[int]
      The address of a 'QQmlListProperty<QObject>', which no cute class
      stands for, as a number: an int, passed on as it is. None is passed on
      as no address.

    o : Optional[QObject]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QQuickItemPrivate::data_append(QQmlListProperty<QObject> *a0,
    #      QObject *a1)
    Rituals.callFrom(
        'QtQuick',
        'ritual_ZN17QQuickItemPrivate11data_appendEP16QQmlListPropertyI7QOb'
        'jectEPS1_',
        prop, CuteMixin._addressOf(o, 'QObject'),
    )

  @staticmethod
  @overload(int)
  @overload(NoneType)
  def data_count(property: Optional[int]) -> int:
    """
    Calls Qt's 'qsizetype
    QQuickItemPrivate::data_count(QQmlListProperty<QObject> *a0)'.

    Qt's own words: https://doc.qt.io/qt-6/qquickitemprivate.html#data_count

    Parameters
    ----------

    property : Optional[int]
      The address of a 'QQmlListProperty<QObject>', which no cute class
      stands for, as a number: an int, passed on as it is. None is passed on
      as no address.
    """
    #  qsizetype QQuickItemPrivate::data_count(QQmlListProperty<QObject> *a0)
    return Rituals.callFrom(
        'QtQuick',
        'ritual_ZN17QQuickItemPrivate10data_countEP16QQmlListPropertyI7QObj'
        'ectE',
        property,
    )

  @staticmethod
  @overload(int, int)
  @overload(NoneType, int)
  def data_at(property: Optional[int], i: int) -> Optional[QObject]:
    """
    Calls Qt's 'QObject *QQuickItemPrivate::data_at(QQmlListProperty<QObject>
    *a0, qsizetype a1)'.

    Qt's own words: https://doc.qt.io/qt-6/qquickitemprivate.html#data_at

    Parameters
    ----------

    property : Optional[int]
      The address of a 'QQmlListProperty<QObject>', which no cute class
      stands for, as a number: an int, passed on as it is. None is passed on
      as no address.

    i : int
      Passed on as it is.

    Returns
    -------

    Optional[QObject]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QObject *QQuickItemPrivate::data_at(QQmlListProperty<QObject> *a0,
    #      qsizetype a1)
    address = Rituals.callFrom(
        'QtQuick',
        'ritual_ZN17QQuickItemPrivate7data_atEP16QQmlListPropertyI7QObjectE'
        'x',
        property, i,
    )
    from ..QtCore import QObject
    return QObject._cuteAt(address)

  @staticmethod
  @overload(int)
  @overload(NoneType)
  def data_clear(property: Optional[int]) -> None:
    """
    Calls Qt's 'void QQuickItemPrivate::data_clear(QQmlListProperty<QObject>
    *a0)'.

    Qt's own words: https://doc.qt.io/qt-6/qquickitemprivate.html#data_clear

    Parameters
    ----------

    property : Optional[int]
      The address of a 'QQmlListProperty<QObject>', which no cute class
      stands for, as a number: an int, passed on as it is. None is passed on
      as no address.
    """
    #  void QQuickItemPrivate::data_clear(QQmlListProperty<QObject> *a0)
    Rituals.callFrom(
        'QtQuick',
        'ritual_ZN17QQuickItemPrivate10data_clearEP16QQmlListPropertyI7QObj'
        'ectE',
        property,
    )

  @staticmethod
  @overload(int)
  @overload(NoneType)
  def data_removeLast(property: Optional[int]) -> None:
    """
    Calls Qt's 'void
    QQuickItemPrivate::data_removeLast(QQmlListProperty<QObject> *a0)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickitemprivate.html#data_removeLast

    Parameters
    ----------

    property : Optional[int]
      The address of a 'QQmlListProperty<QObject>', which no cute class
      stands for, as a number: an int, passed on as it is. None is passed on
      as no address.
    """
    #  void QQuickItemPrivate::data_removeLast(QQmlListProperty<QObject> *a0)
    Rituals.callFrom(
        'QtQuick',
        'ritual_ZN17QQuickItemPrivate15data_removeLastEP16QQmlListPropertyI'
        '7QObjectE',
        property,
    )

  @staticmethod
  @overload(int, int)
  @overload(NoneType, int)
  def resources_at(prop: Optional[int], index: int) -> Optional[QObject]:
    """
    Calls Qt's 'QObject
    *QQuickItemPrivate::resources_at(QQmlListProperty<QObject> *a0, qsizetype
    a1)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickitemprivate.html#resources_at

    Parameters
    ----------

    prop : Optional[int]
      The address of a 'QQmlListProperty<QObject>', which no cute class
      stands for, as a number: an int, passed on as it is. None is passed on
      as no address.

    index : int
      Passed on as it is.

    Returns
    -------

    Optional[QObject]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QObject *QQuickItemPrivate::resources_at(QQmlListProperty<QObject>
    #      *a0, qsizetype a1)
    address = Rituals.callFrom(
        'QtQuick',
        'ritual_ZN17QQuickItemPrivate12resources_atEP16QQmlListPropertyI7QO'
        'bjectEx',
        prop, index,
    )
    from ..QtCore import QObject
    return QObject._cuteAt(address)

  @staticmethod
  @overload(int, QObject)
  @overload(int, NoneType)
  @overload(NoneType, QObject)
  @overload(NoneType, NoneType)
  def resources_append(
      prop: Optional[int],
      object: Optional[QObject],
  ) -> None:
    """
    Calls Qt's 'void
    QQuickItemPrivate::resources_append(QQmlListProperty<QObject> *a0,
    QObject *a1)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickitemprivate.html#resources_append

    Parameters
    ----------

    prop : Optional[int]
      The address of a 'QQmlListProperty<QObject>', which no cute class
      stands for, as a number: an int, passed on as it is. None is passed on
      as no address.

    object : Optional[QObject]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QQuickItemPrivate::resources_append(QQmlListProperty<QObject>
    #      *a0, QObject *a1)
    Rituals.callFrom(
        'QtQuick',
        'ritual_ZN17QQuickItemPrivate16resources_appendEP16QQmlListProperty'
        'I7QObjectEPS1_',
        prop, CuteMixin._addressOf(object, 'QObject'),
    )

  @staticmethod
  @overload(int)
  @overload(NoneType)
  def resources_count(prop: Optional[int]) -> int:
    """
    Calls Qt's 'qsizetype
    QQuickItemPrivate::resources_count(QQmlListProperty<QObject> *a0)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickitemprivate.html#resources_count

    Parameters
    ----------

    prop : Optional[int]
      The address of a 'QQmlListProperty<QObject>', which no cute class
      stands for, as a number: an int, passed on as it is. None is passed on
      as no address.
    """
    #  qsizetype QQuickItemPrivate::resources_count(QQmlListProperty<QObject>
    #      *a0)
    return Rituals.callFrom(
        'QtQuick',
        'ritual_ZN17QQuickItemPrivate15resources_countEP16QQmlListPropertyI'
        '7QObjectE',
        prop,
    )

  @staticmethod
  @overload(int)
  @overload(NoneType)
  def resources_clear(prop: Optional[int]) -> None:
    """
    Calls Qt's 'void
    QQuickItemPrivate::resources_clear(QQmlListProperty<QObject> *a0)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickitemprivate.html#resources_clear

    Parameters
    ----------

    prop : Optional[int]
      The address of a 'QQmlListProperty<QObject>', which no cute class
      stands for, as a number: an int, passed on as it is. None is passed on
      as no address.
    """
    #  void QQuickItemPrivate::resources_clear(QQmlListProperty<QObject> *a0)
    Rituals.callFrom(
        'QtQuick',
        'ritual_ZN17QQuickItemPrivate15resources_clearEP16QQmlListPropertyI'
        '7QObjectE',
        prop,
    )

  @staticmethod
  @overload(int)
  @overload(NoneType)
  def resources_removeLast(prop: Optional[int]) -> None:
    """
    Calls Qt's 'void
    QQuickItemPrivate::resources_removeLast(QQmlListProperty<QObject> *a0)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickitemprivate.html#resources_removeLast

    Parameters
    ----------

    prop : Optional[int]
      The address of a 'QQmlListProperty<QObject>', which no cute class
      stands for, as a number: an int, passed on as it is. None is passed on
      as no address.
    """
    #  void QQuickItemPrivate::resources_removeLast(QQmlListProperty<QObject>
    #      *a0)
    Rituals.callFrom(
        'QtQuick',
        'ritual_ZN17QQuickItemPrivate20resources_removeLastEP16QQmlListProp'
        'ertyI7QObjectE',
        prop,
    )

  @staticmethod
  @overload(int, QQuickItem)
  @overload(int, NoneType)
  @overload(NoneType, QQuickItem)
  @overload(NoneType, NoneType)
  def children_append(prop: Optional[int], o: Optional[QQuickItem]) -> None:
    """
    Calls Qt's 'void
    QQuickItemPrivate::children_append(QQmlListProperty<QQuickItem> *a0,
    QQuickItem *a1)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickitemprivate.html#children_append

    Parameters
    ----------

    prop : Optional[int]
      The address of a 'QQmlListProperty<QQuickItem>', which no cute class
      stands for, as a number: an int, passed on as it is. None is passed on
      as no address.

    o : Optional[QQuickItem]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QQuickItemPrivate::children_append(QQmlListProperty<QQuickItem>
    #      *a0, QQuickItem *a1)
    Rituals.callFrom(
        'QtQuick',
        'ritual_ZN17QQuickItemPrivate15children_appendEP16QQmlListPropertyI'
        '10QQuickItemEPS1_',
        prop, CuteMixin._addressOf(o),
    )

  @staticmethod
  @overload(int)
  @overload(NoneType)
  def children_count(prop: Optional[int]) -> int:
    """
    Calls Qt's 'qsizetype
    QQuickItemPrivate::children_count(QQmlListProperty<QQuickItem> *a0)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickitemprivate.html#children_count

    Parameters
    ----------

    prop : Optional[int]
      The address of a 'QQmlListProperty<QQuickItem>', which no cute class
      stands for, as a number: an int, passed on as it is. None is passed on
      as no address.
    """
    #  qsizetype
    #      QQuickItemPrivate::children_count(QQmlListProperty<QQuickItem>
    #      *a0)
    return Rituals.callFrom(
        'QtQuick',
        'ritual_ZN17QQuickItemPrivate14children_countEP16QQmlListPropertyI1'
        '0QQuickItemE',
        prop,
    )

  @staticmethod
  @overload(int, int)
  @overload(NoneType, int)
  def children_at(prop: Optional[int], index: int) -> Optional[QQuickItem]:
    """
    Calls Qt's 'QQuickItem
    *QQuickItemPrivate::children_at(QQmlListProperty<QQuickItem> *a0,
    qsizetype a1)'.

    Qt's own words: https://doc.qt.io/qt-6/qquickitemprivate.html#children_at

    Parameters
    ----------

    prop : Optional[int]
      The address of a 'QQmlListProperty<QQuickItem>', which no cute class
      stands for, as a number: an int, passed on as it is. None is passed on
      as no address.

    index : int
      Passed on as it is.

    Returns
    -------

    Optional[QQuickItem]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QQuickItem
    #      *QQuickItemPrivate::children_at(QQmlListProperty<QQuickItem> *a0,
    #      qsizetype a1)
    address = Rituals.callFrom(
        'QtQuick',
        'ritual_ZN17QQuickItemPrivate11children_atEP16QQmlListPropertyI10QQ'
        'uickItemEx',
        prop, index,
    )
    return QQuickItem._cuteAt(address)

  @staticmethod
  @overload(int)
  @overload(NoneType)
  def children_clear(prop: Optional[int]) -> None:
    """
    Calls Qt's 'void
    QQuickItemPrivate::children_clear(QQmlListProperty<QQuickItem> *a0)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickitemprivate.html#children_clear

    Parameters
    ----------

    prop : Optional[int]
      The address of a 'QQmlListProperty<QQuickItem>', which no cute class
      stands for, as a number: an int, passed on as it is. None is passed on
      as no address.
    """
    #  void QQuickItemPrivate::children_clear(QQmlListProperty<QQuickItem>
    #      *a0)
    Rituals.callFrom(
        'QtQuick',
        'ritual_ZN17QQuickItemPrivate14children_clearEP16QQmlListPropertyI1'
        '0QQuickItemE',
        prop,
    )

  @staticmethod
  @overload(int)
  @overload(NoneType)
  def children_removeLast(prop: Optional[int]) -> None:
    """
    Calls Qt's 'void
    QQuickItemPrivate::children_removeLast(QQmlListProperty<QQuickItem>
    *a0)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickitemprivate.html#children_removeLast

    Parameters
    ----------

    prop : Optional[int]
      The address of a 'QQmlListProperty<QQuickItem>', which no cute class
      stands for, as a number: an int, passed on as it is. None is passed on
      as no address.
    """
    #  void QQuickItemPrivate::children_removeLast(
    #      QQmlListProperty<QQuickItem> *a0)
    Rituals.callFrom(
        'QtQuick',
        'ritual_ZN17QQuickItemPrivate19children_removeLastEP16QQmlListPrope'
        'rtyI10QQuickItemE',
        prop,
    )

  @staticmethod
  @overload(int)
  @overload(NoneType)
  def visibleChildren_count(prop: Optional[int]) -> int:
    """
    Calls Qt's 'qsizetype
    QQuickItemPrivate::visibleChildren_count(QQmlListProperty<QQuickItem>
    *prop)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickitemprivate.html#visibleChildren_count

    Parameters
    ----------

    prop : Optional[int]
      The address of a 'QQmlListProperty<QQuickItem>', which no cute class
      stands for, as a number: an int, passed on as it is. None is passed on
      as no address.
    """
    #  qsizetype QQuickItemPrivate::visibleChildren_count(
    #      QQmlListProperty<QQuickItem> *prop)
    return Rituals.callFrom(
        'QtQuick',
        'ritual_ZN17QQuickItemPrivate21visibleChildren_countEP16QQmlListPro'
        'pertyI10QQuickItemE',
        prop,
    )

  @staticmethod
  @overload(int, int)
  @overload(NoneType, int)
  def visibleChildren_at(
      prop: Optional[int],
      index: int,
  ) -> Optional[QQuickItem]:
    """
    Calls Qt's 'QQuickItem
    *QQuickItemPrivate::visibleChildren_at(QQmlListProperty<QQuickItem>
    *prop, qsizetype index)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickitemprivate.html#visibleChildren_at

    Parameters
    ----------

    prop : Optional[int]
      The address of a 'QQmlListProperty<QQuickItem>', which no cute class
      stands for, as a number: an int, passed on as it is. None is passed on
      as no address.

    index : int
      Passed on as it is.

    Returns
    -------

    Optional[QQuickItem]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QQuickItem *QQuickItemPrivate::visibleChildren_at(
    #      QQmlListProperty<QQuickItem> *prop, qsizetype index)
    address = Rituals.callFrom(
        'QtQuick',
        'ritual_ZN17QQuickItemPrivate18visibleChildren_atEP16QQmlListProper'
        'tyI10QQuickItemEx',
        prop, index,
    )
    return QQuickItem._cuteAt(address)

  @staticmethod
  @overload(int)
  @overload(NoneType)
  def transform_count(list: Optional[int]) -> int:
    """
    Calls Qt's 'qsizetype
    QQuickItemPrivate::transform_count(QQmlListProperty<QQuickTransform>
    *list)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickitemprivate.html#transform_count

    Parameters
    ----------

    list : Optional[int]
      The address of a 'QQmlListProperty<QQuickTransform>', which no cute
      class stands for, as a number: an int, passed on as it is. None is
      passed on as no address.
    """
    #  qsizetype QQuickItemPrivate::transform_count(
    #      QQmlListProperty<QQuickTransform> *list)
    return Rituals.callFrom(
        'QtQuick',
        'ritual_ZN17QQuickItemPrivate15transform_countEP16QQmlListPropertyI'
        '15QQuickTransformE',
        list,
    )

  @staticmethod
  @overload(int, QQuickTransform)
  @overload(int, NoneType)
  @overload(NoneType, QQuickTransform)
  @overload(NoneType, NoneType)
  def transform_append(
      list: Optional[int],
      transform: Optional[QQuickTransform],
  ) -> None:
    """
    Calls Qt's 'void
    QQuickItemPrivate::transform_append(QQmlListProperty<QQuickTransform>
    *list, QQuickTransform *a1)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickitemprivate.html#transform_append

    Parameters
    ----------

    list : Optional[int]
      The address of a 'QQmlListProperty<QQuickTransform>', which no cute
      class stands for, as a number: an int, passed on as it is. None is
      passed on as no address.

    transform : Optional[QQuickTransform]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QQuickItemPrivate::transform_append(
    #      QQmlListProperty<QQuickTransform> *list, QQuickTransform *a1)
    Rituals.callFrom(
        'QtQuick',
        'ritual_ZN17QQuickItemPrivate16transform_appendEP16QQmlListProperty'
        'I15QQuickTransformEPS1_',
        list, CuteMixin._addressOf(transform),
    )

  @staticmethod
  @overload(int, int)
  @overload(NoneType, int)
  def transform_at(
      list: Optional[int],
      idx: int,
  ) -> Optional[QQuickTransform]:
    """
    Calls Qt's 'QQuickTransform
    *QQuickItemPrivate::transform_at(QQmlListProperty<QQuickTransform> *list,
    qsizetype a1)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickitemprivate.html#transform_at

    Parameters
    ----------

    list : Optional[int]
      The address of a 'QQmlListProperty<QQuickTransform>', which no cute
      class stands for, as a number: an int, passed on as it is. None is
      passed on as no address.

    idx : int
      Passed on as it is.

    Returns
    -------

    Optional[QQuickTransform]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QQuickTransform
    #      *QQuickItemPrivate::transform_at(QQmlListProperty<QQuickTransform>
    #      *list, qsizetype a1)
    address = Rituals.callFrom(
        'QtQuick',
        'ritual_ZN17QQuickItemPrivate12transform_atEP16QQmlListPropertyI15Q'
        'QuickTransformEx',
        list, idx,
    )
    from . import QQuickTransform
    return QQuickTransform._cuteAt(address)

  @staticmethod
  @overload(int)
  @overload(NoneType)
  def transform_clear(list: Optional[int]) -> None:
    """
    Calls Qt's 'void
    QQuickItemPrivate::transform_clear(QQmlListProperty<QQuickTransform>
    *list)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickitemprivate.html#transform_clear

    Parameters
    ----------

    list : Optional[int]
      The address of a 'QQmlListProperty<QQuickTransform>', which no cute
      class stands for, as a number: an int, passed on as it is. None is
      passed on as no address.
    """
    #  void QQuickItemPrivate::transform_clear(
    #      QQmlListProperty<QQuickTransform> *list)
    Rituals.callFrom(
        'QtQuick',
        'ritual_ZN17QQuickItemPrivate15transform_clearEP16QQmlListPropertyI'
        '15QQuickTransformE',
        list,
    )

  @staticmethod
  @overload(QQuickItem, bool)
  @overload(NoneType, bool)
  def focusNextPrev(item: Optional[QQuickItem], forward: bool) -> bool:
    """
    Calls Qt's 'bool QQuickItemPrivate::focusNextPrev(QQuickItem *item, bool
    forward)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickitemprivate.html#focusNextPrev

    Parameters
    ----------

    item : Optional[QQuickItem]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    forward : bool
      Passed on as it is.
    """
    #  bool QQuickItemPrivate::focusNextPrev(QQuickItem *item, bool forward)
    return Rituals.callFrom(
        'QtQuick',
        'ritual_ZN17QQuickItemPrivate13focusNextPrevEP10QQuickItemb',
        CuteMixin._addressOf(item), forward,
    )

  @staticmethod
  @overload(QQuickItem, int)
  @overload(NoneType, int)
  def nextTabChildItem(
      item: Optional[QQuickItem],
      start: int,
  ) -> Optional[QQuickItem]:
    """
    Calls Qt's 'QQuickItem *QQuickItemPrivate::nextTabChildItem(const
    QQuickItem *item, int start)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickitemprivate.html#nextTabChildItem

    Parameters
    ----------

    item : Optional[QQuickItem]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    start : int
      Passed on as it is.

    Returns
    -------

    Optional[QQuickItem]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QQuickItem *QQuickItemPrivate::nextTabChildItem(const QQuickItem
    #      *item, int start)
    address = Rituals.callFrom(
        'QtQuick',
        'ritual_ZN17QQuickItemPrivate16nextTabChildItemEPK10QQuickItemi',
        CuteMixin._addressOf(item), start,
    )
    return QQuickItem._cuteAt(address)

  @staticmethod
  @overload(QQuickItem, int)
  @overload(NoneType, int)
  def prevTabChildItem(
      item: Optional[QQuickItem],
      start: int,
  ) -> Optional[QQuickItem]:
    """
    Calls Qt's 'QQuickItem *QQuickItemPrivate::prevTabChildItem(const
    QQuickItem *item, int start)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickitemprivate.html#prevTabChildItem

    Parameters
    ----------

    item : Optional[QQuickItem]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    start : int
      Passed on as it is.

    Returns
    -------

    Optional[QQuickItem]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QQuickItem *QQuickItemPrivate::prevTabChildItem(const QQuickItem
    #      *item, int start)
    address = Rituals.callFrom(
        'QtQuick',
        'ritual_ZN17QQuickItemPrivate16prevTabChildItemEPK10QQuickItemi',
        CuteMixin._addressOf(item), start,
    )
    return QQuickItem._cuteAt(address)

  @staticmethod
  @overload(QQuickItem, bool)
  @overload(NoneType, bool)
  @overload(QQuickItem, bool, bool)
  @overload(NoneType, bool, bool)
  def nextPrevItemInTabFocusChain(
      item: Optional[QQuickItem],
      forward: bool,
      wrap: bool = True,
  ) -> Optional[QQuickItem]:
    """
    Calls Qt's 'QQuickItem
    *QQuickItemPrivate::nextPrevItemInTabFocusChain(QQuickItem *item, bool
    forward, bool wrap)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickitemprivate.html#nextPrevItemInTabFocusChain

    Parameters
    ----------

    item : Optional[QQuickItem]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    forward : bool
      Passed on as it is.

    wrap : bool
      Passed on as it is. May be left out, as in Qt: it is then True.

    Returns
    -------

    Optional[QQuickItem]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QQuickItem *QQuickItemPrivate::nextPrevItemInTabFocusChain(QQuickItem
    #      *item, bool forward, bool wrap)
    address = Rituals.callFrom(
        'QtQuick',
        'ritual_ZN17QQuickItemPrivate27nextPrevItemInTabFocusChainEP10QQuic'
        'kItembb',
        CuteMixin._addressOf(item), forward, wrap,
    )
    return QQuickItem._cuteAt(address)

  @staticmethod
  @overload(QQuickItem)
  @overload(NoneType)
  def canAcceptTabFocus(item: Optional[QQuickItem]) -> bool:
    """
    Calls Qt's 'bool QQuickItemPrivate::canAcceptTabFocus(QQuickItem *item)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickitemprivate.html#canAcceptTabFocus

    Parameters
    ----------

    item : Optional[QQuickItem]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  bool QQuickItemPrivate::canAcceptTabFocus(QQuickItem *item)
    return Rituals.callFrom(
        'QtQuick',
        'ritual_ZN17QQuickItemPrivate17canAcceptTabFocusEP10QQuickItem',
        CuteMixin._addressOf(item),
    )

  @staticmethod
  def _qt_property_x_offset() -> int:
    """
    Calls Qt's 'size_t QQuickItemPrivate::_qt_property_x_offset()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickitemprivate.html#_qt_property_x_offset
    """
    #  size_t QQuickItemPrivate::_qt_property_x_offset()
    return Rituals.callFrom(
        'QtQuick', 'ritual_ZN17QQuickItemPrivate21_qt_property_x_offsetEv',
    )

  @staticmethod
  def _qt_property_y_offset() -> int:
    """
    Calls Qt's 'size_t QQuickItemPrivate::_qt_property_y_offset()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickitemprivate.html#_qt_property_y_offset
    """
    #  size_t QQuickItemPrivate::_qt_property_y_offset()
    return Rituals.callFrom(
        'QtQuick', 'ritual_ZN17QQuickItemPrivate21_qt_property_y_offsetEv',
    )

  @staticmethod
  def _qt_property_width_offset() -> int:
    """
    Calls Qt's 'size_t QQuickItemPrivate::_qt_property_width_offset()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickitemprivate.html#_qt_property_width_offset
    """
    #  size_t QQuickItemPrivate::_qt_property_width_offset()
    return Rituals.callFrom(
        'QtQuick',
        'ritual_ZN17QQuickItemPrivate25_qt_property_width_offsetEv',
    )

  @staticmethod
  def _qt_property_height_offset() -> int:
    """
    Calls Qt's 'size_t QQuickItemPrivate::_qt_property_height_offset()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickitemprivate.html#_qt_property_height_offset
    """
    #  size_t QQuickItemPrivate::_qt_property_height_offset()
    return Rituals.callFrom(
        'QtQuick',
        'ritual_ZN17QQuickItemPrivate26_qt_property_height_offsetEv',
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QQuickItemPrivate'

  #  A C++ QQuickItemPrivate Python makes is of a Cute++ class, in which
  #  Python can take functions over. This ritual hands one over; see
  #  'CuteMixin._takeOver'.
  __take_ritual__ = 'ritual_take_QQuickItemPrivate'

  #  The functions Qt calls itself that QQuickItemPrivate is the first to
  #  declare. A class of a program built on it can write one anew, and Qt
  #  then calls that. For each name: the key C++ knows the function by, what
  #  it gives, and what it takes.
  __virtual_functions__ = {
      'addPointerHandler': (
          ('_ZN17QQuickItemPrivate17addPointerHandlerEP20QQuickPointerHandl'
           'er',
           ('nothing', 'nothing', ''),
           (
               ('address', 'address', 'QtQuick:QQuickPointerHandler'),
           )),
      ),
      'removePointerHandler': (
          ('_ZN17QQuickItemPrivate20removePointerHandlerEP20QQuickPointerHa'
           'ndler',
           ('nothing', 'nothing', ''),
           (
               ('address', 'address', 'QtQuick:QQuickPointerHandler'),
           )),
      ),
      'attachedPropertyPropagator_parent': (
          ('_ZN17QQuickItemPrivate33attachedPropertyPropagator_parentEPK11Q'
           'MetaObject',
           ('address', 'address',
            'QtQuick:QtPrivate.QQuickAttachedPropertyPropagator'),
           (
               ('address', 'address', 'QtCore:QMetaObject'),
           )),
      ),
      'registerAsContainmentMask': (
          ('_ZN17QQuickItemPrivate25registerAsContainmentMaskEP10QQuickItem'
           'b',
           ('nothing', 'nothing', ''),
           (
               ('address', 'address', 'QtQuick:QQuickItem'),
               ('bool', 'number', ''),
           )),
      ),
      'setLastFocusChangeReason': (
          ('_ZN17QQuickItemPrivate24setLastFocusChangeReasonEN2Qt11FocusRea'
           'sonE',
           ('bool', 'number', ''),
           (
               ('int', 'enum', 'QtCore:Qt.FocusReason'),
           )),
      ),
      'getImplicitWidth': (
          ('_ZNK17QQuickItemPrivate16getImplicitWidthEv',
           ('double', 'number', ''),
           ()),
      ),
      'getImplicitHeight': (
          ('_ZNK17QQuickItemPrivate17getImplicitHeightEv',
           ('double', 'number', ''),
           ()),
      ),
      'implicitWidthChanged': (
          ('_ZN17QQuickItemPrivate20implicitWidthChangedEv',
           ('nothing', 'nothing', ''),
           ()),
      ),
      'implicitHeightChanged': (
          ('_ZN17QQuickItemPrivate21implicitHeightChangedEv',
           ('nothing', 'nothing', ''),
           ()),
      ),
      'accessibleRole': (
          ('_ZNK17QQuickItemPrivate14accessibleRoleEv',
           ('int', 'enum', 'QtGui:QAccessible.Role'),
           ()),
      ),
      'transformChanged': (
          ('_ZN17QQuickItemPrivate16transformChangedEP10QQuickItem',
           ('bool', 'number', ''),
           (
               ('address', 'address', 'QtQuick:QQuickItem'),
           )),
      ),
      'handlePointerEvent': (
          ('_ZN17QQuickItemPrivate18handlePointerEventEP13QPointerEventb',
           ('bool', 'number', ''),
           (
               ('address', 'address', 'QtGui:QPointerEvent'),
               ('bool', 'number', ''),
           )),
      ),
      'handleContextMenuEvent': (
          ('_ZN17QQuickItemPrivate22handleContextMenuEventEP17QContextMenuE'
           'vent',
           ('bool', 'number', ''),
           (
               ('address', 'address', 'QtGui:QContextMenuEvent'),
           )),
      ),
      'setVisible': (
          ('_ZN17QQuickItemPrivate10setVisibleEb',
           ('nothing', 'nothing', ''),
           (
               ('bool', 'number', ''),
           )),
      ),
      'createTransformNode': (
          ('_ZN17QQuickItemPrivate19createTransformNodeEv',
           ('address', 'address', 'QtQuick:QSGTransformNode'),
           ()),
      ),
      'mirrorChange': (
          ('_ZN17QQuickItemPrivate12mirrorChangeEv',
           ('nothing', 'nothing', ''),
           ()),
      ),
      'updatePolish': (
          ('_ZN17QQuickItemPrivate12updatePolishEv',
           ('nothing', 'nothing', ''),
           ()),
      ),
      'dumpItemTree': (
          ('_ZNK17QQuickItemPrivate12dumpItemTreeEi',
           ('nothing', 'nothing', ''),
           (
               ('int', 'number', ''),
           )),
      ),
  }

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QQuickItemPrivate, each read and written by
  #  rituals of its own. A member that is a value of a class is read in
  #  place: what reading it gives stands for the member itself, so a change
  #  made through it changes this object, as in C++. One that cannot be
  #  changed has no function writing it, and writing it is refused.
  _anchors = Field()
  changeListeners = Field()
  _stateGroup = Field()
  flags = Field()
  widthValidFlag = Field()
  heightValidFlag = Field()
  componentComplete = Field()
  keepMouse = Field()
  keepTouch = Field()
  hoverEnabled = Field()
  smooth = Field()
  antialiasing = Field()
  focus = Field()
  activeFocus = Field()
  notifiedFocus = Field()
  notifiedActiveFocus = Field()
  filtersChildMouseEvents = Field()
  explicitVisible = Field()
  effectiveVisible = Field()
  explicitEnable = Field()
  effectiveEnable = Field()
  polishScheduled = Field()
  inheritedLayoutMirror = Field()
  effectiveLayoutMirror = Field()
  isMirrorImplicit = Field()
  inheritMirrorFromParent = Field()
  inheritMirrorFromItem = Field()
  isAccessible = Field()
  culled = Field()
  hasCursor = Field()
  subtreeCursorEnabled = Field()
  subtreeHoverEnabled = Field()
  activeFocusOnTab = Field()
  implicitAntialiasing = Field()
  antialiasingValid = Field()
  isTabFence = Field()
  replayingPressEvent = Field()
  touchEnabled = Field()
  hasCursorHandler = Field()
  maybeHasSubsceneDeliveryAgent = Field()
  subtreeTransformChangedEnabled = Field()
  inDestructor = Field()
  focusReason = Field()
  focusPolicy = Field()
  eventHandlingChildrenWithinBounds = Field()
  eventHandlingChildrenWithinBoundsSet = Field()
  customOverlay = Field()
  dirtyAttributes = Field()
  nextDirtyItem = Field()
  prevDirtyItem = Field()
  window = Field()
  windowRefCount = Field()
  parentItem = Field()
  childItems = Field()
  sortedChildItems = Field()
  subFocusItem = Field()
  implicitWidth = Field()
  implicitHeight = Field()
  baselineOffset = Field()
  transforms = Field()
  itemNodeInstance = Field()
  paintNode = Field()
  szPolicy = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @_anchors.GET
  def _getAnchors(self) -> Optional[QQuickAnchors]:
    """
    Reads Qt's data member 'QQuickAnchors * QQuickItemPrivate::_anchors'.
    """
    #  reads the data member QQuickAnchors * QQuickItemPrivate::_anchors
    address = self.uglySide.call('ritual_get_17QQuickItemPrivate8_anchors')
    from . import QQuickAnchors
    return QQuickAnchors._cuteAt(address)

  @changeListeners.GET
  def _getChangeListeners(self) -> QList[ChangeListener]:
    """
    Reads Qt's data member 'QList<QQuickItemPrivate::ChangeListener>
    QQuickItemPrivate::changeListeners' in place: what it gives stands for
    the member itself, and a change made through it changes this
    QQuickItemPrivate. It keeps this object alive while it is held.
    """
    #  reads the data member QList<QQuickItemPrivate::ChangeListener>
    #      QQuickItemPrivate::changeListeners
    address = self.uglySide.call(
        'ritual_get_17QQuickItemPrivate15changeListeners',
    )
    return QList[QQuickItemPrivate.ChangeListener]._cuteInside(address, self)

  @_stateGroup.GET
  def _getStateGroup(self) -> Optional[QQuickStateGroup]:
    """
    Reads Qt's data member 'QQuickStateGroup *
    QQuickItemPrivate::_stateGroup'.
    """
    #  reads the data member QQuickStateGroup *
    #      QQuickItemPrivate::_stateGroup
    address = self.uglySide.call(
        'ritual_get_17QQuickItemPrivate11_stateGroup',
    )
    from . import QQuickStateGroup
    return QQuickStateGroup._cuteAt(address)

  @flags.GET
  def _getFlags(self) -> int:
    """
    Reads Qt's data member 'quint32 QQuickItemPrivate::flags'.
    """
    #  reads the data member quint32 QQuickItemPrivate::flags
    return self.uglySide.call('ritual_get_17QQuickItemPrivate5flags')

  @widthValidFlag.GET
  def _getWidthValidFlag(self) -> int:
    """
    Reads Qt's data member 'quint32 QQuickItemPrivate::widthValidFlag'.
    """
    #  reads the data member quint32 QQuickItemPrivate::widthValidFlag
    return self.uglySide.call(
        'ritual_get_17QQuickItemPrivate14widthValidFlag',
    )

  @heightValidFlag.GET
  def _getHeightValidFlag(self) -> int:
    """
    Reads Qt's data member 'quint32 QQuickItemPrivate::heightValidFlag'.
    """
    #  reads the data member quint32 QQuickItemPrivate::heightValidFlag
    return self.uglySide.call(
        'ritual_get_17QQuickItemPrivate15heightValidFlag',
    )

  @componentComplete.GET
  def _getComponentComplete(self) -> int:
    """
    Reads Qt's data member 'quint32 QQuickItemPrivate::componentComplete'.
    """
    #  reads the data member quint32 QQuickItemPrivate::componentComplete
    return self.uglySide.call(
        'ritual_get_17QQuickItemPrivate17componentComplete',
    )

  @keepMouse.GET
  def _getKeepMouse(self) -> int:
    """
    Reads Qt's data member 'quint32 QQuickItemPrivate::keepMouse'.
    """
    #  reads the data member quint32 QQuickItemPrivate::keepMouse
    return self.uglySide.call('ritual_get_17QQuickItemPrivate9keepMouse')

  @keepTouch.GET
  def _getKeepTouch(self) -> int:
    """
    Reads Qt's data member 'quint32 QQuickItemPrivate::keepTouch'.
    """
    #  reads the data member quint32 QQuickItemPrivate::keepTouch
    return self.uglySide.call('ritual_get_17QQuickItemPrivate9keepTouch')

  @hoverEnabled.GET
  def _getHoverEnabled(self) -> int:
    """
    Reads Qt's data member 'quint32 QQuickItemPrivate::hoverEnabled'.
    """
    #  reads the data member quint32 QQuickItemPrivate::hoverEnabled
    return self.uglySide.call('ritual_get_17QQuickItemPrivate12hoverEnabled')

  @smooth.GET
  def _getSmooth(self) -> int:
    """
    Reads Qt's data member 'quint32 QQuickItemPrivate::smooth'.
    """
    #  reads the data member quint32 QQuickItemPrivate::smooth
    return self.uglySide.call('ritual_get_17QQuickItemPrivate6smooth')

  @antialiasing.GET
  def _getAntialiasing(self) -> int:
    """
    Reads Qt's data member 'quint32 QQuickItemPrivate::antialiasing'.
    """
    #  reads the data member quint32 QQuickItemPrivate::antialiasing
    return self.uglySide.call('ritual_get_17QQuickItemPrivate12antialiasing')

  @focus.GET
  def _getFocus(self) -> int:
    """
    Reads Qt's data member 'quint32 QQuickItemPrivate::focus'.
    """
    #  reads the data member quint32 QQuickItemPrivate::focus
    return self.uglySide.call('ritual_get_17QQuickItemPrivate5focus')

  @activeFocus.GET
  def _getActiveFocus(self) -> int:
    """
    Reads Qt's data member 'quint32 QQuickItemPrivate::activeFocus'.
    """
    #  reads the data member quint32 QQuickItemPrivate::activeFocus
    return self.uglySide.call('ritual_get_17QQuickItemPrivate11activeFocus')

  @notifiedFocus.GET
  def _getNotifiedFocus(self) -> int:
    """
    Reads Qt's data member 'quint32 QQuickItemPrivate::notifiedFocus'.
    """
    #  reads the data member quint32 QQuickItemPrivate::notifiedFocus
    return self.uglySide.call(
        'ritual_get_17QQuickItemPrivate13notifiedFocus',
    )

  @notifiedActiveFocus.GET
  def _getNotifiedActiveFocus(self) -> int:
    """
    Reads Qt's data member 'quint32 QQuickItemPrivate::notifiedActiveFocus'.
    """
    #  reads the data member quint32 QQuickItemPrivate::notifiedActiveFocus
    return self.uglySide.call(
        'ritual_get_17QQuickItemPrivate19notifiedActiveFocus',
    )

  @filtersChildMouseEvents.GET
  def _getFiltersChildMouseEvents(self) -> int:
    """
    Reads Qt's data member 'quint32
    QQuickItemPrivate::filtersChildMouseEvents'.
    """
    #  reads the data member quint32
    #      QQuickItemPrivate::filtersChildMouseEvents
    return self.uglySide.call(
        'ritual_get_17QQuickItemPrivate23filtersChildMouseEvents',
    )

  @explicitVisible.GET
  def _getExplicitVisible(self) -> int:
    """
    Reads Qt's data member 'quint32 QQuickItemPrivate::explicitVisible'.
    """
    #  reads the data member quint32 QQuickItemPrivate::explicitVisible
    return self.uglySide.call(
        'ritual_get_17QQuickItemPrivate15explicitVisible',
    )

  @effectiveVisible.GET
  def _getEffectiveVisible(self) -> int:
    """
    Reads Qt's data member 'quint32 QQuickItemPrivate::effectiveVisible'.
    """
    #  reads the data member quint32 QQuickItemPrivate::effectiveVisible
    return self.uglySide.call(
        'ritual_get_17QQuickItemPrivate16effectiveVisible',
    )

  @explicitEnable.GET
  def _getExplicitEnable(self) -> int:
    """
    Reads Qt's data member 'quint32 QQuickItemPrivate::explicitEnable'.
    """
    #  reads the data member quint32 QQuickItemPrivate::explicitEnable
    return self.uglySide.call(
        'ritual_get_17QQuickItemPrivate14explicitEnable',
    )

  @effectiveEnable.GET
  def _getEffectiveEnable(self) -> int:
    """
    Reads Qt's data member 'quint32 QQuickItemPrivate::effectiveEnable'.
    """
    #  reads the data member quint32 QQuickItemPrivate::effectiveEnable
    return self.uglySide.call(
        'ritual_get_17QQuickItemPrivate15effectiveEnable',
    )

  @polishScheduled.GET
  def _getPolishScheduled(self) -> int:
    """
    Reads Qt's data member 'quint32 QQuickItemPrivate::polishScheduled'.
    """
    #  reads the data member quint32 QQuickItemPrivate::polishScheduled
    return self.uglySide.call(
        'ritual_get_17QQuickItemPrivate15polishScheduled',
    )

  @inheritedLayoutMirror.GET
  def _getInheritedLayoutMirror(self) -> int:
    """
    Reads Qt's data member 'quint32
    QQuickItemPrivate::inheritedLayoutMirror'.
    """
    #  reads the data member quint32 QQuickItemPrivate::inheritedLayoutMirror
    return self.uglySide.call(
        'ritual_get_17QQuickItemPrivate21inheritedLayoutMirror',
    )

  @effectiveLayoutMirror.GET
  def _getEffectiveLayoutMirror(self) -> int:
    """
    Reads Qt's data member 'quint32
    QQuickItemPrivate::effectiveLayoutMirror'.
    """
    #  reads the data member quint32 QQuickItemPrivate::effectiveLayoutMirror
    return self.uglySide.call(
        'ritual_get_17QQuickItemPrivate21effectiveLayoutMirror',
    )

  @isMirrorImplicit.GET
  def _getIsMirrorImplicit(self) -> int:
    """
    Reads Qt's data member 'quint32 QQuickItemPrivate::isMirrorImplicit'.
    """
    #  reads the data member quint32 QQuickItemPrivate::isMirrorImplicit
    return self.uglySide.call(
        'ritual_get_17QQuickItemPrivate16isMirrorImplicit',
    )

  @inheritMirrorFromParent.GET
  def _getInheritMirrorFromParent(self) -> int:
    """
    Reads Qt's data member 'quint32
    QQuickItemPrivate::inheritMirrorFromParent'.
    """
    #  reads the data member quint32
    #      QQuickItemPrivate::inheritMirrorFromParent
    return self.uglySide.call(
        'ritual_get_17QQuickItemPrivate23inheritMirrorFromParent',
    )

  @inheritMirrorFromItem.GET
  def _getInheritMirrorFromItem(self) -> int:
    """
    Reads Qt's data member 'quint32
    QQuickItemPrivate::inheritMirrorFromItem'.
    """
    #  reads the data member quint32 QQuickItemPrivate::inheritMirrorFromItem
    return self.uglySide.call(
        'ritual_get_17QQuickItemPrivate21inheritMirrorFromItem',
    )

  @isAccessible.GET
  def _getIsAccessible(self) -> int:
    """
    Reads Qt's data member 'quint32 QQuickItemPrivate::isAccessible'.
    """
    #  reads the data member quint32 QQuickItemPrivate::isAccessible
    return self.uglySide.call('ritual_get_17QQuickItemPrivate12isAccessible')

  @culled.GET
  def _getCulled(self) -> int:
    """
    Reads Qt's data member 'quint32 QQuickItemPrivate::culled'.
    """
    #  reads the data member quint32 QQuickItemPrivate::culled
    return self.uglySide.call('ritual_get_17QQuickItemPrivate6culled')

  @hasCursor.GET
  def _getHasCursor(self) -> int:
    """
    Reads Qt's data member 'quint32 QQuickItemPrivate::hasCursor'.
    """
    #  reads the data member quint32 QQuickItemPrivate::hasCursor
    return self.uglySide.call('ritual_get_17QQuickItemPrivate9hasCursor')

  @subtreeCursorEnabled.GET
  def _getSubtreeCursorEnabled(self) -> int:
    """
    Reads Qt's data member 'quint32 QQuickItemPrivate::subtreeCursorEnabled'.
    """
    #  reads the data member quint32 QQuickItemPrivate::subtreeCursorEnabled
    return self.uglySide.call(
        'ritual_get_17QQuickItemPrivate20subtreeCursorEnabled',
    )

  @subtreeHoverEnabled.GET
  def _getSubtreeHoverEnabled(self) -> int:
    """
    Reads Qt's data member 'quint32 QQuickItemPrivate::subtreeHoverEnabled'.
    """
    #  reads the data member quint32 QQuickItemPrivate::subtreeHoverEnabled
    return self.uglySide.call(
        'ritual_get_17QQuickItemPrivate19subtreeHoverEnabled',
    )

  @activeFocusOnTab.GET
  def _getActiveFocusOnTab(self) -> int:
    """
    Reads Qt's data member 'quint32 QQuickItemPrivate::activeFocusOnTab'.
    """
    #  reads the data member quint32 QQuickItemPrivate::activeFocusOnTab
    return self.uglySide.call(
        'ritual_get_17QQuickItemPrivate16activeFocusOnTab',
    )

  @implicitAntialiasing.GET
  def _getImplicitAntialiasing(self) -> int:
    """
    Reads Qt's data member 'quint32 QQuickItemPrivate::implicitAntialiasing'.
    """
    #  reads the data member quint32 QQuickItemPrivate::implicitAntialiasing
    return self.uglySide.call(
        'ritual_get_17QQuickItemPrivate20implicitAntialiasing',
    )

  @antialiasingValid.GET
  def _getAntialiasingValid(self) -> int:
    """
    Reads Qt's data member 'quint32 QQuickItemPrivate::antialiasingValid'.
    """
    #  reads the data member quint32 QQuickItemPrivate::antialiasingValid
    return self.uglySide.call(
        'ritual_get_17QQuickItemPrivate17antialiasingValid',
    )

  @isTabFence.GET
  def _getIsTabFence(self) -> int:
    """
    Reads Qt's data member 'quint32 QQuickItemPrivate::isTabFence'.
    """
    #  reads the data member quint32 QQuickItemPrivate::isTabFence
    return self.uglySide.call('ritual_get_17QQuickItemPrivate10isTabFence')

  @replayingPressEvent.GET
  def _getReplayingPressEvent(self) -> int:
    """
    Reads Qt's data member 'quint32 QQuickItemPrivate::replayingPressEvent'.
    """
    #  reads the data member quint32 QQuickItemPrivate::replayingPressEvent
    return self.uglySide.call(
        'ritual_get_17QQuickItemPrivate19replayingPressEvent',
    )

  @touchEnabled.GET
  def _getTouchEnabled(self) -> int:
    """
    Reads Qt's data member 'quint32 QQuickItemPrivate::touchEnabled'.
    """
    #  reads the data member quint32 QQuickItemPrivate::touchEnabled
    return self.uglySide.call('ritual_get_17QQuickItemPrivate12touchEnabled')

  @hasCursorHandler.GET
  def _getHasCursorHandler(self) -> int:
    """
    Reads Qt's data member 'quint32 QQuickItemPrivate::hasCursorHandler'.
    """
    #  reads the data member quint32 QQuickItemPrivate::hasCursorHandler
    return self.uglySide.call(
        'ritual_get_17QQuickItemPrivate16hasCursorHandler',
    )

  @maybeHasSubsceneDeliveryAgent.GET
  def _getMaybeHasSubsceneDeliveryAgent(self) -> int:
    """
    Reads Qt's data member 'quint32
    QQuickItemPrivate::maybeHasSubsceneDeliveryAgent'.
    """
    #  reads the data member quint32
    #      QQuickItemPrivate::maybeHasSubsceneDeliveryAgent
    return self.uglySide.call(
        'ritual_get_17QQuickItemPrivate29maybeHasSubsceneDeliveryAgent',
    )

  @subtreeTransformChangedEnabled.GET
  def _getSubtreeTransformChangedEnabled(self) -> int:
    """
    Reads Qt's data member 'quint32
    QQuickItemPrivate::subtreeTransformChangedEnabled'.
    """
    #  reads the data member quint32
    #      QQuickItemPrivate::subtreeTransformChangedEnabled
    return self.uglySide.call(
        'ritual_get_17QQuickItemPrivate30subtreeTransformChangedEnabled',
    )

  @inDestructor.GET
  def _getInDestructor(self) -> int:
    """
    Reads Qt's data member 'quint32 QQuickItemPrivate::inDestructor'.
    """
    #  reads the data member quint32 QQuickItemPrivate::inDestructor
    return self.uglySide.call('ritual_get_17QQuickItemPrivate12inDestructor')

  @focusReason.GET
  def _getFocusReason(self) -> int:
    """
    Reads Qt's data member 'quint32 QQuickItemPrivate::focusReason'.
    """
    #  reads the data member quint32 QQuickItemPrivate::focusReason
    return self.uglySide.call('ritual_get_17QQuickItemPrivate11focusReason')

  @focusPolicy.GET
  def _getFocusPolicy(self) -> int:
    """
    Reads Qt's data member 'quint32 QQuickItemPrivate::focusPolicy'.
    """
    #  reads the data member quint32 QQuickItemPrivate::focusPolicy
    return self.uglySide.call('ritual_get_17QQuickItemPrivate11focusPolicy')

  @eventHandlingChildrenWithinBounds.GET
  def _getEventHandlingChildrenWithinBounds(self) -> int:
    """
    Reads Qt's data member 'quint32
    QQuickItemPrivate::eventHandlingChildrenWithinBounds'.
    """
    #  reads the data member quint32
    #      QQuickItemPrivate::eventHandlingChildrenWithinBounds
    return self.uglySide.call(
        'ritual_get_17QQuickItemPrivate33eventHandlingChildrenWithinBounds',
    )

  @eventHandlingChildrenWithinBoundsSet.GET
  def _getEventHandlingChildrenWithinBoundsSet(self) -> int:
    """
    Reads Qt's data member 'quint32
    QQuickItemPrivate::eventHandlingChildrenWithinBoundsSet'.
    """
    #  reads the data member quint32
    #      QQuickItemPrivate::eventHandlingChildrenWithinBoundsSet
    return self.uglySide.call(
        'ritual_get_17QQuickItemPrivate36eventHandlingChildrenWithinBoundsS'
        'et',
    )

  @customOverlay.GET
  def _getCustomOverlay(self) -> int:
    """
    Reads Qt's data member 'quint32 QQuickItemPrivate::customOverlay'.
    """
    #  reads the data member quint32 QQuickItemPrivate::customOverlay
    return self.uglySide.call(
        'ritual_get_17QQuickItemPrivate13customOverlay',
    )

  @dirtyAttributes.GET
  def _getDirtyAttributes(self) -> int:
    """
    Reads Qt's data member 'quint32 QQuickItemPrivate::dirtyAttributes'.
    """
    #  reads the data member quint32 QQuickItemPrivate::dirtyAttributes
    return self.uglySide.call(
        'ritual_get_17QQuickItemPrivate15dirtyAttributes',
    )

  @nextDirtyItem.GET
  def _getNextDirtyItem(self) -> Optional[QQuickItem]:
    """
    Reads Qt's data member 'QQuickItem * QQuickItemPrivate::nextDirtyItem'.
    """
    #  reads the data member QQuickItem * QQuickItemPrivate::nextDirtyItem
    address = self.uglySide.call(
        'ritual_get_17QQuickItemPrivate13nextDirtyItem',
    )
    return QQuickItem._cuteAt(address)

  @prevDirtyItem.GET
  def _getPrevDirtyItem(self) -> Optional[int]:
    """
    Reads Qt's data member 'QQuickItem ** QQuickItemPrivate::prevDirtyItem'.
    """
    #  reads the data member QQuickItem ** QQuickItemPrivate::prevDirtyItem
    return self.uglySide.call(
        'ritual_get_17QQuickItemPrivate13prevDirtyItem',
    )

  @window.GET
  def _getWindow(self) -> Optional[QQuickWindow]:
    """
    Reads Qt's data member 'QQuickWindow * QQuickItemPrivate::window'.
    """
    #  reads the data member QQuickWindow * QQuickItemPrivate::window
    address = self.uglySide.call('ritual_get_17QQuickItemPrivate6window')
    from . import QQuickWindow
    return QQuickWindow._cuteAt(address)

  @windowRefCount.GET
  def _getWindowRefCount(self) -> int:
    """
    Reads Qt's data member 'int QQuickItemPrivate::windowRefCount'.
    """
    #  reads the data member int QQuickItemPrivate::windowRefCount
    return self.uglySide.call(
        'ritual_get_17QQuickItemPrivate14windowRefCount',
    )

  @parentItem.GET
  def _getParentItem(self) -> Optional[QQuickItem]:
    """
    Reads Qt's data member 'QQuickItem * QQuickItemPrivate::parentItem'.
    """
    #  reads the data member QQuickItem * QQuickItemPrivate::parentItem
    address = self.uglySide.call(
        'ritual_get_17QQuickItemPrivate10parentItem',
    )
    return QQuickItem._cuteAt(address)

  @childItems.GET
  def _getChildItems(self) -> QList[QQuickItem]:
    """
    Reads Qt's data member 'QList<QQuickItem *>
    QQuickItemPrivate::childItems' in place: what it gives stands for the
    member itself, and a change made through it changes this
    QQuickItemPrivate. It keeps this object alive while it is held.
    """
    #  reads the data member QList<QQuickItem *>
    #      QQuickItemPrivate::childItems
    address = self.uglySide.call(
        'ritual_get_17QQuickItemPrivate10childItems',
    )
    return QList[QQuickItem]._cuteInside(address, self)

  @sortedChildItems.GET
  def _getSortedChildItems(self) -> Optional[int]:
    """
    Reads Qt's data member 'QList<QQuickItem *> *
    QQuickItemPrivate::sortedChildItems'.
    """
    #  reads the data member QList<QQuickItem *> *
    #      QQuickItemPrivate::sortedChildItems
    return self.uglySide.call(
        'ritual_get_17QQuickItemPrivate16sortedChildItems',
    )

  @subFocusItem.GET
  def _getSubFocusItem(self) -> Optional[QQuickItem]:
    """
    Reads Qt's data member 'QPointer<QQuickItem>
    QQuickItemPrivate::subFocusItem'.
    """
    #  reads the data member QPointer<QQuickItem>
    #      QQuickItemPrivate::subFocusItem
    address = self.uglySide.call(
        'ritual_get_17QQuickItemPrivate12subFocusItem',
    )
    return QQuickItem._cuteAt(address)

  @implicitWidth.GET
  def _getImplicitWidth(self) -> float:
    """
    Reads Qt's data member 'qreal QQuickItemPrivate::implicitWidth'.
    """
    #  reads the data member qreal QQuickItemPrivate::implicitWidth
    return self.uglySide.call(
        'ritual_get_17QQuickItemPrivate13implicitWidth',
    )

  @implicitHeight.GET
  def _getImplicitHeight(self) -> float:
    """
    Reads Qt's data member 'qreal QQuickItemPrivate::implicitHeight'.
    """
    #  reads the data member qreal QQuickItemPrivate::implicitHeight
    return self.uglySide.call(
        'ritual_get_17QQuickItemPrivate14implicitHeight',
    )

  @baselineOffset.GET
  def _getBaselineOffset(self) -> float:
    """
    Reads Qt's data member 'qreal QQuickItemPrivate::baselineOffset'.
    """
    #  reads the data member qreal QQuickItemPrivate::baselineOffset
    return self.uglySide.call(
        'ritual_get_17QQuickItemPrivate14baselineOffset',
    )

  @transforms.GET
  def _getTransforms(self) -> QList[QQuickTransform]:
    """
    Reads Qt's data member 'QList<QQuickTransform *>
    QQuickItemPrivate::transforms' in place: what it gives stands for the
    member itself, and a change made through it changes this
    QQuickItemPrivate. It keeps this object alive while it is held.
    """
    #  reads the data member QList<QQuickTransform *>
    #      QQuickItemPrivate::transforms
    address = self.uglySide.call(
        'ritual_get_17QQuickItemPrivate10transforms',
    )
    from . import QQuickTransform
    return QList[QQuickTransform]._cuteInside(address, self)

  @itemNodeInstance.GET
  def _getItemNodeInstance(self) -> Optional[QSGTransformNode]:
    """
    Reads Qt's data member 'QSGTransformNode *
    QQuickItemPrivate::itemNodeInstance'.
    """
    #  reads the data member QSGTransformNode *
    #      QQuickItemPrivate::itemNodeInstance
    address = self.uglySide.call(
        'ritual_get_17QQuickItemPrivate16itemNodeInstance',
    )
    from . import QSGTransformNode
    return QSGTransformNode._cuteAt(address)

  @paintNode.GET
  def _getPaintNode(self) -> Optional[QSGNode]:
    """
    Reads Qt's data member 'QSGNode * QQuickItemPrivate::paintNode'.
    """
    #  reads the data member QSGNode * QQuickItemPrivate::paintNode
    address = self.uglySide.call('ritual_get_17QQuickItemPrivate9paintNode')
    from . import QSGNode
    return QSGNode._cuteAt(address)

  @szPolicy.GET
  def _getSzPolicy(self) -> QLayoutPolicy:
    """
    Reads Qt's data member 'QLayoutPolicy QQuickItemPrivate::szPolicy' in
    place: what it gives stands for the member itself, and a change made
    through it changes this QQuickItemPrivate. It keeps this object alive
    while it is held.
    """
    #  reads the data member QLayoutPolicy QQuickItemPrivate::szPolicy
    address = self.uglySide.call('ritual_get_17QQuickItemPrivate8szPolicy')
    from ..QtGui import QLayoutPolicy
    return QLayoutPolicy._cuteInside(address, self)

  def state(self) -> str:
    """
    Calls Qt's 'QString QQuickItemPrivate::state() const'.

    Qt's own words: https://doc.qt.io/qt-6/qquickitemprivate.html#state

    Returns
    -------

    str
      The text Qt gave back.
    """
    #  QString QQuickItemPrivate::state() const
    return self.uglySide.call('ritual_ZNK17QQuickItemPrivate5stateEv')

  def left(self) -> QQuickAnchorLine:
    """
    Calls Qt's 'QQuickAnchorLine QQuickItemPrivate::left() const'.

    Qt's own words: https://doc.qt.io/qt-6/qquickitemprivate.html#left

    Returns
    -------

    QQuickAnchorLine
      A new cute QQuickAnchorLine around the copy Qt gave back. Python owns
      it.
    """
    #  QQuickAnchorLine QQuickItemPrivate::left() const
    address = self.uglySide.call('ritual_ZNK17QQuickItemPrivate4leftEv')
    from . import QQuickAnchorLine
    return QQuickAnchorLine._cuteOwning(address)

  def right(self) -> QQuickAnchorLine:
    """
    Calls Qt's 'QQuickAnchorLine QQuickItemPrivate::right() const'.

    Qt's own words: https://doc.qt.io/qt-6/qquickitemprivate.html#right

    Returns
    -------

    QQuickAnchorLine
      A new cute QQuickAnchorLine around the copy Qt gave back. Python owns
      it.
    """
    #  QQuickAnchorLine QQuickItemPrivate::right() const
    address = self.uglySide.call('ritual_ZNK17QQuickItemPrivate5rightEv')
    from . import QQuickAnchorLine
    return QQuickAnchorLine._cuteOwning(address)

  def horizontalCenter(self) -> QQuickAnchorLine:
    """
    Calls Qt's 'QQuickAnchorLine QQuickItemPrivate::horizontalCenter()
    const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickitemprivate.html#horizontalCenter

    Returns
    -------

    QQuickAnchorLine
      A new cute QQuickAnchorLine around the copy Qt gave back. Python owns
      it.
    """
    #  QQuickAnchorLine QQuickItemPrivate::horizontalCenter() const
    address = self.uglySide.call(
        'ritual_ZNK17QQuickItemPrivate16horizontalCenterEv',
    )
    from . import QQuickAnchorLine
    return QQuickAnchorLine._cuteOwning(address)

  def top(self) -> QQuickAnchorLine:
    """
    Calls Qt's 'QQuickAnchorLine QQuickItemPrivate::top() const'.

    Qt's own words: https://doc.qt.io/qt-6/qquickitemprivate.html#top

    Returns
    -------

    QQuickAnchorLine
      A new cute QQuickAnchorLine around the copy Qt gave back. Python owns
      it.
    """
    #  QQuickAnchorLine QQuickItemPrivate::top() const
    address = self.uglySide.call('ritual_ZNK17QQuickItemPrivate3topEv')
    from . import QQuickAnchorLine
    return QQuickAnchorLine._cuteOwning(address)

  def bottom(self) -> QQuickAnchorLine:
    """
    Calls Qt's 'QQuickAnchorLine QQuickItemPrivate::bottom() const'.

    Qt's own words: https://doc.qt.io/qt-6/qquickitemprivate.html#bottom

    Returns
    -------

    QQuickAnchorLine
      A new cute QQuickAnchorLine around the copy Qt gave back. Python owns
      it.
    """
    #  QQuickAnchorLine QQuickItemPrivate::bottom() const
    address = self.uglySide.call('ritual_ZNK17QQuickItemPrivate6bottomEv')
    from . import QQuickAnchorLine
    return QQuickAnchorLine._cuteOwning(address)

  def verticalCenter(self) -> QQuickAnchorLine:
    """
    Calls Qt's 'QQuickAnchorLine QQuickItemPrivate::verticalCenter() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickitemprivate.html#verticalCenter

    Returns
    -------

    QQuickAnchorLine
      A new cute QQuickAnchorLine around the copy Qt gave back. Python owns
      it.
    """
    #  QQuickAnchorLine QQuickItemPrivate::verticalCenter() const
    address = self.uglySide.call(
        'ritual_ZNK17QQuickItemPrivate14verticalCenterEv',
    )
    from . import QQuickAnchorLine
    return QQuickAnchorLine._cuteOwning(address)

  def baseline(self) -> QQuickAnchorLine:
    """
    Calls Qt's 'QQuickAnchorLine QQuickItemPrivate::baseline() const'.

    Qt's own words: https://doc.qt.io/qt-6/qquickitemprivate.html#baseline

    Returns
    -------

    QQuickAnchorLine
      A new cute QQuickAnchorLine around the copy Qt gave back. Python owns
      it.
    """
    #  QQuickAnchorLine QQuickItemPrivate::baseline() const
    address = self.uglySide.call('ritual_ZNK17QQuickItemPrivate8baselineEv')
    from . import QQuickAnchorLine
    return QQuickAnchorLine._cuteOwning(address)

  def layer(self) -> Optional[QQuickItemLayer]:
    """
    Calls Qt's 'QQuickItemLayer *QQuickItemPrivate::layer() const'.

    Qt's own words: https://doc.qt.io/qt-6/qquickitemprivate.html#layer

    Returns
    -------

    Optional[QQuickItemLayer]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QQuickItemLayer *QQuickItemPrivate::layer() const
    address = self.uglySide.call('ritual_ZNK17QQuickItemPrivate5layerEv')
    from . import QQuickItemLayer
    return QQuickItemLayer._cuteAt(address)

  def hasPointerHandlers(self) -> bool:
    """
    Calls Qt's 'bool QQuickItemPrivate::hasPointerHandlers() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickitemprivate.html#hasPointerHandlers
    """
    #  bool QQuickItemPrivate::hasPointerHandlers() const
    return self.uglySide.call(
        'ritual_ZNK17QQuickItemPrivate18hasPointerHandlersEv',
    )

  def hasEnabledHoverHandlers(self) -> bool:
    """
    Calls Qt's 'bool QQuickItemPrivate::hasEnabledHoverHandlers() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickitemprivate.html#hasEnabledHoverHandlers
    """
    #  bool QQuickItemPrivate::hasEnabledHoverHandlers() const
    return self.uglySide.call(
        'ritual_ZNK17QQuickItemPrivate23hasEnabledHoverHandlersEv',
    )

  def anchors(self) -> Optional[QQuickAnchors]:
    """
    Calls Qt's 'QQuickAnchors *QQuickItemPrivate::anchors() const'.

    Qt's own words: https://doc.qt.io/qt-6/qquickitemprivate.html#anchors

    Returns
    -------

    Optional[QQuickAnchors]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QQuickAnchors *QQuickItemPrivate::anchors() const
    address = self.uglySide.call('ritual_ZNK17QQuickItemPrivate7anchorsEv')
    from . import QQuickAnchors
    return QQuickAnchors._cuteAt(address)

  def acceptedMouseButtons(self) -> Qt.MouseButtons:
    """
    Calls Qt's 'Qt::MouseButtons QQuickItemPrivate::acceptedMouseButtons()
    const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickitemprivate.html#acceptedMouseButtons

    Returns
    -------

    Qt.MouseButtons
      The value standing for the combination Qt gave back.
    """
    #  Qt::MouseButtons QQuickItemPrivate::acceptedMouseButtons() const
    return Qt.MouseButtons(self.uglySide.call(
        'ritual_ZNK17QQuickItemPrivate20acceptedMouseButtonsEv',
    ))

  def origin(self) -> QQuickItem.TransformOrigin:
    """
    Calls Qt's 'QQuickItem::TransformOrigin QQuickItemPrivate::origin()
    const'.

    Qt's own words: https://doc.qt.io/qt-6/qquickitemprivate.html#origin

    Returns
    -------

    QQuickItem.TransformOrigin
      The member standing for the number Qt gave back. For a number Qt gives
      no name it is the member without a name that
      'QQuickItem.TransformOrigin(number)' gives.
    """
    #  QQuickItem::TransformOrigin QQuickItemPrivate::origin() const
    return QQuickItem.TransformOrigin(self.uglySide.call(
        'ritual_ZNK17QQuickItemPrivate6originEv',
    ))

  def dirtyToString(self) -> str:
    """
    Calls Qt's 'QString QQuickItemPrivate::dirtyToString() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickitemprivate.html#dirtyToString

    Returns
    -------

    str
      The text Qt gave back.
    """
    #  QString QQuickItemPrivate::dirtyToString() const
    return self.uglySide.call(
        'ritual_ZNK17QQuickItemPrivate13dirtyToStringEv',
    )

  @overload()
  @overload(QPoint)
  @overload(NoneType)
  def renderWindow(
      self,
      offset: Optional[QPoint] = None,
  ) -> Optional[QWindow]:
    """
    Calls Qt's 'QWindow *QQuickItemPrivate::renderWindow(QPoint *offset)
    const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickitemprivate.html#renderWindow

    Parameters
    ----------

    offset : Optional[QPoint]
      Passed on as the address of its C++ object. None is passed on as no
      object. May be left out, as in Qt: it is then None.

    Returns
    -------

    Optional[QWindow]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QWindow *QQuickItemPrivate::renderWindow(QPoint *offset) const
    address = self.uglySide.call(
        'ritual_ZNK17QQuickItemPrivate12renderWindowEP6QPoint',
        self._addressOf(offset),
    )
    from ..QtGui import QWindow
    return QWindow._cuteAt(address)

  def sceneGraphContext(self) -> Optional[QSGContext]:
    """
    Calls Qt's 'QSGContext *QQuickItemPrivate::sceneGraphContext() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickitemprivate.html#sceneGraphContext

    Returns
    -------

    Optional[QSGContext]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QSGContext *QQuickItemPrivate::sceneGraphContext() const
    address = self.uglySide.call(
        'ritual_ZNK17QQuickItemPrivate17sceneGraphContextEv',
    )
    from . import QSGContext
    return QSGContext._cuteAt(address)

  def sceneGraphRenderContext(self) -> Optional[QSGRenderContext]:
    """
    Calls Qt's 'QSGRenderContext
    *QQuickItemPrivate::sceneGraphRenderContext() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickitemprivate.html#sceneGraphRenderContext

    Returns
    -------

    Optional[QSGRenderContext]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QSGRenderContext *QQuickItemPrivate::sceneGraphRenderContext() const
    address = self.uglySide.call(
        'ritual_ZNK17QQuickItemPrivate23sceneGraphRenderContextEv',
    )
    from . import QSGRenderContext
    return QSGRenderContext._cuteAt(address)

  def paintOrderChildItems(self) -> QList[QQuickItem]:
    """
    Calls Qt's 'QList<QQuickItem *> QQuickItemPrivate::paintOrderChildItems()
    const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickitemprivate.html#paintOrderChildItems

    Returns
    -------

    QList[QQuickItem]
      A new cute list around the copy Qt gave back. Python owns it.
    """
    #  QList<QQuickItem *> QQuickItemPrivate::paintOrderChildItems() const
    address = self.uglySide.call(
        'ritual_ZNK17QQuickItemPrivate20paintOrderChildItemsEv',
    )
    return QList[QQuickItem]._cuteOwning(address)

  def effectiveDevicePixelRatio(self) -> float:
    """
    Calls Qt's 'qreal QQuickItemPrivate::effectiveDevicePixelRatio() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickitemprivate.html#effectiveDevicePixelRatio
    """
    #  qreal QQuickItemPrivate::effectiveDevicePixelRatio() const
    return self.uglySide.call(
        'ritual_ZNK17QQuickItemPrivate25effectiveDevicePixelRatioEv',
    )

  def lastFocusChangeReason(self) -> Qt.FocusReason:
    """
    Calls Qt's 'Qt::FocusReason QQuickItemPrivate::lastFocusChangeReason()
    const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickitemprivate.html#lastFocusChangeReason

    Returns
    -------

    Qt.FocusReason
      The member standing for the number Qt gave back. For a number Qt gives
      no name it is the member without a name that 'Qt.FocusReason(number)'
      gives.
    """
    #  Qt::FocusReason QQuickItemPrivate::lastFocusChangeReason() const
    return Qt.FocusReason(self.uglySide.call(
        'ritual_ZNK17QQuickItemPrivate21lastFocusChangeReasonEv',
    ))

  def windowToItemTransform(self) -> QTransform:
    """
    Calls Qt's 'QTransform QQuickItemPrivate::windowToItemTransform() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickitemprivate.html#windowToItemTransform

    Returns
    -------

    QTransform
      A new cute QTransform around the copy Qt gave back. Python owns it.
    """
    #  QTransform QQuickItemPrivate::windowToItemTransform() const
    address = self.uglySide.call(
        'ritual_ZNK17QQuickItemPrivate21windowToItemTransformEv',
    )
    from ..QtGui import QTransform
    return QTransform._cuteOwning(address)

  def itemToWindowTransform(self) -> QTransform:
    """
    Calls Qt's 'QTransform QQuickItemPrivate::itemToWindowTransform() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickitemprivate.html#itemToWindowTransform

    Returns
    -------

    QTransform
      A new cute QTransform around the copy Qt gave back. Python owns it.
    """
    #  QTransform QQuickItemPrivate::itemToWindowTransform() const
    address = self.uglySide.call(
        'ritual_ZNK17QQuickItemPrivate21itemToWindowTransformEv',
    )
    from ..QtGui import QTransform
    return QTransform._cuteOwning(address)

  def widthValid(self) -> bool:
    """
    Calls Qt's 'bool QQuickItemPrivate::widthValid() const'.

    Qt's own words: https://doc.qt.io/qt-6/qquickitemprivate.html#widthValid
    """
    #  bool QQuickItemPrivate::widthValid() const
    return self.uglySide.call('ritual_ZNK17QQuickItemPrivate10widthValidEv')

  def heightValid(self) -> bool:
    """
    Calls Qt's 'bool QQuickItemPrivate::heightValid() const'.

    Qt's own words: https://doc.qt.io/qt-6/qquickitemprivate.html#heightValid
    """
    #  bool QQuickItemPrivate::heightValid() const
    return self.uglySide.call('ritual_ZNK17QQuickItemPrivate11heightValidEv')

  def z(self) -> float:
    """
    Calls Qt's 'qreal QQuickItemPrivate::z() const'.

    Qt's own words: https://doc.qt.io/qt-6/qquickitemprivate.html#z
    """
    #  qreal QQuickItemPrivate::z() const
    return self.uglySide.call('ritual_ZNK17QQuickItemPrivate1zEv')

  def scale(self) -> float:
    """
    Calls Qt's 'qreal QQuickItemPrivate::scale() const'.

    Qt's own words: https://doc.qt.io/qt-6/qquickitemprivate.html#scale
    """
    #  qreal QQuickItemPrivate::scale() const
    return self.uglySide.call('ritual_ZNK17QQuickItemPrivate5scaleEv')

  def rotation(self) -> float:
    """
    Calls Qt's 'qreal QQuickItemPrivate::rotation() const'.

    Qt's own words: https://doc.qt.io/qt-6/qquickitemprivate.html#rotation
    """
    #  qreal QQuickItemPrivate::rotation() const
    return self.uglySide.call('ritual_ZNK17QQuickItemPrivate8rotationEv')

  def opacity(self) -> float:
    """
    Calls Qt's 'qreal QQuickItemPrivate::opacity() const'.

    Qt's own words: https://doc.qt.io/qt-6/qquickitemprivate.html#opacity
    """
    #  qreal QQuickItemPrivate::opacity() const
    return self.uglySide.call('ritual_ZNK17QQuickItemPrivate7opacityEv')

  def getImplicitWidth(self) -> float:
    """
    Calls Qt's 'qreal QQuickItemPrivate::getImplicitWidth() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickitemprivate.html#getImplicitWidth
    """
    #  qreal QQuickItemPrivate::getImplicitWidth() const
    ritual = 'ritual_ZNK17QQuickItemPrivate16getImplicitWidthEv'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZNK17QQuickItemPrivate16getImplicitWidthEv'
    return self.uglySide.call(ritual)

  def getImplicitHeight(self) -> float:
    """
    Calls Qt's 'qreal QQuickItemPrivate::getImplicitHeight() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickitemprivate.html#getImplicitHeight
    """
    #  qreal QQuickItemPrivate::getImplicitHeight() const
    ritual = 'ritual_ZNK17QQuickItemPrivate17getImplicitHeightEv'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZNK17QQuickItemPrivate17getImplicitHeightEv'
    return self.uglySide.call(ritual)

  def effectiveAccessibleRole(self) -> QAccessible.Role:
    """
    Calls Qt's 'QAccessible::Role
    QQuickItemPrivate::effectiveAccessibleRole() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickitemprivate.html#effectiveAccessibleRole

    Returns
    -------

    QAccessible.Role
      The member standing for the number Qt gave back. For a number Qt gives
      no name it is the member without a name that 'QAccessible.Role(number)'
      gives.
    """
    #  QAccessible::Role QQuickItemPrivate::effectiveAccessibleRole() const
    return QAccessible.Role(self.uglySide.call(
        'ritual_ZNK17QQuickItemPrivate23effectiveAccessibleRoleEv',
    ))

  def accessibleRole(self) -> QAccessible.Role:
    """
    Calls Qt's 'QAccessible::Role QQuickItemPrivate::accessibleRole() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickitemprivate.html#accessibleRole

    Returns
    -------

    QAccessible.Role
      The member standing for the number Qt gave back. For a number Qt gives
      no name it is the member without a name that 'QAccessible.Role(number)'
      gives.
    """
    #  QAccessible::Role QQuickItemPrivate::accessibleRole() const
    ritual = 'ritual_ZNK17QQuickItemPrivate14accessibleRoleEv'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZNK17QQuickItemPrivate14accessibleRoleEv'
    return QAccessible.Role(self.uglySide.call(ritual))

  def isMirrored(self) -> bool:
    """
    Calls Qt's 'bool QQuickItemPrivate::isMirrored() const'.

    Qt's own words: https://doc.qt.io/qt-6/qquickitemprivate.html#isMirrored
    """
    #  bool QQuickItemPrivate::isMirrored() const
    return self.uglySide.call('ritual_ZNK17QQuickItemPrivate10isMirroredEv')

  def computeTransformOrigin(self) -> QPointF:
    """
    Calls Qt's 'QPointF QQuickItemPrivate::computeTransformOrigin() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickitemprivate.html#computeTransformOrigin

    Returns
    -------

    QPointF
      A new cute QPointF around the copy Qt gave back. Python owns it.
    """
    #  QPointF QQuickItemPrivate::computeTransformOrigin() const
    address = self.uglySide.call(
        'ritual_ZNK17QQuickItemPrivate22computeTransformOriginEv',
    )
    from ..QtCore import QPointF
    return QPointF._cuteOwning(address)

  @overload(QPointerEvent, QEventPoint)
  @overload(NoneType, QEventPoint)
  def anyPointerHandlerWants(
      self,
      event: Optional[QPointerEvent],
      point: QEventPoint,
  ) -> bool:
    """
    Calls Qt's 'bool QQuickItemPrivate::anyPointerHandlerWants(const
    QPointerEvent *event, const QEventPoint &point) const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickitemprivate.html#anyPointerHandlerWants

    Parameters
    ----------

    event : Optional[QPointerEvent]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    point : QEventPoint
      Passed on as a value: Qt reads the C++ QEventPoint, which stays
      Python's own.
    """
    #  bool QQuickItemPrivate::anyPointerHandlerWants(const QPointerEvent
    #      *event, const QEventPoint &point) const
    return self.uglySide.call(
        'ritual_ZNK17QQuickItemPrivate22anyPointerHandlerWantsEPK13QPointer'
        'EventRK11QEventPoint',
        self._addressOf(event), self._valueOf(point),
    )

  def isTransparentForPositioner(self) -> bool:
    """
    Calls Qt's 'bool QQuickItemPrivate::isTransparentForPositioner() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickitemprivate.html#isTransparentForPositioner
    """
    #  bool QQuickItemPrivate::isTransparentForPositioner() const
    return self.uglySide.call(
        'ritual_ZNK17QQuickItemPrivate26isTransparentForPositionerEv',
    )

  def calcEffectiveVisible(self) -> bool:
    """
    Calls Qt's 'bool QQuickItemPrivate::calcEffectiveVisible() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickitemprivate.html#calcEffectiveVisible
    """
    #  bool QQuickItemPrivate::calcEffectiveVisible() const
    return self.uglySide.call(
        'ritual_ZNK17QQuickItemPrivate20calcEffectiveVisibleEv',
    )

  def calcEffectiveEnable(self) -> bool:
    """
    Calls Qt's 'bool QQuickItemPrivate::calcEffectiveEnable() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickitemprivate.html#calcEffectiveEnable
    """
    #  bool QQuickItemPrivate::calcEffectiveEnable() const
    return self.uglySide.call(
        'ritual_ZNK17QQuickItemPrivate19calcEffectiveEnableEv',
    )

  def biggestPointerHandlerMargin(self) -> float:
    """
    Calls Qt's 'qreal QQuickItemPrivate::biggestPointerHandlerMargin()
    const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickitemprivate.html#biggestPointerHandlerMargin
    """
    #  qreal QQuickItemPrivate::biggestPointerHandlerMargin() const
    return self.uglySide.call(
        'ritual_ZNK17QQuickItemPrivate27biggestPointerHandlerMarginEv',
    )

  @overload()
  @overload(float)
  def eventHandlingBounds(self, margin: float = 0.0) -> QRectF:
    """
    Calls Qt's 'QRectF QQuickItemPrivate::eventHandlingBounds(qreal margin)
    const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickitemprivate.html#eventHandlingBounds

    Parameters
    ----------

    margin : float
      Passed on as it is. May be left out, as in Qt: it is then 0.0.

    Returns
    -------

    QRectF
      A new cute QRectF around the copy Qt gave back. Python owns it.
    """
    #  QRectF QQuickItemPrivate::eventHandlingBounds(qreal margin) const
    address = self.uglySide.call(
        'ritual_ZNK17QQuickItemPrivate19eventHandlingBoundsEd', margin,
    )
    from ..QtCore import QRectF
    return QRectF._cuteOwning(address)

  def parentFullyContains(self) -> bool:
    """
    Calls Qt's 'bool QQuickItemPrivate::parentFullyContains() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickitemprivate.html#parentFullyContains
    """
    #  bool QQuickItemPrivate::parentFullyContains() const
    return self.uglySide.call(
        'ritual_ZNK17QQuickItemPrivate19parentFullyContainsEv',
    )

  def effectivelyClipsEventHandlingChildren(self) -> bool:
    """
    Calls Qt's 'bool
    QQuickItemPrivate::effectivelyClipsEventHandlingChildren() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickitemprivate.html
    """
    #  bool QQuickItemPrivate::effectivelyClipsEventHandlingChildren() const
    return self.uglySide.call(
        'ritual_ZNK17QQuickItemPrivate37effectivelyClipsEventHandlingChildr'
        'enEv',
    )

  def opacityNode(self) -> Optional[QSGOpacityNode]:
    """
    Calls Qt's 'QSGOpacityNode *QQuickItemPrivate::opacityNode() const'.

    Qt's own words: https://doc.qt.io/qt-6/qquickitemprivate.html#opacityNode

    Returns
    -------

    Optional[QSGOpacityNode]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QSGOpacityNode *QQuickItemPrivate::opacityNode() const
    address = self.uglySide.call(
        'ritual_ZNK17QQuickItemPrivate11opacityNodeEv',
    )
    from . import QSGOpacityNode
    return QSGOpacityNode._cuteAt(address)

  def clipNode(self) -> Optional[QQuickDefaultClipNode]:
    """
    Calls Qt's 'QQuickDefaultClipNode *QQuickItemPrivate::clipNode() const'.

    Qt's own words: https://doc.qt.io/qt-6/qquickitemprivate.html#clipNode

    Returns
    -------

    Optional[QQuickDefaultClipNode]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QQuickDefaultClipNode *QQuickItemPrivate::clipNode() const
    address = self.uglySide.call('ritual_ZNK17QQuickItemPrivate8clipNodeEv')
    from . import QQuickDefaultClipNode
    return QQuickDefaultClipNode._cuteAt(address)

  def rootNode(self) -> Optional[QSGRootNode]:
    """
    Calls Qt's 'QSGRootNode *QQuickItemPrivate::rootNode() const'.

    Qt's own words: https://doc.qt.io/qt-6/qquickitemprivate.html#rootNode

    Returns
    -------

    Optional[QSGRootNode]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QSGRootNode *QQuickItemPrivate::rootNode() const
    address = self.uglySide.call('ritual_ZNK17QQuickItemPrivate8rootNodeEv')
    from . import QSGRootNode
    return QSGRootNode._cuteAt(address)

  @overload(QQuickPointerHandler)
  @overload(NoneType)
  def effectiveCursor(
      self,
      handler: Optional[QQuickPointerHandler],
  ) -> QCursor:
    """
    Calls Qt's 'QCursor QQuickItemPrivate::effectiveCursor(const
    QQuickPointerHandler *handler) const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickitemprivate.html#effectiveCursor

    Parameters
    ----------

    handler : Optional[QQuickPointerHandler]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    Returns
    -------

    QCursor
      A new cute QCursor around the copy Qt gave back. Python owns it.
    """
    #  QCursor QQuickItemPrivate::effectiveCursor(const QQuickPointerHandler
    #      *handler) const
    address = self.uglySide.call(
        'ritual_ZNK17QQuickItemPrivate15effectiveCursorEPK20QQuickPointerHa'
        'ndler',
        self._addressOf(handler),
    )
    from ..QtGui import QCursor
    return QCursor._cuteOwning(address)

  def effectiveCursorHandler(self) -> Optional[QQuickPointerHandler]:
    """
    Calls Qt's 'QQuickPointerHandler
    *QQuickItemPrivate::effectiveCursorHandler() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickitemprivate.html#effectiveCursorHandler

    Returns
    -------

    Optional[QQuickPointerHandler]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QQuickPointerHandler *QQuickItemPrivate::effectiveCursorHandler()
    #      const
    address = self.uglySide.call(
        'ritual_ZNK17QQuickItemPrivate22effectiveCursorHandlerEv',
    )
    from . import QQuickPointerHandler
    return QQuickPointerHandler._cuteAt(address)

  def sizePolicy(self) -> QLayoutPolicy:
    """
    Calls Qt's 'QLayoutPolicy QQuickItemPrivate::sizePolicy() const'.

    Qt's own words: https://doc.qt.io/qt-6/qquickitemprivate.html#sizePolicy

    Returns
    -------

    QLayoutPolicy
      A new cute QLayoutPolicy around the copy Qt gave back. Python owns it.
    """
    #  QLayoutPolicy QQuickItemPrivate::sizePolicy() const
    address = self.uglySide.call(
        'ritual_ZNK17QQuickItemPrivate10sizePolicyEv',
    )
    from ..QtGui import QLayoutPolicy
    return QLayoutPolicy._cuteOwning(address)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @_anchors.SET
  def _setAnchors(self, value: QQuickAnchors) -> None:
    """
    Writes Qt's data member 'QQuickAnchors * QQuickItemPrivate::_anchors'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    from . import QQuickAnchors
    if not isinstance(value, (QQuickAnchors, NoneType)):
      raise TypeException('_anchors', value, QQuickAnchors, NoneType)
    #  writes the data member QQuickAnchors * QQuickItemPrivate::_anchors
    self.uglySide.call(
        'ritual_set_17QQuickItemPrivate8_anchors', self._addressOf(value),
    )

  @changeListeners.SET
  def _setChangeListeners(self, value: QList[ChangeListener]) -> None:
    """
    Writes Qt's data member 'QList<QQuickItemPrivate::ChangeListener>
    QQuickItemPrivate::changeListeners'. Anything but what the member holds
    is refused with 'TypeException'.
    """
    if isinstance(value, (list, tuple)):
      value = QList[QQuickItemPrivate.ChangeListener](value)
    if not isinstance(value, QList[QQuickItemPrivate.ChangeListener]):
      raise TypeException(
          'changeListeners', value, QList[QQuickItemPrivate.ChangeListener])
    #  writes the data member QList<QQuickItemPrivate::ChangeListener>
    #      QQuickItemPrivate::changeListeners
    self.uglySide.call(
        'ritual_set_17QQuickItemPrivate15changeListeners',
        self._valueOf(value),
    )

  @_stateGroup.SET
  def _setStateGroup(self, value: QQuickStateGroup) -> None:
    """
    Writes Qt's data member 'QQuickStateGroup *
    QQuickItemPrivate::_stateGroup'. Anything but what the member holds is
    refused with 'TypeException'.
    """
    from . import QQuickStateGroup
    if not isinstance(value, (QQuickStateGroup, NoneType)):
      raise TypeException('_stateGroup', value, QQuickStateGroup, NoneType)
    #  writes the data member QQuickStateGroup *
    #      QQuickItemPrivate::_stateGroup
    self.uglySide.call(
        'ritual_set_17QQuickItemPrivate11_stateGroup',
        self._addressOf(value),
    )

  @flags.SET
  def _setFlags(self, value: int) -> None:
    """
    Writes Qt's data member 'quint32 QQuickItemPrivate::flags'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('flags', value, int)
    #  writes the data member quint32 QQuickItemPrivate::flags
    self.uglySide.call('ritual_set_17QQuickItemPrivate5flags', value)

  @widthValidFlag.SET
  def _setWidthValidFlag(self, value: int) -> None:
    """
    Writes Qt's data member 'quint32 QQuickItemPrivate::widthValidFlag'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('widthValidFlag', value, int)
    #  writes the data member quint32 QQuickItemPrivate::widthValidFlag
    self.uglySide.call(
        'ritual_set_17QQuickItemPrivate14widthValidFlag', value,
    )

  @heightValidFlag.SET
  def _setHeightValidFlag(self, value: int) -> None:
    """
    Writes Qt's data member 'quint32 QQuickItemPrivate::heightValidFlag'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('heightValidFlag', value, int)
    #  writes the data member quint32 QQuickItemPrivate::heightValidFlag
    self.uglySide.call(
        'ritual_set_17QQuickItemPrivate15heightValidFlag', value,
    )

  @componentComplete.SET
  def _setComponentComplete(self, value: int) -> None:
    """
    Writes Qt's data member 'quint32 QQuickItemPrivate::componentComplete'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('componentComplete', value, int)
    #  writes the data member quint32 QQuickItemPrivate::componentComplete
    self.uglySide.call(
        'ritual_set_17QQuickItemPrivate17componentComplete', value,
    )

  @keepMouse.SET
  def _setKeepMouse(self, value: int) -> None:
    """
    Writes Qt's data member 'quint32 QQuickItemPrivate::keepMouse'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('keepMouse', value, int)
    #  writes the data member quint32 QQuickItemPrivate::keepMouse
    self.uglySide.call('ritual_set_17QQuickItemPrivate9keepMouse', value)

  @keepTouch.SET
  def _setKeepTouch(self, value: int) -> None:
    """
    Writes Qt's data member 'quint32 QQuickItemPrivate::keepTouch'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('keepTouch', value, int)
    #  writes the data member quint32 QQuickItemPrivate::keepTouch
    self.uglySide.call('ritual_set_17QQuickItemPrivate9keepTouch', value)

  @hoverEnabled.SET
  def _setHoverEnabled(self, value: int) -> None:
    """
    Writes Qt's data member 'quint32 QQuickItemPrivate::hoverEnabled'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('hoverEnabled', value, int)
    #  writes the data member quint32 QQuickItemPrivate::hoverEnabled
    self.uglySide.call('ritual_set_17QQuickItemPrivate12hoverEnabled', value)

  @smooth.SET
  def _setSmooth(self, value: int) -> None:
    """
    Writes Qt's data member 'quint32 QQuickItemPrivate::smooth'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('smooth', value, int)
    #  writes the data member quint32 QQuickItemPrivate::smooth
    self.uglySide.call('ritual_set_17QQuickItemPrivate6smooth', value)

  @antialiasing.SET
  def _setAntialiasing(self, value: int) -> None:
    """
    Writes Qt's data member 'quint32 QQuickItemPrivate::antialiasing'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('antialiasing', value, int)
    #  writes the data member quint32 QQuickItemPrivate::antialiasing
    self.uglySide.call('ritual_set_17QQuickItemPrivate12antialiasing', value)

  @focus.SET
  def _setFocus(self, value: int) -> None:
    """
    Writes Qt's data member 'quint32 QQuickItemPrivate::focus'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('focus', value, int)
    #  writes the data member quint32 QQuickItemPrivate::focus
    self.uglySide.call('ritual_set_17QQuickItemPrivate5focus', value)

  @activeFocus.SET
  def _setActiveFocus(self, value: int) -> None:
    """
    Writes Qt's data member 'quint32 QQuickItemPrivate::activeFocus'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('activeFocus', value, int)
    #  writes the data member quint32 QQuickItemPrivate::activeFocus
    self.uglySide.call('ritual_set_17QQuickItemPrivate11activeFocus', value)

  @notifiedFocus.SET
  def _setNotifiedFocus(self, value: int) -> None:
    """
    Writes Qt's data member 'quint32 QQuickItemPrivate::notifiedFocus'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('notifiedFocus', value, int)
    #  writes the data member quint32 QQuickItemPrivate::notifiedFocus
    self.uglySide.call(
        'ritual_set_17QQuickItemPrivate13notifiedFocus', value,
    )

  @notifiedActiveFocus.SET
  def _setNotifiedActiveFocus(self, value: int) -> None:
    """
    Writes Qt's data member 'quint32 QQuickItemPrivate::notifiedActiveFocus'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('notifiedActiveFocus', value, int)
    #  writes the data member quint32 QQuickItemPrivate::notifiedActiveFocus
    self.uglySide.call(
        'ritual_set_17QQuickItemPrivate19notifiedActiveFocus', value,
    )

  @filtersChildMouseEvents.SET
  def _setFiltersChildMouseEvents(self, value: int) -> None:
    """
    Writes Qt's data member 'quint32
    QQuickItemPrivate::filtersChildMouseEvents'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('filtersChildMouseEvents', value, int)
    #  writes the data member quint32
    #      QQuickItemPrivate::filtersChildMouseEvents
    self.uglySide.call(
        'ritual_set_17QQuickItemPrivate23filtersChildMouseEvents', value,
    )

  @explicitVisible.SET
  def _setExplicitVisible(self, value: int) -> None:
    """
    Writes Qt's data member 'quint32 QQuickItemPrivate::explicitVisible'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('explicitVisible', value, int)
    #  writes the data member quint32 QQuickItemPrivate::explicitVisible
    self.uglySide.call(
        'ritual_set_17QQuickItemPrivate15explicitVisible', value,
    )

  @effectiveVisible.SET
  def _setEffectiveVisible(self, value: int) -> None:
    """
    Writes Qt's data member 'quint32 QQuickItemPrivate::effectiveVisible'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('effectiveVisible', value, int)
    #  writes the data member quint32 QQuickItemPrivate::effectiveVisible
    self.uglySide.call(
        'ritual_set_17QQuickItemPrivate16effectiveVisible', value,
    )

  @explicitEnable.SET
  def _setExplicitEnable(self, value: int) -> None:
    """
    Writes Qt's data member 'quint32 QQuickItemPrivate::explicitEnable'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('explicitEnable', value, int)
    #  writes the data member quint32 QQuickItemPrivate::explicitEnable
    self.uglySide.call(
        'ritual_set_17QQuickItemPrivate14explicitEnable', value,
    )

  @effectiveEnable.SET
  def _setEffectiveEnable(self, value: int) -> None:
    """
    Writes Qt's data member 'quint32 QQuickItemPrivate::effectiveEnable'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('effectiveEnable', value, int)
    #  writes the data member quint32 QQuickItemPrivate::effectiveEnable
    self.uglySide.call(
        'ritual_set_17QQuickItemPrivate15effectiveEnable', value,
    )

  @polishScheduled.SET
  def _setPolishScheduled(self, value: int) -> None:
    """
    Writes Qt's data member 'quint32 QQuickItemPrivate::polishScheduled'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('polishScheduled', value, int)
    #  writes the data member quint32 QQuickItemPrivate::polishScheduled
    self.uglySide.call(
        'ritual_set_17QQuickItemPrivate15polishScheduled', value,
    )

  @inheritedLayoutMirror.SET
  def _setInheritedLayoutMirror(self, value: int) -> None:
    """
    Writes Qt's data member 'quint32
    QQuickItemPrivate::inheritedLayoutMirror'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('inheritedLayoutMirror', value, int)
    #  writes the data member quint32
    #      QQuickItemPrivate::inheritedLayoutMirror
    self.uglySide.call(
        'ritual_set_17QQuickItemPrivate21inheritedLayoutMirror', value,
    )

  @effectiveLayoutMirror.SET
  def _setEffectiveLayoutMirror(self, value: int) -> None:
    """
    Writes Qt's data member 'quint32
    QQuickItemPrivate::effectiveLayoutMirror'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('effectiveLayoutMirror', value, int)
    #  writes the data member quint32
    #      QQuickItemPrivate::effectiveLayoutMirror
    self.uglySide.call(
        'ritual_set_17QQuickItemPrivate21effectiveLayoutMirror', value,
    )

  @isMirrorImplicit.SET
  def _setIsMirrorImplicit(self, value: int) -> None:
    """
    Writes Qt's data member 'quint32 QQuickItemPrivate::isMirrorImplicit'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('isMirrorImplicit', value, int)
    #  writes the data member quint32 QQuickItemPrivate::isMirrorImplicit
    self.uglySide.call(
        'ritual_set_17QQuickItemPrivate16isMirrorImplicit', value,
    )

  @inheritMirrorFromParent.SET
  def _setInheritMirrorFromParent(self, value: int) -> None:
    """
    Writes Qt's data member 'quint32
    QQuickItemPrivate::inheritMirrorFromParent'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('inheritMirrorFromParent', value, int)
    #  writes the data member quint32
    #      QQuickItemPrivate::inheritMirrorFromParent
    self.uglySide.call(
        'ritual_set_17QQuickItemPrivate23inheritMirrorFromParent', value,
    )

  @inheritMirrorFromItem.SET
  def _setInheritMirrorFromItem(self, value: int) -> None:
    """
    Writes Qt's data member 'quint32
    QQuickItemPrivate::inheritMirrorFromItem'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('inheritMirrorFromItem', value, int)
    #  writes the data member quint32
    #      QQuickItemPrivate::inheritMirrorFromItem
    self.uglySide.call(
        'ritual_set_17QQuickItemPrivate21inheritMirrorFromItem', value,
    )

  @isAccessible.SET
  def _setIsAccessible(self, value: int) -> None:
    """
    Writes Qt's data member 'quint32 QQuickItemPrivate::isAccessible'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('isAccessible', value, int)
    #  writes the data member quint32 QQuickItemPrivate::isAccessible
    self.uglySide.call('ritual_set_17QQuickItemPrivate12isAccessible', value)

  @culled.SET
  def _setCulled(self, value: int) -> None:
    """
    Writes Qt's data member 'quint32 QQuickItemPrivate::culled'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('culled', value, int)
    #  writes the data member quint32 QQuickItemPrivate::culled
    self.uglySide.call('ritual_set_17QQuickItemPrivate6culled', value)

  @hasCursor.SET
  def _setHasCursor(self, value: int) -> None:
    """
    Writes Qt's data member 'quint32 QQuickItemPrivate::hasCursor'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('hasCursor', value, int)
    #  writes the data member quint32 QQuickItemPrivate::hasCursor
    self.uglySide.call('ritual_set_17QQuickItemPrivate9hasCursor', value)

  @subtreeCursorEnabled.SET
  def _setSubtreeCursorEnabled(self, value: int) -> None:
    """
    Writes Qt's data member 'quint32
    QQuickItemPrivate::subtreeCursorEnabled'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('subtreeCursorEnabled', value, int)
    #  writes the data member quint32 QQuickItemPrivate::subtreeCursorEnabled
    self.uglySide.call(
        'ritual_set_17QQuickItemPrivate20subtreeCursorEnabled', value,
    )

  @subtreeHoverEnabled.SET
  def _setSubtreeHoverEnabled(self, value: int) -> None:
    """
    Writes Qt's data member 'quint32 QQuickItemPrivate::subtreeHoverEnabled'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('subtreeHoverEnabled', value, int)
    #  writes the data member quint32 QQuickItemPrivate::subtreeHoverEnabled
    self.uglySide.call(
        'ritual_set_17QQuickItemPrivate19subtreeHoverEnabled', value,
    )

  @activeFocusOnTab.SET
  def _setActiveFocusOnTab(self, value: int) -> None:
    """
    Writes Qt's data member 'quint32 QQuickItemPrivate::activeFocusOnTab'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('activeFocusOnTab', value, int)
    #  writes the data member quint32 QQuickItemPrivate::activeFocusOnTab
    self.uglySide.call(
        'ritual_set_17QQuickItemPrivate16activeFocusOnTab', value,
    )

  @implicitAntialiasing.SET
  def _setImplicitAntialiasing(self, value: int) -> None:
    """
    Writes Qt's data member 'quint32
    QQuickItemPrivate::implicitAntialiasing'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('implicitAntialiasing', value, int)
    #  writes the data member quint32 QQuickItemPrivate::implicitAntialiasing
    self.uglySide.call(
        'ritual_set_17QQuickItemPrivate20implicitAntialiasing', value,
    )

  @antialiasingValid.SET
  def _setAntialiasingValid(self, value: int) -> None:
    """
    Writes Qt's data member 'quint32 QQuickItemPrivate::antialiasingValid'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('antialiasingValid', value, int)
    #  writes the data member quint32 QQuickItemPrivate::antialiasingValid
    self.uglySide.call(
        'ritual_set_17QQuickItemPrivate17antialiasingValid', value,
    )

  @isTabFence.SET
  def _setIsTabFence(self, value: int) -> None:
    """
    Writes Qt's data member 'quint32 QQuickItemPrivate::isTabFence'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('isTabFence', value, int)
    #  writes the data member quint32 QQuickItemPrivate::isTabFence
    self.uglySide.call('ritual_set_17QQuickItemPrivate10isTabFence', value)

  @replayingPressEvent.SET
  def _setReplayingPressEvent(self, value: int) -> None:
    """
    Writes Qt's data member 'quint32 QQuickItemPrivate::replayingPressEvent'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('replayingPressEvent', value, int)
    #  writes the data member quint32 QQuickItemPrivate::replayingPressEvent
    self.uglySide.call(
        'ritual_set_17QQuickItemPrivate19replayingPressEvent', value,
    )

  @touchEnabled.SET
  def _setTouchEnabled(self, value: int) -> None:
    """
    Writes Qt's data member 'quint32 QQuickItemPrivate::touchEnabled'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('touchEnabled', value, int)
    #  writes the data member quint32 QQuickItemPrivate::touchEnabled
    self.uglySide.call('ritual_set_17QQuickItemPrivate12touchEnabled', value)

  @hasCursorHandler.SET
  def _setHasCursorHandler(self, value: int) -> None:
    """
    Writes Qt's data member 'quint32 QQuickItemPrivate::hasCursorHandler'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('hasCursorHandler', value, int)
    #  writes the data member quint32 QQuickItemPrivate::hasCursorHandler
    self.uglySide.call(
        'ritual_set_17QQuickItemPrivate16hasCursorHandler', value,
    )

  @maybeHasSubsceneDeliveryAgent.SET
  def _setMaybeHasSubsceneDeliveryAgent(self, value: int) -> None:
    """
    Writes Qt's data member 'quint32
    QQuickItemPrivate::maybeHasSubsceneDeliveryAgent'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('maybeHasSubsceneDeliveryAgent', value, int)
    #  writes the data member quint32
    #      QQuickItemPrivate::maybeHasSubsceneDeliveryAgent
    self.uglySide.call(
        'ritual_set_17QQuickItemPrivate29maybeHasSubsceneDeliveryAgent',
        value,
    )

  @subtreeTransformChangedEnabled.SET
  def _setSubtreeTransformChangedEnabled(self, value: int) -> None:
    """
    Writes Qt's data member 'quint32
    QQuickItemPrivate::subtreeTransformChangedEnabled'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('subtreeTransformChangedEnabled', value, int)
    #  writes the data member quint32
    #      QQuickItemPrivate::subtreeTransformChangedEnabled
    self.uglySide.call(
        'ritual_set_17QQuickItemPrivate30subtreeTransformChangedEnabled',
        value,
    )

  @inDestructor.SET
  def _setInDestructor(self, value: int) -> None:
    """
    Writes Qt's data member 'quint32 QQuickItemPrivate::inDestructor'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('inDestructor', value, int)
    #  writes the data member quint32 QQuickItemPrivate::inDestructor
    self.uglySide.call('ritual_set_17QQuickItemPrivate12inDestructor', value)

  @focusReason.SET
  def _setFocusReason(self, value: int) -> None:
    """
    Writes Qt's data member 'quint32 QQuickItemPrivate::focusReason'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('focusReason', value, int)
    #  writes the data member quint32 QQuickItemPrivate::focusReason
    self.uglySide.call('ritual_set_17QQuickItemPrivate11focusReason', value)

  @focusPolicy.SET
  def _setFocusPolicy(self, value: int) -> None:
    """
    Writes Qt's data member 'quint32 QQuickItemPrivate::focusPolicy'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('focusPolicy', value, int)
    #  writes the data member quint32 QQuickItemPrivate::focusPolicy
    self.uglySide.call('ritual_set_17QQuickItemPrivate11focusPolicy', value)

  @eventHandlingChildrenWithinBounds.SET
  def _setEventHandlingChildrenWithinBounds(self, value: int) -> None:
    """
    Writes Qt's data member 'quint32
    QQuickItemPrivate::eventHandlingChildrenWithinBounds'. Anything but what
    the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('eventHandlingChildrenWithinBounds', value, int)
    #  writes the data member quint32
    #      QQuickItemPrivate::eventHandlingChildrenWithinBounds
    self.uglySide.call(
        'ritual_set_17QQuickItemPrivate33eventHandlingChildrenWithinBounds',
        value,
    )

  @eventHandlingChildrenWithinBoundsSet.SET
  def _setEventHandlingChildrenWithinBoundsSet(self, value: int) -> None:
    """
    Writes Qt's data member 'quint32
    QQuickItemPrivate::eventHandlingChildrenWithinBoundsSet'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('eventHandlingChildrenWithinBoundsSet', value, int)
    #  writes the data member quint32
    #      QQuickItemPrivate::eventHandlingChildrenWithinBoundsSet
    self.uglySide.call(
        'ritual_set_17QQuickItemPrivate36eventHandlingChildrenWithinBoundsS'
        'et',
        value,
    )

  @customOverlay.SET
  def _setCustomOverlay(self, value: int) -> None:
    """
    Writes Qt's data member 'quint32 QQuickItemPrivate::customOverlay'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('customOverlay', value, int)
    #  writes the data member quint32 QQuickItemPrivate::customOverlay
    self.uglySide.call(
        'ritual_set_17QQuickItemPrivate13customOverlay', value,
    )

  @dirtyAttributes.SET
  def _setDirtyAttributes(self, value: int) -> None:
    """
    Writes Qt's data member 'quint32 QQuickItemPrivate::dirtyAttributes'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('dirtyAttributes', value, int)
    #  writes the data member quint32 QQuickItemPrivate::dirtyAttributes
    self.uglySide.call(
        'ritual_set_17QQuickItemPrivate15dirtyAttributes', value,
    )

  @nextDirtyItem.SET
  def _setNextDirtyItem(self, value: QQuickItem) -> None:
    """
    Writes Qt's data member 'QQuickItem * QQuickItemPrivate::nextDirtyItem'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (QQuickItem, NoneType)):
      raise TypeException('nextDirtyItem', value, QQuickItem, NoneType)
    #  writes the data member QQuickItem * QQuickItemPrivate::nextDirtyItem
    self.uglySide.call(
        'ritual_set_17QQuickItemPrivate13nextDirtyItem',
        self._addressOf(value),
    )

  @window.SET
  def _setWindow(self, value: QQuickWindow) -> None:
    """
    Writes Qt's data member 'QQuickWindow * QQuickItemPrivate::window'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    from . import QQuickWindow
    if not isinstance(value, (QQuickWindow, NoneType)):
      raise TypeException('window', value, QQuickWindow, NoneType)
    #  writes the data member QQuickWindow * QQuickItemPrivate::window
    self.uglySide.call(
        'ritual_set_17QQuickItemPrivate6window', self._addressOf(value),
    )

  @windowRefCount.SET
  def _setWindowRefCount(self, value: int) -> None:
    """
    Writes Qt's data member 'int QQuickItemPrivate::windowRefCount'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('windowRefCount', value, int)
    #  writes the data member int QQuickItemPrivate::windowRefCount
    self.uglySide.call(
        'ritual_set_17QQuickItemPrivate14windowRefCount', value,
    )

  @parentItem.SET
  def _setParentItem(self, value: QQuickItem) -> None:
    """
    Writes Qt's data member 'QQuickItem * QQuickItemPrivate::parentItem'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (QQuickItem, NoneType)):
      raise TypeException('parentItem', value, QQuickItem, NoneType)
    #  writes the data member QQuickItem * QQuickItemPrivate::parentItem
    self.uglySide.call(
        'ritual_set_17QQuickItemPrivate10parentItem', self._addressOf(value),
    )

  @childItems.SET
  def _setChildItems(self, value: QList[QQuickItem]) -> None:
    """
    Writes Qt's data member 'QList<QQuickItem *>
    QQuickItemPrivate::childItems'. Anything but what the member holds is
    refused with 'TypeException'.
    """
    if isinstance(value, (list, tuple)):
      value = QList[QQuickItem](value)
    if not isinstance(value, QList[QQuickItem]):
      raise TypeException('childItems', value, QList[QQuickItem])
    #  writes the data member QList<QQuickItem *>
    #      QQuickItemPrivate::childItems
    self.uglySide.call(
        'ritual_set_17QQuickItemPrivate10childItems', self._valueOf(value),
    )

  @implicitWidth.SET
  def _setImplicitWidth(self, value: float) -> None:
    """
    Writes Qt's data member 'qreal QQuickItemPrivate::implicitWidth'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (int, float)):
      raise TypeException('implicitWidth', value, int, float)
    #  writes the data member qreal QQuickItemPrivate::implicitWidth
    self.uglySide.call(
        'ritual_set_17QQuickItemPrivate13implicitWidth', value,
    )

  @implicitHeight.SET
  def _setImplicitHeight(self, value: float) -> None:
    """
    Writes Qt's data member 'qreal QQuickItemPrivate::implicitHeight'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (int, float)):
      raise TypeException('implicitHeight', value, int, float)
    #  writes the data member qreal QQuickItemPrivate::implicitHeight
    self.uglySide.call(
        'ritual_set_17QQuickItemPrivate14implicitHeight', value,
    )

  @baselineOffset.SET
  def _setBaselineOffset(self, value: float) -> None:
    """
    Writes Qt's data member 'qreal QQuickItemPrivate::baselineOffset'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (int, float)):
      raise TypeException('baselineOffset', value, int, float)
    #  writes the data member qreal QQuickItemPrivate::baselineOffset
    self.uglySide.call(
        'ritual_set_17QQuickItemPrivate14baselineOffset', value,
    )

  @transforms.SET
  def _setTransforms(self, value: QList[QQuickTransform]) -> None:
    """
    Writes Qt's data member 'QList<QQuickTransform *>
    QQuickItemPrivate::transforms'. Anything but what the member holds is
    refused with 'TypeException'.
    """
    from . import QQuickTransform
    if isinstance(value, (list, tuple)):
      value = QList[QQuickTransform](value)
    if not isinstance(value, QList[QQuickTransform]):
      raise TypeException('transforms', value, QList[QQuickTransform])
    #  writes the data member QList<QQuickTransform *>
    #      QQuickItemPrivate::transforms
    self.uglySide.call(
        'ritual_set_17QQuickItemPrivate10transforms', self._valueOf(value),
    )

  @itemNodeInstance.SET
  def _setItemNodeInstance(self, value: QSGTransformNode) -> None:
    """
    Writes Qt's data member 'QSGTransformNode *
    QQuickItemPrivate::itemNodeInstance'. Anything but what the member holds
    is refused with 'TypeException'.
    """
    from . import QSGTransformNode
    if not isinstance(value, (QSGTransformNode, NoneType)):
      raise TypeException(
          'itemNodeInstance', value, QSGTransformNode, NoneType)
    #  writes the data member QSGTransformNode *
    #      QQuickItemPrivate::itemNodeInstance
    self.uglySide.call(
        'ritual_set_17QQuickItemPrivate16itemNodeInstance',
        self._addressOf(value, 'QSGTransformNode'),
    )

  @paintNode.SET
  def _setPaintNode(self, value: QSGNode) -> None:
    """
    Writes Qt's data member 'QSGNode * QQuickItemPrivate::paintNode'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    from . import QSGNode
    if not isinstance(value, (QSGNode, NoneType)):
      raise TypeException('paintNode', value, QSGNode, NoneType)
    #  writes the data member QSGNode * QQuickItemPrivate::paintNode
    self.uglySide.call(
        'ritual_set_17QQuickItemPrivate9paintNode',
        self._addressOf(value, 'QSGNode'),
    )

  @szPolicy.SET
  def _setSzPolicy(self, value: QLayoutPolicy) -> None:
    """
    Writes Qt's data member 'QLayoutPolicy QQuickItemPrivate::szPolicy'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    from ..QtGui import QLayoutPolicy
    if not isinstance(value, QLayoutPolicy):
      raise TypeException('szPolicy', value, QLayoutPolicy)
    #  writes the data member QLayoutPolicy QQuickItemPrivate::szPolicy
    self.uglySide.call(
        'ritual_set_17QQuickItemPrivate8szPolicy', self._valueOf(value),
    )

  @overload(str)
  def setState(self, state: str) -> None:
    """
    Calls Qt's 'void QQuickItemPrivate::setState(const QString &a0)'.

    Qt's own words: https://doc.qt.io/qt-6/qquickitemprivate.html#setState

    Parameters
    ----------

    state : str
      Passed on as it is: a QString is made of it for the call.
    """
    #  void QQuickItemPrivate::setState(const QString &a0)
    self.uglySide.call(
        'ritual_ZN17QQuickItemPrivate8setStateERK7QString', state,
    )

  @overload(QObject)
  @overload(NoneType)
  def setContextMenu(self, menu: Optional[QObject]) -> Optional[QObject]:
    """
    Calls Qt's 'QObject *QQuickItemPrivate::setContextMenu(QObject *menu)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickitemprivate.html#setContextMenu

    Parameters
    ----------

    menu : Optional[QObject]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    Returns
    -------

    Optional[QObject]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QObject *QQuickItemPrivate::setContextMenu(QObject *menu)
    address = self.uglySide.call(
        'ritual_ZN17QQuickItemPrivate14setContextMenuEP7QObject',
        self._addressOf(menu, 'QObject'),
    )
    from ..QtCore import QObject
    return QObject._cuteAt(address)

  @overload(bool)
  def setCulled(self, cull: bool) -> None:
    """
    Calls Qt's 'void QQuickItemPrivate::setCulled(bool a0)'.

    Qt's own words: https://doc.qt.io/qt-6/qquickitemprivate.html#setCulled

    Parameters
    ----------

    cull : bool
      Passed on as it is.
    """
    #  void QQuickItemPrivate::setCulled(bool a0)
    self.uglySide.call('ritual_ZN17QQuickItemPrivate9setCulledEb', cull)

  @overload(QEvent.Type)
  def setFocusIfNeeded(self, eventType: QEvent.Type) -> bool:
    """
    Calls Qt's 'bool QQuickItemPrivate::setFocusIfNeeded(QEvent::Type a0)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickitemprivate.html#setFocusIfNeeded

    Parameters
    ----------

    eventType : QEvent.Type
      Passed on as its number.
    """
    #  bool QQuickItemPrivate::setFocusIfNeeded(QEvent::Type a0)
    return self.uglySide.call(
        'ritual_ZN17QQuickItemPrivate16setFocusIfNeededEN6QEvent4TypeE',
        eventType.value,
    )

  @overload(Qt.FocusReason)
  def setLastFocusChangeReason(self, reason: Qt.FocusReason) -> bool:
    """
    Calls Qt's 'bool
    QQuickItemPrivate::setLastFocusChangeReason(Qt::FocusReason reason)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickitemprivate.html#setLastFocusChangeReason

    Parameters
    ----------

    reason : Qt.FocusReason
      Passed on as its number.
    """
    #  bool QQuickItemPrivate::setLastFocusChangeReason(Qt::FocusReason
    #      reason)
    ritual = (
        'ritual_ZN17QQuickItemPrivate24setLastFocusChangeReasonEN2Qt11Focus'
        'ReasonE')
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZN17QQuickItemPrivate24setLastFocusChangeReasonEN2Qt1'
          '1FocusReasonE')
    return self.uglySide.call(ritual, reason.value)

  @overload(float)
  def setX(self, x: float) -> None:
    """
    Calls Qt's 'void QQuickItemPrivate::setX(qreal x)'.

    Qt's own words: https://doc.qt.io/qt-6/qquickitemprivate.html#setX

    Parameters
    ----------

    x : float
      Passed on as it is.
    """
    #  void QQuickItemPrivate::setX(qreal x)
    self.uglySide.call('ritual_ZN17QQuickItemPrivate4setXEd', x)

  @overload(float)
  def setY(self, y: float) -> None:
    """
    Calls Qt's 'void QQuickItemPrivate::setY(qreal y)'.

    Qt's own words: https://doc.qt.io/qt-6/qquickitemprivate.html#setY

    Parameters
    ----------

    y : float
      Passed on as it is.
    """
    #  void QQuickItemPrivate::setY(qreal y)
    self.uglySide.call('ritual_ZN17QQuickItemPrivate4setYEd', y)

  @overload(float)
  def setWidth(self, width: float) -> None:
    """
    Calls Qt's 'void QQuickItemPrivate::setWidth(qreal width)'.

    Qt's own words: https://doc.qt.io/qt-6/qquickitemprivate.html#setWidth

    Parameters
    ----------

    width : float
      Passed on as it is.
    """
    #  void QQuickItemPrivate::setWidth(qreal width)
    self.uglySide.call('ritual_ZN17QQuickItemPrivate8setWidthEd', width)

  @overload(float)
  def setHeight(self, height: float) -> None:
    """
    Calls Qt's 'void QQuickItemPrivate::setHeight(qreal height)'.

    Qt's own words: https://doc.qt.io/qt-6/qquickitemprivate.html#setHeight

    Parameters
    ----------

    height : float
      Passed on as it is.
    """
    #  void QQuickItemPrivate::setHeight(qreal height)
    self.uglySide.call('ritual_ZN17QQuickItemPrivate9setHeightEd', height)

  def setAccessible(self) -> None:
    """
    Calls Qt's 'void QQuickItemPrivate::setAccessible()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickitemprivate.html#setAccessible
    """
    #  void QQuickItemPrivate::setAccessible()
    self.uglySide.call('ritual_ZN17QQuickItemPrivate13setAccessibleEv')

  @overload(bool)
  def setImplicitAntialiasing(self, antialiasing: bool) -> None:
    """
    Calls Qt's 'void QQuickItemPrivate::setImplicitAntialiasing(bool
    antialiasing)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickitemprivate.html#setImplicitAntialiasing

    Parameters
    ----------

    antialiasing : bool
      Passed on as it is.
    """
    #  void QQuickItemPrivate::setImplicitAntialiasing(bool antialiasing)
    self.uglySide.call(
        'ritual_ZN17QQuickItemPrivate23setImplicitAntialiasingEb',
        antialiasing,
    )

  @overload(bool, bool)
  def setImplicitLayoutMirror(self, mirror: bool, inherit: bool) -> None:
    """
    Calls Qt's 'void QQuickItemPrivate::setImplicitLayoutMirror(bool mirror,
    bool inherit)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickitemprivate.html#setImplicitLayoutMirror

    Parameters
    ----------

    mirror : bool
      Passed on as it is.

    inherit : bool
      Passed on as it is.
    """
    #  void QQuickItemPrivate::setImplicitLayoutMirror(bool mirror, bool
    #      inherit)
    self.uglySide.call(
        'ritual_ZN17QQuickItemPrivate23setImplicitLayoutMirrorEbb',
        mirror, inherit,
    )

  @overload(bool)
  def setLayoutMirror(self, mirror: bool) -> None:
    """
    Calls Qt's 'void QQuickItemPrivate::setLayoutMirror(bool mirror)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickitemprivate.html#setLayoutMirror

    Parameters
    ----------

    mirror : bool
      Passed on as it is.
    """
    #  void QQuickItemPrivate::setLayoutMirror(bool mirror)
    self.uglySide.call(
        'ritual_ZN17QQuickItemPrivate15setLayoutMirrorEb', mirror,
    )

  @overload(bool)
  def setVisible(self, visible: bool) -> None:
    """
    Calls Qt's 'void QQuickItemPrivate::setVisible(bool visible)'.

    Qt's own words: https://doc.qt.io/qt-6/qquickitemprivate.html#setVisible

    Parameters
    ----------

    visible : bool
      Passed on as it is.
    """
    #  void QQuickItemPrivate::setVisible(bool visible)
    ritual = 'ritual_ZN17QQuickItemPrivate10setVisibleEb'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZN17QQuickItemPrivate10setVisibleEb'
    self.uglySide.call(ritual, visible)

  @overload(bool)
  def setTransparentForPositioner(self, trans: bool) -> None:
    """
    Calls Qt's 'void QQuickItemPrivate::setTransparentForPositioner(bool
    trans)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickitemprivate.html#setTransparentForPositioner

    Parameters
    ----------

    trans : bool
      Passed on as it is.
    """
    #  void QQuickItemPrivate::setTransparentForPositioner(bool trans)
    self.uglySide.call(
        'ritual_ZN17QQuickItemPrivate27setTransparentForPositionerEb', trans,
    )

  @overload(bool)
  def setEffectiveVisibleRecur(self, newEffectiveVisible: bool) -> bool:
    """
    Calls Qt's 'bool QQuickItemPrivate::setEffectiveVisibleRecur(bool a0)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickitemprivate.html#setEffectiveVisibleRecur

    Parameters
    ----------

    newEffectiveVisible : bool
      Passed on as it is.
    """
    #  bool QQuickItemPrivate::setEffectiveVisibleRecur(bool a0)
    return self.uglySide.call(
        'ritual_ZN17QQuickItemPrivate24setEffectiveVisibleRecurEb',
        newEffectiveVisible,
    )

  @overload(QQuickItem, bool)
  @overload(NoneType, bool)
  def setEffectiveEnableRecur(
      self,
      scope: Optional[QQuickItem],
      newEffectiveEnable: bool,
  ) -> None:
    """
    Calls Qt's 'void QQuickItemPrivate::setEffectiveEnableRecur(QQuickItem
    *scope, bool a1)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickitemprivate.html#setEffectiveEnableRecur

    Parameters
    ----------

    scope : Optional[QQuickItem]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    newEffectiveEnable : bool
      Passed on as it is.
    """
    #  void QQuickItemPrivate::setEffectiveEnableRecur(QQuickItem *scope,
    #      bool a1)
    self.uglySide.call(
        'ritual_ZN17QQuickItemPrivate23setEffectiveEnableRecurEP10QQuickIte'
        'mb',
        self._addressOf(scope), newEffectiveEnable,
    )

  @overload(bool)
  def setHasCursorInChild(self, hasCursor: bool) -> None:
    """
    Calls Qt's 'void QQuickItemPrivate::setHasCursorInChild(bool hasCursor)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickitemprivate.html#setHasCursorInChild

    Parameters
    ----------

    hasCursor : bool
      Passed on as it is.
    """
    #  void QQuickItemPrivate::setHasCursorInChild(bool hasCursor)
    self.uglySide.call(
        'ritual_ZN17QQuickItemPrivate19setHasCursorInChildEb', hasCursor,
    )

  @overload(bool)
  def setHasHoverInChild(self, hasHover: bool) -> None:
    """
    Calls Qt's 'void QQuickItemPrivate::setHasHoverInChild(bool hasHover)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickitemprivate.html#setHasHoverInChild

    Parameters
    ----------

    hasHover : bool
      Passed on as it is.
    """
    #  void QQuickItemPrivate::setHasHoverInChild(bool hasHover)
    self.uglySide.call(
        'ritual_ZN17QQuickItemPrivate18setHasHoverInChildEb', hasHover,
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
    Notes what was given, for Qt's 'QQuickItemPrivate::QQuickItemPrivate()',
    which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickitemprivate.html#QQuickItemPrivate
    """
    #  QQuickItemPrivate::QQuickItemPrivate()
    self._noteCreation(QQuickItemPrivate, lambda: Rituals.callFrom(
        'QtQuick', 'ritual_ZN17QQuickItemPrivateC1Ev',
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

  def q_func(self) -> Optional[QQuickItem]:
    """
    Calls Qt's 'QQuickItem *QQuickItemPrivate::q_func()'.

    Qt's own words: https://doc.qt.io/qt-6/qquickitemprivate.html#q_func

    Returns
    -------

    Optional[QQuickItem]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QQuickItem *QQuickItemPrivate::q_func()
    address = self.uglySide.call('ritual_ZN17QQuickItemPrivate6q_funcEv')
    return QQuickItem._cuteAt(address)

  @overload(QQuickItem)
  @overload(NoneType)
  def init(self, parent: Optional[QQuickItem]) -> None:
    """
    Calls Qt's 'void QQuickItemPrivate::init(QQuickItem *parent)'.

    Qt's own words: https://doc.qt.io/qt-6/qquickitemprivate.html#init

    Parameters
    ----------

    parent : Optional[QQuickItem]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QQuickItemPrivate::init(QQuickItem *parent)
    self.uglySide.call(
        'ritual_ZN17QQuickItemPrivate4initEP10QQuickItem',
        self._addressOf(parent),
    )

  @overload(QTouchEvent, bool, QMutableTouchEvent)
  @overload(QTouchEvent, bool, NoneType)
  @overload(NoneType, bool, QMutableTouchEvent)
  @overload(NoneType, bool, NoneType)
  def localizedTouchEvent(
      self,
      event: Optional[QTouchEvent],
      isFiltering: bool,
      localized: Optional[QMutableTouchEvent],
  ) -> None:
    """
    Calls Qt's 'void QQuickItemPrivate::localizedTouchEvent(const QTouchEvent
    *event, bool isFiltering, QMutableTouchEvent *localized)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickitemprivate.html#localizedTouchEvent

    Parameters
    ----------

    event : Optional[QTouchEvent]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    isFiltering : bool
      Passed on as it is.

    localized : Optional[QMutableTouchEvent]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QQuickItemPrivate::localizedTouchEvent(const QTouchEvent *event,
    #      bool isFiltering, QMutableTouchEvent *localized)
    self.uglySide.call(
        'ritual_ZN17QQuickItemPrivate19localizedTouchEventEPK11QTouchEventb'
        'P18QMutableTouchEvent',
        self._addressOf(event), isFiltering, self._addressOf(localized),
    )

  @overload(QQuickPointerHandler)
  @overload(NoneType)
  def addPointerHandler(self, h: Optional[QQuickPointerHandler]) -> None:
    """
    Calls Qt's 'void
    QQuickItemPrivate::addPointerHandler(QQuickPointerHandler *h)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickitemprivate.html#addPointerHandler

    Parameters
    ----------

    h : Optional[QQuickPointerHandler]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QQuickItemPrivate::addPointerHandler(QQuickPointerHandler *h)
    ritual = (
        'ritual_ZN17QQuickItemPrivate17addPointerHandlerEP20QQuickPointerHa'
        'ndler')
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZN17QQuickItemPrivate17addPointerHandlerEP20QQuickPoi'
          'nterHandler')
    self.uglySide.call(ritual, self._addressOf(h))

  @overload(QQuickPointerHandler)
  @overload(NoneType)
  def removePointerHandler(self, h: Optional[QQuickPointerHandler]) -> None:
    """
    Calls Qt's 'void
    QQuickItemPrivate::removePointerHandler(QQuickPointerHandler *h)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickitemprivate.html#removePointerHandler

    Parameters
    ----------

    h : Optional[QQuickPointerHandler]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QQuickItemPrivate::removePointerHandler(QQuickPointerHandler *h)
    ritual = (
        'ritual_ZN17QQuickItemPrivate20removePointerHandlerEP20QQuickPointe'
        'rHandler')
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZN17QQuickItemPrivate20removePointerHandlerEP20QQuick'
          'PointerHandler')
    self.uglySide.call(ritual, self._addressOf(h))

  @overload(QMetaObject)
  @overload(NoneType)
  def attachedPropertyPropagator_parent(
      self,
      attachedType: Optional[QMetaObject],
  ) -> Optional[QtPrivate.QQuickAttachedPropertyPropagator]:
    """
    Calls Qt's 'QtPrivate::QQuickAttachedPropertyPropagator
    *QQuickItemPrivate::attachedPropertyPropagator_parent(const QMetaObject
    *attachedType)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickitemprivate.html

    Parameters
    ----------

    attachedType : Optional[QMetaObject]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    Returns
    -------

    Optional[QtPrivate.QQuickAttachedPropertyPropagator]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QtPrivate::QQuickAttachedPropertyPropagator
    #      *QQuickItemPrivate::attachedPropertyPropagator_parent(const
    #      QMetaObject *attachedType)
    ritual = (
        'ritual_ZN17QQuickItemPrivate33attachedPropertyPropagator_parentEPK'
        '11QMetaObject')
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZN17QQuickItemPrivate33attachedPropertyPropagator_par'
          'entEPK11QMetaObject')
    address = self.uglySide.call(
        ritual, self._addressOf(attachedType, 'QMetaObject'),
    )
    return QtPrivate.QQuickAttachedPropertyPropagator._cuteAt(address)

  @overload(QObject)
  @overload(NoneType)
  def _q_resourceObjectDeleted(self, object: Optional[QObject]) -> None:
    """
    Calls Qt's 'void QQuickItemPrivate::_q_resourceObjectDeleted(QObject
    *a0)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickitemprivate.html#_q_resourceObjectDeleted

    Parameters
    ----------

    object : Optional[QObject]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QQuickItemPrivate::_q_resourceObjectDeleted(QObject *a0)
    self.uglySide.call(
        'ritual_ZN17QQuickItemPrivate24_q_resourceObjectDeletedEP7QObject',
        self._addressOf(object, 'QObject'),
    )

  @overload(WAIT['QV4.ExecutionEngine'])
  @overload(NoneType)
  def _q_createJSWrapper(self, engine: Optional[QV4.ExecutionEngine]) -> int:
    """
    Calls Qt's 'quint64
    QQuickItemPrivate::_q_createJSWrapper(QQmlV4ExecutionEnginePtr engine)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickitemprivate.html#_q_createJSWrapper

    Parameters
    ----------

    engine : Optional[QV4.ExecutionEngine]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  quint64 QQuickItemPrivate::_q_createJSWrapper(QQmlV4ExecutionEnginePtr
    #      engine)
    return self.uglySide.call(
        'ritual_ZN17QQuickItemPrivate18_q_createJSWrapperEPN3QV415Execution'
        'EngineE',
        self._addressOf(engine),
    )

  @overload(QQuickItem, bool)
  @overload(NoneType, bool)
  def registerAsContainmentMask(
      self,
      a0: Optional[QQuickItem],
      a1: bool,
  ) -> None:
    """
    Calls Qt's 'void QQuickItemPrivate::registerAsContainmentMask(QQuickItem
    *a0, bool a1)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickitemprivate.html#registerAsContainmentMask

    Parameters
    ----------

    a0 : Optional[QQuickItem]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    a1 : bool
      Passed on as it is.
    """
    #  void QQuickItemPrivate::registerAsContainmentMask(QQuickItem *a0, bool
    #      a1)
    ritual = (
        'ritual_ZN17QQuickItemPrivate25registerAsContainmentMaskEP10QQuickI'
        'temb')
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZN17QQuickItemPrivate25registerAsContainmentMaskEP10Q'
          'QuickItemb')
    self.uglySide.call(ritual, self._addressOf(a0), a1)

  @overload(QQuickItemChangeListener, ChangeTypes)
  @overload(NoneType, ChangeTypes)
  def addItemChangeListener(
      self,
      listener: Optional[QQuickItemChangeListener],
      types: ChangeTypes,
  ) -> None:
    """
    Calls Qt's 'void
    QQuickItemPrivate::addItemChangeListener(QQuickItemChangeListener
    *listener, ChangeTypes types)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickitemprivate.html#addItemChangeListener

    Parameters
    ----------

    listener : Optional[QQuickItemChangeListener]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    types : ChangeTypes
      Passed on as its number.
    """
    #  void QQuickItemPrivate::addItemChangeListener(QQuickItemChangeListener
    #      *listener, ChangeTypes types)
    self.uglySide.call(
        'ritual_ZN17QQuickItemPrivate21addItemChangeListenerEP24QQuickItemC'
        'hangeListener6QFlagsINS_10ChangeTypeEE',
        self._addressOf(listener, 'QQuickItemChangeListener'), types.value,
    )

  @overload(QQuickItemChangeListener, ChangeTypes)
  @overload(NoneType, ChangeTypes)
  def updateOrAddItemChangeListener(
      self,
      listener: Optional[QQuickItemChangeListener],
      types: ChangeTypes,
  ) -> None:
    """
    Calls Qt's 'void
    QQuickItemPrivate::updateOrAddItemChangeListener(QQuickItemChangeListener
    *listener, ChangeTypes types)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickitemprivate.html

    Parameters
    ----------

    listener : Optional[QQuickItemChangeListener]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    types : ChangeTypes
      Passed on as its number.
    """
    #  void QQuickItemPrivate::updateOrAddItemChangeListener(
    #      QQuickItemChangeListener *listener, ChangeTypes types)
    self.uglySide.call(
        'ritual_ZN17QQuickItemPrivate29updateOrAddItemChangeListenerEP24QQu'
        'ickItemChangeListener6QFlagsINS_10ChangeTypeEE',
        self._addressOf(listener, 'QQuickItemChangeListener'), types.value,
    )

  @overload(QQuickItemChangeListener, ChangeTypes)
  @overload(NoneType, ChangeTypes)
  def removeItemChangeListener(
      self,
      listener: Optional[QQuickItemChangeListener],
      types: ChangeTypes,
  ) -> None:
    """
    Calls Qt's 'void
    QQuickItemPrivate::removeItemChangeListener(QQuickItemChangeListener *a0,
    ChangeTypes types)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickitemprivate.html#removeItemChangeListener

    Parameters
    ----------

    listener : Optional[QQuickItemChangeListener]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    types : ChangeTypes
      Passed on as its number.
    """
    #  void QQuickItemPrivate::removeItemChangeListener(
    #      QQuickItemChangeListener *a0, ChangeTypes types)
    self.uglySide.call(
        'ritual_ZN17QQuickItemPrivate24removeItemChangeListenerEP24QQuickIt'
        'emChangeListener6QFlagsINS_10ChangeTypeEE',
        self._addressOf(listener, 'QQuickItemChangeListener'), types.value,
    )

  @overload(QQuickItemChangeListener, QQuickGeometryChange)
  @overload(NoneType, QQuickGeometryChange)
  def updateOrAddGeometryChangeListener(
      self,
      listener: Optional[QQuickItemChangeListener],
      types: QQuickGeometryChange,
  ) -> None:
    """
    Calls Qt's 'void QQuickItemPrivate::updateOrAddGeometryChangeListener(
    QQuickItemChangeListener *listener, QQuickGeometryChange types)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickitemprivate.html

    Parameters
    ----------

    listener : Optional[QQuickItemChangeListener]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    types : QQuickGeometryChange
      Passed on as a value: Qt reads the C++ QQuickGeometryChange, which
      stays Python's own.
    """
    #  void QQuickItemPrivate::updateOrAddGeometryChangeListener(
    #      QQuickItemChangeListener *listener, QQuickGeometryChange types)
    self.uglySide.call(
        'ritual_ZN17QQuickItemPrivate33updateOrAddGeometryChangeListenerEP2'
        '4QQuickItemChangeListener20QQuickGeometryChange',
        self._addressOf(listener, 'QQuickItemChangeListener'),
        self._valueOf(types),
    )

  @overload(QQuickItemChangeListener, QQuickGeometryChange)
  @overload(NoneType, QQuickGeometryChange)
  def updateOrRemoveGeometryChangeListener(
      self,
      listener: Optional[QQuickItemChangeListener],
      types: QQuickGeometryChange,
  ) -> None:
    """
    Calls Qt's 'void QQuickItemPrivate::updateOrRemoveGeometryChangeListener(
    QQuickItemChangeListener *listener, QQuickGeometryChange types)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickitemprivate.html

    Parameters
    ----------

    listener : Optional[QQuickItemChangeListener]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    types : QQuickGeometryChange
      Passed on as a value: Qt reads the C++ QQuickGeometryChange, which
      stays Python's own.
    """
    #  void QQuickItemPrivate::updateOrRemoveGeometryChangeListener(
    #      QQuickItemChangeListener *listener, QQuickGeometryChange types)
    self.uglySide.call(
        'ritual_ZN17QQuickItemPrivate36updateOrRemoveGeometryChangeListener'
        'EP24QQuickItemChangeListener20QQuickGeometryChange',
        self._addressOf(listener, 'QQuickItemChangeListener'),
        self._valueOf(types),
    )

  def _states(self) -> Optional[QQuickStateGroup]:
    """
    Calls Qt's 'QQuickStateGroup *QQuickItemPrivate::_states()'.

    Qt's own words: https://doc.qt.io/qt-6/qquickitemprivate.html#_states

    Returns
    -------

    Optional[QQuickStateGroup]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QQuickStateGroup *QQuickItemPrivate::_states()
    address = self.uglySide.call('ritual_ZN17QQuickItemPrivate7_statesEv')
    from . import QQuickStateGroup
    return QQuickStateGroup._cuteAt(address)

  def requestCustomOverlay(self) -> None:
    """
    Calls Qt's 'void QQuickItemPrivate::requestCustomOverlay()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickitemprivate.html#requestCustomOverlay
    """
    #  void QQuickItemPrivate::requestCustomOverlay()
    self.uglySide.call(
        'ritual_ZN17QQuickItemPrivate20requestCustomOverlayEv',
    )

  @overload(DirtyType)
  def dirty(self, type: DirtyType) -> None:
    """
    Calls Qt's 'void QQuickItemPrivate::dirty(DirtyType a0)'.

    Qt's own words: https://doc.qt.io/qt-6/qquickitemprivate.html#dirty

    Parameters
    ----------

    type : DirtyType
      Passed on as its number.
    """
    #  void QQuickItemPrivate::dirty(DirtyType a0)
    self.uglySide.call(
        'ritual_ZN17QQuickItemPrivate5dirtyENS_9DirtyTypeE', type.value,
    )

  def addToDirtyList(self) -> None:
    """
    Calls Qt's 'void QQuickItemPrivate::addToDirtyList()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickitemprivate.html#addToDirtyList
    """
    #  void QQuickItemPrivate::addToDirtyList()
    self.uglySide.call('ritual_ZN17QQuickItemPrivate14addToDirtyListEv')

  def removeFromDirtyList(self) -> None:
    """
    Calls Qt's 'void QQuickItemPrivate::removeFromDirtyList()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickitemprivate.html#removeFromDirtyList
    """
    #  void QQuickItemPrivate::removeFromDirtyList()
    self.uglySide.call('ritual_ZN17QQuickItemPrivate19removeFromDirtyListEv')

  @overload(QQuickItem)
  @overload(NoneType)
  def addChild(self, child: Optional[QQuickItem]) -> None:
    """
    Calls Qt's 'void QQuickItemPrivate::addChild(QQuickItem *a0)'.

    Qt's own words: https://doc.qt.io/qt-6/qquickitemprivate.html#addChild

    Parameters
    ----------

    child : Optional[QQuickItem]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QQuickItemPrivate::addChild(QQuickItem *a0)
    self.uglySide.call(
        'ritual_ZN17QQuickItemPrivate8addChildEP10QQuickItem',
        self._addressOf(child),
    )

  @overload(QQuickItem)
  @overload(NoneType)
  def removeChild(self, child: Optional[QQuickItem]) -> None:
    """
    Calls Qt's 'void QQuickItemPrivate::removeChild(QQuickItem *a0)'.

    Qt's own words: https://doc.qt.io/qt-6/qquickitemprivate.html#removeChild

    Parameters
    ----------

    child : Optional[QQuickItem]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QQuickItemPrivate::removeChild(QQuickItem *a0)
    self.uglySide.call(
        'ritual_ZN17QQuickItemPrivate11removeChildEP10QQuickItem',
        self._addressOf(child),
    )

  def siblingOrderChanged(self) -> None:
    """
    Calls Qt's 'void QQuickItemPrivate::siblingOrderChanged()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickitemprivate.html#siblingOrderChanged
    """
    #  void QQuickItemPrivate::siblingOrderChanged()
    self.uglySide.call('ritual_ZN17QQuickItemPrivate19siblingOrderChangedEv')

  @overload(QQuickItem)
  @overload(NoneType)
  def markSortedChildrenDirty(self, child: Optional[QQuickItem]) -> None:
    """
    Calls Qt's 'void QQuickItemPrivate::markSortedChildrenDirty(QQuickItem
    *child)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickitemprivate.html#markSortedChildrenDirty

    Parameters
    ----------

    child : Optional[QQuickItem]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QQuickItemPrivate::markSortedChildrenDirty(QQuickItem *child)
    self.uglySide.call(
        'ritual_ZN17QQuickItemPrivate23markSortedChildrenDirtyEP10QQuickIte'
        'm',
        self._addressOf(child),
    )

  @overload(QQuickWindow)
  @overload(NoneType)
  def refWindow(self, c: Optional[QQuickWindow]) -> None:
    """
    Calls Qt's 'void QQuickItemPrivate::refWindow(QQuickWindow *a0)'.

    Qt's own words: https://doc.qt.io/qt-6/qquickitemprivate.html#refWindow

    Parameters
    ----------

    c : Optional[QQuickWindow]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QQuickItemPrivate::refWindow(QQuickWindow *a0)
    self.uglySide.call(
        'ritual_ZN17QQuickItemPrivate9refWindowEP12QQuickWindow',
        self._addressOf(c),
    )

  def derefWindow(self) -> None:
    """
    Calls Qt's 'void QQuickItemPrivate::derefWindow()'.

    Qt's own words: https://doc.qt.io/qt-6/qquickitemprivate.html#derefWindow
    """
    #  void QQuickItemPrivate::derefWindow()
    self.uglySide.call('ritual_ZN17QQuickItemPrivate11derefWindowEv')

  @overload(QQuickItem, bool)
  @overload(NoneType, bool)
  def updateSubFocusItem(
      self,
      scope: Optional[QQuickItem],
      focus: bool,
  ) -> None:
    """
    Calls Qt's 'void QQuickItemPrivate::updateSubFocusItem(QQuickItem *scope,
    bool focus)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickitemprivate.html#updateSubFocusItem

    Parameters
    ----------

    scope : Optional[QQuickItem]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    focus : bool
      Passed on as it is.
    """
    #  void QQuickItemPrivate::updateSubFocusItem(QQuickItem *scope, bool
    #      focus)
    self.uglySide.call(
        'ritual_ZN17QQuickItemPrivate18updateSubFocusItemEP10QQuickItemb',
        self._addressOf(scope), focus,
    )

  @overload(QTransform)
  @overload(NoneType)
  def itemToParentTransform(self, t: Optional[QTransform]) -> None:
    """
    Calls Qt's 'void QQuickItemPrivate::itemToParentTransform(QTransform *a0)
    const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickitemprivate.html#itemToParentTransform

    Parameters
    ----------

    t : Optional[QTransform]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QQuickItemPrivate::itemToParentTransform(QTransform *a0) const
    self.uglySide.call(
        'ritual_ZNK17QQuickItemPrivate21itemToParentTransformEP10QTransform',
        self._addressOf(t),
    )

  def xChanged(self) -> None:
    """
    Calls Qt's 'void QQuickItemPrivate::xChanged()'.

    Qt's own words: https://doc.qt.io/qt-6/qquickitemprivate.html#xChanged
    """
    #  void QQuickItemPrivate::xChanged()
    self.uglySide.call('ritual_ZN17QQuickItemPrivate8xChangedEv')

  def yChanged(self) -> None:
    """
    Calls Qt's 'void QQuickItemPrivate::yChanged()'.

    Qt's own words: https://doc.qt.io/qt-6/qquickitemprivate.html#yChanged
    """
    #  void QQuickItemPrivate::yChanged()
    self.uglySide.call('ritual_ZN17QQuickItemPrivate8yChangedEv')

  def widthChanged(self) -> None:
    """
    Calls Qt's 'void QQuickItemPrivate::widthChanged()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickitemprivate.html#widthChanged
    """
    #  void QQuickItemPrivate::widthChanged()
    self.uglySide.call('ritual_ZN17QQuickItemPrivate12widthChangedEv')

  def heightChanged(self) -> None:
    """
    Calls Qt's 'void QQuickItemPrivate::heightChanged()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickitemprivate.html#heightChanged
    """
    #  void QQuickItemPrivate::heightChanged()
    self.uglySide.call('ritual_ZN17QQuickItemPrivate13heightChangedEv')

  def implicitWidthChanged(self) -> None:
    """
    Calls Qt's 'void QQuickItemPrivate::implicitWidthChanged()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickitemprivate.html#implicitWidthChanged
    """
    #  void QQuickItemPrivate::implicitWidthChanged()
    ritual = 'ritual_ZN17QQuickItemPrivate20implicitWidthChangedEv'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZN17QQuickItemPrivate20implicitWidthChangedEv'
    self.uglySide.call(ritual)

  def implicitHeightChanged(self) -> None:
    """
    Calls Qt's 'void QQuickItemPrivate::implicitHeightChanged()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickitemprivate.html#implicitHeightChanged
    """
    #  void QQuickItemPrivate::implicitHeightChanged()
    ritual = 'ritual_ZN17QQuickItemPrivate21implicitHeightChangedEv'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZN17QQuickItemPrivate21implicitHeightChangedEv'
    self.uglySide.call(ritual)

  def resolveLayoutMirror(self) -> None:
    """
    Calls Qt's 'void QQuickItemPrivate::resolveLayoutMirror()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickitemprivate.html#resolveLayoutMirror
    """
    #  void QQuickItemPrivate::resolveLayoutMirror()
    self.uglySide.call('ritual_ZN17QQuickItemPrivate19resolveLayoutMirrorEv')

  @overload(QRectF)
  def emitChildrenRectChanged(self, rect: QRectF) -> None:
    """
    Calls Qt's 'void QQuickItemPrivate::emitChildrenRectChanged(const QRectF
    &rect)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickitemprivate.html#emitChildrenRectChanged

    Parameters
    ----------

    rect : QRectF
      Passed on as a value: Qt reads the C++ QRectF, which stays Python's
      own.
    """
    #  void QQuickItemPrivate::emitChildrenRectChanged(const QRectF &rect)
    self.uglySide.call(
        'ritual_ZN17QQuickItemPrivate23emitChildrenRectChangedERK6QRectF',
        self._valueOf(rect),
    )

  @overload(QQuickItem)
  @overload(NoneType)
  def transformChanged(self, transformedItem: Optional[QQuickItem]) -> bool:
    """
    Calls Qt's 'bool QQuickItemPrivate::transformChanged(QQuickItem
    *transformedItem)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickitemprivate.html#transformChanged

    Parameters
    ----------

    transformedItem : Optional[QQuickItem]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  bool QQuickItemPrivate::transformChanged(QQuickItem *transformedItem)
    ritual = 'ritual_ZN17QQuickItemPrivate16transformChangedEP10QQuickItem'
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZN17QQuickItemPrivate16transformChangedEP10QQuickItem')
    return self.uglySide.call(ritual, self._addressOf(transformedItem))

  @overload(QPointF, QPointF, QVector2D, float, float, float, float)
  def adjustedPosForTransform(
      self,
      centroid: QPointF,
      startPos: QPointF,
      activeTranslatation: QVector2D,
      startScale: float,
      activeScale: float,
      startRotation: float,
      activeRotation: float,
  ) -> QPointF:
    """
    Calls Qt's 'QPointF QQuickItemPrivate::adjustedPosForTransform(const
    QPointF &centroid, const QPointF &startPos, const QVector2D
    &activeTranslatation, qreal startScale, qreal activeScale, qreal
    startRotation, qreal activeRotation)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickitemprivate.html#adjustedPosForTransform

    Parameters
    ----------

    centroid : QPointF
      Passed on as a value: Qt reads the C++ QPointF, which stays Python's
      own.

    startPos : QPointF
      Passed on as a value: Qt reads the C++ QPointF, which stays Python's
      own.

    activeTranslatation : QVector2D
      Passed on as a value: Qt reads the C++ QVector2D, which stays Python's
      own.

    startScale : float
      Passed on as it is.

    activeScale : float
      Passed on as it is.

    startRotation : float
      Passed on as it is.

    activeRotation : float
      Passed on as it is.

    Returns
    -------

    QPointF
      A new cute QPointF around the copy Qt gave back. Python owns it.
    """
    #  QPointF QQuickItemPrivate::adjustedPosForTransform(const QPointF
    #      &centroid, const QPointF &startPos, const QVector2D
    #      &activeTranslatation, qreal startScale, qreal activeScale, qreal
    #      startRotation, qreal activeRotation)
    address = self.uglySide.call(
        'ritual_ZN17QQuickItemPrivate23adjustedPosForTransformERK7QPointFS2'
        '_RK9QVector2Ddddd',
        self._valueOf(centroid, 'QPointF'), self._valueOf(startPos,
        'QPointF'), self._valueOf(activeTranslatation), startScale,
        activeScale, startRotation, activeRotation,
    )
    from ..QtCore import QPointF
    return QPointF._cuteOwning(address)

  def deliveryAgent(self) -> Optional[QQuickDeliveryAgent]:
    """
    Calls Qt's 'QQuickDeliveryAgent *QQuickItemPrivate::deliveryAgent()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickitemprivate.html#deliveryAgent

    Returns
    -------

    Optional[QQuickDeliveryAgent]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QQuickDeliveryAgent *QQuickItemPrivate::deliveryAgent()
    address = self.uglySide.call(
        'ritual_ZN17QQuickItemPrivate13deliveryAgentEv',
    )
    from . import QQuickDeliveryAgent
    return QQuickDeliveryAgent._cuteAt(address)

  def deliveryAgentPrivate(self) -> Optional[QQuickDeliveryAgentPrivate]:
    """
    Calls Qt's 'QQuickDeliveryAgentPrivate
    *QQuickItemPrivate::deliveryAgentPrivate()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickitemprivate.html#deliveryAgentPrivate

    Returns
    -------

    Optional[QQuickDeliveryAgentPrivate]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QQuickDeliveryAgentPrivate *QQuickItemPrivate::deliveryAgentPrivate()
    address = self.uglySide.call(
        'ritual_ZN17QQuickItemPrivate20deliveryAgentPrivateEv',
    )
    from . import QQuickDeliveryAgentPrivate
    return QQuickDeliveryAgentPrivate._cuteAt(address)

  def ensureSubsceneDeliveryAgent(self) -> Optional[QQuickDeliveryAgent]:
    """
    Calls Qt's 'QQuickDeliveryAgent
    *QQuickItemPrivate::ensureSubsceneDeliveryAgent()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickitemprivate.html#ensureSubsceneDeliveryAgent

    Returns
    -------

    Optional[QQuickDeliveryAgent]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QQuickDeliveryAgent *QQuickItemPrivate::ensureSubsceneDeliveryAgent()
    address = self.uglySide.call(
        'ritual_ZN17QQuickItemPrivate27ensureSubsceneDeliveryAgentEv',
    )
    from . import QQuickDeliveryAgent
    return QQuickDeliveryAgent._cuteAt(address)

  @overload(QKeyEvent)
  @overload(NoneType)
  def deliverKeyEvent(self, e: Optional[QKeyEvent]) -> None:
    """
    Calls Qt's 'void QQuickItemPrivate::deliverKeyEvent(QKeyEvent *a0)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickitemprivate.html#deliverKeyEvent

    Parameters
    ----------

    e : Optional[QKeyEvent]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QQuickItemPrivate::deliverKeyEvent(QKeyEvent *a0)
    self.uglySide.call(
        'ritual_ZN17QQuickItemPrivate15deliverKeyEventEP9QKeyEvent',
        self._addressOf(e),
    )

  @overload(QKeyEvent, bool)
  @overload(NoneType, bool)
  def filterKeyEvent(self, e: Optional[QKeyEvent], post: bool) -> bool:
    """
    Calls Qt's 'bool QQuickItemPrivate::filterKeyEvent(QKeyEvent *a0, bool
    post)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickitemprivate.html#filterKeyEvent

    Parameters
    ----------

    e : Optional[QKeyEvent]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    post : bool
      Passed on as it is.
    """
    #  bool QQuickItemPrivate::filterKeyEvent(QKeyEvent *a0, bool post)
    return self.uglySide.call(
        'ritual_ZN17QQuickItemPrivate14filterKeyEventEP9QKeyEventb',
        self._addressOf(e), post,
    )

  @overload(QInputMethodEvent)
  @overload(NoneType)
  def deliverInputMethodEvent(self, e: Optional[QInputMethodEvent]) -> None:
    """
    Calls Qt's 'void
    QQuickItemPrivate::deliverInputMethodEvent(QInputMethodEvent *a0)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickitemprivate.html#deliverInputMethodEvent

    Parameters
    ----------

    e : Optional[QInputMethodEvent]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QQuickItemPrivate::deliverInputMethodEvent(QInputMethodEvent *a0)
    self.uglySide.call(
        'ritual_ZN17QQuickItemPrivate23deliverInputMethodEventEP17QInputMet'
        'hodEvent',
        self._addressOf(e),
    )

  @overload(QKeyEvent)
  @overload(NoneType)
  def deliverShortcutOverrideEvent(self, event: Optional[QKeyEvent]) -> None:
    """
    Calls Qt's 'void
    QQuickItemPrivate::deliverShortcutOverrideEvent(QKeyEvent *a0)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickitemprivate.html

    Parameters
    ----------

    event : Optional[QKeyEvent]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QQuickItemPrivate::deliverShortcutOverrideEvent(QKeyEvent *a0)
    self.uglySide.call(
        'ritual_ZN17QQuickItemPrivate28deliverShortcutOverrideEventEP9QKeyE'
        'vent',
        self._addressOf(event),
    )

  @overload(QEvent)
  @overload(NoneType)
  def deliverPointerEvent(self, event: Optional[QEvent]) -> None:
    """
    Calls Qt's 'void QQuickItemPrivate::deliverPointerEvent(QEvent *a0)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickitemprivate.html#deliverPointerEvent

    Parameters
    ----------

    event : Optional[QEvent]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QQuickItemPrivate::deliverPointerEvent(QEvent *a0)
    self.uglySide.call(
        'ritual_ZN17QQuickItemPrivate19deliverPointerEventEP6QEvent',
        self._addressOf(event),
    )

  @overload(QPointerEvent)
  @overload(NoneType)
  @overload(QPointerEvent, bool)
  @overload(NoneType, bool)
  def handlePointerEvent(
      self,
      event: Optional[QPointerEvent],
      avoidGrabbers: bool = False,
  ) -> bool:
    """
    Calls Qt's 'bool QQuickItemPrivate::handlePointerEvent(QPointerEvent *a0,
    bool avoidGrabbers)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickitemprivate.html#handlePointerEvent

    Parameters
    ----------

    event : Optional[QPointerEvent]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    avoidGrabbers : bool
      Passed on as it is. May be left out, as in Qt: it is then False.
    """
    #  bool QQuickItemPrivate::handlePointerEvent(QPointerEvent *a0, bool
    #      avoidGrabbers)
    ritual = (
        'ritual_ZN17QQuickItemPrivate18handlePointerEventEP13QPointerEventb')
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZN17QQuickItemPrivate18handlePointerEventEP13QPointer'
          'Eventb')
    return self.uglySide.call(ritual, self._addressOf(event), avoidGrabbers)

  @overload(QContextMenuEvent)
  @overload(NoneType)
  def handleContextMenuEvent(
      self,
      event: Optional[QContextMenuEvent],
  ) -> bool:
    """
    Calls Qt's 'bool
    QQuickItemPrivate::handleContextMenuEvent(QContextMenuEvent *event)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickitemprivate.html#handleContextMenuEvent

    Parameters
    ----------

    event : Optional[QContextMenuEvent]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  bool QQuickItemPrivate::handleContextMenuEvent(QContextMenuEvent
    #      *event)
    ritual = (
        'ritual_ZN17QQuickItemPrivate22handleContextMenuEventEP17QContextMe'
        'nuEvent')
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZN17QQuickItemPrivate22handleContextMenuEventEP17QCon'
          'textMenuEvent')
    return self.uglySide.call(ritual, self._addressOf(event))

  def itemNode(self) -> Optional[QSGTransformNode]:
    """
    Calls Qt's 'QSGTransformNode *QQuickItemPrivate::itemNode()'.

    Qt's own words: https://doc.qt.io/qt-6/qquickitemprivate.html#itemNode

    Returns
    -------

    Optional[QSGTransformNode]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QSGTransformNode *QQuickItemPrivate::itemNode()
    address = self.uglySide.call('ritual_ZN17QQuickItemPrivate8itemNodeEv')
    from . import QSGTransformNode
    return QSGTransformNode._cuteAt(address)

  def childContainerNode(self) -> Optional[QSGNode]:
    """
    Calls Qt's 'QSGNode *QQuickItemPrivate::childContainerNode()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickitemprivate.html#childContainerNode

    Returns
    -------

    Optional[QSGNode]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QSGNode *QQuickItemPrivate::childContainerNode()
    address = self.uglySide.call(
        'ritual_ZN17QQuickItemPrivate18childContainerNodeEv',
    )
    from . import QSGNode
    return QSGNode._cuteAt(address)

  def createTransformNode(self) -> Optional[QSGTransformNode]:
    """
    Calls Qt's 'QSGTransformNode *QQuickItemPrivate::createTransformNode()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickitemprivate.html#createTransformNode

    Returns
    -------

    Optional[QSGTransformNode]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QSGTransformNode *QQuickItemPrivate::createTransformNode()
    ritual = 'ritual_ZN17QQuickItemPrivate19createTransformNodeEv'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZN17QQuickItemPrivate19createTransformNodeEv'
    address = self.uglySide.call(ritual)
    from . import QSGTransformNode
    return QSGTransformNode._cuteAt(address)

  @overload(bool)
  def refFromEffectItem(self, hide: bool) -> None:
    """
    Calls Qt's 'void QQuickItemPrivate::refFromEffectItem(bool hide)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickitemprivate.html#refFromEffectItem

    Parameters
    ----------

    hide : bool
      Passed on as it is.
    """
    #  void QQuickItemPrivate::refFromEffectItem(bool hide)
    self.uglySide.call(
        'ritual_ZN17QQuickItemPrivate17refFromEffectItemEb', hide,
    )

  @overload(int)
  def recursiveRefFromEffectItem(self, refs: int) -> None:
    """
    Calls Qt's 'void QQuickItemPrivate::recursiveRefFromEffectItem(int
    refs)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickitemprivate.html#recursiveRefFromEffectItem

    Parameters
    ----------

    refs : int
      Passed on as it is.
    """
    #  void QQuickItemPrivate::recursiveRefFromEffectItem(int refs)
    self.uglySide.call(
        'ritual_ZN17QQuickItemPrivate26recursiveRefFromEffectItemEi', refs,
    )

  @overload(bool)
  def derefFromEffectItem(self, unhide: bool) -> None:
    """
    Calls Qt's 'void QQuickItemPrivate::derefFromEffectItem(bool unhide)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickitemprivate.html#derefFromEffectItem

    Parameters
    ----------

    unhide : bool
      Passed on as it is.
    """
    #  void QQuickItemPrivate::derefFromEffectItem(bool unhide)
    self.uglySide.call(
        'ritual_ZN17QQuickItemPrivate19derefFromEffectItemEb', unhide,
    )

  @overload(QQuickItem.ItemChange, QQuickItem.ItemChangeData)
  def itemChange(
      self,
      change: QQuickItem.ItemChange,
      data: QQuickItem.ItemChangeData,
  ) -> None:
    """
    Calls Qt's 'void QQuickItemPrivate::itemChange(QQuickItem::ItemChange a0,
    const QQuickItem::ItemChangeData &a1)'.

    Qt's own words: https://doc.qt.io/qt-6/qquickitemprivate.html#itemChange

    Parameters
    ----------

    change : QQuickItem.ItemChange
      Passed on as its number.

    data : QQuickItem.ItemChangeData
      Passed on as a value: Qt reads the C++ QQuickItem::ItemChangeData,
      which stays Python's own.
    """
    #  void QQuickItemPrivate::itemChange(QQuickItem::ItemChange a0, const
    #      QQuickItem::ItemChangeData &a1)
    self.uglySide.call(
        'ritual_ZN17QQuickItemPrivate10itemChangeEN10QQuickItem10ItemChange'
        'ERKNS0_14ItemChangeDataE',
        change.value, self._valueOf(data),
    )

  def enableSubtreeChangeNotificationsForParentHierachy(self) -> None:
    """
    Calls Qt's 'void
    QQuickItemPrivate::enableSubtreeChangeNotificationsForParentHierachy()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickitemprivate.html
    """
    #  void QQuickItemPrivate::
    #      enableSubtreeChangeNotificationsForParentHierachy()
    self.uglySide.call(
        'ritual_ZN17QQuickItemPrivate49enableSubtreeChangeNotificationsForP'
        'arentHierachyEv',
    )

  def mirrorChange(self) -> None:
    """
    Calls Qt's 'void QQuickItemPrivate::mirrorChange()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickitemprivate.html#mirrorChange
    """
    #  void QQuickItemPrivate::mirrorChange()
    ritual = 'ritual_ZN17QQuickItemPrivate12mirrorChangeEv'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZN17QQuickItemPrivate12mirrorChangeEv'
    self.uglySide.call(ritual)

  def updatePolish(self) -> None:
    """
    Calls Qt's 'void QQuickItemPrivate::updatePolish()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickitemprivate.html#updatePolish
    """
    #  void QQuickItemPrivate::updatePolish()
    ritual = 'ritual_ZN17QQuickItemPrivate12updatePolishEv'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZN17QQuickItemPrivate12updatePolishEv'
    self.uglySide.call(ritual)

  @overload(int)
  def dumpItemTree(self, indent: int) -> None:
    """
    Calls Qt's 'void QQuickItemPrivate::dumpItemTree(int indent) const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickitemprivate.html#dumpItemTree

    Parameters
    ----------

    indent : int
      Passed on as it is.
    """
    #  void QQuickItemPrivate::dumpItemTree(int indent) const
    ritual = 'ritual_ZNK17QQuickItemPrivate12dumpItemTreeEi'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZNK17QQuickItemPrivate12dumpItemTreeEi'
    self.uglySide.call(ritual, indent)

  @staticmethod
  def data(*__, **_) -> Never:
    """
    Qt's 'QQmlListProperty<QObject> QQuickItemPrivate::data()': gives a type
    Python has no way to take yet.
    """
    raise NotImplementedError(
        "'QQuickItemPrivate.data' has no cute function yet. Qt's "
        "'QQmlListProperty<QObject> QQuickItemPrivate::data()': gives a "
        "type Python has no way to take yet.")

  @staticmethod
  def notifyChangeListeners(*__, **_) -> Never:
    """
    Qt's 'QQuickItemPrivate::notifyChangeListeners': a template: a pattern
    and no single function.
    """
    raise NotImplementedError(
        "'QQuickItemPrivate.notifyChangeListeners' has no cute function "
        "yet. Qt's 'QQuickItemPrivate::notifyChangeListeners': a template: "
        "a pattern and no single function.")

  @staticmethod
  def resources(*__, **_) -> Never:
    """
    Qt's 'QQmlListProperty<QObject> QQuickItemPrivate::resources()': gives a
    type Python has no way to take yet.
    """
    raise NotImplementedError(
        "'QQuickItemPrivate.resources' has no cute function yet. Qt's "
        "'QQmlListProperty<QObject> QQuickItemPrivate::resources()': gives "
        "a type Python has no way to take yet.")

  @staticmethod
  def setSizePolicy(*__, **_) -> Never:
    """
    Qt's 'void QQuickItemPrivate::setSizePolicy(const QLayoutPolicy::Policy
    &horizontalPolicy, const QLayoutPolicy::Policy &verticalPolicy)': names
    'QLayoutPolicy::Policy', which has no cute class yet.
    """
    raise NotImplementedError(
        "'QQuickItemPrivate.setSizePolicy' has no cute function yet. Qt's "
        "'void QQuickItemPrivate::setSizePolicy(const QLayoutPolicy::Policy "
        "&horizontalPolicy, const QLayoutPolicy::Policy &verticalPolicy)': "
        "names 'QLayoutPolicy::Policy', which has no cute class yet.")

  @staticmethod
  def states(*__, **_) -> Never:
    """
    Qt's 'QQmlListProperty<QQuickState> QQuickItemPrivate::states()': gives a
    type Python has no way to take yet.
    """
    raise NotImplementedError(
        "'QQuickItemPrivate.states' has no cute function yet. Qt's "
        "'QQmlListProperty<QQuickState> QQuickItemPrivate::states()': gives "
        "a type Python has no way to take yet.")

  @staticmethod
  def transitions(*__, **_) -> Never:
    """
    Qt's 'QQmlListProperty<QQuickTransition>
    QQuickItemPrivate::transitions()': gives a type Python has no way to take
    yet.
    """
    raise NotImplementedError(
        "'QQuickItemPrivate.transitions' has no cute function yet. Qt's "
        "'QQmlListProperty<QQuickTransition> "
        "QQuickItemPrivate::transitions()': gives a type Python has no way "
        "to take yet.")

  @staticmethod
  def visibleChildren(*__, **_) -> Never:
    """
    Qt's 'QQmlListProperty<QQuickItem> QQuickItemPrivate::visibleChildren()':
    gives a type Python has no way to take yet.
    """
    raise NotImplementedError(
        "'QQuickItemPrivate.visibleChildren' has no cute function yet. Qt's "
        "'QQmlListProperty<QQuickItem> "
        "QQuickItemPrivate::visibleChildren()': gives a type Python has no "
        "way to take yet.")
