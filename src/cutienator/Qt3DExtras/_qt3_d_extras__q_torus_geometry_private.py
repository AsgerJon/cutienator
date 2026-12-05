"""
Qt3DExtras::QTorusGeometryPrivate binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  Qt3DExtras/6.12.0/Qt3DExtras/private/qtorusgeometry_p.h, Qt 6.12.0.
#  Changes made here are lost.
#
#  Qt means Qt3DExtras::QTorusGeometryPrivate to be private: it declares the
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
from . import Qt3DExtras

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Optional

  from ..QtCore import QByteArray

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class QTorusGeometryPrivate(Qt3DCore.QGeometryPrivate):
  """
  The cute side of Qt's Qt3DExtras::QTorusGeometryPrivate: a plain Python
  object standing in front of one C++ Qt3DExtras::QTorusGeometryPrivate.

  It is built on the cute 'Qt3DCore::QGeometryPrivate', as Qt's
  Qt3DExtras::QTorusGeometryPrivate is built on Qt's
  Qt3DCore::QGeometryPrivate, and has everything that class has.

  What exists
  -----------

  Every function of Qt's Qt3DExtras::QTorusGeometryPrivate that has a ritual
  and that Python can call so far, 4 names in all: 'init', 'q_func',
  'generateVertexData', 'generateIndexData'. It can be made from Python, in 1
  way; see '__init__'. The data members of Qt's
  Qt3DExtras::QTorusGeometryPrivate that Python can read are attributes, 11
  in all: 'm_rings', 'm_slices', 'm_radius', 'm_minorRadius',
  'm_positionAttribute', 'm_normalAttribute', 'm_texCoordAttribute',
  'm_tangentAttribute', 'm_indexAttribute', 'm_vertexBuffer',
  'm_indexBuffer'; see the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'const QTorusGeometry *Qt3DExtras::QTorusGeometryPrivate::q_func()
    const': takes in Python what 'QTorusGeometry
    *Qt3DExtras::QTorusGeometryPrivate::q_func()' takes.

  What to expect
  --------------

  - The C++ Qt3DExtras::QTorusGeometryPrivate is created at the first use,
    not by 'Qt3DExtras::QTorusGeometryPrivate(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++ Qt3DExtras::QTorusGeometryPrivate.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'Qt3DExtras::QTorusGeometryPrivate'

  #  A C++ Qt3DExtras::QTorusGeometryPrivate Python makes is of a Cute++
  #  class, in which Python can take functions over. This ritual hands one
  #  over; see 'CuteMixin._takeOver'.
  __take_ritual__ = 'ritual_take_Qt3DExtras_QTorusGeometryPrivate'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's Qt3DExtras::QTorusGeometryPrivate, each read
  #  and written by rituals of its own. A member that is a value of a class
  #  is read in place: what reading it gives stands for the member itself, so
  #  a change made through it changes this object, as in C++. One that cannot
  #  be changed has no function writing it, and writing it is refused.
  m_rings = Field()
  m_slices = Field()
  m_radius = Field()
  m_minorRadius = Field()
  m_positionAttribute = Field()
  m_normalAttribute = Field()
  m_texCoordAttribute = Field()
  m_tangentAttribute = Field()
  m_indexAttribute = Field()
  m_vertexBuffer = Field()
  m_indexBuffer = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_rings.GET
  def _getM_rings(self) -> int:
    """
    Reads Qt's data member 'int Qt3DExtras::QTorusGeometryPrivate::m_rings'.
    """
    #  reads the data member int Qt3DExtras::QTorusGeometryPrivate::m_rings
    return self.uglySide.call(
        'ritual_get_10Qt3DExtras21QTorusGeometryPrivate7m_rings',
    )

  @m_slices.GET
  def _getM_slices(self) -> int:
    """
    Reads Qt's data member 'int Qt3DExtras::QTorusGeometryPrivate::m_slices'.
    """
    #  reads the data member int Qt3DExtras::QTorusGeometryPrivate::m_slices
    return self.uglySide.call(
        'ritual_get_10Qt3DExtras21QTorusGeometryPrivate8m_slices',
    )

  @m_radius.GET
  def _getM_radius(self) -> float:
    """
    Reads Qt's data member 'float
    Qt3DExtras::QTorusGeometryPrivate::m_radius'.
    """
    #  reads the data member float
    #      Qt3DExtras::QTorusGeometryPrivate::m_radius
    return self.uglySide.call(
        'ritual_get_10Qt3DExtras21QTorusGeometryPrivate8m_radius',
    )

  @m_minorRadius.GET
  def _getM_minorRadius(self) -> float:
    """
    Reads Qt's data member 'float
    Qt3DExtras::QTorusGeometryPrivate::m_minorRadius'.
    """
    #  reads the data member float
    #      Qt3DExtras::QTorusGeometryPrivate::m_minorRadius
    return self.uglySide.call(
        'ritual_get_10Qt3DExtras21QTorusGeometryPrivate13m_minorRadius',
    )

  @m_positionAttribute.GET
  def _getM_positionAttribute(self) -> Optional[Qt3DCore.QAttribute]:
    """
    Reads Qt's data member 'Qt3DCore::QAttribute *
    Qt3DExtras::QTorusGeometryPrivate::m_positionAttribute'.
    """
    #  reads the data member Qt3DCore::QAttribute *
    #      Qt3DExtras::QTorusGeometryPrivate::m_positionAttribute
    address = self.uglySide.call(
        'ritual_get_10Qt3DExtras21QTorusGeometryPrivate19m_positionAttribut'
        'e',
    )
    return Qt3DCore.QAttribute._cuteAt(address)

  @m_normalAttribute.GET
  def _getM_normalAttribute(self) -> Optional[Qt3DCore.QAttribute]:
    """
    Reads Qt's data member 'Qt3DCore::QAttribute *
    Qt3DExtras::QTorusGeometryPrivate::m_normalAttribute'.
    """
    #  reads the data member Qt3DCore::QAttribute *
    #      Qt3DExtras::QTorusGeometryPrivate::m_normalAttribute
    address = self.uglySide.call(
        'ritual_get_10Qt3DExtras21QTorusGeometryPrivate17m_normalAttribute',
    )
    return Qt3DCore.QAttribute._cuteAt(address)

  @m_texCoordAttribute.GET
  def _getM_texCoordAttribute(self) -> Optional[Qt3DCore.QAttribute]:
    """
    Reads Qt's data member 'Qt3DCore::QAttribute *
    Qt3DExtras::QTorusGeometryPrivate::m_texCoordAttribute'.
    """
    #  reads the data member Qt3DCore::QAttribute *
    #      Qt3DExtras::QTorusGeometryPrivate::m_texCoordAttribute
    address = self.uglySide.call(
        'ritual_get_10Qt3DExtras21QTorusGeometryPrivate19m_texCoordAttribut'
        'e',
    )
    return Qt3DCore.QAttribute._cuteAt(address)

  @m_tangentAttribute.GET
  def _getM_tangentAttribute(self) -> Optional[Qt3DCore.QAttribute]:
    """
    Reads Qt's data member 'Qt3DCore::QAttribute *
    Qt3DExtras::QTorusGeometryPrivate::m_tangentAttribute'.
    """
    #  reads the data member Qt3DCore::QAttribute *
    #      Qt3DExtras::QTorusGeometryPrivate::m_tangentAttribute
    address = self.uglySide.call(
        'ritual_get_10Qt3DExtras21QTorusGeometryPrivate18m_tangentAttribute',
    )
    return Qt3DCore.QAttribute._cuteAt(address)

  @m_indexAttribute.GET
  def _getM_indexAttribute(self) -> Optional[Qt3DCore.QAttribute]:
    """
    Reads Qt's data member 'Qt3DCore::QAttribute *
    Qt3DExtras::QTorusGeometryPrivate::m_indexAttribute'.
    """
    #  reads the data member Qt3DCore::QAttribute *
    #      Qt3DExtras::QTorusGeometryPrivate::m_indexAttribute
    address = self.uglySide.call(
        'ritual_get_10Qt3DExtras21QTorusGeometryPrivate16m_indexAttribute',
    )
    return Qt3DCore.QAttribute._cuteAt(address)

  @m_vertexBuffer.GET
  def _getM_vertexBuffer(self) -> Optional[Qt3DCore.QBuffer]:
    """
    Reads Qt's data member 'Qt3DCore::QBuffer *
    Qt3DExtras::QTorusGeometryPrivate::m_vertexBuffer'.
    """
    #  reads the data member Qt3DCore::QBuffer *
    #      Qt3DExtras::QTorusGeometryPrivate::m_vertexBuffer
    address = self.uglySide.call(
        'ritual_get_10Qt3DExtras21QTorusGeometryPrivate14m_vertexBuffer',
    )
    return Qt3DCore.QBuffer._cuteAt(address)

  @m_indexBuffer.GET
  def _getM_indexBuffer(self) -> Optional[Qt3DCore.QBuffer]:
    """
    Reads Qt's data member 'Qt3DCore::QBuffer *
    Qt3DExtras::QTorusGeometryPrivate::m_indexBuffer'.
    """
    #  reads the data member Qt3DCore::QBuffer *
    #      Qt3DExtras::QTorusGeometryPrivate::m_indexBuffer
    address = self.uglySide.call(
        'ritual_get_10Qt3DExtras21QTorusGeometryPrivate13m_indexBuffer',
    )
    return Qt3DCore.QBuffer._cuteAt(address)

  def generateVertexData(self) -> QByteArray:
    """
    Calls Qt's 'QByteArray
    Qt3DExtras::QTorusGeometryPrivate::generateVertexData() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3dextras-qtorusgeometryprivate.html

    Returns
    -------

    QByteArray
      A new cute QByteArray around the copy Qt gave back. Python owns it.
    """
    #  QByteArray Qt3DExtras::QTorusGeometryPrivate::generateVertexData()
    #      const
    address = self.uglySide.call(
        'ritual_ZNK10Qt3DExtras21QTorusGeometryPrivate18generateVertexDataE'
        'v',
    )
    from ..QtCore import QByteArray
    return QByteArray._cuteOwning(address)

  def generateIndexData(self) -> QByteArray:
    """
    Calls Qt's 'QByteArray
    Qt3DExtras::QTorusGeometryPrivate::generateIndexData() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3dextras-qtorusgeometryprivate.html

    Returns
    -------

    QByteArray
      A new cute QByteArray around the copy Qt gave back. Python owns it.
    """
    #  QByteArray Qt3DExtras::QTorusGeometryPrivate::generateIndexData()
    #      const
    address = self.uglySide.call(
        'ritual_ZNK10Qt3DExtras21QTorusGeometryPrivate17generateIndexDataEv',
    )
    from ..QtCore import QByteArray
    return QByteArray._cuteOwning(address)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_rings.SET
  def _setM_rings(self, value: int) -> None:
    """
    Writes Qt's data member 'int Qt3DExtras::QTorusGeometryPrivate::m_rings'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('m_rings', value, int)
    #  writes the data member int Qt3DExtras::QTorusGeometryPrivate::m_rings
    self.uglySide.call(
        'ritual_set_10Qt3DExtras21QTorusGeometryPrivate7m_rings', value,
    )

  @m_slices.SET
  def _setM_slices(self, value: int) -> None:
    """
    Writes Qt's data member 'int
    Qt3DExtras::QTorusGeometryPrivate::m_slices'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('m_slices', value, int)
    #  writes the data member int Qt3DExtras::QTorusGeometryPrivate::m_slices
    self.uglySide.call(
        'ritual_set_10Qt3DExtras21QTorusGeometryPrivate8m_slices', value,
    )

  @m_radius.SET
  def _setM_radius(self, value: float) -> None:
    """
    Writes Qt's data member 'float
    Qt3DExtras::QTorusGeometryPrivate::m_radius'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (int, float)):
      raise TypeException('m_radius', value, int, float)
    #  writes the data member float
    #      Qt3DExtras::QTorusGeometryPrivate::m_radius
    self.uglySide.call(
        'ritual_set_10Qt3DExtras21QTorusGeometryPrivate8m_radius', value,
    )

  @m_minorRadius.SET
  def _setM_minorRadius(self, value: float) -> None:
    """
    Writes Qt's data member 'float
    Qt3DExtras::QTorusGeometryPrivate::m_minorRadius'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (int, float)):
      raise TypeException('m_minorRadius', value, int, float)
    #  writes the data member float
    #      Qt3DExtras::QTorusGeometryPrivate::m_minorRadius
    self.uglySide.call(
        'ritual_set_10Qt3DExtras21QTorusGeometryPrivate13m_minorRadius',
        value,
    )

  @m_positionAttribute.SET
  def _setM_positionAttribute(self, value: Qt3DCore.QAttribute) -> None:
    """
    Writes Qt's data member 'Qt3DCore::QAttribute *
    Qt3DExtras::QTorusGeometryPrivate::m_positionAttribute'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (Qt3DCore.QAttribute, NoneType)):
      raise TypeException(
          'm_positionAttribute', value, Qt3DCore.QAttribute, NoneType)
    #  writes the data member Qt3DCore::QAttribute *
    #      Qt3DExtras::QTorusGeometryPrivate::m_positionAttribute
    self.uglySide.call(
        'ritual_set_10Qt3DExtras21QTorusGeometryPrivate19m_positionAttribut'
        'e',
        self._addressOf(value),
    )

  @m_normalAttribute.SET
  def _setM_normalAttribute(self, value: Qt3DCore.QAttribute) -> None:
    """
    Writes Qt's data member 'Qt3DCore::QAttribute *
    Qt3DExtras::QTorusGeometryPrivate::m_normalAttribute'. Anything but what
    the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (Qt3DCore.QAttribute, NoneType)):
      raise TypeException(
          'm_normalAttribute', value, Qt3DCore.QAttribute, NoneType)
    #  writes the data member Qt3DCore::QAttribute *
    #      Qt3DExtras::QTorusGeometryPrivate::m_normalAttribute
    self.uglySide.call(
        'ritual_set_10Qt3DExtras21QTorusGeometryPrivate17m_normalAttribute',
        self._addressOf(value),
    )

  @m_texCoordAttribute.SET
  def _setM_texCoordAttribute(self, value: Qt3DCore.QAttribute) -> None:
    """
    Writes Qt's data member 'Qt3DCore::QAttribute *
    Qt3DExtras::QTorusGeometryPrivate::m_texCoordAttribute'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (Qt3DCore.QAttribute, NoneType)):
      raise TypeException(
          'm_texCoordAttribute', value, Qt3DCore.QAttribute, NoneType)
    #  writes the data member Qt3DCore::QAttribute *
    #      Qt3DExtras::QTorusGeometryPrivate::m_texCoordAttribute
    self.uglySide.call(
        'ritual_set_10Qt3DExtras21QTorusGeometryPrivate19m_texCoordAttribut'
        'e',
        self._addressOf(value),
    )

  @m_tangentAttribute.SET
  def _setM_tangentAttribute(self, value: Qt3DCore.QAttribute) -> None:
    """
    Writes Qt's data member 'Qt3DCore::QAttribute *
    Qt3DExtras::QTorusGeometryPrivate::m_tangentAttribute'. Anything but what
    the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (Qt3DCore.QAttribute, NoneType)):
      raise TypeException(
          'm_tangentAttribute', value, Qt3DCore.QAttribute, NoneType)
    #  writes the data member Qt3DCore::QAttribute *
    #      Qt3DExtras::QTorusGeometryPrivate::m_tangentAttribute
    self.uglySide.call(
        'ritual_set_10Qt3DExtras21QTorusGeometryPrivate18m_tangentAttribute',
        self._addressOf(value),
    )

  @m_indexAttribute.SET
  def _setM_indexAttribute(self, value: Qt3DCore.QAttribute) -> None:
    """
    Writes Qt's data member 'Qt3DCore::QAttribute *
    Qt3DExtras::QTorusGeometryPrivate::m_indexAttribute'. Anything but what
    the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (Qt3DCore.QAttribute, NoneType)):
      raise TypeException(
          'm_indexAttribute', value, Qt3DCore.QAttribute, NoneType)
    #  writes the data member Qt3DCore::QAttribute *
    #      Qt3DExtras::QTorusGeometryPrivate::m_indexAttribute
    self.uglySide.call(
        'ritual_set_10Qt3DExtras21QTorusGeometryPrivate16m_indexAttribute',
        self._addressOf(value),
    )

  @m_vertexBuffer.SET
  def _setM_vertexBuffer(self, value: Qt3DCore.QBuffer) -> None:
    """
    Writes Qt's data member 'Qt3DCore::QBuffer *
    Qt3DExtras::QTorusGeometryPrivate::m_vertexBuffer'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (Qt3DCore.QBuffer, NoneType)):
      raise TypeException(
          'm_vertexBuffer', value, Qt3DCore.QBuffer, NoneType)
    #  writes the data member Qt3DCore::QBuffer *
    #      Qt3DExtras::QTorusGeometryPrivate::m_vertexBuffer
    self.uglySide.call(
        'ritual_set_10Qt3DExtras21QTorusGeometryPrivate14m_vertexBuffer',
        self._addressOf(value),
    )

  @m_indexBuffer.SET
  def _setM_indexBuffer(self, value: Qt3DCore.QBuffer) -> None:
    """
    Writes Qt's data member 'Qt3DCore::QBuffer *
    Qt3DExtras::QTorusGeometryPrivate::m_indexBuffer'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (Qt3DCore.QBuffer, NoneType)):
      raise TypeException('m_indexBuffer', value, Qt3DCore.QBuffer, NoneType)
    #  writes the data member Qt3DCore::QBuffer *
    #      Qt3DExtras::QTorusGeometryPrivate::m_indexBuffer
    self.uglySide.call(
        'ritual_set_10Qt3DExtras21QTorusGeometryPrivate13m_indexBuffer',
        self._addressOf(value),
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
    'Qt3DExtras::QTorusGeometryPrivate::QTorusGeometryPrivate()', which is
    called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3dextras-qtorusgeometryprivate.html
    """
    #  Qt3DExtras::QTorusGeometryPrivate::QTorusGeometryPrivate()
    self._noteCreation(QTorusGeometryPrivate, lambda: Rituals.callFrom(
        'Qt3DExtras', 'ritual_ZN10Qt3DExtras21QTorusGeometryPrivateC1Ev',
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

  def init(self) -> None:
    """
    Calls Qt's 'void Qt3DExtras::QTorusGeometryPrivate::init()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3dextras-qtorusgeometryprivate.html#init
    """
    #  void Qt3DExtras::QTorusGeometryPrivate::init()
    self.uglySide.call('ritual_ZN10Qt3DExtras21QTorusGeometryPrivate4initEv')

  def q_func(self) -> Optional[Qt3DExtras.QTorusGeometry]:
    """
    Calls Qt's 'QTorusGeometry *Qt3DExtras::QTorusGeometryPrivate::q_func()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3dextras-qtorusgeometryprivate.html#q_func

    Returns
    -------

    Optional[Qt3DExtras.QTorusGeometry]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QTorusGeometry *Qt3DExtras::QTorusGeometryPrivate::q_func()
    address = self.uglySide.call(
        'ritual_ZN10Qt3DExtras21QTorusGeometryPrivate6q_funcEv',
    )
    return Qt3DExtras.QTorusGeometry._cuteAt(address)
