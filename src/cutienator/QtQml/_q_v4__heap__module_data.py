"""
QV4::Heap::ModuleData binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtQml/6.12.0/QtQml/private/qv4module_p.h, Qt 6.12.0. Changes made here are
#  lost.
#
#  Qt means QV4::Heap::ModuleData to be private: it declares the class in a
#  header it calls private. cutienator does not care. Qt hands objects of the
#  class out all the same, and a class we are handed is a class we have.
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


class ModuleData(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's QV4::Heap::ModuleData: a plain Python object standing
  in front of one C++ QV4::Heap::ModuleData.

  C++ hands a QV4::Heap::ModuleData around as a copy, so every C++
  QV4::Heap::ModuleData behind a cute one is Python's own: it is removed, by
  the ritual named in '__delete_ritual__', when the cute object goes.

  What exists
  -----------

  No function of Qt's QV4::Heap::ModuleData yet. It can be made from Python,
  in 2 ways; see '__init__'. The data members of Qt's QV4::Heap::ModuleData
  that Python can read are attributes, 2 in all: 'unit', 'evaluated'; see the
  section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QV4::Heap::ModuleData::~ModuleData()': the destructor: Python
    removes its C++ QV4::Heap::ModuleData by it, and has no other use for it.

  What to expect
  --------------

  - The C++ QV4::Heap::ModuleData is created at the first use, not by
    'QV4::Heap::ModuleData(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a QV4::Heap::ModuleData back gives a copy the ritual
    made for Python, in a new cute QV4::Heap::ModuleData.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QV4::Heap::ModuleData'

  #  Qt's '~QV4::Heap::ModuleData()'. Naming it makes this a value class:
  #  Python owns every C++ QV4::Heap::ModuleData behind a cute one, and
  #  removes it by this ritual.
  __delete_ritual__ = 'ritual_ZN3QV44Heap10ModuleDataD1Ev'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QV4::Heap::ModuleData, each read and written by
  #  rituals of its own. A member that is a value of a class is read in
  #  place: what reading it gives stands for the member itself, so a change
  #  made through it changes this object, as in C++. One that cannot be
  #  changed has no function writing it, and writing it is refused.
  unit = Field()
  evaluated = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @unit.GET
  def _getUnit(self) -> Optional[QV4.ExecutableCompilationUnit]:
    """
    Reads Qt's data member 'QV4::ExecutableCompilationUnit *
    QV4::Heap::ModuleData::unit'.
    """
    #  reads the data member ExecutableCompilationUnit *
    #      QV4::Heap::ModuleData::unit
    address = self._callAs(
        'QV4::Heap::ModuleData', 'ritual_get_3QV44Heap10ModuleData4unit',
    )
    return QV4.ExecutableCompilationUnit._cuteAt(address)

  @evaluated.GET
  def _getEvaluated(self) -> bool:
    """
    Reads Qt's data member 'bool QV4::Heap::ModuleData::evaluated'.
    """
    #  reads the data member bool QV4::Heap::ModuleData::evaluated
    return self._callAs(
        'QV4::Heap::ModuleData',
        'ritual_get_3QV44Heap10ModuleData9evaluated',
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @unit.SET
  def _setUnit(self, value: QV4.ExecutableCompilationUnit) -> None:
    """
    Writes Qt's data member 'QV4::ExecutableCompilationUnit *
    QV4::Heap::ModuleData::unit'. Anything but what the member holds is
    refused with 'TypeException'.
    """
    if not isinstance(value, (QV4.ExecutableCompilationUnit, NoneType)):
      raise TypeException(
          'unit', value, QV4.ExecutableCompilationUnit, NoneType)
    #  writes the data member ExecutableCompilationUnit *
    #      QV4::Heap::ModuleData::unit
    self._callAs(
        'QV4::Heap::ModuleData', 'ritual_set_3QV44Heap10ModuleData4unit',
        self._addressOf(value),
    )

  @evaluated.SET
  def _setEvaluated(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool QV4::Heap::ModuleData::evaluated'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('evaluated', value, bool)
    #  writes the data member bool QV4::Heap::ModuleData::evaluated
    self._callAs(
        'QV4::Heap::ModuleData',
        'ritual_set_3QV44Heap10ModuleData9evaluated',
        value,
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __copy__(self) -> ModuleData:
    """
    Gives a new QV4::Heap::ModuleData made by Qt's copy constructor: a C++
    QV4::Heap::ModuleData of its own, which Python owns, holding what this
    one holds.
    """
    return ModuleData(self)

  def __deepcopy__(self, memo: dict) -> ModuleData:
    """As '__copy__': C++ copies a QV4::Heap::ModuleData whole."""
    return ModuleData(self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload()
  def __init__(self) -> None:
    """
    Notes what was given, for Qt's 'QV4::Heap::ModuleData::ModuleData()',
    which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qv4-heap-moduledata.html#ModuleData
    """
    #  QV4::Heap::ModuleData::ModuleData()
    self._noteCreation(ModuleData, lambda: Rituals.callFrom(
        'QtQml', 'ritual_ZN3QV44Heap10ModuleDataC1Ev',
    ))

  @overload(THIS)
  def __init__(self, other: ModuleData) -> None:
    """
    Notes what was given, for Qt's 'QV4::Heap::ModuleData::ModuleData(const
    QV4::Heap::ModuleData &other)', which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qv4-heap-moduledata.html#ModuleData

    Parameters
    ----------

    other : ModuleData
      Passed on as a value: Qt reads the C++ QV4::Heap::ModuleData, which
      stays Python's own.
    """
    #  QV4::Heap::ModuleData::ModuleData(const QV4::Heap::ModuleData &other)
    self._noteCreation(ModuleData, lambda: Rituals.callFrom(
        'QtQml', 'ritual_ZN3QV44Heap10ModuleDataC1ERKS1_',
        self._valueOf(other, 'QV4::Heap::ModuleData'),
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
