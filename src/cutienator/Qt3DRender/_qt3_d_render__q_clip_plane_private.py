"""
Qt3DRender::QClipPlanePrivate binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  Qt3DRender/6.12.0/Qt3DRender/private/qclipplane_p.h, Qt 6.12.0. Changes
#  made here are lost.
#
#  Qt means Qt3DRender::QClipPlanePrivate to be private: it declares the
#  class in a header it calls private. cutienator does not care. Qt hands
#  objects of the class out all the same, and a class we are handed is a
#  class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.waitaminute import TypeException

from ..occult import Rituals
from . import Qt3DRender


class QClipPlanePrivate(Qt3DRender.QRenderStatePrivate):
  """
  The cute side of Qt's Qt3DRender::QClipPlanePrivate: a plain Python object
  standing in front of one C++ Qt3DRender::QClipPlanePrivate.

  It is built on the cute 'Qt3DRender::QRenderStatePrivate', as Qt's
  Qt3DRender::QClipPlanePrivate is built on Qt's
  Qt3DRender::QRenderStatePrivate, and has everything that class has.

  What exists
  -----------

  No function of Qt's Qt3DRender::QClipPlanePrivate yet. It can be made from
  Python, in 1 way; see '__init__'. The data members of Qt's
  Qt3DRender::QClipPlanePrivate that Python can read are attributes, 3 in
  all: 'm_planeIndex', 'm_normal', 'm_distance'; see the section 'NAMESPACE'.

  What to expect
  --------------

  - The C++ Qt3DRender::QClipPlanePrivate is created at the first use, not by
    'Qt3DRender::QClipPlanePrivate(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++ Qt3DRender::QClipPlanePrivate.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'Qt3DRender::QClipPlanePrivate'

  #  A C++ Qt3DRender::QClipPlanePrivate Python makes is of a Cute++ class,
  #  in which Python can take functions over. This ritual hands one over; see
  #  'CuteMixin._takeOver'.
  __take_ritual__ = 'ritual_take_Qt3DRender_QClipPlanePrivate'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's Qt3DRender::QClipPlanePrivate, each read and
  #  written by rituals of its own. A member that is a value of a class is
  #  read in place: what reading it gives stands for the member itself, so a
  #  change made through it changes this object, as in C++. One that cannot
  #  be changed has no function writing it, and writing it is refused.
  m_planeIndex = Field()
  m_normal = Field()
  m_distance = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_planeIndex.GET
  def _getM_planeIndex(self) -> int:
    """
    Reads Qt's data member 'int Qt3DRender::QClipPlanePrivate::m_planeIndex'.
    """
    #  reads the data member int Qt3DRender::QClipPlanePrivate::m_planeIndex
    return self.uglySide.call(
        'ritual_get_10Qt3DRender17QClipPlanePrivate12m_planeIndex',
    )

  @m_normal.GET
  def _getM_normal(self) -> QVector3D:
    """
    Reads Qt's data member 'QVector3D
    Qt3DRender::QClipPlanePrivate::m_normal' in place: what it gives stands
    for the member itself, and a change made through it changes this
    Qt3DRender::QClipPlanePrivate. It keeps this object alive while it is
    held.
    """
    #  reads the data member QVector3D
    #      Qt3DRender::QClipPlanePrivate::m_normal
    address = self.uglySide.call(
        'ritual_get_10Qt3DRender17QClipPlanePrivate8m_normal',
    )
    from ..QtGui import QVector3D
    return QVector3D._cuteInside(address, self)

  @m_distance.GET
  def _getM_distance(self) -> float:
    """
    Reads Qt's data member 'float Qt3DRender::QClipPlanePrivate::m_distance'.
    """
    #  reads the data member float Qt3DRender::QClipPlanePrivate::m_distance
    return self.uglySide.call(
        'ritual_get_10Qt3DRender17QClipPlanePrivate10m_distance',
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_planeIndex.SET
  def _setM_planeIndex(self, value: int) -> None:
    """
    Writes Qt's data member 'int
    Qt3DRender::QClipPlanePrivate::m_planeIndex'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('m_planeIndex', value, int)
    #  writes the data member int Qt3DRender::QClipPlanePrivate::m_planeIndex
    self.uglySide.call(
        'ritual_set_10Qt3DRender17QClipPlanePrivate12m_planeIndex', value,
    )

  @m_normal.SET
  def _setM_normal(self, value: QVector3D) -> None:
    """
    Writes Qt's data member 'QVector3D
    Qt3DRender::QClipPlanePrivate::m_normal'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    from ..QtGui import QVector3D
    if not isinstance(value, QVector3D):
      raise TypeException('m_normal', value, QVector3D)
    #  writes the data member QVector3D
    #      Qt3DRender::QClipPlanePrivate::m_normal
    self.uglySide.call(
        'ritual_set_10Qt3DRender17QClipPlanePrivate8m_normal',
        self._valueOf(value),
    )

  @m_distance.SET
  def _setM_distance(self, value: float) -> None:
    """
    Writes Qt's data member 'float
    Qt3DRender::QClipPlanePrivate::m_distance'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    if not isinstance(value, (int, float)):
      raise TypeException('m_distance', value, int, float)
    #  writes the data member float Qt3DRender::QClipPlanePrivate::m_distance
    self.uglySide.call(
        'ritual_set_10Qt3DRender17QClipPlanePrivate10m_distance', value,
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
    'Qt3DRender::QClipPlanePrivate::QClipPlanePrivate()', which is called at
    the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3drender-qclipplaneprivate.html
    """
    #  Qt3DRender::QClipPlanePrivate::QClipPlanePrivate()
    self._noteCreation(QClipPlanePrivate, lambda: Rituals.callFrom(
        'Qt3DRender', 'ritual_ZN10Qt3DRender17QClipPlanePrivateC1Ev',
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
