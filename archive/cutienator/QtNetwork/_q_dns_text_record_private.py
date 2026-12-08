"""
QDnsTextRecordPrivate binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtNetwork/6.12.0/QtNetwork/private/qdnslookup_p.h, Qt 6.12.0. Changes made
#  here are lost.
#
#  Qt means QDnsTextRecordPrivate to be private: it declares the class in a
#  header it calls private. cutienator does not care. Qt hands objects of the
#  class out all the same, and a class we are handed is a class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.waitaminute import TypeException

from ..occult import Rituals
from ..QtCore import QList
from . import QDnsRecordPrivate


class QDnsTextRecordPrivate(QDnsRecordPrivate):
  """
  The cute side of Qt's QDnsTextRecordPrivate: a plain Python object standing
  in front of one C++ QDnsTextRecordPrivate.

  It is built on the cute 'QDnsRecordPrivate', as Qt's QDnsTextRecordPrivate
  is built on Qt's QDnsRecordPrivate, and has everything that class has.

  C++ hands a QDnsTextRecordPrivate around as a copy, so every C++
  QDnsTextRecordPrivate behind a cute one is Python's own: it is removed, by
  the ritual named in '__delete_ritual__', when the cute object goes.

  What exists
  -----------

  No function of Qt's QDnsTextRecordPrivate yet. It can be made from Python,
  in 2 ways; see '__init__'. The data members of Qt's QDnsTextRecordPrivate
  that Python can read are attributes, 1 in all: 'values'; see the section
  'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QDnsTextRecordPrivate::~QDnsTextRecordPrivate()': the destructor:
    Python removes its C++ QDnsTextRecordPrivate by it, and has no other use
    for it.

  What to expect
  --------------

  - The C++ QDnsTextRecordPrivate is created at the first use, not by
    'QDnsTextRecordPrivate(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a QDnsTextRecordPrivate back gives a copy the ritual
    made for Python, in a new cute QDnsTextRecordPrivate.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QDnsTextRecordPrivate'

  #  Qt's '~QDnsTextRecordPrivate()'. Naming it makes this a value class:
  #  Python owns every C++ QDnsTextRecordPrivate behind a cute one, and
  #  removes it by this ritual.
  __delete_ritual__ = 'ritual_ZN21QDnsTextRecordPrivateD1Ev'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QDnsTextRecordPrivate, each read and written by
  #  rituals of its own. A member that is a value of a class is read in
  #  place: what reading it gives stands for the member itself, so a change
  #  made through it changes this object, as in C++. One that cannot be
  #  changed has no function writing it, and writing it is refused.
  values = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @values.GET
  def _getValues(self) -> QList[QByteArray]:
    """
    Reads Qt's data member 'QList<QByteArray> QDnsTextRecordPrivate::values'
    in place: what it gives stands for the member itself, and a change made
    through it changes this QDnsTextRecordPrivate. It keeps this object alive
    while it is held.
    """
    #  reads the data member QList<QByteArray> QDnsTextRecordPrivate::values
    address = self.uglySide.call('ritual_get_21QDnsTextRecordPrivate6values')
    from ..QtCore import QByteArray
    return QList[QByteArray]._cuteInside(address, self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @values.SET
  def _setValues(self, value: QList[QByteArray]) -> None:
    """
    Writes Qt's data member 'QList<QByteArray>
    QDnsTextRecordPrivate::values'. Anything but what the member holds is
    refused with 'TypeException'.
    """
    from ..QtCore import QByteArray
    if isinstance(value, (list, tuple)):
      value = QList[QByteArray](value)
    if not isinstance(value, QList[QByteArray]):
      raise TypeException('values', value, QList[QByteArray])
    #  writes the data member QList<QByteArray> QDnsTextRecordPrivate::values
    self.uglySide.call(
        'ritual_set_21QDnsTextRecordPrivate6values', self._valueOf(value),
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __copy__(self) -> QDnsTextRecordPrivate:
    """
    Gives a new QDnsTextRecordPrivate made by Qt's copy constructor: a C++
    QDnsTextRecordPrivate of its own, which Python owns, holding what this
    one holds.
    """
    return QDnsTextRecordPrivate(self)

  def __deepcopy__(self, memo: dict) -> QDnsTextRecordPrivate:
    """As '__copy__': C++ copies a QDnsTextRecordPrivate whole."""
    return QDnsTextRecordPrivate(self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload()
  def __init__(self) -> None:
    """
    Notes what was given, for Qt's
    'QDnsTextRecordPrivate::QDnsTextRecordPrivate()', which is called at the
    first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qdnstextrecordprivate.html#QDnsTextRecordPrivate
    """
    #  QDnsTextRecordPrivate::QDnsTextRecordPrivate()
    self._noteCreation(QDnsTextRecordPrivate, lambda: Rituals.callFrom(
        'QtNetwork', 'ritual_ZN21QDnsTextRecordPrivateC1Ev',
    ))

  @overload(THIS)
  def __init__(self, other: QDnsTextRecordPrivate) -> None:
    """
    Notes what was given, for Qt's
    'QDnsTextRecordPrivate::QDnsTextRecordPrivate(const QDnsTextRecordPrivate
    &other)', which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qdnstextrecordprivate.html#QDnsTextRecordPrivate

    Parameters
    ----------

    other : QDnsTextRecordPrivate
      Passed on as a value: Qt reads the C++ QDnsTextRecordPrivate, which
      stays Python's own.
    """
    #  QDnsTextRecordPrivate::QDnsTextRecordPrivate(const
    #      QDnsTextRecordPrivate &other)
    self._noteCreation(QDnsTextRecordPrivate, lambda: Rituals.callFrom(
        'QtNetwork', 'ritual_ZN21QDnsTextRecordPrivateC1ERKS_',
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
