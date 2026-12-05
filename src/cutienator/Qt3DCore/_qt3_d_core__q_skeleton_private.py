"""
Qt3DCore::QSkeletonPrivate binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  Qt3DCore/6.12.0/Qt3DCore/private/qskeleton_p.h, Qt 6.12.0. Changes made
#  here are lost.
#
#  Qt means Qt3DCore::QSkeletonPrivate to be private: it declares the class
#  in a header it calls private. cutienator does not care. Qt hands objects
#  of the class out all the same, and a class we are handed is a class we
#  have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.waitaminute import TypeException

from ..cute import WAIT
from ..occult import Rituals
from . import Qt3DCore

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Optional

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class QSkeletonPrivate(Qt3DCore.QAbstractSkeletonPrivate):
  """
  The cute side of Qt's Qt3DCore::QSkeletonPrivate: a plain Python object
  standing in front of one C++ Qt3DCore::QSkeletonPrivate.

  It is built on the cute 'Qt3DCore::QAbstractSkeletonPrivate', as Qt's
  Qt3DCore::QSkeletonPrivate is built on Qt's
  Qt3DCore::QAbstractSkeletonPrivate, and has everything that class has.

  What exists
  -----------

  Every function of Qt's Qt3DCore::QSkeletonPrivate that has a ritual and
  that Python can call so far, 1 name in all: 'q_func'. It can be made from
  Python, in 1 way; see '__init__'. The data members of Qt's
  Qt3DCore::QSkeletonPrivate that Python can read are attributes, 1 in all:
  'm_rootJoint'; see the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'const QSkeleton *Qt3DCore::QSkeletonPrivate::q_func() const': takes
    in Python what 'QSkeleton *Qt3DCore::QSkeletonPrivate::q_func()' takes.

  What to expect
  --------------

  - The C++ Qt3DCore::QSkeletonPrivate is created at the first use, not by
    'Qt3DCore::QSkeletonPrivate(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++ Qt3DCore::QSkeletonPrivate.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'Qt3DCore::QSkeletonPrivate'

  #  A C++ Qt3DCore::QSkeletonPrivate Python makes is of a Cute++ class, in
  #  which Python can take functions over. This ritual hands one over; see
  #  'CuteMixin._takeOver'.
  __take_ritual__ = 'ritual_take_Qt3DCore_QSkeletonPrivate'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's Qt3DCore::QSkeletonPrivate, each read and
  #  written by rituals of its own. A member that is a value of a class is
  #  read in place: what reading it gives stands for the member itself, so a
  #  change made through it changes this object, as in C++. One that cannot
  #  be changed has no function writing it, and writing it is refused.
  m_rootJoint = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_rootJoint.GET
  def _getM_rootJoint(self) -> Optional[Qt3DCore.QJoint]:
    """
    Reads Qt's data member 'Qt3DCore::QJoint *
    Qt3DCore::QSkeletonPrivate::m_rootJoint'.
    """
    #  reads the data member QJoint * Qt3DCore::QSkeletonPrivate::m_rootJoint
    address = self.uglySide.call(
        'ritual_get_8Qt3DCore16QSkeletonPrivate11m_rootJoint',
    )
    return Qt3DCore.QJoint._cuteAt(address)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_rootJoint.SET
  def _setM_rootJoint(self, value: Qt3DCore.QJoint) -> None:
    """
    Writes Qt's data member 'Qt3DCore::QJoint *
    Qt3DCore::QSkeletonPrivate::m_rootJoint'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    if not isinstance(value, (Qt3DCore.QJoint, NoneType)):
      raise TypeException('m_rootJoint', value, Qt3DCore.QJoint, NoneType)
    #  writes the data member QJoint *
    #      Qt3DCore::QSkeletonPrivate::m_rootJoint
    self.uglySide.call(
        'ritual_set_8Qt3DCore16QSkeletonPrivate11m_rootJoint',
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
    'Qt3DCore::QSkeletonPrivate::QSkeletonPrivate()', which is called at the
    first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3dcore-qskeletonprivate.html#QSkeletonPrivate
    """
    #  Qt3DCore::QSkeletonPrivate::QSkeletonPrivate()
    self._noteCreation(QSkeletonPrivate, lambda: Rituals.callFrom(
        'Qt3DCore', 'ritual_ZN8Qt3DCore16QSkeletonPrivateC1Ev',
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

  def q_func(self) -> Optional[Qt3DCore.QSkeleton]:
    """
    Calls Qt's 'QSkeleton *Qt3DCore::QSkeletonPrivate::q_func()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3dcore-qskeletonprivate.html#q_func

    Returns
    -------

    Optional[Qt3DCore.QSkeleton]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QSkeleton *Qt3DCore::QSkeletonPrivate::q_func()
    address = self.uglySide.call(
        'ritual_ZN8Qt3DCore16QSkeletonPrivate6q_funcEv',
    )
    return Qt3DCore.QSkeleton._cuteAt(address)
