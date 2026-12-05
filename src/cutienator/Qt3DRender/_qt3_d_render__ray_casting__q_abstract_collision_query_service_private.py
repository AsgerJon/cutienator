"""
Qt3DRender::RayCasting::QAbstractCollisionQueryServicePrivate binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  Qt3DRender/6.12.0/Qt3DRender/private/qabstractcollisionqueryservice_p.h,
#  Qt 6.12.0. Changes made here are lost.
#
#  Qt means Qt3DRender::RayCasting::QAbstractCollisionQueryServicePrivate to
#  be private: it declares the class in a header it calls private. cutienator
#  does not care. Qt hands objects of the class out all the same, and a class
#  we are handed is a class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.dispatch import overload

from ..occult import Rituals
from ..Qt3DCore import Qt3DCore


class QAbstractCollisionQueryServicePrivate(Qt3DCore.QAbstractServiceProviderPrivate):
  """
  The cute side of Qt's
  Qt3DRender::RayCasting::QAbstractCollisionQueryServicePrivate: a plain
  Python object standing in front of one C++
  Qt3DRender::RayCasting::QAbstractCollisionQueryServicePrivate.

  It is built on the cute 'Qt3DCore::QAbstractServiceProviderPrivate', as
  Qt's Qt3DRender::RayCasting::QAbstractCollisionQueryServicePrivate is built
  on Qt's Qt3DCore::QAbstractServiceProviderPrivate, and has everything that
  class has.

  What exists
  -----------

  No function of Qt's
  Qt3DRender::RayCasting::QAbstractCollisionQueryServicePrivate yet. It can
  be made from Python, in 1 way; see '__init__'.

  What to expect
  --------------

  - The C++ Qt3DRender::RayCasting::QAbstractCollisionQueryServicePrivate is
    created at the first use, not by
    'Qt3DRender::RayCasting::QAbstractCollisionQueryServicePrivate(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++
    Qt3DRender::RayCasting::QAbstractCollisionQueryServicePrivate.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'Qt3DRender::RayCasting::QAbstractCollisionQueryServicePrivate'

  #  What C++ makes a
  #  Qt3DRender::RayCasting::QAbstractCollisionQueryServicePrivate of,
  #  unasked, where a
  #  Qt3DRender::RayCasting::QAbstractCollisionQueryServicePrivate is taken:
  #  the one argument of each constructor Qt does not declare 'explicit'. A
  #  call given one of these where a
  #  Qt3DRender::RayCasting::QAbstractCollisionQueryServicePrivate is taken
  #  makes one of it; see 'CuteSpace'.
  __implicit_from__ = ('str',)

  #  A C++ Qt3DRender::RayCasting::QAbstractCollisionQueryServicePrivate
  #  Python makes is of a Cute++ class, in which Python can take functions
  #  over. This ritual hands one over; see 'CuteMixin._takeOver'.
  __take_ritual__ = 'ritual_take_Qt3DRender_RayCasting_QAbstractCollisionQueryServicePrivate'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload(str)
  def __init__(self, description: str) -> None:
    """
    Notes what was given, for Qt's
    'Qt3DRender::RayCasting::QAbstractCollisionQueryServicePrivate::
    QAbstractCollisionQueryServicePrivate(const QString &description)', which
    is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3drender-raycasting-qabstractcollisionqueryserviceprivate.html

    Parameters
    ----------

    description : str
      Passed on as it is: a QString is made of it for the call.
    """
    #  Qt3DRender::RayCasting::QAbstractCollisionQueryServicePrivate::
    #      QAbstractCollisionQueryServicePrivate(const QString &description)
    self._noteCreation(
        QAbstractCollisionQueryServicePrivate, lambda: Rituals.callFrom(
            'Qt3DRender',
            'ritual_ZN10Qt3DRender10RayCasting37QAbstractCollisionQueryServ'
            'icePrivateC1ERK7QString',
            description,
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
