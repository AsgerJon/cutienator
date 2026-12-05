"""
QQmlPrivate::AOTLookupValidation::EnumKeySignature binding of the Qt C++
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

from ..cute import CuteMixin, MetaCute
from ..occult import Rituals
from . import QQmlPrivate


class EnumKeySignature(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's QQmlPrivate::AOTLookupValidation::EnumKeySignature: a
  plain Python object standing in front of one C++
  QQmlPrivate::AOTLookupValidation::EnumKeySignature.

  C++ hands a QQmlPrivate::AOTLookupValidation::EnumKeySignature around as a
  copy, so every C++ QQmlPrivate::AOTLookupValidation::EnumKeySignature
  behind a cute one is Python's own: it is removed, by the ritual named in
  '__delete_ritual__', when the cute object goes.

  What exists
  -----------

  No function of Qt's QQmlPrivate::AOTLookupValidation::EnumKeySignature yet.
  It can be made from Python, in 2 ways; see '__init__'. The data members of
  Qt's QQmlPrivate::AOTLookupValidation::EnumKeySignature that Python can
  read are attributes, 2 in all: 'value', 'isFlag'; see the section
  'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's
    'QQmlPrivate::AOTLookupValidation::EnumKeySignature::~EnumKeySignature(
    )': the destructor: Python removes its C++
    QQmlPrivate::AOTLookupValidation::EnumKeySignature by it, and has no
    other use for it.

  What to expect
  --------------

  - The C++ QQmlPrivate::AOTLookupValidation::EnumKeySignature is created at
    the first use, not by
    'QQmlPrivate::AOTLookupValidation::EnumKeySignature(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a QQmlPrivate::AOTLookupValidation::EnumKeySignature
    back gives a copy the ritual made for Python, in a new cute
    QQmlPrivate::AOTLookupValidation::EnumKeySignature.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QQmlPrivate::AOTLookupValidation::EnumKeySignature'

  #  Qt's '~QQmlPrivate::AOTLookupValidation::EnumKeySignature()'. Naming it
  #  makes this a value class: Python owns every C++
  #  QQmlPrivate::AOTLookupValidation::EnumKeySignature behind a cute one,
  #  and removes it by this ritual.
  __delete_ritual__ = (
      'ritual_ZN11QQmlPrivate19AOTLookupValidation16EnumKeySignatureD1Ev')

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's
  #  QQmlPrivate::AOTLookupValidation::EnumKeySignature, each read and
  #  written by rituals of its own. A member that is a value of a class is
  #  read in place: what reading it gives stands for the member itself, so a
  #  change made through it changes this object, as in C++. One that cannot
  #  be changed has no function writing it, and writing it is refused.
  value = Field()
  isFlag = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @value.GET
  def _getValue(self) -> int:
    """
    Reads Qt's data member 'quint64
    QQmlPrivate::AOTLookupValidation::EnumKeySignature::value'.
    """
    #  reads the data member quint64
    #      QQmlPrivate::AOTLookupValidation::EnumKeySignature::value
    return self.uglySide.call(
        'ritual_get_11QQmlPrivate19AOTLookupValidation16EnumKeySignature5va'
        'lue',
    )

  @isFlag.GET
  def _getIsFlag(self) -> QQmlPrivate.AOTLookupValidation.IsFlag:
    """
    Reads Qt's data member 'QQmlPrivate::AOTLookupValidation::IsFlag
    QQmlPrivate::AOTLookupValidation::EnumKeySignature::isFlag'.
    """
    #  reads the data member IsFlag
    #      QQmlPrivate::AOTLookupValidation::EnumKeySignature::isFlag
    return QQmlPrivate.AOTLookupValidation.IsFlag(self.uglySide.call(
        'ritual_get_11QQmlPrivate19AOTLookupValidation16EnumKeySignature6is'
        'Flag',
    ))

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @value.SET
  def _setValue(self, value: int) -> None:
    """
    Writes Qt's data member 'quint64
    QQmlPrivate::AOTLookupValidation::EnumKeySignature::value'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('value', value, int)
    #  writes the data member quint64
    #      QQmlPrivate::AOTLookupValidation::EnumKeySignature::value
    self.uglySide.call(
        'ritual_set_11QQmlPrivate19AOTLookupValidation16EnumKeySignature5va'
        'lue',
        value,
    )

  @isFlag.SET
  def _setIsFlag(
      self,
      value: QQmlPrivate.AOTLookupValidation.IsFlag,
  ) -> None:
    """
    Writes Qt's data member 'QQmlPrivate::AOTLookupValidation::IsFlag
    QQmlPrivate::AOTLookupValidation::EnumKeySignature::isFlag'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, QQmlPrivate.AOTLookupValidation.IsFlag):
      raise TypeException(
          'isFlag', value, QQmlPrivate.AOTLookupValidation.IsFlag)
    #  writes the data member IsFlag
    #      QQmlPrivate::AOTLookupValidation::EnumKeySignature::isFlag
    self.uglySide.call(
        'ritual_set_11QQmlPrivate19AOTLookupValidation16EnumKeySignature6is'
        'Flag',
        value.value,
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __copy__(self) -> EnumKeySignature:
    """
    Gives a new QQmlPrivate::AOTLookupValidation::EnumKeySignature made by
    Qt's copy constructor: a C++
    QQmlPrivate::AOTLookupValidation::EnumKeySignature of its own, which
    Python owns, holding what this one holds.
    """
    return EnumKeySignature(self)

  def __deepcopy__(self, memo: dict) -> EnumKeySignature:
    """As '__copy__': C++ copies a QQmlPrivate::AOTLookupValidation::EnumKeySignature whole."""
    return EnumKeySignature(self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload()
  def __init__(self) -> None:
    """
    Notes what was given, for Qt's
    'QQmlPrivate::AOTLookupValidation::EnumKeySignature::EnumKeySignature()',
    which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmlprivate-aotlookupvalidation-enumkeysignature.html
    """
    #  QQmlPrivate::AOTLookupValidation::EnumKeySignature::EnumKeySignature()
    self._noteCreation(EnumKeySignature, lambda: Rituals.callFrom(
        'QtQml',
        'ritual_ZN11QQmlPrivate19AOTLookupValidation16EnumKeySignatureC1Ev',
    ))

  @overload(THIS)
  def __init__(self, other: EnumKeySignature) -> None:
    """
    Notes what was given, for Qt's
    'QQmlPrivate::AOTLookupValidation::EnumKeySignature::EnumKeySignature(
    const QQmlPrivate::AOTLookupValidation::EnumKeySignature &other)', which
    is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmlprivate-aotlookupvalidation-enumkeysignature.html

    Parameters
    ----------

    other : EnumKeySignature
      Passed on as a value: Qt reads the C++
      QQmlPrivate::AOTLookupValidation::EnumKeySignature, which stays
      Python's own.
    """
    #  QQmlPrivate::AOTLookupValidation::EnumKeySignature::
    #      EnumKeySignature(const
    #      QQmlPrivate::AOTLookupValidation::EnumKeySignature &other)
    self._noteCreation(EnumKeySignature, lambda: Rituals.callFrom(
        'QtQml',
        'ritual_ZN11QQmlPrivate19AOTLookupValidation16EnumKeySignatureC1ERK'
        'S1_',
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
