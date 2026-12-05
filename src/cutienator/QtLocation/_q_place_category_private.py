"""
QPlaceCategoryPrivate binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtLocation/6.12.0/QtLocation/private/qplacecategory_p.h, Qt 6.12.0.
#  Changes made here are lost.
#
#  Qt means QPlaceCategoryPrivate to be private: it declares the class in a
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
from . import QLocation


class QPlaceCategoryPrivate(QSharedData):
  """
  The cute side of Qt's QPlaceCategoryPrivate: a plain Python object standing
  in front of one C++ QPlaceCategoryPrivate.

  It is built on the cute 'QSharedData', as Qt's QPlaceCategoryPrivate is
  built on Qt's QSharedData, and has everything that class has.

  C++ hands a QPlaceCategoryPrivate around as a copy, so every C++
  QPlaceCategoryPrivate behind a cute one is Python's own: it is removed, by
  the ritual named in '__delete_ritual__', when the cute object goes.

  What exists
  -----------

  Every function of Qt's QPlaceCategoryPrivate that has a ritual and that
  Python can call so far, 1 name in all: 'isEmpty'. It can be made from
  Python, in 2 ways; see '__init__'. The data members of Qt's
  QPlaceCategoryPrivate that Python can read are attributes, 4 in all:
  'categoryId', 'name', 'visibility', 'icon'; see the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QPlaceCategoryPrivate::~QPlaceCategoryPrivate()': the destructor:
    Python removes its C++ QPlaceCategoryPrivate by it, and has no other use
    for it.

  What has no ritual
  ------------------

  1 of the 5 functions Qt declares: 1 cannot be called and cannot be called
  through the meta-object and cannot be copied.

  What to expect
  --------------

  - The C++ QPlaceCategoryPrivate is created at the first use, not by
    'QPlaceCategoryPrivate(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a QPlaceCategoryPrivate back gives a copy the ritual
    made for Python, in a new cute QPlaceCategoryPrivate.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QPlaceCategoryPrivate'

  #  Qt's '~QPlaceCategoryPrivate()'. Naming it makes this a value class:
  #  Python owns every C++ QPlaceCategoryPrivate behind a cute one, and
  #  removes it by this ritual.
  __delete_ritual__ = 'ritual_ZN21QPlaceCategoryPrivateD1Ev'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QPlaceCategoryPrivate, each read and written by
  #  rituals of its own. A member that is a value of a class is read in
  #  place: what reading it gives stands for the member itself, so a change
  #  made through it changes this object, as in C++. One that cannot be
  #  changed has no function writing it, and writing it is refused.
  categoryId = Field()
  name = Field()
  visibility = Field()
  icon = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @categoryId.GET
  def _getCategoryId(self) -> str:
    """
    Reads Qt's data member 'QString QPlaceCategoryPrivate::categoryId'.
    """
    #  reads the data member QString QPlaceCategoryPrivate::categoryId
    return self.uglySide.call(
        'ritual_get_21QPlaceCategoryPrivate10categoryId',
    )

  @name.GET
  def _getName(self) -> str:
    """
    Reads Qt's data member 'QString QPlaceCategoryPrivate::name'.
    """
    #  reads the data member QString QPlaceCategoryPrivate::name
    return self.uglySide.call('ritual_get_21QPlaceCategoryPrivate4name')

  @visibility.GET
  def _getVisibility(self) -> QLocation.Visibility:
    """
    Reads Qt's data member 'QLocation::Visibility
    QPlaceCategoryPrivate::visibility'.
    """
    #  reads the data member QLocation::Visibility
    #      QPlaceCategoryPrivate::visibility
    return QLocation.Visibility(self.uglySide.call(
        'ritual_get_21QPlaceCategoryPrivate10visibility',
    ))

  @icon.GET
  def _getIcon(self) -> QPlaceIcon:
    """
    Reads Qt's data member 'QPlaceIcon QPlaceCategoryPrivate::icon' in place:
    what it gives stands for the member itself, and a change made through it
    changes this QPlaceCategoryPrivate. It keeps this object alive while it
    is held.
    """
    #  reads the data member QPlaceIcon QPlaceCategoryPrivate::icon
    address = self.uglySide.call('ritual_get_21QPlaceCategoryPrivate4icon')
    from . import QPlaceIcon
    return QPlaceIcon._cuteInside(address, self)

  def isEmpty(self) -> bool:
    """
    Calls Qt's 'bool QPlaceCategoryPrivate::isEmpty() const'.

    Qt's own words: https://doc.qt.io/qt-6/qplacecategoryprivate.html#isEmpty
    """
    #  bool QPlaceCategoryPrivate::isEmpty() const
    return self.uglySide.call('ritual_ZNK21QPlaceCategoryPrivate7isEmptyEv')

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @categoryId.SET
  def _setCategoryId(self, value: str) -> None:
    """
    Writes Qt's data member 'QString QPlaceCategoryPrivate::categoryId'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, str):
      raise TypeException('categoryId', value, str)
    #  writes the data member QString QPlaceCategoryPrivate::categoryId
    self.uglySide.call(
        'ritual_set_21QPlaceCategoryPrivate10categoryId', value,
    )

  @name.SET
  def _setName(self, value: str) -> None:
    """
    Writes Qt's data member 'QString QPlaceCategoryPrivate::name'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, str):
      raise TypeException('name', value, str)
    #  writes the data member QString QPlaceCategoryPrivate::name
    self.uglySide.call('ritual_set_21QPlaceCategoryPrivate4name', value)

  @visibility.SET
  def _setVisibility(self, value: QLocation.Visibility) -> None:
    """
    Writes Qt's data member 'QLocation::Visibility
    QPlaceCategoryPrivate::visibility'. Anything but what the member holds is
    refused with 'TypeException'.
    """
    if not isinstance(value, QLocation.Visibility):
      raise TypeException('visibility', value, QLocation.Visibility)
    #  writes the data member QLocation::Visibility
    #      QPlaceCategoryPrivate::visibility
    self.uglySide.call(
        'ritual_set_21QPlaceCategoryPrivate10visibility', value.value,
    )

  @icon.SET
  def _setIcon(self, value: QPlaceIcon) -> None:
    """
    Writes Qt's data member 'QPlaceIcon QPlaceCategoryPrivate::icon'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    from . import QPlaceIcon
    if not isinstance(value, QPlaceIcon):
      raise TypeException('icon', value, QPlaceIcon)
    #  writes the data member QPlaceIcon QPlaceCategoryPrivate::icon
    self.uglySide.call(
        'ritual_set_21QPlaceCategoryPrivate4icon', self._valueOf(value),
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __copy__(self) -> QPlaceCategoryPrivate:
    """
    Gives a new QPlaceCategoryPrivate made by Qt's copy constructor: a C++
    QPlaceCategoryPrivate of its own, which Python owns, holding what this
    one holds.
    """
    return QPlaceCategoryPrivate(self)

  def __deepcopy__(self, memo: dict) -> QPlaceCategoryPrivate:
    """As '__copy__': C++ copies a QPlaceCategoryPrivate whole."""
    return QPlaceCategoryPrivate(self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload()
  def __init__(self) -> None:
    """
    Notes what was given, for Qt's
    'QPlaceCategoryPrivate::QPlaceCategoryPrivate()', which is called at the
    first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qplacecategoryprivate.html#QPlaceCategoryPrivate
    """
    #  QPlaceCategoryPrivate::QPlaceCategoryPrivate()
    self._noteCreation(QPlaceCategoryPrivate, lambda: Rituals.callFrom(
        'QtLocation', 'ritual_ZN21QPlaceCategoryPrivateC1Ev',
    ))

  @overload(THIS)
  def __init__(self, other: QPlaceCategoryPrivate) -> None:
    """
    Notes what was given, for Qt's
    'QPlaceCategoryPrivate::QPlaceCategoryPrivate(const QPlaceCategoryPrivate
    &other)', which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qplacecategoryprivate.html#QPlaceCategoryPrivate

    Parameters
    ----------

    other : QPlaceCategoryPrivate
      Passed on as a value: Qt reads the C++ QPlaceCategoryPrivate, which
      stays Python's own.
    """
    #  QPlaceCategoryPrivate::QPlaceCategoryPrivate(const
    #      QPlaceCategoryPrivate &other)
    self._noteCreation(QPlaceCategoryPrivate, lambda: Rituals.callFrom(
        'QtLocation', 'ritual_ZN21QPlaceCategoryPrivateC1ERKS_',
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
