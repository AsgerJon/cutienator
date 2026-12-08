"""
Qt3DRender::QShaderImagePrivate binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  Qt3DRender/6.12.0/Qt3DRender/private/qshaderimage_p.h, Qt 6.12.0. Changes
#  made here are lost.
#
#  Qt means Qt3DRender::QShaderImagePrivate to be private: it declares the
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


class QShaderImagePrivate(Qt3DCore.QNodePrivate):
  """
  The cute side of Qt's Qt3DRender::QShaderImagePrivate: a plain Python
  object standing in front of one C++ Qt3DRender::QShaderImagePrivate.

  It is built on the cute 'Qt3DCore::QNodePrivate', as Qt's
  Qt3DRender::QShaderImagePrivate is built on Qt's Qt3DCore::QNodePrivate,
  and has everything that class has.

  What exists
  -----------

  Every function of Qt's Qt3DRender::QShaderImagePrivate that has a ritual
  and that Python can call so far, 1 name in all: 'q_func'. It can be made
  from Python, in 1 way; see '__init__'. The data members of Qt's
  Qt3DRender::QShaderImagePrivate that Python can read are attributes, 6 in
  all: 'm_texture', 'm_mipLevel', 'm_layer', 'm_access', 'm_format',
  'm_layered'; see the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'Qt3DRender::QShaderImagePrivate::~QShaderImagePrivate()': the
    destructor: Python never removes a C++ Qt3DRender::QShaderImagePrivate.
  - Qt's 'const QShaderImage *Qt3DRender::QShaderImagePrivate::q_func()
    const': takes in Python what 'QShaderImage
    *Qt3DRender::QShaderImagePrivate::q_func()' takes.

  What to expect
  --------------

  - The C++ Qt3DRender::QShaderImagePrivate is created at the first use, not
    by 'Qt3DRender::QShaderImagePrivate(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++ Qt3DRender::QShaderImagePrivate.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'Qt3DRender::QShaderImagePrivate'

  #  A C++ Qt3DRender::QShaderImagePrivate Python makes is of a Cute++ class,
  #  in which Python can take functions over. This ritual hands one over; see
  #  'CuteMixin._takeOver'.
  __take_ritual__ = 'ritual_take_Qt3DRender_QShaderImagePrivate'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's Qt3DRender::QShaderImagePrivate, each read and
  #  written by rituals of its own. A member that is a value of a class is
  #  read in place: what reading it gives stands for the member itself, so a
  #  change made through it changes this object, as in C++. One that cannot
  #  be changed has no function writing it, and writing it is refused.
  m_texture = Field()
  m_mipLevel = Field()
  m_layer = Field()
  m_access = Field()
  m_format = Field()
  m_layered = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_texture.GET
  def _getM_texture(self) -> Optional[Qt3DRender.QAbstractTexture]:
    """
    Reads Qt's data member 'Qt3DRender::QAbstractTexture *
    Qt3DRender::QShaderImagePrivate::m_texture'.
    """
    #  reads the data member Qt3DRender::QAbstractTexture *
    #      Qt3DRender::QShaderImagePrivate::m_texture
    address = self.uglySide.call(
        'ritual_get_10Qt3DRender19QShaderImagePrivate9m_texture',
    )
    return Qt3DRender.QAbstractTexture._cuteAt(address)

  @m_mipLevel.GET
  def _getM_mipLevel(self) -> int:
    """
    Reads Qt's data member 'int Qt3DRender::QShaderImagePrivate::m_mipLevel'.
    """
    #  reads the data member int Qt3DRender::QShaderImagePrivate::m_mipLevel
    return self.uglySide.call(
        'ritual_get_10Qt3DRender19QShaderImagePrivate10m_mipLevel',
    )

  @m_layer.GET
  def _getM_layer(self) -> int:
    """
    Reads Qt's data member 'int Qt3DRender::QShaderImagePrivate::m_layer'.
    """
    #  reads the data member int Qt3DRender::QShaderImagePrivate::m_layer
    return self.uglySide.call(
        'ritual_get_10Qt3DRender19QShaderImagePrivate7m_layer',
    )

  @m_access.GET
  def _getM_access(self) -> Qt3DRender.QShaderImage.Access:
    """
    Reads Qt's data member 'Qt3DRender::QShaderImage::Access
    Qt3DRender::QShaderImagePrivate::m_access'.
    """
    #  reads the data member QShaderImage::Access
    #      Qt3DRender::QShaderImagePrivate::m_access
    return Qt3DRender.QShaderImage.Access(self.uglySide.call(
        'ritual_get_10Qt3DRender19QShaderImagePrivate8m_access',
    ))

  @m_format.GET
  def _getM_format(self) -> Qt3DRender.QShaderImage.ImageFormat:
    """
    Reads Qt's data member 'Qt3DRender::QShaderImage::ImageFormat
    Qt3DRender::QShaderImagePrivate::m_format'.
    """
    #  reads the data member QShaderImage::ImageFormat
    #      Qt3DRender::QShaderImagePrivate::m_format
    return Qt3DRender.QShaderImage.ImageFormat(self.uglySide.call(
        'ritual_get_10Qt3DRender19QShaderImagePrivate8m_format',
    ))

  @m_layered.GET
  def _getM_layered(self) -> bool:
    """
    Reads Qt's data member 'bool Qt3DRender::QShaderImagePrivate::m_layered'.
    """
    #  reads the data member bool Qt3DRender::QShaderImagePrivate::m_layered
    return self.uglySide.call(
        'ritual_get_10Qt3DRender19QShaderImagePrivate9m_layered',
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_texture.SET
  def _setM_texture(self, value: Qt3DRender.QAbstractTexture) -> None:
    """
    Writes Qt's data member 'Qt3DRender::QAbstractTexture *
    Qt3DRender::QShaderImagePrivate::m_texture'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    if not isinstance(value, (Qt3DRender.QAbstractTexture, NoneType)):
      raise TypeException(
          'm_texture', value, Qt3DRender.QAbstractTexture, NoneType)
    #  writes the data member Qt3DRender::QAbstractTexture *
    #      Qt3DRender::QShaderImagePrivate::m_texture
    self.uglySide.call(
        'ritual_set_10Qt3DRender19QShaderImagePrivate9m_texture',
        self._addressOf(value),
    )

  @m_mipLevel.SET
  def _setM_mipLevel(self, value: int) -> None:
    """
    Writes Qt's data member 'int
    Qt3DRender::QShaderImagePrivate::m_mipLevel'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('m_mipLevel', value, int)
    #  writes the data member int Qt3DRender::QShaderImagePrivate::m_mipLevel
    self.uglySide.call(
        'ritual_set_10Qt3DRender19QShaderImagePrivate10m_mipLevel', value,
    )

  @m_layer.SET
  def _setM_layer(self, value: int) -> None:
    """
    Writes Qt's data member 'int Qt3DRender::QShaderImagePrivate::m_layer'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('m_layer', value, int)
    #  writes the data member int Qt3DRender::QShaderImagePrivate::m_layer
    self.uglySide.call(
        'ritual_set_10Qt3DRender19QShaderImagePrivate7m_layer', value,
    )

  @m_access.SET
  def _setM_access(self, value: Qt3DRender.QShaderImage.Access) -> None:
    """
    Writes Qt's data member 'Qt3DRender::QShaderImage::Access
    Qt3DRender::QShaderImagePrivate::m_access'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    if not isinstance(value, Qt3DRender.QShaderImage.Access):
      raise TypeException('m_access', value, Qt3DRender.QShaderImage.Access)
    #  writes the data member QShaderImage::Access
    #      Qt3DRender::QShaderImagePrivate::m_access
    self.uglySide.call(
        'ritual_set_10Qt3DRender19QShaderImagePrivate8m_access', value.value,
    )

  @m_format.SET
  def _setM_format(self, value: Qt3DRender.QShaderImage.ImageFormat) -> None:
    """
    Writes Qt's data member 'Qt3DRender::QShaderImage::ImageFormat
    Qt3DRender::QShaderImagePrivate::m_format'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    if not isinstance(value, Qt3DRender.QShaderImage.ImageFormat):
      raise TypeException(
          'm_format', value, Qt3DRender.QShaderImage.ImageFormat)
    #  writes the data member QShaderImage::ImageFormat
    #      Qt3DRender::QShaderImagePrivate::m_format
    self.uglySide.call(
        'ritual_set_10Qt3DRender19QShaderImagePrivate8m_format', value.value,
    )

  @m_layered.SET
  def _setM_layered(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool
    Qt3DRender::QShaderImagePrivate::m_layered'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('m_layered', value, bool)
    #  writes the data member bool Qt3DRender::QShaderImagePrivate::m_layered
    self.uglySide.call(
        'ritual_set_10Qt3DRender19QShaderImagePrivate9m_layered', value,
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
    'Qt3DRender::QShaderImagePrivate::QShaderImagePrivate()', which is called
    at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3drender-qshaderimageprivate.html
    """
    #  Qt3DRender::QShaderImagePrivate::QShaderImagePrivate()
    self._noteCreation(QShaderImagePrivate, lambda: Rituals.callFrom(
        'Qt3DRender', 'ritual_ZN10Qt3DRender19QShaderImagePrivateC1Ev',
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

  def q_func(self) -> Optional[Qt3DRender.QShaderImage]:
    """
    Calls Qt's 'QShaderImage *Qt3DRender::QShaderImagePrivate::q_func()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3drender-qshaderimageprivate.html#q_func

    Returns
    -------

    Optional[Qt3DRender.QShaderImage]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QShaderImage *Qt3DRender::QShaderImagePrivate::q_func()
    address = self.uglySide.call(
        'ritual_ZN10Qt3DRender19QShaderImagePrivate6q_funcEv',
    )
    return Qt3DRender.QShaderImage._cuteAt(address)
