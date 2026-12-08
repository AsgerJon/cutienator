"""
QQmlPrivate::AOTLookupValidation::MethodSignature binding of the Qt C++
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


class MethodSignature(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's QQmlPrivate::AOTLookupValidation::MethodSignature: a
  plain Python object standing in front of one C++
  QQmlPrivate::AOTLookupValidation::MethodSignature.

  C++ hands a QQmlPrivate::AOTLookupValidation::MethodSignature around as a
  copy, so every C++ QQmlPrivate::AOTLookupValidation::MethodSignature behind
  a cute one is Python's own: it is removed, by the ritual named in
  '__delete_ritual__', when the cute object goes.

  What exists
  -----------

  No function of Qt's QQmlPrivate::AOTLookupValidation::MethodSignature yet.
  It can be made from Python, in 2 ways; see '__init__'. The data members of
  Qt's QQmlPrivate::AOTLookupValidation::MethodSignature that Python can read
  are attributes, 2 in all: 'relativeIndex', 'isSignal'; see the section
  'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's
    'QQmlPrivate::AOTLookupValidation::MethodSignature::~MethodSignature()':
    the destructor: Python removes its C++
    QQmlPrivate::AOTLookupValidation::MethodSignature by it, and has no other
    use for it.

  What to expect
  --------------

  - The C++ QQmlPrivate::AOTLookupValidation::MethodSignature is created at
    the first use, not by
    'QQmlPrivate::AOTLookupValidation::MethodSignature(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a QQmlPrivate::AOTLookupValidation::MethodSignature
    back gives a copy the ritual made for Python, in a new cute
    QQmlPrivate::AOTLookupValidation::MethodSignature.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QQmlPrivate::AOTLookupValidation::MethodSignature'

  #  Qt's '~QQmlPrivate::AOTLookupValidation::MethodSignature()'. Naming it
  #  makes this a value class: Python owns every C++
  #  QQmlPrivate::AOTLookupValidation::MethodSignature behind a cute one, and
  #  removes it by this ritual.
  __delete_ritual__ = (
      'ritual_ZN11QQmlPrivate19AOTLookupValidation15MethodSignatureD1Ev')

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's
  #  QQmlPrivate::AOTLookupValidation::MethodSignature, each read and written
  #  by rituals of its own. A member that is a value of a class is read in
  #  place: what reading it gives stands for the member itself, so a change
  #  made through it changes this object, as in C++. One that cannot be
  #  changed has no function writing it, and writing it is refused.
  relativeIndex = Field()
  isSignal = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @relativeIndex.GET
  def _getRelativeIndex(self) -> int:
    """
    Reads Qt's data member 'int
    QQmlPrivate::AOTLookupValidation::MethodSignature::relativeIndex'.
    """
    #  reads the data member int
    #      QQmlPrivate::AOTLookupValidation::MethodSignature::relativeIndex
    return self.uglySide.call(
        'ritual_get_11QQmlPrivate19AOTLookupValidation15MethodSignature13re'
        'lativeIndex',
    )

  @isSignal.GET
  def _getIsSignal(self) -> QQmlPrivate.AOTLookupValidation.IsSignal:
    """
    Reads Qt's data member 'QQmlPrivate::AOTLookupValidation::IsSignal
    QQmlPrivate::AOTLookupValidation::MethodSignature::isSignal'.
    """
    #  reads the data member IsSignal
    #      QQmlPrivate::AOTLookupValidation::MethodSignature::isSignal
    return QQmlPrivate.AOTLookupValidation.IsSignal(self.uglySide.call(
        'ritual_get_11QQmlPrivate19AOTLookupValidation15MethodSignature8isS'
        'ignal',
    ))

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @relativeIndex.SET
  def _setRelativeIndex(self, value: int) -> None:
    """
    Writes Qt's data member 'int
    QQmlPrivate::AOTLookupValidation::MethodSignature::relativeIndex'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('relativeIndex', value, int)
    #  writes the data member int
    #      QQmlPrivate::AOTLookupValidation::MethodSignature::relativeIndex
    self.uglySide.call(
        'ritual_set_11QQmlPrivate19AOTLookupValidation15MethodSignature13re'
        'lativeIndex',
        value,
    )

  @isSignal.SET
  def _setIsSignal(
      self,
      value: QQmlPrivate.AOTLookupValidation.IsSignal,
  ) -> None:
    """
    Writes Qt's data member 'QQmlPrivate::AOTLookupValidation::IsSignal
    QQmlPrivate::AOTLookupValidation::MethodSignature::isSignal'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, QQmlPrivate.AOTLookupValidation.IsSignal):
      raise TypeException(
          'isSignal', value, QQmlPrivate.AOTLookupValidation.IsSignal)
    #  writes the data member IsSignal
    #      QQmlPrivate::AOTLookupValidation::MethodSignature::isSignal
    self.uglySide.call(
        'ritual_set_11QQmlPrivate19AOTLookupValidation15MethodSignature8isS'
        'ignal',
        value.value,
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __copy__(self) -> MethodSignature:
    """
    Gives a new QQmlPrivate::AOTLookupValidation::MethodSignature made by
    Qt's copy constructor: a C++
    QQmlPrivate::AOTLookupValidation::MethodSignature of its own, which
    Python owns, holding what this one holds.
    """
    return MethodSignature(self)

  def __deepcopy__(self, memo: dict) -> MethodSignature:
    """As '__copy__': C++ copies a QQmlPrivate::AOTLookupValidation::MethodSignature whole."""
    return MethodSignature(self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload()
  def __init__(self) -> None:
    """
    Notes what was given, for Qt's
    'QQmlPrivate::AOTLookupValidation::MethodSignature::MethodSignature()',
    which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmlprivate-aotlookupvalidation-methodsignature.html
    """
    #  QQmlPrivate::AOTLookupValidation::MethodSignature::MethodSignature()
    self._noteCreation(MethodSignature, lambda: Rituals.callFrom(
        'QtQml',
        'ritual_ZN11QQmlPrivate19AOTLookupValidation15MethodSignatureC1Ev',
    ))

  @overload(THIS)
  def __init__(self, other: MethodSignature) -> None:
    """
    Notes what was given, for Qt's
    'QQmlPrivate::AOTLookupValidation::MethodSignature::MethodSignature(const
    QQmlPrivate::AOTLookupValidation::MethodSignature &other)', which is
    called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmlprivate-aotlookupvalidation-methodsignature.html

    Parameters
    ----------

    other : MethodSignature
      Passed on as a value: Qt reads the C++
      QQmlPrivate::AOTLookupValidation::MethodSignature, which stays Python's
      own.
    """
    #  QQmlPrivate::AOTLookupValidation::MethodSignature::
    #      MethodSignature(const
    #      QQmlPrivate::AOTLookupValidation::MethodSignature &other)
    self._noteCreation(MethodSignature, lambda: Rituals.callFrom(
        'QtQml',
        'ritual_ZN11QQmlPrivate19AOTLookupValidation15MethodSignatureC1ERKS'
        '1_',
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
