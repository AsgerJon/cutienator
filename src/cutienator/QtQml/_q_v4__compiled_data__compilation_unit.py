"""
QV4::CompiledData::CompilationUnit binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtQml/6.12.0/QtQml/private/qv4compileddata_p.h, Qt 6.12.0. Changes made
#  here are lost.
#
#  Qt means QV4::CompiledData::CompilationUnit to be private: it declares the
#  class in a header it calls private. cutienator does not care. Qt hands
#  objects of the class out all the same, and a class we are handed is a
#  class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.keenum import Kee
from worktoy.waitaminute import TypeException

from ..cute import CuteMixin, CuteNum, MetaCute, WAIT
from ..occult import Rituals
from ..QtCore import QStringList
from . import QQmlPrivate, QQmlPropertyCache, QV4

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Never, Optional

  from ..QtCore import QMetaType, QUrl
  from . import QQmlType
else:
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  QMetaType = WAIT['QMetaType']
  QQmlType = WAIT['QQmlType']
  QUrl = WAIT['QUrl']

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class CompilationUnit(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's QV4::CompiledData::CompilationUnit: a plain Python
  object standing in front of one C++ QV4::CompiledData::CompilationUnit.

  What exists
  -----------

  Every function of Qt's QV4::CompiledData::CompilationUnit that has a ritual
  and that Python can call so far, 35 names in all: 'unitData',
  'setUnitData', 'stringAt', 'fileName', 'finalUrlString',
  'bindingValueAsString', 'bindingValueAsScriptString',
  'bindingValueAsNumber', 'localCacheFilePath', 'importCount', 'importAt',
  'moduleRequests', 'url', 'finalUrl', 'resolvedType', 'rootPropertyCache',
  'objectCount', 'resolvedIndex', 'objectAt', 'implicitComponentForObject',
  'inlineComponentId', 'finalizeCompositeType', 'listPropertyAssignBehavior',
  'ignoresFunctionSignature', 'nativeMethodsAcceptThisObjects',
  'valueTypesAreCopied', 'valueTypesAreAddressable',
  'valueTypesAreAssertable', 'componentsAreBound', 'isESModule',
  'isSharedLibrary', 'objectFunctionsBegin', 'objectFunctionsEnd',
  'qmlTypeForComponent', 'metaType'. It can be made from Python, in 2 ways;
  see '__init__'. The data members of Qt's QV4::CompiledData::CompilationUnit
  that Python can read are attributes, 10 in all: 'data', 'qmlData',
  'dynamicStrings', 'aotCompiledFunctions', 'validateLookupSignatures',
  'constants', 'resolvedTypes', 'qmlType', 'm_fileName', 'm_finalUrlString';
  see the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QV4::CompiledData::CompilationUnit::~CompilationUnit()': the
    destructor: Python never removes a C++
    QV4::CompiledData::CompilationUnit.
  - Qt's 'bool QV4::CompiledData::CompilationUnit::loadFromDisk(const QUrl
    &url, const QDateTime &sourceTimeStamp, qxp::function_ref<QByteArray ()
    const> sourceChecksum, QString *errorString)': takes a type Python has no
    way to hand over yet.
  - Qt's 'bool QV4::CompiledData::CompilationUnit::saveToDisk(const QUrl
    &unitUrl, qxp::function_ref<QByteArray () const> sourceChecksum, QString
    *errorString) const': takes a type Python has no way to hand over yet.
  - Qt's 'bool QV4::CompiledData::CompilationUnit::verifyChecksum(const
    CompiledData::DependentTypesHasher &dependencyHasher) const': names
    'QV4::CompiledData::DependentTypesHasher', which has no cute class yet.
  - Qt's 'writes the data member LookupValidationFn
    QV4::CompiledData::CompilationUnit::validateLookupSignatures': a data
    member of a type Python has no way to hand over yet.

  What has no ritual
  ------------------

  4 of the 46 functions Qt declares: 4 forbidden.

  What to expect
  --------------

  - The C++ QV4::CompiledData::CompilationUnit is created at the first use,
    not by 'QV4::CompiledData::CompilationUnit(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++ QV4::CompiledData::CompilationUnit.
  - Each name of Qt's QV4::CompiledData::CompilationUnit that has no cute
    function yet, 'loadFromDisk', 'saveToDisk', 'verifyChecksum', holds a
    function that raises 'NotImplementedError', and its docstring says why.
  """

  #  The enums Qt writes inside QV4::CompiledData::CompilationUnit, each a
  #  class in here as in C++, and the names Qt has for the combinations of
  #  its flags enums.

  class ListPropertyAssignBehavior(CuteNum, scoped=True):
    """
    The enum 'QV4::CompiledData::CompilationUnit::ListPropertyAssignBehavior'
    of Qt, with the 3 names Qt gives in it. C++ keeps these names inside the
    enum, so the class that holds the enum does not have them.
    """

    Append = Kee[int](0)
    Replace = Kee[int](1)
    ReplaceIfNotDefault = Kee[int](2)

  #  The classes Qt writes inside QV4::CompiledData::CompilationUnit, each a
  #  class in here as in C++.

  class FunctionIterator(CuteMixin, metaclass=MetaCute):
    """
    The cute side of Qt's
    QV4::CompiledData::CompilationUnit::FunctionIterator: a plain Python
    object standing in front of one C++
    QV4::CompiledData::CompilationUnit::FunctionIterator.

    C++ hands a QV4::CompiledData::CompilationUnit::FunctionIterator around
    as a copy, so every C++
    QV4::CompiledData::CompilationUnit::FunctionIterator behind a cute one is
    Python's own: it is removed, by the ritual named in '__delete_ritual__',
    when the cute object goes.

    What exists
    -----------

    Every function of Qt's
    QV4::CompiledData::CompilationUnit::FunctionIterator that has a ritual
    and that Python can call so far, 2 names in all: '__eq__', '__ne__'. It
    can be made from Python, in 2 ways; see '__init__'. The data members of
    Qt's QV4::CompiledData::CompilationUnit::FunctionIterator that Python can
    read are attributes, 3 in all: 'unit', 'object', 'index'; see the section
    'NAMESPACE'.

    What has a ritual and is left out, and why
    ------------------------------------------

    - Qt's 'const CompiledFunction
      *QV4::CompiledData::CompilationUnit::FunctionIterator::operator->()
      const': an operator Python has no name for.
    - Qt's 'void
      QV4::CompiledData::CompilationUnit::FunctionIterator::operator++()': an
      operator Python has no name for.
    - Qt's 'QV4::CompiledData::CompilationUnit::FunctionIterator::
      ~FunctionIterator()': the destructor: Python removes its C++
      QV4::CompiledData::CompilationUnit::FunctionIterator by it, and has no
      other use for it.
    - Qt's 'writes the data member const CompiledObject *
      QV4::CompiledData::CompilationUnit::FunctionIterator::object': a data
      member of a type Python has no way to hand over yet.

    What to expect
    --------------

    - The C++ QV4::CompiledData::CompilationUnit::FunctionIterator is created
      at the first use, not by
      'QV4::CompiledData::CompilationUnit::FunctionIterator(...)'.
    - A wrong argument is refused in Python, with 'DispatchException', and
      never reaches C++.
    - None is taken wherever Qt takes an object by its address, or text as C
      has it, and is passed on as nothing. Whether Qt can do with nothing
      there is as in C++.
    - A function giving a
      QV4::CompiledData::CompilationUnit::FunctionIterator back gives a copy
      the ritual made for Python, in a new cute
      QV4::CompiledData::CompilationUnit::FunctionIterator.
    """

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    #  Class Variables
    #  The class of Qt this class stands for.
    __qt_class__ = 'QV4::CompiledData::CompilationUnit::FunctionIterator'

    #  Qt's '~QV4::CompiledData::CompilationUnit::FunctionIterator()'. Naming
    #  it makes this a value class: Python owns every C++
    #  QV4::CompiledData::CompilationUnit::FunctionIterator behind a cute
    #  one, and removes it by this ritual.
    __delete_ritual__ = (
        'ritual_ZN3QV412CompiledData15CompilationUnit16FunctionIteratorD1Ev')

    #  Fallback Variables

    #  Private Variables

    #  Public Variables
    #  The data members of Qt's
    #  QV4::CompiledData::CompilationUnit::FunctionIterator, each read and
    #  written by rituals of its own. A member that is a value of a class is
    #  read in place: what reading it gives stands for the member itself, so
    #  a change made through it changes this object, as in C++. One that
    #  cannot be changed has no function writing it, and writing it is
    #  refused.
    unit = Field()
    object = Field()
    index = Field()

    #  Virtual Variables

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @unit.GET
    def _getUnit(self) -> Optional[QV4.CompiledData.Unit]:
      """
      Reads Qt's data member 'const QV4::CompiledData::Unit *
      QV4::CompiledData::CompilationUnit::FunctionIterator::unit'.
      """
      #  reads the data member const CompiledData::Unit *
      #      QV4::CompiledData::CompilationUnit::FunctionIterator::unit
      address = self.uglySide.call(
          'ritual_get_3QV412CompiledData15CompilationUnit16FunctionIterator'
          '4unit',
      )
      return QV4.CompiledData.Unit._cuteAt(address)

    @object.GET
    def _getObject(self) -> Optional[int]:
      """
      Reads Qt's data member 'const
      QV4::CompiledData::CompilationUnit::CompiledObject *
      QV4::CompiledData::CompilationUnit::FunctionIterator::object'.
      """
      #  reads the data member const CompiledObject *
      #      QV4::CompiledData::CompilationUnit::FunctionIterator::object
      return self.uglySide.call(
          'ritual_get_3QV412CompiledData15CompilationUnit16FunctionIterator'
          '6object',
      )

    @index.GET
    def _getIndex(self) -> int:
      """
      Reads Qt's data member 'int
      QV4::CompiledData::CompilationUnit::FunctionIterator::index'.
      """
      #  reads the data member int
      #      QV4::CompiledData::CompilationUnit::FunctionIterator::index
      return self.uglySide.call(
          'ritual_get_3QV412CompiledData15CompilationUnit16FunctionIterator'
          '5index',
      )

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @unit.SET
    def _setUnit(self, value: QV4.CompiledData.Unit) -> None:
      """
      Writes Qt's data member 'const QV4::CompiledData::Unit *
      QV4::CompiledData::CompilationUnit::FunctionIterator::unit'. Anything
      but what the member holds is refused with 'TypeException'.
      """
      if not isinstance(value, (QV4.CompiledData.Unit, NoneType)):
        raise TypeException('unit', value, QV4.CompiledData.Unit, NoneType)
      #  writes the data member const CompiledData::Unit *
      #      QV4::CompiledData::CompilationUnit::FunctionIterator::unit
      self.uglySide.call(
          'ritual_set_3QV412CompiledData15CompilationUnit16FunctionIterator'
          '4unit',
          self._addressOf(value),
      )

    @index.SET
    def _setIndex(self, value: int) -> None:
      """
      Writes Qt's data member 'int
      QV4::CompiledData::CompilationUnit::FunctionIterator::index'. Anything
      but what the member holds is refused with 'TypeException'.
      """
      if not isinstance(value, int):
        raise TypeException('index', value, int)
      #  writes the data member int
      #      QV4::CompiledData::CompilationUnit::FunctionIterator::index
      self.uglySide.call(
          'ritual_set_3QV412CompiledData15CompilationUnit16FunctionIterator'
          '5index',
          value,
      )

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    def __copy__(self) -> FunctionIterator:
      """
      Gives a new QV4::CompiledData::CompilationUnit::FunctionIterator made
      by Qt's copy constructor: a C++
      QV4::CompiledData::CompilationUnit::FunctionIterator of its own, which
      Python owns, holding what this one holds.
      """
      return CompilationUnit.FunctionIterator(self)

    def __deepcopy__(self, memo: dict) -> FunctionIterator:
      """As '__copy__': C++ copies a QV4::CompiledData::CompilationUnit::FunctionIterator whole."""
      return CompilationUnit.FunctionIterator(self)

    @overload(THIS)
    def __eq__(self, rhs: CompilationUnit.FunctionIterator) -> bool:
      """
      Calls Qt's 'bool
      QV4::CompiledData::CompilationUnit::FunctionIterator::operator==(const
      FunctionIterator &rhs) const'.

      Qt's own words:
      https://doc.qt.io/qt-6/qv4-compileddata-compilationunit-functioniterator.html

      Parameters
      ----------

      rhs : CompilationUnit.FunctionIterator
        Passed on as a value: Qt reads the C++
        QV4::CompiledData::CompilationUnit::FunctionIterator, which stays
        Python's own.
      """
      #  bool QV4::CompiledData::CompilationUnit::FunctionIterator::
      #      operator==(const FunctionIterator &rhs) const
      return self.uglySide.call(
          'ritual_ZNK3QV412CompiledData15CompilationUnit16FunctionIteratore'
          'qERKS2_',
          self._valueOf(rhs),
      )

    @overload.fallback
    def __eq__(self, *args: object) -> object:
      """
      Tells Python that no function of this name takes what it was
      handed, with Python's own word for it. Python then asks the
      other side of the operator.
      """
      return NotImplemented

    @overload(THIS)
    def __ne__(self, rhs: CompilationUnit.FunctionIterator) -> bool:
      """
      Calls Qt's 'bool
      QV4::CompiledData::CompilationUnit::FunctionIterator::operator!=(const
      FunctionIterator &rhs) const'.

      Qt's own words:
      https://doc.qt.io/qt-6/qv4-compileddata-compilationunit-functioniterator.html

      Parameters
      ----------

      rhs : CompilationUnit.FunctionIterator
        Passed on as a value: Qt reads the C++
        QV4::CompiledData::CompilationUnit::FunctionIterator, which stays
        Python's own.
      """
      #  bool QV4::CompiledData::CompilationUnit::FunctionIterator::
      #      operator!=(const FunctionIterator &rhs) const
      return self.uglySide.call(
          'ritual_ZNK3QV412CompiledData15CompilationUnit16FunctionIteratorn'
          'eERKS2_',
          self._valueOf(rhs),
      )

    @overload.fallback
    def __ne__(self, *args: object) -> object:
      """
      Tells Python that no function of this name takes what it was
      handed, with Python's own word for it. Python then asks the
      other side of the operator.
      """
      return NotImplemented

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @overload(THIS)
    def __init__(self, other: CompilationUnit.FunctionIterator) -> None:
      """
      Notes what was given, for Qt's
      'QV4::CompiledData::CompilationUnit::FunctionIterator::
      FunctionIterator(const
      QV4::CompiledData::CompilationUnit::FunctionIterator &other)', which is
      called at the first use.

      Qt's own words:
      https://doc.qt.io/qt-6/qv4-compileddata-compilationunit-functioniterator.html

      Parameters
      ----------

      other : CompilationUnit.FunctionIterator
        Passed on as a value: Qt reads the C++
        QV4::CompiledData::CompilationUnit::FunctionIterator, which stays
        Python's own.
      """
      #  QV4::CompiledData::CompilationUnit::FunctionIterator::
      #      FunctionIterator(const
      #      QV4::CompiledData::CompilationUnit::FunctionIterator &other)
      self._noteCreation(
          CompilationUnit.FunctionIterator, lambda: Rituals.callFrom(
              'QtQml',
              'ritual_ZN3QV412CompiledData15CompilationUnit16FunctionIterat'
              'orC1ERKS2_',
              self._valueOf(other),
          ))

    @overload(WAIT['QV4.CompiledData.Unit'], int, int)
    @overload(WAIT['QV4.CompiledData.Unit'], NoneType, int)
    @overload(NoneType, int, int)
    @overload(NoneType, NoneType, int)
    def __init__(
        self,
        unit: Optional[QV4.CompiledData.Unit],
        object: Optional[int],
        index: int,
    ) -> None:
      """
      Notes what was given, for Qt's
      'QV4::CompiledData::CompilationUnit::FunctionIterator::
      FunctionIterator(const CompiledData::Unit *unit, const CompiledObject
      *object, int index)', which is called at the first use.

      Qt's own words:
      https://doc.qt.io/qt-6/qv4-compileddata-compilationunit-functioniterator.html

      Parameters
      ----------

      unit : Optional[QV4.CompiledData.Unit]
        Passed on as the address of its C++ object. None is passed on as no
        object.

      object : Optional[int]
        The address of a
        'QV4::CompiledData::CompilationUnit::CompiledObject', which no cute
        class stands for, as a number: an int, passed on as it is. None is
        passed on as no address.

      index : int
        Passed on as it is.
      """
      #  QV4::CompiledData::CompilationUnit::FunctionIterator::
      #      FunctionIterator(const CompiledData::Unit *unit, const
      #      CompiledObject *object, int index)
      self._noteCreation(
          CompilationUnit.FunctionIterator, lambda: Rituals.callFrom(
              'QtQml',
              'ritual_ZN3QV412CompiledData15CompilationUnit16FunctionIterat'
              'orC1EPKNS0_4UnitEPKNS0_6ObjectEi',
              self._addressOf(unit), object, index,
          ))

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  DOMAIN SPECIFIC  # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  OPTIONAL METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  REQUIRED METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  PARENT METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  PUBLIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  class IdToObjectMap(CuteMixin, metaclass=MetaCute):
    """
    The cute side of Qt's QV4::CompiledData::CompilationUnit::IdToObjectMap:
    a plain Python object standing in front of one C++
    QV4::CompiledData::CompilationUnit::IdToObjectMap.

    C++ hands a QV4::CompiledData::CompilationUnit::IdToObjectMap around as a
    copy, so every C++ QV4::CompiledData::CompilationUnit::IdToObjectMap
    behind a cute one is Python's own: it is removed, by the ritual named in
    '__delete_ritual__', when the cute object goes.

    What exists
    -----------

    Every function of Qt's QV4::CompiledData::CompilationUnit::IdToObjectMap
    that has a ritual and that Python can call so far, 3 names in all:
    'insert', 'clear', 'contains'. It can be made from Python, in 2 ways; see
    '__init__'.

    What has a ritual and is left out, and why
    ------------------------------------------

    - Qt's
      'QV4::CompiledData::CompilationUnit::IdToObjectMap::~IdToObjectMap()':
      the destructor: Python removes its C++
      QV4::CompiledData::CompilationUnit::IdToObjectMap by it, and has no
      other use for it.

    What to expect
    --------------

    - The C++ QV4::CompiledData::CompilationUnit::IdToObjectMap is created at
      the first use, not by
      'QV4::CompiledData::CompilationUnit::IdToObjectMap(...)'.
    - A wrong argument is refused in Python, with 'DispatchException', and
      never reaches C++.
    - None is taken wherever Qt takes an object by its address, or text as C
      has it, and is passed on as nothing. Whether Qt can do with nothing
      there is as in C++.
    - A function giving a QV4::CompiledData::CompilationUnit::IdToObjectMap
      back gives a copy the ritual made for Python, in a new cute
      QV4::CompiledData::CompilationUnit::IdToObjectMap.
    """

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    #  Class Variables
    #  The class of Qt this class stands for.
    __qt_class__ = 'QV4::CompiledData::CompilationUnit::IdToObjectMap'

    #  Qt's '~QV4::CompiledData::CompilationUnit::IdToObjectMap()'. Naming it
    #  makes this a value class: Python owns every C++
    #  QV4::CompiledData::CompilationUnit::IdToObjectMap behind a cute one,
    #  and removes it by this ritual.
    __delete_ritual__ = (
        'ritual_ZN3QV412CompiledData15CompilationUnit13IdToObjectMapD1Ev')

    #  Fallback Variables

    #  Private Variables

    #  Public Variables

    #  Virtual Variables

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    def __copy__(self) -> IdToObjectMap:
      """
      Gives a new QV4::CompiledData::CompilationUnit::IdToObjectMap made by
      Qt's copy constructor: a C++
      QV4::CompiledData::CompilationUnit::IdToObjectMap of its own, which
      Python owns, holding what this one holds.
      """
      return CompilationUnit.IdToObjectMap(self)

    def __deepcopy__(self, memo: dict) -> IdToObjectMap:
      """As '__copy__': C++ copies a QV4::CompiledData::CompilationUnit::IdToObjectMap whole."""
      return CompilationUnit.IdToObjectMap(self)

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @overload()
    def __init__(self) -> None:
      """
      Notes what was given, for Qt's
      'QV4::CompiledData::CompilationUnit::IdToObjectMap::IdToObjectMap()',
      which is called at the first use.

      Qt's own words:
      https://doc.qt.io/qt-6/qv4-compileddata-compilationunit-idtoobjectmap.html
      """
      #  QV4::CompiledData::CompilationUnit::IdToObjectMap::IdToObjectMap()
      self._noteCreation(
          CompilationUnit.IdToObjectMap, lambda: Rituals.callFrom(
              'QtQml',
              'ritual_ZN3QV412CompiledData15CompilationUnit13IdToObjectMapC'
              '1Ev',
          ))

    @overload(THIS)
    def __init__(self, other: CompilationUnit.IdToObjectMap) -> None:
      """
      Notes what was given, for Qt's
      'QV4::CompiledData::CompilationUnit::IdToObjectMap::IdToObjectMap(const
      QV4::CompiledData::CompilationUnit::IdToObjectMap &other)', which is
      called at the first use.

      Qt's own words:
      https://doc.qt.io/qt-6/qv4-compileddata-compilationunit-idtoobjectmap.html

      Parameters
      ----------

      other : CompilationUnit.IdToObjectMap
        Passed on as a value: Qt reads the C++
        QV4::CompiledData::CompilationUnit::IdToObjectMap, which stays
        Python's own.
      """
      #  QV4::CompiledData::CompilationUnit::IdToObjectMap::
      #      IdToObjectMap(const
      #      QV4::CompiledData::CompilationUnit::IdToObjectMap &other)
      self._noteCreation(
          CompilationUnit.IdToObjectMap, lambda: Rituals.callFrom(
              'QtQml',
              'ritual_ZN3QV412CompiledData15CompilationUnit13IdToObjectMapC'
              '1ERKS2_',
              self._valueOf(other),
          ))

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  DOMAIN SPECIFIC  # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  OPTIONAL METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  REQUIRED METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  PARENT METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  PUBLIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @overload(int, int)
    def insert(self, key: int, value: int) -> None:
      """
      Calls Qt's 'void
      QV4::CompiledData::CompilationUnit::IdToObjectMap::insert(int a0, int
      a1)'.

      Qt's own words:
      https://doc.qt.io/qt-6/qv4-compileddata-compilationunit-idtoobjectmap.html

      Parameters
      ----------

      key : int
        Passed on as it is.

      value : int
        Passed on as it is.
      """
      #  void QV4::CompiledData::CompilationUnit::IdToObjectMap::insert(int
      #      a0, int a1)
      self.uglySide.call(
          'ritual_ZN3QV412CompiledData15CompilationUnit13IdToObjectMap6inse'
          'rtEii',
          key, value,
      )

    def clear(self) -> None:
      """
      Calls Qt's 'void
      QV4::CompiledData::CompilationUnit::IdToObjectMap::clear()'.

      Qt's own words:
      https://doc.qt.io/qt-6/qv4-compileddata-compilationunit-idtoobjectmap.html
      """
      #  void QV4::CompiledData::CompilationUnit::IdToObjectMap::clear()
      self.uglySide.call(
          'ritual_ZN3QV412CompiledData15CompilationUnit13IdToObjectMap5clea'
          'rEv',
      )

    @overload(int)
    def contains(self, a0: int) -> bool:
      """
      Calls Qt's 'bool
      QV4::CompiledData::CompilationUnit::IdToObjectMap::contains(int a0)'.

      Qt's own words:
      https://doc.qt.io/qt-6/qv4-compileddata-compilationunit-idtoobjectmap.html

      Parameters
      ----------

      a0 : int
        Passed on as it is.
      """
      #  bool QV4::CompiledData::CompilationUnit::IdToObjectMap::contains(int
      #      a0)
      return self.uglySide.call(
          'ritual_ZN3QV412CompiledData15CompilationUnit13IdToObjectMap8cont'
          'ainsEi',
          a0,
      )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @staticmethod
  @overload(QUrl)
  def localCacheFilePath(url: QUrl) -> str:
    """
    Calls Qt's 'QString
    QV4::CompiledData::CompilationUnit::localCacheFilePath(const QUrl &url)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qv4-compileddata-compilationunit.html

    Parameters
    ----------

    url : QUrl
      Passed on as a value: Qt reads the C++ QUrl, which stays Python's own.

    Returns
    -------

    str
      The text Qt gave back.
    """
    #  QString QV4::CompiledData::CompilationUnit::localCacheFilePath(const
    #      QUrl &url)
    return Rituals.callFrom(
        'QtQml',
        'ritual_ZN3QV412CompiledData15CompilationUnit18localCacheFilePathER'
        'K4QUrl',
        CuteMixin._valueOf(url),
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QV4::CompiledData::CompilationUnit'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QV4::CompiledData::CompilationUnit, each read
  #  and written by rituals of its own. A member that is a value of a class
  #  is read in place: what reading it gives stands for the member itself, so
  #  a change made through it changes this object, as in C++. One that cannot
  #  be changed has no function writing it, and writing it is refused.
  data = Field()
  qmlData = Field()
  dynamicStrings = Field()
  aotCompiledFunctions = Field()
  validateLookupSignatures = Field()
  constants = Field()
  resolvedTypes = Field()
  qmlType = Field()
  m_fileName = Field()
  m_finalUrlString = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @data.GET
  def _getData(self) -> Optional[QV4.CompiledData.Unit]:
    """
    Reads Qt's data member 'const QV4::CompiledData::Unit *
    QV4::CompiledData::CompilationUnit::data'.
    """
    #  reads the data member const Unit *
    #      QV4::CompiledData::CompilationUnit::data
    address = self.uglySide.call(
        'ritual_get_3QV412CompiledData15CompilationUnit4data',
    )
    return QV4.CompiledData.Unit._cuteAt(address)

  @qmlData.GET
  def _getQmlData(self) -> Optional[QV4.CompiledData.QmlUnit]:
    """
    Reads Qt's data member 'const QV4::CompiledData::QmlUnit *
    QV4::CompiledData::CompilationUnit::qmlData'.
    """
    #  reads the data member const QmlUnit *
    #      QV4::CompiledData::CompilationUnit::qmlData
    address = self.uglySide.call(
        'ritual_get_3QV412CompiledData15CompilationUnit7qmlData',
    )
    return QV4.CompiledData.QmlUnit._cuteAt(address)

  @dynamicStrings.GET
  def _getDynamicStrings(self) -> QStringList:
    """
    Reads Qt's data member 'QStringList
    QV4::CompiledData::CompilationUnit::dynamicStrings' in place: what it
    gives stands for the member itself, and a change made through it changes
    this QV4::CompiledData::CompilationUnit. It keeps this object alive while
    it is held.
    """
    #  reads the data member QStringList
    #      QV4::CompiledData::CompilationUnit::dynamicStrings
    address = self.uglySide.call(
        'ritual_get_3QV412CompiledData15CompilationUnit14dynamicStrings',
    )
    return QStringList._cuteInside(address, self)

  @aotCompiledFunctions.GET
  def _getAotCompiledFunctions(
      self,
  ) -> Optional[QQmlPrivate.AOTCompiledFunction]:
    """
    Reads Qt's data member 'const QQmlPrivate::AOTCompiledFunction *
    QV4::CompiledData::CompilationUnit::aotCompiledFunctions'.
    """
    #  reads the data member const QQmlPrivate::AOTCompiledFunction *
    #      QV4::CompiledData::CompilationUnit::aotCompiledFunctions
    address = self.uglySide.call(
        'ritual_get_3QV412CompiledData15CompilationUnit20aotCompiledFunctio'
        'ns',
    )
    return QQmlPrivate.AOTCompiledFunction._cuteAt(address)

  @validateLookupSignatures.GET
  def _getValidateLookupSignatures(self) -> Optional[int]:
    """
    Reads Qt's data member 'QV4::CompiledData::LookupValidationFn
    QV4::CompiledData::CompilationUnit::validateLookupSignatures'.
    """
    #  reads the data member LookupValidationFn
    #      QV4::CompiledData::CompilationUnit::validateLookupSignatures
    return self.uglySide.call(
        'ritual_get_3QV412CompiledData15CompilationUnit24validateLookupSign'
        'atures',
    )

  @constants.GET
  def _getConstants(self) -> Optional[QV4.StaticValue]:
    """
    Reads Qt's data member 'const QV4::StaticValue *
    QV4::CompiledData::CompilationUnit::constants'.
    """
    #  reads the data member const StaticValue *
    #      QV4::CompiledData::CompilationUnit::constants
    address = self.uglySide.call(
        'ritual_get_3QV412CompiledData15CompilationUnit9constants',
    )
    return QV4.StaticValue._cuteAt(address)

  @resolvedTypes.GET
  def _getResolvedTypes(self) -> QV4.CompiledData.ResolvedTypeReferenceMap:
    """
    Reads Qt's data member 'QV4::CompiledData::ResolvedTypeReferenceMap
    QV4::CompiledData::CompilationUnit::resolvedTypes' in place: what it
    gives stands for the member itself, and a change made through it changes
    this QV4::CompiledData::CompilationUnit. It keeps this object alive while
    it is held.
    """
    #  reads the data member ResolvedTypeReferenceMap
    #      QV4::CompiledData::CompilationUnit::resolvedTypes
    address = self.uglySide.call(
        'ritual_get_3QV412CompiledData15CompilationUnit13resolvedTypes',
    )
    return QV4.CompiledData.ResolvedTypeReferenceMap._cuteInside(address, self)

  @qmlType.GET
  def _getQmlType(self) -> QQmlType:
    """
    Reads Qt's data member 'QQmlType
    QV4::CompiledData::CompilationUnit::qmlType' in place: what it gives
    stands for the member itself, and a change made through it changes this
    QV4::CompiledData::CompilationUnit. It keeps this object alive while it
    is held.
    """
    #  reads the data member QQmlType
    #      QV4::CompiledData::CompilationUnit::qmlType
    address = self.uglySide.call(
        'ritual_get_3QV412CompiledData15CompilationUnit7qmlType',
    )
    from . import QQmlType
    return QQmlType._cuteInside(address, self)

  @m_fileName.GET
  def _getM_fileName(self) -> str:
    """
    Reads Qt's data member 'QString
    QV4::CompiledData::CompilationUnit::m_fileName'.
    """
    #  reads the data member QString
    #      QV4::CompiledData::CompilationUnit::m_fileName
    return self.uglySide.call(
        'ritual_get_3QV412CompiledData15CompilationUnit10m_fileName',
    )

  @m_finalUrlString.GET
  def _getM_finalUrlString(self) -> str:
    """
    Reads Qt's data member 'QString
    QV4::CompiledData::CompilationUnit::m_finalUrlString'.
    """
    #  reads the data member QString
    #      QV4::CompiledData::CompilationUnit::m_finalUrlString
    return self.uglySide.call(
        'ritual_get_3QV412CompiledData15CompilationUnit16m_finalUrlString',
    )

  def unitData(self) -> Optional[QV4.CompiledData.Unit]:
    """
    Calls Qt's 'const Unit *QV4::CompiledData::CompilationUnit::unitData()
    const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qv4-compileddata-compilationunit.html#unitData

    Returns
    -------

    Optional[QV4.CompiledData.Unit]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  const Unit *QV4::CompiledData::CompilationUnit::unitData() const
    address = self.uglySide.call(
        'ritual_ZNK3QV412CompiledData15CompilationUnit8unitDataEv',
    )
    return QV4.CompiledData.Unit._cuteAt(address)

  @overload(int)
  def stringAt(self, index: int) -> str:
    """
    Calls Qt's 'QString QV4::CompiledData::CompilationUnit::stringAt(uint
    index) const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qv4-compileddata-compilationunit.html#stringAt

    Parameters
    ----------

    index : int
      Passed on as it is.

    Returns
    -------

    str
      The text Qt gave back.
    """
    #  QString QV4::CompiledData::CompilationUnit::stringAt(uint index) const
    return self.uglySide.call(
        'ritual_ZNK3QV412CompiledData15CompilationUnit8stringAtEj', index,
    )

  def fileName(self) -> str:
    """
    Calls Qt's 'QString QV4::CompiledData::CompilationUnit::fileName()
    const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qv4-compileddata-compilationunit.html#fileName

    Returns
    -------

    str
      The text Qt gave back.
    """
    #  QString QV4::CompiledData::CompilationUnit::fileName() const
    return self.uglySide.call(
        'ritual_ZNK3QV412CompiledData15CompilationUnit8fileNameEv',
    )

  def finalUrlString(self) -> str:
    """
    Calls Qt's 'QString QV4::CompiledData::CompilationUnit::finalUrlString()
    const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qv4-compileddata-compilationunit.html

    Returns
    -------

    str
      The text Qt gave back.
    """
    #  QString QV4::CompiledData::CompilationUnit::finalUrlString() const
    return self.uglySide.call(
        'ritual_ZNK3QV412CompiledData15CompilationUnit14finalUrlStringEv',
    )

  @overload(WAIT['QV4.CompiledData.Binding'])
  @overload(NoneType)
  def bindingValueAsString(
      self,
      binding: Optional[QV4.CompiledData.Binding],
  ) -> str:
    """
    Calls Qt's 'QString
    QV4::CompiledData::CompilationUnit::bindingValueAsString(const
    CompiledData::Binding *binding) const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qv4-compileddata-compilationunit.html

    Parameters
    ----------

    binding : Optional[QV4.CompiledData.Binding]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    Returns
    -------

    str
      The text Qt gave back.
    """
    #  QString QV4::CompiledData::CompilationUnit::bindingValueAsString(const
    #      CompiledData::Binding *binding) const
    return self.uglySide.call(
        'ritual_ZNK3QV412CompiledData15CompilationUnit20bindingValueAsStrin'
        'gEPKNS0_7BindingE',
        self._addressOf(binding),
    )

  @overload(WAIT['QV4.CompiledData.Binding'])
  @overload(NoneType)
  def bindingValueAsScriptString(
      self,
      binding: Optional[QV4.CompiledData.Binding],
  ) -> str:
    """
    Calls Qt's 'QString
    QV4::CompiledData::CompilationUnit::bindingValueAsScriptString(const
    CompiledData::Binding *binding) const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qv4-compileddata-compilationunit.html

    Parameters
    ----------

    binding : Optional[QV4.CompiledData.Binding]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    Returns
    -------

    str
      The text Qt gave back.
    """
    #  QString
    #      QV4::CompiledData::CompilationUnit::bindingValueAsScriptString(
    #      const CompiledData::Binding *binding) const
    return self.uglySide.call(
        'ritual_ZNK3QV412CompiledData15CompilationUnit26bindingValueAsScrip'
        'tStringEPKNS0_7BindingE',
        self._addressOf(binding),
    )

  @overload(WAIT['QV4.CompiledData.Binding'])
  @overload(NoneType)
  def bindingValueAsNumber(
      self,
      binding: Optional[QV4.CompiledData.Binding],
  ) -> float:
    """
    Calls Qt's 'double
    QV4::CompiledData::CompilationUnit::bindingValueAsNumber(const
    CompiledData::Binding *binding) const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qv4-compileddata-compilationunit.html

    Parameters
    ----------

    binding : Optional[QV4.CompiledData.Binding]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  double QV4::CompiledData::CompilationUnit::bindingValueAsNumber(const
    #      CompiledData::Binding *binding) const
    return self.uglySide.call(
        'ritual_ZNK3QV412CompiledData15CompilationUnit20bindingValueAsNumbe'
        'rEPKNS0_7BindingE',
        self._addressOf(binding),
    )

  def importCount(self) -> int:
    """
    Calls Qt's 'int QV4::CompiledData::CompilationUnit::importCount() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qv4-compileddata-compilationunit.html#importCount
    """
    #  int QV4::CompiledData::CompilationUnit::importCount() const
    return self.uglySide.call(
        'ritual_ZNK3QV412CompiledData15CompilationUnit11importCountEv',
    )

  @overload(int)
  def importAt(self, index: int) -> Optional[QV4.CompiledData.Import]:
    """
    Calls Qt's 'const CompiledData::Import
    *QV4::CompiledData::CompilationUnit::importAt(int index) const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qv4-compileddata-compilationunit.html#importAt

    Parameters
    ----------

    index : int
      Passed on as it is.

    Returns
    -------

    Optional[QV4.CompiledData.Import]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  const CompiledData::Import
    #      *QV4::CompiledData::CompilationUnit::importAt(int index) const
    address = self.uglySide.call(
        'ritual_ZNK3QV412CompiledData15CompilationUnit8importAtEi', index,
    )
    return QV4.CompiledData.Import._cuteAt(address)

  def moduleRequests(self) -> QStringList:
    """
    Calls Qt's 'QStringList
    QV4::CompiledData::CompilationUnit::moduleRequests() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qv4-compileddata-compilationunit.html

    Returns
    -------

    QStringList
      A new cute list around the copy Qt gave back. Python owns it.
    """
    #  QStringList QV4::CompiledData::CompilationUnit::moduleRequests() const
    address = self.uglySide.call(
        'ritual_ZNK3QV412CompiledData15CompilationUnit14moduleRequestsEv',
    )
    return QStringList._cuteOwning(address)

  def url(self) -> QUrl:
    """
    Calls Qt's 'QUrl QV4::CompiledData::CompilationUnit::url() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qv4-compileddata-compilationunit.html#url

    Returns
    -------

    QUrl
      A new cute QUrl around the copy Qt gave back. Python owns it.
    """
    #  QUrl QV4::CompiledData::CompilationUnit::url() const
    address = self.uglySide.call(
        'ritual_ZNK3QV412CompiledData15CompilationUnit3urlEv',
    )
    from ..QtCore import QUrl
    return QUrl._cuteOwning(address)

  def finalUrl(self) -> QUrl:
    """
    Calls Qt's 'QUrl QV4::CompiledData::CompilationUnit::finalUrl() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qv4-compileddata-compilationunit.html#finalUrl

    Returns
    -------

    QUrl
      A new cute QUrl around the copy Qt gave back. Python owns it.
    """
    #  QUrl QV4::CompiledData::CompilationUnit::finalUrl() const
    address = self.uglySide.call(
        'ritual_ZNK3QV412CompiledData15CompilationUnit8finalUrlEv',
    )
    from ..QtCore import QUrl
    return QUrl._cuteOwning(address)

  @overload(int)
  def resolvedType(self, id: int) -> Optional[QV4.ResolvedTypeReference]:
    """
    Calls Qt's 'ResolvedTypeReference
    *QV4::CompiledData::CompilationUnit::resolvedType(int id) const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qv4-compileddata-compilationunit.html#resolvedType

    Parameters
    ----------

    id : int
      Passed on as it is.

    Returns
    -------

    Optional[QV4.ResolvedTypeReference]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  ResolvedTypeReference
    #      *QV4::CompiledData::CompilationUnit::resolvedType(int id) const
    address = self.uglySide.call(
        'ritual_ZNK3QV412CompiledData15CompilationUnit12resolvedTypeEi', id,
    )
    return QV4.ResolvedTypeReference._cuteAt(address)

  @overload(QMetaType)
  def resolvedType(
      self,
      type: QMetaType,
  ) -> Optional[QV4.ResolvedTypeReference]:
    """
    Calls Qt's 'ResolvedTypeReference
    *QV4::CompiledData::CompilationUnit::resolvedType(QMetaType type) const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qv4-compileddata-compilationunit.html#resolvedType

    Parameters
    ----------

    type : QMetaType
      Passed on as a value: Qt reads the C++ QMetaType, which stays Python's
      own.

    Returns
    -------

    Optional[QV4.ResolvedTypeReference]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  ResolvedTypeReference
    #      *QV4::CompiledData::CompilationUnit::resolvedType(QMetaType type)
    #      const
    address = self.uglySide.call(
        'ritual_ZNK3QV412CompiledData15CompilationUnit12resolvedTypeE9QMeta'
        'Type',
        self._valueOf(type),
    )
    return QV4.ResolvedTypeReference._cuteAt(address)

  def rootPropertyCache(self) -> QQmlPropertyCache.ConstPtr:
    """
    Calls Qt's 'QQmlPropertyCache::ConstPtr
    QV4::CompiledData::CompilationUnit::rootPropertyCache() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qv4-compileddata-compilationunit.html

    Returns
    -------

    QQmlPropertyCache.ConstPtr
      A new cute QQmlPropertyCache::ConstPtr around the copy Qt gave back.
      Python owns it.
    """
    #  QQmlPropertyCache::ConstPtr
    #      QV4::CompiledData::CompilationUnit::rootPropertyCache() const
    address = self.uglySide.call(
        'ritual_ZNK3QV412CompiledData15CompilationUnit17rootPropertyCacheEv',
    )
    return QQmlPropertyCache.ConstPtr._cuteOwning(address)

  def objectCount(self) -> int:
    """
    Calls Qt's 'int QV4::CompiledData::CompilationUnit::objectCount() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qv4-compileddata-compilationunit.html#objectCount
    """
    #  int QV4::CompiledData::CompilationUnit::objectCount() const
    return self.uglySide.call(
        'ritual_ZNK3QV412CompiledData15CompilationUnit11objectCountEv',
    )

  @overload(int)
  def resolvedIndex(self, index: int) -> int:
    """
    Calls Qt's 'int QV4::CompiledData::CompilationUnit::resolvedIndex(int
    index) const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qv4-compileddata-compilationunit.html

    Parameters
    ----------

    index : int
      Passed on as it is.
    """
    #  int QV4::CompiledData::CompilationUnit::resolvedIndex(int index) const
    return self.uglySide.call(
        'ritual_ZNK3QV412CompiledData15CompilationUnit13resolvedIndexEi',
        index,
    )

  @overload(int)
  def objectAt(self, index: int) -> Optional[int]:
    """
    Calls Qt's 'const CompiledObject
    *QV4::CompiledData::CompilationUnit::objectAt(int index) const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qv4-compileddata-compilationunit.html#objectAt

    Parameters
    ----------

    index : int
      Passed on as it is.

    Returns
    -------

    Optional[int]
      The address Qt gave back, a 'const
      QV4::CompiledData::CompilationUnit::CompiledObject *', as a number;
      None when Qt gave back no address.
    """
    #  const CompiledObject *QV4::CompiledData::CompilationUnit::objectAt(int
    #      index) const
    return self.uglySide.call(
        'ritual_ZNK3QV412CompiledData15CompilationUnit8objectAtEi', index,
    )

  @overload(int)
  def implicitComponentForObject(self, index: int) -> int:
    """
    Calls Qt's 'int
    QV4::CompiledData::CompilationUnit::implicitComponentForObject(int index)
    const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qv4-compileddata-compilationunit.html

    Parameters
    ----------

    index : int
      Passed on as it is.
    """
    #  int QV4::CompiledData::CompilationUnit::implicitComponentForObject(int
    #      index) const
    return self.uglySide.call(
        'ritual_ZNK3QV412CompiledData15CompilationUnit26implicitComponentFo'
        'rObjectEi',
        index,
    )

  @overload(str)
  def inlineComponentId(self, inlineComponentName: str) -> int:
    """
    Calls Qt's 'int
    QV4::CompiledData::CompilationUnit::inlineComponentId(const QString
    &inlineComponentName) const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qv4-compileddata-compilationunit.html

    Parameters
    ----------

    inlineComponentName : str
      Passed on as it is: a QString is made of it for the call.
    """
    #  int QV4::CompiledData::CompilationUnit::inlineComponentId(const
    #      QString &inlineComponentName) const
    return self.uglySide.call(
        'ritual_ZNK3QV412CompiledData15CompilationUnit17inlineComponentIdER'
        'K7QString',
        inlineComponentName,
    )

  def listPropertyAssignBehavior(self) -> ListPropertyAssignBehavior:
    """
    Calls Qt's 'ListPropertyAssignBehavior
    QV4::CompiledData::CompilationUnit::listPropertyAssignBehavior() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qv4-compileddata-compilationunit.html

    Returns
    -------

    ListPropertyAssignBehavior
      The member standing for the number Qt gave back. For a number Qt gives
      no name it is the member without a name that
      'ListPropertyAssignBehavior(number)' gives.
    """
    #  ListPropertyAssignBehavior
    #      QV4::CompiledData::CompilationUnit::listPropertyAssignBehavior()
    #      const
    return CompilationUnit.ListPropertyAssignBehavior(self.uglySide.call(
        'ritual_ZNK3QV412CompiledData15CompilationUnit26listPropertyAssignB'
        'ehaviorEv',
    ))

  def ignoresFunctionSignature(self) -> bool:
    """
    Calls Qt's 'bool
    QV4::CompiledData::CompilationUnit::ignoresFunctionSignature() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qv4-compileddata-compilationunit.html
    """
    #  bool QV4::CompiledData::CompilationUnit::ignoresFunctionSignature()
    #      const
    return self.uglySide.call(
        'ritual_ZNK3QV412CompiledData15CompilationUnit24ignoresFunctionSign'
        'atureEv',
    )

  def nativeMethodsAcceptThisObjects(self) -> bool:
    """
    Calls Qt's 'bool
    QV4::CompiledData::CompilationUnit::nativeMethodsAcceptThisObjects()
    const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qv4-compileddata-compilationunit.html
    """
    #  bool QV4::CompiledData::CompilationUnit::
    #      nativeMethodsAcceptThisObjects() const
    return self.uglySide.call(
        'ritual_ZNK3QV412CompiledData15CompilationUnit30nativeMethodsAccept'
        'ThisObjectsEv',
    )

  def valueTypesAreCopied(self) -> bool:
    """
    Calls Qt's 'bool
    QV4::CompiledData::CompilationUnit::valueTypesAreCopied() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qv4-compileddata-compilationunit.html
    """
    #  bool QV4::CompiledData::CompilationUnit::valueTypesAreCopied() const
    return self.uglySide.call(
        'ritual_ZNK3QV412CompiledData15CompilationUnit19valueTypesAreCopied'
        'Ev',
    )

  def valueTypesAreAddressable(self) -> bool:
    """
    Calls Qt's 'bool
    QV4::CompiledData::CompilationUnit::valueTypesAreAddressable() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qv4-compileddata-compilationunit.html
    """
    #  bool QV4::CompiledData::CompilationUnit::valueTypesAreAddressable()
    #      const
    return self.uglySide.call(
        'ritual_ZNK3QV412CompiledData15CompilationUnit24valueTypesAreAddres'
        'sableEv',
    )

  def valueTypesAreAssertable(self) -> bool:
    """
    Calls Qt's 'bool
    QV4::CompiledData::CompilationUnit::valueTypesAreAssertable() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qv4-compileddata-compilationunit.html
    """
    #  bool QV4::CompiledData::CompilationUnit::valueTypesAreAssertable()
    #      const
    return self.uglySide.call(
        'ritual_ZNK3QV412CompiledData15CompilationUnit23valueTypesAreAssert'
        'ableEv',
    )

  def componentsAreBound(self) -> bool:
    """
    Calls Qt's 'bool QV4::CompiledData::CompilationUnit::componentsAreBound()
    const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qv4-compileddata-compilationunit.html
    """
    #  bool QV4::CompiledData::CompilationUnit::componentsAreBound() const
    return self.uglySide.call(
        'ritual_ZNK3QV412CompiledData15CompilationUnit18componentsAreBoundE'
        'v',
    )

  def isESModule(self) -> bool:
    """
    Calls Qt's 'bool QV4::CompiledData::CompilationUnit::isESModule() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qv4-compileddata-compilationunit.html#isESModule
    """
    #  bool QV4::CompiledData::CompilationUnit::isESModule() const
    return self.uglySide.call(
        'ritual_ZNK3QV412CompiledData15CompilationUnit10isESModuleEv',
    )

  def isSharedLibrary(self) -> bool:
    """
    Calls Qt's 'bool QV4::CompiledData::CompilationUnit::isSharedLibrary()
    const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qv4-compileddata-compilationunit.html
    """
    #  bool QV4::CompiledData::CompilationUnit::isSharedLibrary() const
    return self.uglySide.call(
        'ritual_ZNK3QV412CompiledData15CompilationUnit15isSharedLibraryEv',
    )

  @overload(int)
  @overload(NoneType)
  def objectFunctionsBegin(self, object: Optional[int]) -> FunctionIterator:
    """
    Calls Qt's 'FunctionIterator
    QV4::CompiledData::CompilationUnit::objectFunctionsBegin(const
    CompiledObject *object) const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qv4-compileddata-compilationunit.html

    Parameters
    ----------

    object : Optional[int]
      The address of a 'QV4::CompiledData::CompilationUnit::CompiledObject',
      which no cute class stands for, as a number: an int, passed on as it
      is. None is passed on as no address.

    Returns
    -------

    FunctionIterator
      A new cute QV4::CompiledData::CompilationUnit::FunctionIterator around
      the copy Qt gave back. Python owns it.
    """
    #  FunctionIterator
    #      QV4::CompiledData::CompilationUnit::objectFunctionsBegin(const
    #      CompiledObject *object) const
    address = self.uglySide.call(
        'ritual_ZNK3QV412CompiledData15CompilationUnit20objectFunctionsBegi'
        'nEPKNS0_6ObjectE',
        object,
    )
    return QV4.CompiledData.CompilationUnit.FunctionIterator._cuteOwning(address)

  @overload(int)
  @overload(NoneType)
  def objectFunctionsEnd(self, object: Optional[int]) -> FunctionIterator:
    """
    Calls Qt's 'FunctionIterator
    QV4::CompiledData::CompilationUnit::objectFunctionsEnd(const
    CompiledObject *object) const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qv4-compileddata-compilationunit.html

    Parameters
    ----------

    object : Optional[int]
      The address of a 'QV4::CompiledData::CompilationUnit::CompiledObject',
      which no cute class stands for, as a number: an int, passed on as it
      is. None is passed on as no address.

    Returns
    -------

    FunctionIterator
      A new cute QV4::CompiledData::CompilationUnit::FunctionIterator around
      the copy Qt gave back. Python owns it.
    """
    #  FunctionIterator
    #      QV4::CompiledData::CompilationUnit::objectFunctionsEnd(const
    #      CompiledObject *object) const
    address = self.uglySide.call(
        'ritual_ZNK3QV412CompiledData15CompilationUnit18objectFunctionsEndE'
        'PKNS0_6ObjectE',
        object,
    )
    return QV4.CompiledData.CompilationUnit.FunctionIterator._cuteOwning(address)

  @overload()
  @overload(str)
  def qmlTypeForComponent(self, inlineComponentName: str = '') -> QQmlType:
    """
    Calls Qt's 'QQmlType
    QV4::CompiledData::CompilationUnit::qmlTypeForComponent(const QString
    &inlineComponentName) const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qv4-compileddata-compilationunit.html

    Parameters
    ----------

    inlineComponentName : str
      Passed on as it is: a QString is made of it for the call. May be left
      out, as in Qt: it is then ''.

    Returns
    -------

    QQmlType
      A new cute QQmlType around the copy Qt gave back. Python owns it.
    """
    #  QQmlType QV4::CompiledData::CompilationUnit::qmlTypeForComponent(const
    #      QString &inlineComponentName) const
    address = self.uglySide.call(
        'ritual_ZNK3QV412CompiledData15CompilationUnit19qmlTypeForComponent'
        'ERK7QString',
        inlineComponentName,
    )
    from . import QQmlType
    return QQmlType._cuteOwning(address)

  def metaType(self) -> QMetaType:
    """
    Calls Qt's 'QMetaType QV4::CompiledData::CompilationUnit::metaType()
    const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qv4-compileddata-compilationunit.html#metaType

    Returns
    -------

    QMetaType
      A new cute QMetaType around the copy Qt gave back. Python owns it.
    """
    #  QMetaType QV4::CompiledData::CompilationUnit::metaType() const
    address = self.uglySide.call(
        'ritual_ZNK3QV412CompiledData15CompilationUnit8metaTypeEv',
    )
    from ..QtCore import QMetaType
    return QMetaType._cuteOwning(address)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @data.SET
  def _setData(self, value: QV4.CompiledData.Unit) -> None:
    """
    Writes Qt's data member 'const QV4::CompiledData::Unit *
    QV4::CompiledData::CompilationUnit::data'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    if not isinstance(value, (QV4.CompiledData.Unit, NoneType)):
      raise TypeException('data', value, QV4.CompiledData.Unit, NoneType)
    #  writes the data member const Unit *
    #      QV4::CompiledData::CompilationUnit::data
    self.uglySide.call(
        'ritual_set_3QV412CompiledData15CompilationUnit4data',
        self._addressOf(value),
    )

  @qmlData.SET
  def _setQmlData(self, value: QV4.CompiledData.QmlUnit) -> None:
    """
    Writes Qt's data member 'const QV4::CompiledData::QmlUnit *
    QV4::CompiledData::CompilationUnit::qmlData'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (QV4.CompiledData.QmlUnit, NoneType)):
      raise TypeException(
          'qmlData', value, QV4.CompiledData.QmlUnit, NoneType)
    #  writes the data member const QmlUnit *
    #      QV4::CompiledData::CompilationUnit::qmlData
    self.uglySide.call(
        'ritual_set_3QV412CompiledData15CompilationUnit7qmlData',
        self._addressOf(value),
    )

  @dynamicStrings.SET
  def _setDynamicStrings(self, value: QStringList) -> None:
    """
    Writes Qt's data member 'QStringList
    QV4::CompiledData::CompilationUnit::dynamicStrings'. Anything but what
    the member holds is refused with 'TypeException'.
    """
    if isinstance(value, (list, tuple)):
      value = QStringList(value)
    if not isinstance(value, QStringList):
      raise TypeException('dynamicStrings', value, QStringList)
    #  writes the data member QStringList
    #      QV4::CompiledData::CompilationUnit::dynamicStrings
    self.uglySide.call(
        'ritual_set_3QV412CompiledData15CompilationUnit14dynamicStrings',
        self._valueOf(value),
    )

  @aotCompiledFunctions.SET
  def _setAotCompiledFunctions(
      self,
      value: QQmlPrivate.AOTCompiledFunction,
  ) -> None:
    """
    Writes Qt's data member 'const QQmlPrivate::AOTCompiledFunction *
    QV4::CompiledData::CompilationUnit::aotCompiledFunctions'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (QQmlPrivate.AOTCompiledFunction, NoneType)):
      raise TypeException(
          'aotCompiledFunctions', value, QQmlPrivate.AOTCompiledFunction, NoneType)
    #  writes the data member const QQmlPrivate::AOTCompiledFunction *
    #      QV4::CompiledData::CompilationUnit::aotCompiledFunctions
    self.uglySide.call(
        'ritual_set_3QV412CompiledData15CompilationUnit20aotCompiledFunctio'
        'ns',
        self._addressOf(value),
    )

  @constants.SET
  def _setConstants(self, value: QV4.StaticValue) -> None:
    """
    Writes Qt's data member 'const QV4::StaticValue *
    QV4::CompiledData::CompilationUnit::constants'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (QV4.StaticValue, NoneType)):
      raise TypeException('constants', value, QV4.StaticValue, NoneType)
    #  writes the data member const StaticValue *
    #      QV4::CompiledData::CompilationUnit::constants
    self.uglySide.call(
        'ritual_set_3QV412CompiledData15CompilationUnit9constants',
        self._addressOf(value),
    )

  @resolvedTypes.SET
  def _setResolvedTypes(
      self,
      value: QV4.CompiledData.ResolvedTypeReferenceMap,
  ) -> None:
    """
    Writes Qt's data member 'QV4::CompiledData::ResolvedTypeReferenceMap
    QV4::CompiledData::CompilationUnit::resolvedTypes'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, QV4.CompiledData.ResolvedTypeReferenceMap):
      raise TypeException(
          'resolvedTypes', value, QV4.CompiledData.ResolvedTypeReferenceMap)
    #  writes the data member ResolvedTypeReferenceMap
    #      QV4::CompiledData::CompilationUnit::resolvedTypes
    self.uglySide.call(
        'ritual_set_3QV412CompiledData15CompilationUnit13resolvedTypes',
        self._valueOf(value),
    )

  @qmlType.SET
  def _setQmlType(self, value: QQmlType) -> None:
    """
    Writes Qt's data member 'QQmlType
    QV4::CompiledData::CompilationUnit::qmlType'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    from . import QQmlType
    if not isinstance(value, QQmlType):
      raise TypeException('qmlType', value, QQmlType)
    #  writes the data member QQmlType
    #      QV4::CompiledData::CompilationUnit::qmlType
    self.uglySide.call(
        'ritual_set_3QV412CompiledData15CompilationUnit7qmlType',
        self._valueOf(value),
    )

  @m_fileName.SET
  def _setM_fileName(self, value: str) -> None:
    """
    Writes Qt's data member 'QString
    QV4::CompiledData::CompilationUnit::m_fileName'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, str):
      raise TypeException('m_fileName', value, str)
    #  writes the data member QString
    #      QV4::CompiledData::CompilationUnit::m_fileName
    self.uglySide.call(
        'ritual_set_3QV412CompiledData15CompilationUnit10m_fileName', value,
    )

  @m_finalUrlString.SET
  def _setM_finalUrlString(self, value: str) -> None:
    """
    Writes Qt's data member 'QString
    QV4::CompiledData::CompilationUnit::m_finalUrlString'. Anything but what
    the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, str):
      raise TypeException('m_finalUrlString', value, str)
    #  writes the data member QString
    #      QV4::CompiledData::CompilationUnit::m_finalUrlString
    self.uglySide.call(
        'ritual_set_3QV412CompiledData15CompilationUnit16m_finalUrlString',
        value,
    )

  @overload(WAIT['QV4.CompiledData.Unit'])
  @overload(NoneType)
  @overload(WAIT['QV4.CompiledData.Unit'], WAIT['QV4.CompiledData.QmlUnit'])
  @overload(WAIT['QV4.CompiledData.Unit'], NoneType)
  @overload(NoneType, WAIT['QV4.CompiledData.QmlUnit'])
  @overload(NoneType, NoneType)
  @overload(
      WAIT['QV4.CompiledData.Unit'], WAIT['QV4.CompiledData.QmlUnit'], str,
  )
  @overload(WAIT['QV4.CompiledData.Unit'], NoneType, str)
  @overload(NoneType, WAIT['QV4.CompiledData.QmlUnit'], str)
  @overload(NoneType, NoneType, str)
  @overload(
      WAIT['QV4.CompiledData.Unit'], WAIT['QV4.CompiledData.QmlUnit'], str,
      str,
  )
  @overload(WAIT['QV4.CompiledData.Unit'], NoneType, str, str)
  @overload(NoneType, WAIT['QV4.CompiledData.QmlUnit'], str, str)
  @overload(NoneType, NoneType, str, str)
  def setUnitData(
      self,
      unitData: Optional[QV4.CompiledData.Unit],
      qmlUnit: Optional[QV4.CompiledData.QmlUnit] = None,
      fileName: str = '',
      finalUrlString: str = '',
  ) -> None:
    """
    Calls Qt's 'void QV4::CompiledData::CompilationUnit::setUnitData(const
    Unit *unitData, const QmlUnit *qmlUnit, const QString &fileName, const
    QString &finalUrlString)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qv4-compileddata-compilationunit.html#setUnitData

    Parameters
    ----------

    unitData : Optional[QV4.CompiledData.Unit]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    qmlUnit : Optional[QV4.CompiledData.QmlUnit]
      Passed on as the address of its C++ object. None is passed on as no
      object. May be left out, as in Qt: it is then None.

    fileName : str
      Passed on as it is: a QString is made of it for the call. May be left
      out, as in Qt: it is then ''.

    finalUrlString : str
      Passed on as it is: a QString is made of it for the call. May be left
      out, as in Qt: it is then ''.
    """
    #  void QV4::CompiledData::CompilationUnit::setUnitData(const Unit
    #      *unitData, const QmlUnit *qmlUnit, const QString &fileName, const
    #      QString &finalUrlString)
    self.uglySide.call(
        'ritual_ZN3QV412CompiledData15CompilationUnit11setUnitDataEPKNS0_4U'
        'nitEPKNS0_7QmlUnitERK7QStringSA_',
        self._addressOf(unitData), self._addressOf(qmlUnit), fileName,
        finalUrlString,
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload()
  @overload(WAIT['QV4.CompiledData.Unit'])
  @overload(NoneType)
  @overload(WAIT['QV4.CompiledData.Unit'], str)
  @overload(NoneType, str)
  @overload(WAIT['QV4.CompiledData.Unit'], str, str)
  @overload(NoneType, str, str)
  def __init__(
      self,
      unitData: Optional[QV4.CompiledData.Unit] = None,
      fileName: str = '',
      finalUrlString: str = '',
  ) -> None:
    """
    Notes what was given, for Qt's
    'QV4::CompiledData::CompilationUnit::CompilationUnit(const Unit
    *unitData, const QString &fileName, const QString &finalUrlString)',
    which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qv4-compileddata-compilationunit.html

    Parameters
    ----------

    unitData : Optional[QV4.CompiledData.Unit]
      Passed on as the address of its C++ object. None is passed on as no
      object. May be left out, as in Qt: it is then None.

    fileName : str
      Passed on as it is: a QString is made of it for the call. May be left
      out, as in Qt: it is then ''.

    finalUrlString : str
      Passed on as it is: a QString is made of it for the call. May be left
      out, as in Qt: it is then ''.
    """
    #  QV4::CompiledData::CompilationUnit::CompilationUnit(const Unit
    #      *unitData, const QString &fileName, const QString &finalUrlString)
    self._noteCreation(CompilationUnit, lambda: Rituals.callFrom(
        'QtQml',
        'ritual_ZN3QV412CompiledData15CompilationUnitC1EPKNS0_4UnitERK7QStr'
        'ingS7_',
        self._addressOf(unitData), fileName, finalUrlString,
    ))

  @overload(
      WAIT['QV4.CompiledData.Unit'], WAIT['QQmlPrivate.AOTCompiledFunction'],
      int,
  )
  @overload(
      WAIT['QV4.CompiledData.Unit'], WAIT['QQmlPrivate.AOTCompiledFunction'],
      NoneType,
  )
  @overload(WAIT['QV4.CompiledData.Unit'], NoneType, int)
  @overload(WAIT['QV4.CompiledData.Unit'], NoneType, NoneType)
  @overload(NoneType, WAIT['QQmlPrivate.AOTCompiledFunction'], int)
  @overload(NoneType, WAIT['QQmlPrivate.AOTCompiledFunction'], NoneType)
  @overload(NoneType, NoneType, int)
  @overload(NoneType, NoneType, NoneType)
  @overload(
      WAIT['QV4.CompiledData.Unit'], WAIT['QQmlPrivate.AOTCompiledFunction'],
      int, str,
  )
  @overload(
      WAIT['QV4.CompiledData.Unit'], WAIT['QQmlPrivate.AOTCompiledFunction'],
      NoneType, str,
  )
  @overload(WAIT['QV4.CompiledData.Unit'], NoneType, int, str)
  @overload(WAIT['QV4.CompiledData.Unit'], NoneType, NoneType, str)
  @overload(NoneType, WAIT['QQmlPrivate.AOTCompiledFunction'], int, str)
  @overload(NoneType, WAIT['QQmlPrivate.AOTCompiledFunction'], NoneType, str)
  @overload(NoneType, NoneType, int, str)
  @overload(NoneType, NoneType, NoneType, str)
  @overload(
      WAIT['QV4.CompiledData.Unit'], WAIT['QQmlPrivate.AOTCompiledFunction'],
      int, str, str,
  )
  @overload(
      WAIT['QV4.CompiledData.Unit'], WAIT['QQmlPrivate.AOTCompiledFunction'],
      NoneType, str, str,
  )
  @overload(WAIT['QV4.CompiledData.Unit'], NoneType, int, str, str)
  @overload(WAIT['QV4.CompiledData.Unit'], NoneType, NoneType, str, str)
  @overload(NoneType, WAIT['QQmlPrivate.AOTCompiledFunction'], int, str, str)
  @overload(
      NoneType, WAIT['QQmlPrivate.AOTCompiledFunction'], NoneType, str, str,
  )
  @overload(NoneType, NoneType, int, str, str)
  @overload(NoneType, NoneType, NoneType, str, str)
  def __init__(
      self,
      unitData: Optional[QV4.CompiledData.Unit],
      aotCompiledFunctions: Optional[QQmlPrivate.AOTCompiledFunction],
      validateLookupSignatures: Optional[int],
      fileName: str = '',
      finalUrlString: str = '',
  ) -> None:
    """
    Notes what was given, for Qt's
    'QV4::CompiledData::CompilationUnit::CompilationUnit(const Unit
    *unitData, const QQmlPrivate::AOTCompiledFunction *aotCompiledFunctions,
    LookupValidationFn validateLookupSignatures, const QString &fileName,
    const QString &finalUrlString)', which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qv4-compileddata-compilationunit.html

    Parameters
    ----------

    unitData : Optional[QV4.CompiledData.Unit]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    aotCompiledFunctions : Optional[QQmlPrivate.AOTCompiledFunction]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    validateLookupSignatures : Optional[int]
      The address of a 'bool (*)(QQmlEngine *,
      QV4::CompiledData::CompilationUnit *)', which no cute class stands for,
      as a number: an int, passed on as it is. None is passed on as no
      address.

    fileName : str
      Passed on as it is: a QString is made of it for the call. May be left
      out, as in Qt: it is then ''.

    finalUrlString : str
      Passed on as it is: a QString is made of it for the call. May be left
      out, as in Qt: it is then ''.
    """
    #  QV4::CompiledData::CompilationUnit::CompilationUnit(const Unit
    #      *unitData, const QQmlPrivate::AOTCompiledFunction
    #      *aotCompiledFunctions, LookupValidationFn
    #      validateLookupSignatures, const QString &fileName, const QString
    #      &finalUrlString)
    self._noteCreation(CompilationUnit, lambda: Rituals.callFrom(
        'QtQml',
        'ritual_ZN3QV412CompiledData15CompilationUnitC1EPKNS0_4UnitEPKN11QQ'
        'mlPrivate19AOTCompiledFunctionEPFbP10QQmlEnginePS1_ERK7QStringSG_',
        self._addressOf(unitData), self._addressOf(aotCompiledFunctions),
        validateLookupSignatures, fileName, finalUrlString,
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

  @overload(QQmlType)
  def finalizeCompositeType(self, type: QQmlType) -> None:
    """
    Calls Qt's 'void
    QV4::CompiledData::CompilationUnit::finalizeCompositeType(const QQmlType
    &type)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qv4-compileddata-compilationunit.html

    Parameters
    ----------

    type : QQmlType
      Passed on as a value: Qt reads the C++ QQmlType, which stays Python's
      own.
    """
    #  void QV4::CompiledData::CompilationUnit::finalizeCompositeType(const
    #      QQmlType &type)
    self.uglySide.call(
        'ritual_ZN3QV412CompiledData15CompilationUnit21finalizeCompositeTyp'
        'eERK8QQmlType',
        self._valueOf(type),
    )

  @staticmethod
  def loadFromDisk(*__, **_) -> Never:
    """
    Qt's 'bool QV4::CompiledData::CompilationUnit::loadFromDisk(const QUrl
    &url, const QDateTime &sourceTimeStamp, qxp::function_ref<QByteArray ()
    const> sourceChecksum, QString *errorString)': takes a type Python has no
    way to hand over yet.
    """
    raise NotImplementedError(
        "'QV4.CompiledData.CompilationUnit.loadFromDisk' has no cute "
        "function yet. Qt's 'bool "
        "QV4::CompiledData::CompilationUnit::loadFromDisk(const QUrl &url, "
        "const QDateTime &sourceTimeStamp, qxp::function_ref<QByteArray () "
        "const> sourceChecksum, QString *errorString)': takes a type Python "
        "has no way to hand over yet.")

  @staticmethod
  def saveToDisk(*__, **_) -> Never:
    """
    Qt's 'bool QV4::CompiledData::CompilationUnit::saveToDisk(const QUrl
    &unitUrl, qxp::function_ref<QByteArray () const> sourceChecksum, QString
    *errorString) const': takes a type Python has no way to hand over yet.
    """
    raise NotImplementedError(
        "'QV4.CompiledData.CompilationUnit.saveToDisk' has no cute function "
        "yet. Qt's 'bool "
        "QV4::CompiledData::CompilationUnit::saveToDisk(const QUrl "
        "&unitUrl, qxp::function_ref<QByteArray () const> sourceChecksum, "
        "QString *errorString) const': takes a type Python has no way to "
        "hand over yet.")

  @staticmethod
  def verifyChecksum(*__, **_) -> Never:
    """
    Qt's 'bool QV4::CompiledData::CompilationUnit::verifyChecksum(const
    CompiledData::DependentTypesHasher &dependencyHasher) const': names
    'QV4::CompiledData::DependentTypesHasher', which has no cute class yet.
    """
    raise NotImplementedError(
        "'QV4.CompiledData.CompilationUnit.verifyChecksum' has no cute "
        "function yet. Qt's 'bool "
        "QV4::CompiledData::CompilationUnit::verifyChecksum(const "
        "CompiledData::DependentTypesHasher &dependencyHasher) const': "
        "names 'QV4::CompiledData::DependentTypesHasher', which has no cute "
        "class yet.")
