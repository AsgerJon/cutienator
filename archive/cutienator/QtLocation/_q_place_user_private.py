"""
QPlaceUserPrivate binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtLocation/6.12.0/QtLocation/private/qplaceuser_p.h, Qt 6.12.0. Changes
#  made here are lost.
#
#  Qt means QPlaceUserPrivate to be private: it declares the class in a
#  header it calls private. cutienator does not care. Qt hands objects of the
#  class out all the same, and a class we are handed is a class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.waitaminute import TypeException

from ..occult import Rituals
from ..QtCore import QSharedData


class QPlaceUserPrivate(QSharedData):
  """
  The cute side of Qt's QPlaceUserPrivate: a plain Python object standing in
  front of one C++ QPlaceUserPrivate.

  It is built on the cute 'QSharedData', as Qt's QPlaceUserPrivate is built
  on Qt's QSharedData, and has everything that class has.

  C++ hands a QPlaceUserPrivate around as a copy, so every C++
  QPlaceUserPrivate behind a cute one is Python's own: it is removed, by the
  ritual named in '__delete_ritual__', when the cute object goes.

  What exists
  -----------

  Every function of Qt's QPlaceUserPrivate that has a ritual and that Python
  can call so far, 1 name in all: '__eq__'. It can be made from Python, in 2
  ways; see '__init__'. The data members of Qt's QPlaceUserPrivate that
  Python can read are attributes, 2 in all: 'userId', 'name'; see the section
  'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QPlaceUserPrivate::~QPlaceUserPrivate()': the destructor: Python
    removes its C++ QPlaceUserPrivate by it, and has no other use for it.

  What to expect
  --------------

  - The C++ QPlaceUserPrivate is created at the first use, not by
    'QPlaceUserPrivate(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a QPlaceUserPrivate back gives a copy the ritual made
    for Python, in a new cute QPlaceUserPrivate.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QPlaceUserPrivate'

  #  Qt's '~QPlaceUserPrivate()'. Naming it makes this a value class: Python
  #  owns every C++ QPlaceUserPrivate behind a cute one, and removes it by
  #  this ritual.
  __delete_ritual__ = 'ritual_ZN17QPlaceUserPrivateD1Ev'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QPlaceUserPrivate, each read and written by
  #  rituals of its own. A member that is a value of a class is read in
  #  place: what reading it gives stands for the member itself, so a change
  #  made through it changes this object, as in C++. One that cannot be
  #  changed has no function writing it, and writing it is refused.
  userId = Field()
  name = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @userId.GET
  def _getUserId(self) -> str:
    """
    Reads Qt's data member 'QString QPlaceUserPrivate::userId'.
    """
    #  reads the data member QString QPlaceUserPrivate::userId
    return self.uglySide.call('ritual_get_17QPlaceUserPrivate6userId')

  @name.GET
  def _getName(self) -> str:
    """
    Reads Qt's data member 'QString QPlaceUserPrivate::name'.
    """
    #  reads the data member QString QPlaceUserPrivate::name
    return self.uglySide.call('ritual_get_17QPlaceUserPrivate4name')

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @userId.SET
  def _setUserId(self, value: str) -> None:
    """
    Writes Qt's data member 'QString QPlaceUserPrivate::userId'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, str):
      raise TypeException('userId', value, str)
    #  writes the data member QString QPlaceUserPrivate::userId
    self.uglySide.call('ritual_set_17QPlaceUserPrivate6userId', value)

  @name.SET
  def _setName(self, value: str) -> None:
    """
    Writes Qt's data member 'QString QPlaceUserPrivate::name'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, str):
      raise TypeException('name', value, str)
    #  writes the data member QString QPlaceUserPrivate::name
    self.uglySide.call('ritual_set_17QPlaceUserPrivate4name', value)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __copy__(self) -> QPlaceUserPrivate:
    """
    Gives a new QPlaceUserPrivate made by Qt's copy constructor: a C++
    QPlaceUserPrivate of its own, which Python owns, holding what this one
    holds.
    """
    return QPlaceUserPrivate(self)

  def __deepcopy__(self, memo: dict) -> QPlaceUserPrivate:
    """As '__copy__': C++ copies a QPlaceUserPrivate whole."""
    return QPlaceUserPrivate(self)

  @overload(THIS)
  def __eq__(self, other: QPlaceUserPrivate) -> bool:
    """
    Calls Qt's 'bool QPlaceUserPrivate::operator==(const QPlaceUserPrivate
    &other) const'.

    Qt's own words: https://doc.qt.io/qt-6/qplaceuserprivate.html#operator==

    Parameters
    ----------

    other : QPlaceUserPrivate
      Passed on as a value: Qt reads the C++ QPlaceUserPrivate, which stays
      Python's own.
    """
    #  bool QPlaceUserPrivate::operator==(const QPlaceUserPrivate &other)
    #      const
    return self.uglySide.call(
        'ritual_ZNK17QPlaceUserPrivateeqERKS_', self._valueOf(other),
    )

  @overload.fallback
  def __eq__(self, *args: object) -> object:
    """
    Tells Python that no function of this name takes what it was
    handed, with Python's own word for it. Python then asks the
    other side of the operator.
    """
    return NotImplemented

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload()
  def __init__(self) -> None:
    """
    Notes what was given, for Qt's 'QPlaceUserPrivate::QPlaceUserPrivate()',
    which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qplaceuserprivate.html#QPlaceUserPrivate
    """
    #  QPlaceUserPrivate::QPlaceUserPrivate()
    self._noteCreation(QPlaceUserPrivate, lambda: Rituals.callFrom(
        'QtLocation', 'ritual_ZN17QPlaceUserPrivateC1Ev',
    ))

  @overload(THIS)
  def __init__(self, other: QPlaceUserPrivate) -> None:
    """
    Notes what was given, for Qt's
    'QPlaceUserPrivate::QPlaceUserPrivate(const QPlaceUserPrivate &other)',
    which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qplaceuserprivate.html#QPlaceUserPrivate

    Parameters
    ----------

    other : QPlaceUserPrivate
      Passed on as a value: Qt reads the C++ QPlaceUserPrivate, which stays
      Python's own.
    """
    #  QPlaceUserPrivate::QPlaceUserPrivate(const QPlaceUserPrivate &other)
    self._noteCreation(QPlaceUserPrivate, lambda: Rituals.callFrom(
        'QtLocation', 'ritual_ZN17QPlaceUserPrivateC1ERKS_',
        self._valueOf(other),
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
