"""
QQmlPrivate::CachedQmlUnit binding of the Qt C++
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

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Optional

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class CachedQmlUnit(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's QQmlPrivate::CachedQmlUnit: a plain Python object
  standing in front of one C++ QQmlPrivate::CachedQmlUnit.

  C++ hands a QQmlPrivate::CachedQmlUnit around as a copy, so every C++
  QQmlPrivate::CachedQmlUnit behind a cute one is Python's own: it is
  removed, by the ritual named in '__delete_ritual__', when the cute object
  goes.

  What exists
  -----------

  No function of Qt's QQmlPrivate::CachedQmlUnit yet. It can be made from
  Python, in 2 ways; see '__init__'. The data members of Qt's
  QQmlPrivate::CachedQmlUnit that Python can read are attributes, 3 in all:
  'qmlData', 'aotCompiledFunctions', 'validateLookupSignatures'; see the
  section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QQmlPrivate::CachedQmlUnit::~CachedQmlUnit()': the destructor:
    Python removes its C++ QQmlPrivate::CachedQmlUnit by it, and has no other
    use for it.
  - Qt's 'writes the data member QV4::CompiledData::LookupValidationFn
    QQmlPrivate::CachedQmlUnit::validateLookupSignatures': a data member of a
    type Python has no way to hand over yet.

  What to expect
  --------------

  - The C++ QQmlPrivate::CachedQmlUnit is created at the first use, not by
    'QQmlPrivate::CachedQmlUnit(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a QQmlPrivate::CachedQmlUnit back gives a copy the
    ritual made for Python, in a new cute QQmlPrivate::CachedQmlUnit.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QQmlPrivate::CachedQmlUnit'

  #  Qt's '~QQmlPrivate::CachedQmlUnit()'. Naming it makes this a value
  #  class: Python owns every C++ QQmlPrivate::CachedQmlUnit behind a cute
  #  one, and removes it by this ritual.
  __delete_ritual__ = 'ritual_ZN11QQmlPrivate13CachedQmlUnitD1Ev'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QQmlPrivate::CachedQmlUnit, each read and
  #  written by rituals of its own. A member that is a value of a class is
  #  read in place: what reading it gives stands for the member itself, so a
  #  change made through it changes this object, as in C++. One that cannot
  #  be changed has no function writing it, and writing it is refused.
  qmlData = Field()
  aotCompiledFunctions = Field()
  validateLookupSignatures = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @qmlData.GET
  def _getQmlData(self) -> Optional[QV4.CompiledData.Unit]:
    """
    Reads Qt's data member 'const QV4::CompiledData::Unit *
    QQmlPrivate::CachedQmlUnit::qmlData'.
    """
    #  reads the data member const QV4::CompiledData::Unit *
    #      QQmlPrivate::CachedQmlUnit::qmlData
    address = self.uglySide.call(
        'ritual_get_11QQmlPrivate13CachedQmlUnit7qmlData',
    )
    return QV4.CompiledData.Unit._cuteAt(address)

  @aotCompiledFunctions.GET
  def _getAotCompiledFunctions(
      self,
  ) -> Optional[QQmlPrivate.AOTCompiledFunction]:
    """
    Reads Qt's data member 'const QQmlPrivate::AOTCompiledFunction *
    QQmlPrivate::CachedQmlUnit::aotCompiledFunctions'.
    """
    #  reads the data member const AOTCompiledFunction *
    #      QQmlPrivate::CachedQmlUnit::aotCompiledFunctions
    address = self.uglySide.call(
        'ritual_get_11QQmlPrivate13CachedQmlUnit20aotCompiledFunctions',
    )
    return QQmlPrivate.AOTCompiledFunction._cuteAt(address)

  @validateLookupSignatures.GET
  def _getValidateLookupSignatures(self) -> Optional[int]:
    """
    Reads Qt's data member 'QV4::CompiledData::LookupValidationFn
    QQmlPrivate::CachedQmlUnit::validateLookupSignatures'.
    """
    #  reads the data member QV4::CompiledData::LookupValidationFn
    #      QQmlPrivate::CachedQmlUnit::validateLookupSignatures
    return self.uglySide.call(
        'ritual_get_11QQmlPrivate13CachedQmlUnit24validateLookupSignatures',
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @qmlData.SET
  def _setQmlData(self, value: QV4.CompiledData.Unit) -> None:
    """
    Writes Qt's data member 'const QV4::CompiledData::Unit *
    QQmlPrivate::CachedQmlUnit::qmlData'. Anything but what the member holds
    is refused with 'TypeException'.
    """
    if not isinstance(value, (QV4.CompiledData.Unit, NoneType)):
      raise TypeException('qmlData', value, QV4.CompiledData.Unit, NoneType)
    #  writes the data member const QV4::CompiledData::Unit *
    #      QQmlPrivate::CachedQmlUnit::qmlData
    self.uglySide.call(
        'ritual_set_11QQmlPrivate13CachedQmlUnit7qmlData',
        self._addressOf(value),
    )

  @aotCompiledFunctions.SET
  def _setAotCompiledFunctions(
      self,
      value: QQmlPrivate.AOTCompiledFunction,
  ) -> None:
    """
    Writes Qt's data member 'const QQmlPrivate::AOTCompiledFunction *
    QQmlPrivate::CachedQmlUnit::aotCompiledFunctions'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (QQmlPrivate.AOTCompiledFunction, NoneType)):
      raise TypeException(
          'aotCompiledFunctions', value, QQmlPrivate.AOTCompiledFunction, NoneType)
    #  writes the data member const AOTCompiledFunction *
    #      QQmlPrivate::CachedQmlUnit::aotCompiledFunctions
    self.uglySide.call(
        'ritual_set_11QQmlPrivate13CachedQmlUnit20aotCompiledFunctions',
        self._addressOf(value),
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __copy__(self) -> CachedQmlUnit:
    """
    Gives a new QQmlPrivate::CachedQmlUnit made by Qt's copy constructor: a
    C++ QQmlPrivate::CachedQmlUnit of its own, which Python owns, holding
    what this one holds.
    """
    return CachedQmlUnit(self)

  def __deepcopy__(self, memo: dict) -> CachedQmlUnit:
    """As '__copy__': C++ copies a QQmlPrivate::CachedQmlUnit whole."""
    return CachedQmlUnit(self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload()
  def __init__(self) -> None:
    """
    Notes what was given, for Qt's
    'QQmlPrivate::CachedQmlUnit::CachedQmlUnit()', which is called at the
    first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmlprivate-cachedqmlunit.html#CachedQmlUnit
    """
    #  QQmlPrivate::CachedQmlUnit::CachedQmlUnit()
    self._noteCreation(CachedQmlUnit, lambda: Rituals.callFrom(
        'QtQml', 'ritual_ZN11QQmlPrivate13CachedQmlUnitC1Ev',
    ))

  @overload(THIS)
  def __init__(self, other: CachedQmlUnit) -> None:
    """
    Notes what was given, for Qt's
    'QQmlPrivate::CachedQmlUnit::CachedQmlUnit(const
    QQmlPrivate::CachedQmlUnit &other)', which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmlprivate-cachedqmlunit.html#CachedQmlUnit

    Parameters
    ----------

    other : CachedQmlUnit
      Passed on as a value: Qt reads the C++ QQmlPrivate::CachedQmlUnit,
      which stays Python's own.
    """
    #  QQmlPrivate::CachedQmlUnit::CachedQmlUnit(const
    #      QQmlPrivate::CachedQmlUnit &other)
    self._noteCreation(CachedQmlUnit, lambda: Rituals.callFrom(
        'QtQml', 'ritual_ZN11QQmlPrivate13CachedQmlUnitC1ERKS0_',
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
