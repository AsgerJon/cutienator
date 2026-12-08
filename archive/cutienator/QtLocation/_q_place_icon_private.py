"""
QPlaceIconPrivate binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtLocation/6.12.0/QtLocation/private/qplaceicon_p.h, Qt 6.12.0. Changes
#  made here are lost.
#
#  Qt means QPlaceIconPrivate to be private: it declares the class in a
#  header it calls private. cutienator does not care. Qt hands objects of the
#  class out all the same, and a class we are handed is a class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.waitaminute import TypeException

from ..occult import Rituals
from ..QtCore import QMap, QSharedData

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Optional

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class QPlaceIconPrivate(QSharedData):
  """
  The cute side of Qt's QPlaceIconPrivate: a plain Python object standing in
  front of one C++ QPlaceIconPrivate.

  It is built on the cute 'QSharedData', as Qt's QPlaceIconPrivate is built
  on Qt's QSharedData, and has everything that class has.

  C++ hands a QPlaceIconPrivate around as a copy, so every C++
  QPlaceIconPrivate behind a cute one is Python's own: it is removed, by the
  ritual named in '__delete_ritual__', when the cute object goes.

  What exists
  -----------

  Every function of Qt's QPlaceIconPrivate that has a ritual and that Python
  can call so far, 1 name in all: '__eq__'. It can be made from Python, in 2
  ways; see '__init__'. The data members of Qt's QPlaceIconPrivate that
  Python can read are attributes, 2 in all: 'manager', 'parameters'; see the
  section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QPlaceIconPrivate::~QPlaceIconPrivate()': the destructor: Python
    removes its C++ QPlaceIconPrivate by it, and has no other use for it.

  What to expect
  --------------

  - The C++ QPlaceIconPrivate is created at the first use, not by
    'QPlaceIconPrivate(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a QPlaceIconPrivate back gives a copy the ritual made
    for Python, in a new cute QPlaceIconPrivate.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QPlaceIconPrivate'

  #  Qt's '~QPlaceIconPrivate()'. Naming it makes this a value class: Python
  #  owns every C++ QPlaceIconPrivate behind a cute one, and removes it by
  #  this ritual.
  __delete_ritual__ = 'ritual_ZN17QPlaceIconPrivateD1Ev'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QPlaceIconPrivate, each read and written by
  #  rituals of its own. A member that is a value of a class is read in
  #  place: what reading it gives stands for the member itself, so a change
  #  made through it changes this object, as in C++. One that cannot be
  #  changed has no function writing it, and writing it is refused.
  manager = Field()
  parameters = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @manager.GET
  def _getManager(self) -> Optional[QPlaceManager]:
    """
    Reads Qt's data member 'QPlaceManager * QPlaceIconPrivate::manager'.
    """
    #  reads the data member QPlaceManager * QPlaceIconPrivate::manager
    address = self.uglySide.call('ritual_get_17QPlaceIconPrivate7manager')
    from . import QPlaceManager
    return QPlaceManager._cuteAt(address)

  @parameters.GET
  def _getParameters(self) -> QMap[str, QVariant]:
    """
    Reads Qt's data member 'QVariantMap QPlaceIconPrivate::parameters' in
    place: what it gives stands for the member itself, and a change made
    through it changes this QPlaceIconPrivate. It keeps this object alive
    while it is held.
    """
    #  reads the data member QVariantMap QPlaceIconPrivate::parameters
    address = self.uglySide.call(
        'ritual_get_17QPlaceIconPrivate10parameters',
    )
    from ..QtCore import QVariant
    return QMap[str, QVariant]._cuteInside(address, self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @manager.SET
  def _setManager(self, value: QPlaceManager) -> None:
    """
    Writes Qt's data member 'QPlaceManager * QPlaceIconPrivate::manager'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    from . import QPlaceManager
    if not isinstance(value, (QPlaceManager, NoneType)):
      raise TypeException('manager', value, QPlaceManager, NoneType)
    #  writes the data member QPlaceManager * QPlaceIconPrivate::manager
    self.uglySide.call(
        'ritual_set_17QPlaceIconPrivate7manager', self._addressOf(value),
    )

  @parameters.SET
  def _setParameters(self, value: QMap[str, QVariant]) -> None:
    """
    Writes Qt's data member 'QVariantMap QPlaceIconPrivate::parameters'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    from ..QtCore import QVariant
    if isinstance(value, (list, tuple)):
      value = QMap[str, QVariant](value)
    if not isinstance(value, QMap[str, QVariant]):
      raise TypeException('parameters', value, QMap[str, QVariant])
    #  writes the data member QVariantMap QPlaceIconPrivate::parameters
    self.uglySide.call(
        'ritual_set_17QPlaceIconPrivate10parameters', self._valueOf(value),
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __copy__(self) -> QPlaceIconPrivate:
    """
    Gives a new QPlaceIconPrivate made by Qt's copy constructor: a C++
    QPlaceIconPrivate of its own, which Python owns, holding what this one
    holds.
    """
    return QPlaceIconPrivate(self)

  def __deepcopy__(self, memo: dict) -> QPlaceIconPrivate:
    """As '__copy__': C++ copies a QPlaceIconPrivate whole."""
    return QPlaceIconPrivate(self)

  @overload(THIS)
  def __eq__(self, other: QPlaceIconPrivate) -> bool:
    """
    Calls Qt's 'bool QPlaceIconPrivate::operator==(const QPlaceIconPrivate
    &other) const'.

    Qt's own words: https://doc.qt.io/qt-6/qplaceiconprivate.html#operator==

    Parameters
    ----------

    other : QPlaceIconPrivate
      Passed on as a value: Qt reads the C++ QPlaceIconPrivate, which stays
      Python's own.
    """
    #  bool QPlaceIconPrivate::operator==(const QPlaceIconPrivate &other)
    #      const
    return self.uglySide.call(
        'ritual_ZNK17QPlaceIconPrivateeqERKS_', self._valueOf(other),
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
    Notes what was given, for Qt's 'QPlaceIconPrivate::QPlaceIconPrivate()',
    which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qplaceiconprivate.html#QPlaceIconPrivate
    """
    #  QPlaceIconPrivate::QPlaceIconPrivate()
    self._noteCreation(QPlaceIconPrivate, lambda: Rituals.callFrom(
        'QtLocation', 'ritual_ZN17QPlaceIconPrivateC1Ev',
    ))

  @overload(THIS)
  def __init__(self, other: QPlaceIconPrivate) -> None:
    """
    Notes what was given, for Qt's
    'QPlaceIconPrivate::QPlaceIconPrivate(const QPlaceIconPrivate &other)',
    which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qplaceiconprivate.html#QPlaceIconPrivate

    Parameters
    ----------

    other : QPlaceIconPrivate
      Passed on as a value: Qt reads the C++ QPlaceIconPrivate, which stays
      Python's own.
    """
    #  QPlaceIconPrivate::QPlaceIconPrivate(const QPlaceIconPrivate &other)
    self._noteCreation(QPlaceIconPrivate, lambda: Rituals.callFrom(
        'QtLocation', 'ritual_ZN17QPlaceIconPrivateC1ERKS_',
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
