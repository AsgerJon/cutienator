"""
QQmlRoleFilterPrivate binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtQmlModels/6.12.0/QtQmlModels/private/qqmlrolefilter_p.h, Qt 6.12.0.
#  Changes made here are lost.
#
#  Qt means QQmlRoleFilterPrivate to be private: it declares the class in a
#  header it calls private. cutienator does not care. Qt hands objects of the
#  class out all the same, and a class we are handed is a class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.waitaminute import TypeException

from ..occult import Rituals
from . import QQmlFilterBasePrivate

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Optional

  from . import QQmlRoleFilter


class QQmlRoleFilterPrivate(QQmlFilterBasePrivate):
  """
  The cute side of Qt's QQmlRoleFilterPrivate: a plain Python object standing
  in front of one C++ QQmlRoleFilterPrivate.

  It is built on the cute 'QQmlFilterBasePrivate', as Qt's
  QQmlRoleFilterPrivate is built on Qt's QQmlFilterBasePrivate, and has
  everything that class has.

  What exists
  -----------

  Every function of Qt's QQmlRoleFilterPrivate that has a ritual and that
  Python can call so far, 1 name in all: 'q_func'. It can be made from
  Python, in 1 way; see '__init__'. The data members of Qt's
  QQmlRoleFilterPrivate that Python can read are attributes, 2 in all:
  'm_roleName', 'm_roleNameValidated'; see the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'const QQmlRoleFilter *QQmlRoleFilterPrivate::q_func() const': takes
    in Python what 'QQmlRoleFilter *QQmlRoleFilterPrivate::q_func()' takes.

  What to expect
  --------------

  - The C++ QQmlRoleFilterPrivate is created at the first use, not by
    'QQmlRoleFilterPrivate(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++ QQmlRoleFilterPrivate.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QQmlRoleFilterPrivate'

  #  A C++ QQmlRoleFilterPrivate Python makes is of a Cute++ class, in which
  #  Python can take functions over. This ritual hands one over; see
  #  'CuteMixin._takeOver'.
  __take_ritual__ = 'ritual_take_QQmlRoleFilterPrivate'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QQmlRoleFilterPrivate, each read and written by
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
    Reads Qt's data member 'QString QQmlRoleFilterPrivate::m_roleName'.
    """
    #  reads the data member QString QQmlRoleFilterPrivate::m_roleName
    return self.uglySide.call(
        'ritual_get_21QQmlRoleFilterPrivate10m_roleName',
    )

  @m_roleNameValidated.GET
  def _getM_roleNameValidated(self) -> bool:
    """
    Reads Qt's data member 'bool QQmlRoleFilterPrivate::m_roleNameValidated'.
    """
    #  reads the data member bool QQmlRoleFilterPrivate::m_roleNameValidated
    return self.uglySide.call(
        'ritual_get_21QQmlRoleFilterPrivate19m_roleNameValidated',
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_roleName.SET
  def _setM_roleName(self, value: str) -> None:
    """
    Writes Qt's data member 'QString QQmlRoleFilterPrivate::m_roleName'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, str):
      raise TypeException('m_roleName', value, str)
    #  writes the data member QString QQmlRoleFilterPrivate::m_roleName
    self.uglySide.call(
        'ritual_set_21QQmlRoleFilterPrivate10m_roleName', value,
    )

  @m_roleNameValidated.SET
  def _setM_roleNameValidated(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool
    QQmlRoleFilterPrivate::m_roleNameValidated'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('m_roleNameValidated', value, bool)
    #  writes the data member bool QQmlRoleFilterPrivate::m_roleNameValidated
    self.uglySide.call(
        'ritual_set_21QQmlRoleFilterPrivate19m_roleNameValidated', value,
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
    'QQmlRoleFilterPrivate::QQmlRoleFilterPrivate()', which is called at the
    first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmlrolefilterprivate.html#QQmlRoleFilterPrivate
    """
    #  QQmlRoleFilterPrivate::QQmlRoleFilterPrivate()
    self._noteCreation(QQmlRoleFilterPrivate, lambda: Rituals.callFrom(
        'QtQmlModels', 'ritual_ZN21QQmlRoleFilterPrivateC1Ev',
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

  def q_func(self) -> Optional[QQmlRoleFilter]:
    """
    Calls Qt's 'QQmlRoleFilter *QQmlRoleFilterPrivate::q_func()'.

    Qt's own words: https://doc.qt.io/qt-6/qqmlrolefilterprivate.html#q_func

    Returns
    -------

    Optional[QQmlRoleFilter]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QQmlRoleFilter *QQmlRoleFilterPrivate::q_func()
    address = self.uglySide.call('ritual_ZN21QQmlRoleFilterPrivate6q_funcEv')
    from . import QQmlRoleFilter
    return QQmlRoleFilter._cuteAt(address)
