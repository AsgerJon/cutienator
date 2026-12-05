"""
QDnsRecordPrivate binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtNetwork/6.12.0/QtNetwork/private/qdnslookup_p.h, Qt 6.12.0. Changes made
#  here are lost.
#
#  Qt means QDnsRecordPrivate to be private: it declares the class in a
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


class QDnsRecordPrivate(QSharedData):
  """
  The cute side of Qt's QDnsRecordPrivate: a plain Python object standing in
  front of one C++ QDnsRecordPrivate.

  It is built on the cute 'QSharedData', as Qt's QDnsRecordPrivate is built
  on Qt's QSharedData, and has everything that class has.

  C++ hands a QDnsRecordPrivate around as a copy, so every C++
  QDnsRecordPrivate behind a cute one is Python's own: it is removed, by the
  ritual named in '__delete_ritual__', when the cute object goes.

  What exists
  -----------

  No function of Qt's QDnsRecordPrivate yet. It can be made from Python, in 2
  ways; see '__init__'. The data members of Qt's QDnsRecordPrivate that
  Python can read are attributes, 2 in all: 'name', 'timeToLive'; see the
  section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QDnsRecordPrivate::~QDnsRecordPrivate()': the destructor: Python
    removes its C++ QDnsRecordPrivate by it, and has no other use for it.

  What to expect
  --------------

  - The C++ QDnsRecordPrivate is created at the first use, not by
    'QDnsRecordPrivate(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a QDnsRecordPrivate back gives a copy the ritual made
    for Python, in a new cute QDnsRecordPrivate.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QDnsRecordPrivate'

  #  Qt's '~QDnsRecordPrivate()'. Naming it makes this a value class: Python
  #  owns every C++ QDnsRecordPrivate behind a cute one, and removes it by
  #  this ritual.
  __delete_ritual__ = 'ritual_ZN17QDnsRecordPrivateD1Ev'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QDnsRecordPrivate, each read and written by
  #  rituals of its own. A member that is a value of a class is read in
  #  place: what reading it gives stands for the member itself, so a change
  #  made through it changes this object, as in C++. One that cannot be
  #  changed has no function writing it, and writing it is refused.
  name = Field()
  timeToLive = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @name.GET
  def _getName(self) -> str:
    """
    Reads Qt's data member 'QString QDnsRecordPrivate::name'.
    """
    #  reads the data member QString QDnsRecordPrivate::name
    return self.uglySide.call('ritual_get_17QDnsRecordPrivate4name')

  @timeToLive.GET
  def _getTimeToLive(self) -> int:
    """
    Reads Qt's data member 'quint32 QDnsRecordPrivate::timeToLive'.
    """
    #  reads the data member quint32 QDnsRecordPrivate::timeToLive
    return self.uglySide.call('ritual_get_17QDnsRecordPrivate10timeToLive')

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @name.SET
  def _setName(self, value: str) -> None:
    """
    Writes Qt's data member 'QString QDnsRecordPrivate::name'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, str):
      raise TypeException('name', value, str)
    #  writes the data member QString QDnsRecordPrivate::name
    self.uglySide.call('ritual_set_17QDnsRecordPrivate4name', value)

  @timeToLive.SET
  def _setTimeToLive(self, value: int) -> None:
    """
    Writes Qt's data member 'quint32 QDnsRecordPrivate::timeToLive'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('timeToLive', value, int)
    #  writes the data member quint32 QDnsRecordPrivate::timeToLive
    self.uglySide.call('ritual_set_17QDnsRecordPrivate10timeToLive', value)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __copy__(self) -> QDnsRecordPrivate:
    """
    Gives a new QDnsRecordPrivate made by Qt's copy constructor: a C++
    QDnsRecordPrivate of its own, which Python owns, holding what this one
    holds.
    """
    return QDnsRecordPrivate(self)

  def __deepcopy__(self, memo: dict) -> QDnsRecordPrivate:
    """As '__copy__': C++ copies a QDnsRecordPrivate whole."""
    return QDnsRecordPrivate(self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload()
  def __init__(self) -> None:
    """
    Notes what was given, for Qt's 'QDnsRecordPrivate::QDnsRecordPrivate()',
    which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qdnsrecordprivate.html#QDnsRecordPrivate
    """
    #  QDnsRecordPrivate::QDnsRecordPrivate()
    self._noteCreation(QDnsRecordPrivate, lambda: Rituals.callFrom(
        'QtNetwork', 'ritual_ZN17QDnsRecordPrivateC1Ev',
    ))

  @overload(THIS)
  def __init__(self, other: QDnsRecordPrivate) -> None:
    """
    Notes what was given, for Qt's
    'QDnsRecordPrivate::QDnsRecordPrivate(const QDnsRecordPrivate &other)',
    which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qdnsrecordprivate.html#QDnsRecordPrivate

    Parameters
    ----------

    other : QDnsRecordPrivate
      Passed on as a value: Qt reads the C++ QDnsRecordPrivate, which stays
      Python's own.
    """
    #  QDnsRecordPrivate::QDnsRecordPrivate(const QDnsRecordPrivate &other)
    self._noteCreation(QDnsRecordPrivate, lambda: Rituals.callFrom(
        'QtNetwork', 'ritual_ZN17QDnsRecordPrivateC1ERKS_',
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
