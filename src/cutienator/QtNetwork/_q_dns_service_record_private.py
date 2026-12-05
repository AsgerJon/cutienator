"""
QDnsServiceRecordPrivate binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtNetwork/6.12.0/QtNetwork/private/qdnslookup_p.h, Qt 6.12.0. Changes made
#  here are lost.
#
#  Qt means QDnsServiceRecordPrivate to be private: it declares the class in
#  a header it calls private. cutienator does not care. Qt hands objects of
#  the class out all the same, and a class we are handed is a class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.waitaminute import TypeException

from ..occult import Rituals
from . import QDnsRecordPrivate


class QDnsServiceRecordPrivate(QDnsRecordPrivate):
  """
  The cute side of Qt's QDnsServiceRecordPrivate: a plain Python object
  standing in front of one C++ QDnsServiceRecordPrivate.

  It is built on the cute 'QDnsRecordPrivate', as Qt's
  QDnsServiceRecordPrivate is built on Qt's QDnsRecordPrivate, and has
  everything that class has.

  C++ hands a QDnsServiceRecordPrivate around as a copy, so every C++
  QDnsServiceRecordPrivate behind a cute one is Python's own: it is removed,
  by the ritual named in '__delete_ritual__', when the cute object goes.

  What exists
  -----------

  No function of Qt's QDnsServiceRecordPrivate yet. It can be made from
  Python, in 2 ways; see '__init__'. The data members of Qt's
  QDnsServiceRecordPrivate that Python can read are attributes, 4 in all:
  'target', 'port', 'priority', 'weight'; see the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QDnsServiceRecordPrivate::~QDnsServiceRecordPrivate()': the
    destructor: Python removes its C++ QDnsServiceRecordPrivate by it, and
    has no other use for it.

  What to expect
  --------------

  - The C++ QDnsServiceRecordPrivate is created at the first use, not by
    'QDnsServiceRecordPrivate(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a QDnsServiceRecordPrivate back gives a copy the ritual
    made for Python, in a new cute QDnsServiceRecordPrivate.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QDnsServiceRecordPrivate'

  #  Qt's '~QDnsServiceRecordPrivate()'. Naming it makes this a value class:
  #  Python owns every C++ QDnsServiceRecordPrivate behind a cute one, and
  #  removes it by this ritual.
  __delete_ritual__ = 'ritual_ZN24QDnsServiceRecordPrivateD1Ev'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QDnsServiceRecordPrivate, each read and written
  #  by rituals of its own. A member that is a value of a class is read in
  #  place: what reading it gives stands for the member itself, so a change
  #  made through it changes this object, as in C++. One that cannot be
  #  changed has no function writing it, and writing it is refused.
  target = Field()
  port = Field()
  priority = Field()
  weight = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @target.GET
  def _getTarget(self) -> str:
    """
    Reads Qt's data member 'QString QDnsServiceRecordPrivate::target'.
    """
    #  reads the data member QString QDnsServiceRecordPrivate::target
    return self.uglySide.call('ritual_get_24QDnsServiceRecordPrivate6target')

  @port.GET
  def _getPort(self) -> int:
    """
    Reads Qt's data member 'quint16 QDnsServiceRecordPrivate::port'.
    """
    #  reads the data member quint16 QDnsServiceRecordPrivate::port
    return self.uglySide.call('ritual_get_24QDnsServiceRecordPrivate4port')

  @priority.GET
  def _getPriority(self) -> int:
    """
    Reads Qt's data member 'quint16 QDnsServiceRecordPrivate::priority'.
    """
    #  reads the data member quint16 QDnsServiceRecordPrivate::priority
    return self.uglySide.call(
        'ritual_get_24QDnsServiceRecordPrivate8priority',
    )

  @weight.GET
  def _getWeight(self) -> int:
    """
    Reads Qt's data member 'quint16 QDnsServiceRecordPrivate::weight'.
    """
    #  reads the data member quint16 QDnsServiceRecordPrivate::weight
    return self.uglySide.call('ritual_get_24QDnsServiceRecordPrivate6weight')

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @target.SET
  def _setTarget(self, value: str) -> None:
    """
    Writes Qt's data member 'QString QDnsServiceRecordPrivate::target'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, str):
      raise TypeException('target', value, str)
    #  writes the data member QString QDnsServiceRecordPrivate::target
    self.uglySide.call('ritual_set_24QDnsServiceRecordPrivate6target', value)

  @port.SET
  def _setPort(self, value: int) -> None:
    """
    Writes Qt's data member 'quint16 QDnsServiceRecordPrivate::port'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('port', value, int)
    #  writes the data member quint16 QDnsServiceRecordPrivate::port
    self.uglySide.call('ritual_set_24QDnsServiceRecordPrivate4port', value)

  @priority.SET
  def _setPriority(self, value: int) -> None:
    """
    Writes Qt's data member 'quint16 QDnsServiceRecordPrivate::priority'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('priority', value, int)
    #  writes the data member quint16 QDnsServiceRecordPrivate::priority
    self.uglySide.call(
        'ritual_set_24QDnsServiceRecordPrivate8priority', value,
    )

  @weight.SET
  def _setWeight(self, value: int) -> None:
    """
    Writes Qt's data member 'quint16 QDnsServiceRecordPrivate::weight'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('weight', value, int)
    #  writes the data member quint16 QDnsServiceRecordPrivate::weight
    self.uglySide.call('ritual_set_24QDnsServiceRecordPrivate6weight', value)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __copy__(self) -> QDnsServiceRecordPrivate:
    """
    Gives a new QDnsServiceRecordPrivate made by Qt's copy constructor: a C++
    QDnsServiceRecordPrivate of its own, which Python owns, holding what this
    one holds.
    """
    return QDnsServiceRecordPrivate(self)

  def __deepcopy__(self, memo: dict) -> QDnsServiceRecordPrivate:
    """As '__copy__': C++ copies a QDnsServiceRecordPrivate whole."""
    return QDnsServiceRecordPrivate(self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload()
  def __init__(self) -> None:
    """
    Notes what was given, for Qt's
    'QDnsServiceRecordPrivate::QDnsServiceRecordPrivate()', which is called
    at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qdnsservicerecordprivate.html
    """
    #  QDnsServiceRecordPrivate::QDnsServiceRecordPrivate()
    self._noteCreation(QDnsServiceRecordPrivate, lambda: Rituals.callFrom(
        'QtNetwork', 'ritual_ZN24QDnsServiceRecordPrivateC1Ev',
    ))

  @overload(THIS)
  def __init__(self, other: QDnsServiceRecordPrivate) -> None:
    """
    Notes what was given, for Qt's
    'QDnsServiceRecordPrivate::QDnsServiceRecordPrivate(const
    QDnsServiceRecordPrivate &other)', which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qdnsservicerecordprivate.html

    Parameters
    ----------

    other : QDnsServiceRecordPrivate
      Passed on as a value: Qt reads the C++ QDnsServiceRecordPrivate, which
      stays Python's own.
    """
    #  QDnsServiceRecordPrivate::QDnsServiceRecordPrivate(const
    #      QDnsServiceRecordPrivate &other)
    self._noteCreation(QDnsServiceRecordPrivate, lambda: Rituals.callFrom(
        'QtNetwork', 'ritual_ZN24QDnsServiceRecordPrivateC1ERKS_',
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
