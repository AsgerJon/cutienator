"""
Qt3DRender::QSortPolicyPrivate binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  Qt3DRender/6.12.0/Qt3DRender/private/qsortpolicy_p.h, Qt 6.12.0. Changes
#  made here are lost.
#
#  Qt means Qt3DRender::QSortPolicyPrivate to be private: it declares the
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
from ..QtCore import QList
from . import Qt3DRender

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Optional


class QSortPolicyPrivate(Qt3DRender.QFrameGraphNodePrivate):
  """
  The cute side of Qt's Qt3DRender::QSortPolicyPrivate: a plain Python object
  standing in front of one C++ Qt3DRender::QSortPolicyPrivate.

  It is built on the cute 'Qt3DRender::QFrameGraphNodePrivate', as Qt's
  Qt3DRender::QSortPolicyPrivate is built on Qt's
  Qt3DRender::QFrameGraphNodePrivate, and has everything that class has.

  What exists
  -----------

  Every function of Qt's Qt3DRender::QSortPolicyPrivate that has a ritual and
  that Python can call so far, 1 name in all: 'q_func'. It can be made from
  Python, in 1 way; see '__init__'. The data members of Qt's
  Qt3DRender::QSortPolicyPrivate that Python can read are attributes, 1 in
  all: 'm_sortTypes'; see the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'const QSortPolicy *Qt3DRender::QSortPolicyPrivate::q_func() const':
    takes in Python what 'QSortPolicy
    *Qt3DRender::QSortPolicyPrivate::q_func()' takes.

  What to expect
  --------------

  - The C++ Qt3DRender::QSortPolicyPrivate is created at the first use, not
    by 'Qt3DRender::QSortPolicyPrivate(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++ Qt3DRender::QSortPolicyPrivate.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'Qt3DRender::QSortPolicyPrivate'

  #  A C++ Qt3DRender::QSortPolicyPrivate Python makes is of a Cute++ class,
  #  in which Python can take functions over. This ritual hands one over; see
  #  'CuteMixin._takeOver'.
  __take_ritual__ = 'ritual_take_Qt3DRender_QSortPolicyPrivate'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's Qt3DRender::QSortPolicyPrivate, each read and
  #  written by rituals of its own. A member that is a value of a class is
  #  read in place: what reading it gives stands for the member itself, so a
  #  change made through it changes this object, as in C++. One that cannot
  #  be changed has no function writing it, and writing it is refused.
  m_sortTypes = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_sortTypes.GET
  def _getM_sortTypes(self) -> QList[Qt3DRender.QSortPolicy.SortType]:
    """
    Reads Qt's data member 'QList<Qt3DRender::QSortPolicy::SortType>
    Qt3DRender::QSortPolicyPrivate::m_sortTypes' in place: what it gives
    stands for the member itself, and a change made through it changes this
    Qt3DRender::QSortPolicyPrivate. It keeps this object alive while it is
    held.
    """
    #  reads the data member QList<QSortPolicy::SortType>
    #      Qt3DRender::QSortPolicyPrivate::m_sortTypes
    address = self.uglySide.call(
        'ritual_get_10Qt3DRender18QSortPolicyPrivate11m_sortTypes',
    )
    return QList[Qt3DRender.QSortPolicy.SortType]._cuteInside(address, self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_sortTypes.SET
  def _setM_sortTypes(
      self,
      value: QList[Qt3DRender.QSortPolicy.SortType],
  ) -> None:
    """
    Writes Qt's data member 'QList<Qt3DRender::QSortPolicy::SortType>
    Qt3DRender::QSortPolicyPrivate::m_sortTypes'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if isinstance(value, (list, tuple)):
      value = QList[Qt3DRender.QSortPolicy.SortType](value)
    if not isinstance(value, QList[Qt3DRender.QSortPolicy.SortType]):
      raise TypeException(
          'm_sortTypes', value, QList[Qt3DRender.QSortPolicy.SortType])
    #  writes the data member QList<QSortPolicy::SortType>
    #      Qt3DRender::QSortPolicyPrivate::m_sortTypes
    self.uglySide.call(
        'ritual_set_10Qt3DRender18QSortPolicyPrivate11m_sortTypes',
        self._valueOf(value),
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
    'Qt3DRender::QSortPolicyPrivate::QSortPolicyPrivate()', which is called
    at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3drender-qsortpolicyprivate.html
    """
    #  Qt3DRender::QSortPolicyPrivate::QSortPolicyPrivate()
    self._noteCreation(QSortPolicyPrivate, lambda: Rituals.callFrom(
        'Qt3DRender', 'ritual_ZN10Qt3DRender18QSortPolicyPrivateC1Ev',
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

  def q_func(self) -> Optional[Qt3DRender.QSortPolicy]:
    """
    Calls Qt's 'QSortPolicy *Qt3DRender::QSortPolicyPrivate::q_func()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3drender-qsortpolicyprivate.html#q_func

    Returns
    -------

    Optional[Qt3DRender.QSortPolicy]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QSortPolicy *Qt3DRender::QSortPolicyPrivate::q_func()
    address = self.uglySide.call(
        'ritual_ZN10Qt3DRender18QSortPolicyPrivate6q_funcEv',
    )
    return Qt3DRender.QSortPolicy._cuteAt(address)
