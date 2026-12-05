"""
QQmlJSImporter binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtQmlCompiler/6.12.0/QtQmlCompiler/private/qqmljsimporter_p.h, Qt 6.12.0.
#  Changes made here are lost.
#
#  Qt means QQmlJSImporter to be private: it declares the class in a header
#  it calls private. cutienator does not care. Qt hands objects of the class
#  out all the same, and a class we are handed is a class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.keenum import Kee
from worktoy.waitaminute import TypeException

from ..cute import CuteMixin, CuteNum, MetaCute, WAIT
from ..occult import Rituals
from ..QtCore import QList, QStringList
from ..QtQml import QQmlDirParser, QQmlJS
from . import QQmlJSImporterFlags, QQmlJS

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Never, Optional

  from ..QtCore import QTypeRevision
  from . import QQmlJSResourceFileMapper
else:
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  QQmlJSResourceFileMapper = WAIT['QQmlJSResourceFileMapper']
  QTypeRevision = WAIT['QTypeRevision']

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class QQmlJSImporter(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's QQmlJSImporter: a plain Python object standing in
  front of one C++ QQmlJSImporter.

  C++ hands a QQmlJSImporter around as a copy, so every C++ QQmlJSImporter
  behind a cute one is Python's own: it is removed, by the ritual named in
  '__delete_ritual__', when the cute object goes.

  What exists
  -----------

  Every function of Qt's QQmlJSImporter that has a ritual and that Python can
  call so far, 30 names in all: 'resourceFileMapper',
  'setResourceFileMapper', 'metaDataMapper', 'setMetaDataMapper',
  'importHardCodedBuiltins', 'importQmldirs', 'importDirectory',
  'importModule', 'builtinInternalNames', 'takeGlobalWarnings',
  'importPaths', 'setImportPaths', 'clearCache', 'pathOfModule',
  'runImportVisitor', 'flags', 'builtinImportHelper', 'importHelper',
  'processImport', 'insertAliases', 'insertExport', 'computeSeenVersion',
  'importDependencies', 'createQmldirParserForFile', 'readQmltypes',
  'readQmldir', 'readDirectory', 'setQualifiedNamesOn', 'useOptionalImports',
  'preferQmlFilesFromSourceFolder'. It can be made from Python, in 2 ways;
  see '__init__'. The data members of Qt's QQmlJSImporter that Python can
  read are attributes, 6 in all: 'm_importPaths', 'm_globalWarnings',
  'm_builtins', 'm_mapper', 'm_metaDataMapper', 'm_flags'; see the section
  'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QQmlJSScope::Ptr QQmlJSImporter::importFile(const QString &file)':
    gives a type Python has no way to take yet.
  - Qt's 'QHash<QString, QQmlJSScope::Ptr> QQmlJSImporter::importedFiles()
    const': gives a type Python has no way to take yet.
  - Qt's 'QQmlJSScope::ConstPtr QQmlJSImporter::jsGlobalObject()': gives a
    type Python has no way to take yet.
  - Qt's 'void QQmlJSImporter::setImportVisitor(ImportVisitor visitor)':
    takes a type Python has no way to hand over yet.
  - Qt's 'void QQmlJSImporter::setFlags(const QQmlJSImporterFlags &flags)':
    names 'QQmlJSImporterFlags', which has no cute class yet.
  - Qt's 'QQmlJSScope::Export QQmlJSImporter::resolveConflictingExports(const
    QQmlJS::Import &importDescription, const QQmlJSExportedScope &val, quint8
    precedence, QHash<QString, QList<QQmlJSScope::Export>> *seenExports,
    QQmlJSImporter::AvailableTypes *types)': names 'QQmlJSExportedScope',
    which has no cute class yet.
  - Qt's 'void QQmlJSImporter::insertExportWithConflictingVersion(const
    QQmlJSExportedScope &val, quint8 precedence, const QString &qmlName,
    const QQmlJSScope::Export &valExport, const QQmlJSScope::ConstPtr &scope,
    QHash<QString, QList<QQmlJSScope::Export>> *seenExports,
    QQmlJSImporter::AvailableTypes *types, SeenVersion seenVersion) const':
    names 'QQmlJSExportedScope', which has no cute class yet.
  - Qt's 'void QQmlJSImporter::insertExports(const QQmlJS::Import
    &importDescription, const QQmlJSExportedScope &val, const QString
    &cppName, quint8 precedence, QHash<QString, QList<QQmlJSScope::Export>>
    *seenExports, QQmlJSImporter::AvailableTypes *types)': names
    'QQmlJSExportedScope', which has no cute class yet.
  - Qt's 'QQmlJSScope::Ptr QQmlJSImporter::localFile2QQmlJSScope(const
    QString &filePath)': gives a type Python has no way to take yet.
  - Qt's 'QQmlJSImporter::~QQmlJSImporter()': the destructor: Python removes
    its C++ QQmlJSImporter by it, and has no other use for it.
  - Qt's 'writes the data member std::optional<AvailableTypes>
    QQmlJSImporter::m_builtins': a data member of a type Python has no way to
    hand over yet.

  What to expect
  --------------

  - The C++ QQmlJSImporter is created at the first use, not by
    'QQmlJSImporter(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a QQmlJSImporter back gives a copy the ritual made for
    Python, in a new cute QQmlJSImporter.
  - Each name of Qt's QQmlJSImporter that has no cute function yet,
    'importFile', 'importedFiles', 'insertExportWithConflictingVersion',
    'insertExports', 'jsGlobalObject', 'localFile2QQmlJSScope',
    'resolveConflictingExports', 'setFlags', 'setImportVisitor', holds a
    function that raises 'NotImplementedError', and its docstring says why.
  """

  #  The enums Qt writes inside QQmlJSImporter, each a class in here as in
  #  C++, and the names Qt has for the combinations of its flags enums.

  class SeenVersion(CuteNum):
    """
    The enum 'QQmlJSImporter::SeenVersion' of Qt, with the 3 names Qt gives
    in it.
    """

    LowerVersion = Kee[int](0)
    SameVersion = Kee[int](1)
    HigherVersion = Kee[int](2)

  #  The classes Qt writes inside QQmlJSImporter, each a class in here as in
  #  C++.

  class AvailableTypes(CuteMixin, metaclass=MetaCute):
    """
    The cute side of Qt's QQmlJSImporter::AvailableTypes: a plain Python
    object standing in front of one C++ QQmlJSImporter::AvailableTypes.

    C++ hands a QQmlJSImporter::AvailableTypes around as a copy, so every C++
    QQmlJSImporter::AvailableTypes behind a cute one is Python's own: it is
    removed, by the ritual named in '__delete_ritual__', when the cute object
    goes.

    What exists
    -----------

    No function of Qt's QQmlJSImporter::AvailableTypes yet. It can be made
    from Python, in 2 ways; see '__init__'. The data members of Qt's
    QQmlJSImporter::AvailableTypes that Python can read are attributes, 5 in
    all: 'cppNames', 'qmlNames', 'staticModules', 'warnings',
    'hasSystemModule'; see the section 'NAMESPACE'.

    What has a ritual and is left out, and why
    ------------------------------------------

    - Qt's 'QQmlJSImporter::AvailableTypes::~AvailableTypes()': the
      destructor: Python removes its C++ QQmlJSImporter::AvailableTypes by
      it, and has no other use for it.

    What to expect
    --------------

    - The C++ QQmlJSImporter::AvailableTypes is created at the first use, not
      by 'QQmlJSImporter::AvailableTypes(...)'.
    - A wrong argument is refused in Python, with 'DispatchException', and
      never reaches C++.
    - None is taken wherever Qt takes an object by its address, or text as C
      has it, and is passed on as nothing. Whether Qt can do with nothing
      there is as in C++.
    - A function giving a QQmlJSImporter::AvailableTypes back gives a copy
      the ritual made for Python, in a new cute
      QQmlJSImporter::AvailableTypes.
    """

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    #  Class Variables
    #  The class of Qt this class stands for.
    __qt_class__ = 'QQmlJSImporter::AvailableTypes'

    #  What C++ makes a QQmlJSImporter::AvailableTypes of, unasked, where a
    #  QQmlJSImporter::AvailableTypes is taken: the one argument of each
    #  constructor Qt does not declare 'explicit'. A call given one of these
    #  where a QQmlJSImporter::AvailableTypes is taken makes one of it; see
    #  'CuteSpace'.
    __implicit_from__ = ('QQmlJS.ContextualTypes',)

    #  Qt's '~QQmlJSImporter::AvailableTypes()'. Naming it makes this a value
    #  class: Python owns every C++ QQmlJSImporter::AvailableTypes behind a
    #  cute one, and removes it by this ritual.
    __delete_ritual__ = 'ritual_ZN14QQmlJSImporter14AvailableTypesD1Ev'

    #  Fallback Variables

    #  Private Variables

    #  Public Variables
    #  The data members of Qt's QQmlJSImporter::AvailableTypes, each read and
    #  written by rituals of its own. A member that is a value of a class is
    #  read in place: what reading it gives stands for the member itself, so
    #  a change made through it changes this object, as in C++. One that
    #  cannot be changed has no function writing it, and writing it is
    #  refused.
    cppNames = Field()
    qmlNames = Field()
    staticModules = Field()
    warnings = Field()
    hasSystemModule = Field()

    #  Virtual Variables

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @cppNames.GET
    def _getCppNames(self) -> QQmlJS.ContextualTypes:
      """
      Reads Qt's data member 'QQmlJS::ContextualTypes
      QQmlJSImporter::AvailableTypes::cppNames' in place: what it gives
      stands for the member itself, and a change made through it changes this
      QQmlJSImporter::AvailableTypes. It keeps this object alive while it is
      held.
      """
      #  reads the data member QQmlJS::ContextualTypes
      #      QQmlJSImporter::AvailableTypes::cppNames
      address = self.uglySide.call(
          'ritual_get_14QQmlJSImporter14AvailableTypes8cppNames',
      )
      return QQmlJS.ContextualTypes._cuteInside(address, self)

    @qmlNames.GET
    def _getQmlNames(self) -> QQmlJS.ContextualTypes:
      """
      Reads Qt's data member 'QQmlJS::ContextualTypes
      QQmlJSImporter::AvailableTypes::qmlNames' in place: what it gives
      stands for the member itself, and a change made through it changes this
      QQmlJSImporter::AvailableTypes. It keeps this object alive while it is
      held.
      """
      #  reads the data member QQmlJS::ContextualTypes
      #      QQmlJSImporter::AvailableTypes::qmlNames
      address = self.uglySide.call(
          'ritual_get_14QQmlJSImporter14AvailableTypes8qmlNames',
      )
      return QQmlJS.ContextualTypes._cuteInside(address, self)

    @staticModules.GET
    def _getStaticModules(self) -> QStringList:
      """
      Reads Qt's data member 'QStringList
      QQmlJSImporter::AvailableTypes::staticModules' in place: what it gives
      stands for the member itself, and a change made through it changes this
      QQmlJSImporter::AvailableTypes. It keeps this object alive while it is
      held.
      """
      #  reads the data member QStringList
      #      QQmlJSImporter::AvailableTypes::staticModules
      address = self.uglySide.call(
          'ritual_get_14QQmlJSImporter14AvailableTypes13staticModules',
      )
      return QStringList._cuteInside(address, self)

    @warnings.GET
    def _getWarnings(self) -> QList[QQmlJS.DiagnosticMessage]:
      """
      Reads Qt's data member 'QList<QQmlJS::DiagnosticMessage>
      QQmlJSImporter::AvailableTypes::warnings' in place: what it gives
      stands for the member itself, and a change made through it changes this
      QQmlJSImporter::AvailableTypes. It keeps this object alive while it is
      held.
      """
      #  reads the data member QList<QQmlJS::DiagnosticMessage>
      #      QQmlJSImporter::AvailableTypes::warnings
      address = self.uglySide.call(
          'ritual_get_14QQmlJSImporter14AvailableTypes8warnings',
      )
      return QList[QQmlJS.DiagnosticMessage]._cuteInside(address, self)

    @hasSystemModule.GET
    def _getHasSystemModule(self) -> bool:
      """
      Reads Qt's data member 'bool
      QQmlJSImporter::AvailableTypes::hasSystemModule'.
      """
      #  reads the data member bool
      #      QQmlJSImporter::AvailableTypes::hasSystemModule
      return self.uglySide.call(
          'ritual_get_14QQmlJSImporter14AvailableTypes15hasSystemModule',
      )

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @cppNames.SET
    def _setCppNames(self, value: QQmlJS.ContextualTypes) -> None:
      """
      Writes Qt's data member 'QQmlJS::ContextualTypes
      QQmlJSImporter::AvailableTypes::cppNames'. Anything but what the member
      holds is refused with 'TypeException'.
      """
      if not isinstance(value, QQmlJS.ContextualTypes):
        raise TypeException('cppNames', value, QQmlJS.ContextualTypes)
      #  writes the data member QQmlJS::ContextualTypes
      #      QQmlJSImporter::AvailableTypes::cppNames
      self.uglySide.call(
          'ritual_set_14QQmlJSImporter14AvailableTypes8cppNames',
          self._valueOf(value),
      )

    @qmlNames.SET
    def _setQmlNames(self, value: QQmlJS.ContextualTypes) -> None:
      """
      Writes Qt's data member 'QQmlJS::ContextualTypes
      QQmlJSImporter::AvailableTypes::qmlNames'. Anything but what the member
      holds is refused with 'TypeException'.
      """
      if not isinstance(value, QQmlJS.ContextualTypes):
        raise TypeException('qmlNames', value, QQmlJS.ContextualTypes)
      #  writes the data member QQmlJS::ContextualTypes
      #      QQmlJSImporter::AvailableTypes::qmlNames
      self.uglySide.call(
          'ritual_set_14QQmlJSImporter14AvailableTypes8qmlNames',
          self._valueOf(value),
      )

    @staticModules.SET
    def _setStaticModules(self, value: QStringList) -> None:
      """
      Writes Qt's data member 'QStringList
      QQmlJSImporter::AvailableTypes::staticModules'. Anything but what the
      member holds is refused with 'TypeException'.
      """
      if isinstance(value, (list, tuple)):
        value = QStringList(value)
      if not isinstance(value, QStringList):
        raise TypeException('staticModules', value, QStringList)
      #  writes the data member QStringList
      #      QQmlJSImporter::AvailableTypes::staticModules
      self.uglySide.call(
          'ritual_set_14QQmlJSImporter14AvailableTypes13staticModules',
          self._valueOf(value),
      )

    @warnings.SET
    def _setWarnings(self, value: QList[QQmlJS.DiagnosticMessage]) -> None:
      """
      Writes Qt's data member 'QList<QQmlJS::DiagnosticMessage>
      QQmlJSImporter::AvailableTypes::warnings'. Anything but what the member
      holds is refused with 'TypeException'.
      """
      if isinstance(value, (list, tuple)):
        value = QList[QQmlJS.DiagnosticMessage](value)
      if not isinstance(value, QList[QQmlJS.DiagnosticMessage]):
        raise TypeException(
            'warnings', value, QList[QQmlJS.DiagnosticMessage])
      #  writes the data member QList<QQmlJS::DiagnosticMessage>
      #      QQmlJSImporter::AvailableTypes::warnings
      self.uglySide.call(
          'ritual_set_14QQmlJSImporter14AvailableTypes8warnings',
          self._valueOf(value),
      )

    @hasSystemModule.SET
    def _setHasSystemModule(self, value: bool) -> None:
      """
      Writes Qt's data member 'bool
      QQmlJSImporter::AvailableTypes::hasSystemModule'. Anything but what the
      member holds is refused with 'TypeException'.
      """
      if not isinstance(value, bool):
        raise TypeException('hasSystemModule', value, bool)
      #  writes the data member bool
      #      QQmlJSImporter::AvailableTypes::hasSystemModule
      self.uglySide.call(
          'ritual_set_14QQmlJSImporter14AvailableTypes15hasSystemModule',
          value,
      )

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    def __copy__(self) -> AvailableTypes:
      """
      Gives a new QQmlJSImporter::AvailableTypes made by Qt's copy
      constructor: a C++ QQmlJSImporter::AvailableTypes of its own, which
      Python owns, holding what this one holds.
      """
      return QQmlJSImporter.AvailableTypes(self)

    def __deepcopy__(self, memo: dict) -> AvailableTypes:
      """As '__copy__': C++ copies a QQmlJSImporter::AvailableTypes whole."""
      return QQmlJSImporter.AvailableTypes(self)

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @overload(WAIT['QQmlJS.ContextualTypes'])
    def __init__(self, builtins: QQmlJS.ContextualTypes) -> None:
      """
      Notes what was given, for Qt's
      'QQmlJSImporter::AvailableTypes::AvailableTypes(QQmlJS::ContextualTypes
      builtins)', which is called at the first use.

      Qt's own words:
      https://doc.qt.io/qt-6/qqmljsimporter-availabletypes.html

      Parameters
      ----------

      builtins : QQmlJS.ContextualTypes
        Passed on as a value: Qt reads the C++ QQmlJS::ContextualTypes, which
        stays Python's own.
      """
      #  QQmlJSImporter::AvailableTypes::AvailableTypes(QQmlJS::
      #      ContextualTypes builtins)
      self._noteCreation(
          QQmlJSImporter.AvailableTypes, lambda: Rituals.callFrom(
              'QtQmlCompiler',
              'ritual_ZN14QQmlJSImporter14AvailableTypesC1EN6QQmlJS15Contex'
              'tualTypesE',
              self._valueOf(builtins),
          ))

    @overload(THIS)
    def __init__(self, other: QQmlJSImporter.AvailableTypes) -> None:
      """
      Notes what was given, for Qt's
      'QQmlJSImporter::AvailableTypes::AvailableTypes(const
      QQmlJSImporter::AvailableTypes &other)', which is called at the first
      use.

      Qt's own words:
      https://doc.qt.io/qt-6/qqmljsimporter-availabletypes.html

      Parameters
      ----------

      other : QQmlJSImporter.AvailableTypes
        Passed on as a value: Qt reads the C++
        QQmlJSImporter::AvailableTypes, which stays Python's own.
      """
      #  QQmlJSImporter::AvailableTypes::AvailableTypes(const
      #      QQmlJSImporter::AvailableTypes &other)
      self._noteCreation(
          QQmlJSImporter.AvailableTypes, lambda: Rituals.callFrom(
              'QtQmlCompiler',
              'ritual_ZN14QQmlJSImporter14AvailableTypesC1ERKS0_',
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

  class Import(CuteMixin, metaclass=MetaCute):
    """
    The cute side of Qt's QQmlJSImporter::Import: a plain Python object
    standing in front of one C++ QQmlJSImporter::Import.

    C++ hands a QQmlJSImporter::Import around as a copy, so every C++
    QQmlJSImporter::Import behind a cute one is Python's own: it is removed,
    by the ritual named in '__delete_ritual__', when the cute object goes.

    What exists
    -----------

    No function of Qt's QQmlJSImporter::Import yet. It can be made from
    Python, in 2 ways; see '__init__'. The data members of Qt's
    QQmlJSImporter::Import that Python can read are attributes, 7 in all:
    'name', 'isStaticModule', 'isSystemModule', 'type', 'imports',
    'dependencies', 'warnings'; see the section 'NAMESPACE'.

    What has a ritual and is left out, and why
    ------------------------------------------

    - Qt's 'QQmlJSImporter::Import::~Import()': the destructor: Python
      removes its C++ QQmlJSImporter::Import by it, and has no other use for
      it.

    What to expect
    --------------

    - The C++ QQmlJSImporter::Import is created at the first use, not by
      'QQmlJSImporter::Import(...)'.
    - A wrong argument is refused in Python, with 'DispatchException', and
      never reaches C++.
    - None is taken wherever Qt takes an object by its address, or text as C
      has it, and is passed on as nothing. Whether Qt can do with nothing
      there is as in C++.
    - A function giving a QQmlJSImporter::Import back gives a copy the ritual
      made for Python, in a new cute QQmlJSImporter::Import.
    """

    #  The enums Qt writes inside QQmlJSImporter::Import, each a class in
    #  here as in C++, and the names Qt has for the combinations of its flags
    #  enums.

    class Type(CuteNum):
      """
      The enum 'QQmlJSImporter::Import::Type' of Qt, with the 2 names Qt
      gives in it.
      """

      Directory = Kee[int](0)
      Qmldir = Kee[int](1)

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    #  Class Variables
    #  The class of Qt this class stands for.
    __qt_class__ = 'QQmlJSImporter::Import'

    #  Qt's '~QQmlJSImporter::Import()'. Naming it makes this a value class:
    #  Python owns every C++ QQmlJSImporter::Import behind a cute one, and
    #  removes it by this ritual.
    __delete_ritual__ = 'ritual_ZN14QQmlJSImporter6ImportD1Ev'

    #  Fallback Variables

    #  Private Variables

    #  Public Variables
    #  The data members of Qt's QQmlJSImporter::Import, each read and written
    #  by rituals of its own. A member that is a value of a class is read in
    #  place: what reading it gives stands for the member itself, so a change
    #  made through it changes this object, as in C++. One that cannot be
    #  changed has no function writing it, and writing it is refused.
    name = Field()
    isStaticModule = Field()
    isSystemModule = Field()
    type = Field()
    imports = Field()
    dependencies = Field()
    warnings = Field()

    #  Virtual Variables

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @name.GET
    def _getName(self) -> str:
      """
      Reads Qt's data member 'QString QQmlJSImporter::Import::name'.
      """
      #  reads the data member QString QQmlJSImporter::Import::name
      return self.uglySide.call('ritual_get_14QQmlJSImporter6Import4name')

    @isStaticModule.GET
    def _getIsStaticModule(self) -> bool:
      """
      Reads Qt's data member 'bool QQmlJSImporter::Import::isStaticModule'.
      """
      #  reads the data member bool QQmlJSImporter::Import::isStaticModule
      return self.uglySide.call(
          'ritual_get_14QQmlJSImporter6Import14isStaticModule',
      )

    @isSystemModule.GET
    def _getIsSystemModule(self) -> bool:
      """
      Reads Qt's data member 'bool QQmlJSImporter::Import::isSystemModule'.
      """
      #  reads the data member bool QQmlJSImporter::Import::isSystemModule
      return self.uglySide.call(
          'ritual_get_14QQmlJSImporter6Import14isSystemModule',
      )

    @type.GET
    def _getType(self) -> Type:
      """
      Reads Qt's data member 'QQmlJSImporter::Import::Type
      QQmlJSImporter::Import::type'.
      """
      #  reads the data member Type QQmlJSImporter::Import::type
      return QQmlJSImporter.Import.Type(self.uglySide.call(
          'ritual_get_14QQmlJSImporter6Import4type',
      ))

    @imports.GET
    def _getImports(self) -> QList[QQmlDirParser.Import]:
      """
      Reads Qt's data member 'QList<QQmlDirParser::Import>
      QQmlJSImporter::Import::imports' in place: what it gives stands for the
      member itself, and a change made through it changes this
      QQmlJSImporter::Import. It keeps this object alive while it is held.
      """
      #  reads the data member QList<QQmlDirParser::Import>
      #      QQmlJSImporter::Import::imports
      address = self.uglySide.call(
          'ritual_get_14QQmlJSImporter6Import7imports',
      )
      return QList[QQmlDirParser.Import]._cuteInside(address, self)

    @dependencies.GET
    def _getDependencies(self) -> QList[QQmlDirParser.Import]:
      """
      Reads Qt's data member 'QList<QQmlDirParser::Import>
      QQmlJSImporter::Import::dependencies' in place: what it gives stands
      for the member itself, and a change made through it changes this
      QQmlJSImporter::Import. It keeps this object alive while it is held.
      """
      #  reads the data member QList<QQmlDirParser::Import>
      #      QQmlJSImporter::Import::dependencies
      address = self.uglySide.call(
          'ritual_get_14QQmlJSImporter6Import12dependencies',
      )
      return QList[QQmlDirParser.Import]._cuteInside(address, self)

    @warnings.GET
    def _getWarnings(self) -> QList[QQmlJS.DiagnosticMessage]:
      """
      Reads Qt's data member 'QList<QQmlJS::DiagnosticMessage>
      QQmlJSImporter::Import::warnings' in place: what it gives stands for
      the member itself, and a change made through it changes this
      QQmlJSImporter::Import. It keeps this object alive while it is held.
      """
      #  reads the data member QList<QQmlJS::DiagnosticMessage>
      #      QQmlJSImporter::Import::warnings
      address = self.uglySide.call(
          'ritual_get_14QQmlJSImporter6Import8warnings',
      )
      return QList[QQmlJS.DiagnosticMessage]._cuteInside(address, self)

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @name.SET
    def _setName(self, value: str) -> None:
      """
      Writes Qt's data member 'QString QQmlJSImporter::Import::name'.
      Anything but what the member holds is refused with 'TypeException'.
      """
      if not isinstance(value, str):
        raise TypeException('name', value, str)
      #  writes the data member QString QQmlJSImporter::Import::name
      self.uglySide.call('ritual_set_14QQmlJSImporter6Import4name', value)

    @isStaticModule.SET
    def _setIsStaticModule(self, value: bool) -> None:
      """
      Writes Qt's data member 'bool QQmlJSImporter::Import::isStaticModule'.
      Anything but what the member holds is refused with 'TypeException'.
      """
      if not isinstance(value, bool):
        raise TypeException('isStaticModule', value, bool)
      #  writes the data member bool QQmlJSImporter::Import::isStaticModule
      self.uglySide.call(
          'ritual_set_14QQmlJSImporter6Import14isStaticModule', value,
      )

    @isSystemModule.SET
    def _setIsSystemModule(self, value: bool) -> None:
      """
      Writes Qt's data member 'bool QQmlJSImporter::Import::isSystemModule'.
      Anything but what the member holds is refused with 'TypeException'.
      """
      if not isinstance(value, bool):
        raise TypeException('isSystemModule', value, bool)
      #  writes the data member bool QQmlJSImporter::Import::isSystemModule
      self.uglySide.call(
          'ritual_set_14QQmlJSImporter6Import14isSystemModule', value,
      )

    @type.SET
    def _setType(self, value: Type) -> None:
      """
      Writes Qt's data member 'QQmlJSImporter::Import::Type
      QQmlJSImporter::Import::type'. Anything but what the member holds is
      refused with 'TypeException'.
      """
      if not isinstance(value, QQmlJSImporter.Import.Type):
        raise TypeException('type', value, QQmlJSImporter.Import.Type)
      #  writes the data member Type QQmlJSImporter::Import::type
      self.uglySide.call(
          'ritual_set_14QQmlJSImporter6Import4type', value.value,
      )

    @imports.SET
    def _setImports(self, value: QList[QQmlDirParser.Import]) -> None:
      """
      Writes Qt's data member 'QList<QQmlDirParser::Import>
      QQmlJSImporter::Import::imports'. Anything but what the member holds is
      refused with 'TypeException'.
      """
      if isinstance(value, (list, tuple)):
        value = QList[QQmlDirParser.Import](value)
      if not isinstance(value, QList[QQmlDirParser.Import]):
        raise TypeException('imports', value, QList[QQmlDirParser.Import])
      #  writes the data member QList<QQmlDirParser::Import>
      #      QQmlJSImporter::Import::imports
      self.uglySide.call(
          'ritual_set_14QQmlJSImporter6Import7imports', self._valueOf(value),
      )

    @dependencies.SET
    def _setDependencies(self, value: QList[QQmlDirParser.Import]) -> None:
      """
      Writes Qt's data member 'QList<QQmlDirParser::Import>
      QQmlJSImporter::Import::dependencies'. Anything but what the member
      holds is refused with 'TypeException'.
      """
      if isinstance(value, (list, tuple)):
        value = QList[QQmlDirParser.Import](value)
      if not isinstance(value, QList[QQmlDirParser.Import]):
        raise TypeException(
            'dependencies', value, QList[QQmlDirParser.Import])
      #  writes the data member QList<QQmlDirParser::Import>
      #      QQmlJSImporter::Import::dependencies
      self.uglySide.call(
          'ritual_set_14QQmlJSImporter6Import12dependencies',
          self._valueOf(value),
      )

    @warnings.SET
    def _setWarnings(self, value: QList[QQmlJS.DiagnosticMessage]) -> None:
      """
      Writes Qt's data member 'QList<QQmlJS::DiagnosticMessage>
      QQmlJSImporter::Import::warnings'. Anything but what the member holds
      is refused with 'TypeException'.
      """
      if isinstance(value, (list, tuple)):
        value = QList[QQmlJS.DiagnosticMessage](value)
      if not isinstance(value, QList[QQmlJS.DiagnosticMessage]):
        raise TypeException(
            'warnings', value, QList[QQmlJS.DiagnosticMessage])
      #  writes the data member QList<QQmlJS::DiagnosticMessage>
      #      QQmlJSImporter::Import::warnings
      self.uglySide.call(
          'ritual_set_14QQmlJSImporter6Import8warnings',
          self._valueOf(value),
      )

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    def __copy__(self) -> Import:
      """
      Gives a new QQmlJSImporter::Import made by Qt's copy constructor: a C++
      QQmlJSImporter::Import of its own, which Python owns, holding what this
      one holds.
      """
      return QQmlJSImporter.Import(self)

    def __deepcopy__(self, memo: dict) -> Import:
      """As '__copy__': C++ copies a QQmlJSImporter::Import whole."""
      return QQmlJSImporter.Import(self)

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @overload()
    def __init__(self) -> None:
      """
      Notes what was given, for Qt's 'QQmlJSImporter::Import::Import()',
      which is called at the first use.

      Qt's own words:
      https://doc.qt.io/qt-6/qqmljsimporter-import.html#Import
      """
      #  QQmlJSImporter::Import::Import()
      self._noteCreation(QQmlJSImporter.Import, lambda: Rituals.callFrom(
          'QtQmlCompiler', 'ritual_ZN14QQmlJSImporter6ImportC1Ev',
      ))

    @overload(THIS)
    def __init__(self, other: QQmlJSImporter.Import) -> None:
      """
      Notes what was given, for Qt's 'QQmlJSImporter::Import::Import(const
      QQmlJSImporter::Import &other)', which is called at the first use.

      Qt's own words:
      https://doc.qt.io/qt-6/qqmljsimporter-import.html#Import

      Parameters
      ----------

      other : QQmlJSImporter.Import
        Passed on as a value: Qt reads the C++ QQmlJSImporter::Import, which
        stays Python's own.
      """
      #  QQmlJSImporter::Import::Import(const QQmlJSImporter::Import &other)
      self._noteCreation(QQmlJSImporter.Import, lambda: Rituals.callFrom(
          'QtQmlCompiler', 'ritual_ZN14QQmlJSImporter6ImportC1ERKS0_',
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

  class ImportVisitorPrerequisites(CuteMixin, metaclass=MetaCute):
    """
    The cute side of Qt's QQmlJSImporter::ImportVisitorPrerequisites: a plain
    Python object standing in front of one C++
    QQmlJSImporter::ImportVisitorPrerequisites.

    C++ hands a QQmlJSImporter::ImportVisitorPrerequisites around as a copy,
    so every C++ QQmlJSImporter::ImportVisitorPrerequisites behind a cute one
    is Python's own: it is removed, by the ritual named in
    '__delete_ritual__', when the cute object goes.

    What exists
    -----------

    No function of Qt's QQmlJSImporter::ImportVisitorPrerequisites yet. It
    can be made from Python, in 1 way; see '__init__'. The data members of
    Qt's QQmlJSImporter::ImportVisitorPrerequisites that Python can read are
    attributes, 3 in all: 'm_logger', 'm_implicitImportDirectory',
    'm_qmldirFiles'; see the section 'NAMESPACE'.

    What has a ritual and is left out, and why
    ------------------------------------------

    - Qt's 'QQmlJSImporter::ImportVisitorPrerequisites::
      ImportVisitorPrerequisites(QQmlJSScope::Ptr target, QQmlJSLogger
      *logger, const QString &implicitImportDirectory, const QStringList
      &qmldirFiles)': takes a type Python has no way to hand over yet.
    - Qt's 'QQmlJSImporter::ImportVisitorPrerequisites::
      ~ImportVisitorPrerequisites()': the destructor: Python removes its C++
      QQmlJSImporter::ImportVisitorPrerequisites by it, and has no other use
      for it.

    What to expect
    --------------

    - The C++ QQmlJSImporter::ImportVisitorPrerequisites is created at the
      first use, not by 'QQmlJSImporter::ImportVisitorPrerequisites(...)'.
    - A wrong argument is refused in Python, with 'DispatchException', and
      never reaches C++.
    - None is taken wherever Qt takes an object by its address, or text as C
      has it, and is passed on as nothing. Whether Qt can do with nothing
      there is as in C++.
    - A function giving a QQmlJSImporter::ImportVisitorPrerequisites back
      gives a copy the ritual made for Python, in a new cute
      QQmlJSImporter::ImportVisitorPrerequisites.
    """

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    #  Class Variables
    #  The class of Qt this class stands for.
    __qt_class__ = 'QQmlJSImporter::ImportVisitorPrerequisites'

    #  Qt's '~QQmlJSImporter::ImportVisitorPrerequisites()'. Naming it makes
    #  this a value class: Python owns every C++
    #  QQmlJSImporter::ImportVisitorPrerequisites behind a cute one, and
    #  removes it by this ritual.
    __delete_ritual__ = (
        'ritual_ZN14QQmlJSImporter26ImportVisitorPrerequisitesD1Ev')

    #  Fallback Variables

    #  Private Variables

    #  Public Variables
    #  The data members of Qt's QQmlJSImporter::ImportVisitorPrerequisites,
    #  each read and written by rituals of its own. A member that is a value
    #  of a class is read in place: what reading it gives stands for the
    #  member itself, so a change made through it changes this object, as in
    #  C++. One that cannot be changed has no function writing it, and
    #  writing it is refused.
    m_logger = Field()
    m_implicitImportDirectory = Field()
    m_qmldirFiles = Field()

    #  Virtual Variables

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @m_logger.GET
    def _getM_logger(self) -> Optional[QQmlJSLogger]:
      """
      Reads Qt's data member 'QQmlJSLogger *
      QQmlJSImporter::ImportVisitorPrerequisites::m_logger'.
      """
      #  reads the data member QQmlJSLogger *
      #      QQmlJSImporter::ImportVisitorPrerequisites::m_logger
      address = self.uglySide.call(
          'ritual_get_14QQmlJSImporter26ImportVisitorPrerequisites8m_logger',
      )
      from . import QQmlJSLogger
      return QQmlJSLogger._cuteAt(address)

    @m_implicitImportDirectory.GET
    def _getM_implicitImportDirectory(self) -> str:
      """
      Reads Qt's data member 'QString
      QQmlJSImporter::ImportVisitorPrerequisites::m_implicitImportDirectory'.
      """
      #  reads the data member QString
      #      QQmlJSImporter::ImportVisitorPrerequisites::
      #      m_implicitImportDirectory
      return self.uglySide.call(
          'ritual_get_14QQmlJSImporter26ImportVisitorPrerequisites25m_impli'
          'citImportDirectory',
      )

    @m_qmldirFiles.GET
    def _getM_qmldirFiles(self) -> QStringList:
      """
      Reads Qt's data member 'QStringList
      QQmlJSImporter::ImportVisitorPrerequisites::m_qmldirFiles' in place:
      what it gives stands for the member itself, and a change made through
      it changes this QQmlJSImporter::ImportVisitorPrerequisites. It keeps
      this object alive while it is held.
      """
      #  reads the data member QStringList
      #      QQmlJSImporter::ImportVisitorPrerequisites::m_qmldirFiles
      address = self.uglySide.call(
          'ritual_get_14QQmlJSImporter26ImportVisitorPrerequisites13m_qmldi'
          'rFiles',
      )
      return QStringList._cuteInside(address, self)

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @m_logger.SET
    def _setM_logger(self, value: QQmlJSLogger) -> None:
      """
      Writes Qt's data member 'QQmlJSLogger *
      QQmlJSImporter::ImportVisitorPrerequisites::m_logger'. Anything but
      what the member holds is refused with 'TypeException'.
      """
      from . import QQmlJSLogger
      if not isinstance(value, (QQmlJSLogger, NoneType)):
        raise TypeException('m_logger', value, QQmlJSLogger, NoneType)
      #  writes the data member QQmlJSLogger *
      #      QQmlJSImporter::ImportVisitorPrerequisites::m_logger
      self.uglySide.call(
          'ritual_set_14QQmlJSImporter26ImportVisitorPrerequisites8m_logger',
          self._addressOf(value),
      )

    @m_implicitImportDirectory.SET
    def _setM_implicitImportDirectory(self, value: str) -> None:
      """
      Writes Qt's data member 'QString
      QQmlJSImporter::ImportVisitorPrerequisites::m_implicitImportDirectory'.
      Anything but what the member holds is refused with 'TypeException'.
      """
      if not isinstance(value, str):
        raise TypeException('m_implicitImportDirectory', value, str)
      #  writes the data member QString
      #      QQmlJSImporter::ImportVisitorPrerequisites::
      #      m_implicitImportDirectory
      self.uglySide.call(
          'ritual_set_14QQmlJSImporter26ImportVisitorPrerequisites25m_impli'
          'citImportDirectory',
          value,
      )

    @m_qmldirFiles.SET
    def _setM_qmldirFiles(self, value: QStringList) -> None:
      """
      Writes Qt's data member 'QStringList
      QQmlJSImporter::ImportVisitorPrerequisites::m_qmldirFiles'. Anything
      but what the member holds is refused with 'TypeException'.
      """
      if isinstance(value, (list, tuple)):
        value = QStringList(value)
      if not isinstance(value, QStringList):
        raise TypeException('m_qmldirFiles', value, QStringList)
      #  writes the data member QStringList
      #      QQmlJSImporter::ImportVisitorPrerequisites::m_qmldirFiles
      self.uglySide.call(
          'ritual_set_14QQmlJSImporter26ImportVisitorPrerequisites13m_qmldi'
          'rFiles',
          self._valueOf(value),
      )

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    def __copy__(self) -> ImportVisitorPrerequisites:
      """
      Gives a new QQmlJSImporter::ImportVisitorPrerequisites made by Qt's
      copy constructor: a C++ QQmlJSImporter::ImportVisitorPrerequisites of
      its own, which Python owns, holding what this one holds.
      """
      return QQmlJSImporter.ImportVisitorPrerequisites(self)

    def __deepcopy__(self, memo: dict) -> ImportVisitorPrerequisites:
      """As '__copy__': C++ copies a QQmlJSImporter::ImportVisitorPrerequisites whole."""
      return QQmlJSImporter.ImportVisitorPrerequisites(self)

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @overload(THIS)
    def __init__(
        self,
        other: QQmlJSImporter.ImportVisitorPrerequisites,
    ) -> None:
      """
      Notes what was given, for Qt's
      'QQmlJSImporter::ImportVisitorPrerequisites::
      ImportVisitorPrerequisites(const
      QQmlJSImporter::ImportVisitorPrerequisites &other)', which is called at
      the first use.

      Qt's own words:
      https://doc.qt.io/qt-6/qqmljsimporter-importvisitorprerequisites.html

      Parameters
      ----------

      other : QQmlJSImporter.ImportVisitorPrerequisites
        Passed on as a value: Qt reads the C++
        QQmlJSImporter::ImportVisitorPrerequisites, which stays Python's own.
      """
      #  QQmlJSImporter::ImportVisitorPrerequisites::
      #      ImportVisitorPrerequisites(const
      #      QQmlJSImporter::ImportVisitorPrerequisites &other)
      self._noteCreation(
          QQmlJSImporter.ImportVisitorPrerequisites,
          lambda: Rituals.callFrom(
              'QtQmlCompiler',
              'ritual_ZN14QQmlJSImporter26ImportVisitorPrerequisitesC1ERKS0'
              '_',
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

  class ImportedTypes(CuteMixin, metaclass=MetaCute):
    """
    The cute side of Qt's QQmlJSImporter::ImportedTypes: a plain Python
    object standing in front of one C++ QQmlJSImporter::ImportedTypes.

    C++ hands a QQmlJSImporter::ImportedTypes around as a copy, so every C++
    QQmlJSImporter::ImportedTypes behind a cute one is Python's own: it is
    removed, by the ritual named in '__delete_ritual__', when the cute object
    goes.

    What exists
    -----------

    Every function of Qt's QQmlJSImporter::ImportedTypes that has a ritual
    and that Python can call so far, 8 names in all: 'clear',
    'contextualTypes', 'warnings', 'setCurrentFileSelector', 'isEmpty',
    'hasType', 'setType', 'isNullType'. It can be made from Python, in 1 way;
    see '__init__'. The data members of Qt's QQmlJSImporter::ImportedTypes
    that Python can read are attributes, 2 in all: 'm_types', 'm_warnings';
    see the section 'NAMESPACE'.

    What has a ritual and is left out, and why
    ------------------------------------------

    - Qt's
      'QQmlJSImporter::ImportedTypes::ImportedTypes(QQmlJS::ContextualTypes
      &&types, QList<QQmlJS::DiagnosticMessage> &&warnings)': takes a type
      Python has no way to hand over yet.
    - Qt's 'QQmlJSImporter::ImportedTypes::ImportedTypes(ImportedTypes
      &&a0)': takes a type Python has no way to hand over yet.
    - Qt's 'ImportedTypes &QQmlJSImporter::ImportedTypes::operator=(const
      ImportedTypes &a0)': assignment: Python binds a name and has no
      operator for it.
    - Qt's 'ImportedTypes
      &QQmlJSImporter::ImportedTypes::operator=(ImportedTypes &&a0)':
      assignment: Python binds a name and has no operator for it.
    - Qt's 'QQmlJSImporter::ImportedTypes::~ImportedTypes()': the destructor:
      Python removes its C++ QQmlJSImporter::ImportedTypes by it, and has no
      other use for it.
    - Qt's 'QQmlJS::ImportedScope<QQmlJSScope::ConstPtr>
      QQmlJSImporter::ImportedTypes::type(const QString &name) const': gives
      a type Python has no way to take yet.
    - Qt's 'QString QQmlJSImporter::ImportedTypes::name(const
      QQmlJSScope::ConstPtr &type) const': names 'QQmlJSScope::ConstPtr',
      which has no cute class yet.
    - Qt's 'const QHash<QString, QQmlJS::ContextualType>
      &QQmlJSImporter::ImportedTypes::types() const': gives 'QHash<QString,
      QQmlJS::ContextualType>', which has no cute class yet.
    - Qt's 'const QMultiHash<QQmlJSScope::ConstPtr, QString>
      &QQmlJSImporter::ImportedTypes::names() const': gives
      'QMultiHash<QQmlJSScope::ConstPtr, QString>', which has no cute class
      yet.
    - Qt's 'void QQmlJSImporter::ImportedTypes::add(ImportedTypes &&other)':
      takes a type Python has no way to hand over yet.
    - Qt's 'void QQmlJSImporter::ImportedTypes::addWarnings(QList<QQmlJS::
      DiagnosticMessage> &&warnings)': takes a type Python has no way to hand
      over yet.

    What to expect
    --------------

    - The C++ QQmlJSImporter::ImportedTypes is created at the first use, not
      by 'QQmlJSImporter::ImportedTypes(...)'.
    - A wrong argument is refused in Python, with 'DispatchException', and
      never reaches C++.
    - None is taken wherever Qt takes an object by its address, or text as C
      has it, and is passed on as nothing. Whether Qt can do with nothing
      there is as in C++.
    - A function giving a QQmlJSImporter::ImportedTypes back gives a copy the
      ritual made for Python, in a new cute QQmlJSImporter::ImportedTypes.
    - Each name of Qt's QQmlJSImporter::ImportedTypes that has no cute
      function yet, 'add', 'addWarnings', 'name', 'names', 'type', 'types',
      holds a function that raises 'NotImplementedError', and its docstring
      says why.
    """

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    #  Class Variables
    #  The class of Qt this class stands for.
    __qt_class__ = 'QQmlJSImporter::ImportedTypes'

    #  Qt's '~QQmlJSImporter::ImportedTypes()'. Naming it makes this a value
    #  class: Python owns every C++ QQmlJSImporter::ImportedTypes behind a
    #  cute one, and removes it by this ritual.
    __delete_ritual__ = 'ritual_ZN14QQmlJSImporter13ImportedTypesD1Ev'

    #  Fallback Variables

    #  Private Variables

    #  Public Variables
    #  The data members of Qt's QQmlJSImporter::ImportedTypes, each read and
    #  written by rituals of its own. A member that is a value of a class is
    #  read in place: what reading it gives stands for the member itself, so
    #  a change made through it changes this object, as in C++. One that
    #  cannot be changed has no function writing it, and writing it is
    #  refused.
    m_types = Field()
    m_warnings = Field()

    #  Virtual Variables

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @m_types.GET
    def _getM_types(self) -> QQmlJS.ContextualTypes:
      """
      Reads Qt's data member 'QQmlJS::ContextualTypes
      QQmlJSImporter::ImportedTypes::m_types' in place: what it gives stands
      for the member itself, and a change made through it changes this
      QQmlJSImporter::ImportedTypes. It keeps this object alive while it is
      held.
      """
      #  reads the data member QQmlJS::ContextualTypes
      #      QQmlJSImporter::ImportedTypes::m_types
      address = self.uglySide.call(
          'ritual_get_14QQmlJSImporter13ImportedTypes7m_types',
      )
      return QQmlJS.ContextualTypes._cuteInside(address, self)

    @m_warnings.GET
    def _getM_warnings(self) -> QList[QQmlJS.DiagnosticMessage]:
      """
      Reads Qt's data member 'QList<QQmlJS::DiagnosticMessage>
      QQmlJSImporter::ImportedTypes::m_warnings' in place: what it gives
      stands for the member itself, and a change made through it changes this
      QQmlJSImporter::ImportedTypes. It keeps this object alive while it is
      held.
      """
      #  reads the data member QList<QQmlJS::DiagnosticMessage>
      #      QQmlJSImporter::ImportedTypes::m_warnings
      address = self.uglySide.call(
          'ritual_get_14QQmlJSImporter13ImportedTypes10m_warnings',
      )
      return QList[QQmlJS.DiagnosticMessage]._cuteInside(address, self)

    def contextualTypes(self) -> QQmlJS.ContextualTypes:
      """
      Calls Qt's 'const QQmlJS::ContextualTypes
      &QQmlJSImporter::ImportedTypes::contextualTypes() const'.

      Qt's own words:
      https://doc.qt.io/qt-6/qqmljsimporter-importedtypes.html

      Returns
      -------

      QQmlJS.ContextualTypes
        A new cute QQmlJS::ContextualTypes around the copy Qt gave back.
        Python owns it.
      """
      #  const QQmlJS::ContextualTypes
      #      &QQmlJSImporter::ImportedTypes::contextualTypes() const
      address = self.uglySide.call(
          'ritual_ZNK14QQmlJSImporter13ImportedTypes15contextualTypesEv',
      )
      return QQmlJS.ContextualTypes._cuteOwning(address)

    def warnings(self) -> QList[QQmlJS.DiagnosticMessage]:
      """
      Calls Qt's 'const QList<QQmlJS::DiagnosticMessage>
      &QQmlJSImporter::ImportedTypes::warnings() const'.

      Qt's own words:
      https://doc.qt.io/qt-6/qqmljsimporter-importedtypes.html#warnings

      Returns
      -------

      QList[QQmlJS.DiagnosticMessage]
        A new cute list around the copy Qt gave back. Python owns it.
      """
      #  const QList<QQmlJS::DiagnosticMessage>
      #      &QQmlJSImporter::ImportedTypes::warnings() const
      address = self.uglySide.call(
          'ritual_ZNK14QQmlJSImporter13ImportedTypes8warningsEv',
      )
      return QList[QQmlJS.DiagnosticMessage]._cuteOwning(address)

    def isEmpty(self) -> bool:
      """
      Calls Qt's 'bool QQmlJSImporter::ImportedTypes::isEmpty() const'.

      Qt's own words:
      https://doc.qt.io/qt-6/qqmljsimporter-importedtypes.html#isEmpty
      """
      #  bool QQmlJSImporter::ImportedTypes::isEmpty() const
      return self.uglySide.call(
          'ritual_ZNK14QQmlJSImporter13ImportedTypes7isEmptyEv',
      )

    @overload(str)
    def hasType(self, name: str) -> bool:
      """
      Calls Qt's 'bool QQmlJSImporter::ImportedTypes::hasType(const QString
      &name) const'.

      Qt's own words:
      https://doc.qt.io/qt-6/qqmljsimporter-importedtypes.html#hasType

      Parameters
      ----------

      name : str
        Passed on as it is: a QString is made of it for the call.
      """
      #  bool QQmlJSImporter::ImportedTypes::hasType(const QString &name)
      #      const
      return self.uglySide.call(
          'ritual_ZNK14QQmlJSImporter13ImportedTypes7hasTypeERK7QString',
          name,
      )

    @overload(str)
    def isNullType(self, name: str) -> bool:
      """
      Calls Qt's 'bool QQmlJSImporter::ImportedTypes::isNullType(const
      QString &name) const'.

      Qt's own words:
      https://doc.qt.io/qt-6/qqmljsimporter-importedtypes.html#isNullType

      Parameters
      ----------

      name : str
        Passed on as it is: a QString is made of it for the call.
      """
      #  bool QQmlJSImporter::ImportedTypes::isNullType(const QString &name)
      #      const
      return self.uglySide.call(
          'ritual_ZNK14QQmlJSImporter13ImportedTypes10isNullTypeERK7QString',
          name,
      )

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @m_types.SET
    def _setM_types(self, value: QQmlJS.ContextualTypes) -> None:
      """
      Writes Qt's data member 'QQmlJS::ContextualTypes
      QQmlJSImporter::ImportedTypes::m_types'. Anything but what the member
      holds is refused with 'TypeException'.
      """
      if not isinstance(value, QQmlJS.ContextualTypes):
        raise TypeException('m_types', value, QQmlJS.ContextualTypes)
      #  writes the data member QQmlJS::ContextualTypes
      #      QQmlJSImporter::ImportedTypes::m_types
      self.uglySide.call(
          'ritual_set_14QQmlJSImporter13ImportedTypes7m_types',
          self._valueOf(value),
      )

    @m_warnings.SET
    def _setM_warnings(self, value: QList[QQmlJS.DiagnosticMessage]) -> None:
      """
      Writes Qt's data member 'QList<QQmlJS::DiagnosticMessage>
      QQmlJSImporter::ImportedTypes::m_warnings'. Anything but what the
      member holds is refused with 'TypeException'.
      """
      if isinstance(value, (list, tuple)):
        value = QList[QQmlJS.DiagnosticMessage](value)
      if not isinstance(value, QList[QQmlJS.DiagnosticMessage]):
        raise TypeException(
            'm_warnings', value, QList[QQmlJS.DiagnosticMessage])
      #  writes the data member QList<QQmlJS::DiagnosticMessage>
      #      QQmlJSImporter::ImportedTypes::m_warnings
      self.uglySide.call(
          'ritual_set_14QQmlJSImporter13ImportedTypes10m_warnings',
          self._valueOf(value),
      )

    @overload(str)
    def setCurrentFileSelector(self, selector: str) -> None:
      """
      Calls Qt's 'void
      QQmlJSImporter::ImportedTypes::setCurrentFileSelector(const QString
      &selector)'.

      Qt's own words:
      https://doc.qt.io/qt-6/qqmljsimporter-importedtypes.html

      Parameters
      ----------

      selector : str
        Passed on as it is: a QString is made of it for the call.
      """
      #  void QQmlJSImporter::ImportedTypes::setCurrentFileSelector(const
      #      QString &selector)
      self.uglySide.call(
          'ritual_ZN14QQmlJSImporter13ImportedTypes22setCurrentFileSelector'
          'ERK7QString',
          selector,
      )

    @overload(str, WAIT['QQmlJS.ContextualType'])
    def setType(self, name: str, type: QQmlJS.ContextualType) -> None:
      """
      Calls Qt's 'void QQmlJSImporter::ImportedTypes::setType(const QString
      &name, const QQmlJS::ContextualType &type)'.

      Qt's own words:
      https://doc.qt.io/qt-6/qqmljsimporter-importedtypes.html#setType

      Parameters
      ----------

      name : str
        Passed on as it is: a QString is made of it for the call.

      type : QQmlJS.ContextualType
        Passed on as a value: Qt reads the C++ QQmlJS::ContextualType, which
        stays Python's own.
      """
      #  void QQmlJSImporter::ImportedTypes::setType(const QString &name,
      #      const QQmlJS::ContextualType &type)
      self.uglySide.call(
          'ritual_ZN14QQmlJSImporter13ImportedTypes7setTypeERK7QStringRKN6Q'
          'QmlJS14ContextualTypeE',
          name, self._valueOf(type),
      )

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    def __copy__(self) -> ImportedTypes:
      """
      Gives a new QQmlJSImporter::ImportedTypes made by Qt's copy
      constructor: a C++ QQmlJSImporter::ImportedTypes of its own, which
      Python owns, holding what this one holds.
      """
      return QQmlJSImporter.ImportedTypes(self)

    def __deepcopy__(self, memo: dict) -> ImportedTypes:
      """As '__copy__': C++ copies a QQmlJSImporter::ImportedTypes whole."""
      return QQmlJSImporter.ImportedTypes(self)

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @overload(THIS)
    def __init__(self, a0: QQmlJSImporter.ImportedTypes) -> None:
      """
      Notes what was given, for Qt's
      'QQmlJSImporter::ImportedTypes::ImportedTypes(const ImportedTypes
      &a0)', which is called at the first use.

      Qt's own words:
      https://doc.qt.io/qt-6/qqmljsimporter-importedtypes.html#ImportedTypes

      Parameters
      ----------

      a0 : QQmlJSImporter.ImportedTypes
        Passed on as a value: Qt reads the C++ QQmlJSImporter::ImportedTypes,
        which stays Python's own.
      """
      #  QQmlJSImporter::ImportedTypes::ImportedTypes(const ImportedTypes
      #      &a0)
      self._noteCreation(
          QQmlJSImporter.ImportedTypes, lambda: Rituals.callFrom(
              'QtQmlCompiler',
              'ritual_ZN14QQmlJSImporter13ImportedTypesC1ERKS0_',
              self._valueOf(a0),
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

    def clear(self) -> None:
      """
      Calls Qt's 'void QQmlJSImporter::ImportedTypes::clear()'.

      Qt's own words:
      https://doc.qt.io/qt-6/qqmljsimporter-importedtypes.html#clear
      """
      #  void QQmlJSImporter::ImportedTypes::clear()
      self.uglySide.call('ritual_ZN14QQmlJSImporter13ImportedTypes5clearEv')

    @staticmethod
    def add(*__, **_) -> Never:
      """
      Qt's 'void QQmlJSImporter::ImportedTypes::add(ImportedTypes &&other)':
      takes a type Python has no way to hand over yet.
      """
      raise NotImplementedError(
          "'QQmlJSImporter.ImportedTypes.add' has no cute function yet. "
          "Qt's 'void QQmlJSImporter::ImportedTypes::add(ImportedTypes "
          "&&other)': takes a type Python has no way to hand over yet.")

    @staticmethod
    def addWarnings(*__, **_) -> Never:
      """
      Qt's 'void QQmlJSImporter::ImportedTypes::addWarnings(QList<QQmlJS::
      DiagnosticMessage> &&warnings)': takes a type Python has no way to hand
      over yet.
      """
      raise NotImplementedError(
          "'QQmlJSImporter.ImportedTypes.addWarnings' has no cute function "
          "yet. Qt's 'void "
          "QQmlJSImporter::ImportedTypes::addWarnings(QList<QQmlJS::Diagnost"
          "icMessage> &&warnings)': takes a type Python has no way to hand "
          "over yet.")

    @staticmethod
    def name(*__, **_) -> Never:
      """
      Qt's 'QString QQmlJSImporter::ImportedTypes::name(const
      QQmlJSScope::ConstPtr &type) const': names 'QQmlJSScope::ConstPtr',
      which has no cute class yet.
      """
      raise NotImplementedError(
          "'QQmlJSImporter.ImportedTypes.name' has no cute function yet. "
          "Qt's 'QString QQmlJSImporter::ImportedTypes::name(const "
          "QQmlJSScope::ConstPtr &type) const': names "
          "'QQmlJSScope::ConstPtr', which has no cute class yet.")

    @staticmethod
    def names(*__, **_) -> Never:
      """
      Qt's 'const QMultiHash<QQmlJSScope::ConstPtr, QString>
      &QQmlJSImporter::ImportedTypes::names() const': gives
      'QMultiHash<QQmlJSScope::ConstPtr, QString>', which has no cute class
      yet.
      """
      raise NotImplementedError(
          "'QQmlJSImporter.ImportedTypes.names' has no cute function yet. "
          "Qt's 'const QMultiHash<QQmlJSScope::ConstPtr, QString> "
          "&QQmlJSImporter::ImportedTypes::names() const': gives "
          "'QMultiHash<QQmlJSScope::ConstPtr, QString>', which has no cute "
          "class yet.")

    @staticmethod
    def type(*__, **_) -> Never:
      """
      Qt's 'QQmlJS::ImportedScope<QQmlJSScope::ConstPtr>
      QQmlJSImporter::ImportedTypes::type(const QString &name) const': gives
      a type Python has no way to take yet.
      """
      raise NotImplementedError(
          "'QQmlJSImporter.ImportedTypes.type' has no cute function yet. "
          "Qt's 'QQmlJS::ImportedScope<QQmlJSScope::ConstPtr> "
          "QQmlJSImporter::ImportedTypes::type(const QString &name) const': "
          "gives a type Python has no way to take yet.")

    @staticmethod
    def types(*__, **_) -> Never:
      """
      Qt's 'const QHash<QString, QQmlJS::ContextualType>
      &QQmlJSImporter::ImportedTypes::types() const': gives 'QHash<QString,
      QQmlJS::ContextualType>', which has no cute class yet.
      """
      raise NotImplementedError(
          "'QQmlJSImporter.ImportedTypes.types' has no cute function yet. "
          "Qt's 'const QHash<QString, QQmlJS::ContextualType> "
          "&QQmlJSImporter::ImportedTypes::types() const': gives "
          "'QHash<QString, QQmlJS::ContextualType>', which has no cute "
          "class yet.")

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @staticmethod
  @overload(WAIT['QQmlJS.ContextualType'], AvailableTypes)
  @overload(WAIT['QQmlJS.ContextualType'], NoneType)
  def insertAliases(
      type: QQmlJS.ContextualType,
      types: Optional[AvailableTypes],
  ) -> None:
    """
    Calls Qt's 'void QQmlJSImporter::insertAliases(const
    QQmlJS::ContextualType &type, QQmlJSImporter::AvailableTypes *types)'.

    Qt's own words: https://doc.qt.io/qt-6/qqmljsimporter.html#insertAliases

    Parameters
    ----------

    type : QQmlJS.ContextualType
      Passed on as a value: Qt reads the C++ QQmlJS::ContextualType, which
      stays Python's own.

    types : Optional[AvailableTypes]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QQmlJSImporter::insertAliases(const QQmlJS::ContextualType &type,
    #      QQmlJSImporter::AvailableTypes *types)
    Rituals.callFrom(
        'QtQmlCompiler',
        'ritual_ZN14QQmlJSImporter13insertAliasesERKN6QQmlJS14ContextualTyp'
        'eEPNS_14AvailableTypesE',
        CuteMixin._valueOf(type), CuteMixin._addressOf(types),
    )

  @staticmethod
  @overload(Import)
  def setQualifiedNamesOn(import_: Import) -> None:
    """
    Calls Qt's 'void QQmlJSImporter::setQualifiedNamesOn(const Import
    &import)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmljsimporter.html#setQualifiedNamesOn

    Parameters
    ----------

    import_ : Import
      Passed on as a value: Qt reads the C++ QQmlJSImporter::Import, which
      stays Python's own.
    """
    #  void QQmlJSImporter::setQualifiedNamesOn(const Import &import)
    Rituals.callFrom(
        'QtQmlCompiler',
        'ritual_ZN14QQmlJSImporter19setQualifiedNamesOnERKNS_6ImportE',
        CuteMixin._valueOf(import_),
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QQmlJSImporter'

  #  Qt's '~QQmlJSImporter()'. Naming it makes this a value class: Python
  #  owns every C++ QQmlJSImporter behind a cute one, and removes it by this
  #  ritual.
  __delete_ritual__ = 'ritual_ZN14QQmlJSImporterD1Ev'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QQmlJSImporter, each read and written by
  #  rituals of its own. A member that is a value of a class is read in
  #  place: what reading it gives stands for the member itself, so a change
  #  made through it changes this object, as in C++. One that cannot be
  #  changed has no function writing it, and writing it is refused.
  m_importPaths = Field()
  m_globalWarnings = Field()
  m_builtins = Field()
  m_mapper = Field()
  m_metaDataMapper = Field()
  m_flags = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_importPaths.GET
  def _getM_importPaths(self) -> QStringList:
    """
    Reads Qt's data member 'QStringList QQmlJSImporter::m_importPaths' in
    place: what it gives stands for the member itself, and a change made
    through it changes this QQmlJSImporter. It keeps this object alive while
    it is held.
    """
    #  reads the data member QStringList QQmlJSImporter::m_importPaths
    address = self.uglySide.call(
        'ritual_get_14QQmlJSImporter13m_importPaths',
    )
    return QStringList._cuteInside(address, self)

  @m_globalWarnings.GET
  def _getM_globalWarnings(self) -> QList[QQmlJS.DiagnosticMessage]:
    """
    Reads Qt's data member 'QList<QQmlJS::DiagnosticMessage>
    QQmlJSImporter::m_globalWarnings' in place: what it gives stands for the
    member itself, and a change made through it changes this QQmlJSImporter.
    It keeps this object alive while it is held.
    """
    #  reads the data member QList<QQmlJS::DiagnosticMessage>
    #      QQmlJSImporter::m_globalWarnings
    address = self.uglySide.call(
        'ritual_get_14QQmlJSImporter16m_globalWarnings',
    )
    return QList[QQmlJS.DiagnosticMessage]._cuteInside(address, self)

  @m_builtins.GET
  def _getM_builtins(self) -> Optional[AvailableTypes]:
    """
    Reads Qt's data member 'std::optional<QQmlJSImporter::AvailableTypes>
    QQmlJSImporter::m_builtins'.
    """
    #  reads the data member std::optional<AvailableTypes>
    #      QQmlJSImporter::m_builtins
    address = self.uglySide.call('ritual_get_14QQmlJSImporter10m_builtins')
    if address is None:
      return None
    return QQmlJSImporter.AvailableTypes._cuteOwning(address)

  @m_mapper.GET
  def _getM_mapper(self) -> Optional[QQmlJSResourceFileMapper]:
    """
    Reads Qt's data member 'const QQmlJSResourceFileMapper *
    QQmlJSImporter::m_mapper'.
    """
    #  reads the data member const QQmlJSResourceFileMapper *
    #      QQmlJSImporter::m_mapper
    address = self.uglySide.call('ritual_get_14QQmlJSImporter8m_mapper')
    from . import QQmlJSResourceFileMapper
    return QQmlJSResourceFileMapper._cuteAt(address)

  @m_metaDataMapper.GET
  def _getM_metaDataMapper(self) -> Optional[QQmlJSResourceFileMapper]:
    """
    Reads Qt's data member 'QQmlJSResourceFileMapper *
    QQmlJSImporter::m_metaDataMapper'.
    """
    #  reads the data member QQmlJSResourceFileMapper *
    #      QQmlJSImporter::m_metaDataMapper
    address = self.uglySide.call(
        'ritual_get_14QQmlJSImporter16m_metaDataMapper',
    )
    from . import QQmlJSResourceFileMapper
    return QQmlJSResourceFileMapper._cuteAt(address)

  @m_flags.GET
  def _getM_flags(self) -> QQmlJSImporterFlags:
    """
    Reads Qt's data member 'QQmlJSImporterFlags QQmlJSImporter::m_flags'.
    """
    #  reads the data member QQmlJSImporterFlags QQmlJSImporter::m_flags
    return QQmlJSImporterFlags(self.uglySide.call(
        'ritual_get_14QQmlJSImporter7m_flags',
    ))

  def resourceFileMapper(self) -> Optional[QQmlJSResourceFileMapper]:
    """
    Calls Qt's 'const QQmlJSResourceFileMapper
    *QQmlJSImporter::resourceFileMapper() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmljsimporter.html#resourceFileMapper

    Returns
    -------

    Optional[QQmlJSResourceFileMapper]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  const QQmlJSResourceFileMapper *QQmlJSImporter::resourceFileMapper()
    #      const
    address = self.uglySide.call(
        'ritual_ZNK14QQmlJSImporter18resourceFileMapperEv',
    )
    from . import QQmlJSResourceFileMapper
    return QQmlJSResourceFileMapper._cuteAt(address)

  def metaDataMapper(self) -> Optional[QQmlJSResourceFileMapper]:
    """
    Calls Qt's 'QQmlJSResourceFileMapper *QQmlJSImporter::metaDataMapper()
    const'.

    Qt's own words: https://doc.qt.io/qt-6/qqmljsimporter.html#metaDataMapper

    Returns
    -------

    Optional[QQmlJSResourceFileMapper]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QQmlJSResourceFileMapper *QQmlJSImporter::metaDataMapper() const
    address = self.uglySide.call(
        'ritual_ZNK14QQmlJSImporter14metaDataMapperEv',
    )
    from . import QQmlJSResourceFileMapper
    return QQmlJSResourceFileMapper._cuteAt(address)

  def importPaths(self) -> QStringList:
    """
    Calls Qt's 'QStringList QQmlJSImporter::importPaths() const'.

    Qt's own words: https://doc.qt.io/qt-6/qqmljsimporter.html#importPaths

    Returns
    -------

    QStringList
      A new cute list around the copy Qt gave back. Python owns it.
    """
    #  QStringList QQmlJSImporter::importPaths() const
    address = self.uglySide.call('ritual_ZNK14QQmlJSImporter11importPathsEv')
    return QStringList._cuteOwning(address)

  @overload(str, QTypeRevision)
  def pathOfModule(self, moduleName: str, revision: QTypeRevision) -> str:
    """
    Calls Qt's 'QString QQmlJSImporter::pathOfModule(const QString
    &moduleName, QTypeRevision revision) const'.

    Qt's own words: https://doc.qt.io/qt-6/qqmljsimporter.html#pathOfModule

    Parameters
    ----------

    moduleName : str
      Passed on as it is: a QString is made of it for the call.

    revision : QTypeRevision
      Passed on as a value: Qt reads the C++ QTypeRevision, which stays
      Python's own.

    Returns
    -------

    str
      The text Qt gave back.
    """
    #  QString QQmlJSImporter::pathOfModule(const QString &moduleName,
    #      QTypeRevision revision) const
    return self.uglySide.call(
        'ritual_ZNK14QQmlJSImporter12pathOfModuleERK7QString13QTypeRevision',
        moduleName, self._valueOf(revision),
    )

  def flags(self) -> QQmlJSImporterFlags:
    """
    Calls Qt's 'QQmlJSImporterFlags QQmlJSImporter::flags() const'.

    Qt's own words: https://doc.qt.io/qt-6/qqmljsimporter.html#flags

    Returns
    -------

    QQmlJSImporterFlags
      The value standing for the combination Qt gave back.
    """
    #  QQmlJSImporterFlags QQmlJSImporter::flags() const
    return QQmlJSImporterFlags(self.uglySide.call(
        'ritual_ZNK14QQmlJSImporter5flagsEv',
    ))

  @overload(
      WAIT['QQmlJS.Import'], QList[WAIT['QQmlJS.Export']], QTypeRevision,
  )
  def computeSeenVersion(
      self,
      importDescription: QQmlJS.Import,
      existingExports: QList[QQmlJS.Export],
      valExportVersion: QTypeRevision,
  ) -> SeenVersion:
    """
    Calls Qt's 'SeenVersion QQmlJSImporter::computeSeenVersion(const
    QQmlJS::Import &importDescription, const QList<QQmlJS::Export>
    &existingExports, QTypeRevision valExportVersion) const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmljsimporter.html#computeSeenVersion

    Parameters
    ----------

    importDescription : QQmlJS.Import
      Passed on as a value: Qt reads the C++ QQmlJS::Import, which stays
      Python's own.

    existingExports : QList[QQmlJS.Export]
      Passed on as a list of Qt: Qt reads the C++ list, which stays Python's
      own. A list or tuple of Python is made into one first, and refused when
      an element does not fit.

    valExportVersion : QTypeRevision
      Passed on as a value: Qt reads the C++ QTypeRevision, which stays
      Python's own.

    Returns
    -------

    SeenVersion
      The member standing for the number Qt gave back. For a number Qt gives
      no name it is the member without a name that 'SeenVersion(number)'
      gives.
    """
    #  SeenVersion QQmlJSImporter::computeSeenVersion(const QQmlJS::Import
    #      &importDescription, const QList<QQmlJS::Export> &existingExports,
    #      QTypeRevision valExportVersion) const
    return QQmlJSImporter.SeenVersion(self.uglySide.call(
        'ritual_ZNK14QQmlJSImporter18computeSeenVersionERKN6QQmlJS6ImportER'
        'K5QListINS0_6ExportEE13QTypeRevision',
        self._valueOf(importDescription), self._valueOf(existingExports),
        self._valueOf(valExportVersion),
    ))

  def useOptionalImports(self) -> bool:
    """
    Calls Qt's 'bool QQmlJSImporter::useOptionalImports() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmljsimporter.html#useOptionalImports
    """
    #  bool QQmlJSImporter::useOptionalImports() const
    return self.uglySide.call(
        'ritual_ZNK14QQmlJSImporter18useOptionalImportsEv',
    )

  def preferQmlFilesFromSourceFolder(self) -> bool:
    """
    Calls Qt's 'bool QQmlJSImporter::preferQmlFilesFromSourceFolder() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmljsimporter.html#preferQmlFilesFromSourceFolder
    """
    #  bool QQmlJSImporter::preferQmlFilesFromSourceFolder() const
    return self.uglySide.call(
        'ritual_ZNK14QQmlJSImporter30preferQmlFilesFromSourceFolderEv',
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_importPaths.SET
  def _setM_importPaths(self, value: QStringList) -> None:
    """
    Writes Qt's data member 'QStringList QQmlJSImporter::m_importPaths'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if isinstance(value, (list, tuple)):
      value = QStringList(value)
    if not isinstance(value, QStringList):
      raise TypeException('m_importPaths', value, QStringList)
    #  writes the data member QStringList QQmlJSImporter::m_importPaths
    self.uglySide.call(
        'ritual_set_14QQmlJSImporter13m_importPaths', self._valueOf(value),
    )

  @m_globalWarnings.SET
  def _setM_globalWarnings(
      self,
      value: QList[QQmlJS.DiagnosticMessage],
  ) -> None:
    """
    Writes Qt's data member 'QList<QQmlJS::DiagnosticMessage>
    QQmlJSImporter::m_globalWarnings'. Anything but what the member holds is
    refused with 'TypeException'.
    """
    if isinstance(value, (list, tuple)):
      value = QList[QQmlJS.DiagnosticMessage](value)
    if not isinstance(value, QList[QQmlJS.DiagnosticMessage]):
      raise TypeException(
          'm_globalWarnings', value, QList[QQmlJS.DiagnosticMessage])
    #  writes the data member QList<QQmlJS::DiagnosticMessage>
    #      QQmlJSImporter::m_globalWarnings
    self.uglySide.call(
        'ritual_set_14QQmlJSImporter16m_globalWarnings',
        self._valueOf(value),
    )

  @m_mapper.SET
  def _setM_mapper(self, value: QQmlJSResourceFileMapper) -> None:
    """
    Writes Qt's data member 'const QQmlJSResourceFileMapper *
    QQmlJSImporter::m_mapper'. Anything but what the member holds is refused
    with 'TypeException'.
    """
    from . import QQmlJSResourceFileMapper
    if not isinstance(value, (QQmlJSResourceFileMapper, NoneType)):
      raise TypeException(
          'm_mapper', value, QQmlJSResourceFileMapper, NoneType)
    #  writes the data member const QQmlJSResourceFileMapper *
    #      QQmlJSImporter::m_mapper
    self.uglySide.call(
        'ritual_set_14QQmlJSImporter8m_mapper', self._addressOf(value),
    )

  @m_metaDataMapper.SET
  def _setM_metaDataMapper(self, value: QQmlJSResourceFileMapper) -> None:
    """
    Writes Qt's data member 'QQmlJSResourceFileMapper *
    QQmlJSImporter::m_metaDataMapper'. Anything but what the member holds is
    refused with 'TypeException'.
    """
    from . import QQmlJSResourceFileMapper
    if not isinstance(value, (QQmlJSResourceFileMapper, NoneType)):
      raise TypeException(
          'm_metaDataMapper', value, QQmlJSResourceFileMapper, NoneType)
    #  writes the data member QQmlJSResourceFileMapper *
    #      QQmlJSImporter::m_metaDataMapper
    self.uglySide.call(
        'ritual_set_14QQmlJSImporter16m_metaDataMapper',
        self._addressOf(value),
    )

  @m_flags.SET
  def _setM_flags(self, value: QQmlJSImporterFlags) -> None:
    """
    Writes Qt's data member 'QQmlJSImporterFlags QQmlJSImporter::m_flags'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, QQmlJSImporterFlags):
      raise TypeException('m_flags', value, QQmlJSImporterFlags)
    #  writes the data member QQmlJSImporterFlags QQmlJSImporter::m_flags
    self.uglySide.call('ritual_set_14QQmlJSImporter7m_flags', value.value)

  @overload(QQmlJSResourceFileMapper)
  @overload(NoneType)
  def setResourceFileMapper(
      self,
      mapper: Optional[QQmlJSResourceFileMapper],
  ) -> None:
    """
    Calls Qt's 'void QQmlJSImporter::setResourceFileMapper(const
    QQmlJSResourceFileMapper *mapper)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmljsimporter.html#setResourceFileMapper

    Parameters
    ----------

    mapper : Optional[QQmlJSResourceFileMapper]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QQmlJSImporter::setResourceFileMapper(const
    #      QQmlJSResourceFileMapper *mapper)
    self.uglySide.call(
        'ritual_ZN14QQmlJSImporter21setResourceFileMapperEPK24QQmlJSResourc'
        'eFileMapper',
        self._addressOf(mapper),
    )

  @overload(QQmlJSResourceFileMapper)
  @overload(NoneType)
  def setMetaDataMapper(
      self,
      mapper: Optional[QQmlJSResourceFileMapper],
  ) -> None:
    """
    Calls Qt's 'void
    QQmlJSImporter::setMetaDataMapper(QQmlJSResourceFileMapper *mapper)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmljsimporter.html#setMetaDataMapper

    Parameters
    ----------

    mapper : Optional[QQmlJSResourceFileMapper]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QQmlJSImporter::setMetaDataMapper(QQmlJSResourceFileMapper
    #      *mapper)
    self.uglySide.call(
        'ritual_ZN14QQmlJSImporter17setMetaDataMapperEP24QQmlJSResourceFile'
        'Mapper',
        self._addressOf(mapper),
    )

  @overload(QStringList)
  def setImportPaths(self, importPaths: QStringList) -> None:
    """
    Calls Qt's 'void QQmlJSImporter::setImportPaths(const QStringList
    &importPaths)'.

    Qt's own words: https://doc.qt.io/qt-6/qqmljsimporter.html#setImportPaths

    Parameters
    ----------

    importPaths : QStringList
      Passed on as a list of Qt: Qt reads the C++ list, which stays Python's
      own. A list or tuple of Python is made into one first, and refused when
      an element does not fit.
    """
    #  void QQmlJSImporter::setImportPaths(const QStringList &importPaths)
    self.uglySide.call(
        'ritual_ZN14QQmlJSImporter14setImportPathsERK5QListI7QStringE',
        self._valueOf(importPaths),
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __copy__(self) -> QQmlJSImporter:
    """
    Gives a new QQmlJSImporter made by Qt's copy constructor: a C++
    QQmlJSImporter of its own, which Python owns, holding what this one
    holds.
    """
    return QQmlJSImporter(self)

  def __deepcopy__(self, memo: dict) -> QQmlJSImporter:
    """As '__copy__': C++ copies a QQmlJSImporter whole."""
    return QQmlJSImporter(self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload(QStringList, QQmlJSResourceFileMapper)
  @overload(QStringList, NoneType)
  @overload(QStringList, QQmlJSResourceFileMapper, QQmlJSImporterFlags)
  @overload(QStringList, NoneType, QQmlJSImporterFlags)
  def __init__(
      self,
      importPaths: QStringList,
      mapper: Optional[QQmlJSResourceFileMapper],
      flags: QQmlJSImporterFlags = QQmlJSImporterFlags(),
  ) -> None:
    """
    Notes what was given, for Qt's 'QQmlJSImporter::QQmlJSImporter(const
    QStringList &importPaths, QQmlJSResourceFileMapper *mapper,
    QQmlJSImporterFlags flags)', which is called at the first use.

    Qt's own words: https://doc.qt.io/qt-6/qqmljsimporter.html#QQmlJSImporter

    Parameters
    ----------

    importPaths : QStringList
      Passed on as a list of Qt: Qt reads the C++ list, which stays Python's
      own. A list or tuple of Python is made into one first, and refused when
      an element does not fit.

    mapper : Optional[QQmlJSResourceFileMapper]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    flags : QQmlJSImporterFlags
      Passed on as its number. May be left out, as in Qt: it is then
      QQmlJSImporterFlags().
    """
    #  QQmlJSImporter::QQmlJSImporter(const QStringList &importPaths,
    #      QQmlJSResourceFileMapper *mapper, QQmlJSImporterFlags flags)
    self._noteCreation(QQmlJSImporter, lambda: Rituals.callFrom(
        'QtQmlCompiler',
        'ritual_ZN14QQmlJSImporterC1ERK5QListI7QStringEP24QQmlJSResourceFil'
        'eMapper6QFlagsI18QQmlJSImporterFlagE',
        self._valueOf(importPaths), self._addressOf(mapper), flags.value,
    ))

  @overload(THIS)
  def __init__(self, other: QQmlJSImporter) -> None:
    """
    Notes what was given, for Qt's 'QQmlJSImporter::QQmlJSImporter(const
    QQmlJSImporter &other)', which is called at the first use.

    Qt's own words: https://doc.qt.io/qt-6/qqmljsimporter.html#QQmlJSImporter

    Parameters
    ----------

    other : QQmlJSImporter
      Passed on as a value: Qt reads the C++ QQmlJSImporter, which stays
      Python's own.
    """
    #  QQmlJSImporter::QQmlJSImporter(const QQmlJSImporter &other)
    self._noteCreation(QQmlJSImporter, lambda: Rituals.callFrom(
        'QtQmlCompiler', 'ritual_ZN14QQmlJSImporterC1ERKS_',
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

  def importHardCodedBuiltins(self) -> ImportedTypes:
    """
    Calls Qt's 'ImportedTypes QQmlJSImporter::importHardCodedBuiltins()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmljsimporter.html#importHardCodedBuiltins

    Returns
    -------

    ImportedTypes
      A new cute QQmlJSImporter::ImportedTypes around the copy Qt gave back.
      Python owns it.
    """
    #  ImportedTypes QQmlJSImporter::importHardCodedBuiltins()
    address = self.uglySide.call(
        'ritual_ZN14QQmlJSImporter23importHardCodedBuiltinsEv',
    )
    return QQmlJSImporter.ImportedTypes._cuteOwning(address)

  @overload(QStringList)
  def importQmldirs(
      self,
      qmltypesFiles: QStringList,
  ) -> QList[QQmlJS.DiagnosticMessage]:
    """
    Calls Qt's 'QList<QQmlJS::DiagnosticMessage>
    QQmlJSImporter::importQmldirs(const QStringList &qmltypesFiles)'.

    Qt's own words: https://doc.qt.io/qt-6/qqmljsimporter.html#importQmldirs

    Parameters
    ----------

    qmltypesFiles : QStringList
      Passed on as a list of Qt: Qt reads the C++ list, which stays Python's
      own. A list or tuple of Python is made into one first, and refused when
      an element does not fit.

    Returns
    -------

    QList[QQmlJS.DiagnosticMessage]
      A new cute list around the copy Qt gave back. Python owns it.
    """
    #  QList<QQmlJS::DiagnosticMessage> QQmlJSImporter::importQmldirs(const
    #      QStringList &qmltypesFiles)
    address = self.uglySide.call(
        'ritual_ZN14QQmlJSImporter13importQmldirsERK5QListI7QStringE',
        self._valueOf(qmltypesFiles),
    )
    return QList[QQmlJS.DiagnosticMessage]._cuteOwning(address)

  @overload(str, int)
  @overload(str, int, str)
  def importDirectory(
      self,
      directory: str,
      precedence: int,
      prefix: str = '',
  ) -> ImportedTypes:
    """
    Calls Qt's 'ImportedTypes QQmlJSImporter::importDirectory(const QString
    &directory, quint8 precedence, const QString &prefix)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmljsimporter.html#importDirectory

    Parameters
    ----------

    directory : str
      Passed on as it is: a QString is made of it for the call.

    precedence : int
      Passed on as it is.

    prefix : str
      Passed on as it is: a QString is made of it for the call. May be left
      out, as in Qt: it is then ''.

    Returns
    -------

    ImportedTypes
      A new cute QQmlJSImporter::ImportedTypes around the copy Qt gave back.
      Python owns it.
    """
    #  ImportedTypes QQmlJSImporter::importDirectory(const QString
    #      &directory, quint8 precedence, const QString &prefix)
    address = self.uglySide.call(
        'ritual_ZN14QQmlJSImporter15importDirectoryERK7QStringhS2_',
        directory, precedence, prefix,
    )
    return QQmlJSImporter.ImportedTypes._cuteOwning(address)

  @overload(str, int)
  @overload(str, int, str)
  @overload(str, int, str, QTypeRevision)
  @overload(str, int, str, QTypeRevision, int)
  @overload(str, int, str, QTypeRevision, NoneType)
  def importModule(
      self,
      module: str,
      precedence: int,
      prefix: str = '',
      version: Optional[QTypeRevision] = None,
      staticModuleList: Optional[int] = None,
  ) -> ImportedTypes:
    """
    Calls Qt's 'ImportedTypes QQmlJSImporter::importModule(const QString
    &module, quint8 precedence, const QString &prefix, QTypeRevision version,
    QStringList *staticModuleList)'.

    Qt's own words: https://doc.qt.io/qt-6/qqmljsimporter.html#importModule

    Parameters
    ----------

    module : str
      Passed on as it is: a QString is made of it for the call.

    precedence : int
      Passed on as it is.

    prefix : str
      Passed on as it is: a QString is made of it for the call. May be left
      out, as in Qt: it is then ''.

    version : Optional[QTypeRevision]
      Passed on as a value: Qt reads the C++ QTypeRevision, which stays
      Python's own. May be left out, as in Qt: a new 'QTypeRevision()' is
      then passed on.

    staticModuleList : Optional[int]
      The address of a 'QStringList', which no cute class stands for, as a
      number: an int, passed on as it is. None is passed on as no address.
      May be left out, as in Qt: it is then None.

    Returns
    -------

    ImportedTypes
      A new cute QQmlJSImporter::ImportedTypes around the copy Qt gave back.
      Python owns it.
    """
    #  ImportedTypes QQmlJSImporter::importModule(const QString &module,
    #      quint8 precedence, const QString &prefix, QTypeRevision version,
    #      QStringList *staticModuleList)
    if version is None:
      from ..QtCore import QTypeRevision
      version = QTypeRevision()
    address = self.uglySide.call(
        'ritual_ZN14QQmlJSImporter12importModuleERK7QStringhS2_13QTypeRevis'
        'ionP5QListIS0_E',
        module, precedence, prefix, self._valueOf(version), staticModuleList,
    )
    return QQmlJSImporter.ImportedTypes._cuteOwning(address)

  def builtinInternalNames(self) -> ImportedTypes:
    """
    Calls Qt's 'ImportedTypes QQmlJSImporter::builtinInternalNames()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmljsimporter.html#builtinInternalNames

    Returns
    -------

    ImportedTypes
      A new cute QQmlJSImporter::ImportedTypes around the copy Qt gave back.
      Python owns it.
    """
    #  ImportedTypes QQmlJSImporter::builtinInternalNames()
    address = self.uglySide.call(
        'ritual_ZN14QQmlJSImporter20builtinInternalNamesEv',
    )
    return QQmlJSImporter.ImportedTypes._cuteOwning(address)

  def takeGlobalWarnings(self) -> QList[QQmlJS.DiagnosticMessage]:
    """
    Calls Qt's 'QList<QQmlJS::DiagnosticMessage>
    QQmlJSImporter::takeGlobalWarnings()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmljsimporter.html#takeGlobalWarnings

    Returns
    -------

    QList[QQmlJS.DiagnosticMessage]
      A new cute list around the copy Qt gave back. Python owns it.
    """
    #  QList<QQmlJS::DiagnosticMessage> QQmlJSImporter::takeGlobalWarnings()
    address = self.uglySide.call(
        'ritual_ZN14QQmlJSImporter18takeGlobalWarningsEv',
    )
    return QList[QQmlJS.DiagnosticMessage]._cuteOwning(address)

  def clearCache(self) -> None:
    """
    Calls Qt's 'void QQmlJSImporter::clearCache()'.

    Qt's own words: https://doc.qt.io/qt-6/qqmljsimporter.html#clearCache
    """
    #  void QQmlJSImporter::clearCache()
    self.uglySide.call('ritual_ZN14QQmlJSImporter10clearCacheEv')

  @overload(WAIT['QQmlJS.AST.Node'], ImportVisitorPrerequisites)
  @overload(NoneType, ImportVisitorPrerequisites)
  def runImportVisitor(
      self,
      rootNode: Optional[QQmlJS.AST.Node],
      prerequisites: ImportVisitorPrerequisites,
  ) -> None:
    """
    Calls Qt's 'void QQmlJSImporter::runImportVisitor(QQmlJS::AST::Node
    *rootNode, const ImportVisitorPrerequisites &prerequisites)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmljsimporter.html#runImportVisitor

    Parameters
    ----------

    rootNode : Optional[QQmlJS.AST.Node]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    prerequisites : ImportVisitorPrerequisites
      Passed on as a value: Qt reads the C++
      QQmlJSImporter::ImportVisitorPrerequisites, which stays Python's own.
    """
    #  void QQmlJSImporter::runImportVisitor(QQmlJS::AST::Node *rootNode,
    #      const ImportVisitorPrerequisites &prerequisites)
    self.uglySide.call(
        'ritual_ZN14QQmlJSImporter16runImportVisitorEPN6QQmlJS3AST4NodeERKN'
        'S_26ImportVisitorPrerequisitesE',
        self._addressOf(rootNode), self._valueOf(prerequisites),
    )

  def builtinImportHelper(self) -> AvailableTypes:
    """
    Calls Qt's 'AvailableTypes QQmlJSImporter::builtinImportHelper()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmljsimporter.html#builtinImportHelper

    Returns
    -------

    AvailableTypes
      A new cute QQmlJSImporter::AvailableTypes around the copy Qt gave back.
      Python owns it.
    """
    #  AvailableTypes QQmlJSImporter::builtinImportHelper()
    address = self.uglySide.call(
        'ritual_ZN14QQmlJSImporter19builtinImportHelperEv',
    )
    return QQmlJSImporter.AvailableTypes._cuteOwning(address)

  @overload(str, AvailableTypes, int)
  @overload(str, NoneType, int)
  @overload(str, AvailableTypes, int, str)
  @overload(str, NoneType, int, str)
  @overload(str, AvailableTypes, int, str, QTypeRevision)
  @overload(str, NoneType, int, str, QTypeRevision)
  @overload(str, AvailableTypes, int, str, QTypeRevision, bool)
  @overload(str, NoneType, int, str, QTypeRevision, bool)
  @overload(str, AvailableTypes, int, str, QTypeRevision, bool, bool)
  @overload(str, NoneType, int, str, QTypeRevision, bool, bool)
  def importHelper(
      self,
      module: str,
      types: Optional[AvailableTypes],
      precedence: int,
      prefix: str = '',
      version: Optional[QTypeRevision] = None,
      isDependency: bool = False,
      isFile: bool = False,
  ) -> bool:
    """
    Calls Qt's 'bool QQmlJSImporter::importHelper(const QString &module,
    AvailableTypes *types, quint8 precedence, const QString &prefix,
    QTypeRevision version, bool isDependency, bool isFile)'.

    Qt's own words: https://doc.qt.io/qt-6/qqmljsimporter.html#importHelper

    Parameters
    ----------

    module : str
      Passed on as it is: a QString is made of it for the call.

    types : Optional[AvailableTypes]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    precedence : int
      Passed on as it is.

    prefix : str
      Passed on as it is: a QString is made of it for the call. May be left
      out, as in Qt: it is then ''.

    version : Optional[QTypeRevision]
      Passed on as a value: Qt reads the C++ QTypeRevision, which stays
      Python's own. May be left out, as in Qt: a new 'QTypeRevision()' is
      then passed on.

    isDependency : bool
      Passed on as it is. May be left out, as in Qt: it is then False.

    isFile : bool
      Passed on as it is. May be left out, as in Qt: it is then False.
    """
    #  bool QQmlJSImporter::importHelper(const QString &module,
    #      AvailableTypes *types, quint8 precedence, const QString &prefix,
    #      QTypeRevision version, bool isDependency, bool isFile)
    if version is None:
      from ..QtCore import QTypeRevision
      version = QTypeRevision()
    return self.uglySide.call(
        'ritual_ZN14QQmlJSImporter12importHelperERK7QStringPNS_14AvailableT'
        'ypesEhS2_13QTypeRevisionbb',
        module, self._addressOf(types), precedence, prefix,
        self._valueOf(version), isDependency, isFile,
    )

  @overload(WAIT['QQmlJS.Import'], Import, int, AvailableTypes)
  @overload(WAIT['QQmlJS.Import'], Import, int, NoneType)
  def processImport(
      self,
      importDescription: QQmlJS.Import,
      import_: Import,
      precedence: int,
      types: Optional[AvailableTypes],
  ) -> None:
    """
    Calls Qt's 'void QQmlJSImporter::processImport(const QQmlJS::Import
    &importDescription, const Import &import, quint8 precedence,
    AvailableTypes *types)'.

    Qt's own words: https://doc.qt.io/qt-6/qqmljsimporter.html#processImport

    Parameters
    ----------

    importDescription : QQmlJS.Import
      Passed on as a value: Qt reads the C++ QQmlJS::Import, which stays
      Python's own.

    import_ : Import
      Passed on as a value: Qt reads the C++ QQmlJSImporter::Import, which
      stays Python's own.

    precedence : int
      Passed on as it is.

    types : Optional[AvailableTypes]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QQmlJSImporter::processImport(const QQmlJS::Import
    #      &importDescription, const Import &import, quint8 precedence,
    #      AvailableTypes *types)
    self.uglySide.call(
        'ritual_ZN14QQmlJSImporter13processImportERKN6QQmlJS6ImportERKNS_6I'
        'mportEhPNS_14AvailableTypesE',
        self._valueOf(importDescription), self._valueOf(import_), precedence,
        self._addressOf(types),
    )

  @overload(
      WAIT['QQmlJS.ContextualType'], WAIT['QQmlJS.Export'], str, int,
      AvailableTypes,
  )
  @overload(
      WAIT['QQmlJS.ContextualType'], WAIT['QQmlJS.Export'], str, int,
      NoneType,
  )
  @overload(
      WAIT['QQmlJS.ContextualType'], WAIT['QQmlJS.Export'], str, NoneType,
      AvailableTypes,
  )
  @overload(
      WAIT['QQmlJS.ContextualType'], WAIT['QQmlJS.Export'], str, NoneType,
      NoneType,
  )
  def insertExport(
      self,
      type: QQmlJS.ContextualType,
      valExport: QQmlJS.Export,
      qmlName: str,
      seenExports: Optional[int],
      types: Optional[AvailableTypes],
  ) -> None:
    """
    Calls Qt's 'void QQmlJSImporter::insertExport(const
    QQmlJS::ContextualType &type, const QQmlJS::Export &valExport, const
    QString &qmlName, QHash<QString, QList<QQmlJSScope::Export>>
    *seenExports, QQmlJSImporter::AvailableTypes *types) const'.

    Qt's own words: https://doc.qt.io/qt-6/qqmljsimporter.html#insertExport

    Parameters
    ----------

    type : QQmlJS.ContextualType
      Passed on as a value: Qt reads the C++ QQmlJS::ContextualType, which
      stays Python's own.

    valExport : QQmlJS.Export
      Passed on as a value: Qt reads the C++ QQmlJS::Export, which stays
      Python's own.

    qmlName : str
      Passed on as it is: a QString is made of it for the call.

    seenExports : Optional[int]
      The address of a 'QHash<QString, QList<QQmlJSScope::Export>>', which no
      cute class stands for, as a number: an int, passed on as it is. None is
      passed on as no address.

    types : Optional[AvailableTypes]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QQmlJSImporter::insertExport(const QQmlJS::ContextualType &type,
    #      const QQmlJS::Export &valExport, const QString &qmlName,
    #      QHash<QString, QList<QQmlJSScope::Export>> *seenExports,
    #      QQmlJSImporter::AvailableTypes *types) const
    self.uglySide.call(
        'ritual_ZNK14QQmlJSImporter12insertExportERKN6QQmlJS14ContextualTyp'
        'eERKNS0_6ExportERK7QStringP5QHashIS7_5QListIS4_EEPNS_14AvailableTy'
        'pesE',
        self._valueOf(type), self._valueOf(valExport), qmlName, seenExports,
        self._addressOf(types),
    )

  @overload(Import, int, AvailableTypes)
  @overload(Import, int, NoneType)
  @overload(Import, int, AvailableTypes, str)
  @overload(Import, int, NoneType, str)
  @overload(Import, int, AvailableTypes, str, QTypeRevision)
  @overload(Import, int, NoneType, str, QTypeRevision)
  @overload(Import, int, AvailableTypes, str, QTypeRevision, bool)
  @overload(Import, int, NoneType, str, QTypeRevision, bool)
  def importDependencies(
      self,
      import_: Import,
      precedence: int,
      types: Optional[AvailableTypes],
      prefix: str = '',
      version: Optional[QTypeRevision] = None,
      isDependency: bool = False,
  ) -> None:
    """
    Calls Qt's 'void QQmlJSImporter::importDependencies(const Import &import,
    quint8 precedence, AvailableTypes *types, const QString &prefix,
    QTypeRevision version, bool isDependency)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmljsimporter.html#importDependencies

    Parameters
    ----------

    import_ : Import
      Passed on as a value: Qt reads the C++ QQmlJSImporter::Import, which
      stays Python's own.

    precedence : int
      Passed on as it is.

    types : Optional[AvailableTypes]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    prefix : str
      Passed on as it is: a QString is made of it for the call. May be left
      out, as in Qt: it is then ''.

    version : Optional[QTypeRevision]
      Passed on as a value: Qt reads the C++ QTypeRevision, which stays
      Python's own. May be left out, as in Qt: a new 'QTypeRevision()' is
      then passed on.

    isDependency : bool
      Passed on as it is. May be left out, as in Qt: it is then False.
    """
    #  void QQmlJSImporter::importDependencies(const Import &import, quint8
    #      precedence, AvailableTypes *types, const QString &prefix,
    #      QTypeRevision version, bool isDependency)
    if version is None:
      from ..QtCore import QTypeRevision
      version = QTypeRevision()
    self.uglySide.call(
        'ritual_ZN14QQmlJSImporter18importDependenciesERKNS_6ImportEhPNS_14'
        'AvailableTypesERK7QString13QTypeRevisionb',
        self._valueOf(import_), precedence, self._addressOf(types), prefix,
        self._valueOf(version), isDependency,
    )

  @overload(str, Import)
  @overload(str, NoneType)
  def createQmldirParserForFile(
      self,
      filename: str,
      import_: Optional[Import],
  ) -> QQmlDirParser:
    """
    Calls Qt's 'QQmlDirParser QQmlJSImporter::createQmldirParserForFile(const
    QString &filename, Import *import)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmljsimporter.html#createQmldirParserForFile

    Parameters
    ----------

    filename : str
      Passed on as it is: a QString is made of it for the call.

    import_ : Optional[Import]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    Returns
    -------

    QQmlDirParser
      A new cute QQmlDirParser around the copy Qt gave back. Python owns it.
    """
    #  QQmlDirParser QQmlJSImporter::createQmldirParserForFile(const QString
    #      &filename, Import *import)
    address = self.uglySide.call(
        'ritual_ZN14QQmlJSImporter25createQmldirParserForFileERK7QStringPNS'
        '_6ImportE',
        filename, self._addressOf(import_),
    )
    from ..QtQml import QQmlDirParser
    return QQmlDirParser._cuteOwning(address)

  @overload(str, Import)
  @overload(str, NoneType)
  def readQmltypes(self, filename: str, result: Optional[Import]) -> None:
    """
    Calls Qt's 'void QQmlJSImporter::readQmltypes(const QString &filename,
    Import *result)'.

    Qt's own words: https://doc.qt.io/qt-6/qqmljsimporter.html#readQmltypes

    Parameters
    ----------

    filename : str
      Passed on as it is: a QString is made of it for the call.

    result : Optional[Import]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QQmlJSImporter::readQmltypes(const QString &filename, Import
    #      *result)
    self.uglySide.call(
        'ritual_ZN14QQmlJSImporter12readQmltypesERK7QStringPNS_6ImportE',
        filename, self._addressOf(result),
    )

  @overload(str)
  def readQmldir(self, dirname: str) -> Import:
    """
    Calls Qt's 'Import QQmlJSImporter::readQmldir(const QString &dirname)'.

    Qt's own words: https://doc.qt.io/qt-6/qqmljsimporter.html#readQmldir

    Parameters
    ----------

    dirname : str
      Passed on as it is: a QString is made of it for the call.

    Returns
    -------

    Import
      A new cute QQmlJSImporter::Import around the copy Qt gave back. Python
      owns it.
    """
    #  Import QQmlJSImporter::readQmldir(const QString &dirname)
    address = self.uglySide.call(
        'ritual_ZN14QQmlJSImporter10readQmldirERK7QString', dirname,
    )
    return QQmlJSImporter.Import._cuteOwning(address)

  @overload(str)
  def readDirectory(self, directory: str) -> Import:
    """
    Calls Qt's 'Import QQmlJSImporter::readDirectory(const QString
    &directory)'.

    Qt's own words: https://doc.qt.io/qt-6/qqmljsimporter.html#readDirectory

    Parameters
    ----------

    directory : str
      Passed on as it is: a QString is made of it for the call.

    Returns
    -------

    Import
      A new cute QQmlJSImporter::Import around the copy Qt gave back. Python
      owns it.
    """
    #  Import QQmlJSImporter::readDirectory(const QString &directory)
    address = self.uglySide.call(
        'ritual_ZN14QQmlJSImporter13readDirectoryERK7QString', directory,
    )
    return QQmlJSImporter.Import._cuteOwning(address)

  @staticmethod
  def importFile(*__, **_) -> Never:
    """
    Qt's 'QQmlJSScope::Ptr QQmlJSImporter::importFile(const QString &file)':
    gives a type Python has no way to take yet.
    """
    raise NotImplementedError(
        "'QQmlJSImporter.importFile' has no cute function yet. Qt's "
        "'QQmlJSScope::Ptr QQmlJSImporter::importFile(const QString "
        "&file)': gives a type Python has no way to take yet.")

  @staticmethod
  def importedFiles(*__, **_) -> Never:
    """
    Qt's 'QHash<QString, QQmlJSScope::Ptr> QQmlJSImporter::importedFiles()
    const': gives a type Python has no way to take yet.
    """
    raise NotImplementedError(
        "'QQmlJSImporter.importedFiles' has no cute function yet. Qt's "
        "'QHash<QString, QQmlJSScope::Ptr> QQmlJSImporter::importedFiles() "
        "const': gives a type Python has no way to take yet.")

  @staticmethod
  def insertExportWithConflictingVersion(*__, **_) -> Never:
    """
    Qt's 'void QQmlJSImporter::insertExportWithConflictingVersion(const
    QQmlJSExportedScope &val, quint8 precedence, const QString &qmlName,
    const QQmlJSScope::Export &valExport, const QQmlJSScope::ConstPtr &scope,
    QHash<QString, QList<QQmlJSScope::Export>> *seenExports,
    QQmlJSImporter::AvailableTypes *types, SeenVersion seenVersion) const':
    names 'QQmlJSExportedScope', which has no cute class yet.
    """
    raise NotImplementedError(
        "'QQmlJSImporter.insertExportWithConflictingVersion' has no cute "
        "function yet. Qt's 'void "
        "QQmlJSImporter::insertExportWithConflictingVersion(const "
        "QQmlJSExportedScope &val, quint8 precedence, const QString "
        "&qmlName, const QQmlJSScope::Export &valExport, const "
        "QQmlJSScope::ConstPtr &scope, QHash<QString, "
        "QList<QQmlJSScope::Export>> *seenExports, "
        "QQmlJSImporter::AvailableTypes *types, SeenVersion seenVersion) "
        "const': names 'QQmlJSExportedScope', which has no cute class yet.")

  @staticmethod
  def insertExports(*__, **_) -> Never:
    """
    Qt's 'void QQmlJSImporter::insertExports(const QQmlJS::Import
    &importDescription, const QQmlJSExportedScope &val, const QString
    &cppName, quint8 precedence, QHash<QString, QList<QQmlJSScope::Export>>
    *seenExports, QQmlJSImporter::AvailableTypes *types)': names
    'QQmlJSExportedScope', which has no cute class yet.
    """
    raise NotImplementedError(
        "'QQmlJSImporter.insertExports' has no cute function yet. Qt's "
        "'void QQmlJSImporter::insertExports(const QQmlJS::Import "
        "&importDescription, const QQmlJSExportedScope &val, const QString "
        "&cppName, quint8 precedence, QHash<QString, "
        "QList<QQmlJSScope::Export>> *seenExports, "
        "QQmlJSImporter::AvailableTypes *types)': names "
        "'QQmlJSExportedScope', which has no cute class yet.")

  @staticmethod
  def jsGlobalObject(*__, **_) -> Never:
    """
    Qt's 'QQmlJSScope::ConstPtr QQmlJSImporter::jsGlobalObject()': gives a
    type Python has no way to take yet.
    """
    raise NotImplementedError(
        "'QQmlJSImporter.jsGlobalObject' has no cute function yet. Qt's "
        "'QQmlJSScope::ConstPtr QQmlJSImporter::jsGlobalObject()': gives a "
        "type Python has no way to take yet.")

  @staticmethod
  def localFile2QQmlJSScope(*__, **_) -> Never:
    """
    Qt's 'QQmlJSScope::Ptr QQmlJSImporter::localFile2QQmlJSScope(const
    QString &filePath)': gives a type Python has no way to take yet.
    """
    raise NotImplementedError(
        "'QQmlJSImporter.localFile2QQmlJSScope' has no cute function yet. "
        "Qt's 'QQmlJSScope::Ptr QQmlJSImporter::localFile2QQmlJSScope(const "
        "QString &filePath)': gives a type Python has no way to take yet.")

  @staticmethod
  def resolveConflictingExports(*__, **_) -> Never:
    """
    Qt's 'QQmlJSScope::Export QQmlJSImporter::resolveConflictingExports(const
    QQmlJS::Import &importDescription, const QQmlJSExportedScope &val, quint8
    precedence, QHash<QString, QList<QQmlJSScope::Export>> *seenExports,
    QQmlJSImporter::AvailableTypes *types)': names 'QQmlJSExportedScope',
    which has no cute class yet.
    """
    raise NotImplementedError(
        "'QQmlJSImporter.resolveConflictingExports' has no cute function "
        "yet. Qt's 'QQmlJSScope::Export "
        "QQmlJSImporter::resolveConflictingExports(const QQmlJS::Import "
        "&importDescription, const QQmlJSExportedScope &val, quint8 "
        "precedence, QHash<QString, QList<QQmlJSScope::Export>> "
        "*seenExports, QQmlJSImporter::AvailableTypes *types)': names "
        "'QQmlJSExportedScope', which has no cute class yet.")

  @staticmethod
  def setFlags(*__, **_) -> Never:
    """
    Qt's 'void QQmlJSImporter::setFlags(const QQmlJSImporterFlags &flags)':
    names 'QQmlJSImporterFlags', which has no cute class yet.
    """
    raise NotImplementedError(
        "'QQmlJSImporter.setFlags' has no cute function yet. Qt's 'void "
        "QQmlJSImporter::setFlags(const QQmlJSImporterFlags &flags)': names "
        "'QQmlJSImporterFlags', which has no cute class yet.")

  @staticmethod
  def setImportVisitor(*__, **_) -> Never:
    """
    Qt's 'void QQmlJSImporter::setImportVisitor(ImportVisitor visitor)':
    takes a type Python has no way to hand over yet.
    """
    raise NotImplementedError(
        "'QQmlJSImporter.setImportVisitor' has no cute function yet. Qt's "
        "'void QQmlJSImporter::setImportVisitor(ImportVisitor visitor)': "
        "takes a type Python has no way to hand over yet.")
