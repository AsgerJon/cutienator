"""
QGraphicsItemPrivate binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtWidgets/6.12.0/QtWidgets/private/qgraphicsitem_p.h, Qt 6.12.0. Changes
#  made here are lost.
#
#  Qt means QGraphicsItemPrivate to be private: it declares the class in a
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
from ..QtCore import Qt, QHash, QList
from . import QGraphicsItem

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Optional

  from ..QtCore import QEvent, QPointF, QRectF, QVariant
  from ..QtGui import QRegion, QTransform
  from . import QGraphicsItemCache, QGraphicsTransform
  from . import QStyleOptionGraphicsItem, QWidget
else:
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  QEvent = WAIT['QEvent']
  QGraphicsTransform = WAIT['QGraphicsTransform']
  QPointF = WAIT['QPointF']
  QRectF = WAIT['QRectF']
  QRegion = WAIT['QRegion']
  QStyleOptionGraphicsItem = WAIT['QStyleOptionGraphicsItem']
  QTransform = WAIT['QTransform']
  QVariant = WAIT['QVariant']
  QWidget = WAIT['QWidget']

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class QGraphicsItemPrivate(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's QGraphicsItemPrivate: a plain Python object standing
  in front of one C++ QGraphicsItemPrivate.

  C++ hands a QGraphicsItemPrivate around as a copy, so every C++
  QGraphicsItemPrivate behind a cute one is Python's own: it is removed, by
  the ritual named in '__delete_ritual__', when the cute object goes.

  What exists
  -----------

  Every function of Qt's QGraphicsItemPrivate that has a ritual and that
  Python can call so far, 76 names in all: 'q_func', 'get',
  'updateChildWithGraphicsEffectFlagRecursively', 'updateAncestorFlag',
  'updateAncestorFlags', 'setIsMemberOfGroup', 'remapItemPos',
  'genericMapFromSceneTransform', 'genericMapFromScene',
  'itemIsUntransformable', 'combineTransformToParent',
  'combineTransformFromParent', 'updateSceneTransformFromParent',
  'movableAncestorIsSelected', 'setPosHelper', 'setTransformHelper',
  'prependGraphicsTransform', 'appendGraphicsTransform', 'setVisibleHelper',
  'setEnabledHelper', 'discardUpdateRequest', 'transformChanged', 'depth',
  'invalidateParentGraphicsEffectsRecursively',
  'invalidateChildGraphicsEffectsRecursively', 'invalidateDepthRecursively',
  'resolveDepth', 'addChild', 'removeChild', 'setParentItemHelper',
  'childrenBoundingRectHelper', 'initStyleOption', 'effectiveBoundingRect',
  'sceneEffectiveBoundingRect', 'resolveFont', 'resolvePalette',
  'isProxyWidget', 'extra', 'setExtra', 'unsetExtra', 'maybeExtraItemCache',
  'extraItemCache', 'removeExtraItemCache', 'updatePaintedViewBoundingRects',
  'ensureSceneTransformRecursive', 'ensureSceneTransform',
  'hasTranslateOnlySceneTransform', 'invalidateChildrenSceneTransform',
  'calcEffectiveOpacity', 'isOpacityNull', 'isFullyTransparent',
  'effectiveOpacity', 'combineOpacityFromParent', 'childrenCombineOpacity',
  'childrenClippedToShape', 'isInvisible', 'markParentDirty',
  'setFocusHelper', 'clearFocusHelper', 'setSubFocus', 'clearSubFocus',
  'resetFocusProxy', 'subFocusItemChange', 'focusScopeItemChange',
  'transformToParent', 'ensureSortedChildren', 'insertionOrder',
  'ensureSequentialSiblingIndex', 'sendScenePosChange', 'siblingOrderChange',
  'width', 'setWidth', 'resetWidth', 'height', 'setHeight', 'resetHeight'. It
  can be made from Python, in 2 ways; see '__init__'. The data members of
  Qt's QGraphicsItemPrivate that Python can read are attributes, 72 in all:
  'extras', 'childrenBoundingRect', 'needsRepaint',
  'paintedViewBoundingRects', 'pos', 'z', 'opacity', 'scene', 'parent',
  'children', 'transformData', 'graphicsEffect', 'sceneTransform', 'index',
  'siblingIndex', 'itemDepth', 'focusProxy', 'subFocusItem',
  'focusScopeItem', 'imHints', 'panelModality', 'acceptedMouseButtons',
  'visible', 'explicitlyHidden', 'enabled', 'explicitlyDisabled', 'selected',
  'acceptsHover', 'acceptDrops', 'isMemberOfGroup', 'handlesChildEvents',
  'itemDiscovered', 'hasCursor', 'ancestorFlags', 'cacheMode',
  'hasBoundingRegionGranularity', 'isWidget', 'dirty', 'dirtyChildren',
  'localCollisionHack', 'inSetPosHelper', 'needSortChildren',
  'allChildrenDirty', 'fullUpdatePending', 'flags',
  'paintedViewBoundingRectsNeedRepaint', 'dirtySceneTransform',
  'geometryChanged', 'inDestructor', 'isObject', 'ignoreVisible',
  'ignoreOpacity', 'acceptTouchEvents', 'acceptedTouchBeginEvent',
  'filtersDescendantEvents', 'sceneTransformTranslateOnly',
  'notifyBoundingRectChanged', 'notifyInvalidated', 'mouseSetsFocus',
  'explicitActivate', 'wantsActive', 'holesInSiblingIndex',
  'sequentialOrdering', 'updateDueToGraphicsEffect', 'scenePosDescendants',
  'pendingPolish', 'mayHaveChildWithGraphicsEffect',
  'sendParentChangeNotification', 'dirtyChildrenBoundingRect', 'padding',
  'globalStackingOrder', 'q_ptr'; see the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'const QGraphicsItem *QGraphicsItemPrivate::q_func() const': takes
    in Python what 'QGraphicsItem *QGraphicsItemPrivate::q_func()' takes.
  - Qt's 'QGraphicsItemPrivate::~QGraphicsItemPrivate()': the destructor:
    Python removes its C++ QGraphicsItemPrivate by it, and has no other use
    for it.
  - Qt's 'QGraphicsItemPrivate *QGraphicsItemPrivate::get(QGraphicsItem
    *item)': takes in Python what 'const QGraphicsItemPrivate
    *QGraphicsItemPrivate::get(const QGraphicsItem *item)' takes.

  What to expect
  --------------

  - The C++ QGraphicsItemPrivate is created at the first use, not by
    'QGraphicsItemPrivate(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a QGraphicsItemPrivate back gives a copy the ritual
    made for Python, in a new cute QGraphicsItemPrivate.
  - Qt's QGraphicsItemPrivate has static functions beside functions of the
    object at 'isOpacityNull'. Through an object, as in C++, a call only a
    static function takes is handed to it, through the class.
  """

  #  The enums Qt writes inside QGraphicsItemPrivate, each a class in here as
  #  in C++, and the names Qt has for the combinations of its flags enums.

  class AncestorFlag(CuteNum):
    """
    The enum 'QGraphicsItemPrivate::AncestorFlag' of Qt, with the 6 names Qt
    gives in it.
    """

    NoFlag = Kee[int](0)
    AncestorHandlesChildEvents = Kee[int](1)
    AncestorClipsChildren = Kee[int](2)
    AncestorIgnoresTransformations = Kee[int](4)
    AncestorFiltersChildEvents = Kee[int](8)
    AncestorContainsChildren = Kee[int](16)

  class Extra(CuteNum):
    """
    The enum 'QGraphicsItemPrivate::Extra' of Qt, with the 5 names Qt gives
    in it.
    """

    ExtraToolTip = Kee[int](0)
    ExtraCursor = Kee[int](1)
    ExtraCacheData = Kee[int](2)
    ExtraMaxDeviceCoordCacheSize = Kee[int](3)
    ExtraBoundingRegionGranularity = Kee[int](4)

  class InvalidateReason(CuteNum):
    """
    The enum 'QGraphicsItemPrivate::InvalidateReason' of Qt, with the 1 names
    Qt gives in it.
    """

    OpacityChanged = Kee[int](0)

  #  The classes Qt writes inside QGraphicsItemPrivate, each a class in here
  #  as in C++.

  class ExtraStruct(CuteMixin, metaclass=MetaCute):
    """
    The cute side of Qt's QGraphicsItemPrivate::ExtraStruct: a plain Python
    object standing in front of one C++ QGraphicsItemPrivate::ExtraStruct.

    C++ hands a QGraphicsItemPrivate::ExtraStruct around as a copy, so every
    C++ QGraphicsItemPrivate::ExtraStruct behind a cute one is Python's own:
    it is removed, by the ritual named in '__delete_ritual__', when the cute
    object goes.

    What exists
    -----------

    No function of Qt's QGraphicsItemPrivate::ExtraStruct yet. It can be made
    from Python, in 2 ways; see '__init__'. The data members of Qt's
    QGraphicsItemPrivate::ExtraStruct that Python can read are attributes, 1
    in all: 'value'; see the section 'NAMESPACE'.

    What has a ritual and is left out, and why
    ------------------------------------------

    - Qt's 'QGraphicsItemPrivate::ExtraStruct::ExtraStruct(Extra type, const
      QVariant &value)': names the enum 'QGraphicsItemPrivate::Extra', whose
      class cannot be named here.
    - Qt's 'bool QGraphicsItemPrivate::ExtraStruct::operator<(Extra extra)
      const': names the enum 'QGraphicsItemPrivate::Extra', whose class
      cannot be named here.
    - Qt's 'QGraphicsItemPrivate::ExtraStruct::~ExtraStruct()': the
      destructor: Python removes its C++ QGraphicsItemPrivate::ExtraStruct by
      it, and has no other use for it.
    - Qt's 'reads the data member Extra
      QGraphicsItemPrivate::ExtraStruct::type': gives the enum
      'QGraphicsItemPrivate::Extra', whose class cannot be named here.

    What to expect
    --------------

    - The C++ QGraphicsItemPrivate::ExtraStruct is created at the first use,
      not by 'QGraphicsItemPrivate::ExtraStruct(...)'.
    - A wrong argument is refused in Python, with 'DispatchException', and
      never reaches C++.
    - None is taken wherever Qt takes an object by its address, or text as C
      has it, and is passed on as nothing. Whether Qt can do with nothing
      there is as in C++.
    - A function giving a QGraphicsItemPrivate::ExtraStruct back gives a copy
      the ritual made for Python, in a new cute
      QGraphicsItemPrivate::ExtraStruct.
    """

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    #  Class Variables
    #  The class of Qt this class stands for.
    __qt_class__ = 'QGraphicsItemPrivate::ExtraStruct'

    #  Qt's '~QGraphicsItemPrivate::ExtraStruct()'. Naming it makes this a
    #  value class: Python owns every C++ QGraphicsItemPrivate::ExtraStruct
    #  behind a cute one, and removes it by this ritual.
    __delete_ritual__ = 'ritual_ZN20QGraphicsItemPrivate11ExtraStructD1Ev'

    #  Fallback Variables

    #  Private Variables

    #  Public Variables
    #  The data members of Qt's QGraphicsItemPrivate::ExtraStruct, each read
    #  and written by rituals of its own. A member that is a value of a class
    #  is read in place: what reading it gives stands for the member itself,
    #  so a change made through it changes this object, as in C++. One that
    #  cannot be changed has no function writing it, and writing it is
    #  refused.
    value = Field()

    #  Virtual Variables

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @value.GET
    def _getValue(self) -> QVariant:
      """
      Reads Qt's data member 'QVariant
      QGraphicsItemPrivate::ExtraStruct::value' in place: what it gives
      stands for the member itself, and a change made through it changes this
      QGraphicsItemPrivate::ExtraStruct. It keeps this object alive while it
      is held.
      """
      #  reads the data member QVariant
      #      QGraphicsItemPrivate::ExtraStruct::value
      address = self.uglySide.call(
          'ritual_get_20QGraphicsItemPrivate11ExtraStruct5value',
      )
      from ..QtCore import QVariant
      return QVariant._cuteInside(address, self)

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @value.SET
    def _setValue(self, value: QVariant) -> None:
      """
      Writes Qt's data member 'QVariant
      QGraphicsItemPrivate::ExtraStruct::value'. Anything but what the member
      holds is refused with 'TypeException'.
      """
      from ..QtCore import QVariant
      if not isinstance(value, QVariant):
        raise TypeException('value', value, QVariant)
      #  writes the data member QVariant
      #      QGraphicsItemPrivate::ExtraStruct::value
      self.uglySide.call(
          'ritual_set_20QGraphicsItemPrivate11ExtraStruct5value',
          self._valueOf(value),
      )

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    def __copy__(self) -> ExtraStruct:
      """
      Gives a new QGraphicsItemPrivate::ExtraStruct made by Qt's copy
      constructor: a C++ QGraphicsItemPrivate::ExtraStruct of its own, which
      Python owns, holding what this one holds.
      """
      return QGraphicsItemPrivate.ExtraStruct(self)

    def __deepcopy__(self, memo: dict) -> ExtraStruct:
      """As '__copy__': C++ copies a QGraphicsItemPrivate::ExtraStruct whole."""
      return QGraphicsItemPrivate.ExtraStruct(self)

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @overload()
    def __init__(self) -> None:
      """
      Notes what was given, for Qt's
      'QGraphicsItemPrivate::ExtraStruct::ExtraStruct()', which is called at
      the first use.

      Qt's own words:
      https://doc.qt.io/qt-6/qgraphicsitemprivate-extrastruct.html
      """
      #  QGraphicsItemPrivate::ExtraStruct::ExtraStruct()
      self._noteCreation(
          QGraphicsItemPrivate.ExtraStruct, lambda: Rituals.callFrom(
              'QtWidgets',
              'ritual_ZN20QGraphicsItemPrivate11ExtraStructC1Ev',
          ))

    @overload(THIS)
    def __init__(self, other: QGraphicsItemPrivate.ExtraStruct) -> None:
      """
      Notes what was given, for Qt's
      'QGraphicsItemPrivate::ExtraStruct::ExtraStruct(const
      QGraphicsItemPrivate::ExtraStruct &other)', which is called at the
      first use.

      Qt's own words:
      https://doc.qt.io/qt-6/qgraphicsitemprivate-extrastruct.html

      Parameters
      ----------

      other : QGraphicsItemPrivate.ExtraStruct
        Passed on as a value: Qt reads the C++
        QGraphicsItemPrivate::ExtraStruct, which stays Python's own.
      """
      #  QGraphicsItemPrivate::ExtraStruct::ExtraStruct(const
      #      QGraphicsItemPrivate::ExtraStruct &other)
      self._noteCreation(
          QGraphicsItemPrivate.ExtraStruct, lambda: Rituals.callFrom(
              'QtWidgets',
              'ritual_ZN20QGraphicsItemPrivate11ExtraStructC1ERKS0_',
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

  #  Qt's 'QList<QGraphicsItemPrivate::ExtraStruct>': the list of
  #  QGraphicsItemPrivate::ExtraStruct, which 'QList[ExtraStruct]' gives. It
  #  is made here, so that there is one as soon as there can be a
  #  QGraphicsItemPrivate::ExtraStruct.
  QList.createSpecialization(
      ExtraStruct, 'value',
      make='ritual_list_make_QGraphicsItemPrivate__ExtraStruct',
      add='ritual_list_add_QGraphicsItemPrivate__ExtraStruct',
      size='ritual_list_size_QGraphicsItemPrivate__ExtraStruct',
      at='ritual_list_at_QGraphicsItemPrivate__ExtraStruct',
      drop='ritual_list_drop_QGraphicsItemPrivate__ExtraStruct',
  )

  class TransformData(CuteMixin, metaclass=MetaCute):
    """
    The cute side of Qt's QGraphicsItemPrivate::TransformData: a plain Python
    object standing in front of one C++ QGraphicsItemPrivate::TransformData.

    C++ hands a QGraphicsItemPrivate::TransformData around as a copy, so
    every C++ QGraphicsItemPrivate::TransformData behind a cute one is
    Python's own: it is removed, by the ritual named in '__delete_ritual__',
    when the cute object goes.

    What exists
    -----------

    Every function of Qt's QGraphicsItemPrivate::TransformData that has a
    ritual and that Python can call so far, 1 name in all:
    'computedFullTransform'. It can be made from Python, in 2 ways; see
    '__init__'. The data members of Qt's QGraphicsItemPrivate::TransformData
    that Python can read are attributes, 7 in all: 'transform', 'scale',
    'rotation', 'xOrigin', 'yOrigin', 'graphicsTransforms', 'onlyTransform';
    see the section 'NAMESPACE'.

    What has a ritual and is left out, and why
    ------------------------------------------

    - Qt's 'QGraphicsItemPrivate::TransformData::~TransformData()': the
      destructor: Python removes its C++ QGraphicsItemPrivate::TransformData
      by it, and has no other use for it.

    What to expect
    --------------

    - The C++ QGraphicsItemPrivate::TransformData is created at the first
      use, not by 'QGraphicsItemPrivate::TransformData(...)'.
    - A wrong argument is refused in Python, with 'DispatchException', and
      never reaches C++.
    - None is taken wherever Qt takes an object by its address, or text as C
      has it, and is passed on as nothing. Whether Qt can do with nothing
      there is as in C++.
    - A function giving a QGraphicsItemPrivate::TransformData back gives a
      copy the ritual made for Python, in a new cute
      QGraphicsItemPrivate::TransformData.
    """

    #  The cute classes this class names and is not built on. Each waits
    #  until it is made; see 'WAIT'. A type checker reads the imports at the
    #  top of the file instead.
    if not TYPE_CHECKING:
      QTransform = WAIT['QTransform']

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    #  Class Variables
    #  The class of Qt this class stands for.
    __qt_class__ = 'QGraphicsItemPrivate::TransformData'

    #  Qt's '~QGraphicsItemPrivate::TransformData()'. Naming it makes this a
    #  value class: Python owns every C++ QGraphicsItemPrivate::TransformData
    #  behind a cute one, and removes it by this ritual.
    __delete_ritual__ = 'ritual_ZN20QGraphicsItemPrivate13TransformDataD1Ev'

    #  Fallback Variables

    #  Private Variables

    #  Public Variables
    #  The data members of Qt's QGraphicsItemPrivate::TransformData, each
    #  read and written by rituals of its own. A member that is a value of a
    #  class is read in place: what reading it gives stands for the member
    #  itself, so a change made through it changes this object, as in C++.
    #  One that cannot be changed has no function writing it, and writing it
    #  is refused.
    transform = Field()
    scale = Field()
    rotation = Field()
    xOrigin = Field()
    yOrigin = Field()
    graphicsTransforms = Field()
    onlyTransform = Field()

    #  Virtual Variables

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @transform.GET
    def _getTransform(self) -> QTransform:
      """
      Reads Qt's data member 'QTransform
      QGraphicsItemPrivate::TransformData::transform' in place: what it gives
      stands for the member itself, and a change made through it changes this
      QGraphicsItemPrivate::TransformData. It keeps this object alive while
      it is held.
      """
      #  reads the data member QTransform
      #      QGraphicsItemPrivate::TransformData::transform
      address = self.uglySide.call(
          'ritual_get_20QGraphicsItemPrivate13TransformData9transform',
      )
      from ..QtGui import QTransform
      return QTransform._cuteInside(address, self)

    @scale.GET
    def _getScale(self) -> float:
      """
      Reads Qt's data member 'qreal
      QGraphicsItemPrivate::TransformData::scale'.
      """
      #  reads the data member qreal
      #      QGraphicsItemPrivate::TransformData::scale
      return self.uglySide.call(
          'ritual_get_20QGraphicsItemPrivate13TransformData5scale',
      )

    @rotation.GET
    def _getRotation(self) -> float:
      """
      Reads Qt's data member 'qreal
      QGraphicsItemPrivate::TransformData::rotation'.
      """
      #  reads the data member qreal
      #      QGraphicsItemPrivate::TransformData::rotation
      return self.uglySide.call(
          'ritual_get_20QGraphicsItemPrivate13TransformData8rotation',
      )

    @xOrigin.GET
    def _getXOrigin(self) -> float:
      """
      Reads Qt's data member 'qreal
      QGraphicsItemPrivate::TransformData::xOrigin'.
      """
      #  reads the data member qreal
      #      QGraphicsItemPrivate::TransformData::xOrigin
      return self.uglySide.call(
          'ritual_get_20QGraphicsItemPrivate13TransformData7xOrigin',
      )

    @yOrigin.GET
    def _getYOrigin(self) -> float:
      """
      Reads Qt's data member 'qreal
      QGraphicsItemPrivate::TransformData::yOrigin'.
      """
      #  reads the data member qreal
      #      QGraphicsItemPrivate::TransformData::yOrigin
      return self.uglySide.call(
          'ritual_get_20QGraphicsItemPrivate13TransformData7yOrigin',
      )

    @graphicsTransforms.GET
    def _getGraphicsTransforms(self) -> QList[QGraphicsTransform]:
      """
      Reads Qt's data member 'QList<QGraphicsTransform *>
      QGraphicsItemPrivate::TransformData::graphicsTransforms' in place: what
      it gives stands for the member itself, and a change made through it
      changes this QGraphicsItemPrivate::TransformData. It keeps this object
      alive while it is held.
      """
      #  reads the data member QList<QGraphicsTransform *>
      #      QGraphicsItemPrivate::TransformData::graphicsTransforms
      address = self.uglySide.call(
          'ritual_get_20QGraphicsItemPrivate13TransformData18graphicsTransf'
          'orms',
      )
      from . import QGraphicsTransform
      return QList[QGraphicsTransform]._cuteInside(address, self)

    @onlyTransform.GET
    def _getOnlyTransform(self) -> bool:
      """
      Reads Qt's data member 'bool
      QGraphicsItemPrivate::TransformData::onlyTransform'.
      """
      #  reads the data member bool
      #      QGraphicsItemPrivate::TransformData::onlyTransform
      return self.uglySide.call(
          'ritual_get_20QGraphicsItemPrivate13TransformData13onlyTransform',
      )

    @overload()
    @overload(QTransform)
    @overload(NoneType)
    def computedFullTransform(
        self,
        postmultiplyTransform: Optional[QTransform] = None,
    ) -> QTransform:
      """
      Calls Qt's 'QTransform
      QGraphicsItemPrivate::TransformData::computedFullTransform(QTransform
      *postmultiplyTransform) const'.

      Qt's own words:
      https://doc.qt.io/qt-6/qgraphicsitemprivate-transformdata.html

      Parameters
      ----------

      postmultiplyTransform : Optional[QTransform]
        Passed on as the address of its C++ object. None is passed on as no
        object. May be left out, as in Qt: it is then None.

      Returns
      -------

      QTransform
        A new cute QTransform around the copy Qt gave back. Python owns it.
      """
      #  QTransform
      #      QGraphicsItemPrivate::TransformData::computedFullTransform(
      #      QTransform *postmultiplyTransform) const
      address = self.uglySide.call(
          'ritual_ZNK20QGraphicsItemPrivate13TransformData21computedFullTra'
          'nsformEP10QTransform',
          self._addressOf(postmultiplyTransform),
      )
      from ..QtGui import QTransform
      return QTransform._cuteOwning(address)

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @transform.SET
    def _setTransform(self, value: QTransform) -> None:
      """
      Writes Qt's data member 'QTransform
      QGraphicsItemPrivate::TransformData::transform'. Anything but what the
      member holds is refused with 'TypeException'.
      """
      from ..QtGui import QTransform
      if not isinstance(value, QTransform):
        raise TypeException('transform', value, QTransform)
      #  writes the data member QTransform
      #      QGraphicsItemPrivate::TransformData::transform
      self.uglySide.call(
          'ritual_set_20QGraphicsItemPrivate13TransformData9transform',
          self._valueOf(value),
      )

    @scale.SET
    def _setScale(self, value: float) -> None:
      """
      Writes Qt's data member 'qreal
      QGraphicsItemPrivate::TransformData::scale'. Anything but what the
      member holds is refused with 'TypeException'.
      """
      if not isinstance(value, (int, float)):
        raise TypeException('scale', value, int, float)
      #  writes the data member qreal
      #      QGraphicsItemPrivate::TransformData::scale
      self.uglySide.call(
          'ritual_set_20QGraphicsItemPrivate13TransformData5scale', value,
      )

    @rotation.SET
    def _setRotation(self, value: float) -> None:
      """
      Writes Qt's data member 'qreal
      QGraphicsItemPrivate::TransformData::rotation'. Anything but what the
      member holds is refused with 'TypeException'.
      """
      if not isinstance(value, (int, float)):
        raise TypeException('rotation', value, int, float)
      #  writes the data member qreal
      #      QGraphicsItemPrivate::TransformData::rotation
      self.uglySide.call(
          'ritual_set_20QGraphicsItemPrivate13TransformData8rotation', value,
      )

    @xOrigin.SET
    def _setXOrigin(self, value: float) -> None:
      """
      Writes Qt's data member 'qreal
      QGraphicsItemPrivate::TransformData::xOrigin'. Anything but what the
      member holds is refused with 'TypeException'.
      """
      if not isinstance(value, (int, float)):
        raise TypeException('xOrigin', value, int, float)
      #  writes the data member qreal
      #      QGraphicsItemPrivate::TransformData::xOrigin
      self.uglySide.call(
          'ritual_set_20QGraphicsItemPrivate13TransformData7xOrigin', value,
      )

    @yOrigin.SET
    def _setYOrigin(self, value: float) -> None:
      """
      Writes Qt's data member 'qreal
      QGraphicsItemPrivate::TransformData::yOrigin'. Anything but what the
      member holds is refused with 'TypeException'.
      """
      if not isinstance(value, (int, float)):
        raise TypeException('yOrigin', value, int, float)
      #  writes the data member qreal
      #      QGraphicsItemPrivate::TransformData::yOrigin
      self.uglySide.call(
          'ritual_set_20QGraphicsItemPrivate13TransformData7yOrigin', value,
      )

    @graphicsTransforms.SET
    def _setGraphicsTransforms(
        self,
        value: QList[QGraphicsTransform],
    ) -> None:
      """
      Writes Qt's data member 'QList<QGraphicsTransform *>
      QGraphicsItemPrivate::TransformData::graphicsTransforms'. Anything but
      what the member holds is refused with 'TypeException'.
      """
      from . import QGraphicsTransform
      if isinstance(value, (list, tuple)):
        value = QList[QGraphicsTransform](value)
      if not isinstance(value, QList[QGraphicsTransform]):
        raise TypeException(
            'graphicsTransforms', value, QList[QGraphicsTransform])
      #  writes the data member QList<QGraphicsTransform *>
      #      QGraphicsItemPrivate::TransformData::graphicsTransforms
      self.uglySide.call(
          'ritual_set_20QGraphicsItemPrivate13TransformData18graphicsTransf'
          'orms',
          self._valueOf(value),
      )

    @onlyTransform.SET
    def _setOnlyTransform(self, value: bool) -> None:
      """
      Writes Qt's data member 'bool
      QGraphicsItemPrivate::TransformData::onlyTransform'. Anything but what
      the member holds is refused with 'TypeException'.
      """
      if not isinstance(value, bool):
        raise TypeException('onlyTransform', value, bool)
      #  writes the data member bool
      #      QGraphicsItemPrivate::TransformData::onlyTransform
      self.uglySide.call(
          'ritual_set_20QGraphicsItemPrivate13TransformData13onlyTransform',
          value,
      )

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    def __copy__(self) -> TransformData:
      """
      Gives a new QGraphicsItemPrivate::TransformData made by Qt's copy
      constructor: a C++ QGraphicsItemPrivate::TransformData of its own,
      which Python owns, holding what this one holds.
      """
      return QGraphicsItemPrivate.TransformData(self)

    def __deepcopy__(self, memo: dict) -> TransformData:
      """As '__copy__': C++ copies a QGraphicsItemPrivate::TransformData whole."""
      return QGraphicsItemPrivate.TransformData(self)

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @overload()
    def __init__(self) -> None:
      """
      Notes what was given, for Qt's
      'QGraphicsItemPrivate::TransformData::TransformData()', which is called
      at the first use.

      Qt's own words:
      https://doc.qt.io/qt-6/qgraphicsitemprivate-transformdata.html
      """
      #  QGraphicsItemPrivate::TransformData::TransformData()
      self._noteCreation(
          QGraphicsItemPrivate.TransformData, lambda: Rituals.callFrom(
              'QtWidgets',
              'ritual_ZN20QGraphicsItemPrivate13TransformDataC1Ev',
          ))

    @overload(THIS)
    def __init__(self, other: QGraphicsItemPrivate.TransformData) -> None:
      """
      Notes what was given, for Qt's
      'QGraphicsItemPrivate::TransformData::TransformData(const
      QGraphicsItemPrivate::TransformData &other)', which is called at the
      first use.

      Qt's own words:
      https://doc.qt.io/qt-6/qgraphicsitemprivate-transformdata.html

      Parameters
      ----------

      other : QGraphicsItemPrivate.TransformData
        Passed on as a value: Qt reads the C++
        QGraphicsItemPrivate::TransformData, which stays Python's own.
      """
      #  QGraphicsItemPrivate::TransformData::TransformData(const
      #      QGraphicsItemPrivate::TransformData &other)
      self._noteCreation(
          QGraphicsItemPrivate.TransformData, lambda: Rituals.callFrom(
              'QtWidgets',
              'ritual_ZN20QGraphicsItemPrivate13TransformDataC1ERKS0_',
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
  @overload(QGraphicsItem)
  @overload(NoneType)
  def get(item: Optional[QGraphicsItem]) -> Optional[QGraphicsItemPrivate]:
    """
    Calls Qt's 'const QGraphicsItemPrivate *QGraphicsItemPrivate::get(const
    QGraphicsItem *item)'.

    Qt's own words: https://doc.qt.io/qt-6/qgraphicsitemprivate.html#get

    Parameters
    ----------

    item : Optional[QGraphicsItem]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    Returns
    -------

    Optional[QGraphicsItemPrivate]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  const QGraphicsItemPrivate *QGraphicsItemPrivate::get(const
    #      QGraphicsItem *item)
    address = Rituals.callFrom(
        'QtWidgets', 'ritual_ZN20QGraphicsItemPrivate3getEPK13QGraphicsItem',
        CuteMixin._addressOf(item, 'QGraphicsItem'),
    )
    return QGraphicsItemPrivate._cuteAt(address)

  @staticmethod
  @overload(QGraphicsItem)
  @overload(NoneType)
  def movableAncestorIsSelected(item: Optional[QGraphicsItem]) -> bool:
    """
    Calls Qt's 'bool QGraphicsItemPrivate::movableAncestorIsSelected(const
    QGraphicsItem *item)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qgraphicsitemprivate.html

    Parameters
    ----------

    item : Optional[QGraphicsItem]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  bool QGraphicsItemPrivate::movableAncestorIsSelected(const
    #      QGraphicsItem *item)
    return Rituals.callFrom(
        'QtWidgets',
        'ritual_ZN20QGraphicsItemPrivate25movableAncestorIsSelectedEPK13QGr'
        'aphicsItem',
        CuteMixin._addressOf(item, 'QGraphicsItem'),
    )

  @staticmethod
  @overload(QGraphicsItem, QGraphicsItem)
  @overload(QGraphicsItem, NoneType)
  @overload(NoneType, QGraphicsItem)
  @overload(NoneType, NoneType)
  def insertionOrder(
      a: Optional[QGraphicsItem],
      b: Optional[QGraphicsItem],
  ) -> bool:
    """
    Calls Qt's 'bool QGraphicsItemPrivate::insertionOrder(QGraphicsItem *a,
    QGraphicsItem *b)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qgraphicsitemprivate.html#insertionOrder

    Parameters
    ----------

    a : Optional[QGraphicsItem]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    b : Optional[QGraphicsItem]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  bool QGraphicsItemPrivate::insertionOrder(QGraphicsItem *a,
    #      QGraphicsItem *b)
    return Rituals.callFrom(
        'QtWidgets',
        'ritual_ZN20QGraphicsItemPrivate14insertionOrderEP13QGraphicsItemS1'
        '_',
        CuteMixin._addressOf(a, 'QGraphicsItem'), CuteMixin._addressOf(b,
        'QGraphicsItem'),
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QGraphicsItemPrivate'

  #  A C++ QGraphicsItemPrivate Python makes is of a Cute++ class, in which
  #  Python can take functions over. This ritual hands one over; see
  #  'CuteMixin._takeOver'.
  __take_ritual__ = 'ritual_take_QGraphicsItemPrivate'

  #  The functions Qt calls itself that QGraphicsItemPrivate is the first to
  #  declare. A class of a program built on it can write one anew, and Qt
  #  then calls that. For each name: the key C++ knows the function by, what
  #  it gives, and what it takes.
  __virtual_functions__ = {
      'updateSceneTransformFromParent': (
          ('_ZN20QGraphicsItemPrivate30updateSceneTransformFromParentEv',
           ('nothing', 'nothing', ''),
           ()),
      ),
      'setPosHelper': (
          ('_ZN20QGraphicsItemPrivate12setPosHelperERK7QPointF',
           ('nothing', 'nothing', ''),
           (
               ('address', 'value', 'QtCore:QPointF'),
           )),
      ),
      'transformChanged': (
          ('_ZN20QGraphicsItemPrivate16transformChangedEv',
           ('nothing', 'nothing', ''),
           ()),
      ),
      'resolveFont': (
          ('_ZN20QGraphicsItemPrivate11resolveFontEj',
           ('nothing', 'nothing', ''),
           (
               ('unsigned int', 'number', ''),
           )),
      ),
      'resolvePalette': (
          ('_ZN20QGraphicsItemPrivate14resolvePaletteEj',
           ('nothing', 'nothing', ''),
           (
               ('unsigned int', 'number', ''),
           )),
      ),
      'isProxyWidget': (
          ('_ZNK20QGraphicsItemPrivate13isProxyWidgetEv',
           ('bool', 'number', ''),
           ()),
      ),
      'subFocusItemChange': (
          ('_ZN20QGraphicsItemPrivate18subFocusItemChangeEv',
           ('nothing', 'nothing', ''),
           ()),
      ),
      'focusScopeItemChange': (
          ('_ZN20QGraphicsItemPrivate20focusScopeItemChangeEb',
           ('nothing', 'nothing', ''),
           (
               ('bool', 'number', ''),
           )),
      ),
      'siblingOrderChange': (
          ('_ZN20QGraphicsItemPrivate18siblingOrderChangeEv',
           ('nothing', 'nothing', ''),
           ()),
      ),
      'width': (
          ('_ZNK20QGraphicsItemPrivate5widthEv',
           ('double', 'number', ''),
           ()),
      ),
      'setWidth': (
          ('_ZN20QGraphicsItemPrivate8setWidthEd',
           ('nothing', 'nothing', ''),
           (
               ('double', 'number', ''),
           )),
      ),
      'resetWidth': (
          ('_ZN20QGraphicsItemPrivate10resetWidthEv',
           ('nothing', 'nothing', ''),
           ()),
      ),
      'height': (
          ('_ZNK20QGraphicsItemPrivate6heightEv',
           ('double', 'number', ''),
           ()),
      ),
      'setHeight': (
          ('_ZN20QGraphicsItemPrivate9setHeightEd',
           ('nothing', 'nothing', ''),
           (
               ('double', 'number', ''),
           )),
      ),
      'resetHeight': (
          ('_ZN20QGraphicsItemPrivate11resetHeightEv',
           ('nothing', 'nothing', ''),
           ()),
      ),
  }

  #  Qt's '~QGraphicsItemPrivate()'. Naming it makes this a value class:
  #  Python owns every C++ QGraphicsItemPrivate behind a cute one, and
  #  removes it by this ritual.
  __delete_ritual__ = 'ritual_ZN20QGraphicsItemPrivateD1Ev'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QGraphicsItemPrivate, each read and written by
  #  rituals of its own. A member that is a value of a class is read in
  #  place: what reading it gives stands for the member itself, so a change
  #  made through it changes this object, as in C++. One that cannot be
  #  changed has no function writing it, and writing it is refused.
  extras = Field()
  childrenBoundingRect = Field()
  needsRepaint = Field()
  paintedViewBoundingRects = Field()
  pos = Field()
  z = Field()
  opacity = Field()
  scene = Field()
  parent = Field()
  children = Field()
  transformData = Field()
  graphicsEffect = Field()
  sceneTransform = Field()
  index = Field()
  siblingIndex = Field()
  itemDepth = Field()
  focusProxy = Field()
  subFocusItem = Field()
  focusScopeItem = Field()
  imHints = Field()
  panelModality = Field()
  acceptedMouseButtons = Field()
  visible = Field()
  explicitlyHidden = Field()
  enabled = Field()
  explicitlyDisabled = Field()
  selected = Field()
  acceptsHover = Field()
  acceptDrops = Field()
  isMemberOfGroup = Field()
  handlesChildEvents = Field()
  itemDiscovered = Field()
  hasCursor = Field()
  ancestorFlags = Field()
  cacheMode = Field()
  hasBoundingRegionGranularity = Field()
  isWidget = Field()
  dirty = Field()
  dirtyChildren = Field()
  localCollisionHack = Field()
  inSetPosHelper = Field()
  needSortChildren = Field()
  allChildrenDirty = Field()
  fullUpdatePending = Field()
  flags = Field()
  paintedViewBoundingRectsNeedRepaint = Field()
  dirtySceneTransform = Field()
  geometryChanged = Field()
  inDestructor = Field()
  isObject = Field()
  ignoreVisible = Field()
  ignoreOpacity = Field()
  acceptTouchEvents = Field()
  acceptedTouchBeginEvent = Field()
  filtersDescendantEvents = Field()
  sceneTransformTranslateOnly = Field()
  notifyBoundingRectChanged = Field()
  notifyInvalidated = Field()
  mouseSetsFocus = Field()
  explicitActivate = Field()
  wantsActive = Field()
  holesInSiblingIndex = Field()
  sequentialOrdering = Field()
  updateDueToGraphicsEffect = Field()
  scenePosDescendants = Field()
  pendingPolish = Field()
  mayHaveChildWithGraphicsEffect = Field()
  sendParentChangeNotification = Field()
  dirtyChildrenBoundingRect = Field()
  padding = Field()
  globalStackingOrder = Field()
  q_ptr = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @extras.GET
  def _getExtras(self) -> QList[ExtraStruct]:
    """
    Reads Qt's data member 'QList<QGraphicsItemPrivate::ExtraStruct>
    QGraphicsItemPrivate::extras' in place: what it gives stands for the
    member itself, and a change made through it changes this
    QGraphicsItemPrivate. It keeps this object alive while it is held.
    """
    #  reads the data member QList<ExtraStruct> QGraphicsItemPrivate::extras
    address = self.uglySide.call('ritual_get_20QGraphicsItemPrivate6extras')
    return QList[QGraphicsItemPrivate.ExtraStruct]._cuteInside(address, self)

  @childrenBoundingRect.GET
  def _getChildrenBoundingRect(self) -> QRectF:
    """
    Reads Qt's data member 'QRectF
    QGraphicsItemPrivate::childrenBoundingRect' in place: what it gives
    stands for the member itself, and a change made through it changes this
    QGraphicsItemPrivate. It keeps this object alive while it is held.
    """
    #  reads the data member QRectF
    #      QGraphicsItemPrivate::childrenBoundingRect
    address = self.uglySide.call(
        'ritual_get_20QGraphicsItemPrivate20childrenBoundingRect',
    )
    from ..QtCore import QRectF
    return QRectF._cuteInside(address, self)

  @needsRepaint.GET
  def _getNeedsRepaint(self) -> QRectF:
    """
    Reads Qt's data member 'QRectF QGraphicsItemPrivate::needsRepaint' in
    place: what it gives stands for the member itself, and a change made
    through it changes this QGraphicsItemPrivate. It keeps this object alive
    while it is held.
    """
    #  reads the data member QRectF QGraphicsItemPrivate::needsRepaint
    address = self.uglySide.call(
        'ritual_get_20QGraphicsItemPrivate12needsRepaint',
    )
    from ..QtCore import QRectF
    return QRectF._cuteInside(address, self)

  @paintedViewBoundingRects.GET
  def _getPaintedViewBoundingRects(self) -> QHash[QWidget, QRect]:
    """
    Reads Qt's data member 'QHash<QWidget *, QRect>
    QGraphicsItemPrivate::paintedViewBoundingRects' in place: what it gives
    stands for the member itself, and a change made through it changes this
    QGraphicsItemPrivate. It keeps this object alive while it is held.
    """
    #  reads the data member QHash<QWidget *, QRect>
    #      QGraphicsItemPrivate::paintedViewBoundingRects
    address = self.uglySide.call(
        'ritual_get_20QGraphicsItemPrivate24paintedViewBoundingRects',
    )
    from ..QtCore import QRect
    return QHash[QWidget, QRect]._cuteInside(address, self)

  @pos.GET
  def _getPos(self) -> QPointF:
    """
    Reads Qt's data member 'QPointF QGraphicsItemPrivate::pos' in place: what
    it gives stands for the member itself, and a change made through it
    changes this QGraphicsItemPrivate. It keeps this object alive while it is
    held.
    """
    #  reads the data member QPointF QGraphicsItemPrivate::pos
    address = self.uglySide.call('ritual_get_20QGraphicsItemPrivate3pos')
    from ..QtCore import QPointF
    return QPointF._cuteInside(address, self)

  @z.GET
  def _getZ(self) -> float:
    """
    Reads Qt's data member 'qreal QGraphicsItemPrivate::z'.
    """
    #  reads the data member qreal QGraphicsItemPrivate::z
    return self.uglySide.call('ritual_get_20QGraphicsItemPrivate1z')

  @opacity.GET
  def _getOpacity(self) -> float:
    """
    Reads Qt's data member 'qreal QGraphicsItemPrivate::opacity'.
    """
    #  reads the data member qreal QGraphicsItemPrivate::opacity
    return self.uglySide.call('ritual_get_20QGraphicsItemPrivate7opacity')

  @scene.GET
  def _getScene(self) -> Optional[QGraphicsScene]:
    """
    Reads Qt's data member 'QGraphicsScene * QGraphicsItemPrivate::scene'.
    """
    #  reads the data member QGraphicsScene * QGraphicsItemPrivate::scene
    address = self.uglySide.call('ritual_get_20QGraphicsItemPrivate5scene')
    from . import QGraphicsScene
    return QGraphicsScene._cuteAt(address)

  @parent.GET
  def _getParent(self) -> Optional[QGraphicsItem]:
    """
    Reads Qt's data member 'QGraphicsItem * QGraphicsItemPrivate::parent'.
    """
    #  reads the data member QGraphicsItem * QGraphicsItemPrivate::parent
    address = self.uglySide.call('ritual_get_20QGraphicsItemPrivate6parent')
    return QGraphicsItem._cuteAt(address)

  @children.GET
  def _getChildren(self) -> QList[QGraphicsItem]:
    """
    Reads Qt's data member 'QList<QGraphicsItem *>
    QGraphicsItemPrivate::children' in place: what it gives stands for the
    member itself, and a change made through it changes this
    QGraphicsItemPrivate. It keeps this object alive while it is held.
    """
    #  reads the data member QList<QGraphicsItem *>
    #      QGraphicsItemPrivate::children
    address = self.uglySide.call(
        'ritual_get_20QGraphicsItemPrivate8children',
    )
    return QList[QGraphicsItem]._cuteInside(address, self)

  @transformData.GET
  def _getTransformData(self) -> Optional[TransformData]:
    """
    Reads Qt's data member 'QGraphicsItemPrivate::TransformData *
    QGraphicsItemPrivate::transformData'.
    """
    #  reads the data member TransformData *
    #      QGraphicsItemPrivate::transformData
    address = self.uglySide.call(
        'ritual_get_20QGraphicsItemPrivate13transformData',
    )
    return QGraphicsItemPrivate.TransformData._cuteAt(address)

  @graphicsEffect.GET
  def _getGraphicsEffect(self) -> Optional[QGraphicsEffect]:
    """
    Reads Qt's data member 'QGraphicsEffect *
    QGraphicsItemPrivate::graphicsEffect'.
    """
    #  reads the data member QGraphicsEffect *
    #      QGraphicsItemPrivate::graphicsEffect
    address = self.uglySide.call(
        'ritual_get_20QGraphicsItemPrivate14graphicsEffect',
    )
    from . import QGraphicsEffect
    return QGraphicsEffect._cuteAt(address)

  @sceneTransform.GET
  def _getSceneTransform(self) -> QTransform:
    """
    Reads Qt's data member 'QTransform QGraphicsItemPrivate::sceneTransform'
    in place: what it gives stands for the member itself, and a change made
    through it changes this QGraphicsItemPrivate. It keeps this object alive
    while it is held.
    """
    #  reads the data member QTransform QGraphicsItemPrivate::sceneTransform
    address = self.uglySide.call(
        'ritual_get_20QGraphicsItemPrivate14sceneTransform',
    )
    from ..QtGui import QTransform
    return QTransform._cuteInside(address, self)

  @index.GET
  def _getIndex(self) -> int:
    """
    Reads Qt's data member 'int QGraphicsItemPrivate::index'.
    """
    #  reads the data member int QGraphicsItemPrivate::index
    return self.uglySide.call('ritual_get_20QGraphicsItemPrivate5index')

  @siblingIndex.GET
  def _getSiblingIndex(self) -> int:
    """
    Reads Qt's data member 'int QGraphicsItemPrivate::siblingIndex'.
    """
    #  reads the data member int QGraphicsItemPrivate::siblingIndex
    return self.uglySide.call(
        'ritual_get_20QGraphicsItemPrivate12siblingIndex',
    )

  @itemDepth.GET
  def _getItemDepth(self) -> int:
    """
    Reads Qt's data member 'int QGraphicsItemPrivate::itemDepth'.
    """
    #  reads the data member int QGraphicsItemPrivate::itemDepth
    return self.uglySide.call('ritual_get_20QGraphicsItemPrivate9itemDepth')

  @focusProxy.GET
  def _getFocusProxy(self) -> Optional[QGraphicsItem]:
    """
    Reads Qt's data member 'QGraphicsItem *
    QGraphicsItemPrivate::focusProxy'.
    """
    #  reads the data member QGraphicsItem * QGraphicsItemPrivate::focusProxy
    address = self.uglySide.call(
        'ritual_get_20QGraphicsItemPrivate10focusProxy',
    )
    return QGraphicsItem._cuteAt(address)

  @subFocusItem.GET
  def _getSubFocusItem(self) -> Optional[QGraphicsItem]:
    """
    Reads Qt's data member 'QGraphicsItem *
    QGraphicsItemPrivate::subFocusItem'.
    """
    #  reads the data member QGraphicsItem *
    #      QGraphicsItemPrivate::subFocusItem
    address = self.uglySide.call(
        'ritual_get_20QGraphicsItemPrivate12subFocusItem',
    )
    return QGraphicsItem._cuteAt(address)

  @focusScopeItem.GET
  def _getFocusScopeItem(self) -> Optional[QGraphicsItem]:
    """
    Reads Qt's data member 'QGraphicsItem *
    QGraphicsItemPrivate::focusScopeItem'.
    """
    #  reads the data member QGraphicsItem *
    #      QGraphicsItemPrivate::focusScopeItem
    address = self.uglySide.call(
        'ritual_get_20QGraphicsItemPrivate14focusScopeItem',
    )
    return QGraphicsItem._cuteAt(address)

  @imHints.GET
  def _getImHints(self) -> Qt.InputMethodHints:
    """
    Reads Qt's data member 'Qt::InputMethodHints
    QGraphicsItemPrivate::imHints'.
    """
    #  reads the data member Qt::InputMethodHints
    #      QGraphicsItemPrivate::imHints
    return Qt.InputMethodHints(self.uglySide.call(
        'ritual_get_20QGraphicsItemPrivate7imHints',
    ))

  @panelModality.GET
  def _getPanelModality(self) -> QGraphicsItem.PanelModality:
    """
    Reads Qt's data member 'QGraphicsItem::PanelModality
    QGraphicsItemPrivate::panelModality'.
    """
    #  reads the data member QGraphicsItem::PanelModality
    #      QGraphicsItemPrivate::panelModality
    return QGraphicsItem.PanelModality(self.uglySide.call(
        'ritual_get_20QGraphicsItemPrivate13panelModality',
    ))

  @acceptedMouseButtons.GET
  def _getAcceptedMouseButtons(self) -> int:
    """
    Reads Qt's data member 'quint32
    QGraphicsItemPrivate::acceptedMouseButtons'.
    """
    #  reads the data member quint32
    #      QGraphicsItemPrivate::acceptedMouseButtons
    return self.uglySide.call(
        'ritual_get_20QGraphicsItemPrivate20acceptedMouseButtons',
    )

  @visible.GET
  def _getVisible(self) -> int:
    """
    Reads Qt's data member 'quint32 QGraphicsItemPrivate::visible'.
    """
    #  reads the data member quint32 QGraphicsItemPrivate::visible
    return self.uglySide.call('ritual_get_20QGraphicsItemPrivate7visible')

  @explicitlyHidden.GET
  def _getExplicitlyHidden(self) -> int:
    """
    Reads Qt's data member 'quint32 QGraphicsItemPrivate::explicitlyHidden'.
    """
    #  reads the data member quint32 QGraphicsItemPrivate::explicitlyHidden
    return self.uglySide.call(
        'ritual_get_20QGraphicsItemPrivate16explicitlyHidden',
    )

  @enabled.GET
  def _getEnabled(self) -> int:
    """
    Reads Qt's data member 'quint32 QGraphicsItemPrivate::enabled'.
    """
    #  reads the data member quint32 QGraphicsItemPrivate::enabled
    return self.uglySide.call('ritual_get_20QGraphicsItemPrivate7enabled')

  @explicitlyDisabled.GET
  def _getExplicitlyDisabled(self) -> int:
    """
    Reads Qt's data member 'quint32
    QGraphicsItemPrivate::explicitlyDisabled'.
    """
    #  reads the data member quint32 QGraphicsItemPrivate::explicitlyDisabled
    return self.uglySide.call(
        'ritual_get_20QGraphicsItemPrivate18explicitlyDisabled',
    )

  @selected.GET
  def _getSelected(self) -> int:
    """
    Reads Qt's data member 'quint32 QGraphicsItemPrivate::selected'.
    """
    #  reads the data member quint32 QGraphicsItemPrivate::selected
    return self.uglySide.call('ritual_get_20QGraphicsItemPrivate8selected')

  @acceptsHover.GET
  def _getAcceptsHover(self) -> int:
    """
    Reads Qt's data member 'quint32 QGraphicsItemPrivate::acceptsHover'.
    """
    #  reads the data member quint32 QGraphicsItemPrivate::acceptsHover
    return self.uglySide.call(
        'ritual_get_20QGraphicsItemPrivate12acceptsHover',
    )

  @acceptDrops.GET
  def _getAcceptDrops(self) -> int:
    """
    Reads Qt's data member 'quint32 QGraphicsItemPrivate::acceptDrops'.
    """
    #  reads the data member quint32 QGraphicsItemPrivate::acceptDrops
    return self.uglySide.call(
        'ritual_get_20QGraphicsItemPrivate11acceptDrops',
    )

  @isMemberOfGroup.GET
  def _getIsMemberOfGroup(self) -> int:
    """
    Reads Qt's data member 'quint32 QGraphicsItemPrivate::isMemberOfGroup'.
    """
    #  reads the data member quint32 QGraphicsItemPrivate::isMemberOfGroup
    return self.uglySide.call(
        'ritual_get_20QGraphicsItemPrivate15isMemberOfGroup',
    )

  @handlesChildEvents.GET
  def _getHandlesChildEvents(self) -> int:
    """
    Reads Qt's data member 'quint32
    QGraphicsItemPrivate::handlesChildEvents'.
    """
    #  reads the data member quint32 QGraphicsItemPrivate::handlesChildEvents
    return self.uglySide.call(
        'ritual_get_20QGraphicsItemPrivate18handlesChildEvents',
    )

  @itemDiscovered.GET
  def _getItemDiscovered(self) -> int:
    """
    Reads Qt's data member 'quint32 QGraphicsItemPrivate::itemDiscovered'.
    """
    #  reads the data member quint32 QGraphicsItemPrivate::itemDiscovered
    return self.uglySide.call(
        'ritual_get_20QGraphicsItemPrivate14itemDiscovered',
    )

  @hasCursor.GET
  def _getHasCursor(self) -> int:
    """
    Reads Qt's data member 'quint32 QGraphicsItemPrivate::hasCursor'.
    """
    #  reads the data member quint32 QGraphicsItemPrivate::hasCursor
    return self.uglySide.call('ritual_get_20QGraphicsItemPrivate9hasCursor')

  @ancestorFlags.GET
  def _getAncestorFlags(self) -> int:
    """
    Reads Qt's data member 'quint32 QGraphicsItemPrivate::ancestorFlags'.
    """
    #  reads the data member quint32 QGraphicsItemPrivate::ancestorFlags
    return self.uglySide.call(
        'ritual_get_20QGraphicsItemPrivate13ancestorFlags',
    )

  @cacheMode.GET
  def _getCacheMode(self) -> int:
    """
    Reads Qt's data member 'quint32 QGraphicsItemPrivate::cacheMode'.
    """
    #  reads the data member quint32 QGraphicsItemPrivate::cacheMode
    return self.uglySide.call('ritual_get_20QGraphicsItemPrivate9cacheMode')

  @hasBoundingRegionGranularity.GET
  def _getHasBoundingRegionGranularity(self) -> int:
    """
    Reads Qt's data member 'quint32
    QGraphicsItemPrivate::hasBoundingRegionGranularity'.
    """
    #  reads the data member quint32
    #      QGraphicsItemPrivate::hasBoundingRegionGranularity
    return self.uglySide.call(
        'ritual_get_20QGraphicsItemPrivate28hasBoundingRegionGranularity',
    )

  @isWidget.GET
  def _getIsWidget(self) -> int:
    """
    Reads Qt's data member 'quint32 QGraphicsItemPrivate::isWidget'.
    """
    #  reads the data member quint32 QGraphicsItemPrivate::isWidget
    return self.uglySide.call('ritual_get_20QGraphicsItemPrivate8isWidget')

  @dirty.GET
  def _getDirty(self) -> int:
    """
    Reads Qt's data member 'quint32 QGraphicsItemPrivate::dirty'.
    """
    #  reads the data member quint32 QGraphicsItemPrivate::dirty
    return self.uglySide.call('ritual_get_20QGraphicsItemPrivate5dirty')

  @dirtyChildren.GET
  def _getDirtyChildren(self) -> int:
    """
    Reads Qt's data member 'quint32 QGraphicsItemPrivate::dirtyChildren'.
    """
    #  reads the data member quint32 QGraphicsItemPrivate::dirtyChildren
    return self.uglySide.call(
        'ritual_get_20QGraphicsItemPrivate13dirtyChildren',
    )

  @localCollisionHack.GET
  def _getLocalCollisionHack(self) -> int:
    """
    Reads Qt's data member 'quint32
    QGraphicsItemPrivate::localCollisionHack'.
    """
    #  reads the data member quint32 QGraphicsItemPrivate::localCollisionHack
    return self.uglySide.call(
        'ritual_get_20QGraphicsItemPrivate18localCollisionHack',
    )

  @inSetPosHelper.GET
  def _getInSetPosHelper(self) -> int:
    """
    Reads Qt's data member 'quint32 QGraphicsItemPrivate::inSetPosHelper'.
    """
    #  reads the data member quint32 QGraphicsItemPrivate::inSetPosHelper
    return self.uglySide.call(
        'ritual_get_20QGraphicsItemPrivate14inSetPosHelper',
    )

  @needSortChildren.GET
  def _getNeedSortChildren(self) -> int:
    """
    Reads Qt's data member 'quint32 QGraphicsItemPrivate::needSortChildren'.
    """
    #  reads the data member quint32 QGraphicsItemPrivate::needSortChildren
    return self.uglySide.call(
        'ritual_get_20QGraphicsItemPrivate16needSortChildren',
    )

  @allChildrenDirty.GET
  def _getAllChildrenDirty(self) -> int:
    """
    Reads Qt's data member 'quint32 QGraphicsItemPrivate::allChildrenDirty'.
    """
    #  reads the data member quint32 QGraphicsItemPrivate::allChildrenDirty
    return self.uglySide.call(
        'ritual_get_20QGraphicsItemPrivate16allChildrenDirty',
    )

  @fullUpdatePending.GET
  def _getFullUpdatePending(self) -> int:
    """
    Reads Qt's data member 'quint32 QGraphicsItemPrivate::fullUpdatePending'.
    """
    #  reads the data member quint32 QGraphicsItemPrivate::fullUpdatePending
    return self.uglySide.call(
        'ritual_get_20QGraphicsItemPrivate17fullUpdatePending',
    )

  @flags.GET
  def _getFlags(self) -> int:
    """
    Reads Qt's data member 'quint32 QGraphicsItemPrivate::flags'.
    """
    #  reads the data member quint32 QGraphicsItemPrivate::flags
    return self.uglySide.call('ritual_get_20QGraphicsItemPrivate5flags')

  @paintedViewBoundingRectsNeedRepaint.GET
  def _getPaintedViewBoundingRectsNeedRepaint(self) -> int:
    """
    Reads Qt's data member 'quint32
    QGraphicsItemPrivate::paintedViewBoundingRectsNeedRepaint'.
    """
    #  reads the data member quint32
    #      QGraphicsItemPrivate::paintedViewBoundingRectsNeedRepaint
    return self.uglySide.call(
        'ritual_get_20QGraphicsItemPrivate35paintedViewBoundingRectsNeedRep'
        'aint',
    )

  @dirtySceneTransform.GET
  def _getDirtySceneTransform(self) -> int:
    """
    Reads Qt's data member 'quint32
    QGraphicsItemPrivate::dirtySceneTransform'.
    """
    #  reads the data member quint32
    #      QGraphicsItemPrivate::dirtySceneTransform
    return self.uglySide.call(
        'ritual_get_20QGraphicsItemPrivate19dirtySceneTransform',
    )

  @geometryChanged.GET
  def _getGeometryChanged(self) -> int:
    """
    Reads Qt's data member 'quint32 QGraphicsItemPrivate::geometryChanged'.
    """
    #  reads the data member quint32 QGraphicsItemPrivate::geometryChanged
    return self.uglySide.call(
        'ritual_get_20QGraphicsItemPrivate15geometryChanged',
    )

  @inDestructor.GET
  def _getInDestructor(self) -> int:
    """
    Reads Qt's data member 'quint32 QGraphicsItemPrivate::inDestructor'.
    """
    #  reads the data member quint32 QGraphicsItemPrivate::inDestructor
    return self.uglySide.call(
        'ritual_get_20QGraphicsItemPrivate12inDestructor',
    )

  @isObject.GET
  def _getIsObject(self) -> int:
    """
    Reads Qt's data member 'quint32 QGraphicsItemPrivate::isObject'.
    """
    #  reads the data member quint32 QGraphicsItemPrivate::isObject
    return self.uglySide.call('ritual_get_20QGraphicsItemPrivate8isObject')

  @ignoreVisible.GET
  def _getIgnoreVisible(self) -> int:
    """
    Reads Qt's data member 'quint32 QGraphicsItemPrivate::ignoreVisible'.
    """
    #  reads the data member quint32 QGraphicsItemPrivate::ignoreVisible
    return self.uglySide.call(
        'ritual_get_20QGraphicsItemPrivate13ignoreVisible',
    )

  @ignoreOpacity.GET
  def _getIgnoreOpacity(self) -> int:
    """
    Reads Qt's data member 'quint32 QGraphicsItemPrivate::ignoreOpacity'.
    """
    #  reads the data member quint32 QGraphicsItemPrivate::ignoreOpacity
    return self.uglySide.call(
        'ritual_get_20QGraphicsItemPrivate13ignoreOpacity',
    )

  @acceptTouchEvents.GET
  def _getAcceptTouchEvents(self) -> int:
    """
    Reads Qt's data member 'quint32 QGraphicsItemPrivate::acceptTouchEvents'.
    """
    #  reads the data member quint32 QGraphicsItemPrivate::acceptTouchEvents
    return self.uglySide.call(
        'ritual_get_20QGraphicsItemPrivate17acceptTouchEvents',
    )

  @acceptedTouchBeginEvent.GET
  def _getAcceptedTouchBeginEvent(self) -> int:
    """
    Reads Qt's data member 'quint32
    QGraphicsItemPrivate::acceptedTouchBeginEvent'.
    """
    #  reads the data member quint32
    #      QGraphicsItemPrivate::acceptedTouchBeginEvent
    return self.uglySide.call(
        'ritual_get_20QGraphicsItemPrivate23acceptedTouchBeginEvent',
    )

  @filtersDescendantEvents.GET
  def _getFiltersDescendantEvents(self) -> int:
    """
    Reads Qt's data member 'quint32
    QGraphicsItemPrivate::filtersDescendantEvents'.
    """
    #  reads the data member quint32
    #      QGraphicsItemPrivate::filtersDescendantEvents
    return self.uglySide.call(
        'ritual_get_20QGraphicsItemPrivate23filtersDescendantEvents',
    )

  @sceneTransformTranslateOnly.GET
  def _getSceneTransformTranslateOnly(self) -> int:
    """
    Reads Qt's data member 'quint32
    QGraphicsItemPrivate::sceneTransformTranslateOnly'.
    """
    #  reads the data member quint32
    #      QGraphicsItemPrivate::sceneTransformTranslateOnly
    return self.uglySide.call(
        'ritual_get_20QGraphicsItemPrivate27sceneTransformTranslateOnly',
    )

  @notifyBoundingRectChanged.GET
  def _getNotifyBoundingRectChanged(self) -> int:
    """
    Reads Qt's data member 'quint32
    QGraphicsItemPrivate::notifyBoundingRectChanged'.
    """
    #  reads the data member quint32
    #      QGraphicsItemPrivate::notifyBoundingRectChanged
    return self.uglySide.call(
        'ritual_get_20QGraphicsItemPrivate25notifyBoundingRectChanged',
    )

  @notifyInvalidated.GET
  def _getNotifyInvalidated(self) -> int:
    """
    Reads Qt's data member 'quint32 QGraphicsItemPrivate::notifyInvalidated'.
    """
    #  reads the data member quint32 QGraphicsItemPrivate::notifyInvalidated
    return self.uglySide.call(
        'ritual_get_20QGraphicsItemPrivate17notifyInvalidated',
    )

  @mouseSetsFocus.GET
  def _getMouseSetsFocus(self) -> int:
    """
    Reads Qt's data member 'quint32 QGraphicsItemPrivate::mouseSetsFocus'.
    """
    #  reads the data member quint32 QGraphicsItemPrivate::mouseSetsFocus
    return self.uglySide.call(
        'ritual_get_20QGraphicsItemPrivate14mouseSetsFocus',
    )

  @explicitActivate.GET
  def _getExplicitActivate(self) -> int:
    """
    Reads Qt's data member 'quint32 QGraphicsItemPrivate::explicitActivate'.
    """
    #  reads the data member quint32 QGraphicsItemPrivate::explicitActivate
    return self.uglySide.call(
        'ritual_get_20QGraphicsItemPrivate16explicitActivate',
    )

  @wantsActive.GET
  def _getWantsActive(self) -> int:
    """
    Reads Qt's data member 'quint32 QGraphicsItemPrivate::wantsActive'.
    """
    #  reads the data member quint32 QGraphicsItemPrivate::wantsActive
    return self.uglySide.call(
        'ritual_get_20QGraphicsItemPrivate11wantsActive',
    )

  @holesInSiblingIndex.GET
  def _getHolesInSiblingIndex(self) -> int:
    """
    Reads Qt's data member 'quint32
    QGraphicsItemPrivate::holesInSiblingIndex'.
    """
    #  reads the data member quint32
    #      QGraphicsItemPrivate::holesInSiblingIndex
    return self.uglySide.call(
        'ritual_get_20QGraphicsItemPrivate19holesInSiblingIndex',
    )

  @sequentialOrdering.GET
  def _getSequentialOrdering(self) -> int:
    """
    Reads Qt's data member 'quint32
    QGraphicsItemPrivate::sequentialOrdering'.
    """
    #  reads the data member quint32 QGraphicsItemPrivate::sequentialOrdering
    return self.uglySide.call(
        'ritual_get_20QGraphicsItemPrivate18sequentialOrdering',
    )

  @updateDueToGraphicsEffect.GET
  def _getUpdateDueToGraphicsEffect(self) -> int:
    """
    Reads Qt's data member 'quint32
    QGraphicsItemPrivate::updateDueToGraphicsEffect'.
    """
    #  reads the data member quint32
    #      QGraphicsItemPrivate::updateDueToGraphicsEffect
    return self.uglySide.call(
        'ritual_get_20QGraphicsItemPrivate25updateDueToGraphicsEffect',
    )

  @scenePosDescendants.GET
  def _getScenePosDescendants(self) -> int:
    """
    Reads Qt's data member 'quint32
    QGraphicsItemPrivate::scenePosDescendants'.
    """
    #  reads the data member quint32
    #      QGraphicsItemPrivate::scenePosDescendants
    return self.uglySide.call(
        'ritual_get_20QGraphicsItemPrivate19scenePosDescendants',
    )

  @pendingPolish.GET
  def _getPendingPolish(self) -> int:
    """
    Reads Qt's data member 'quint32 QGraphicsItemPrivate::pendingPolish'.
    """
    #  reads the data member quint32 QGraphicsItemPrivate::pendingPolish
    return self.uglySide.call(
        'ritual_get_20QGraphicsItemPrivate13pendingPolish',
    )

  @mayHaveChildWithGraphicsEffect.GET
  def _getMayHaveChildWithGraphicsEffect(self) -> int:
    """
    Reads Qt's data member 'quint32
    QGraphicsItemPrivate::mayHaveChildWithGraphicsEffect'.
    """
    #  reads the data member quint32
    #      QGraphicsItemPrivate::mayHaveChildWithGraphicsEffect
    return self.uglySide.call(
        'ritual_get_20QGraphicsItemPrivate30mayHaveChildWithGraphicsEffect',
    )

  @sendParentChangeNotification.GET
  def _getSendParentChangeNotification(self) -> int:
    """
    Reads Qt's data member 'quint32
    QGraphicsItemPrivate::sendParentChangeNotification'.
    """
    #  reads the data member quint32
    #      QGraphicsItemPrivate::sendParentChangeNotification
    return self.uglySide.call(
        'ritual_get_20QGraphicsItemPrivate28sendParentChangeNotification',
    )

  @dirtyChildrenBoundingRect.GET
  def _getDirtyChildrenBoundingRect(self) -> int:
    """
    Reads Qt's data member 'quint32
    QGraphicsItemPrivate::dirtyChildrenBoundingRect'.
    """
    #  reads the data member quint32
    #      QGraphicsItemPrivate::dirtyChildrenBoundingRect
    return self.uglySide.call(
        'ritual_get_20QGraphicsItemPrivate25dirtyChildrenBoundingRect',
    )

  @padding.GET
  def _getPadding(self) -> int:
    """
    Reads Qt's data member 'quint32 QGraphicsItemPrivate::padding'.
    """
    #  reads the data member quint32 QGraphicsItemPrivate::padding
    return self.uglySide.call('ritual_get_20QGraphicsItemPrivate7padding')

  @globalStackingOrder.GET
  def _getGlobalStackingOrder(self) -> int:
    """
    Reads Qt's data member 'int QGraphicsItemPrivate::globalStackingOrder'.
    """
    #  reads the data member int QGraphicsItemPrivate::globalStackingOrder
    return self.uglySide.call(
        'ritual_get_20QGraphicsItemPrivate19globalStackingOrder',
    )

  @q_ptr.GET
  def _getQ_ptr(self) -> Optional[QGraphicsItem]:
    """
    Reads Qt's data member 'QGraphicsItem * QGraphicsItemPrivate::q_ptr'.
    """
    #  reads the data member QGraphicsItem * QGraphicsItemPrivate::q_ptr
    address = self.uglySide.call('ritual_get_20QGraphicsItemPrivate5q_ptr')
    return QGraphicsItem._cuteAt(address)

  @overload()
  @overload(QWidget)
  @overload(NoneType)
  def genericMapFromSceneTransform(
      self,
      viewport: Optional[QWidget] = None,
  ) -> QTransform:
    """
    Calls Qt's 'QTransform
    QGraphicsItemPrivate::genericMapFromSceneTransform(const QWidget
    *viewport) const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qgraphicsitemprivate.html

    Parameters
    ----------

    viewport : Optional[QWidget]
      Passed on as the address of its C++ object. None is passed on as no
      object. May be left out, as in Qt: it is then None.

    Returns
    -------

    QTransform
      A new cute QTransform around the copy Qt gave back. Python owns it.
    """
    #  QTransform QGraphicsItemPrivate::genericMapFromSceneTransform(const
    #      QWidget *viewport) const
    address = self.uglySide.call(
        'ritual_ZNK20QGraphicsItemPrivate28genericMapFromSceneTransformEPK7'
        'QWidget',
        self._addressOf(viewport),
    )
    from ..QtGui import QTransform
    return QTransform._cuteOwning(address)

  @overload(QPointF, QWidget)
  @overload(QPointF, NoneType)
  def genericMapFromScene(
      self,
      pos: QPointF,
      viewport: Optional[QWidget],
  ) -> QPointF:
    """
    Calls Qt's 'QPointF QGraphicsItemPrivate::genericMapFromScene(const
    QPointF &pos, const QWidget *viewport) const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qgraphicsitemprivate.html#genericMapFromScene

    Parameters
    ----------

    pos : QPointF
      Passed on as a value: Qt reads the C++ QPointF, which stays Python's
      own.

    viewport : Optional[QWidget]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    Returns
    -------

    QPointF
      A new cute QPointF around the copy Qt gave back. Python owns it.
    """
    #  QPointF QGraphicsItemPrivate::genericMapFromScene(const QPointF &pos,
    #      const QWidget *viewport) const
    address = self.uglySide.call(
        'ritual_ZNK20QGraphicsItemPrivate19genericMapFromSceneERK7QPointFPK'
        '7QWidget',
        self._valueOf(pos, 'QPointF'), self._addressOf(viewport),
    )
    from ..QtCore import QPointF
    return QPointF._cuteOwning(address)

  def itemIsUntransformable(self) -> bool:
    """
    Calls Qt's 'bool QGraphicsItemPrivate::itemIsUntransformable() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qgraphicsitemprivate.html#itemIsUntransformable
    """
    #  bool QGraphicsItemPrivate::itemIsUntransformable() const
    return self.uglySide.call(
        'ritual_ZNK20QGraphicsItemPrivate21itemIsUntransformableEv',
    )

  @overload()
  @overload(bool)
  @overload(bool, bool)
  @overload(bool, bool, bool)
  def discardUpdateRequest(
      self,
      ignoreVisibleBit: bool = False,
      ignoreDirtyBit: bool = False,
      ignoreOpacity: bool = False,
  ) -> bool:
    """
    Calls Qt's 'bool QGraphicsItemPrivate::discardUpdateRequest(bool
    ignoreVisibleBit, bool ignoreDirtyBit, bool ignoreOpacity) const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qgraphicsitemprivate.html#discardUpdateRequest

    Parameters
    ----------

    ignoreVisibleBit : bool
      Passed on as it is. May be left out, as in Qt: it is then False.

    ignoreDirtyBit : bool
      Passed on as it is. May be left out, as in Qt: it is then False.

    ignoreOpacity : bool
      Passed on as it is. May be left out, as in Qt: it is then False.
    """
    #  bool QGraphicsItemPrivate::discardUpdateRequest(bool ignoreVisibleBit,
    #      bool ignoreDirtyBit, bool ignoreOpacity) const
    return self.uglySide.call(
        'ritual_ZNK20QGraphicsItemPrivate20discardUpdateRequestEbbb',
        ignoreVisibleBit, ignoreDirtyBit, ignoreOpacity,
    )

  def depth(self) -> int:
    """
    Calls Qt's 'int QGraphicsItemPrivate::depth() const'.

    Qt's own words: https://doc.qt.io/qt-6/qgraphicsitemprivate.html#depth
    """
    #  int QGraphicsItemPrivate::depth() const
    return self.uglySide.call('ritual_ZNK20QGraphicsItemPrivate5depthEv')

  @overload()
  @overload(QGraphicsItem)
  @overload(NoneType)
  def effectiveBoundingRect(
      self,
      topMostEffectItem: Optional[QGraphicsItem] = None,
  ) -> QRectF:
    """
    Calls Qt's 'QRectF
    QGraphicsItemPrivate::effectiveBoundingRect(QGraphicsItem
    *topMostEffectItem) const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qgraphicsitemprivate.html#effectiveBoundingRect

    Parameters
    ----------

    topMostEffectItem : Optional[QGraphicsItem]
      Passed on as the address of its C++ object. None is passed on as no
      object. May be left out, as in Qt: it is then None.

    Returns
    -------

    QRectF
      A new cute QRectF around the copy Qt gave back. Python owns it.
    """
    #  QRectF QGraphicsItemPrivate::effectiveBoundingRect(QGraphicsItem
    #      *topMostEffectItem) const
    address = self.uglySide.call(
        'ritual_ZNK20QGraphicsItemPrivate21effectiveBoundingRectEP13QGraphi'
        'csItem',
        self._addressOf(topMostEffectItem, 'QGraphicsItem'),
    )
    from ..QtCore import QRectF
    return QRectF._cuteOwning(address)

  @overload(QRectF)
  def effectiveBoundingRect(self, rect: QRectF) -> QRectF:
    """
    Calls Qt's 'QRectF QGraphicsItemPrivate::effectiveBoundingRect(const
    QRectF &rect) const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qgraphicsitemprivate.html#effectiveBoundingRect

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
    #  QRectF QGraphicsItemPrivate::effectiveBoundingRect(const QRectF &rect)
    #      const
    address = self.uglySide.call(
        'ritual_ZNK20QGraphicsItemPrivate21effectiveBoundingRectERK6QRectF',
        self._valueOf(rect),
    )
    from ..QtCore import QRectF
    return QRectF._cuteOwning(address)

  def sceneEffectiveBoundingRect(self) -> QRectF:
    """
    Calls Qt's 'QRectF QGraphicsItemPrivate::sceneEffectiveBoundingRect()
    const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qgraphicsitemprivate.html

    Returns
    -------

    QRectF
      A new cute QRectF around the copy Qt gave back. Python owns it.
    """
    #  QRectF QGraphicsItemPrivate::sceneEffectiveBoundingRect() const
    address = self.uglySide.call(
        'ritual_ZNK20QGraphicsItemPrivate26sceneEffectiveBoundingRectEv',
    )
    from ..QtCore import QRectF
    return QRectF._cuteOwning(address)

  def isProxyWidget(self) -> bool:
    """
    Calls Qt's 'bool QGraphicsItemPrivate::isProxyWidget() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qgraphicsitemprivate.html#isProxyWidget
    """
    #  bool QGraphicsItemPrivate::isProxyWidget() const
    ritual = 'ritual_ZNK20QGraphicsItemPrivate13isProxyWidgetEv'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZNK20QGraphicsItemPrivate13isProxyWidgetEv'
    return self.uglySide.call(ritual)

  @overload(Extra)
  def extra(self, type: Extra) -> QVariant:
    """
    Calls Qt's 'QVariant QGraphicsItemPrivate::extra(Extra type) const'.

    Qt's own words: https://doc.qt.io/qt-6/qgraphicsitemprivate.html#extra

    Parameters
    ----------

    type : Extra
      Passed on as its number.

    Returns
    -------

    QVariant
      A new cute QVariant around the copy Qt gave back. Python owns it.
    """
    #  QVariant QGraphicsItemPrivate::extra(Extra type) const
    address = self.uglySide.call(
        'ritual_ZNK20QGraphicsItemPrivate5extraENS_5ExtraE', type.value,
    )
    from ..QtCore import QVariant
    return QVariant._cuteOwning(address)

  def maybeExtraItemCache(self) -> Optional[QGraphicsItemCache]:
    """
    Calls Qt's 'QGraphicsItemCache
    *QGraphicsItemPrivate::maybeExtraItemCache() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qgraphicsitemprivate.html#maybeExtraItemCache

    Returns
    -------

    Optional[QGraphicsItemCache]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QGraphicsItemCache *QGraphicsItemPrivate::maybeExtraItemCache() const
    address = self.uglySide.call(
        'ritual_ZNK20QGraphicsItemPrivate19maybeExtraItemCacheEv',
    )
    from . import QGraphicsItemCache
    return QGraphicsItemCache._cuteAt(address)

  def extraItemCache(self) -> Optional[QGraphicsItemCache]:
    """
    Calls Qt's 'QGraphicsItemCache *QGraphicsItemPrivate::extraItemCache()
    const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qgraphicsitemprivate.html#extraItemCache

    Returns
    -------

    Optional[QGraphicsItemCache]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QGraphicsItemCache *QGraphicsItemPrivate::extraItemCache() const
    address = self.uglySide.call(
        'ritual_ZNK20QGraphicsItemPrivate14extraItemCacheEv',
    )
    from . import QGraphicsItemCache
    return QGraphicsItemCache._cuteAt(address)

  def calcEffectiveOpacity(self) -> float:
    """
    Calls Qt's 'qreal QGraphicsItemPrivate::calcEffectiveOpacity() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qgraphicsitemprivate.html#calcEffectiveOpacity
    """
    #  qreal QGraphicsItemPrivate::calcEffectiveOpacity() const
    return self.uglySide.call(
        'ritual_ZNK20QGraphicsItemPrivate20calcEffectiveOpacityEv',
    )

  @overload()
  def isOpacityNull(self) -> bool:
    """
    Calls Qt's 'bool QGraphicsItemPrivate::isOpacityNull() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qgraphicsitemprivate.html#isOpacityNull
    """
    #  bool QGraphicsItemPrivate::isOpacityNull() const
    return self.uglySide.call(
        'ritual_ZNK20QGraphicsItemPrivate13isOpacityNullEv',
    )

  @staticmethod
  @overload(float)
  def isOpacityNull(opacity: float) -> bool:
    """
    Calls Qt's 'bool QGraphicsItemPrivate::isOpacityNull(qreal opacity)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qgraphicsitemprivate.html#isOpacityNull

    Parameters
    ----------

    opacity : float
      Passed on as it is.
    """
    #  bool QGraphicsItemPrivate::isOpacityNull(qreal opacity)
    return Rituals.callFrom(
        'QtWidgets', 'ritual_ZN20QGraphicsItemPrivate13isOpacityNullEd',
        opacity,
    )

  @overload(float)
  def isOpacityNull(self, *args: object, **kwargs: object) -> bool:
    """
    Qt lets a static function be called through an object as well as through
    the class. This is the same call as
    'QGraphicsItemPrivate.isOpacityNull(...)', which calls Qt's 'static bool
    QGraphicsItemPrivate::isOpacityNull(qreal opacity)'.
    """
    return QGraphicsItemPrivate.isOpacityNull(*args, **kwargs)

  def isFullyTransparent(self) -> bool:
    """
    Calls Qt's 'bool QGraphicsItemPrivate::isFullyTransparent() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qgraphicsitemprivate.html#isFullyTransparent
    """
    #  bool QGraphicsItemPrivate::isFullyTransparent() const
    return self.uglySide.call(
        'ritual_ZNK20QGraphicsItemPrivate18isFullyTransparentEv',
    )

  def effectiveOpacity(self) -> float:
    """
    Calls Qt's 'qreal QGraphicsItemPrivate::effectiveOpacity() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qgraphicsitemprivate.html#effectiveOpacity
    """
    #  qreal QGraphicsItemPrivate::effectiveOpacity() const
    return self.uglySide.call(
        'ritual_ZNK20QGraphicsItemPrivate16effectiveOpacityEv',
    )

  @overload(float)
  def combineOpacityFromParent(self, parentOpacity: float) -> float:
    """
    Calls Qt's 'qreal QGraphicsItemPrivate::combineOpacityFromParent(qreal
    parentOpacity) const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qgraphicsitemprivate.html#combineOpacityFromParent

    Parameters
    ----------

    parentOpacity : float
      Passed on as it is.
    """
    #  qreal QGraphicsItemPrivate::combineOpacityFromParent(qreal
    #      parentOpacity) const
    return self.uglySide.call(
        'ritual_ZNK20QGraphicsItemPrivate24combineOpacityFromParentEd',
        parentOpacity,
    )

  def childrenCombineOpacity(self) -> bool:
    """
    Calls Qt's 'bool QGraphicsItemPrivate::childrenCombineOpacity() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qgraphicsitemprivate.html#childrenCombineOpacity
    """
    #  bool QGraphicsItemPrivate::childrenCombineOpacity() const
    return self.uglySide.call(
        'ritual_ZNK20QGraphicsItemPrivate22childrenCombineOpacityEv',
    )

  def childrenClippedToShape(self) -> bool:
    """
    Calls Qt's 'bool QGraphicsItemPrivate::childrenClippedToShape() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qgraphicsitemprivate.html#childrenClippedToShape
    """
    #  bool QGraphicsItemPrivate::childrenClippedToShape() const
    return self.uglySide.call(
        'ritual_ZNK20QGraphicsItemPrivate22childrenClippedToShapeEv',
    )

  def isInvisible(self) -> bool:
    """
    Calls Qt's 'bool QGraphicsItemPrivate::isInvisible() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qgraphicsitemprivate.html#isInvisible
    """
    #  bool QGraphicsItemPrivate::isInvisible() const
    return self.uglySide.call(
        'ritual_ZNK20QGraphicsItemPrivate11isInvisibleEv',
    )

  def transformToParent(self) -> QTransform:
    """
    Calls Qt's 'QTransform QGraphicsItemPrivate::transformToParent() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qgraphicsitemprivate.html#transformToParent

    Returns
    -------

    QTransform
      A new cute QTransform around the copy Qt gave back. Python owns it.
    """
    #  QTransform QGraphicsItemPrivate::transformToParent() const
    address = self.uglySide.call(
        'ritual_ZNK20QGraphicsItemPrivate17transformToParentEv',
    )
    from ..QtGui import QTransform
    return QTransform._cuteOwning(address)

  def width(self) -> float:
    """
    Calls Qt's 'qreal QGraphicsItemPrivate::width() const'.

    Qt's own words: https://doc.qt.io/qt-6/qgraphicsitemprivate.html#width
    """
    #  qreal QGraphicsItemPrivate::width() const
    ritual = 'ritual_ZNK20QGraphicsItemPrivate5widthEv'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZNK20QGraphicsItemPrivate5widthEv'
    return self.uglySide.call(ritual)

  def height(self) -> float:
    """
    Calls Qt's 'qreal QGraphicsItemPrivate::height() const'.

    Qt's own words: https://doc.qt.io/qt-6/qgraphicsitemprivate.html#height
    """
    #  qreal QGraphicsItemPrivate::height() const
    ritual = 'ritual_ZNK20QGraphicsItemPrivate6heightEv'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZNK20QGraphicsItemPrivate6heightEv'
    return self.uglySide.call(ritual)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @extras.SET
  def _setExtras(self, value: QList[ExtraStruct]) -> None:
    """
    Writes Qt's data member 'QList<QGraphicsItemPrivate::ExtraStruct>
    QGraphicsItemPrivate::extras'. Anything but what the member holds is
    refused with 'TypeException'.
    """
    if isinstance(value, (list, tuple)):
      value = QList[QGraphicsItemPrivate.ExtraStruct](value)
    if not isinstance(value, QList[QGraphicsItemPrivate.ExtraStruct]):
      raise TypeException(
          'extras', value, QList[QGraphicsItemPrivate.ExtraStruct])
    #  writes the data member QList<ExtraStruct> QGraphicsItemPrivate::extras
    self.uglySide.call(
        'ritual_set_20QGraphicsItemPrivate6extras', self._valueOf(value),
    )

  @childrenBoundingRect.SET
  def _setChildrenBoundingRect(self, value: QRectF) -> None:
    """
    Writes Qt's data member 'QRectF
    QGraphicsItemPrivate::childrenBoundingRect'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    from ..QtCore import QRectF
    if not isinstance(value, QRectF):
      raise TypeException('childrenBoundingRect', value, QRectF)
    #  writes the data member QRectF
    #      QGraphicsItemPrivate::childrenBoundingRect
    self.uglySide.call(
        'ritual_set_20QGraphicsItemPrivate20childrenBoundingRect',
        self._valueOf(value),
    )

  @needsRepaint.SET
  def _setNeedsRepaint(self, value: QRectF) -> None:
    """
    Writes Qt's data member 'QRectF QGraphicsItemPrivate::needsRepaint'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    from ..QtCore import QRectF
    if not isinstance(value, QRectF):
      raise TypeException('needsRepaint', value, QRectF)
    #  writes the data member QRectF QGraphicsItemPrivate::needsRepaint
    self.uglySide.call(
        'ritual_set_20QGraphicsItemPrivate12needsRepaint',
        self._valueOf(value),
    )

  @paintedViewBoundingRects.SET
  def _setPaintedViewBoundingRects(
      self,
      value: QHash[QWidget, QRect],
  ) -> None:
    """
    Writes Qt's data member 'QHash<QWidget *, QRect>
    QGraphicsItemPrivate::paintedViewBoundingRects'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    from ..QtCore import QRect
    if isinstance(value, (list, tuple)):
      value = QHash[QWidget, QRect](value)
    if not isinstance(value, QHash[QWidget, QRect]):
      raise TypeException(
          'paintedViewBoundingRects', value, QHash[QWidget, QRect])
    #  writes the data member QHash<QWidget *, QRect>
    #      QGraphicsItemPrivate::paintedViewBoundingRects
    self.uglySide.call(
        'ritual_set_20QGraphicsItemPrivate24paintedViewBoundingRects',
        self._valueOf(value),
    )

  @pos.SET
  def _setPos(self, value: QPointF) -> None:
    """
    Writes Qt's data member 'QPointF QGraphicsItemPrivate::pos'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    from ..QtCore import QPointF
    if not isinstance(value, QPointF):
      raise TypeException('pos', value, QPointF)
    #  writes the data member QPointF QGraphicsItemPrivate::pos
    self.uglySide.call(
        'ritual_set_20QGraphicsItemPrivate3pos',
        self._valueOf(value, 'QPointF'),
    )

  @z.SET
  def _setZ(self, value: float) -> None:
    """
    Writes Qt's data member 'qreal QGraphicsItemPrivate::z'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (int, float)):
      raise TypeException('z', value, int, float)
    #  writes the data member qreal QGraphicsItemPrivate::z
    self.uglySide.call('ritual_set_20QGraphicsItemPrivate1z', value)

  @opacity.SET
  def _setOpacity(self, value: float) -> None:
    """
    Writes Qt's data member 'qreal QGraphicsItemPrivate::opacity'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (int, float)):
      raise TypeException('opacity', value, int, float)
    #  writes the data member qreal QGraphicsItemPrivate::opacity
    self.uglySide.call('ritual_set_20QGraphicsItemPrivate7opacity', value)

  @scene.SET
  def _setScene(self, value: QGraphicsScene) -> None:
    """
    Writes Qt's data member 'QGraphicsScene * QGraphicsItemPrivate::scene'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    from . import QGraphicsScene
    if not isinstance(value, (QGraphicsScene, NoneType)):
      raise TypeException('scene', value, QGraphicsScene, NoneType)
    #  writes the data member QGraphicsScene * QGraphicsItemPrivate::scene
    self.uglySide.call(
        'ritual_set_20QGraphicsItemPrivate5scene', self._addressOf(value),
    )

  @parent.SET
  def _setParent(self, value: QGraphicsItem) -> None:
    """
    Writes Qt's data member 'QGraphicsItem * QGraphicsItemPrivate::parent'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (QGraphicsItem, NoneType)):
      raise TypeException('parent', value, QGraphicsItem, NoneType)
    #  writes the data member QGraphicsItem * QGraphicsItemPrivate::parent
    self.uglySide.call(
        'ritual_set_20QGraphicsItemPrivate6parent',
        self._addressOf(value, 'QGraphicsItem'),
    )

  @children.SET
  def _setChildren(self, value: QList[QGraphicsItem]) -> None:
    """
    Writes Qt's data member 'QList<QGraphicsItem *>
    QGraphicsItemPrivate::children'. Anything but what the member holds is
    refused with 'TypeException'.
    """
    if isinstance(value, (list, tuple)):
      value = QList[QGraphicsItem](value)
    if not isinstance(value, QList[QGraphicsItem]):
      raise TypeException('children', value, QList[QGraphicsItem])
    #  writes the data member QList<QGraphicsItem *>
    #      QGraphicsItemPrivate::children
    self.uglySide.call(
        'ritual_set_20QGraphicsItemPrivate8children', self._valueOf(value),
    )

  @transformData.SET
  def _setTransformData(self, value: TransformData) -> None:
    """
    Writes Qt's data member 'QGraphicsItemPrivate::TransformData *
    QGraphicsItemPrivate::transformData'. Anything but what the member holds
    is refused with 'TypeException'.
    """
    if not isinstance(value, (QGraphicsItemPrivate.TransformData, NoneType)):
      raise TypeException(
          'transformData', value, QGraphicsItemPrivate.TransformData, NoneType)
    #  writes the data member TransformData *
    #      QGraphicsItemPrivate::transformData
    self.uglySide.call(
        'ritual_set_20QGraphicsItemPrivate13transformData',
        self._addressOf(value),
    )

  @graphicsEffect.SET
  def _setGraphicsEffect(self, value: QGraphicsEffect) -> None:
    """
    Writes Qt's data member 'QGraphicsEffect *
    QGraphicsItemPrivate::graphicsEffect'. Anything but what the member holds
    is refused with 'TypeException'.
    """
    from . import QGraphicsEffect
    if not isinstance(value, (QGraphicsEffect, NoneType)):
      raise TypeException('graphicsEffect', value, QGraphicsEffect, NoneType)
    #  writes the data member QGraphicsEffect *
    #      QGraphicsItemPrivate::graphicsEffect
    self.uglySide.call(
        'ritual_set_20QGraphicsItemPrivate14graphicsEffect',
        self._addressOf(value),
    )

  @sceneTransform.SET
  def _setSceneTransform(self, value: QTransform) -> None:
    """
    Writes Qt's data member 'QTransform
    QGraphicsItemPrivate::sceneTransform'. Anything but what the member holds
    is refused with 'TypeException'.
    """
    from ..QtGui import QTransform
    if not isinstance(value, QTransform):
      raise TypeException('sceneTransform', value, QTransform)
    #  writes the data member QTransform QGraphicsItemPrivate::sceneTransform
    self.uglySide.call(
        'ritual_set_20QGraphicsItemPrivate14sceneTransform',
        self._valueOf(value),
    )

  @index.SET
  def _setIndex(self, value: int) -> None:
    """
    Writes Qt's data member 'int QGraphicsItemPrivate::index'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('index', value, int)
    #  writes the data member int QGraphicsItemPrivate::index
    self.uglySide.call('ritual_set_20QGraphicsItemPrivate5index', value)

  @siblingIndex.SET
  def _setSiblingIndex(self, value: int) -> None:
    """
    Writes Qt's data member 'int QGraphicsItemPrivate::siblingIndex'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('siblingIndex', value, int)
    #  writes the data member int QGraphicsItemPrivate::siblingIndex
    self.uglySide.call(
        'ritual_set_20QGraphicsItemPrivate12siblingIndex', value,
    )

  @itemDepth.SET
  def _setItemDepth(self, value: int) -> None:
    """
    Writes Qt's data member 'int QGraphicsItemPrivate::itemDepth'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('itemDepth', value, int)
    #  writes the data member int QGraphicsItemPrivate::itemDepth
    self.uglySide.call('ritual_set_20QGraphicsItemPrivate9itemDepth', value)

  @focusProxy.SET
  def _setFocusProxy(self, value: QGraphicsItem) -> None:
    """
    Writes Qt's data member 'QGraphicsItem *
    QGraphicsItemPrivate::focusProxy'. Anything but what the member holds is
    refused with 'TypeException'.
    """
    if not isinstance(value, (QGraphicsItem, NoneType)):
      raise TypeException('focusProxy', value, QGraphicsItem, NoneType)
    #  writes the data member QGraphicsItem *
    #      QGraphicsItemPrivate::focusProxy
    self.uglySide.call(
        'ritual_set_20QGraphicsItemPrivate10focusProxy',
        self._addressOf(value, 'QGraphicsItem'),
    )

  @subFocusItem.SET
  def _setSubFocusItem(self, value: QGraphicsItem) -> None:
    """
    Writes Qt's data member 'QGraphicsItem *
    QGraphicsItemPrivate::subFocusItem'. Anything but what the member holds
    is refused with 'TypeException'.
    """
    if not isinstance(value, (QGraphicsItem, NoneType)):
      raise TypeException('subFocusItem', value, QGraphicsItem, NoneType)
    #  writes the data member QGraphicsItem *
    #      QGraphicsItemPrivate::subFocusItem
    self.uglySide.call(
        'ritual_set_20QGraphicsItemPrivate12subFocusItem',
        self._addressOf(value, 'QGraphicsItem'),
    )

  @focusScopeItem.SET
  def _setFocusScopeItem(self, value: QGraphicsItem) -> None:
    """
    Writes Qt's data member 'QGraphicsItem *
    QGraphicsItemPrivate::focusScopeItem'. Anything but what the member holds
    is refused with 'TypeException'.
    """
    if not isinstance(value, (QGraphicsItem, NoneType)):
      raise TypeException('focusScopeItem', value, QGraphicsItem, NoneType)
    #  writes the data member QGraphicsItem *
    #      QGraphicsItemPrivate::focusScopeItem
    self.uglySide.call(
        'ritual_set_20QGraphicsItemPrivate14focusScopeItem',
        self._addressOf(value, 'QGraphicsItem'),
    )

  @imHints.SET
  def _setImHints(self, value: Qt.InputMethodHints) -> None:
    """
    Writes Qt's data member 'Qt::InputMethodHints
    QGraphicsItemPrivate::imHints'. Anything but what the member holds is
    refused with 'TypeException'.
    """
    if not isinstance(value, Qt.InputMethodHints):
      raise TypeException('imHints', value, Qt.InputMethodHints)
    #  writes the data member Qt::InputMethodHints
    #      QGraphicsItemPrivate::imHints
    self.uglySide.call(
        'ritual_set_20QGraphicsItemPrivate7imHints', value.value,
    )

  @panelModality.SET
  def _setPanelModality(self, value: QGraphicsItem.PanelModality) -> None:
    """
    Writes Qt's data member 'QGraphicsItem::PanelModality
    QGraphicsItemPrivate::panelModality'. Anything but what the member holds
    is refused with 'TypeException'.
    """
    if not isinstance(value, QGraphicsItem.PanelModality):
      raise TypeException(
          'panelModality', value, QGraphicsItem.PanelModality)
    #  writes the data member QGraphicsItem::PanelModality
    #      QGraphicsItemPrivate::panelModality
    self.uglySide.call(
        'ritual_set_20QGraphicsItemPrivate13panelModality', value.value,
    )

  @acceptedMouseButtons.SET
  def _setAcceptedMouseButtons(self, value: int) -> None:
    """
    Writes Qt's data member 'quint32
    QGraphicsItemPrivate::acceptedMouseButtons'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('acceptedMouseButtons', value, int)
    #  writes the data member quint32
    #      QGraphicsItemPrivate::acceptedMouseButtons
    self.uglySide.call(
        'ritual_set_20QGraphicsItemPrivate20acceptedMouseButtons', value,
    )

  @visible.SET
  def _setVisible(self, value: int) -> None:
    """
    Writes Qt's data member 'quint32 QGraphicsItemPrivate::visible'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('visible', value, int)
    #  writes the data member quint32 QGraphicsItemPrivate::visible
    self.uglySide.call('ritual_set_20QGraphicsItemPrivate7visible', value)

  @explicitlyHidden.SET
  def _setExplicitlyHidden(self, value: int) -> None:
    """
    Writes Qt's data member 'quint32 QGraphicsItemPrivate::explicitlyHidden'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('explicitlyHidden', value, int)
    #  writes the data member quint32 QGraphicsItemPrivate::explicitlyHidden
    self.uglySide.call(
        'ritual_set_20QGraphicsItemPrivate16explicitlyHidden', value,
    )

  @enabled.SET
  def _setEnabled(self, value: int) -> None:
    """
    Writes Qt's data member 'quint32 QGraphicsItemPrivate::enabled'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('enabled', value, int)
    #  writes the data member quint32 QGraphicsItemPrivate::enabled
    self.uglySide.call('ritual_set_20QGraphicsItemPrivate7enabled', value)

  @explicitlyDisabled.SET
  def _setExplicitlyDisabled(self, value: int) -> None:
    """
    Writes Qt's data member 'quint32
    QGraphicsItemPrivate::explicitlyDisabled'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('explicitlyDisabled', value, int)
    #  writes the data member quint32
    #      QGraphicsItemPrivate::explicitlyDisabled
    self.uglySide.call(
        'ritual_set_20QGraphicsItemPrivate18explicitlyDisabled', value,
    )

  @selected.SET
  def _setSelected(self, value: int) -> None:
    """
    Writes Qt's data member 'quint32 QGraphicsItemPrivate::selected'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('selected', value, int)
    #  writes the data member quint32 QGraphicsItemPrivate::selected
    self.uglySide.call('ritual_set_20QGraphicsItemPrivate8selected', value)

  @acceptsHover.SET
  def _setAcceptsHover(self, value: int) -> None:
    """
    Writes Qt's data member 'quint32 QGraphicsItemPrivate::acceptsHover'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('acceptsHover', value, int)
    #  writes the data member quint32 QGraphicsItemPrivate::acceptsHover
    self.uglySide.call(
        'ritual_set_20QGraphicsItemPrivate12acceptsHover', value,
    )

  @acceptDrops.SET
  def _setAcceptDrops(self, value: int) -> None:
    """
    Writes Qt's data member 'quint32 QGraphicsItemPrivate::acceptDrops'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('acceptDrops', value, int)
    #  writes the data member quint32 QGraphicsItemPrivate::acceptDrops
    self.uglySide.call(
        'ritual_set_20QGraphicsItemPrivate11acceptDrops', value,
    )

  @isMemberOfGroup.SET
  def _setIsMemberOfGroup(self, value: int) -> None:
    """
    Writes Qt's data member 'quint32 QGraphicsItemPrivate::isMemberOfGroup'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('isMemberOfGroup', value, int)
    #  writes the data member quint32 QGraphicsItemPrivate::isMemberOfGroup
    self.uglySide.call(
        'ritual_set_20QGraphicsItemPrivate15isMemberOfGroup', value,
    )

  @handlesChildEvents.SET
  def _setHandlesChildEvents(self, value: int) -> None:
    """
    Writes Qt's data member 'quint32
    QGraphicsItemPrivate::handlesChildEvents'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('handlesChildEvents', value, int)
    #  writes the data member quint32
    #      QGraphicsItemPrivate::handlesChildEvents
    self.uglySide.call(
        'ritual_set_20QGraphicsItemPrivate18handlesChildEvents', value,
    )

  @itemDiscovered.SET
  def _setItemDiscovered(self, value: int) -> None:
    """
    Writes Qt's data member 'quint32 QGraphicsItemPrivate::itemDiscovered'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('itemDiscovered', value, int)
    #  writes the data member quint32 QGraphicsItemPrivate::itemDiscovered
    self.uglySide.call(
        'ritual_set_20QGraphicsItemPrivate14itemDiscovered', value,
    )

  @hasCursor.SET
  def _setHasCursor(self, value: int) -> None:
    """
    Writes Qt's data member 'quint32 QGraphicsItemPrivate::hasCursor'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('hasCursor', value, int)
    #  writes the data member quint32 QGraphicsItemPrivate::hasCursor
    self.uglySide.call('ritual_set_20QGraphicsItemPrivate9hasCursor', value)

  @ancestorFlags.SET
  def _setAncestorFlags(self, value: int) -> None:
    """
    Writes Qt's data member 'quint32 QGraphicsItemPrivate::ancestorFlags'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('ancestorFlags', value, int)
    #  writes the data member quint32 QGraphicsItemPrivate::ancestorFlags
    self.uglySide.call(
        'ritual_set_20QGraphicsItemPrivate13ancestorFlags', value,
    )

  @cacheMode.SET
  def _setCacheMode(self, value: int) -> None:
    """
    Writes Qt's data member 'quint32 QGraphicsItemPrivate::cacheMode'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('cacheMode', value, int)
    #  writes the data member quint32 QGraphicsItemPrivate::cacheMode
    self.uglySide.call('ritual_set_20QGraphicsItemPrivate9cacheMode', value)

  @hasBoundingRegionGranularity.SET
  def _setHasBoundingRegionGranularity(self, value: int) -> None:
    """
    Writes Qt's data member 'quint32
    QGraphicsItemPrivate::hasBoundingRegionGranularity'. Anything but what
    the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('hasBoundingRegionGranularity', value, int)
    #  writes the data member quint32
    #      QGraphicsItemPrivate::hasBoundingRegionGranularity
    self.uglySide.call(
        'ritual_set_20QGraphicsItemPrivate28hasBoundingRegionGranularity',
        value,
    )

  @isWidget.SET
  def _setIsWidget(self, value: int) -> None:
    """
    Writes Qt's data member 'quint32 QGraphicsItemPrivate::isWidget'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('isWidget', value, int)
    #  writes the data member quint32 QGraphicsItemPrivate::isWidget
    self.uglySide.call('ritual_set_20QGraphicsItemPrivate8isWidget', value)

  @dirty.SET
  def _setDirty(self, value: int) -> None:
    """
    Writes Qt's data member 'quint32 QGraphicsItemPrivate::dirty'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('dirty', value, int)
    #  writes the data member quint32 QGraphicsItemPrivate::dirty
    self.uglySide.call('ritual_set_20QGraphicsItemPrivate5dirty', value)

  @dirtyChildren.SET
  def _setDirtyChildren(self, value: int) -> None:
    """
    Writes Qt's data member 'quint32 QGraphicsItemPrivate::dirtyChildren'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('dirtyChildren', value, int)
    #  writes the data member quint32 QGraphicsItemPrivate::dirtyChildren
    self.uglySide.call(
        'ritual_set_20QGraphicsItemPrivate13dirtyChildren', value,
    )

  @localCollisionHack.SET
  def _setLocalCollisionHack(self, value: int) -> None:
    """
    Writes Qt's data member 'quint32
    QGraphicsItemPrivate::localCollisionHack'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('localCollisionHack', value, int)
    #  writes the data member quint32
    #      QGraphicsItemPrivate::localCollisionHack
    self.uglySide.call(
        'ritual_set_20QGraphicsItemPrivate18localCollisionHack', value,
    )

  @inSetPosHelper.SET
  def _setInSetPosHelper(self, value: int) -> None:
    """
    Writes Qt's data member 'quint32 QGraphicsItemPrivate::inSetPosHelper'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('inSetPosHelper', value, int)
    #  writes the data member quint32 QGraphicsItemPrivate::inSetPosHelper
    self.uglySide.call(
        'ritual_set_20QGraphicsItemPrivate14inSetPosHelper', value,
    )

  @needSortChildren.SET
  def _setNeedSortChildren(self, value: int) -> None:
    """
    Writes Qt's data member 'quint32 QGraphicsItemPrivate::needSortChildren'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('needSortChildren', value, int)
    #  writes the data member quint32 QGraphicsItemPrivate::needSortChildren
    self.uglySide.call(
        'ritual_set_20QGraphicsItemPrivate16needSortChildren', value,
    )

  @allChildrenDirty.SET
  def _setAllChildrenDirty(self, value: int) -> None:
    """
    Writes Qt's data member 'quint32 QGraphicsItemPrivate::allChildrenDirty'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('allChildrenDirty', value, int)
    #  writes the data member quint32 QGraphicsItemPrivate::allChildrenDirty
    self.uglySide.call(
        'ritual_set_20QGraphicsItemPrivate16allChildrenDirty', value,
    )

  @fullUpdatePending.SET
  def _setFullUpdatePending(self, value: int) -> None:
    """
    Writes Qt's data member 'quint32
    QGraphicsItemPrivate::fullUpdatePending'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('fullUpdatePending', value, int)
    #  writes the data member quint32 QGraphicsItemPrivate::fullUpdatePending
    self.uglySide.call(
        'ritual_set_20QGraphicsItemPrivate17fullUpdatePending', value,
    )

  @flags.SET
  def _setFlags(self, value: int) -> None:
    """
    Writes Qt's data member 'quint32 QGraphicsItemPrivate::flags'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('flags', value, int)
    #  writes the data member quint32 QGraphicsItemPrivate::flags
    self.uglySide.call('ritual_set_20QGraphicsItemPrivate5flags', value)

  @paintedViewBoundingRectsNeedRepaint.SET
  def _setPaintedViewBoundingRectsNeedRepaint(self, value: int) -> None:
    """
    Writes Qt's data member 'quint32
    QGraphicsItemPrivate::paintedViewBoundingRectsNeedRepaint'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('paintedViewBoundingRectsNeedRepaint', value, int)
    #  writes the data member quint32
    #      QGraphicsItemPrivate::paintedViewBoundingRectsNeedRepaint
    self.uglySide.call(
        'ritual_set_20QGraphicsItemPrivate35paintedViewBoundingRectsNeedRep'
        'aint',
        value,
    )

  @dirtySceneTransform.SET
  def _setDirtySceneTransform(self, value: int) -> None:
    """
    Writes Qt's data member 'quint32
    QGraphicsItemPrivate::dirtySceneTransform'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('dirtySceneTransform', value, int)
    #  writes the data member quint32
    #      QGraphicsItemPrivate::dirtySceneTransform
    self.uglySide.call(
        'ritual_set_20QGraphicsItemPrivate19dirtySceneTransform', value,
    )

  @geometryChanged.SET
  def _setGeometryChanged(self, value: int) -> None:
    """
    Writes Qt's data member 'quint32 QGraphicsItemPrivate::geometryChanged'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('geometryChanged', value, int)
    #  writes the data member quint32 QGraphicsItemPrivate::geometryChanged
    self.uglySide.call(
        'ritual_set_20QGraphicsItemPrivate15geometryChanged', value,
    )

  @inDestructor.SET
  def _setInDestructor(self, value: int) -> None:
    """
    Writes Qt's data member 'quint32 QGraphicsItemPrivate::inDestructor'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('inDestructor', value, int)
    #  writes the data member quint32 QGraphicsItemPrivate::inDestructor
    self.uglySide.call(
        'ritual_set_20QGraphicsItemPrivate12inDestructor', value,
    )

  @isObject.SET
  def _setIsObject(self, value: int) -> None:
    """
    Writes Qt's data member 'quint32 QGraphicsItemPrivate::isObject'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('isObject', value, int)
    #  writes the data member quint32 QGraphicsItemPrivate::isObject
    self.uglySide.call('ritual_set_20QGraphicsItemPrivate8isObject', value)

  @ignoreVisible.SET
  def _setIgnoreVisible(self, value: int) -> None:
    """
    Writes Qt's data member 'quint32 QGraphicsItemPrivate::ignoreVisible'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('ignoreVisible', value, int)
    #  writes the data member quint32 QGraphicsItemPrivate::ignoreVisible
    self.uglySide.call(
        'ritual_set_20QGraphicsItemPrivate13ignoreVisible', value,
    )

  @ignoreOpacity.SET
  def _setIgnoreOpacity(self, value: int) -> None:
    """
    Writes Qt's data member 'quint32 QGraphicsItemPrivate::ignoreOpacity'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('ignoreOpacity', value, int)
    #  writes the data member quint32 QGraphicsItemPrivate::ignoreOpacity
    self.uglySide.call(
        'ritual_set_20QGraphicsItemPrivate13ignoreOpacity', value,
    )

  @acceptTouchEvents.SET
  def _setAcceptTouchEvents(self, value: int) -> None:
    """
    Writes Qt's data member 'quint32
    QGraphicsItemPrivate::acceptTouchEvents'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('acceptTouchEvents', value, int)
    #  writes the data member quint32 QGraphicsItemPrivate::acceptTouchEvents
    self.uglySide.call(
        'ritual_set_20QGraphicsItemPrivate17acceptTouchEvents', value,
    )

  @acceptedTouchBeginEvent.SET
  def _setAcceptedTouchBeginEvent(self, value: int) -> None:
    """
    Writes Qt's data member 'quint32
    QGraphicsItemPrivate::acceptedTouchBeginEvent'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('acceptedTouchBeginEvent', value, int)
    #  writes the data member quint32
    #      QGraphicsItemPrivate::acceptedTouchBeginEvent
    self.uglySide.call(
        'ritual_set_20QGraphicsItemPrivate23acceptedTouchBeginEvent', value,
    )

  @filtersDescendantEvents.SET
  def _setFiltersDescendantEvents(self, value: int) -> None:
    """
    Writes Qt's data member 'quint32
    QGraphicsItemPrivate::filtersDescendantEvents'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('filtersDescendantEvents', value, int)
    #  writes the data member quint32
    #      QGraphicsItemPrivate::filtersDescendantEvents
    self.uglySide.call(
        'ritual_set_20QGraphicsItemPrivate23filtersDescendantEvents', value,
    )

  @sceneTransformTranslateOnly.SET
  def _setSceneTransformTranslateOnly(self, value: int) -> None:
    """
    Writes Qt's data member 'quint32
    QGraphicsItemPrivate::sceneTransformTranslateOnly'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('sceneTransformTranslateOnly', value, int)
    #  writes the data member quint32
    #      QGraphicsItemPrivate::sceneTransformTranslateOnly
    self.uglySide.call(
        'ritual_set_20QGraphicsItemPrivate27sceneTransformTranslateOnly',
        value,
    )

  @notifyBoundingRectChanged.SET
  def _setNotifyBoundingRectChanged(self, value: int) -> None:
    """
    Writes Qt's data member 'quint32
    QGraphicsItemPrivate::notifyBoundingRectChanged'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('notifyBoundingRectChanged', value, int)
    #  writes the data member quint32
    #      QGraphicsItemPrivate::notifyBoundingRectChanged
    self.uglySide.call(
        'ritual_set_20QGraphicsItemPrivate25notifyBoundingRectChanged',
        value,
    )

  @notifyInvalidated.SET
  def _setNotifyInvalidated(self, value: int) -> None:
    """
    Writes Qt's data member 'quint32
    QGraphicsItemPrivate::notifyInvalidated'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('notifyInvalidated', value, int)
    #  writes the data member quint32 QGraphicsItemPrivate::notifyInvalidated
    self.uglySide.call(
        'ritual_set_20QGraphicsItemPrivate17notifyInvalidated', value,
    )

  @mouseSetsFocus.SET
  def _setMouseSetsFocus(self, value: int) -> None:
    """
    Writes Qt's data member 'quint32 QGraphicsItemPrivate::mouseSetsFocus'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('mouseSetsFocus', value, int)
    #  writes the data member quint32 QGraphicsItemPrivate::mouseSetsFocus
    self.uglySide.call(
        'ritual_set_20QGraphicsItemPrivate14mouseSetsFocus', value,
    )

  @explicitActivate.SET
  def _setExplicitActivate(self, value: int) -> None:
    """
    Writes Qt's data member 'quint32 QGraphicsItemPrivate::explicitActivate'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('explicitActivate', value, int)
    #  writes the data member quint32 QGraphicsItemPrivate::explicitActivate
    self.uglySide.call(
        'ritual_set_20QGraphicsItemPrivate16explicitActivate', value,
    )

  @wantsActive.SET
  def _setWantsActive(self, value: int) -> None:
    """
    Writes Qt's data member 'quint32 QGraphicsItemPrivate::wantsActive'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('wantsActive', value, int)
    #  writes the data member quint32 QGraphicsItemPrivate::wantsActive
    self.uglySide.call(
        'ritual_set_20QGraphicsItemPrivate11wantsActive', value,
    )

  @holesInSiblingIndex.SET
  def _setHolesInSiblingIndex(self, value: int) -> None:
    """
    Writes Qt's data member 'quint32
    QGraphicsItemPrivate::holesInSiblingIndex'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('holesInSiblingIndex', value, int)
    #  writes the data member quint32
    #      QGraphicsItemPrivate::holesInSiblingIndex
    self.uglySide.call(
        'ritual_set_20QGraphicsItemPrivate19holesInSiblingIndex', value,
    )

  @sequentialOrdering.SET
  def _setSequentialOrdering(self, value: int) -> None:
    """
    Writes Qt's data member 'quint32
    QGraphicsItemPrivate::sequentialOrdering'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('sequentialOrdering', value, int)
    #  writes the data member quint32
    #      QGraphicsItemPrivate::sequentialOrdering
    self.uglySide.call(
        'ritual_set_20QGraphicsItemPrivate18sequentialOrdering', value,
    )

  @updateDueToGraphicsEffect.SET
  def _setUpdateDueToGraphicsEffect(self, value: int) -> None:
    """
    Writes Qt's data member 'quint32
    QGraphicsItemPrivate::updateDueToGraphicsEffect'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('updateDueToGraphicsEffect', value, int)
    #  writes the data member quint32
    #      QGraphicsItemPrivate::updateDueToGraphicsEffect
    self.uglySide.call(
        'ritual_set_20QGraphicsItemPrivate25updateDueToGraphicsEffect',
        value,
    )

  @scenePosDescendants.SET
  def _setScenePosDescendants(self, value: int) -> None:
    """
    Writes Qt's data member 'quint32
    QGraphicsItemPrivate::scenePosDescendants'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('scenePosDescendants', value, int)
    #  writes the data member quint32
    #      QGraphicsItemPrivate::scenePosDescendants
    self.uglySide.call(
        'ritual_set_20QGraphicsItemPrivate19scenePosDescendants', value,
    )

  @pendingPolish.SET
  def _setPendingPolish(self, value: int) -> None:
    """
    Writes Qt's data member 'quint32 QGraphicsItemPrivate::pendingPolish'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('pendingPolish', value, int)
    #  writes the data member quint32 QGraphicsItemPrivate::pendingPolish
    self.uglySide.call(
        'ritual_set_20QGraphicsItemPrivate13pendingPolish', value,
    )

  @mayHaveChildWithGraphicsEffect.SET
  def _setMayHaveChildWithGraphicsEffect(self, value: int) -> None:
    """
    Writes Qt's data member 'quint32
    QGraphicsItemPrivate::mayHaveChildWithGraphicsEffect'. Anything but what
    the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('mayHaveChildWithGraphicsEffect', value, int)
    #  writes the data member quint32
    #      QGraphicsItemPrivate::mayHaveChildWithGraphicsEffect
    self.uglySide.call(
        'ritual_set_20QGraphicsItemPrivate30mayHaveChildWithGraphicsEffect',
        value,
    )

  @sendParentChangeNotification.SET
  def _setSendParentChangeNotification(self, value: int) -> None:
    """
    Writes Qt's data member 'quint32
    QGraphicsItemPrivate::sendParentChangeNotification'. Anything but what
    the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('sendParentChangeNotification', value, int)
    #  writes the data member quint32
    #      QGraphicsItemPrivate::sendParentChangeNotification
    self.uglySide.call(
        'ritual_set_20QGraphicsItemPrivate28sendParentChangeNotification',
        value,
    )

  @dirtyChildrenBoundingRect.SET
  def _setDirtyChildrenBoundingRect(self, value: int) -> None:
    """
    Writes Qt's data member 'quint32
    QGraphicsItemPrivate::dirtyChildrenBoundingRect'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('dirtyChildrenBoundingRect', value, int)
    #  writes the data member quint32
    #      QGraphicsItemPrivate::dirtyChildrenBoundingRect
    self.uglySide.call(
        'ritual_set_20QGraphicsItemPrivate25dirtyChildrenBoundingRect',
        value,
    )

  @padding.SET
  def _setPadding(self, value: int) -> None:
    """
    Writes Qt's data member 'quint32 QGraphicsItemPrivate::padding'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('padding', value, int)
    #  writes the data member quint32 QGraphicsItemPrivate::padding
    self.uglySide.call('ritual_set_20QGraphicsItemPrivate7padding', value)

  @globalStackingOrder.SET
  def _setGlobalStackingOrder(self, value: int) -> None:
    """
    Writes Qt's data member 'int QGraphicsItemPrivate::globalStackingOrder'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('globalStackingOrder', value, int)
    #  writes the data member int QGraphicsItemPrivate::globalStackingOrder
    self.uglySide.call(
        'ritual_set_20QGraphicsItemPrivate19globalStackingOrder', value,
    )

  @q_ptr.SET
  def _setQ_ptr(self, value: QGraphicsItem) -> None:
    """
    Writes Qt's data member 'QGraphicsItem * QGraphicsItemPrivate::q_ptr'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (QGraphicsItem, NoneType)):
      raise TypeException('q_ptr', value, QGraphicsItem, NoneType)
    #  writes the data member QGraphicsItem * QGraphicsItemPrivate::q_ptr
    self.uglySide.call(
        'ritual_set_20QGraphicsItemPrivate5q_ptr',
        self._addressOf(value, 'QGraphicsItem'),
    )

  @overload(bool)
  def setIsMemberOfGroup(self, enabled: bool) -> None:
    """
    Calls Qt's 'void QGraphicsItemPrivate::setIsMemberOfGroup(bool enabled)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qgraphicsitemprivate.html#setIsMemberOfGroup

    Parameters
    ----------

    enabled : bool
      Passed on as it is.
    """
    #  void QGraphicsItemPrivate::setIsMemberOfGroup(bool enabled)
    self.uglySide.call(
        'ritual_ZN20QGraphicsItemPrivate18setIsMemberOfGroupEb', enabled,
    )

  @overload(QPointF)
  def setPosHelper(self, pos: QPointF) -> None:
    """
    Calls Qt's 'void QGraphicsItemPrivate::setPosHelper(const QPointF &pos)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qgraphicsitemprivate.html#setPosHelper

    Parameters
    ----------

    pos : QPointF
      Passed on as a value: Qt reads the C++ QPointF, which stays Python's
      own.
    """
    #  void QGraphicsItemPrivate::setPosHelper(const QPointF &pos)
    ritual = 'ritual_ZN20QGraphicsItemPrivate12setPosHelperERK7QPointF'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZN20QGraphicsItemPrivate12setPosHelperERK7QPointF'
    self.uglySide.call(ritual, self._valueOf(pos, 'QPointF'))

  @overload(QTransform)
  def setTransformHelper(self, transform: QTransform) -> None:
    """
    Calls Qt's 'void QGraphicsItemPrivate::setTransformHelper(const
    QTransform &transform)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qgraphicsitemprivate.html#setTransformHelper

    Parameters
    ----------

    transform : QTransform
      Passed on as a value: Qt reads the C++ QTransform, which stays Python's
      own.
    """
    #  void QGraphicsItemPrivate::setTransformHelper(const QTransform
    #      &transform)
    self.uglySide.call(
        'ritual_ZN20QGraphicsItemPrivate18setTransformHelperERK10QTransform',
        self._valueOf(transform),
    )

  @overload(bool, bool)
  @overload(bool, bool, bool)
  @overload(bool, bool, bool, bool)
  def setVisibleHelper(
      self,
      newVisible: bool,
      explicitly: bool,
      update: bool = True,
      hiddenByPanel: bool = False,
  ) -> None:
    """
    Calls Qt's 'void QGraphicsItemPrivate::setVisibleHelper(bool newVisible,
    bool explicitly, bool update, bool hiddenByPanel)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qgraphicsitemprivate.html#setVisibleHelper

    Parameters
    ----------

    newVisible : bool
      Passed on as it is.

    explicitly : bool
      Passed on as it is.

    update : bool
      Passed on as it is. May be left out, as in Qt: it is then True.

    hiddenByPanel : bool
      Passed on as it is. May be left out, as in Qt: it is then False.
    """
    #  void QGraphicsItemPrivate::setVisibleHelper(bool newVisible, bool
    #      explicitly, bool update, bool hiddenByPanel)
    self.uglySide.call(
        'ritual_ZN20QGraphicsItemPrivate16setVisibleHelperEbbbb',
        newVisible, explicitly, update, hiddenByPanel,
    )

  @overload(bool, bool)
  @overload(bool, bool, bool)
  def setEnabledHelper(
      self,
      newEnabled: bool,
      explicitly: bool,
      update: bool = True,
  ) -> None:
    """
    Calls Qt's 'void QGraphicsItemPrivate::setEnabledHelper(bool newEnabled,
    bool explicitly, bool update)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qgraphicsitemprivate.html#setEnabledHelper

    Parameters
    ----------

    newEnabled : bool
      Passed on as it is.

    explicitly : bool
      Passed on as it is.

    update : bool
      Passed on as it is. May be left out, as in Qt: it is then True.
    """
    #  void QGraphicsItemPrivate::setEnabledHelper(bool newEnabled, bool
    #      explicitly, bool update)
    self.uglySide.call(
        'ritual_ZN20QGraphicsItemPrivate16setEnabledHelperEbbb',
        newEnabled, explicitly, update,
    )

  @overload(QGraphicsItem, QVariant, QVariant)
  @overload(QGraphicsItem, QVariant, NoneType)
  @overload(QGraphicsItem, NoneType, QVariant)
  @overload(QGraphicsItem, NoneType, NoneType)
  @overload(NoneType, QVariant, QVariant)
  @overload(NoneType, QVariant, NoneType)
  @overload(NoneType, NoneType, QVariant)
  @overload(NoneType, NoneType, NoneType)
  def setParentItemHelper(
      self,
      parent: Optional[QGraphicsItem],
      newParentVariant: Optional[QVariant],
      thisPointerVariant: Optional[QVariant],
  ) -> None:
    """
    Calls Qt's 'void QGraphicsItemPrivate::setParentItemHelper(QGraphicsItem
    *parent, const QVariant *newParentVariant, const QVariant
    *thisPointerVariant)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qgraphicsitemprivate.html#setParentItemHelper

    Parameters
    ----------

    parent : Optional[QGraphicsItem]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    newParentVariant : Optional[QVariant]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    thisPointerVariant : Optional[QVariant]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QGraphicsItemPrivate::setParentItemHelper(QGraphicsItem *parent,
    #      const QVariant *newParentVariant, const QVariant
    #      *thisPointerVariant)
    self.uglySide.call(
        'ritual_ZN20QGraphicsItemPrivate19setParentItemHelperEP13QGraphicsI'
        'temPK8QVariantS4_',
        self._addressOf(parent, 'QGraphicsItem'),
        self._addressOf(newParentVariant),
        self._addressOf(thisPointerVariant),
    )

  @overload(Extra, QVariant)
  def setExtra(self, type: Extra, value: QVariant) -> None:
    """
    Calls Qt's 'void QGraphicsItemPrivate::setExtra(Extra type, const
    QVariant &value)'.

    Qt's own words: https://doc.qt.io/qt-6/qgraphicsitemprivate.html#setExtra

    Parameters
    ----------

    type : Extra
      Passed on as its number.

    value : QVariant
      Passed on as a value: Qt reads the C++ QVariant, which stays Python's
      own.
    """
    #  void QGraphicsItemPrivate::setExtra(Extra type, const QVariant &value)
    self.uglySide.call(
        'ritual_ZN20QGraphicsItemPrivate8setExtraENS_5ExtraERK8QVariant',
        type.value, self._valueOf(value),
    )

  @overload(Qt.FocusReason, bool, bool)
  def setFocusHelper(
      self,
      focusReason: Qt.FocusReason,
      climb: bool,
      focusFromHide: bool,
  ) -> None:
    """
    Calls Qt's 'void QGraphicsItemPrivate::setFocusHelper(Qt::FocusReason
    focusReason, bool climb, bool focusFromHide)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qgraphicsitemprivate.html#setFocusHelper

    Parameters
    ----------

    focusReason : Qt.FocusReason
      Passed on as its number.

    climb : bool
      Passed on as it is.

    focusFromHide : bool
      Passed on as it is.
    """
    #  void QGraphicsItemPrivate::setFocusHelper(Qt::FocusReason focusReason,
    #      bool climb, bool focusFromHide)
    self.uglySide.call(
        'ritual_ZN20QGraphicsItemPrivate14setFocusHelperEN2Qt11FocusReasonE'
        'bb',
        focusReason.value, climb, focusFromHide,
    )

  @overload()
  @overload(QGraphicsItem)
  @overload(NoneType)
  @overload(QGraphicsItem, QGraphicsItem)
  @overload(QGraphicsItem, NoneType)
  @overload(NoneType, QGraphicsItem)
  @overload(NoneType, NoneType)
  def setSubFocus(
      self,
      rootItem: Optional[QGraphicsItem] = None,
      stopItem: Optional[QGraphicsItem] = None,
  ) -> None:
    """
    Calls Qt's 'void QGraphicsItemPrivate::setSubFocus(QGraphicsItem
    *rootItem, QGraphicsItem *stopItem)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qgraphicsitemprivate.html#setSubFocus

    Parameters
    ----------

    rootItem : Optional[QGraphicsItem]
      Passed on as the address of its C++ object. None is passed on as no
      object. May be left out, as in Qt: it is then None.

    stopItem : Optional[QGraphicsItem]
      Passed on as the address of its C++ object. None is passed on as no
      object. May be left out, as in Qt: it is then None.
    """
    #  void QGraphicsItemPrivate::setSubFocus(QGraphicsItem *rootItem,
    #      QGraphicsItem *stopItem)
    self.uglySide.call(
        'ritual_ZN20QGraphicsItemPrivate11setSubFocusEP13QGraphicsItemS1_',
        self._addressOf(rootItem, 'QGraphicsItem'), self._addressOf(stopItem,
        'QGraphicsItem'),
    )

  @overload(float)
  def setWidth(self, w: float) -> None:
    """
    Calls Qt's 'void QGraphicsItemPrivate::setWidth(qreal a0)'.

    Qt's own words: https://doc.qt.io/qt-6/qgraphicsitemprivate.html#setWidth

    Parameters
    ----------

    w : float
      Passed on as it is.
    """
    #  void QGraphicsItemPrivate::setWidth(qreal a0)
    ritual = 'ritual_ZN20QGraphicsItemPrivate8setWidthEd'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZN20QGraphicsItemPrivate8setWidthEd'
    self.uglySide.call(ritual, w)

  @overload(float)
  def setHeight(self, h: float) -> None:
    """
    Calls Qt's 'void QGraphicsItemPrivate::setHeight(qreal a0)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qgraphicsitemprivate.html#setHeight

    Parameters
    ----------

    h : float
      Passed on as it is.
    """
    #  void QGraphicsItemPrivate::setHeight(qreal a0)
    ritual = 'ritual_ZN20QGraphicsItemPrivate9setHeightEd'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZN20QGraphicsItemPrivate9setHeightEd'
    self.uglySide.call(ritual, h)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __copy__(self) -> QGraphicsItemPrivate:
    """
    Gives a new QGraphicsItemPrivate made by Qt's copy constructor: a C++
    QGraphicsItemPrivate of its own, which Python owns, holding what this one
    holds.
    """
    return QGraphicsItemPrivate(self)

  def __deepcopy__(self, memo: dict) -> QGraphicsItemPrivate:
    """As '__copy__': C++ copies a QGraphicsItemPrivate whole."""
    return QGraphicsItemPrivate(self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload()
  def __init__(self) -> None:
    """
    Notes what was given, for Qt's
    'QGraphicsItemPrivate::QGraphicsItemPrivate()', which is called at the
    first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qgraphicsitemprivate.html#QGraphicsItemPrivate
    """
    #  QGraphicsItemPrivate::QGraphicsItemPrivate()
    self._noteCreation(QGraphicsItemPrivate, lambda: Rituals.callFrom(
        'QtWidgets', 'ritual_ZN20QGraphicsItemPrivateC1Ev',
    ))

  @overload(THIS)
  def __init__(self, other: QGraphicsItemPrivate) -> None:
    """
    Notes what was given, for Qt's
    'QGraphicsItemPrivate::QGraphicsItemPrivate(const QGraphicsItemPrivate
    &other)', which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qgraphicsitemprivate.html#QGraphicsItemPrivate

    Parameters
    ----------

    other : QGraphicsItemPrivate
      Passed on as a value: Qt reads the C++ QGraphicsItemPrivate, which
      stays Python's own.
    """
    #  QGraphicsItemPrivate::QGraphicsItemPrivate(const QGraphicsItemPrivate
    #      &other)
    self._noteCreation(QGraphicsItemPrivate, lambda: Rituals.callFrom(
        'QtWidgets', 'ritual_ZN20QGraphicsItemPrivateC1ERKS_',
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

  def q_func(self) -> Optional[QGraphicsItem]:
    """
    Calls Qt's 'QGraphicsItem *QGraphicsItemPrivate::q_func()'.

    Qt's own words: https://doc.qt.io/qt-6/qgraphicsitemprivate.html#q_func

    Returns
    -------

    Optional[QGraphicsItem]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QGraphicsItem *QGraphicsItemPrivate::q_func()
    address = self.uglySide.call('ritual_ZN20QGraphicsItemPrivate6q_funcEv')
    return QGraphicsItem._cuteAt(address)

  def updateChildWithGraphicsEffectFlagRecursively(self) -> None:
    """
    Calls Qt's 'void
    QGraphicsItemPrivate::updateChildWithGraphicsEffectFlagRecursively()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qgraphicsitemprivate.html
    """
    #  void QGraphicsItemPrivate::
    #      updateChildWithGraphicsEffectFlagRecursively()
    self.uglySide.call(
        'ritual_ZN20QGraphicsItemPrivate44updateChildWithGraphicsEffectFlag'
        'RecursivelyEv',
    )

  @overload(QGraphicsItem.GraphicsItemFlag)
  @overload(QGraphicsItem.GraphicsItemFlag, AncestorFlag)
  @overload(QGraphicsItem.GraphicsItemFlag, AncestorFlag, bool)
  @overload(QGraphicsItem.GraphicsItemFlag, AncestorFlag, bool, bool)
  def updateAncestorFlag(
      self,
      childFlag: QGraphicsItem.GraphicsItemFlag,
      flag: AncestorFlag = AncestorFlag.NoFlag,
      enabled: bool = False,
      root: bool = True,
  ) -> None:
    """
    Calls Qt's 'void
    QGraphicsItemPrivate::updateAncestorFlag(QGraphicsItem::GraphicsItemFlag
    childFlag, AncestorFlag flag, bool enabled, bool root)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qgraphicsitemprivate.html#updateAncestorFlag

    Parameters
    ----------

    childFlag : QGraphicsItem.GraphicsItemFlag
      Passed on as its number.

    flag : AncestorFlag
      Passed on as its number. May be left out, as in Qt: it is then
      AncestorFlag.NoFlag.

    enabled : bool
      Passed on as it is. May be left out, as in Qt: it is then False.

    root : bool
      Passed on as it is. May be left out, as in Qt: it is then True.
    """
    #  void QGraphicsItemPrivate::updateAncestorFlag(QGraphicsItem::
    #      GraphicsItemFlag childFlag, AncestorFlag flag, bool enabled, bool
    #      root)
    self.uglySide.call(
        'ritual_ZN20QGraphicsItemPrivate18updateAncestorFlagEN13QGraphicsIt'
        'em16GraphicsItemFlagENS_12AncestorFlagEbb',
        childFlag.value, flag.value, enabled, root,
    )

  def updateAncestorFlags(self) -> None:
    """
    Calls Qt's 'void QGraphicsItemPrivate::updateAncestorFlags()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qgraphicsitemprivate.html#updateAncestorFlags
    """
    #  void QGraphicsItemPrivate::updateAncestorFlags()
    self.uglySide.call(
        'ritual_ZN20QGraphicsItemPrivate19updateAncestorFlagsEv',
    )

  @overload(QEvent, QGraphicsItem)
  @overload(QEvent, NoneType)
  @overload(NoneType, QGraphicsItem)
  @overload(NoneType, NoneType)
  def remapItemPos(
      self,
      event: Optional[QEvent],
      item: Optional[QGraphicsItem],
  ) -> None:
    """
    Calls Qt's 'void QGraphicsItemPrivate::remapItemPos(QEvent *event,
    QGraphicsItem *item)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qgraphicsitemprivate.html#remapItemPos

    Parameters
    ----------

    event : Optional[QEvent]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    item : Optional[QGraphicsItem]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QGraphicsItemPrivate::remapItemPos(QEvent *event, QGraphicsItem
    #      *item)
    self.uglySide.call(
        'ritual_ZN20QGraphicsItemPrivate12remapItemPosEP6QEventP13QGraphics'
        'Item',
        self._addressOf(event), self._addressOf(item, 'QGraphicsItem'),
    )

  @overload(QTransform)
  @overload(NoneType)
  @overload(QTransform, QTransform)
  @overload(QTransform, NoneType)
  @overload(NoneType, QTransform)
  @overload(NoneType, NoneType)
  def combineTransformToParent(
      self,
      x: Optional[QTransform],
      viewTransform: Optional[QTransform] = None,
  ) -> None:
    """
    Calls Qt's 'void
    QGraphicsItemPrivate::combineTransformToParent(QTransform *x, const
    QTransform *viewTransform) const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qgraphicsitemprivate.html#combineTransformToParent

    Parameters
    ----------

    x : Optional[QTransform]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    viewTransform : Optional[QTransform]
      Passed on as the address of its C++ object. None is passed on as no
      object. May be left out, as in Qt: it is then None.
    """
    #  void QGraphicsItemPrivate::combineTransformToParent(QTransform *x,
    #      const QTransform *viewTransform) const
    self.uglySide.call(
        'ritual_ZNK20QGraphicsItemPrivate24combineTransformToParentEP10QTra'
        'nsformPKS0_',
        self._addressOf(x), self._addressOf(viewTransform),
    )

  @overload(QTransform)
  @overload(NoneType)
  @overload(QTransform, QTransform)
  @overload(QTransform, NoneType)
  @overload(NoneType, QTransform)
  @overload(NoneType, NoneType)
  def combineTransformFromParent(
      self,
      x: Optional[QTransform],
      viewTransform: Optional[QTransform] = None,
  ) -> None:
    """
    Calls Qt's 'void
    QGraphicsItemPrivate::combineTransformFromParent(QTransform *x, const
    QTransform *viewTransform) const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qgraphicsitemprivate.html

    Parameters
    ----------

    x : Optional[QTransform]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    viewTransform : Optional[QTransform]
      Passed on as the address of its C++ object. None is passed on as no
      object. May be left out, as in Qt: it is then None.
    """
    #  void QGraphicsItemPrivate::combineTransformFromParent(QTransform *x,
    #      const QTransform *viewTransform) const
    self.uglySide.call(
        'ritual_ZNK20QGraphicsItemPrivate26combineTransformFromParentEP10QT'
        'ransformPKS0_',
        self._addressOf(x), self._addressOf(viewTransform),
    )

  def updateSceneTransformFromParent(self) -> None:
    """
    Calls Qt's 'void QGraphicsItemPrivate::updateSceneTransformFromParent()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qgraphicsitemprivate.html
    """
    #  void QGraphicsItemPrivate::updateSceneTransformFromParent()
    ritual = (
        'ritual_ZN20QGraphicsItemPrivate30updateSceneTransformFromParentEv')
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZN20QGraphicsItemPrivate30updateSceneTransformFromPar'
          'entEv')
    self.uglySide.call(ritual)

  @overload(QGraphicsTransform)
  @overload(NoneType)
  def prependGraphicsTransform(
      self,
      t: Optional[QGraphicsTransform],
  ) -> None:
    """
    Calls Qt's 'void
    QGraphicsItemPrivate::prependGraphicsTransform(QGraphicsTransform *t)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qgraphicsitemprivate.html#prependGraphicsTransform

    Parameters
    ----------

    t : Optional[QGraphicsTransform]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QGraphicsItemPrivate::prependGraphicsTransform(QGraphicsTransform
    #      *t)
    self.uglySide.call(
        'ritual_ZN20QGraphicsItemPrivate24prependGraphicsTransformEP18QGrap'
        'hicsTransform',
        self._addressOf(t),
    )

  @overload(QGraphicsTransform)
  @overload(NoneType)
  def appendGraphicsTransform(self, t: Optional[QGraphicsTransform]) -> None:
    """
    Calls Qt's 'void
    QGraphicsItemPrivate::appendGraphicsTransform(QGraphicsTransform *t)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qgraphicsitemprivate.html#appendGraphicsTransform

    Parameters
    ----------

    t : Optional[QGraphicsTransform]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QGraphicsItemPrivate::appendGraphicsTransform(QGraphicsTransform
    #      *t)
    self.uglySide.call(
        'ritual_ZN20QGraphicsItemPrivate23appendGraphicsTransformEP18QGraph'
        'icsTransform',
        self._addressOf(t),
    )

  def transformChanged(self) -> None:
    """
    Calls Qt's 'void QGraphicsItemPrivate::transformChanged()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qgraphicsitemprivate.html#transformChanged
    """
    #  void QGraphicsItemPrivate::transformChanged()
    ritual = 'ritual_ZN20QGraphicsItemPrivate16transformChangedEv'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZN20QGraphicsItemPrivate16transformChangedEv'
    self.uglySide.call(ritual)

  def invalidateParentGraphicsEffectsRecursively(self) -> None:
    """
    Calls Qt's 'void
    QGraphicsItemPrivate::invalidateParentGraphicsEffectsRecursively()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qgraphicsitemprivate.html
    """
    #  void
    #      QGraphicsItemPrivate::invalidateParentGraphicsEffectsRecursively()
    self.uglySide.call(
        'ritual_ZN20QGraphicsItemPrivate42invalidateParentGraphicsEffectsRe'
        'cursivelyEv',
    )

  @overload(InvalidateReason)
  def invalidateChildGraphicsEffectsRecursively(
      self,
      reason: InvalidateReason,
  ) -> None:
    """
    Calls Qt's 'void
    QGraphicsItemPrivate::invalidateChildGraphicsEffectsRecursively(
    InvalidateReason reason)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qgraphicsitemprivate.html

    Parameters
    ----------

    reason : InvalidateReason
      Passed on as its number.
    """
    #  void QGraphicsItemPrivate::invalidateChildGraphicsEffectsRecursively(
    #      InvalidateReason reason)
    self.uglySide.call(
        'ritual_ZN20QGraphicsItemPrivate41invalidateChildGraphicsEffectsRec'
        'ursivelyENS_16InvalidateReasonE',
        reason.value,
    )

  def invalidateDepthRecursively(self) -> None:
    """
    Calls Qt's 'void QGraphicsItemPrivate::invalidateDepthRecursively()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qgraphicsitemprivate.html
    """
    #  void QGraphicsItemPrivate::invalidateDepthRecursively()
    self.uglySide.call(
        'ritual_ZN20QGraphicsItemPrivate26invalidateDepthRecursivelyEv',
    )

  def resolveDepth(self) -> None:
    """
    Calls Qt's 'void QGraphicsItemPrivate::resolveDepth()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qgraphicsitemprivate.html#resolveDepth
    """
    #  void QGraphicsItemPrivate::resolveDepth()
    self.uglySide.call('ritual_ZN20QGraphicsItemPrivate12resolveDepthEv')

  @overload(QGraphicsItem)
  @overload(NoneType)
  def addChild(self, child: Optional[QGraphicsItem]) -> None:
    """
    Calls Qt's 'void QGraphicsItemPrivate::addChild(QGraphicsItem *child)'.

    Qt's own words: https://doc.qt.io/qt-6/qgraphicsitemprivate.html#addChild

    Parameters
    ----------

    child : Optional[QGraphicsItem]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QGraphicsItemPrivate::addChild(QGraphicsItem *child)
    self.uglySide.call(
        'ritual_ZN20QGraphicsItemPrivate8addChildEP13QGraphicsItem',
        self._addressOf(child, 'QGraphicsItem'),
    )

  @overload(QGraphicsItem)
  @overload(NoneType)
  def removeChild(self, child: Optional[QGraphicsItem]) -> None:
    """
    Calls Qt's 'void QGraphicsItemPrivate::removeChild(QGraphicsItem
    *child)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qgraphicsitemprivate.html#removeChild

    Parameters
    ----------

    child : Optional[QGraphicsItem]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QGraphicsItemPrivate::removeChild(QGraphicsItem *child)
    self.uglySide.call(
        'ritual_ZN20QGraphicsItemPrivate11removeChildEP13QGraphicsItem',
        self._addressOf(child, 'QGraphicsItem'),
    )

  @overload(QTransform, QRectF, QGraphicsItem)
  @overload(QTransform, QRectF, NoneType)
  @overload(QTransform, NoneType, QGraphicsItem)
  @overload(QTransform, NoneType, NoneType)
  @overload(NoneType, QRectF, QGraphicsItem)
  @overload(NoneType, QRectF, NoneType)
  @overload(NoneType, NoneType, QGraphicsItem)
  @overload(NoneType, NoneType, NoneType)
  def childrenBoundingRectHelper(
      self,
      x: Optional[QTransform],
      rect: Optional[QRectF],
      topMostEffectItem: Optional[QGraphicsItem],
  ) -> None:
    """
    Calls Qt's 'void
    QGraphicsItemPrivate::childrenBoundingRectHelper(QTransform *x, QRectF
    *rect, QGraphicsItem *topMostEffectItem)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qgraphicsitemprivate.html

    Parameters
    ----------

    x : Optional[QTransform]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    rect : Optional[QRectF]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    topMostEffectItem : Optional[QGraphicsItem]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QGraphicsItemPrivate::childrenBoundingRectHelper(QTransform *x,
    #      QRectF *rect, QGraphicsItem *topMostEffectItem)
    self.uglySide.call(
        'ritual_ZN20QGraphicsItemPrivate26childrenBoundingRectHelperEP10QTr'
        'ansformP6QRectFP13QGraphicsItem',
        self._addressOf(x), self._addressOf(rect),
        self._addressOf(topMostEffectItem, 'QGraphicsItem'),
    )

  @overload(QStyleOptionGraphicsItem, QTransform, QRegion)
  @overload(NoneType, QTransform, QRegion)
  @overload(QStyleOptionGraphicsItem, QTransform, QRegion, bool)
  @overload(NoneType, QTransform, QRegion, bool)
  def initStyleOption(
      self,
      option: Optional[QStyleOptionGraphicsItem],
      worldTransform: QTransform,
      exposedRegion: QRegion,
      allItems: bool = False,
  ) -> None:
    """
    Calls Qt's 'void
    QGraphicsItemPrivate::initStyleOption(QStyleOptionGraphicsItem *option,
    const QTransform &worldTransform, const QRegion &exposedRegion, bool
    allItems) const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qgraphicsitemprivate.html#initStyleOption

    Parameters
    ----------

    option : Optional[QStyleOptionGraphicsItem]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    worldTransform : QTransform
      Passed on as a value: Qt reads the C++ QTransform, which stays Python's
      own.

    exposedRegion : QRegion
      Passed on as a value: Qt reads the C++ QRegion, which stays Python's
      own.

    allItems : bool
      Passed on as it is. May be left out, as in Qt: it is then False.
    """
    #  void QGraphicsItemPrivate::initStyleOption(QStyleOptionGraphicsItem
    #      *option, const QTransform &worldTransform, const QRegion
    #      &exposedRegion, bool allItems) const
    self.uglySide.call(
        'ritual_ZNK20QGraphicsItemPrivate15initStyleOptionEP24QStyleOptionG'
        'raphicsItemRK10QTransformRK7QRegionb',
        self._addressOf(option), self._valueOf(worldTransform),
        self._valueOf(exposedRegion), allItems,
    )

  @overload(int)
  def resolveFont(self, inheritedMask: int) -> None:
    """
    Calls Qt's 'void QGraphicsItemPrivate::resolveFont(uint inheritedMask)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qgraphicsitemprivate.html#resolveFont

    Parameters
    ----------

    inheritedMask : int
      Passed on as it is.
    """
    #  void QGraphicsItemPrivate::resolveFont(uint inheritedMask)
    ritual = 'ritual_ZN20QGraphicsItemPrivate11resolveFontEj'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZN20QGraphicsItemPrivate11resolveFontEj'
    self.uglySide.call(ritual, inheritedMask)

  @overload(int)
  def resolvePalette(self, inheritedMask: int) -> None:
    """
    Calls Qt's 'void QGraphicsItemPrivate::resolvePalette(uint
    inheritedMask)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qgraphicsitemprivate.html#resolvePalette

    Parameters
    ----------

    inheritedMask : int
      Passed on as it is.
    """
    #  void QGraphicsItemPrivate::resolvePalette(uint inheritedMask)
    ritual = 'ritual_ZN20QGraphicsItemPrivate14resolvePaletteEj'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZN20QGraphicsItemPrivate14resolvePaletteEj'
    self.uglySide.call(ritual, inheritedMask)

  @overload(Extra)
  def unsetExtra(self, type: Extra) -> None:
    """
    Calls Qt's 'void QGraphicsItemPrivate::unsetExtra(Extra type)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qgraphicsitemprivate.html#unsetExtra

    Parameters
    ----------

    type : Extra
      Passed on as its number.
    """
    #  void QGraphicsItemPrivate::unsetExtra(Extra type)
    self.uglySide.call(
        'ritual_ZN20QGraphicsItemPrivate10unsetExtraENS_5ExtraE', type.value,
    )

  def removeExtraItemCache(self) -> None:
    """
    Calls Qt's 'void QGraphicsItemPrivate::removeExtraItemCache()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qgraphicsitemprivate.html#removeExtraItemCache
    """
    #  void QGraphicsItemPrivate::removeExtraItemCache()
    self.uglySide.call(
        'ritual_ZN20QGraphicsItemPrivate20removeExtraItemCacheEv',
    )

  @overload(bool)
  def updatePaintedViewBoundingRects(self, updateChildren: bool) -> None:
    """
    Calls Qt's 'void
    QGraphicsItemPrivate::updatePaintedViewBoundingRects(bool
    updateChildren)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qgraphicsitemprivate.html

    Parameters
    ----------

    updateChildren : bool
      Passed on as it is.
    """
    #  void QGraphicsItemPrivate::updatePaintedViewBoundingRects(bool
    #      updateChildren)
    self.uglySide.call(
        'ritual_ZN20QGraphicsItemPrivate30updatePaintedViewBoundingRectsEb',
        updateChildren,
    )

  @overload(object)
  def ensureSceneTransformRecursive(self, topMostDirtyItem: object) -> None:
    """
    Calls Qt's 'void
    QGraphicsItemPrivate::ensureSceneTransformRecursive(QGraphicsItem
    **topMostDirtyItem)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qgraphicsitemprivate.html

    Parameters
    ----------

    topMostDirtyItem : object
      Memory Qt writes: a writable object with the buffer protocol, as a
      bytearray, a writable memoryview or an array.array, as large as Qt
      needs: Python cannot know how much Qt writes there. Qt is handed where
      it begins. An int is taken as an address and passed on as it is, and
      None as no address.
    """
    #  void QGraphicsItemPrivate::ensureSceneTransformRecursive(QGraphicsItem
    #      **topMostDirtyItem)
    topMostDirtyItem = self._memoryOf(
        topMostDirtyItem, ctypes.c_void_p, True)
    self.uglySide.call(
        'ritual_ZN20QGraphicsItemPrivate29ensureSceneTransformRecursiveEPP1'
        '3QGraphicsItem',
        topMostDirtyItem[0],
    )

  def ensureSceneTransform(self) -> None:
    """
    Calls Qt's 'void QGraphicsItemPrivate::ensureSceneTransform()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qgraphicsitemprivate.html#ensureSceneTransform
    """
    #  void QGraphicsItemPrivate::ensureSceneTransform()
    self.uglySide.call(
        'ritual_ZN20QGraphicsItemPrivate20ensureSceneTransformEv',
    )

  def hasTranslateOnlySceneTransform(self) -> bool:
    """
    Calls Qt's 'bool QGraphicsItemPrivate::hasTranslateOnlySceneTransform()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qgraphicsitemprivate.html
    """
    #  bool QGraphicsItemPrivate::hasTranslateOnlySceneTransform()
    return self.uglySide.call(
        'ritual_ZN20QGraphicsItemPrivate30hasTranslateOnlySceneTransformEv',
    )

  def invalidateChildrenSceneTransform(self) -> None:
    """
    Calls Qt's 'void
    QGraphicsItemPrivate::invalidateChildrenSceneTransform()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qgraphicsitemprivate.html
    """
    #  void QGraphicsItemPrivate::invalidateChildrenSceneTransform()
    self.uglySide.call(
        'ritual_ZN20QGraphicsItemPrivate32invalidateChildrenSceneTransformE'
        'v',
    )

  @overload()
  @overload(bool)
  def markParentDirty(self, updateBoundingRect: bool = False) -> None:
    """
    Calls Qt's 'void QGraphicsItemPrivate::markParentDirty(bool
    updateBoundingRect)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qgraphicsitemprivate.html#markParentDirty

    Parameters
    ----------

    updateBoundingRect : bool
      Passed on as it is. May be left out, as in Qt: it is then False.
    """
    #  void QGraphicsItemPrivate::markParentDirty(bool updateBoundingRect)
    self.uglySide.call(
        'ritual_ZN20QGraphicsItemPrivate15markParentDirtyEb',
        updateBoundingRect,
    )

  @overload(bool, bool)
  def clearFocusHelper(
      self,
      giveFocusToParent: bool,
      hiddenByParentPanel: bool,
  ) -> None:
    """
    Calls Qt's 'void QGraphicsItemPrivate::clearFocusHelper(bool
    giveFocusToParent, bool hiddenByParentPanel)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qgraphicsitemprivate.html#clearFocusHelper

    Parameters
    ----------

    giveFocusToParent : bool
      Passed on as it is.

    hiddenByParentPanel : bool
      Passed on as it is.
    """
    #  void QGraphicsItemPrivate::clearFocusHelper(bool giveFocusToParent,
    #      bool hiddenByParentPanel)
    self.uglySide.call(
        'ritual_ZN20QGraphicsItemPrivate16clearFocusHelperEbb',
        giveFocusToParent, hiddenByParentPanel,
    )

  @overload()
  @overload(QGraphicsItem)
  @overload(NoneType)
  @overload(QGraphicsItem, QGraphicsItem)
  @overload(QGraphicsItem, NoneType)
  @overload(NoneType, QGraphicsItem)
  @overload(NoneType, NoneType)
  def clearSubFocus(
      self,
      rootItem: Optional[QGraphicsItem] = None,
      stopItem: Optional[QGraphicsItem] = None,
  ) -> None:
    """
    Calls Qt's 'void QGraphicsItemPrivate::clearSubFocus(QGraphicsItem
    *rootItem, QGraphicsItem *stopItem)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qgraphicsitemprivate.html#clearSubFocus

    Parameters
    ----------

    rootItem : Optional[QGraphicsItem]
      Passed on as the address of its C++ object. None is passed on as no
      object. May be left out, as in Qt: it is then None.

    stopItem : Optional[QGraphicsItem]
      Passed on as the address of its C++ object. None is passed on as no
      object. May be left out, as in Qt: it is then None.
    """
    #  void QGraphicsItemPrivate::clearSubFocus(QGraphicsItem *rootItem,
    #      QGraphicsItem *stopItem)
    self.uglySide.call(
        'ritual_ZN20QGraphicsItemPrivate13clearSubFocusEP13QGraphicsItemS1_',
        self._addressOf(rootItem, 'QGraphicsItem'), self._addressOf(stopItem,
        'QGraphicsItem'),
    )

  def resetFocusProxy(self) -> None:
    """
    Calls Qt's 'void QGraphicsItemPrivate::resetFocusProxy()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qgraphicsitemprivate.html#resetFocusProxy
    """
    #  void QGraphicsItemPrivate::resetFocusProxy()
    self.uglySide.call('ritual_ZN20QGraphicsItemPrivate15resetFocusProxyEv')

  def subFocusItemChange(self) -> None:
    """
    Calls Qt's 'void QGraphicsItemPrivate::subFocusItemChange()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qgraphicsitemprivate.html#subFocusItemChange
    """
    #  void QGraphicsItemPrivate::subFocusItemChange()
    ritual = 'ritual_ZN20QGraphicsItemPrivate18subFocusItemChangeEv'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZN20QGraphicsItemPrivate18subFocusItemChangeEv'
    self.uglySide.call(ritual)

  @overload(bool)
  def focusScopeItemChange(self, isSubFocusItem: bool) -> None:
    """
    Calls Qt's 'void QGraphicsItemPrivate::focusScopeItemChange(bool
    isSubFocusItem)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qgraphicsitemprivate.html#focusScopeItemChange

    Parameters
    ----------

    isSubFocusItem : bool
      Passed on as it is.
    """
    #  void QGraphicsItemPrivate::focusScopeItemChange(bool isSubFocusItem)
    ritual = 'ritual_ZN20QGraphicsItemPrivate20focusScopeItemChangeEb'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZN20QGraphicsItemPrivate20focusScopeItemChangeEb'
    self.uglySide.call(ritual, isSubFocusItem)

  def ensureSortedChildren(self) -> None:
    """
    Calls Qt's 'void QGraphicsItemPrivate::ensureSortedChildren()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qgraphicsitemprivate.html#ensureSortedChildren
    """
    #  void QGraphicsItemPrivate::ensureSortedChildren()
    self.uglySide.call(
        'ritual_ZN20QGraphicsItemPrivate20ensureSortedChildrenEv',
    )

  def ensureSequentialSiblingIndex(self) -> None:
    """
    Calls Qt's 'void QGraphicsItemPrivate::ensureSequentialSiblingIndex()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qgraphicsitemprivate.html
    """
    #  void QGraphicsItemPrivate::ensureSequentialSiblingIndex()
    self.uglySide.call(
        'ritual_ZN20QGraphicsItemPrivate28ensureSequentialSiblingIndexEv',
    )

  def sendScenePosChange(self) -> None:
    """
    Calls Qt's 'void QGraphicsItemPrivate::sendScenePosChange()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qgraphicsitemprivate.html#sendScenePosChange
    """
    #  void QGraphicsItemPrivate::sendScenePosChange()
    self.uglySide.call(
        'ritual_ZN20QGraphicsItemPrivate18sendScenePosChangeEv',
    )

  def siblingOrderChange(self) -> None:
    """
    Calls Qt's 'void QGraphicsItemPrivate::siblingOrderChange()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qgraphicsitemprivate.html#siblingOrderChange
    """
    #  void QGraphicsItemPrivate::siblingOrderChange()
    ritual = 'ritual_ZN20QGraphicsItemPrivate18siblingOrderChangeEv'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZN20QGraphicsItemPrivate18siblingOrderChangeEv'
    self.uglySide.call(ritual)

  def resetWidth(self) -> None:
    """
    Calls Qt's 'void QGraphicsItemPrivate::resetWidth()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qgraphicsitemprivate.html#resetWidth
    """
    #  void QGraphicsItemPrivate::resetWidth()
    ritual = 'ritual_ZN20QGraphicsItemPrivate10resetWidthEv'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZN20QGraphicsItemPrivate10resetWidthEv'
    self.uglySide.call(ritual)

  def resetHeight(self) -> None:
    """
    Calls Qt's 'void QGraphicsItemPrivate::resetHeight()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qgraphicsitemprivate.html#resetHeight
    """
    #  void QGraphicsItemPrivate::resetHeight()
    ritual = 'ritual_ZN20QGraphicsItemPrivate11resetHeightEv'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZN20QGraphicsItemPrivate11resetHeightEv'
    self.uglySide.call(ritual)
