"""
Qt3DRender::Render::Attribute binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  Qt3DRender/6.12.0/Qt3DRender/private/attribute_p.h, Qt 6.12.0. Changes
#  made here are lost.
#
#  Qt means Qt3DRender::Render::Attribute to be private: it declares the
#  class in a header it calls private. cutienator does not care. Qt hands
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


class Attribute(Qt3DRender.Render.BackendNode):
  """
  The cute side of Qt's Qt3DRender::Render::Attribute: a plain Python object
  standing in front of one C++ Qt3DRender::Render::Attribute.

  It is built on the cute 'Qt3DRender::Render::BackendNode', as Qt's
  Qt3DRender::Render::Attribute is built on Qt's
  Qt3DRender::Render::BackendNode, and has everything that class has.

  What exists
  -----------

  Every function of Qt's Qt3DRender::Render::Attribute that has a ritual and
  that Python can call so far, 14 names in all: 'cleanup',
  'syncFromFrontEnd', 'bufferId', 'name', 'nameId', 'vertexBaseType',
  'vertexSize', 'count', 'byteStride', 'byteOffset', 'divisor',
  'attributeType', 'isDirty', 'unsetDirty'. It can be made from Python, in 1
  way; see '__init__'. The data members of Qt's Qt3DRender::Render::Attribute
  that Python can read are attributes, 11 in all: 'm_bufferId', 'm_name',
  'm_nameId', 'm_vertexBaseType', 'm_vertexSize', 'm_count', 'm_byteStride',
  'm_byteOffset', 'm_divisor', 'm_attributeType', 'm_attributeDirty'; see the
  section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'Qt3DRender::Render::Attribute::~Attribute()': the destructor:
    Python never removes a C++ Qt3DRender::Render::Attribute.

  What to expect
  --------------

  - The C++ Qt3DRender::Render::Attribute is created at the first use, not by
    'Qt3DRender::Render::Attribute(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++ Qt3DRender::Render::Attribute.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'Qt3DRender::Render::Attribute'

  #  A C++ Qt3DRender::Render::Attribute Python makes is of a Cute++ class,
  #  in which Python can take functions over. This ritual hands one over; see
  #  'CuteMixin._takeOver'.
  __take_ritual__ = 'ritual_take_Qt3DRender_Render_Attribute'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's Qt3DRender::Render::Attribute, each read and
  #  written by rituals of its own. A member that is a value of a class is
  #  read in place: what reading it gives stands for the member itself, so a
  #  change made through it changes this object, as in C++. One that cannot
  #  be changed has no function writing it, and writing it is refused.
  m_bufferId = Field()
  m_name = Field()
  m_nameId = Field()
  m_vertexBaseType = Field()
  m_vertexSize = Field()
  m_count = Field()
  m_byteStride = Field()
  m_byteOffset = Field()
  m_divisor = Field()
  m_attributeType = Field()
  m_attributeDirty = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_bufferId.GET
  def _getM_bufferId(self) -> Qt3DCore.QNodeId:
    """
    Reads Qt's data member 'Qt3DCore::QNodeId
    Qt3DRender::Render::Attribute::m_bufferId' in place: what it gives stands
    for the member itself, and a change made through it changes this
    Qt3DRender::Render::Attribute. It keeps this object alive while it is
    held.
    """
    #  reads the data member Qt3DCore::QNodeId
    #      Qt3DRender::Render::Attribute::m_bufferId
    address = self.uglySide.call(
        'ritual_get_10Qt3DRender6Render9Attribute10m_bufferId',
    )
    return Qt3DCore.QNodeId._cuteInside(address, self)

  @m_name.GET
  def _getM_name(self) -> str:
    """
    Reads Qt's data member 'QString Qt3DRender::Render::Attribute::m_name'.
    """
    #  reads the data member QString Qt3DRender::Render::Attribute::m_name
    return self.uglySide.call(
        'ritual_get_10Qt3DRender6Render9Attribute6m_name',
    )

  @m_nameId.GET
  def _getM_nameId(self) -> int:
    """
    Reads Qt's data member 'int Qt3DRender::Render::Attribute::m_nameId'.
    """
    #  reads the data member int Qt3DRender::Render::Attribute::m_nameId
    return self.uglySide.call(
        'ritual_get_10Qt3DRender6Render9Attribute8m_nameId',
    )

  @m_vertexBaseType.GET
  def _getM_vertexBaseType(self) -> Qt3DCore.QAttribute.VertexBaseType:
    """
    Reads Qt's data member 'Qt3DCore::QAttribute::VertexBaseType
    Qt3DRender::Render::Attribute::m_vertexBaseType'.
    """
    #  reads the data member Qt3DCore::QAttribute::VertexBaseType
    #      Qt3DRender::Render::Attribute::m_vertexBaseType
    return Qt3DCore.QAttribute.VertexBaseType(self.uglySide.call(
        'ritual_get_10Qt3DRender6Render9Attribute16m_vertexBaseType',
    ))

  @m_vertexSize.GET
  def _getM_vertexSize(self) -> int:
    """
    Reads Qt's data member 'uint
    Qt3DRender::Render::Attribute::m_vertexSize'.
    """
    #  reads the data member uint Qt3DRender::Render::Attribute::m_vertexSize
    return self.uglySide.call(
        'ritual_get_10Qt3DRender6Render9Attribute12m_vertexSize',
    )

  @m_count.GET
  def _getM_count(self) -> int:
    """
    Reads Qt's data member 'uint Qt3DRender::Render::Attribute::m_count'.
    """
    #  reads the data member uint Qt3DRender::Render::Attribute::m_count
    return self.uglySide.call(
        'ritual_get_10Qt3DRender6Render9Attribute7m_count',
    )

  @m_byteStride.GET
  def _getM_byteStride(self) -> int:
    """
    Reads Qt's data member 'uint
    Qt3DRender::Render::Attribute::m_byteStride'.
    """
    #  reads the data member uint Qt3DRender::Render::Attribute::m_byteStride
    return self.uglySide.call(
        'ritual_get_10Qt3DRender6Render9Attribute12m_byteStride',
    )

  @m_byteOffset.GET
  def _getM_byteOffset(self) -> int:
    """
    Reads Qt's data member 'uint
    Qt3DRender::Render::Attribute::m_byteOffset'.
    """
    #  reads the data member uint Qt3DRender::Render::Attribute::m_byteOffset
    return self.uglySide.call(
        'ritual_get_10Qt3DRender6Render9Attribute12m_byteOffset',
    )

  @m_divisor.GET
  def _getM_divisor(self) -> int:
    """
    Reads Qt's data member 'uint Qt3DRender::Render::Attribute::m_divisor'.
    """
    #  reads the data member uint Qt3DRender::Render::Attribute::m_divisor
    return self.uglySide.call(
        'ritual_get_10Qt3DRender6Render9Attribute9m_divisor',
    )

  @m_attributeType.GET
  def _getM_attributeType(self) -> Qt3DCore.QAttribute.AttributeType:
    """
    Reads Qt's data member 'Qt3DCore::QAttribute::AttributeType
    Qt3DRender::Render::Attribute::m_attributeType'.
    """
    #  reads the data member Qt3DCore::QAttribute::AttributeType
    #      Qt3DRender::Render::Attribute::m_attributeType
    return Qt3DCore.QAttribute.AttributeType(self.uglySide.call(
        'ritual_get_10Qt3DRender6Render9Attribute15m_attributeType',
    ))

  @m_attributeDirty.GET
  def _getM_attributeDirty(self) -> bool:
    """
    Reads Qt's data member 'bool
    Qt3DRender::Render::Attribute::m_attributeDirty'.
    """
    #  reads the data member bool
    #      Qt3DRender::Render::Attribute::m_attributeDirty
    return self.uglySide.call(
        'ritual_get_10Qt3DRender6Render9Attribute16m_attributeDirty',
    )

  def bufferId(self) -> Qt3DCore.QNodeId:
    """
    Calls Qt's 'Qt3DCore::QNodeId Qt3DRender::Render::Attribute::bufferId()
    const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3drender-render-attribute.html#bufferId

    Returns
    -------

    Qt3DCore.QNodeId
      A new cute Qt3DCore::QNodeId around the copy Qt gave back. Python owns
      it.
    """
    #  Qt3DCore::QNodeId Qt3DRender::Render::Attribute::bufferId() const
    address = self.uglySide.call(
        'ritual_ZNK10Qt3DRender6Render9Attribute8bufferIdEv',
    )
    return Qt3DCore.QNodeId._cuteOwning(address)

  def name(self) -> str:
    """
    Calls Qt's 'QString Qt3DRender::Render::Attribute::name() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3drender-render-attribute.html#name

    Returns
    -------

    str
      The text Qt gave back.
    """
    #  QString Qt3DRender::Render::Attribute::name() const
    return self.uglySide.call(
        'ritual_ZNK10Qt3DRender6Render9Attribute4nameEv',
    )

  def nameId(self) -> int:
    """
    Calls Qt's 'int Qt3DRender::Render::Attribute::nameId() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3drender-render-attribute.html#nameId
    """
    #  int Qt3DRender::Render::Attribute::nameId() const
    return self.uglySide.call(
        'ritual_ZNK10Qt3DRender6Render9Attribute6nameIdEv',
    )

  def vertexBaseType(self) -> Qt3DCore.QAttribute.VertexBaseType:
    """
    Calls Qt's 'Qt3DCore::QAttribute::VertexBaseType
    Qt3DRender::Render::Attribute::vertexBaseType() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3drender-render-attribute.html#vertexBaseType

    Returns
    -------

    Qt3DCore.QAttribute.VertexBaseType
      The member standing for the number Qt gave back. For a number Qt gives
      no name it is the member without a name that
      'Qt3DCore.QAttribute.VertexBaseType(number)' gives.
    """
    #  Qt3DCore::QAttribute::VertexBaseType
    #      Qt3DRender::Render::Attribute::vertexBaseType() const
    return Qt3DCore.QAttribute.VertexBaseType(self.uglySide.call(
        'ritual_ZNK10Qt3DRender6Render9Attribute14vertexBaseTypeEv',
    ))

  def vertexSize(self) -> int:
    """
    Calls Qt's 'uint Qt3DRender::Render::Attribute::vertexSize() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3drender-render-attribute.html#vertexSize
    """
    #  uint Qt3DRender::Render::Attribute::vertexSize() const
    return self.uglySide.call(
        'ritual_ZNK10Qt3DRender6Render9Attribute10vertexSizeEv',
    )

  def count(self) -> int:
    """
    Calls Qt's 'uint Qt3DRender::Render::Attribute::count() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3drender-render-attribute.html#count
    """
    #  uint Qt3DRender::Render::Attribute::count() const
    return self.uglySide.call(
        'ritual_ZNK10Qt3DRender6Render9Attribute5countEv',
    )

  def byteStride(self) -> int:
    """
    Calls Qt's 'uint Qt3DRender::Render::Attribute::byteStride() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3drender-render-attribute.html#byteStride
    """
    #  uint Qt3DRender::Render::Attribute::byteStride() const
    return self.uglySide.call(
        'ritual_ZNK10Qt3DRender6Render9Attribute10byteStrideEv',
    )

  def byteOffset(self) -> int:
    """
    Calls Qt's 'uint Qt3DRender::Render::Attribute::byteOffset() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3drender-render-attribute.html#byteOffset
    """
    #  uint Qt3DRender::Render::Attribute::byteOffset() const
    return self.uglySide.call(
        'ritual_ZNK10Qt3DRender6Render9Attribute10byteOffsetEv',
    )

  def divisor(self) -> int:
    """
    Calls Qt's 'uint Qt3DRender::Render::Attribute::divisor() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3drender-render-attribute.html#divisor
    """
    #  uint Qt3DRender::Render::Attribute::divisor() const
    return self.uglySide.call(
        'ritual_ZNK10Qt3DRender6Render9Attribute7divisorEv',
    )

  def attributeType(self) -> Qt3DCore.QAttribute.AttributeType:
    """
    Calls Qt's 'Qt3DCore::QAttribute::AttributeType
    Qt3DRender::Render::Attribute::attributeType() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3drender-render-attribute.html#attributeType

    Returns
    -------

    Qt3DCore.QAttribute.AttributeType
      The member standing for the number Qt gave back. For a number Qt gives
      no name it is the member without a name that
      'Qt3DCore.QAttribute.AttributeType(number)' gives.
    """
    #  Qt3DCore::QAttribute::AttributeType
    #      Qt3DRender::Render::Attribute::attributeType() const
    return Qt3DCore.QAttribute.AttributeType(self.uglySide.call(
        'ritual_ZNK10Qt3DRender6Render9Attribute13attributeTypeEv',
    ))

  def isDirty(self) -> bool:
    """
    Calls Qt's 'bool Qt3DRender::Render::Attribute::isDirty() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3drender-render-attribute.html#isDirty
    """
    #  bool Qt3DRender::Render::Attribute::isDirty() const
    return self.uglySide.call(
        'ritual_ZNK10Qt3DRender6Render9Attribute7isDirtyEv',
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_bufferId.SET
  def _setM_bufferId(self, value: Qt3DCore.QNodeId) -> None:
    """
    Writes Qt's data member 'Qt3DCore::QNodeId
    Qt3DRender::Render::Attribute::m_bufferId'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    if not isinstance(value, Qt3DCore.QNodeId):
      raise TypeException('m_bufferId', value, Qt3DCore.QNodeId)
    #  writes the data member Qt3DCore::QNodeId
    #      Qt3DRender::Render::Attribute::m_bufferId
    self.uglySide.call(
        'ritual_set_10Qt3DRender6Render9Attribute10m_bufferId',
        self._valueOf(value),
    )

  @m_name.SET
  def _setM_name(self, value: str) -> None:
    """
    Writes Qt's data member 'QString Qt3DRender::Render::Attribute::m_name'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, str):
      raise TypeException('m_name', value, str)
    #  writes the data member QString Qt3DRender::Render::Attribute::m_name
    self.uglySide.call(
        'ritual_set_10Qt3DRender6Render9Attribute6m_name', value,
    )

  @m_nameId.SET
  def _setM_nameId(self, value: int) -> None:
    """
    Writes Qt's data member 'int Qt3DRender::Render::Attribute::m_nameId'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('m_nameId', value, int)
    #  writes the data member int Qt3DRender::Render::Attribute::m_nameId
    self.uglySide.call(
        'ritual_set_10Qt3DRender6Render9Attribute8m_nameId', value,
    )

  @m_vertexBaseType.SET
  def _setM_vertexBaseType(
      self,
      value: Qt3DCore.QAttribute.VertexBaseType,
  ) -> None:
    """
    Writes Qt's data member 'Qt3DCore::QAttribute::VertexBaseType
    Qt3DRender::Render::Attribute::m_vertexBaseType'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, Qt3DCore.QAttribute.VertexBaseType):
      raise TypeException(
          'm_vertexBaseType', value, Qt3DCore.QAttribute.VertexBaseType)
    #  writes the data member Qt3DCore::QAttribute::VertexBaseType
    #      Qt3DRender::Render::Attribute::m_vertexBaseType
    self.uglySide.call(
        'ritual_set_10Qt3DRender6Render9Attribute16m_vertexBaseType',
        value.value,
    )

  @m_vertexSize.SET
  def _setM_vertexSize(self, value: int) -> None:
    """
    Writes Qt's data member 'uint
    Qt3DRender::Render::Attribute::m_vertexSize'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('m_vertexSize', value, int)
    #  writes the data member uint
    #      Qt3DRender::Render::Attribute::m_vertexSize
    self.uglySide.call(
        'ritual_set_10Qt3DRender6Render9Attribute12m_vertexSize', value,
    )

  @m_count.SET
  def _setM_count(self, value: int) -> None:
    """
    Writes Qt's data member 'uint Qt3DRender::Render::Attribute::m_count'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('m_count', value, int)
    #  writes the data member uint Qt3DRender::Render::Attribute::m_count
    self.uglySide.call(
        'ritual_set_10Qt3DRender6Render9Attribute7m_count', value,
    )

  @m_byteStride.SET
  def _setM_byteStride(self, value: int) -> None:
    """
    Writes Qt's data member 'uint
    Qt3DRender::Render::Attribute::m_byteStride'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('m_byteStride', value, int)
    #  writes the data member uint
    #      Qt3DRender::Render::Attribute::m_byteStride
    self.uglySide.call(
        'ritual_set_10Qt3DRender6Render9Attribute12m_byteStride', value,
    )

  @m_byteOffset.SET
  def _setM_byteOffset(self, value: int) -> None:
    """
    Writes Qt's data member 'uint
    Qt3DRender::Render::Attribute::m_byteOffset'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('m_byteOffset', value, int)
    #  writes the data member uint
    #      Qt3DRender::Render::Attribute::m_byteOffset
    self.uglySide.call(
        'ritual_set_10Qt3DRender6Render9Attribute12m_byteOffset', value,
    )

  @m_divisor.SET
  def _setM_divisor(self, value: int) -> None:
    """
    Writes Qt's data member 'uint Qt3DRender::Render::Attribute::m_divisor'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('m_divisor', value, int)
    #  writes the data member uint Qt3DRender::Render::Attribute::m_divisor
    self.uglySide.call(
        'ritual_set_10Qt3DRender6Render9Attribute9m_divisor', value,
    )

  @m_attributeType.SET
  def _setM_attributeType(
      self,
      value: Qt3DCore.QAttribute.AttributeType,
  ) -> None:
    """
    Writes Qt's data member 'Qt3DCore::QAttribute::AttributeType
    Qt3DRender::Render::Attribute::m_attributeType'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, Qt3DCore.QAttribute.AttributeType):
      raise TypeException(
          'm_attributeType', value, Qt3DCore.QAttribute.AttributeType)
    #  writes the data member Qt3DCore::QAttribute::AttributeType
    #      Qt3DRender::Render::Attribute::m_attributeType
    self.uglySide.call(
        'ritual_set_10Qt3DRender6Render9Attribute15m_attributeType',
        value.value,
    )

  @m_attributeDirty.SET
  def _setM_attributeDirty(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool
    Qt3DRender::Render::Attribute::m_attributeDirty'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('m_attributeDirty', value, bool)
    #  writes the data member bool
    #      Qt3DRender::Render::Attribute::m_attributeDirty
    self.uglySide.call(
        'ritual_set_10Qt3DRender6Render9Attribute16m_attributeDirty', value,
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
    'Qt3DRender::Render::Attribute::Attribute()', which is called at the
    first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3drender-render-attribute.html#Attribute
    """
    #  Qt3DRender::Render::Attribute::Attribute()
    self._noteCreation(Attribute, lambda: Rituals.callFrom(
        'Qt3DRender', 'ritual_ZN10Qt3DRender6Render9AttributeC1Ev',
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

  def cleanup(self) -> None:
    """
    Calls Qt's 'void Qt3DRender::Render::Attribute::cleanup()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3drender-render-attribute.html#cleanup
    """
    #  void Qt3DRender::Render::Attribute::cleanup()
    self.uglySide.call('ritual_ZN10Qt3DRender6Render9Attribute7cleanupEv')

  @overload(WAIT['Qt3DCore.QNode'], bool)
  @overload(NoneType, bool)
  def syncFromFrontEnd(
      self,
      frontEnd: Optional[Qt3DCore.QNode],
      firstTime: bool,
  ) -> None:
    """
    Calls Qt's 'void Qt3DRender::Render::Attribute::syncFromFrontEnd(const
    Qt3DCore::QNode *frontEnd, bool firstTime)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3drender-render-attribute.html#syncFromFrontEnd

    Parameters
    ----------

    frontEnd : Optional[Qt3DCore.QNode]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    firstTime : bool
      Passed on as it is.
    """
    #  void Qt3DRender::Render::Attribute::syncFromFrontEnd(const
    #      Qt3DCore::QNode *frontEnd, bool firstTime)
    ritual = (
        'ritual_ZN10Qt3DRender6Render9Attribute16syncFromFrontEndEPKN8Qt3DC'
        'ore5QNodeEb')
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZN10Qt3DRender6Render9Attribute16syncFromFrontEndEPKN'
          '8Qt3DCore5QNodeEb')
    self.uglySide.call(ritual, self._addressOf(frontEnd), firstTime)

  def unsetDirty(self) -> None:
    """
    Calls Qt's 'void Qt3DRender::Render::Attribute::unsetDirty()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3drender-render-attribute.html#unsetDirty
    """
    #  void Qt3DRender::Render::Attribute::unsetDirty()
    self.uglySide.call(
        'ritual_ZN10Qt3DRender6Render9Attribute10unsetDirtyEv',
    )
