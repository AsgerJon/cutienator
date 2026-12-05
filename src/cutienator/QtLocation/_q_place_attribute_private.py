"""
QPlaceAttributePrivate binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtLocation/6.12.0/QtLocation/private/qplaceattribute_p.h, Qt 6.12.0.
#  Changes made here are lost.
#
#  Qt means QPlaceAttributePrivate to be private: it declares the class in a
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


class QPlaceAttributePrivate(QSharedData):
  """
  The cute side of Qt's QPlaceAttributePrivate: a plain Python object
  standing in front of one C++ QPlaceAttributePrivate.

  It is built on the cute 'QSharedData', as Qt's QPlaceAttributePrivate is
  built on Qt's QSharedData, and has everything that class has.

  C++ hands a QPlaceAttributePrivate around as a copy, so every C++
  QPlaceAttributePrivate behind a cute one is Python's own: it is removed, by
  the ritual named in '__delete_ritual__', when the cute object goes.

  What exists
  -----------

  Every function of Qt's QPlaceAttributePrivate that has a ritual and that
  Python can call so far, 2 names in all: '__eq__', 'isEmpty'. It can be made
  from Python, in 2 ways; see '__init__'. The data members of Qt's
  QPlaceAttributePrivate that Python can read are attributes, 2 in all:
  'label', 'text'; see the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QPlaceAttributePrivate::~QPlaceAttributePrivate()': the destructor:
    Python removes its C++ QPlaceAttributePrivate by it, and has no other use
    for it.

  What to expect
  --------------

  - The C++ QPlaceAttributePrivate is created at the first use, not by
    'QPlaceAttributePrivate(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a QPlaceAttributePrivate back gives a copy the ritual
    made for Python, in a new cute QPlaceAttributePrivate.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QPlaceAttributePrivate'

  #  Qt's '~QPlaceAttributePrivate()'. Naming it makes this a value class:
  #  Python owns every C++ QPlaceAttributePrivate behind a cute one, and
  #  removes it by this ritual.
  __delete_ritual__ = 'ritual_ZN22QPlaceAttributePrivateD1Ev'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QPlaceAttributePrivate, each read and written
  #  by rituals of its own. A member that is a value of a class is read in
  #  place: what reading it gives stands for the member itself, so a change
  #  made through it changes this object, as in C++. One that cannot be
  #  changed has no function writing it, and writing it is refused.
  label = Field()
  text = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @label.GET
  def _getLabel(self) -> str:
    """
    Reads Qt's data member 'QString QPlaceAttributePrivate::label'.
    """
    #  reads the data member QString QPlaceAttributePrivate::label
    return self.uglySide.call('ritual_get_22QPlaceAttributePrivate5label')

  @text.GET
  def _getText(self) -> str:
    """
    Reads Qt's data member 'QString QPlaceAttributePrivate::text'.
    """
    #  reads the data member QString QPlaceAttributePrivate::text
    return self.uglySide.call('ritual_get_22QPlaceAttributePrivate4text')

  def isEmpty(self) -> bool:
    """
    Calls Qt's 'bool QPlaceAttributePrivate::isEmpty() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qplaceattributeprivate.html#isEmpty
    """
    #  bool QPlaceAttributePrivate::isEmpty() const
    return self.uglySide.call('ritual_ZNK22QPlaceAttributePrivate7isEmptyEv')

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @label.SET
  def _setLabel(self, value: str) -> None:
    """
    Writes Qt's data member 'QString QPlaceAttributePrivate::label'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, str):
      raise TypeException('label', value, str)
    #  writes the data member QString QPlaceAttributePrivate::label
    self.uglySide.call('ritual_set_22QPlaceAttributePrivate5label', value)

  @text.SET
  def _setText(self, value: str) -> None:
    """
    Writes Qt's data member 'QString QPlaceAttributePrivate::text'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, str):
      raise TypeException('text', value, str)
    #  writes the data member QString QPlaceAttributePrivate::text
    self.uglySide.call('ritual_set_22QPlaceAttributePrivate4text', value)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __copy__(self) -> QPlaceAttributePrivate:
    """
    Gives a new QPlaceAttributePrivate made by Qt's copy constructor: a C++
    QPlaceAttributePrivate of its own, which Python owns, holding what this
    one holds.
    """
    return QPlaceAttributePrivate(self)

  def __deepcopy__(self, memo: dict) -> QPlaceAttributePrivate:
    """As '__copy__': C++ copies a QPlaceAttributePrivate whole."""
    return QPlaceAttributePrivate(self)

  @overload(THIS)
  def __eq__(self, other: QPlaceAttributePrivate) -> bool:
    """
    Calls Qt's 'bool QPlaceAttributePrivate::operator==(const
    QPlaceAttributePrivate &other) const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qplaceattributeprivate.html#operator==

    Parameters
    ----------

    other : QPlaceAttributePrivate
      Passed on as a value: Qt reads the C++ QPlaceAttributePrivate, which
      stays Python's own.
    """
    #  bool QPlaceAttributePrivate::operator==(const QPlaceAttributePrivate
    #      &other) const
    return self.uglySide.call(
        'ritual_ZNK22QPlaceAttributePrivateeqERKS_', self._valueOf(other),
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
    Notes what was given, for Qt's
    'QPlaceAttributePrivate::QPlaceAttributePrivate()', which is called at
    the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qplaceattributeprivate.html#QPlaceAttributePrivate
    """
    #  QPlaceAttributePrivate::QPlaceAttributePrivate()
    self._noteCreation(QPlaceAttributePrivate, lambda: Rituals.callFrom(
        'QtLocation', 'ritual_ZN22QPlaceAttributePrivateC1Ev',
    ))

  @overload(THIS)
  def __init__(self, other: QPlaceAttributePrivate) -> None:
    """
    Notes what was given, for Qt's
    'QPlaceAttributePrivate::QPlaceAttributePrivate(const
    QPlaceAttributePrivate &other)', which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qplaceattributeprivate.html#QPlaceAttributePrivate

    Parameters
    ----------

    other : QPlaceAttributePrivate
      Passed on as a value: Qt reads the C++ QPlaceAttributePrivate, which
      stays Python's own.
    """
    #  QPlaceAttributePrivate::QPlaceAttributePrivate(const
    #      QPlaceAttributePrivate &other)
    self._noteCreation(QPlaceAttributePrivate, lambda: Rituals.callFrom(
        'QtLocation', 'ritual_ZN22QPlaceAttributePrivateC1ERKS_',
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
