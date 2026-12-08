"""
Qt3DRender::QEnvironmentLightPrivate binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  Qt3DRender/6.12.0/Qt3DRender/private/qenvironmentlight_p.h, Qt 6.12.0.
#  Changes made here are lost.
#
#  Qt means Qt3DRender::QEnvironmentLightPrivate to be private: it declares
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


class QEnvironmentLightPrivate(Qt3DCore.QComponentPrivate):
  """
  The cute side of Qt's Qt3DRender::QEnvironmentLightPrivate: a plain Python
  object standing in front of one C++ Qt3DRender::QEnvironmentLightPrivate.

  It is built on the cute 'Qt3DCore::QComponentPrivate', as Qt's
  Qt3DRender::QEnvironmentLightPrivate is built on Qt's
  Qt3DCore::QComponentPrivate, and has everything that class has.

  What exists
  -----------

  Every function of Qt's Qt3DRender::QEnvironmentLightPrivate that has a
  ritual and that Python can call so far, 2 names in all: 'q_func',
  '_q_updateEnvMapsSize'. It can be made from Python, in 1 way; see
  '__init__'. The data members of Qt's Qt3DRender::QEnvironmentLightPrivate
  that Python can read are attributes, 3 in all: 'm_shaderData',
  'm_irradiance', 'm_specular'; see the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'Qt3DRender::QEnvironmentLightPrivate::~QEnvironmentLightPrivate()':
    the destructor: Python never removes a C++
    Qt3DRender::QEnvironmentLightPrivate.
  - Qt's 'const QEnvironmentLight
    *Qt3DRender::QEnvironmentLightPrivate::q_func() const': takes in Python
    what 'QEnvironmentLight *Qt3DRender::QEnvironmentLightPrivate::q_func()'
    takes.

  What to expect
  --------------

  - The C++ Qt3DRender::QEnvironmentLightPrivate is created at the first use,
    not by 'Qt3DRender::QEnvironmentLightPrivate(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++ Qt3DRender::QEnvironmentLightPrivate.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'Qt3DRender::QEnvironmentLightPrivate'

  #  A C++ Qt3DRender::QEnvironmentLightPrivate Python makes is of a Cute++
  #  class, in which Python can take functions over. This ritual hands one
  #  over; see 'CuteMixin._takeOver'.
  __take_ritual__ = 'ritual_take_Qt3DRender_QEnvironmentLightPrivate'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's Qt3DRender::QEnvironmentLightPrivate, each read
  #  and written by rituals of its own. A member that is a value of a class
  #  is read in place: what reading it gives stands for the member itself, so
  #  a change made through it changes this object, as in C++. One that cannot
  #  be changed has no function writing it, and writing it is refused.
  m_shaderData = Field()
  m_irradiance = Field()
  m_specular = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_shaderData.GET
  def _getM_shaderData(self) -> Optional[Qt3DRender.QShaderData]:
    """
    Reads Qt's data member 'Qt3DRender::QShaderData *
    Qt3DRender::QEnvironmentLightPrivate::m_shaderData'.
    """
    #  reads the data member QShaderData *
    #      Qt3DRender::QEnvironmentLightPrivate::m_shaderData
    address = self.uglySide.call(
        'ritual_get_10Qt3DRender24QEnvironmentLightPrivate12m_shaderData',
    )
    return Qt3DRender.QShaderData._cuteAt(address)

  @m_irradiance.GET
  def _getM_irradiance(self) -> Optional[Qt3DRender.QAbstractTexture]:
    """
    Reads Qt's data member 'Qt3DRender::QAbstractTexture *
    Qt3DRender::QEnvironmentLightPrivate::m_irradiance'.
    """
    #  reads the data member QAbstractTexture *
    #      Qt3DRender::QEnvironmentLightPrivate::m_irradiance
    address = self.uglySide.call(
        'ritual_get_10Qt3DRender24QEnvironmentLightPrivate12m_irradiance',
    )
    return Qt3DRender.QAbstractTexture._cuteAt(address)

  @m_specular.GET
  def _getM_specular(self) -> Optional[Qt3DRender.QAbstractTexture]:
    """
    Reads Qt's data member 'Qt3DRender::QAbstractTexture *
    Qt3DRender::QEnvironmentLightPrivate::m_specular'.
    """
    #  reads the data member QAbstractTexture *
    #      Qt3DRender::QEnvironmentLightPrivate::m_specular
    address = self.uglySide.call(
        'ritual_get_10Qt3DRender24QEnvironmentLightPrivate10m_specular',
    )
    return Qt3DRender.QAbstractTexture._cuteAt(address)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_shaderData.SET
  def _setM_shaderData(self, value: Qt3DRender.QShaderData) -> None:
    """
    Writes Qt's data member 'Qt3DRender::QShaderData *
    Qt3DRender::QEnvironmentLightPrivate::m_shaderData'. Anything but what
    the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (Qt3DRender.QShaderData, NoneType)):
      raise TypeException(
          'm_shaderData', value, Qt3DRender.QShaderData, NoneType)
    #  writes the data member QShaderData *
    #      Qt3DRender::QEnvironmentLightPrivate::m_shaderData
    self.uglySide.call(
        'ritual_set_10Qt3DRender24QEnvironmentLightPrivate12m_shaderData',
        self._addressOf(value),
    )

  @m_irradiance.SET
  def _setM_irradiance(self, value: Qt3DRender.QAbstractTexture) -> None:
    """
    Writes Qt's data member 'Qt3DRender::QAbstractTexture *
    Qt3DRender::QEnvironmentLightPrivate::m_irradiance'. Anything but what
    the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (Qt3DRender.QAbstractTexture, NoneType)):
      raise TypeException(
          'm_irradiance', value, Qt3DRender.QAbstractTexture, NoneType)
    #  writes the data member QAbstractTexture *
    #      Qt3DRender::QEnvironmentLightPrivate::m_irradiance
    self.uglySide.call(
        'ritual_set_10Qt3DRender24QEnvironmentLightPrivate12m_irradiance',
        self._addressOf(value),
    )

  @m_specular.SET
  def _setM_specular(self, value: Qt3DRender.QAbstractTexture) -> None:
    """
    Writes Qt's data member 'Qt3DRender::QAbstractTexture *
    Qt3DRender::QEnvironmentLightPrivate::m_specular'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (Qt3DRender.QAbstractTexture, NoneType)):
      raise TypeException(
          'm_specular', value, Qt3DRender.QAbstractTexture, NoneType)
    #  writes the data member QAbstractTexture *
    #      Qt3DRender::QEnvironmentLightPrivate::m_specular
    self.uglySide.call(
        'ritual_set_10Qt3DRender24QEnvironmentLightPrivate10m_specular',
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
    'Qt3DRender::QEnvironmentLightPrivate::QEnvironmentLightPrivate()', which
    is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3drender-qenvironmentlightprivate.html
    """
    #  Qt3DRender::QEnvironmentLightPrivate::QEnvironmentLightPrivate()
    self._noteCreation(QEnvironmentLightPrivate, lambda: Rituals.callFrom(
        'Qt3DRender', 'ritual_ZN10Qt3DRender24QEnvironmentLightPrivateC1Ev',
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

  def q_func(self) -> Optional[Qt3DRender.QEnvironmentLight]:
    """
    Calls Qt's 'QEnvironmentLight
    *Qt3DRender::QEnvironmentLightPrivate::q_func()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3drender-qenvironmentlightprivate.html#q_func

    Returns
    -------

    Optional[Qt3DRender.QEnvironmentLight]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QEnvironmentLight *Qt3DRender::QEnvironmentLightPrivate::q_func()
    address = self.uglySide.call(
        'ritual_ZN10Qt3DRender24QEnvironmentLightPrivate6q_funcEv',
    )
    return Qt3DRender.QEnvironmentLight._cuteAt(address)

  def _q_updateEnvMapsSize(self) -> None:
    """
    Calls Qt's 'void
    Qt3DRender::QEnvironmentLightPrivate::_q_updateEnvMapsSize()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3drender-qenvironmentlightprivate.html
    """
    #  void Qt3DRender::QEnvironmentLightPrivate::_q_updateEnvMapsSize()
    self.uglySide.call(
        'ritual_ZN10Qt3DRender24QEnvironmentLightPrivate20_q_updateEnvMapsS'
        'izeEv',
    )
