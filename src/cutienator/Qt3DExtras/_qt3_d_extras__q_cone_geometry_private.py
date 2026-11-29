"""
Qt3DExtras::QConeGeometryPrivate binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  Qt3DExtras/6.12.0/Qt3DExtras/private/qconegeometry_p.h, Qt 6.12.0. Changes
#  made here are lost.
#
#  Qt means Qt3DExtras::QConeGeometryPrivate to be private: it declares the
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
  from typing import Never, Optional

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class QConeGeometryPrivate(Qt3DCore.QGeometryPrivate):
  """
  The cute side of Qt's Qt3DExtras::QConeGeometryPrivate: a plain Python
  object standing in front of one C++ Qt3DExtras::QConeGeometryPrivate.

  It is built on the cute 'Qt3DCore::QGeometryPrivate', as Qt's
  Qt3DExtras::QConeGeometryPrivate is built on Qt's
  Qt3DCore::QGeometryPrivate, and has everything that class has.

  What exists
  -----------

  Every function of Qt's Qt3DExtras::QConeGeometryPrivate that has a ritual
  and that Python can call so far, 1 name in all: 'q_func'. It can be made
  from Python, in 1 way; see '__init__'. The data members of Qt's
  Qt3DExtras::QConeGeometryPrivate that Python can read are attributes, 14 in
  all: 'm_hasTopEndcap', 'm_hasBottomEndcap', 'm_rings', 'm_slices',
  'm_topRadius', 'm_bottomRadius', 'm_length', 'm_positionAttribute',
  'm_normalAttribute', 'm_texCoordAttribute', 'm_indexAttribute',
  'm_positionBuffer', 'm_vertexBuffer', 'm_indexBuffer'; see the section
  'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'const QConeGeometry *Qt3DExtras::QConeGeometryPrivate::q_func()
    const': takes in Python what 'QConeGeometry
    *Qt3DExtras::QConeGeometryPrivate::q_func()' takes.

  What has no ritual
  ------------------

  3 of the 6 functions Qt declares: 2 Qt's library has no name for it, and
  its code in Qt's source does not compile apart from its file; 1 leans on
  'Qt3DExtras.

  What to expect
  --------------

  - The C++ Qt3DExtras::QConeGeometryPrivate is created at the first use, not
    by 'Qt3DExtras::QConeGeometryPrivate(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++ Qt3DExtras::QConeGeometryPrivate.
  - Each name of Qt's Qt3DExtras::QConeGeometryPrivate that has no cute
    function yet, 'generateIndexData', 'generateVertexData', holds a function
    that raises 'NotImplementedError', and its docstring says why.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'Qt3DExtras::QConeGeometryPrivate'

  #  A C++ Qt3DExtras::QConeGeometryPrivate Python makes is of a C++ class of
  #  ours, in which Python can take functions over. This ritual hands one
  #  over; see 'CuteMixin._takeOver'.
  __take_ritual__ = 'ritual_take_Qt3DExtras_QConeGeometryPrivate'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's Qt3DExtras::QConeGeometryPrivate, each read and
  #  written by rituals of its own. A member that is a value of a class is
  #  read in place: what reading it gives stands for the member itself, so a
  #  change made through it changes this object, as in C++. One that cannot
  #  be changed has no function writing it, and writing it is refused.
  m_hasTopEndcap = Field()
  m_hasBottomEndcap = Field()
  m_rings = Field()
  m_slices = Field()
  m_topRadius = Field()
  m_bottomRadius = Field()
  m_length = Field()
  m_positionAttribute = Field()
  m_normalAttribute = Field()
  m_texCoordAttribute = Field()
  m_indexAttribute = Field()
  m_positionBuffer = Field()
  m_vertexBuffer = Field()
  m_indexBuffer = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_hasTopEndcap.GET
  def _getM_hasTopEndcap(self) -> bool:
    """
    Reads Qt's data member 'bool
    Qt3DExtras::QConeGeometryPrivate::m_hasTopEndcap'.
    """
    #  reads the data member bool
    #      Qt3DExtras::QConeGeometryPrivate::m_hasTopEndcap
    return self.uglySide.call(
        'ritual_get_10Qt3DExtras20QConeGeometryPrivate14m_hasTopEndcap',
    )

  @m_hasBottomEndcap.GET
  def _getM_hasBottomEndcap(self) -> bool:
    """
    Reads Qt's data member 'bool
    Qt3DExtras::QConeGeometryPrivate::m_hasBottomEndcap'.
    """
    #  reads the data member bool
    #      Qt3DExtras::QConeGeometryPrivate::m_hasBottomEndcap
    return self.uglySide.call(
        'ritual_get_10Qt3DExtras20QConeGeometryPrivate17m_hasBottomEndcap',
    )

  @m_rings.GET
  def _getM_rings(self) -> int:
    """
    Reads Qt's data member 'int Qt3DExtras::QConeGeometryPrivate::m_rings'.
    """
    #  reads the data member int Qt3DExtras::QConeGeometryPrivate::m_rings
    return self.uglySide.call(
        'ritual_get_10Qt3DExtras20QConeGeometryPrivate7m_rings',
    )

  @m_slices.GET
  def _getM_slices(self) -> int:
    """
    Reads Qt's data member 'int Qt3DExtras::QConeGeometryPrivate::m_slices'.
    """
    #  reads the data member int Qt3DExtras::QConeGeometryPrivate::m_slices
    return self.uglySide.call(
        'ritual_get_10Qt3DExtras20QConeGeometryPrivate8m_slices',
    )

  @m_topRadius.GET
  def _getM_topRadius(self) -> float:
    """
    Reads Qt's data member 'float
    Qt3DExtras::QConeGeometryPrivate::m_topRadius'.
    """
    #  reads the data member float
    #      Qt3DExtras::QConeGeometryPrivate::m_topRadius
    return self.uglySide.call(
        'ritual_get_10Qt3DExtras20QConeGeometryPrivate11m_topRadius',
    )

  @m_bottomRadius.GET
  def _getM_bottomRadius(self) -> float:
    """
    Reads Qt's data member 'float
    Qt3DExtras::QConeGeometryPrivate::m_bottomRadius'.
    """
    #  reads the data member float
    #      Qt3DExtras::QConeGeometryPrivate::m_bottomRadius
    return self.uglySide.call(
        'ritual_get_10Qt3DExtras20QConeGeometryPrivate14m_bottomRadius',
    )

  @m_length.GET
  def _getM_length(self) -> float:
    """
    Reads Qt's data member 'float
    Qt3DExtras::QConeGeometryPrivate::m_length'.
    """
    #  reads the data member float Qt3DExtras::QConeGeometryPrivate::m_length
    return self.uglySide.call(
        'ritual_get_10Qt3DExtras20QConeGeometryPrivate8m_length',
    )

  @m_positionAttribute.GET
  def _getM_positionAttribute(self) -> Optional[Qt3DCore.QAttribute]:
    """
    Reads Qt's data member 'Qt3DCore::QAttribute *
    Qt3DExtras::QConeGeometryPrivate::m_positionAttribute'.
    """
    #  reads the data member Qt3DCore::QAttribute *
    #      Qt3DExtras::QConeGeometryPrivate::m_positionAttribute
    address = self.uglySide.call(
        'ritual_get_10Qt3DExtras20QConeGeometryPrivate19m_positionAttribute',
    )
    return Qt3DCore.QAttribute._cuteAt(address)

  @m_normalAttribute.GET
  def _getM_normalAttribute(self) -> Optional[Qt3DCore.QAttribute]:
    """
    Reads Qt's data member 'Qt3DCore::QAttribute *
    Qt3DExtras::QConeGeometryPrivate::m_normalAttribute'.
    """
    #  reads the data member Qt3DCore::QAttribute *
    #      Qt3DExtras::QConeGeometryPrivate::m_normalAttribute
    address = self.uglySide.call(
        'ritual_get_10Qt3DExtras20QConeGeometryPrivate17m_normalAttribute',
    )
    return Qt3DCore.QAttribute._cuteAt(address)

  @m_texCoordAttribute.GET
  def _getM_texCoordAttribute(self) -> Optional[Qt3DCore.QAttribute]:
    """
    Reads Qt's data member 'Qt3DCore::QAttribute *
    Qt3DExtras::QConeGeometryPrivate::m_texCoordAttribute'.
    """
    #  reads the data member Qt3DCore::QAttribute *
    #      Qt3DExtras::QConeGeometryPrivate::m_texCoordAttribute
    address = self.uglySide.call(
        'ritual_get_10Qt3DExtras20QConeGeometryPrivate19m_texCoordAttribute',
    )
    return Qt3DCore.QAttribute._cuteAt(address)

  @m_indexAttribute.GET
  def _getM_indexAttribute(self) -> Optional[Qt3DCore.QAttribute]:
    """
    Reads Qt's data member 'Qt3DCore::QAttribute *
    Qt3DExtras::QConeGeometryPrivate::m_indexAttribute'.
    """
    #  reads the data member Qt3DCore::QAttribute *
    #      Qt3DExtras::QConeGeometryPrivate::m_indexAttribute
    address = self.uglySide.call(
        'ritual_get_10Qt3DExtras20QConeGeometryPrivate16m_indexAttribute',
    )
    return Qt3DCore.QAttribute._cuteAt(address)

  @m_positionBuffer.GET
  def _getM_positionBuffer(self) -> Optional[Qt3DCore.QBuffer]:
    """
    Reads Qt's data member 'Qt3DCore::QBuffer *
    Qt3DExtras::QConeGeometryPrivate::m_positionBuffer'.
    """
    #  reads the data member Qt3DCore::QBuffer *
    #      Qt3DExtras::QConeGeometryPrivate::m_positionBuffer
    address = self.uglySide.call(
        'ritual_get_10Qt3DExtras20QConeGeometryPrivate16m_positionBuffer',
    )
    return Qt3DCore.QBuffer._cuteAt(address)

  @m_vertexBuffer.GET
  def _getM_vertexBuffer(self) -> Optional[Qt3DCore.QBuffer]:
    """
    Reads Qt's data member 'Qt3DCore::QBuffer *
    Qt3DExtras::QConeGeometryPrivate::m_vertexBuffer'.
    """
    #  reads the data member Qt3DCore::QBuffer *
    #      Qt3DExtras::QConeGeometryPrivate::m_vertexBuffer
    address = self.uglySide.call(
        'ritual_get_10Qt3DExtras20QConeGeometryPrivate14m_vertexBuffer',
    )
    return Qt3DCore.QBuffer._cuteAt(address)

  @m_indexBuffer.GET
  def _getM_indexBuffer(self) -> Optional[Qt3DCore.QBuffer]:
    """
    Reads Qt's data member 'Qt3DCore::QBuffer *
    Qt3DExtras::QConeGeometryPrivate::m_indexBuffer'.
    """
    #  reads the data member Qt3DCore::QBuffer *
    #      Qt3DExtras::QConeGeometryPrivate::m_indexBuffer
    address = self.uglySide.call(
        'ritual_get_10Qt3DExtras20QConeGeometryPrivate13m_indexBuffer',
    )
    return Qt3DCore.QBuffer._cuteAt(address)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_hasTopEndcap.SET
  def _setM_hasTopEndcap(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool
    Qt3DExtras::QConeGeometryPrivate::m_hasTopEndcap'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('m_hasTopEndcap', value, bool)
    #  writes the data member bool
    #      Qt3DExtras::QConeGeometryPrivate::m_hasTopEndcap
    self.uglySide.call(
        'ritual_set_10Qt3DExtras20QConeGeometryPrivate14m_hasTopEndcap',
        value,
    )

  @m_hasBottomEndcap.SET
  def _setM_hasBottomEndcap(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool
    Qt3DExtras::QConeGeometryPrivate::m_hasBottomEndcap'. Anything but what
    the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('m_hasBottomEndcap', value, bool)
    #  writes the data member bool
    #      Qt3DExtras::QConeGeometryPrivate::m_hasBottomEndcap
    self.uglySide.call(
        'ritual_set_10Qt3DExtras20QConeGeometryPrivate17m_hasBottomEndcap',
        value,
    )

  @m_rings.SET
  def _setM_rings(self, value: int) -> None:
    """
    Writes Qt's data member 'int Qt3DExtras::QConeGeometryPrivate::m_rings'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('m_rings', value, int)
    #  writes the data member int Qt3DExtras::QConeGeometryPrivate::m_rings
    self.uglySide.call(
        'ritual_set_10Qt3DExtras20QConeGeometryPrivate7m_rings', value,
    )

  @m_slices.SET
  def _setM_slices(self, value: int) -> None:
    """
    Writes Qt's data member 'int Qt3DExtras::QConeGeometryPrivate::m_slices'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('m_slices', value, int)
    #  writes the data member int Qt3DExtras::QConeGeometryPrivate::m_slices
    self.uglySide.call(
        'ritual_set_10Qt3DExtras20QConeGeometryPrivate8m_slices', value,
    )

  @m_topRadius.SET
  def _setM_topRadius(self, value: float) -> None:
    """
    Writes Qt's data member 'float
    Qt3DExtras::QConeGeometryPrivate::m_topRadius'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (int, float)):
      raise TypeException('m_topRadius', value, int, float)
    #  writes the data member float
    #      Qt3DExtras::QConeGeometryPrivate::m_topRadius
    self.uglySide.call(
        'ritual_set_10Qt3DExtras20QConeGeometryPrivate11m_topRadius', value,
    )

  @m_bottomRadius.SET
  def _setM_bottomRadius(self, value: float) -> None:
    """
    Writes Qt's data member 'float
    Qt3DExtras::QConeGeometryPrivate::m_bottomRadius'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (int, float)):
      raise TypeException('m_bottomRadius', value, int, float)
    #  writes the data member float
    #      Qt3DExtras::QConeGeometryPrivate::m_bottomRadius
    self.uglySide.call(
        'ritual_set_10Qt3DExtras20QConeGeometryPrivate14m_bottomRadius',
        value,
    )

  @m_length.SET
  def _setM_length(self, value: float) -> None:
    """
    Writes Qt's data member 'float
    Qt3DExtras::QConeGeometryPrivate::m_length'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    if not isinstance(value, (int, float)):
      raise TypeException('m_length', value, int, float)
    #  writes the data member float
    #      Qt3DExtras::QConeGeometryPrivate::m_length
    self.uglySide.call(
        'ritual_set_10Qt3DExtras20QConeGeometryPrivate8m_length', value,
    )

  @m_positionAttribute.SET
  def _setM_positionAttribute(self, value: Qt3DCore.QAttribute) -> None:
    """
    Writes Qt's data member 'Qt3DCore::QAttribute *
    Qt3DExtras::QConeGeometryPrivate::m_positionAttribute'. Anything but what
    the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (Qt3DCore.QAttribute, NoneType)):
      raise TypeException(
          'm_positionAttribute', value, Qt3DCore.QAttribute, NoneType)
    #  writes the data member Qt3DCore::QAttribute *
    #      Qt3DExtras::QConeGeometryPrivate::m_positionAttribute
    self.uglySide.call(
        'ritual_set_10Qt3DExtras20QConeGeometryPrivate19m_positionAttribute',
        self._addressOf(value),
    )

  @m_normalAttribute.SET
  def _setM_normalAttribute(self, value: Qt3DCore.QAttribute) -> None:
    """
    Writes Qt's data member 'Qt3DCore::QAttribute *
    Qt3DExtras::QConeGeometryPrivate::m_normalAttribute'. Anything but what
    the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (Qt3DCore.QAttribute, NoneType)):
      raise TypeException(
          'm_normalAttribute', value, Qt3DCore.QAttribute, NoneType)
    #  writes the data member Qt3DCore::QAttribute *
    #      Qt3DExtras::QConeGeometryPrivate::m_normalAttribute
    self.uglySide.call(
        'ritual_set_10Qt3DExtras20QConeGeometryPrivate17m_normalAttribute',
        self._addressOf(value),
    )

  @m_texCoordAttribute.SET
  def _setM_texCoordAttribute(self, value: Qt3DCore.QAttribute) -> None:
    """
    Writes Qt's data member 'Qt3DCore::QAttribute *
    Qt3DExtras::QConeGeometryPrivate::m_texCoordAttribute'. Anything but what
    the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (Qt3DCore.QAttribute, NoneType)):
      raise TypeException(
          'm_texCoordAttribute', value, Qt3DCore.QAttribute, NoneType)
    #  writes the data member Qt3DCore::QAttribute *
    #      Qt3DExtras::QConeGeometryPrivate::m_texCoordAttribute
    self.uglySide.call(
        'ritual_set_10Qt3DExtras20QConeGeometryPrivate19m_texCoordAttribute',
        self._addressOf(value),
    )

  @m_indexAttribute.SET
  def _setM_indexAttribute(self, value: Qt3DCore.QAttribute) -> None:
    """
    Writes Qt's data member 'Qt3DCore::QAttribute *
    Qt3DExtras::QConeGeometryPrivate::m_indexAttribute'. Anything but what
    the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (Qt3DCore.QAttribute, NoneType)):
      raise TypeException(
          'm_indexAttribute', value, Qt3DCore.QAttribute, NoneType)
    #  writes the data member Qt3DCore::QAttribute *
    #      Qt3DExtras::QConeGeometryPrivate::m_indexAttribute
    self.uglySide.call(
        'ritual_set_10Qt3DExtras20QConeGeometryPrivate16m_indexAttribute',
        self._addressOf(value),
    )

  @m_positionBuffer.SET
  def _setM_positionBuffer(self, value: Qt3DCore.QBuffer) -> None:
    """
    Writes Qt's data member 'Qt3DCore::QBuffer *
    Qt3DExtras::QConeGeometryPrivate::m_positionBuffer'. Anything but what
    the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (Qt3DCore.QBuffer, NoneType)):
      raise TypeException(
          'm_positionBuffer', value, Qt3DCore.QBuffer, NoneType)
    #  writes the data member Qt3DCore::QBuffer *
    #      Qt3DExtras::QConeGeometryPrivate::m_positionBuffer
    self.uglySide.call(
        'ritual_set_10Qt3DExtras20QConeGeometryPrivate16m_positionBuffer',
        self._addressOf(value),
    )

  @m_vertexBuffer.SET
  def _setM_vertexBuffer(self, value: Qt3DCore.QBuffer) -> None:
    """
    Writes Qt's data member 'Qt3DCore::QBuffer *
    Qt3DExtras::QConeGeometryPrivate::m_vertexBuffer'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (Qt3DCore.QBuffer, NoneType)):
      raise TypeException(
          'm_vertexBuffer', value, Qt3DCore.QBuffer, NoneType)
    #  writes the data member Qt3DCore::QBuffer *
    #      Qt3DExtras::QConeGeometryPrivate::m_vertexBuffer
    self.uglySide.call(
        'ritual_set_10Qt3DExtras20QConeGeometryPrivate14m_vertexBuffer',
        self._addressOf(value),
    )

  @m_indexBuffer.SET
  def _setM_indexBuffer(self, value: Qt3DCore.QBuffer) -> None:
    """
    Writes Qt's data member 'Qt3DCore::QBuffer *
    Qt3DExtras::QConeGeometryPrivate::m_indexBuffer'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (Qt3DCore.QBuffer, NoneType)):
      raise TypeException('m_indexBuffer', value, Qt3DCore.QBuffer, NoneType)
    #  writes the data member Qt3DCore::QBuffer *
    #      Qt3DExtras::QConeGeometryPrivate::m_indexBuffer
    self.uglySide.call(
        'ritual_set_10Qt3DExtras20QConeGeometryPrivate13m_indexBuffer',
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
    'Qt3DExtras::QConeGeometryPrivate::QConeGeometryPrivate()', which is
    called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3dextras-qconegeometryprivate.html
    """
    #  Qt3DExtras::QConeGeometryPrivate::QConeGeometryPrivate()
    self._noteCreation(QConeGeometryPrivate, lambda: Rituals.call(
        'ritual_ZN10Qt3DExtras20QConeGeometryPrivateC1Ev',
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

  def q_func(self) -> Optional[Qt3DExtras.QConeGeometry]:
    """
    Calls Qt's 'QConeGeometry *Qt3DExtras::QConeGeometryPrivate::q_func()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3dextras-qconegeometryprivate.html#q_func

    Returns
    -------

    Optional[Qt3DExtras.QConeGeometry]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QConeGeometry *Qt3DExtras::QConeGeometryPrivate::q_func()
    address = self.uglySide.call(
        'ritual_ZN10Qt3DExtras20QConeGeometryPrivate6q_funcEv',
    )
    return Qt3DExtras.QConeGeometry._cuteAt(address)

  @staticmethod
  def generateIndexData(*__, **_) -> Never:
    """
    Qt's 'QByteArray Qt3DExtras::QConeGeometryPrivate::generateIndexData()
    const': Qt's library has no name for it, and its code in Qt's source does
    not compile apart from its file: use of undeclared identifier
    'faceCount'.
    """
    raise NotImplementedError(
        "'Qt3DExtras.QConeGeometryPrivate.generateIndexData' has no cute "
        "function yet. Qt's 'QByteArray "
        "Qt3DExtras::QConeGeometryPrivate::generateIndexData() const': Qt's "
        "library has no name for it, and its code in Qt's source does not "
        "compile apart from its file: use of undeclared identifier "
        "'faceCount'.")

  @staticmethod
  def generateVertexData(*__, **_) -> Never:
    """
    Qt's 'QByteArray Qt3DExtras::QConeGeometryPrivate::generateVertexData()
    const': Qt's library has no name for it, and its code in Qt's source does
    not compile apart from its file: use of undeclared identifier
    'vertexCount'.
    """
    raise NotImplementedError(
        "'Qt3DExtras.QConeGeometryPrivate.generateVertexData' has no cute "
        "function yet. Qt's 'QByteArray "
        "Qt3DExtras::QConeGeometryPrivate::generateVertexData() const': "
        "Qt's library has no name for it, and its code in Qt's source does "
        "not compile apart from its file: use of undeclared identifier "
        "'vertexCount'.")
