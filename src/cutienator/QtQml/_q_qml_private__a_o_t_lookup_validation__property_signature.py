"""
QQmlPrivate::AOTLookupValidation::PropertySignature binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtQml/qqmlprivate.h, Qt 6.12.0. Changes made here are lost.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.waitaminute import TypeException

from ..cute import CuteMixin, MetaCute, WAIT
from ..occult import Rituals


class PropertySignature(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's QQmlPrivate::AOTLookupValidation::PropertySignature:
  a plain Python object standing in front of one C++
  QQmlPrivate::AOTLookupValidation::PropertySignature.

  C++ hands a QQmlPrivate::AOTLookupValidation::PropertySignature around as a
  copy, so every C++ QQmlPrivate::AOTLookupValidation::PropertySignature
  behind a cute one is Python's own: it is removed, by the ritual named in
  '__delete_ritual__', when the cute object goes.

  What exists
  -----------

  No function of Qt's QQmlPrivate::AOTLookupValidation::PropertySignature
  yet. It can be made from Python, in 2 ways; see '__init__'. The data
  members of Qt's QQmlPrivate::AOTLookupValidation::PropertySignature that
  Python can read are attributes, 2 in all: 'type', 'relativeIndex'; see the
  section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's
    'QQmlPrivate::AOTLookupValidation::PropertySignature::~PropertySignature(
    )': the destructor: Python removes its C++
    QQmlPrivate::AOTLookupValidation::PropertySignature by it, and has no
    other use for it.

  What to expect
  --------------

  - The C++ QQmlPrivate::AOTLookupValidation::PropertySignature is created at
    the first use, not by
    'QQmlPrivate::AOTLookupValidation::PropertySignature(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a QQmlPrivate::AOTLookupValidation::PropertySignature
    back gives a copy the ritual made for Python, in a new cute
    QQmlPrivate::AOTLookupValidation::PropertySignature.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QQmlPrivate::AOTLookupValidation::PropertySignature'

  #  Qt's '~QQmlPrivate::AOTLookupValidation::PropertySignature()'. Naming it
  #  makes this a value class: Python owns every C++
  #  QQmlPrivate::AOTLookupValidation::PropertySignature behind a cute one,
  #  and removes it by this ritual.
  __delete_ritual__ = (
      'ritual_ZN11QQmlPrivate19AOTLookupValidation17PropertySignatureD1Ev')

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's
  #  QQmlPrivate::AOTLookupValidation::PropertySignature, each read and
  #  written by rituals of its own. A member that is a value of a class is
  #  read in place: what reading it gives stands for the member itself, so a
  #  change made through it changes this object, as in C++. One that cannot
  #  be changed has no function writing it, and writing it is refused.
  type = Field()
  relativeIndex = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @type.GET
  def _getType(self) -> QQmlPrivate.AOTLookupValidation.Type:
    """
    Reads Qt's data member 'QQmlPrivate::AOTLookupValidation::Type
    QQmlPrivate::AOTLookupValidation::PropertySignature::type' in place: what
    it gives stands for the member itself, and a change made through it
    changes this QQmlPrivate::AOTLookupValidation::PropertySignature. It
    keeps this object alive while it is held.
    """
    #  reads the data member Type
    #      QQmlPrivate::AOTLookupValidation::PropertySignature::type
    address = self.uglySide.call(
        'ritual_get_11QQmlPrivate19AOTLookupValidation17PropertySignature4t'
        'ype',
    )
    return QQmlPrivate.AOTLookupValidation.Type._cuteInside(address, self)

  @relativeIndex.GET
  def _getRelativeIndex(self) -> int:
    """
    Reads Qt's data member 'int
    QQmlPrivate::AOTLookupValidation::PropertySignature::relativeIndex'.
    """
    #  reads the data member int
    #      QQmlPrivate::AOTLookupValidation::PropertySignature::relativeIndex
    return self.uglySide.call(
        'ritual_get_11QQmlPrivate19AOTLookupValidation17PropertySignature13'
        'relativeIndex',
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @type.SET
  def _setType(self, value: QQmlPrivate.AOTLookupValidation.Type) -> None:
    """
    Writes Qt's data member 'QQmlPrivate::AOTLookupValidation::Type
    QQmlPrivate::AOTLookupValidation::PropertySignature::type'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, QQmlPrivate.AOTLookupValidation.Type):
      raise TypeException(
          'type', value, QQmlPrivate.AOTLookupValidation.Type)
    #  writes the data member Type
    #      QQmlPrivate::AOTLookupValidation::PropertySignature::type
    self.uglySide.call(
        'ritual_set_11QQmlPrivate19AOTLookupValidation17PropertySignature4t'
        'ype',
        self._valueOf(value),
    )

  @relativeIndex.SET
  def _setRelativeIndex(self, value: int) -> None:
    """
    Writes Qt's data member 'int
    QQmlPrivate::AOTLookupValidation::PropertySignature::relativeIndex'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('relativeIndex', value, int)
    #  writes the data member int
    #      QQmlPrivate::AOTLookupValidation::PropertySignature::relativeIndex
    self.uglySide.call(
        'ritual_set_11QQmlPrivate19AOTLookupValidation17PropertySignature13'
        'relativeIndex',
        value,
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __copy__(self) -> PropertySignature:
    """
    Gives a new QQmlPrivate::AOTLookupValidation::PropertySignature made by
    Qt's copy constructor: a C++
    QQmlPrivate::AOTLookupValidation::PropertySignature of its own, which
    Python owns, holding what this one holds.
    """
    return PropertySignature(self)

  def __deepcopy__(self, memo: dict) -> PropertySignature:
    """As '__copy__': C++ copies a QQmlPrivate::AOTLookupValidation::PropertySignature whole."""
    return PropertySignature(self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload()
  def __init__(self) -> None:
    """
    Notes what was given, for Qt's
    'QQmlPrivate::AOTLookupValidation::PropertySignature::PropertySignature(
    )', which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmlprivate-aotlookupvalidation-propertysignature.html
    """
    #  QQmlPrivate::AOTLookupValidation::PropertySignature::
    #      PropertySignature()
    self._noteCreation(PropertySignature, lambda: Rituals.callFrom(
        'QtQml',
        'ritual_ZN11QQmlPrivate19AOTLookupValidation17PropertySignatureC1Ev',
    ))

  @overload(THIS)
  def __init__(self, other: PropertySignature) -> None:
    """
    Notes what was given, for Qt's
    'QQmlPrivate::AOTLookupValidation::PropertySignature::PropertySignature(
    const QQmlPrivate::AOTLookupValidation::PropertySignature &other)', which
    is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmlprivate-aotlookupvalidation-propertysignature.html

    Parameters
    ----------

    other : PropertySignature
      Passed on as a value: Qt reads the C++
      QQmlPrivate::AOTLookupValidation::PropertySignature, which stays
      Python's own.
    """
    #  QQmlPrivate::AOTLookupValidation::PropertySignature::
    #      PropertySignature(const
    #      QQmlPrivate::AOTLookupValidation::PropertySignature &other)
    self._noteCreation(PropertySignature, lambda: Rituals.callFrom(
        'QtQml',
        'ritual_ZN11QQmlPrivate19AOTLookupValidation17PropertySignatureC1ER'
        'KS1_',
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
