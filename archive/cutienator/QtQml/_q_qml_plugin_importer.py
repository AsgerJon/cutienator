"""
QQmlPluginImporter binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtQml/6.12.0/QtQml/private/qqmlpluginimporter_p.h, Qt 6.12.0. Changes made
#  here are lost.
#
#  Qt means QQmlPluginImporter to be private: it declares the class in a
#  header it calls private. cutienator does not care. Qt hands objects of the
#  class out all the same, and a class we are handed is a class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.waitaminute import TypeException

from ..cute import CuteMixin, MetaCute, WAIT
from ..occult import Rituals

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Never, Optional

  from ..QtCore import QObject, QTypeRevision
  from . import QQmlTypeLoader, QQmlTypeLoaderQmldirContent
else:
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  QObject = WAIT['QObject']
  QQmlTypeLoader = WAIT['QQmlTypeLoader']
  QQmlTypeLoaderQmldirContent = WAIT['QQmlTypeLoaderQmldirContent']
  QTypeRevision = WAIT['QTypeRevision']

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class QQmlPluginImporter(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's QQmlPluginImporter: a plain Python object standing in
  front of one C++ QQmlPluginImporter.

  What exists
  -----------

  Every function of Qt's QQmlPluginImporter that has a ritual and that Python
  can call so far, 3 names in all: 'truncateToDirectory', 'resolvePlugin',
  'finalizePlugin'. It can be made from Python, in 1 way; see '__init__'. The
  data members of Qt's QQmlPluginImporter that Python can read are
  attributes, 6 in all: 'uri', 'qmldirPath', 'qmldir', 'typeLoader',
  'errors', 'version'; see the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QQmlPluginImporter::~QQmlPluginImporter()': the destructor: Python
    never removes a C++ QQmlPluginImporter.
  - Qt's 'writes the data member QList<QQmlError> *
    QQmlPluginImporter::errors': a data member of a type Python has no way to
    hand over yet.

  What has no ritual
  ------------------

  9 of the 14 functions Qt declares: 4 forbidden; 4 Qt's library has no name
  for it, and its code in Qt's source does not compile apart from its file; 1
  leans on 'QQmlPluginImporter.

  What to expect
  --------------

  - The C++ QQmlPluginImporter is created at the first use, not by
    'QQmlPluginImporter(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++ QQmlPluginImporter.
  - Each name of Qt's QQmlPluginImporter that has no cute function yet,
    'importDynamicPlugin', 'importPlugins', 'importStaticPlugin', 'plugins',
    'removePlugin', holds a function that raises 'NotImplementedError', and
    its docstring says why.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @staticmethod
  @overload(str)
  def truncateToDirectory(qmldirFilePath: str) -> str:
    """
    Calls Qt's 'QString QQmlPluginImporter::truncateToDirectory(const QString
    &qmldirFilePath)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmlpluginimporter.html#truncateToDirectory

    Parameters
    ----------

    qmldirFilePath : str
      Passed on as it is: a QString is made of it for the call.

    Returns
    -------

    str
      The text Qt gave back.
    """
    #  QString QQmlPluginImporter::truncateToDirectory(const QString
    #      &qmldirFilePath)
    return Rituals.callFrom(
        'QtQml',
        'ritual_ZN18QQmlPluginImporter19truncateToDirectoryERK7QString',
        qmldirFilePath,
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QQmlPluginImporter'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QQmlPluginImporter, each read and written by
  #  rituals of its own. A member that is a value of a class is read in
  #  place: what reading it gives stands for the member itself, so a change
  #  made through it changes this object, as in C++. One that cannot be
  #  changed has no function writing it, and writing it is refused.
  uri = Field()
  qmldirPath = Field()
  qmldir = Field()
  typeLoader = Field()
  errors = Field()
  version = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @uri.GET
  def _getUri(self) -> str:
    """
    Reads Qt's data member 'QString QQmlPluginImporter::uri'.
    """
    #  reads the data member const QString QQmlPluginImporter::uri
    return self.uglySide.call('ritual_get_18QQmlPluginImporter3uri')

  @qmldirPath.GET
  def _getQmldirPath(self) -> str:
    """
    Reads Qt's data member 'QString QQmlPluginImporter::qmldirPath'.
    """
    #  reads the data member const QString QQmlPluginImporter::qmldirPath
    return self.uglySide.call('ritual_get_18QQmlPluginImporter10qmldirPath')

  @qmldir.GET
  def _getQmldir(self) -> Optional[QQmlTypeLoaderQmldirContent]:
    """
    Reads Qt's data member 'const QQmlTypeLoaderQmldirContent *
    QQmlPluginImporter::qmldir'.
    """
    #  reads the data member const QQmlTypeLoaderQmldirContent *
    #      QQmlPluginImporter::qmldir
    address = self.uglySide.call('ritual_get_18QQmlPluginImporter6qmldir')
    from . import QQmlTypeLoaderQmldirContent
    return QQmlTypeLoaderQmldirContent._cuteAt(address)

  @typeLoader.GET
  def _getTypeLoader(self) -> Optional[QQmlTypeLoader]:
    """
    Reads Qt's data member 'QQmlTypeLoader * QQmlPluginImporter::typeLoader'.
    """
    #  reads the data member QQmlTypeLoader * QQmlPluginImporter::typeLoader
    address = self.uglySide.call(
        'ritual_get_18QQmlPluginImporter10typeLoader',
    )
    from . import QQmlTypeLoader
    return QQmlTypeLoader._cuteAt(address)

  @errors.GET
  def _getErrors(self) -> Optional[int]:
    """
    Reads Qt's data member 'QList<QQmlError> * QQmlPluginImporter::errors'.
    """
    #  reads the data member QList<QQmlError> * QQmlPluginImporter::errors
    return self.uglySide.call('ritual_get_18QQmlPluginImporter6errors')

  @version.GET
  def _getVersion(self) -> QTypeRevision:
    """
    Reads Qt's data member 'QTypeRevision QQmlPluginImporter::version'.
    """
    #  reads the data member const QTypeRevision QQmlPluginImporter::version
    address = self.uglySide.call('ritual_get_18QQmlPluginImporter7version')
    from ..QtCore import QTypeRevision
    return QTypeRevision._cuteOwning(address)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @qmldir.SET
  def _setQmldir(self, value: QQmlTypeLoaderQmldirContent) -> None:
    """
    Writes Qt's data member 'const QQmlTypeLoaderQmldirContent *
    QQmlPluginImporter::qmldir'. Anything but what the member holds is
    refused with 'TypeException'.
    """
    from . import QQmlTypeLoaderQmldirContent
    if not isinstance(value, (QQmlTypeLoaderQmldirContent, NoneType)):
      raise TypeException(
          'qmldir', value, QQmlTypeLoaderQmldirContent, NoneType)
    #  writes the data member const QQmlTypeLoaderQmldirContent *
    #      QQmlPluginImporter::qmldir
    self.uglySide.call(
        'ritual_set_18QQmlPluginImporter6qmldir', self._addressOf(value),
    )

  @typeLoader.SET
  def _setTypeLoader(self, value: QQmlTypeLoader) -> None:
    """
    Writes Qt's data member 'QQmlTypeLoader *
    QQmlPluginImporter::typeLoader'. Anything but what the member holds is
    refused with 'TypeException'.
    """
    from . import QQmlTypeLoader
    if not isinstance(value, (QQmlTypeLoader, NoneType)):
      raise TypeException('typeLoader', value, QQmlTypeLoader, NoneType)
    #  writes the data member QQmlTypeLoader * QQmlPluginImporter::typeLoader
    self.uglySide.call(
        'ritual_set_18QQmlPluginImporter10typeLoader',
        self._addressOf(value),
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

  @overload(
      str, QTypeRevision, QQmlTypeLoaderQmldirContent, QQmlTypeLoader, int,
  )
  @overload(
      str, QTypeRevision, QQmlTypeLoaderQmldirContent, QQmlTypeLoader,
      NoneType,
  )
  @overload(str, QTypeRevision, QQmlTypeLoaderQmldirContent, NoneType, int)
  @overload(
      str, QTypeRevision, QQmlTypeLoaderQmldirContent, NoneType, NoneType,
  )
  @overload(str, QTypeRevision, NoneType, QQmlTypeLoader, int)
  @overload(str, QTypeRevision, NoneType, QQmlTypeLoader, NoneType)
  @overload(str, QTypeRevision, NoneType, NoneType, int)
  @overload(str, QTypeRevision, NoneType, NoneType, NoneType)
  def __init__(
      self,
      uri: str,
      version: QTypeRevision,
      qmldir: Optional[QQmlTypeLoaderQmldirContent],
      typeLoader: Optional[QQmlTypeLoader],
      errors: Optional[int],
  ) -> None:
    """
    Notes what was given, for Qt's
    'QQmlPluginImporter::QQmlPluginImporter(const QString &uri, QTypeRevision
    version, const QQmlTypeLoaderQmldirContent *qmldir, QQmlTypeLoader
    *typeLoader, QList<QQmlError> *errors)', which is called at the first
    use.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmlpluginimporter.html#QQmlPluginImporter

    Parameters
    ----------

    uri : str
      Passed on as it is: a QString is made of it for the call.

    version : QTypeRevision
      Passed on as a value: Qt reads the C++ QTypeRevision, which stays
      Python's own.

    qmldir : Optional[QQmlTypeLoaderQmldirContent]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    typeLoader : Optional[QQmlTypeLoader]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    errors : Optional[int]
      The address of a 'QList<QQmlError>', which no cute class stands for, as
      a number: an int, passed on as it is. None is passed on as no address.
    """
    #  QQmlPluginImporter::QQmlPluginImporter(const QString &uri,
    #      QTypeRevision version, const QQmlTypeLoaderQmldirContent *qmldir,
    #      QQmlTypeLoader *typeLoader, QList<QQmlError> *errors)
    self._noteCreation(QQmlPluginImporter, lambda: Rituals.callFrom(
        'QtQml',
        'ritual_ZN18QQmlPluginImporterC1ERK7QString13QTypeRevisionPK27QQmlT'
        'ypeLoaderQmldirContentP14QQmlTypeLoaderP5QListI9QQmlErrorE',
        uri, self._valueOf(version), self._addressOf(qmldir),
        self._addressOf(typeLoader), errors,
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

  @overload(str, str)
  def resolvePlugin(self, qmldirPluginPath: str, baseName: str) -> str:
    """
    Calls Qt's 'QString QQmlPluginImporter::resolvePlugin(const QString
    &qmldirPluginPath, const QString &baseName)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmlpluginimporter.html#resolvePlugin

    Parameters
    ----------

    qmldirPluginPath : str
      Passed on as it is: a QString is made of it for the call.

    baseName : str
      Passed on as it is: a QString is made of it for the call.

    Returns
    -------

    str
      The text Qt gave back.
    """
    #  QString QQmlPluginImporter::resolvePlugin(const QString
    #      &qmldirPluginPath, const QString &baseName)
    return self.uglySide.call(
        'ritual_ZN18QQmlPluginImporter13resolvePluginERK7QStringS2_',
        qmldirPluginPath, baseName,
    )

  @overload(QObject, str)
  @overload(NoneType, str)
  def finalizePlugin(self, instance: Optional[QObject], path: str) -> None:
    """
    Calls Qt's 'void QQmlPluginImporter::finalizePlugin(QObject *instance,
    const QString &path)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmlpluginimporter.html#finalizePlugin

    Parameters
    ----------

    instance : Optional[QObject]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    path : str
      Passed on as it is: a QString is made of it for the call.
    """
    #  void QQmlPluginImporter::finalizePlugin(QObject *instance, const
    #      QString &path)
    self.uglySide.call(
        'ritual_ZN18QQmlPluginImporter14finalizePluginEP7QObjectRK7QString',
        self._addressOf(instance, 'QObject'), path,
    )

  @staticmethod
  def importDynamicPlugin(*__, **_) -> Never:
    """
    Qt's 'QTypeRevision QQmlPluginImporter::importDynamicPlugin(const QString
    &filePath, const QString &pluginId, bool optional)': Qt's library has no
    name for it, and its code in Qt's source does not compile apart from its
    file: use of undeclared identifier 'qmlPluginsById'.
    """
    raise NotImplementedError(
        "'QQmlPluginImporter.importDynamicPlugin' has no cute function yet. "
        "Qt's 'QTypeRevision QQmlPluginImporter::importDynamicPlugin(const "
        "QString &filePath, const QString &pluginId, bool optional)': Qt's "
        "library has no name for it, and its code in Qt's source does not "
        "compile apart from its file: use of undeclared identifier "
        "'qmlPluginsById'.")

  @staticmethod
  def importPlugins(*__, **_) -> Never:
    """
    Qt's 'QTypeRevision QQmlPluginImporter::importPlugins()': leans on
    'QQmlPluginImporter::importStaticPlugin(QObject*, QString const&)', which
    Qt's source does not mark for use from outside Qt and has no code for
    that could be taken.
    """
    raise NotImplementedError(
        "'QQmlPluginImporter.importPlugins' has no cute function yet. Qt's "
        "'QTypeRevision QQmlPluginImporter::importPlugins()': leans on "
        "'QQmlPluginImporter::importStaticPlugin(QObject*, QString "
        "const&)', which Qt's source does not mark for use from outside Qt "
        "and has no code for that could be taken.")

  @staticmethod
  def importStaticPlugin(*__, **_) -> Never:
    """
    Qt's 'QTypeRevision QQmlPluginImporter::importStaticPlugin(QObject
    *instance, const QString &pluginId)': Qt's library has no name for it,
    and its code in Qt's source does not compile apart from its file: use of
    undeclared identifier 'qmlPluginsById'.
    """
    raise NotImplementedError(
        "'QQmlPluginImporter.importStaticPlugin' has no cute function yet. "
        "Qt's 'QTypeRevision QQmlPluginImporter::importStaticPlugin(QObject "
        "*instance, const QString &pluginId)': Qt's library has no name for "
        "it, and its code in Qt's source does not compile apart from its "
        "file: use of undeclared identifier 'qmlPluginsById'.")

  @staticmethod
  def plugins(*__, **_) -> Never:
    """
    Qt's 'QStringList QQmlPluginImporter::plugins()': Qt's library has no
    name for it, and its code in Qt's source does not compile apart from its
    file: use of undeclared identifier 'qmlPluginsById'.
    """
    raise NotImplementedError(
        "'QQmlPluginImporter.plugins' has no cute function yet. Qt's "
        "'QStringList QQmlPluginImporter::plugins()': Qt's library has no "
        "name for it, and its code in Qt's source does not compile apart "
        "from its file: use of undeclared identifier 'qmlPluginsById'.")

  @staticmethod
  def removePlugin(*__, **_) -> Never:
    """
    Qt's 'bool QQmlPluginImporter::removePlugin(const QString &pluginId)':
    Qt's library has no name for it, and its code in Qt's source does not
    compile apart from its file: use of undeclared identifier
    'qmlPluginsById'.
    """
    raise NotImplementedError(
        "'QQmlPluginImporter.removePlugin' has no cute function yet. Qt's "
        "'bool QQmlPluginImporter::removePlugin(const QString &pluginId)': "
        "Qt's library has no name for it, and its code in Qt's source does "
        "not compile apart from its file: use of undeclared identifier "
        "'qmlPluginsById'.")
