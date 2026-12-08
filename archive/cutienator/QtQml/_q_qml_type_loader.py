"""
QQmlTypeLoader binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtQml/6.12.0/QtQml/private/qqmltypeloader_p.h, Qt 6.12.0. Changes made
#  here are lost.
#
#  Qt means QQmlTypeLoader to be private: it declares the class in a header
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
from . import QQmlAbstractUrlInterceptor, QQmlDataBlob, QQmlDirParser
from . import QQmlImports, QQmlMetaType, QV4

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Never, Optional

  from ..QtCore import QObject, QString, QTypeRevision, QUrl
  from . import QQmlEngineExtensionInterface, QQmlExtensionInterface
  from . import QQmlNetworkAccessManagerFactory, QQmlProfiler
  from . import QQmlTypeLoaderQmldirContent, QQmlTypeLoaderThread
  from ..QtNetwork import QNetworkAccessManager, QNetworkReply
else:
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  QNetworkReply = WAIT['QNetworkReply']
  QObject = WAIT['QObject']
  QQmlEngineExtensionInterface = WAIT['QQmlEngineExtensionInterface']
  QQmlExtensionInterface = WAIT['QQmlExtensionInterface']
  QQmlNetworkAccessManagerFactory = WAIT['QQmlNetworkAccessManagerFactory']
  QQmlProfiler = WAIT['QQmlProfiler']
  QString = WAIT['QString']
  QUrl = WAIT['QUrl']

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class QQmlTypeLoader(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's QQmlTypeLoader: a plain Python object standing in
  front of one C++ QQmlTypeLoader.

  What exists
  -----------

  Every function of Qt's QQmlTypeLoader that has a ritual and that Python can
  call so far, 47 names in all: 'tr', 'sanitizeUNCPath', 'cleanFilePath',
  'fileExists', 'directoryExists', 'qmldirContent', 'setQmldirContent',
  'clearCache', 'trimCache', 'removeFromCache', 'isTypeLoaded',
  'isScriptLoaded', 'initializeEngine', 'invalidate', 'addUrlInterceptor',
  'removeUrlInterceptor', 'urlInterceptors', 'interceptUrl',
  'hasUrlInterceptors', 'profiler', 'setProfiler', 'importPathList',
  'setImportPathList', 'addImportPath', 'pluginPathList',
  'setPluginPathList', 'addPluginPath', 'setPluginInitialized',
  'isPluginInitialized', 'setModulePluginProcessingDone',
  'isModulePluginProcessingDone', 'setNetworkAccessManagerFactory',
  'createNetworkAccessManager', 'writeCacheFile', 'readCacheFile',
  'isDebugging', 'urlsForModule', 'isResource', 'thread', 'engine',
  'startThread', 'shutdownThread', 'ensureThread', 'networkReplyFinished',
  'networkReplyProgress', 'clearQmldirInfo', 'aotCacheMode'. It can be made
  from Python, in 1 way; see '__init__'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QQmlTypeLoader::~QQmlTypeLoader()': the destructor: Python never
    removes a C++ QQmlTypeLoader.
  - Qt's 'QQmlRefPointer<QQmlTypeData> QQmlTypeLoader::getType(const QUrl
    &unNormalizedUrl, Mode mode)': gives a type Python has no way to take
    yet.
  - Qt's 'QQmlRefPointer<QQmlTypeData> QQmlTypeLoader::getType(const
    QByteArray &data, const QUrl &url, Mode mode)': gives a type Python has
    no way to take yet.
  - Qt's 'QQmlRefPointer<QQmlScriptBlob> QQmlTypeLoader::getScript(const QUrl
    &unNormalizedUrl, Mode mode)': gives a type Python has no way to take
    yet.
  - Qt's 'QQmlRefPointer<QV4::CompiledData::CompilationUnit>
    QQmlTypeLoader::injectModule(const QUrl &relativeUrl, const
    QV4::CompiledData::Unit *unit)': gives a type Python has no way to take
    yet.
  - Qt's 'QQmlRefPointer<QQmlScriptBlob> QQmlTypeLoader::getScript(const QUrl
    &unNormalizedUrl, const QUrl &relativeUrl)': gives a type Python has no
    way to take yet.
  - Qt's 'QQmlRefPointer<QQmlQmldirData> QQmlTypeLoader::getQmldir(const QUrl
    &a0)': gives a type Python has no way to take yet.
  - Qt's 'void QQmlTypeLoader::loadWithStaticData(const QQmlDataBlob::Ptr
    &blob, const QByteArray &data, Mode mode)': names 'QQmlDataBlob::Ptr',
    which has no cute class yet.
  - Qt's 'void QQmlTypeLoader::drop(const QQmlDataBlob::Ptr &blob)': names
    'QQmlDataBlob::Ptr', which has no cute class yet.
  - Qt's 'QQmlNetworkAccessManagerFactoryPtrConst
    QQmlTypeLoader::networkAccessManagerFactory() const': gives a type Python
    has no way to take yet.
  - Qt's 'void QQmlTypeLoader::trimCache(const QQmlTypeLoaderSharedDataPtr
    &data)': names 'QQmlTypeLoaderSharedDataPtr', which has no cute class
    yet.
  - Qt's 'void QQmlTypeLoader::loadThread(const QQmlDataBlob::Ptr &a0)':
    names 'QQmlDataBlob::Ptr', which has no cute class yet.
  - Qt's 'void QQmlTypeLoader::loadWithStaticDataThread(const
    QQmlDataBlob::Ptr &a0, const QByteArray &a1)': names 'QQmlDataBlob::Ptr',
    which has no cute class yet.
  - Qt's 'void QQmlTypeLoader::loadWithCachedUnitThread(const
    QQmlDataBlob::Ptr &blob, const QQmlPrivate::CachedQmlUnit *unit)': names
    'QQmlDataBlob::Ptr', which has no cute class yet.
  - Qt's 'void QQmlTypeLoader::setData(const QQmlDataBlob::Ptr &a0, const
    QByteArray &a1, DataOrigin a2)': names 'QQmlDataBlob::Ptr', which has no
    cute class yet.
  - Qt's 'void QQmlTypeLoader::setData(const QQmlDataBlob::Ptr &a0, const
    QString &fileName, bool exists)': names 'QQmlDataBlob::Ptr', which has no
    cute class yet.
  - Qt's 'void QQmlTypeLoader::setData(const QQmlDataBlob::Ptr &a0, const
    QQmlDataBlob::SourceCodeData &a1)': names 'QQmlDataBlob::Ptr', which has
    no cute class yet.
  - Qt's 'void QQmlTypeLoader::setCachedUnit(const QQmlDataBlob::Ptr &blob,
    const QQmlPrivate::CachedQmlUnit *unit)': names 'QQmlDataBlob::Ptr',
    which has no cute class yet.
  - Qt's 'LocalQmldirResult
    QQmlTypeLoader::locateLocalQmldir(QQmlTypeLoader::Blob *blob, const
    QQmlTypeLoader::Blob::PendingImportPtr &import, QList<QQmlError>
    *errors)': names 'QQmlTypeLoader::Blob::PendingImportPtr', which has no
    cute class yet.
  - Qt's 'void QQmlTypeLoader::load(const QQmlDataBlob::Ptr &blob, Mode
    mode)': names 'QQmlDataBlob::Ptr', which has no cute class yet.
  - Qt's 'void QQmlTypeLoader::loadWithCachedUnit(const QQmlDataBlob::Ptr
    &blob, const QQmlPrivate::CachedQmlUnit *unit, Mode mode)': names
    'QQmlDataBlob::Ptr', which has no cute class yet.
  - Qt's 'void QQmlTypeLoader::updateTypeCacheTrimThreshold(const
    QQmlTypeLoaderSharedDataPtr &data)': names 'QQmlTypeLoaderSharedDataPtr',
    which has no cute class yet.

  What has no ritual
  ------------------

  6 of the 79 functions Qt declares: 6 a template.

  What to expect
  --------------

  - The C++ QQmlTypeLoader is created at the first use, not by
    'QQmlTypeLoader(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++ QQmlTypeLoader.
  - Each name of Qt's QQmlTypeLoader that has no cute function yet,
    'addTypeReferenceChecksumsToHash', 'doLoad', 'drop', 'finalizeBlob',
    'get', 'getQmldir', 'getScript', 'getType', 'hashDependencies',
    'injectModule', 'load', 'loadThread', 'loadWithCachedUnit',
    'loadWithCachedUnitThread', 'loadWithStaticData',
    'loadWithStaticDataThread', 'locateLocalQmldir',
    'networkAccessManagerFactory', 'setCachedUnit', 'setData',
    'updateTypeCacheTrimThreshold', holds a function that raises
    'NotImplementedError', and its docstring says why.
  """

  #  The enums Qt writes inside QQmlTypeLoader, each a class in here as in
  #  C++, and the names Qt has for the combinations of its flags enums.

  class AddPathMode(CuteNum):
    """
    The enum 'QQmlTypeLoader::AddPathMode' of Qt, with the 2 names Qt gives
    in it.
    """

    PrependPath = Kee[int](0)
    AppendPath = Kee[int](1)

  class DataOrigin(CuteNum, scoped=True):
    """
    The enum 'QQmlTypeLoader::DataOrigin' of Qt, with the 2 names Qt gives in
    it. C++ keeps these names inside the enum, so the class that holds the
    enum does not have them.
    """

    Device = Kee[int](0)
    Static = Kee[int](1)

  class LocalQmldirResult(CuteNum):
    """
    The enum 'QQmlTypeLoader::LocalQmldirResult' of Qt, with the 4 names Qt
    gives in it.
    """

    QmldirFound = Kee[int](0)
    QmldirNotFound = Kee[int](1)
    QmldirInterceptedToRemote = Kee[int](2)
    QmldirRejected = Kee[int](3)

  class Mode(CuteNum):
    """
    The enum 'QQmlTypeLoader::Mode' of Qt, with the 3 names Qt gives in it.
    """

    PreferSynchronous = Kee[int](0)
    Asynchronous = Kee[int](1)
    Synchronous = Kee[int](2)

  class PathType(CuteNum):
    """
    The enum 'QQmlTypeLoader::PathType' of Qt, with the 3 names Qt gives in
    it.
    """

    Local = Kee[int](0)
    Remote = Kee[int](1)
    LocalOrRemote = Kee[int](2)

  #  The classes Qt writes inside QQmlTypeLoader, each a class in here as in
  #  C++.

  class Blob(CuteMixin, metaclass=MetaCute):
    """
    The cute side of Qt's QQmlTypeLoader::Blob: a plain Python object
    standing in front of one C++ QQmlTypeLoader::Blob.

    What exists
    -----------

    Every function of Qt's QQmlTypeLoader::Blob that has a ritual and that
    Python can call so far, 5 names in all: 'imports', 'setCachedUnitStatus',
    'addImport', 'loadDependentImports', 'stringAt'. It can be made from
    Python, in 1 way; see '__init__'. The data members of Qt's
    QQmlTypeLoader::Blob that Python can read are attributes, 1 in all:
    'm_cachedUnitStatus'; see the section 'NAMESPACE'.

    What has a ritual and is left out, and why
    ------------------------------------------

    - Qt's 'QQmlTypeLoader::Blob::~Blob()': the destructor: Python never
      removes a C++ QQmlTypeLoader::Blob.
    - Qt's 'void QQmlTypeLoader::Blob::importQmldirScripts(const
      PendingImportPtr &import, const QQmlTypeLoaderQmldirContent &qmldir,
      const QUrl &qmldirUrl)': names
      'QQmlTypeLoader::Blob::PendingImportPtr', which has no cute class yet.
    - Qt's 'bool QQmlTypeLoader::Blob::handleLocalQmldirForImport(const
      PendingImportPtr &import, const QString &qmldirFilePath, const QString
      &qmldirUrl, QList<QQmlError> *errors)': names
      'QQmlTypeLoader::Blob::PendingImportPtr', which has no cute class yet.
    - Qt's 'bool QQmlTypeLoader::Blob::addImport(const PendingImportPtr
      &import, QList<QQmlError> *errors)': names
      'QQmlTypeLoader::Blob::PendingImportPtr', which has no cute class yet.
    - Qt's 'bool QQmlTypeLoader::Blob::fetchQmldir(const QUrl &url, const
      PendingImportPtr &import, int priority, QList<QQmlError> *errors)':
      names 'QQmlTypeLoader::Blob::PendingImportPtr', which has no cute class
      yet.
    - Qt's 'bool QQmlTypeLoader::Blob::updateQmldir(const
      QQmlRefPointer<QQmlQmldirData> &data, const PendingImportPtr &import,
      QList<QQmlError> *errors)': names 'QQmlRefPointer<QQmlQmldirData>',
      which has no cute class yet.
    - Qt's 'bool QQmlTypeLoader::Blob::addScriptImport(const PendingImportPtr
      &import)': names 'QQmlTypeLoader::Blob::PendingImportPtr', which has no
      cute class yet.
    - Qt's 'bool QQmlTypeLoader::Blob::addFileImport(const PendingImportPtr
      &import, QList<QQmlError> *errors)': names
      'QQmlTypeLoader::Blob::PendingImportPtr', which has no cute class yet.
    - Qt's 'bool QQmlTypeLoader::Blob::addLibraryImport(const
      PendingImportPtr &import, QList<QQmlError> *errors)': names
      'QQmlTypeLoader::Blob::PendingImportPtr', which has no cute class yet.
    - Qt's 'bool QQmlTypeLoader::Blob::qmldirDataAvailable(const
      QQmlRefPointer<QQmlQmldirData> &a0, QList<QQmlError> *a1)': names
      'QQmlRefPointer<QQmlQmldirData>', which has no cute class yet.
    - Qt's 'void QQmlTypeLoader::Blob::scriptImported(const
      QQmlRefPointer<QQmlScriptBlob> &a0, const QV4::CompiledData::Location
      &a1, const QString &a2, const QString &a3)': names
      'QQmlRefPointer<QQmlScriptBlob>', which has no cute class yet.
    - Qt's 'void QQmlTypeLoader::Blob::dependencyComplete(const
      QQmlDataBlob::Ptr &a0)': names 'QQmlDataBlob::Ptr', which has no cute
      class yet.
    - Qt's 'bool QQmlTypeLoader::Blob::loadImportDependencies(const
      PendingImportPtr &currentImport, const QString &qmldirUri,
      QQmlImports::ImportFlags flags, QList<QQmlError> *errors)': names
      'QQmlTypeLoader::Blob::PendingImportPtr', which has no cute class yet.
    - Qt's 'bool QQmlTypeLoader::Blob::registerPendingTypes(const
      PendingImportPtr &import)': names
      'QQmlTypeLoader::Blob::PendingImportPtr', which has no cute class yet.

    What to expect
    --------------

    - The C++ QQmlTypeLoader::Blob is created at the first use, not by
      'QQmlTypeLoader::Blob(...)'.
    - A wrong argument is refused in Python, with 'DispatchException', and
      never reaches C++.
    - None is taken wherever Qt takes an object by its address, or text as C
      has it, and is passed on as nothing. Whether Qt can do with nothing
      there is as in C++.
    - Python never removes the C++ QQmlTypeLoader::Blob.
    - Each name of Qt's QQmlTypeLoader::Blob that has no cute function yet,
      'addFileImport', 'addLibraryImport', 'addScriptImport', 'fetchQmldir',
      'handleLocalQmldirForImport', 'importQmldirScripts',
      'loadImportDependencies', 'qmldirDataAvailable',
      'registerPendingTypes', 'scriptImported', 'updateQmldir', holds a
      function that raises 'NotImplementedError', and its docstring says why.
    """

    #  The cute classes this class names and is not built on. Each waits
    #  until it is made; see 'WAIT'. A type checker reads the imports at the
    #  top of the file instead.
    if not TYPE_CHECKING:
      QQmlTypeLoader = WAIT['QQmlTypeLoader']
      QTypeRevision = WAIT['QTypeRevision']
      QUrl = WAIT['QUrl']

    #  The classes Qt writes inside QQmlTypeLoader::Blob, each a class in
    #  here as in C++.

    class PendingImport(CuteMixin, metaclass=MetaCute):
      """
      The cute side of Qt's QQmlTypeLoader::Blob::PendingImport: a plain
      Python object standing in front of one C++
      QQmlTypeLoader::Blob::PendingImport.

      C++ hands a QQmlTypeLoader::Blob::PendingImport around as a copy, so
      every C++ QQmlTypeLoader::Blob::PendingImport behind a cute one is
      Python's own: it is removed, by the ritual named in
      '__delete_ritual__', when the cute object goes.

      What exists
      -----------

      No function of Qt's QQmlTypeLoader::Blob::PendingImport yet. It can be
      made from Python, in 2 ways; see '__init__'. The data members of Qt's
      QQmlTypeLoader::Blob::PendingImport that Python can read are
      attributes, 8 in all: 'uri', 'qualifier', 'type', 'location', 'flags',
      'precedence', 'priority', 'version'; see the section 'NAMESPACE'.

      What has a ritual and is left out, and why
      ------------------------------------------

      - Qt's 'QQmlTypeLoader::Blob::PendingImport::PendingImport(const
        QQmlRefPointer<Blob> &blob, const QV4::CompiledData::Import *import,
        QQmlImports::ImportFlags flags)': names
        'QQmlRefPointer<QQmlTypeLoader::Blob>', which has no cute class yet.
      - Qt's 'QQmlTypeLoader::Blob::PendingImport::~PendingImport()': the
        destructor: Python removes its C++
        QQmlTypeLoader::Blob::PendingImport by it, and has no other use for
        it.

      What to expect
      --------------

      - The C++ QQmlTypeLoader::Blob::PendingImport is created at the first
        use, not by 'QQmlTypeLoader::Blob::PendingImport(...)'.
      - A wrong argument is refused in Python, with 'DispatchException', and
        never reaches C++.
      - None is taken wherever Qt takes an object by its address, or text as
        C has it, and is passed on as nothing. Whether Qt can do with nothing
        there is as in C++.
      - A function giving a QQmlTypeLoader::Blob::PendingImport back gives a
        copy the ritual made for Python, in a new cute
        QQmlTypeLoader::Blob::PendingImport.
      """

      # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
      #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # #
      # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

      # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
      #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
      # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

      #  Class Variables
      #  The class of Qt this class stands for.
      __qt_class__ = 'QQmlTypeLoader::Blob::PendingImport'

      #  Qt's '~QQmlTypeLoader::Blob::PendingImport()'. Naming it makes this
      #  a value class: Python owns every C++
      #  QQmlTypeLoader::Blob::PendingImport behind a cute one, and removes
      #  it by this ritual.
      __delete_ritual__ = 'ritual_ZN14QQmlTypeLoader4Blob13PendingImportD1Ev'

      #  Fallback Variables

      #  Private Variables

      #  Public Variables
      #  The data members of Qt's QQmlTypeLoader::Blob::PendingImport, each
      #  read and written by rituals of its own. A member that is a value of
      #  a class is read in place: what reading it gives stands for the
      #  member itself, so a change made through it changes this object, as
      #  in C++. One that cannot be changed has no function writing it, and
      #  writing it is refused.
      uri = Field()
      qualifier = Field()
      type = Field()
      location = Field()
      flags = Field()
      precedence = Field()
      priority = Field()
      version = Field()

      #  Virtual Variables

      # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
      #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
      # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

      @uri.GET
      def _getUri(self) -> str:
        """
        Reads Qt's data member 'QString
        QQmlTypeLoader::Blob::PendingImport::uri'.
        """
        #  reads the data member QString
        #      QQmlTypeLoader::Blob::PendingImport::uri
        return self.uglySide.call(
            'ritual_get_14QQmlTypeLoader4Blob13PendingImport3uri',
        )

      @qualifier.GET
      def _getQualifier(self) -> str:
        """
        Reads Qt's data member 'QString
        QQmlTypeLoader::Blob::PendingImport::qualifier'.
        """
        #  reads the data member QString
        #      QQmlTypeLoader::Blob::PendingImport::qualifier
        return self.uglySide.call(
            'ritual_get_14QQmlTypeLoader4Blob13PendingImport9qualifier',
        )

      @type.GET
      def _getType(self) -> QV4.CompiledData.Import.ImportType:
        """
        Reads Qt's data member 'QV4::CompiledData::Import::ImportType
        QQmlTypeLoader::Blob::PendingImport::type'.
        """
        #  reads the data member QV4::CompiledData::Import::ImportType
        #      QQmlTypeLoader::Blob::PendingImport::type
        return QV4.CompiledData.Import.ImportType(self.uglySide.call(
            'ritual_get_14QQmlTypeLoader4Blob13PendingImport4type',
        ))

      @location.GET
      def _getLocation(self) -> QV4.CompiledData.Location:
        """
        Reads Qt's data member 'QV4::CompiledData::Location
        QQmlTypeLoader::Blob::PendingImport::location' in place: what it
        gives stands for the member itself, and a change made through it
        changes this QQmlTypeLoader::Blob::PendingImport. It keeps this
        object alive while it is held.
        """
        #  reads the data member QV4::CompiledData::Location
        #      QQmlTypeLoader::Blob::PendingImport::location
        address = self.uglySide.call(
            'ritual_get_14QQmlTypeLoader4Blob13PendingImport8location',
        )
        return QV4.CompiledData.Location._cuteInside(address, self)

      @flags.GET
      def _getFlags(self) -> QQmlImports.ImportFlags:
        """
        Reads Qt's data member 'QQmlImports::ImportFlags
        QQmlTypeLoader::Blob::PendingImport::flags'.
        """
        #  reads the data member QQmlImports::ImportFlags
        #      QQmlTypeLoader::Blob::PendingImport::flags
        return QQmlImports.ImportFlags(self.uglySide.call(
            'ritual_get_14QQmlTypeLoader4Blob13PendingImport5flags',
        ))

      @precedence.GET
      def _getPrecedence(self) -> int:
        """
        Reads Qt's data member 'quint8
        QQmlTypeLoader::Blob::PendingImport::precedence'.
        """
        #  reads the data member quint8
        #      QQmlTypeLoader::Blob::PendingImport::precedence
        return self.uglySide.call(
            'ritual_get_14QQmlTypeLoader4Blob13PendingImport10precedence',
        )

      @priority.GET
      def _getPriority(self) -> int:
        """
        Reads Qt's data member 'int
        QQmlTypeLoader::Blob::PendingImport::priority'.
        """
        #  reads the data member int
        #      QQmlTypeLoader::Blob::PendingImport::priority
        return self.uglySide.call(
            'ritual_get_14QQmlTypeLoader4Blob13PendingImport8priority',
        )

      @version.GET
      def _getVersion(self) -> QTypeRevision:
        """
        Reads Qt's data member 'QTypeRevision
        QQmlTypeLoader::Blob::PendingImport::version' in place: what it gives
        stands for the member itself, and a change made through it changes
        this QQmlTypeLoader::Blob::PendingImport. It keeps this object alive
        while it is held.
        """
        #  reads the data member QTypeRevision
        #      QQmlTypeLoader::Blob::PendingImport::version
        address = self.uglySide.call(
            'ritual_get_14QQmlTypeLoader4Blob13PendingImport7version',
        )
        from ..QtCore import QTypeRevision
        return QTypeRevision._cuteInside(address, self)

      # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
      #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
      # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

      @uri.SET
      def _setUri(self, value: str) -> None:
        """
        Writes Qt's data member 'QString
        QQmlTypeLoader::Blob::PendingImport::uri'. Anything but what the
        member holds is refused with 'TypeException'.
        """
        if not isinstance(value, str):
          raise TypeException('uri', value, str)
        #  writes the data member QString
        #      QQmlTypeLoader::Blob::PendingImport::uri
        self.uglySide.call(
            'ritual_set_14QQmlTypeLoader4Blob13PendingImport3uri', value,
        )

      @qualifier.SET
      def _setQualifier(self, value: str) -> None:
        """
        Writes Qt's data member 'QString
        QQmlTypeLoader::Blob::PendingImport::qualifier'. Anything but what
        the member holds is refused with 'TypeException'.
        """
        if not isinstance(value, str):
          raise TypeException('qualifier', value, str)
        #  writes the data member QString
        #      QQmlTypeLoader::Blob::PendingImport::qualifier
        self.uglySide.call(
            'ritual_set_14QQmlTypeLoader4Blob13PendingImport9qualifier',
            value,
        )

      @type.SET
      def _setType(self, value: QV4.CompiledData.Import.ImportType) -> None:
        """
        Writes Qt's data member 'QV4::CompiledData::Import::ImportType
        QQmlTypeLoader::Blob::PendingImport::type'. Anything but what the
        member holds is refused with 'TypeException'.
        """
        if not isinstance(value, QV4.CompiledData.Import.ImportType):
          raise TypeException(
              'type', value, QV4.CompiledData.Import.ImportType)
        #  writes the data member QV4::CompiledData::Import::ImportType
        #      QQmlTypeLoader::Blob::PendingImport::type
        self.uglySide.call(
            'ritual_set_14QQmlTypeLoader4Blob13PendingImport4type',
            value.value,
        )

      @location.SET
      def _setLocation(self, value: QV4.CompiledData.Location) -> None:
        """
        Writes Qt's data member 'QV4::CompiledData::Location
        QQmlTypeLoader::Blob::PendingImport::location'. Anything but what the
        member holds is refused with 'TypeException'.
        """
        if not isinstance(value, QV4.CompiledData.Location):
          raise TypeException('location', value, QV4.CompiledData.Location)
        #  writes the data member QV4::CompiledData::Location
        #      QQmlTypeLoader::Blob::PendingImport::location
        self.uglySide.call(
            'ritual_set_14QQmlTypeLoader4Blob13PendingImport8location',
            self._valueOf(value),
        )

      @flags.SET
      def _setFlags(self, value: QQmlImports.ImportFlags) -> None:
        """
        Writes Qt's data member 'QQmlImports::ImportFlags
        QQmlTypeLoader::Blob::PendingImport::flags'. Anything but what the
        member holds is refused with 'TypeException'.
        """
        if not isinstance(value, QQmlImports.ImportFlags):
          raise TypeException('flags', value, QQmlImports.ImportFlags)
        #  writes the data member QQmlImports::ImportFlags
        #      QQmlTypeLoader::Blob::PendingImport::flags
        self.uglySide.call(
            'ritual_set_14QQmlTypeLoader4Blob13PendingImport5flags',
            value.value,
        )

      @precedence.SET
      def _setPrecedence(self, value: int) -> None:
        """
        Writes Qt's data member 'quint8
        QQmlTypeLoader::Blob::PendingImport::precedence'. Anything but what
        the member holds is refused with 'TypeException'.
        """
        if not isinstance(value, int):
          raise TypeException('precedence', value, int)
        #  writes the data member quint8
        #      QQmlTypeLoader::Blob::PendingImport::precedence
        self.uglySide.call(
            'ritual_set_14QQmlTypeLoader4Blob13PendingImport10precedence',
            value,
        )

      @priority.SET
      def _setPriority(self, value: int) -> None:
        """
        Writes Qt's data member 'int
        QQmlTypeLoader::Blob::PendingImport::priority'. Anything but what the
        member holds is refused with 'TypeException'.
        """
        if not isinstance(value, int):
          raise TypeException('priority', value, int)
        #  writes the data member int
        #      QQmlTypeLoader::Blob::PendingImport::priority
        self.uglySide.call(
            'ritual_set_14QQmlTypeLoader4Blob13PendingImport8priority',
            value,
        )

      @version.SET
      def _setVersion(self, value: QTypeRevision) -> None:
        """
        Writes Qt's data member 'QTypeRevision
        QQmlTypeLoader::Blob::PendingImport::version'. Anything but what the
        member holds is refused with 'TypeException'.
        """
        from ..QtCore import QTypeRevision
        if not isinstance(value, QTypeRevision):
          raise TypeException('version', value, QTypeRevision)
        #  writes the data member QTypeRevision
        #      QQmlTypeLoader::Blob::PendingImport::version
        self.uglySide.call(
            'ritual_set_14QQmlTypeLoader4Blob13PendingImport7version',
            self._valueOf(value),
        )

      # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
      #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
      # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

      # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
      #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
      # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

      def __copy__(self) -> PendingImport:
        """
        Gives a new QQmlTypeLoader::Blob::PendingImport made by Qt's copy
        constructor: a C++ QQmlTypeLoader::Blob::PendingImport of its own,
        which Python owns, holding what this one holds.
        """
        return QQmlTypeLoader.Blob.PendingImport(self)

      def __deepcopy__(self, memo: dict) -> PendingImport:
        """As '__copy__': C++ copies a QQmlTypeLoader::Blob::PendingImport whole."""
        return QQmlTypeLoader.Blob.PendingImport(self)

      # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
      #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # #
      # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

      @overload()
      def __init__(self) -> None:
        """
        Notes what was given, for Qt's
        'QQmlTypeLoader::Blob::PendingImport::PendingImport()', which is
        called at the first use.

        Qt's own words:
        https://doc.qt.io/qt-6/qqmltypeloader-blob-pendingimport.html
        """
        #  QQmlTypeLoader::Blob::PendingImport::PendingImport()
        self._noteCreation(
            QQmlTypeLoader.Blob.PendingImport, lambda: Rituals.callFrom(
                'QtQml', 'ritual_ZN14QQmlTypeLoader4Blob13PendingImportC1Ev',
            ))

      @overload(THIS)
      def __init__(self, other: QQmlTypeLoader.Blob.PendingImport) -> None:
        """
        Notes what was given, for Qt's
        'QQmlTypeLoader::Blob::PendingImport::PendingImport(const
        QQmlTypeLoader::Blob::PendingImport &other)', which is called at the
        first use.

        Qt's own words:
        https://doc.qt.io/qt-6/qqmltypeloader-blob-pendingimport.html

        Parameters
        ----------

        other : QQmlTypeLoader.Blob.PendingImport
          Passed on as a value: Qt reads the C++
          QQmlTypeLoader::Blob::PendingImport, which stays Python's own.
        """
        #  QQmlTypeLoader::Blob::PendingImport::PendingImport(const
        #      QQmlTypeLoader::Blob::PendingImport &other)
        self._noteCreation(
            QQmlTypeLoader.Blob.PendingImport, lambda: Rituals.callFrom(
                'QtQml',
                'ritual_ZN14QQmlTypeLoader4Blob13PendingImportC1ERKS1_',
                self._valueOf(other),
            ))

      # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
      #  DOMAIN SPECIFIC  # # # # # # # # # # # # # # # # # # # # # # # # # #
      # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

      # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
      #  OPTIONAL METHODS   # # # # # # # # # # # # # # # # # # # # # # # # #
      # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

      # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
      #  REQUIRED METHODS   # # # # # # # # # # # # # # # # # # # # # # # # #
      # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

      # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
      #  PARENT METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # #
      # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

      # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
      #  PUBLIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # #
      # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    #  Class Variables
    #  The class of Qt this class stands for.
    __qt_class__ = 'QQmlTypeLoader::Blob'

    #  A C++ QQmlTypeLoader::Blob Python makes is of a Cute++ class, in which
    #  Python can take functions over. This ritual hands one over; see
    #  'CuteMixin._takeOver'.
    __take_ritual__ = 'ritual_take_QQmlTypeLoader_Blob'

    #  The functions Qt calls itself that QQmlTypeLoader::Blob is the first
    #  to declare and that cannot be handed to Python yet, each as Qt
    #  declares it. A class of a program that writes one of them anew is
    #  refused, since Qt would never call what it wrote; see
    #  'CuteMixin._refuseLeftOut'.
    __virtual_left_out__ = {
        'qmldirDataAvailable': (
            'bool QQmlTypeLoader::Blob::qmldirDataAvailable(const '
            'QQmlRefPointer<QQmlQmldirData> &, QList<QQmlError> *)',
        ),
        'scriptImported': (
            'void QQmlTypeLoader::Blob::scriptImported(const '
            'QQmlRefPointer<QQmlScriptBlob> &, const '
            'QV4::CompiledData::Location &, const QString &, const QString '
            '&)',
        ),
    }

    #  The functions Qt calls itself that QQmlTypeLoader::Blob is the first
    #  to declare. A class of a program built on it can write one anew, and
    #  Qt then calls that. For each name: the key C++ knows the function by,
    #  what it gives, and what it takes.
    __virtual_functions__ = {
        'stringAt': (
            ('_ZNK14QQmlTypeLoader4Blob8stringAtEi',
             ('address', 'text', ''),
             (
                 ('int', 'number', ''),
             )),
        ),
    }

    #  Fallback Variables

    #  Private Variables

    #  Public Variables
    #  The data members of Qt's QQmlTypeLoader::Blob, each read and written
    #  by rituals of its own. A member that is a value of a class is read in
    #  place: what reading it gives stands for the member itself, so a change
    #  made through it changes this object, as in C++. One that cannot be
    #  changed has no function writing it, and writing it is refused.
    m_cachedUnitStatus = Field()

    #  Virtual Variables

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @m_cachedUnitStatus.GET
    def _getM_cachedUnitStatus(self) -> QQmlMetaType.CachedUnitLookupError:
      """
      Reads Qt's data member 'QQmlMetaType::CachedUnitLookupError
      QQmlTypeLoader::Blob::m_cachedUnitStatus'.
      """
      #  reads the data member QQmlMetaType::CachedUnitLookupError
      #      QQmlTypeLoader::Blob::m_cachedUnitStatus
      return QQmlMetaType.CachedUnitLookupError(self.uglySide.call(
          'ritual_get_14QQmlTypeLoader4Blob18m_cachedUnitStatus',
      ))

    def imports(self) -> Optional[QQmlImports]:
      """
      Calls Qt's 'const QQmlImports *QQmlTypeLoader::Blob::imports() const'.

      Qt's own words: https://doc.qt.io/qt-6/qqmltypeloader-blob.html#imports

      Returns
      -------

      Optional[QQmlImports]
        The cute object standing for what Qt gave back. None when Qt gave
        back no object.
      """
      #  const QQmlImports *QQmlTypeLoader::Blob::imports() const
      address = self.uglySide.call(
          'ritual_ZNK14QQmlTypeLoader4Blob7importsEv',
      )
      return QQmlImports._cuteAt(address)

    @overload(int)
    def stringAt(self, a0: int) -> str:
      """
      Calls Qt's 'QString QQmlTypeLoader::Blob::stringAt(int a0) const'.

      Qt's own words:
      https://doc.qt.io/qt-6/qqmltypeloader-blob.html#stringAt

      Parameters
      ----------

      a0 : int
        Passed on as it is.

      Returns
      -------

      str
        The text Qt gave back.
      """
      #  QString QQmlTypeLoader::Blob::stringAt(int a0) const
      ritual = 'ritual_ZNK14QQmlTypeLoader4Blob8stringAtEi'
      if self.uglySide.isOurs():
        ritual = 'ritual_own_ZNK14QQmlTypeLoader4Blob8stringAtEi'
      return self.uglySide.call(ritual, a0)

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @m_cachedUnitStatus.SET
    def _setM_cachedUnitStatus(
        self,
        value: QQmlMetaType.CachedUnitLookupError,
    ) -> None:
      """
      Writes Qt's data member 'QQmlMetaType::CachedUnitLookupError
      QQmlTypeLoader::Blob::m_cachedUnitStatus'. Anything but what the member
      holds is refused with 'TypeException'.
      """
      if not isinstance(value, QQmlMetaType.CachedUnitLookupError):
        raise TypeException(
            'm_cachedUnitStatus', value, QQmlMetaType.CachedUnitLookupError)
      #  writes the data member QQmlMetaType::CachedUnitLookupError
      #      QQmlTypeLoader::Blob::m_cachedUnitStatus
      self.uglySide.call(
          'ritual_set_14QQmlTypeLoader4Blob18m_cachedUnitStatus',
          value.value,
      )

    @overload(QQmlMetaType.CachedUnitLookupError)
    def setCachedUnitStatus(
        self,
        status: QQmlMetaType.CachedUnitLookupError,
    ) -> None:
      """
      Calls Qt's 'void
      QQmlTypeLoader::Blob::setCachedUnitStatus(QQmlMetaType::
      CachedUnitLookupError status)'.

      Qt's own words:
      https://doc.qt.io/qt-6/qqmltypeloader-blob.html#setCachedUnitStatus

      Parameters
      ----------

      status : QQmlMetaType.CachedUnitLookupError
        Passed on as its number.
      """
      #  void QQmlTypeLoader::Blob::setCachedUnitStatus(QQmlMetaType::
      #      CachedUnitLookupError status)
      self.uglySide.call(
          'ritual_ZN14QQmlTypeLoader4Blob19setCachedUnitStatusEN12QQmlMetaT'
          'ype21CachedUnitLookupErrorE',
          status.value,
      )

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @overload(QUrl, QQmlDataBlob.Type, QQmlTypeLoader)
    @overload(QUrl, QQmlDataBlob.Type, NoneType)
    def __init__(
        self,
        url: QUrl,
        type: QQmlDataBlob.Type,
        loader: Optional[QQmlTypeLoader],
    ) -> None:
      """
      Notes what was given, for Qt's 'QQmlTypeLoader::Blob::Blob(const QUrl
      &url, QQmlDataBlob::Type type, QQmlTypeLoader *loader)', which is
      called at the first use.

      Qt's own words: https://doc.qt.io/qt-6/qqmltypeloader-blob.html#Blob

      Parameters
      ----------

      url : QUrl
        Passed on as a value: Qt reads the C++ QUrl, which stays Python's
        own.

      type : QQmlDataBlob.Type
        Passed on as its number.

      loader : Optional[QQmlTypeLoader]
        Passed on as the address of its C++ object. None is passed on as no
        object.
      """
      #  QQmlTypeLoader::Blob::Blob(const QUrl &url, QQmlDataBlob::Type type,
      #      QQmlTypeLoader *loader)
      self._noteCreation(QQmlTypeLoader.Blob, lambda: Rituals.callFrom(
          'QtQml',
          'ritual_ZN14QQmlTypeLoader4BlobC1ERK4QUrlN12QQmlDataBlob4TypeEPS_',
          self._valueOf(url), type.value, self._addressOf(loader),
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

    @overload(WAIT['QV4.CompiledData.Import'], QQmlImports.ImportFlags, int)
    @overload(
        WAIT['QV4.CompiledData.Import'], QQmlImports.ImportFlags, NoneType,
    )
    @overload(NoneType, QQmlImports.ImportFlags, int)
    @overload(NoneType, QQmlImports.ImportFlags, NoneType)
    def addImport(
        self,
        import_: Optional[QV4.CompiledData.Import],
        flags: QQmlImports.ImportFlags,
        errors: Optional[int],
    ) -> bool:
      """
      Calls Qt's 'bool QQmlTypeLoader::Blob::addImport(const
      QV4::CompiledData::Import *import, QQmlImports::ImportFlags a1,
      QList<QQmlError> *errors)'.

      Qt's own words:
      https://doc.qt.io/qt-6/qqmltypeloader-blob.html#addImport

      Parameters
      ----------

      import_ : Optional[QV4.CompiledData.Import]
        Passed on as the address of its C++ object. None is passed on as no
        object.

      flags : QQmlImports.ImportFlags
        Passed on as its number.

      errors : Optional[int]
        The address of a 'QList<QQmlError>', which no cute class stands for,
        as a number: an int, passed on as it is. None is passed on as no
        address.
      """
      #  bool QQmlTypeLoader::Blob::addImport(const QV4::CompiledData::Import
      #      *import, QQmlImports::ImportFlags a1, QList<QQmlError> *errors)
      return self.uglySide.call(
          'ritual_ZN14QQmlTypeLoader4Blob9addImportEPKN3QV412CompiledData6I'
          'mportE6QFlagsIN11QQmlImports10ImportFlagEEP5QListI9QQmlErrorE',
          self._addressOf(import_), flags.value, errors,
      )

    @overload(
        QList[QQmlDirParser.Import], str, QTypeRevision, int,
        QQmlImports.ImportFlags, int,
    )
    @overload(
        QList[QQmlDirParser.Import], str, QTypeRevision, int,
        QQmlImports.ImportFlags, NoneType,
    )
    def loadDependentImports(
        self,
        imports: QList[QQmlDirParser.Import],
        qualifier: str,
        version: QTypeRevision,
        precedence: int,
        flags: QQmlImports.ImportFlags,
        errors: Optional[int],
    ) -> bool:
      """
      Calls Qt's 'bool QQmlTypeLoader::Blob::loadDependentImports(const
      QList<QQmlDirParser::Import> &imports, const QString &qualifier,
      QTypeRevision version, quint8 precedence, QQmlImports::ImportFlags
      flags, QList<QQmlError> *errors)'.

      Qt's own words:
      https://doc.qt.io/qt-6/qqmltypeloader-blob.html#loadDependentImports

      Parameters
      ----------

      imports : QList[QQmlDirParser.Import]
        Passed on as a list of Qt: Qt reads the C++ list, which stays
        Python's own. A list or tuple of Python is made into one first, and
        refused when an element does not fit.

      qualifier : str
        Passed on as it is: a QString is made of it for the call.

      version : QTypeRevision
        Passed on as a value: Qt reads the C++ QTypeRevision, which stays
        Python's own.

      precedence : int
        Passed on as it is.

      flags : QQmlImports.ImportFlags
        Passed on as its number.

      errors : Optional[int]
        The address of a 'QList<QQmlError>', which no cute class stands for,
        as a number: an int, passed on as it is. None is passed on as no
        address.
      """
      #  bool QQmlTypeLoader::Blob::loadDependentImports(const
      #      QList<QQmlDirParser::Import> &imports, const QString &qualifier,
      #      QTypeRevision version, quint8 precedence,
      #      QQmlImports::ImportFlags flags, QList<QQmlError> *errors)
      return self.uglySide.call(
          'ritual_ZN14QQmlTypeLoader4Blob20loadDependentImportsERK5QListIN1'
          '3QQmlDirParser6ImportEERK7QString13QTypeRevisionh6QFlagsIN11QQml'
          'Imports10ImportFlagEEPS1_I9QQmlErrorE',
          self._valueOf(imports), qualifier, self._valueOf(version),
          precedence, flags.value, errors,
      )

    @staticmethod
    def addFileImport(*__, **_) -> Never:
      """
      Qt's 'bool QQmlTypeLoader::Blob::addFileImport(const PendingImportPtr
      &import, QList<QQmlError> *errors)': names
      'QQmlTypeLoader::Blob::PendingImportPtr', which has no cute class yet.
      """
      raise NotImplementedError(
          "'QQmlTypeLoader.Blob.addFileImport' has no cute function yet. "
          "Qt's 'bool QQmlTypeLoader::Blob::addFileImport(const "
          "PendingImportPtr &import, QList<QQmlError> *errors)': names "
          "'QQmlTypeLoader::Blob::PendingImportPtr', which has no cute "
          "class yet.")

    @staticmethod
    def addLibraryImport(*__, **_) -> Never:
      """
      Qt's 'bool QQmlTypeLoader::Blob::addLibraryImport(const
      PendingImportPtr &import, QList<QQmlError> *errors)': names
      'QQmlTypeLoader::Blob::PendingImportPtr', which has no cute class yet.
      """
      raise NotImplementedError(
          "'QQmlTypeLoader.Blob.addLibraryImport' has no cute function yet. "
          "Qt's 'bool QQmlTypeLoader::Blob::addLibraryImport(const "
          "PendingImportPtr &import, QList<QQmlError> *errors)': names "
          "'QQmlTypeLoader::Blob::PendingImportPtr', which has no cute "
          "class yet.")

    @staticmethod
    def addScriptImport(*__, **_) -> Never:
      """
      Qt's 'bool QQmlTypeLoader::Blob::addScriptImport(const PendingImportPtr
      &import)': names 'QQmlTypeLoader::Blob::PendingImportPtr', which has no
      cute class yet.
      """
      raise NotImplementedError(
          "'QQmlTypeLoader.Blob.addScriptImport' has no cute function yet. "
          "Qt's 'bool QQmlTypeLoader::Blob::addScriptImport(const "
          "PendingImportPtr &import)': names "
          "'QQmlTypeLoader::Blob::PendingImportPtr', which has no cute "
          "class yet.")

    @staticmethod
    def fetchQmldir(*__, **_) -> Never:
      """
      Qt's 'bool QQmlTypeLoader::Blob::fetchQmldir(const QUrl &url, const
      PendingImportPtr &import, int priority, QList<QQmlError> *errors)':
      names 'QQmlTypeLoader::Blob::PendingImportPtr', which has no cute class
      yet.
      """
      raise NotImplementedError(
          "'QQmlTypeLoader.Blob.fetchQmldir' has no cute function yet. Qt's "
          "'bool QQmlTypeLoader::Blob::fetchQmldir(const QUrl &url, const "
          "PendingImportPtr &import, int priority, QList<QQmlError> "
          "*errors)': names 'QQmlTypeLoader::Blob::PendingImportPtr', which "
          "has no cute class yet.")

    @staticmethod
    def handleLocalQmldirForImport(*__, **_) -> Never:
      """
      Qt's 'bool QQmlTypeLoader::Blob::handleLocalQmldirForImport(const
      PendingImportPtr &import, const QString &qmldirFilePath, const QString
      &qmldirUrl, QList<QQmlError> *errors)': names
      'QQmlTypeLoader::Blob::PendingImportPtr', which has no cute class yet.
      """
      raise NotImplementedError(
          "'QQmlTypeLoader.Blob.handleLocalQmldirForImport' has no cute "
          "function yet. Qt's 'bool "
          "QQmlTypeLoader::Blob::handleLocalQmldirForImport(const "
          "PendingImportPtr &import, const QString &qmldirFilePath, const "
          "QString &qmldirUrl, QList<QQmlError> *errors)': names "
          "'QQmlTypeLoader::Blob::PendingImportPtr', which has no cute "
          "class yet.")

    @staticmethod
    def importQmldirScripts(*__, **_) -> Never:
      """
      Qt's 'void QQmlTypeLoader::Blob::importQmldirScripts(const
      PendingImportPtr &import, const QQmlTypeLoaderQmldirContent &qmldir,
      const QUrl &qmldirUrl)': names
      'QQmlTypeLoader::Blob::PendingImportPtr', which has no cute class yet.
      """
      raise NotImplementedError(
          "'QQmlTypeLoader.Blob.importQmldirScripts' has no cute function "
          "yet. Qt's 'void QQmlTypeLoader::Blob::importQmldirScripts(const "
          "PendingImportPtr &import, const QQmlTypeLoaderQmldirContent "
          "&qmldir, const QUrl &qmldirUrl)': names "
          "'QQmlTypeLoader::Blob::PendingImportPtr', which has no cute "
          "class yet.")

    @staticmethod
    def loadImportDependencies(*__, **_) -> Never:
      """
      Qt's 'bool QQmlTypeLoader::Blob::loadImportDependencies(const
      PendingImportPtr &currentImport, const QString &qmldirUri,
      QQmlImports::ImportFlags flags, QList<QQmlError> *errors)': names
      'QQmlTypeLoader::Blob::PendingImportPtr', which has no cute class yet.
      """
      raise NotImplementedError(
          "'QQmlTypeLoader.Blob.loadImportDependencies' has no cute "
          "function yet. Qt's 'bool "
          "QQmlTypeLoader::Blob::loadImportDependencies(const "
          "PendingImportPtr &currentImport, const QString &qmldirUri, "
          "QQmlImports::ImportFlags flags, QList<QQmlError> *errors)': "
          "names 'QQmlTypeLoader::Blob::PendingImportPtr', which has no "
          "cute class yet.")

    @staticmethod
    def qmldirDataAvailable(*__, **_) -> Never:
      """
      Qt's 'bool QQmlTypeLoader::Blob::qmldirDataAvailable(const
      QQmlRefPointer<QQmlQmldirData> &a0, QList<QQmlError> *a1)': names
      'QQmlRefPointer<QQmlQmldirData>', which has no cute class yet.
      """
      raise NotImplementedError(
          "'QQmlTypeLoader.Blob.qmldirDataAvailable' has no cute function "
          "yet. Qt's 'bool QQmlTypeLoader::Blob::qmldirDataAvailable(const "
          "QQmlRefPointer<QQmlQmldirData> &a0, QList<QQmlError> *a1)': "
          "names 'QQmlRefPointer<QQmlQmldirData>', which has no cute class "
          "yet.")

    @staticmethod
    def registerPendingTypes(*__, **_) -> Never:
      """
      Qt's 'bool QQmlTypeLoader::Blob::registerPendingTypes(const
      PendingImportPtr &import)': names
      'QQmlTypeLoader::Blob::PendingImportPtr', which has no cute class yet.
      """
      raise NotImplementedError(
          "'QQmlTypeLoader.Blob.registerPendingTypes' has no cute function "
          "yet. Qt's 'bool QQmlTypeLoader::Blob::registerPendingTypes(const "
          "PendingImportPtr &import)': names "
          "'QQmlTypeLoader::Blob::PendingImportPtr', which has no cute "
          "class yet.")

    @staticmethod
    def scriptImported(*__, **_) -> Never:
      """
      Qt's 'void QQmlTypeLoader::Blob::scriptImported(const
      QQmlRefPointer<QQmlScriptBlob> &a0, const QV4::CompiledData::Location
      &a1, const QString &a2, const QString &a3)': names
      'QQmlRefPointer<QQmlScriptBlob>', which has no cute class yet.
      """
      raise NotImplementedError(
          "'QQmlTypeLoader.Blob.scriptImported' has no cute function yet. "
          "Qt's 'void QQmlTypeLoader::Blob::scriptImported(const "
          "QQmlRefPointer<QQmlScriptBlob> &a0, const "
          "QV4::CompiledData::Location &a1, const QString &a2, const "
          "QString &a3)': names 'QQmlRefPointer<QQmlScriptBlob>', which has "
          "no cute class yet.")

    @staticmethod
    def updateQmldir(*__, **_) -> Never:
      """
      Qt's 'bool QQmlTypeLoader::Blob::updateQmldir(const
      QQmlRefPointer<QQmlQmldirData> &data, const PendingImportPtr &import,
      QList<QQmlError> *errors)': names 'QQmlRefPointer<QQmlQmldirData>',
      which has no cute class yet.
      """
      raise NotImplementedError(
          "'QQmlTypeLoader.Blob.updateQmldir' has no cute function yet. "
          "Qt's 'bool QQmlTypeLoader::Blob::updateQmldir(const "
          "QQmlRefPointer<QQmlQmldirData> &data, const PendingImportPtr "
          "&import, QList<QQmlError> *errors)': names "
          "'QQmlRefPointer<QQmlQmldirData>', which has no cute class yet.")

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
    Calls Qt's 'QString QQmlTypeLoader::tr(const char *sourceText, const char
    *disambiguation, int n)'.

    Qt's own words: https://doc.qt.io/qt-6/qqmltypeloader.html#tr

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
    #  QString QQmlTypeLoader::tr(const char *sourceText, const char
    #      *disambiguation, int n)
    return Rituals.callFrom(
        'QtQml', 'ritual_ZN14QQmlTypeLoader2trEPKcS1_i',
        CuteMixin._bytesOf(sourceText), CuteMixin._bytesOf(disambiguation),
        n,
    )

  @staticmethod
  @overload(QString)
  @overload(NoneType)
  def sanitizeUNCPath(path: Optional[QString]) -> None:
    """
    Calls Qt's 'void QQmlTypeLoader::sanitizeUNCPath(QString *path)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmltypeloader.html#sanitizeUNCPath

    Parameters
    ----------

    path : Optional[QString]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QQmlTypeLoader::sanitizeUNCPath(QString *path)
    Rituals.callFrom(
        'QtQml', 'ritual_ZN14QQmlTypeLoader15sanitizeUNCPathEP7QString',
        CuteMixin._addressOf(path),
    )

  @staticmethod
  @overload(str)
  def isResource(path: str) -> bool:
    """
    Calls Qt's 'bool QQmlTypeLoader::isResource(const QString &path)'.

    Qt's own words: https://doc.qt.io/qt-6/qqmltypeloader.html#isResource

    Parameters
    ----------

    path : str
      Passed on as it is: a QString is made of it for the call.
    """
    #  bool QQmlTypeLoader::isResource(const QString &path)
    return Rituals.callFrom(
        'QtQml', 'ritual_ZN14QQmlTypeLoader10isResourceERK7QString', path,
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QQmlTypeLoader'

  #  What C++ makes a QQmlTypeLoader of, unasked, where a QQmlTypeLoader is
  #  taken: the one argument of each constructor Qt does not declare
  #  'explicit'. A call given one of these where a QQmlTypeLoader is taken
  #  makes one of it; see 'CuteSpace'.
  __implicit_from__ = ('QV4.ExecutionEngine',)

  #  Fallback Variables

  #  Private Variables

  #  Public Variables

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload(str)
  def cleanFilePath(self, path: str) -> str:
    """
    Calls Qt's 'QString QQmlTypeLoader::cleanFilePath(const QString &path)
    const'.

    Qt's own words: https://doc.qt.io/qt-6/qqmltypeloader.html#cleanFilePath

    Parameters
    ----------

    path : str
      Passed on as it is: a QString is made of it for the call.

    Returns
    -------

    str
      The text Qt gave back.
    """
    #  QString QQmlTypeLoader::cleanFilePath(const QString &path) const
    return self.uglySide.call(
        'ritual_ZNK14QQmlTypeLoader13cleanFilePathERK7QString', path,
    )

  @overload(str)
  def fileExists(self, filePath: str) -> bool:
    """
    Calls Qt's 'bool QQmlTypeLoader::fileExists(const QString &filePath)
    const'.

    Qt's own words: https://doc.qt.io/qt-6/qqmltypeloader.html#fileExists

    Parameters
    ----------

    filePath : str
      Passed on as it is: a QString is made of it for the call.
    """
    #  bool QQmlTypeLoader::fileExists(const QString &filePath) const
    return self.uglySide.call(
        'ritual_ZNK14QQmlTypeLoader10fileExistsERK7QString', filePath,
    )

  @overload(str, str)
  def fileExists(self, dirPath: str, file: str) -> bool:
    """
    Calls Qt's 'bool QQmlTypeLoader::fileExists(const QString &dirPath, const
    QString &file) const'.

    Qt's own words: https://doc.qt.io/qt-6/qqmltypeloader.html#fileExists

    Parameters
    ----------

    dirPath : str
      Passed on as it is: a QString is made of it for the call.

    file : str
      Passed on as it is: a QString is made of it for the call.
    """
    #  bool QQmlTypeLoader::fileExists(const QString &dirPath, const QString
    #      &file) const
    return self.uglySide.call(
        'ritual_ZNK14QQmlTypeLoader10fileExistsERK7QStringS2_',
        dirPath, file,
    )

  @overload(QUrl)
  def isTypeLoaded(self, url: QUrl) -> bool:
    """
    Calls Qt's 'bool QQmlTypeLoader::isTypeLoaded(const QUrl &url) const'.

    Qt's own words: https://doc.qt.io/qt-6/qqmltypeloader.html#isTypeLoaded

    Parameters
    ----------

    url : QUrl
      Passed on as a value: Qt reads the C++ QUrl, which stays Python's own.
    """
    #  bool QQmlTypeLoader::isTypeLoaded(const QUrl &url) const
    return self.uglySide.call(
        'ritual_ZNK14QQmlTypeLoader12isTypeLoadedERK4QUrl',
        self._valueOf(url),
    )

  @overload(QUrl)
  def isScriptLoaded(self, url: QUrl) -> bool:
    """
    Calls Qt's 'bool QQmlTypeLoader::isScriptLoaded(const QUrl &url) const'.

    Qt's own words: https://doc.qt.io/qt-6/qqmltypeloader.html#isScriptLoaded

    Parameters
    ----------

    url : QUrl
      Passed on as a value: Qt reads the C++ QUrl, which stays Python's own.
    """
    #  bool QQmlTypeLoader::isScriptLoaded(const QUrl &url) const
    return self.uglySide.call(
        'ritual_ZNK14QQmlTypeLoader14isScriptLoadedERK4QUrl',
        self._valueOf(url),
    )

  def urlInterceptors(self) -> QList[QQmlAbstractUrlInterceptor]:
    """
    Calls Qt's 'QList<QQmlAbstractUrlInterceptor *>
    QQmlTypeLoader::urlInterceptors() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmltypeloader.html#urlInterceptors

    Returns
    -------

    QList[QQmlAbstractUrlInterceptor]
      A new cute list around the copy Qt gave back. Python owns it.
    """
    #  QList<QQmlAbstractUrlInterceptor *> QQmlTypeLoader::urlInterceptors()
    #      const
    address = self.uglySide.call(
        'ritual_ZNK14QQmlTypeLoader15urlInterceptorsEv',
    )
    return QList[QQmlAbstractUrlInterceptor]._cuteOwning(address)

  @overload(QUrl, QQmlAbstractUrlInterceptor.DataType)
  def interceptUrl(
      self,
      url: QUrl,
      type: QQmlAbstractUrlInterceptor.DataType,
  ) -> QUrl:
    """
    Calls Qt's 'QUrl QQmlTypeLoader::interceptUrl(const QUrl &url,
    QQmlAbstractUrlInterceptor::DataType type) const'.

    Qt's own words: https://doc.qt.io/qt-6/qqmltypeloader.html#interceptUrl

    Parameters
    ----------

    url : QUrl
      Passed on as a value: Qt reads the C++ QUrl, which stays Python's own.

    type : QQmlAbstractUrlInterceptor.DataType
      Passed on as its number.

    Returns
    -------

    QUrl
      A new cute QUrl around the copy Qt gave back. Python owns it.
    """
    #  QUrl QQmlTypeLoader::interceptUrl(const QUrl &url,
    #      QQmlAbstractUrlInterceptor::DataType type) const
    address = self.uglySide.call(
        'ritual_ZNK14QQmlTypeLoader12interceptUrlERK4QUrlN26QQmlAbstractUrl'
        'Interceptor8DataTypeE',
        self._valueOf(url), type.value,
    )
    from ..QtCore import QUrl
    return QUrl._cuteOwning(address)

  def hasUrlInterceptors(self) -> bool:
    """
    Calls Qt's 'bool QQmlTypeLoader::hasUrlInterceptors() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmltypeloader.html#hasUrlInterceptors
    """
    #  bool QQmlTypeLoader::hasUrlInterceptors() const
    return self.uglySide.call(
        'ritual_ZNK14QQmlTypeLoader18hasUrlInterceptorsEv',
    )

  def profiler(self) -> Optional[QQmlProfiler]:
    """
    Calls Qt's 'QQmlProfiler *QQmlTypeLoader::profiler() const'.

    Qt's own words: https://doc.qt.io/qt-6/qqmltypeloader.html#profiler

    Returns
    -------

    Optional[QQmlProfiler]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QQmlProfiler *QQmlTypeLoader::profiler() const
    address = self.uglySide.call('ritual_ZNK14QQmlTypeLoader8profilerEv')
    from . import QQmlProfiler
    return QQmlProfiler._cuteAt(address)

  @overload()
  def importPathList(self) -> QStringList:
    """
    Calls Qt's 'QStringList QQmlTypeLoader::importPathList() const'.

    Qt's own words: https://doc.qt.io/qt-6/qqmltypeloader.html#importPathList

    Returns
    -------

    QStringList
      A new cute list around the copy Qt gave back. Python owns it.
    """
    #  QStringList QQmlTypeLoader::importPathList() const
    address = self.uglySide.call(
        'ritual_ZNK14QQmlTypeLoader14importPathListEv',
    )
    return QStringList._cuteOwning(address)

  @overload(PathType)
  def importPathList(self, type: PathType) -> QStringList:
    """
    Calls Qt's 'QStringList QQmlTypeLoader::importPathList(PathType type)
    const'.

    Qt's own words: https://doc.qt.io/qt-6/qqmltypeloader.html#importPathList

    Parameters
    ----------

    type : PathType
      Passed on as its number.

    Returns
    -------

    QStringList
      A new cute list around the copy Qt gave back. Python owns it.
    """
    #  QStringList QQmlTypeLoader::importPathList(PathType type) const
    address = self.uglySide.call(
        'ritual_ZNK14QQmlTypeLoader14importPathListENS_8PathTypeE',
        type.value,
    )
    return QStringList._cuteOwning(address)

  def pluginPathList(self) -> QStringList:
    """
    Calls Qt's 'QStringList QQmlTypeLoader::pluginPathList() const'.

    Qt's own words: https://doc.qt.io/qt-6/qqmltypeloader.html#pluginPathList

    Returns
    -------

    QStringList
      A new cute list around the copy Qt gave back. Python owns it.
    """
    #  QStringList QQmlTypeLoader::pluginPathList() const
    address = self.uglySide.call(
        'ritual_ZNK14QQmlTypeLoader14pluginPathListEv',
    )
    return QStringList._cuteOwning(address)

  @overload(str)
  def isPluginInitialized(self, plugin: str) -> bool:
    """
    Calls Qt's 'bool QQmlTypeLoader::isPluginInitialized(const QString
    &plugin) const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmltypeloader.html#isPluginInitialized

    Parameters
    ----------

    plugin : str
      Passed on as it is: a QString is made of it for the call.
    """
    #  bool QQmlTypeLoader::isPluginInitialized(const QString &plugin) const
    return self.uglySide.call(
        'ritual_ZNK14QQmlTypeLoader19isPluginInitializedERK7QString', plugin,
    )

  @overload(QObject)
  @overload(NoneType)
  def createNetworkAccessManager(
      self,
      parent: Optional[QObject],
  ) -> Optional[QNetworkAccessManager]:
    """
    Calls Qt's 'QNetworkAccessManager
    *QQmlTypeLoader::createNetworkAccessManager(QObject *parent) const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmltypeloader.html#createNetworkAccessManager

    Parameters
    ----------

    parent : Optional[QObject]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    Returns
    -------

    Optional[QNetworkAccessManager]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QNetworkAccessManager
    #      *QQmlTypeLoader::createNetworkAccessManager(QObject *parent) const
    address = self.uglySide.call(
        'ritual_ZNK14QQmlTypeLoader26createNetworkAccessManagerEP7QObject',
        self._addressOf(parent, 'QObject'),
    )
    from ..QtNetwork import QNetworkAccessManager
    return QNetworkAccessManager._cuteAt(address)

  @overload(str)
  def urlsForModule(self, module: str) -> QStringList:
    """
    Calls Qt's 'QStringList QQmlTypeLoader::urlsForModule(const QString
    &module) const'.

    Qt's own words: https://doc.qt.io/qt-6/qqmltypeloader.html#urlsForModule

    Parameters
    ----------

    module : str
      Passed on as it is: a QString is made of it for the call.

    Returns
    -------

    QStringList
      A new cute list around the copy Qt gave back. Python owns it.
    """
    #  QStringList QQmlTypeLoader::urlsForModule(const QString &module) const
    address = self.uglySide.call(
        'ritual_ZNK14QQmlTypeLoader13urlsForModuleERK7QString', module,
    )
    return QStringList._cuteOwning(address)

  def thread(self) -> Optional[QQmlTypeLoaderThread]:
    """
    Calls Qt's 'QQmlTypeLoaderThread *QQmlTypeLoader::thread() const'.

    Qt's own words: https://doc.qt.io/qt-6/qqmltypeloader.html#thread

    Returns
    -------

    Optional[QQmlTypeLoaderThread]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QQmlTypeLoaderThread *QQmlTypeLoader::thread() const
    address = self.uglySide.call('ritual_ZNK14QQmlTypeLoader6threadEv')
    from . import QQmlTypeLoaderThread
    return QQmlTypeLoaderThread._cuteAt(address)

  def engine(self) -> Optional[QV4.ExecutionEngine]:
    """
    Calls Qt's 'QV4::ExecutionEngine *QQmlTypeLoader::engine() const'.

    Qt's own words: https://doc.qt.io/qt-6/qqmltypeloader.html#engine

    Returns
    -------

    Optional[QV4.ExecutionEngine]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QV4::ExecutionEngine *QQmlTypeLoader::engine() const
    address = self.uglySide.call('ritual_ZNK14QQmlTypeLoader6engineEv')
    return QV4.ExecutionEngine._cuteAt(address)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload(str, str)
  def setQmldirContent(self, filePath: str, content: str) -> None:
    """
    Calls Qt's 'void QQmlTypeLoader::setQmldirContent(const QString
    &filePath, const QString &content)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmltypeloader.html#setQmldirContent

    Parameters
    ----------

    filePath : str
      Passed on as it is: a QString is made of it for the call.

    content : str
      Passed on as it is: a QString is made of it for the call.
    """
    #  void QQmlTypeLoader::setQmldirContent(const QString &filePath, const
    #      QString &content)
    self.uglySide.call(
        'ritual_ZN14QQmlTypeLoader16setQmldirContentERK7QStringS2_',
        filePath, content,
    )

  @overload(QQmlProfiler)
  @overload(NoneType)
  def setProfiler(self, profiler: Optional[QQmlProfiler]) -> None:
    """
    Calls Qt's 'void QQmlTypeLoader::setProfiler(QQmlProfiler *profiler)'.

    Qt's own words: https://doc.qt.io/qt-6/qqmltypeloader.html#setProfiler

    Parameters
    ----------

    profiler : Optional[QQmlProfiler]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QQmlTypeLoader::setProfiler(QQmlProfiler *profiler)
    self.uglySide.call(
        'ritual_ZN14QQmlTypeLoader11setProfilerEP12QQmlProfiler',
        self._addressOf(profiler),
    )

  @overload(QStringList)
  def setImportPathList(self, paths: QStringList) -> None:
    """
    Calls Qt's 'void QQmlTypeLoader::setImportPathList(const QStringList
    &paths)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmltypeloader.html#setImportPathList

    Parameters
    ----------

    paths : QStringList
      Passed on as a list of Qt: Qt reads the C++ list, which stays Python's
      own. A list or tuple of Python is made into one first, and refused when
      an element does not fit.
    """
    #  void QQmlTypeLoader::setImportPathList(const QStringList &paths)
    self.uglySide.call(
        'ritual_ZN14QQmlTypeLoader17setImportPathListERK5QListI7QStringE',
        self._valueOf(paths),
    )

  @overload(QStringList)
  def setPluginPathList(self, paths: QStringList) -> None:
    """
    Calls Qt's 'void QQmlTypeLoader::setPluginPathList(const QStringList
    &paths)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmltypeloader.html#setPluginPathList

    Parameters
    ----------

    paths : QStringList
      Passed on as a list of Qt: Qt reads the C++ list, which stays Python's
      own. A list or tuple of Python is made into one first, and refused when
      an element does not fit.
    """
    #  void QQmlTypeLoader::setPluginPathList(const QStringList &paths)
    self.uglySide.call(
        'ritual_ZN14QQmlTypeLoader17setPluginPathListERK5QListI7QStringE',
        self._valueOf(paths),
    )

  @overload(str)
  def setPluginInitialized(self, plugin: str) -> None:
    """
    Calls Qt's 'void QQmlTypeLoader::setPluginInitialized(const QString
    &plugin)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmltypeloader.html#setPluginInitialized

    Parameters
    ----------

    plugin : str
      Passed on as it is: a QString is made of it for the call.
    """
    #  void QQmlTypeLoader::setPluginInitialized(const QString &plugin)
    self.uglySide.call(
        'ritual_ZN14QQmlTypeLoader20setPluginInitializedERK7QString', plugin,
    )

  @overload(str)
  def setModulePluginProcessingDone(self, module: str) -> None:
    """
    Calls Qt's 'void QQmlTypeLoader::setModulePluginProcessingDone(const
    QString &module)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmltypeloader.html#setModulePluginProcessingDone

    Parameters
    ----------

    module : str
      Passed on as it is: a QString is made of it for the call.
    """
    #  void QQmlTypeLoader::setModulePluginProcessingDone(const QString
    #      &module)
    self.uglySide.call(
        'ritual_ZN14QQmlTypeLoader29setModulePluginProcessingDoneERK7QStrin'
        'g',
        module,
    )

  @overload(QQmlNetworkAccessManagerFactory)
  @overload(NoneType)
  def setNetworkAccessManagerFactory(
      self,
      factory: Optional[QQmlNetworkAccessManagerFactory],
  ) -> None:
    """
    Calls Qt's 'void QQmlTypeLoader::setNetworkAccessManagerFactory(
    QQmlNetworkAccessManagerFactory *factory)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmltypeloader.html#setNetworkAccessManagerFactory

    Parameters
    ----------

    factory : Optional[QQmlNetworkAccessManagerFactory]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QQmlTypeLoader::setNetworkAccessManagerFactory(
    #      QQmlNetworkAccessManagerFactory *factory)
    self.uglySide.call(
        'ritual_ZN14QQmlTypeLoader30setNetworkAccessManagerFactoryEP31QQmlN'
        'etworkAccessManagerFactory',
        self._addressOf(factory),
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

  @overload(WAIT['QV4.ExecutionEngine'])
  @overload(NoneType)
  def __init__(self, engine: Optional[QV4.ExecutionEngine]) -> None:
    """
    Notes what was given, for Qt's
    'QQmlTypeLoader::QQmlTypeLoader(QV4::ExecutionEngine *engine)', which is
    called at the first use.

    Qt's own words: https://doc.qt.io/qt-6/qqmltypeloader.html#QQmlTypeLoader

    Parameters
    ----------

    engine : Optional[QV4.ExecutionEngine]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  QQmlTypeLoader::QQmlTypeLoader(QV4::ExecutionEngine *engine)
    self._noteCreation(QQmlTypeLoader, lambda: Rituals.callFrom(
        'QtQml', 'ritual_ZN14QQmlTypeLoaderC1EPN3QV415ExecutionEngineE',
        self._addressOf(engine),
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

  @overload(str)
  def directoryExists(self, path: str) -> bool:
    """
    Calls Qt's 'bool QQmlTypeLoader::directoryExists(const QString &path)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmltypeloader.html#directoryExists

    Parameters
    ----------

    path : str
      Passed on as it is: a QString is made of it for the call.
    """
    #  bool QQmlTypeLoader::directoryExists(const QString &path)
    return self.uglySide.call(
        'ritual_ZN14QQmlTypeLoader15directoryExistsERK7QString', path,
    )

  @overload(str)
  def qmldirContent(self, filePath: str) -> QQmlTypeLoaderQmldirContent:
    """
    Calls Qt's 'const QQmlTypeLoaderQmldirContent
    QQmlTypeLoader::qmldirContent(const QString &filePath)'.

    Qt's own words: https://doc.qt.io/qt-6/qqmltypeloader.html#qmldirContent

    Parameters
    ----------

    filePath : str
      Passed on as it is: a QString is made of it for the call.

    Returns
    -------

    QQmlTypeLoaderQmldirContent
      A new cute QQmlTypeLoaderQmldirContent around the copy Qt gave back.
      Python owns it.
    """
    #  const QQmlTypeLoaderQmldirContent QQmlTypeLoader::qmldirContent(const
    #      QString &filePath)
    address = self.uglySide.call(
        'ritual_ZN14QQmlTypeLoader13qmldirContentERK7QString', filePath,
    )
    from . import QQmlTypeLoaderQmldirContent
    return QQmlTypeLoaderQmldirContent._cuteOwning(address)

  def clearCache(self) -> None:
    """
    Calls Qt's 'void QQmlTypeLoader::clearCache()'.

    Qt's own words: https://doc.qt.io/qt-6/qqmltypeloader.html#clearCache
    """
    #  void QQmlTypeLoader::clearCache()
    self.uglySide.call('ritual_ZN14QQmlTypeLoader10clearCacheEv')

  def trimCache(self) -> None:
    """
    Calls Qt's 'void QQmlTypeLoader::trimCache()'.

    Qt's own words: https://doc.qt.io/qt-6/qqmltypeloader.html#trimCache
    """
    #  void QQmlTypeLoader::trimCache()
    self.uglySide.call('ritual_ZN14QQmlTypeLoader9trimCacheEv')

  @overload(QUrl)
  def removeFromCache(self, url: QUrl) -> bool:
    """
    Calls Qt's 'bool QQmlTypeLoader::removeFromCache(const QUrl &url)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmltypeloader.html#removeFromCache

    Parameters
    ----------

    url : QUrl
      Passed on as a value: Qt reads the C++ QUrl, which stays Python's own.
    """
    #  bool QQmlTypeLoader::removeFromCache(const QUrl &url)
    return self.uglySide.call(
        'ritual_ZN14QQmlTypeLoader15removeFromCacheERK4QUrl',
        self._valueOf(url),
    )

  @overload(QQmlEngineExtensionInterface, str)
  @overload(QQmlEngineExtensionInterface, NoneType)
  @overload(NoneType, str)
  @overload(NoneType, NoneType)
  def initializeEngine(
      self,
      iface: Optional[QQmlEngineExtensionInterface],
      uri: Optional[str],
  ) -> None:
    """
    Calls Qt's 'void
    QQmlTypeLoader::initializeEngine(QQmlEngineExtensionInterface *a0, const
    char *a1)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmltypeloader.html#initializeEngine

    Parameters
    ----------

    iface : Optional[QQmlEngineExtensionInterface]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    uri : Optional[str]
      Passed on as the bytes of the text. None is passed on as no text.
    """
    #  void QQmlTypeLoader::initializeEngine(QQmlEngineExtensionInterface
    #      *a0, const char *a1)
    self.uglySide.call(
        'ritual_ZN14QQmlTypeLoader16initializeEngineEP28QQmlEngineExtension'
        'InterfacePKc',
        self._addressOf(iface, 'QQmlEngineExtensionInterface'),
        self._bytesOf(uri),
    )

  @overload(QQmlExtensionInterface, str)
  @overload(QQmlExtensionInterface, NoneType)
  def initializeEngine(
      self,
      iface: Optional[QQmlExtensionInterface],
      uri: Optional[str],
  ) -> None:
    """
    Calls Qt's 'void QQmlTypeLoader::initializeEngine(QQmlExtensionInterface
    *a0, const char *a1)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmltypeloader.html#initializeEngine

    Parameters
    ----------

    iface : Optional[QQmlExtensionInterface]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    uri : Optional[str]
      Passed on as the bytes of the text. None is passed on as no text.
    """
    #  void QQmlTypeLoader::initializeEngine(QQmlExtensionInterface *a0,
    #      const char *a1)
    self.uglySide.call(
        'ritual_ZN14QQmlTypeLoader16initializeEngineEP22QQmlExtensionInterf'
        'acePKc',
        self._addressOf(iface, 'QQmlExtensionInterface'), self._bytesOf(uri),
    )

  def invalidate(self) -> None:
    """
    Calls Qt's 'void QQmlTypeLoader::invalidate()'.

    Qt's own words: https://doc.qt.io/qt-6/qqmltypeloader.html#invalidate
    """
    #  void QQmlTypeLoader::invalidate()
    self.uglySide.call('ritual_ZN14QQmlTypeLoader10invalidateEv')

  @overload(QQmlAbstractUrlInterceptor)
  @overload(NoneType)
  def addUrlInterceptor(
      self,
      urlInterceptor: Optional[QQmlAbstractUrlInterceptor],
  ) -> None:
    """
    Calls Qt's 'void
    QQmlTypeLoader::addUrlInterceptor(QQmlAbstractUrlInterceptor
    *urlInterceptor)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmltypeloader.html#addUrlInterceptor

    Parameters
    ----------

    urlInterceptor : Optional[QQmlAbstractUrlInterceptor]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QQmlTypeLoader::addUrlInterceptor(QQmlAbstractUrlInterceptor
    #      *urlInterceptor)
    self.uglySide.call(
        'ritual_ZN14QQmlTypeLoader17addUrlInterceptorEP26QQmlAbstractUrlInt'
        'erceptor',
        self._addressOf(urlInterceptor),
    )

  @overload(QQmlAbstractUrlInterceptor)
  @overload(NoneType)
  def removeUrlInterceptor(
      self,
      urlInterceptor: Optional[QQmlAbstractUrlInterceptor],
  ) -> None:
    """
    Calls Qt's 'void
    QQmlTypeLoader::removeUrlInterceptor(QQmlAbstractUrlInterceptor
    *urlInterceptor)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmltypeloader.html#removeUrlInterceptor

    Parameters
    ----------

    urlInterceptor : Optional[QQmlAbstractUrlInterceptor]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QQmlTypeLoader::removeUrlInterceptor(QQmlAbstractUrlInterceptor
    #      *urlInterceptor)
    self.uglySide.call(
        'ritual_ZN14QQmlTypeLoader20removeUrlInterceptorEP26QQmlAbstractUrl'
        'Interceptor',
        self._addressOf(urlInterceptor),
    )

  @overload(str, AddPathMode)
  def addImportPath(self, dir: str, mode: AddPathMode) -> None:
    """
    Calls Qt's 'void QQmlTypeLoader::addImportPath(const QString &dir,
    AddPathMode mode)'.

    Qt's own words: https://doc.qt.io/qt-6/qqmltypeloader.html#addImportPath

    Parameters
    ----------

    dir : str
      Passed on as it is: a QString is made of it for the call.

    mode : AddPathMode
      Passed on as its number.
    """
    #  void QQmlTypeLoader::addImportPath(const QString &dir, AddPathMode
    #      mode)
    self.uglySide.call(
        'ritual_ZN14QQmlTypeLoader13addImportPathERK7QStringNS_11AddPathMod'
        'eE',
        dir, mode.value,
    )

  @overload(str, AddPathMode)
  def addPluginPath(self, path: str, mode: AddPathMode) -> None:
    """
    Calls Qt's 'void QQmlTypeLoader::addPluginPath(const QString &path,
    AddPathMode mode)'.

    Qt's own words: https://doc.qt.io/qt-6/qqmltypeloader.html#addPluginPath

    Parameters
    ----------

    path : str
      Passed on as it is: a QString is made of it for the call.

    mode : AddPathMode
      Passed on as its number.
    """
    #  void QQmlTypeLoader::addPluginPath(const QString &path, AddPathMode
    #      mode)
    self.uglySide.call(
        'ritual_ZN14QQmlTypeLoader13addPluginPathERK7QStringNS_11AddPathMod'
        'eE',
        path, mode.value,
    )

  @overload(str)
  def isModulePluginProcessingDone(self, module: str) -> bool:
    """
    Calls Qt's 'bool QQmlTypeLoader::isModulePluginProcessingDone(const
    QString &module)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmltypeloader.html#isModulePluginProcessingDone

    Parameters
    ----------

    module : str
      Passed on as it is: a QString is made of it for the call.
    """
    #  bool QQmlTypeLoader::isModulePluginProcessingDone(const QString
    #      &module)
    return self.uglySide.call(
        'ritual_ZN14QQmlTypeLoader28isModulePluginProcessingDoneERK7QString',
        module,
    )

  def writeCacheFile(self) -> bool:
    """
    Calls Qt's 'bool QQmlTypeLoader::writeCacheFile()'.

    Qt's own words: https://doc.qt.io/qt-6/qqmltypeloader.html#writeCacheFile
    """
    #  bool QQmlTypeLoader::writeCacheFile()
    return self.uglySide.call('ritual_ZN14QQmlTypeLoader14writeCacheFileEv')

  def readCacheFile(self) -> bool:
    """
    Calls Qt's 'bool QQmlTypeLoader::readCacheFile()'.

    Qt's own words: https://doc.qt.io/qt-6/qqmltypeloader.html#readCacheFile
    """
    #  bool QQmlTypeLoader::readCacheFile()
    return self.uglySide.call('ritual_ZN14QQmlTypeLoader13readCacheFileEv')

  def isDebugging(self) -> bool:
    """
    Calls Qt's 'bool QQmlTypeLoader::isDebugging()'.

    Qt's own words: https://doc.qt.io/qt-6/qqmltypeloader.html#isDebugging
    """
    #  bool QQmlTypeLoader::isDebugging()
    return self.uglySide.call('ritual_ZN14QQmlTypeLoader11isDebuggingEv')

  def startThread(self) -> None:
    """
    Calls Qt's 'void QQmlTypeLoader::startThread()'.

    Qt's own words: https://doc.qt.io/qt-6/qqmltypeloader.html#startThread
    """
    #  void QQmlTypeLoader::startThread()
    self.uglySide.call('ritual_ZN14QQmlTypeLoader11startThreadEv')

  def shutdownThread(self) -> None:
    """
    Calls Qt's 'void QQmlTypeLoader::shutdownThread()'.

    Qt's own words: https://doc.qt.io/qt-6/qqmltypeloader.html#shutdownThread
    """
    #  void QQmlTypeLoader::shutdownThread()
    self.uglySide.call('ritual_ZN14QQmlTypeLoader14shutdownThreadEv')

  def ensureThread(self) -> Optional[QQmlTypeLoaderThread]:
    """
    Calls Qt's 'QQmlTypeLoaderThread *QQmlTypeLoader::ensureThread()'.

    Qt's own words: https://doc.qt.io/qt-6/qqmltypeloader.html#ensureThread

    Returns
    -------

    Optional[QQmlTypeLoaderThread]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QQmlTypeLoaderThread *QQmlTypeLoader::ensureThread()
    address = self.uglySide.call('ritual_ZN14QQmlTypeLoader12ensureThreadEv')
    from . import QQmlTypeLoaderThread
    return QQmlTypeLoaderThread._cuteAt(address)

  @overload(QNetworkReply)
  @overload(NoneType)
  def networkReplyFinished(self, reply: Optional[QNetworkReply]) -> None:
    """
    Calls Qt's 'void QQmlTypeLoader::networkReplyFinished(QNetworkReply
    *a0)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmltypeloader.html#networkReplyFinished

    Parameters
    ----------

    reply : Optional[QNetworkReply]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QQmlTypeLoader::networkReplyFinished(QNetworkReply *a0)
    self.uglySide.call(
        'ritual_ZN14QQmlTypeLoader20networkReplyFinishedEP13QNetworkReply',
        self._addressOf(reply),
    )

  @overload(QNetworkReply, int, int)
  @overload(NoneType, int, int)
  def networkReplyProgress(
      self,
      reply: Optional[QNetworkReply],
      bytesReceived: int,
      bytesTotal: int,
  ) -> None:
    """
    Calls Qt's 'void QQmlTypeLoader::networkReplyProgress(QNetworkReply *a0,
    qint64 a1, qint64 a2)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmltypeloader.html#networkReplyProgress

    Parameters
    ----------

    reply : Optional[QNetworkReply]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    bytesReceived : int
      Passed on as it is.

    bytesTotal : int
      Passed on as it is.
    """
    #  void QQmlTypeLoader::networkReplyProgress(QNetworkReply *a0, qint64
    #      a1, qint64 a2)
    self.uglySide.call(
        'ritual_ZN14QQmlTypeLoader20networkReplyProgressEP13QNetworkReplyxx',
        self._addressOf(reply), bytesReceived, bytesTotal,
    )

  def clearQmldirInfo(self) -> None:
    """
    Calls Qt's 'void QQmlTypeLoader::clearQmldirInfo()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmltypeloader.html#clearQmldirInfo
    """
    #  void QQmlTypeLoader::clearQmldirInfo()
    self.uglySide.call('ritual_ZN14QQmlTypeLoader15clearQmldirInfoEv')

  def aotCacheMode(self) -> QQmlMetaType.CacheMode:
    """
    Calls Qt's 'QQmlMetaType::CacheMode QQmlTypeLoader::aotCacheMode()'.

    Qt's own words: https://doc.qt.io/qt-6/qqmltypeloader.html#aotCacheMode

    Returns
    -------

    QQmlMetaType.CacheMode
      The member standing for the number Qt gave back. For a number Qt gives
      no name it is the member without a name that
      'QQmlMetaType.CacheMode(number)' gives.
    """
    #  QQmlMetaType::CacheMode QQmlTypeLoader::aotCacheMode()
    return QQmlMetaType.CacheMode(self.uglySide.call(
        'ritual_ZN14QQmlTypeLoader12aotCacheModeEv',
    ))

  @staticmethod
  def addTypeReferenceChecksumsToHash(*__, **_) -> Never:
    """
    Qt's 'QQmlTypeLoader::addTypeReferenceChecksumsToHash': a template: a
    pattern and no single function.
    """
    raise NotImplementedError(
        "'QQmlTypeLoader.addTypeReferenceChecksumsToHash' has no cute "
        "function yet. Qt's "
        "'QQmlTypeLoader::addTypeReferenceChecksumsToHash': a template: a "
        "pattern and no single function.")

  @staticmethod
  def doLoad(*__, **_) -> Never:
    """
    Qt's 'QQmlTypeLoader::doLoad': a template: a pattern and no single
    function.
    """
    raise NotImplementedError(
        "'QQmlTypeLoader.doLoad' has no cute function yet. Qt's "
        "'QQmlTypeLoader::doLoad': a template: a pattern and no single "
        "function.")

  @staticmethod
  def drop(*__, **_) -> Never:
    """
    Qt's 'void QQmlTypeLoader::drop(const QQmlDataBlob::Ptr &blob)': names
    'QQmlDataBlob::Ptr', which has no cute class yet.
    """
    raise NotImplementedError(
        "'QQmlTypeLoader.drop' has no cute function yet. Qt's 'void "
        "QQmlTypeLoader::drop(const QQmlDataBlob::Ptr &blob)': names "
        "'QQmlDataBlob::Ptr', which has no cute class yet.")

  @staticmethod
  def finalizeBlob(*__, **_) -> Never:
    """
    Qt's 'QQmlTypeLoader::finalizeBlob': a template: a pattern and no single
    function.
    """
    raise NotImplementedError(
        "'QQmlTypeLoader.finalizeBlob' has no cute function yet. Qt's "
        "'QQmlTypeLoader::finalizeBlob': a template: a pattern and no "
        "single function.")

  @staticmethod
  def get(*__, **_) -> Never:
    """
    Qt's 'QQmlTypeLoader::get': a template: a pattern and no single function.
    """
    raise NotImplementedError(
        "'QQmlTypeLoader.get' has no cute function yet. Qt's "
        "'QQmlTypeLoader::get': a template: a pattern and no single "
        "function.")

  @staticmethod
  def getQmldir(*__, **_) -> Never:
    """
    Qt's 'QQmlRefPointer<QQmlQmldirData> QQmlTypeLoader::getQmldir(const QUrl
    &a0)': gives a type Python has no way to take yet.
    """
    raise NotImplementedError(
        "'QQmlTypeLoader.getQmldir' has no cute function yet. Qt's "
        "'QQmlRefPointer<QQmlQmldirData> QQmlTypeLoader::getQmldir(const "
        "QUrl &a0)': gives a type Python has no way to take yet.")

  @staticmethod
  def getScript(*__, **_) -> Never:
    """
    - Qt's 'QQmlRefPointer<QQmlScriptBlob> QQmlTypeLoader::getScript(const
      QUrl &unNormalizedUrl, Mode mode)': gives a type Python has no way to
      take yet.
    - Qt's 'QQmlRefPointer<QQmlScriptBlob> QQmlTypeLoader::getScript(const
      QUrl &unNormalizedUrl, const QUrl &relativeUrl)': gives a type Python
      has no way to take yet.
    """
    raise NotImplementedError(
        "'QQmlTypeLoader.getScript' has no cute function yet. Qt's "
        "'QQmlRefPointer<QQmlScriptBlob> QQmlTypeLoader::getScript(const "
        "QUrl &unNormalizedUrl, Mode mode)': gives a type Python has no way "
        "to take yet. Qt's 'QQmlRefPointer<QQmlScriptBlob> "
        "QQmlTypeLoader::getScript(const QUrl &unNormalizedUrl, const QUrl "
        "&relativeUrl)': gives a type Python has no way to take yet.")

  @staticmethod
  def getType(*__, **_) -> Never:
    """
    - Qt's 'QQmlRefPointer<QQmlTypeData> QQmlTypeLoader::getType(const QUrl
      &unNormalizedUrl, Mode mode)': gives a type Python has no way to take
      yet.
    - Qt's 'QQmlRefPointer<QQmlTypeData> QQmlTypeLoader::getType(const
      QByteArray &data, const QUrl &url, Mode mode)': gives a type Python has
      no way to take yet.
    """
    raise NotImplementedError(
        "'QQmlTypeLoader.getType' has no cute function yet. Qt's "
        "'QQmlRefPointer<QQmlTypeData> QQmlTypeLoader::getType(const QUrl "
        "&unNormalizedUrl, Mode mode)': gives a type Python has no way to "
        "take yet. Qt's 'QQmlRefPointer<QQmlTypeData> "
        "QQmlTypeLoader::getType(const QByteArray &data, const QUrl &url, "
        "Mode mode)': gives a type Python has no way to take yet.")

  @staticmethod
  def hashDependencies(*__, **_) -> Never:
    """
    Qt's 'QQmlTypeLoader::hashDependencies': a template: a pattern and no
    single function.
    """
    raise NotImplementedError(
        "'QQmlTypeLoader.hashDependencies' has no cute function yet. Qt's "
        "'QQmlTypeLoader::hashDependencies': a template: a pattern and no "
        "single function.")

  @staticmethod
  def injectModule(*__, **_) -> Never:
    """
    Qt's 'QQmlRefPointer<QV4::CompiledData::CompilationUnit>
    QQmlTypeLoader::injectModule(const QUrl &relativeUrl, const
    QV4::CompiledData::Unit *unit)': gives a type Python has no way to take
    yet.
    """
    raise NotImplementedError(
        "'QQmlTypeLoader.injectModule' has no cute function yet. Qt's "
        "'QQmlRefPointer<QV4::CompiledData::CompilationUnit> "
        "QQmlTypeLoader::injectModule(const QUrl &relativeUrl, const "
        "QV4::CompiledData::Unit *unit)': gives a type Python has no way to "
        "take yet.")

  @staticmethod
  def load(*__, **_) -> Never:
    """
    Qt's 'void QQmlTypeLoader::load(const QQmlDataBlob::Ptr &blob, Mode
    mode)': names 'QQmlDataBlob::Ptr', which has no cute class yet.
    """
    raise NotImplementedError(
        "'QQmlTypeLoader.load' has no cute function yet. Qt's 'void "
        "QQmlTypeLoader::load(const QQmlDataBlob::Ptr &blob, Mode mode)': "
        "names 'QQmlDataBlob::Ptr', which has no cute class yet.")

  @staticmethod
  def loadThread(*__, **_) -> Never:
    """
    Qt's 'void QQmlTypeLoader::loadThread(const QQmlDataBlob::Ptr &a0)':
    names 'QQmlDataBlob::Ptr', which has no cute class yet.
    """
    raise NotImplementedError(
        "'QQmlTypeLoader.loadThread' has no cute function yet. Qt's 'void "
        "QQmlTypeLoader::loadThread(const QQmlDataBlob::Ptr &a0)': names "
        "'QQmlDataBlob::Ptr', which has no cute class yet.")

  @staticmethod
  def loadWithCachedUnit(*__, **_) -> Never:
    """
    Qt's 'void QQmlTypeLoader::loadWithCachedUnit(const QQmlDataBlob::Ptr
    &blob, const QQmlPrivate::CachedQmlUnit *unit, Mode mode)': names
    'QQmlDataBlob::Ptr', which has no cute class yet.
    """
    raise NotImplementedError(
        "'QQmlTypeLoader.loadWithCachedUnit' has no cute function yet. Qt's "
        "'void QQmlTypeLoader::loadWithCachedUnit(const QQmlDataBlob::Ptr "
        "&blob, const QQmlPrivate::CachedQmlUnit *unit, Mode mode)': names "
        "'QQmlDataBlob::Ptr', which has no cute class yet.")

  @staticmethod
  def loadWithCachedUnitThread(*__, **_) -> Never:
    """
    Qt's 'void QQmlTypeLoader::loadWithCachedUnitThread(const
    QQmlDataBlob::Ptr &blob, const QQmlPrivate::CachedQmlUnit *unit)': names
    'QQmlDataBlob::Ptr', which has no cute class yet.
    """
    raise NotImplementedError(
        "'QQmlTypeLoader.loadWithCachedUnitThread' has no cute function "
        "yet. Qt's 'void QQmlTypeLoader::loadWithCachedUnitThread(const "
        "QQmlDataBlob::Ptr &blob, const QQmlPrivate::CachedQmlUnit *unit)': "
        "names 'QQmlDataBlob::Ptr', which has no cute class yet.")

  @staticmethod
  def loadWithStaticData(*__, **_) -> Never:
    """
    Qt's 'void QQmlTypeLoader::loadWithStaticData(const QQmlDataBlob::Ptr
    &blob, const QByteArray &data, Mode mode)': names 'QQmlDataBlob::Ptr',
    which has no cute class yet.
    """
    raise NotImplementedError(
        "'QQmlTypeLoader.loadWithStaticData' has no cute function yet. Qt's "
        "'void QQmlTypeLoader::loadWithStaticData(const QQmlDataBlob::Ptr "
        "&blob, const QByteArray &data, Mode mode)': names "
        "'QQmlDataBlob::Ptr', which has no cute class yet.")

  @staticmethod
  def loadWithStaticDataThread(*__, **_) -> Never:
    """
    Qt's 'void QQmlTypeLoader::loadWithStaticDataThread(const
    QQmlDataBlob::Ptr &a0, const QByteArray &a1)': names 'QQmlDataBlob::Ptr',
    which has no cute class yet.
    """
    raise NotImplementedError(
        "'QQmlTypeLoader.loadWithStaticDataThread' has no cute function "
        "yet. Qt's 'void QQmlTypeLoader::loadWithStaticDataThread(const "
        "QQmlDataBlob::Ptr &a0, const QByteArray &a1)': names "
        "'QQmlDataBlob::Ptr', which has no cute class yet.")

  @staticmethod
  def locateLocalQmldir(*__, **_) -> Never:
    """
    Qt's 'LocalQmldirResult
    QQmlTypeLoader::locateLocalQmldir(QQmlTypeLoader::Blob *blob, const
    QQmlTypeLoader::Blob::PendingImportPtr &import, QList<QQmlError>
    *errors)': names 'QQmlTypeLoader::Blob::PendingImportPtr', which has no
    cute class yet.
    """
    raise NotImplementedError(
        "'QQmlTypeLoader.locateLocalQmldir' has no cute function yet. Qt's "
        "'LocalQmldirResult "
        "QQmlTypeLoader::locateLocalQmldir(QQmlTypeLoader::Blob *blob, "
        "const QQmlTypeLoader::Blob::PendingImportPtr &import, "
        "QList<QQmlError> *errors)': names "
        "'QQmlTypeLoader::Blob::PendingImportPtr', which has no cute class "
        "yet.")

  @staticmethod
  def networkAccessManagerFactory(*__, **_) -> Never:
    """
    Qt's 'QQmlNetworkAccessManagerFactoryPtrConst
    QQmlTypeLoader::networkAccessManagerFactory() const': gives a type Python
    has no way to take yet.
    """
    raise NotImplementedError(
        "'QQmlTypeLoader.networkAccessManagerFactory' has no cute function "
        "yet. Qt's 'QQmlNetworkAccessManagerFactoryPtrConst "
        "QQmlTypeLoader::networkAccessManagerFactory() const': gives a type "
        "Python has no way to take yet.")

  @staticmethod
  def setCachedUnit(*__, **_) -> Never:
    """
    Qt's 'void QQmlTypeLoader::setCachedUnit(const QQmlDataBlob::Ptr &blob,
    const QQmlPrivate::CachedQmlUnit *unit)': names 'QQmlDataBlob::Ptr',
    which has no cute class yet.
    """
    raise NotImplementedError(
        "'QQmlTypeLoader.setCachedUnit' has no cute function yet. Qt's "
        "'void QQmlTypeLoader::setCachedUnit(const QQmlDataBlob::Ptr &blob, "
        "const QQmlPrivate::CachedQmlUnit *unit)': names "
        "'QQmlDataBlob::Ptr', which has no cute class yet.")

  @staticmethod
  def setData(*__, **_) -> Never:
    """
    - Qt's 'void QQmlTypeLoader::setData(const QQmlDataBlob::Ptr &a0, const
      QByteArray &a1, DataOrigin a2)': names 'QQmlDataBlob::Ptr', which has
      no cute class yet.
    - Qt's 'void QQmlTypeLoader::setData(const QQmlDataBlob::Ptr &a0, const
      QString &fileName, bool exists)': names 'QQmlDataBlob::Ptr', which has
      no cute class yet.
    - Qt's 'void QQmlTypeLoader::setData(const QQmlDataBlob::Ptr &a0, const
      QQmlDataBlob::SourceCodeData &a1)': names 'QQmlDataBlob::Ptr', which
      has no cute class yet.
    """
    raise NotImplementedError(
        "'QQmlTypeLoader.setData' has no cute function yet. Qt's 'void "
        "QQmlTypeLoader::setData(const QQmlDataBlob::Ptr &a0, const "
        "QByteArray &a1, DataOrigin a2)': names 'QQmlDataBlob::Ptr', which "
        "has no cute class yet. Qt's 'void QQmlTypeLoader::setData(const "
        "QQmlDataBlob::Ptr &a0, const QString &fileName, bool exists)': "
        "names 'QQmlDataBlob::Ptr', which has no cute class yet. Qt's 'void "
        "QQmlTypeLoader::setData(const QQmlDataBlob::Ptr &a0, const "
        "QQmlDataBlob::SourceCodeData &a1)': names 'QQmlDataBlob::Ptr', "
        "which has no cute class yet.")

  @staticmethod
  def updateTypeCacheTrimThreshold(*__, **_) -> Never:
    """
    Qt's 'void QQmlTypeLoader::updateTypeCacheTrimThreshold(const
    QQmlTypeLoaderSharedDataPtr &data)': names 'QQmlTypeLoaderSharedDataPtr',
    which has no cute class yet.
    """
    raise NotImplementedError(
        "'QQmlTypeLoader.updateTypeCacheTrimThreshold' has no cute function "
        "yet. Qt's 'void QQmlTypeLoader::updateTypeCacheTrimThreshold(const "
        "QQmlTypeLoaderSharedDataPtr &data)': names "
        "'QQmlTypeLoaderSharedDataPtr', which has no cute class yet.")
