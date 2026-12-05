"""
QGeoLocationPrivate binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtPositioning/6.12.0/QtPositioning/private/qgeolocation_p.h, Qt 6.12.0.
#  Changes made here are lost.
#
#  Qt means QGeoLocationPrivate to be private: it declares the class in a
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


class QGeoLocationPrivate(QSharedData):
  """
  The cute side of Qt's QGeoLocationPrivate: a plain Python object standing
  in front of one C++ QGeoLocationPrivate.

  It is built on the cute 'QSharedData', as Qt's QGeoLocationPrivate is built
  on Qt's QSharedData, and has everything that class has.

  C++ hands a QGeoLocationPrivate around as a copy, so every C++
  QGeoLocationPrivate behind a cute one is Python's own: it is removed, by
  the ritual named in '__delete_ritual__', when the cute object goes.

  What exists
  -----------

  Every function of Qt's QGeoLocationPrivate that has a ritual and that
  Python can call so far, 2 names in all: '__eq__', 'isEmpty'. It can be made
  from Python, in 2 ways; see '__init__'. The data members of Qt's
  QGeoLocationPrivate that Python can read are attributes, 4 in all:
  'address', 'coordinate', 'viewport', 'extendedAttributes'; see the section
  'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QGeoLocationPrivate::~QGeoLocationPrivate()': the destructor:
    Python removes its C++ QGeoLocationPrivate by it, and has no other use
    for it.

  What to expect
  --------------

  - The C++ QGeoLocationPrivate is created at the first use, not by
    'QGeoLocationPrivate(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a QGeoLocationPrivate back gives a copy the ritual made
    for Python, in a new cute QGeoLocationPrivate.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QGeoLocationPrivate'

  #  Qt's '~QGeoLocationPrivate()'. Naming it makes this a value class:
  #  Python owns every C++ QGeoLocationPrivate behind a cute one, and removes
  #  it by this ritual.
  __delete_ritual__ = 'ritual_ZN19QGeoLocationPrivateD1Ev'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QGeoLocationPrivate, each read and written by
  #  rituals of its own. A member that is a value of a class is read in
  #  place: what reading it gives stands for the member itself, so a change
  #  made through it changes this object, as in C++. One that cannot be
  #  changed has no function writing it, and writing it is refused.
  address = Field()
  coordinate = Field()
  viewport = Field()
  extendedAttributes = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @address.GET
  def _getAddress(self) -> QGeoAddress:
    """
    Reads Qt's data member 'QGeoAddress QGeoLocationPrivate::address' in
    place: what it gives stands for the member itself, and a change made
    through it changes this QGeoLocationPrivate. It keeps this object alive
    while it is held.
    """
    #  reads the data member QGeoAddress QGeoLocationPrivate::address
    address = self.uglySide.call('ritual_get_19QGeoLocationPrivate7address')
    from . import QGeoAddress
    return QGeoAddress._cuteInside(address, self)

  @coordinate.GET
  def _getCoordinate(self) -> QGeoCoordinate:
    """
    Reads Qt's data member 'QGeoCoordinate QGeoLocationPrivate::coordinate'
    in place: what it gives stands for the member itself, and a change made
    through it changes this QGeoLocationPrivate. It keeps this object alive
    while it is held.
    """
    #  reads the data member QGeoCoordinate QGeoLocationPrivate::coordinate
    address = self.uglySide.call(
        'ritual_get_19QGeoLocationPrivate10coordinate',
    )
    from . import QGeoCoordinate
    return QGeoCoordinate._cuteInside(address, self)

  @viewport.GET
  def _getViewport(self) -> QGeoShape:
    """
    Reads Qt's data member 'QGeoShape QGeoLocationPrivate::viewport' in
    place: what it gives stands for the member itself, and a change made
    through it changes this QGeoLocationPrivate. It keeps this object alive
    while it is held.
    """
    #  reads the data member QGeoShape QGeoLocationPrivate::viewport
    address = self.uglySide.call('ritual_get_19QGeoLocationPrivate8viewport')
    from . import QGeoShape
    return QGeoShape._cuteInside(address, self)

  @extendedAttributes.GET
  def _getExtendedAttributes(self) -> QMap[str, QVariant]:
    """
    Reads Qt's data member 'QVariantMap
    QGeoLocationPrivate::extendedAttributes' in place: what it gives stands
    for the member itself, and a change made through it changes this
    QGeoLocationPrivate. It keeps this object alive while it is held.
    """
    #  reads the data member QVariantMap
    #      QGeoLocationPrivate::extendedAttributes
    address = self.uglySide.call(
        'ritual_get_19QGeoLocationPrivate18extendedAttributes',
    )
    from ..QtCore import QVariant
    return QMap[str, QVariant]._cuteInside(address, self)

  def isEmpty(self) -> bool:
    """
    Calls Qt's 'bool QGeoLocationPrivate::isEmpty() const'.

    Qt's own words: https://doc.qt.io/qt-6/qgeolocationprivate.html#isEmpty
    """
    #  bool QGeoLocationPrivate::isEmpty() const
    return self.uglySide.call('ritual_ZNK19QGeoLocationPrivate7isEmptyEv')

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @address.SET
  def _setAddress(self, value: QGeoAddress) -> None:
    """
    Writes Qt's data member 'QGeoAddress QGeoLocationPrivate::address'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    from . import QGeoAddress
    if not isinstance(value, QGeoAddress):
      raise TypeException('address', value, QGeoAddress)
    #  writes the data member QGeoAddress QGeoLocationPrivate::address
    self.uglySide.call(
        'ritual_set_19QGeoLocationPrivate7address', self._valueOf(value),
    )

  @coordinate.SET
  def _setCoordinate(self, value: QGeoCoordinate) -> None:
    """
    Writes Qt's data member 'QGeoCoordinate QGeoLocationPrivate::coordinate'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    from . import QGeoCoordinate
    if not isinstance(value, QGeoCoordinate):
      raise TypeException('coordinate', value, QGeoCoordinate)
    #  writes the data member QGeoCoordinate QGeoLocationPrivate::coordinate
    self.uglySide.call(
        'ritual_set_19QGeoLocationPrivate10coordinate', self._valueOf(value),
    )

  @viewport.SET
  def _setViewport(self, value: QGeoShape) -> None:
    """
    Writes Qt's data member 'QGeoShape QGeoLocationPrivate::viewport'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    from . import QGeoShape
    if not isinstance(value, QGeoShape):
      raise TypeException('viewport', value, QGeoShape)
    #  writes the data member QGeoShape QGeoLocationPrivate::viewport
    self.uglySide.call(
        'ritual_set_19QGeoLocationPrivate8viewport', self._valueOf(value),
    )

  @extendedAttributes.SET
  def _setExtendedAttributes(self, value: QMap[str, QVariant]) -> None:
    """
    Writes Qt's data member 'QVariantMap
    QGeoLocationPrivate::extendedAttributes'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    from ..QtCore import QVariant
    if isinstance(value, (list, tuple)):
      value = QMap[str, QVariant](value)
    if not isinstance(value, QMap[str, QVariant]):
      raise TypeException('extendedAttributes', value, QMap[str, QVariant])
    #  writes the data member QVariantMap
    #      QGeoLocationPrivate::extendedAttributes
    self.uglySide.call(
        'ritual_set_19QGeoLocationPrivate18extendedAttributes',
        self._valueOf(value),
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __copy__(self) -> QGeoLocationPrivate:
    """
    Gives a new QGeoLocationPrivate made by Qt's copy constructor: a C++
    QGeoLocationPrivate of its own, which Python owns, holding what this one
    holds.
    """
    return QGeoLocationPrivate(self)

  def __deepcopy__(self, memo: dict) -> QGeoLocationPrivate:
    """As '__copy__': C++ copies a QGeoLocationPrivate whole."""
    return QGeoLocationPrivate(self)

  @overload(THIS)
  def __eq__(self, other: QGeoLocationPrivate) -> bool:
    """
    Calls Qt's 'bool QGeoLocationPrivate::operator==(const
    QGeoLocationPrivate &other) const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qgeolocationprivate.html#operator==

    Parameters
    ----------

    other : QGeoLocationPrivate
      Passed on as a value: Qt reads the C++ QGeoLocationPrivate, which stays
      Python's own.
    """
    #  bool QGeoLocationPrivate::operator==(const QGeoLocationPrivate &other)
    #      const
    return self.uglySide.call(
        'ritual_ZNK19QGeoLocationPrivateeqERKS_', self._valueOf(other),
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
    'QGeoLocationPrivate::QGeoLocationPrivate()', which is called at the
    first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qgeolocationprivate.html#QGeoLocationPrivate
    """
    #  QGeoLocationPrivate::QGeoLocationPrivate()
    self._noteCreation(QGeoLocationPrivate, lambda: Rituals.callFrom(
        'QtPositioning', 'ritual_ZN19QGeoLocationPrivateC1Ev',
    ))

  @overload(THIS)
  def __init__(self, other: QGeoLocationPrivate) -> None:
    """
    Notes what was given, for Qt's
    'QGeoLocationPrivate::QGeoLocationPrivate(const QGeoLocationPrivate
    &other)', which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qgeolocationprivate.html#QGeoLocationPrivate

    Parameters
    ----------

    other : QGeoLocationPrivate
      Passed on as a value: Qt reads the C++ QGeoLocationPrivate, which stays
      Python's own.
    """
    #  QGeoLocationPrivate::QGeoLocationPrivate(const QGeoLocationPrivate
    #      &other)
    self._noteCreation(QGeoLocationPrivate, lambda: Rituals.callFrom(
        'QtPositioning', 'ritual_ZN19QGeoLocationPrivateC1ERKS_',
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
