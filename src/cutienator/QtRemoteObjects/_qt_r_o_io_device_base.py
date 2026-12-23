"""
QtROIoDeviceBase binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtRemoteObjects/qconnectionfactories.h, Qt 6.12.0. Changes made here are
#  lost, save 'read' and the class docstring, written by hand on 2026-12-12
#  and kept by hand; see bin/dev_tooling/by_hand.txt. So are, for the
#  ledger's P247: '_needConnection', 'bytesAvailable', 'write' and 'read',
#  written by hand on 2026-12-23.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.dispatch import overload

from ..cute import AbstractCute, CuteMixin, WAIT
from ..occult import Rituals
from ..QtCore import QObject, QSet

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Optional, Tuple

  from ..QtCore import QByteArray, QIODevice, QMetaObject
  from .. import QtRemoteObjects
else:
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  QByteArray = WAIT['QByteArray']

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class QtROIoDeviceBase(QObject):
  """
  The cute side of Qt's QtROIoDeviceBase: a plain Python object standing in
  front of one C++ QtROIoDeviceBase.

  It is built on the cute 'QObject', as Qt's QtROIoDeviceBase is built on
  Qt's QObject, and has everything that class has.

  What exists
  -----------

  Every function of Qt's QtROIoDeviceBase that has a ritual and that Python
  can call so far, 17 names in all: 'metaObject', 'tr', 'write', 'isOpen',
  'close', 'bytesAvailable', 'connection', 'initializeDataStream',
  'isClosing', 'addSource', 'removeSource', 'remoteObjects', 'readyRead',
  'disconnected', 'deviceType', 'doClose', 'read'. It can be made from
  Python, in 1 way; see '__init__'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'void *QtROIoDeviceBase::qt_metacast(const char *a0)': one of Qt's
    own inner workings.
  - Qt's 'int QtROIoDeviceBase::qt_metacall(QMetaObject::Call a0, int a1,
    void **a2)': one of Qt's own inner workings.
  - Qt's 'QtROIoDeviceBase::~QtROIoDeviceBase()': the destructor: Python
    never removes a C++ QtROIoDeviceBase.

  What has no ritual
  ------------------

  7 of the 29 functions Qt declares: 5 not a gap; 2 forbidden.

  What to expect
  --------------

  - The C++ QtROIoDeviceBase is created at the first use, not by
    'QtROIoDeviceBase(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++ QtROIoDeviceBase.
  - Qt tells when it has removed the C++ QtROIoDeviceBase. Every call on the
    cute object, and every use of it as an argument, then raises
    'RuntimeError', and nothing reaches C++.
  - 'read', whose two arguments Qt writes into, is written by hand: it takes
    none, and gives them back after the answer, '(done, packetType, name) =
    device.read()'.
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
    Calls Qt's 'QString QtROIoDeviceBase::tr(const char *s, const char *c,
    int n)'.

    Qt's own words: https://doc.qt.io/qt-6/qtroiodevicebase.html#tr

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
    #  QString QtROIoDeviceBase::tr(const char *s, const char *c, int n)
    return Rituals.callFrom(
        'QtRemoteObjects', 'ritual_ZN16QtROIoDeviceBase2trEPKcS1_i',
        CuteMixin._bytesOf(s), CuteMixin._bytesOf(c), n,
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QtROIoDeviceBase'
  #  The signals Qt declares in QtROIoDeviceBase, by name; 'MetaCute' makes
  #  each a 'Signal'.
  __qt_signals__ = ('readyRead', 'disconnected')

  #  A C++ QtROIoDeviceBase Python makes is of a Cute++ class, in which
  #  Python can take functions over. This ritual hands one over; see
  #  'CuteMixin._takeOver'.
  __take_ritual__ = 'ritual_take_QtROIoDeviceBase'

  #  The functions Qt calls itself that QtROIoDeviceBase is the first to
  #  declare. A class of a program built on it can write one anew, and Qt
  #  then calls that. For each name: the key C++ knows the function by, what
  #  it gives, and what it takes.
  __virtual_functions__ = {
      'write': (
          ('_ZN16QtROIoDeviceBase5writeERK10QByteArray',
           ('nothing', 'nothing', ''),
           (
               ('address', 'value', 'QtCore:QByteArray'),
           )),
          ('_ZN16QtROIoDeviceBase5writeERK10QByteArrayx',
           ('nothing', 'nothing', ''),
           (
               ('address', 'value', 'QtCore:QByteArray'),
               ('long long', 'number', ''),
           )),
      ),
      'isOpen': (
          ('_ZNK16QtROIoDeviceBase6isOpenEv',
           ('bool', 'number', ''),
           ()),
      ),
      'close': (
          ('_ZN16QtROIoDeviceBase5closeEv',
           ('nothing', 'nothing', ''),
           ()),
      ),
      'bytesAvailable': (
          ('_ZNK16QtROIoDeviceBase14bytesAvailableEv',
           ('long long', 'number', ''),
           ()),
      ),
      'connection': (
          ('_ZNK16QtROIoDeviceBase10connectionEv',
           ('address', 'address', 'QtCore:QIODevice'),
           ()),
      ),
      'deviceType': (
          ('_ZNK16QtROIoDeviceBase10deviceTypeEv',
           ('address', 'text', ''),
           ()),
      ),
      'doClose': (
          ('_ZN16QtROIoDeviceBase7doCloseEv',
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
    Calls Qt's 'const QMetaObject *QtROIoDeviceBase::metaObject() const'.

    Qt's own words: https://doc.qt.io/qt-6/qtroiodevicebase.html#metaObject

    Returns
    -------

    Optional[QMetaObject]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  const QMetaObject *QtROIoDeviceBase::metaObject() const
    address = self.uglySide.call(
        'ritual_ZNK16QtROIoDeviceBase10metaObjectEv',
    )
    from ..QtCore import QMetaObject
    return QMetaObject._cuteAt(address)

  def isOpen(self) -> bool:
    """
    Calls Qt's 'bool QtROIoDeviceBase::isOpen() const'.

    Qt's own words: https://doc.qt.io/qt-6/qtroiodevicebase.html#isOpen
    """
    #  bool QtROIoDeviceBase::isOpen() const
    ritual = 'ritual_ZNK16QtROIoDeviceBase6isOpenEv'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZNK16QtROIoDeviceBase6isOpenEv'
    return self.uglySide.call(ritual)

  def _needConnection(self) -> None:
    """
    Refuses what Qt does through the QIODevice of the connection where there
    is none. Written by hand on 2026-12-23 (the ledger's P247).

    Raises
    ------

    RuntimeError
      'connection()' gives None.
    """
    if self._askVirtual('connection') is None:
      infoSpec = """%r has no connection to read from or to write to."""
      raise RuntimeError(' '.join((infoSpec % (self,)).split()))

  def bytesAvailable(self) -> int:
    """
    Calls Qt's 'qint64 QtROIoDeviceBase::bytesAvailable() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qtroiodevicebase.html#bytesAvailable
    """
    #  qint64 QtROIoDeviceBase::bytesAvailable() const
    self._needConnection()
    ritual = 'ritual_ZNK16QtROIoDeviceBase14bytesAvailableEv'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZNK16QtROIoDeviceBase14bytesAvailableEv'
    return self.uglySide.call(ritual)

  @AbstractCute
  def connection(self) -> Optional[QIODevice]:
    """
    Qt's 'QIODevice *QtROIoDeviceBase::connection() const', an abstract
    method: a class built on QtROIoDeviceBase writes it, and Qt calls what it
    wrote. No object is made of a class that leaves it unwritten; see
    'AbstractCute'. Called on an eldritch object, one Qt made of a class of
    its own that writes the method in C++, it calls Qt.

    Qt's own words: https://doc.qt.io/qt-6/qtroiodevicebase.html#connection

    Returns
    -------

    Optional[QIODevice]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.

    Raises
    ------

    NotImplementedError
      Called on an object of a class of a program built on QtROIoDeviceBase,
      as 'super().connection()': Qt has no 'connection' of its own to run.
    """
    #  QIODevice *QtROIoDeviceBase::connection() const
    if self.uglySide.isOurs():
      infoSpec = """Qt's QtROIoDeviceBase has no 'connection' of its own:
      it is an abstract method, which '%s' writes itself."""
      info = infoSpec % type(self).__name__
      raise NotImplementedError(' '.join(info.split()))
    address = self.uglySide.call(
        'ritual_ZNK16QtROIoDeviceBase10connectionEv',
    )
    from ..QtCore import QIODevice
    return QIODevice._cuteAt(address)

  def isClosing(self) -> bool:
    """
    Calls Qt's 'bool QtROIoDeviceBase::isClosing() const'.

    Qt's own words: https://doc.qt.io/qt-6/qtroiodevicebase.html#isClosing
    """
    #  bool QtROIoDeviceBase::isClosing() const
    return self.uglySide.call('ritual_ZNK16QtROIoDeviceBase9isClosingEv')

  def remoteObjects(self) -> QSet[str]:
    """
    Calls Qt's 'QSet<QString> QtROIoDeviceBase::remoteObjects() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qtroiodevicebase.html#remoteObjects

    Returns
    -------

    QSet[str]
      A new cute set around the copy Qt gave back. Python owns it.
    """
    #  QSet<QString> QtROIoDeviceBase::remoteObjects() const
    address = self.uglySide.call(
        'ritual_ZNK16QtROIoDeviceBase13remoteObjectsEv',
    )
    return QSet[str]._cuteOwning(address)

  @AbstractCute
  def deviceType(self) -> str:
    """
    Qt's 'QString QtROIoDeviceBase::deviceType() const', an abstract method:
    a class built on QtROIoDeviceBase writes it, and Qt calls what it wrote.
    No object is made of a class that leaves it unwritten; see
    'AbstractCute'. Called on an eldritch object, one Qt made of a class of
    its own that writes the method in C++, it calls Qt.

    Qt's own words: https://doc.qt.io/qt-6/qtroiodevicebase.html#deviceType

    Returns
    -------

    str
      The text Qt gave back.

    Raises
    ------

    NotImplementedError
      Called on an object of a class of a program built on QtROIoDeviceBase,
      as 'super().deviceType()': Qt has no 'deviceType' of its own to run.
    """
    #  QString QtROIoDeviceBase::deviceType() const
    if self.uglySide.isOurs():
      infoSpec = """Qt's QtROIoDeviceBase has no 'deviceType' of its own:
      it is an abstract method, which '%s' writes itself."""
      info = infoSpec % type(self).__name__
      raise NotImplementedError(' '.join(info.split()))
    return self.uglySide.call('ritual_ZNK16QtROIoDeviceBase10deviceTypeEv')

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
    Calls Qt's 'QtROIoDeviceBase::QtROIoDeviceBase(QObject *parent)' at once:
    Qt watches the object from then on.

    Qt's own words:
    https://doc.qt.io/qt-6/qtroiodevicebase.html#QtROIoDeviceBase

    Parameters
    ----------

    parent : Optional[QObject]
      Passed on as the address of its C++ object. None is passed on as no
      object. May be left out, as in Qt: it is then None.
    """
    #  QtROIoDeviceBase::QtROIoDeviceBase(QObject *parent)
    self._noteCreation(QtROIoDeviceBase, lambda: Rituals.callFrom(
        'QtRemoteObjects', 'ritual_ZN16QtROIoDeviceBaseC1EP7QObject',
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

  @overload(QByteArray)
  def write(self, data: QByteArray) -> None:
    """
    Calls Qt's 'void QtROIoDeviceBase::write(const QByteArray &data)'.

    Qt's own words: https://doc.qt.io/qt-6/qtroiodevicebase.html#write

    Parameters
    ----------

    data : QByteArray
      Passed on as a value: Qt reads the C++ QByteArray, which stays Python's
      own.
    """
    #  void QtROIoDeviceBase::write(const QByteArray &data)
    self._needConnection()
    ritual = 'ritual_ZN16QtROIoDeviceBase5writeERK10QByteArray'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZN16QtROIoDeviceBase5writeERK10QByteArray'
    self.uglySide.call(ritual, self._valueOf(data))

  @overload(QByteArray, int)
  def write(self, data: QByteArray, size: int) -> None:
    """
    Calls Qt's 'void QtROIoDeviceBase::write(const QByteArray &data, qint64
    a1)'.

    Qt's own words: https://doc.qt.io/qt-6/qtroiodevicebase.html#write

    Parameters
    ----------

    data : QByteArray
      Passed on as a value: Qt reads the C++ QByteArray, which stays Python's
      own.

    size : int
      Passed on as it is.
    """
    #  void QtROIoDeviceBase::write(const QByteArray &data, qint64 a1)
    if not 0 <= size <= len(data):
      infoSpec = """There are %d bytes to write, not %d."""
      raise ValueError(' '.join((infoSpec % (len(data), size)).split()))
    self._needConnection()
    ritual = 'ritual_ZN16QtROIoDeviceBase5writeERK10QByteArrayx'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZN16QtROIoDeviceBase5writeERK10QByteArrayx'
    self.uglySide.call(ritual, self._valueOf(data), size)

  def close(self) -> None:
    """
    Calls Qt's 'void QtROIoDeviceBase::close()'.

    Qt's own words: https://doc.qt.io/qt-6/qtroiodevicebase.html#close
    """
    #  void QtROIoDeviceBase::close()
    ritual = 'ritual_ZN16QtROIoDeviceBase5closeEv'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZN16QtROIoDeviceBase5closeEv'
    self.uglySide.call(ritual)

  def initializeDataStream(self) -> None:
    """
    Calls Qt's 'void QtROIoDeviceBase::initializeDataStream()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qtroiodevicebase.html#initializeDataStream
    """
    #  void QtROIoDeviceBase::initializeDataStream()
    self.uglySide.call('ritual_ZN16QtROIoDeviceBase20initializeDataStreamEv')

  @overload(str)
  def addSource(self, name: str) -> None:
    """
    Calls Qt's 'void QtROIoDeviceBase::addSource(const QString &a0)'.

    Qt's own words: https://doc.qt.io/qt-6/qtroiodevicebase.html#addSource

    Parameters
    ----------

    name : str
      Passed on as it is: a QString is made of it for the call.
    """
    #  void QtROIoDeviceBase::addSource(const QString &a0)
    self.uglySide.call(
        'ritual_ZN16QtROIoDeviceBase9addSourceERK7QString', name,
    )

  @overload(str)
  def removeSource(self, name: str) -> None:
    """
    Calls Qt's 'void QtROIoDeviceBase::removeSource(const QString &a0)'.

    Qt's own words: https://doc.qt.io/qt-6/qtroiodevicebase.html#removeSource

    Parameters
    ----------

    name : str
      Passed on as it is: a QString is made of it for the call.
    """
    #  void QtROIoDeviceBase::removeSource(const QString &a0)
    self.uglySide.call(
        'ritual_ZN16QtROIoDeviceBase12removeSourceERK7QString', name,
    )

  def readyRead(self) -> None:
    """
    Calls Qt's 'void QtROIoDeviceBase::readyRead()'.

    Qt's own words: https://doc.qt.io/qt-6/qtroiodevicebase.html#readyRead
    """
    #  void QtROIoDeviceBase::readyRead()
    self.uglySide.call('ritual_ZN16QtROIoDeviceBase9readyReadEv')

  def disconnected(self) -> None:
    """
    Calls Qt's 'void QtROIoDeviceBase::disconnected()'.

    Qt's own words: https://doc.qt.io/qt-6/qtroiodevicebase.html#disconnected
    """
    #  void QtROIoDeviceBase::disconnected()
    self.uglySide.call('ritual_ZN16QtROIoDeviceBase12disconnectedEv')

  @AbstractCute
  def doClose(self) -> None:
    """
    Qt's 'void QtROIoDeviceBase::doClose()', an abstract method: a class
    built on QtROIoDeviceBase writes it, and Qt calls what it wrote. No
    object is made of a class that leaves it unwritten; see 'AbstractCute'.
    Called on an eldritch object, one Qt made of a class of its own that
    writes the method in C++, it calls Qt.

    Qt's own words: https://doc.qt.io/qt-6/qtroiodevicebase.html#doClose

    Raises
    ------

    NotImplementedError
      Called on an object of a class of a program built on QtROIoDeviceBase,
      as 'super().doClose()': Qt has no 'doClose' of its own to run.
    """
    #  void QtROIoDeviceBase::doClose()
    if self.uglySide.isOurs():
      infoSpec = """Qt's QtROIoDeviceBase has no 'doClose' of its own: it
      is an abstract method, which '%s' writes itself."""
      info = infoSpec % type(self).__name__
      raise NotImplementedError(' '.join(info.split()))
    self.uglySide.call('ritual_ZN16QtROIoDeviceBase7doCloseEv')

  def read(
      self) -> Tuple[bool, QtRemoteObjects.QRemoteObjectPacketTypeEnum, str]:
    """
    Calls Qt's 'bool
    QtROIoDeviceBase::read(QtRemoteObjects::QRemoteObjectPacketTypeEnum &a0,
    QString &a1)': reads the head of the next packet from the data stream on
    'connection()' (see 'initializeDataStream'), once the whole packet has
    come. Written by hand on 2026-12-12: Qt writes the type of the packet
    and the name of the object it is for into its two arguments, so they
    are no arguments in Python and come back after the answer, as a tuple:
    '(done, packetType, name) = device.read()'. On the ritual
    RitualGenerator writes, handed the address of a C 'int', which holds
    the enum on every system (its members are 0 to 11), and of a QString
    Python made; both start as C++ callers start them, 'Invalid' and empty.

    Qt's own words: https://doc.qt.io/qt-6/qtroiodevicebase.html#read

    Returns
    -------

    Tuple[bool, QtRemoteObjects.QRemoteObjectPacketTypeEnum, str]
      Whether a whole packet of a type Qt knows was read; its type,
      'Invalid' where no packet was read or Qt knew no such type; and the
      name of the object it is for, '' where none was read or the packet,
      an 'ObjectList', names none.
    """
    #  Brought in here: ClassGenerator keeps a function written by hand,
    #  and not a line at the top of the file bringing in for it.
    self._needConnection()
    import ctypes
    from ..QtCore import QString
    from .. import QtRemoteObjects
    packetEnum = QtRemoteObjects.QRemoteObjectPacketTypeEnum
    packetType = ctypes.c_int(packetEnum.Invalid.value)
    name = QString()
    #  bool QtROIoDeviceBase::read(
    #      QtRemoteObjects::QRemoteObjectPacketTypeEnum &a0, QString &a1)
    done = self.uglySide.call(
        'ritual_ZN16QtROIoDeviceBase4readERN15QtRemoteObjects27QRemoteObjec'
        'tPacketTypeEnumER7QString',
        ctypes.addressof(packetType), self._valueOf(name),
    )
    return done, packetEnum(packetType.value), str(name)
