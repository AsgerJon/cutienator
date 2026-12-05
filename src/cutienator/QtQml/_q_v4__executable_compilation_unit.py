"""
QV4::ExecutableCompilationUnit binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtQml/6.12.0/QtQml/private/qv4executablecompilationunit_p.h, Qt 6.12.0.
#  Changes made here are lost.
#
#  Qt means QV4::ExecutableCompilationUnit to be private: it declares the
#  class in a header it calls private. cutienator does not care. Qt hands
#  objects of the class out all the same, and a class we are handed is a
#  class we have.
from __future__ import annotations

import ctypes
from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.waitaminute import TypeException

from ..cute import CuteMixin, MetaCute, WAIT
from ..occult import Rituals
from ..QtCore import QStringList
from . import QQmlPropertyCache, QV4

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Never, Optional

  from ..QtCore import QMetaType, QUrl
  from . import QQmlPropertyCacheVector, QQmlType

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class ExecutableCompilationUnit(QV4.CompilationUnitRuntimeData):
  """
  The cute side of Qt's QV4::ExecutableCompilationUnit: a plain Python object
  standing in front of one C++ QV4::ExecutableCompilationUnit.

  It is built on the cute 'QV4::CompilationUnitRuntimeData', as Qt's
  QV4::ExecutableCompilationUnit is built on Qt's
  QV4::CompilationUnitRuntimeData, and has everything that class has. Qt's
  QV4::ExecutableCompilationUnit is built on Qt's
  QQmlRefCounted<ExecutableCompilationUnit> as well, which is not reflected.

  What exists
  -----------

  Every function of Qt's QV4::ExecutableCompilationUnit that has a ritual and
  that Python can call so far, 51 names in all: 'finalUrlString', 'fileName',
  'url', 'finalUrl', 'propertyCachesPtr', 'rootPropertyCache',
  'namedObjectsPerComponent', 'resolvedType', 'qmlTypeForComponent',
  'metaType', 'inlineComponentId', 'nativeMethodsAcceptThisObjects',
  'ignoresFunctionSignature', 'valueTypesAreCopied',
  'valueTypesAreAddressable', 'valueTypesAreAssertable',
  'componentsAreBound', 'isESModule', 'objectCount', 'resolvedIndex',
  'implicitComponentForObject', 'objectAt', 'templateObjectAt',
  'instantiate', 'resolveExport', 'exportedNames', 'evaluate',
  'evaluateModuleRequests', 'mark', 'markObjects', 'bindingValueAsString',
  'bindingValueAsNumber', 'bindingValueAsScriptString', 'translateFrom',
  'module', 'setModule', 'value', 'setValue', 'unitData', 'stringAt',
  'dependentScriptsPtr', 'bindingPropertyDataPerObjectAt', 'rootFunction',
  'populate', 'clear', 'totalStringCount', 'resolveExportRecursively',
  'urlAt', 'createNamedObjectsPerComponent', 'lookupNameInExportTable',
  'getExportedNamesRecursively'. It can be made from Python, in 1 way; see
  '__init__'. The data members of Qt's QV4::ExecutableCompilationUnit that
  Python can read are attributes, 2 in all: 'engine', 'm_valueOrModule'; see
  the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QQmlRefPointer<QQmlTypeNameCache>
    QV4::ExecutableCompilationUnit::typeNameCache() const': gives a type
    Python has no way to take yet.
  - Qt's 'const QQmlRefPointer<QV4::CompiledData::CompilationUnit>
    &QV4::ExecutableCompilationUnit::baseCompilationUnit() const': gives
    'QQmlRefPointer<QV4::CompiledData::CompilationUnit>', which has no cute
    class yet.
  - Qt's 'QV4::ExecutableCompilationUnit::ExecutableCompilationUnit(
    QQmlRefPointer<CompiledData::CompilationUnit> &&compilationUnit)': takes
    a type Python has no way to hand over yet.
  - Qt's 'QV4::ExecutableCompilationUnit::~ExecutableCompilationUnit()': the
    destructor: Python never removes a C++ QV4::ExecutableCompilationUnit.
  - Qt's 'QQmlRefPointer<ExecutableCompilationUnit>
    QV4::ExecutableCompilationUnit::create(QQmlRefPointer<CompiledData::
    CompilationUnit> &&compilationUnit, ExecutionEngine *engine)': takes a
    type Python has no way to hand over yet.

  What has no ritual
  ------------------

  5 of the 62 functions Qt declares: 4 forbidden; 1 a template.

  What to expect
  --------------

  - The C++ QV4::ExecutableCompilationUnit is created at the first use, not
    by 'QV4::ExecutableCompilationUnit(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++ QV4::ExecutableCompilationUnit.
  - Each name of Qt's QV4::ExecutableCompilationUnit that has no cute
    function yet, 'baseCompilationUnit', 'create', 'dependentModule',
    'typeNameCache', holds a function that raises 'NotImplementedError', and
    its docstring says why.
  """

  #  The classes Qt writes inside QV4::ExecutableCompilationUnit, each a
  #  class in here as in C++.

  class ResolveSetEntry(CuteMixin, metaclass=MetaCute):
    """
    The cute side of Qt's QV4::ExecutableCompilationUnit::ResolveSetEntry: a
    plain Python object standing in front of one C++
    QV4::ExecutableCompilationUnit::ResolveSetEntry.

    C++ hands a QV4::ExecutableCompilationUnit::ResolveSetEntry around as a
    copy, so every C++ QV4::ExecutableCompilationUnit::ResolveSetEntry behind
    a cute one is Python's own: it is removed, by the ritual named in
    '__delete_ritual__', when the cute object goes.

    What exists
    -----------

    No function of Qt's QV4::ExecutableCompilationUnit::ResolveSetEntry yet.
    It can be made from Python, in 3 ways; see '__init__'. The data members
    of Qt's QV4::ExecutableCompilationUnit::ResolveSetEntry that Python can
    read are attributes, 2 in all: 'module', 'exportName'; see the section
    'NAMESPACE'.

    What has a ritual and is left out, and why
    ------------------------------------------

    - Qt's
      'QV4::ExecutableCompilationUnit::ResolveSetEntry::~ResolveSetEntry()':
      the destructor: Python removes its C++
      QV4::ExecutableCompilationUnit::ResolveSetEntry by it, and has no other
      use for it.

    What to expect
    --------------

    - The C++ QV4::ExecutableCompilationUnit::ResolveSetEntry is created at
      the first use, not by
      'QV4::ExecutableCompilationUnit::ResolveSetEntry(...)'.
    - A wrong argument is refused in Python, with 'DispatchException', and
      never reaches C++.
    - None is taken wherever Qt takes an object by its address, or text as C
      has it, and is passed on as nothing. Whether Qt can do with nothing
      there is as in C++.
    - A function giving a QV4::ExecutableCompilationUnit::ResolveSetEntry
      back gives a copy the ritual made for Python, in a new cute
      QV4::ExecutableCompilationUnit::ResolveSetEntry.
    """

    #  The cute classes this class names and is not built on. Each waits
    #  until it is made; see 'WAIT'. A type checker reads the imports at the
    #  top of the file instead.
    if not TYPE_CHECKING:
      ExecutableCompilationUnit = WAIT['QV4.ExecutableCompilationUnit']

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    #  Class Variables
    #  The class of Qt this class stands for.
    __qt_class__ = 'QV4::ExecutableCompilationUnit::ResolveSetEntry'

    #  Qt's '~QV4::ExecutableCompilationUnit::ResolveSetEntry()'. Naming it
    #  makes this a value class: Python owns every C++
    #  QV4::ExecutableCompilationUnit::ResolveSetEntry behind a cute one, and
    #  removes it by this ritual.
    __delete_ritual__ = (
        'ritual_ZN3QV425ExecutableCompilationUnit15ResolveSetEntryD1Ev')

    #  Fallback Variables

    #  Private Variables

    #  Public Variables
    #  The data members of Qt's
    #  QV4::ExecutableCompilationUnit::ResolveSetEntry, each read and written
    #  by rituals of its own. A member that is a value of a class is read in
    #  place: what reading it gives stands for the member itself, so a change
    #  made through it changes this object, as in C++. One that cannot be
    #  changed has no function writing it, and writing it is refused.
    module = Field()
    exportName = Field()

    #  Virtual Variables

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @module.GET
    def _getModule(self) -> Optional[ExecutableCompilationUnit]:
      """
      Reads Qt's data member 'const QV4::ExecutableCompilationUnit *
      QV4::ExecutableCompilationUnit::ResolveSetEntry::module'.
      """
      #  reads the data member const ExecutableCompilationUnit *
      #      QV4::ExecutableCompilationUnit::ResolveSetEntry::module
      address = self.uglySide.call(
          'ritual_get_3QV425ExecutableCompilationUnit15ResolveSetEntry6modu'
          'le',
      )
      return ExecutableCompilationUnit._cuteAt(address)

    @exportName.GET
    def _getExportName(self) -> Optional[QV4.String]:
      """
      Reads Qt's data member 'QV4::String *
      QV4::ExecutableCompilationUnit::ResolveSetEntry::exportName'.
      """
      #  reads the data member QV4::String *
      #      QV4::ExecutableCompilationUnit::ResolveSetEntry::exportName
      address = self.uglySide.call(
          'ritual_get_3QV425ExecutableCompilationUnit15ResolveSetEntry10exp'
          'ortName',
      )
      return QV4.String._cuteAt(address)

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @module.SET
    def _setModule(self, value: ExecutableCompilationUnit) -> None:
      """
      Writes Qt's data member 'const QV4::ExecutableCompilationUnit *
      QV4::ExecutableCompilationUnit::ResolveSetEntry::module'. Anything but
      what the member holds is refused with 'TypeException'.
      """
      if not isinstance(value, (ExecutableCompilationUnit, NoneType)):
        raise TypeException(
            'module', value, ExecutableCompilationUnit, NoneType)
      #  writes the data member const ExecutableCompilationUnit *
      #      QV4::ExecutableCompilationUnit::ResolveSetEntry::module
      self.uglySide.call(
          'ritual_set_3QV425ExecutableCompilationUnit15ResolveSetEntry6modu'
          'le',
          self._addressOf(value),
      )

    @exportName.SET
    def _setExportName(self, value: QV4.String) -> None:
      """
      Writes Qt's data member 'QV4::String *
      QV4::ExecutableCompilationUnit::ResolveSetEntry::exportName'. Anything
      but what the member holds is refused with 'TypeException'.
      """
      if not isinstance(value, (QV4.String, NoneType)):
        raise TypeException('exportName', value, QV4.String, NoneType)
      #  writes the data member QV4::String *
      #      QV4::ExecutableCompilationUnit::ResolveSetEntry::exportName
      self.uglySide.call(
          'ritual_set_3QV425ExecutableCompilationUnit15ResolveSetEntry10exp'
          'ortName',
          self._addressOf(value),
      )

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    def __copy__(self) -> ResolveSetEntry:
      """
      Gives a new QV4::ExecutableCompilationUnit::ResolveSetEntry made by
      Qt's copy constructor: a C++
      QV4::ExecutableCompilationUnit::ResolveSetEntry of its own, which
      Python owns, holding what this one holds.
      """
      return ExecutableCompilationUnit.ResolveSetEntry(self)

    def __deepcopy__(self, memo: dict) -> ResolveSetEntry:
      """As '__copy__': C++ copies a QV4::ExecutableCompilationUnit::ResolveSetEntry whole."""
      return ExecutableCompilationUnit.ResolveSetEntry(self)

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @overload()
    def __init__(self) -> None:
      """
      Notes what was given, for Qt's
      'QV4::ExecutableCompilationUnit::ResolveSetEntry::ResolveSetEntry()',
      which is called at the first use.

      Qt's own words:
      https://doc.qt.io/qt-6/qv4-executablecompilationunit-resolvesetentry.html
      """
      #  QV4::ExecutableCompilationUnit::ResolveSetEntry::ResolveSetEntry()
      self._noteCreation(
          ExecutableCompilationUnit.ResolveSetEntry,
          lambda: Rituals.callFrom(
              'QtQml',
              'ritual_ZN3QV425ExecutableCompilationUnit15ResolveSetEntryC1E'
              'v',
          ))

    @overload(ExecutableCompilationUnit, WAIT['QV4.String'])
    @overload(ExecutableCompilationUnit, NoneType)
    @overload(NoneType, WAIT['QV4.String'])
    @overload(NoneType, NoneType)
    def __init__(
        self,
        module: Optional[ExecutableCompilationUnit],
        exportName: Optional[QV4.String],
    ) -> None:
      """
      Notes what was given, for Qt's
      'QV4::ExecutableCompilationUnit::ResolveSetEntry::ResolveSetEntry(const
      ExecutableCompilationUnit *module, QV4::String *exportName)', which is
      called at the first use.

      Qt's own words:
      https://doc.qt.io/qt-6/qv4-executablecompilationunit-resolvesetentry.html

      Parameters
      ----------

      module : Optional[ExecutableCompilationUnit]
        Passed on as the address of its C++ object. None is passed on as no
        object.

      exportName : Optional[QV4.String]
        Passed on as the address of its C++ object. None is passed on as no
        object.
      """
      #  QV4::ExecutableCompilationUnit::ResolveSetEntry::
      #      ResolveSetEntry(const ExecutableCompilationUnit *module,
      #      QV4::String *exportName)
      self._noteCreation(
          ExecutableCompilationUnit.ResolveSetEntry,
          lambda: Rituals.callFrom(
              'QtQml',
              'ritual_ZN3QV425ExecutableCompilationUnit15ResolveSetEntryC1E'
              'PKS0_PNS_6StringE',
              self._addressOf(module), self._addressOf(exportName),
          ))

    @overload(THIS)
    def __init__(
        self,
        other: ExecutableCompilationUnit.ResolveSetEntry,
    ) -> None:
      """
      Notes what was given, for Qt's
      'QV4::ExecutableCompilationUnit::ResolveSetEntry::ResolveSetEntry(const
      QV4::ExecutableCompilationUnit::ResolveSetEntry &other)', which is
      called at the first use.

      Qt's own words:
      https://doc.qt.io/qt-6/qv4-executablecompilationunit-resolvesetentry.html

      Parameters
      ----------

      other : ExecutableCompilationUnit.ResolveSetEntry
        Passed on as a value: Qt reads the C++
        QV4::ExecutableCompilationUnit::ResolveSetEntry, which stays Python's
        own.
      """
      #  QV4::ExecutableCompilationUnit::ResolveSetEntry::
      #      ResolveSetEntry(const
      #      QV4::ExecutableCompilationUnit::ResolveSetEntry &other)
      self._noteCreation(
          ExecutableCompilationUnit.ResolveSetEntry,
          lambda: Rituals.callFrom(
              'QtQml',
              'ritual_ZN3QV425ExecutableCompilationUnit15ResolveSetEntryC1E'
              'RKS1_',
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

  class TranslationDataIndex(CuteMixin, metaclass=MetaCute):
    """
    The cute side of Qt's
    QV4::ExecutableCompilationUnit::TranslationDataIndex: a plain Python
    object standing in front of one C++
    QV4::ExecutableCompilationUnit::TranslationDataIndex.

    C++ hands a QV4::ExecutableCompilationUnit::TranslationDataIndex around
    as a copy, so every C++
    QV4::ExecutableCompilationUnit::TranslationDataIndex behind a cute one is
    Python's own: it is removed, by the ritual named in '__delete_ritual__',
    when the cute object goes.

    What exists
    -----------

    No function of Qt's QV4::ExecutableCompilationUnit::TranslationDataIndex
    yet. It can be made from Python, in 2 ways; see '__init__'. The data
    members of Qt's QV4::ExecutableCompilationUnit::TranslationDataIndex that
    Python can read are attributes, 2 in all: 'index', 'byId'; see the
    section 'NAMESPACE'.

    What has a ritual and is left out, and why
    ------------------------------------------

    - Qt's 'QV4::ExecutableCompilationUnit::TranslationDataIndex::
      ~TranslationDataIndex()': the destructor: Python removes its C++
      QV4::ExecutableCompilationUnit::TranslationDataIndex by it, and has no
      other use for it.

    What to expect
    --------------

    - The C++ QV4::ExecutableCompilationUnit::TranslationDataIndex is created
      at the first use, not by
      'QV4::ExecutableCompilationUnit::TranslationDataIndex(...)'.
    - A wrong argument is refused in Python, with 'DispatchException', and
      never reaches C++.
    - None is taken wherever Qt takes an object by its address, or text as C
      has it, and is passed on as nothing. Whether Qt can do with nothing
      there is as in C++.
    - A function giving a
      QV4::ExecutableCompilationUnit::TranslationDataIndex back gives a copy
      the ritual made for Python, in a new cute
      QV4::ExecutableCompilationUnit::TranslationDataIndex.
    """

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    #  Class Variables
    #  The class of Qt this class stands for.
    __qt_class__ = 'QV4::ExecutableCompilationUnit::TranslationDataIndex'

    #  Qt's '~QV4::ExecutableCompilationUnit::TranslationDataIndex()'. Naming
    #  it makes this a value class: Python owns every C++
    #  QV4::ExecutableCompilationUnit::TranslationDataIndex behind a cute
    #  one, and removes it by this ritual.
    __delete_ritual__ = (
        'ritual_ZN3QV425ExecutableCompilationUnit20TranslationDataIndexD1Ev')

    #  Fallback Variables

    #  Private Variables

    #  Public Variables
    #  The data members of Qt's
    #  QV4::ExecutableCompilationUnit::TranslationDataIndex, each read and
    #  written by rituals of its own. A member that is a value of a class is
    #  read in place: what reading it gives stands for the member itself, so
    #  a change made through it changes this object, as in C++. One that
    #  cannot be changed has no function writing it, and writing it is
    #  refused.
    index = Field()
    byId = Field()

    #  Virtual Variables

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @index.GET
    def _getIndex(self) -> int:
      """
      Reads Qt's data member 'uint
      QV4::ExecutableCompilationUnit::TranslationDataIndex::index'.
      """
      #  reads the data member uint
      #      QV4::ExecutableCompilationUnit::TranslationDataIndex::index
      return self.uglySide.call(
          'ritual_get_3QV425ExecutableCompilationUnit20TranslationDataIndex'
          '5index',
      )

    @byId.GET
    def _getById(self) -> bool:
      """
      Reads Qt's data member 'bool
      QV4::ExecutableCompilationUnit::TranslationDataIndex::byId'.
      """
      #  reads the data member bool
      #      QV4::ExecutableCompilationUnit::TranslationDataIndex::byId
      return self.uglySide.call(
          'ritual_get_3QV425ExecutableCompilationUnit20TranslationDataIndex'
          '4byId',
      )

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @index.SET
    def _setIndex(self, value: int) -> None:
      """
      Writes Qt's data member 'uint
      QV4::ExecutableCompilationUnit::TranslationDataIndex::index'. Anything
      but what the member holds is refused with 'TypeException'.
      """
      if not isinstance(value, int):
        raise TypeException('index', value, int)
      #  writes the data member uint
      #      QV4::ExecutableCompilationUnit::TranslationDataIndex::index
      self.uglySide.call(
          'ritual_set_3QV425ExecutableCompilationUnit20TranslationDataIndex'
          '5index',
          value,
      )

    @byId.SET
    def _setById(self, value: bool) -> None:
      """
      Writes Qt's data member 'bool
      QV4::ExecutableCompilationUnit::TranslationDataIndex::byId'. Anything
      but what the member holds is refused with 'TypeException'.
      """
      if not isinstance(value, bool):
        raise TypeException('byId', value, bool)
      #  writes the data member bool
      #      QV4::ExecutableCompilationUnit::TranslationDataIndex::byId
      self.uglySide.call(
          'ritual_set_3QV425ExecutableCompilationUnit20TranslationDataIndex'
          '4byId',
          value,
      )

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    def __copy__(self) -> TranslationDataIndex:
      """
      Gives a new QV4::ExecutableCompilationUnit::TranslationDataIndex made
      by Qt's copy constructor: a C++
      QV4::ExecutableCompilationUnit::TranslationDataIndex of its own, which
      Python owns, holding what this one holds.
      """
      return ExecutableCompilationUnit.TranslationDataIndex(self)

    def __deepcopy__(self, memo: dict) -> TranslationDataIndex:
      """As '__copy__': C++ copies a QV4::ExecutableCompilationUnit::TranslationDataIndex whole."""
      return ExecutableCompilationUnit.TranslationDataIndex(self)

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @overload()
    def __init__(self) -> None:
      """
      Notes what was given, for Qt's
      'QV4::ExecutableCompilationUnit::TranslationDataIndex::
      TranslationDataIndex()', which is called at the first use.

      Qt's own words:
      https://doc.qt.io/qt-6/qv4-executablecompilationunit-translationdataindex.html
      """
      #  QV4::ExecutableCompilationUnit::TranslationDataIndex::
      #      TranslationDataIndex()
      self._noteCreation(
          ExecutableCompilationUnit.TranslationDataIndex,
          lambda: Rituals.callFrom(
              'QtQml',
              'ritual_ZN3QV425ExecutableCompilationUnit20TranslationDataInd'
              'exC1Ev',
          ))

    @overload(THIS)
    def __init__(
        self,
        other: ExecutableCompilationUnit.TranslationDataIndex,
    ) -> None:
      """
      Notes what was given, for Qt's
      'QV4::ExecutableCompilationUnit::TranslationDataIndex::
      TranslationDataIndex(const
      QV4::ExecutableCompilationUnit::TranslationDataIndex &other)', which is
      called at the first use.

      Qt's own words:
      https://doc.qt.io/qt-6/qv4-executablecompilationunit-translationdataindex.html

      Parameters
      ----------

      other : ExecutableCompilationUnit.TranslationDataIndex
        Passed on as a value: Qt reads the C++
        QV4::ExecutableCompilationUnit::TranslationDataIndex, which stays
        Python's own.
      """
      #  QV4::ExecutableCompilationUnit::TranslationDataIndex::
      #      TranslationDataIndex(const
      #      QV4::ExecutableCompilationUnit::TranslationDataIndex &other)
      self._noteCreation(
          ExecutableCompilationUnit.TranslationDataIndex,
          lambda: Rituals.callFrom(
              'QtQml',
              'ritual_ZN3QV425ExecutableCompilationUnit20TranslationDataInd'
              'exC1ERKS1_',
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

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QV4::ExecutableCompilationUnit'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QV4::ExecutableCompilationUnit, each read and
  #  written by rituals of its own. A member that is a value of a class is
  #  read in place: what reading it gives stands for the member itself, so a
  #  change made through it changes this object, as in C++. One that cannot
  #  be changed has no function writing it, and writing it is refused.
  engine = Field()
  m_valueOrModule = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @engine.GET
  def _getEngine(self) -> Optional[QV4.ExecutionEngine]:
    """
    Reads Qt's data member 'QV4::ExecutionEngine *
    QV4::ExecutableCompilationUnit::engine'.
    """
    #  reads the data member ExecutionEngine *
    #      QV4::ExecutableCompilationUnit::engine
    address = self.uglySide.call(
        'ritual_get_3QV425ExecutableCompilationUnit6engine',
    )
    return QV4.ExecutionEngine._cuteAt(address)

  @m_valueOrModule.GET
  def _getM_valueOrModule(self) -> QV4.Value:
    """
    Reads Qt's data member 'QV4::Value
    QV4::ExecutableCompilationUnit::m_valueOrModule' in place: what it gives
    stands for the member itself, and a change made through it changes this
    QV4::ExecutableCompilationUnit. It keeps this object alive while it is
    held.
    """
    #  reads the data member Value
    #      QV4::ExecutableCompilationUnit::m_valueOrModule
    address = self.uglySide.call(
        'ritual_get_3QV425ExecutableCompilationUnit15m_valueOrModule',
    )
    return QV4.Value._cuteInside(address, self)

  def finalUrlString(self) -> str:
    """
    Calls Qt's 'QString QV4::ExecutableCompilationUnit::finalUrlString()
    const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qv4-executablecompilationunit.html#finalUrlString

    Returns
    -------

    str
      The text Qt gave back.
    """
    #  QString QV4::ExecutableCompilationUnit::finalUrlString() const
    return self.uglySide.call(
        'ritual_ZNK3QV425ExecutableCompilationUnit14finalUrlStringEv',
    )

  def fileName(self) -> str:
    """
    Calls Qt's 'QString QV4::ExecutableCompilationUnit::fileName() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qv4-executablecompilationunit.html#fileName

    Returns
    -------

    str
      The text Qt gave back.
    """
    #  QString QV4::ExecutableCompilationUnit::fileName() const
    return self.uglySide.call(
        'ritual_ZNK3QV425ExecutableCompilationUnit8fileNameEv',
    )

  def url(self) -> QUrl:
    """
    Calls Qt's 'QUrl QV4::ExecutableCompilationUnit::url() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qv4-executablecompilationunit.html#url

    Returns
    -------

    QUrl
      A new cute QUrl around the copy Qt gave back. Python owns it.
    """
    #  QUrl QV4::ExecutableCompilationUnit::url() const
    address = self.uglySide.call(
        'ritual_ZNK3QV425ExecutableCompilationUnit3urlEv',
    )
    from ..QtCore import QUrl
    return QUrl._cuteOwning(address)

  def finalUrl(self) -> QUrl:
    """
    Calls Qt's 'QUrl QV4::ExecutableCompilationUnit::finalUrl() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qv4-executablecompilationunit.html#finalUrl

    Returns
    -------

    QUrl
      A new cute QUrl around the copy Qt gave back. Python owns it.
    """
    #  QUrl QV4::ExecutableCompilationUnit::finalUrl() const
    address = self.uglySide.call(
        'ritual_ZNK3QV425ExecutableCompilationUnit8finalUrlEv',
    )
    from ..QtCore import QUrl
    return QUrl._cuteOwning(address)

  def rootPropertyCache(self) -> QQmlPropertyCache.ConstPtr:
    """
    Calls Qt's 'QQmlPropertyCache::ConstPtr
    QV4::ExecutableCompilationUnit::rootPropertyCache() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qv4-executablecompilationunit.html

    Returns
    -------

    QQmlPropertyCache.ConstPtr
      A new cute QQmlPropertyCache::ConstPtr around the copy Qt gave back.
      Python owns it.
    """
    #  QQmlPropertyCache::ConstPtr
    #      QV4::ExecutableCompilationUnit::rootPropertyCache() const
    address = self.uglySide.call(
        'ritual_ZNK3QV425ExecutableCompilationUnit17rootPropertyCacheEv',
    )
    return QQmlPropertyCache.ConstPtr._cuteOwning(address)

  @overload(int)
  def resolvedType(self, id: int) -> Optional[QV4.ResolvedTypeReference]:
    """
    Calls Qt's 'ResolvedTypeReference
    *QV4::ExecutableCompilationUnit::resolvedType(int id) const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qv4-executablecompilationunit.html#resolvedType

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
    #      *QV4::ExecutableCompilationUnit::resolvedType(int id) const
    address = self.uglySide.call(
        'ritual_ZNK3QV425ExecutableCompilationUnit12resolvedTypeEi', id,
    )
    return QV4.ResolvedTypeReference._cuteAt(address)

  @overload()
  @overload(str)
  def qmlTypeForComponent(self, inlineComponentName: str = '') -> QQmlType:
    """
    Calls Qt's 'QQmlType
    QV4::ExecutableCompilationUnit::qmlTypeForComponent(const QString
    &inlineComponentName) const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qv4-executablecompilationunit.html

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
    #  QQmlType QV4::ExecutableCompilationUnit::qmlTypeForComponent(const
    #      QString &inlineComponentName) const
    address = self.uglySide.call(
        'ritual_ZNK3QV425ExecutableCompilationUnit19qmlTypeForComponentERK7'
        'QString',
        inlineComponentName,
    )
    from . import QQmlType
    return QQmlType._cuteOwning(address)

  def metaType(self) -> QMetaType:
    """
    Calls Qt's 'QMetaType QV4::ExecutableCompilationUnit::metaType() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qv4-executablecompilationunit.html#metaType

    Returns
    -------

    QMetaType
      A new cute QMetaType around the copy Qt gave back. Python owns it.
    """
    #  QMetaType QV4::ExecutableCompilationUnit::metaType() const
    address = self.uglySide.call(
        'ritual_ZNK3QV425ExecutableCompilationUnit8metaTypeEv',
    )
    from ..QtCore import QMetaType
    return QMetaType._cuteOwning(address)

  @overload(str)
  def inlineComponentId(self, inlineComponentName: str) -> int:
    """
    Calls Qt's 'int QV4::ExecutableCompilationUnit::inlineComponentId(const
    QString &inlineComponentName) const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qv4-executablecompilationunit.html

    Parameters
    ----------

    inlineComponentName : str
      Passed on as it is: a QString is made of it for the call.
    """
    #  int QV4::ExecutableCompilationUnit::inlineComponentId(const QString
    #      &inlineComponentName) const
    return self.uglySide.call(
        'ritual_ZNK3QV425ExecutableCompilationUnit17inlineComponentIdERK7QS'
        'tring',
        inlineComponentName,
    )

  def nativeMethodsAcceptThisObjects(self) -> bool:
    """
    Calls Qt's 'bool
    QV4::ExecutableCompilationUnit::nativeMethodsAcceptThisObjects() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qv4-executablecompilationunit.html
    """
    #  bool QV4::ExecutableCompilationUnit::nativeMethodsAcceptThisObjects()
    #      const
    return self.uglySide.call(
        'ritual_ZNK3QV425ExecutableCompilationUnit30nativeMethodsAcceptThis'
        'ObjectsEv',
    )

  def ignoresFunctionSignature(self) -> bool:
    """
    Calls Qt's 'bool
    QV4::ExecutableCompilationUnit::ignoresFunctionSignature() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qv4-executablecompilationunit.html
    """
    #  bool QV4::ExecutableCompilationUnit::ignoresFunctionSignature() const
    return self.uglySide.call(
        'ritual_ZNK3QV425ExecutableCompilationUnit24ignoresFunctionSignatur'
        'eEv',
    )

  def valueTypesAreCopied(self) -> bool:
    """
    Calls Qt's 'bool QV4::ExecutableCompilationUnit::valueTypesAreCopied()
    const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qv4-executablecompilationunit.html
    """
    #  bool QV4::ExecutableCompilationUnit::valueTypesAreCopied() const
    return self.uglySide.call(
        'ritual_ZNK3QV425ExecutableCompilationUnit19valueTypesAreCopiedEv',
    )

  def valueTypesAreAddressable(self) -> bool:
    """
    Calls Qt's 'bool
    QV4::ExecutableCompilationUnit::valueTypesAreAddressable() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qv4-executablecompilationunit.html
    """
    #  bool QV4::ExecutableCompilationUnit::valueTypesAreAddressable() const
    return self.uglySide.call(
        'ritual_ZNK3QV425ExecutableCompilationUnit24valueTypesAreAddressabl'
        'eEv',
    )

  def valueTypesAreAssertable(self) -> bool:
    """
    Calls Qt's 'bool
    QV4::ExecutableCompilationUnit::valueTypesAreAssertable() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qv4-executablecompilationunit.html
    """
    #  bool QV4::ExecutableCompilationUnit::valueTypesAreAssertable() const
    return self.uglySide.call(
        'ritual_ZNK3QV425ExecutableCompilationUnit23valueTypesAreAssertable'
        'Ev',
    )

  def componentsAreBound(self) -> bool:
    """
    Calls Qt's 'bool QV4::ExecutableCompilationUnit::componentsAreBound()
    const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qv4-executablecompilationunit.html
    """
    #  bool QV4::ExecutableCompilationUnit::componentsAreBound() const
    return self.uglySide.call(
        'ritual_ZNK3QV425ExecutableCompilationUnit18componentsAreBoundEv',
    )

  def isESModule(self) -> bool:
    """
    Calls Qt's 'bool QV4::ExecutableCompilationUnit::isESModule() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qv4-executablecompilationunit.html#isESModule
    """
    #  bool QV4::ExecutableCompilationUnit::isESModule() const
    return self.uglySide.call(
        'ritual_ZNK3QV425ExecutableCompilationUnit10isESModuleEv',
    )

  def objectCount(self) -> int:
    """
    Calls Qt's 'int QV4::ExecutableCompilationUnit::objectCount() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qv4-executablecompilationunit.html#objectCount
    """
    #  int QV4::ExecutableCompilationUnit::objectCount() const
    return self.uglySide.call(
        'ritual_ZNK3QV425ExecutableCompilationUnit11objectCountEv',
    )

  @overload(int)
  def resolvedIndex(self, index: int) -> int:
    """
    Calls Qt's 'int QV4::ExecutableCompilationUnit::resolvedIndex(int index)
    const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qv4-executablecompilationunit.html#resolvedIndex

    Parameters
    ----------

    index : int
      Passed on as it is.
    """
    #  int QV4::ExecutableCompilationUnit::resolvedIndex(int index) const
    return self.uglySide.call(
        'ritual_ZNK3QV425ExecutableCompilationUnit13resolvedIndexEi', index,
    )

  @overload(int)
  def implicitComponentForObject(self, index: int) -> int:
    """
    Calls Qt's 'int
    QV4::ExecutableCompilationUnit::implicitComponentForObject(int index)
    const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qv4-executablecompilationunit.html

    Parameters
    ----------

    index : int
      Passed on as it is.
    """
    #  int QV4::ExecutableCompilationUnit::implicitComponentForObject(int
    #      index) const
    return self.uglySide.call(
        'ritual_ZNK3QV425ExecutableCompilationUnit26implicitComponentForObj'
        'ectEi',
        index,
    )

  @overload(int)
  def objectAt(self, index: int) -> Optional[int]:
    """
    Calls Qt's 'const CompiledObject
    *QV4::ExecutableCompilationUnit::objectAt(int index) const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qv4-executablecompilationunit.html#objectAt

    Parameters
    ----------

    index : int
      Passed on as it is.

    Returns
    -------

    Optional[int]
      The address Qt gave back, a 'const
      QV4::ExecutableCompilationUnit::CompiledObject *', as a number; None
      when Qt gave back no address.
    """
    #  const CompiledObject *QV4::ExecutableCompilationUnit::objectAt(int
    #      index) const
    return self.uglySide.call(
        'ritual_ZNK3QV425ExecutableCompilationUnit8objectAtEi', index,
    )

  @overload(int)
  def templateObjectAt(self, index: int) -> Optional[QV4.Heap.Object]:
    """
    Calls Qt's 'Heap::Object
    *QV4::ExecutableCompilationUnit::templateObjectAt(int index) const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qv4-executablecompilationunit.html

    Parameters
    ----------

    index : int
      Passed on as it is.

    Returns
    -------

    Optional[QV4.Heap.Object]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  Heap::Object *QV4::ExecutableCompilationUnit::templateObjectAt(int
    #      index) const
    address = self.uglySide.call(
        'ritual_ZNK3QV425ExecutableCompilationUnit16templateObjectAtEi',
        index,
    )
    return QV4.Heap.Object._cuteAt(address)

  @overload(WAIT['QV4.String'])
  @overload(NoneType)
  def resolveExport(
      self,
      exportName: Optional[QV4.String],
  ) -> Optional[QV4.Value]:
    """
    Calls Qt's 'const Value
    *QV4::ExecutableCompilationUnit::resolveExport(QV4::String *exportName)
    const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qv4-executablecompilationunit.html#resolveExport

    Parameters
    ----------

    exportName : Optional[QV4.String]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    Returns
    -------

    Optional[QV4.Value]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  const Value *QV4::ExecutableCompilationUnit::resolveExport(QV4::String
    #      *exportName) const
    address = self.uglySide.call(
        'ritual_ZNK3QV425ExecutableCompilationUnit13resolveExportEPNS_6Stri'
        'ngE',
        self._addressOf(exportName),
    )
    return QV4.Value._cuteAt(address)

  def exportedNames(self) -> QStringList:
    """
    Calls Qt's 'QStringList QV4::ExecutableCompilationUnit::exportedNames()
    const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qv4-executablecompilationunit.html#exportedNames

    Returns
    -------

    QStringList
      A new cute list around the copy Qt gave back. Python owns it.
    """
    #  QStringList QV4::ExecutableCompilationUnit::exportedNames() const
    address = self.uglySide.call(
        'ritual_ZNK3QV425ExecutableCompilationUnit13exportedNamesEv',
    )
    return QStringList._cuteOwning(address)

  @overload(WAIT['QV4.CompiledData.Binding'])
  @overload(NoneType)
  def bindingValueAsString(
      self,
      binding: Optional[QV4.CompiledData.Binding],
  ) -> str:
    """
    Calls Qt's 'QString
    QV4::ExecutableCompilationUnit::bindingValueAsString(const
    CompiledData::Binding *binding) const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qv4-executablecompilationunit.html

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
    #  QString QV4::ExecutableCompilationUnit::bindingValueAsString(const
    #      CompiledData::Binding *binding) const
    return self.uglySide.call(
        'ritual_ZNK3QV425ExecutableCompilationUnit20bindingValueAsStringEPK'
        'NS_12CompiledData7BindingE',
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
    QV4::ExecutableCompilationUnit::bindingValueAsNumber(const
    CompiledData::Binding *binding) const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qv4-executablecompilationunit.html

    Parameters
    ----------

    binding : Optional[QV4.CompiledData.Binding]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  double QV4::ExecutableCompilationUnit::bindingValueAsNumber(const
    #      CompiledData::Binding *binding) const
    return self.uglySide.call(
        'ritual_ZNK3QV425ExecutableCompilationUnit20bindingValueAsNumberEPK'
        'NS_12CompiledData7BindingE',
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
    QV4::ExecutableCompilationUnit::bindingValueAsScriptString(const
    CompiledData::Binding *binding) const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qv4-executablecompilationunit.html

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
    #      QV4::ExecutableCompilationUnit::bindingValueAsScriptString(const
    #      CompiledData::Binding *binding) const
    return self.uglySide.call(
        'ritual_ZNK3QV425ExecutableCompilationUnit26bindingValueAsScriptStr'
        'ingEPKNS_12CompiledData7BindingE',
        self._addressOf(binding),
    )

  @overload(TranslationDataIndex)
  def translateFrom(self, index: TranslationDataIndex) -> str:
    """
    Calls Qt's 'QString
    QV4::ExecutableCompilationUnit::translateFrom(TranslationDataIndex index)
    const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qv4-executablecompilationunit.html#translateFrom

    Parameters
    ----------

    index : TranslationDataIndex
      Passed on as a value: Qt reads the C++
      QV4::ExecutableCompilationUnit::TranslationDataIndex, which stays
      Python's own.

    Returns
    -------

    str
      The text Qt gave back.
    """
    #  QString
    #      QV4::ExecutableCompilationUnit::translateFrom(TranslationDataIndex
    #      index) const
    return self.uglySide.call(
        'ritual_ZNK3QV425ExecutableCompilationUnit13translateFromENS0_20Tra'
        'nslationDataIndexE',
        self._valueOf(index),
    )

  def module(self) -> Optional[QV4.Heap.Module]:
    """
    Calls Qt's 'Heap::Module *QV4::ExecutableCompilationUnit::module()
    const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qv4-executablecompilationunit.html#module

    Returns
    -------

    Optional[QV4.Heap.Module]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  Heap::Module *QV4::ExecutableCompilationUnit::module() const
    address = self.uglySide.call(
        'ritual_ZNK3QV425ExecutableCompilationUnit6moduleEv',
    )
    return QV4.Heap.Module._cuteAt(address)

  def value(self) -> int:
    """
    Calls Qt's 'ReturnedValue QV4::ExecutableCompilationUnit::value() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qv4-executablecompilationunit.html#value
    """
    #  ReturnedValue QV4::ExecutableCompilationUnit::value() const
    return self.uglySide.call(
        'ritual_ZNK3QV425ExecutableCompilationUnit5valueEv',
    )

  def unitData(self) -> Optional[QV4.CompiledData.Unit]:
    """
    Calls Qt's 'const CompiledData::Unit
    *QV4::ExecutableCompilationUnit::unitData() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qv4-executablecompilationunit.html#unitData

    Returns
    -------

    Optional[QV4.CompiledData.Unit]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  const CompiledData::Unit *QV4::ExecutableCompilationUnit::unitData()
    #      const
    address = self.uglySide.call(
        'ritual_ZNK3QV425ExecutableCompilationUnit8unitDataEv',
    )
    return QV4.CompiledData.Unit._cuteAt(address)

  @overload(int)
  def stringAt(self, index: int) -> str:
    """
    Calls Qt's 'QString QV4::ExecutableCompilationUnit::stringAt(uint index)
    const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qv4-executablecompilationunit.html#stringAt

    Parameters
    ----------

    index : int
      Passed on as it is.

    Returns
    -------

    str
      The text Qt gave back.
    """
    #  QString QV4::ExecutableCompilationUnit::stringAt(uint index) const
    return self.uglySide.call(
        'ritual_ZNK3QV425ExecutableCompilationUnit8stringAtEj', index,
    )

  def dependentScriptsPtr(self) -> Optional[int]:
    """
    Calls Qt's 'const QList<QQmlRefPointer<QQmlScriptData>>
    *QV4::ExecutableCompilationUnit::dependentScriptsPtr() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qv4-executablecompilationunit.html

    Returns
    -------

    Optional[int]
      The address Qt gave back, a 'const
      QList<QQmlRefPointer<QQmlScriptData>> *', as a number; None when Qt
      gave back no address.
    """
    #  const QList<QQmlRefPointer<QQmlScriptData>>
    #      *QV4::ExecutableCompilationUnit::dependentScriptsPtr() const
    return self.uglySide.call(
        'ritual_ZNK3QV425ExecutableCompilationUnit19dependentScriptsPtrEv',
    )

  @overload(int)
  def bindingPropertyDataPerObjectAt(
      self,
      objectIndex: int,
  ) -> Optional[int]:
    """
    Calls Qt's 'const CompiledData::BindingPropertyData
    *QV4::ExecutableCompilationUnit::bindingPropertyDataPerObjectAt(qsizetype
    objectIndex) const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qv4-executablecompilationunit.html

    Parameters
    ----------

    objectIndex : int
      Passed on as it is.

    Returns
    -------

    Optional[int]
      The address Qt gave back, a 'const
      QV4::CompiledData::BindingPropertyData *', as a number; None when Qt
      gave back no address.
    """
    #  const CompiledData::BindingPropertyData
    #      *QV4::ExecutableCompilationUnit::bindingPropertyDataPerObjectAt(
    #      qsizetype objectIndex) const
    return self.uglySide.call(
        'ritual_ZNK3QV425ExecutableCompilationUnit30bindingPropertyDataPerO'
        'bjectAtEx',
        objectIndex,
    )

  def totalStringCount(self) -> int:
    """
    Calls Qt's 'quint32 QV4::ExecutableCompilationUnit::totalStringCount()
    const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qv4-executablecompilationunit.html
    """
    #  quint32 QV4::ExecutableCompilationUnit::totalStringCount() const
    return self.uglySide.call(
        'ritual_ZNK3QV425ExecutableCompilationUnit16totalStringCountEv',
    )

  @overload(WAIT['QV4.String'], int)
  @overload(WAIT['QV4.String'], NoneType)
  @overload(NoneType, int)
  @overload(NoneType, NoneType)
  def resolveExportRecursively(
      self,
      exportName: Optional[QV4.String],
      resolveSet: Optional[int],
  ) -> Optional[QV4.Value]:
    """
    Calls Qt's 'const Value
    *QV4::ExecutableCompilationUnit::resolveExportRecursively(QV4::String
    *exportName, QList<ResolveSetEntry> *resolveSet) const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qv4-executablecompilationunit.html

    Parameters
    ----------

    exportName : Optional[QV4.String]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    resolveSet : Optional[int]
      The address of a
      'QList<QV4::ExecutableCompilationUnit::ResolveSetEntry>', which no cute
      class stands for, as a number: an int, passed on as it is. None is
      passed on as no address.

    Returns
    -------

    Optional[QV4.Value]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  const Value
    #      *QV4::ExecutableCompilationUnit::resolveExportRecursively(QV4::
    #      String *exportName, QList<ResolveSetEntry> *resolveSet) const
    address = self.uglySide.call(
        'ritual_ZNK3QV425ExecutableCompilationUnit24resolveExportRecursivel'
        'yEPNS_6StringEP5QListINS0_15ResolveSetEntryEE',
        self._addressOf(exportName), resolveSet,
    )
    return QV4.Value._cuteAt(address)

  @overload(int)
  def urlAt(self, index: int) -> QUrl:
    """
    Calls Qt's 'QUrl QV4::ExecutableCompilationUnit::urlAt(int index) const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qv4-executablecompilationunit.html#urlAt

    Parameters
    ----------

    index : int
      Passed on as it is.

    Returns
    -------

    QUrl
      A new cute QUrl around the copy Qt gave back. Python owns it.
    """
    #  QUrl QV4::ExecutableCompilationUnit::urlAt(int index) const
    address = self.uglySide.call(
        'ritual_ZNK3QV425ExecutableCompilationUnit5urlAtEi', index,
    )
    from ..QtCore import QUrl
    return QUrl._cuteOwning(address)

  @overload(WAIT['QV4.CompiledData.ExportEntry'], int, WAIT['QV4.String'])
  @overload(WAIT['QV4.CompiledData.ExportEntry'], int, NoneType)
  @overload(NoneType, int, WAIT['QV4.String'])
  @overload(NoneType, int, NoneType)
  def lookupNameInExportTable(
      self,
      firstExportEntry: Optional[QV4.CompiledData.ExportEntry],
      tableSize: int,
      name: Optional[QV4.String],
  ) -> Optional[QV4.CompiledData.ExportEntry]:
    """
    Calls Qt's 'const CompiledData::ExportEntry
    *QV4::ExecutableCompilationUnit::lookupNameInExportTable(const
    CompiledData::ExportEntry *firstExportEntry, int tableSize, QV4::String
    *name) const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qv4-executablecompilationunit.html

    Parameters
    ----------

    firstExportEntry : Optional[QV4.CompiledData.ExportEntry]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    tableSize : int
      Passed on as it is.

    name : Optional[QV4.String]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    Returns
    -------

    Optional[QV4.CompiledData.ExportEntry]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  const CompiledData::ExportEntry
    #      *QV4::ExecutableCompilationUnit::lookupNameInExportTable(const
    #      CompiledData::ExportEntry *firstExportEntry, int tableSize,
    #      QV4::String *name) const
    address = self.uglySide.call(
        'ritual_ZNK3QV425ExecutableCompilationUnit23lookupNameInExportTable'
        'EPKNS_12CompiledData11ExportEntryEiPNS_6StringE',
        self._addressOf(firstExportEntry), tableSize, self._addressOf(name),
    )
    return QV4.CompiledData.ExportEntry._cuteAt(address)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @engine.SET
  def _setEngine(self, value: QV4.ExecutionEngine) -> None:
    """
    Writes Qt's data member 'QV4::ExecutionEngine *
    QV4::ExecutableCompilationUnit::engine'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    if not isinstance(value, (QV4.ExecutionEngine, NoneType)):
      raise TypeException('engine', value, QV4.ExecutionEngine, NoneType)
    #  writes the data member ExecutionEngine *
    #      QV4::ExecutableCompilationUnit::engine
    self.uglySide.call(
        'ritual_set_3QV425ExecutableCompilationUnit6engine',
        self._addressOf(value),
    )

  @m_valueOrModule.SET
  def _setM_valueOrModule(self, value: QV4.Value) -> None:
    """
    Writes Qt's data member 'QV4::Value
    QV4::ExecutableCompilationUnit::m_valueOrModule'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, QV4.Value):
      raise TypeException('m_valueOrModule', value, QV4.Value)
    #  writes the data member Value
    #      QV4::ExecutableCompilationUnit::m_valueOrModule
    self.uglySide.call(
        'ritual_set_3QV425ExecutableCompilationUnit15m_valueOrModule',
        self._valueOf(value),
    )

  @overload(WAIT['QV4.Heap.Module'])
  @overload(NoneType)
  def setModule(self, module: Optional[QV4.Heap.Module]) -> None:
    """
    Calls Qt's 'void QV4::ExecutableCompilationUnit::setModule(Heap::Module
    *module)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qv4-executablecompilationunit.html#setModule

    Parameters
    ----------

    module : Optional[QV4.Heap.Module]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QV4::ExecutableCompilationUnit::setModule(Heap::Module *module)
    self.uglySide.call(
        'ritual_ZN3QV425ExecutableCompilationUnit9setModuleEPNS_4Heap6Modul'
        'eE',
        self._addressOf(module),
    )

  @overload(WAIT['QV4.Value'])
  def setValue(self, value: QV4.Value) -> None:
    """
    Calls Qt's 'void QV4::ExecutableCompilationUnit::setValue(const
    QV4::Value &value)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qv4-executablecompilationunit.html#setValue

    Parameters
    ----------

    value : QV4.Value
      Passed on as a value: Qt reads the C++ QV4::Value, which stays Python's
      own.
    """
    #  void QV4::ExecutableCompilationUnit::setValue(const QV4::Value &value)
    self.uglySide.call(
        'ritual_ZN3QV425ExecutableCompilationUnit8setValueERKNS_5ValueE',
        self._valueOf(value),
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
  def __init__(self) -> None:
    """
    Notes what was given, for Qt's
    'QV4::ExecutableCompilationUnit::ExecutableCompilationUnit()', which is
    called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qv4-executablecompilationunit.html
    """
    #  QV4::ExecutableCompilationUnit::ExecutableCompilationUnit()
    self._noteCreation(ExecutableCompilationUnit, lambda: Rituals.callFrom(
        'QtQml', 'ritual_ZN3QV425ExecutableCompilationUnitC1Ev',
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

  def propertyCachesPtr(self) -> Optional[QQmlPropertyCacheVector]:
    """
    Calls Qt's 'QQmlPropertyCacheVector
    *QV4::ExecutableCompilationUnit::propertyCachesPtr()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qv4-executablecompilationunit.html

    Returns
    -------

    Optional[QQmlPropertyCacheVector]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QQmlPropertyCacheVector
    #      *QV4::ExecutableCompilationUnit::propertyCachesPtr()
    address = self.uglySide.call(
        'ritual_ZN3QV425ExecutableCompilationUnit17propertyCachesPtrEv',
    )
    from . import QQmlPropertyCacheVector
    return QQmlPropertyCacheVector._cuteAt(address)

  @overload(int)
  def namedObjectsPerComponent(
      self,
      componentObjectIndex: int,
  ) -> QV4.IdentifierHash:
    """
    Calls Qt's 'IdentifierHash
    QV4::ExecutableCompilationUnit::namedObjectsPerComponent(int
    componentObjectIndex)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qv4-executablecompilationunit.html

    Parameters
    ----------

    componentObjectIndex : int
      Passed on as it is.

    Returns
    -------

    QV4.IdentifierHash
      A new cute QV4::IdentifierHash around the copy Qt gave back. Python
      owns it.
    """
    #  IdentifierHash
    #      QV4::ExecutableCompilationUnit::namedObjectsPerComponent(int
    #      componentObjectIndex)
    address = self.uglySide.call(
        'ritual_ZN3QV425ExecutableCompilationUnit24namedObjectsPerComponent'
        'Ei',
        componentObjectIndex,
    )
    return QV4.IdentifierHash._cuteOwning(address)

  def instantiate(self) -> Optional[QV4.Heap.Module]:
    """
    Calls Qt's 'Heap::Module *QV4::ExecutableCompilationUnit::instantiate()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qv4-executablecompilationunit.html#instantiate

    Returns
    -------

    Optional[QV4.Heap.Module]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  Heap::Module *QV4::ExecutableCompilationUnit::instantiate()
    address = self.uglySide.call(
        'ritual_ZN3QV425ExecutableCompilationUnit11instantiateEv',
    )
    return QV4.Heap.Module._cuteAt(address)

  def evaluate(self) -> None:
    """
    Calls Qt's 'void QV4::ExecutableCompilationUnit::evaluate()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qv4-executablecompilationunit.html#evaluate
    """
    #  void QV4::ExecutableCompilationUnit::evaluate()
    self.uglySide.call('ritual_ZN3QV425ExecutableCompilationUnit8evaluateEv')

  def evaluateModuleRequests(self) -> None:
    """
    Calls Qt's 'void
    QV4::ExecutableCompilationUnit::evaluateModuleRequests()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qv4-executablecompilationunit.html
    """
    #  void QV4::ExecutableCompilationUnit::evaluateModuleRequests()
    self.uglySide.call(
        'ritual_ZN3QV425ExecutableCompilationUnit22evaluateModuleRequestsEv',
    )

  @overload(WAIT['QV4.MarkStack'])
  @overload(NoneType)
  def mark(self, markStack: Optional[QV4.MarkStack]) -> None:
    """
    Calls Qt's 'void QV4::ExecutableCompilationUnit::mark(MarkStack
    *markStack) const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qv4-executablecompilationunit.html#mark

    Parameters
    ----------

    markStack : Optional[QV4.MarkStack]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QV4::ExecutableCompilationUnit::mark(MarkStack *markStack) const
    self.uglySide.call(
        'ritual_ZNK3QV425ExecutableCompilationUnit4markEPNS_9MarkStackE',
        self._addressOf(markStack),
    )

  @overload(WAIT['QV4.MarkStack'])
  @overload(NoneType)
  def markObjects(self, markStack: Optional[QV4.MarkStack]) -> None:
    """
    Calls Qt's 'void QV4::ExecutableCompilationUnit::markObjects(MarkStack
    *markStack) const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qv4-executablecompilationunit.html#markObjects

    Parameters
    ----------

    markStack : Optional[QV4.MarkStack]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QV4::ExecutableCompilationUnit::markObjects(MarkStack *markStack)
    #      const
    self.uglySide.call(
        'ritual_ZNK3QV425ExecutableCompilationUnit11markObjectsEPNS_9MarkSt'
        'ackE',
        self._addressOf(markStack),
    )

  def rootFunction(self) -> Optional[QV4.Function]:
    """
    Calls Qt's 'QV4::Function
    *QV4::ExecutableCompilationUnit::rootFunction()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qv4-executablecompilationunit.html#rootFunction

    Returns
    -------

    Optional[QV4.Function]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QV4::Function *QV4::ExecutableCompilationUnit::rootFunction()
    address = self.uglySide.call(
        'ritual_ZN3QV425ExecutableCompilationUnit12rootFunctionEv',
    )
    return QV4.Function._cuteAt(address)

  def populate(self) -> None:
    """
    Calls Qt's 'void QV4::ExecutableCompilationUnit::populate()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qv4-executablecompilationunit.html#populate
    """
    #  void QV4::ExecutableCompilationUnit::populate()
    self.uglySide.call('ritual_ZN3QV425ExecutableCompilationUnit8populateEv')

  def clear(self) -> None:
    """
    Calls Qt's 'void QV4::ExecutableCompilationUnit::clear()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qv4-executablecompilationunit.html#clear
    """
    #  void QV4::ExecutableCompilationUnit::clear()
    self.uglySide.call('ritual_ZN3QV425ExecutableCompilationUnit5clearEv')

  @overload(int)
  def createNamedObjectsPerComponent(
      self,
      componentObjectIndex: int,
  ) -> QV4.IdentifierHash:
    """
    Calls Qt's 'IdentifierHash
    QV4::ExecutableCompilationUnit::createNamedObjectsPerComponent(int
    componentObjectIndex)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qv4-executablecompilationunit.html

    Parameters
    ----------

    componentObjectIndex : int
      Passed on as it is.

    Returns
    -------

    QV4.IdentifierHash
      A new cute QV4::IdentifierHash around the copy Qt gave back. Python
      owns it.
    """
    #  IdentifierHash
    #      QV4::ExecutableCompilationUnit::createNamedObjectsPerComponent(int
    #      componentObjectIndex)
    address = self.uglySide.call(
        'ritual_ZN3QV425ExecutableCompilationUnit30createNamedObjectsPerCom'
        'ponentEi',
        componentObjectIndex,
    )
    return QV4.IdentifierHash._cuteOwning(address)

  @overload(int, object)
  @overload(NoneType, object)
  @overload(int, object, bool)
  @overload(NoneType, object, bool)
  def getExportedNamesRecursively(
      self,
      names: Optional[int],
      exportNameSet: object,
      includeDefaultExport: bool = True,
  ) -> None:
    """
    Calls Qt's 'void
    QV4::ExecutableCompilationUnit::getExportedNamesRecursively(QStringList
    *names, QList<const ExecutableCompilationUnit *> *exportNameSet, bool
    includeDefaultExport) const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qv4-executablecompilationunit.html

    Parameters
    ----------

    names : Optional[int]
      The address of a 'QStringList', which no cute class stands for, as a
      number: an int, passed on as it is. None is passed on as no address.

    exportNameSet : object
      Memory Qt writes: a writable object with the buffer protocol, as a
      bytearray, a writable memoryview or an array.array, as large as Qt
      needs: Python cannot know how much Qt writes there. Qt is handed where
      it begins. An int is taken as an address and passed on as it is, and
      None as no address.

    includeDefaultExport : bool
      Passed on as it is. May be left out, as in Qt: it is then True.
    """
    #  void QV4::ExecutableCompilationUnit::getExportedNamesRecursively(
    #      QStringList *names, QList<const ExecutableCompilationUnit *>
    #      *exportNameSet, bool includeDefaultExport) const
    exportNameSet = self._memoryOf(exportNameSet, ctypes.c_void_p, True)
    self.uglySide.call(
        'ritual_ZNK3QV425ExecutableCompilationUnit27getExportedNamesRecursi'
        'velyEP5QListI7QStringEPS1_IPKS0_Eb',
        names, exportNameSet[0], includeDefaultExport,
    )

  @staticmethod
  def baseCompilationUnit(*__, **_) -> Never:
    """
    Qt's 'const QQmlRefPointer<QV4::CompiledData::CompilationUnit>
    &QV4::ExecutableCompilationUnit::baseCompilationUnit() const': gives
    'QQmlRefPointer<QV4::CompiledData::CompilationUnit>', which has no cute
    class yet.
    """
    raise NotImplementedError(
        "'QV4.ExecutableCompilationUnit.baseCompilationUnit' has no cute "
        "function yet. Qt's 'const "
        "QQmlRefPointer<QV4::CompiledData::CompilationUnit> "
        "&QV4::ExecutableCompilationUnit::baseCompilationUnit() const': "
        "gives 'QQmlRefPointer<QV4::CompiledData::CompilationUnit>', which "
        "has no cute class yet.")

  @staticmethod
  def create(*__, **_) -> Never:
    """
    Qt's 'QQmlRefPointer<ExecutableCompilationUnit>
    QV4::ExecutableCompilationUnit::create(QQmlRefPointer<CompiledData::
    CompilationUnit> &&compilationUnit, ExecutionEngine *engine)': takes a
    type Python has no way to hand over yet.
    """
    raise NotImplementedError(
        "'QV4.ExecutableCompilationUnit.create' has no cute function yet. "
        "Qt's 'QQmlRefPointer<ExecutableCompilationUnit> "
        "QV4::ExecutableCompilationUnit::create(QQmlRefPointer<CompiledData:"
        ":CompilationUnit> &&compilationUnit, ExecutionEngine *engine)': "
        "takes a type Python has no way to hand over yet.")

  @staticmethod
  def dependentModule(*__, **_) -> Never:
    """
    Qt's 'QV4::ExecutableCompilationUnit::dependentModule': a template: a
    pattern and no single function.
    """
    raise NotImplementedError(
        "'QV4.ExecutableCompilationUnit.dependentModule' has no cute "
        "function yet. Qt's "
        "'QV4::ExecutableCompilationUnit::dependentModule': a template: a "
        "pattern and no single function.")

  @staticmethod
  def typeNameCache(*__, **_) -> Never:
    """
    Qt's 'QQmlRefPointer<QQmlTypeNameCache>
    QV4::ExecutableCompilationUnit::typeNameCache() const': gives a type
    Python has no way to take yet.
    """
    raise NotImplementedError(
        "'QV4.ExecutableCompilationUnit.typeNameCache' has no cute function "
        "yet. Qt's 'QQmlRefPointer<QQmlTypeNameCache> "
        "QV4::ExecutableCompilationUnit::typeNameCache() const': gives a "
        "type Python has no way to take yet.")
