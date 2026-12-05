"""
QQuickShapePrivate binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtQuickShapes/6.12.0/QtQuickShapes/private/qquickshape_p_p.h, Qt 6.12.0.
#  Changes made here are lost.
#
#  Qt means QQuickShapePrivate to be private: it declares the class in a
#  header it calls private. cutienator does not care. Qt hands objects of the
#  class out all the same, and a class we are handed is a class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.waitaminute import TypeException

from ..cute import CuteMixin, MetaCute, WAIT
from ..occult import Rituals
from ..QtCore import QList
from . import QQuickShape

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Optional

  from ..QtQuick import QQuickWindow, QSGNode
else:
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  QQuickWindow = WAIT['QQuickWindow']

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class QQuickShapePrivate(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's QQuickShapePrivate: a plain Python object standing in
  front of one C++ QQuickShapePrivate.

  What exists
  -----------

  Every function of Qt's QQuickShapePrivate that has a ritual and that Python
  can call so far, 13 names in all: 'q_func', 'init', 'selectRendererType',
  'createRenderer', 'createNode', 'sync', '_q_shapePathChanged', 'setStatus',
  'handleSceneChange', 'get', 'asyncShapeReady', 'getImplicitWidth',
  'getImplicitHeight'. It can be made from Python, in 1 way; see '__init__'.
  The data members of Qt's QQuickShapePrivate that Python can read are
  attributes, 19 in all: 'effectRefCount', 'sp', 'syncTimer', 'renderer',
  'syncTimingTotalDirty', 'syncTimeCounter', 'status', 'rendererType',
  'preferredType', 'containsMode', 'fillMode', 'horizontalAlignment',
  'verticalAlignment', 'spChanged', 'rendererChanged', 'async_',
  'enableVendorExts', 'syncTimingActive', 'triangulationScale'; see the
  section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'const QQuickShape *QQuickShapePrivate::q_func() const': takes in
    Python what 'QQuickShape *QQuickShapePrivate::q_func()' takes.
  - Qt's 'QQuickShapePrivate::~QQuickShapePrivate()': the destructor: Python
    never removes a C++ QQuickShapePrivate.

  What to expect
  --------------

  - The C++ QQuickShapePrivate is created at the first use, not by
    'QQuickShapePrivate(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++ QQuickShapePrivate.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @staticmethod
  @overload(QQuickShape)
  @overload(NoneType)
  def get(item: Optional[QQuickShape]) -> Optional[QQuickShapePrivate]:
    """
    Calls Qt's 'QQuickShapePrivate *QQuickShapePrivate::get(QQuickShape
    *item)'.

    Qt's own words: https://doc.qt.io/qt-6/qquickshapeprivate.html#get

    Parameters
    ----------

    item : Optional[QQuickShape]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    Returns
    -------

    Optional[QQuickShapePrivate]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QQuickShapePrivate *QQuickShapePrivate::get(QQuickShape *item)
    address = Rituals.callFrom(
        'QtQuickShapes', 'ritual_ZN18QQuickShapePrivate3getEP11QQuickShape',
        CuteMixin._addressOf(item),
    )
    return QQuickShapePrivate._cuteAt(address)

  @staticmethod
  @overload(object)
  def asyncShapeReady(data: object) -> None:
    """
    Calls Qt's 'void QQuickShapePrivate::asyncShapeReady(void *data)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickshapeprivate.html#asyncShapeReady

    Parameters
    ----------

    data : object
      Memory Qt writes: a writable object with the buffer protocol, as a
      bytearray, a writable memoryview or an array.array, as large as Qt
      needs: Python cannot know how much Qt writes there. Qt is handed where
      it begins. An int is taken as an address and passed on as it is, and
      None as no address.
    """
    #  void QQuickShapePrivate::asyncShapeReady(void *data)
    data = CuteMixin._memoryOf(data, None, True)
    Rituals.callFrom(
        'QtQuickShapes', 'ritual_ZN18QQuickShapePrivate15asyncShapeReadyEPv',
        data[0],
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QQuickShapePrivate'

  #  A C++ QQuickShapePrivate Python makes is of a Cute++ class, in which
  #  Python can take functions over. This ritual hands one over; see
  #  'CuteMixin._takeOver'.
  __take_ritual__ = 'ritual_take_QQuickShapePrivate'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QQuickShapePrivate, each read and written by
  #  rituals of its own. A member that is a value of a class is read in
  #  place: what reading it gives stands for the member itself, so a change
  #  made through it changes this object, as in C++. One that cannot be
  #  changed has no function writing it, and writing it is refused.
  effectRefCount = Field()
  sp = Field()
  syncTimer = Field()
  renderer = Field()
  syncTimingTotalDirty = Field()
  syncTimeCounter = Field()
  status = Field()
  rendererType = Field()
  preferredType = Field()
  containsMode = Field()
  fillMode = Field()
  horizontalAlignment = Field()
  verticalAlignment = Field()
  spChanged = Field()
  rendererChanged = Field()
  async_ = Field()
  enableVendorExts = Field()
  syncTimingActive = Field()
  triangulationScale = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @effectRefCount.GET
  def _getEffectRefCount(self) -> int:
    """
    Reads Qt's data member 'int QQuickShapePrivate::effectRefCount'.
    """
    #  reads the data member int QQuickShapePrivate::effectRefCount
    return self.uglySide.call(
        'ritual_get_18QQuickShapePrivate14effectRefCount',
    )

  @sp.GET
  def _getSp(self) -> QList[QQuickShapePath]:
    """
    Reads Qt's data member 'QList<QQuickShapePath *> QQuickShapePrivate::sp'
    in place: what it gives stands for the member itself, and a change made
    through it changes this QQuickShapePrivate. It keeps this object alive
    while it is held.
    """
    #  reads the data member QList<QQuickShapePath *> QQuickShapePrivate::sp
    address = self.uglySide.call('ritual_get_18QQuickShapePrivate2sp')
    from . import QQuickShapePath
    return QList[QQuickShapePath]._cuteInside(address, self)

  @syncTimer.GET
  def _getSyncTimer(self) -> QElapsedTimer:
    """
    Reads Qt's data member 'QElapsedTimer QQuickShapePrivate::syncTimer' in
    place: what it gives stands for the member itself, and a change made
    through it changes this QQuickShapePrivate. It keeps this object alive
    while it is held.
    """
    #  reads the data member QElapsedTimer QQuickShapePrivate::syncTimer
    address = self.uglySide.call('ritual_get_18QQuickShapePrivate9syncTimer')
    from ..QtCore import QElapsedTimer
    return QElapsedTimer._cuteInside(address, self)

  @renderer.GET
  def _getRenderer(self) -> Optional[QQuickAbstractPathRenderer]:
    """
    Reads Qt's data member 'QQuickAbstractPathRenderer *
    QQuickShapePrivate::renderer'.
    """
    #  reads the data member QQuickAbstractPathRenderer *
    #      QQuickShapePrivate::renderer
    address = self.uglySide.call('ritual_get_18QQuickShapePrivate8renderer')
    from . import QQuickAbstractPathRenderer
    return QQuickAbstractPathRenderer._cuteAt(address)

  @syncTimingTotalDirty.GET
  def _getSyncTimingTotalDirty(self) -> int:
    """
    Reads Qt's data member 'int QQuickShapePrivate::syncTimingTotalDirty'.
    """
    #  reads the data member int QQuickShapePrivate::syncTimingTotalDirty
    return self.uglySide.call(
        'ritual_get_18QQuickShapePrivate20syncTimingTotalDirty',
    )

  @syncTimeCounter.GET
  def _getSyncTimeCounter(self) -> int:
    """
    Reads Qt's data member 'int QQuickShapePrivate::syncTimeCounter'.
    """
    #  reads the data member int QQuickShapePrivate::syncTimeCounter
    return self.uglySide.call(
        'ritual_get_18QQuickShapePrivate15syncTimeCounter',
    )

  @status.GET
  def _getStatus(self) -> QQuickShape.Status:
    """
    Reads Qt's data member 'QQuickShape::Status QQuickShapePrivate::status'.
    """
    #  reads the data member QQuickShape::Status QQuickShapePrivate::status
    return QQuickShape.Status(self.uglySide.call(
        'ritual_get_18QQuickShapePrivate6status',
    ))

  @rendererType.GET
  def _getRendererType(self) -> QQuickShape.RendererType:
    """
    Reads Qt's data member 'QQuickShape::RendererType
    QQuickShapePrivate::rendererType'.
    """
    #  reads the data member QQuickShape::RendererType
    #      QQuickShapePrivate::rendererType
    return QQuickShape.RendererType(self.uglySide.call(
        'ritual_get_18QQuickShapePrivate12rendererType',
    ))

  @preferredType.GET
  def _getPreferredType(self) -> QQuickShape.RendererType:
    """
    Reads Qt's data member 'QQuickShape::RendererType
    QQuickShapePrivate::preferredType'.
    """
    #  reads the data member QQuickShape::RendererType
    #      QQuickShapePrivate::preferredType
    return QQuickShape.RendererType(self.uglySide.call(
        'ritual_get_18QQuickShapePrivate13preferredType',
    ))

  @containsMode.GET
  def _getContainsMode(self) -> QQuickShape.ContainsMode:
    """
    Reads Qt's data member 'QQuickShape::ContainsMode
    QQuickShapePrivate::containsMode'.
    """
    #  reads the data member QQuickShape::ContainsMode
    #      QQuickShapePrivate::containsMode
    return QQuickShape.ContainsMode(self.uglySide.call(
        'ritual_get_18QQuickShapePrivate12containsMode',
    ))

  @fillMode.GET
  def _getFillMode(self) -> QQuickShape.FillMode:
    """
    Reads Qt's data member 'QQuickShape::FillMode
    QQuickShapePrivate::fillMode'.
    """
    #  reads the data member QQuickShape::FillMode
    #      QQuickShapePrivate::fillMode
    return QQuickShape.FillMode(self.uglySide.call(
        'ritual_get_18QQuickShapePrivate8fillMode',
    ))

  @horizontalAlignment.GET
  def _getHorizontalAlignment(self) -> QQuickShape.HAlignment:
    """
    Reads Qt's data member 'QQuickShape::HAlignment
    QQuickShapePrivate::horizontalAlignment'.
    """
    #  reads the data member QQuickShape::HAlignment
    #      QQuickShapePrivate::horizontalAlignment
    return QQuickShape.HAlignment(self.uglySide.call(
        'ritual_get_18QQuickShapePrivate19horizontalAlignment',
    ))

  @verticalAlignment.GET
  def _getVerticalAlignment(self) -> QQuickShape.VAlignment:
    """
    Reads Qt's data member 'QQuickShape::VAlignment
    QQuickShapePrivate::verticalAlignment'.
    """
    #  reads the data member QQuickShape::VAlignment
    #      QQuickShapePrivate::verticalAlignment
    return QQuickShape.VAlignment(self.uglySide.call(
        'ritual_get_18QQuickShapePrivate17verticalAlignment',
    ))

  @spChanged.GET
  def _getSpChanged(self) -> bool:
    """
    Reads Qt's data member 'bool QQuickShapePrivate::spChanged'.
    """
    #  reads the data member bool QQuickShapePrivate::spChanged
    return self.uglySide.call('ritual_get_18QQuickShapePrivate9spChanged')

  @rendererChanged.GET
  def _getRendererChanged(self) -> bool:
    """
    Reads Qt's data member 'bool QQuickShapePrivate::rendererChanged'.
    """
    #  reads the data member bool QQuickShapePrivate::rendererChanged
    return self.uglySide.call(
        'ritual_get_18QQuickShapePrivate15rendererChanged',
    )

  @async_.GET
  def _getAsync_(self) -> bool:
    """
    Reads Qt's data member 'bool QQuickShapePrivate::async'.
    """
    #  reads the data member bool QQuickShapePrivate::async
    return self.uglySide.call('ritual_get_18QQuickShapePrivate5async')

  @enableVendorExts.GET
  def _getEnableVendorExts(self) -> bool:
    """
    Reads Qt's data member 'bool QQuickShapePrivate::enableVendorExts'.
    """
    #  reads the data member bool QQuickShapePrivate::enableVendorExts
    return self.uglySide.call(
        'ritual_get_18QQuickShapePrivate16enableVendorExts',
    )

  @syncTimingActive.GET
  def _getSyncTimingActive(self) -> bool:
    """
    Reads Qt's data member 'bool QQuickShapePrivate::syncTimingActive'.
    """
    #  reads the data member bool QQuickShapePrivate::syncTimingActive
    return self.uglySide.call(
        'ritual_get_18QQuickShapePrivate16syncTimingActive',
    )

  @triangulationScale.GET
  def _getTriangulationScale(self) -> float:
    """
    Reads Qt's data member 'qreal QQuickShapePrivate::triangulationScale'.
    """
    #  reads the data member qreal QQuickShapePrivate::triangulationScale
    return self.uglySide.call(
        'ritual_get_18QQuickShapePrivate18triangulationScale',
    )

  def getImplicitWidth(self) -> float:
    """
    Calls Qt's 'qreal QQuickShapePrivate::getImplicitWidth() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickshapeprivate.html#getImplicitWidth
    """
    #  qreal QQuickShapePrivate::getImplicitWidth() const
    ritual = 'ritual_ZNK18QQuickShapePrivate16getImplicitWidthEv'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZNK18QQuickShapePrivate16getImplicitWidthEv'
    return self.uglySide.call(ritual)

  def getImplicitHeight(self) -> float:
    """
    Calls Qt's 'qreal QQuickShapePrivate::getImplicitHeight() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickshapeprivate.html#getImplicitHeight
    """
    #  qreal QQuickShapePrivate::getImplicitHeight() const
    ritual = 'ritual_ZNK18QQuickShapePrivate17getImplicitHeightEv'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZNK18QQuickShapePrivate17getImplicitHeightEv'
    return self.uglySide.call(ritual)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @effectRefCount.SET
  def _setEffectRefCount(self, value: int) -> None:
    """
    Writes Qt's data member 'int QQuickShapePrivate::effectRefCount'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('effectRefCount', value, int)
    #  writes the data member int QQuickShapePrivate::effectRefCount
    self.uglySide.call(
        'ritual_set_18QQuickShapePrivate14effectRefCount', value,
    )

  @sp.SET
  def _setSp(self, value: QList[QQuickShapePath]) -> None:
    """
    Writes Qt's data member 'QList<QQuickShapePath *>
    QQuickShapePrivate::sp'. Anything but what the member holds is refused
    with 'TypeException'.
    """
    from . import QQuickShapePath
    if isinstance(value, (list, tuple)):
      value = QList[QQuickShapePath](value)
    if not isinstance(value, QList[QQuickShapePath]):
      raise TypeException('sp', value, QList[QQuickShapePath])
    #  writes the data member QList<QQuickShapePath *> QQuickShapePrivate::sp
    self.uglySide.call(
        'ritual_set_18QQuickShapePrivate2sp', self._valueOf(value),
    )

  @syncTimer.SET
  def _setSyncTimer(self, value: QElapsedTimer) -> None:
    """
    Writes Qt's data member 'QElapsedTimer QQuickShapePrivate::syncTimer'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    from ..QtCore import QElapsedTimer
    if not isinstance(value, QElapsedTimer):
      raise TypeException('syncTimer', value, QElapsedTimer)
    #  writes the data member QElapsedTimer QQuickShapePrivate::syncTimer
    self.uglySide.call(
        'ritual_set_18QQuickShapePrivate9syncTimer', self._valueOf(value),
    )

  @renderer.SET
  def _setRenderer(self, value: QQuickAbstractPathRenderer) -> None:
    """
    Writes Qt's data member 'QQuickAbstractPathRenderer *
    QQuickShapePrivate::renderer'. Anything but what the member holds is
    refused with 'TypeException'.
    """
    from . import QQuickAbstractPathRenderer
    if not isinstance(value, (QQuickAbstractPathRenderer, NoneType)):
      raise TypeException(
          'renderer', value, QQuickAbstractPathRenderer, NoneType)
    #  writes the data member QQuickAbstractPathRenderer *
    #      QQuickShapePrivate::renderer
    self.uglySide.call(
        'ritual_set_18QQuickShapePrivate8renderer', self._addressOf(value),
    )

  @syncTimingTotalDirty.SET
  def _setSyncTimingTotalDirty(self, value: int) -> None:
    """
    Writes Qt's data member 'int QQuickShapePrivate::syncTimingTotalDirty'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('syncTimingTotalDirty', value, int)
    #  writes the data member int QQuickShapePrivate::syncTimingTotalDirty
    self.uglySide.call(
        'ritual_set_18QQuickShapePrivate20syncTimingTotalDirty', value,
    )

  @syncTimeCounter.SET
  def _setSyncTimeCounter(self, value: int) -> None:
    """
    Writes Qt's data member 'int QQuickShapePrivate::syncTimeCounter'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('syncTimeCounter', value, int)
    #  writes the data member int QQuickShapePrivate::syncTimeCounter
    self.uglySide.call(
        'ritual_set_18QQuickShapePrivate15syncTimeCounter', value,
    )

  @status.SET
  def _setStatus(self, value: QQuickShape.Status) -> None:
    """
    Writes Qt's data member 'QQuickShape::Status QQuickShapePrivate::status'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, QQuickShape.Status):
      raise TypeException('status', value, QQuickShape.Status)
    #  writes the data member QQuickShape::Status QQuickShapePrivate::status
    self.uglySide.call('ritual_set_18QQuickShapePrivate6status', value.value)

  @rendererType.SET
  def _setRendererType(self, value: QQuickShape.RendererType) -> None:
    """
    Writes Qt's data member 'QQuickShape::RendererType
    QQuickShapePrivate::rendererType'. Anything but what the member holds is
    refused with 'TypeException'.
    """
    if not isinstance(value, QQuickShape.RendererType):
      raise TypeException('rendererType', value, QQuickShape.RendererType)
    #  writes the data member QQuickShape::RendererType
    #      QQuickShapePrivate::rendererType
    self.uglySide.call(
        'ritual_set_18QQuickShapePrivate12rendererType', value.value,
    )

  @preferredType.SET
  def _setPreferredType(self, value: QQuickShape.RendererType) -> None:
    """
    Writes Qt's data member 'QQuickShape::RendererType
    QQuickShapePrivate::preferredType'. Anything but what the member holds is
    refused with 'TypeException'.
    """
    if not isinstance(value, QQuickShape.RendererType):
      raise TypeException('preferredType', value, QQuickShape.RendererType)
    #  writes the data member QQuickShape::RendererType
    #      QQuickShapePrivate::preferredType
    self.uglySide.call(
        'ritual_set_18QQuickShapePrivate13preferredType', value.value,
    )

  @containsMode.SET
  def _setContainsMode(self, value: QQuickShape.ContainsMode) -> None:
    """
    Writes Qt's data member 'QQuickShape::ContainsMode
    QQuickShapePrivate::containsMode'. Anything but what the member holds is
    refused with 'TypeException'.
    """
    if not isinstance(value, QQuickShape.ContainsMode):
      raise TypeException('containsMode', value, QQuickShape.ContainsMode)
    #  writes the data member QQuickShape::ContainsMode
    #      QQuickShapePrivate::containsMode
    self.uglySide.call(
        'ritual_set_18QQuickShapePrivate12containsMode', value.value,
    )

  @fillMode.SET
  def _setFillMode(self, value: QQuickShape.FillMode) -> None:
    """
    Writes Qt's data member 'QQuickShape::FillMode
    QQuickShapePrivate::fillMode'. Anything but what the member holds is
    refused with 'TypeException'.
    """
    if not isinstance(value, QQuickShape.FillMode):
      raise TypeException('fillMode', value, QQuickShape.FillMode)
    #  writes the data member QQuickShape::FillMode
    #      QQuickShapePrivate::fillMode
    self.uglySide.call(
        'ritual_set_18QQuickShapePrivate8fillMode', value.value,
    )

  @horizontalAlignment.SET
  def _setHorizontalAlignment(self, value: QQuickShape.HAlignment) -> None:
    """
    Writes Qt's data member 'QQuickShape::HAlignment
    QQuickShapePrivate::horizontalAlignment'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    if not isinstance(value, QQuickShape.HAlignment):
      raise TypeException(
          'horizontalAlignment', value, QQuickShape.HAlignment)
    #  writes the data member QQuickShape::HAlignment
    #      QQuickShapePrivate::horizontalAlignment
    self.uglySide.call(
        'ritual_set_18QQuickShapePrivate19horizontalAlignment', value.value,
    )

  @verticalAlignment.SET
  def _setVerticalAlignment(self, value: QQuickShape.VAlignment) -> None:
    """
    Writes Qt's data member 'QQuickShape::VAlignment
    QQuickShapePrivate::verticalAlignment'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    if not isinstance(value, QQuickShape.VAlignment):
      raise TypeException('verticalAlignment', value, QQuickShape.VAlignment)
    #  writes the data member QQuickShape::VAlignment
    #      QQuickShapePrivate::verticalAlignment
    self.uglySide.call(
        'ritual_set_18QQuickShapePrivate17verticalAlignment', value.value,
    )

  @spChanged.SET
  def _setSpChanged(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool QQuickShapePrivate::spChanged'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('spChanged', value, bool)
    #  writes the data member bool QQuickShapePrivate::spChanged
    self.uglySide.call('ritual_set_18QQuickShapePrivate9spChanged', value)

  @rendererChanged.SET
  def _setRendererChanged(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool QQuickShapePrivate::rendererChanged'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('rendererChanged', value, bool)
    #  writes the data member bool QQuickShapePrivate::rendererChanged
    self.uglySide.call(
        'ritual_set_18QQuickShapePrivate15rendererChanged', value,
    )

  @async_.SET
  def _setAsync_(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool QQuickShapePrivate::async'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('async_', value, bool)
    #  writes the data member bool QQuickShapePrivate::async
    self.uglySide.call('ritual_set_18QQuickShapePrivate5async', value)

  @enableVendorExts.SET
  def _setEnableVendorExts(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool QQuickShapePrivate::enableVendorExts'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('enableVendorExts', value, bool)
    #  writes the data member bool QQuickShapePrivate::enableVendorExts
    self.uglySide.call(
        'ritual_set_18QQuickShapePrivate16enableVendorExts', value,
    )

  @syncTimingActive.SET
  def _setSyncTimingActive(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool QQuickShapePrivate::syncTimingActive'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('syncTimingActive', value, bool)
    #  writes the data member bool QQuickShapePrivate::syncTimingActive
    self.uglySide.call(
        'ritual_set_18QQuickShapePrivate16syncTimingActive', value,
    )

  @triangulationScale.SET
  def _setTriangulationScale(self, value: float) -> None:
    """
    Writes Qt's data member 'qreal QQuickShapePrivate::triangulationScale'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (int, float)):
      raise TypeException('triangulationScale', value, int, float)
    #  writes the data member qreal QQuickShapePrivate::triangulationScale
    self.uglySide.call(
        'ritual_set_18QQuickShapePrivate18triangulationScale', value,
    )

  @overload(QQuickShape.Status)
  def setStatus(self, newStatus: QQuickShape.Status) -> None:
    """
    Calls Qt's 'void QQuickShapePrivate::setStatus(QQuickShape::Status
    newStatus)'.

    Qt's own words: https://doc.qt.io/qt-6/qquickshapeprivate.html#setStatus

    Parameters
    ----------

    newStatus : QQuickShape.Status
      Passed on as its number.
    """
    #  void QQuickShapePrivate::setStatus(QQuickShape::Status newStatus)
    self.uglySide.call(
        'ritual_ZN18QQuickShapePrivate9setStatusEN11QQuickShape6StatusE',
        newStatus.value,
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
    'QQuickShapePrivate::QQuickShapePrivate()', which is called at the first
    use.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickshapeprivate.html#QQuickShapePrivate
    """
    #  QQuickShapePrivate::QQuickShapePrivate()
    self._noteCreation(QQuickShapePrivate, lambda: Rituals.callFrom(
        'QtQuickShapes', 'ritual_ZN18QQuickShapePrivateC1Ev',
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

  def q_func(self) -> Optional[QQuickShape]:
    """
    Calls Qt's 'QQuickShape *QQuickShapePrivate::q_func()'.

    Qt's own words: https://doc.qt.io/qt-6/qquickshapeprivate.html#q_func

    Returns
    -------

    Optional[QQuickShape]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QQuickShape *QQuickShapePrivate::q_func()
    address = self.uglySide.call('ritual_ZN18QQuickShapePrivate6q_funcEv')
    return QQuickShape._cuteAt(address)

  def init(self) -> None:
    """
    Calls Qt's 'void QQuickShapePrivate::init()'.

    Qt's own words: https://doc.qt.io/qt-6/qquickshapeprivate.html#init
    """
    #  void QQuickShapePrivate::init()
    self.uglySide.call('ritual_ZN18QQuickShapePrivate4initEv')

  def selectRendererType(self) -> QQuickShape.RendererType:
    """
    Calls Qt's 'QQuickShape::RendererType
    QQuickShapePrivate::selectRendererType()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickshapeprivate.html#selectRendererType

    Returns
    -------

    QQuickShape.RendererType
      The member standing for the number Qt gave back. For a number Qt gives
      no name it is the member without a name that
      'QQuickShape.RendererType(number)' gives.
    """
    #  QQuickShape::RendererType QQuickShapePrivate::selectRendererType()
    return QQuickShape.RendererType(self.uglySide.call(
        'ritual_ZN18QQuickShapePrivate18selectRendererTypeEv',
    ))

  def createRenderer(self) -> None:
    """
    Calls Qt's 'void QQuickShapePrivate::createRenderer()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickshapeprivate.html#createRenderer
    """
    #  void QQuickShapePrivate::createRenderer()
    self.uglySide.call('ritual_ZN18QQuickShapePrivate14createRendererEv')

  def createNode(self) -> Optional[QSGNode]:
    """
    Calls Qt's 'QSGNode *QQuickShapePrivate::createNode()'.

    Qt's own words: https://doc.qt.io/qt-6/qquickshapeprivate.html#createNode

    Returns
    -------

    Optional[QSGNode]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QSGNode *QQuickShapePrivate::createNode()
    address = self.uglySide.call(
        'ritual_ZN18QQuickShapePrivate10createNodeEv',
    )
    from ..QtQuick import QSGNode
    return QSGNode._cuteAt(address)

  def sync(self) -> None:
    """
    Calls Qt's 'void QQuickShapePrivate::sync()'.

    Qt's own words: https://doc.qt.io/qt-6/qquickshapeprivate.html#sync
    """
    #  void QQuickShapePrivate::sync()
    self.uglySide.call('ritual_ZN18QQuickShapePrivate4syncEv')

  def _q_shapePathChanged(self) -> None:
    """
    Calls Qt's 'void QQuickShapePrivate::_q_shapePathChanged()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickshapeprivate.html#_q_shapePathChanged
    """
    #  void QQuickShapePrivate::_q_shapePathChanged()
    self.uglySide.call(
        'ritual_ZN18QQuickShapePrivate19_q_shapePathChangedEv',
    )

  @overload(QQuickWindow)
  @overload(NoneType)
  def handleSceneChange(self, w: Optional[QQuickWindow]) -> None:
    """
    Calls Qt's 'void QQuickShapePrivate::handleSceneChange(QQuickWindow *w)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickshapeprivate.html#handleSceneChange

    Parameters
    ----------

    w : Optional[QQuickWindow]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QQuickShapePrivate::handleSceneChange(QQuickWindow *w)
    self.uglySide.call(
        'ritual_ZN18QQuickShapePrivate17handleSceneChangeEP12QQuickWindow',
        self._addressOf(w),
    )
