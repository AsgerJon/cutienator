"""
QAbstractNetworkCache binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtNetwork/qabstractnetworkcache.h, Qt 6.12.0. Changes made here are lost.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.dispatch import overload

from ..cute import AbstractCute, CuteMixin, WAIT
from ..occult import Rituals
from ..QtCore import QObject

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Optional

  from ..QtCore import QIODevice, QMetaObject, QUrl
  from . import QNetworkCacheMetaData
else:
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  QIODevice = WAIT['QIODevice']
  QNetworkCacheMetaData = WAIT['QNetworkCacheMetaData']
  QUrl = WAIT['QUrl']

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class QAbstractNetworkCache(QObject):
  """
  The cute side of Qt's QAbstractNetworkCache: a plain Python object standing
  in front of one C++ QAbstractNetworkCache.

  It is built on the cute 'QObject', as Qt's QAbstractNetworkCache is built
  on Qt's QObject, and has everything that class has.

  What exists
  -----------

  Every function of Qt's QAbstractNetworkCache that has a ritual and that
  Python can call so far, 10 names in all: 'metaObject', 'tr', 'metaData',
  'updateMetaData', 'data', 'remove', 'cacheSize', 'prepare', 'insert',
  'clear'. It can be made from Python, in 1 way; see '__init__'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'void *QAbstractNetworkCache::qt_metacast(const char *a0)': one of
    Qt's own inner workings.
  - Qt's 'int QAbstractNetworkCache::qt_metacall(QMetaObject::Call a0, int
    a1, void **a2)': one of Qt's own inner workings.
  - Qt's 'QAbstractNetworkCache::~QAbstractNetworkCache()': the destructor:
    Python never removes a C++ QAbstractNetworkCache.

  What has no ritual
  ------------------

  7 of the 21 functions Qt declares: 5 not a gap; 2 forbidden.

  What to expect
  --------------

  - The C++ QAbstractNetworkCache is created by 'QAbstractNetworkCache(...)'
    at once, as Qt watches it from then on.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++ QAbstractNetworkCache.
  - Qt tells when it has removed the C++ QAbstractNetworkCache. Every call on
    the cute object, and every use of it as an argument, then raises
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
    Calls Qt's 'QString QAbstractNetworkCache::tr(const char *s, const char
    *c, int n)'.

    Qt's own words: https://doc.qt.io/qt-6/qabstractnetworkcache.html#tr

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
    #  QString QAbstractNetworkCache::tr(const char *s, const char *c, int n)
    return Rituals.callFrom(
        'QtNetwork', 'ritual_ZN21QAbstractNetworkCache2trEPKcS1_i',
        CuteMixin._bytesOf(s), CuteMixin._bytesOf(c), n,
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QAbstractNetworkCache'

  #  A C++ QAbstractNetworkCache Python makes is of a Cute++ class, in which
  #  Python can take functions over. This ritual hands one over; see
  #  'CuteMixin._takeOver'.
  __take_ritual__ = 'ritual_take_QAbstractNetworkCache'

  #  The functions Qt calls itself that QAbstractNetworkCache is the first to
  #  declare. A class of a program built on it can write one anew, and Qt
  #  then calls that. For each name: the key C++ knows the function by, what
  #  it gives, and what it takes.
  __virtual_functions__ = {
      'metaData': (
          ('_ZN21QAbstractNetworkCache8metaDataERK4QUrl',
           ('address', 'value', 'QtNetwork:QNetworkCacheMetaData'),
           (
               ('address', 'value', 'QtCore:QUrl'),
           )),
      ),
      'updateMetaData': (
          ('_ZN21QAbstractNetworkCache14updateMetaDataERK21QNetworkCacheMet'
           'aData',
           ('nothing', 'nothing', ''),
           (
               ('address', 'value', 'QtNetwork:QNetworkCacheMetaData'),
           )),
      ),
      'data': (
          ('_ZN21QAbstractNetworkCache4dataERK4QUrl',
           ('address', 'address', 'QtCore:QIODevice'),
           (
               ('address', 'value', 'QtCore:QUrl'),
           )),
      ),
      'remove': (
          ('_ZN21QAbstractNetworkCache6removeERK4QUrl',
           ('bool', 'number', ''),
           (
               ('address', 'value', 'QtCore:QUrl'),
           )),
      ),
      'cacheSize': (
          ('_ZNK21QAbstractNetworkCache9cacheSizeEv',
           ('long long', 'number', ''),
           ()),
      ),
      'prepare': (
          ('_ZN21QAbstractNetworkCache7prepareERK21QNetworkCacheMetaData',
           ('address', 'address', 'QtCore:QIODevice'),
           (
               ('address', 'value', 'QtNetwork:QNetworkCacheMetaData'),
           )),
      ),
      'insert': (
          ('_ZN21QAbstractNetworkCache6insertEP9QIODevice',
           ('nothing', 'nothing', ''),
           (
               ('address', 'address', 'QtCore:QIODevice'),
           )),
      ),
      'clear': (
          ('_ZN21QAbstractNetworkCache5clearEv',
           ('nothing', 'nothing', ''),
           ()),
      ),
  }

  #  Fallback Variables

  #  Private Variables

  #  Public Variables

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def metaObject(self) -> Optional[QMetaObject]:
    """
    Calls Qt's 'const QMetaObject *QAbstractNetworkCache::metaObject()
    const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qabstractnetworkcache.html#metaObject

    Returns
    -------

    Optional[QMetaObject]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  const QMetaObject *QAbstractNetworkCache::metaObject() const
    address = self.uglySide.call(
        'ritual_ZNK21QAbstractNetworkCache10metaObjectEv',
    )
    from ..QtCore import QMetaObject
    return QMetaObject._cuteAt(address)

  @AbstractCute
  def cacheSize(self) -> int:
    """
    Qt's 'qint64 QAbstractNetworkCache::cacheSize() const', an abstract
    method: a class built on QAbstractNetworkCache writes it, and Qt calls
    what it wrote. No object is made of a class that leaves it unwritten; see
    'AbstractCute'. Called on an eldritch object, one Qt made of a class of
    its own that writes the method in C++, it calls Qt.

    Qt's own words:
    https://doc.qt.io/qt-6/qabstractnetworkcache.html#cacheSize

    Raises
    ------

    NotImplementedError
      Called on an object of a class of a program built on
      QAbstractNetworkCache, as 'super().cacheSize()': Qt has no 'cacheSize'
      of its own to run.
    """
    #  qint64 QAbstractNetworkCache::cacheSize() const
    if self.uglySide.isOurs():
      infoSpec = """Qt's QAbstractNetworkCache has no 'cacheSize' of its
      own: it is an abstract method, which '%s' writes itself."""
      info = infoSpec % type(self).__name__
      raise NotImplementedError(' '.join(info.split()))
    return self.uglySide.call(
        'ritual_ZNK21QAbstractNetworkCache9cacheSizeEv',
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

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
    Calls Qt's 'QAbstractNetworkCache::QAbstractNetworkCache(QObject
    *parent)' at once: Qt watches the object from then on.

    Qt's own words:
    https://doc.qt.io/qt-6/qabstractnetworkcache.html#QAbstractNetworkCache

    Parameters
    ----------

    parent : Optional[QObject]
      Passed on as the address of its C++ object. None is passed on as no
      object. May be left out, as in Qt: it is then None.
    """
    #  QAbstractNetworkCache::QAbstractNetworkCache(QObject *parent)
    self._noteCreation(QAbstractNetworkCache, lambda: Rituals.callFrom(
        'QtNetwork', 'ritual_ZN21QAbstractNetworkCacheC1EP7QObject',
        self._addressOf(parent),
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

  @overload(QUrl)
  @AbstractCute
  def metaData(self, url: QUrl) -> QNetworkCacheMetaData:
    """
    Qt's 'QNetworkCacheMetaData QAbstractNetworkCache::metaData(const QUrl
    &url)', an abstract method: a class built on QAbstractNetworkCache writes
    it, and Qt calls what it wrote. No object is made of a class that leaves
    it unwritten; see 'AbstractCute'. Called on an eldritch object, one Qt
    made of a class of its own that writes the method in C++, it calls Qt.

    Qt's own words:
    https://doc.qt.io/qt-6/qabstractnetworkcache.html#metaData

    Parameters
    ----------

    url : QUrl
      Passed on as a value: Qt reads the C++ QUrl, which stays Python's own.

    Returns
    -------

    QNetworkCacheMetaData
      A new cute QNetworkCacheMetaData around the copy Qt gave back. Python
      owns it.

    Raises
    ------

    NotImplementedError
      Called on an object of a class of a program built on
      QAbstractNetworkCache, as 'super().metaData(url)': Qt has no 'metaData'
      of its own to run.
    """
    #  QNetworkCacheMetaData QAbstractNetworkCache::metaData(const QUrl &url)
    if self.uglySide.isOurs():
      infoSpec = """Qt's QAbstractNetworkCache has no 'metaData' of its
      own: it is an abstract method, which '%s' writes itself."""
      info = infoSpec % type(self).__name__
      raise NotImplementedError(' '.join(info.split()))
    address = self.uglySide.call(
        'ritual_ZN21QAbstractNetworkCache8metaDataERK4QUrl',
        self._valueOf(url),
    )
    from . import QNetworkCacheMetaData
    return QNetworkCacheMetaData._cuteOwning(address)

  @overload(QNetworkCacheMetaData)
  @AbstractCute
  def updateMetaData(self, metaData: QNetworkCacheMetaData) -> None:
    """
    Qt's 'void QAbstractNetworkCache::updateMetaData(const
    QNetworkCacheMetaData &metaData)', an abstract method: a class built on
    QAbstractNetworkCache writes it, and Qt calls what it wrote. No object is
    made of a class that leaves it unwritten; see 'AbstractCute'. Called on
    an eldritch object, one Qt made of a class of its own that writes the
    method in C++, it calls Qt.

    Qt's own words:
    https://doc.qt.io/qt-6/qabstractnetworkcache.html#updateMetaData

    Parameters
    ----------

    metaData : QNetworkCacheMetaData
      Passed on as a value: Qt reads the C++ QNetworkCacheMetaData, which
      stays Python's own.

    Raises
    ------

    NotImplementedError
      Called on an object of a class of a program built on
      QAbstractNetworkCache, as 'super().updateMetaData(metaData)': Qt has no
      'updateMetaData' of its own to run.
    """
    #  void QAbstractNetworkCache::updateMetaData(const QNetworkCacheMetaData
    #      &metaData)
    if self.uglySide.isOurs():
      infoSpec = """Qt's QAbstractNetworkCache has no 'updateMetaData' of
      its own: it is an abstract method, which '%s' writes itself."""
      info = infoSpec % type(self).__name__
      raise NotImplementedError(' '.join(info.split()))
    self.uglySide.call(
        'ritual_ZN21QAbstractNetworkCache14updateMetaDataERK21QNetworkCache'
        'MetaData',
        self._valueOf(metaData),
    )

  @overload(QUrl)
  @AbstractCute
  def data(self, url: QUrl) -> Optional[QIODevice]:
    """
    Qt's 'QIODevice *QAbstractNetworkCache::data(const QUrl &url)', an
    abstract method: a class built on QAbstractNetworkCache writes it, and Qt
    calls what it wrote. No object is made of a class that leaves it
    unwritten; see 'AbstractCute'. Called on an eldritch object, one Qt made
    of a class of its own that writes the method in C++, it calls Qt.

    Qt's own words: https://doc.qt.io/qt-6/qabstractnetworkcache.html#data

    Parameters
    ----------

    url : QUrl
      Passed on as a value: Qt reads the C++ QUrl, which stays Python's own.

    Returns
    -------

    Optional[QIODevice]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.

    Raises
    ------

    NotImplementedError
      Called on an object of a class of a program built on
      QAbstractNetworkCache, as 'super().data(url)': Qt has no 'data' of its
      own to run.
    """
    #  QIODevice *QAbstractNetworkCache::data(const QUrl &url)
    if self.uglySide.isOurs():
      infoSpec = """Qt's QAbstractNetworkCache has no 'data' of its own:
      it is an abstract method, which '%s' writes itself."""
      info = infoSpec % type(self).__name__
      raise NotImplementedError(' '.join(info.split()))
    address = self.uglySide.call(
        'ritual_ZN21QAbstractNetworkCache4dataERK4QUrl', self._valueOf(url),
    )
    from ..QtCore import QIODevice
    return QIODevice._cuteAt(address)

  @overload(QUrl)
  @AbstractCute
  def remove(self, url: QUrl) -> bool:
    """
    Qt's 'bool QAbstractNetworkCache::remove(const QUrl &url)', an abstract
    method: a class built on QAbstractNetworkCache writes it, and Qt calls
    what it wrote. No object is made of a class that leaves it unwritten; see
    'AbstractCute'. Called on an eldritch object, one Qt made of a class of
    its own that writes the method in C++, it calls Qt.

    Qt's own words: https://doc.qt.io/qt-6/qabstractnetworkcache.html#remove

    Parameters
    ----------

    url : QUrl
      Passed on as a value: Qt reads the C++ QUrl, which stays Python's own.

    Raises
    ------

    NotImplementedError
      Called on an object of a class of a program built on
      QAbstractNetworkCache, as 'super().remove(url)': Qt has no 'remove' of
      its own to run.
    """
    #  bool QAbstractNetworkCache::remove(const QUrl &url)
    if self.uglySide.isOurs():
      infoSpec = """Qt's QAbstractNetworkCache has no 'remove' of its own:
      it is an abstract method, which '%s' writes itself."""
      info = infoSpec % type(self).__name__
      raise NotImplementedError(' '.join(info.split()))
    return self.uglySide.call(
        'ritual_ZN21QAbstractNetworkCache6removeERK4QUrl',
        self._valueOf(url),
    )

  @overload(QNetworkCacheMetaData)
  @AbstractCute
  def prepare(self, metaData: QNetworkCacheMetaData) -> Optional[QIODevice]:
    """
    Qt's 'QIODevice *QAbstractNetworkCache::prepare(const
    QNetworkCacheMetaData &metaData)', an abstract method: a class built on
    QAbstractNetworkCache writes it, and Qt calls what it wrote. No object is
    made of a class that leaves it unwritten; see 'AbstractCute'. Called on
    an eldritch object, one Qt made of a class of its own that writes the
    method in C++, it calls Qt.

    Qt's own words: https://doc.qt.io/qt-6/qabstractnetworkcache.html#prepare

    Parameters
    ----------

    metaData : QNetworkCacheMetaData
      Passed on as a value: Qt reads the C++ QNetworkCacheMetaData, which
      stays Python's own.

    Returns
    -------

    Optional[QIODevice]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.

    Raises
    ------

    NotImplementedError
      Called on an object of a class of a program built on
      QAbstractNetworkCache, as 'super().prepare(metaData)': Qt has no
      'prepare' of its own to run.
    """
    #  QIODevice *QAbstractNetworkCache::prepare(const QNetworkCacheMetaData
    #      &metaData)
    if self.uglySide.isOurs():
      infoSpec = """Qt's QAbstractNetworkCache has no 'prepare' of its
      own: it is an abstract method, which '%s' writes itself."""
      info = infoSpec % type(self).__name__
      raise NotImplementedError(' '.join(info.split()))
    address = self.uglySide.call(
        'ritual_ZN21QAbstractNetworkCache7prepareERK21QNetworkCacheMetaData',
        self._valueOf(metaData),
    )
    from ..QtCore import QIODevice
    return QIODevice._cuteAt(address)

  @overload(QIODevice)
  @overload(NoneType)
  @AbstractCute
  def insert(self, device: Optional[QIODevice]) -> None:
    """
    Qt's 'void QAbstractNetworkCache::insert(QIODevice *device)', an abstract
    method: a class built on QAbstractNetworkCache writes it, and Qt calls
    what it wrote. No object is made of a class that leaves it unwritten; see
    'AbstractCute'. Called on an eldritch object, one Qt made of a class of
    its own that writes the method in C++, it calls Qt.

    Qt's own words: https://doc.qt.io/qt-6/qabstractnetworkcache.html#insert

    Parameters
    ----------

    device : Optional[QIODevice]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    Raises
    ------

    NotImplementedError
      Called on an object of a class of a program built on
      QAbstractNetworkCache, as 'super().insert(device)': Qt has no 'insert'
      of its own to run.
    """
    #  void QAbstractNetworkCache::insert(QIODevice *device)
    if self.uglySide.isOurs():
      infoSpec = """Qt's QAbstractNetworkCache has no 'insert' of its own:
      it is an abstract method, which '%s' writes itself."""
      info = infoSpec % type(self).__name__
      raise NotImplementedError(' '.join(info.split()))
    self.uglySide.call(
        'ritual_ZN21QAbstractNetworkCache6insertEP9QIODevice',
        self._addressOf(device),
    )

  @AbstractCute
  def clear(self) -> None:
    """
    Qt's 'void QAbstractNetworkCache::clear()', an abstract method: a class
    built on QAbstractNetworkCache writes it, and Qt calls what it wrote. No
    object is made of a class that leaves it unwritten; see 'AbstractCute'.
    Called on an eldritch object, one Qt made of a class of its own that
    writes the method in C++, it calls Qt.

    Qt's own words: https://doc.qt.io/qt-6/qabstractnetworkcache.html#clear

    Raises
    ------

    NotImplementedError
      Called on an object of a class of a program built on
      QAbstractNetworkCache, as 'super().clear()': Qt has no 'clear' of its
      own to run.
    """
    #  void QAbstractNetworkCache::clear()
    if self.uglySide.isOurs():
      infoSpec = """Qt's QAbstractNetworkCache has no 'clear' of its own:
      it is an abstract method, which '%s' writes itself."""
      info = infoSpec % type(self).__name__
      raise NotImplementedError(' '.join(info.split()))
    self.uglySide.call('ritual_ZN21QAbstractNetworkCache5clearEv')
