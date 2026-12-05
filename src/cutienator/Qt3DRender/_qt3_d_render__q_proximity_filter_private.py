"""
Qt3DRender::QProximityFilterPrivate binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  Qt3DRender/6.12.0/Qt3DRender/private/qproximityfilter_p.h, Qt 6.12.0.
#  Changes made here are lost.
#
#  Qt means Qt3DRender::QProximityFilterPrivate to be private: it declares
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
from . import Qt3DRender

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Optional

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class QProximityFilterPrivate(Qt3DRender.QFrameGraphNodePrivate):
  """
  The cute side of Qt's Qt3DRender::QProximityFilterPrivate: a plain Python
  object standing in front of one C++ Qt3DRender::QProximityFilterPrivate.

  It is built on the cute 'Qt3DRender::QFrameGraphNodePrivate', as Qt's
  Qt3DRender::QProximityFilterPrivate is built on Qt's
  Qt3DRender::QFrameGraphNodePrivate, and has everything that class has.

  What exists
  -----------

  Every function of Qt's Qt3DRender::QProximityFilterPrivate that has a
  ritual and that Python can call so far, 1 name in all: 'q_func'. It can be
  made from Python, in 1 way; see '__init__'. The data members of Qt's
  Qt3DRender::QProximityFilterPrivate that Python can read are attributes, 2
  in all: 'm_entity', 'm_distanceThreshold'; see the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'const QProximityFilter
    *Qt3DRender::QProximityFilterPrivate::q_func() const': takes in Python
    what 'QProximityFilter *Qt3DRender::QProximityFilterPrivate::q_func()'
    takes.

  What to expect
  --------------

  - The C++ Qt3DRender::QProximityFilterPrivate is created at the first use,
    not by 'Qt3DRender::QProximityFilterPrivate(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++ Qt3DRender::QProximityFilterPrivate.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'Qt3DRender::QProximityFilterPrivate'

  #  A C++ Qt3DRender::QProximityFilterPrivate Python makes is of a Cute++
  #  class, in which Python can take functions over. This ritual hands one
  #  over; see 'CuteMixin._takeOver'.
  __take_ritual__ = 'ritual_take_Qt3DRender_QProximityFilterPrivate'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's Qt3DRender::QProximityFilterPrivate, each read
  #  and written by rituals of its own. A member that is a value of a class
  #  is read in place: what reading it gives stands for the member itself, so
  #  a change made through it changes this object, as in C++. One that cannot
  #  be changed has no function writing it, and writing it is refused.
  m_entity = Field()
  m_distanceThreshold = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_entity.GET
  def _getM_entity(self) -> Optional[Qt3DCore.QEntity]:
    """
    Reads Qt's data member 'Qt3DCore::QEntity *
    Qt3DRender::QProximityFilterPrivate::m_entity'.
    """
    #  reads the data member Qt3DCore::QEntity *
    #      Qt3DRender::QProximityFilterPrivate::m_entity
    address = self.uglySide.call(
        'ritual_get_10Qt3DRender23QProximityFilterPrivate8m_entity',
    )
    return Qt3DCore.QEntity._cuteAt(address)

  @m_distanceThreshold.GET
  def _getM_distanceThreshold(self) -> float:
    """
    Reads Qt's data member 'float
    Qt3DRender::QProximityFilterPrivate::m_distanceThreshold'.
    """
    #  reads the data member float
    #      Qt3DRender::QProximityFilterPrivate::m_distanceThreshold
    return self.uglySide.call(
        'ritual_get_10Qt3DRender23QProximityFilterPrivate19m_distanceThresh'
        'old',
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_entity.SET
  def _setM_entity(self, value: Qt3DCore.QEntity) -> None:
    """
    Writes Qt's data member 'Qt3DCore::QEntity *
    Qt3DRender::QProximityFilterPrivate::m_entity'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (Qt3DCore.QEntity, NoneType)):
      raise TypeException('m_entity', value, Qt3DCore.QEntity, NoneType)
    #  writes the data member Qt3DCore::QEntity *
    #      Qt3DRender::QProximityFilterPrivate::m_entity
    self.uglySide.call(
        'ritual_set_10Qt3DRender23QProximityFilterPrivate8m_entity',
        self._addressOf(value),
    )

  @m_distanceThreshold.SET
  def _setM_distanceThreshold(self, value: float) -> None:
    """
    Writes Qt's data member 'float
    Qt3DRender::QProximityFilterPrivate::m_distanceThreshold'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (int, float)):
      raise TypeException('m_distanceThreshold', value, int, float)
    #  writes the data member float
    #      Qt3DRender::QProximityFilterPrivate::m_distanceThreshold
    self.uglySide.call(
        'ritual_set_10Qt3DRender23QProximityFilterPrivate19m_distanceThresh'
        'old',
        value,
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
    'Qt3DRender::QProximityFilterPrivate::QProximityFilterPrivate()', which
    is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3drender-qproximityfilterprivate.html
    """
    #  Qt3DRender::QProximityFilterPrivate::QProximityFilterPrivate()
    self._noteCreation(QProximityFilterPrivate, lambda: Rituals.callFrom(
        'Qt3DRender', 'ritual_ZN10Qt3DRender23QProximityFilterPrivateC1Ev',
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

  def q_func(self) -> Optional[Qt3DRender.QProximityFilter]:
    """
    Calls Qt's 'QProximityFilter
    *Qt3DRender::QProximityFilterPrivate::q_func()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3drender-qproximityfilterprivate.html#q_func

    Returns
    -------

    Optional[Qt3DRender.QProximityFilter]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QProximityFilter *Qt3DRender::QProximityFilterPrivate::q_func()
    address = self.uglySide.call(
        'ritual_ZN10Qt3DRender23QProximityFilterPrivate6q_funcEv',
    )
    return Qt3DRender.QProximityFilter._cuteAt(address)
