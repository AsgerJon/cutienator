"""
QMimeTypePrivate binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtCore/6.12.0/QtCore/private/qmimetype_p.h, Qt 6.12.0. Changes made here
#  are lost.
#
#  Qt means QMimeTypePrivate to be private: it declares the class in a header
#  it calls private. cutienator does not care. Qt hands objects of the class
#  out all the same, and a class we are handed is a class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.waitaminute import TypeException

from ..occult import Rituals
from . import QSharedData


class QMimeTypePrivate(QSharedData):
  """
  The cute side of Qt's QMimeTypePrivate: a plain Python object standing in
  front of one C++ QMimeTypePrivate.

  It is built on the cute 'QSharedData', as Qt's QMimeTypePrivate is built on
  Qt's QSharedData, and has everything that class has.

  C++ hands a QMimeTypePrivate around as a copy, so every C++
  QMimeTypePrivate behind a cute one is Python's own: it is removed, by the
  ritual named in '__delete_ritual__', when the cute object goes.

  What exists
  -----------

  No function of Qt's QMimeTypePrivate yet. It can be made from Python, in 3
  ways; see '__init__'. The data members of Qt's QMimeTypePrivate that Python
  can read are attributes, 1 in all: 'name'; see the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QMimeTypePrivate::~QMimeTypePrivate()': the destructor: Python
    removes its C++ QMimeTypePrivate by it, and has no other use for it.

  What to expect
  --------------

  - The C++ QMimeTypePrivate is created at the first use, not by
    'QMimeTypePrivate(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a QMimeTypePrivate back gives a copy the ritual made
    for Python, in a new cute QMimeTypePrivate.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QMimeTypePrivate'

  #  Qt's '~QMimeTypePrivate()'. Naming it makes this a value class: Python
  #  owns every C++ QMimeTypePrivate behind a cute one, and removes it by
  #  this ritual.
  __delete_ritual__ = 'ritual_ZN16QMimeTypePrivateD1Ev'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QMimeTypePrivate, each read and written by
  #  rituals of its own. A member that is a value of a class is read in
  #  place: what reading it gives stands for the member itself, so a change
  #  made through it changes this object, as in C++. One that cannot be
  #  changed has no function writing it, and writing it is refused.
  name = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @name.GET
  def _getName(self) -> str:
    """
    Reads Qt's data member 'QString QMimeTypePrivate::name'.
    """
    #  reads the data member QString QMimeTypePrivate::name
    return self.uglySide.call('ritual_get_16QMimeTypePrivate4name')

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @name.SET
  def _setName(self, value: str) -> None:
    """
    Writes Qt's data member 'QString QMimeTypePrivate::name'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, str):
      raise TypeException('name', value, str)
    #  writes the data member QString QMimeTypePrivate::name
    self.uglySide.call('ritual_set_16QMimeTypePrivate4name', value)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __copy__(self) -> QMimeTypePrivate:
    """
    Gives a new QMimeTypePrivate made by Qt's copy constructor: a C++
    QMimeTypePrivate of its own, which Python owns, holding what this one
    holds.
    """
    return QMimeTypePrivate(self)

  def __deepcopy__(self, memo: dict) -> QMimeTypePrivate:
    """As '__copy__': C++ copies a QMimeTypePrivate whole."""
    return QMimeTypePrivate(self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload()
  def __init__(self) -> None:
    """
    Notes what was given, for Qt's 'QMimeTypePrivate::QMimeTypePrivate()',
    which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qmimetypeprivate.html#QMimeTypePrivate
    """
    #  QMimeTypePrivate::QMimeTypePrivate()
    self._noteCreation(QMimeTypePrivate, lambda: Rituals.callFrom(
        'QtCore', 'ritual_ZN16QMimeTypePrivateC1Ev',
    ))

  @overload(str)
  def __init__(self, name: str) -> None:
    """
    Notes what was given, for Qt's 'QMimeTypePrivate::QMimeTypePrivate(const
    QString &name)', which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qmimetypeprivate.html#QMimeTypePrivate

    Parameters
    ----------

    name : str
      Passed on as it is: a QString is made of it for the call.
    """
    #  QMimeTypePrivate::QMimeTypePrivate(const QString &name)
    self._noteCreation(QMimeTypePrivate, lambda: Rituals.callFrom(
        'QtCore', 'ritual_ZN16QMimeTypePrivateC1ERK7QString', name,
    ))

  @overload(THIS)
  def __init__(self, other: QMimeTypePrivate) -> None:
    """
    Notes what was given, for Qt's 'QMimeTypePrivate::QMimeTypePrivate(const
    QMimeTypePrivate &other)', which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qmimetypeprivate.html#QMimeTypePrivate

    Parameters
    ----------

    other : QMimeTypePrivate
      Passed on as a value: Qt reads the C++ QMimeTypePrivate, which stays
      Python's own.
    """
    #  QMimeTypePrivate::QMimeTypePrivate(const QMimeTypePrivate &other)
    self._noteCreation(QMimeTypePrivate, lambda: Rituals.callFrom(
        'QtCore', 'ritual_ZN16QMimeTypePrivateC1ERKS_', self._valueOf(other),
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
