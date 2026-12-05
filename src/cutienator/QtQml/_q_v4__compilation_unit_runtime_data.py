"""
QV4::CompilationUnitRuntimeData binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtQml/6.12.0/QtQml/private/qv4executablecompilationunit_p.h, Qt 6.12.0.
#  Changes made here are lost.
#
#  Qt means QV4::CompilationUnitRuntimeData to be private: it declares the
#  class in a header it calls private. cutienator does not care. Qt hands
#  objects of the class out all the same, and a class we are handed is a
#  class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.waitaminute import TypeException

from ..cute import CuteMixin, MetaCute, WAIT
from ..occult import Rituals
from ..QtCore import QList

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Optional

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class CompilationUnitRuntimeData(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's QV4::CompilationUnitRuntimeData: a plain Python
  object standing in front of one C++ QV4::CompilationUnitRuntimeData.

  C++ hands a QV4::CompilationUnitRuntimeData around as a copy, so every C++
  QV4::CompilationUnitRuntimeData behind a cute one is Python's own: it is
  removed, by the ritual named in '__delete_ritual__', when the cute object
  goes.

  What exists
  -----------

  No function of Qt's QV4::CompilationUnitRuntimeData yet. It can be made
  from Python, in 2 ways; see '__init__'. The data members of Qt's
  QV4::CompilationUnitRuntimeData that Python can read are attributes, 9 in
  all: 'runtimeStrings', 'constants', 'runtimeRegularExpressions',
  'runtimeClasses', 'imports', 'runtimeLookups', 'runtimeFunctions',
  'runtimeBlocks', 'templateObjects'; see the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QV4::CompilationUnitRuntimeData::~CompilationUnitRuntimeData()':
    the destructor: Python removes its C++ QV4::CompilationUnitRuntimeData by
    it, and has no other use for it.
  - Qt's 'writes the data member Heap::String **
    QV4::CompilationUnitRuntimeData::runtimeStrings': a data member of a type
    Python has no way to hand over yet.
  - Qt's 'writes the data member Heap::InternalClass **
    QV4::CompilationUnitRuntimeData::runtimeClasses': a data member of a type
    Python has no way to hand over yet.
  - Qt's 'writes the data member const StaticValue **
    QV4::CompilationUnitRuntimeData::imports': a data member of a type Python
    has no way to hand over yet.

  What to expect
  --------------

  - The C++ QV4::CompilationUnitRuntimeData is created at the first use, not
    by 'QV4::CompilationUnitRuntimeData(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a QV4::CompilationUnitRuntimeData back gives a copy the
    ritual made for Python, in a new cute QV4::CompilationUnitRuntimeData.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QV4::CompilationUnitRuntimeData'

  #  Qt's '~QV4::CompilationUnitRuntimeData()'. Naming it makes this a value
  #  class: Python owns every C++ QV4::CompilationUnitRuntimeData behind a
  #  cute one, and removes it by this ritual.
  __delete_ritual__ = 'ritual_ZN3QV426CompilationUnitRuntimeDataD1Ev'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QV4::CompilationUnitRuntimeData, each read and
  #  written by rituals of its own. A member that is a value of a class is
  #  read in place: what reading it gives stands for the member itself, so a
  #  change made through it changes this object, as in C++. One that cannot
  #  be changed has no function writing it, and writing it is refused.
  runtimeStrings = Field()
  constants = Field()
  runtimeRegularExpressions = Field()
  runtimeClasses = Field()
  imports = Field()
  runtimeLookups = Field()
  runtimeFunctions = Field()
  runtimeBlocks = Field()
  templateObjects = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @runtimeStrings.GET
  def _getRuntimeStrings(self) -> Optional[int]:
    """
    Reads Qt's data member 'QV4::Heap::String **
    QV4::CompilationUnitRuntimeData::runtimeStrings'.
    """
    #  reads the data member Heap::String **
    #      QV4::CompilationUnitRuntimeData::runtimeStrings
    return self.uglySide.call(
        'ritual_get_3QV426CompilationUnitRuntimeData14runtimeStrings',
    )

  @constants.GET
  def _getConstants(self) -> Optional[QV4.StaticValue]:
    """
    Reads Qt's data member 'const QV4::StaticValue *
    QV4::CompilationUnitRuntimeData::constants'.
    """
    #  reads the data member const StaticValue *
    #      QV4::CompilationUnitRuntimeData::constants
    address = self.uglySide.call(
        'ritual_get_3QV426CompilationUnitRuntimeData9constants',
    )
    return QV4.StaticValue._cuteAt(address)

  @runtimeRegularExpressions.GET
  def _getRuntimeRegularExpressions(self) -> Optional[QV4.StaticValue]:
    """
    Reads Qt's data member 'QV4::StaticValue *
    QV4::CompilationUnitRuntimeData::runtimeRegularExpressions'.
    """
    #  reads the data member QV4::StaticValue *
    #      QV4::CompilationUnitRuntimeData::runtimeRegularExpressions
    address = self.uglySide.call(
        'ritual_get_3QV426CompilationUnitRuntimeData25runtimeRegularExpress'
        'ions',
    )
    return QV4.StaticValue._cuteAt(address)

  @runtimeClasses.GET
  def _getRuntimeClasses(self) -> Optional[int]:
    """
    Reads Qt's data member 'QV4::Heap::InternalClass **
    QV4::CompilationUnitRuntimeData::runtimeClasses'.
    """
    #  reads the data member Heap::InternalClass **
    #      QV4::CompilationUnitRuntimeData::runtimeClasses
    return self.uglySide.call(
        'ritual_get_3QV426CompilationUnitRuntimeData14runtimeClasses',
    )

  @imports.GET
  def _getImports(self) -> Optional[int]:
    """
    Reads Qt's data member 'const QV4::StaticValue **
    QV4::CompilationUnitRuntimeData::imports'.
    """
    #  reads the data member const StaticValue **
    #      QV4::CompilationUnitRuntimeData::imports
    return self.uglySide.call(
        'ritual_get_3QV426CompilationUnitRuntimeData7imports',
    )

  @runtimeLookups.GET
  def _getRuntimeLookups(self) -> Optional[QV4.Lookup]:
    """
    Reads Qt's data member 'QV4::Lookup *
    QV4::CompilationUnitRuntimeData::runtimeLookups'.
    """
    #  reads the data member QV4::Lookup *
    #      QV4::CompilationUnitRuntimeData::runtimeLookups
    address = self.uglySide.call(
        'ritual_get_3QV426CompilationUnitRuntimeData14runtimeLookups',
    )
    return QV4.Lookup._cuteAt(address)

  @runtimeFunctions.GET
  def _getRuntimeFunctions(self) -> QList[QV4.Function]:
    """
    Reads Qt's data member 'QList<QV4::Function *>
    QV4::CompilationUnitRuntimeData::runtimeFunctions' in place: what it
    gives stands for the member itself, and a change made through it changes
    this QV4::CompilationUnitRuntimeData. It keeps this object alive while it
    is held.
    """
    #  reads the data member QList<QV4::Function *>
    #      QV4::CompilationUnitRuntimeData::runtimeFunctions
    address = self.uglySide.call(
        'ritual_get_3QV426CompilationUnitRuntimeData16runtimeFunctions',
    )
    return QList[QV4.Function]._cuteInside(address, self)

  @runtimeBlocks.GET
  def _getRuntimeBlocks(self) -> QList[QV4.Heap.InternalClass]:
    """
    Reads Qt's data member 'QList<QV4::Heap::InternalClass *>
    QV4::CompilationUnitRuntimeData::runtimeBlocks' in place: what it gives
    stands for the member itself, and a change made through it changes this
    QV4::CompilationUnitRuntimeData. It keeps this object alive while it is
    held.
    """
    #  reads the data member QList<QV4::Heap::InternalClass *>
    #      QV4::CompilationUnitRuntimeData::runtimeBlocks
    address = self.uglySide.call(
        'ritual_get_3QV426CompilationUnitRuntimeData13runtimeBlocks',
    )
    return QList[QV4.Heap.InternalClass]._cuteInside(address, self)

  @templateObjects.GET
  def _getTemplateObjects(self) -> QList[QV4.Heap.Object]:
    """
    Reads Qt's data member 'QList<QV4::Heap::Object *>
    QV4::CompilationUnitRuntimeData::templateObjects' in place: what it gives
    stands for the member itself, and a change made through it changes this
    QV4::CompilationUnitRuntimeData. It keeps this object alive while it is
    held.
    """
    #  reads the data member QList<QV4::Heap::Object *>
    #      QV4::CompilationUnitRuntimeData::templateObjects
    address = self.uglySide.call(
        'ritual_get_3QV426CompilationUnitRuntimeData15templateObjects',
    )
    return QList[QV4.Heap.Object]._cuteInside(address, self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @constants.SET
  def _setConstants(self, value: QV4.StaticValue) -> None:
    """
    Writes Qt's data member 'const QV4::StaticValue *
    QV4::CompilationUnitRuntimeData::constants'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    if not isinstance(value, (QV4.StaticValue, NoneType)):
      raise TypeException('constants', value, QV4.StaticValue, NoneType)
    #  writes the data member const StaticValue *
    #      QV4::CompilationUnitRuntimeData::constants
    self.uglySide.call(
        'ritual_set_3QV426CompilationUnitRuntimeData9constants',
        self._addressOf(value),
    )

  @runtimeRegularExpressions.SET
  def _setRuntimeRegularExpressions(self, value: QV4.StaticValue) -> None:
    """
    Writes Qt's data member 'QV4::StaticValue *
    QV4::CompilationUnitRuntimeData::runtimeRegularExpressions'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (QV4.StaticValue, NoneType)):
      raise TypeException(
          'runtimeRegularExpressions', value, QV4.StaticValue, NoneType)
    #  writes the data member QV4::StaticValue *
    #      QV4::CompilationUnitRuntimeData::runtimeRegularExpressions
    self.uglySide.call(
        'ritual_set_3QV426CompilationUnitRuntimeData25runtimeRegularExpress'
        'ions',
        self._addressOf(value),
    )

  @runtimeLookups.SET
  def _setRuntimeLookups(self, value: QV4.Lookup) -> None:
    """
    Writes Qt's data member 'QV4::Lookup *
    QV4::CompilationUnitRuntimeData::runtimeLookups'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (QV4.Lookup, NoneType)):
      raise TypeException('runtimeLookups', value, QV4.Lookup, NoneType)
    #  writes the data member QV4::Lookup *
    #      QV4::CompilationUnitRuntimeData::runtimeLookups
    self.uglySide.call(
        'ritual_set_3QV426CompilationUnitRuntimeData14runtimeLookups',
        self._addressOf(value),
    )

  @runtimeFunctions.SET
  def _setRuntimeFunctions(self, value: QList[QV4.Function]) -> None:
    """
    Writes Qt's data member 'QList<QV4::Function *>
    QV4::CompilationUnitRuntimeData::runtimeFunctions'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if isinstance(value, (list, tuple)):
      value = QList[QV4.Function](value)
    if not isinstance(value, QList[QV4.Function]):
      raise TypeException('runtimeFunctions', value, QList[QV4.Function])
    #  writes the data member QList<QV4::Function *>
    #      QV4::CompilationUnitRuntimeData::runtimeFunctions
    self.uglySide.call(
        'ritual_set_3QV426CompilationUnitRuntimeData16runtimeFunctions',
        self._valueOf(value),
    )

  @runtimeBlocks.SET
  def _setRuntimeBlocks(self, value: QList[QV4.Heap.InternalClass]) -> None:
    """
    Writes Qt's data member 'QList<QV4::Heap::InternalClass *>
    QV4::CompilationUnitRuntimeData::runtimeBlocks'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if isinstance(value, (list, tuple)):
      value = QList[QV4.Heap.InternalClass](value)
    if not isinstance(value, QList[QV4.Heap.InternalClass]):
      raise TypeException(
          'runtimeBlocks', value, QList[QV4.Heap.InternalClass])
    #  writes the data member QList<QV4::Heap::InternalClass *>
    #      QV4::CompilationUnitRuntimeData::runtimeBlocks
    self.uglySide.call(
        'ritual_set_3QV426CompilationUnitRuntimeData13runtimeBlocks',
        self._valueOf(value),
    )

  @templateObjects.SET
  def _setTemplateObjects(self, value: QList[QV4.Heap.Object]) -> None:
    """
    Writes Qt's data member 'QList<QV4::Heap::Object *>
    QV4::CompilationUnitRuntimeData::templateObjects'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if isinstance(value, (list, tuple)):
      value = QList[QV4.Heap.Object](value)
    if not isinstance(value, QList[QV4.Heap.Object]):
      raise TypeException('templateObjects', value, QList[QV4.Heap.Object])
    #  writes the data member QList<QV4::Heap::Object *>
    #      QV4::CompilationUnitRuntimeData::templateObjects
    self.uglySide.call(
        'ritual_set_3QV426CompilationUnitRuntimeData15templateObjects',
        self._valueOf(value),
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __copy__(self) -> CompilationUnitRuntimeData:
    """
    Gives a new QV4::CompilationUnitRuntimeData made by Qt's copy
    constructor: a C++ QV4::CompilationUnitRuntimeData of its own, which
    Python owns, holding what this one holds.
    """
    return CompilationUnitRuntimeData(self)

  def __deepcopy__(self, memo: dict) -> CompilationUnitRuntimeData:
    """As '__copy__': C++ copies a QV4::CompilationUnitRuntimeData whole."""
    return CompilationUnitRuntimeData(self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload()
  def __init__(self) -> None:
    """
    Notes what was given, for Qt's
    'QV4::CompilationUnitRuntimeData::CompilationUnitRuntimeData()', which is
    called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qv4-compilationunitruntimedata.html
    """
    #  QV4::CompilationUnitRuntimeData::CompilationUnitRuntimeData()
    self._noteCreation(CompilationUnitRuntimeData, lambda: Rituals.callFrom(
        'QtQml', 'ritual_ZN3QV426CompilationUnitRuntimeDataC1Ev',
    ))

  @overload(THIS)
  def __init__(self, other: CompilationUnitRuntimeData) -> None:
    """
    Notes what was given, for Qt's
    'QV4::CompilationUnitRuntimeData::CompilationUnitRuntimeData(const
    QV4::CompilationUnitRuntimeData &other)', which is called at the first
    use.

    Qt's own words:
    https://doc.qt.io/qt-6/qv4-compilationunitruntimedata.html

    Parameters
    ----------

    other : CompilationUnitRuntimeData
      Passed on as a value: Qt reads the C++ QV4::CompilationUnitRuntimeData,
      which stays Python's own.
    """
    #  QV4::CompilationUnitRuntimeData::CompilationUnitRuntimeData(const
    #      QV4::CompilationUnitRuntimeData &other)
    self._noteCreation(CompilationUnitRuntimeData, lambda: Rituals.callFrom(
        'QtQml', 'ritual_ZN3QV426CompilationUnitRuntimeDataC1ERKS0_',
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
