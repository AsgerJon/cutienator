"""
Qt3DRender::QPointSizePrivate binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  Qt3DRender/6.12.0/Qt3DRender/private/qpointsize_p.h, Qt 6.12.0. Changes
#  made here are lost.
#
#  Qt means Qt3DRender::QPointSizePrivate to be private: it declares the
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
from . import Qt3DRender

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Optional


class QPointSizePrivate(Qt3DRender.QRenderStatePrivate):
  """
  The cute side of Qt's Qt3DRender::QPointSizePrivate: a plain Python object
  standing in front of one C++ Qt3DRender::QPointSizePrivate.

  It is built on the cute 'Qt3DRender::QRenderStatePrivate', as Qt's
  Qt3DRender::QPointSizePrivate is built on Qt's
  Qt3DRender::QRenderStatePrivate, and has everything that class has.

  What exists
  -----------

  Every function of Qt's Qt3DRender::QPointSizePrivate that has a ritual and
  that Python can call so far, 1 name in all: 'q_func'. It can be made from
  Python, in 1 way; see '__init__'. The data members of Qt's
  Qt3DRender::QPointSizePrivate that Python can read are attributes, 2 in
  all: 'm_sizeMode', 'm_value'; see the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'const QPointSize *Qt3DRender::QPointSizePrivate::q_func() const':
    takes in Python what 'QPointSize
    *Qt3DRender::QPointSizePrivate::q_func()' takes.

  What to expect
  --------------

  - The C++ Qt3DRender::QPointSizePrivate is created at the first use, not by
    'Qt3DRender::QPointSizePrivate(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++ Qt3DRender::QPointSizePrivate.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'Qt3DRender::QPointSizePrivate'

  #  A C++ Qt3DRender::QPointSizePrivate Python makes is of a Cute++ class,
  #  in which Python can take functions over. This ritual hands one over; see
  #  'CuteMixin._takeOver'.
  __take_ritual__ = 'ritual_take_Qt3DRender_QPointSizePrivate'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's Qt3DRender::QPointSizePrivate, each read and
  #  written by rituals of its own. A member that is a value of a class is
  #  read in place: what reading it gives stands for the member itself, so a
  #  change made through it changes this object, as in C++. One that cannot
  #  be changed has no function writing it, and writing it is refused.
  m_sizeMode = Field()
  m_value = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_sizeMode.GET
  def _getM_sizeMode(self) -> Qt3DRender.QPointSize.SizeMode:
    """
    Reads Qt's data member 'Qt3DRender::QPointSize::SizeMode
    Qt3DRender::QPointSizePrivate::m_sizeMode'.
    """
    #  reads the data member QPointSize::SizeMode
    #      Qt3DRender::QPointSizePrivate::m_sizeMode
    return Qt3DRender.QPointSize.SizeMode(self.uglySide.call(
        'ritual_get_10Qt3DRender17QPointSizePrivate10m_sizeMode',
    ))

  @m_value.GET
  def _getM_value(self) -> float:
    """
    Reads Qt's data member 'float Qt3DRender::QPointSizePrivate::m_value'.
    """
    #  reads the data member float Qt3DRender::QPointSizePrivate::m_value
    return self.uglySide.call(
        'ritual_get_10Qt3DRender17QPointSizePrivate7m_value',
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_sizeMode.SET
  def _setM_sizeMode(self, value: Qt3DRender.QPointSize.SizeMode) -> None:
    """
    Writes Qt's data member 'Qt3DRender::QPointSize::SizeMode
    Qt3DRender::QPointSizePrivate::m_sizeMode'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    if not isinstance(value, Qt3DRender.QPointSize.SizeMode):
      raise TypeException(
          'm_sizeMode', value, Qt3DRender.QPointSize.SizeMode)
    #  writes the data member QPointSize::SizeMode
    #      Qt3DRender::QPointSizePrivate::m_sizeMode
    self.uglySide.call(
        'ritual_set_10Qt3DRender17QPointSizePrivate10m_sizeMode',
        value.value,
    )

  @m_value.SET
  def _setM_value(self, value: float) -> None:
    """
    Writes Qt's data member 'float Qt3DRender::QPointSizePrivate::m_value'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (int, float)):
      raise TypeException('m_value', value, int, float)
    #  writes the data member float Qt3DRender::QPointSizePrivate::m_value
    self.uglySide.call(
        'ritual_set_10Qt3DRender17QPointSizePrivate7m_value', value,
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

  @overload(Qt3DRender.QPointSize.SizeMode, float)
  def __init__(
      self,
      sizeMode: Qt3DRender.QPointSize.SizeMode,
      value: float,
  ) -> None:
    """
    Notes what was given, for Qt's
    'Qt3DRender::QPointSizePrivate::QPointSizePrivate(QPointSize::SizeMode
    sizeMode, float value)', which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3drender-qpointsizeprivate.html

    Parameters
    ----------

    sizeMode : Qt3DRender.QPointSize.SizeMode
      Passed on as its number.

    value : float
      Passed on as it is.
    """
    #  Qt3DRender::QPointSizePrivate::QPointSizePrivate(QPointSize::SizeMode
    #      sizeMode, float value)
    self._noteCreation(QPointSizePrivate, lambda: Rituals.callFrom(
        'Qt3DRender',
        'ritual_ZN10Qt3DRender17QPointSizePrivateC1ENS_10QPointSize8SizeMod'
        'eEf',
        sizeMode.value, value,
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

  def q_func(self) -> Optional[Qt3DRender.QPointSize]:
    """
    Calls Qt's 'QPointSize *Qt3DRender::QPointSizePrivate::q_func()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3drender-qpointsizeprivate.html#q_func

    Returns
    -------

    Optional[Qt3DRender.QPointSize]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QPointSize *Qt3DRender::QPointSizePrivate::q_func()
    address = self.uglySide.call(
        'ritual_ZN10Qt3DRender17QPointSizePrivate6q_funcEv',
    )
    return Qt3DRender.QPointSize._cuteAt(address)
