"""
QPluginLoader binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtCore/qpluginloader.h, Qt 6.12.0. Changes made here are lost.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.waitaminute import TypeException

from ..cute import CuteMixin
from ..occult import Rituals
from . import QLibrary, QList, QObject

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Optional

  from . import QJsonObject, QMetaObject, QStaticPlugin

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class QPluginLoader(QObject):
  """
  The cute side of Qt's QPluginLoader: a plain Python object standing in
  front of one C++ QPluginLoader.

  It is built on the cute 'QObject', as Qt's QPluginLoader is built on Qt's
  QObject, and has everything that class has.

  What exists
  -----------

  Every function of Qt's QPluginLoader that has a ritual and that Python can
  call so far, 14 names in all: 'metaObject', 'tr', 'instance', 'metaData',
  'staticInstances', 'staticPlugins', 'load', 'unload', 'isLoaded',
  'setFileName', 'fileName', 'errorString', 'setLoadHints', 'loadHints'. It
  can be made from Python, in 2 ways; see '__init__'. The data members of
  Qt's QPluginLoader that Python can read are attributes, 2 in all: 'd',
  'did_load'; see the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'void *QPluginLoader::qt_metacast(const char *a0)': one of Qt's own
    inner workings.
  - Qt's 'int QPluginLoader::qt_metacall(QMetaObject::Call a0, int a1, void
    **a2)': one of Qt's own inner workings.
  - Qt's 'QPluginLoader::~QPluginLoader()': the destructor: Python never
    removes a C++ QPluginLoader.

  What has no ritual
  ------------------

  4 of the 23 functions Qt declares: 2 not a gap; 2 forbidden.

  What to expect
  --------------

  - The C++ QPluginLoader is created at the first use, not by
    'QPluginLoader(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++ QPluginLoader.
  - Qt tells when it has removed the C++ QPluginLoader. Every call on the
    cute object, and every use of it as an argument, then raises
    'RuntimeError', and nothing reaches C++.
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
    Calls Qt's 'QString QPluginLoader::tr(const char *s, const char *c, int
    n)'.

    Qt's own words: https://doc.qt.io/qt-6/qpluginloader.html#tr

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
    #  QString QPluginLoader::tr(const char *s, const char *c, int n)
    return Rituals.callFrom(
        'QtCore', 'ritual_ZN13QPluginLoader2trEPKcS1_i',
        CuteMixin._bytesOf(s), CuteMixin._bytesOf(c), n,
    )

  @staticmethod
  def staticInstances() -> QList[QObject]:
    """
    Calls Qt's 'QObjectList QPluginLoader::staticInstances()'.

    Qt's own words: https://doc.qt.io/qt-6/qpluginloader.html#staticInstances

    Returns
    -------

    QList[QObject]
      A new cute list around the copy Qt gave back. Python owns it.
    """
    #  QObjectList QPluginLoader::staticInstances()
    address = Rituals.callFrom(
        'QtCore', 'ritual_ZN13QPluginLoader15staticInstancesEv',
    )
    return QList[QObject]._cuteOwning(address)

  @staticmethod
  def staticPlugins() -> QList[QStaticPlugin]:
    """
    Calls Qt's 'QList<QStaticPlugin> QPluginLoader::staticPlugins()'.

    Qt's own words: https://doc.qt.io/qt-6/qpluginloader.html#staticPlugins

    Returns
    -------

    QList[QStaticPlugin]
      A new cute list around the copy Qt gave back. Python owns it.
    """
    #  QList<QStaticPlugin> QPluginLoader::staticPlugins()
    address = Rituals.callFrom(
        'QtCore', 'ritual_ZN13QPluginLoader13staticPluginsEv',
    )
    from . import QStaticPlugin
    return QList[QStaticPlugin]._cuteOwning(address)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QPluginLoader'

  #  A C++ QPluginLoader Python makes is of a Cute++ class, in which Python
  #  can take functions over. This ritual hands one over; see
  #  'CuteMixin._takeOver'.
  __take_ritual__ = 'ritual_take_QPluginLoader'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QPluginLoader, each read and written by rituals
  #  of its own. A member that is a value of a class is read in place: what
  #  reading it gives stands for the member itself, so a change made through
  #  it changes this object, as in C++. One that cannot be changed has no
  #  function writing it, and writing it is refused.
  d = Field()
  did_load = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @d.GET
  def _getD(self) -> Optional[QLibraryPrivate]:
    """
    Reads Qt's data member 'QLibraryPrivate * QPluginLoader::d'.
    """
    #  reads the data member QLibraryPrivate * QPluginLoader::d
    address = self.uglySide.call('ritual_get_13QPluginLoader1d')
    from . import QLibraryPrivate
    return QLibraryPrivate._cuteAt(address)

  @did_load.GET
  def _getDid_load(self) -> bool:
    """
    Reads Qt's data member 'bool QPluginLoader::did_load'.
    """
    #  reads the data member bool QPluginLoader::did_load
    return self.uglySide.call('ritual_get_13QPluginLoader8did_load')

  def metaObject(self) -> Optional[QMetaObject]:
    """
    Calls Qt's 'const QMetaObject *QPluginLoader::metaObject() const'.

    Qt's own words: https://doc.qt.io/qt-6/qpluginloader.html#metaObject

    Returns
    -------

    Optional[QMetaObject]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  const QMetaObject *QPluginLoader::metaObject() const
    address = self.uglySide.call('ritual_ZNK13QPluginLoader10metaObjectEv')
    from . import QMetaObject
    return QMetaObject._cuteAt(address)

  def metaData(self) -> QJsonObject:
    """
    Calls Qt's 'QJsonObject QPluginLoader::metaData() const'.

    Qt's own words: https://doc.qt.io/qt-6/qpluginloader.html#metaData

    Returns
    -------

    QJsonObject
      A new cute QJsonObject around the copy Qt gave back. Python owns it.
    """
    #  QJsonObject QPluginLoader::metaData() const
    address = self.uglySide.call('ritual_ZNK13QPluginLoader8metaDataEv')
    from . import QJsonObject
    return QJsonObject._cuteOwning(address)

  def isLoaded(self) -> bool:
    """
    Calls Qt's 'bool QPluginLoader::isLoaded() const'.

    Qt's own words: https://doc.qt.io/qt-6/qpluginloader.html#isLoaded
    """
    #  bool QPluginLoader::isLoaded() const
    return self.uglySide.call('ritual_ZNK13QPluginLoader8isLoadedEv')

  def fileName(self) -> str:
    """
    Calls Qt's 'QString QPluginLoader::fileName() const'.

    Qt's own words: https://doc.qt.io/qt-6/qpluginloader.html#fileName

    Returns
    -------

    str
      The text Qt gave back.
    """
    #  QString QPluginLoader::fileName() const
    return self.uglySide.call('ritual_ZNK13QPluginLoader8fileNameEv')

  def errorString(self) -> str:
    """
    Calls Qt's 'QString QPluginLoader::errorString() const'.

    Qt's own words: https://doc.qt.io/qt-6/qpluginloader.html#errorString

    Returns
    -------

    str
      The text Qt gave back.
    """
    #  QString QPluginLoader::errorString() const
    return self.uglySide.call('ritual_ZNK13QPluginLoader11errorStringEv')

  def loadHints(self) -> QLibrary.LoadHints:
    """
    Calls Qt's 'QLibrary::LoadHints QPluginLoader::loadHints() const'.

    Qt's own words: https://doc.qt.io/qt-6/qpluginloader.html#loadHints

    Returns
    -------

    QLibrary.LoadHints
      The value standing for the combination Qt gave back.
    """
    #  QLibrary::LoadHints QPluginLoader::loadHints() const
    return QLibrary.LoadHints(self.uglySide.call(
        'ritual_ZNK13QPluginLoader9loadHintsEv',
    ))

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @d.SET
  def _setD(self, value: QLibraryPrivate) -> None:
    """
    Writes Qt's data member 'QLibraryPrivate * QPluginLoader::d'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    from . import QLibraryPrivate
    if not isinstance(value, (QLibraryPrivate, NoneType)):
      raise TypeException('d', value, QLibraryPrivate, NoneType)
    #  writes the data member QLibraryPrivate * QPluginLoader::d
    self.uglySide.call(
        'ritual_set_13QPluginLoader1d', self._addressOf(value),
    )

  @did_load.SET
  def _setDid_load(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool QPluginLoader::did_load'. Anything but what
    the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('did_load', value, bool)
    #  writes the data member bool QPluginLoader::did_load
    self.uglySide.call('ritual_set_13QPluginLoader8did_load', value)

  @overload(str)
  def setFileName(self, fileName: str) -> None:
    """
    Calls Qt's 'void QPluginLoader::setFileName(const QString &fileName)'.

    Qt's own words: https://doc.qt.io/qt-6/qpluginloader.html#setFileName

    Parameters
    ----------

    fileName : str
      Passed on as it is: a QString is made of it for the call.
    """
    #  void QPluginLoader::setFileName(const QString &fileName)
    self.uglySide.call(
        'ritual_ZN13QPluginLoader11setFileNameERK7QString', fileName,
    )

  @overload(QLibrary.LoadHints)
  def setLoadHints(self, loadHints: QLibrary.LoadHints) -> None:
    """
    Calls Qt's 'void QPluginLoader::setLoadHints(QLibrary::LoadHints
    loadHints)'.

    Qt's own words: https://doc.qt.io/qt-6/qpluginloader.html#setLoadHints

    Parameters
    ----------

    loadHints : QLibrary.LoadHints
      Passed on as its number.
    """
    #  void QPluginLoader::setLoadHints(QLibrary::LoadHints loadHints)
    self.uglySide.call(
        'ritual_ZN13QPluginLoader12setLoadHintsE6QFlagsIN8QLibrary8LoadHint'
        'EE',
        loadHints.value,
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
    Notes what was given, for Qt's 'QPluginLoader::QPluginLoader(QObject
    *parent)', which is called at the first use.

    Qt's own words: https://doc.qt.io/qt-6/qpluginloader.html#QPluginLoader

    Parameters
    ----------

    parent : Optional[QObject]
      Passed on as the address of its C++ object. None is passed on as no
      object. May be left out, as in Qt: it is then None.
    """
    #  QPluginLoader::QPluginLoader(QObject *parent)
    self._noteCreation(QPluginLoader, lambda: Rituals.callFrom(
        'QtCore', 'ritual_ZN13QPluginLoaderC1EP7QObject',
        self._addressOf(parent, 'QObject'),
    ))

  @overload(str)
  @overload(str, QObject)
  @overload(str, NoneType)
  def __init__(
      self,
      fileName: str,
      parent: Optional[QObject] = None,
  ) -> None:
    """
    Notes what was given, for Qt's 'QPluginLoader::QPluginLoader(const
    QString &fileName, QObject *parent)', which is called at the first use.

    Qt's own words: https://doc.qt.io/qt-6/qpluginloader.html#QPluginLoader

    Parameters
    ----------

    fileName : str
      Passed on as it is: a QString is made of it for the call.

    parent : Optional[QObject]
      Passed on as the address of its C++ object. None is passed on as no
      object. May be left out, as in Qt: it is then None.
    """
    #  QPluginLoader::QPluginLoader(const QString &fileName, QObject *parent)
    self._noteCreation(QPluginLoader, lambda: Rituals.callFrom(
        'QtCore', 'ritual_ZN13QPluginLoaderC1ERK7QStringP7QObject',
        fileName, self._addressOf(parent, 'QObject'),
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

  def instance(self) -> Optional[QObject]:
    """
    Calls Qt's 'QObject *QPluginLoader::instance()'.

    Qt's own words: https://doc.qt.io/qt-6/qpluginloader.html#instance

    Returns
    -------

    Optional[QObject]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QObject *QPluginLoader::instance()
    address = self.uglySide.call('ritual_ZN13QPluginLoader8instanceEv')
    return QObject._cuteAt(address)

  def load(self) -> bool:
    """
    Calls Qt's 'bool QPluginLoader::load()'.

    Qt's own words: https://doc.qt.io/qt-6/qpluginloader.html#load
    """
    #  bool QPluginLoader::load()
    return self.uglySide.call('ritual_ZN13QPluginLoader4loadEv')

  def unload(self) -> bool:
    """
    Calls Qt's 'bool QPluginLoader::unload()'.

    Qt's own words: https://doc.qt.io/qt-6/qpluginloader.html#unload
    """
    #  bool QPluginLoader::unload()
    return self.uglySide.call('ritual_ZN13QPluginLoader6unloadEv')
