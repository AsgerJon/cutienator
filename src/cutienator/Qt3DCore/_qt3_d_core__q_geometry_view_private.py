"""
Qt3DCore::QGeometryViewPrivate binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  Qt3DCore/6.12.0/Qt3DCore/private/qgeometryview_p.h, Qt 6.12.0. Changes
#  made here are lost.
#
#  Qt means Qt3DCore::QGeometryViewPrivate to be private: it declares the
#  class in a header it calls private. cutienator does not care. Qt hands
#  objects of the class out all the same, and a class we are handed is a
#  class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.waitaminute import TypeException

from ..cute import CuteMixin, WAIT
from ..occult import Rituals
from . import Qt3DCore

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Optional

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class QGeometryViewPrivate(Qt3DCore.QNodePrivate):
  """
  The cute side of Qt's Qt3DCore::QGeometryViewPrivate: a plain Python object
  standing in front of one C++ Qt3DCore::QGeometryViewPrivate.

  It is built on the cute 'Qt3DCore::QNodePrivate', as Qt's
  Qt3DCore::QGeometryViewPrivate is built on Qt's Qt3DCore::QNodePrivate, and
  has everything that class has.

  What exists
  -----------

  Every function of Qt's Qt3DCore::QGeometryViewPrivate that has a ritual and
  that Python can call so far, 3 names in all: 'get', 'update', 'q_func'. It
  can be made from Python, in 1 way; see '__init__'. The data members of Qt's
  Qt3DCore::QGeometryViewPrivate that Python can read are attributes, 12 in
  all: 'm_instanceCount', 'm_vertexCount', 'm_indexOffset',
  'm_firstInstance', 'm_firstVertex', 'm_indexBufferByteOffset',
  'm_restartIndexValue', 'm_verticesPerPatch', 'm_primitiveRestart',
  'm_geometry', 'm_primitiveType', 'm_dirty'; see the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'Qt3DCore::QGeometryViewPrivate::~QGeometryViewPrivate()': the
    destructor: Python never removes a C++ Qt3DCore::QGeometryViewPrivate.
  - Qt's 'const QGeometryView *Qt3DCore::QGeometryViewPrivate::q_func()
    const': takes in Python what 'QGeometryView
    *Qt3DCore::QGeometryViewPrivate::q_func()' takes.

  What to expect
  --------------

  - The C++ Qt3DCore::QGeometryViewPrivate is created at the first use, not
    by 'Qt3DCore::QGeometryViewPrivate(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++ Qt3DCore::QGeometryViewPrivate.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @staticmethod
  @overload(WAIT['Qt3DCore.QGeometryView'])
  @overload(NoneType)
  def get(
      q: Optional[Qt3DCore.QGeometryView],
  ) -> Optional[QGeometryViewPrivate]:
    """
    Calls Qt's 'QGeometryViewPrivate
    *Qt3DCore::QGeometryViewPrivate::get(QGeometryView *q)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3dcore-qgeometryviewprivate.html#get

    Parameters
    ----------

    q : Optional[Qt3DCore.QGeometryView]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    Returns
    -------

    Optional[QGeometryViewPrivate]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QGeometryViewPrivate
    #      *Qt3DCore::QGeometryViewPrivate::get(QGeometryView *q)
    address = Rituals.callFrom(
        'Qt3DCore',
        'ritual_ZN8Qt3DCore20QGeometryViewPrivate3getEPNS_13QGeometryViewE',
        CuteMixin._addressOf(q),
    )
    return QGeometryViewPrivate._cuteAt(address)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'Qt3DCore::QGeometryViewPrivate'

  #  A C++ Qt3DCore::QGeometryViewPrivate Python makes is of a Cute++ class,
  #  in which Python can take functions over. This ritual hands one over; see
  #  'CuteMixin._takeOver'.
  __take_ritual__ = 'ritual_take_Qt3DCore_QGeometryViewPrivate'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's Qt3DCore::QGeometryViewPrivate, each read and
  #  written by rituals of its own. A member that is a value of a class is
  #  read in place: what reading it gives stands for the member itself, so a
  #  change made through it changes this object, as in C++. One that cannot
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
  m_dirty = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_instanceCount.GET
  def _getM_instanceCount(self) -> int:
    """
    Reads Qt's data member 'int
    Qt3DCore::QGeometryViewPrivate::m_instanceCount'.
    """
    #  reads the data member int
    #      Qt3DCore::QGeometryViewPrivate::m_instanceCount
    return self.uglySide.call(
        'ritual_get_8Qt3DCore20QGeometryViewPrivate15m_instanceCount',
    )

  @m_vertexCount.GET
  def _getM_vertexCount(self) -> int:
    """
    Reads Qt's data member 'int
    Qt3DCore::QGeometryViewPrivate::m_vertexCount'.
    """
    #  reads the data member int
    #      Qt3DCore::QGeometryViewPrivate::m_vertexCount
    return self.uglySide.call(
        'ritual_get_8Qt3DCore20QGeometryViewPrivate13m_vertexCount',
    )

  @m_indexOffset.GET
  def _getM_indexOffset(self) -> int:
    """
    Reads Qt's data member 'int
    Qt3DCore::QGeometryViewPrivate::m_indexOffset'.
    """
    #  reads the data member int
    #      Qt3DCore::QGeometryViewPrivate::m_indexOffset
    return self.uglySide.call(
        'ritual_get_8Qt3DCore20QGeometryViewPrivate13m_indexOffset',
    )

  @m_firstInstance.GET
  def _getM_firstInstance(self) -> int:
    """
    Reads Qt's data member 'int
    Qt3DCore::QGeometryViewPrivate::m_firstInstance'.
    """
    #  reads the data member int
    #      Qt3DCore::QGeometryViewPrivate::m_firstInstance
    return self.uglySide.call(
        'ritual_get_8Qt3DCore20QGeometryViewPrivate15m_firstInstance',
    )

  @m_firstVertex.GET
  def _getM_firstVertex(self) -> int:
    """
    Reads Qt's data member 'int
    Qt3DCore::QGeometryViewPrivate::m_firstVertex'.
    """
    #  reads the data member int
    #      Qt3DCore::QGeometryViewPrivate::m_firstVertex
    return self.uglySide.call(
        'ritual_get_8Qt3DCore20QGeometryViewPrivate13m_firstVertex',
    )

  @m_indexBufferByteOffset.GET
  def _getM_indexBufferByteOffset(self) -> int:
    """
    Reads Qt's data member 'int
    Qt3DCore::QGeometryViewPrivate::m_indexBufferByteOffset'.
    """
    #  reads the data member int
    #      Qt3DCore::QGeometryViewPrivate::m_indexBufferByteOffset
    return self.uglySide.call(
        'ritual_get_8Qt3DCore20QGeometryViewPrivate23m_indexBufferByteOffse'
        't',
    )

  @m_restartIndexValue.GET
  def _getM_restartIndexValue(self) -> int:
    """
    Reads Qt's data member 'int
    Qt3DCore::QGeometryViewPrivate::m_restartIndexValue'.
    """
    #  reads the data member int
    #      Qt3DCore::QGeometryViewPrivate::m_restartIndexValue
    return self.uglySide.call(
        'ritual_get_8Qt3DCore20QGeometryViewPrivate19m_restartIndexValue',
    )

  @m_verticesPerPatch.GET
  def _getM_verticesPerPatch(self) -> int:
    """
    Reads Qt's data member 'int
    Qt3DCore::QGeometryViewPrivate::m_verticesPerPatch'.
    """
    #  reads the data member int
    #      Qt3DCore::QGeometryViewPrivate::m_verticesPerPatch
    return self.uglySide.call(
        'ritual_get_8Qt3DCore20QGeometryViewPrivate18m_verticesPerPatch',
    )

  @m_primitiveRestart.GET
  def _getM_primitiveRestart(self) -> bool:
    """
    Reads Qt's data member 'bool
    Qt3DCore::QGeometryViewPrivate::m_primitiveRestart'.
    """
    #  reads the data member bool
    #      Qt3DCore::QGeometryViewPrivate::m_primitiveRestart
    return self.uglySide.call(
        'ritual_get_8Qt3DCore20QGeometryViewPrivate18m_primitiveRestart',
    )

  @m_geometry.GET
  def _getM_geometry(self) -> Optional[Qt3DCore.QGeometry]:
    """
    Reads Qt's data member 'Qt3DCore::QGeometry *
    Qt3DCore::QGeometryViewPrivate::m_geometry'.
    """
    #  reads the data member QGeometry *
    #      Qt3DCore::QGeometryViewPrivate::m_geometry
    address = self.uglySide.call(
        'ritual_get_8Qt3DCore20QGeometryViewPrivate10m_geometry',
    )
    return Qt3DCore.QGeometry._cuteAt(address)

  @m_primitiveType.GET
  def _getM_primitiveType(self) -> Qt3DCore.QGeometryView.PrimitiveType:
    """
    Reads Qt's data member 'Qt3DCore::QGeometryView::PrimitiveType
    Qt3DCore::QGeometryViewPrivate::m_primitiveType'.
    """
    #  reads the data member QGeometryView::PrimitiveType
    #      Qt3DCore::QGeometryViewPrivate::m_primitiveType
    return Qt3DCore.QGeometryView.PrimitiveType(self.uglySide.call(
        'ritual_get_8Qt3DCore20QGeometryViewPrivate15m_primitiveType',
    ))

  @m_dirty.GET
  def _getM_dirty(self) -> bool:
    """
    Reads Qt's data member 'bool Qt3DCore::QGeometryViewPrivate::m_dirty'.
    """
    #  reads the data member bool Qt3DCore::QGeometryViewPrivate::m_dirty
    return self.uglySide.call(
        'ritual_get_8Qt3DCore20QGeometryViewPrivate7m_dirty',
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_instanceCount.SET
  def _setM_instanceCount(self, value: int) -> None:
    """
    Writes Qt's data member 'int
    Qt3DCore::QGeometryViewPrivate::m_instanceCount'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('m_instanceCount', value, int)
    #  writes the data member int
    #      Qt3DCore::QGeometryViewPrivate::m_instanceCount
    self.uglySide.call(
        'ritual_set_8Qt3DCore20QGeometryViewPrivate15m_instanceCount', value,
    )

  @m_vertexCount.SET
  def _setM_vertexCount(self, value: int) -> None:
    """
    Writes Qt's data member 'int
    Qt3DCore::QGeometryViewPrivate::m_vertexCount'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('m_vertexCount', value, int)
    #  writes the data member int
    #      Qt3DCore::QGeometryViewPrivate::m_vertexCount
    self.uglySide.call(
        'ritual_set_8Qt3DCore20QGeometryViewPrivate13m_vertexCount', value,
    )

  @m_indexOffset.SET
  def _setM_indexOffset(self, value: int) -> None:
    """
    Writes Qt's data member 'int
    Qt3DCore::QGeometryViewPrivate::m_indexOffset'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('m_indexOffset', value, int)
    #  writes the data member int
    #      Qt3DCore::QGeometryViewPrivate::m_indexOffset
    self.uglySide.call(
        'ritual_set_8Qt3DCore20QGeometryViewPrivate13m_indexOffset', value,
    )

  @m_firstInstance.SET
  def _setM_firstInstance(self, value: int) -> None:
    """
    Writes Qt's data member 'int
    Qt3DCore::QGeometryViewPrivate::m_firstInstance'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('m_firstInstance', value, int)
    #  writes the data member int
    #      Qt3DCore::QGeometryViewPrivate::m_firstInstance
    self.uglySide.call(
        'ritual_set_8Qt3DCore20QGeometryViewPrivate15m_firstInstance', value,
    )

  @m_firstVertex.SET
  def _setM_firstVertex(self, value: int) -> None:
    """
    Writes Qt's data member 'int
    Qt3DCore::QGeometryViewPrivate::m_firstVertex'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('m_firstVertex', value, int)
    #  writes the data member int
    #      Qt3DCore::QGeometryViewPrivate::m_firstVertex
    self.uglySide.call(
        'ritual_set_8Qt3DCore20QGeometryViewPrivate13m_firstVertex', value,
    )

  @m_indexBufferByteOffset.SET
  def _setM_indexBufferByteOffset(self, value: int) -> None:
    """
    Writes Qt's data member 'int
    Qt3DCore::QGeometryViewPrivate::m_indexBufferByteOffset'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('m_indexBufferByteOffset', value, int)
    #  writes the data member int
    #      Qt3DCore::QGeometryViewPrivate::m_indexBufferByteOffset
    self.uglySide.call(
        'ritual_set_8Qt3DCore20QGeometryViewPrivate23m_indexBufferByteOffse'
        't',
        value,
    )

  @m_restartIndexValue.SET
  def _setM_restartIndexValue(self, value: int) -> None:
    """
    Writes Qt's data member 'int
    Qt3DCore::QGeometryViewPrivate::m_restartIndexValue'. Anything but what
    the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('m_restartIndexValue', value, int)
    #  writes the data member int
    #      Qt3DCore::QGeometryViewPrivate::m_restartIndexValue
    self.uglySide.call(
        'ritual_set_8Qt3DCore20QGeometryViewPrivate19m_restartIndexValue',
        value,
    )

  @m_verticesPerPatch.SET
  def _setM_verticesPerPatch(self, value: int) -> None:
    """
    Writes Qt's data member 'int
    Qt3DCore::QGeometryViewPrivate::m_verticesPerPatch'. Anything but what
    the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('m_verticesPerPatch', value, int)
    #  writes the data member int
    #      Qt3DCore::QGeometryViewPrivate::m_verticesPerPatch
    self.uglySide.call(
        'ritual_set_8Qt3DCore20QGeometryViewPrivate18m_verticesPerPatch',
        value,
    )

  @m_primitiveRestart.SET
  def _setM_primitiveRestart(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool
    Qt3DCore::QGeometryViewPrivate::m_primitiveRestart'. Anything but what
    the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('m_primitiveRestart', value, bool)
    #  writes the data member bool
    #      Qt3DCore::QGeometryViewPrivate::m_primitiveRestart
    self.uglySide.call(
        'ritual_set_8Qt3DCore20QGeometryViewPrivate18m_primitiveRestart',
        value,
    )

  @m_geometry.SET
  def _setM_geometry(self, value: Qt3DCore.QGeometry) -> None:
    """
    Writes Qt's data member 'Qt3DCore::QGeometry *
    Qt3DCore::QGeometryViewPrivate::m_geometry'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    if not isinstance(value, (Qt3DCore.QGeometry, NoneType)):
      raise TypeException('m_geometry', value, Qt3DCore.QGeometry, NoneType)
    #  writes the data member QGeometry *
    #      Qt3DCore::QGeometryViewPrivate::m_geometry
    self.uglySide.call(
        'ritual_set_8Qt3DCore20QGeometryViewPrivate10m_geometry',
        self._addressOf(value),
    )

  @m_primitiveType.SET
  def _setM_primitiveType(
      self,
      value: Qt3DCore.QGeometryView.PrimitiveType,
  ) -> None:
    """
    Writes Qt's data member 'Qt3DCore::QGeometryView::PrimitiveType
    Qt3DCore::QGeometryViewPrivate::m_primitiveType'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, Qt3DCore.QGeometryView.PrimitiveType):
      raise TypeException(
          'm_primitiveType', value, Qt3DCore.QGeometryView.PrimitiveType)
    #  writes the data member QGeometryView::PrimitiveType
    #      Qt3DCore::QGeometryViewPrivate::m_primitiveType
    self.uglySide.call(
        'ritual_set_8Qt3DCore20QGeometryViewPrivate15m_primitiveType',
        value.value,
    )

  @m_dirty.SET
  def _setM_dirty(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool Qt3DCore::QGeometryViewPrivate::m_dirty'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('m_dirty', value, bool)
    #  writes the data member bool Qt3DCore::QGeometryViewPrivate::m_dirty
    self.uglySide.call(
        'ritual_set_8Qt3DCore20QGeometryViewPrivate7m_dirty', value,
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
    'Qt3DCore::QGeometryViewPrivate::QGeometryViewPrivate()', which is called
    at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3dcore-qgeometryviewprivate.html
    """
    #  Qt3DCore::QGeometryViewPrivate::QGeometryViewPrivate()
    self._noteCreation(QGeometryViewPrivate, lambda: Rituals.callFrom(
        'Qt3DCore', 'ritual_ZN8Qt3DCore20QGeometryViewPrivateC1Ev',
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

  def update(self) -> None:
    """
    Calls Qt's 'void Qt3DCore::QGeometryViewPrivate::update()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3dcore-qgeometryviewprivate.html#update
    """
    #  void Qt3DCore::QGeometryViewPrivate::update()
    ritual = 'ritual_ZN8Qt3DCore20QGeometryViewPrivate6updateEv'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZN8Qt3DCore20QGeometryViewPrivate6updateEv'
    self.uglySide.call(ritual)

  def q_func(self) -> Optional[Qt3DCore.QGeometryView]:
    """
    Calls Qt's 'QGeometryView *Qt3DCore::QGeometryViewPrivate::q_func()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3dcore-qgeometryviewprivate.html#q_func

    Returns
    -------

    Optional[Qt3DCore.QGeometryView]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QGeometryView *Qt3DCore::QGeometryViewPrivate::q_func()
    address = self.uglySide.call(
        'ritual_ZN8Qt3DCore20QGeometryViewPrivate6q_funcEv',
    )
    return Qt3DCore.QGeometryView._cuteAt(address)
