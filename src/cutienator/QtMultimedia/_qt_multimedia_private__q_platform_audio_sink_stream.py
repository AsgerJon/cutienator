"""
QtMultimediaPrivate::QPlatformAudioSinkStream binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtMultimedia/6.12.0/QtMultimedia/private/qaudiosystem_platform_stream_support_p.h,
#  Qt 6.12.0. Changes made here are lost.
#
#  Qt means QtMultimediaPrivate::QPlatformAudioSinkStream to be private: it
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


class QPlatformAudioSinkStream(QtMultimediaPrivate.QPlatformAudioIOStream):
  """
  The cute side of Qt's QtMultimediaPrivate::QPlatformAudioSinkStream: a
  plain Python object standing in front of one C++
  QtMultimediaPrivate::QPlatformAudioSinkStream.

  It is built on the cute 'QtMultimediaPrivate::QPlatformAudioIOStream', as
  Qt's QtMultimediaPrivate::QPlatformAudioSinkStream is built on Qt's
  QtMultimediaPrivate::QPlatformAudioIOStream, and has everything that class
  has.

  What exists
  -----------

  Every function of Qt's QtMultimediaPrivate::QPlatformAudioSinkStream that
  has a ritual and that Python can call so far, 12 names in all: 'bytesFree',
  'processedDuration', 'updateStreamIdle', 'createRingbufferWriterDevice',
  'setQIODevice', 'createQIODeviceConnections',
  'disconnectQIODeviceConnections', 'pullFromQIODevice', 'setIdleState',
  'stopIdleDetection', 'thread', 'pullFromQIODeviceImpl'. None can be made
  from Python: one comes out of a function of another class that gives one
  back. The data members of Qt's
  QtMultimediaPrivate::QPlatformAudioSinkStream that Python can read are
  attributes, 5 in all: 'm_device', 'm_streamIdleDetectionConnection',
  'm_ringbufferHasSpaceConnection', 'm_iodeviceHasNewDataConnection',
  'm_pullIODeviceReentrancyGuard'; see the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's
    'QtMultimediaPrivate::QPlatformAudioSinkStream::QPlatformAudioSinkStream(
    QAudioDevice a0, const QAudioFormat &a1, std::optional<int>
    ringbufferSize, std::optional<NativePeriodFrames> nativePeriodFrames,
    float volume)': names the enum 'QtMultimediaPrivate::NativePeriodFrames',
    whose class cannot be named here.
  - Qt's 'QtMultimediaPrivate::QPlatformAudioSinkStream::
    ~QPlatformAudioSinkStream()': the destructor: Python never removes a C++
    QtMultimediaPrivate::QPlatformAudioSinkStream.
  - Qt's 'bool
    QtMultimediaPrivate::QPlatformAudioSinkStream::isIdle(std::memory_order
    order) const': takes a type Python has no way to hand over yet.

  What has no ritual
  ------------------

  10 of the 25 functions Qt declares: 4 forbidden; 4 a template; 2 the
  compiler refuses its ritual as it would be written here.

  What to expect
  --------------

  - The C++ QtMultimediaPrivate::QPlatformAudioSinkStream is created at the
    first use, not by 'QtMultimediaPrivate::QPlatformAudioSinkStream(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++
    QtMultimediaPrivate::QPlatformAudioSinkStream.
  - Each name of Qt's QtMultimediaPrivate::QPlatformAudioSinkStream that has
    no cute function yet, '__init__', 'connectIdleHandler',
    'convertToNative', 'handleIOError', 'invokeOnAppThread', 'isIdle',
    'process', 'withPullIODeviceReentrancyGuard', holds a function that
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
  __qt_class__ = 'QtMultimediaPrivate::QPlatformAudioSinkStream'

  #  A C++ QtMultimediaPrivate::QPlatformAudioSinkStream Python makes is of a
  #  C++ class of ours, in which Python can take functions over. This ritual
  #  hands one over; see 'CuteMixin._takeOver'.
  __take_ritual__ = 'ritual_take_QtMultimediaPrivate_QPlatformAudioSinkStream'

  #  The functions Qt calls itself that
  #  QtMultimediaPrivate::QPlatformAudioSinkStream is the first to declare. A
  #  class of a program built on it can write one anew, and Qt then calls
  #  that. For each name: the key C++ knows the function by, what it gives,
  #  and what it takes.
  __virtual_functions__ = {
      'updateStreamIdle': (
          ('_ZN19QtMultimediaPrivate24QPlatformAudioSinkStream16updateStrea'
           'mIdleEb',
           ('nothing', 'nothing', ''),
           (
               ('bool', 'number', ''),
           )),
      ),
  }

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QtMultimediaPrivate::QPlatformAudioSinkStream,
  #  each read and written by rituals of its own. A member that is a value of
  #  a class is read in place: what reading it gives stands for the member
  #  itself, so a change made through it changes this object, as in C++. One
  #  that cannot be changed has no function writing it, and writing it is
  #  refused.
  m_device = Field()
  m_streamIdleDetectionConnection = Field()
  m_ringbufferHasSpaceConnection = Field()
  m_iodeviceHasNewDataConnection = Field()
  m_pullIODeviceReentrancyGuard = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_device.GET
  def _getM_device(self) -> Optional[QIODevice]:
    """
    Reads Qt's data member 'QIODevice *
    QtMultimediaPrivate::QPlatformAudioSinkStream::m_device'.
    """
    #  reads the data member QIODevice *
    #      QtMultimediaPrivate::QPlatformAudioSinkStream::m_device
    address = self.uglySide.call(
        'ritual_get_19QtMultimediaPrivate24QPlatformAudioSinkStream8m_devic'
        'e',
    )
    from ..QtCore import QIODevice
    return QIODevice._cuteAt(address)

  @m_streamIdleDetectionConnection.GET
  def _getM_streamIdleDetectionConnection(self) -> QMetaObject.Connection:
    """
    Reads Qt's data member 'QMetaObject::Connection
    QtMultimediaPrivate::QPlatformAudioSinkStream::m_streamIdleDetectionConnection'
    in place: what it gives stands for the member itself, and a change made
    through it changes this QtMultimediaPrivate::QPlatformAudioSinkStream. It
    keeps this object alive while it is held.
    """
    #  reads the data member QMetaObject::Connection
    #      QtMultimediaPrivate::QPlatformAudioSinkStream::
    #      m_streamIdleDetectionConnection
    address = self.uglySide.call(
        'ritual_get_19QtMultimediaPrivate24QPlatformAudioSinkStream31m_stre'
        'amIdleDetectionConnection',
    )
    return QMetaObject.Connection._cuteInside(address, self)

  @m_ringbufferHasSpaceConnection.GET
  def _getM_ringbufferHasSpaceConnection(self) -> QMetaObject.Connection:
    """
    Reads Qt's data member 'QMetaObject::Connection
    QtMultimediaPrivate::QPlatformAudioSinkStream::m_ringbufferHasSpaceConnection'
    in place: what it gives stands for the member itself, and a change made
    through it changes this QtMultimediaPrivate::QPlatformAudioSinkStream. It
    keeps this object alive while it is held.
    """
    #  reads the data member QMetaObject::Connection
    #      QtMultimediaPrivate::QPlatformAudioSinkStream::
    #      m_ringbufferHasSpaceConnection
    address = self.uglySide.call(
        'ritual_get_19QtMultimediaPrivate24QPlatformAudioSinkStream30m_ring'
        'bufferHasSpaceConnection',
    )
    return QMetaObject.Connection._cuteInside(address, self)

  @m_iodeviceHasNewDataConnection.GET
  def _getM_iodeviceHasNewDataConnection(self) -> QMetaObject.Connection:
    """
    Reads Qt's data member 'QMetaObject::Connection
    QtMultimediaPrivate::QPlatformAudioSinkStream::m_iodeviceHasNewDataConnection'
    in place: what it gives stands for the member itself, and a change made
    through it changes this QtMultimediaPrivate::QPlatformAudioSinkStream. It
    keeps this object alive while it is held.
    """
    #  reads the data member QMetaObject::Connection
    #      QtMultimediaPrivate::QPlatformAudioSinkStream::
    #      m_iodeviceHasNewDataConnection
    address = self.uglySide.call(
        'ritual_get_19QtMultimediaPrivate24QPlatformAudioSinkStream30m_iode'
        'viceHasNewDataConnection',
    )
    return QMetaObject.Connection._cuteInside(address, self)

  @m_pullIODeviceReentrancyGuard.GET
  def _getM_pullIODeviceReentrancyGuard(self) -> bool:
    """
    Reads Qt's data member 'bool
    QtMultimediaPrivate::QPlatformAudioSinkStream::m_pullIODeviceReentrancyGuard'.
    """
    #  reads the data member bool
    #      QtMultimediaPrivate::QPlatformAudioSinkStream::
    #      m_pullIODeviceReentrancyGuard
    return self.uglySide.call(
        'ritual_get_19QtMultimediaPrivate24QPlatformAudioSinkStream29m_pull'
        'IODeviceReentrancyGuard',
    )

  def bytesFree(self) -> int:
    """
    Calls Qt's 'quint64
    QtMultimediaPrivate::QPlatformAudioSinkStream::bytesFree() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qtmultimediaprivate-qplatformaudiosinkstream.html
    """
    #  quint64 QtMultimediaPrivate::QPlatformAudioSinkStream::bytesFree()
    #      const
    return self.uglySide.call(
        'ritual_ZNK19QtMultimediaPrivate24QPlatformAudioSinkStream9bytesFre'
        'eEv',
    )

  def processedDuration(self) -> int:
    """
    Calls Qt's 'std::chrono::microseconds
    QtMultimediaPrivate::QPlatformAudioSinkStream::processedDuration()
    const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qtmultimediaprivate-qplatformaudiosinkstream.html

    Returns
    -------

    int
      The span of time Qt gave back, as the number of its steps, each step as
      long as Qt's 'std::chrono::microseconds' says.
    """
    #  std::chrono::microseconds
    #      QtMultimediaPrivate::QPlatformAudioSinkStream::processedDuration()
    #      const
    return self.uglySide.call(
        'ritual_ZNK19QtMultimediaPrivate24QPlatformAudioSinkStream17process'
        'edDurationEv',
    )

  def thread(self) -> Optional[QThread]:
    """
    Calls Qt's 'QThread
    *QtMultimediaPrivate::QPlatformAudioSinkStream::thread() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qtmultimediaprivate-qplatformaudiosinkstream.html

    Returns
    -------

    Optional[QThread]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QThread *QtMultimediaPrivate::QPlatformAudioSinkStream::thread() const
    address = self.uglySide.call(
        'ritual_ZNK19QtMultimediaPrivate24QPlatformAudioSinkStream6threadEv',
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
    QtMultimediaPrivate::QPlatformAudioSinkStream::m_device'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    from ..QtCore import QIODevice
    if not isinstance(value, (QIODevice, NoneType)):
      raise TypeException('m_device', value, QIODevice, NoneType)
    #  writes the data member QIODevice *
    #      QtMultimediaPrivate::QPlatformAudioSinkStream::m_device
    self.uglySide.call(
        'ritual_set_19QtMultimediaPrivate24QPlatformAudioSinkStream8m_devic'
        'e',
        self._addressOf(value),
    )

  @m_streamIdleDetectionConnection.SET
  def _setM_streamIdleDetectionConnection(
      self,
      value: QMetaObject.Connection,
  ) -> None:
    """
    Writes Qt's data member 'QMetaObject::Connection
    QtMultimediaPrivate::QPlatformAudioSinkStream::m_streamIdleDetectionConnection'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, QMetaObject.Connection):
      raise TypeException(
          'm_streamIdleDetectionConnection', value, QMetaObject.Connection)
    #  writes the data member QMetaObject::Connection
    #      QtMultimediaPrivate::QPlatformAudioSinkStream::
    #      m_streamIdleDetectionConnection
    self.uglySide.call(
        'ritual_set_19QtMultimediaPrivate24QPlatformAudioSinkStream31m_stre'
        'amIdleDetectionConnection',
        self._valueOf(value),
    )

  @m_ringbufferHasSpaceConnection.SET
  def _setM_ringbufferHasSpaceConnection(
      self,
      value: QMetaObject.Connection,
  ) -> None:
    """
    Writes Qt's data member 'QMetaObject::Connection
    QtMultimediaPrivate::QPlatformAudioSinkStream::m_ringbufferHasSpaceConnection'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, QMetaObject.Connection):
      raise TypeException(
          'm_ringbufferHasSpaceConnection', value, QMetaObject.Connection)
    #  writes the data member QMetaObject::Connection
    #      QtMultimediaPrivate::QPlatformAudioSinkStream::
    #      m_ringbufferHasSpaceConnection
    self.uglySide.call(
        'ritual_set_19QtMultimediaPrivate24QPlatformAudioSinkStream30m_ring'
        'bufferHasSpaceConnection',
        self._valueOf(value),
    )

  @m_iodeviceHasNewDataConnection.SET
  def _setM_iodeviceHasNewDataConnection(
      self,
      value: QMetaObject.Connection,
  ) -> None:
    """
    Writes Qt's data member 'QMetaObject::Connection
    QtMultimediaPrivate::QPlatformAudioSinkStream::m_iodeviceHasNewDataConnection'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, QMetaObject.Connection):
      raise TypeException(
          'm_iodeviceHasNewDataConnection', value, QMetaObject.Connection)
    #  writes the data member QMetaObject::Connection
    #      QtMultimediaPrivate::QPlatformAudioSinkStream::
    #      m_iodeviceHasNewDataConnection
    self.uglySide.call(
        'ritual_set_19QtMultimediaPrivate24QPlatformAudioSinkStream30m_iode'
        'viceHasNewDataConnection',
        self._valueOf(value),
    )

  @m_pullIODeviceReentrancyGuard.SET
  def _setM_pullIODeviceReentrancyGuard(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool
    QtMultimediaPrivate::QPlatformAudioSinkStream::m_pullIODeviceReentrancyGuard'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('m_pullIODeviceReentrancyGuard', value, bool)
    #  writes the data member bool
    #      QtMultimediaPrivate::QPlatformAudioSinkStream::
    #      m_pullIODeviceReentrancyGuard
    self.uglySide.call(
        'ritual_set_19QtMultimediaPrivate24QPlatformAudioSinkStream29m_pull'
        'IODeviceReentrancyGuard',
        value,
    )

  @overload(QIODevice)
  @overload(NoneType)
  def setQIODevice(self, device: Optional[QIODevice]) -> None:
    """
    Calls Qt's 'void
    QtMultimediaPrivate::QPlatformAudioSinkStream::setQIODevice(QIODevice
    *device)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qtmultimediaprivate-qplatformaudiosinkstream.html

    Parameters
    ----------

    device : Optional[QIODevice]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QtMultimediaPrivate::QPlatformAudioSinkStream::setQIODevice(
    #      QIODevice *device)
    self.uglySide.call(
        'ritual_ZN19QtMultimediaPrivate24QPlatformAudioSinkStream12setQIODe'
        'viceEP9QIODevice',
        self._addressOf(device),
    )

  @overload(bool)
  def setIdleState(self, x: bool) -> None:
    """
    Calls Qt's 'void
    QtMultimediaPrivate::QPlatformAudioSinkStream::setIdleState(bool a0)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qtmultimediaprivate-qplatformaudiosinkstream.html

    Parameters
    ----------

    x : bool
      Passed on as it is.
    """
    #  void QtMultimediaPrivate::QPlatformAudioSinkStream::setIdleState(bool
    #      a0)
    self.uglySide.call(
        'ritual_ZN19QtMultimediaPrivate24QPlatformAudioSinkStream12setIdleS'
        'tateEb',
        x,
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
    Qt's
    'QtMultimediaPrivate::QPlatformAudioSinkStream::QPlatformAudioSinkStream(
    QAudioDevice a0, const QAudioFormat &a1, std::optional<int>
    ringbufferSize, std::optional<NativePeriodFrames> nativePeriodFrames,
    float volume)': names the enum 'QtMultimediaPrivate::NativePeriodFrames',
    whose class cannot be named here.
    """
    raise NotImplementedError(
        "'QtMultimediaPrivate.QPlatformAudioSinkStream.__init__' has no "
        "cute function yet. Qt's "
        "'QtMultimediaPrivate::QPlatformAudioSinkStream::QPlatformAudioSinkS"
        "tream(QAudioDevice a0, const QAudioFormat &a1, std::optional<int> "
        "ringbufferSize, std::optional<NativePeriodFrames> "
        "nativePeriodFrames, float volume)': names the enum "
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

  @overload(bool)
  def updateStreamIdle(self, a0: bool) -> None:
    """
    Calls Qt's 'void
    QtMultimediaPrivate::QPlatformAudioSinkStream::updateStreamIdle(bool
    a0)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qtmultimediaprivate-qplatformaudiosinkstream.html

    Parameters
    ----------

    a0 : bool
      Passed on as it is.
    """
    #  void QtMultimediaPrivate::QPlatformAudioSinkStream::updateStreamIdle(
    #      bool a0)
    self.uglySide.call(
        'ritual_ZN19QtMultimediaPrivate24QPlatformAudioSinkStream16updateSt'
        'reamIdleEb',
        a0,
    )

  def createRingbufferWriterDevice(self) -> Optional[QIODevice]:
    """
    Calls Qt's 'QIODevice *QtMultimediaPrivate::QPlatformAudioSinkStream::
    createRingbufferWriterDevice()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qtmultimediaprivate-qplatformaudiosinkstream.html

    Returns
    -------

    Optional[QIODevice]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QIODevice *QtMultimediaPrivate::QPlatformAudioSinkStream::
    #      createRingbufferWriterDevice()
    address = self.uglySide.call(
        'ritual_ZN19QtMultimediaPrivate24QPlatformAudioSinkStream28createRi'
        'ngbufferWriterDeviceEv',
    )
    from ..QtCore import QIODevice
    return QIODevice._cuteAt(address)

  @overload(QIODevice)
  @overload(NoneType)
  def createQIODeviceConnections(self, device: Optional[QIODevice]) -> None:
    """
    Calls Qt's 'void QtMultimediaPrivate::QPlatformAudioSinkStream::
    createQIODeviceConnections(QIODevice *device)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qtmultimediaprivate-qplatformaudiosinkstream.html

    Parameters
    ----------

    device : Optional[QIODevice]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QtMultimediaPrivate::QPlatformAudioSinkStream::
    #      createQIODeviceConnections(QIODevice *device)
    self.uglySide.call(
        'ritual_ZN19QtMultimediaPrivate24QPlatformAudioSinkStream26createQI'
        'ODeviceConnectionsEP9QIODevice',
        self._addressOf(device),
    )

  def disconnectQIODeviceConnections(self) -> None:
    """
    Calls Qt's 'void QtMultimediaPrivate::QPlatformAudioSinkStream::
    disconnectQIODeviceConnections()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qtmultimediaprivate-qplatformaudiosinkstream.html
    """
    #  void QtMultimediaPrivate::QPlatformAudioSinkStream::
    #      disconnectQIODeviceConnections()
    self.uglySide.call(
        'ritual_ZN19QtMultimediaPrivate24QPlatformAudioSinkStream30disconne'
        'ctQIODeviceConnectionsEv',
    )

  def pullFromQIODevice(self) -> None:
    """
    Calls Qt's 'void
    QtMultimediaPrivate::QPlatformAudioSinkStream::pullFromQIODevice()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qtmultimediaprivate-qplatformaudiosinkstream.html
    """
    #  void
    #      QtMultimediaPrivate::QPlatformAudioSinkStream::pullFromQIODevice()
    self.uglySide.call(
        'ritual_ZN19QtMultimediaPrivate24QPlatformAudioSinkStream17pullFrom'
        'QIODeviceEv',
    )

  def stopIdleDetection(self) -> None:
    """
    Calls Qt's 'void
    QtMultimediaPrivate::QPlatformAudioSinkStream::stopIdleDetection()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qtmultimediaprivate-qplatformaudiosinkstream.html
    """
    #  void
    #      QtMultimediaPrivate::QPlatformAudioSinkStream::stopIdleDetection()
    self.uglySide.call(
        'ritual_ZN19QtMultimediaPrivate24QPlatformAudioSinkStream17stopIdle'
        'DetectionEv',
    )

  def pullFromQIODeviceImpl(self) -> None:
    """
    Calls Qt's 'void
    QtMultimediaPrivate::QPlatformAudioSinkStream::pullFromQIODeviceImpl()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qtmultimediaprivate-qplatformaudiosinkstream.html
    """
    #  void QtMultimediaPrivate::QPlatformAudioSinkStream::
    #      pullFromQIODeviceImpl()
    self.uglySide.call(
        'ritual_ZN19QtMultimediaPrivate24QPlatformAudioSinkStream21pullFrom'
        'QIODeviceImplEv',
    )

  @staticmethod
  def connectIdleHandler(*__, **_) -> Never:
    """
    Qt's 'QtMultimediaPrivate::QPlatformAudioSinkStream::connectIdleHandler':
    a template: a pattern and no single function.
    """
    raise NotImplementedError(
        "'QtMultimediaPrivate.QPlatformAudioSinkStream.connectIdleHandler' "
        "has no cute function yet. Qt's "
        "'QtMultimediaPrivate::QPlatformAudioSinkStream::connectIdleHandler'"
        ": a template: a pattern and no single function.")

  @staticmethod
  def convertToNative(*__, **_) -> Never:
    """
    Qt's 'void (QSpan<const std::byte>, QSpan<std::byte>, float,
    NativeSampleFormat) noexcept __attribute__
    QtMultimediaPrivate::QPlatformAudioSinkStream::convertToNative(
    QSpan<const std::byte> internal, QSpan<std::byte> native, float volume,
    NativeSampleFormat a3)': the compiler refuses its ritual as it would be
    written here: expected ')'.
    """
    raise NotImplementedError(
        "'QtMultimediaPrivate.QPlatformAudioSinkStream.convertToNative' has "
        "no cute function yet. Qt's 'void (QSpan<const std::byte>, "
        "QSpan<std::byte>, float, NativeSampleFormat) noexcept "
        "__attribute__ "
        "QtMultimediaPrivate::QPlatformAudioSinkStream::convertToNative(QSpa"
        "n<const std::byte> internal, QSpan<std::byte> native, float "
        "volume, NativeSampleFormat a3)': the compiler refuses its ritual "
        "as it would be written here: expected ')'.")

  @staticmethod
  def handleIOError(*__, **_) -> Never:
    """
    Qt's 'QtMultimediaPrivate::QPlatformAudioSinkStream::handleIOError': a
    template: a pattern and no single function.
    """
    raise NotImplementedError(
        "'QtMultimediaPrivate.QPlatformAudioSinkStream.handleIOError' has "
        "no cute function yet. Qt's "
        "'QtMultimediaPrivate::QPlatformAudioSinkStream::handleIOError': a "
        "template: a pattern and no single function.")

  @staticmethod
  def invokeOnAppThread(*__, **_) -> Never:
    """
    Qt's 'QtMultimediaPrivate::QPlatformAudioSinkStream::invokeOnAppThread':
    a template: a pattern and no single function.
    """
    raise NotImplementedError(
        "'QtMultimediaPrivate.QPlatformAudioSinkStream.invokeOnAppThread' "
        "has no cute function yet. Qt's "
        "'QtMultimediaPrivate::QPlatformAudioSinkStream::invokeOnAppThread':"
        " a template: a pattern and no single function.")

  @staticmethod
  def isIdle(*__, **_) -> Never:
    """
    Qt's 'bool
    QtMultimediaPrivate::QPlatformAudioSinkStream::isIdle(std::memory_order
    order) const': takes a type Python has no way to hand over yet.
    """
    raise NotImplementedError(
        "'QtMultimediaPrivate.QPlatformAudioSinkStream.isIdle' has no cute "
        "function yet. Qt's 'bool "
        "QtMultimediaPrivate::QPlatformAudioSinkStream::isIdle(std::memory_o"
        "rder order) const': takes a type Python has no way to hand over "
        "yet.")

  @staticmethod
  def process(*__, **_) -> Never:
    """
    Qt's 'uint64_t (QSpan<std::byte>, qsizetype,
    std::optional<NativeSampleFormat>) noexcept __attribute__
    QtMultimediaPrivate::QPlatformAudioSinkStream::process(QSpan<std::byte>
    hostBuffer, qsizetype totalNumberOfFrames,
    std::optional<NativeSampleFormat> a2)': the compiler refuses its ritual
    as it would be written here: expected ')'.
    """
    raise NotImplementedError(
        "'QtMultimediaPrivate.QPlatformAudioSinkStream.process' has no cute "
        "function yet. Qt's 'uint64_t (QSpan<std::byte>, qsizetype, "
        "std::optional<NativeSampleFormat>) noexcept __attribute__ "
        "QtMultimediaPrivate::QPlatformAudioSinkStream::process(QSpan<std::b"
        "yte> hostBuffer, qsizetype totalNumberOfFrames, "
        "std::optional<NativeSampleFormat> a2)': the compiler refuses its "
        "ritual as it would be written here: expected ')'.")

  @staticmethod
  def withPullIODeviceReentrancyGuard(*__, **_) -> Never:
    """
    Qt's 'QtMultimediaPrivate::QPlatformAudioSinkStream::
    withPullIODeviceReentrancyGuard': a template: a pattern and no single
    function.
    """
    raise NotImplementedError(
        "'QtMultimediaPrivate.QPlatformAudioSinkStream.withPullIODeviceReent"
        "rancyGuard' has no cute function yet. Qt's "
        "'QtMultimediaPrivate::QPlatformAudioSinkStream::withPullIODeviceRee"
        "ntrancyGuard': a template: a pattern and no single function.")
