"""
Qt3DRender::QTextureDataUpdatePrivate binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  Qt3DRender/6.12.0/Qt3DRender/private/qtexturedataupdate_p.h, Qt 6.12.0.
#  Changes made here are lost.
#
#  Qt means Qt3DRender::QTextureDataUpdatePrivate to be private: it declares
#  the class in a header it calls private. cutienator does not care. Qt hands
#  objects of the class out all the same, and a class we are handed is a
#  class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.waitaminute import TypeException

from ..cute import WAIT
from ..occult import Rituals
from ..QtCore import QSharedData
from . import Qt3DRender

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Optional


class QTextureDataUpdatePrivate(QSharedData):
  """
  The cute side of Qt's Qt3DRender::QTextureDataUpdatePrivate: a plain Python
  object standing in front of one C++ Qt3DRender::QTextureDataUpdatePrivate.

  It is built on the cute 'QSharedData', as Qt's
  Qt3DRender::QTextureDataUpdatePrivate is built on Qt's QSharedData, and has
  everything that class has.

  C++ hands a Qt3DRender::QTextureDataUpdatePrivate around as a copy, so
  every C++ Qt3DRender::QTextureDataUpdatePrivate behind a cute one is
  Python's own: it is removed, by the ritual named in '__delete_ritual__',
  when the cute object goes.

  What exists
  -----------

  No function of Qt's Qt3DRender::QTextureDataUpdatePrivate yet. It can be
  made from Python, in 2 ways; see '__init__'. The data members of Qt's
  Qt3DRender::QTextureDataUpdatePrivate that Python can read are attributes,
  7 in all: 'm_x', 'm_y', 'm_z', 'm_layer', 'm_mipLevel', 'm_face', 'm_data';
  see the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's
    'Qt3DRender::QTextureDataUpdatePrivate::~QTextureDataUpdatePrivate()':
    the destructor: Python removes its C++
    Qt3DRender::QTextureDataUpdatePrivate by it, and has no other use for it.
  - Qt's 'writes the data member QTextureImageDataPtr
    Qt3DRender::QTextureDataUpdatePrivate::m_data': a data member of a type
    Python has no way to hand over yet.

  What to expect
  --------------

  - The C++ Qt3DRender::QTextureDataUpdatePrivate is created at the first
    use, not by 'Qt3DRender::QTextureDataUpdatePrivate(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a Qt3DRender::QTextureDataUpdatePrivate back gives a
    copy the ritual made for Python, in a new cute
    Qt3DRender::QTextureDataUpdatePrivate.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'Qt3DRender::QTextureDataUpdatePrivate'

  #  Qt's '~Qt3DRender::QTextureDataUpdatePrivate()'. Naming it makes this a
  #  value class: Python owns every C++ Qt3DRender::QTextureDataUpdatePrivate
  #  behind a cute one, and removes it by this ritual.
  __delete_ritual__ = 'ritual_ZN10Qt3DRender25QTextureDataUpdatePrivateD1Ev'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's Qt3DRender::QTextureDataUpdatePrivate, each
  #  read and written by rituals of its own. A member that is a value of a
  #  class is read in place: what reading it gives stands for the member
  #  itself, so a change made through it changes this object, as in C++. One
  #  that cannot be changed has no function writing it, and writing it is
  #  refused.
  m_x = Field()
  m_y = Field()
  m_z = Field()
  m_layer = Field()
  m_mipLevel = Field()
  m_face = Field()
  m_data = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_x.GET
  def _getM_x(self) -> int:
    """
    Reads Qt's data member 'int Qt3DRender::QTextureDataUpdatePrivate::m_x'.
    """
    #  reads the data member int Qt3DRender::QTextureDataUpdatePrivate::m_x
    return self.uglySide.call(
        'ritual_get_10Qt3DRender25QTextureDataUpdatePrivate3m_x',
    )

  @m_y.GET
  def _getM_y(self) -> int:
    """
    Reads Qt's data member 'int Qt3DRender::QTextureDataUpdatePrivate::m_y'.
    """
    #  reads the data member int Qt3DRender::QTextureDataUpdatePrivate::m_y
    return self.uglySide.call(
        'ritual_get_10Qt3DRender25QTextureDataUpdatePrivate3m_y',
    )

  @m_z.GET
  def _getM_z(self) -> int:
    """
    Reads Qt's data member 'int Qt3DRender::QTextureDataUpdatePrivate::m_z'.
    """
    #  reads the data member int Qt3DRender::QTextureDataUpdatePrivate::m_z
    return self.uglySide.call(
        'ritual_get_10Qt3DRender25QTextureDataUpdatePrivate3m_z',
    )

  @m_layer.GET
  def _getM_layer(self) -> int:
    """
    Reads Qt's data member 'int
    Qt3DRender::QTextureDataUpdatePrivate::m_layer'.
    """
    #  reads the data member int
    #      Qt3DRender::QTextureDataUpdatePrivate::m_layer
    return self.uglySide.call(
        'ritual_get_10Qt3DRender25QTextureDataUpdatePrivate7m_layer',
    )

  @m_mipLevel.GET
  def _getM_mipLevel(self) -> int:
    """
    Reads Qt's data member 'int
    Qt3DRender::QTextureDataUpdatePrivate::m_mipLevel'.
    """
    #  reads the data member int
    #      Qt3DRender::QTextureDataUpdatePrivate::m_mipLevel
    return self.uglySide.call(
        'ritual_get_10Qt3DRender25QTextureDataUpdatePrivate10m_mipLevel',
    )

  @m_face.GET
  def _getM_face(self) -> Qt3DRender.QAbstractTexture.CubeMapFace:
    """
    Reads Qt's data member 'Qt3DRender::QAbstractTexture::CubeMapFace
    Qt3DRender::QTextureDataUpdatePrivate::m_face'.
    """
    #  reads the data member QAbstractTexture::CubeMapFace
    #      Qt3DRender::QTextureDataUpdatePrivate::m_face
    return Qt3DRender.QAbstractTexture.CubeMapFace(self.uglySide.call(
        'ritual_get_10Qt3DRender25QTextureDataUpdatePrivate6m_face',
    ))

  @m_data.GET
  def _getM_data(self) -> Optional[Qt3DRender.QTextureImageData]:
    """
    Reads Qt's data member 'Qt3DRender::QTextureImageDataPtr
    Qt3DRender::QTextureDataUpdatePrivate::m_data'.
    """
    #  reads the data member QTextureImageDataPtr
    #      Qt3DRender::QTextureDataUpdatePrivate::m_data
    address = self.uglySide.call(
        'ritual_get_10Qt3DRender25QTextureDataUpdatePrivate6m_data',
    )
    return Qt3DRender.QTextureImageData._cuteShared(
        address,
        'Qt3DRender',
        (
            'Qt3DRender_QTextureDataUpdatePrivate__qsp_Qt3DRender_QTexture'
            'ImageData'))

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_x.SET
  def _setM_x(self, value: int) -> None:
    """
    Writes Qt's data member 'int Qt3DRender::QTextureDataUpdatePrivate::m_x'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('m_x', value, int)
    #  writes the data member int Qt3DRender::QTextureDataUpdatePrivate::m_x
    self.uglySide.call(
        'ritual_set_10Qt3DRender25QTextureDataUpdatePrivate3m_x', value,
    )

  @m_y.SET
  def _setM_y(self, value: int) -> None:
    """
    Writes Qt's data member 'int Qt3DRender::QTextureDataUpdatePrivate::m_y'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('m_y', value, int)
    #  writes the data member int Qt3DRender::QTextureDataUpdatePrivate::m_y
    self.uglySide.call(
        'ritual_set_10Qt3DRender25QTextureDataUpdatePrivate3m_y', value,
    )

  @m_z.SET
  def _setM_z(self, value: int) -> None:
    """
    Writes Qt's data member 'int Qt3DRender::QTextureDataUpdatePrivate::m_z'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('m_z', value, int)
    #  writes the data member int Qt3DRender::QTextureDataUpdatePrivate::m_z
    self.uglySide.call(
        'ritual_set_10Qt3DRender25QTextureDataUpdatePrivate3m_z', value,
    )

  @m_layer.SET
  def _setM_layer(self, value: int) -> None:
    """
    Writes Qt's data member 'int
    Qt3DRender::QTextureDataUpdatePrivate::m_layer'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('m_layer', value, int)
    #  writes the data member int
    #      Qt3DRender::QTextureDataUpdatePrivate::m_layer
    self.uglySide.call(
        'ritual_set_10Qt3DRender25QTextureDataUpdatePrivate7m_layer', value,
    )

  @m_mipLevel.SET
  def _setM_mipLevel(self, value: int) -> None:
    """
    Writes Qt's data member 'int
    Qt3DRender::QTextureDataUpdatePrivate::m_mipLevel'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('m_mipLevel', value, int)
    #  writes the data member int
    #      Qt3DRender::QTextureDataUpdatePrivate::m_mipLevel
    self.uglySide.call(
        'ritual_set_10Qt3DRender25QTextureDataUpdatePrivate10m_mipLevel',
        value,
    )

  @m_face.SET
  def _setM_face(
      self,
      value: Qt3DRender.QAbstractTexture.CubeMapFace,
  ) -> None:
    """
    Writes Qt's data member 'Qt3DRender::QAbstractTexture::CubeMapFace
    Qt3DRender::QTextureDataUpdatePrivate::m_face'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, Qt3DRender.QAbstractTexture.CubeMapFace):
      raise TypeException(
          'm_face', value, Qt3DRender.QAbstractTexture.CubeMapFace)
    #  writes the data member QAbstractTexture::CubeMapFace
    #      Qt3DRender::QTextureDataUpdatePrivate::m_face
    self.uglySide.call(
        'ritual_set_10Qt3DRender25QTextureDataUpdatePrivate6m_face',
        value.value,
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __copy__(self) -> QTextureDataUpdatePrivate:
    """
    Gives a new Qt3DRender::QTextureDataUpdatePrivate made by Qt's copy
    constructor: a C++ Qt3DRender::QTextureDataUpdatePrivate of its own,
    which Python owns, holding what this one holds.
    """
    return QTextureDataUpdatePrivate(self)

  def __deepcopy__(self, memo: dict) -> QTextureDataUpdatePrivate:
    """As '__copy__': C++ copies a Qt3DRender::QTextureDataUpdatePrivate whole."""
    return QTextureDataUpdatePrivate(self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload()
  def __init__(self) -> None:
    """
    Notes what was given, for Qt's
    'Qt3DRender::QTextureDataUpdatePrivate::QTextureDataUpdatePrivate()',
    which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3drender-qtexturedataupdateprivate.html
    """
    #  Qt3DRender::QTextureDataUpdatePrivate::QTextureDataUpdatePrivate()
    self._noteCreation(QTextureDataUpdatePrivate, lambda: Rituals.callFrom(
        'Qt3DRender', 'ritual_ZN10Qt3DRender25QTextureDataUpdatePrivateC1Ev',
    ))

  @overload(THIS)
  def __init__(self, other: QTextureDataUpdatePrivate) -> None:
    """
    Notes what was given, for Qt's
    'Qt3DRender::QTextureDataUpdatePrivate::QTextureDataUpdatePrivate(const
    Qt3DRender::QTextureDataUpdatePrivate &other)', which is called at the
    first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3drender-qtexturedataupdateprivate.html

    Parameters
    ----------

    other : QTextureDataUpdatePrivate
      Passed on as a value: Qt reads the C++
      Qt3DRender::QTextureDataUpdatePrivate, which stays Python's own.
    """
    #  Qt3DRender::QTextureDataUpdatePrivate::QTextureDataUpdatePrivate(const
    #      Qt3DRender::QTextureDataUpdatePrivate &other)
    self._noteCreation(QTextureDataUpdatePrivate, lambda: Rituals.callFrom(
        'Qt3DRender',
        'ritual_ZN10Qt3DRender25QTextureDataUpdatePrivateC1ERKS0_',
        self._valueOf(other),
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
