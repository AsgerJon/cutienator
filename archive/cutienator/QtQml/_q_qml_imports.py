"""
QQmlImports binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtQml/6.12.0/QtQml/private/qqmlimport_p.h, Qt 6.12.0. Changes made here
#  are lost.
#
#  Qt means QQmlImports to be private: it declares the class in a header it
#  calls private. cutienator does not care. Qt hands objects of the class out
#  all the same, and a class we are handed is a class we have.
from __future__ import annotations

import ctypes
from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.keenum import Kee
from worktoy.waitaminute import TypeException

from ..cute import CuteMixin, CuteFlags, CuteNum, MetaCute, WAIT
from ..occult import Rituals
from ..QtCore import QList, QStringList
from . import QQmlType

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Never, Optional, Tuple

  from ..QtCore import QString, QTypeRevision, QUrl
  from . import QHashedStringRef, QQmlError, QQmlImportInstance
  from . import QQmlImportNamespace, QQmlTypeLoader
  from . import QQmlTypeLoaderQmldirContent, QQmlTypeNameCache
else:
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  QHashedStringRef = WAIT['QHashedStringRef']
  QQmlImportInstance = WAIT['QQmlImportInstance']
  QQmlImportNamespace = WAIT['QQmlImportNamespace']
  QQmlTypeLoader = WAIT['QQmlTypeLoader']
  QQmlTypeLoaderQmldirContent = WAIT['QQmlTypeLoaderQmldirContent']
  QQmlTypeNameCache = WAIT['QQmlTypeNameCache']
  QString = WAIT['QString']
  QTypeRevision = WAIT['QTypeRevision']
  QUrl = WAIT['QUrl']

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class QQmlImports(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's QQmlImports: a plain Python object standing in front
  of one C++ QQmlImports.

  What exists
  -----------

  Every function of Qt's QQmlImports that has a ritual and that Python can
  call so far, 27 names in all: 'tr', 'setBaseUrl', 'baseUrl', 'resolveType',
  'addImplicitImport', 'addInlineComponentImport', 'addFileImport',
  'addLibraryImport', 'updateQmldirContent', 'populateCache',
  'resolvedScripts', 'resolvedCompositeSingletons', 'completeQmldirPaths',
  'versionString', 'isLocal', 'urlFromLocalFileOrQrcOrUrl',
  'setDesignerSupportRequired', 'validVersion', 'moduleNotFoundError',
  'redirectQmldirContent', 'insertImport', 'importNamespace',
  'findQualifiedNamespace', 'importExtension', 'registerBuiltinModuleTypes',
  'getQmldirContent', 'resolvedUri'. It can be made from Python, in 1 way;
  see '__init__'. The data members of Qt's QQmlImports that Python can read
  are attributes, 3 in all: 'm_baseUrl', 'm_base', 'm_unqualifiedset'; see
  the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QQmlImports::~QQmlImports()': the destructor: Python never removes
    a C++ QQmlImports.

  What has no ritual
  ------------------

  7 of the 38 functions Qt declares: 4 forbidden; 3 a template.

  What to expect
  --------------

  - The C++ QQmlImports is created at the first use, not by
    'QQmlImports(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++ QQmlImports.
  - Each name of Qt's QQmlImports that has no cute function yet,
    'addImportToNamespace', 'finalizeImport', holds a function that raises
    'NotImplementedError', and its docstring says why.
  """

  #  The enums Qt writes inside QQmlImports, each a class in here as in C++,
  #  and the names Qt has for the combinations of its flags enums.

  class ImportFlag(CuteFlags, number='unsigned char'):
    """
    The flags enum 'QQmlImports::ImportFlag' of Qt, with the 2 names Qt gives
    in it. Qt names the type of its combinations 'QQmlImports::ImportFlags'.
    """

    ImportNoFlag = 0x0
    ImportIncomplete = 0x1

  ImportFlags = ImportFlag

  class ImportVersion(CuteNum):
    """
    The enum 'QQmlImports::ImportVersion' of Qt, with the 3 names Qt gives in
    it.
    """

    FullyVersioned = Kee[int](0)
    PartiallyVersioned = Kee[int](1)
    Unversioned = Kee[int](2)

  class IsLibrary(CuteNum, scoped=True):
    """
    The enum 'QQmlImports::IsLibrary' of Qt, with the 2 names Qt gives in it.
    C++ keeps these names inside the enum, so the class that holds the enum
    does not have them.
    """

    No = Kee[int](0)
    Yes = Kee[int](1)

  #  The classes Qt writes inside QQmlImports, each a class in here as in
  #  C++.

  class CompositeSingletonReference(CuteMixin, metaclass=MetaCute):
    """
    The cute side of Qt's QQmlImports::CompositeSingletonReference: a plain
    Python object standing in front of one C++
    QQmlImports::CompositeSingletonReference.

    C++ hands a QQmlImports::CompositeSingletonReference around as a copy, so
    every C++ QQmlImports::CompositeSingletonReference behind a cute one is
    Python's own: it is removed, by the ritual named in '__delete_ritual__',
    when the cute object goes.

    What exists
    -----------

    No function of Qt's QQmlImports::CompositeSingletonReference yet. It can
    be made from Python, in 2 ways; see '__init__'. The data members of Qt's
    QQmlImports::CompositeSingletonReference that Python can read are
    attributes, 3 in all: 'typeName', 'prefix', 'version'; see the section
    'NAMESPACE'.

    What has a ritual and is left out, and why
    ------------------------------------------

    - Qt's 'QQmlImports::CompositeSingletonReference::
      ~CompositeSingletonReference()': the destructor: Python removes its C++
      QQmlImports::CompositeSingletonReference by it, and has no other use
      for it.

    What to expect
    --------------

    - The C++ QQmlImports::CompositeSingletonReference is created at the
      first use, not by 'QQmlImports::CompositeSingletonReference(...)'.
    - A wrong argument is refused in Python, with 'DispatchException', and
      never reaches C++.
    - None is taken wherever Qt takes an object by its address, or text as C
      has it, and is passed on as nothing. Whether Qt can do with nothing
      there is as in C++.
    - A function giving a QQmlImports::CompositeSingletonReference back gives
      a copy the ritual made for Python, in a new cute
      QQmlImports::CompositeSingletonReference.
    """

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    #  Class Variables
    #  The class of Qt this class stands for.
    __qt_class__ = 'QQmlImports::CompositeSingletonReference'

    #  Qt's '~QQmlImports::CompositeSingletonReference()'. Naming it makes
    #  this a value class: Python owns every C++
    #  QQmlImports::CompositeSingletonReference behind a cute one, and
    #  removes it by this ritual.
    __delete_ritual__ = (
        'ritual_ZN11QQmlImports27CompositeSingletonReferenceD1Ev')

    #  Fallback Variables

    #  Private Variables

    #  Public Variables
    #  The data members of Qt's QQmlImports::CompositeSingletonReference,
    #  each read and written by rituals of its own. A member that is a value
    #  of a class is read in place: what reading it gives stands for the
    #  member itself, so a change made through it changes this object, as in
    #  C++. One that cannot be changed has no function writing it, and
    #  writing it is refused.
    typeName = Field()
    prefix = Field()
    version = Field()

    #  Virtual Variables

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @typeName.GET
    def _getTypeName(self) -> str:
      """
      Reads Qt's data member 'QString
      QQmlImports::CompositeSingletonReference::typeName'.
      """
      #  reads the data member QString
      #      QQmlImports::CompositeSingletonReference::typeName
      return self.uglySide.call(
          'ritual_get_11QQmlImports27CompositeSingletonReference8typeName',
      )

    @prefix.GET
    def _getPrefix(self) -> str:
      """
      Reads Qt's data member 'QString
      QQmlImports::CompositeSingletonReference::prefix'.
      """
      #  reads the data member QString
      #      QQmlImports::CompositeSingletonReference::prefix
      return self.uglySide.call(
          'ritual_get_11QQmlImports27CompositeSingletonReference6prefix',
      )

    @version.GET
    def _getVersion(self) -> QTypeRevision:
      """
      Reads Qt's data member 'QTypeRevision
      QQmlImports::CompositeSingletonReference::version' in place: what it
      gives stands for the member itself, and a change made through it
      changes this QQmlImports::CompositeSingletonReference. It keeps this
      object alive while it is held.
      """
      #  reads the data member QTypeRevision
      #      QQmlImports::CompositeSingletonReference::version
      address = self.uglySide.call(
          'ritual_get_11QQmlImports27CompositeSingletonReference7version',
      )
      from ..QtCore import QTypeRevision
      return QTypeRevision._cuteInside(address, self)

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @typeName.SET
    def _setTypeName(self, value: str) -> None:
      """
      Writes Qt's data member 'QString
      QQmlImports::CompositeSingletonReference::typeName'. Anything but what
      the member holds is refused with 'TypeException'.
      """
      if not isinstance(value, str):
        raise TypeException('typeName', value, str)
      #  writes the data member QString
      #      QQmlImports::CompositeSingletonReference::typeName
      self.uglySide.call(
          'ritual_set_11QQmlImports27CompositeSingletonReference8typeName',
          value,
      )

    @prefix.SET
    def _setPrefix(self, value: str) -> None:
      """
      Writes Qt's data member 'QString
      QQmlImports::CompositeSingletonReference::prefix'. Anything but what
      the member holds is refused with 'TypeException'.
      """
      if not isinstance(value, str):
        raise TypeException('prefix', value, str)
      #  writes the data member QString
      #      QQmlImports::CompositeSingletonReference::prefix
      self.uglySide.call(
          'ritual_set_11QQmlImports27CompositeSingletonReference6prefix',
          value,
      )

    @version.SET
    def _setVersion(self, value: QTypeRevision) -> None:
      """
      Writes Qt's data member 'QTypeRevision
      QQmlImports::CompositeSingletonReference::version'. Anything but what
      the member holds is refused with 'TypeException'.
      """
      from ..QtCore import QTypeRevision
      if not isinstance(value, QTypeRevision):
        raise TypeException('version', value, QTypeRevision)
      #  writes the data member QTypeRevision
      #      QQmlImports::CompositeSingletonReference::version
      self.uglySide.call(
          'ritual_set_11QQmlImports27CompositeSingletonReference7version',
          self._valueOf(value),
      )

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    def __copy__(self) -> CompositeSingletonReference:
      """
      Gives a new QQmlImports::CompositeSingletonReference made by Qt's copy
      constructor: a C++ QQmlImports::CompositeSingletonReference of its own,
      which Python owns, holding what this one holds.
      """
      return QQmlImports.CompositeSingletonReference(self)

    def __deepcopy__(self, memo: dict) -> CompositeSingletonReference:
      """As '__copy__': C++ copies a QQmlImports::CompositeSingletonReference whole."""
      return QQmlImports.CompositeSingletonReference(self)

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @overload()
    def __init__(self) -> None:
      """
      Notes what was given, for Qt's
      'QQmlImports::CompositeSingletonReference::CompositeSingletonReference(
      )', which is called at the first use.

      Qt's own words:
      https://doc.qt.io/qt-6/qqmlimports-compositesingletonreference.html
      """
      #  QQmlImports::CompositeSingletonReference::
      #      CompositeSingletonReference()
      self._noteCreation(
          QQmlImports.CompositeSingletonReference, lambda: Rituals.callFrom(
              'QtQml',
              'ritual_ZN11QQmlImports27CompositeSingletonReferenceC1Ev',
          ))

    @overload(THIS)
    def __init__(
        self,
        other: QQmlImports.CompositeSingletonReference,
    ) -> None:
      """
      Notes what was given, for Qt's
      'QQmlImports::CompositeSingletonReference::CompositeSingletonReference(
      const QQmlImports::CompositeSingletonReference &other)', which is
      called at the first use.

      Qt's own words:
      https://doc.qt.io/qt-6/qqmlimports-compositesingletonreference.html

      Parameters
      ----------

      other : QQmlImports.CompositeSingletonReference
        Passed on as a value: Qt reads the C++
        QQmlImports::CompositeSingletonReference, which stays Python's own.
      """
      #  QQmlImports::CompositeSingletonReference::
      #      CompositeSingletonReference(const
      #      QQmlImports::CompositeSingletonReference &other)
      self._noteCreation(
          QQmlImports.CompositeSingletonReference, lambda: Rituals.callFrom(
              'QtQml',
              'ritual_ZN11QQmlImports27CompositeSingletonReferenceC1ERKS0_',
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

  #  Qt's 'QList<QQmlImports::CompositeSingletonReference>': the list of
  #  QQmlImports::CompositeSingletonReference, which
  #  'QList[CompositeSingletonReference]' gives. It is made here, so that
  #  there is one as soon as there can be a
  #  QQmlImports::CompositeSingletonReference.
  QList.createSpecialization(
      CompositeSingletonReference, 'value',
      make='ritual_list_make_QQmlImports__CompositeSingletonReference',
      add='ritual_list_add_QQmlImports__CompositeSingletonReference',
      size='ritual_list_size_QQmlImports__CompositeSingletonReference',
      at='ritual_list_at_QQmlImports__CompositeSingletonReference',
      drop='ritual_list_drop_QQmlImports__CompositeSingletonReference',
  )

  class ScriptReference(CuteMixin, metaclass=MetaCute):
    """
    The cute side of Qt's QQmlImports::ScriptReference: a plain Python object
    standing in front of one C++ QQmlImports::ScriptReference.

    C++ hands a QQmlImports::ScriptReference around as a copy, so every C++
    QQmlImports::ScriptReference behind a cute one is Python's own: it is
    removed, by the ritual named in '__delete_ritual__', when the cute object
    goes.

    What exists
    -----------

    No function of Qt's QQmlImports::ScriptReference yet. It can be made from
    Python, in 2 ways; see '__init__'. The data members of Qt's
    QQmlImports::ScriptReference that Python can read are attributes, 4 in
    all: 'nameSpace', 'qualifier', 'fileName', 'location'; see the section
    'NAMESPACE'.

    What has a ritual and is left out, and why
    ------------------------------------------

    - Qt's 'QQmlImports::ScriptReference::~ScriptReference()': the
      destructor: Python removes its C++ QQmlImports::ScriptReference by it,
      and has no other use for it.

    What to expect
    --------------

    - The C++ QQmlImports::ScriptReference is created at the first use, not
      by 'QQmlImports::ScriptReference(...)'.
    - A wrong argument is refused in Python, with 'DispatchException', and
      never reaches C++.
    - None is taken wherever Qt takes an object by its address, or text as C
      has it, and is passed on as nothing. Whether Qt can do with nothing
      there is as in C++.
    - A function giving a QQmlImports::ScriptReference back gives a copy the
      ritual made for Python, in a new cute QQmlImports::ScriptReference.
    """

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    #  Class Variables
    #  The class of Qt this class stands for.
    __qt_class__ = 'QQmlImports::ScriptReference'

    #  Qt's '~QQmlImports::ScriptReference()'. Naming it makes this a value
    #  class: Python owns every C++ QQmlImports::ScriptReference behind a
    #  cute one, and removes it by this ritual.
    __delete_ritual__ = 'ritual_ZN11QQmlImports15ScriptReferenceD1Ev'

    #  Fallback Variables

    #  Private Variables

    #  Public Variables
    #  The data members of Qt's QQmlImports::ScriptReference, each read and
    #  written by rituals of its own. A member that is a value of a class is
    #  read in place: what reading it gives stands for the member itself, so
    #  a change made through it changes this object, as in C++. One that
    #  cannot be changed has no function writing it, and writing it is
    #  refused.
    nameSpace = Field()
    qualifier = Field()
    fileName = Field()
    location = Field()

    #  Virtual Variables

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @nameSpace.GET
    def _getNameSpace(self) -> str:
      """
      Reads Qt's data member 'QString
      QQmlImports::ScriptReference::nameSpace'.
      """
      #  reads the data member QString
      #      QQmlImports::ScriptReference::nameSpace
      return self.uglySide.call(
          'ritual_get_11QQmlImports15ScriptReference9nameSpace',
      )

    @qualifier.GET
    def _getQualifier(self) -> str:
      """
      Reads Qt's data member 'QString
      QQmlImports::ScriptReference::qualifier'.
      """
      #  reads the data member QString
      #      QQmlImports::ScriptReference::qualifier
      return self.uglySide.call(
          'ritual_get_11QQmlImports15ScriptReference9qualifier',
      )

    @fileName.GET
    def _getFileName(self) -> QUrl:
      """
      Reads Qt's data member 'QUrl QQmlImports::ScriptReference::fileName' in
      place: what it gives stands for the member itself, and a change made
      through it changes this QQmlImports::ScriptReference. It keeps this
      object alive while it is held.
      """
      #  reads the data member QUrl QQmlImports::ScriptReference::fileName
      address = self.uglySide.call(
          'ritual_get_11QQmlImports15ScriptReference8fileName',
      )
      from ..QtCore import QUrl
      return QUrl._cuteInside(address, self)

    @location.GET
    def _getLocation(self) -> QUrl:
      """
      Reads Qt's data member 'QUrl QQmlImports::ScriptReference::location' in
      place: what it gives stands for the member itself, and a change made
      through it changes this QQmlImports::ScriptReference. It keeps this
      object alive while it is held.
      """
      #  reads the data member QUrl QQmlImports::ScriptReference::location
      address = self.uglySide.call(
          'ritual_get_11QQmlImports15ScriptReference8location',
      )
      from ..QtCore import QUrl
      return QUrl._cuteInside(address, self)

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @nameSpace.SET
    def _setNameSpace(self, value: str) -> None:
      """
      Writes Qt's data member 'QString
      QQmlImports::ScriptReference::nameSpace'. Anything but what the member
      holds is refused with 'TypeException'.
      """
      if not isinstance(value, str):
        raise TypeException('nameSpace', value, str)
      #  writes the data member QString
      #      QQmlImports::ScriptReference::nameSpace
      self.uglySide.call(
          'ritual_set_11QQmlImports15ScriptReference9nameSpace', value,
      )

    @qualifier.SET
    def _setQualifier(self, value: str) -> None:
      """
      Writes Qt's data member 'QString
      QQmlImports::ScriptReference::qualifier'. Anything but what the member
      holds is refused with 'TypeException'.
      """
      if not isinstance(value, str):
        raise TypeException('qualifier', value, str)
      #  writes the data member QString
      #      QQmlImports::ScriptReference::qualifier
      self.uglySide.call(
          'ritual_set_11QQmlImports15ScriptReference9qualifier', value,
      )

    @fileName.SET
    def _setFileName(self, value: QUrl) -> None:
      """
      Writes Qt's data member 'QUrl QQmlImports::ScriptReference::fileName'.
      Anything but what the member holds is refused with 'TypeException'.
      """
      from ..QtCore import QUrl
      if not isinstance(value, QUrl):
        raise TypeException('fileName', value, QUrl)
      #  writes the data member QUrl QQmlImports::ScriptReference::fileName
      self.uglySide.call(
          'ritual_set_11QQmlImports15ScriptReference8fileName',
          self._valueOf(value),
      )

    @location.SET
    def _setLocation(self, value: QUrl) -> None:
      """
      Writes Qt's data member 'QUrl QQmlImports::ScriptReference::location'.
      Anything but what the member holds is refused with 'TypeException'.
      """
      from ..QtCore import QUrl
      if not isinstance(value, QUrl):
        raise TypeException('location', value, QUrl)
      #  writes the data member QUrl QQmlImports::ScriptReference::location
      self.uglySide.call(
          'ritual_set_11QQmlImports15ScriptReference8location',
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
      Gives a new QQmlImports::ScriptReference made by Qt's copy constructor:
      a C++ QQmlImports::ScriptReference of its own, which Python owns,
      holding what this one holds.
      """
      return QQmlImports.ScriptReference(self)

    def __deepcopy__(self, memo: dict) -> ScriptReference:
      """As '__copy__': C++ copies a QQmlImports::ScriptReference whole."""
      return QQmlImports.ScriptReference(self)

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @overload()
    def __init__(self) -> None:
      """
      Notes what was given, for Qt's
      'QQmlImports::ScriptReference::ScriptReference()', which is called at
      the first use.

      Qt's own words:
      https://doc.qt.io/qt-6/qqmlimports-scriptreference.html#ScriptReference
      """
      #  QQmlImports::ScriptReference::ScriptReference()
      self._noteCreation(
          QQmlImports.ScriptReference, lambda: Rituals.callFrom(
              'QtQml', 'ritual_ZN11QQmlImports15ScriptReferenceC1Ev',
          ))

    @overload(THIS)
    def __init__(self, other: QQmlImports.ScriptReference) -> None:
      """
      Notes what was given, for Qt's
      'QQmlImports::ScriptReference::ScriptReference(const
      QQmlImports::ScriptReference &other)', which is called at the first
      use.

      Qt's own words:
      https://doc.qt.io/qt-6/qqmlimports-scriptreference.html#ScriptReference

      Parameters
      ----------

      other : QQmlImports.ScriptReference
        Passed on as a value: Qt reads the C++ QQmlImports::ScriptReference,
        which stays Python's own.
      """
      #  QQmlImports::ScriptReference::ScriptReference(const
      #      QQmlImports::ScriptReference &other)
      self._noteCreation(
          QQmlImports.ScriptReference, lambda: Rituals.callFrom(
              'QtQml', 'ritual_ZN11QQmlImports15ScriptReferenceC1ERKS0_',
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

  #  Qt's 'QList<QQmlImports::ScriptReference>': the list of
  #  QQmlImports::ScriptReference, which 'QList[ScriptReference]' gives. It
  #  is made here, so that there is one as soon as there can be a
  #  QQmlImports::ScriptReference.
  QList.createSpecialization(
      ScriptReference, 'value',
      make='ritual_list_make_QQmlImports__ScriptReference',
      add='ritual_list_add_QQmlImports__ScriptReference',
      size='ritual_list_size_QQmlImports__ScriptReference',
      at='ritual_list_at_QQmlImports__ScriptReference',
      drop='ritual_list_drop_QQmlImports__ScriptReference',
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
    Calls Qt's 'QString QQmlImports::tr(const char *sourceText, const char
    *disambiguation, int n)'.

    Qt's own words: https://doc.qt.io/qt-6/qqmlimports.html#tr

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
    #  QString QQmlImports::tr(const char *sourceText, const char
    #      *disambiguation, int n)
    return Rituals.callFrom(
        'QtQml', 'ritual_ZN11QQmlImports2trEPKcS1_i',
        CuteMixin._bytesOf(sourceText), CuteMixin._bytesOf(disambiguation),
        n,
    )

  @staticmethod
  @overload(str, QStringList, QTypeRevision)
  def completeQmldirPaths(
      uri: str,
      basePaths: QStringList,
      version: QTypeRevision,
  ) -> QStringList:
    """
    Calls Qt's 'QStringList QQmlImports::completeQmldirPaths(const QString
    &uri, const QStringList &basePaths, QTypeRevision version)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmlimports.html#completeQmldirPaths

    Parameters
    ----------

    uri : str
      Passed on as it is: a QString is made of it for the call.

    basePaths : QStringList
      Passed on as a list of Qt: Qt reads the C++ list, which stays Python's
      own. A list or tuple of Python is made into one first, and refused when
      an element does not fit.

    version : QTypeRevision
      Passed on as a value: Qt reads the C++ QTypeRevision, which stays
      Python's own.

    Returns
    -------

    QStringList
      A new cute list around the copy Qt gave back. Python owns it.
    """
    #  QStringList QQmlImports::completeQmldirPaths(const QString &uri, const
    #      QStringList &basePaths, QTypeRevision version)
    address = Rituals.callFrom(
        'QtQml',
        'ritual_ZN11QQmlImports19completeQmldirPathsERK7QStringRK5QListIS0_'
        'E13QTypeRevision',
        uri, CuteMixin._valueOf(basePaths), CuteMixin._valueOf(version),
    )
    return QStringList._cuteOwning(address)

  @staticmethod
  @overload(QTypeRevision, ImportVersion)
  def versionString(
      version: QTypeRevision,
      importVersion: ImportVersion,
  ) -> str:
    """
    Calls Qt's 'QString QQmlImports::versionString(QTypeRevision version,
    ImportVersion importVersion)'.

    Qt's own words: https://doc.qt.io/qt-6/qqmlimports.html#versionString

    Parameters
    ----------

    version : QTypeRevision
      Passed on as a value: Qt reads the C++ QTypeRevision, which stays
      Python's own.

    importVersion : ImportVersion
      Passed on as its number.

    Returns
    -------

    str
      The text Qt gave back.
    """
    #  QString QQmlImports::versionString(QTypeRevision version,
    #      ImportVersion importVersion)
    return Rituals.callFrom(
        'QtQml',
        'ritual_ZN11QQmlImports13versionStringE13QTypeRevisionNS_13ImportVe'
        'rsionE',
        CuteMixin._valueOf(version), importVersion.value,
    )

  @staticmethod
  @overload(str)
  def isLocal(url: str) -> bool:
    """
    Calls Qt's 'bool QQmlImports::isLocal(const QString &url)'.

    Qt's own words: https://doc.qt.io/qt-6/qqmlimports.html#isLocal

    Parameters
    ----------

    url : str
      Passed on as it is: a QString is made of it for the call.
    """
    #  bool QQmlImports::isLocal(const QString &url)
    return Rituals.callFrom(
        'QtQml', 'ritual_ZN11QQmlImports7isLocalERK7QString', url,
    )

  @staticmethod
  @overload(QUrl)
  def isLocal(url: QUrl) -> bool:
    """
    Calls Qt's 'bool QQmlImports::isLocal(const QUrl &url)'.

    Qt's own words: https://doc.qt.io/qt-6/qqmlimports.html#isLocal

    Parameters
    ----------

    url : QUrl
      Passed on as a value: Qt reads the C++ QUrl, which stays Python's own.
    """
    #  bool QQmlImports::isLocal(const QUrl &url)
    return Rituals.callFrom(
        'QtQml', 'ritual_ZN11QQmlImports7isLocalERK4QUrl',
        CuteMixin._valueOf(url),
    )

  @staticmethod
  @overload(str)
  def urlFromLocalFileOrQrcOrUrl(file: str) -> QUrl:
    """
    Calls Qt's 'QUrl QQmlImports::urlFromLocalFileOrQrcOrUrl(const QString
    &a0)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmlimports.html#urlFromLocalFileOrQrcOrUrl

    Parameters
    ----------

    file : str
      Passed on as it is: a QString is made of it for the call.

    Returns
    -------

    QUrl
      A new cute QUrl around the copy Qt gave back. Python owns it.
    """
    #  QUrl QQmlImports::urlFromLocalFileOrQrcOrUrl(const QString &a0)
    address = Rituals.callFrom(
        'QtQml',
        'ritual_ZN11QQmlImports26urlFromLocalFileOrQrcOrUrlERK7QString',
        file,
    )
    from ..QtCore import QUrl
    return QUrl._cuteOwning(address)

  @staticmethod
  @overload(bool)
  def setDesignerSupportRequired(b: bool) -> None:
    """
    Calls Qt's 'void QQmlImports::setDesignerSupportRequired(bool b)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmlimports.html#setDesignerSupportRequired

    Parameters
    ----------

    b : bool
      Passed on as it is.
    """
    #  void QQmlImports::setDesignerSupportRequired(bool b)
    Rituals.callFrom(
        'QtQml', 'ritual_ZN11QQmlImports26setDesignerSupportRequiredEb', b,
    )

  @staticmethod
  @overload()
  @overload(QTypeRevision)
  def validVersion(version: Optional[QTypeRevision] = None) -> QTypeRevision:
    """
    Calls Qt's 'QTypeRevision QQmlImports::validVersion(QTypeRevision
    version)'.

    Qt's own words: https://doc.qt.io/qt-6/qqmlimports.html#validVersion

    Parameters
    ----------

    version : Optional[QTypeRevision]
      Passed on as a value: Qt reads the C++ QTypeRevision, which stays
      Python's own. May be left out, as in Qt: a new 'QTypeRevision()' is
      then passed on.

    Returns
    -------

    QTypeRevision
      A new cute QTypeRevision around the copy Qt gave back. Python owns it.
    """
    #  QTypeRevision QQmlImports::validVersion(QTypeRevision version)
    if version is None:
      from ..QtCore import QTypeRevision
      version = QTypeRevision()
    address = Rituals.callFrom(
        'QtQml', 'ritual_ZN11QQmlImports12validVersionE13QTypeRevision',
        CuteMixin._valueOf(version),
    )
    from ..QtCore import QTypeRevision
    return QTypeRevision._cuteOwning(address)

  @staticmethod
  @overload(str, QTypeRevision)
  def moduleNotFoundError(uri: str, version: QTypeRevision) -> QQmlError:
    """
    Calls Qt's 'QQmlError QQmlImports::moduleNotFoundError(const QString
    &uri, QTypeRevision version)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmlimports.html#moduleNotFoundError

    Parameters
    ----------

    uri : str
      Passed on as it is: a QString is made of it for the call.

    version : QTypeRevision
      Passed on as a value: Qt reads the C++ QTypeRevision, which stays
      Python's own.

    Returns
    -------

    QQmlError
      A new cute QQmlError around the copy Qt gave back. Python owns it.
    """
    #  QQmlError QQmlImports::moduleNotFoundError(const QString &uri,
    #      QTypeRevision version)
    address = Rituals.callFrom(
        'QtQml',
        'ritual_ZN11QQmlImports19moduleNotFoundErrorERK7QString13QTypeRevis'
        'ion',
        uri, CuteMixin._valueOf(version),
    )
    from . import QQmlError
    return QQmlError._cuteOwning(address)

  @staticmethod
  @overload(QQmlTypeLoader, QQmlTypeLoaderQmldirContent)
  @overload(QQmlTypeLoader, NoneType)
  @overload(NoneType, QQmlTypeLoaderQmldirContent)
  @overload(NoneType, NoneType)
  def redirectQmldirContent(
      typeLoader: Optional[QQmlTypeLoader],
      qmldir: Optional[QQmlTypeLoaderQmldirContent],
  ) -> str:
    """
    Calls Qt's 'QString QQmlImports::redirectQmldirContent(QQmlTypeLoader
    *typeLoader, QQmlTypeLoaderQmldirContent *qmldir)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmlimports.html#redirectQmldirContent

    Parameters
    ----------

    typeLoader : Optional[QQmlTypeLoader]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    qmldir : Optional[QQmlTypeLoaderQmldirContent]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    Returns
    -------

    str
      The text Qt gave back.
    """
    #  QString QQmlImports::redirectQmldirContent(QQmlTypeLoader *typeLoader,
    #      QQmlTypeLoaderQmldirContent *qmldir)
    return Rituals.callFrom(
        'QtQml',
        'ritual_ZN11QQmlImports21redirectQmldirContentEP14QQmlTypeLoaderP27'
        'QQmlTypeLoaderQmldirContent',
        CuteMixin._addressOf(typeLoader), CuteMixin._addressOf(qmldir),
    )

  @staticmethod
  @overload(QQmlImportNamespace, QQmlImportInstance)
  @overload(QQmlImportNamespace, NoneType)
  @overload(NoneType, QQmlImportInstance)
  @overload(NoneType, NoneType)
  def insertImport(
      nameSpace: Optional[QQmlImportNamespace],
      import_: Optional[QQmlImportInstance],
  ) -> None:
    """
    Calls Qt's 'void QQmlImports::insertImport(QQmlImportNamespace
    *nameSpace, QQmlImportInstance *import)'.

    Qt's own words: https://doc.qt.io/qt-6/qqmlimports.html#insertImport

    Parameters
    ----------

    nameSpace : Optional[QQmlImportNamespace]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    import_ : Optional[QQmlImportInstance]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QQmlImports::insertImport(QQmlImportNamespace *nameSpace,
    #      QQmlImportInstance *import)
    Rituals.callFrom(
        'QtQml',
        'ritual_ZN11QQmlImports12insertImportEP19QQmlImportNamespaceP18QQml'
        'ImportInstance',
        CuteMixin._addressOf(nameSpace), CuteMixin._addressOf(import_),
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QQmlImports'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QQmlImports, each read and written by rituals
  #  of its own. A member that is a value of a class is read in place: what
  #  reading it gives stands for the member itself, so a change made through
  #  it changes this object, as in C++. One that cannot be changed has no
  #  function writing it, and writing it is refused.
  m_baseUrl = Field()
  m_base = Field()
  m_unqualifiedset = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_baseUrl.GET
  def _getM_baseUrl(self) -> QUrl:
    """
    Reads Qt's data member 'QUrl QQmlImports::m_baseUrl' in place: what it
    gives stands for the member itself, and a change made through it changes
    this QQmlImports. It keeps this object alive while it is held.
    """
    #  reads the data member QUrl QQmlImports::m_baseUrl
    address = self.uglySide.call('ritual_get_11QQmlImports9m_baseUrl')
    from ..QtCore import QUrl
    return QUrl._cuteInside(address, self)

  @m_base.GET
  def _getM_base(self) -> str:
    """
    Reads Qt's data member 'QString QQmlImports::m_base'.
    """
    #  reads the data member QString QQmlImports::m_base
    return self.uglySide.call('ritual_get_11QQmlImports6m_base')

  @m_unqualifiedset.GET
  def _getM_unqualifiedset(self) -> QQmlImportNamespace:
    """
    Reads Qt's data member 'QQmlImportNamespace
    QQmlImports::m_unqualifiedset' in place: what it gives stands for the
    member itself, and a change made through it changes this QQmlImports. It
    keeps this object alive while it is held.
    """
    #  reads the data member QQmlImportNamespace
    #      QQmlImports::m_unqualifiedset
    address = self.uglySide.call(
        'ritual_get_11QQmlImports16m_unqualifiedset',
    )
    from . import QQmlImportNamespace
    return QQmlImportNamespace._cuteInside(address, self)

  def baseUrl(self) -> QUrl:
    """
    Calls Qt's 'QUrl QQmlImports::baseUrl() const'.

    Qt's own words: https://doc.qt.io/qt-6/qqmlimports.html#baseUrl

    Returns
    -------

    QUrl
      A new cute QUrl around the copy Qt gave back. Python owns it.
    """
    #  QUrl QQmlImports::baseUrl() const
    address = self.uglySide.call('ritual_ZNK11QQmlImports7baseUrlEv')
    from ..QtCore import QUrl
    return QUrl._cuteOwning(address)

  @overload(
      QQmlTypeLoader, QHashedStringRef, QQmlType, QTypeRevision, object,
  )
  @overload(QQmlTypeLoader, QHashedStringRef, QQmlType, NoneType, object)
  @overload(
      QQmlTypeLoader, QHashedStringRef, NoneType, QTypeRevision, object,
  )
  @overload(QQmlTypeLoader, QHashedStringRef, NoneType, NoneType, object)
  @overload(NoneType, QHashedStringRef, QQmlType, QTypeRevision, object)
  @overload(NoneType, QHashedStringRef, QQmlType, NoneType, object)
  @overload(NoneType, QHashedStringRef, NoneType, QTypeRevision, object)
  @overload(NoneType, QHashedStringRef, NoneType, NoneType, object)
  @overload(
      QQmlTypeLoader, QHashedStringRef, QQmlType, QTypeRevision, object, int,
  )
  @overload(
      QQmlTypeLoader, QHashedStringRef, QQmlType, QTypeRevision, object,
      NoneType,
  )
  @overload(
      QQmlTypeLoader, QHashedStringRef, QQmlType, NoneType, object, int,
  )
  @overload(
      QQmlTypeLoader, QHashedStringRef, QQmlType, NoneType, object, NoneType,
  )
  @overload(
      QQmlTypeLoader, QHashedStringRef, NoneType, QTypeRevision, object, int,
  )
  @overload(
      QQmlTypeLoader, QHashedStringRef, NoneType, QTypeRevision, object,
      NoneType,
  )
  @overload(
      QQmlTypeLoader, QHashedStringRef, NoneType, NoneType, object, int,
  )
  @overload(
      QQmlTypeLoader, QHashedStringRef, NoneType, NoneType, object, NoneType,
  )
  @overload(NoneType, QHashedStringRef, QQmlType, QTypeRevision, object, int)
  @overload(
      NoneType, QHashedStringRef, QQmlType, QTypeRevision, object, NoneType,
  )
  @overload(NoneType, QHashedStringRef, QQmlType, NoneType, object, int)
  @overload(NoneType, QHashedStringRef, QQmlType, NoneType, object, NoneType)
  @overload(NoneType, QHashedStringRef, NoneType, QTypeRevision, object, int)
  @overload(
      NoneType, QHashedStringRef, NoneType, QTypeRevision, object, NoneType,
  )
  @overload(NoneType, QHashedStringRef, NoneType, NoneType, object, int)
  @overload(NoneType, QHashedStringRef, NoneType, NoneType, object, NoneType)
  @overload(
      QQmlTypeLoader, QHashedStringRef, QQmlType, QTypeRevision, object, int,
      QQmlType.RegistrationType,
  )
  @overload(
      QQmlTypeLoader, QHashedStringRef, QQmlType, QTypeRevision, object,
      NoneType, QQmlType.RegistrationType,
  )
  @overload(
      QQmlTypeLoader, QHashedStringRef, QQmlType, NoneType, object, int,
      QQmlType.RegistrationType,
  )
  @overload(
      QQmlTypeLoader, QHashedStringRef, QQmlType, NoneType, object, NoneType,
      QQmlType.RegistrationType,
  )
  @overload(
      QQmlTypeLoader, QHashedStringRef, NoneType, QTypeRevision, object, int,
      QQmlType.RegistrationType,
  )
  @overload(
      QQmlTypeLoader, QHashedStringRef, NoneType, QTypeRevision, object,
      NoneType, QQmlType.RegistrationType,
  )
  @overload(
      QQmlTypeLoader, QHashedStringRef, NoneType, NoneType, object, int,
      QQmlType.RegistrationType,
  )
  @overload(
      QQmlTypeLoader, QHashedStringRef, NoneType, NoneType, object, NoneType,
      QQmlType.RegistrationType,
  )
  @overload(
      NoneType, QHashedStringRef, QQmlType, QTypeRevision, object, int,
      QQmlType.RegistrationType,
  )
  @overload(
      NoneType, QHashedStringRef, QQmlType, QTypeRevision, object, NoneType,
      QQmlType.RegistrationType,
  )
  @overload(
      NoneType, QHashedStringRef, QQmlType, NoneType, object, int,
      QQmlType.RegistrationType,
  )
  @overload(
      NoneType, QHashedStringRef, QQmlType, NoneType, object, NoneType,
      QQmlType.RegistrationType,
  )
  @overload(
      NoneType, QHashedStringRef, NoneType, QTypeRevision, object, int,
      QQmlType.RegistrationType,
  )
  @overload(
      NoneType, QHashedStringRef, NoneType, QTypeRevision, object, NoneType,
      QQmlType.RegistrationType,
  )
  @overload(
      NoneType, QHashedStringRef, NoneType, NoneType, object, int,
      QQmlType.RegistrationType,
  )
  @overload(
      NoneType, QHashedStringRef, NoneType, NoneType, object, NoneType,
      QQmlType.RegistrationType,
  )
  def resolveType(
      self,
      typeLoader: Optional[QQmlTypeLoader],
      type: QHashedStringRef,
      type_return: Optional[QQmlType],
      version_return: Optional[QTypeRevision],
      ns_return: object,
      errors: Optional[int] = None,
      registrationType: QQmlType.RegistrationType = (
          QQmlType.RegistrationType.AnyRegistrationType),
  ) -> Tuple[bool, bool]:
    """
    Calls Qt's 'bool QQmlImports::resolveType(QQmlTypeLoader *typeLoader,
    const QHashedStringRef &type, QQmlType *type_return, QTypeRevision
    *version_return, QQmlImportNamespace **ns_return, QList<QQmlError>
    *errors, QQmlType::RegistrationType registrationType, bool
    *typeRecursionDetected) const'.

    Qt's own words: https://doc.qt.io/qt-6/qqmlimports.html#resolveType

    Parameters
    ----------

    typeLoader : Optional[QQmlTypeLoader]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    type : QHashedStringRef
      Passed on as a value: Qt reads the C++ QHashedStringRef, which stays
      Python's own.

    type_return : Optional[QQmlType]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    version_return : Optional[QTypeRevision]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    ns_return : object
      Memory Qt writes: a writable object with the buffer protocol, as a
      bytearray, a writable memoryview or an array.array, as large as Qt
      needs: Python cannot know how much Qt writes there. Qt is handed where
      it begins. An int is taken as an address and passed on as it is, and
      None as no address.

    errors : Optional[int]
      The address of a 'QList<QQmlError>', which no cute class stands for, as
      a number: an int, passed on as it is. None is passed on as no address.
      May be left out, as in Qt: it is then None.

    registrationType : QQmlType.RegistrationType
      Passed on as its number. May be left out, as in Qt: it is then
      QQmlType.RegistrationType.AnyRegistrationType.

    Returns
    -------

    Tuple[bool, bool]
      What Qt gave back. Then what Qt left in 'typeRecursionDetected'.
    """
    #  bool QQmlImports::resolveType(QQmlTypeLoader *typeLoader, const
    #      QHashedStringRef &type, QQmlType *type_return, QTypeRevision
    #      *version_return, QQmlImportNamespace **ns_return, QList<QQmlError>
    #      *errors, QQmlType::RegistrationType registrationType, bool
    #      *typeRecursionDetected) const
    ns_return = self._memoryOf(ns_return, ctypes.c_void_p, True)
    typeRecursionDetected = ctypes.c_bool()
    given = self.uglySide.call(
        'ritual_ZNK11QQmlImports11resolveTypeEP14QQmlTypeLoaderRK16QHashedS'
        'tringRefP8QQmlTypeP13QTypeRevisionPP19QQmlImportNamespaceP5QListI9'
        'QQmlErrorENS5_16RegistrationTypeEPb',
        self._addressOf(typeLoader), self._valueOf(type),
        self._addressOf(type_return), self._addressOf(version_return),
        ns_return[0], errors, registrationType.value,
        ctypes.addressof(typeRecursionDetected),
    )
    return given, typeRecursionDetected.value

  @overload(
      QQmlTypeLoader, QHashedStringRef, QTypeRevision, QQmlType, int,
      QQmlType.RegistrationType,
  )
  @overload(
      QQmlTypeLoader, QHashedStringRef, QTypeRevision, QQmlType, NoneType,
      QQmlType.RegistrationType,
  )
  @overload(
      QQmlTypeLoader, QHashedStringRef, QTypeRevision, NoneType, int,
      QQmlType.RegistrationType,
  )
  @overload(
      QQmlTypeLoader, QHashedStringRef, QTypeRevision, NoneType, NoneType,
      QQmlType.RegistrationType,
  )
  @overload(
      QQmlTypeLoader, QHashedStringRef, NoneType, QQmlType, int,
      QQmlType.RegistrationType,
  )
  @overload(
      QQmlTypeLoader, QHashedStringRef, NoneType, QQmlType, NoneType,
      QQmlType.RegistrationType,
  )
  @overload(
      QQmlTypeLoader, QHashedStringRef, NoneType, NoneType, int,
      QQmlType.RegistrationType,
  )
  @overload(
      QQmlTypeLoader, QHashedStringRef, NoneType, NoneType, NoneType,
      QQmlType.RegistrationType,
  )
  @overload(
      NoneType, QHashedStringRef, QTypeRevision, QQmlType, int,
      QQmlType.RegistrationType,
  )
  @overload(
      NoneType, QHashedStringRef, QTypeRevision, QQmlType, NoneType,
      QQmlType.RegistrationType,
  )
  @overload(
      NoneType, QHashedStringRef, QTypeRevision, NoneType, int,
      QQmlType.RegistrationType,
  )
  @overload(
      NoneType, QHashedStringRef, QTypeRevision, NoneType, NoneType,
      QQmlType.RegistrationType,
  )
  @overload(
      NoneType, QHashedStringRef, NoneType, QQmlType, int,
      QQmlType.RegistrationType,
  )
  @overload(
      NoneType, QHashedStringRef, NoneType, QQmlType, NoneType,
      QQmlType.RegistrationType,
  )
  @overload(
      NoneType, QHashedStringRef, NoneType, NoneType, int,
      QQmlType.RegistrationType,
  )
  @overload(
      NoneType, QHashedStringRef, NoneType, NoneType, NoneType,
      QQmlType.RegistrationType,
  )
  def resolveType(
      self,
      typeLoader: Optional[QQmlTypeLoader],
      type: QHashedStringRef,
      version_return: Optional[QTypeRevision],
      type_return: Optional[QQmlType],
      errors: Optional[int],
      registrationType: QQmlType.RegistrationType,
  ) -> Tuple[bool, bool]:
    """
    Calls Qt's 'bool QQmlImports::resolveType(QQmlTypeLoader *typeLoader,
    const QHashedStringRef &type, QTypeRevision *version_return, QQmlType
    *type_return, QList<QQmlError> *errors, QQmlType::RegistrationType
    registrationType, bool *typeRecursionDetected) const'.

    Qt's own words: https://doc.qt.io/qt-6/qqmlimports.html#resolveType

    Parameters
    ----------

    typeLoader : Optional[QQmlTypeLoader]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    type : QHashedStringRef
      Passed on as a value: Qt reads the C++ QHashedStringRef, which stays
      Python's own.

    version_return : Optional[QTypeRevision]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    type_return : Optional[QQmlType]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    errors : Optional[int]
      The address of a 'QList<QQmlError>', which no cute class stands for, as
      a number: an int, passed on as it is. None is passed on as no address.

    registrationType : QQmlType.RegistrationType
      Passed on as its number.

    Returns
    -------

    Tuple[bool, bool]
      What Qt gave back. Then what Qt left in 'typeRecursionDetected'.
    """
    #  bool QQmlImports::resolveType(QQmlTypeLoader *typeLoader, const
    #      QHashedStringRef &type, QTypeRevision *version_return, QQmlType
    #      *type_return, QList<QQmlError> *errors, QQmlType::RegistrationType
    #      registrationType, bool *typeRecursionDetected) const
    typeRecursionDetected = ctypes.c_bool()
    given = self.uglySide.call(
        'ritual_ZNK11QQmlImports11resolveTypeEP14QQmlTypeLoaderRK16QHashedS'
        'tringRefP13QTypeRevisionP8QQmlTypeP5QListI9QQmlErrorENS7_16Registr'
        'ationTypeEPb',
        self._addressOf(typeLoader), self._valueOf(type),
        self._addressOf(version_return), self._addressOf(type_return),
        errors, registrationType.value,
        ctypes.addressof(typeRecursionDetected),
    )
    return given, typeRecursionDetected.value

  def resolvedScripts(self) -> QList[ScriptReference]:
    """
    Calls Qt's 'QList<ScriptReference> QQmlImports::resolvedScripts() const'.

    Qt's own words: https://doc.qt.io/qt-6/qqmlimports.html#resolvedScripts

    Returns
    -------

    QList[ScriptReference]
      A new cute list around the copy Qt gave back. Python owns it.
    """
    #  QList<ScriptReference> QQmlImports::resolvedScripts() const
    address = self.uglySide.call(
        'ritual_ZNK11QQmlImports15resolvedScriptsEv',
    )
    return QList[QQmlImports.ScriptReference]._cuteOwning(address)

  def resolvedCompositeSingletons(
      self,
  ) -> QList[CompositeSingletonReference]:
    """
    Calls Qt's 'QList<CompositeSingletonReference>
    QQmlImports::resolvedCompositeSingletons() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmlimports.html#resolvedCompositeSingletons

    Returns
    -------

    QList[CompositeSingletonReference]
      A new cute list around the copy Qt gave back. Python owns it.
    """
    #  QList<CompositeSingletonReference>
    #      QQmlImports::resolvedCompositeSingletons() const
    address = self.uglySide.call(
        'ritual_ZNK11QQmlImports27resolvedCompositeSingletonsEv',
    )
    return QList[QQmlImports.CompositeSingletonReference]._cuteOwning(address)

  @overload(QHashedStringRef)
  def findQualifiedNamespace(
      self,
      prefix: QHashedStringRef,
  ) -> Optional[QQmlImportNamespace]:
    """
    Calls Qt's 'QQmlImportNamespace
    *QQmlImports::findQualifiedNamespace(const QHashedStringRef &a0) const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmlimports.html#findQualifiedNamespace

    Parameters
    ----------

    prefix : QHashedStringRef
      Passed on as a value: Qt reads the C++ QHashedStringRef, which stays
      Python's own.

    Returns
    -------

    Optional[QQmlImportNamespace]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QQmlImportNamespace *QQmlImports::findQualifiedNamespace(const
    #      QHashedStringRef &a0) const
    address = self.uglySide.call(
        'ritual_ZNK11QQmlImports22findQualifiedNamespaceERK16QHashedStringR'
        'ef',
        self._valueOf(prefix),
    )
    from . import QQmlImportNamespace
    return QQmlImportNamespace._cuteAt(address)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_baseUrl.SET
  def _setM_baseUrl(self, value: QUrl) -> None:
    """
    Writes Qt's data member 'QUrl QQmlImports::m_baseUrl'. Anything but what
    the member holds is refused with 'TypeException'.
    """
    from ..QtCore import QUrl
    if not isinstance(value, QUrl):
      raise TypeException('m_baseUrl', value, QUrl)
    #  writes the data member QUrl QQmlImports::m_baseUrl
    self.uglySide.call(
        'ritual_set_11QQmlImports9m_baseUrl', self._valueOf(value),
    )

  @m_base.SET
  def _setM_base(self, value: str) -> None:
    """
    Writes Qt's data member 'QString QQmlImports::m_base'. Anything but what
    the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, str):
      raise TypeException('m_base', value, str)
    #  writes the data member QString QQmlImports::m_base
    self.uglySide.call('ritual_set_11QQmlImports6m_base', value)

  @m_unqualifiedset.SET
  def _setM_unqualifiedset(self, value: QQmlImportNamespace) -> None:
    """
    Writes Qt's data member 'QQmlImportNamespace
    QQmlImports::m_unqualifiedset'. Anything but what the member holds is
    refused with 'TypeException'.
    """
    from . import QQmlImportNamespace
    if not isinstance(value, QQmlImportNamespace):
      raise TypeException('m_unqualifiedset', value, QQmlImportNamespace)
    #  writes the data member QQmlImportNamespace
    #      QQmlImports::m_unqualifiedset
    self.uglySide.call(
        'ritual_set_11QQmlImports16m_unqualifiedset', self._valueOf(value),
    )

  @overload(QUrl)
  @overload(QUrl, str)
  def setBaseUrl(self, url: QUrl, urlString: str = '') -> None:
    """
    Calls Qt's 'void QQmlImports::setBaseUrl(const QUrl &url, const QString
    &urlString)'.

    Qt's own words: https://doc.qt.io/qt-6/qqmlimports.html#setBaseUrl

    Parameters
    ----------

    url : QUrl
      Passed on as a value: Qt reads the C++ QUrl, which stays Python's own.

    urlString : str
      Passed on as it is: a QString is made of it for the call. May be left
      out, as in Qt: it is then ''.
    """
    #  void QQmlImports::setBaseUrl(const QUrl &url, const QString
    #      &urlString)
    self.uglySide.call(
        'ritual_ZN11QQmlImports10setBaseUrlERK4QUrlRK7QString',
        self._valueOf(url), urlString,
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
    Notes what was given, for Qt's 'QQmlImports::QQmlImports()', which is
    called at the first use.

    Qt's own words: https://doc.qt.io/qt-6/qqmlimports.html#QQmlImports
    """
    #  QQmlImports::QQmlImports()
    self._noteCreation(QQmlImports, lambda: Rituals.callFrom(
        'QtQml', 'ritual_ZN11QQmlImportsC1Ev',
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

  @overload(QQmlTypeLoader, QString, int)
  @overload(QQmlTypeLoader, QString, NoneType)
  @overload(QQmlTypeLoader, NoneType, int)
  @overload(QQmlTypeLoader, NoneType, NoneType)
  @overload(NoneType, QString, int)
  @overload(NoneType, QString, NoneType)
  @overload(NoneType, NoneType, int)
  @overload(NoneType, NoneType, NoneType)
  def addImplicitImport(
      self,
      typeLoader: Optional[QQmlTypeLoader],
      localQmldir: Optional[QString],
      errors: Optional[int],
  ) -> QTypeRevision:
    """
    Calls Qt's 'QTypeRevision QQmlImports::addImplicitImport(QQmlTypeLoader
    *typeLoader, QString *localQmldir, QList<QQmlError> *errors)'.

    Qt's own words: https://doc.qt.io/qt-6/qqmlimports.html#addImplicitImport

    Parameters
    ----------

    typeLoader : Optional[QQmlTypeLoader]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    localQmldir : Optional[QString]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    errors : Optional[int]
      The address of a 'QList<QQmlError>', which no cute class stands for, as
      a number: an int, passed on as it is. None is passed on as no address.

    Returns
    -------

    QTypeRevision
      A new cute QTypeRevision around the copy Qt gave back. Python owns it.
    """
    #  QTypeRevision QQmlImports::addImplicitImport(QQmlTypeLoader
    #      *typeLoader, QString *localQmldir, QList<QQmlError> *errors)
    address = self.uglySide.call(
        'ritual_ZN11QQmlImports17addImplicitImportEP14QQmlTypeLoaderP7QStri'
        'ngP5QListI9QQmlErrorE',
        self._addressOf(typeLoader), self._addressOf(localQmldir), errors,
    )
    from ..QtCore import QTypeRevision
    return QTypeRevision._cuteOwning(address)

  @overload(QQmlImportInstance, str, QUrl)
  @overload(NoneType, str, QUrl)
  def addInlineComponentImport(
      self,
      importInstance: Optional[QQmlImportInstance],
      name: str,
      importUrl: QUrl,
  ) -> bool:
    """
    Calls Qt's 'bool QQmlImports::addInlineComponentImport(QQmlImportInstance
    *const importInstance, const QString &name, const QUrl &importUrl)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmlimports.html#addInlineComponentImport

    Parameters
    ----------

    importInstance : Optional[QQmlImportInstance]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    name : str
      Passed on as it is: a QString is made of it for the call.

    importUrl : QUrl
      Passed on as a value: Qt reads the C++ QUrl, which stays Python's own.
    """
    #  bool QQmlImports::addInlineComponentImport(QQmlImportInstance *const
    #      importInstance, const QString &name, const QUrl &importUrl)
    return self.uglySide.call(
        'ritual_ZN11QQmlImports24addInlineComponentImportEP18QQmlImportInst'
        'anceRK7QStringRK4QUrl',
        self._addressOf(importInstance), name, self._valueOf(importUrl),
    )

  @overload(
      QQmlTypeLoader, str, str, QTypeRevision, ImportFlags, int, QString,
      int,
  )
  @overload(
      QQmlTypeLoader, str, str, QTypeRevision, ImportFlags, int, QString,
      NoneType,
  )
  @overload(
      QQmlTypeLoader, str, str, QTypeRevision, ImportFlags, int, NoneType,
      int,
  )
  @overload(
      QQmlTypeLoader, str, str, QTypeRevision, ImportFlags, int, NoneType,
      NoneType,
  )
  @overload(
      NoneType, str, str, QTypeRevision, ImportFlags, int, QString, int,
  )
  @overload(
      NoneType, str, str, QTypeRevision, ImportFlags, int, QString, NoneType,
  )
  @overload(
      NoneType, str, str, QTypeRevision, ImportFlags, int, NoneType, int,
  )
  @overload(
      NoneType, str, str, QTypeRevision, ImportFlags, int, NoneType,
      NoneType,
  )
  def addFileImport(
      self,
      typeLoader: Optional[QQmlTypeLoader],
      uri: str,
      prefix: str,
      requestedVersion: QTypeRevision,
      flags: ImportFlags,
      precedence: int,
      localQmldir: Optional[QString],
      errors: Optional[int],
  ) -> QTypeRevision:
    """
    Calls Qt's 'QTypeRevision QQmlImports::addFileImport(QQmlTypeLoader
    *typeLoader, const QString &uri, const QString &prefix, QTypeRevision
    requestedVersion, ImportFlags flags, quint8 precedence, QString
    *localQmldir, QList<QQmlError> *errors)'.

    Qt's own words: https://doc.qt.io/qt-6/qqmlimports.html#addFileImport

    Parameters
    ----------

    typeLoader : Optional[QQmlTypeLoader]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    uri : str
      Passed on as it is: a QString is made of it for the call.

    prefix : str
      Passed on as it is: a QString is made of it for the call.

    requestedVersion : QTypeRevision
      Passed on as a value: Qt reads the C++ QTypeRevision, which stays
      Python's own.

    flags : ImportFlags
      Passed on as its number.

    precedence : int
      Passed on as it is.

    localQmldir : Optional[QString]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    errors : Optional[int]
      The address of a 'QList<QQmlError>', which no cute class stands for, as
      a number: an int, passed on as it is. None is passed on as no address.

    Returns
    -------

    QTypeRevision
      A new cute QTypeRevision around the copy Qt gave back. Python owns it.
    """
    #  QTypeRevision QQmlImports::addFileImport(QQmlTypeLoader *typeLoader,
    #      const QString &uri, const QString &prefix, QTypeRevision
    #      requestedVersion, ImportFlags flags, quint8 precedence, QString
    #      *localQmldir, QList<QQmlError> *errors)
    address = self.uglySide.call(
        'ritual_ZN11QQmlImports13addFileImportEP14QQmlTypeLoaderRK7QStringS'
        '4_13QTypeRevision6QFlagsINS_10ImportFlagEEhPS2_P5QListI9QQmlErrorE',
        self._addressOf(typeLoader), uri, prefix,
        self._valueOf(requestedVersion), flags.value, precedence,
        self._addressOf(localQmldir), errors,
    )
    from ..QtCore import QTypeRevision
    return QTypeRevision._cuteOwning(address)

  @overload(
      QQmlTypeLoader, str, str, QTypeRevision, str, str, ImportFlags, int,
      int,
  )
  @overload(
      QQmlTypeLoader, str, str, QTypeRevision, str, str, ImportFlags, int,
      NoneType,
  )
  @overload(
      NoneType, str, str, QTypeRevision, str, str, ImportFlags, int, int,
  )
  @overload(
      NoneType, str, str, QTypeRevision, str, str, ImportFlags, int,
      NoneType,
  )
  def addLibraryImport(
      self,
      typeLoader: Optional[QQmlTypeLoader],
      uri: str,
      prefix: str,
      requestedVersion: QTypeRevision,
      qmldirIdentifier: str,
      qmldirUrl: str,
      flags: ImportFlags,
      precedence: int,
      errors: Optional[int],
  ) -> QTypeRevision:
    """
    Calls Qt's 'QTypeRevision QQmlImports::addLibraryImport(QQmlTypeLoader
    *typeLoader, const QString &uri, const QString &prefix, QTypeRevision
    requestedVersion, const QString &qmldirIdentifier, const QString
    &qmldirUrl, ImportFlags flags, quint8 precedence, QList<QQmlError>
    *errors)'.

    Qt's own words: https://doc.qt.io/qt-6/qqmlimports.html#addLibraryImport

    Parameters
    ----------

    typeLoader : Optional[QQmlTypeLoader]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    uri : str
      Passed on as it is: a QString is made of it for the call.

    prefix : str
      Passed on as it is: a QString is made of it for the call.

    requestedVersion : QTypeRevision
      Passed on as a value: Qt reads the C++ QTypeRevision, which stays
      Python's own.

    qmldirIdentifier : str
      Passed on as it is: a QString is made of it for the call.

    qmldirUrl : str
      Passed on as it is: a QString is made of it for the call.

    flags : ImportFlags
      Passed on as its number.

    precedence : int
      Passed on as it is.

    errors : Optional[int]
      The address of a 'QList<QQmlError>', which no cute class stands for, as
      a number: an int, passed on as it is. None is passed on as no address.

    Returns
    -------

    QTypeRevision
      A new cute QTypeRevision around the copy Qt gave back. Python owns it.
    """
    #  QTypeRevision QQmlImports::addLibraryImport(QQmlTypeLoader
    #      *typeLoader, const QString &uri, const QString &prefix,
    #      QTypeRevision requestedVersion, const QString &qmldirIdentifier,
    #      const QString &qmldirUrl, ImportFlags flags, quint8 precedence,
    #      QList<QQmlError> *errors)
    address = self.uglySide.call(
        'ritual_ZN11QQmlImports16addLibraryImportEP14QQmlTypeLoaderRK7QStri'
        'ngS4_13QTypeRevisionS4_S4_6QFlagsINS_10ImportFlagEEhP5QListI9QQmlE'
        'rrorE',
        self._addressOf(typeLoader), uri, prefix,
        self._valueOf(requestedVersion), qmldirIdentifier, qmldirUrl,
        flags.value, precedence, errors,
    )
    from ..QtCore import QTypeRevision
    return QTypeRevision._cuteOwning(address)

  @overload(QQmlTypeLoader, str, QTypeRevision, str, str, str, int)
  @overload(QQmlTypeLoader, str, QTypeRevision, str, str, str, NoneType)
  @overload(NoneType, str, QTypeRevision, str, str, str, int)
  @overload(NoneType, str, QTypeRevision, str, str, str, NoneType)
  def updateQmldirContent(
      self,
      typeLoader: Optional[QQmlTypeLoader],
      uri: str,
      version: QTypeRevision,
      prefix: str,
      qmldirIdentifier: str,
      qmldirUrl: str,
      errors: Optional[int],
  ) -> QTypeRevision:
    """
    Calls Qt's 'QTypeRevision QQmlImports::updateQmldirContent(QQmlTypeLoader
    *typeLoader, const QString &uri, QTypeRevision version, const QString
    &prefix, const QString &qmldirIdentifier, const QString &qmldirUrl,
    QList<QQmlError> *errors)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmlimports.html#updateQmldirContent

    Parameters
    ----------

    typeLoader : Optional[QQmlTypeLoader]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    uri : str
      Passed on as it is: a QString is made of it for the call.

    version : QTypeRevision
      Passed on as a value: Qt reads the C++ QTypeRevision, which stays
      Python's own.

    prefix : str
      Passed on as it is: a QString is made of it for the call.

    qmldirIdentifier : str
      Passed on as it is: a QString is made of it for the call.

    qmldirUrl : str
      Passed on as it is: a QString is made of it for the call.

    errors : Optional[int]
      The address of a 'QList<QQmlError>', which no cute class stands for, as
      a number: an int, passed on as it is. None is passed on as no address.

    Returns
    -------

    QTypeRevision
      A new cute QTypeRevision around the copy Qt gave back. Python owns it.
    """
    #  QTypeRevision QQmlImports::updateQmldirContent(QQmlTypeLoader
    #      *typeLoader, const QString &uri, QTypeRevision version, const
    #      QString &prefix, const QString &qmldirIdentifier, const QString
    #      &qmldirUrl, QList<QQmlError> *errors)
    address = self.uglySide.call(
        'ritual_ZN11QQmlImports19updateQmldirContentEP14QQmlTypeLoaderRK7QS'
        'tring13QTypeRevisionS4_S4_S4_P5QListI9QQmlErrorE',
        self._addressOf(typeLoader), uri, self._valueOf(version), prefix,
        qmldirIdentifier, qmldirUrl, errors,
    )
    from ..QtCore import QTypeRevision
    return QTypeRevision._cuteOwning(address)

  @overload(QQmlTypeNameCache)
  @overload(NoneType)
  def populateCache(self, cache: Optional[QQmlTypeNameCache]) -> None:
    """
    Calls Qt's 'void QQmlImports::populateCache(QQmlTypeNameCache *cache)
    const'.

    Qt's own words: https://doc.qt.io/qt-6/qqmlimports.html#populateCache

    Parameters
    ----------

    cache : Optional[QQmlTypeNameCache]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QQmlImports::populateCache(QQmlTypeNameCache *cache) const
    self.uglySide.call(
        'ritual_ZNK11QQmlImports13populateCacheEP17QQmlTypeNameCache',
        self._addressOf(cache),
    )

  @overload(str)
  def importNamespace(self, prefix: str) -> Optional[QQmlImportNamespace]:
    """
    Calls Qt's 'QQmlImportNamespace *QQmlImports::importNamespace(const
    QString &prefix)'.

    Qt's own words: https://doc.qt.io/qt-6/qqmlimports.html#importNamespace

    Parameters
    ----------

    prefix : str
      Passed on as it is: a QString is made of it for the call.

    Returns
    -------

    Optional[QQmlImportNamespace]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QQmlImportNamespace *QQmlImports::importNamespace(const QString
    #      &prefix)
    address = self.uglySide.call(
        'ritual_ZN11QQmlImports15importNamespaceERK7QString', prefix,
    )
    from . import QQmlImportNamespace
    return QQmlImportNamespace._cuteAt(address)

  @overload(
      QQmlTypeLoader, str, QTypeRevision, QQmlTypeLoaderQmldirContent, int,
  )
  @overload(
      QQmlTypeLoader, str, QTypeRevision, QQmlTypeLoaderQmldirContent,
      NoneType,
  )
  @overload(QQmlTypeLoader, str, QTypeRevision, NoneType, int)
  @overload(QQmlTypeLoader, str, QTypeRevision, NoneType, NoneType)
  @overload(NoneType, str, QTypeRevision, QQmlTypeLoaderQmldirContent, int)
  @overload(
      NoneType, str, QTypeRevision, QQmlTypeLoaderQmldirContent, NoneType,
  )
  @overload(NoneType, str, QTypeRevision, NoneType, int)
  @overload(NoneType, str, QTypeRevision, NoneType, NoneType)
  def importExtension(
      self,
      typeLoader: Optional[QQmlTypeLoader],
      uri: str,
      version: QTypeRevision,
      qmldir: Optional[QQmlTypeLoaderQmldirContent],
      errors: Optional[int],
  ) -> QTypeRevision:
    """
    Calls Qt's 'QTypeRevision QQmlImports::importExtension(QQmlTypeLoader
    *typeLoader, const QString &uri, QTypeRevision version, const
    QQmlTypeLoaderQmldirContent *qmldir, QList<QQmlError> *errors)'.

    Qt's own words: https://doc.qt.io/qt-6/qqmlimports.html#importExtension

    Parameters
    ----------

    typeLoader : Optional[QQmlTypeLoader]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    uri : str
      Passed on as it is: a QString is made of it for the call.

    version : QTypeRevision
      Passed on as a value: Qt reads the C++ QTypeRevision, which stays
      Python's own.

    qmldir : Optional[QQmlTypeLoaderQmldirContent]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    errors : Optional[int]
      The address of a 'QList<QQmlError>', which no cute class stands for, as
      a number: an int, passed on as it is. None is passed on as no address.

    Returns
    -------

    QTypeRevision
      A new cute QTypeRevision around the copy Qt gave back. Python owns it.
    """
    #  QTypeRevision QQmlImports::importExtension(QQmlTypeLoader *typeLoader,
    #      const QString &uri, QTypeRevision version, const
    #      QQmlTypeLoaderQmldirContent *qmldir, QList<QQmlError> *errors)
    address = self.uglySide.call(
        'ritual_ZN11QQmlImports15importExtensionEP14QQmlTypeLoaderRK7QStrin'
        'g13QTypeRevisionPK27QQmlTypeLoaderQmldirContentP5QListI9QQmlErrorE',
        self._addressOf(typeLoader), uri, self._valueOf(version),
        self._addressOf(qmldir), errors,
    )
    from ..QtCore import QTypeRevision
    return QTypeRevision._cuteOwning(address)

  @overload(QQmlTypeLoaderQmldirContent, QTypeRevision)
  def registerBuiltinModuleTypes(
      self,
      qmldir: QQmlTypeLoaderQmldirContent,
      version: QTypeRevision,
  ) -> None:
    """
    Calls Qt's 'void QQmlImports::registerBuiltinModuleTypes(const
    QQmlTypeLoaderQmldirContent &qmldir, QTypeRevision version)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmlimports.html#registerBuiltinModuleTypes

    Parameters
    ----------

    qmldir : QQmlTypeLoaderQmldirContent
      Passed on as a value: Qt reads the C++ QQmlTypeLoaderQmldirContent,
      which stays Python's own.

    version : QTypeRevision
      Passed on as a value: Qt reads the C++ QTypeRevision, which stays
      Python's own.
    """
    #  void QQmlImports::registerBuiltinModuleTypes(const
    #      QQmlTypeLoaderQmldirContent &qmldir, QTypeRevision version)
    self.uglySide.call(
        'ritual_ZN11QQmlImports26registerBuiltinModuleTypesERK27QQmlTypeLoa'
        'derQmldirContent13QTypeRevision',
        self._valueOf(qmldir), self._valueOf(version),
    )

  @overload(QQmlTypeLoader, str, str, QQmlTypeLoaderQmldirContent, int)
  @overload(QQmlTypeLoader, str, str, QQmlTypeLoaderQmldirContent, NoneType)
  @overload(QQmlTypeLoader, str, str, NoneType, int)
  @overload(QQmlTypeLoader, str, str, NoneType, NoneType)
  @overload(NoneType, str, str, QQmlTypeLoaderQmldirContent, int)
  @overload(NoneType, str, str, QQmlTypeLoaderQmldirContent, NoneType)
  @overload(NoneType, str, str, NoneType, int)
  @overload(NoneType, str, str, NoneType, NoneType)
  def getQmldirContent(
      self,
      typeLoader: Optional[QQmlTypeLoader],
      qmldirIdentifier: str,
      uri: str,
      qmldir: Optional[QQmlTypeLoaderQmldirContent],
      errors: Optional[int],
  ) -> bool:
    """
    Calls Qt's 'bool QQmlImports::getQmldirContent(QQmlTypeLoader
    *typeLoader, const QString &qmldirIdentifier, const QString &uri,
    QQmlTypeLoaderQmldirContent *qmldir, QList<QQmlError> *errors)'.

    Qt's own words: https://doc.qt.io/qt-6/qqmlimports.html#getQmldirContent

    Parameters
    ----------

    typeLoader : Optional[QQmlTypeLoader]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    qmldirIdentifier : str
      Passed on as it is: a QString is made of it for the call.

    uri : str
      Passed on as it is: a QString is made of it for the call.

    qmldir : Optional[QQmlTypeLoaderQmldirContent]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    errors : Optional[int]
      The address of a 'QList<QQmlError>', which no cute class stands for, as
      a number: an int, passed on as it is. None is passed on as no address.
    """
    #  bool QQmlImports::getQmldirContent(QQmlTypeLoader *typeLoader, const
    #      QString &qmldirIdentifier, const QString &uri,
    #      QQmlTypeLoaderQmldirContent *qmldir, QList<QQmlError> *errors)
    return self.uglySide.call(
        'ritual_ZN11QQmlImports16getQmldirContentEP14QQmlTypeLoaderRK7QStri'
        'ngS4_P27QQmlTypeLoaderQmldirContentP5QListI9QQmlErrorE',
        self._addressOf(typeLoader), qmldirIdentifier, uri,
        self._addressOf(qmldir), errors,
    )

  @overload(str, QQmlTypeLoader)
  @overload(str, NoneType)
  def resolvedUri(
      self,
      dir_arg: str,
      typeLoader: Optional[QQmlTypeLoader],
  ) -> str:
    """
    Calls Qt's 'QString QQmlImports::resolvedUri(const QString &dir_arg,
    QQmlTypeLoader *typeLoader)'.

    Qt's own words: https://doc.qt.io/qt-6/qqmlimports.html#resolvedUri

    Parameters
    ----------

    dir_arg : str
      Passed on as it is: a QString is made of it for the call.

    typeLoader : Optional[QQmlTypeLoader]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    Returns
    -------

    str
      The text Qt gave back.
    """
    #  QString QQmlImports::resolvedUri(const QString &dir_arg,
    #      QQmlTypeLoader *typeLoader)
    return self.uglySide.call(
        'ritual_ZN11QQmlImports11resolvedUriERK7QStringP14QQmlTypeLoader',
        dir_arg, self._addressOf(typeLoader),
    )

  @staticmethod
  def addImportToNamespace(*__, **_) -> Never:
    """
    Qt's 'QQmlImports::addImportToNamespace': a template: a pattern and no
    single function.
    """
    raise NotImplementedError(
        "'QQmlImports.addImportToNamespace' has no cute function yet. Qt's "
        "'QQmlImports::addImportToNamespace': a template: a pattern and no "
        "single function.")

  @staticmethod
  def finalizeImport(*__, **_) -> Never:
    """
    Qt's 'QQmlImports::finalizeImport': a template: a pattern and no single
    function.
    """
    raise NotImplementedError(
        "'QQmlImports.finalizeImport' has no cute function yet. Qt's "
        "'QQmlImports::finalizeImport': a template: a pattern and no single "
        "function.")
