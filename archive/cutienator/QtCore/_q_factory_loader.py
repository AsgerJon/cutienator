"""
QFactoryLoader binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtCore/6.12.0/QtCore/private/qfactoryloader_p.h, Qt 6.12.0. Changes made
#  here are lost.
#
#  Qt means QFactoryLoader to be private: it declares the class in a header
#  it calls private. cutienator does not care. Qt hands objects of the class
#  out all the same, and a class we are handed is a class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.waitaminute import TypeException

from ..cute import CuteMixin, MetaCute
from ..occult import Rituals
from . import Qt, QLibrary, QList, QMultiMap

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Never, Optional

  from . import QCborArray, QLibraryPrivate, QObject

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class QFactoryLoader(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's QFactoryLoader: a plain Python object standing in
  front of one C++ QFactoryLoader.

  What exists
  -----------

  Every function of Qt's QFactoryLoader that has a ritual and that Python can
  call so far, 10 names in all: 'tr', 'setLoadHints', 'update', 'refreshAll',
  'library', 'setExtraSearchPath', 'keyMap', 'indexOf', 'metaDataKeys',
  'instance'. It can be made from Python, in 1 way; see '__init__'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QFactoryLoader::~QFactoryLoader()': the destructor: Python never
    removes a C++ QFactoryLoader.
  - Qt's 'MetaDataList QFactoryLoader::metaData() const': gives a list of
    'QPluginParsedMetaData', whose class has no rituals of that list, so its
    cute class makes no kind of list of it.

  What has no ritual
  ------------------

  1 of the 14 functions Qt declares: 1 leans on 'QLibraryPrivate.

  What to expect
  --------------

  - The C++ QFactoryLoader is created at the first use, not by
    'QFactoryLoader(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++ QFactoryLoader.
  - Each name of Qt's QFactoryLoader that has no cute function yet,
    'instanceHelper_locked', 'metaData', holds a function that raises
    'NotImplementedError', and its docstring says why.
  """

  #  The classes Qt writes inside QFactoryLoader, each a class in here as in
  #  C++.

  class Private(CuteMixin, metaclass=MetaCute):
    """
    The cute side of Qt's QFactoryLoader::Private: a plain Python object
    standing in front of one C++ QFactoryLoader::Private.

    What exists
    -----------

    No function of Qt's QFactoryLoader::Private yet. It can be made from
    Python, in 1 way; see '__init__'. The data members of Qt's
    QFactoryLoader::Private that Python can read are attributes, 6 in all:
    'iid', 'loadedLibraries', 'suffix', 'extraSearchPath', 'cs', 'loadHints';
    see the section 'NAMESPACE'.

    What has a ritual and is left out, and why
    ------------------------------------------

    - Qt's 'QFactoryLoader::Private *QFactoryLoader::Private::operator->()':
      an operator Python has no name for.
    - Qt's 'const QFactoryLoader::Private
      *QFactoryLoader::Private::operator->() const': an operator Python has
      no name for.

    What has no ritual
    ------------------

    1 of the 4 functions Qt declares: 1 Qt's library has no name for it, and
    its code in Qt's source does not compile apart from its file.

    What to expect
    --------------

    - The C++ QFactoryLoader::Private is created at the first use, not by
      'QFactoryLoader::Private(...)'.
    - A wrong argument is refused in Python, with 'DispatchException', and
      never reaches C++.
    - None is taken wherever Qt takes an object by its address, or text as C
      has it, and is passed on as nothing. Whether Qt can do with nothing
      there is as in C++.
    - Python never removes the C++ QFactoryLoader::Private.
    - Each name of Qt's QFactoryLoader::Private that has no cute function
      yet, 'updateSinglePath', holds a function that raises
      'NotImplementedError', and its docstring says why.
    """

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    #  Class Variables
    #  The class of Qt this class stands for.
    __qt_class__ = 'QFactoryLoader::Private'

    #  Fallback Variables

    #  Private Variables

    #  Public Variables
    #  The data members of Qt's QFactoryLoader::Private, each read and
    #  written by rituals of its own. A member that is a value of a class is
    #  read in place: what reading it gives stands for the member itself, so
    #  a change made through it changes this object, as in C++. One that
    #  cannot be changed has no function writing it, and writing it is
    #  refused.
    iid = Field()
    loadedLibraries = Field()
    suffix = Field()
    extraSearchPath = Field()
    cs = Field()
    loadHints = Field()

    #  Virtual Variables

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @iid.GET
    def _getIid(self) -> QByteArray:
      """
      Reads Qt's data member 'QByteArray QFactoryLoader::Private::iid' in
      place: what it gives stands for the member itself, and a change made
      through it changes this QFactoryLoader::Private. It keeps this object
      alive while it is held.
      """
      #  reads the data member QByteArray QFactoryLoader::Private::iid
      address = self.uglySide.call('ritual_get_14QFactoryLoader7Private3iid')
      from . import QByteArray
      return QByteArray._cuteInside(address, self)

    @loadedLibraries.GET
    def _getLoadedLibraries(self) -> QList['bool']:
      """
      Reads Qt's data member 'QList<bool>
      QFactoryLoader::Private::loadedLibraries' in place: what it gives
      stands for the member itself, and a change made through it changes this
      QFactoryLoader::Private. It keeps this object alive while it is held.
      """
      #  reads the data member QList<bool>
      #      QFactoryLoader::Private::loadedLibraries
      address = self.uglySide.call(
          'ritual_get_14QFactoryLoader7Private15loadedLibraries',
      )
      return QList['bool']._cuteInside(address, self)

    @suffix.GET
    def _getSuffix(self) -> str:
      """
      Reads Qt's data member 'QString QFactoryLoader::Private::suffix'.
      """
      #  reads the data member QString QFactoryLoader::Private::suffix
      return self.uglySide.call('ritual_get_14QFactoryLoader7Private6suffix')

    @extraSearchPath.GET
    def _getExtraSearchPath(self) -> str:
      """
      Reads Qt's data member 'QString
      QFactoryLoader::Private::extraSearchPath'.
      """
      #  reads the data member QString
      #      QFactoryLoader::Private::extraSearchPath
      return self.uglySide.call(
          'ritual_get_14QFactoryLoader7Private15extraSearchPath',
      )

    @cs.GET
    def _getCs(self) -> Qt.CaseSensitivity:
      """
      Reads Qt's data member 'Qt::CaseSensitivity
      QFactoryLoader::Private::cs'.
      """
      #  reads the data member Qt::CaseSensitivity
      #      QFactoryLoader::Private::cs
      return Qt.CaseSensitivity(self.uglySide.call(
          'ritual_get_14QFactoryLoader7Private2cs',
      ))

    @loadHints.GET
    def _getLoadHints(self) -> QLibrary.LoadHints:
      """
      Reads Qt's data member 'QLibrary::LoadHints
      QFactoryLoader::Private::loadHints'.
      """
      #  reads the data member QLibrary::LoadHints
      #      QFactoryLoader::Private::loadHints
      return QLibrary.LoadHints(self.uglySide.call(
          'ritual_get_14QFactoryLoader7Private9loadHints',
      ))

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @iid.SET
    def _setIid(self, value: QByteArray) -> None:
      """
      Writes Qt's data member 'QByteArray QFactoryLoader::Private::iid'.
      Anything but what the member holds is refused with 'TypeException'.
      """
      from . import QByteArray
      if not isinstance(value, QByteArray):
        raise TypeException('iid', value, QByteArray)
      #  writes the data member QByteArray QFactoryLoader::Private::iid
      self.uglySide.call(
          'ritual_set_14QFactoryLoader7Private3iid', self._valueOf(value),
      )

    @loadedLibraries.SET
    def _setLoadedLibraries(self, value: QList['bool']) -> None:
      """
      Writes Qt's data member 'QList<bool>
      QFactoryLoader::Private::loadedLibraries'. Anything but what the member
      holds is refused with 'TypeException'.
      """
      if isinstance(value, (list, tuple)):
        value = QList['bool'](value)
      if not isinstance(value, QList['bool']):
        raise TypeException('loadedLibraries', value, QList['bool'])
      #  writes the data member QList<bool>
      #      QFactoryLoader::Private::loadedLibraries
      self.uglySide.call(
          'ritual_set_14QFactoryLoader7Private15loadedLibraries',
          self._valueOf(value),
      )

    @suffix.SET
    def _setSuffix(self, value: str) -> None:
      """
      Writes Qt's data member 'QString QFactoryLoader::Private::suffix'.
      Anything but what the member holds is refused with 'TypeException'.
      """
      if not isinstance(value, str):
        raise TypeException('suffix', value, str)
      #  writes the data member QString QFactoryLoader::Private::suffix
      self.uglySide.call('ritual_set_14QFactoryLoader7Private6suffix', value)

    @extraSearchPath.SET
    def _setExtraSearchPath(self, value: str) -> None:
      """
      Writes Qt's data member 'QString
      QFactoryLoader::Private::extraSearchPath'. Anything but what the member
      holds is refused with 'TypeException'.
      """
      if not isinstance(value, str):
        raise TypeException('extraSearchPath', value, str)
      #  writes the data member QString
      #      QFactoryLoader::Private::extraSearchPath
      self.uglySide.call(
          'ritual_set_14QFactoryLoader7Private15extraSearchPath', value,
      )

    @cs.SET
    def _setCs(self, value: Qt.CaseSensitivity) -> None:
      """
      Writes Qt's data member 'Qt::CaseSensitivity
      QFactoryLoader::Private::cs'. Anything but what the member holds is
      refused with 'TypeException'.
      """
      if not isinstance(value, Qt.CaseSensitivity):
        raise TypeException('cs', value, Qt.CaseSensitivity)
      #  writes the data member Qt::CaseSensitivity
      #      QFactoryLoader::Private::cs
      self.uglySide.call(
          'ritual_set_14QFactoryLoader7Private2cs', value.value,
      )

    @loadHints.SET
    def _setLoadHints(self, value: QLibrary.LoadHints) -> None:
      """
      Writes Qt's data member 'QLibrary::LoadHints
      QFactoryLoader::Private::loadHints'. Anything but what the member holds
      is refused with 'TypeException'.
      """
      if not isinstance(value, QLibrary.LoadHints):
        raise TypeException('loadHints', value, QLibrary.LoadHints)
      #  writes the data member QLibrary::LoadHints
      #      QFactoryLoader::Private::loadHints
      self.uglySide.call(
          'ritual_set_14QFactoryLoader7Private9loadHints', value.value,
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

    @overload()
    def __init__(self) -> None:
      """
      Notes what was given, for Qt's 'QFactoryLoader::Private::Private()',
      which is called at the first use.

      Qt's own words:
      https://doc.qt.io/qt-6/qfactoryloader-private.html#Private
      """
      #  QFactoryLoader::Private::Private()
      self._noteCreation(QFactoryLoader.Private, lambda: Rituals.callFrom(
          'QtCore', 'ritual_ZN14QFactoryLoader7PrivateC1Ev',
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

    @staticmethod
    def updateSinglePath(*__, **_) -> Never:
      """
      Qt's 'void QFactoryLoader::Private::updateSinglePath(const QString
      &pluginDir)': Qt's library has no name for it, and its code in Qt's
      source does not compile apart from its file: unknown type name
      'lcFactoryLoader'; did you mean 'QFactoryLoader'?.
      """
      raise NotImplementedError(
          "'QFactoryLoader.Private.updateSinglePath' has no cute function "
          "yet. Qt's 'void QFactoryLoader::Private::updateSinglePath(const "
          "QString &pluginDir)': Qt's library has no name for it, and its "
          "code in Qt's source does not compile apart from its file: "
          "unknown type name 'lcFactoryLoader'; did you mean "
          "'QFactoryLoader'?.")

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
    Calls Qt's 'QString QFactoryLoader::tr(const char *sourceText, const char
    *disambiguation, int n)'.

    Qt's own words: https://doc.qt.io/qt-6/qfactoryloader.html#tr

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
    #  QString QFactoryLoader::tr(const char *sourceText, const char
    #      *disambiguation, int n)
    return Rituals.callFrom(
        'QtCore', 'ritual_ZN14QFactoryLoader2trEPKcS1_i',
        CuteMixin._bytesOf(sourceText), CuteMixin._bytesOf(disambiguation),
        n,
    )

  @staticmethod
  def refreshAll() -> None:
    """
    Calls Qt's 'void QFactoryLoader::refreshAll()'.

    Qt's own words: https://doc.qt.io/qt-6/qfactoryloader.html#refreshAll
    """
    #  void QFactoryLoader::refreshAll()
    Rituals.callFrom('QtCore', 'ritual_ZN14QFactoryLoader10refreshAllEv')

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QFactoryLoader'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload(str)
  def library(self, key: str) -> Optional[QLibraryPrivate]:
    """
    Calls Qt's 'QLibraryPrivate *QFactoryLoader::library(const QString &key)
    const'.

    Qt's own words: https://doc.qt.io/qt-6/qfactoryloader.html#library

    Parameters
    ----------

    key : str
      Passed on as it is: a QString is made of it for the call.

    Returns
    -------

    Optional[QLibraryPrivate]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QLibraryPrivate *QFactoryLoader::library(const QString &key) const
    address = self.uglySide.call(
        'ritual_ZNK14QFactoryLoader7libraryERK7QString', key,
    )
    from . import QLibraryPrivate
    return QLibraryPrivate._cuteAt(address)

  def keyMap(self) -> QMultiMap[int, str]:
    """
    Calls Qt's 'QMultiMap<int, QString> QFactoryLoader::keyMap() const'.

    Qt's own words: https://doc.qt.io/qt-6/qfactoryloader.html#keyMap

    Returns
    -------

    QMultiMap[int, str]
      A new cute map around the copy Qt gave back. Python owns it.
    """
    #  QMultiMap<int, QString> QFactoryLoader::keyMap() const
    address = self.uglySide.call('ritual_ZNK14QFactoryLoader6keyMapEv')
    return QMultiMap[int, str]._cuteOwning(address)

  @overload(str)
  def indexOf(self, needle: str) -> int:
    """
    Calls Qt's 'int QFactoryLoader::indexOf(const QString &needle) const'.

    Qt's own words: https://doc.qt.io/qt-6/qfactoryloader.html#indexOf

    Parameters
    ----------

    needle : str
      Passed on as it is: a QString is made of it for the call.
    """
    #  int QFactoryLoader::indexOf(const QString &needle) const
    return self.uglySide.call(
        'ritual_ZNK14QFactoryLoader7indexOfERK7QString', needle,
    )

  def metaDataKeys(self) -> QList[QCborArray]:
    """
    Calls Qt's 'QList<QCborArray> QFactoryLoader::metaDataKeys() const'.

    Qt's own words: https://doc.qt.io/qt-6/qfactoryloader.html#metaDataKeys

    Returns
    -------

    QList[QCborArray]
      A new cute list around the copy Qt gave back. Python owns it.
    """
    #  QList<QCborArray> QFactoryLoader::metaDataKeys() const
    address = self.uglySide.call(
        'ritual_ZNK14QFactoryLoader12metaDataKeysEv',
    )
    from . import QCborArray
    return QList[QCborArray]._cuteOwning(address)

  @overload(int)
  def instance(self, index: int) -> Optional[QObject]:
    """
    Calls Qt's 'QObject *QFactoryLoader::instance(int index) const'.

    Qt's own words: https://doc.qt.io/qt-6/qfactoryloader.html#instance

    Parameters
    ----------

    index : int
      Passed on as it is.

    Returns
    -------

    Optional[QObject]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QObject *QFactoryLoader::instance(int index) const
    address = self.uglySide.call(
        'ritual_ZNK14QFactoryLoader8instanceEi', index,
    )
    from . import QObject
    return QObject._cuteAt(address)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload(QLibrary.LoadHints)
  def setLoadHints(self, hints: QLibrary.LoadHints) -> None:
    """
    Calls Qt's 'void QFactoryLoader::setLoadHints(QLibrary::LoadHints
    hints)'.

    Qt's own words: https://doc.qt.io/qt-6/qfactoryloader.html#setLoadHints

    Parameters
    ----------

    hints : QLibrary.LoadHints
      Passed on as its number.
    """
    #  void QFactoryLoader::setLoadHints(QLibrary::LoadHints hints)
    self.uglySide.call(
        'ritual_ZN14QFactoryLoader12setLoadHintsE6QFlagsIN8QLibrary8LoadHin'
        'tEE',
        hints.value,
    )

  @overload(str)
  def setExtraSearchPath(self, path: str) -> None:
    """
    Calls Qt's 'void QFactoryLoader::setExtraSearchPath(const QString
    &path)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qfactoryloader.html#setExtraSearchPath

    Parameters
    ----------

    path : str
      Passed on as it is: a QString is made of it for the call.
    """
    #  void QFactoryLoader::setExtraSearchPath(const QString &path)
    self.uglySide.call(
        'ritual_ZN14QFactoryLoader18setExtraSearchPathERK7QString', path,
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

  @overload(str)
  @overload(NoneType)
  @overload(str, str)
  @overload(NoneType, str)
  @overload(str, str, Qt.CaseSensitivity)
  @overload(NoneType, str, Qt.CaseSensitivity)
  def __init__(
      self,
      iid: Optional[str],
      suffix: str = '',
      cs: Qt.CaseSensitivity = Qt.CaseSensitivity.CaseSensitive,
  ) -> None:
    """
    Notes what was given, for Qt's 'QFactoryLoader::QFactoryLoader(const char
    *iid, const QString &suffix, Qt::CaseSensitivity a2)', which is called at
    the first use.

    Qt's own words: https://doc.qt.io/qt-6/qfactoryloader.html#QFactoryLoader

    Parameters
    ----------

    iid : Optional[str]
      Passed on as the bytes of the text. None is passed on as no text.

    suffix : str
      Passed on as it is: a QString is made of it for the call. May be left
      out, as in Qt: it is then ''.

    cs : Qt.CaseSensitivity
      Passed on as its number. May be left out, as in Qt: it is then
      Qt.CaseSensitivity.CaseSensitive.
    """
    #  QFactoryLoader::QFactoryLoader(const char *iid, const QString &suffix,
    #      Qt::CaseSensitivity a2)
    self._noteCreation(QFactoryLoader, lambda: Rituals.callFrom(
        'QtCore',
        'ritual_ZN14QFactoryLoaderC1EPKcRK7QStringN2Qt15CaseSensitivityE',
        self._bytesOf(iid), suffix, cs.value,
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

  def update(self) -> None:
    """
    Calls Qt's 'void QFactoryLoader::update()'.

    Qt's own words: https://doc.qt.io/qt-6/qfactoryloader.html#update
    """
    #  void QFactoryLoader::update()
    self.uglySide.call('ritual_ZN14QFactoryLoader6updateEv')

  @staticmethod
  def instanceHelper_locked(*__, **_) -> Never:
    """
    Qt's 'QObject *QFactoryLoader::instanceHelper_locked(int index) const':
    leans on 'QLibraryPrivate::setLoadHints(QFlags<QLibrary::LoadHint>)',
    which Qt's source does not mark for use from outside Qt and has no code
    for that could be taken.
    """
    raise NotImplementedError(
        "'QFactoryLoader.instanceHelper_locked' has no cute function yet. "
        "Qt's 'QObject *QFactoryLoader::instanceHelper_locked(int index) "
        "const': leans on "
        "'QLibraryPrivate::setLoadHints(QFlags<QLibrary::LoadHint>)', which "
        "Qt's source does not mark for use from outside Qt and has no code "
        "for that could be taken.")

  @staticmethod
  def metaData(*__, **_) -> Never:
    """
    Qt's 'MetaDataList QFactoryLoader::metaData() const': gives a list of
    'QPluginParsedMetaData', whose class has no rituals of that list, so its
    cute class makes no kind of list of it.
    """
    raise NotImplementedError(
        "'QFactoryLoader.metaData' has no cute function yet. Qt's "
        "'MetaDataList QFactoryLoader::metaData() const': gives a list of "
        "'QPluginParsedMetaData', whose class has no rituals of that list, "
        "so its cute class makes no kind of list of it.")
