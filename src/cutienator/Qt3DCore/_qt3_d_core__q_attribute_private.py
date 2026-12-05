"""
Qt3DCore::QAttributePrivate binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  Qt3DCore/6.12.0/Qt3DCore/private/qattribute_p.h, Qt 6.12.0. Changes made
#  here are lost.
#
#  Qt means Qt3DCore::QAttributePrivate to be private: it declares the class
#  in a header it calls private. cutienator does not care. Qt hands objects
#  of the class out all the same, and a class we are handed is a class we
#  have.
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


class QAttributePrivate(Qt3DCore.QNodePrivate):
  """
  The cute side of Qt's Qt3DCore::QAttributePrivate: a plain Python object
  standing in front of one C++ Qt3DCore::QAttributePrivate.

  It is built on the cute 'Qt3DCore::QNodePrivate', as Qt's
  Qt3DCore::QAttributePrivate is built on Qt's Qt3DCore::QNodePrivate, and
  has everything that class has.

  What exists
  -----------

  Every function of Qt's Qt3DCore::QAttributePrivate that has a ritual and
  that Python can call so far, 3 names in all: 'q_func', 'update', 'get'. It
  can be made from Python, in 1 way; see '__init__'. The data members of Qt's
  Qt3DCore::QAttributePrivate that Python can read are attributes, 10 in all:
  'm_buffer', 'm_name', 'm_vertexBaseType', 'm_vertexSize', 'm_count',
  'm_byteStride', 'm_byteOffset', 'm_divisor', 'm_attributeType', 'm_dirty';
  see the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'const QAttribute *Qt3DCore::QAttributePrivate::q_func() const':
    takes in Python what 'QAttribute *Qt3DCore::QAttributePrivate::q_func()'
    takes.

  What to expect
  --------------

  - The C++ Qt3DCore::QAttributePrivate is created at the first use, not by
    'Qt3DCore::QAttributePrivate(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++ Qt3DCore::QAttributePrivate.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @staticmethod
  @overload(WAIT['Qt3DCore.QAttribute'])
  @overload(NoneType)
  def get(q: Optional[Qt3DCore.QAttribute]) -> Optional[QAttributePrivate]:
    """
    Calls Qt's 'QAttributePrivate
    *Qt3DCore::QAttributePrivate::get(QAttribute *q)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3dcore-qattributeprivate.html#get

    Parameters
    ----------

    q : Optional[Qt3DCore.QAttribute]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    Returns
    -------

    Optional[QAttributePrivate]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QAttributePrivate *Qt3DCore::QAttributePrivate::get(QAttribute *q)
    address = Rituals.callFrom(
        'Qt3DCore',
        'ritual_ZN8Qt3DCore17QAttributePrivate3getEPNS_10QAttributeE',
        CuteMixin._addressOf(q),
    )
    return QAttributePrivate._cuteAt(address)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'Qt3DCore::QAttributePrivate'

  #  A C++ Qt3DCore::QAttributePrivate Python makes is of a Cute++ class, in
  #  which Python can take functions over. This ritual hands one over; see
  #  'CuteMixin._takeOver'.
  __take_ritual__ = 'ritual_take_Qt3DCore_QAttributePrivate'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's Qt3DCore::QAttributePrivate, each read and
  #  written by rituals of its own. A member that is a value of a class is
  #  read in place: what reading it gives stands for the member itself, so a
  #  change made through it changes this object, as in C++. One that cannot
  #  be changed has no function writing it, and writing it is refused.
  m_buffer = Field()
  m_name = Field()
  m_vertexBaseType = Field()
  m_vertexSize = Field()
  m_count = Field()
  m_byteStride = Field()
  m_byteOffset = Field()
  m_divisor = Field()
  m_attributeType = Field()
  m_dirty = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_buffer.GET
  def _getM_buffer(self) -> Optional[Qt3DCore.QBuffer]:
    """
    Reads Qt's data member 'Qt3DCore::QBuffer *
    Qt3DCore::QAttributePrivate::m_buffer'.
    """
    #  reads the data member QBuffer * Qt3DCore::QAttributePrivate::m_buffer
    address = self.uglySide.call(
        'ritual_get_8Qt3DCore17QAttributePrivate8m_buffer',
    )
    return Qt3DCore.QBuffer._cuteAt(address)

  @m_name.GET
  def _getM_name(self) -> str:
    """
    Reads Qt's data member 'QString Qt3DCore::QAttributePrivate::m_name'.
    """
    #  reads the data member QString Qt3DCore::QAttributePrivate::m_name
    return self.uglySide.call(
        'ritual_get_8Qt3DCore17QAttributePrivate6m_name',
    )

  @m_vertexBaseType.GET
  def _getM_vertexBaseType(self) -> Qt3DCore.QAttribute.VertexBaseType:
    """
    Reads Qt's data member 'Qt3DCore::QAttribute::VertexBaseType
    Qt3DCore::QAttributePrivate::m_vertexBaseType'.
    """
    #  reads the data member QAttribute::VertexBaseType
    #      Qt3DCore::QAttributePrivate::m_vertexBaseType
    return Qt3DCore.QAttribute.VertexBaseType(self.uglySide.call(
        'ritual_get_8Qt3DCore17QAttributePrivate16m_vertexBaseType',
    ))

  @m_vertexSize.GET
  def _getM_vertexSize(self) -> int:
    """
    Reads Qt's data member 'uint Qt3DCore::QAttributePrivate::m_vertexSize'.
    """
    #  reads the data member uint Qt3DCore::QAttributePrivate::m_vertexSize
    return self.uglySide.call(
        'ritual_get_8Qt3DCore17QAttributePrivate12m_vertexSize',
    )

  @m_count.GET
  def _getM_count(self) -> int:
    """
    Reads Qt's data member 'uint Qt3DCore::QAttributePrivate::m_count'.
    """
    #  reads the data member uint Qt3DCore::QAttributePrivate::m_count
    return self.uglySide.call(
        'ritual_get_8Qt3DCore17QAttributePrivate7m_count',
    )

  @m_byteStride.GET
  def _getM_byteStride(self) -> int:
    """
    Reads Qt's data member 'uint Qt3DCore::QAttributePrivate::m_byteStride'.
    """
    #  reads the data member uint Qt3DCore::QAttributePrivate::m_byteStride
    return self.uglySide.call(
        'ritual_get_8Qt3DCore17QAttributePrivate12m_byteStride',
    )

  @m_byteOffset.GET
  def _getM_byteOffset(self) -> int:
    """
    Reads Qt's data member 'uint Qt3DCore::QAttributePrivate::m_byteOffset'.
    """
    #  reads the data member uint Qt3DCore::QAttributePrivate::m_byteOffset
    return self.uglySide.call(
        'ritual_get_8Qt3DCore17QAttributePrivate12m_byteOffset',
    )

  @m_divisor.GET
  def _getM_divisor(self) -> int:
    """
    Reads Qt's data member 'uint Qt3DCore::QAttributePrivate::m_divisor'.
    """
    #  reads the data member uint Qt3DCore::QAttributePrivate::m_divisor
    return self.uglySide.call(
        'ritual_get_8Qt3DCore17QAttributePrivate9m_divisor',
    )

  @m_attributeType.GET
  def _getM_attributeType(self) -> Qt3DCore.QAttribute.AttributeType:
    """
    Reads Qt's data member 'Qt3DCore::QAttribute::AttributeType
    Qt3DCore::QAttributePrivate::m_attributeType'.
    """
    #  reads the data member QAttribute::AttributeType
    #      Qt3DCore::QAttributePrivate::m_attributeType
    return Qt3DCore.QAttribute.AttributeType(self.uglySide.call(
        'ritual_get_8Qt3DCore17QAttributePrivate15m_attributeType',
    ))

  @m_dirty.GET
  def _getM_dirty(self) -> bool:
    """
    Reads Qt's data member 'bool Qt3DCore::QAttributePrivate::m_dirty'.
    """
    #  reads the data member bool Qt3DCore::QAttributePrivate::m_dirty
    return self.uglySide.call(
        'ritual_get_8Qt3DCore17QAttributePrivate7m_dirty',
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_buffer.SET
  def _setM_buffer(self, value: Qt3DCore.QBuffer) -> None:
    """
    Writes Qt's data member 'Qt3DCore::QBuffer *
    Qt3DCore::QAttributePrivate::m_buffer'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    if not isinstance(value, (Qt3DCore.QBuffer, NoneType)):
      raise TypeException('m_buffer', value, Qt3DCore.QBuffer, NoneType)
    #  writes the data member QBuffer * Qt3DCore::QAttributePrivate::m_buffer
    self.uglySide.call(
        'ritual_set_8Qt3DCore17QAttributePrivate8m_buffer',
        self._addressOf(value),
    )

  @m_name.SET
  def _setM_name(self, value: str) -> None:
    """
    Writes Qt's data member 'QString Qt3DCore::QAttributePrivate::m_name'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, str):
      raise TypeException('m_name', value, str)
    #  writes the data member QString Qt3DCore::QAttributePrivate::m_name
    self.uglySide.call(
        'ritual_set_8Qt3DCore17QAttributePrivate6m_name', value,
    )

  @m_vertexBaseType.SET
  def _setM_vertexBaseType(
      self,
      value: Qt3DCore.QAttribute.VertexBaseType,
  ) -> None:
    """
    Writes Qt's data member 'Qt3DCore::QAttribute::VertexBaseType
    Qt3DCore::QAttributePrivate::m_vertexBaseType'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, Qt3DCore.QAttribute.VertexBaseType):
      raise TypeException(
          'm_vertexBaseType', value, Qt3DCore.QAttribute.VertexBaseType)
    #  writes the data member QAttribute::VertexBaseType
    #      Qt3DCore::QAttributePrivate::m_vertexBaseType
    self.uglySide.call(
        'ritual_set_8Qt3DCore17QAttributePrivate16m_vertexBaseType',
        value.value,
    )

  @m_vertexSize.SET
  def _setM_vertexSize(self, value: int) -> None:
    """
    Writes Qt's data member 'uint Qt3DCore::QAttributePrivate::m_vertexSize'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('m_vertexSize', value, int)
    #  writes the data member uint Qt3DCore::QAttributePrivate::m_vertexSize
    self.uglySide.call(
        'ritual_set_8Qt3DCore17QAttributePrivate12m_vertexSize', value,
    )

  @m_count.SET
  def _setM_count(self, value: int) -> None:
    """
    Writes Qt's data member 'uint Qt3DCore::QAttributePrivate::m_count'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('m_count', value, int)
    #  writes the data member uint Qt3DCore::QAttributePrivate::m_count
    self.uglySide.call(
        'ritual_set_8Qt3DCore17QAttributePrivate7m_count', value,
    )

  @m_byteStride.SET
  def _setM_byteStride(self, value: int) -> None:
    """
    Writes Qt's data member 'uint Qt3DCore::QAttributePrivate::m_byteStride'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('m_byteStride', value, int)
    #  writes the data member uint Qt3DCore::QAttributePrivate::m_byteStride
    self.uglySide.call(
        'ritual_set_8Qt3DCore17QAttributePrivate12m_byteStride', value,
    )

  @m_byteOffset.SET
  def _setM_byteOffset(self, value: int) -> None:
    """
    Writes Qt's data member 'uint Qt3DCore::QAttributePrivate::m_byteOffset'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('m_byteOffset', value, int)
    #  writes the data member uint Qt3DCore::QAttributePrivate::m_byteOffset
    self.uglySide.call(
        'ritual_set_8Qt3DCore17QAttributePrivate12m_byteOffset', value,
    )

  @m_divisor.SET
  def _setM_divisor(self, value: int) -> None:
    """
    Writes Qt's data member 'uint Qt3DCore::QAttributePrivate::m_divisor'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('m_divisor', value, int)
    #  writes the data member uint Qt3DCore::QAttributePrivate::m_divisor
    self.uglySide.call(
        'ritual_set_8Qt3DCore17QAttributePrivate9m_divisor', value,
    )

  @m_attributeType.SET
  def _setM_attributeType(
      self,
      value: Qt3DCore.QAttribute.AttributeType,
  ) -> None:
    """
    Writes Qt's data member 'Qt3DCore::QAttribute::AttributeType
    Qt3DCore::QAttributePrivate::m_attributeType'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, Qt3DCore.QAttribute.AttributeType):
      raise TypeException(
          'm_attributeType', value, Qt3DCore.QAttribute.AttributeType)
    #  writes the data member QAttribute::AttributeType
    #      Qt3DCore::QAttributePrivate::m_attributeType
    self.uglySide.call(
        'ritual_set_8Qt3DCore17QAttributePrivate15m_attributeType',
        value.value,
    )

  @m_dirty.SET
  def _setM_dirty(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool Qt3DCore::QAttributePrivate::m_dirty'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('m_dirty', value, bool)
    #  writes the data member bool Qt3DCore::QAttributePrivate::m_dirty
    self.uglySide.call(
        'ritual_set_8Qt3DCore17QAttributePrivate7m_dirty', value,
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
    'Qt3DCore::QAttributePrivate::QAttributePrivate()', which is called at
    the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3dcore-qattributeprivate.html#QAttributePrivate
    """
    #  Qt3DCore::QAttributePrivate::QAttributePrivate()
    self._noteCreation(QAttributePrivate, lambda: Rituals.callFrom(
        'Qt3DCore', 'ritual_ZN8Qt3DCore17QAttributePrivateC1Ev',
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

  def q_func(self) -> Optional[Qt3DCore.QAttribute]:
    """
    Calls Qt's 'QAttribute *Qt3DCore::QAttributePrivate::q_func()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3dcore-qattributeprivate.html#q_func

    Returns
    -------

    Optional[Qt3DCore.QAttribute]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QAttribute *Qt3DCore::QAttributePrivate::q_func()
    address = self.uglySide.call(
        'ritual_ZN8Qt3DCore17QAttributePrivate6q_funcEv',
    )
    return Qt3DCore.QAttribute._cuteAt(address)

  def update(self) -> None:
    """
    Calls Qt's 'void Qt3DCore::QAttributePrivate::update()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3dcore-qattributeprivate.html#update
    """
    #  void Qt3DCore::QAttributePrivate::update()
    ritual = 'ritual_ZN8Qt3DCore17QAttributePrivate6updateEv'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZN8Qt3DCore17QAttributePrivate6updateEv'
    self.uglySide.call(ritual)
