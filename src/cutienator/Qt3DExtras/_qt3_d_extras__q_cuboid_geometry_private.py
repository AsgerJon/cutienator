"""
Qt3DExtras::QCuboidGeometryPrivate binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  Qt3DExtras/6.12.0/Qt3DExtras/private/qcuboidgeometry_p.h, Qt 6.12.0.
#  Changes made here are lost.
#
#  Qt means Qt3DExtras::QCuboidGeometryPrivate to be private: it declares the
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


class QCuboidGeometryPrivate(Qt3DCore.QGeometryPrivate):
  """
  The cute side of Qt's Qt3DExtras::QCuboidGeometryPrivate: a plain Python
  object standing in front of one C++ Qt3DExtras::QCuboidGeometryPrivate.

  It is built on the cute 'Qt3DCore::QGeometryPrivate', as Qt's
  Qt3DExtras::QCuboidGeometryPrivate is built on Qt's
  Qt3DCore::QGeometryPrivate, and has everything that class has.

  What exists
  -----------

  Every function of Qt's Qt3DExtras::QCuboidGeometryPrivate that has a ritual
  and that Python can call so far, 1 name in all: 'q_func'. It can be made
  from Python, in 1 way; see '__init__'. The data members of Qt's
  Qt3DExtras::QCuboidGeometryPrivate that Python can read are attributes, 13
  in all: 'm_xExtent', 'm_yExtent', 'm_zExtent', 'm_yzFaceResolution',
  'm_xzFaceResolution', 'm_xyFaceResolution', 'm_positionAttribute',
  'm_normalAttribute', 'm_texCoordAttribute', 'm_tangentAttribute',
  'm_indexAttribute', 'm_vertexBuffer', 'm_indexBuffer'; see the section
  'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'const QCuboidGeometry *Qt3DExtras::QCuboidGeometryPrivate::q_func()
    const': takes in Python what 'QCuboidGeometry
    *Qt3DExtras::QCuboidGeometryPrivate::q_func()' takes.

  What has no ritual
  ------------------

  3 of the 6 functions Qt declares: 2 Qt's library has no name for it, and
  its code in Qt's source does not compile apart from its file; 1 leans on
  'Qt3DExtras.

  What to expect
  --------------

  - The C++ Qt3DExtras::QCuboidGeometryPrivate is created at the first use,
    not by 'Qt3DExtras::QCuboidGeometryPrivate(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++ Qt3DExtras::QCuboidGeometryPrivate.
  - Each name of Qt's Qt3DExtras::QCuboidGeometryPrivate that has no cute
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
  __qt_class__ = 'Qt3DExtras::QCuboidGeometryPrivate'

  #  A C++ Qt3DExtras::QCuboidGeometryPrivate Python makes is of a C++ class
  #  of ours, in which Python can take functions over. This ritual hands one
  #  over; see 'CuteMixin._takeOver'.
  __take_ritual__ = 'ritual_take_Qt3DExtras_QCuboidGeometryPrivate'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's Qt3DExtras::QCuboidGeometryPrivate, each read
  #  and written by rituals of its own. A member that is a value of a class
  #  is read in place: what reading it gives stands for the member itself, so
  #  a change made through it changes this object, as in C++. One that cannot
  #  be changed has no function writing it, and writing it is refused.
  m_xExtent = Field()
  m_yExtent = Field()
  m_zExtent = Field()
  m_yzFaceResolution = Field()
  m_xzFaceResolution = Field()
  m_xyFaceResolution = Field()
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

  @m_xExtent.GET
  def _getM_xExtent(self) -> float:
    """
    Reads Qt's data member 'float
    Qt3DExtras::QCuboidGeometryPrivate::m_xExtent'.
    """
    #  reads the data member float
    #      Qt3DExtras::QCuboidGeometryPrivate::m_xExtent
    return self.uglySide.call(
        'ritual_get_10Qt3DExtras22QCuboidGeometryPrivate9m_xExtent',
    )

  @m_yExtent.GET
  def _getM_yExtent(self) -> float:
    """
    Reads Qt's data member 'float
    Qt3DExtras::QCuboidGeometryPrivate::m_yExtent'.
    """
    #  reads the data member float
    #      Qt3DExtras::QCuboidGeometryPrivate::m_yExtent
    return self.uglySide.call(
        'ritual_get_10Qt3DExtras22QCuboidGeometryPrivate9m_yExtent',
    )

  @m_zExtent.GET
  def _getM_zExtent(self) -> float:
    """
    Reads Qt's data member 'float
    Qt3DExtras::QCuboidGeometryPrivate::m_zExtent'.
    """
    #  reads the data member float
    #      Qt3DExtras::QCuboidGeometryPrivate::m_zExtent
    return self.uglySide.call(
        'ritual_get_10Qt3DExtras22QCuboidGeometryPrivate9m_zExtent',
    )

  @m_yzFaceResolution.GET
  def _getM_yzFaceResolution(self) -> QSize:
    """
    Reads Qt's data member 'QSize
    Qt3DExtras::QCuboidGeometryPrivate::m_yzFaceResolution' in place: what it
    gives stands for the member itself, and a change made through it changes
    this Qt3DExtras::QCuboidGeometryPrivate. It keeps this object alive while
    it is held.
    """
    #  reads the data member QSize
    #      Qt3DExtras::QCuboidGeometryPrivate::m_yzFaceResolution
    address = self.uglySide.call(
        'ritual_get_10Qt3DExtras22QCuboidGeometryPrivate18m_yzFaceResolutio'
        'n',
    )
    from ..QtCore import QSize
    return QSize._cuteInside(address, self)

  @m_xzFaceResolution.GET
  def _getM_xzFaceResolution(self) -> QSize:
    """
    Reads Qt's data member 'QSize
    Qt3DExtras::QCuboidGeometryPrivate::m_xzFaceResolution' in place: what it
    gives stands for the member itself, and a change made through it changes
    this Qt3DExtras::QCuboidGeometryPrivate. It keeps this object alive while
    it is held.
    """
    #  reads the data member QSize
    #      Qt3DExtras::QCuboidGeometryPrivate::m_xzFaceResolution
    address = self.uglySide.call(
        'ritual_get_10Qt3DExtras22QCuboidGeometryPrivate18m_xzFaceResolutio'
        'n',
    )
    from ..QtCore import QSize
    return QSize._cuteInside(address, self)

  @m_xyFaceResolution.GET
  def _getM_xyFaceResolution(self) -> QSize:
    """
    Reads Qt's data member 'QSize
    Qt3DExtras::QCuboidGeometryPrivate::m_xyFaceResolution' in place: what it
    gives stands for the member itself, and a change made through it changes
    this Qt3DExtras::QCuboidGeometryPrivate. It keeps this object alive while
    it is held.
    """
    #  reads the data member QSize
    #      Qt3DExtras::QCuboidGeometryPrivate::m_xyFaceResolution
    address = self.uglySide.call(
        'ritual_get_10Qt3DExtras22QCuboidGeometryPrivate18m_xyFaceResolutio'
        'n',
    )
    from ..QtCore import QSize
    return QSize._cuteInside(address, self)

  @m_positionAttribute.GET
  def _getM_positionAttribute(self) -> Optional[Qt3DCore.QAttribute]:
    """
    Reads Qt's data member 'Qt3DCore::QAttribute *
    Qt3DExtras::QCuboidGeometryPrivate::m_positionAttribute'.
    """
    #  reads the data member Qt3DCore::QAttribute *
    #      Qt3DExtras::QCuboidGeometryPrivate::m_positionAttribute
    address = self.uglySide.call(
        'ritual_get_10Qt3DExtras22QCuboidGeometryPrivate19m_positionAttribu'
        'te',
    )
    return Qt3DCore.QAttribute._cuteAt(address)

  @m_normalAttribute.GET
  def _getM_normalAttribute(self) -> Optional[Qt3DCore.QAttribute]:
    """
    Reads Qt's data member 'Qt3DCore::QAttribute *
    Qt3DExtras::QCuboidGeometryPrivate::m_normalAttribute'.
    """
    #  reads the data member Qt3DCore::QAttribute *
    #      Qt3DExtras::QCuboidGeometryPrivate::m_normalAttribute
    address = self.uglySide.call(
        'ritual_get_10Qt3DExtras22QCuboidGeometryPrivate17m_normalAttribute',
    )
    return Qt3DCore.QAttribute._cuteAt(address)

  @m_texCoordAttribute.GET
  def _getM_texCoordAttribute(self) -> Optional[Qt3DCore.QAttribute]:
    """
    Reads Qt's data member 'Qt3DCore::QAttribute *
    Qt3DExtras::QCuboidGeometryPrivate::m_texCoordAttribute'.
    """
    #  reads the data member Qt3DCore::QAttribute *
    #      Qt3DExtras::QCuboidGeometryPrivate::m_texCoordAttribute
    address = self.uglySide.call(
        'ritual_get_10Qt3DExtras22QCuboidGeometryPrivate19m_texCoordAttribu'
        'te',
    )
    return Qt3DCore.QAttribute._cuteAt(address)

  @m_tangentAttribute.GET
  def _getM_tangentAttribute(self) -> Optional[Qt3DCore.QAttribute]:
    """
    Reads Qt's data member 'Qt3DCore::QAttribute *
    Qt3DExtras::QCuboidGeometryPrivate::m_tangentAttribute'.
    """
    #  reads the data member Qt3DCore::QAttribute *
    #      Qt3DExtras::QCuboidGeometryPrivate::m_tangentAttribute
    address = self.uglySide.call(
        'ritual_get_10Qt3DExtras22QCuboidGeometryPrivate18m_tangentAttribut'
        'e',
    )
    return Qt3DCore.QAttribute._cuteAt(address)

  @m_indexAttribute.GET
  def _getM_indexAttribute(self) -> Optional[Qt3DCore.QAttribute]:
    """
    Reads Qt's data member 'Qt3DCore::QAttribute *
    Qt3DExtras::QCuboidGeometryPrivate::m_indexAttribute'.
    """
    #  reads the data member Qt3DCore::QAttribute *
    #      Qt3DExtras::QCuboidGeometryPrivate::m_indexAttribute
    address = self.uglySide.call(
        'ritual_get_10Qt3DExtras22QCuboidGeometryPrivate16m_indexAttribute',
    )
    return Qt3DCore.QAttribute._cuteAt(address)

  @m_vertexBuffer.GET
  def _getM_vertexBuffer(self) -> Optional[Qt3DCore.QBuffer]:
    """
    Reads Qt's data member 'Qt3DCore::QBuffer *
    Qt3DExtras::QCuboidGeometryPrivate::m_vertexBuffer'.
    """
    #  reads the data member Qt3DCore::QBuffer *
    #      Qt3DExtras::QCuboidGeometryPrivate::m_vertexBuffer
    address = self.uglySide.call(
        'ritual_get_10Qt3DExtras22QCuboidGeometryPrivate14m_vertexBuffer',
    )
    return Qt3DCore.QBuffer._cuteAt(address)

  @m_indexBuffer.GET
  def _getM_indexBuffer(self) -> Optional[Qt3DCore.QBuffer]:
    """
    Reads Qt's data member 'Qt3DCore::QBuffer *
    Qt3DExtras::QCuboidGeometryPrivate::m_indexBuffer'.
    """
    #  reads the data member Qt3DCore::QBuffer *
    #      Qt3DExtras::QCuboidGeometryPrivate::m_indexBuffer
    address = self.uglySide.call(
        'ritual_get_10Qt3DExtras22QCuboidGeometryPrivate13m_indexBuffer',
    )
    return Qt3DCore.QBuffer._cuteAt(address)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_xExtent.SET
  def _setM_xExtent(self, value: float) -> None:
    """
    Writes Qt's data member 'float
    Qt3DExtras::QCuboidGeometryPrivate::m_xExtent'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (int, float)):
      raise TypeException('m_xExtent', value, int, float)
    #  writes the data member float
    #      Qt3DExtras::QCuboidGeometryPrivate::m_xExtent
    self.uglySide.call(
        'ritual_set_10Qt3DExtras22QCuboidGeometryPrivate9m_xExtent', value,
    )

  @m_yExtent.SET
  def _setM_yExtent(self, value: float) -> None:
    """
    Writes Qt's data member 'float
    Qt3DExtras::QCuboidGeometryPrivate::m_yExtent'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (int, float)):
      raise TypeException('m_yExtent', value, int, float)
    #  writes the data member float
    #      Qt3DExtras::QCuboidGeometryPrivate::m_yExtent
    self.uglySide.call(
        'ritual_set_10Qt3DExtras22QCuboidGeometryPrivate9m_yExtent', value,
    )

  @m_zExtent.SET
  def _setM_zExtent(self, value: float) -> None:
    """
    Writes Qt's data member 'float
    Qt3DExtras::QCuboidGeometryPrivate::m_zExtent'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (int, float)):
      raise TypeException('m_zExtent', value, int, float)
    #  writes the data member float
    #      Qt3DExtras::QCuboidGeometryPrivate::m_zExtent
    self.uglySide.call(
        'ritual_set_10Qt3DExtras22QCuboidGeometryPrivate9m_zExtent', value,
    )

  @m_yzFaceResolution.SET
  def _setM_yzFaceResolution(self, value: QSize) -> None:
    """
    Writes Qt's data member 'QSize
    Qt3DExtras::QCuboidGeometryPrivate::m_yzFaceResolution'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    from ..QtCore import QSize
    if not isinstance(value, QSize):
      raise TypeException('m_yzFaceResolution', value, QSize)
    #  writes the data member QSize
    #      Qt3DExtras::QCuboidGeometryPrivate::m_yzFaceResolution
    self.uglySide.call(
        'ritual_set_10Qt3DExtras22QCuboidGeometryPrivate18m_yzFaceResolutio'
        'n',
        self._valueOf(value),
    )

  @m_xzFaceResolution.SET
  def _setM_xzFaceResolution(self, value: QSize) -> None:
    """
    Writes Qt's data member 'QSize
    Qt3DExtras::QCuboidGeometryPrivate::m_xzFaceResolution'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    from ..QtCore import QSize
    if not isinstance(value, QSize):
      raise TypeException('m_xzFaceResolution', value, QSize)
    #  writes the data member QSize
    #      Qt3DExtras::QCuboidGeometryPrivate::m_xzFaceResolution
    self.uglySide.call(
        'ritual_set_10Qt3DExtras22QCuboidGeometryPrivate18m_xzFaceResolutio'
        'n',
        self._valueOf(value),
    )

  @m_xyFaceResolution.SET
  def _setM_xyFaceResolution(self, value: QSize) -> None:
    """
    Writes Qt's data member 'QSize
    Qt3DExtras::QCuboidGeometryPrivate::m_xyFaceResolution'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    from ..QtCore import QSize
    if not isinstance(value, QSize):
      raise TypeException('m_xyFaceResolution', value, QSize)
    #  writes the data member QSize
    #      Qt3DExtras::QCuboidGeometryPrivate::m_xyFaceResolution
    self.uglySide.call(
        'ritual_set_10Qt3DExtras22QCuboidGeometryPrivate18m_xyFaceResolutio'
        'n',
        self._valueOf(value),
    )

  @m_positionAttribute.SET
  def _setM_positionAttribute(self, value: Qt3DCore.QAttribute) -> None:
    """
    Writes Qt's data member 'Qt3DCore::QAttribute *
    Qt3DExtras::QCuboidGeometryPrivate::m_positionAttribute'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (Qt3DCore.QAttribute, NoneType)):
      raise TypeException(
          'm_positionAttribute', value, Qt3DCore.QAttribute, NoneType)
    #  writes the data member Qt3DCore::QAttribute *
    #      Qt3DExtras::QCuboidGeometryPrivate::m_positionAttribute
    self.uglySide.call(
        'ritual_set_10Qt3DExtras22QCuboidGeometryPrivate19m_positionAttribu'
        'te',
        self._addressOf(value),
    )

  @m_normalAttribute.SET
  def _setM_normalAttribute(self, value: Qt3DCore.QAttribute) -> None:
    """
    Writes Qt's data member 'Qt3DCore::QAttribute *
    Qt3DExtras::QCuboidGeometryPrivate::m_normalAttribute'. Anything but what
    the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (Qt3DCore.QAttribute, NoneType)):
      raise TypeException(
          'm_normalAttribute', value, Qt3DCore.QAttribute, NoneType)
    #  writes the data member Qt3DCore::QAttribute *
    #      Qt3DExtras::QCuboidGeometryPrivate::m_normalAttribute
    self.uglySide.call(
        'ritual_set_10Qt3DExtras22QCuboidGeometryPrivate17m_normalAttribute',
        self._addressOf(value),
    )

  @m_texCoordAttribute.SET
  def _setM_texCoordAttribute(self, value: Qt3DCore.QAttribute) -> None:
    """
    Writes Qt's data member 'Qt3DCore::QAttribute *
    Qt3DExtras::QCuboidGeometryPrivate::m_texCoordAttribute'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (Qt3DCore.QAttribute, NoneType)):
      raise TypeException(
          'm_texCoordAttribute', value, Qt3DCore.QAttribute, NoneType)
    #  writes the data member Qt3DCore::QAttribute *
    #      Qt3DExtras::QCuboidGeometryPrivate::m_texCoordAttribute
    self.uglySide.call(
        'ritual_set_10Qt3DExtras22QCuboidGeometryPrivate19m_texCoordAttribu'
        'te',
        self._addressOf(value),
    )

  @m_tangentAttribute.SET
  def _setM_tangentAttribute(self, value: Qt3DCore.QAttribute) -> None:
    """
    Writes Qt's data member 'Qt3DCore::QAttribute *
    Qt3DExtras::QCuboidGeometryPrivate::m_tangentAttribute'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (Qt3DCore.QAttribute, NoneType)):
      raise TypeException(
          'm_tangentAttribute', value, Qt3DCore.QAttribute, NoneType)
    #  writes the data member Qt3DCore::QAttribute *
    #      Qt3DExtras::QCuboidGeometryPrivate::m_tangentAttribute
    self.uglySide.call(
        'ritual_set_10Qt3DExtras22QCuboidGeometryPrivate18m_tangentAttribut'
        'e',
        self._addressOf(value),
    )

  @m_indexAttribute.SET
  def _setM_indexAttribute(self, value: Qt3DCore.QAttribute) -> None:
    """
    Writes Qt's data member 'Qt3DCore::QAttribute *
    Qt3DExtras::QCuboidGeometryPrivate::m_indexAttribute'. Anything but what
    the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (Qt3DCore.QAttribute, NoneType)):
      raise TypeException(
          'm_indexAttribute', value, Qt3DCore.QAttribute, NoneType)
    #  writes the data member Qt3DCore::QAttribute *
    #      Qt3DExtras::QCuboidGeometryPrivate::m_indexAttribute
    self.uglySide.call(
        'ritual_set_10Qt3DExtras22QCuboidGeometryPrivate16m_indexAttribute',
        self._addressOf(value),
    )

  @m_vertexBuffer.SET
  def _setM_vertexBuffer(self, value: Qt3DCore.QBuffer) -> None:
    """
    Writes Qt's data member 'Qt3DCore::QBuffer *
    Qt3DExtras::QCuboidGeometryPrivate::m_vertexBuffer'. Anything but what
    the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (Qt3DCore.QBuffer, NoneType)):
      raise TypeException(
          'm_vertexBuffer', value, Qt3DCore.QBuffer, NoneType)
    #  writes the data member Qt3DCore::QBuffer *
    #      Qt3DExtras::QCuboidGeometryPrivate::m_vertexBuffer
    self.uglySide.call(
        'ritual_set_10Qt3DExtras22QCuboidGeometryPrivate14m_vertexBuffer',
        self._addressOf(value),
    )

  @m_indexBuffer.SET
  def _setM_indexBuffer(self, value: Qt3DCore.QBuffer) -> None:
    """
    Writes Qt's data member 'Qt3DCore::QBuffer *
    Qt3DExtras::QCuboidGeometryPrivate::m_indexBuffer'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (Qt3DCore.QBuffer, NoneType)):
      raise TypeException('m_indexBuffer', value, Qt3DCore.QBuffer, NoneType)
    #  writes the data member Qt3DCore::QBuffer *
    #      Qt3DExtras::QCuboidGeometryPrivate::m_indexBuffer
    self.uglySide.call(
        'ritual_set_10Qt3DExtras22QCuboidGeometryPrivate13m_indexBuffer',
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
    'Qt3DExtras::QCuboidGeometryPrivate::QCuboidGeometryPrivate()', which is
    called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3dextras-qcuboidgeometryprivate.html
    """
    #  Qt3DExtras::QCuboidGeometryPrivate::QCuboidGeometryPrivate()
    self._noteCreation(QCuboidGeometryPrivate, lambda: Rituals.call(
        'ritual_ZN10Qt3DExtras22QCuboidGeometryPrivateC1Ev',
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

  def q_func(self) -> Optional[Qt3DExtras.QCuboidGeometry]:
    """
    Calls Qt's 'QCuboidGeometry
    *Qt3DExtras::QCuboidGeometryPrivate::q_func()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3dextras-qcuboidgeometryprivate.html#q_func

    Returns
    -------

    Optional[Qt3DExtras.QCuboidGeometry]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QCuboidGeometry *Qt3DExtras::QCuboidGeometryPrivate::q_func()
    address = self.uglySide.call(
        'ritual_ZN10Qt3DExtras22QCuboidGeometryPrivate6q_funcEv',
    )
    return Qt3DExtras.QCuboidGeometry._cuteAt(address)

  @staticmethod
  def generateIndexData(*__, **_) -> Never:
    """
    Qt's 'QByteArray Qt3DExtras::QCuboidGeometryPrivate::generateIndexData()
    const': Qt's library has no name for it, and its code in Qt's source does
    not compile apart from its file: use of undeclared identifier
    'createCuboidIndexData'; did you mean 'createPlaneIndexData'?.
    """
    raise NotImplementedError(
        "'Qt3DExtras.QCuboidGeometryPrivate.generateIndexData' has no cute "
        "function yet. Qt's 'QByteArray "
        "Qt3DExtras::QCuboidGeometryPrivate::generateIndexData() const': "
        "Qt's library has no name for it, and its code in Qt's source does "
        "not compile apart from its file: use of undeclared identifier "
        "'createCuboidIndexData'; did you mean 'createPlaneIndexData'?.")

  @staticmethod
  def generateVertexData(*__, **_) -> Never:
    """
    Qt's 'QByteArray Qt3DExtras::QCuboidGeometryPrivate::generateVertexData()
    const': Qt's library has no name for it, and its code in Qt's source does
    not compile apart from its file: use of undeclared identifier
    'createCuboidVertexData'; did you mean 'createPlaneVertexData'?.
    """
    raise NotImplementedError(
        "'Qt3DExtras.QCuboidGeometryPrivate.generateVertexData' has no cute "
        "function yet. Qt's 'QByteArray "
        "Qt3DExtras::QCuboidGeometryPrivate::generateVertexData() const': "
        "Qt's library has no name for it, and its code in Qt's source does "
        "not compile apart from its file: use of undeclared identifier "
        "'createCuboidVertexData'; did you mean 'createPlaneVertexData'?.")
