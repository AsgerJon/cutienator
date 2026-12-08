"""
QQmlRoleSorterPrivate binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtQmlModels/6.12.0/QtQmlModels/private/qqmlrolesorter_p.h, Qt 6.12.0.
#  Changes made here are lost.
#
#  Qt means QQmlRoleSorterPrivate to be private: it declares the class in a
#  header it calls private. cutienator does not care. Qt hands objects of the
#  class out all the same, and a class we are handed is a class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.waitaminute import TypeException

from ..occult import Rituals
from . import QQmlSorterBasePrivate

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Optional

  from . import QQmlRoleSorter


class QQmlRoleSorterPrivate(QQmlSorterBasePrivate):
  """
  The cute side of Qt's QQmlRoleSorterPrivate: a plain Python object standing
  in front of one C++ QQmlRoleSorterPrivate.

  It is built on the cute 'QQmlSorterBasePrivate', as Qt's
  QQmlRoleSorterPrivate is built on Qt's QQmlSorterBasePrivate, and has
  everything that class has.

  What exists
  -----------

  Every function of Qt's QQmlRoleSorterPrivate that has a ritual and that
  Python can call so far, 1 name in all: 'q_func'. It can be made from
  Python, in 1 way; see '__init__'. The data members of Qt's
  QQmlRoleSorterPrivate that Python can read are attributes, 2 in all:
  'm_roleName', 'm_roleNameValidated'; see the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'const QQmlRoleSorter *QQmlRoleSorterPrivate::q_func() const': takes
    in Python what 'QQmlRoleSorter *QQmlRoleSorterPrivate::q_func()' takes.

  What to expect
  --------------

  - The C++ QQmlRoleSorterPrivate is created at the first use, not by
    'QQmlRoleSorterPrivate(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++ QQmlRoleSorterPrivate.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QQmlRoleSorterPrivate'

  #  A C++ QQmlRoleSorterPrivate Python makes is of a Cute++ class, in which
  #  Python can take functions over. This ritual hands one over; see
  #  'CuteMixin._takeOver'.
  __take_ritual__ = 'ritual_take_QQmlRoleSorterPrivate'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QQmlRoleSorterPrivate, each read and written by
  #  rituals of its own. A member that is a value of a class is read in
  #  place: what reading it gives stands for the member itself, so a change
  #  made through it changes this object, as in C++. One that cannot be
  #  changed has no function writing it, and writing it is refused.
  m_roleName = Field()
  m_roleNameValidated = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_roleName.GET
  def _getM_roleName(self) -> str:
    """
    Reads Qt's data member 'QString QQmlRoleSorterPrivate::m_roleName'.
    """
    #  reads the data member QString QQmlRoleSorterPrivate::m_roleName
    return self.uglySide.call(
        'ritual_get_21QQmlRoleSorterPrivate10m_roleName',
    )

  @m_roleNameValidated.GET
  def _getM_roleNameValidated(self) -> bool:
    """
    Reads Qt's data member 'bool QQmlRoleSorterPrivate::m_roleNameValidated'.
    """
    #  reads the data member bool QQmlRoleSorterPrivate::m_roleNameValidated
    return self.uglySide.call(
        'ritual_get_21QQmlRoleSorterPrivate19m_roleNameValidated',
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_roleName.SET
  def _setM_roleName(self, value: str) -> None:
    """
    Writes Qt's data member 'QString QQmlRoleSorterPrivate::m_roleName'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, str):
      raise TypeException('m_roleName', value, str)
    #  writes the data member QString QQmlRoleSorterPrivate::m_roleName
    self.uglySide.call(
        'ritual_set_21QQmlRoleSorterPrivate10m_roleName', value,
    )

  @m_roleNameValidated.SET
  def _setM_roleNameValidated(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool
    QQmlRoleSorterPrivate::m_roleNameValidated'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('m_roleNameValidated', value, bool)
    #  writes the data member bool QQmlRoleSorterPrivate::m_roleNameValidated
    self.uglySide.call(
        'ritual_set_21QQmlRoleSorterPrivate19m_roleNameValidated', value,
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
    'QQmlRoleSorterPrivate::QQmlRoleSorterPrivate()', which is called at the
    first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmlrolesorterprivate.html#QQmlRoleSorterPrivate
    """
    #  QQmlRoleSorterPrivate::QQmlRoleSorterPrivate()
    self._noteCreation(QQmlRoleSorterPrivate, lambda: Rituals.callFrom(
        'QtQmlModels', 'ritual_ZN21QQmlRoleSorterPrivateC1Ev',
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

  def q_func(self) -> Optional[QQmlRoleSorter]:
    """
    Calls Qt's 'QQmlRoleSorter *QQmlRoleSorterPrivate::q_func()'.

    Qt's own words: https://doc.qt.io/qt-6/qqmlrolesorterprivate.html#q_func

    Returns
    -------

    Optional[QQmlRoleSorter]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QQmlRoleSorter *QQmlRoleSorterPrivate::q_func()
    address = self.uglySide.call('ritual_ZN21QQmlRoleSorterPrivate6q_funcEv')
    from . import QQmlRoleSorter
    return QQmlRoleSorter._cuteAt(address)
