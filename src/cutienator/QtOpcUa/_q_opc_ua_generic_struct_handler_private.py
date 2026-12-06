"""
QOpcUaGenericStructHandlerPrivate binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtOpcUa/6.12.0/QtOpcUa/private/qopcuagenericstructhandler_p.h, Qt 6.12.0.
#  Changes made here are lost.
#
#  Qt means QOpcUaGenericStructHandlerPrivate to be private: it declares the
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
from ..QtCore import QObjectPrivate, QSet
from . import QOpcUa, QOpcUaGenericStructHandler

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Never, Optional, Tuple

  from ..QtCore import QVariant
  from . import QOpcUaBinaryDataEncoding, QOpcUaClient, QOpcUaEnumDefinition
  from . import QOpcUaExtensionObject, QOpcUaGenericStructValue
  from . import QOpcUaInternalDataTypeNode, QOpcUaStructureDefinition
else:
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  QOpcUaBinaryDataEncoding = WAIT['QOpcUaBinaryDataEncoding']
  QOpcUaClient = WAIT['QOpcUaClient']
  QOpcUaEnumDefinition = WAIT['QOpcUaEnumDefinition']
  QOpcUaExtensionObject = WAIT['QOpcUaExtensionObject']
  QOpcUaGenericStructValue = WAIT['QOpcUaGenericStructValue']
  QOpcUaInternalDataTypeNode = WAIT['QOpcUaInternalDataTypeNode']
  QOpcUaStructureDefinition = WAIT['QOpcUaStructureDefinition']
  QVariant = WAIT['QVariant']

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class QOpcUaGenericStructHandlerPrivate(QObjectPrivate):
  """
  The cute side of Qt's QOpcUaGenericStructHandlerPrivate: a plain Python
  object standing in front of one C++ QOpcUaGenericStructHandlerPrivate.

  It is built on the cute 'QObjectPrivate', as Qt's
  QOpcUaGenericStructHandlerPrivate is built on Qt's QObjectPrivate, and has
  everything that class has.

  What exists
  -----------

  Every function of Qt's QOpcUaGenericStructHandlerPrivate that has a ritual
  and that Python can call so far, 25 names in all: 'q_func', 'decode',
  'encode', 'createGenericStructValueForTypeId',
  'structureDefinitionForBinaryEncodingId', 'structureDefinitionForTypeId',
  'enumDefinitionForTypeId', 'typeNameForBinaryEncodingId',
  'typeNameForTypeId', 'dataTypeKindForTypeId', 'typeIdForBinaryEncodingId',
  'isAbstractTypeId', 'decodeStructInternal', 'decodeKnownTypesInternal',
  'encodeStructInternal', 'encodeKnownTypesInternal', 'handleFinished',
  'addCustomStructureDefinition', 'addCustomEnumDefinition', 'initialized',
  'handleInitializeFinished', 'processDataTypeRecursive',
  'processStructRecursive', 'processEnumRecursive',
  'processSubtypeOfKnownTypeRecursive'. It can be made from Python, in 1 way;
  see '__init__'. The data members of Qt's QOpcUaGenericStructHandlerPrivate
  that Python can read are attributes, 6 in all: 'm_client',
  'm_finishedCount', 'm_hasError', 'm_abstractTypeIds', 'm_maxNestingLevel',
  'm_initialized'; see the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'const QOpcUaGenericStructHandler
    *QOpcUaGenericStructHandlerPrivate::q_func() const': takes in Python what
    'QOpcUaGenericStructHandler *QOpcUaGenericStructHandlerPrivate::q_func()'
    takes.
  - Qt's 'writes the data member QPointer<QOpcUaClient>
    QOpcUaGenericStructHandlerPrivate::m_client': a data member of a type
    Python has no way to hand over yet.

  What has no ritual
  ------------------

  6 of the 33 functions Qt declares: 2 forbidden; 2 a template; 1 cannot be
  called and cannot be called through the meta-object and cannot be copied; 1
  leans on 'QOpcUaInternalDataTypeNode.

  What to expect
  --------------

  - The C++ QOpcUaGenericStructHandlerPrivate is created at the first use,
    not by 'QOpcUaGenericStructHandlerPrivate(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++ QOpcUaGenericStructHandlerPrivate.
  - Each name of Qt's QOpcUaGenericStructHandlerPrivate that has no cute
    function yet, 'decodeArrayOrScalar', 'encodeArrayOrScalar', 'initialize',
    'initializeFinished', holds a function that raises 'NotImplementedError',
    and its docstring says why.
  """

  #  The classes Qt writes inside QOpcUaGenericStructHandlerPrivate, each a
  #  class in here as in C++.

  class EnumMapEntry(CuteMixin, metaclass=MetaCute):
    """
    The cute side of Qt's QOpcUaGenericStructHandlerPrivate::EnumMapEntry: a
    plain Python object standing in front of one C++
    QOpcUaGenericStructHandlerPrivate::EnumMapEntry.

    C++ hands a QOpcUaGenericStructHandlerPrivate::EnumMapEntry around as a
    copy, so every C++ QOpcUaGenericStructHandlerPrivate::EnumMapEntry behind
    a cute one is Python's own: it is removed, by the ritual named in
    '__delete_ritual__', when the cute object goes.

    What exists
    -----------

    No function of Qt's QOpcUaGenericStructHandlerPrivate::EnumMapEntry yet.
    It can be made from Python, in 2 ways; see '__init__'. The data members
    of Qt's QOpcUaGenericStructHandlerPrivate::EnumMapEntry that Python can
    read are attributes, 4 in all: 'name', 'nodeId', 'isAbstract',
    'enumDefinition'; see the section 'NAMESPACE'.

    What has a ritual and is left out, and why
    ------------------------------------------

    - Qt's
      'QOpcUaGenericStructHandlerPrivate::EnumMapEntry::~EnumMapEntry()': the
      destructor: Python removes its C++
      QOpcUaGenericStructHandlerPrivate::EnumMapEntry by it, and has no other
      use for it.

    What to expect
    --------------

    - The C++ QOpcUaGenericStructHandlerPrivate::EnumMapEntry is created at
      the first use, not by
      'QOpcUaGenericStructHandlerPrivate::EnumMapEntry(...)'.
    - A wrong argument is refused in Python, with 'DispatchException', and
      never reaches C++.
    - None is taken wherever Qt takes an object by its address, or text as C
      has it, and is passed on as nothing. Whether Qt can do with nothing
      there is as in C++.
    - A function giving a QOpcUaGenericStructHandlerPrivate::EnumMapEntry
      back gives a copy the ritual made for Python, in a new cute
      QOpcUaGenericStructHandlerPrivate::EnumMapEntry.
    """

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    #  Class Variables
    #  The class of Qt this class stands for.
    __qt_class__ = 'QOpcUaGenericStructHandlerPrivate::EnumMapEntry'

    #  Qt's '~QOpcUaGenericStructHandlerPrivate::EnumMapEntry()'. Naming it
    #  makes this a value class: Python owns every C++
    #  QOpcUaGenericStructHandlerPrivate::EnumMapEntry behind a cute one, and
    #  removes it by this ritual.
    __delete_ritual__ = (
        'ritual_ZN33QOpcUaGenericStructHandlerPrivate12EnumMapEntryD1Ev')

    #  Fallback Variables

    #  Private Variables

    #  Public Variables
    #  The data members of Qt's
    #  QOpcUaGenericStructHandlerPrivate::EnumMapEntry, each read and written
    #  by rituals of its own. A member that is a value of a class is read in
    #  place: what reading it gives stands for the member itself, so a change
    #  made through it changes this object, as in C++. One that cannot be
    #  changed has no function writing it, and writing it is refused.
    name = Field()
    nodeId = Field()
    isAbstract = Field()
    enumDefinition = Field()

    #  Virtual Variables

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @name.GET
    def _getName(self) -> str:
      """
      Reads Qt's data member 'QString
      QOpcUaGenericStructHandlerPrivate::EnumMapEntry::name'.
      """
      #  reads the data member QString
      #      QOpcUaGenericStructHandlerPrivate::EnumMapEntry::name
      return self.uglySide.call(
          'ritual_get_33QOpcUaGenericStructHandlerPrivate12EnumMapEntry4nam'
          'e',
      )

    @nodeId.GET
    def _getNodeId(self) -> str:
      """
      Reads Qt's data member 'QString
      QOpcUaGenericStructHandlerPrivate::EnumMapEntry::nodeId'.
      """
      #  reads the data member QString
      #      QOpcUaGenericStructHandlerPrivate::EnumMapEntry::nodeId
      return self.uglySide.call(
          'ritual_get_33QOpcUaGenericStructHandlerPrivate12EnumMapEntry6nod'
          'eId',
      )

    @isAbstract.GET
    def _getIsAbstract(self) -> bool:
      """
      Reads Qt's data member 'bool
      QOpcUaGenericStructHandlerPrivate::EnumMapEntry::isAbstract'.
      """
      #  reads the data member bool
      #      QOpcUaGenericStructHandlerPrivate::EnumMapEntry::isAbstract
      return self.uglySide.call(
          'ritual_get_33QOpcUaGenericStructHandlerPrivate12EnumMapEntry10is'
          'Abstract',
      )

    @enumDefinition.GET
    def _getEnumDefinition(self) -> QOpcUaEnumDefinition:
      """
      Reads Qt's data member 'QOpcUaEnumDefinition
      QOpcUaGenericStructHandlerPrivate::EnumMapEntry::enumDefinition' in
      place: what it gives stands for the member itself, and a change made
      through it changes this
      QOpcUaGenericStructHandlerPrivate::EnumMapEntry. It keeps this object
      alive while it is held.
      """
      #  reads the data member QOpcUaEnumDefinition
      #      QOpcUaGenericStructHandlerPrivate::EnumMapEntry::enumDefinition
      address = self.uglySide.call(
          'ritual_get_33QOpcUaGenericStructHandlerPrivate12EnumMapEntry14en'
          'umDefinition',
      )
      from . import QOpcUaEnumDefinition
      return QOpcUaEnumDefinition._cuteInside(address, self)

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @name.SET
    def _setName(self, value: str) -> None:
      """
      Writes Qt's data member 'QString
      QOpcUaGenericStructHandlerPrivate::EnumMapEntry::name'. Anything but
      what the member holds is refused with 'TypeException'.
      """
      if not isinstance(value, str):
        raise TypeException('name', value, str)
      #  writes the data member QString
      #      QOpcUaGenericStructHandlerPrivate::EnumMapEntry::name
      self.uglySide.call(
          'ritual_set_33QOpcUaGenericStructHandlerPrivate12EnumMapEntry4nam'
          'e',
          value,
      )

    @nodeId.SET
    def _setNodeId(self, value: str) -> None:
      """
      Writes Qt's data member 'QString
      QOpcUaGenericStructHandlerPrivate::EnumMapEntry::nodeId'. Anything but
      what the member holds is refused with 'TypeException'.
      """
      if not isinstance(value, str):
        raise TypeException('nodeId', value, str)
      #  writes the data member QString
      #      QOpcUaGenericStructHandlerPrivate::EnumMapEntry::nodeId
      self.uglySide.call(
          'ritual_set_33QOpcUaGenericStructHandlerPrivate12EnumMapEntry6nod'
          'eId',
          value,
      )

    @isAbstract.SET
    def _setIsAbstract(self, value: bool) -> None:
      """
      Writes Qt's data member 'bool
      QOpcUaGenericStructHandlerPrivate::EnumMapEntry::isAbstract'. Anything
      but what the member holds is refused with 'TypeException'.
      """
      if not isinstance(value, bool):
        raise TypeException('isAbstract', value, bool)
      #  writes the data member bool
      #      QOpcUaGenericStructHandlerPrivate::EnumMapEntry::isAbstract
      self.uglySide.call(
          'ritual_set_33QOpcUaGenericStructHandlerPrivate12EnumMapEntry10is'
          'Abstract',
          value,
      )

    @enumDefinition.SET
    def _setEnumDefinition(self, value: QOpcUaEnumDefinition) -> None:
      """
      Writes Qt's data member 'QOpcUaEnumDefinition
      QOpcUaGenericStructHandlerPrivate::EnumMapEntry::enumDefinition'.
      Anything but what the member holds is refused with 'TypeException'.
      """
      from . import QOpcUaEnumDefinition
      if not isinstance(value, QOpcUaEnumDefinition):
        raise TypeException('enumDefinition', value, QOpcUaEnumDefinition)
      #  writes the data member QOpcUaEnumDefinition
      #      QOpcUaGenericStructHandlerPrivate::EnumMapEntry::enumDefinition
      self.uglySide.call(
          'ritual_set_33QOpcUaGenericStructHandlerPrivate12EnumMapEntry14en'
          'umDefinition',
          self._valueOf(value),
      )

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    def __copy__(self) -> EnumMapEntry:
      """
      Gives a new QOpcUaGenericStructHandlerPrivate::EnumMapEntry made by
      Qt's copy constructor: a C++
      QOpcUaGenericStructHandlerPrivate::EnumMapEntry of its own, which
      Python owns, holding what this one holds.
      """
      return QOpcUaGenericStructHandlerPrivate.EnumMapEntry(self)

    def __deepcopy__(self, memo: dict) -> EnumMapEntry:
      """As '__copy__': C++ copies a QOpcUaGenericStructHandlerPrivate::EnumMapEntry whole."""
      return QOpcUaGenericStructHandlerPrivate.EnumMapEntry(self)

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @overload()
    def __init__(self) -> None:
      """
      Notes what was given, for Qt's
      'QOpcUaGenericStructHandlerPrivate::EnumMapEntry::EnumMapEntry()',
      which is called at the first use.

      Qt's own words:
      https://doc.qt.io/qt-6/qopcuagenericstructhandlerprivate-enummapentry.html
      """
      #  QOpcUaGenericStructHandlerPrivate::EnumMapEntry::EnumMapEntry()
      self._noteCreation(
          QOpcUaGenericStructHandlerPrivate.EnumMapEntry,
          lambda: Rituals.callFrom(
              'QtOpcUa',
              'ritual_ZN33QOpcUaGenericStructHandlerPrivate12EnumMapEntryC1'
              'Ev',
          ))

    @overload(THIS)
    def __init__(
        self,
        other: QOpcUaGenericStructHandlerPrivate.EnumMapEntry,
    ) -> None:
      """
      Notes what was given, for Qt's
      'QOpcUaGenericStructHandlerPrivate::EnumMapEntry::EnumMapEntry(const
      QOpcUaGenericStructHandlerPrivate::EnumMapEntry &other)', which is
      called at the first use.

      Qt's own words:
      https://doc.qt.io/qt-6/qopcuagenericstructhandlerprivate-enummapentry.html

      Parameters
      ----------

      other : QOpcUaGenericStructHandlerPrivate.EnumMapEntry
        Passed on as a value: Qt reads the C++
        QOpcUaGenericStructHandlerPrivate::EnumMapEntry, which stays Python's
        own.
      """
      #  QOpcUaGenericStructHandlerPrivate::EnumMapEntry::EnumMapEntry(const
      #      QOpcUaGenericStructHandlerPrivate::EnumMapEntry &other)
      self._noteCreation(
          QOpcUaGenericStructHandlerPrivate.EnumMapEntry,
          lambda: Rituals.callFrom(
              'QtOpcUa',
              'ritual_ZN33QOpcUaGenericStructHandlerPrivate12EnumMapEntryC1'
              'ERKS0_',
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

  class StructMapEntry(CuteMixin, metaclass=MetaCute):
    """
    The cute side of Qt's QOpcUaGenericStructHandlerPrivate::StructMapEntry:
    a plain Python object standing in front of one C++
    QOpcUaGenericStructHandlerPrivate::StructMapEntry.

    C++ hands a QOpcUaGenericStructHandlerPrivate::StructMapEntry around as a
    copy, so every C++ QOpcUaGenericStructHandlerPrivate::StructMapEntry
    behind a cute one is Python's own: it is removed, by the ritual named in
    '__delete_ritual__', when the cute object goes.

    What exists
    -----------

    No function of Qt's QOpcUaGenericStructHandlerPrivate::StructMapEntry
    yet. It can be made from Python, in 2 ways; see '__init__'. The data
    members of Qt's QOpcUaGenericStructHandlerPrivate::StructMapEntry that
    Python can read are attributes, 4 in all: 'name', 'nodeId', 'isAbstract',
    'structureDefinition'; see the section 'NAMESPACE'.

    What has a ritual and is left out, and why
    ------------------------------------------

    - Qt's
      'QOpcUaGenericStructHandlerPrivate::StructMapEntry::~StructMapEntry()':
      the destructor: Python removes its C++
      QOpcUaGenericStructHandlerPrivate::StructMapEntry by it, and has no
      other use for it.

    What to expect
    --------------

    - The C++ QOpcUaGenericStructHandlerPrivate::StructMapEntry is created at
      the first use, not by
      'QOpcUaGenericStructHandlerPrivate::StructMapEntry(...)'.
    - A wrong argument is refused in Python, with 'DispatchException', and
      never reaches C++.
    - None is taken wherever Qt takes an object by its address, or text as C
      has it, and is passed on as nothing. Whether Qt can do with nothing
      there is as in C++.
    - A function giving a QOpcUaGenericStructHandlerPrivate::StructMapEntry
      back gives a copy the ritual made for Python, in a new cute
      QOpcUaGenericStructHandlerPrivate::StructMapEntry.
    """

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    #  Class Variables
    #  The class of Qt this class stands for.
    __qt_class__ = 'QOpcUaGenericStructHandlerPrivate::StructMapEntry'

    #  Qt's '~QOpcUaGenericStructHandlerPrivate::StructMapEntry()'. Naming it
    #  makes this a value class: Python owns every C++
    #  QOpcUaGenericStructHandlerPrivate::StructMapEntry behind a cute one,
    #  and removes it by this ritual.
    __delete_ritual__ = (
        'ritual_ZN33QOpcUaGenericStructHandlerPrivate14StructMapEntryD1Ev')

    #  Fallback Variables

    #  Private Variables

    #  Public Variables
    #  The data members of Qt's
    #  QOpcUaGenericStructHandlerPrivate::StructMapEntry, each read and
    #  written by rituals of its own. A member that is a value of a class is
    #  read in place: what reading it gives stands for the member itself, so
    #  a change made through it changes this object, as in C++. One that
    #  cannot be changed has no function writing it, and writing it is
    #  refused.
    name = Field()
    nodeId = Field()
    isAbstract = Field()
    structureDefinition = Field()

    #  Virtual Variables

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @name.GET
    def _getName(self) -> str:
      """
      Reads Qt's data member 'QString
      QOpcUaGenericStructHandlerPrivate::StructMapEntry::name'.
      """
      #  reads the data member QString
      #      QOpcUaGenericStructHandlerPrivate::StructMapEntry::name
      return self.uglySide.call(
          'ritual_get_33QOpcUaGenericStructHandlerPrivate14StructMapEntry4n'
          'ame',
      )

    @nodeId.GET
    def _getNodeId(self) -> str:
      """
      Reads Qt's data member 'QString
      QOpcUaGenericStructHandlerPrivate::StructMapEntry::nodeId'.
      """
      #  reads the data member QString
      #      QOpcUaGenericStructHandlerPrivate::StructMapEntry::nodeId
      return self.uglySide.call(
          'ritual_get_33QOpcUaGenericStructHandlerPrivate14StructMapEntry6n'
          'odeId',
      )

    @isAbstract.GET
    def _getIsAbstract(self) -> bool:
      """
      Reads Qt's data member 'bool
      QOpcUaGenericStructHandlerPrivate::StructMapEntry::isAbstract'.
      """
      #  reads the data member bool
      #      QOpcUaGenericStructHandlerPrivate::StructMapEntry::isAbstract
      return self.uglySide.call(
          'ritual_get_33QOpcUaGenericStructHandlerPrivate14StructMapEntry10'
          'isAbstract',
      )

    @structureDefinition.GET
    def _getStructureDefinition(self) -> QOpcUaStructureDefinition:
      """
      Reads Qt's data member 'QOpcUaStructureDefinition
      QOpcUaGenericStructHandlerPrivate::StructMapEntry::structureDefinition'
      in place: what it gives stands for the member itself, and a change made
      through it changes this
      QOpcUaGenericStructHandlerPrivate::StructMapEntry. It keeps this object
      alive while it is held.
      """
      #  reads the data member QOpcUaStructureDefinition
      #      QOpcUaGenericStructHandlerPrivate::StructMapEntry::
      #      structureDefinition
      address = self.uglySide.call(
          'ritual_get_33QOpcUaGenericStructHandlerPrivate14StructMapEntry19'
          'structureDefinition',
      )
      from . import QOpcUaStructureDefinition
      return QOpcUaStructureDefinition._cuteInside(address, self)

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @name.SET
    def _setName(self, value: str) -> None:
      """
      Writes Qt's data member 'QString
      QOpcUaGenericStructHandlerPrivate::StructMapEntry::name'. Anything but
      what the member holds is refused with 'TypeException'.
      """
      if not isinstance(value, str):
        raise TypeException('name', value, str)
      #  writes the data member QString
      #      QOpcUaGenericStructHandlerPrivate::StructMapEntry::name
      self.uglySide.call(
          'ritual_set_33QOpcUaGenericStructHandlerPrivate14StructMapEntry4n'
          'ame',
          value,
      )

    @nodeId.SET
    def _setNodeId(self, value: str) -> None:
      """
      Writes Qt's data member 'QString
      QOpcUaGenericStructHandlerPrivate::StructMapEntry::nodeId'. Anything
      but what the member holds is refused with 'TypeException'.
      """
      if not isinstance(value, str):
        raise TypeException('nodeId', value, str)
      #  writes the data member QString
      #      QOpcUaGenericStructHandlerPrivate::StructMapEntry::nodeId
      self.uglySide.call(
          'ritual_set_33QOpcUaGenericStructHandlerPrivate14StructMapEntry6n'
          'odeId',
          value,
      )

    @isAbstract.SET
    def _setIsAbstract(self, value: bool) -> None:
      """
      Writes Qt's data member 'bool
      QOpcUaGenericStructHandlerPrivate::StructMapEntry::isAbstract'.
      Anything but what the member holds is refused with 'TypeException'.
      """
      if not isinstance(value, bool):
        raise TypeException('isAbstract', value, bool)
      #  writes the data member bool
      #      QOpcUaGenericStructHandlerPrivate::StructMapEntry::isAbstract
      self.uglySide.call(
          'ritual_set_33QOpcUaGenericStructHandlerPrivate14StructMapEntry10'
          'isAbstract',
          value,
      )

    @structureDefinition.SET
    def _setStructureDefinition(
        self,
        value: QOpcUaStructureDefinition,
    ) -> None:
      """
      Writes Qt's data member 'QOpcUaStructureDefinition
      QOpcUaGenericStructHandlerPrivate::StructMapEntry::structureDefinition'.
      Anything but what the member holds is refused with 'TypeException'.
      """
      from . import QOpcUaStructureDefinition
      if not isinstance(value, QOpcUaStructureDefinition):
        raise TypeException(
            'structureDefinition', value, QOpcUaStructureDefinition)
      #  writes the data member QOpcUaStructureDefinition
      #      QOpcUaGenericStructHandlerPrivate::StructMapEntry::
      #      structureDefinition
      self.uglySide.call(
          'ritual_set_33QOpcUaGenericStructHandlerPrivate14StructMapEntry19'
          'structureDefinition',
          self._valueOf(value),
      )

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    def __copy__(self) -> StructMapEntry:
      """
      Gives a new QOpcUaGenericStructHandlerPrivate::StructMapEntry made by
      Qt's copy constructor: a C++
      QOpcUaGenericStructHandlerPrivate::StructMapEntry of its own, which
      Python owns, holding what this one holds.
      """
      return QOpcUaGenericStructHandlerPrivate.StructMapEntry(self)

    def __deepcopy__(self, memo: dict) -> StructMapEntry:
      """As '__copy__': C++ copies a QOpcUaGenericStructHandlerPrivate::StructMapEntry whole."""
      return QOpcUaGenericStructHandlerPrivate.StructMapEntry(self)

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @overload()
    def __init__(self) -> None:
      """
      Notes what was given, for Qt's
      'QOpcUaGenericStructHandlerPrivate::StructMapEntry::StructMapEntry()',
      which is called at the first use.

      Qt's own words:
      https://doc.qt.io/qt-6/qopcuagenericstructhandlerprivate-structmapentry.html
      """
      #  QOpcUaGenericStructHandlerPrivate::StructMapEntry::StructMapEntry()
      self._noteCreation(
          QOpcUaGenericStructHandlerPrivate.StructMapEntry,
          lambda: Rituals.callFrom(
              'QtOpcUa',
              'ritual_ZN33QOpcUaGenericStructHandlerPrivate14StructMapEntry'
              'C1Ev',
          ))

    @overload(THIS)
    def __init__(
        self,
        other: QOpcUaGenericStructHandlerPrivate.StructMapEntry,
    ) -> None:
      """
      Notes what was given, for Qt's
      'QOpcUaGenericStructHandlerPrivate::StructMapEntry::StructMapEntry(
      const QOpcUaGenericStructHandlerPrivate::StructMapEntry &other)', which
      is called at the first use.

      Qt's own words:
      https://doc.qt.io/qt-6/qopcuagenericstructhandlerprivate-structmapentry.html

      Parameters
      ----------

      other : QOpcUaGenericStructHandlerPrivate.StructMapEntry
        Passed on as a value: Qt reads the C++
        QOpcUaGenericStructHandlerPrivate::StructMapEntry, which stays
        Python's own.
      """
      #  QOpcUaGenericStructHandlerPrivate::StructMapEntry::
      #      StructMapEntry(const
      #      QOpcUaGenericStructHandlerPrivate::StructMapEntry &other)
      self._noteCreation(
          QOpcUaGenericStructHandlerPrivate.StructMapEntry,
          lambda: Rituals.callFrom(
              'QtOpcUa',
              'ritual_ZN33QOpcUaGenericStructHandlerPrivate14StructMapEntry'
              'C1ERKS0_',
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
  __qt_class__ = 'QOpcUaGenericStructHandlerPrivate'
  #  The signals Qt declares in QOpcUaGenericStructHandlerPrivate, by name;
  #  'MetaCute' makes each a 'Signal'.
  __qt_signals__ = ('initializeFinished',)

  #  What C++ makes a QOpcUaGenericStructHandlerPrivate of, unasked, where a
  #  QOpcUaGenericStructHandlerPrivate is taken: the one argument of each
  #  constructor Qt does not declare 'explicit'. A call given one of these
  #  where a QOpcUaGenericStructHandlerPrivate is taken makes one of it; see
  #  'CuteSpace'.
  __implicit_from__ = ('QOpcUaClient',)

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QOpcUaGenericStructHandlerPrivate, each read
  #  and written by rituals of its own. A member that is a value of a class
  #  is read in place: what reading it gives stands for the member itself, so
  #  a change made through it changes this object, as in C++. One that cannot
  #  be changed has no function writing it, and writing it is refused.
  m_client = Field()
  m_finishedCount = Field()
  m_hasError = Field()
  m_abstractTypeIds = Field()
  m_maxNestingLevel = Field()
  m_initialized = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_client.GET
  def _getM_client(self) -> Optional[QOpcUaClient]:
    """
    Reads Qt's data member 'QPointer<QOpcUaClient>
    QOpcUaGenericStructHandlerPrivate::m_client'.
    """
    #  reads the data member QPointer<QOpcUaClient>
    #      QOpcUaGenericStructHandlerPrivate::m_client
    address = self.uglySide.call(
        'ritual_get_33QOpcUaGenericStructHandlerPrivate8m_client',
    )
    from . import QOpcUaClient
    return QOpcUaClient._cuteAt(address)

  @m_finishedCount.GET
  def _getM_finishedCount(self) -> int:
    """
    Reads Qt's data member 'int
    QOpcUaGenericStructHandlerPrivate::m_finishedCount'.
    """
    #  reads the data member int
    #      QOpcUaGenericStructHandlerPrivate::m_finishedCount
    return self.uglySide.call(
        'ritual_get_33QOpcUaGenericStructHandlerPrivate15m_finishedCount',
    )

  @m_hasError.GET
  def _getM_hasError(self) -> bool:
    """
    Reads Qt's data member 'bool
    QOpcUaGenericStructHandlerPrivate::m_hasError'.
    """
    #  reads the data member bool
    #      QOpcUaGenericStructHandlerPrivate::m_hasError
    return self.uglySide.call(
        'ritual_get_33QOpcUaGenericStructHandlerPrivate10m_hasError',
    )

  @m_abstractTypeIds.GET
  def _getM_abstractTypeIds(self) -> QSet[str]:
    """
    Reads Qt's data member 'QSet<QString>
    QOpcUaGenericStructHandlerPrivate::m_abstractTypeIds' in place: what it
    gives stands for the member itself, and a change made through it changes
    this QOpcUaGenericStructHandlerPrivate. It keeps this object alive while
    it is held.
    """
    #  reads the data member QSet<QString>
    #      QOpcUaGenericStructHandlerPrivate::m_abstractTypeIds
    address = self.uglySide.call(
        'ritual_get_33QOpcUaGenericStructHandlerPrivate17m_abstractTypeIds',
    )
    return QSet[str]._cuteInside(address, self)

  @m_maxNestingLevel.GET
  def _getM_maxNestingLevel(self) -> int:
    """
    Reads Qt's data member 'int
    QOpcUaGenericStructHandlerPrivate::m_maxNestingLevel'.
    """
    #  reads the data member const int
    #      QOpcUaGenericStructHandlerPrivate::m_maxNestingLevel
    return self.uglySide.call(
        'ritual_get_33QOpcUaGenericStructHandlerPrivate17m_maxNestingLevel',
    )

  @m_initialized.GET
  def _getM_initialized(self) -> bool:
    """
    Reads Qt's data member 'bool
    QOpcUaGenericStructHandlerPrivate::m_initialized'.
    """
    #  reads the data member bool
    #      QOpcUaGenericStructHandlerPrivate::m_initialized
    return self.uglySide.call(
        'ritual_get_33QOpcUaGenericStructHandlerPrivate13m_initialized',
    )

  @overload(QOpcUaExtensionObject, bool)
  def decode(
      self,
      extensionObject: QOpcUaExtensionObject,
      success: bool,
  ) -> Tuple[QOpcUaGenericStructValue, bool]:
    """
    Calls Qt's 'QOpcUaGenericStructValue
    QOpcUaGenericStructHandlerPrivate::decode(const QOpcUaExtensionObject
    &extensionObject, bool &success) const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopcuagenericstructhandlerprivate.html#decode

    Parameters
    ----------

    extensionObject : QOpcUaExtensionObject
      Passed on as a value: Qt reads the C++ QOpcUaExtensionObject, which
      stays Python's own.

    success : bool
      Qt reads it and may change it: the number as Qt left it is given back
      after the result.

    Returns
    -------

    Tuple[QOpcUaGenericStructValue, bool]
      A new cute QOpcUaGenericStructValue around the copy Qt gave back.
      Python owns it. Then what Qt left in 'success'.
    """
    #  QOpcUaGenericStructValue
    #      QOpcUaGenericStructHandlerPrivate::decode(const
    #      QOpcUaExtensionObject &extensionObject, bool &success) const
    success = ctypes.c_bool(success)
    address = self.uglySide.call(
        'ritual_ZNK33QOpcUaGenericStructHandlerPrivate6decodeERK21QOpcUaExt'
        'ensionObjectRb',
        self._valueOf(extensionObject), ctypes.addressof(success),
    )
    from . import QOpcUaGenericStructValue
    given = QOpcUaGenericStructValue._cuteOwning(address)
    return given, success.value

  @overload(str)
  def structureDefinitionForBinaryEncodingId(
      self,
      id: str,
  ) -> QOpcUaStructureDefinition:
    """
    Calls Qt's 'QOpcUaStructureDefinition QOpcUaGenericStructHandlerPrivate::
    structureDefinitionForBinaryEncodingId(const QString &id) const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopcuagenericstructhandlerprivate.html

    Parameters
    ----------

    id : str
      Passed on as it is: a QString is made of it for the call.

    Returns
    -------

    QOpcUaStructureDefinition
      A new cute QOpcUaStructureDefinition around the copy Qt gave back.
      Python owns it.
    """
    #  QOpcUaStructureDefinition QOpcUaGenericStructHandlerPrivate::
    #      structureDefinitionForBinaryEncodingId(const QString &id) const
    address = self.uglySide.call(
        'ritual_ZNK33QOpcUaGenericStructHandlerPrivate38structureDefinition'
        'ForBinaryEncodingIdERK7QString',
        id,
    )
    from . import QOpcUaStructureDefinition
    return QOpcUaStructureDefinition._cuteOwning(address)

  @overload(str)
  def structureDefinitionForTypeId(
      self,
      id: str,
  ) -> QOpcUaStructureDefinition:
    """
    Calls Qt's 'QOpcUaStructureDefinition
    QOpcUaGenericStructHandlerPrivate::structureDefinitionForTypeId(const
    QString &id) const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopcuagenericstructhandlerprivate.html

    Parameters
    ----------

    id : str
      Passed on as it is: a QString is made of it for the call.

    Returns
    -------

    QOpcUaStructureDefinition
      A new cute QOpcUaStructureDefinition around the copy Qt gave back.
      Python owns it.
    """
    #  QOpcUaStructureDefinition
    #      QOpcUaGenericStructHandlerPrivate::structureDefinitionForTypeId(
    #      const QString &id) const
    address = self.uglySide.call(
        'ritual_ZNK33QOpcUaGenericStructHandlerPrivate28structureDefinition'
        'ForTypeIdERK7QString',
        id,
    )
    from . import QOpcUaStructureDefinition
    return QOpcUaStructureDefinition._cuteOwning(address)

  @overload(str)
  def enumDefinitionForTypeId(self, id: str) -> QOpcUaEnumDefinition:
    """
    Calls Qt's 'QOpcUaEnumDefinition
    QOpcUaGenericStructHandlerPrivate::enumDefinitionForTypeId(const QString
    &id) const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopcuagenericstructhandlerprivate.html

    Parameters
    ----------

    id : str
      Passed on as it is: a QString is made of it for the call.

    Returns
    -------

    QOpcUaEnumDefinition
      A new cute QOpcUaEnumDefinition around the copy Qt gave back. Python
      owns it.
    """
    #  QOpcUaEnumDefinition
    #      QOpcUaGenericStructHandlerPrivate::enumDefinitionForTypeId(const
    #      QString &id) const
    address = self.uglySide.call(
        'ritual_ZNK33QOpcUaGenericStructHandlerPrivate23enumDefinitionForTy'
        'peIdERK7QString',
        id,
    )
    from . import QOpcUaEnumDefinition
    return QOpcUaEnumDefinition._cuteOwning(address)

  @overload(str)
  def typeNameForBinaryEncodingId(self, id: str) -> str:
    """
    Calls Qt's 'QString
    QOpcUaGenericStructHandlerPrivate::typeNameForBinaryEncodingId(const
    QString &id) const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopcuagenericstructhandlerprivate.html

    Parameters
    ----------

    id : str
      Passed on as it is: a QString is made of it for the call.

    Returns
    -------

    str
      The text Qt gave back.
    """
    #  QString
    #      QOpcUaGenericStructHandlerPrivate::typeNameForBinaryEncodingId(
    #      const QString &id) const
    return self.uglySide.call(
        'ritual_ZNK33QOpcUaGenericStructHandlerPrivate27typeNameForBinaryEn'
        'codingIdERK7QString',
        id,
    )

  @overload(str)
  def typeNameForTypeId(self, id: str) -> str:
    """
    Calls Qt's 'QString
    QOpcUaGenericStructHandlerPrivate::typeNameForTypeId(const QString &id)
    const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopcuagenericstructhandlerprivate.html

    Parameters
    ----------

    id : str
      Passed on as it is: a QString is made of it for the call.

    Returns
    -------

    str
      The text Qt gave back.
    """
    #  QString QOpcUaGenericStructHandlerPrivate::typeNameForTypeId(const
    #      QString &id) const
    return self.uglySide.call(
        'ritual_ZNK33QOpcUaGenericStructHandlerPrivate17typeNameForTypeIdER'
        'K7QString',
        id,
    )

  @overload(str)
  def dataTypeKindForTypeId(
      self,
      id: str,
  ) -> QOpcUaGenericStructHandler.DataTypeKind:
    """
    Calls Qt's 'QOpcUaGenericStructHandler::DataTypeKind
    QOpcUaGenericStructHandlerPrivate::dataTypeKindForTypeId(const QString
    &id) const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopcuagenericstructhandlerprivate.html

    Parameters
    ----------

    id : str
      Passed on as it is: a QString is made of it for the call.

    Returns
    -------

    QOpcUaGenericStructHandler.DataTypeKind
      The member standing for the number Qt gave back. For a number Qt gives
      no name it is the member without a name that
      'QOpcUaGenericStructHandler.DataTypeKind(number)' gives.
    """
    #  QOpcUaGenericStructHandler::DataTypeKind
    #      QOpcUaGenericStructHandlerPrivate::dataTypeKindForTypeId(const
    #      QString &id) const
    return QOpcUaGenericStructHandler.DataTypeKind(self.uglySide.call(
        'ritual_ZNK33QOpcUaGenericStructHandlerPrivate21dataTypeKindForType'
        'IdERK7QString',
        id,
    ))

  @overload(str)
  def typeIdForBinaryEncodingId(self, id: str) -> str:
    """
    Calls Qt's 'QString
    QOpcUaGenericStructHandlerPrivate::typeIdForBinaryEncodingId(const
    QString &id) const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopcuagenericstructhandlerprivate.html

    Parameters
    ----------

    id : str
      Passed on as it is: a QString is made of it for the call.

    Returns
    -------

    str
      The text Qt gave back.
    """
    #  QString
    #      QOpcUaGenericStructHandlerPrivate::typeIdForBinaryEncodingId(const
    #      QString &id) const
    return self.uglySide.call(
        'ritual_ZNK33QOpcUaGenericStructHandlerPrivate25typeIdForBinaryEnco'
        'dingIdERK7QString',
        id,
    )

  @overload(str)
  def isAbstractTypeId(self, id: str) -> bool:
    """
    Calls Qt's 'bool
    QOpcUaGenericStructHandlerPrivate::isAbstractTypeId(const QString &id)
    const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopcuagenericstructhandlerprivate.html

    Parameters
    ----------

    id : str
      Passed on as it is: a QString is made of it for the call.
    """
    #  bool QOpcUaGenericStructHandlerPrivate::isAbstractTypeId(const QString
    #      &id) const
    return self.uglySide.call(
        'ritual_ZNK33QOpcUaGenericStructHandlerPrivate16isAbstractTypeIdERK'
        '7QString',
        id,
    )

  @overload(QOpcUaBinaryDataEncoding, str, bool, int)
  def decodeStructInternal(
      self,
      decoder: QOpcUaBinaryDataEncoding,
      dataTypeId: str,
      success: bool,
      currentDepth: int,
  ) -> Tuple[QOpcUaGenericStructValue, bool]:
    """
    Calls Qt's 'QOpcUaGenericStructValue
    QOpcUaGenericStructHandlerPrivate::decodeStructInternal(
    QOpcUaBinaryDataEncoding &decoder, const QString &dataTypeId, bool
    &success, int currentDepth) const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopcuagenericstructhandlerprivate.html

    Parameters
    ----------

    decoder : QOpcUaBinaryDataEncoding
      Passed on as the address of its C++ object, which Qt reads and may
      change: the change is seen in the object.

    dataTypeId : str
      Passed on as it is: a QString is made of it for the call.

    success : bool
      Qt reads it and may change it: the number as Qt left it is given back
      after the result.

    currentDepth : int
      Passed on as it is.

    Returns
    -------

    Tuple[QOpcUaGenericStructValue, bool]
      A new cute QOpcUaGenericStructValue around the copy Qt gave back.
      Python owns it. Then what Qt left in 'success'.
    """
    #  QOpcUaGenericStructValue
    #      QOpcUaGenericStructHandlerPrivate::decodeStructInternal(
    #      QOpcUaBinaryDataEncoding &decoder, const QString &dataTypeId, bool
    #      &success, int currentDepth) const
    success = ctypes.c_bool(success)
    address = self.uglySide.call(
        'ritual_ZNK33QOpcUaGenericStructHandlerPrivate20decodeStructInterna'
        'lER24QOpcUaBinaryDataEncodingRK7QStringRbi',
        self._addressOf(decoder), dataTypeId, ctypes.addressof(success),
        currentDepth,
    )
    from . import QOpcUaGenericStructValue
    given = QOpcUaGenericStructValue._cuteOwning(address)
    return given, success.value

  @overload(QOpcUaBinaryDataEncoding, str, int, bool, int)
  def decodeKnownTypesInternal(
      self,
      decoder: QOpcUaBinaryDataEncoding,
      dataTypeId: str,
      valueRank: int,
      success: bool,
      currentDepth: int,
  ) -> Tuple[QVariant, bool]:
    """
    Calls Qt's 'QVariant
    QOpcUaGenericStructHandlerPrivate::decodeKnownTypesInternal(
    QOpcUaBinaryDataEncoding &decoder, const QString &dataTypeId, qint32
    valueRank, bool &success, int currentDepth) const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopcuagenericstructhandlerprivate.html

    Parameters
    ----------

    decoder : QOpcUaBinaryDataEncoding
      Passed on as the address of its C++ object, which Qt reads and may
      change: the change is seen in the object.

    dataTypeId : str
      Passed on as it is: a QString is made of it for the call.

    valueRank : int
      Passed on as it is.

    success : bool
      Qt reads it and may change it: the number as Qt left it is given back
      after the result.

    currentDepth : int
      Passed on as it is.

    Returns
    -------

    Tuple[QVariant, bool]
      A new cute QVariant around the copy Qt gave back. Python owns it. Then
      what Qt left in 'success'.
    """
    #  QVariant QOpcUaGenericStructHandlerPrivate::decodeKnownTypesInternal(
    #      QOpcUaBinaryDataEncoding &decoder, const QString &dataTypeId,
    #      qint32 valueRank, bool &success, int currentDepth) const
    success = ctypes.c_bool(success)
    address = self.uglySide.call(
        'ritual_ZNK33QOpcUaGenericStructHandlerPrivate24decodeKnownTypesInt'
        'ernalER24QOpcUaBinaryDataEncodingRK7QStringiRbi',
        self._addressOf(decoder), dataTypeId, valueRank,
        ctypes.addressof(success), currentDepth,
    )
    from ..QtCore import QVariant
    given = QVariant._cuteOwning(address)
    return given, success.value

  def initialized(self) -> bool:
    """
    Calls Qt's 'bool QOpcUaGenericStructHandlerPrivate::initialized() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopcuagenericstructhandlerprivate.html#initialized
    """
    #  bool QOpcUaGenericStructHandlerPrivate::initialized() const
    return self.uglySide.call(
        'ritual_ZNK33QOpcUaGenericStructHandlerPrivate11initializedEv',
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_finishedCount.SET
  def _setM_finishedCount(self, value: int) -> None:
    """
    Writes Qt's data member 'int
    QOpcUaGenericStructHandlerPrivate::m_finishedCount'. Anything but what
    the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('m_finishedCount', value, int)
    #  writes the data member int
    #      QOpcUaGenericStructHandlerPrivate::m_finishedCount
    self.uglySide.call(
        'ritual_set_33QOpcUaGenericStructHandlerPrivate15m_finishedCount',
        value,
    )

  @m_hasError.SET
  def _setM_hasError(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool
    QOpcUaGenericStructHandlerPrivate::m_hasError'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('m_hasError', value, bool)
    #  writes the data member bool
    #      QOpcUaGenericStructHandlerPrivate::m_hasError
    self.uglySide.call(
        'ritual_set_33QOpcUaGenericStructHandlerPrivate10m_hasError', value,
    )

  @m_abstractTypeIds.SET
  def _setM_abstractTypeIds(self, value: QSet[str]) -> None:
    """
    Writes Qt's data member 'QSet<QString>
    QOpcUaGenericStructHandlerPrivate::m_abstractTypeIds'. Anything but what
    the member holds is refused with 'TypeException'.
    """
    if isinstance(value, (list, tuple)):
      value = QSet[str](value)
    if not isinstance(value, QSet[str]):
      raise TypeException('m_abstractTypeIds', value, QSet[str])
    #  writes the data member QSet<QString>
    #      QOpcUaGenericStructHandlerPrivate::m_abstractTypeIds
    self.uglySide.call(
        'ritual_set_33QOpcUaGenericStructHandlerPrivate17m_abstractTypeIds',
        self._valueOf(value),
    )

  @m_initialized.SET
  def _setM_initialized(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool
    QOpcUaGenericStructHandlerPrivate::m_initialized'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('m_initialized', value, bool)
    #  writes the data member bool
    #      QOpcUaGenericStructHandlerPrivate::m_initialized
    self.uglySide.call(
        'ritual_set_33QOpcUaGenericStructHandlerPrivate13m_initialized',
        value,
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

  @overload(QOpcUaClient)
  @overload(NoneType)
  def __init__(self, client: Optional[QOpcUaClient]) -> None:
    """
    Notes what was given, for Qt's
    'QOpcUaGenericStructHandlerPrivate::QOpcUaGenericStructHandlerPrivate(
    QOpcUaClient *client)', which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qopcuagenericstructhandlerprivate.html

    Parameters
    ----------

    client : Optional[QOpcUaClient]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  QOpcUaGenericStructHandlerPrivate::
    #      QOpcUaGenericStructHandlerPrivate(QOpcUaClient *client)
    self._noteCreation(
        QOpcUaGenericStructHandlerPrivate, lambda: Rituals.callFrom(
            'QtOpcUa',
            'ritual_ZN33QOpcUaGenericStructHandlerPrivateC1EP12QOpcUaClient',
            self._addressOf(client),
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

  def q_func(self) -> Optional[QOpcUaGenericStructHandler]:
    """
    Calls Qt's 'QOpcUaGenericStructHandler
    *QOpcUaGenericStructHandlerPrivate::q_func()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopcuagenericstructhandlerprivate.html#q_func

    Returns
    -------

    Optional[QOpcUaGenericStructHandler]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QOpcUaGenericStructHandler
    #      *QOpcUaGenericStructHandlerPrivate::q_func()
    address = self.uglySide.call(
        'ritual_ZN33QOpcUaGenericStructHandlerPrivate6q_funcEv',
    )
    return QOpcUaGenericStructHandler._cuteAt(address)

  @overload(QOpcUaGenericStructValue, QOpcUaExtensionObject)
  def encode(
      self,
      value: QOpcUaGenericStructValue,
      output: QOpcUaExtensionObject,
  ) -> bool:
    """
    Calls Qt's 'bool QOpcUaGenericStructHandlerPrivate::encode(const
    QOpcUaGenericStructValue &value, QOpcUaExtensionObject &output)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopcuagenericstructhandlerprivate.html#encode

    Parameters
    ----------

    value : QOpcUaGenericStructValue
      Passed on as a value: Qt reads the C++ QOpcUaGenericStructValue, which
      stays Python's own.

    output : QOpcUaExtensionObject
      Passed on as the address of its C++ object, which Qt reads and may
      change: the change is seen in the object.
    """
    #  bool QOpcUaGenericStructHandlerPrivate::encode(const
    #      QOpcUaGenericStructValue &value, QOpcUaExtensionObject &output)
    return self.uglySide.call(
        'ritual_ZN33QOpcUaGenericStructHandlerPrivate6encodeERK24QOpcUaGene'
        'ricStructValueR21QOpcUaExtensionObject',
        self._valueOf(value), self._addressOf(output),
    )

  @overload(str)
  def createGenericStructValueForTypeId(
      self,
      typeId: str,
  ) -> QOpcUaGenericStructValue:
    """
    Calls Qt's 'QOpcUaGenericStructValue
    QOpcUaGenericStructHandlerPrivate::createGenericStructValueForTypeId(
    const QString &typeId)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopcuagenericstructhandlerprivate.html

    Parameters
    ----------

    typeId : str
      Passed on as it is: a QString is made of it for the call.

    Returns
    -------

    QOpcUaGenericStructValue
      A new cute QOpcUaGenericStructValue around the copy Qt gave back.
      Python owns it.
    """
    #  QOpcUaGenericStructValue QOpcUaGenericStructHandlerPrivate::
    #      createGenericStructValueForTypeId(const QString &typeId)
    address = self.uglySide.call(
        'ritual_ZN33QOpcUaGenericStructHandlerPrivate33createGenericStructV'
        'alueForTypeIdERK7QString',
        typeId,
    )
    from . import QOpcUaGenericStructValue
    return QOpcUaGenericStructValue._cuteOwning(address)

  @overload(QOpcUaBinaryDataEncoding, QOpcUaGenericStructValue)
  def encodeStructInternal(
      self,
      encoder: QOpcUaBinaryDataEncoding,
      value: QOpcUaGenericStructValue,
  ) -> bool:
    """
    Calls Qt's 'bool QOpcUaGenericStructHandlerPrivate::encodeStructInternal(
    QOpcUaBinaryDataEncoding &encoder, const QOpcUaGenericStructValue
    &value)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopcuagenericstructhandlerprivate.html

    Parameters
    ----------

    encoder : QOpcUaBinaryDataEncoding
      Passed on as the address of its C++ object, which Qt reads and may
      change: the change is seen in the object.

    value : QOpcUaGenericStructValue
      Passed on as a value: Qt reads the C++ QOpcUaGenericStructValue, which
      stays Python's own.
    """
    #  bool QOpcUaGenericStructHandlerPrivate::encodeStructInternal(
    #      QOpcUaBinaryDataEncoding &encoder, const QOpcUaGenericStructValue
    #      &value)
    return self.uglySide.call(
        'ritual_ZN33QOpcUaGenericStructHandlerPrivate20encodeStructInternal'
        'ER24QOpcUaBinaryDataEncodingRK24QOpcUaGenericStructValue',
        self._addressOf(encoder), self._valueOf(value),
    )

  @overload(QOpcUaBinaryDataEncoding, QVariant, int, str)
  def encodeKnownTypesInternal(
      self,
      encoder: QOpcUaBinaryDataEncoding,
      value: QVariant,
      valueRank: int,
      dataTypeId: str,
  ) -> bool:
    """
    Calls Qt's 'bool
    QOpcUaGenericStructHandlerPrivate::encodeKnownTypesInternal(
    QOpcUaBinaryDataEncoding &encoder, const QVariant &value, qint32
    valueRank, const QString &dataTypeId)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopcuagenericstructhandlerprivate.html

    Parameters
    ----------

    encoder : QOpcUaBinaryDataEncoding
      Passed on as the address of its C++ object, which Qt reads and may
      change: the change is seen in the object.

    value : QVariant
      Passed on as a value: Qt reads the C++ QVariant, which stays Python's
      own.

    valueRank : int
      Passed on as it is.

    dataTypeId : str
      Passed on as it is: a QString is made of it for the call.
    """
    #  bool QOpcUaGenericStructHandlerPrivate::encodeKnownTypesInternal(
    #      QOpcUaBinaryDataEncoding &encoder, const QVariant &value, qint32
    #      valueRank, const QString &dataTypeId)
    return self.uglySide.call(
        'ritual_ZN33QOpcUaGenericStructHandlerPrivate24encodeKnownTypesInte'
        'rnalER24QOpcUaBinaryDataEncodingRK8QVariantiRK7QString',
        self._addressOf(encoder), self._valueOf(value), valueRank,
        dataTypeId,
    )

  @overload(bool)
  def handleFinished(self, success: bool) -> None:
    """
    Calls Qt's 'void QOpcUaGenericStructHandlerPrivate::handleFinished(bool
    success)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopcuagenericstructhandlerprivate.html

    Parameters
    ----------

    success : bool
      Passed on as it is.
    """
    #  void QOpcUaGenericStructHandlerPrivate::handleFinished(bool success)
    self.uglySide.call(
        'ritual_ZN33QOpcUaGenericStructHandlerPrivate14handleFinishedEb',
        success,
    )

  @overload(QOpcUaStructureDefinition, str, str, QOpcUa.IsAbstract)
  def addCustomStructureDefinition(
      self,
      definition: QOpcUaStructureDefinition,
      typeId: str,
      name: str,
      isAbstract: QOpcUa.IsAbstract,
  ) -> bool:
    """
    Calls Qt's 'bool
    QOpcUaGenericStructHandlerPrivate::addCustomStructureDefinition(const
    QOpcUaStructureDefinition &definition, const QString &typeId, const
    QString &name, QOpcUa::IsAbstract isAbstract)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopcuagenericstructhandlerprivate.html

    Parameters
    ----------

    definition : QOpcUaStructureDefinition
      Passed on as a value: Qt reads the C++ QOpcUaStructureDefinition, which
      stays Python's own.

    typeId : str
      Passed on as it is: a QString is made of it for the call.

    name : str
      Passed on as it is: a QString is made of it for the call.

    isAbstract : QOpcUa.IsAbstract
      Passed on as its number.
    """
    #  bool QOpcUaGenericStructHandlerPrivate::addCustomStructureDefinition(
    #      const QOpcUaStructureDefinition &definition, const QString
    #      &typeId, const QString &name, QOpcUa::IsAbstract isAbstract)
    return self.uglySide.call(
        'ritual_ZN33QOpcUaGenericStructHandlerPrivate28addCustomStructureDe'
        'finitionERK25QOpcUaStructureDefinitionRK7QStringS5_N6QOpcUa10IsAbs'
        'tractE',
        self._valueOf(definition), typeId, name, isAbstract.value,
    )

  @overload(QOpcUaEnumDefinition, str, str, QOpcUa.IsAbstract)
  def addCustomEnumDefinition(
      self,
      definition: QOpcUaEnumDefinition,
      typeId: str,
      name: str,
      isAbstract: QOpcUa.IsAbstract,
  ) -> bool:
    """
    Calls Qt's 'bool
    QOpcUaGenericStructHandlerPrivate::addCustomEnumDefinition(const
    QOpcUaEnumDefinition &definition, const QString &typeId, const QString
    &name, QOpcUa::IsAbstract isAbstract)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopcuagenericstructhandlerprivate.html

    Parameters
    ----------

    definition : QOpcUaEnumDefinition
      Passed on as a value: Qt reads the C++ QOpcUaEnumDefinition, which
      stays Python's own.

    typeId : str
      Passed on as it is: a QString is made of it for the call.

    name : str
      Passed on as it is: a QString is made of it for the call.

    isAbstract : QOpcUa.IsAbstract
      Passed on as its number.
    """
    #  bool QOpcUaGenericStructHandlerPrivate::addCustomEnumDefinition(const
    #      QOpcUaEnumDefinition &definition, const QString &typeId, const
    #      QString &name, QOpcUa::IsAbstract isAbstract)
    return self.uglySide.call(
        'ritual_ZN33QOpcUaGenericStructHandlerPrivate23addCustomEnumDefinit'
        'ionERK20QOpcUaEnumDefinitionRK7QStringS5_N6QOpcUa10IsAbstractE',
        self._valueOf(definition), typeId, name, isAbstract.value,
    )

  @overload(bool)
  def handleInitializeFinished(self, success: bool) -> None:
    """
    Calls Qt's 'void
    QOpcUaGenericStructHandlerPrivate::handleInitializeFinished(bool
    success)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopcuagenericstructhandlerprivate.html

    Parameters
    ----------

    success : bool
      Passed on as it is.
    """
    #  void QOpcUaGenericStructHandlerPrivate::handleInitializeFinished(bool
    #      success)
    self.uglySide.call(
        'ritual_ZN33QOpcUaGenericStructHandlerPrivate24handleInitializeFini'
        'shedEb',
        success,
    )

  @overload(QOpcUaInternalDataTypeNode)
  @overload(NoneType)
  def processDataTypeRecursive(
      self,
      node: Optional[QOpcUaInternalDataTypeNode],
  ) -> None:
    """
    Calls Qt's 'void
    QOpcUaGenericStructHandlerPrivate::processDataTypeRecursive(
    QOpcUaInternalDataTypeNode *node)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopcuagenericstructhandlerprivate.html

    Parameters
    ----------

    node : Optional[QOpcUaInternalDataTypeNode]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QOpcUaGenericStructHandlerPrivate::processDataTypeRecursive(
    #      QOpcUaInternalDataTypeNode *node)
    self.uglySide.call(
        'ritual_ZN33QOpcUaGenericStructHandlerPrivate24processDataTypeRecur'
        'siveEP26QOpcUaInternalDataTypeNode',
        self._addressOf(node),
    )

  @overload(QOpcUaInternalDataTypeNode)
  @overload(NoneType)
  def processStructRecursive(
      self,
      node: Optional[QOpcUaInternalDataTypeNode],
  ) -> None:
    """
    Calls Qt's 'void
    QOpcUaGenericStructHandlerPrivate::processStructRecursive(
    QOpcUaInternalDataTypeNode *node)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopcuagenericstructhandlerprivate.html

    Parameters
    ----------

    node : Optional[QOpcUaInternalDataTypeNode]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QOpcUaGenericStructHandlerPrivate::processStructRecursive(
    #      QOpcUaInternalDataTypeNode *node)
    self.uglySide.call(
        'ritual_ZN33QOpcUaGenericStructHandlerPrivate22processStructRecursi'
        'veEP26QOpcUaInternalDataTypeNode',
        self._addressOf(node),
    )

  @overload(QOpcUaInternalDataTypeNode)
  @overload(NoneType)
  def processEnumRecursive(
      self,
      node: Optional[QOpcUaInternalDataTypeNode],
  ) -> None:
    """
    Calls Qt's 'void QOpcUaGenericStructHandlerPrivate::processEnumRecursive(
    QOpcUaInternalDataTypeNode *node)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopcuagenericstructhandlerprivate.html

    Parameters
    ----------

    node : Optional[QOpcUaInternalDataTypeNode]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QOpcUaGenericStructHandlerPrivate::processEnumRecursive(
    #      QOpcUaInternalDataTypeNode *node)
    self.uglySide.call(
        'ritual_ZN33QOpcUaGenericStructHandlerPrivate20processEnumRecursive'
        'EP26QOpcUaInternalDataTypeNode',
        self._addressOf(node),
    )

  @overload(QOpcUaInternalDataTypeNode, str)
  @overload(NoneType, str)
  def processSubtypeOfKnownTypeRecursive(
      self,
      node: Optional[QOpcUaInternalDataTypeNode],
      id: str,
  ) -> None:
    """
    Calls Qt's 'void
    QOpcUaGenericStructHandlerPrivate::processSubtypeOfKnownTypeRecursive(
    QOpcUaInternalDataTypeNode *node, const QString &id)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qopcuagenericstructhandlerprivate.html

    Parameters
    ----------

    node : Optional[QOpcUaInternalDataTypeNode]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    id : str
      Passed on as it is: a QString is made of it for the call.
    """
    #  void QOpcUaGenericStructHandlerPrivate::
    #      processSubtypeOfKnownTypeRecursive(QOpcUaInternalDataTypeNode
    #      *node, const QString &id)
    self.uglySide.call(
        'ritual_ZN33QOpcUaGenericStructHandlerPrivate34processSubtypeOfKnow'
        'nTypeRecursiveEP26QOpcUaInternalDataTypeNodeRK7QString',
        self._addressOf(node), id,
    )

  @staticmethod
  def decodeArrayOrScalar(*__, **_) -> Never:
    """
    Qt's 'QOpcUaGenericStructHandlerPrivate::decodeArrayOrScalar': a
    template: a pattern and no single function.
    """
    raise NotImplementedError(
        "'QOpcUaGenericStructHandlerPrivate.decodeArrayOrScalar' has no "
        "cute function yet. Qt's "
        "'QOpcUaGenericStructHandlerPrivate::decodeArrayOrScalar': a "
        "template: a pattern and no single function.")

  @staticmethod
  def encodeArrayOrScalar(*__, **_) -> Never:
    """
    Qt's 'QOpcUaGenericStructHandlerPrivate::encodeArrayOrScalar': a
    template: a pattern and no single function.
    """
    raise NotImplementedError(
        "'QOpcUaGenericStructHandlerPrivate.encodeArrayOrScalar' has no "
        "cute function yet. Qt's "
        "'QOpcUaGenericStructHandlerPrivate::encodeArrayOrScalar': a "
        "template: a pattern and no single function.")

  @staticmethod
  def initialize(*__, **_) -> Never:
    """
    Qt's 'bool QOpcUaGenericStructHandlerPrivate::initialize()': leans on
    'QOpcUaInternalDataTypeNode::staticMetaObject', which Qt's source does
    not mark for use from outside Qt and has no code for that could be taken.
    """
    raise NotImplementedError(
        "'QOpcUaGenericStructHandlerPrivate.initialize' has no cute "
        "function yet. Qt's 'bool "
        "QOpcUaGenericStructHandlerPrivate::initialize()': leans on "
        "'QOpcUaInternalDataTypeNode::staticMetaObject', which Qt's source "
        "does not mark for use from outside Qt and has no code for that "
        "could be taken.")

  @staticmethod
  def initializeFinished(*__, **_) -> Never:
    """
    Qt's 'void QOpcUaGenericStructHandlerPrivate::initializeFinished(bool
    success)': cannot be called and cannot be called through the meta-object
    and cannot be copied: no header file has its code, Qt's source does not
    mark it or its class for use from outside Qt or writes it 'inline' or
    nowhere, and it is no signal, slot or invokable function giving back
    nothing, of a class built on QObject, and Qt's source has no code for it
    that could be told from the rest.
    """
    raise NotImplementedError(
        "'QOpcUaGenericStructHandlerPrivate.initializeFinished' has no cute "
        "function yet. Qt's 'void "
        "QOpcUaGenericStructHandlerPrivate::initializeFinished(bool "
        "success)': cannot be called and cannot be called through the "
        "meta-object and cannot be copied: no header file has its code, "
        "Qt's source does not mark it or its class for use from outside Qt "
        "or writes it 'inline' or nowhere, and it is no signal, slot or "
        "invokable function giving back nothing, of a class built on "
        "QObject, and Qt's source has no code for it that could be told "
        "from the rest.")
