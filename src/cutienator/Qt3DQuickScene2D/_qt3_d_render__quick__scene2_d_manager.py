"""
Qt3DRender::Quick::Scene2DManager binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  Qt3DQuickScene2D/6.12.0/Qt3DQuickScene2D/private/scene2dmanager_p.h, Qt
#  6.12.0. Changes made here are lost.
#
#  Qt means Qt3DRender::Quick::Scene2DManager to be private: it declares the
#  class in a header it calls private. cutienator does not care. Qt hands
#  objects of the class out all the same, and a class we are handed is a
#  class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.waitaminute import TypeException

from ..cute import WAIT
from ..QtCore import QObject
from . import Qt3DRender

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Never, Optional

  from ..QtCore import QEvent, QMetaObject
  from ..QtQuick import QQuickItem
else:
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  QEvent = WAIT['QEvent']
  QQuickItem = WAIT['QQuickItem']

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class Scene2DManager(QObject):
  """
  The cute side of Qt's Qt3DRender::Quick::Scene2DManager: a plain Python
  object standing in front of one C++ Qt3DRender::Quick::Scene2DManager.

  It is built on the cute 'QObject', as Qt's
  Qt3DRender::Quick::Scene2DManager is built on Qt's QObject, and has
  everything that class has.

  What exists
  -----------

  Every function of Qt's Qt3DRender::Quick::Scene2DManager that has a ritual
  and that Python can call so far, 10 names in all: 'metaObject',
  'requestRender', 'requestRenderSync', 'doRenderSync', 'startIfInitialized',
  'stopAndClean', 'updateSizes', 'setItem', 'event', 'cleanup'. None can be
  made from Python: one comes out of a function of another class that gives
  one back. The data members of Qt's Qt3DRender::Quick::Scene2DManager that
  Python can read are attributes, 11 in all: 'm_rootItem', 'm_item',
  'm_priv', 'm_sharedObject', 'm_id', 'm_renderPolicy', 'm_requested',
  'm_initialized', 'm_renderSyncRequested', 'm_backendInitialized',
  'm_mouseEnabled'; see the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'void *Qt3DRender::Quick::Scene2DManager::qt_metacast(const char
    *a0)': one of Qt's own inner workings.
  - Qt's 'int
    Qt3DRender::Quick::Scene2DManager::qt_metacall(QMetaObject::Call a0, int
    a1, void **a2)': one of Qt's own inner workings.
  - Qt's 'Qt3DRender::Quick::Scene2DManager::~Scene2DManager()': the
    destructor: Python never removes a C++ Qt3DRender::Quick::Scene2DManager.
  - Qt's 'writes the data member QSharedPointer<Scene2DSharedObject>
    Qt3DRender::Quick::Scene2DManager::m_sharedObject': a data member of a
    type Python has no way to hand over yet.

  What has no ritual
  ------------------

  4 of the 17 functions Qt declares: 2 not a gap; 2 leans on 'Qt3DRender.

  What to expect
  --------------

  - The C++ Qt3DRender::Quick::Scene2DManager is created at the first use,
    not by 'Qt3DRender::Quick::Scene2DManager(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++ Qt3DRender::Quick::Scene2DManager.
  - Qt tells when it has removed the C++ Qt3DRender::Quick::Scene2DManager.
    Every call on the cute object, and every use of it as an argument, then
    raises 'RuntimeError', and nothing reaches C++.
  - Each name of Qt's Qt3DRender::Quick::Scene2DManager that has no cute
    function yet, '__init__', holds a function that raises
    'NotImplementedError', and its docstring says why.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'Qt3DRender::Quick::Scene2DManager'

  #  A C++ Qt3DRender::Quick::Scene2DManager Python makes is of a Cute++
  #  class, in which Python can take functions over. This ritual hands one
  #  over; see 'CuteMixin._takeOver'.
  __take_ritual__ = 'ritual_take_Qt3DRender_Quick_Scene2DManager'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's Qt3DRender::Quick::Scene2DManager, each read
  #  and written by rituals of its own. A member that is a value of a class
  #  is read in place: what reading it gives stands for the member itself, so
  #  a change made through it changes this object, as in C++. One that cannot
  #  be changed has no function writing it, and writing it is refused.
  m_rootItem = Field()
  m_item = Field()
  m_priv = Field()
  m_sharedObject = Field()
  m_id = Field()
  m_renderPolicy = Field()
  m_requested = Field()
  m_initialized = Field()
  m_renderSyncRequested = Field()
  m_backendInitialized = Field()
  m_mouseEnabled = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_rootItem.GET
  def _getM_rootItem(self) -> Optional[QQuickItem]:
    """
    Reads Qt's data member 'QQuickItem *
    Qt3DRender::Quick::Scene2DManager::m_rootItem'.
    """
    #  reads the data member QQuickItem *
    #      Qt3DRender::Quick::Scene2DManager::m_rootItem
    address = self.uglySide.call(
        'ritual_get_10Qt3DRender5Quick14Scene2DManager10m_rootItem',
    )
    from ..QtQuick import QQuickItem
    return QQuickItem._cuteAt(address)

  @m_item.GET
  def _getM_item(self) -> Optional[QQuickItem]:
    """
    Reads Qt's data member 'QQuickItem *
    Qt3DRender::Quick::Scene2DManager::m_item'.
    """
    #  reads the data member QQuickItem *
    #      Qt3DRender::Quick::Scene2DManager::m_item
    address = self.uglySide.call(
        'ritual_get_10Qt3DRender5Quick14Scene2DManager6m_item',
    )
    from ..QtQuick import QQuickItem
    return QQuickItem._cuteAt(address)

  @m_priv.GET
  def _getM_priv(self) -> Optional[Qt3DRender.Quick.QScene2DPrivate]:
    """
    Reads Qt's data member 'Qt3DRender::Quick::QScene2DPrivate *
    Qt3DRender::Quick::Scene2DManager::m_priv'.
    """
    #  reads the data member QScene2DPrivate *
    #      Qt3DRender::Quick::Scene2DManager::m_priv
    address = self.uglySide.call(
        'ritual_get_10Qt3DRender5Quick14Scene2DManager6m_priv',
    )
    return Qt3DRender.Quick.QScene2DPrivate._cuteAt(address)

  @m_sharedObject.GET
  def _getM_sharedObject(
      self,
  ) -> Optional[Qt3DRender.Quick.Scene2DSharedObject]:
    """
    Reads Qt's data member
    'QSharedPointer<Qt3DRender::Quick::Scene2DSharedObject>
    Qt3DRender::Quick::Scene2DManager::m_sharedObject'.
    """
    #  reads the data member QSharedPointer<Scene2DSharedObject>
    #      Qt3DRender::Quick::Scene2DManager::m_sharedObject
    address = self.uglySide.call(
        'ritual_get_10Qt3DRender5Quick14Scene2DManager14m_sharedObject',
    )
    return Qt3DRender.Quick.Scene2DSharedObject._cuteShared(
        address,
        'Qt3DQuickScene2D',
        (
            'Qt3DRender_Quick_Scene2DManager__qsp_Qt3DRender_Quick_Scene2D'
            'SharedObject'))

  @m_id.GET
  def _getM_id(self) -> Qt3DCore.QNodeId:
    """
    Reads Qt's data member 'Qt3DCore::QNodeId
    Qt3DRender::Quick::Scene2DManager::m_id' in place: what it gives stands
    for the member itself, and a change made through it changes this
    Qt3DRender::Quick::Scene2DManager. It keeps this object alive while it is
    held.
    """
    #  reads the data member Qt3DCore::QNodeId
    #      Qt3DRender::Quick::Scene2DManager::m_id
    address = self.uglySide.call(
        'ritual_get_10Qt3DRender5Quick14Scene2DManager4m_id',
    )
    return Qt3DCore.QNodeId._cuteInside(address, self)

  @m_renderPolicy.GET
  def _getM_renderPolicy(self) -> Qt3DRender.Quick.QScene2D.RenderPolicy:
    """
    Reads Qt's data member 'Qt3DRender::Quick::QScene2D::RenderPolicy
    Qt3DRender::Quick::Scene2DManager::m_renderPolicy'.
    """
    #  reads the data member QScene2D::RenderPolicy
    #      Qt3DRender::Quick::Scene2DManager::m_renderPolicy
    return Qt3DRender.Quick.QScene2D.RenderPolicy(self.uglySide.call(
        'ritual_get_10Qt3DRender5Quick14Scene2DManager14m_renderPolicy',
    ))

  @m_requested.GET
  def _getM_requested(self) -> bool:
    """
    Reads Qt's data member 'bool
    Qt3DRender::Quick::Scene2DManager::m_requested'.
    """
    #  reads the data member bool
    #      Qt3DRender::Quick::Scene2DManager::m_requested
    return self.uglySide.call(
        'ritual_get_10Qt3DRender5Quick14Scene2DManager11m_requested',
    )

  @m_initialized.GET
  def _getM_initialized(self) -> bool:
    """
    Reads Qt's data member 'bool
    Qt3DRender::Quick::Scene2DManager::m_initialized'.
    """
    #  reads the data member bool
    #      Qt3DRender::Quick::Scene2DManager::m_initialized
    return self.uglySide.call(
        'ritual_get_10Qt3DRender5Quick14Scene2DManager13m_initialized',
    )

  @m_renderSyncRequested.GET
  def _getM_renderSyncRequested(self) -> bool:
    """
    Reads Qt's data member 'bool
    Qt3DRender::Quick::Scene2DManager::m_renderSyncRequested'.
    """
    #  reads the data member bool
    #      Qt3DRender::Quick::Scene2DManager::m_renderSyncRequested
    return self.uglySide.call(
        'ritual_get_10Qt3DRender5Quick14Scene2DManager21m_renderSyncRequest'
        'ed',
    )

  @m_backendInitialized.GET
  def _getM_backendInitialized(self) -> bool:
    """
    Reads Qt's data member 'bool
    Qt3DRender::Quick::Scene2DManager::m_backendInitialized'.
    """
    #  reads the data member bool
    #      Qt3DRender::Quick::Scene2DManager::m_backendInitialized
    return self.uglySide.call(
        'ritual_get_10Qt3DRender5Quick14Scene2DManager20m_backendInitialize'
        'd',
    )

  @m_mouseEnabled.GET
  def _getM_mouseEnabled(self) -> bool:
    """
    Reads Qt's data member 'bool
    Qt3DRender::Quick::Scene2DManager::m_mouseEnabled'.
    """
    #  reads the data member bool
    #      Qt3DRender::Quick::Scene2DManager::m_mouseEnabled
    return self.uglySide.call(
        'ritual_get_10Qt3DRender5Quick14Scene2DManager14m_mouseEnabled',
    )

  def metaObject(self) -> Optional[QMetaObject]:
    """
    Calls Qt's 'const QMetaObject
    *Qt3DRender::Quick::Scene2DManager::metaObject() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3drender-quick-scene2dmanager.html#metaObject

    Returns
    -------

    Optional[QMetaObject]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  const QMetaObject *Qt3DRender::Quick::Scene2DManager::metaObject()
    #      const
    address = self.uglySide.call(
        'ritual_ZNK10Qt3DRender5Quick14Scene2DManager10metaObjectEv',
    )
    from ..QtCore import QMetaObject
    return QMetaObject._cuteAt(address)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_rootItem.SET
  def _setM_rootItem(self, value: QQuickItem) -> None:
    """
    Writes Qt's data member 'QQuickItem *
    Qt3DRender::Quick::Scene2DManager::m_rootItem'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    from ..QtQuick import QQuickItem
    if not isinstance(value, (QQuickItem, NoneType)):
      raise TypeException('m_rootItem', value, QQuickItem, NoneType)
    #  writes the data member QQuickItem *
    #      Qt3DRender::Quick::Scene2DManager::m_rootItem
    self.uglySide.call(
        'ritual_set_10Qt3DRender5Quick14Scene2DManager10m_rootItem',
        self._addressOf(value),
    )

  @m_item.SET
  def _setM_item(self, value: QQuickItem) -> None:
    """
    Writes Qt's data member 'QQuickItem *
    Qt3DRender::Quick::Scene2DManager::m_item'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    from ..QtQuick import QQuickItem
    if not isinstance(value, (QQuickItem, NoneType)):
      raise TypeException('m_item', value, QQuickItem, NoneType)
    #  writes the data member QQuickItem *
    #      Qt3DRender::Quick::Scene2DManager::m_item
    self.uglySide.call(
        'ritual_set_10Qt3DRender5Quick14Scene2DManager6m_item',
        self._addressOf(value),
    )

  @m_priv.SET
  def _setM_priv(self, value: Qt3DRender.Quick.QScene2DPrivate) -> None:
    """
    Writes Qt's data member 'Qt3DRender::Quick::QScene2DPrivate *
    Qt3DRender::Quick::Scene2DManager::m_priv'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    if not isinstance(value, (Qt3DRender.Quick.QScene2DPrivate, NoneType)):
      raise TypeException(
          'm_priv', value, Qt3DRender.Quick.QScene2DPrivate, NoneType)
    #  writes the data member QScene2DPrivate *
    #      Qt3DRender::Quick::Scene2DManager::m_priv
    self.uglySide.call(
        'ritual_set_10Qt3DRender5Quick14Scene2DManager6m_priv',
        self._addressOf(value),
    )

  @m_id.SET
  def _setM_id(self, value: Qt3DCore.QNodeId) -> None:
    """
    Writes Qt's data member 'Qt3DCore::QNodeId
    Qt3DRender::Quick::Scene2DManager::m_id'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    if not isinstance(value, Qt3DCore.QNodeId):
      raise TypeException('m_id', value, Qt3DCore.QNodeId)
    #  writes the data member Qt3DCore::QNodeId
    #      Qt3DRender::Quick::Scene2DManager::m_id
    self.uglySide.call(
        'ritual_set_10Qt3DRender5Quick14Scene2DManager4m_id',
        self._valueOf(value),
    )

  @m_renderPolicy.SET
  def _setM_renderPolicy(
      self,
      value: Qt3DRender.Quick.QScene2D.RenderPolicy,
  ) -> None:
    """
    Writes Qt's data member 'Qt3DRender::Quick::QScene2D::RenderPolicy
    Qt3DRender::Quick::Scene2DManager::m_renderPolicy'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, Qt3DRender.Quick.QScene2D.RenderPolicy):
      raise TypeException(
          'm_renderPolicy', value, Qt3DRender.Quick.QScene2D.RenderPolicy)
    #  writes the data member QScene2D::RenderPolicy
    #      Qt3DRender::Quick::Scene2DManager::m_renderPolicy
    self.uglySide.call(
        'ritual_set_10Qt3DRender5Quick14Scene2DManager14m_renderPolicy',
        value.value,
    )

  @m_requested.SET
  def _setM_requested(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool
    Qt3DRender::Quick::Scene2DManager::m_requested'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('m_requested', value, bool)
    #  writes the data member bool
    #      Qt3DRender::Quick::Scene2DManager::m_requested
    self.uglySide.call(
        'ritual_set_10Qt3DRender5Quick14Scene2DManager11m_requested', value,
    )

  @m_initialized.SET
  def _setM_initialized(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool
    Qt3DRender::Quick::Scene2DManager::m_initialized'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('m_initialized', value, bool)
    #  writes the data member bool
    #      Qt3DRender::Quick::Scene2DManager::m_initialized
    self.uglySide.call(
        'ritual_set_10Qt3DRender5Quick14Scene2DManager13m_initialized',
        value,
    )

  @m_renderSyncRequested.SET
  def _setM_renderSyncRequested(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool
    Qt3DRender::Quick::Scene2DManager::m_renderSyncRequested'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('m_renderSyncRequested', value, bool)
    #  writes the data member bool
    #      Qt3DRender::Quick::Scene2DManager::m_renderSyncRequested
    self.uglySide.call(
        'ritual_set_10Qt3DRender5Quick14Scene2DManager21m_renderSyncRequest'
        'ed',
        value,
    )

  @m_backendInitialized.SET
  def _setM_backendInitialized(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool
    Qt3DRender::Quick::Scene2DManager::m_backendInitialized'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('m_backendInitialized', value, bool)
    #  writes the data member bool
    #      Qt3DRender::Quick::Scene2DManager::m_backendInitialized
    self.uglySide.call(
        'ritual_set_10Qt3DRender5Quick14Scene2DManager20m_backendInitialize'
        'd',
        value,
    )

  @m_mouseEnabled.SET
  def _setM_mouseEnabled(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool
    Qt3DRender::Quick::Scene2DManager::m_mouseEnabled'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('m_mouseEnabled', value, bool)
    #  writes the data member bool
    #      Qt3DRender::Quick::Scene2DManager::m_mouseEnabled
    self.uglySide.call(
        'ritual_set_10Qt3DRender5Quick14Scene2DManager14m_mouseEnabled',
        value,
    )

  @overload(QQuickItem)
  @overload(NoneType)
  def setItem(self, item: Optional[QQuickItem]) -> None:
    """
    Calls Qt's 'void Qt3DRender::Quick::Scene2DManager::setItem(QQuickItem
    *item)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3drender-quick-scene2dmanager.html#setItem

    Parameters
    ----------

    item : Optional[QQuickItem]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void Qt3DRender::Quick::Scene2DManager::setItem(QQuickItem *item)
    self.uglySide.call(
        'ritual_ZN10Qt3DRender5Quick14Scene2DManager7setItemEP10QQuickItem',
        self._addressOf(item),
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
    Qt's 'Qt3DRender::Quick::Scene2DManager::Scene2DManager(QScene2DPrivate
    *priv)': leans on
    'Qt3DRender::Quick::Scene2DManager::qt_metacall(QMetaObject::Call, int,
    void**)', which Qt's source does not mark for use from outside Qt and has
    no code for that could be taken.
    """
    raise NotImplementedError(
        "'Qt3DRender.Quick.Scene2DManager.__init__' has no cute function "
        "yet. Qt's "
        "'Qt3DRender::Quick::Scene2DManager::Scene2DManager(QScene2DPrivate "
        "*priv)': leans on "
        "'Qt3DRender::Quick::Scene2DManager::qt_metacall(QMetaObject::Call, "
        "int, void**)', which Qt's source does not mark for use from "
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

  def requestRender(self) -> None:
    """
    Calls Qt's 'void Qt3DRender::Quick::Scene2DManager::requestRender()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3drender-quick-scene2dmanager.html#requestRender
    """
    #  void Qt3DRender::Quick::Scene2DManager::requestRender()
    self.uglySide.call(
        'ritual_ZN10Qt3DRender5Quick14Scene2DManager13requestRenderEv',
    )

  def requestRenderSync(self) -> None:
    """
    Calls Qt's 'void Qt3DRender::Quick::Scene2DManager::requestRenderSync()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3drender-quick-scene2dmanager.html
    """
    #  void Qt3DRender::Quick::Scene2DManager::requestRenderSync()
    self.uglySide.call(
        'ritual_ZN10Qt3DRender5Quick14Scene2DManager17requestRenderSyncEv',
    )

  def doRenderSync(self) -> None:
    """
    Calls Qt's 'void Qt3DRender::Quick::Scene2DManager::doRenderSync()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3drender-quick-scene2dmanager.html#doRenderSync
    """
    #  void Qt3DRender::Quick::Scene2DManager::doRenderSync()
    self.uglySide.call(
        'ritual_ZN10Qt3DRender5Quick14Scene2DManager12doRenderSyncEv',
    )

  def startIfInitialized(self) -> None:
    """
    Calls Qt's 'void
    Qt3DRender::Quick::Scene2DManager::startIfInitialized()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3drender-quick-scene2dmanager.html
    """
    #  void Qt3DRender::Quick::Scene2DManager::startIfInitialized()
    self.uglySide.call(
        'ritual_ZN10Qt3DRender5Quick14Scene2DManager18startIfInitializedEv',
    )

  def stopAndClean(self) -> None:
    """
    Calls Qt's 'void Qt3DRender::Quick::Scene2DManager::stopAndClean()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3drender-quick-scene2dmanager.html#stopAndClean
    """
    #  void Qt3DRender::Quick::Scene2DManager::stopAndClean()
    self.uglySide.call(
        'ritual_ZN10Qt3DRender5Quick14Scene2DManager12stopAndCleanEv',
    )

  def updateSizes(self) -> None:
    """
    Calls Qt's 'void Qt3DRender::Quick::Scene2DManager::updateSizes()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3drender-quick-scene2dmanager.html#updateSizes
    """
    #  void Qt3DRender::Quick::Scene2DManager::updateSizes()
    self.uglySide.call(
        'ritual_ZN10Qt3DRender5Quick14Scene2DManager11updateSizesEv',
    )

  @overload(QEvent)
  @overload(NoneType)
  def event(self, e: Optional[QEvent]) -> bool:
    """
    Calls Qt's 'bool Qt3DRender::Quick::Scene2DManager::event(QEvent *e)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3drender-quick-scene2dmanager.html#event

    Parameters
    ----------

    e : Optional[QEvent]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  bool Qt3DRender::Quick::Scene2DManager::event(QEvent *e)
    ritual = 'ritual_ZN10Qt3DRender5Quick14Scene2DManager5eventEP6QEvent'
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZN10Qt3DRender5Quick14Scene2DManager5eventEP6QEvent')
    return self.uglySide.call(ritual, self._addressOf(e))

  def cleanup(self) -> None:
    """
    Calls Qt's 'void Qt3DRender::Quick::Scene2DManager::cleanup()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3drender-quick-scene2dmanager.html#cleanup
    """
    #  void Qt3DRender::Quick::Scene2DManager::cleanup()
    self.uglySide.call(
        'ritual_ZN10Qt3DRender5Quick14Scene2DManager7cleanupEv',
    )
