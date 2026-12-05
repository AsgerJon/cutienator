"""
Qt3DCore::QAbstractServiceProviderPrivate binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  Qt3DCore/6.12.0/Qt3DCore/private/qabstractserviceprovider_p.h, Qt 6.12.0.
#  Changes made here are lost.
#
#  Qt means Qt3DCore::QAbstractServiceProviderPrivate to be private: it
#  declares the class in a header it calls private. cutienator does not care.
#  Qt hands objects of the class out all the same, and a class we are handed
#  is a class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.waitaminute import TypeException

from ..cute import WAIT
from ..occult import Rituals
from ..QtCore import QObjectPrivate
from . import Qt3DCore

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Optional


class QAbstractServiceProviderPrivate(QObjectPrivate):
  """
  The cute side of Qt's Qt3DCore::QAbstractServiceProviderPrivate: a plain
  Python object standing in front of one C++
  Qt3DCore::QAbstractServiceProviderPrivate.

  It is built on the cute 'QObjectPrivate', as Qt's
  Qt3DCore::QAbstractServiceProviderPrivate is built on Qt's QObjectPrivate,
  and has everything that class has.

  What exists
  -----------

  Every function of Qt's Qt3DCore::QAbstractServiceProviderPrivate that has a
  ritual and that Python can call so far, 1 name in all: 'q_func'. It can be
  made from Python, in 1 way; see '__init__'. The data members of Qt's
  Qt3DCore::QAbstractServiceProviderPrivate that Python can read are
  attributes, 2 in all: 'm_type', 'm_description'; see the section
  'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'const QAbstractServiceProvider
    *Qt3DCore::QAbstractServiceProviderPrivate::q_func() const': takes in
    Python what 'QAbstractServiceProvider
    *Qt3DCore::QAbstractServiceProviderPrivate::q_func()' takes.

  What to expect
  --------------

  - The C++ Qt3DCore::QAbstractServiceProviderPrivate is created at the first
    use, not by 'Qt3DCore::QAbstractServiceProviderPrivate(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++ Qt3DCore::QAbstractServiceProviderPrivate.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'Qt3DCore::QAbstractServiceProviderPrivate'

  #  A C++ Qt3DCore::QAbstractServiceProviderPrivate Python makes is of a
  #  Cute++ class, in which Python can take functions over. This ritual hands
  #  one over; see 'CuteMixin._takeOver'.
  __take_ritual__ = 'ritual_take_Qt3DCore_QAbstractServiceProviderPrivate'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's Qt3DCore::QAbstractServiceProviderPrivate, each
  #  read and written by rituals of its own. A member that is a value of a
  #  class is read in place: what reading it gives stands for the member
  #  itself, so a change made through it changes this object, as in C++. One
  #  that cannot be changed has no function writing it, and writing it is
  #  refused.
  m_type = Field()
  m_description = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_type.GET
  def _getM_type(self) -> int:
    """
    Reads Qt's data member 'int
    Qt3DCore::QAbstractServiceProviderPrivate::m_type'.
    """
    #  reads the data member int
    #      Qt3DCore::QAbstractServiceProviderPrivate::m_type
    return self.uglySide.call(
        'ritual_get_8Qt3DCore31QAbstractServiceProviderPrivate6m_type',
    )

  @m_description.GET
  def _getM_description(self) -> str:
    """
    Reads Qt's data member 'QString
    Qt3DCore::QAbstractServiceProviderPrivate::m_description'.
    """
    #  reads the data member QString
    #      Qt3DCore::QAbstractServiceProviderPrivate::m_description
    return self.uglySide.call(
        'ritual_get_8Qt3DCore31QAbstractServiceProviderPrivate13m_descripti'
        'on',
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_type.SET
  def _setM_type(self, value: int) -> None:
    """
    Writes Qt's data member 'int
    Qt3DCore::QAbstractServiceProviderPrivate::m_type'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('m_type', value, int)
    #  writes the data member int
    #      Qt3DCore::QAbstractServiceProviderPrivate::m_type
    self.uglySide.call(
        'ritual_set_8Qt3DCore31QAbstractServiceProviderPrivate6m_type',
        value,
    )

  @m_description.SET
  def _setM_description(self, value: str) -> None:
    """
    Writes Qt's data member 'QString
    Qt3DCore::QAbstractServiceProviderPrivate::m_description'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, str):
      raise TypeException('m_description', value, str)
    #  writes the data member QString
    #      Qt3DCore::QAbstractServiceProviderPrivate::m_description
    self.uglySide.call(
        'ritual_set_8Qt3DCore31QAbstractServiceProviderPrivate13m_descripti'
        'on',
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

  @overload(int)
  @overload(int, str)
  def __init__(self, type: int, description: str = '') -> None:
    """
    Notes what was given, for Qt's
    'Qt3DCore::QAbstractServiceProviderPrivate::
    QAbstractServiceProviderPrivate(int type, const QString &description)',
    which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3dcore-qabstractserviceproviderprivate.html

    Parameters
    ----------

    type : int
      Passed on as it is.

    description : str
      Passed on as it is: a QString is made of it for the call. May be left
      out, as in Qt: it is then ''.
    """
    #  Qt3DCore::QAbstractServiceProviderPrivate::
    #      QAbstractServiceProviderPrivate(int type, const QString
    #      &description)
    self._noteCreation(
        QAbstractServiceProviderPrivate, lambda: Rituals.callFrom(
            'Qt3DCore',
            'ritual_ZN8Qt3DCore31QAbstractServiceProviderPrivateC1EiRK7QStr'
            'ing',
            type, description,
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

  def q_func(self) -> Optional[Qt3DCore.QAbstractServiceProvider]:
    """
    Calls Qt's 'QAbstractServiceProvider
    *Qt3DCore::QAbstractServiceProviderPrivate::q_func()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3dcore-qabstractserviceproviderprivate.html

    Returns
    -------

    Optional[Qt3DCore.QAbstractServiceProvider]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QAbstractServiceProvider
    #      *Qt3DCore::QAbstractServiceProviderPrivate::q_func()
    address = self.uglySide.call(
        'ritual_ZN8Qt3DCore31QAbstractServiceProviderPrivate6q_funcEv',
    )
    return Qt3DCore.QAbstractServiceProvider._cuteAt(address)
