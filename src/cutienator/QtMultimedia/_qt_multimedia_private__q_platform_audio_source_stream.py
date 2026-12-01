"""
QtMultimediaPrivate::QPlatformAudioSourceStream binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtMultimedia/6.12.0/QtMultimedia/private/qaudiosystem_platform_stream_support_p.h,
#  Qt 6.12.0. Changes made here are lost.
#
#  Qt means QtMultimediaPrivate::QPlatformAudioSourceStream to be private: it
#  declares the class in a header it calls private. cutienator does not care.
#  Qt hands objects of the class out all the same, and a class we are handed
#  is a class we have.
from __future__ import annotations

import ctypes
from typing import TYPE_CHECKING

from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.waitaminute import TypeException

from ..cute import WAIT
from ..QtCore import QMetaObject
from . import QtMultimediaPrivate

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Never, Optional

  from ..QtCore import QIODevice, QThread
else:
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  QIODevice = WAIT['QIODevice']

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class QPlatformAudioSourceStream(QtMultimediaPrivate.QPlatformAudioIOStream):
  """
  The cute side of Qt's QtMultimediaPrivate::QPlatformAudioSourceStream: a
  plain Python object standing in front of one C++
  QtMultimediaPrivate::QPlatformAudioSourceStream.

  It is built on the cute 'QtMultimediaPrivate::QPlatformAudioIOStream', as
  Qt's QtMultimediaPrivate::QPlatformAudioSourceStream is built on Qt's
  QtMultimediaPrivate::QPlatformAudioIOStream, and has everything that class
  has.

  What exists
  -----------

  Every function of Qt's QtMultimediaPrivate::QPlatformAudioSourceStream that
  has a ritual and that Python can call so far, 12 names in all:
  'bytesReady', 'processedDuration', 'setQIODevice',
  'createQIODeviceConnections', 'disconnectQIODeviceConnections',
  'createRingbufferReaderDevice', 'pushToIODevice',
  'deviceIsRingbufferReader', 'finalizeQIODevice', 'emptyRingbuffer',
  'updateStreamIdle', 'thread'. None can be made from Python: one comes out
  of a function of another class that gives one back. The data members of
  Qt's QtMultimediaPrivate::QPlatformAudioSourceStream that Python can read
  are attributes, 3 in all: 'm_device', 'm_ringbufferHasDataConnection',
  'm_ringbufferIsFullConnection'; see the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QtMultimediaPrivate::QPlatformAudioSourceStream::
    QPlatformAudioSourceStream(QAudioDevice a0, const QAudioFormat &a1,
    std::optional<int> ringbufferSize, std::optional<NativePeriodFrames>
    nativePeriodFrames, float volume)': names the enum
    'QtMultimediaPrivate::NativePeriodFrames', whose class cannot be named
    here.
  - Qt's 'QtMultimediaPrivate::QPlatformAudioSourceStream::
    ~QPlatformAudioSourceStream()': the destructor: Python never removes a
    C++ QtMultimediaPrivate::QPlatformAudioSourceStream.

  What has no ritual
  ------------------

  8 of the 22 functions Qt declares: 4 forbidden; 2 a template; 2 the
  compiler refuses its ritual as it would be written here.

  What to expect
  --------------

  - The C++ QtMultimediaPrivate::QPlatformAudioSourceStream is created at the
    first use, not by 'QtMultimediaPrivate::QPlatformAudioSourceStream(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++
    QtMultimediaPrivate::QPlatformAudioSourceStream.
  - Each name of Qt's QtMultimediaPrivate::QPlatformAudioSourceStream that
    has no cute function yet, '__init__', 'convertFromNative',
    'handleIOError', 'invokeOnAppThread', 'process', holds a function that
    raises 'NotImplementedError', and its docstring says why.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QtMultimediaPrivate::QPlatformAudioSourceStream'

  #  A C++ QtMultimediaPrivate::QPlatformAudioSourceStream Python makes is of
  #  a C++ class of ours, in which Python can take functions over. This
  #  ritual hands one over; see 'CuteMixin._takeOver'.
  __take_ritual__ = 'ritual_take_QtMultimediaPrivate_QPlatformAudioSourceStream'

  #  The functions Qt calls itself that
  #  QtMultimediaPrivate::QPlatformAudioSourceStream is the first to declare.
  #  A class of a program built on it can write one anew, and Qt then calls
  #  that. For each name: the key C++ knows the function by, what it gives,
  #  and what it takes.
  __virtual_functions__ = {
      'updateStreamIdle': (
          ('_ZN19QtMultimediaPrivate26QPlatformAudioSourceStream16updateStr'
           'eamIdleEb',
           ('nothing', 'nothing', ''),
           (
               ('bool', 'number', ''),
           )),
      ),
  }

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's
  #  QtMultimediaPrivate::QPlatformAudioSourceStream, each read and written
  #  by rituals of its own. A member that is a value of a class is read in
  #  place: what reading it gives stands for the member itself, so a change
  #  made through it changes this object, as in C++. One that cannot be
  #  changed has no function writing it, and writing it is refused.
  m_device = Field()
  m_ringbufferHasDataConnection = Field()
  m_ringbufferIsFullConnection = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_device.GET
  def _getM_device(self) -> Optional[QIODevice]:
    """
    Reads Qt's data member 'QIODevice *
    QtMultimediaPrivate::QPlatformAudioSourceStream::m_device'.
    """
    #  reads the data member QIODevice *
    #      QtMultimediaPrivate::QPlatformAudioSourceStream::m_device
    address = self.uglySide.call(
        'ritual_get_19QtMultimediaPrivate26QPlatformAudioSourceStream8m_dev'
        'ice',
    )
    from ..QtCore import QIODevice
    return QIODevice._cuteAt(address)

  @m_ringbufferHasDataConnection.GET
  def _getM_ringbufferHasDataConnection(self) -> QMetaObject.Connection:
    """
    Reads Qt's data member 'QMetaObject::Connection
    QtMultimediaPrivate::QPlatformAudioSourceStream::m_ringbufferHasDataConnection'
    in place: what it gives stands for the member itself, and a change made
    through it changes this QtMultimediaPrivate::QPlatformAudioSourceStream.
    It keeps this object alive while it is held.
    """
    #  reads the data member QMetaObject::Connection
    #      QtMultimediaPrivate::QPlatformAudioSourceStream::
    #      m_ringbufferHasDataConnection
    address = self.uglySide.call(
        'ritual_get_19QtMultimediaPrivate26QPlatformAudioSourceStream29m_ri'
        'ngbufferHasDataConnection',
    )
    return QMetaObject.Connection._cuteInside(address, self)

  @m_ringbufferIsFullConnection.GET
  def _getM_ringbufferIsFullConnection(self) -> QMetaObject.Connection:
    """
    Reads Qt's data member 'QMetaObject::Connection
    QtMultimediaPrivate::QPlatformAudioSourceStream::m_ringbufferIsFullConnection'
    in place: what it gives stands for the member itself, and a change made
    through it changes this QtMultimediaPrivate::QPlatformAudioSourceStream.
    It keeps this object alive while it is held.
    """
    #  reads the data member QMetaObject::Connection
    #      QtMultimediaPrivate::QPlatformAudioSourceStream::
    #      m_ringbufferIsFullConnection
    address = self.uglySide.call(
        'ritual_get_19QtMultimediaPrivate26QPlatformAudioSourceStream28m_ri'
        'ngbufferIsFullConnection',
    )
    return QMetaObject.Connection._cuteInside(address, self)

  def bytesReady(self) -> int:
    """
    Calls Qt's 'qsizetype
    QtMultimediaPrivate::QPlatformAudioSourceStream::bytesReady() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qtmultimediaprivate-qplatformaudiosourcestream.html
    """
    #  qsizetype
    #      QtMultimediaPrivate::QPlatformAudioSourceStream::bytesReady()
    #      const
    return self.uglySide.call(
        'ritual_ZNK19QtMultimediaPrivate26QPlatformAudioSourceStream10bytes'
        'ReadyEv',
    )

  def processedDuration(self) -> int:
    """
    Calls Qt's 'std::chrono::microseconds
    QtMultimediaPrivate::QPlatformAudioSourceStream::processedDuration()
    const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qtmultimediaprivate-qplatformaudiosourcestream.html

    Returns
    -------

    int
      The span of time Qt gave back, as the number of its steps, each step as
      long as Qt's 'std::chrono::microseconds' says.
    """
    #  std::chrono::microseconds
    #      QtMultimediaPrivate::QPlatformAudioSourceStream::
    #      processedDuration() const
    return self.uglySide.call(
        'ritual_ZNK19QtMultimediaPrivate26QPlatformAudioSourceStream17proce'
        'ssedDurationEv',
    )

  def deviceIsRingbufferReader(self) -> bool:
    """
    Calls Qt's 'bool QtMultimediaPrivate::QPlatformAudioSourceStream::
    deviceIsRingbufferReader() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qtmultimediaprivate-qplatformaudiosourcestream.html
    """
    #  bool QtMultimediaPrivate::QPlatformAudioSourceStream::
    #      deviceIsRingbufferReader() const
    return self.uglySide.call(
        'ritual_ZNK19QtMultimediaPrivate26QPlatformAudioSourceStream24devic'
        'eIsRingbufferReaderEv',
    )

  def thread(self) -> Optional[QThread]:
    """
    Calls Qt's 'QThread
    *QtMultimediaPrivate::QPlatformAudioSourceStream::thread() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qtmultimediaprivate-qplatformaudiosourcestream.html

    Returns
    -------

    Optional[QThread]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QThread *QtMultimediaPrivate::QPlatformAudioSourceStream::thread()
    #      const
    address = self.uglySide.call(
        'ritual_ZNK19QtMultimediaPrivate26QPlatformAudioSourceStream6thread'
        'Ev',
    )
    from ..QtCore import QThread
    return QThread._cuteAt(address)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_device.SET
  def _setM_device(self, value: QIODevice) -> None:
    """
    Writes Qt's data member 'QIODevice *
    QtMultimediaPrivate::QPlatformAudioSourceStream::m_device'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    from ..QtCore import QIODevice
    if not isinstance(value, (QIODevice, NoneType)):
      raise TypeException('m_device', value, QIODevice, NoneType)
    #  writes the data member QIODevice *
    #      QtMultimediaPrivate::QPlatformAudioSourceStream::m_device
    self.uglySide.call(
        'ritual_set_19QtMultimediaPrivate26QPlatformAudioSourceStream8m_dev'
        'ice',
        self._addressOf(value),
    )

  @m_ringbufferHasDataConnection.SET
  def _setM_ringbufferHasDataConnection(
      self,
      value: QMetaObject.Connection,
  ) -> None:
    """
    Writes Qt's data member 'QMetaObject::Connection
    QtMultimediaPrivate::QPlatformAudioSourceStream::m_ringbufferHasDataConnection'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, QMetaObject.Connection):
      raise TypeException(
          'm_ringbufferHasDataConnection', value, QMetaObject.Connection)
    #  writes the data member QMetaObject::Connection
    #      QtMultimediaPrivate::QPlatformAudioSourceStream::
    #      m_ringbufferHasDataConnection
    self.uglySide.call(
        'ritual_set_19QtMultimediaPrivate26QPlatformAudioSourceStream29m_ri'
        'ngbufferHasDataConnection',
        self._valueOf(value),
    )

  @m_ringbufferIsFullConnection.SET
  def _setM_ringbufferIsFullConnection(
      self,
      value: QMetaObject.Connection,
  ) -> None:
    """
    Writes Qt's data member 'QMetaObject::Connection
    QtMultimediaPrivate::QPlatformAudioSourceStream::m_ringbufferIsFullConnection'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, QMetaObject.Connection):
      raise TypeException(
          'm_ringbufferIsFullConnection', value, QMetaObject.Connection)
    #  writes the data member QMetaObject::Connection
    #      QtMultimediaPrivate::QPlatformAudioSourceStream::
    #      m_ringbufferIsFullConnection
    self.uglySide.call(
        'ritual_set_19QtMultimediaPrivate26QPlatformAudioSourceStream28m_ri'
        'ngbufferIsFullConnection',
        self._valueOf(value),
    )

  @overload(QIODevice)
  @overload(NoneType)
  def setQIODevice(self, device: Optional[QIODevice]) -> None:
    """
    Calls Qt's 'void
    QtMultimediaPrivate::QPlatformAudioSourceStream::setQIODevice(QIODevice
    *device)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qtmultimediaprivate-qplatformaudiosourcestream.html

    Parameters
    ----------

    device : Optional[QIODevice]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QtMultimediaPrivate::QPlatformAudioSourceStream::setQIODevice(
    #      QIODevice *device)
    self.uglySide.call(
        'ritual_ZN19QtMultimediaPrivate26QPlatformAudioSourceStream12setQIO'
        'DeviceEP9QIODevice',
        self._addressOf(device),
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

  @staticmethod
  def __init__(*__, **_) -> Never:
    """
    Qt's 'QtMultimediaPrivate::QPlatformAudioSourceStream::
    QPlatformAudioSourceStream(QAudioDevice a0, const QAudioFormat &a1,
    std::optional<int> ringbufferSize, std::optional<NativePeriodFrames>
    nativePeriodFrames, float volume)': names the enum
    'QtMultimediaPrivate::NativePeriodFrames', whose class cannot be named
    here.
    """
    raise NotImplementedError(
        "'QtMultimediaPrivate.QPlatformAudioSourceStream.__init__' has no "
        "cute function yet. Qt's "
        "'QtMultimediaPrivate::QPlatformAudioSourceStream::QPlatformAudioSou"
        "rceStream(QAudioDevice a0, const QAudioFormat &a1, "
        "std::optional<int> ringbufferSize, "
        "std::optional<NativePeriodFrames> nativePeriodFrames, float "
        "volume)': names the enum "
        "'QtMultimediaPrivate::NativePeriodFrames', whose class cannot be "
        "named here.")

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

  @overload(QIODevice)
  @overload(NoneType)
  def createQIODeviceConnections(self, device: Optional[QIODevice]) -> None:
    """
    Calls Qt's 'void QtMultimediaPrivate::QPlatformAudioSourceStream::
    createQIODeviceConnections(QIODevice *device)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qtmultimediaprivate-qplatformaudiosourcestream.html

    Parameters
    ----------

    device : Optional[QIODevice]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QtMultimediaPrivate::QPlatformAudioSourceStream::
    #      createQIODeviceConnections(QIODevice *device)
    self.uglySide.call(
        'ritual_ZN19QtMultimediaPrivate26QPlatformAudioSourceStream26create'
        'QIODeviceConnectionsEP9QIODevice',
        self._addressOf(device),
    )

  def disconnectQIODeviceConnections(self) -> None:
    """
    Calls Qt's 'void QtMultimediaPrivate::QPlatformAudioSourceStream::
    disconnectQIODeviceConnections()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qtmultimediaprivate-qplatformaudiosourcestream.html
    """
    #  void QtMultimediaPrivate::QPlatformAudioSourceStream::
    #      disconnectQIODeviceConnections()
    self.uglySide.call(
        'ritual_ZN19QtMultimediaPrivate26QPlatformAudioSourceStream30discon'
        'nectQIODeviceConnectionsEv',
    )

  def createRingbufferReaderDevice(self) -> Optional[QIODevice]:
    """
    Calls Qt's 'QIODevice *QtMultimediaPrivate::QPlatformAudioSourceStream::
    createRingbufferReaderDevice()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qtmultimediaprivate-qplatformaudiosourcestream.html

    Returns
    -------

    Optional[QIODevice]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QIODevice *QtMultimediaPrivate::QPlatformAudioSourceStream::
    #      createRingbufferReaderDevice()
    address = self.uglySide.call(
        'ritual_ZN19QtMultimediaPrivate26QPlatformAudioSourceStream28create'
        'RingbufferReaderDeviceEv',
    )
    from ..QtCore import QIODevice
    return QIODevice._cuteAt(address)

  def pushToIODevice(self) -> None:
    """
    Calls Qt's 'void
    QtMultimediaPrivate::QPlatformAudioSourceStream::pushToIODevice()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qtmultimediaprivate-qplatformaudiosourcestream.html
    """
    #  void QtMultimediaPrivate::QPlatformAudioSourceStream::pushToIODevice()
    self.uglySide.call(
        'ritual_ZN19QtMultimediaPrivate26QPlatformAudioSourceStream14pushTo'
        'IODeviceEv',
    )

  @overload(QtMultimediaPrivate.QPlatformAudioIOStream.ShutdownPolicy)
  def finalizeQIODevice(
      self,
      shutdownPolicy: QtMultimediaPrivate.QPlatformAudioIOStream.ShutdownPolicy,
  ) -> None:
    """
    Calls Qt's 'void
    QtMultimediaPrivate::QPlatformAudioSourceStream::finalizeQIODevice(
    ShutdownPolicy a0)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qtmultimediaprivate-qplatformaudiosourcestream.html

    Parameters
    ----------

    shutdownPolicy : QtMultimediaPrivate.QPlatformAudioIOStream.ShutdownPolicy
      Passed on as its number.
    """
    #  void QtMultimediaPrivate::QPlatformAudioSourceStream::
    #      finalizeQIODevice(ShutdownPolicy a0)
    self.uglySide.call(
        'ritual_ZN19QtMultimediaPrivate26QPlatformAudioSourceStream17finali'
        'zeQIODeviceENS_22QPlatformAudioIOStream14ShutdownPolicyE',
        shutdownPolicy.value,
    )

  def emptyRingbuffer(self) -> None:
    """
    Calls Qt's 'void
    QtMultimediaPrivate::QPlatformAudioSourceStream::emptyRingbuffer()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qtmultimediaprivate-qplatformaudiosourcestream.html
    """
    #  void
    #      QtMultimediaPrivate::QPlatformAudioSourceStream::emptyRingbuffer()
    self.uglySide.call(
        'ritual_ZN19QtMultimediaPrivate26QPlatformAudioSourceStream15emptyR'
        'ingbufferEv',
    )

  @overload(bool)
  def updateStreamIdle(self, a0: bool) -> None:
    """
    Calls Qt's 'void
    QtMultimediaPrivate::QPlatformAudioSourceStream::updateStreamIdle(bool
    a0)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qtmultimediaprivate-qplatformaudiosourcestream.html

    Parameters
    ----------

    a0 : bool
      Passed on as it is.
    """
    #  void
    #      QtMultimediaPrivate::QPlatformAudioSourceStream::updateStreamIdle(
    #      bool a0)
    self.uglySide.call(
        'ritual_ZN19QtMultimediaPrivate26QPlatformAudioSourceStream16update'
        'StreamIdleEb',
        a0,
    )

  @staticmethod
  def convertFromNative(*__, **_) -> Never:
    """
    Qt's 'void (QSpan<const std::byte>, QSpan<std::byte>, float,
    NativeSampleFormat) noexcept __attribute__
    QtMultimediaPrivate::QPlatformAudioSourceStream::convertFromNative(
    QSpan<const std::byte> native, QSpan<std::byte> internal, float volume,
    NativeSampleFormat a3)': the compiler refuses its ritual as it would be
    written here: expected ')'.
    """
    raise NotImplementedError(
        "'QtMultimediaPrivate.QPlatformAudioSourceStream.convertFromNative' "
        "has no cute function yet. Qt's 'void (QSpan<const std::byte>, "
        "QSpan<std::byte>, float, NativeSampleFormat) noexcept "
        "__attribute__ "
        "QtMultimediaPrivate::QPlatformAudioSourceStream::convertFromNative("
        "QSpan<const std::byte> native, QSpan<std::byte> internal, float "
        "volume, NativeSampleFormat a3)': the compiler refuses its ritual "
        "as it would be written here: expected ')'.")

  @staticmethod
  def handleIOError(*__, **_) -> Never:
    """
    Qt's 'QtMultimediaPrivate::QPlatformAudioSourceStream::handleIOError': a
    template: a pattern and no single function.
    """
    raise NotImplementedError(
        "'QtMultimediaPrivate.QPlatformAudioSourceStream.handleIOError' has "
        "no cute function yet. Qt's "
        "'QtMultimediaPrivate::QPlatformAudioSourceStream::handleIOError': "
        "a template: a pattern and no single function.")

  @staticmethod
  def invokeOnAppThread(*__, **_) -> Never:
    """
    Qt's
    'QtMultimediaPrivate::QPlatformAudioSourceStream::invokeOnAppThread': a
    template: a pattern and no single function.
    """
    raise NotImplementedError(
        "'QtMultimediaPrivate.QPlatformAudioSourceStream.invokeOnAppThread' "
        "has no cute function yet. Qt's "
        "'QtMultimediaPrivate::QPlatformAudioSourceStream::invokeOnAppThread"
        "': a template: a pattern and no single function.")

  @staticmethod
  def process(*__, **_) -> Never:
    """
    Qt's 'uint64_t (QSpan<const std::byte>, qsizetype,
    std::optional<NativeSampleFormat>) noexcept __attribute__
    QtMultimediaPrivate::QPlatformAudioSourceStream::process(QSpan<const
    std::byte> hostBuffer, qsizetype numberOfFrames,
    std::optional<NativeSampleFormat> a2)': the compiler refuses its ritual
    as it would be written here: expected ')'.
    """
    raise NotImplementedError(
        "'QtMultimediaPrivate.QPlatformAudioSourceStream.process' has no "
        "cute function yet. Qt's 'uint64_t (QSpan<const std::byte>, "
        "qsizetype, std::optional<NativeSampleFormat>) noexcept "
        "__attribute__ "
        "QtMultimediaPrivate::QPlatformAudioSourceStream::process(QSpan<cons"
        "t std::byte> hostBuffer, qsizetype numberOfFrames, "
        "std::optional<NativeSampleFormat> a2)': the compiler refuses its "
        "ritual as it would be written here: expected ')'.")
