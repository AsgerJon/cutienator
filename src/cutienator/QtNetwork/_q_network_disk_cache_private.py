"""
QNetworkDiskCachePrivate binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtNetwork/6.12.0/QtNetwork/private/qnetworkdiskcache_p.h, Qt 6.12.0.
#  Changes made here are lost.
#
#  Qt means QNetworkDiskCachePrivate to be private: it declares the class in
#  a header it calls private. cutienator does not care. Qt hands objects of
#  the class out all the same, and a class we are handed is a class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.waitaminute import TypeException

from ..cute import CuteMixin, WAIT
from ..occult import Rituals
from ..QtCore import QHash
from . import QAbstractNetworkCachePrivate

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Never, Optional

  from ..QtCore import QUrl
  from . import QCacheItem, QNetworkDiskCache
else:
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  QCacheItem = WAIT['QCacheItem']
  QUrl = WAIT['QUrl']

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class QNetworkDiskCachePrivate(QAbstractNetworkCachePrivate):
  """
  The cute side of Qt's QNetworkDiskCachePrivate: a plain Python object
  standing in front of one C++ QNetworkDiskCachePrivate.

  It is built on the cute 'QAbstractNetworkCachePrivate', as Qt's
  QNetworkDiskCachePrivate is built on Qt's QAbstractNetworkCachePrivate, and
  has everything that class has.

  What exists
  -----------

  Every function of Qt's QNetworkDiskCachePrivate that has a ritual and that
  Python can call so far, 6 names in all: 'uniqueFileName', 'cacheFileName',
  'removeFile', 'storeItem', 'prepareLayout', 'q_func'. It can be made from
  Python, in 1 way; see '__init__'. The data members of Qt's
  QNetworkDiskCachePrivate that Python can read are attributes, 5 in all:
  'cacheDirectory', 'dataDirectory', 'maximumCacheSize', 'currentCacheSize',
  'inserting'; see the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'const QNetworkDiskCache *QNetworkDiskCachePrivate::q_func() const':
    takes in Python what 'QNetworkDiskCache
    *QNetworkDiskCachePrivate::q_func()' takes.

  What has no ritual
  ------------------

  1 of the 9 functions Qt declares: 1 cannot be called and cannot be called
  through the meta-object and cannot be copied.

  What to expect
  --------------

  - The C++ QNetworkDiskCachePrivate is created at the first use, not by
    'QNetworkDiskCachePrivate(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++ QNetworkDiskCachePrivate.
  - Each name of Qt's QNetworkDiskCachePrivate that has no cute function yet,
    'crc32', holds a function that raises 'NotImplementedError', and its
    docstring says why.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @staticmethod
  @overload(QUrl)
  def uniqueFileName(url: QUrl) -> str:
    """
    Calls Qt's 'QString QNetworkDiskCachePrivate::uniqueFileName(const QUrl
    &url)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qnetworkdiskcacheprivate.html#uniqueFileName

    Parameters
    ----------

    url : QUrl
      Passed on as a value: Qt reads the C++ QUrl, which stays Python's own.

    Returns
    -------

    str
      The text Qt gave back.
    """
    #  QString QNetworkDiskCachePrivate::uniqueFileName(const QUrl &url)
    return Rituals.callFrom(
        'QtNetwork',
        'ritual_ZN24QNetworkDiskCachePrivate14uniqueFileNameERK4QUrl',
        CuteMixin._valueOf(url),
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QNetworkDiskCachePrivate'

  #  A C++ QNetworkDiskCachePrivate Python makes is of a Cute++ class, in
  #  which Python can take functions over. This ritual hands one over; see
  #  'CuteMixin._takeOver'.
  __take_ritual__ = 'ritual_take_QNetworkDiskCachePrivate'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QNetworkDiskCachePrivate, each read and written
  #  by rituals of its own. A member that is a value of a class is read in
  #  place: what reading it gives stands for the member itself, so a change
  #  made through it changes this object, as in C++. One that cannot be
  #  changed has no function writing it, and writing it is refused.
  cacheDirectory = Field()
  dataDirectory = Field()
  maximumCacheSize = Field()
  currentCacheSize = Field()
  inserting = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @cacheDirectory.GET
  def _getCacheDirectory(self) -> str:
    """
    Reads Qt's data member 'QString
    QNetworkDiskCachePrivate::cacheDirectory'.
    """
    #  reads the data member QString QNetworkDiskCachePrivate::cacheDirectory
    return self.uglySide.call(
        'ritual_get_24QNetworkDiskCachePrivate14cacheDirectory',
    )

  @dataDirectory.GET
  def _getDataDirectory(self) -> str:
    """
    Reads Qt's data member 'QString QNetworkDiskCachePrivate::dataDirectory'.
    """
    #  reads the data member QString QNetworkDiskCachePrivate::dataDirectory
    return self.uglySide.call(
        'ritual_get_24QNetworkDiskCachePrivate13dataDirectory',
    )

  @maximumCacheSize.GET
  def _getMaximumCacheSize(self) -> int:
    """
    Reads Qt's data member 'qint64
    QNetworkDiskCachePrivate::maximumCacheSize'.
    """
    #  reads the data member qint64
    #      QNetworkDiskCachePrivate::maximumCacheSize
    return self.uglySide.call(
        'ritual_get_24QNetworkDiskCachePrivate16maximumCacheSize',
    )

  @currentCacheSize.GET
  def _getCurrentCacheSize(self) -> int:
    """
    Reads Qt's data member 'qint64
    QNetworkDiskCachePrivate::currentCacheSize'.
    """
    #  reads the data member qint64
    #      QNetworkDiskCachePrivate::currentCacheSize
    return self.uglySide.call(
        'ritual_get_24QNetworkDiskCachePrivate16currentCacheSize',
    )

  @inserting.GET
  def _getInserting(self) -> QHash[QIODevice, QCacheItem]:
    """
    Reads Qt's data member 'QHash<QIODevice *, QCacheItem *>
    QNetworkDiskCachePrivate::inserting' in place: what it gives stands for
    the member itself, and a change made through it changes this
    QNetworkDiskCachePrivate. It keeps this object alive while it is held.
    """
    #  reads the data member QHash<QIODevice *, QCacheItem *>
    #      QNetworkDiskCachePrivate::inserting
    address = self.uglySide.call(
        'ritual_get_24QNetworkDiskCachePrivate9inserting',
    )
    from . import QCacheItem
    return QHash[QIODevice, QCacheItem]._cuteInside(address, self)

  @overload(QUrl)
  def cacheFileName(self, url: QUrl) -> str:
    """
    Calls Qt's 'QString QNetworkDiskCachePrivate::cacheFileName(const QUrl
    &url) const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qnetworkdiskcacheprivate.html#cacheFileName

    Parameters
    ----------

    url : QUrl
      Passed on as a value: Qt reads the C++ QUrl, which stays Python's own.

    Returns
    -------

    str
      The text Qt gave back.
    """
    #  QString QNetworkDiskCachePrivate::cacheFileName(const QUrl &url) const
    return self.uglySide.call(
        'ritual_ZNK24QNetworkDiskCachePrivate13cacheFileNameERK4QUrl',
        self._valueOf(url),
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @cacheDirectory.SET
  def _setCacheDirectory(self, value: str) -> None:
    """
    Writes Qt's data member 'QString
    QNetworkDiskCachePrivate::cacheDirectory'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    if not isinstance(value, str):
      raise TypeException('cacheDirectory', value, str)
    #  writes the data member QString
    #      QNetworkDiskCachePrivate::cacheDirectory
    self.uglySide.call(
        'ritual_set_24QNetworkDiskCachePrivate14cacheDirectory', value,
    )

  @dataDirectory.SET
  def _setDataDirectory(self, value: str) -> None:
    """
    Writes Qt's data member 'QString
    QNetworkDiskCachePrivate::dataDirectory'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    if not isinstance(value, str):
      raise TypeException('dataDirectory', value, str)
    #  writes the data member QString QNetworkDiskCachePrivate::dataDirectory
    self.uglySide.call(
        'ritual_set_24QNetworkDiskCachePrivate13dataDirectory', value,
    )

  @maximumCacheSize.SET
  def _setMaximumCacheSize(self, value: int) -> None:
    """
    Writes Qt's data member 'qint64
    QNetworkDiskCachePrivate::maximumCacheSize'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('maximumCacheSize', value, int)
    #  writes the data member qint64
    #      QNetworkDiskCachePrivate::maximumCacheSize
    self.uglySide.call(
        'ritual_set_24QNetworkDiskCachePrivate16maximumCacheSize', value,
    )

  @currentCacheSize.SET
  def _setCurrentCacheSize(self, value: int) -> None:
    """
    Writes Qt's data member 'qint64
    QNetworkDiskCachePrivate::currentCacheSize'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('currentCacheSize', value, int)
    #  writes the data member qint64
    #      QNetworkDiskCachePrivate::currentCacheSize
    self.uglySide.call(
        'ritual_set_24QNetworkDiskCachePrivate16currentCacheSize', value,
    )

  @inserting.SET
  def _setInserting(self, value: QHash[QIODevice, QCacheItem]) -> None:
    """
    Writes Qt's data member 'QHash<QIODevice *, QCacheItem *>
    QNetworkDiskCachePrivate::inserting'. Anything but what the member holds
    is refused with 'TypeException'.
    """
    from . import QCacheItem
    if isinstance(value, (list, tuple)):
      value = QHash[QIODevice, QCacheItem](value)
    if not isinstance(value, QHash[QIODevice, QCacheItem]):
      raise TypeException('inserting', value, QHash[QIODevice, QCacheItem])
    #  writes the data member QHash<QIODevice *, QCacheItem *>
    #      QNetworkDiskCachePrivate::inserting
    self.uglySide.call(
        'ritual_set_24QNetworkDiskCachePrivate9inserting',
        self._valueOf(value),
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
    Notes what was given, for Qt's
    'QNetworkDiskCachePrivate::QNetworkDiskCachePrivate()', which is called
    at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qnetworkdiskcacheprivate.html
    """
    #  QNetworkDiskCachePrivate::QNetworkDiskCachePrivate()
    self._noteCreation(QNetworkDiskCachePrivate, lambda: Rituals.callFrom(
        'QtNetwork', 'ritual_ZN24QNetworkDiskCachePrivateC1Ev',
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
  def removeFile(self, file: str) -> bool:
    """
    Calls Qt's 'bool QNetworkDiskCachePrivate::removeFile(const QString
    &file)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qnetworkdiskcacheprivate.html#removeFile

    Parameters
    ----------

    file : str
      Passed on as it is: a QString is made of it for the call.
    """
    #  bool QNetworkDiskCachePrivate::removeFile(const QString &file)
    return self.uglySide.call(
        'ritual_ZN24QNetworkDiskCachePrivate10removeFileERK7QString', file,
    )

  @overload(QCacheItem)
  @overload(NoneType)
  def storeItem(self, item: Optional[QCacheItem]) -> None:
    """
    Calls Qt's 'void QNetworkDiskCachePrivate::storeItem(QCacheItem *item)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qnetworkdiskcacheprivate.html#storeItem

    Parameters
    ----------

    item : Optional[QCacheItem]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QNetworkDiskCachePrivate::storeItem(QCacheItem *item)
    self.uglySide.call(
        'ritual_ZN24QNetworkDiskCachePrivate9storeItemEP10QCacheItem',
        self._addressOf(item),
    )

  def prepareLayout(self) -> None:
    """
    Calls Qt's 'void QNetworkDiskCachePrivate::prepareLayout()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qnetworkdiskcacheprivate.html#prepareLayout
    """
    #  void QNetworkDiskCachePrivate::prepareLayout()
    self.uglySide.call(
        'ritual_ZN24QNetworkDiskCachePrivate13prepareLayoutEv',
    )

  def q_func(self) -> Optional[QNetworkDiskCache]:
    """
    Calls Qt's 'QNetworkDiskCache *QNetworkDiskCachePrivate::q_func()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qnetworkdiskcacheprivate.html#q_func

    Returns
    -------

    Optional[QNetworkDiskCache]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QNetworkDiskCache *QNetworkDiskCachePrivate::q_func()
    address = self.uglySide.call(
        'ritual_ZN24QNetworkDiskCachePrivate6q_funcEv',
    )
    from . import QNetworkDiskCache
    return QNetworkDiskCache._cuteAt(address)

  @staticmethod
  def crc32(*__, **_) -> Never:
    """
    Qt's 'quint32 QNetworkDiskCachePrivate::crc32(const char *data, uint
    len)': cannot be called and cannot be called through the meta-object and
    cannot be copied: no header file has its code, Qt's source does not mark
    it or its class for use from outside Qt or writes it 'inline' or nowhere,
    and it is no signal, slot or invokable function giving back nothing, of a
    class built on QObject, and Qt's source has no code for it that could be
    told from the rest.
    """
    raise NotImplementedError(
        "'QNetworkDiskCachePrivate.crc32' has no cute function yet. Qt's "
        "'quint32 QNetworkDiskCachePrivate::crc32(const char *data, uint "
        "len)': cannot be called and cannot be called through the "
        "meta-object and cannot be copied: no header file has its code, "
        "Qt's source does not mark it or its class for use from outside Qt "
        "or writes it 'inline' or nowhere, and it is no signal, slot or "
        "invokable function giving back nothing, of a class built on "
        "QObject, and Qt's source has no code for it that could be told "
        "from the rest.")
