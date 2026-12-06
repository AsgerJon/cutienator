"""
Qt3DRender::QGeometryRendererPrivate binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  Qt3DRender/6.12.0/Qt3DRender/private/qgeometryrenderer_p.h, Qt 6.12.0.
#  Changes made here are lost.
#
#  Qt means Qt3DRender::QGeometryRendererPrivate to be private: it declares
#  the class in a header it calls private. cutienator does not care. Qt hands
#  objects of the class out all the same, and a class we are handed is a
#  class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.waitaminute import TypeException

from ..cute import WAIT
from ..occult import Rituals
from ..Qt3DCore import Qt3DCore
from . import Qt3DRender

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Optional

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class QGeometryRendererPrivate(Qt3DCore.QBoundingVolumePrivate):
  """
  The cute side of Qt's Qt3DRender::QGeometryRendererPrivate: a plain Python
  object standing in front of one C++ Qt3DRender::QGeometryRendererPrivate.

  It is built on the cute 'Qt3DCore::QBoundingVolumePrivate', as Qt's
  Qt3DRender::QGeometryRendererPrivate is built on Qt's
  Qt3DCore::QBoundingVolumePrivate, and has everything that class has.

  What exists
  -----------

  Every function of Qt's Qt3DRender::QGeometryRendererPrivate that has a
  ritual and that Python can call so far, 2 names in all: 'q_func',
  'setView'. It can be made from Python, in 1 way; see '__init__'. The data
  members of Qt's Qt3DRender::QGeometryRendererPrivate that Python can read
  are attributes, 13 in all: 'm_instanceCount', 'm_vertexCount',
  'm_indexOffset', 'm_firstInstance', 'm_firstVertex',
  'm_indexBufferByteOffset', 'm_restartIndexValue', 'm_verticesPerPatch',
  'm_primitiveRestart', 'm_geometry', 'm_primitiveType', 'm_geometryFactory',
  'm_sortIndex'; see the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'Qt3DRender::QGeometryRendererPrivate::~QGeometryRendererPrivate()':
    the destructor: Python never removes a C++
    Qt3DRender::QGeometryRendererPrivate.
  - Qt's 'const QGeometryRenderer
    *Qt3DRender::QGeometryRendererPrivate::q_func() const': takes in Python
    what 'QGeometryRenderer *Qt3DRender::QGeometryRendererPrivate::q_func()'
    takes.
  - Qt's 'writes the data member Qt3DCore::QGeometryFactoryPtr
    Qt3DRender::QGeometryRendererPrivate::m_geometryFactory': a data member
    of a type Python has no way to hand over yet.

  What to expect
  --------------

  - The C++ Qt3DRender::QGeometryRendererPrivate is created at the first use,
    not by 'Qt3DRender::QGeometryRendererPrivate(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++ Qt3DRender::QGeometryRendererPrivate.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'Qt3DRender::QGeometryRendererPrivate'

  #  A C++ Qt3DRender::QGeometryRendererPrivate Python makes is of a Cute++
  #  class, in which Python can take functions over. This ritual hands one
  #  over; see 'CuteMixin._takeOver'.
  __take_ritual__ = 'ritual_take_Qt3DRender_QGeometryRendererPrivate'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's Qt3DRender::QGeometryRendererPrivate, each read
  #  and written by rituals of its own. A member that is a value of a class
  #  is read in place: what reading it gives stands for the member itself, so
  #  a change made through it changes this object, as in C++. One that cannot
  #  be changed has no function writing it, and writing it is refused.
  m_instanceCount = Field()
  m_vertexCount = Field()
  m_indexOffset = Field()
  m_firstInstance = Field()
  m_firstVertex = Field()
  m_indexBufferByteOffset = Field()
  m_restartIndexValue = Field()
  m_verticesPerPatch = Field()
  m_primitiveRestart = Field()
  m_geometry = Field()
  m_primitiveType = Field()
  m_geometryFactory = Field()
  m_sortIndex = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_instanceCount.GET
  def _getM_instanceCount(self) -> int:
    """
    Reads Qt's data member 'int
    Qt3DRender::QGeometryRendererPrivate::m_instanceCount'.
    """
    #  reads the data member int
    #      Qt3DRender::QGeometryRendererPrivate::m_instanceCount
    return self.uglySide.call(
        'ritual_get_10Qt3DRender24QGeometryRendererPrivate15m_instanceCount',
    )

  @m_vertexCount.GET
  def _getM_vertexCount(self) -> int:
    """
    Reads Qt's data member 'int
    Qt3DRender::QGeometryRendererPrivate::m_vertexCount'.
    """
    #  reads the data member int
    #      Qt3DRender::QGeometryRendererPrivate::m_vertexCount
    return self.uglySide.call(
        'ritual_get_10Qt3DRender24QGeometryRendererPrivate13m_vertexCount',
    )

  @m_indexOffset.GET
  def _getM_indexOffset(self) -> int:
    """
    Reads Qt's data member 'int
    Qt3DRender::QGeometryRendererPrivate::m_indexOffset'.
    """
    #  reads the data member int
    #      Qt3DRender::QGeometryRendererPrivate::m_indexOffset
    return self.uglySide.call(
        'ritual_get_10Qt3DRender24QGeometryRendererPrivate13m_indexOffset',
    )

  @m_firstInstance.GET
  def _getM_firstInstance(self) -> int:
    """
    Reads Qt's data member 'int
    Qt3DRender::QGeometryRendererPrivate::m_firstInstance'.
    """
    #  reads the data member int
    #      Qt3DRender::QGeometryRendererPrivate::m_firstInstance
    return self.uglySide.call(
        'ritual_get_10Qt3DRender24QGeometryRendererPrivate15m_firstInstance',
    )

  @m_firstVertex.GET
  def _getM_firstVertex(self) -> int:
    """
    Reads Qt's data member 'int
    Qt3DRender::QGeometryRendererPrivate::m_firstVertex'.
    """
    #  reads the data member int
    #      Qt3DRender::QGeometryRendererPrivate::m_firstVertex
    return self.uglySide.call(
        'ritual_get_10Qt3DRender24QGeometryRendererPrivate13m_firstVertex',
    )

  @m_indexBufferByteOffset.GET
  def _getM_indexBufferByteOffset(self) -> int:
    """
    Reads Qt's data member 'int
    Qt3DRender::QGeometryRendererPrivate::m_indexBufferByteOffset'.
    """
    #  reads the data member int
    #      Qt3DRender::QGeometryRendererPrivate::m_indexBufferByteOffset
    return self.uglySide.call(
        'ritual_get_10Qt3DRender24QGeometryRendererPrivate23m_indexBufferBy'
        'teOffset',
    )

  @m_restartIndexValue.GET
  def _getM_restartIndexValue(self) -> int:
    """
    Reads Qt's data member 'int
    Qt3DRender::QGeometryRendererPrivate::m_restartIndexValue'.
    """
    #  reads the data member int
    #      Qt3DRender::QGeometryRendererPrivate::m_restartIndexValue
    return self.uglySide.call(
        'ritual_get_10Qt3DRender24QGeometryRendererPrivate19m_restartIndexV'
        'alue',
    )

  @m_verticesPerPatch.GET
  def _getM_verticesPerPatch(self) -> int:
    """
    Reads Qt's data member 'int
    Qt3DRender::QGeometryRendererPrivate::m_verticesPerPatch'.
    """
    #  reads the data member int
    #      Qt3DRender::QGeometryRendererPrivate::m_verticesPerPatch
    return self.uglySide.call(
        'ritual_get_10Qt3DRender24QGeometryRendererPrivate18m_verticesPerPa'
        'tch',
    )

  @m_primitiveRestart.GET
  def _getM_primitiveRestart(self) -> bool:
    """
    Reads Qt's data member 'bool
    Qt3DRender::QGeometryRendererPrivate::m_primitiveRestart'.
    """
    #  reads the data member bool
    #      Qt3DRender::QGeometryRendererPrivate::m_primitiveRestart
    return self.uglySide.call(
        'ritual_get_10Qt3DRender24QGeometryRendererPrivate18m_primitiveRest'
        'art',
    )

  @m_geometry.GET
  def _getM_geometry(self) -> Optional[Qt3DCore.QGeometry]:
    """
    Reads Qt's data member 'Qt3DCore::QGeometry *
    Qt3DRender::QGeometryRendererPrivate::m_geometry'.
    """
    #  reads the data member Qt3DCore::QGeometry *
    #      Qt3DRender::QGeometryRendererPrivate::m_geometry
    address = self.uglySide.call(
        'ritual_get_10Qt3DRender24QGeometryRendererPrivate10m_geometry',
    )
    return Qt3DCore.QGeometry._cuteAt(address)

  @m_primitiveType.GET
  def _getM_primitiveType(
      self,
  ) -> Qt3DRender.QGeometryRenderer.PrimitiveType:
    """
    Reads Qt's data member 'Qt3DRender::QGeometryRenderer::PrimitiveType
    Qt3DRender::QGeometryRendererPrivate::m_primitiveType'.
    """
    #  reads the data member QGeometryRenderer::PrimitiveType
    #      Qt3DRender::QGeometryRendererPrivate::m_primitiveType
    return Qt3DRender.QGeometryRenderer.PrimitiveType(self.uglySide.call(
        'ritual_get_10Qt3DRender24QGeometryRendererPrivate15m_primitiveType',
    ))

  @m_geometryFactory.GET
  def _getM_geometryFactory(self) -> Optional[Qt3DCore.QGeometryFactory]:
    """
    Reads Qt's data member 'Qt3DCore::QGeometryFactoryPtr
    Qt3DRender::QGeometryRendererPrivate::m_geometryFactory'.
    """
    #  reads the data member Qt3DCore::QGeometryFactoryPtr
    #      Qt3DRender::QGeometryRendererPrivate::m_geometryFactory
    address = self.uglySide.call(
        'ritual_get_10Qt3DRender24QGeometryRendererPrivate17m_geometryFacto'
        'ry',
    )
    return Qt3DCore.QGeometryFactory._cuteShared(
        address,
        'Qt3DRender',
        'Qt3DRender_QGeometryRendererPrivate__qsp_Qt3DCore_QGeometryFactory')

  @m_sortIndex.GET
  def _getM_sortIndex(self) -> float:
    """
    Reads Qt's data member 'float
    Qt3DRender::QGeometryRendererPrivate::m_sortIndex'.
    """
    #  reads the data member float
    #      Qt3DRender::QGeometryRendererPrivate::m_sortIndex
    return self.uglySide.call(
        'ritual_get_10Qt3DRender24QGeometryRendererPrivate11m_sortIndex',
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_instanceCount.SET
  def _setM_instanceCount(self, value: int) -> None:
    """
    Writes Qt's data member 'int
    Qt3DRender::QGeometryRendererPrivate::m_instanceCount'. Anything but what
    the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('m_instanceCount', value, int)
    #  writes the data member int
    #      Qt3DRender::QGeometryRendererPrivate::m_instanceCount
    self.uglySide.call(
        'ritual_set_10Qt3DRender24QGeometryRendererPrivate15m_instanceCount',
        value,
    )

  @m_vertexCount.SET
  def _setM_vertexCount(self, value: int) -> None:
    """
    Writes Qt's data member 'int
    Qt3DRender::QGeometryRendererPrivate::m_vertexCount'. Anything but what
    the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('m_vertexCount', value, int)
    #  writes the data member int
    #      Qt3DRender::QGeometryRendererPrivate::m_vertexCount
    self.uglySide.call(
        'ritual_set_10Qt3DRender24QGeometryRendererPrivate13m_vertexCount',
        value,
    )

  @m_indexOffset.SET
  def _setM_indexOffset(self, value: int) -> None:
    """
    Writes Qt's data member 'int
    Qt3DRender::QGeometryRendererPrivate::m_indexOffset'. Anything but what
    the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('m_indexOffset', value, int)
    #  writes the data member int
    #      Qt3DRender::QGeometryRendererPrivate::m_indexOffset
    self.uglySide.call(
        'ritual_set_10Qt3DRender24QGeometryRendererPrivate13m_indexOffset',
        value,
    )

  @m_firstInstance.SET
  def _setM_firstInstance(self, value: int) -> None:
    """
    Writes Qt's data member 'int
    Qt3DRender::QGeometryRendererPrivate::m_firstInstance'. Anything but what
    the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('m_firstInstance', value, int)
    #  writes the data member int
    #      Qt3DRender::QGeometryRendererPrivate::m_firstInstance
    self.uglySide.call(
        'ritual_set_10Qt3DRender24QGeometryRendererPrivate15m_firstInstance',
        value,
    )

  @m_firstVertex.SET
  def _setM_firstVertex(self, value: int) -> None:
    """
    Writes Qt's data member 'int
    Qt3DRender::QGeometryRendererPrivate::m_firstVertex'. Anything but what
    the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('m_firstVertex', value, int)
    #  writes the data member int
    #      Qt3DRender::QGeometryRendererPrivate::m_firstVertex
    self.uglySide.call(
        'ritual_set_10Qt3DRender24QGeometryRendererPrivate13m_firstVertex',
        value,
    )

  @m_indexBufferByteOffset.SET
  def _setM_indexBufferByteOffset(self, value: int) -> None:
    """
    Writes Qt's data member 'int
    Qt3DRender::QGeometryRendererPrivate::m_indexBufferByteOffset'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('m_indexBufferByteOffset', value, int)
    #  writes the data member int
    #      Qt3DRender::QGeometryRendererPrivate::m_indexBufferByteOffset
    self.uglySide.call(
        'ritual_set_10Qt3DRender24QGeometryRendererPrivate23m_indexBufferBy'
        'teOffset',
        value,
    )

  @m_restartIndexValue.SET
  def _setM_restartIndexValue(self, value: int) -> None:
    """
    Writes Qt's data member 'int
    Qt3DRender::QGeometryRendererPrivate::m_restartIndexValue'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('m_restartIndexValue', value, int)
    #  writes the data member int
    #      Qt3DRender::QGeometryRendererPrivate::m_restartIndexValue
    self.uglySide.call(
        'ritual_set_10Qt3DRender24QGeometryRendererPrivate19m_restartIndexV'
        'alue',
        value,
    )

  @m_verticesPerPatch.SET
  def _setM_verticesPerPatch(self, value: int) -> None:
    """
    Writes Qt's data member 'int
    Qt3DRender::QGeometryRendererPrivate::m_verticesPerPatch'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('m_verticesPerPatch', value, int)
    #  writes the data member int
    #      Qt3DRender::QGeometryRendererPrivate::m_verticesPerPatch
    self.uglySide.call(
        'ritual_set_10Qt3DRender24QGeometryRendererPrivate18m_verticesPerPa'
        'tch',
        value,
    )

  @m_primitiveRestart.SET
  def _setM_primitiveRestart(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool
    Qt3DRender::QGeometryRendererPrivate::m_primitiveRestart'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('m_primitiveRestart', value, bool)
    #  writes the data member bool
    #      Qt3DRender::QGeometryRendererPrivate::m_primitiveRestart
    self.uglySide.call(
        'ritual_set_10Qt3DRender24QGeometryRendererPrivate18m_primitiveRest'
        'art',
        value,
    )

  @m_geometry.SET
  def _setM_geometry(self, value: Qt3DCore.QGeometry) -> None:
    """
    Writes Qt's data member 'Qt3DCore::QGeometry *
    Qt3DRender::QGeometryRendererPrivate::m_geometry'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (Qt3DCore.QGeometry, NoneType)):
      raise TypeException('m_geometry', value, Qt3DCore.QGeometry, NoneType)
    #  writes the data member Qt3DCore::QGeometry *
    #      Qt3DRender::QGeometryRendererPrivate::m_geometry
    self.uglySide.call(
        'ritual_set_10Qt3DRender24QGeometryRendererPrivate10m_geometry',
        self._addressOf(value),
    )

  @m_primitiveType.SET
  def _setM_primitiveType(
      self,
      value: Qt3DRender.QGeometryRenderer.PrimitiveType,
  ) -> None:
    """
    Writes Qt's data member 'Qt3DRender::QGeometryRenderer::PrimitiveType
    Qt3DRender::QGeometryRendererPrivate::m_primitiveType'. Anything but what
    the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, Qt3DRender.QGeometryRenderer.PrimitiveType):
      raise TypeException(
          'm_primitiveType', value, Qt3DRender.QGeometryRenderer.PrimitiveType)
    #  writes the data member QGeometryRenderer::PrimitiveType
    #      Qt3DRender::QGeometryRendererPrivate::m_primitiveType
    self.uglySide.call(
        'ritual_set_10Qt3DRender24QGeometryRendererPrivate15m_primitiveType',
        value.value,
    )

  @m_sortIndex.SET
  def _setM_sortIndex(self, value: float) -> None:
    """
    Writes Qt's data member 'float
    Qt3DRender::QGeometryRendererPrivate::m_sortIndex'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (int, float)):
      raise TypeException('m_sortIndex', value, int, float)
    #  writes the data member float
    #      Qt3DRender::QGeometryRendererPrivate::m_sortIndex
    self.uglySide.call(
        'ritual_set_10Qt3DRender24QGeometryRendererPrivate11m_sortIndex',
        value,
    )

  @overload(WAIT['Qt3DCore.QGeometryView'])
  @overload(NoneType)
  def setView(self, view: Optional[Qt3DCore.QGeometryView]) -> None:
    """
    Calls Qt's 'void
    Qt3DRender::QGeometryRendererPrivate::setView(Qt3DCore::QGeometryView
    *view)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3drender-qgeometryrendererprivate.html#setView

    Parameters
    ----------

    view : Optional[Qt3DCore.QGeometryView]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void Qt3DRender::QGeometryRendererPrivate::setView(Qt3DCore::
    #      QGeometryView *view)
    ritual = (
        'ritual_ZN10Qt3DRender24QGeometryRendererPrivate7setViewEPN8Qt3DCor'
        'e13QGeometryViewE')
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZN10Qt3DRender24QGeometryRendererPrivate7setViewEPN8Q'
          't3DCore13QGeometryViewE')
    self.uglySide.call(ritual, self._addressOf(view))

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
    'Qt3DRender::QGeometryRendererPrivate::QGeometryRendererPrivate()', which
    is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3drender-qgeometryrendererprivate.html
    """
    #  Qt3DRender::QGeometryRendererPrivate::QGeometryRendererPrivate()
    self._noteCreation(QGeometryRendererPrivate, lambda: Rituals.callFrom(
        'Qt3DRender', 'ritual_ZN10Qt3DRender24QGeometryRendererPrivateC1Ev',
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

  def q_func(self) -> Optional[Qt3DRender.QGeometryRenderer]:
    """
    Calls Qt's 'QGeometryRenderer
    *Qt3DRender::QGeometryRendererPrivate::q_func()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3drender-qgeometryrendererprivate.html#q_func

    Returns
    -------

    Optional[Qt3DRender.QGeometryRenderer]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QGeometryRenderer *Qt3DRender::QGeometryRendererPrivate::q_func()
    address = self.uglySide.call(
        'ritual_ZN10Qt3DRender24QGeometryRendererPrivate6q_funcEv',
    )
    return Qt3DRender.QGeometryRenderer._cuteAt(address)
