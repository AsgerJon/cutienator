"""
QQmlTypeData binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtQml/6.12.0/QtQml/private/qqmltypedata_p.h, Qt 6.12.0. Changes made here
#  are lost.
#
#  Qt means QQmlTypeData to be private: it declares the class in a header it
#  calls private. cutienator does not care. Qt hands objects of the class out
#  all the same, and a class we are handed is a class we have.
from __future__ import annotations

import ctypes
from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.waitaminute import TypeException

from ..cute import CuteMixin, MetaCute, WAIT
from ..occult import Rituals
from ..QtCore import QList, QSet
from . import QQmlDataBlob, QQmlNotifyingBlob, QQmlPrivate, QQmlType, QV4

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Never, Optional, Tuple

  from ..QtCore import QByteArray, QTypeRevision
  from . import QQmlError
else:
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  QTypeRevision = WAIT['QTypeRevision']

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class QQmlTypeData(QQmlNotifyingBlob):
  """
  The cute side of Qt's QQmlTypeData: a plain Python object standing in front
  of one C++ QQmlTypeData.

  It is built on the cute 'QQmlNotifyingBlob', as Qt's QQmlTypeData is built
  on Qt's QQmlNotifyingBlob, and has everything that class has.

  What exists
  -----------

  Every function of Qt's QQmlTypeData that has a ritual and that Python can
  call so far, 23 names in all: 'tr', 'compilationUnit', 'qmlType',
  'typeClassName', 'backupSourceCode', 'done', 'dataReceived',
  'initializeFromCachedUnit', 'allDependenciesDone', 'stringAt',
  'tryLoadFromDiskCache', 'loadFromSource', 'continueLoadFromIR',
  'resolveTypes', 'buildTypeResolutionCaches', 'resolveType',
  'loadImplicitImport', 'checkScripts', 'checkDependencies', 'createError',
  'checkCompositeSingletons', 'createQQmlType', 'rebuildFromSource'. None can
  be made from Python: one comes out of a function of another class that
  gives one back. The data members of Qt's QQmlTypeData that Python can read
  are attributes, 9 in all: 'm_backupSourceCode', 'm_typeReferences',
  'm_scripts', 'm_namespaces', 'm_compositeSingletons', 'm_typesResolved',
  'm_qmlType', 'm_typeClassName', 'm_implicitImportLoaded'; see the section
  'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QQmlTypeData::~QQmlTypeData()': the destructor: Python never
    removes a C++ QQmlTypeData.
  - Qt's 'bool QQmlTypeData::loadFromDiskCache(const
    QQmlRefPointer<QV4::CompiledData::CompilationUnit> &unit)': names
    'QQmlRefPointer<QV4::CompiledData::CompilationUnit>', which has no cute
    class yet.
  - Qt's 'void QQmlTypeData::restoreIR(const
    QQmlRefPointer<QV4::CompiledData::CompilationUnit> &unit)': names
    'QQmlRefPointer<QV4::CompiledData::CompilationUnit>', which has no cute
    class yet.
  - Qt's 'void QQmlTypeData::scriptImported(const
    QQmlRefPointer<QQmlScriptBlob> &blob, const QV4::CompiledData::Location
    &location, const QString &nameSpace, const QString &qualifier)': names
    'QQmlRefPointer<QQmlScriptBlob>', which has no cute class yet.

  What has no ritual
  ------------------

  4 of the 32 functions Qt declares: 3 leans on 'invalidOverride()', which
  Qt's source does not mark for use from outside Qt and has no code for that
  could be taken; 1 a template.

  What to expect
  --------------

  - The C++ QQmlTypeData is created at the first use, not by
    'QQmlTypeData(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++ QQmlTypeData.
  - Each name of Qt's QQmlTypeData that has no cute function yet, '__init__',
    'compile', 'createTypeAndPropertyCaches', 'loadFromDiskCache',
    'restoreIR', holds a function that raises 'NotImplementedError', and its
    docstring says why.
  """

  #  The classes Qt writes inside QQmlTypeData, each a class in here as in
  #  C++.

  class ScriptReference(CuteMixin, metaclass=MetaCute):
    """
    The cute side of Qt's QQmlTypeData::ScriptReference: a plain Python
    object standing in front of one C++ QQmlTypeData::ScriptReference.

    C++ hands a QQmlTypeData::ScriptReference around as a copy, so every C++
    QQmlTypeData::ScriptReference behind a cute one is Python's own: it is
    removed, by the ritual named in '__delete_ritual__', when the cute object
    goes.

    What exists
    -----------

    No function of Qt's QQmlTypeData::ScriptReference yet. It can be made
    from Python, in 2 ways; see '__init__'. The data members of Qt's
    QQmlTypeData::ScriptReference that Python can read are attributes, 2 in
    all: 'qualifier', 'location'; see the section 'NAMESPACE'.

    What has a ritual and is left out, and why
    ------------------------------------------

    - Qt's 'QQmlTypeData::ScriptReference::~ScriptReference()': the
      destructor: Python removes its C++ QQmlTypeData::ScriptReference by it,
      and has no other use for it.

    What to expect
    --------------

    - The C++ QQmlTypeData::ScriptReference is created at the first use, not
      by 'QQmlTypeData::ScriptReference(...)'.
    - A wrong argument is refused in Python, with 'DispatchException', and
      never reaches C++.
    - None is taken wherever Qt takes an object by its address, or text as C
      has it, and is passed on as nothing. Whether Qt can do with nothing
      there is as in C++.
    - A function giving a QQmlTypeData::ScriptReference back gives a copy the
      ritual made for Python, in a new cute QQmlTypeData::ScriptReference.
    """

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    #  Class Variables
    #  The class of Qt this class stands for.
    __qt_class__ = 'QQmlTypeData::ScriptReference'

    #  Qt's '~QQmlTypeData::ScriptReference()'. Naming it makes this a value
    #  class: Python owns every C++ QQmlTypeData::ScriptReference behind a
    #  cute one, and removes it by this ritual.
    __delete_ritual__ = 'ritual_ZN12QQmlTypeData15ScriptReferenceD1Ev'

    #  Fallback Variables

    #  Private Variables

    #  Public Variables
    #  The data members of Qt's QQmlTypeData::ScriptReference, each read and
    #  written by rituals of its own. A member that is a value of a class is
    #  read in place: what reading it gives stands for the member itself, so
    #  a change made through it changes this object, as in C++. One that
    #  cannot be changed has no function writing it, and writing it is
    #  refused.
    qualifier = Field()
    location = Field()

    #  Virtual Variables

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @qualifier.GET
    def _getQualifier(self) -> str:
      """
      Reads Qt's data member 'QString
      QQmlTypeData::ScriptReference::qualifier'.
      """
      #  reads the data member QString
      #      QQmlTypeData::ScriptReference::qualifier
      return self.uglySide.call(
          'ritual_get_12QQmlTypeData15ScriptReference9qualifier',
      )

    @location.GET
    def _getLocation(self) -> QV4.CompiledData.Location:
      """
      Reads Qt's data member 'QV4::CompiledData::Location
      QQmlTypeData::ScriptReference::location' in place: what it gives stands
      for the member itself, and a change made through it changes this
      QQmlTypeData::ScriptReference. It keeps this object alive while it is
      held.
      """
      #  reads the data member QV4::CompiledData::Location
      #      QQmlTypeData::ScriptReference::location
      address = self.uglySide.call(
          'ritual_get_12QQmlTypeData15ScriptReference8location',
      )
      return QV4.CompiledData.Location._cuteInside(address, self)

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @qualifier.SET
    def _setQualifier(self, value: str) -> None:
      """
      Writes Qt's data member 'QString
      QQmlTypeData::ScriptReference::qualifier'. Anything but what the member
      holds is refused with 'TypeException'.
      """
      if not isinstance(value, str):
        raise TypeException('qualifier', value, str)
      #  writes the data member QString
      #      QQmlTypeData::ScriptReference::qualifier
      self.uglySide.call(
          'ritual_set_12QQmlTypeData15ScriptReference9qualifier', value,
      )

    @location.SET
    def _setLocation(self, value: QV4.CompiledData.Location) -> None:
      """
      Writes Qt's data member 'QV4::CompiledData::Location
      QQmlTypeData::ScriptReference::location'. Anything but what the member
      holds is refused with 'TypeException'.
      """
      if not isinstance(value, QV4.CompiledData.Location):
        raise TypeException('location', value, QV4.CompiledData.Location)
      #  writes the data member QV4::CompiledData::Location
      #      QQmlTypeData::ScriptReference::location
      self.uglySide.call(
          'ritual_set_12QQmlTypeData15ScriptReference8location',
          self._valueOf(value),
      )

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    def __copy__(self) -> ScriptReference:
      """
      Gives a new QQmlTypeData::ScriptReference made by Qt's copy
      constructor: a C++ QQmlTypeData::ScriptReference of its own, which
      Python owns, holding what this one holds.
      """
      return QQmlTypeData.ScriptReference(self)

    def __deepcopy__(self, memo: dict) -> ScriptReference:
      """As '__copy__': C++ copies a QQmlTypeData::ScriptReference whole."""
      return QQmlTypeData.ScriptReference(self)

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @overload()
    def __init__(self) -> None:
      """
      Notes what was given, for Qt's
      'QQmlTypeData::ScriptReference::ScriptReference()', which is called at
      the first use.

      Qt's own words:
      https://doc.qt.io/qt-6/qqmltypedata-scriptreference.html
      """
      #  QQmlTypeData::ScriptReference::ScriptReference()
      self._noteCreation(
          QQmlTypeData.ScriptReference, lambda: Rituals.callFrom(
              'QtQml', 'ritual_ZN12QQmlTypeData15ScriptReferenceC1Ev',
          ))

    @overload(THIS)
    def __init__(self, other: QQmlTypeData.ScriptReference) -> None:
      """
      Notes what was given, for Qt's
      'QQmlTypeData::ScriptReference::ScriptReference(const
      QQmlTypeData::ScriptReference &other)', which is called at the first
      use.

      Qt's own words:
      https://doc.qt.io/qt-6/qqmltypedata-scriptreference.html

      Parameters
      ----------

      other : QQmlTypeData.ScriptReference
        Passed on as a value: Qt reads the C++ QQmlTypeData::ScriptReference,
        which stays Python's own.
      """
      #  QQmlTypeData::ScriptReference::ScriptReference(const
      #      QQmlTypeData::ScriptReference &other)
      self._noteCreation(
          QQmlTypeData.ScriptReference, lambda: Rituals.callFrom(
              'QtQml', 'ritual_ZN12QQmlTypeData15ScriptReferenceC1ERKS0_',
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

  #  Qt's 'QList<QQmlTypeData::ScriptReference>': the list of
  #  QQmlTypeData::ScriptReference, which 'QList[ScriptReference]' gives. It
  #  is made here, so that there is one as soon as there can be a
  #  QQmlTypeData::ScriptReference.
  QList.createSpecialization(
      ScriptReference, 'value',
      make='ritual_list_make_QQmlTypeData__ScriptReference',
      add='ritual_list_add_QQmlTypeData__ScriptReference',
      size='ritual_list_size_QQmlTypeData__ScriptReference',
      at='ritual_list_at_QQmlTypeData__ScriptReference',
      drop='ritual_list_drop_QQmlTypeData__ScriptReference',
  )

  class TypeReference(CuteMixin, metaclass=MetaCute):
    """
    The cute side of Qt's QQmlTypeData::TypeReference: a plain Python object
    standing in front of one C++ QQmlTypeData::TypeReference.

    C++ hands a QQmlTypeData::TypeReference around as a copy, so every C++
    QQmlTypeData::TypeReference behind a cute one is Python's own: it is
    removed, by the ritual named in '__delete_ritual__', when the cute object
    goes.

    What exists
    -----------

    Every function of Qt's QQmlTypeData::TypeReference that has a ritual and
    that Python can call so far, 1 name in all: 'qualifiedName'. It can be
    made from Python, in 2 ways; see '__init__'. The data members of Qt's
    QQmlTypeData::TypeReference that Python can read are attributes, 6 in
    all: 'prefix', 'type', 'location', 'version', 'selfReference',
    'needsCreation'; see the section 'NAMESPACE'.

    What has a ritual and is left out, and why
    ------------------------------------------

    - Qt's 'QQmlTypeData::TypeReference::~TypeReference()': the destructor:
      Python removes its C++ QQmlTypeData::TypeReference by it, and has no
      other use for it.

    What to expect
    --------------

    - The C++ QQmlTypeData::TypeReference is created at the first use, not by
      'QQmlTypeData::TypeReference(...)'.
    - A wrong argument is refused in Python, with 'DispatchException', and
      never reaches C++.
    - None is taken wherever Qt takes an object by its address, or text as C
      has it, and is passed on as nothing. Whether Qt can do with nothing
      there is as in C++.
    - A function giving a QQmlTypeData::TypeReference back gives a copy the
      ritual made for Python, in a new cute QQmlTypeData::TypeReference.
    """

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    #  Class Variables
    #  The class of Qt this class stands for.
    __qt_class__ = 'QQmlTypeData::TypeReference'

    #  Qt's '~QQmlTypeData::TypeReference()'. Naming it makes this a value
    #  class: Python owns every C++ QQmlTypeData::TypeReference behind a cute
    #  one, and removes it by this ritual.
    __delete_ritual__ = 'ritual_ZN12QQmlTypeData13TypeReferenceD1Ev'

    #  Fallback Variables

    #  Private Variables

    #  Public Variables
    #  The data members of Qt's QQmlTypeData::TypeReference, each read and
    #  written by rituals of its own. A member that is a value of a class is
    #  read in place: what reading it gives stands for the member itself, so
    #  a change made through it changes this object, as in C++. One that
    #  cannot be changed has no function writing it, and writing it is
    #  refused.
    prefix = Field()
    type = Field()
    location = Field()
    version = Field()
    selfReference = Field()
    needsCreation = Field()

    #  Virtual Variables

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @prefix.GET
    def _getPrefix(self) -> str:
      """
      Reads Qt's data member 'QString QQmlTypeData::TypeReference::prefix'.
      """
      #  reads the data member QString QQmlTypeData::TypeReference::prefix
      return self.uglySide.call(
          'ritual_get_12QQmlTypeData13TypeReference6prefix',
      )

    @type.GET
    def _getType(self) -> QQmlType:
      """
      Reads Qt's data member 'QQmlType QQmlTypeData::TypeReference::type' in
      place: what it gives stands for the member itself, and a change made
      through it changes this QQmlTypeData::TypeReference. It keeps this
      object alive while it is held.
      """
      #  reads the data member QQmlType QQmlTypeData::TypeReference::type
      address = self.uglySide.call(
          'ritual_get_12QQmlTypeData13TypeReference4type',
      )
      from . import QQmlType
      return QQmlType._cuteInside(address, self)

    @location.GET
    def _getLocation(self) -> QV4.CompiledData.Location:
      """
      Reads Qt's data member 'QV4::CompiledData::Location
      QQmlTypeData::TypeReference::location' in place: what it gives stands
      for the member itself, and a change made through it changes this
      QQmlTypeData::TypeReference. It keeps this object alive while it is
      held.
      """
      #  reads the data member QV4::CompiledData::Location
      #      QQmlTypeData::TypeReference::location
      address = self.uglySide.call(
          'ritual_get_12QQmlTypeData13TypeReference8location',
      )
      return QV4.CompiledData.Location._cuteInside(address, self)

    @version.GET
    def _getVersion(self) -> QTypeRevision:
      """
      Reads Qt's data member 'QTypeRevision
      QQmlTypeData::TypeReference::version' in place: what it gives stands
      for the member itself, and a change made through it changes this
      QQmlTypeData::TypeReference. It keeps this object alive while it is
      held.
      """
      #  reads the data member QTypeRevision
      #      QQmlTypeData::TypeReference::version
      address = self.uglySide.call(
          'ritual_get_12QQmlTypeData13TypeReference7version',
      )
      from ..QtCore import QTypeRevision
      return QTypeRevision._cuteInside(address, self)

    @selfReference.GET
    def _getSelfReference(self) -> bool:
      """
      Reads Qt's data member 'bool
      QQmlTypeData::TypeReference::selfReference'.
      """
      #  reads the data member bool
      #      QQmlTypeData::TypeReference::selfReference
      return self.uglySide.call(
          'ritual_get_12QQmlTypeData13TypeReference13selfReference',
      )

    @needsCreation.GET
    def _getNeedsCreation(self) -> bool:
      """
      Reads Qt's data member 'bool
      QQmlTypeData::TypeReference::needsCreation'.
      """
      #  reads the data member bool
      #      QQmlTypeData::TypeReference::needsCreation
      return self.uglySide.call(
          'ritual_get_12QQmlTypeData13TypeReference13needsCreation',
      )

    def qualifiedName(self) -> str:
      """
      Calls Qt's 'QString QQmlTypeData::TypeReference::qualifiedName()
      const'.

      Qt's own words:
      https://doc.qt.io/qt-6/qqmltypedata-typereference.html#qualifiedName

      Returns
      -------

      str
        The text Qt gave back.
      """
      #  QString QQmlTypeData::TypeReference::qualifiedName() const
      return self.uglySide.call(
          'ritual_ZNK12QQmlTypeData13TypeReference13qualifiedNameEv',
      )

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @prefix.SET
    def _setPrefix(self, value: str) -> None:
      """
      Writes Qt's data member 'QString QQmlTypeData::TypeReference::prefix'.
      Anything but what the member holds is refused with 'TypeException'.
      """
      if not isinstance(value, str):
        raise TypeException('prefix', value, str)
      #  writes the data member QString QQmlTypeData::TypeReference::prefix
      self.uglySide.call(
          'ritual_set_12QQmlTypeData13TypeReference6prefix', value,
      )

    @type.SET
    def _setType(self, value: QQmlType) -> None:
      """
      Writes Qt's data member 'QQmlType QQmlTypeData::TypeReference::type'.
      Anything but what the member holds is refused with 'TypeException'.
      """
      from . import QQmlType
      if not isinstance(value, QQmlType):
        raise TypeException('type', value, QQmlType)
      #  writes the data member QQmlType QQmlTypeData::TypeReference::type
      self.uglySide.call(
          'ritual_set_12QQmlTypeData13TypeReference4type',
          self._valueOf(value),
      )

    @location.SET
    def _setLocation(self, value: QV4.CompiledData.Location) -> None:
      """
      Writes Qt's data member 'QV4::CompiledData::Location
      QQmlTypeData::TypeReference::location'. Anything but what the member
      holds is refused with 'TypeException'.
      """
      if not isinstance(value, QV4.CompiledData.Location):
        raise TypeException('location', value, QV4.CompiledData.Location)
      #  writes the data member QV4::CompiledData::Location
      #      QQmlTypeData::TypeReference::location
      self.uglySide.call(
          'ritual_set_12QQmlTypeData13TypeReference8location',
          self._valueOf(value),
      )

    @version.SET
    def _setVersion(self, value: QTypeRevision) -> None:
      """
      Writes Qt's data member 'QTypeRevision
      QQmlTypeData::TypeReference::version'. Anything but what the member
      holds is refused with 'TypeException'.
      """
      from ..QtCore import QTypeRevision
      if not isinstance(value, QTypeRevision):
        raise TypeException('version', value, QTypeRevision)
      #  writes the data member QTypeRevision
      #      QQmlTypeData::TypeReference::version
      self.uglySide.call(
          'ritual_set_12QQmlTypeData13TypeReference7version',
          self._valueOf(value),
      )

    @selfReference.SET
    def _setSelfReference(self, value: bool) -> None:
      """
      Writes Qt's data member 'bool
      QQmlTypeData::TypeReference::selfReference'. Anything but what the
      member holds is refused with 'TypeException'.
      """
      if not isinstance(value, bool):
        raise TypeException('selfReference', value, bool)
      #  writes the data member bool
      #      QQmlTypeData::TypeReference::selfReference
      self.uglySide.call(
          'ritual_set_12QQmlTypeData13TypeReference13selfReference', value,
      )

    @needsCreation.SET
    def _setNeedsCreation(self, value: bool) -> None:
      """
      Writes Qt's data member 'bool
      QQmlTypeData::TypeReference::needsCreation'. Anything but what the
      member holds is refused with 'TypeException'.
      """
      if not isinstance(value, bool):
        raise TypeException('needsCreation', value, bool)
      #  writes the data member bool
      #      QQmlTypeData::TypeReference::needsCreation
      self.uglySide.call(
          'ritual_set_12QQmlTypeData13TypeReference13needsCreation', value,
      )

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    def __copy__(self) -> TypeReference:
      """
      Gives a new QQmlTypeData::TypeReference made by Qt's copy constructor:
      a C++ QQmlTypeData::TypeReference of its own, which Python owns,
      holding what this one holds.
      """
      return QQmlTypeData.TypeReference(self)

    def __deepcopy__(self, memo: dict) -> TypeReference:
      """As '__copy__': C++ copies a QQmlTypeData::TypeReference whole."""
      return QQmlTypeData.TypeReference(self)

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @overload()
    def __init__(self) -> None:
      """
      Notes what was given, for Qt's
      'QQmlTypeData::TypeReference::TypeReference()', which is called at the
      first use.

      Qt's own words:
      https://doc.qt.io/qt-6/qqmltypedata-typereference.html#TypeReference
      """
      #  QQmlTypeData::TypeReference::TypeReference()
      self._noteCreation(
          QQmlTypeData.TypeReference, lambda: Rituals.callFrom(
              'QtQml', 'ritual_ZN12QQmlTypeData13TypeReferenceC1Ev',
          ))

    @overload(THIS)
    def __init__(self, other: QQmlTypeData.TypeReference) -> None:
      """
      Notes what was given, for Qt's
      'QQmlTypeData::TypeReference::TypeReference(const
      QQmlTypeData::TypeReference &other)', which is called at the first use.

      Qt's own words:
      https://doc.qt.io/qt-6/qqmltypedata-typereference.html#TypeReference

      Parameters
      ----------

      other : QQmlTypeData.TypeReference
        Passed on as a value: Qt reads the C++ QQmlTypeData::TypeReference,
        which stays Python's own.
      """
      #  QQmlTypeData::TypeReference::TypeReference(const
      #      QQmlTypeData::TypeReference &other)
      self._noteCreation(
          QQmlTypeData.TypeReference, lambda: Rituals.callFrom(
              'QtQml', 'ritual_ZN12QQmlTypeData13TypeReferenceC1ERKS0_',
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

  #  Qt's 'QList<QQmlTypeData::TypeReference>': the list of
  #  QQmlTypeData::TypeReference, which 'QList[TypeReference]' gives. It is
  #  made here, so that there is one as soon as there can be a
  #  QQmlTypeData::TypeReference.
  QList.createSpecialization(
      TypeReference, 'value',
      make='ritual_list_make_QQmlTypeData__TypeReference',
      add='ritual_list_add_QQmlTypeData__TypeReference',
      size='ritual_list_size_QQmlTypeData__TypeReference',
      at='ritual_list_at_QQmlTypeData__TypeReference',
      drop='ritual_list_drop_QQmlTypeData__TypeReference',
  )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @staticmethod
  @overload(str)
  @overload(NoneType)
  @overload(str, str)
  @overload(str, NoneType)
  @overload(NoneType, str)
  @overload(NoneType, NoneType)
  @overload(str, str, int)
  @overload(str, NoneType, int)
  @overload(NoneType, str, int)
  @overload(NoneType, NoneType, int)
  def tr(
      sourceText: Optional[str],
      disambiguation: Optional[str] = None,
      n: int = -1,
  ) -> str:
    """
    Calls Qt's 'QString QQmlTypeData::tr(const char *sourceText, const char
    *disambiguation, int n)'.

    Qt's own words: https://doc.qt.io/qt-6/qqmltypedata.html#tr

    Parameters
    ----------

    sourceText : Optional[str]
      Passed on as the bytes of the text. None is passed on as no text.

    disambiguation : Optional[str]
      Passed on as the bytes of the text. None is passed on as no text. May
      be left out, as in Qt: it is then None.

    n : int
      Passed on as it is. May be left out, as in Qt: it is then -1.

    Returns
    -------

    str
      The text Qt gave back.
    """
    #  QString QQmlTypeData::tr(const char *sourceText, const char
    #      *disambiguation, int n)
    return Rituals.callFrom(
        'QtQml', 'ritual_ZN12QQmlTypeData2trEPKcS1_i',
        CuteMixin._bytesOf(sourceText), CuteMixin._bytesOf(disambiguation),
        n,
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QQmlTypeData'

  #  A C++ QQmlTypeData Python makes is of a Cute++ class, in which Python
  #  can take functions over. This ritual hands one over; see
  #  'CuteMixin._takeOver'.
  __take_ritual__ = 'ritual_take_QQmlTypeData'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QQmlTypeData, each read and written by rituals
  #  of its own. A member that is a value of a class is read in place: what
  #  reading it gives stands for the member itself, so a change made through
  #  it changes this object, as in C++. One that cannot be changed has no
  #  function writing it, and writing it is refused.
  m_backupSourceCode = Field()
  m_typeReferences = Field()
  m_scripts = Field()
  m_namespaces = Field()
  m_compositeSingletons = Field()
  m_typesResolved = Field()
  m_qmlType = Field()
  m_typeClassName = Field()
  m_implicitImportLoaded = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_backupSourceCode.GET
  def _getM_backupSourceCode(self) -> QQmlDataBlob.SourceCodeData:
    """
    Reads Qt's data member 'QQmlDataBlob::SourceCodeData
    QQmlTypeData::m_backupSourceCode' in place: what it gives stands for the
    member itself, and a change made through it changes this QQmlTypeData. It
    keeps this object alive while it is held.
    """
    #  reads the data member SourceCodeData QQmlTypeData::m_backupSourceCode
    address = self.uglySide.call(
        'ritual_get_12QQmlTypeData18m_backupSourceCode',
    )
    return QQmlDataBlob.SourceCodeData._cuteInside(address, self)

  @m_typeReferences.GET
  def _getM_typeReferences(self) -> QV4.CompiledData.TypeReferenceMap:
    """
    Reads Qt's data member 'QV4::CompiledData::TypeReferenceMap
    QQmlTypeData::m_typeReferences' in place: what it gives stands for the
    member itself, and a change made through it changes this QQmlTypeData. It
    keeps this object alive while it is held.
    """
    #  reads the data member QV4::CompiledData::TypeReferenceMap
    #      QQmlTypeData::m_typeReferences
    address = self.uglySide.call(
        'ritual_get_12QQmlTypeData16m_typeReferences',
    )
    return QV4.CompiledData.TypeReferenceMap._cuteInside(address, self)

  @m_scripts.GET
  def _getM_scripts(self) -> QList[ScriptReference]:
    """
    Reads Qt's data member 'QList<QQmlTypeData::ScriptReference>
    QQmlTypeData::m_scripts' in place: what it gives stands for the member
    itself, and a change made through it changes this QQmlTypeData. It keeps
    this object alive while it is held.
    """
    #  reads the data member QList<ScriptReference> QQmlTypeData::m_scripts
    address = self.uglySide.call('ritual_get_12QQmlTypeData9m_scripts')
    return QList[QQmlTypeData.ScriptReference]._cuteInside(address, self)

  @m_namespaces.GET
  def _getM_namespaces(self) -> QSet[str]:
    """
    Reads Qt's data member 'QSet<QString> QQmlTypeData::m_namespaces' in
    place: what it gives stands for the member itself, and a change made
    through it changes this QQmlTypeData. It keeps this object alive while it
    is held.
    """
    #  reads the data member QSet<QString> QQmlTypeData::m_namespaces
    address = self.uglySide.call('ritual_get_12QQmlTypeData12m_namespaces')
    return QSet[str]._cuteInside(address, self)

  @m_compositeSingletons.GET
  def _getM_compositeSingletons(self) -> QList[TypeReference]:
    """
    Reads Qt's data member 'QList<QQmlTypeData::TypeReference>
    QQmlTypeData::m_compositeSingletons' in place: what it gives stands for
    the member itself, and a change made through it changes this
    QQmlTypeData. It keeps this object alive while it is held.
    """
    #  reads the data member QList<TypeReference>
    #      QQmlTypeData::m_compositeSingletons
    address = self.uglySide.call(
        'ritual_get_12QQmlTypeData21m_compositeSingletons',
    )
    return QList[QQmlTypeData.TypeReference]._cuteInside(address, self)

  @m_typesResolved.GET
  def _getM_typesResolved(self) -> bool:
    """
    Reads Qt's data member 'bool QQmlTypeData::m_typesResolved'.
    """
    #  reads the data member bool QQmlTypeData::m_typesResolved
    return self.uglySide.call('ritual_get_12QQmlTypeData15m_typesResolved')

  @m_qmlType.GET
  def _getM_qmlType(self) -> QQmlType:
    """
    Reads Qt's data member 'QQmlType QQmlTypeData::m_qmlType' in place: what
    it gives stands for the member itself, and a change made through it
    changes this QQmlTypeData. It keeps this object alive while it is held.
    """
    #  reads the data member QQmlType QQmlTypeData::m_qmlType
    address = self.uglySide.call('ritual_get_12QQmlTypeData9m_qmlType')
    return QQmlType._cuteInside(address, self)

  @m_typeClassName.GET
  def _getM_typeClassName(self) -> QByteArray:
    """
    Reads Qt's data member 'QByteArray QQmlTypeData::m_typeClassName' in
    place: what it gives stands for the member itself, and a change made
    through it changes this QQmlTypeData. It keeps this object alive while it
    is held.
    """
    #  reads the data member QByteArray QQmlTypeData::m_typeClassName
    address = self.uglySide.call(
        'ritual_get_12QQmlTypeData15m_typeClassName',
    )
    from ..QtCore import QByteArray
    return QByteArray._cuteInside(address, self)

  @m_implicitImportLoaded.GET
  def _getM_implicitImportLoaded(self) -> bool:
    """
    Reads Qt's data member 'bool QQmlTypeData::m_implicitImportLoaded'.
    """
    #  reads the data member bool QQmlTypeData::m_implicitImportLoaded
    return self.uglySide.call(
        'ritual_get_12QQmlTypeData22m_implicitImportLoaded',
    )

  def compilationUnit(self) -> Optional[QV4.CompiledData.CompilationUnit]:
    """
    Calls Qt's 'QV4::CompiledData::CompilationUnit
    *QQmlTypeData::compilationUnit() const'.

    Qt's own words: https://doc.qt.io/qt-6/qqmltypedata.html#compilationUnit

    Returns
    -------

    Optional[QV4.CompiledData.CompilationUnit]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QV4::CompiledData::CompilationUnit *QQmlTypeData::compilationUnit()
    #      const
    address = self.uglySide.call(
        'ritual_ZNK12QQmlTypeData15compilationUnitEv',
    )
    return QV4.CompiledData.CompilationUnit._cuteAt(address)

  @overload()
  @overload(str)
  def qmlType(self, inlineComponentName: str = '') -> QQmlType:
    """
    Calls Qt's 'QQmlType QQmlTypeData::qmlType(const QString
    &inlineComponentName) const'.

    Qt's own words: https://doc.qt.io/qt-6/qqmltypedata.html#qmlType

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
    #  QQmlType QQmlTypeData::qmlType(const QString &inlineComponentName)
    #      const
    address = self.uglySide.call(
        'ritual_ZNK12QQmlTypeData7qmlTypeERK7QString', inlineComponentName,
    )
    return QQmlType._cuteOwning(address)

  def typeClassName(self) -> QByteArray:
    """
    Calls Qt's 'QByteArray QQmlTypeData::typeClassName() const'.

    Qt's own words: https://doc.qt.io/qt-6/qqmltypedata.html#typeClassName

    Returns
    -------

    QByteArray
      A new cute QByteArray around the copy Qt gave back. Python owns it.
    """
    #  QByteArray QQmlTypeData::typeClassName() const
    address = self.uglySide.call('ritual_ZNK12QQmlTypeData13typeClassNameEv')
    from ..QtCore import QByteArray
    return QByteArray._cuteOwning(address)

  def backupSourceCode(self) -> QQmlDataBlob.SourceCodeData:
    """
    Calls Qt's 'SourceCodeData QQmlTypeData::backupSourceCode() const'.

    Qt's own words: https://doc.qt.io/qt-6/qqmltypedata.html#backupSourceCode

    Returns
    -------

    QQmlDataBlob.SourceCodeData
      A new cute QQmlDataBlob::SourceCodeData around the copy Qt gave back.
      Python owns it.
    """
    #  SourceCodeData QQmlTypeData::backupSourceCode() const
    address = self.uglySide.call(
        'ritual_ZNK12QQmlTypeData16backupSourceCodeEv',
    )
    return QQmlDataBlob.SourceCodeData._cuteOwning(address)

  @overload(int)
  def stringAt(self, index: int) -> str:
    """
    Calls Qt's 'QString QQmlTypeData::stringAt(int index) const'.

    Qt's own words: https://doc.qt.io/qt-6/qqmltypedata.html#stringAt

    Parameters
    ----------

    index : int
      Passed on as it is.

    Returns
    -------

    str
      The text Qt gave back.
    """
    #  QString QQmlTypeData::stringAt(int index) const
    ritual = 'ritual_ZNK12QQmlTypeData8stringAtEi'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZNK12QQmlTypeData8stringAtEi'
    return self.uglySide.call(ritual, index)

  @overload(int, WAIT['QV4.CompiledData.ResolvedTypeReferenceMap'])
  @overload(int, NoneType)
  @overload(NoneType, WAIT['QV4.CompiledData.ResolvedTypeReferenceMap'])
  @overload(NoneType, NoneType)
  def buildTypeResolutionCaches(
      self,
      typeNameCache: Optional[int],
      resolvedTypeCache: Optional[QV4.CompiledData.ResolvedTypeReferenceMap],
  ) -> QQmlError:
    """
    Calls Qt's 'QQmlError
    QQmlTypeData::buildTypeResolutionCaches(QQmlRefPointer<QQmlTypeNameCache>
    *typeNameCache, QV4::CompiledData::ResolvedTypeReferenceMap
    *resolvedTypeCache) const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmltypedata.html#buildTypeResolutionCaches

    Parameters
    ----------

    typeNameCache : Optional[int]
      The address of a 'QQmlRefPointer<QQmlTypeNameCache>', which no cute
      class stands for, as a number: an int, passed on as it is. None is
      passed on as no address.

    resolvedTypeCache : Optional[QV4.CompiledData.ResolvedTypeReferenceMap]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    Returns
    -------

    QQmlError
      A new cute QQmlError around the copy Qt gave back. Python owns it.
    """
    #  QQmlError QQmlTypeData::buildTypeResolutionCaches(
    #      QQmlRefPointer<QQmlTypeNameCache> *typeNameCache,
    #      QV4::CompiledData::ResolvedTypeReferenceMap *resolvedTypeCache)
    #      const
    address = self.uglySide.call(
        'ritual_ZNK12QQmlTypeData25buildTypeResolutionCachesEP14QQmlRefPoin'
        'terI17QQmlTypeNameCacheEPN3QV412CompiledData24ResolvedTypeReferenc'
        'eMapE',
        typeNameCache, self._addressOf(resolvedTypeCache),
    )
    from . import QQmlError
    return QQmlError._cuteOwning(address)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_backupSourceCode.SET
  def _setM_backupSourceCode(
      self,
      value: QQmlDataBlob.SourceCodeData,
  ) -> None:
    """
    Writes Qt's data member 'QQmlDataBlob::SourceCodeData
    QQmlTypeData::m_backupSourceCode'. Anything but what the member holds is
    refused with 'TypeException'.
    """
    if not isinstance(value, QQmlDataBlob.SourceCodeData):
      raise TypeException(
          'm_backupSourceCode', value, QQmlDataBlob.SourceCodeData)
    #  writes the data member SourceCodeData QQmlTypeData::m_backupSourceCode
    self.uglySide.call(
        'ritual_set_12QQmlTypeData18m_backupSourceCode',
        self._valueOf(value),
    )

  @m_typeReferences.SET
  def _setM_typeReferences(
      self,
      value: QV4.CompiledData.TypeReferenceMap,
  ) -> None:
    """
    Writes Qt's data member 'QV4::CompiledData::TypeReferenceMap
    QQmlTypeData::m_typeReferences'. Anything but what the member holds is
    refused with 'TypeException'.
    """
    if not isinstance(value, QV4.CompiledData.TypeReferenceMap):
      raise TypeException(
          'm_typeReferences', value, QV4.CompiledData.TypeReferenceMap)
    #  writes the data member QV4::CompiledData::TypeReferenceMap
    #      QQmlTypeData::m_typeReferences
    self.uglySide.call(
        'ritual_set_12QQmlTypeData16m_typeReferences', self._valueOf(value),
    )

  @m_scripts.SET
  def _setM_scripts(self, value: QList[ScriptReference]) -> None:
    """
    Writes Qt's data member 'QList<QQmlTypeData::ScriptReference>
    QQmlTypeData::m_scripts'. Anything but what the member holds is refused
    with 'TypeException'.
    """
    if isinstance(value, (list, tuple)):
      value = QList[QQmlTypeData.ScriptReference](value)
    if not isinstance(value, QList[QQmlTypeData.ScriptReference]):
      raise TypeException(
          'm_scripts', value, QList[QQmlTypeData.ScriptReference])
    #  writes the data member QList<ScriptReference> QQmlTypeData::m_scripts
    self.uglySide.call(
        'ritual_set_12QQmlTypeData9m_scripts', self._valueOf(value),
    )

  @m_namespaces.SET
  def _setM_namespaces(self, value: QSet[str]) -> None:
    """
    Writes Qt's data member 'QSet<QString> QQmlTypeData::m_namespaces'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if isinstance(value, (list, tuple)):
      value = QSet[str](value)
    if not isinstance(value, QSet[str]):
      raise TypeException('m_namespaces', value, QSet[str])
    #  writes the data member QSet<QString> QQmlTypeData::m_namespaces
    self.uglySide.call(
        'ritual_set_12QQmlTypeData12m_namespaces', self._valueOf(value),
    )

  @m_compositeSingletons.SET
  def _setM_compositeSingletons(self, value: QList[TypeReference]) -> None:
    """
    Writes Qt's data member 'QList<QQmlTypeData::TypeReference>
    QQmlTypeData::m_compositeSingletons'. Anything but what the member holds
    is refused with 'TypeException'.
    """
    if isinstance(value, (list, tuple)):
      value = QList[QQmlTypeData.TypeReference](value)
    if not isinstance(value, QList[QQmlTypeData.TypeReference]):
      raise TypeException(
          'm_compositeSingletons', value, QList[QQmlTypeData.TypeReference])
    #  writes the data member QList<TypeReference>
    #      QQmlTypeData::m_compositeSingletons
    self.uglySide.call(
        'ritual_set_12QQmlTypeData21m_compositeSingletons',
        self._valueOf(value),
    )

  @m_typesResolved.SET
  def _setM_typesResolved(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool QQmlTypeData::m_typesResolved'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('m_typesResolved', value, bool)
    #  writes the data member bool QQmlTypeData::m_typesResolved
    self.uglySide.call('ritual_set_12QQmlTypeData15m_typesResolved', value)

  @m_qmlType.SET
  def _setM_qmlType(self, value: QQmlType) -> None:
    """
    Writes Qt's data member 'QQmlType QQmlTypeData::m_qmlType'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, QQmlType):
      raise TypeException('m_qmlType', value, QQmlType)
    #  writes the data member QQmlType QQmlTypeData::m_qmlType
    self.uglySide.call(
        'ritual_set_12QQmlTypeData9m_qmlType', self._valueOf(value),
    )

  @m_typeClassName.SET
  def _setM_typeClassName(self, value: QByteArray) -> None:
    """
    Writes Qt's data member 'QByteArray QQmlTypeData::m_typeClassName'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    from ..QtCore import QByteArray
    if not isinstance(value, QByteArray):
      raise TypeException('m_typeClassName', value, QByteArray)
    #  writes the data member QByteArray QQmlTypeData::m_typeClassName
    self.uglySide.call(
        'ritual_set_12QQmlTypeData15m_typeClassName', self._valueOf(value),
    )

  @m_implicitImportLoaded.SET
  def _setM_implicitImportLoaded(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool QQmlTypeData::m_implicitImportLoaded'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('m_implicitImportLoaded', value, bool)
    #  writes the data member bool QQmlTypeData::m_implicitImportLoaded
    self.uglySide.call(
        'ritual_set_12QQmlTypeData22m_implicitImportLoaded', value,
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

  @staticmethod
  def __init__(*__, **_) -> Never:
    """
    Qt's 'QQmlTypeData::QQmlTypeData(const QUrl &a0, QQmlTypeLoader *a1)':
    leans on 'invalidOverride()', which Qt's source does not mark for use
    from outside Qt and has no code for that could be taken.
    """
    raise NotImplementedError(
        "'QQmlTypeData.__init__' has no cute function yet. Qt's "
        "'QQmlTypeData::QQmlTypeData(const QUrl &a0, QQmlTypeLoader *a1)': "
        "leans on 'invalidOverride()', which Qt's source does not mark for "
        "use from outside Qt and has no code for that could be taken.")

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

  def done(self) -> None:
    """
    Calls Qt's 'void QQmlTypeData::done()'.

    Qt's own words: https://doc.qt.io/qt-6/qqmltypedata.html#done
    """
    #  void QQmlTypeData::done()
    self.uglySide.call('ritual_ZN12QQmlTypeData4doneEv')

  @overload(QQmlDataBlob.SourceCodeData)
  def dataReceived(self, data: QQmlDataBlob.SourceCodeData) -> None:
    """
    Calls Qt's 'void QQmlTypeData::dataReceived(const SourceCodeData &a0)'.

    Qt's own words: https://doc.qt.io/qt-6/qqmltypedata.html#dataReceived

    Parameters
    ----------

    data : QQmlDataBlob.SourceCodeData
      Passed on as a value: Qt reads the C++ QQmlDataBlob::SourceCodeData,
      which stays Python's own.
    """
    #  void QQmlTypeData::dataReceived(const SourceCodeData &a0)
    ritual = (
        'ritual_ZN12QQmlTypeData12dataReceivedERKN12QQmlDataBlob14SourceCod'
        'eDataE')
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZN12QQmlTypeData12dataReceivedERKN12QQmlDataBlob14Sou'
          'rceCodeDataE')
    self.uglySide.call(ritual, self._valueOf(data))

  @overload(WAIT['QQmlPrivate.CachedQmlUnit'])
  @overload(NoneType)
  def initializeFromCachedUnit(
      self,
      unit: Optional[QQmlPrivate.CachedQmlUnit],
  ) -> None:
    """
    Calls Qt's 'void QQmlTypeData::initializeFromCachedUnit(const
    QQmlPrivate::CachedQmlUnit *unit)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmltypedata.html#initializeFromCachedUnit

    Parameters
    ----------

    unit : Optional[QQmlPrivate.CachedQmlUnit]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QQmlTypeData::initializeFromCachedUnit(const
    #      QQmlPrivate::CachedQmlUnit *unit)
    ritual = (
        'ritual_ZN12QQmlTypeData24initializeFromCachedUnitEPKN11QQmlPrivate'
        '13CachedQmlUnitE')
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZN12QQmlTypeData24initializeFromCachedUnitEPKN11QQmlP'
          'rivate13CachedQmlUnitE')
    self.uglySide.call(ritual, self._addressOf(unit))

  def allDependenciesDone(self) -> None:
    """
    Calls Qt's 'void QQmlTypeData::allDependenciesDone()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmltypedata.html#allDependenciesDone
    """
    #  void QQmlTypeData::allDependenciesDone()
    ritual = 'ritual_ZN12QQmlTypeData19allDependenciesDoneEv'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZN12QQmlTypeData19allDependenciesDoneEv'
    self.uglySide.call(ritual)

  def tryLoadFromDiskCache(self) -> bool:
    """
    Calls Qt's 'bool QQmlTypeData::tryLoadFromDiskCache()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmltypedata.html#tryLoadFromDiskCache
    """
    #  bool QQmlTypeData::tryLoadFromDiskCache()
    return self.uglySide.call(
        'ritual_ZN12QQmlTypeData20tryLoadFromDiskCacheEv',
    )

  def loadFromSource(self) -> bool:
    """
    Calls Qt's 'bool QQmlTypeData::loadFromSource()'.

    Qt's own words: https://doc.qt.io/qt-6/qqmltypedata.html#loadFromSource
    """
    #  bool QQmlTypeData::loadFromSource()
    return self.uglySide.call('ritual_ZN12QQmlTypeData14loadFromSourceEv')

  def continueLoadFromIR(self) -> None:
    """
    Calls Qt's 'void QQmlTypeData::continueLoadFromIR()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmltypedata.html#continueLoadFromIR
    """
    #  void QQmlTypeData::continueLoadFromIR()
    self.uglySide.call('ritual_ZN12QQmlTypeData18continueLoadFromIREv')

  def resolveTypes(self) -> bool:
    """
    Calls Qt's 'bool QQmlTypeData::resolveTypes()'.

    Qt's own words: https://doc.qt.io/qt-6/qqmltypedata.html#resolveTypes
    """
    #  bool QQmlTypeData::resolveTypes()
    return self.uglySide.call('ritual_ZN12QQmlTypeData12resolveTypesEv')

  @overload(str, QTypeRevision, TypeReference)
  @overload(str, QTypeRevision, TypeReference, int)
  @overload(str, QTypeRevision, TypeReference, int, int)
  @overload(str, QTypeRevision, TypeReference, int, int, bool)
  @overload(
      str, QTypeRevision, TypeReference, int, int, bool,
      QQmlType.RegistrationType,
  )
  def resolveType(
      self,
      typeName: str,
      version: QTypeRevision,
      ref: TypeReference,
      lineNumber: int = -1,
      columnNumber: int = -1,
      reportErrors: bool = True,
      registrationType: QQmlType.RegistrationType = (
          QQmlType.RegistrationType.AnyRegistrationType),
  ) -> Tuple[bool, bool]:
    """
    Calls Qt's 'bool QQmlTypeData::resolveType(const QString &typeName,
    QTypeRevision &version, TypeReference &ref, int lineNumber, int
    columnNumber, bool reportErrors, QQmlType::RegistrationType
    registrationType, bool *typeRecursionDetected)'.

    Qt's own words: https://doc.qt.io/qt-6/qqmltypedata.html#resolveType

    Parameters
    ----------

    typeName : str
      Passed on as it is: a QString is made of it for the call.

    version : QTypeRevision
      Passed on as the address of its C++ object, which Qt reads and may
      change: the change is seen in the object.

    ref : TypeReference
      Passed on as the address of its C++ object, which Qt reads and may
      change: the change is seen in the object.

    lineNumber : int
      Passed on as it is. May be left out, as in Qt: it is then -1.

    columnNumber : int
      Passed on as it is. May be left out, as in Qt: it is then -1.

    reportErrors : bool
      Passed on as it is. May be left out, as in Qt: it is then True.

    registrationType : QQmlType.RegistrationType
      Passed on as its number. May be left out, as in Qt: it is then
      QQmlType.RegistrationType.AnyRegistrationType.

    Returns
    -------

    Tuple[bool, bool]
      What Qt gave back. Then what Qt left in 'typeRecursionDetected'.
    """
    #  bool QQmlTypeData::resolveType(const QString &typeName, QTypeRevision
    #      &version, TypeReference &ref, int lineNumber, int columnNumber,
    #      bool reportErrors, QQmlType::RegistrationType registrationType,
    #      bool *typeRecursionDetected)
    typeRecursionDetected = ctypes.c_bool()
    given = self.uglySide.call(
        'ritual_ZN12QQmlTypeData11resolveTypeERK7QStringR13QTypeRevisionRNS'
        '_13TypeReferenceEiibN8QQmlType16RegistrationTypeEPb',
        typeName, self._addressOf(version), self._addressOf(ref), lineNumber,
        columnNumber, reportErrors, registrationType.value,
        ctypes.addressof(typeRecursionDetected),
    )
    return given, typeRecursionDetected.value

  def loadImplicitImport(self) -> bool:
    """
    Calls Qt's 'bool QQmlTypeData::loadImplicitImport()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmltypedata.html#loadImplicitImport
    """
    #  bool QQmlTypeData::loadImplicitImport()
    return self.uglySide.call(
        'ritual_ZN12QQmlTypeData18loadImplicitImportEv',
    )

  def checkScripts(self) -> bool:
    """
    Calls Qt's 'bool QQmlTypeData::checkScripts()'.

    Qt's own words: https://doc.qt.io/qt-6/qqmltypedata.html#checkScripts
    """
    #  bool QQmlTypeData::checkScripts()
    return self.uglySide.call('ritual_ZN12QQmlTypeData12checkScriptsEv')

  def checkDependencies(self) -> bool:
    """
    Calls Qt's 'bool QQmlTypeData::checkDependencies()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmltypedata.html#checkDependencies
    """
    #  bool QQmlTypeData::checkDependencies()
    return self.uglySide.call('ritual_ZN12QQmlTypeData17checkDependenciesEv')

  @overload(TypeReference, str)
  def createError(self, type: TypeReference, message: str) -> None:
    """
    Calls Qt's 'void QQmlTypeData::createError(const TypeReference &type,
    const QString &message)'.

    Qt's own words: https://doc.qt.io/qt-6/qqmltypedata.html#createError

    Parameters
    ----------

    type : TypeReference
      Passed on as a value: Qt reads the C++ QQmlTypeData::TypeReference,
      which stays Python's own.

    message : str
      Passed on as it is: a QString is made of it for the call.
    """
    #  void QQmlTypeData::createError(const TypeReference &type, const
    #      QString &message)
    self.uglySide.call(
        'ritual_ZN12QQmlTypeData11createErrorERKNS_13TypeReferenceERK7QStri'
        'ng',
        self._valueOf(type), message,
    )

  @overload(ScriptReference, str)
  def createError(self, script: ScriptReference, message: str) -> None:
    """
    Calls Qt's 'void QQmlTypeData::createError(const ScriptReference &script,
    const QString &message)'.

    Qt's own words: https://doc.qt.io/qt-6/qqmltypedata.html#createError

    Parameters
    ----------

    script : ScriptReference
      Passed on as a value: Qt reads the C++ QQmlTypeData::ScriptReference,
      which stays Python's own.

    message : str
      Passed on as it is: a QString is made of it for the call.
    """
    #  void QQmlTypeData::createError(const ScriptReference &script, const
    #      QString &message)
    self.uglySide.call(
        'ritual_ZN12QQmlTypeData11createErrorERKNS_15ScriptReferenceERK7QSt'
        'ring',
        self._valueOf(script), message,
    )

  def checkCompositeSingletons(self) -> bool:
    """
    Calls Qt's 'bool QQmlTypeData::checkCompositeSingletons()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmltypedata.html#checkCompositeSingletons
    """
    #  bool QQmlTypeData::checkCompositeSingletons()
    return self.uglySide.call(
        'ritual_ZN12QQmlTypeData24checkCompositeSingletonsEv',
    )

  def createQQmlType(self) -> None:
    """
    Calls Qt's 'void QQmlTypeData::createQQmlType()'.

    Qt's own words: https://doc.qt.io/qt-6/qqmltypedata.html#createQQmlType
    """
    #  void QQmlTypeData::createQQmlType()
    self.uglySide.call('ritual_ZN12QQmlTypeData14createQQmlTypeEv')

  def rebuildFromSource(self) -> bool:
    """
    Calls Qt's 'bool QQmlTypeData::rebuildFromSource()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmltypedata.html#rebuildFromSource
    """
    #  bool QQmlTypeData::rebuildFromSource()
    return self.uglySide.call('ritual_ZN12QQmlTypeData17rebuildFromSourceEv')

  @staticmethod
  def compile(*__, **_) -> Never:
    """
    Qt's 'void QQmlTypeData::compile(const QQmlRefPointer<QQmlTypeNameCache>
    &typeNameCache, QV4::CompiledData::ResolvedTypeReferenceMap
    *resolvedTypeCache, const QV4::CompiledData::DependentTypesHasher
    &dependencyHasher)': leans on 'invalidOverride()', which Qt's source does
    not mark for use from outside Qt and has no code for that could be taken.
    """
    raise NotImplementedError(
        "'QQmlTypeData.compile' has no cute function yet. Qt's 'void "
        "QQmlTypeData::compile(const QQmlRefPointer<QQmlTypeNameCache> "
        "&typeNameCache, QV4::CompiledData::ResolvedTypeReferenceMap "
        "*resolvedTypeCache, const QV4::CompiledData::DependentTypesHasher "
        "&dependencyHasher)': leans on 'invalidOverride()', which Qt's "
        "source does not mark for use from outside Qt and has no code for "
        "that could be taken.")

  @staticmethod
  def createTypeAndPropertyCaches(*__, **_) -> Never:
    """
    Qt's 'QQmlError QQmlTypeData::createTypeAndPropertyCaches(const
    QQmlRefPointer<QQmlTypeNameCache> &typeNameCache, const
    QV4::CompiledData::ResolvedTypeReferenceMap &resolvedTypeCache)': leans
    on 'invalidOverride()', which Qt's source does not mark for use from
    outside Qt and has no code for that could be taken.
    """
    raise NotImplementedError(
        "'QQmlTypeData.createTypeAndPropertyCaches' has no cute function "
        "yet. Qt's 'QQmlError "
        "QQmlTypeData::createTypeAndPropertyCaches(const "
        "QQmlRefPointer<QQmlTypeNameCache> &typeNameCache, const "
        "QV4::CompiledData::ResolvedTypeReferenceMap &resolvedTypeCache)': "
        "leans on 'invalidOverride()', which Qt's source does not mark for "
        "use from outside Qt and has no code for that could be taken.")

  @staticmethod
  def loadFromDiskCache(*__, **_) -> Never:
    """
    Qt's 'bool QQmlTypeData::loadFromDiskCache(const
    QQmlRefPointer<QV4::CompiledData::CompilationUnit> &unit)': names
    'QQmlRefPointer<QV4::CompiledData::CompilationUnit>', which has no cute
    class yet.
    """
    raise NotImplementedError(
        "'QQmlTypeData.loadFromDiskCache' has no cute function yet. Qt's "
        "'bool QQmlTypeData::loadFromDiskCache(const "
        "QQmlRefPointer<QV4::CompiledData::CompilationUnit> &unit)': names "
        "'QQmlRefPointer<QV4::CompiledData::CompilationUnit>', which has no "
        "cute class yet.")

  @staticmethod
  def restoreIR(*__, **_) -> Never:
    """
    Qt's 'void QQmlTypeData::restoreIR(const
    QQmlRefPointer<QV4::CompiledData::CompilationUnit> &unit)': names
    'QQmlRefPointer<QV4::CompiledData::CompilationUnit>', which has no cute
    class yet.
    """
    raise NotImplementedError(
        "'QQmlTypeData.restoreIR' has no cute function yet. Qt's 'void "
        "QQmlTypeData::restoreIR(const "
        "QQmlRefPointer<QV4::CompiledData::CompilationUnit> &unit)': names "
        "'QQmlRefPointer<QV4::CompiledData::CompilationUnit>', which has no "
        "cute class yet.")
