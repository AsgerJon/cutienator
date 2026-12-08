"""
QFileInfoGatherer binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtGui/6.12.0/QtGui/private/qfileinfogatherer_p.h, Qt 6.12.0. Changes made
#  here are lost.
#
#  Qt means QFileInfoGatherer to be private: it declares the class in a
#  header it calls private. cutienator does not care. Qt hands objects of the
#  class out all the same, and a class we are handed is a class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.waitaminute import TypeException

from ..cute import CuteMixin, WAIT
from ..occult import Rituals
from ..QtCore import QObject, QStringList, QThread

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Never, Optional

  from ..QtCore import QEvent, QFileInfo, QMetaObject
  from . import QAbstractFileIconProvider, QExtendedInformation
else:
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  QAbstractFileIconProvider = WAIT['QAbstractFileIconProvider']
  QEvent = WAIT['QEvent']
  QFileInfo = WAIT['QFileInfo']

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class QFileInfoGatherer(QThread):
  """
  The cute side of Qt's QFileInfoGatherer: a plain Python object standing in
  front of one C++ QFileInfoGatherer.

  It is built on the cute 'QThread', as Qt's QFileInfoGatherer is built on
  Qt's QThread, and has everything that class has.

  What exists
  -----------

  Every function of Qt's QFileInfoGatherer that has a ritual and that Python
  can call so far, 28 names in all: 'metaObject', 'tr', 'newListOfFiles',
  'nameResolved', 'directoryLoaded', 'watchedFiles', 'watchedDirectories',
  'watchPaths', 'unwatchPaths', 'isWatching', 'setWatching', 'clear',
  'removePath', 'getInfo', 'iconProvider', 'resolveSymlinks', 'requestAbort',
  'list', 'fetchExtendedInformation', 'updateFile', 'setResolveSymlinks',
  'setIconProvider', 'driveAdded', 'driveRemoved', 'event', 'run',
  'getFileInfos', 'createWatcher'. It can be made from Python, in 1 way; see
  '__init__'. The data members of Qt's QFileInfoGatherer that Python can read
  are attributes, 3 in all: 'm_watcher', 'm_iconProvider', 'm_watching'; see
  the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'void *QFileInfoGatherer::qt_metacast(const char *a0)': one of Qt's
    own inner workings.
  - Qt's 'int QFileInfoGatherer::qt_metacall(QMetaObject::Call a0, int a1,
    void **a2)': one of Qt's own inner workings.
  - Qt's 'void QFileInfoGatherer::updates(const QString &directory, const
    QList<std::pair<QString, QFileInfo>> &updates)': names
    'QList<std::pair<QString, QFileInfo>>', which has no cute class yet.
  - Qt's 'QFileInfoGatherer::~QFileInfoGatherer()': the destructor: Python
    never removes a C++ QFileInfoGatherer.
  - Qt's 'void QFileInfoGatherer::fetch(const QFileInfo &info, QElapsedTimer
    &base, bool &firstTime, QList<std::pair<QString, QFileInfo>>
    &updatedFiles, const QString &path)': names 'QList<std::pair<QString,
    QFileInfo>>', which has no cute class yet.

  What has no ritual
  ------------------

  2 of the 36 functions Qt declares: 2 not a gap.

  What to expect
  --------------

  - The C++ QFileInfoGatherer is created at the first use, not by
    'QFileInfoGatherer(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++ QFileInfoGatherer.
  - Qt tells when it has removed the C++ QFileInfoGatherer. Every call on the
    cute object, and every use of it as an argument, then raises
    'RuntimeError', and nothing reaches C++.
  - Each name of Qt's QFileInfoGatherer that has no cute function yet,
    'fetch', 'updates', holds a function that raises 'NotImplementedError',
    and its docstring says why.
  """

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
  def tr(s: Optional[str], c: Optional[str] = None, n: int = -1) -> str:
    """
    Calls Qt's 'QString QFileInfoGatherer::tr(const char *s, const char *c,
    int n)'.

    Qt's own words: https://doc.qt.io/qt-6/qfileinfogatherer.html#tr

    Parameters
    ----------

    s : Optional[str]
      Passed on as the bytes of the text. None is passed on as no text.

    c : Optional[str]
      Passed on as the bytes of the text. None is passed on as no text. May
      be left out, as in Qt: it is then None.

    n : int
      Passed on as it is. May be left out, as in Qt: it is then -1.

    Returns
    -------

    str
      The text Qt gave back.
    """
    #  QString QFileInfoGatherer::tr(const char *s, const char *c, int n)
    return Rituals.callFrom(
        'QtGui', 'ritual_ZN17QFileInfoGatherer2trEPKcS1_i',
        CuteMixin._bytesOf(s), CuteMixin._bytesOf(c), n,
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QFileInfoGatherer'
  #  The signals Qt declares in QFileInfoGatherer, by name; 'MetaCute' makes
  #  each a 'Signal'.
  __qt_signals__ = (
      'updates', 'newListOfFiles', 'nameResolved', 'directoryLoaded',
  )

  #  A C++ QFileInfoGatherer Python makes is of a Cute++ class, in which
  #  Python can take functions over. This ritual hands one over; see
  #  'CuteMixin._takeOver'.
  __take_ritual__ = 'ritual_take_QFileInfoGatherer'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QFileInfoGatherer, each read and written by
  #  rituals of its own. A member that is a value of a class is read in
  #  place: what reading it gives stands for the member itself, so a change
  #  made through it changes this object, as in C++. One that cannot be
  #  changed has no function writing it, and writing it is refused.
  m_watcher = Field()
  m_iconProvider = Field()
  m_watching = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_watcher.GET
  def _getM_watcher(self) -> Optional[QFileSystemWatcher]:
    """
    Reads Qt's data member 'QFileSystemWatcher *
    QFileInfoGatherer::m_watcher'.
    """
    #  reads the data member QFileSystemWatcher *
    #      QFileInfoGatherer::m_watcher
    address = self.uglySide.call('ritual_get_17QFileInfoGatherer9m_watcher')
    from ..QtCore import QFileSystemWatcher
    return QFileSystemWatcher._cuteAt(address)

  @m_iconProvider.GET
  def _getM_iconProvider(self) -> Optional[QAbstractFileIconProvider]:
    """
    Reads Qt's data member 'QAbstractFileIconProvider *
    QFileInfoGatherer::m_iconProvider'.
    """
    #  reads the data member QAbstractFileIconProvider *
    #      QFileInfoGatherer::m_iconProvider
    address = self.uglySide.call(
        'ritual_get_17QFileInfoGatherer14m_iconProvider',
    )
    from . import QAbstractFileIconProvider
    return QAbstractFileIconProvider._cuteAt(address)

  @m_watching.GET
  def _getM_watching(self) -> bool:
    """
    Reads Qt's data member 'bool QFileInfoGatherer::m_watching'.
    """
    #  reads the data member bool QFileInfoGatherer::m_watching
    return self.uglySide.call('ritual_get_17QFileInfoGatherer10m_watching')

  def metaObject(self) -> Optional[QMetaObject]:
    """
    Calls Qt's 'const QMetaObject *QFileInfoGatherer::metaObject() const'.

    Qt's own words: https://doc.qt.io/qt-6/qfileinfogatherer.html#metaObject

    Returns
    -------

    Optional[QMetaObject]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  const QMetaObject *QFileInfoGatherer::metaObject() const
    address = self.uglySide.call(
        'ritual_ZNK17QFileInfoGatherer10metaObjectEv',
    )
    from ..QtCore import QMetaObject
    return QMetaObject._cuteAt(address)

  def watchedFiles(self) -> QStringList:
    """
    Calls Qt's 'QStringList QFileInfoGatherer::watchedFiles() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qfileinfogatherer.html#watchedFiles

    Returns
    -------

    QStringList
      A new cute list around the copy Qt gave back. Python owns it.
    """
    #  QStringList QFileInfoGatherer::watchedFiles() const
    address = self.uglySide.call(
        'ritual_ZNK17QFileInfoGatherer12watchedFilesEv',
    )
    return QStringList._cuteOwning(address)

  def watchedDirectories(self) -> QStringList:
    """
    Calls Qt's 'QStringList QFileInfoGatherer::watchedDirectories() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qfileinfogatherer.html#watchedDirectories

    Returns
    -------

    QStringList
      A new cute list around the copy Qt gave back. Python owns it.
    """
    #  QStringList QFileInfoGatherer::watchedDirectories() const
    address = self.uglySide.call(
        'ritual_ZNK17QFileInfoGatherer18watchedDirectoriesEv',
    )
    return QStringList._cuteOwning(address)

  def isWatching(self) -> bool:
    """
    Calls Qt's 'bool QFileInfoGatherer::isWatching() const'.

    Qt's own words: https://doc.qt.io/qt-6/qfileinfogatherer.html#isWatching
    """
    #  bool QFileInfoGatherer::isWatching() const
    return self.uglySide.call('ritual_ZNK17QFileInfoGatherer10isWatchingEv')

  @overload(QFileInfo)
  def getInfo(self, info: QFileInfo) -> QExtendedInformation:
    """
    Calls Qt's 'QExtendedInformation QFileInfoGatherer::getInfo(const
    QFileInfo &info) const'.

    Qt's own words: https://doc.qt.io/qt-6/qfileinfogatherer.html#getInfo

    Parameters
    ----------

    info : QFileInfo
      Passed on as a value: Qt reads the C++ QFileInfo, which stays Python's
      own.

    Returns
    -------

    QExtendedInformation
      A new cute QExtendedInformation around the copy Qt gave back. Python
      owns it.
    """
    #  QExtendedInformation QFileInfoGatherer::getInfo(const QFileInfo &info)
    #      const
    address = self.uglySide.call(
        'ritual_ZNK17QFileInfoGatherer7getInfoERK9QFileInfo',
        self._valueOf(info),
    )
    from . import QExtendedInformation
    return QExtendedInformation._cuteOwning(address)

  def iconProvider(self) -> Optional[QAbstractFileIconProvider]:
    """
    Calls Qt's 'QAbstractFileIconProvider *QFileInfoGatherer::iconProvider()
    const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qfileinfogatherer.html#iconProvider

    Returns
    -------

    Optional[QAbstractFileIconProvider]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QAbstractFileIconProvider *QFileInfoGatherer::iconProvider() const
    address = self.uglySide.call(
        'ritual_ZNK17QFileInfoGatherer12iconProviderEv',
    )
    from . import QAbstractFileIconProvider
    return QAbstractFileIconProvider._cuteAt(address)

  def resolveSymlinks(self) -> bool:
    """
    Calls Qt's 'bool QFileInfoGatherer::resolveSymlinks() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qfileinfogatherer.html#resolveSymlinks
    """
    #  bool QFileInfoGatherer::resolveSymlinks() const
    return self.uglySide.call(
        'ritual_ZNK17QFileInfoGatherer15resolveSymlinksEv',
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_watcher.SET
  def _setM_watcher(self, value: QFileSystemWatcher) -> None:
    """
    Writes Qt's data member 'QFileSystemWatcher *
    QFileInfoGatherer::m_watcher'. Anything but what the member holds is
    refused with 'TypeException'.
    """
    from ..QtCore import QFileSystemWatcher
    if not isinstance(value, (QFileSystemWatcher, NoneType)):
      raise TypeException('m_watcher', value, QFileSystemWatcher, NoneType)
    #  writes the data member QFileSystemWatcher *
    #      QFileInfoGatherer::m_watcher
    self.uglySide.call(
        'ritual_set_17QFileInfoGatherer9m_watcher', self._addressOf(value),
    )

  @m_iconProvider.SET
  def _setM_iconProvider(self, value: QAbstractFileIconProvider) -> None:
    """
    Writes Qt's data member 'QAbstractFileIconProvider *
    QFileInfoGatherer::m_iconProvider'. Anything but what the member holds is
    refused with 'TypeException'.
    """
    from . import QAbstractFileIconProvider
    if not isinstance(value, (QAbstractFileIconProvider, NoneType)):
      raise TypeException(
          'm_iconProvider', value, QAbstractFileIconProvider, NoneType)
    #  writes the data member QAbstractFileIconProvider *
    #      QFileInfoGatherer::m_iconProvider
    self.uglySide.call(
        'ritual_set_17QFileInfoGatherer14m_iconProvider',
        self._addressOf(value),
    )

  @m_watching.SET
  def _setM_watching(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool QFileInfoGatherer::m_watching'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('m_watching', value, bool)
    #  writes the data member bool QFileInfoGatherer::m_watching
    self.uglySide.call('ritual_set_17QFileInfoGatherer10m_watching', value)

  @overload(bool)
  def setWatching(self, v: bool) -> None:
    """
    Calls Qt's 'void QFileInfoGatherer::setWatching(bool v)'.

    Qt's own words: https://doc.qt.io/qt-6/qfileinfogatherer.html#setWatching

    Parameters
    ----------

    v : bool
      Passed on as it is.
    """
    #  void QFileInfoGatherer::setWatching(bool v)
    self.uglySide.call('ritual_ZN17QFileInfoGatherer11setWatchingEb', v)

  @overload(bool)
  def setResolveSymlinks(self, enable: bool) -> None:
    """
    Calls Qt's 'void QFileInfoGatherer::setResolveSymlinks(bool enable)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qfileinfogatherer.html#setResolveSymlinks

    Parameters
    ----------

    enable : bool
      Passed on as it is.
    """
    #  void QFileInfoGatherer::setResolveSymlinks(bool enable)
    self.uglySide.call(
        'ritual_ZN17QFileInfoGatherer18setResolveSymlinksEb', enable,
    )

  @overload(QAbstractFileIconProvider)
  @overload(NoneType)
  def setIconProvider(
      self,
      provider: Optional[QAbstractFileIconProvider],
  ) -> None:
    """
    Calls Qt's 'void
    QFileInfoGatherer::setIconProvider(QAbstractFileIconProvider *provider)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qfileinfogatherer.html#setIconProvider

    Parameters
    ----------

    provider : Optional[QAbstractFileIconProvider]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QFileInfoGatherer::setIconProvider(QAbstractFileIconProvider
    #      *provider)
    self.uglySide.call(
        'ritual_ZN17QFileInfoGatherer15setIconProviderEP25QAbstractFileIcon'
        'Provider',
        self._addressOf(provider),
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
  @overload(QObject)
  @overload(NoneType)
  def __init__(self, parent: Optional[QObject] = None) -> None:
    """
    Notes what was given, for Qt's
    'QFileInfoGatherer::QFileInfoGatherer(QObject *parent)', which is called
    at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qfileinfogatherer.html#QFileInfoGatherer

    Parameters
    ----------

    parent : Optional[QObject]
      Passed on as the address of its C++ object. None is passed on as no
      object. May be left out, as in Qt: it is then None.
    """
    #  QFileInfoGatherer::QFileInfoGatherer(QObject *parent)
    self._noteCreation(QFileInfoGatherer, lambda: Rituals.callFrom(
        'QtGui', 'ritual_ZN17QFileInfoGathererC1EP7QObject',
        self._addressOf(parent, 'QObject'),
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

  @overload(str, QStringList)
  def newListOfFiles(self, directory: str, listOfFiles: QStringList) -> None:
    """
    Calls Qt's 'void QFileInfoGatherer::newListOfFiles(const QString
    &directory, const QStringList &listOfFiles) const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qfileinfogatherer.html#newListOfFiles

    Parameters
    ----------

    directory : str
      Passed on as it is: a QString is made of it for the call.

    listOfFiles : QStringList
      Passed on as a list of Qt: Qt reads the C++ list, which stays Python's
      own. A list or tuple of Python is made into one first, and refused when
      an element does not fit.
    """
    #  void QFileInfoGatherer::newListOfFiles(const QString &directory, const
    #      QStringList &listOfFiles) const
    self.uglySide.call(
        'ritual_ZNK17QFileInfoGatherer14newListOfFilesERK7QStringRK5QListIS'
        '0_E',
        directory, self._valueOf(listOfFiles),
    )

  @overload(str, str)
  def nameResolved(self, fileName: str, resolvedName: str) -> None:
    """
    Calls Qt's 'void QFileInfoGatherer::nameResolved(const QString &fileName,
    const QString &resolvedName) const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qfileinfogatherer.html#nameResolved

    Parameters
    ----------

    fileName : str
      Passed on as it is: a QString is made of it for the call.

    resolvedName : str
      Passed on as it is: a QString is made of it for the call.
    """
    #  void QFileInfoGatherer::nameResolved(const QString &fileName, const
    #      QString &resolvedName) const
    self.uglySide.call(
        'ritual_ZNK17QFileInfoGatherer12nameResolvedERK7QStringS2_',
        fileName, resolvedName,
    )

  @overload(str)
  def directoryLoaded(self, path: str) -> None:
    """
    Calls Qt's 'void QFileInfoGatherer::directoryLoaded(const QString
    &path)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qfileinfogatherer.html#directoryLoaded

    Parameters
    ----------

    path : str
      Passed on as it is: a QString is made of it for the call.
    """
    #  void QFileInfoGatherer::directoryLoaded(const QString &path)
    self.uglySide.call(
        'ritual_ZN17QFileInfoGatherer15directoryLoadedERK7QString', path,
    )

  @overload(QStringList)
  def watchPaths(self, paths: QStringList) -> None:
    """
    Calls Qt's 'void QFileInfoGatherer::watchPaths(const QStringList
    &paths)'.

    Qt's own words: https://doc.qt.io/qt-6/qfileinfogatherer.html#watchPaths

    Parameters
    ----------

    paths : QStringList
      Passed on as a list of Qt: Qt reads the C++ list, which stays Python's
      own. A list or tuple of Python is made into one first, and refused when
      an element does not fit.
    """
    #  void QFileInfoGatherer::watchPaths(const QStringList &paths)
    self.uglySide.call(
        'ritual_ZN17QFileInfoGatherer10watchPathsERK5QListI7QStringE',
        self._valueOf(paths),
    )

  @overload(QStringList)
  def unwatchPaths(self, paths: QStringList) -> None:
    """
    Calls Qt's 'void QFileInfoGatherer::unwatchPaths(const QStringList
    &paths)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qfileinfogatherer.html#unwatchPaths

    Parameters
    ----------

    paths : QStringList
      Passed on as a list of Qt: Qt reads the C++ list, which stays Python's
      own. A list or tuple of Python is made into one first, and refused when
      an element does not fit.
    """
    #  void QFileInfoGatherer::unwatchPaths(const QStringList &paths)
    self.uglySide.call(
        'ritual_ZN17QFileInfoGatherer12unwatchPathsERK5QListI7QStringE',
        self._valueOf(paths),
    )

  def clear(self) -> None:
    """
    Calls Qt's 'void QFileInfoGatherer::clear()'.

    Qt's own words: https://doc.qt.io/qt-6/qfileinfogatherer.html#clear
    """
    #  void QFileInfoGatherer::clear()
    self.uglySide.call('ritual_ZN17QFileInfoGatherer5clearEv')

  @overload(str)
  def removePath(self, path: str) -> None:
    """
    Calls Qt's 'void QFileInfoGatherer::removePath(const QString &path)'.

    Qt's own words: https://doc.qt.io/qt-6/qfileinfogatherer.html#removePath

    Parameters
    ----------

    path : str
      Passed on as it is: a QString is made of it for the call.
    """
    #  void QFileInfoGatherer::removePath(const QString &path)
    self.uglySide.call(
        'ritual_ZN17QFileInfoGatherer10removePathERK7QString', path,
    )

  def requestAbort(self) -> None:
    """
    Calls Qt's 'void QFileInfoGatherer::requestAbort()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qfileinfogatherer.html#requestAbort
    """
    #  void QFileInfoGatherer::requestAbort()
    self.uglySide.call('ritual_ZN17QFileInfoGatherer12requestAbortEv')

  @overload(str)
  def list(self, directoryPath: str) -> None:
    """
    Calls Qt's 'void QFileInfoGatherer::list(const QString &directoryPath)'.

    Qt's own words: https://doc.qt.io/qt-6/qfileinfogatherer.html#list

    Parameters
    ----------

    directoryPath : str
      Passed on as it is: a QString is made of it for the call.
    """
    #  void QFileInfoGatherer::list(const QString &directoryPath)
    self.uglySide.call(
        'ritual_ZN17QFileInfoGatherer4listERK7QString', directoryPath,
    )

  @overload(str, QStringList)
  def fetchExtendedInformation(self, path: str, files: QStringList) -> None:
    """
    Calls Qt's 'void QFileInfoGatherer::fetchExtendedInformation(const
    QString &path, const QStringList &files)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qfileinfogatherer.html#fetchExtendedInformation

    Parameters
    ----------

    path : str
      Passed on as it is: a QString is made of it for the call.

    files : QStringList
      Passed on as a list of Qt: Qt reads the C++ list, which stays Python's
      own. A list or tuple of Python is made into one first, and refused when
      an element does not fit.
    """
    #  void QFileInfoGatherer::fetchExtendedInformation(const QString &path,
    #      const QStringList &files)
    self.uglySide.call(
        'ritual_ZN17QFileInfoGatherer24fetchExtendedInformationERK7QStringR'
        'K5QListIS0_E',
        path, self._valueOf(files),
    )

  @overload(str)
  def updateFile(self, path: str) -> None:
    """
    Calls Qt's 'void QFileInfoGatherer::updateFile(const QString &path)'.

    Qt's own words: https://doc.qt.io/qt-6/qfileinfogatherer.html#updateFile

    Parameters
    ----------

    path : str
      Passed on as it is: a QString is made of it for the call.
    """
    #  void QFileInfoGatherer::updateFile(const QString &path)
    self.uglySide.call(
        'ritual_ZN17QFileInfoGatherer10updateFileERK7QString', path,
    )

  def driveAdded(self) -> None:
    """
    Calls Qt's 'void QFileInfoGatherer::driveAdded()'.

    Qt's own words: https://doc.qt.io/qt-6/qfileinfogatherer.html#driveAdded
    """
    #  void QFileInfoGatherer::driveAdded()
    self.uglySide.call('ritual_ZN17QFileInfoGatherer10driveAddedEv')

  def driveRemoved(self) -> None:
    """
    Calls Qt's 'void QFileInfoGatherer::driveRemoved()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qfileinfogatherer.html#driveRemoved
    """
    #  void QFileInfoGatherer::driveRemoved()
    self.uglySide.call('ritual_ZN17QFileInfoGatherer12driveRemovedEv')

  @overload(QEvent)
  @overload(NoneType)
  def event(self, event: Optional[QEvent]) -> bool:
    """
    Calls Qt's 'bool QFileInfoGatherer::event(QEvent *event)'.

    Qt's own words: https://doc.qt.io/qt-6/qfileinfogatherer.html#event

    Parameters
    ----------

    event : Optional[QEvent]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  bool QFileInfoGatherer::event(QEvent *event)
    ritual = 'ritual_ZN17QFileInfoGatherer5eventEP6QEvent'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZN17QFileInfoGatherer5eventEP6QEvent'
    return self.uglySide.call(ritual, self._addressOf(event))

  def run(self) -> None:
    """
    Calls Qt's 'void QFileInfoGatherer::run()'.

    Qt's own words: https://doc.qt.io/qt-6/qfileinfogatherer.html#run
    """
    #  void QFileInfoGatherer::run()
    ritual = 'ritual_ZN17QFileInfoGatherer3runEv'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZN17QFileInfoGatherer3runEv'
    self.uglySide.call(ritual)

  @overload(str, QStringList)
  def getFileInfos(self, path: str, files: QStringList) -> None:
    """
    Calls Qt's 'void QFileInfoGatherer::getFileInfos(const QString &path,
    const QStringList &files)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qfileinfogatherer.html#getFileInfos

    Parameters
    ----------

    path : str
      Passed on as it is: a QString is made of it for the call.

    files : QStringList
      Passed on as a list of Qt: Qt reads the C++ list, which stays Python's
      own. A list or tuple of Python is made into one first, and refused when
      an element does not fit.
    """
    #  void QFileInfoGatherer::getFileInfos(const QString &path, const
    #      QStringList &files)
    self.uglySide.call(
        'ritual_ZN17QFileInfoGatherer12getFileInfosERK7QStringRK5QListIS0_E',
        path, self._valueOf(files),
    )

  def createWatcher(self) -> None:
    """
    Calls Qt's 'void QFileInfoGatherer::createWatcher()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qfileinfogatherer.html#createWatcher
    """
    #  void QFileInfoGatherer::createWatcher()
    self.uglySide.call('ritual_ZN17QFileInfoGatherer13createWatcherEv')

  @staticmethod
  def fetch(*__, **_) -> Never:
    """
    Qt's 'void QFileInfoGatherer::fetch(const QFileInfo &info, QElapsedTimer
    &base, bool &firstTime, QList<std::pair<QString, QFileInfo>>
    &updatedFiles, const QString &path)': names 'QList<std::pair<QString,
    QFileInfo>>', which has no cute class yet.
    """
    raise NotImplementedError(
        "'QFileInfoGatherer.fetch' has no cute function yet. Qt's 'void "
        "QFileInfoGatherer::fetch(const QFileInfo &info, QElapsedTimer "
        "&base, bool &firstTime, QList<std::pair<QString, QFileInfo>> "
        "&updatedFiles, const QString &path)': names "
        "'QList<std::pair<QString, QFileInfo>>', which has no cute class "
        "yet.")

  @staticmethod
  def updates(*__, **_) -> Never:
    """
    Qt's 'void QFileInfoGatherer::updates(const QString &directory, const
    QList<std::pair<QString, QFileInfo>> &updates)': names
    'QList<std::pair<QString, QFileInfo>>', which has no cute class yet.
    """
    raise NotImplementedError(
        "'QFileInfoGatherer.updates' has no cute function yet. Qt's 'void "
        "QFileInfoGatherer::updates(const QString &directory, const "
        "QList<std::pair<QString, QFileInfo>> &updates)': names "
        "'QList<std::pair<QString, QFileInfo>>', which has no cute class "
        "yet.")
