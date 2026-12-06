"""
Qt3DRender::Scene3DItem binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  Qt3DQuickScene3D/6.12.0/Qt3DQuickScene3D/private/scene3ditem_p.h, Qt
#  6.12.0. Changes made here are lost.
#
#  Qt means Qt3DRender::Scene3DItem to be private: it declares the class in a
#  header it calls private. cutienator does not care. Qt hands objects of the
#  class out all the same, and a class we are handed is a class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.keenum import Kee
from worktoy.waitaminute import TypeException

from ..cute import CuteNum, WAIT
from ..QtCore import QMetaObject, QObject, QStringList
from ..Qt3DCore import Qt3DCore
from ..QtQuick import QQuickItem
from ..Qt3DRender import Qt3DRender

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Never, Optional

  from ..QtCore import QSize
  from ..QtGui import QMouseEvent
  from ..QtQuick import QSGNode
else:
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  QMouseEvent = WAIT['QMouseEvent']
  QSGNode = WAIT['QSGNode']
  QSize = WAIT['QSize']

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class Scene3DItem(QQuickItem):
  """
  The cute side of Qt's Qt3DRender::Scene3DItem: a plain Python object
  standing in front of one C++ Qt3DRender::Scene3DItem.

  It is built on the cute 'QQuickItem', as Qt's Qt3DRender::Scene3DItem is
  built on Qt's QQuickItem, and has everything that class has.

  What exists
  -----------

  Every function of Qt's Qt3DRender::Scene3DItem that has a ritual and that
  Python can call so far, 31 names in all: 'metaObject', 'aspects', 'entity',
  'multisample', 'setItemAreaAndDevicePixelRatio', 'isHoverEnabled',
  'cameraAspectRatioMode', 'compositingMode', 'setAspects', 'setEntity',
  'setCameraAspectRatioMode', 'setHoverEnabled', 'setCompositingMode',
  'aspectsChanged', 'entityChanged', 'multisampleChanged',
  'cameraAspectRatioModeChanged', 'hoverEnabledChanged',
  'compositingModeChanged', 'applyRootEntityChange', 'requestUpdate',
  'synchronize', 'prepareQt3DFrame', 'updatePaintNode', 'setWindowSurface',
  'setCameraAspectModeHelper', 'updateCameraAspectRatio', 'mousePressEvent',
  'needsRender', 'updateWindowSurface', 'applyAspects'. None can be made from
  Python: one comes out of a function of another class that gives one back.
  The data members of Qt's Qt3DRender::Scene3DItem that Python can read are
  attributes, 14 in all: 'm_aspects', 'm_entity', 'm_aspectEngine',
  'm_aspectToDelete', 'm_lastManagerNode', 'm_multisample', 'm_dirty',
  'm_wasFrameProcessed', 'm_wasSGUpdated', 'm_camera',
  'm_cameraAspectRatioMode', 'm_compositingMode', 'm_windowConnection',
  'm_framesToRender'; see the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'void *Qt3DRender::Scene3DItem::qt_metacast(const char *a0)': one of
    Qt's own inner workings.
  - Qt's 'int Qt3DRender::Scene3DItem::qt_metacall(QMetaObject::Call a0, int
    a1, void **a2)': one of Qt's own inner workings.
  - Qt's 'Qt3DRender::Scene3DItem::~Scene3DItem()': the destructor: Python
    never removes a C++ Qt3DRender::Scene3DItem.
  - Qt's 'writes the data member QPointer<Qt3DRender::QCamera>
    Qt3DRender::Scene3DItem::m_camera': a data member of a type Python has no
    way to hand over yet.

  What has no ritual
  ------------------

  5 of the 39 functions Qt declares: 3 leans on 'Qt3DRender; 2 not a gap.

  What to expect
  --------------

  - The C++ Qt3DRender::Scene3DItem is created at the first use, not by
    'Qt3DRender::Scene3DItem(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++ Qt3DRender::Scene3DItem.
  - Qt tells when it has removed the C++ Qt3DRender::Scene3DItem. Every call
    on the cute object, and every use of it as an argument, then raises
    'RuntimeError', and nothing reaches C++.
  - Each name of Qt's Qt3DRender::Scene3DItem that has no cute function yet,
    '__init__', 'setMultisample', holds a function that raises
    'NotImplementedError', and its docstring says why.
  """

  #  The enums Qt writes inside Qt3DRender::Scene3DItem, each a class in here
  #  as in C++, and the names Qt has for the combinations of its flags enums.

  class CameraAspectRatioMode(CuteNum):
    """
    The enum 'Qt3DRender::Scene3DItem::CameraAspectRatioMode' of Qt, with the
    2 names Qt gives in it.
    """

    AutomaticAspectRatio = Kee[int](0)
    UserAspectRatio = Kee[int](1)

  class CompositingMode(CuteNum):
    """
    The enum 'Qt3DRender::Scene3DItem::CompositingMode' of Qt, with the 2
    names Qt gives in it.
    """

    FBO = Kee[int](0)
    Underlay = Kee[int](1)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'Qt3DRender::Scene3DItem'
  #  The signals Qt declares in Qt3DRender::Scene3DItem, by name; 'MetaCute'
  #  makes each a 'Signal'.
  __qt_signals__ = (
      'aspectsChanged', 'entityChanged', 'multisampleChanged',
      'cameraAspectRatioModeChanged', 'hoverEnabledChanged',
      'compositingModeChanged',
  )

  #  A C++ Qt3DRender::Scene3DItem Python makes is of a Cute++ class, in
  #  which Python can take functions over. This ritual hands one over; see
  #  'CuteMixin._takeOver'.
  __take_ritual__ = 'ritual_take_Qt3DRender_Scene3DItem'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's Qt3DRender::Scene3DItem, each read and written
  #  by rituals of its own. A member that is a value of a class is read in
  #  place: what reading it gives stands for the member itself, so a change
  #  made through it changes this object, as in C++. One that cannot be
  #  changed has no function writing it, and writing it is refused.
  m_aspects = Field()
  m_entity = Field()
  m_aspectEngine = Field()
  m_aspectToDelete = Field()
  m_lastManagerNode = Field()
  m_multisample = Field()
  m_dirty = Field()
  m_wasFrameProcessed = Field()
  m_wasSGUpdated = Field()
  m_camera = Field()
  m_cameraAspectRatioMode = Field()
  m_compositingMode = Field()
  m_windowConnection = Field()
  m_framesToRender = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_aspects.GET
  def _getM_aspects(self) -> QStringList:
    """
    Reads Qt's data member 'QStringList Qt3DRender::Scene3DItem::m_aspects'
    in place: what it gives stands for the member itself, and a change made
    through it changes this Qt3DRender::Scene3DItem. It keeps this object
    alive while it is held.
    """
    #  reads the data member QStringList Qt3DRender::Scene3DItem::m_aspects
    address = self.uglySide.call(
        'ritual_get_10Qt3DRender11Scene3DItem9m_aspects',
    )
    return QStringList._cuteInside(address, self)

  @m_entity.GET
  def _getM_entity(self) -> Optional[Qt3DCore.QEntity]:
    """
    Reads Qt's data member 'Qt3DCore::QEntity *
    Qt3DRender::Scene3DItem::m_entity'.
    """
    #  reads the data member Qt3DCore::QEntity *
    #      Qt3DRender::Scene3DItem::m_entity
    address = self.uglySide.call(
        'ritual_get_10Qt3DRender11Scene3DItem8m_entity',
    )
    return Qt3DCore.QEntity._cuteAt(address)

  @m_aspectEngine.GET
  def _getM_aspectEngine(self) -> Optional[Qt3DCore.QAspectEngine]:
    """
    Reads Qt's data member 'Qt3DCore::QAspectEngine *
    Qt3DRender::Scene3DItem::m_aspectEngine'.
    """
    #  reads the data member Qt3DCore::QAspectEngine *
    #      Qt3DRender::Scene3DItem::m_aspectEngine
    address = self.uglySide.call(
        'ritual_get_10Qt3DRender11Scene3DItem14m_aspectEngine',
    )
    return Qt3DCore.QAspectEngine._cuteAt(address)

  @m_aspectToDelete.GET
  def _getM_aspectToDelete(self) -> Optional[Qt3DCore.QAspectEngine]:
    """
    Reads Qt's data member 'Qt3DCore::QAspectEngine *
    Qt3DRender::Scene3DItem::m_aspectToDelete'.
    """
    #  reads the data member Qt3DCore::QAspectEngine *
    #      Qt3DRender::Scene3DItem::m_aspectToDelete
    address = self.uglySide.call(
        'ritual_get_10Qt3DRender11Scene3DItem16m_aspectToDelete',
    )
    return Qt3DCore.QAspectEngine._cuteAt(address)

  @m_lastManagerNode.GET
  def _getM_lastManagerNode(self) -> Optional[QSGNode]:
    """
    Reads Qt's data member 'QSGNode *
    Qt3DRender::Scene3DItem::m_lastManagerNode'.
    """
    #  reads the data member QSGNode *
    #      Qt3DRender::Scene3DItem::m_lastManagerNode
    address = self.uglySide.call(
        'ritual_get_10Qt3DRender11Scene3DItem17m_lastManagerNode',
    )
    from ..QtQuick import QSGNode
    return QSGNode._cuteAt(address)

  @m_multisample.GET
  def _getM_multisample(self) -> bool:
    """
    Reads Qt's data member 'bool Qt3DRender::Scene3DItem::m_multisample'.
    """
    #  reads the data member bool Qt3DRender::Scene3DItem::m_multisample
    return self.uglySide.call(
        'ritual_get_10Qt3DRender11Scene3DItem13m_multisample',
    )

  @m_dirty.GET
  def _getM_dirty(self) -> bool:
    """
    Reads Qt's data member 'bool Qt3DRender::Scene3DItem::m_dirty'.
    """
    #  reads the data member bool Qt3DRender::Scene3DItem::m_dirty
    return self.uglySide.call('ritual_get_10Qt3DRender11Scene3DItem7m_dirty')

  @m_wasFrameProcessed.GET
  def _getM_wasFrameProcessed(self) -> bool:
    """
    Reads Qt's data member 'bool
    Qt3DRender::Scene3DItem::m_wasFrameProcessed'.
    """
    #  reads the data member bool
    #      Qt3DRender::Scene3DItem::m_wasFrameProcessed
    return self.uglySide.call(
        'ritual_get_10Qt3DRender11Scene3DItem19m_wasFrameProcessed',
    )

  @m_wasSGUpdated.GET
  def _getM_wasSGUpdated(self) -> bool:
    """
    Reads Qt's data member 'bool Qt3DRender::Scene3DItem::m_wasSGUpdated'.
    """
    #  reads the data member bool Qt3DRender::Scene3DItem::m_wasSGUpdated
    return self.uglySide.call(
        'ritual_get_10Qt3DRender11Scene3DItem14m_wasSGUpdated',
    )

  @m_camera.GET
  def _getM_camera(self) -> Optional[Qt3DRender.QCamera]:
    """
    Reads Qt's data member 'QPointer<Qt3DRender::QCamera>
    Qt3DRender::Scene3DItem::m_camera'.
    """
    #  reads the data member QPointer<Qt3DRender::QCamera>
    #      Qt3DRender::Scene3DItem::m_camera
    address = self.uglySide.call(
        'ritual_get_10Qt3DRender11Scene3DItem8m_camera',
    )
    return Qt3DRender.QCamera._cuteAt(address)

  @m_cameraAspectRatioMode.GET
  def _getM_cameraAspectRatioMode(self) -> CameraAspectRatioMode:
    """
    Reads Qt's data member 'Qt3DRender::Scene3DItem::CameraAspectRatioMode
    Qt3DRender::Scene3DItem::m_cameraAspectRatioMode'.
    """
    #  reads the data member CameraAspectRatioMode
    #      Qt3DRender::Scene3DItem::m_cameraAspectRatioMode
    return Scene3DItem.CameraAspectRatioMode(self.uglySide.call(
        'ritual_get_10Qt3DRender11Scene3DItem23m_cameraAspectRatioMode',
    ))

  @m_compositingMode.GET
  def _getM_compositingMode(self) -> CompositingMode:
    """
    Reads Qt's data member 'Qt3DRender::Scene3DItem::CompositingMode
    Qt3DRender::Scene3DItem::m_compositingMode'.
    """
    #  reads the data member CompositingMode
    #      Qt3DRender::Scene3DItem::m_compositingMode
    return Scene3DItem.CompositingMode(self.uglySide.call(
        'ritual_get_10Qt3DRender11Scene3DItem17m_compositingMode',
    ))

  @m_windowConnection.GET
  def _getM_windowConnection(self) -> QMetaObject.Connection:
    """
    Reads Qt's data member 'QMetaObject::Connection
    Qt3DRender::Scene3DItem::m_windowConnection' in place: what it gives
    stands for the member itself, and a change made through it changes this
    Qt3DRender::Scene3DItem. It keeps this object alive while it is held.
    """
    #  reads the data member QMetaObject::Connection
    #      Qt3DRender::Scene3DItem::m_windowConnection
    address = self.uglySide.call(
        'ritual_get_10Qt3DRender11Scene3DItem18m_windowConnection',
    )
    return QMetaObject.Connection._cuteInside(address, self)

  @m_framesToRender.GET
  def _getM_framesToRender(self) -> int:
    """
    Reads Qt's data member 'qint8 Qt3DRender::Scene3DItem::m_framesToRender'.
    """
    #  reads the data member qint8 Qt3DRender::Scene3DItem::m_framesToRender
    return self.uglySide.call(
        'ritual_get_10Qt3DRender11Scene3DItem16m_framesToRender',
    )

  def metaObject(self) -> Optional[QMetaObject]:
    """
    Calls Qt's 'const QMetaObject *Qt3DRender::Scene3DItem::metaObject()
    const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3drender-scene3ditem.html#metaObject

    Returns
    -------

    Optional[QMetaObject]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  const QMetaObject *Qt3DRender::Scene3DItem::metaObject() const
    address = self.uglySide.call(
        'ritual_ZNK10Qt3DRender11Scene3DItem10metaObjectEv',
    )
    return QMetaObject._cuteAt(address)

  def aspects(self) -> QStringList:
    """
    Calls Qt's 'QStringList Qt3DRender::Scene3DItem::aspects() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3drender-scene3ditem.html#aspects

    Returns
    -------

    QStringList
      A new cute list around the copy Qt gave back. Python owns it.
    """
    #  QStringList Qt3DRender::Scene3DItem::aspects() const
    address = self.uglySide.call(
        'ritual_ZNK10Qt3DRender11Scene3DItem7aspectsEv',
    )
    return QStringList._cuteOwning(address)

  def entity(self) -> Optional[Qt3DCore.QEntity]:
    """
    Calls Qt's 'Qt3DCore::QEntity *Qt3DRender::Scene3DItem::entity() const'.

    Qt's own words: https://doc.qt.io/qt-6/qt3drender-scene3ditem.html#entity

    Returns
    -------

    Optional[Qt3DCore.QEntity]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  Qt3DCore::QEntity *Qt3DRender::Scene3DItem::entity() const
    address = self.uglySide.call(
        'ritual_ZNK10Qt3DRender11Scene3DItem6entityEv',
    )
    return Qt3DCore.QEntity._cuteAt(address)

  def multisample(self) -> bool:
    """
    Calls Qt's 'bool Qt3DRender::Scene3DItem::multisample() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3drender-scene3ditem.html#multisample
    """
    #  bool Qt3DRender::Scene3DItem::multisample() const
    return self.uglySide.call(
        'ritual_ZNK10Qt3DRender11Scene3DItem11multisampleEv',
    )

  def isHoverEnabled(self) -> bool:
    """
    Calls Qt's 'bool Qt3DRender::Scene3DItem::isHoverEnabled() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3drender-scene3ditem.html#isHoverEnabled
    """
    #  bool Qt3DRender::Scene3DItem::isHoverEnabled() const
    return self.uglySide.call(
        'ritual_ZNK10Qt3DRender11Scene3DItem14isHoverEnabledEv',
    )

  def cameraAspectRatioMode(self) -> CameraAspectRatioMode:
    """
    Calls Qt's 'CameraAspectRatioMode
    Qt3DRender::Scene3DItem::cameraAspectRatioMode() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3drender-scene3ditem.html#cameraAspectRatioMode

    Returns
    -------

    CameraAspectRatioMode
      The member standing for the number Qt gave back. For a number Qt gives
      no name it is the member without a name that
      'CameraAspectRatioMode(number)' gives.
    """
    #  CameraAspectRatioMode Qt3DRender::Scene3DItem::cameraAspectRatioMode()
    #      const
    return Scene3DItem.CameraAspectRatioMode(self.uglySide.call(
        'ritual_ZNK10Qt3DRender11Scene3DItem21cameraAspectRatioModeEv',
    ))

  def compositingMode(self) -> CompositingMode:
    """
    Calls Qt's 'CompositingMode Qt3DRender::Scene3DItem::compositingMode()
    const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3drender-scene3ditem.html#compositingMode

    Returns
    -------

    CompositingMode
      The member standing for the number Qt gave back. For a number Qt gives
      no name it is the member without a name that 'CompositingMode(number)'
      gives.
    """
    #  CompositingMode Qt3DRender::Scene3DItem::compositingMode() const
    return Scene3DItem.CompositingMode(self.uglySide.call(
        'ritual_ZNK10Qt3DRender11Scene3DItem15compositingModeEv',
    ))

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_aspects.SET
  def _setM_aspects(self, value: QStringList) -> None:
    """
    Writes Qt's data member 'QStringList Qt3DRender::Scene3DItem::m_aspects'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if isinstance(value, (list, tuple)):
      value = QStringList(value)
    if not isinstance(value, QStringList):
      raise TypeException('m_aspects', value, QStringList)
    #  writes the data member QStringList Qt3DRender::Scene3DItem::m_aspects
    self.uglySide.call(
        'ritual_set_10Qt3DRender11Scene3DItem9m_aspects',
        self._valueOf(value),
    )

  @m_entity.SET
  def _setM_entity(self, value: Qt3DCore.QEntity) -> None:
    """
    Writes Qt's data member 'Qt3DCore::QEntity *
    Qt3DRender::Scene3DItem::m_entity'. Anything but what the member holds is
    refused with 'TypeException'.
    """
    if not isinstance(value, (Qt3DCore.QEntity, NoneType)):
      raise TypeException('m_entity', value, Qt3DCore.QEntity, NoneType)
    #  writes the data member Qt3DCore::QEntity *
    #      Qt3DRender::Scene3DItem::m_entity
    self.uglySide.call(
        'ritual_set_10Qt3DRender11Scene3DItem8m_entity',
        self._addressOf(value),
    )

  @m_aspectEngine.SET
  def _setM_aspectEngine(self, value: Qt3DCore.QAspectEngine) -> None:
    """
    Writes Qt's data member 'Qt3DCore::QAspectEngine *
    Qt3DRender::Scene3DItem::m_aspectEngine'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    if not isinstance(value, (Qt3DCore.QAspectEngine, NoneType)):
      raise TypeException(
          'm_aspectEngine', value, Qt3DCore.QAspectEngine, NoneType)
    #  writes the data member Qt3DCore::QAspectEngine *
    #      Qt3DRender::Scene3DItem::m_aspectEngine
    self.uglySide.call(
        'ritual_set_10Qt3DRender11Scene3DItem14m_aspectEngine',
        self._addressOf(value),
    )

  @m_aspectToDelete.SET
  def _setM_aspectToDelete(self, value: Qt3DCore.QAspectEngine) -> None:
    """
    Writes Qt's data member 'Qt3DCore::QAspectEngine *
    Qt3DRender::Scene3DItem::m_aspectToDelete'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    if not isinstance(value, (Qt3DCore.QAspectEngine, NoneType)):
      raise TypeException(
          'm_aspectToDelete', value, Qt3DCore.QAspectEngine, NoneType)
    #  writes the data member Qt3DCore::QAspectEngine *
    #      Qt3DRender::Scene3DItem::m_aspectToDelete
    self.uglySide.call(
        'ritual_set_10Qt3DRender11Scene3DItem16m_aspectToDelete',
        self._addressOf(value),
    )

  @m_lastManagerNode.SET
  def _setM_lastManagerNode(self, value: QSGNode) -> None:
    """
    Writes Qt's data member 'QSGNode *
    Qt3DRender::Scene3DItem::m_lastManagerNode'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    from ..QtQuick import QSGNode
    if not isinstance(value, (QSGNode, NoneType)):
      raise TypeException('m_lastManagerNode', value, QSGNode, NoneType)
    #  writes the data member QSGNode *
    #      Qt3DRender::Scene3DItem::m_lastManagerNode
    self.uglySide.call(
        'ritual_set_10Qt3DRender11Scene3DItem17m_lastManagerNode',
        self._addressOf(value, 'QSGNode'),
    )

  @m_multisample.SET
  def _setM_multisample(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool Qt3DRender::Scene3DItem::m_multisample'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('m_multisample', value, bool)
    #  writes the data member bool Qt3DRender::Scene3DItem::m_multisample
    self.uglySide.call(
        'ritual_set_10Qt3DRender11Scene3DItem13m_multisample', value,
    )

  @m_dirty.SET
  def _setM_dirty(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool Qt3DRender::Scene3DItem::m_dirty'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('m_dirty', value, bool)
    #  writes the data member bool Qt3DRender::Scene3DItem::m_dirty
    self.uglySide.call('ritual_set_10Qt3DRender11Scene3DItem7m_dirty', value)

  @m_wasFrameProcessed.SET
  def _setM_wasFrameProcessed(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool
    Qt3DRender::Scene3DItem::m_wasFrameProcessed'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('m_wasFrameProcessed', value, bool)
    #  writes the data member bool
    #      Qt3DRender::Scene3DItem::m_wasFrameProcessed
    self.uglySide.call(
        'ritual_set_10Qt3DRender11Scene3DItem19m_wasFrameProcessed', value,
    )

  @m_wasSGUpdated.SET
  def _setM_wasSGUpdated(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool Qt3DRender::Scene3DItem::m_wasSGUpdated'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('m_wasSGUpdated', value, bool)
    #  writes the data member bool Qt3DRender::Scene3DItem::m_wasSGUpdated
    self.uglySide.call(
        'ritual_set_10Qt3DRender11Scene3DItem14m_wasSGUpdated', value,
    )

  @m_cameraAspectRatioMode.SET
  def _setM_cameraAspectRatioMode(
      self,
      value: CameraAspectRatioMode,
  ) -> None:
    """
    Writes Qt's data member 'Qt3DRender::Scene3DItem::CameraAspectRatioMode
    Qt3DRender::Scene3DItem::m_cameraAspectRatioMode'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, Scene3DItem.CameraAspectRatioMode):
      raise TypeException(
          'm_cameraAspectRatioMode', value, Scene3DItem.CameraAspectRatioMode)
    #  writes the data member CameraAspectRatioMode
    #      Qt3DRender::Scene3DItem::m_cameraAspectRatioMode
    self.uglySide.call(
        'ritual_set_10Qt3DRender11Scene3DItem23m_cameraAspectRatioMode',
        value.value,
    )

  @m_compositingMode.SET
  def _setM_compositingMode(self, value: CompositingMode) -> None:
    """
    Writes Qt's data member 'Qt3DRender::Scene3DItem::CompositingMode
    Qt3DRender::Scene3DItem::m_compositingMode'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    if not isinstance(value, Scene3DItem.CompositingMode):
      raise TypeException(
          'm_compositingMode', value, Scene3DItem.CompositingMode)
    #  writes the data member CompositingMode
    #      Qt3DRender::Scene3DItem::m_compositingMode
    self.uglySide.call(
        'ritual_set_10Qt3DRender11Scene3DItem17m_compositingMode',
        value.value,
    )

  @m_windowConnection.SET
  def _setM_windowConnection(self, value: QMetaObject.Connection) -> None:
    """
    Writes Qt's data member 'QMetaObject::Connection
    Qt3DRender::Scene3DItem::m_windowConnection'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, QMetaObject.Connection):
      raise TypeException(
          'm_windowConnection', value, QMetaObject.Connection)
    #  writes the data member QMetaObject::Connection
    #      Qt3DRender::Scene3DItem::m_windowConnection
    self.uglySide.call(
        'ritual_set_10Qt3DRender11Scene3DItem18m_windowConnection',
        self._valueOf(value),
    )

  @m_framesToRender.SET
  def _setM_framesToRender(self, value: int) -> None:
    """
    Writes Qt's data member 'qint8
    Qt3DRender::Scene3DItem::m_framesToRender'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('m_framesToRender', value, int)
    #  writes the data member qint8 Qt3DRender::Scene3DItem::m_framesToRender
    self.uglySide.call(
        'ritual_set_10Qt3DRender11Scene3DItem16m_framesToRender', value,
    )

  @overload(QSize, float)
  def setItemAreaAndDevicePixelRatio(
      self,
      area: QSize,
      devicePixelRatio: float,
  ) -> None:
    """
    Calls Qt's 'void
    Qt3DRender::Scene3DItem::setItemAreaAndDevicePixelRatio(QSize area, qreal
    devicePixelRatio)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3drender-scene3ditem.html

    Parameters
    ----------

    area : QSize
      Passed on as a value: Qt reads the C++ QSize, which stays Python's own.

    devicePixelRatio : float
      Passed on as it is.
    """
    #  void Qt3DRender::Scene3DItem::setItemAreaAndDevicePixelRatio(QSize
    #      area, qreal devicePixelRatio)
    self.uglySide.call(
        'ritual_ZN10Qt3DRender11Scene3DItem30setItemAreaAndDevicePixelRatio'
        'E5QSized',
        self._valueOf(area), devicePixelRatio,
    )

  @overload(QStringList)
  def setAspects(self, aspects: QStringList) -> None:
    """
    Calls Qt's 'void Qt3DRender::Scene3DItem::setAspects(const QStringList
    &aspects)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3drender-scene3ditem.html#setAspects

    Parameters
    ----------

    aspects : QStringList
      Passed on as a list of Qt: Qt reads the C++ list, which stays Python's
      own. A list or tuple of Python is made into one first, and refused when
      an element does not fit.
    """
    #  void Qt3DRender::Scene3DItem::setAspects(const QStringList &aspects)
    self.uglySide.call(
        'ritual_ZN10Qt3DRender11Scene3DItem10setAspectsERK5QListI7QStringE',
        self._valueOf(aspects),
    )

  @overload(WAIT['Qt3DCore.QEntity'])
  @overload(NoneType)
  def setEntity(self, entity: Optional[Qt3DCore.QEntity]) -> None:
    """
    Calls Qt's 'void Qt3DRender::Scene3DItem::setEntity(Qt3DCore::QEntity
    *entity)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3drender-scene3ditem.html#setEntity

    Parameters
    ----------

    entity : Optional[Qt3DCore.QEntity]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void Qt3DRender::Scene3DItem::setEntity(Qt3DCore::QEntity *entity)
    self.uglySide.call(
        'ritual_ZN10Qt3DRender11Scene3DItem9setEntityEPN8Qt3DCore7QEntityE',
        self._addressOf(entity),
    )

  @overload(CameraAspectRatioMode)
  def setCameraAspectRatioMode(self, mode: CameraAspectRatioMode) -> None:
    """
    Calls Qt's 'void
    Qt3DRender::Scene3DItem::setCameraAspectRatioMode(CameraAspectRatioMode
    mode)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3drender-scene3ditem.html

    Parameters
    ----------

    mode : CameraAspectRatioMode
      Passed on as its number.
    """
    #  void Qt3DRender::Scene3DItem::setCameraAspectRatioMode(
    #      CameraAspectRatioMode mode)
    self.uglySide.call(
        'ritual_ZN10Qt3DRender11Scene3DItem24setCameraAspectRatioModeENS0_2'
        '1CameraAspectRatioModeE',
        mode.value,
    )

  @overload(bool)
  def setHoverEnabled(self, enabled: bool) -> None:
    """
    Calls Qt's 'void Qt3DRender::Scene3DItem::setHoverEnabled(bool enabled)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3drender-scene3ditem.html#setHoverEnabled

    Parameters
    ----------

    enabled : bool
      Passed on as it is.
    """
    #  void Qt3DRender::Scene3DItem::setHoverEnabled(bool enabled)
    self.uglySide.call(
        'ritual_ZN10Qt3DRender11Scene3DItem15setHoverEnabledEb', enabled,
    )

  @overload(CompositingMode)
  def setCompositingMode(self, mode: CompositingMode) -> None:
    """
    Calls Qt's 'void
    Qt3DRender::Scene3DItem::setCompositingMode(CompositingMode mode)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3drender-scene3ditem.html#setCompositingMode

    Parameters
    ----------

    mode : CompositingMode
      Passed on as its number.
    """
    #  void Qt3DRender::Scene3DItem::setCompositingMode(CompositingMode mode)
    self.uglySide.call(
        'ritual_ZN10Qt3DRender11Scene3DItem18setCompositingModeENS0_15Compo'
        'sitingModeE',
        mode.value,
    )

  @overload(QObject)
  @overload(NoneType)
  def setWindowSurface(self, rootObject: Optional[QObject]) -> None:
    """
    Calls Qt's 'void Qt3DRender::Scene3DItem::setWindowSurface(QObject
    *rootObject)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3drender-scene3ditem.html#setWindowSurface

    Parameters
    ----------

    rootObject : Optional[QObject]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void Qt3DRender::Scene3DItem::setWindowSurface(QObject *rootObject)
    self.uglySide.call(
        'ritual_ZN10Qt3DRender11Scene3DItem16setWindowSurfaceEP7QObject',
        self._addressOf(rootObject, 'QObject'),
    )

  def setCameraAspectModeHelper(self) -> None:
    """
    Calls Qt's 'void Qt3DRender::Scene3DItem::setCameraAspectModeHelper()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3drender-scene3ditem.html
    """
    #  void Qt3DRender::Scene3DItem::setCameraAspectModeHelper()
    self.uglySide.call(
        'ritual_ZN10Qt3DRender11Scene3DItem25setCameraAspectModeHelperEv',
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
    Qt's 'Qt3DRender::Scene3DItem::Scene3DItem(QQuickItem *parent)': leans on
    'Qt3DRender::Scene3DItem::qt_metacall(QMetaObject::Call, int, void**)',
    which Qt's source does not mark for use from outside Qt and has no code
    for that could be taken.
    """
    raise NotImplementedError(
        "'Qt3DRender.Scene3DItem.__init__' has no cute function yet. Qt's "
        "'Qt3DRender::Scene3DItem::Scene3DItem(QQuickItem *parent)': leans "
        "on 'Qt3DRender::Scene3DItem::qt_metacall(QMetaObject::Call, int, "
        "void**)', which Qt's source does not mark for use from outside Qt "
        "and has no code for that could be taken.")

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

  def aspectsChanged(self) -> None:
    """
    Calls Qt's 'void Qt3DRender::Scene3DItem::aspectsChanged()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3drender-scene3ditem.html#aspectsChanged
    """
    #  void Qt3DRender::Scene3DItem::aspectsChanged()
    self.uglySide.call(
        'ritual_ZN10Qt3DRender11Scene3DItem14aspectsChangedEv',
    )

  def entityChanged(self) -> None:
    """
    Calls Qt's 'void Qt3DRender::Scene3DItem::entityChanged()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3drender-scene3ditem.html#entityChanged
    """
    #  void Qt3DRender::Scene3DItem::entityChanged()
    self.uglySide.call('ritual_ZN10Qt3DRender11Scene3DItem13entityChangedEv')

  def multisampleChanged(self) -> None:
    """
    Calls Qt's 'void Qt3DRender::Scene3DItem::multisampleChanged()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3drender-scene3ditem.html#multisampleChanged
    """
    #  void Qt3DRender::Scene3DItem::multisampleChanged()
    self.uglySide.call(
        'ritual_ZN10Qt3DRender11Scene3DItem18multisampleChangedEv',
    )

  @overload(CameraAspectRatioMode)
  def cameraAspectRatioModeChanged(
      self,
      mode: CameraAspectRatioMode,
  ) -> None:
    """
    Calls Qt's 'void Qt3DRender::Scene3DItem::cameraAspectRatioModeChanged(
    CameraAspectRatioMode mode)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3drender-scene3ditem.html

    Parameters
    ----------

    mode : CameraAspectRatioMode
      Passed on as its number.
    """
    #  void Qt3DRender::Scene3DItem::cameraAspectRatioModeChanged(
    #      CameraAspectRatioMode mode)
    self.uglySide.call(
        'ritual_ZN10Qt3DRender11Scene3DItem28cameraAspectRatioModeChangedEN'
        'S0_21CameraAspectRatioModeE',
        mode.value,
    )

  def hoverEnabledChanged(self) -> None:
    """
    Calls Qt's 'void Qt3DRender::Scene3DItem::hoverEnabledChanged()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3drender-scene3ditem.html#hoverEnabledChanged
    """
    #  void Qt3DRender::Scene3DItem::hoverEnabledChanged()
    self.uglySide.call(
        'ritual_ZN10Qt3DRender11Scene3DItem19hoverEnabledChangedEv',
    )

  def compositingModeChanged(self) -> None:
    """
    Calls Qt's 'void Qt3DRender::Scene3DItem::compositingModeChanged()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3drender-scene3ditem.html#compositingModeChanged
    """
    #  void Qt3DRender::Scene3DItem::compositingModeChanged()
    self.uglySide.call(
        'ritual_ZN10Qt3DRender11Scene3DItem22compositingModeChangedEv',
    )

  def applyRootEntityChange(self) -> None:
    """
    Calls Qt's 'void Qt3DRender::Scene3DItem::applyRootEntityChange()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3drender-scene3ditem.html#applyRootEntityChange
    """
    #  void Qt3DRender::Scene3DItem::applyRootEntityChange()
    self.uglySide.call(
        'ritual_ZN10Qt3DRender11Scene3DItem21applyRootEntityChangeEv',
    )

  def requestUpdate(self) -> None:
    """
    Calls Qt's 'void Qt3DRender::Scene3DItem::requestUpdate()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3drender-scene3ditem.html#requestUpdate
    """
    #  void Qt3DRender::Scene3DItem::requestUpdate()
    self.uglySide.call('ritual_ZN10Qt3DRender11Scene3DItem13requestUpdateEv')

  def synchronize(self) -> None:
    """
    Calls Qt's 'void Qt3DRender::Scene3DItem::synchronize()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3drender-scene3ditem.html#synchronize
    """
    #  void Qt3DRender::Scene3DItem::synchronize()
    self.uglySide.call('ritual_ZN10Qt3DRender11Scene3DItem11synchronizeEv')

  def prepareQt3DFrame(self) -> bool:
    """
    Calls Qt's 'bool Qt3DRender::Scene3DItem::prepareQt3DFrame()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3drender-scene3ditem.html#prepareQt3DFrame
    """
    #  bool Qt3DRender::Scene3DItem::prepareQt3DFrame()
    return self.uglySide.call(
        'ritual_ZN10Qt3DRender11Scene3DItem16prepareQt3DFrameEv',
    )

  @overload(QSGNode, QQuickItem.UpdatePaintNodeData)
  @overload(QSGNode, NoneType)
  @overload(NoneType, QQuickItem.UpdatePaintNodeData)
  @overload(NoneType, NoneType)
  def updatePaintNode(
      self,
      node: Optional[QSGNode],
      nodeData: Optional[QQuickItem.UpdatePaintNodeData],
  ) -> Optional[QSGNode]:
    """
    Calls Qt's 'QSGNode *Qt3DRender::Scene3DItem::updatePaintNode(QSGNode
    *node, UpdatePaintNodeData *nodeData)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3drender-scene3ditem.html#updatePaintNode

    Parameters
    ----------

    node : Optional[QSGNode]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    nodeData : Optional[QQuickItem.UpdatePaintNodeData]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    Returns
    -------

    Optional[QSGNode]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QSGNode *Qt3DRender::Scene3DItem::updatePaintNode(QSGNode *node,
    #      UpdatePaintNodeData *nodeData)
    address = self.uglySide.call(
        'ritual_ZN10Qt3DRender11Scene3DItem15updatePaintNodeEP7QSGNodePN10Q'
        'QuickItem19UpdatePaintNodeDataE',
        self._addressOf(node, 'QSGNode'), self._addressOf(nodeData),
    )
    from ..QtQuick import QSGNode
    return QSGNode._cuteAt(address)

  def updateCameraAspectRatio(self) -> None:
    """
    Calls Qt's 'void Qt3DRender::Scene3DItem::updateCameraAspectRatio()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3drender-scene3ditem.html
    """
    #  void Qt3DRender::Scene3DItem::updateCameraAspectRatio()
    self.uglySide.call(
        'ritual_ZN10Qt3DRender11Scene3DItem23updateCameraAspectRatioEv',
    )

  @overload(QMouseEvent)
  @overload(NoneType)
  def mousePressEvent(self, event: Optional[QMouseEvent]) -> None:
    """
    Calls Qt's 'void Qt3DRender::Scene3DItem::mousePressEvent(QMouseEvent
    *event)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3drender-scene3ditem.html#mousePressEvent

    Parameters
    ----------

    event : Optional[QMouseEvent]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void Qt3DRender::Scene3DItem::mousePressEvent(QMouseEvent *event)
    ritual = (
        'ritual_ZN10Qt3DRender11Scene3DItem15mousePressEventEP11QMouseEvent')
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZN10Qt3DRender11Scene3DItem15mousePressEventEP11QMous'
          'eEvent')
    self.uglySide.call(ritual, self._addressOf(event))

  @overload(WAIT['Qt3DRender.QRenderAspect'])
  @overload(NoneType)
  def needsRender(
      self,
      renderAspect: Optional[Qt3DRender.QRenderAspect],
  ) -> bool:
    """
    Calls Qt's 'bool Qt3DRender::Scene3DItem::needsRender(QRenderAspect
    *renderAspect)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3drender-scene3ditem.html#needsRender

    Parameters
    ----------

    renderAspect : Optional[Qt3DRender.QRenderAspect]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  bool Qt3DRender::Scene3DItem::needsRender(QRenderAspect *renderAspect)
    return self.uglySide.call(
        'ritual_ZN10Qt3DRender11Scene3DItem11needsRenderEPNS_13QRenderAspec'
        'tE',
        self._addressOf(renderAspect),
    )

  def updateWindowSurface(self) -> None:
    """
    Calls Qt's 'void Qt3DRender::Scene3DItem::updateWindowSurface()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3drender-scene3ditem.html#updateWindowSurface
    """
    #  void Qt3DRender::Scene3DItem::updateWindowSurface()
    self.uglySide.call(
        'ritual_ZN10Qt3DRender11Scene3DItem19updateWindowSurfaceEv',
    )

  def applyAspects(self) -> None:
    """
    Calls Qt's 'void Qt3DRender::Scene3DItem::applyAspects()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3drender-scene3ditem.html#applyAspects
    """
    #  void Qt3DRender::Scene3DItem::applyAspects()
    self.uglySide.call('ritual_ZN10Qt3DRender11Scene3DItem12applyAspectsEv')

  @staticmethod
  def setMultisample(*__, **_) -> Never:
    """
    Qt's 'void Qt3DRender::Scene3DItem::setMultisample(bool enable)': leans
    on 'Qt3DRender::Scene3DItem::multisampleChanged()', which Qt's source
    does not mark for use from outside Qt and has no code for that could be
    taken.
    """
    raise NotImplementedError(
        "'Qt3DRender.Scene3DItem.setMultisample' has no cute function yet. "
        "Qt's 'void Qt3DRender::Scene3DItem::setMultisample(bool enable)': "
        "leans on 'Qt3DRender::Scene3DItem::multisampleChanged()', which "
        "Qt's source does not mark for use from outside Qt and has no code "
        "for that could be taken.")
