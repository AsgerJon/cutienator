"""
Http2::FrameWriter binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtNetwork/6.12.0/QtNetwork/private/http2frames_p.h, Qt 6.12.0. Changes
#  made here are lost.
#
#  Qt means Http2::FrameWriter to be private: it declares the class in a
#  header it calls private. cutienator does not care. Qt hands objects of the
#  class out all the same, and a class we are handed is a class we have.
from __future__ import annotations

import ctypes
from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.waitaminute import TypeException

from ..cute import CuteMixin, MetaCute, WAIT
from ..occult import Rituals
from . import Http2

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Never, Optional

  from ..QtCore import QByteArrayView, QIODevice
else:
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  QByteArrayView = WAIT['QByteArrayView']
  QIODevice = WAIT['QIODevice']


class FrameWriter(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's Http2::FrameWriter: a plain Python object standing in
  front of one C++ Http2::FrameWriter.

  C++ hands a Http2::FrameWriter around as a copy, so every C++
  Http2::FrameWriter behind a cute one is Python's own: it is removed, by the
  ritual named in '__delete_ritual__', when the cute object goes.

  What exists
  -----------

  Every function of Qt's Http2::FrameWriter that has a ritual and that Python
  can call so far, 11 names in all: 'outboundFrame', 'start',
  'setPayloadSize', 'setType', 'setFlags', 'addFlag', 'append', 'write',
  'writeHEADERS', 'writeDATA', 'updatePayloadSize'. It can be made from
  Python, in 3 ways; see '__init__'. The data members of Qt's
  Http2::FrameWriter that Python can read are attributes, 1 in all: 'frame';
  see the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'void Http2::FrameWriter::setOutboundFrame(Frame &&newFrame)': takes
    a type Python has no way to hand over yet.
  - Qt's 'void Http2::FrameWriter::append(const payload_type &payload)':
    names 'Http2::FrameWriter::payload_type', which has no cute class yet.
  - Qt's 'Http2::FrameWriter::~FrameWriter()': the destructor: Python removes
    its C++ Http2::FrameWriter by it, and has no other use for it.

  What has no ritual
  ------------------

  1 of the 21 functions Qt declares: 1 a template.

  What to expect
  --------------

  - The C++ Http2::FrameWriter is created at the first use, not by
    'Http2::FrameWriter(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a Http2::FrameWriter back gives a copy the ritual made
    for Python, in a new cute Http2::FrameWriter.
  - Each name of Qt's Http2::FrameWriter that has no cute function yet,
    'setOutboundFrame', holds a function that raises 'NotImplementedError',
    and its docstring says why.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'Http2::FrameWriter'

  #  Qt's '~Http2::FrameWriter()'. Naming it makes this a value class: Python
  #  owns every C++ Http2::FrameWriter behind a cute one, and removes it by
  #  this ritual.
  __delete_ritual__ = 'ritual_ZN5Http211FrameWriterD1Ev'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's Http2::FrameWriter, each read and written by
  #  rituals of its own. A member that is a value of a class is read in
  #  place: what reading it gives stands for the member itself, so a change
  #  made through it changes this object, as in C++. One that cannot be
  #  changed has no function writing it, and writing it is refused.
  frame = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @frame.GET
  def _getFrame(self) -> Http2.Frame:
    """
    Reads Qt's data member 'Http2::Frame Http2::FrameWriter::frame' in place:
    what it gives stands for the member itself, and a change made through it
    changes this Http2::FrameWriter. It keeps this object alive while it is
    held.
    """
    #  reads the data member Frame Http2::FrameWriter::frame
    address = self.uglySide.call('ritual_get_5Http211FrameWriter5frame')
    return Http2.Frame._cuteInside(address, self)

  @overload(QIODevice)
  def write(self, socket: QIODevice) -> bool:
    """
    Calls Qt's 'bool Http2::FrameWriter::write(QIODevice &socket) const'.

    Qt's own words: https://doc.qt.io/qt-6/http2-framewriter.html#write

    Parameters
    ----------

    socket : QIODevice
      Passed on as the address of its C++ object, which Qt reads and may
      change: the change is seen in the object.
    """
    #  bool Http2::FrameWriter::write(QIODevice &socket) const
    return self.uglySide.call(
        'ritual_ZNK5Http211FrameWriter5writeER9QIODevice',
        self._addressOf(socket),
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @frame.SET
  def _setFrame(self, value: Http2.Frame) -> None:
    """
    Writes Qt's data member 'Http2::Frame Http2::FrameWriter::frame'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, Http2.Frame):
      raise TypeException('frame', value, Http2.Frame)
    #  writes the data member Frame Http2::FrameWriter::frame
    self.uglySide.call(
        'ritual_set_5Http211FrameWriter5frame', self._valueOf(value),
    )

  @overload(int)
  def setPayloadSize(self, size: int) -> None:
    """
    Calls Qt's 'void Http2::FrameWriter::setPayloadSize(quint32 size)'.

    Qt's own words:
    https://doc.qt.io/qt-6/http2-framewriter.html#setPayloadSize

    Parameters
    ----------

    size : int
      Passed on as it is.
    """
    #  void Http2::FrameWriter::setPayloadSize(quint32 size)
    self.uglySide.call(
        'ritual_ZN5Http211FrameWriter14setPayloadSizeEj', size,
    )

  @overload(Http2.FrameType)
  def setType(self, type: Http2.FrameType) -> None:
    """
    Calls Qt's 'void Http2::FrameWriter::setType(FrameType type)'.

    Qt's own words: https://doc.qt.io/qt-6/http2-framewriter.html#setType

    Parameters
    ----------

    type : Http2.FrameType
      Passed on as its number.
    """
    #  void Http2::FrameWriter::setType(FrameType type)
    self.uglySide.call(
        'ritual_ZN5Http211FrameWriter7setTypeENS_9FrameTypeE', type.value,
    )

  @overload(Http2.FrameFlags)
  def setFlags(self, flags: Http2.FrameFlags) -> None:
    """
    Calls Qt's 'void Http2::FrameWriter::setFlags(FrameFlags flags)'.

    Qt's own words: https://doc.qt.io/qt-6/http2-framewriter.html#setFlags

    Parameters
    ----------

    flags : Http2.FrameFlags
      Passed on as its number.
    """
    #  void Http2::FrameWriter::setFlags(FrameFlags flags)
    self.uglySide.call(
        'ritual_ZN5Http211FrameWriter8setFlagsE6QFlagsINS_9FrameFlagEE',
        flags.value,
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __copy__(self) -> FrameWriter:
    """
    Gives a new Http2::FrameWriter made by Qt's copy constructor: a C++
    Http2::FrameWriter of its own, which Python owns, holding what this one
    holds.
    """
    return FrameWriter(self)

  def __deepcopy__(self, memo: dict) -> FrameWriter:
    """As '__copy__': C++ copies a Http2::FrameWriter whole."""
    return FrameWriter(self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload()
  def __init__(self) -> None:
    """
    Notes what was given, for Qt's 'Http2::FrameWriter::FrameWriter()', which
    is called at the first use.

    Qt's own words: https://doc.qt.io/qt-6/http2-framewriter.html#FrameWriter
    """
    #  Http2::FrameWriter::FrameWriter()
    self._noteCreation(FrameWriter, lambda: Rituals.callFrom(
        'QtNetwork', 'ritual_ZN5Http211FrameWriterC1Ev',
    ))

  @overload(Http2.FrameType, Http2.FrameFlags, int)
  def __init__(
      self,
      type: Http2.FrameType,
      flags: Http2.FrameFlags,
      streamID: int,
  ) -> None:
    """
    Notes what was given, for Qt's 'Http2::FrameWriter::FrameWriter(FrameType
    type, FrameFlags flags, quint32 streamID)', which is called at the first
    use.

    Qt's own words: https://doc.qt.io/qt-6/http2-framewriter.html#FrameWriter

    Parameters
    ----------

    type : Http2.FrameType
      Passed on as its number.

    flags : Http2.FrameFlags
      Passed on as its number.

    streamID : int
      Passed on as it is.
    """
    #  Http2::FrameWriter::FrameWriter(FrameType type, FrameFlags flags,
    #      quint32 streamID)
    self._noteCreation(FrameWriter, lambda: Rituals.callFrom(
        'QtNetwork',
        'ritual_ZN5Http211FrameWriterC1ENS_9FrameTypeE6QFlagsINS_9FrameFlag'
        'EEj',
        type.value, flags.value, streamID,
    ))

  @overload(THIS)
  def __init__(self, other: FrameWriter) -> None:
    """
    Notes what was given, for Qt's 'Http2::FrameWriter::FrameWriter(const
    Http2::FrameWriter &other)', which is called at the first use.

    Qt's own words: https://doc.qt.io/qt-6/http2-framewriter.html#FrameWriter

    Parameters
    ----------

    other : FrameWriter
      Passed on as a value: Qt reads the C++ Http2::FrameWriter, which stays
      Python's own.
    """
    #  Http2::FrameWriter::FrameWriter(const Http2::FrameWriter &other)
    self._noteCreation(FrameWriter, lambda: Rituals.callFrom(
        'QtNetwork', 'ritual_ZN5Http211FrameWriterC1ERKS0_',
        self._valueOf(other),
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

  def outboundFrame(self) -> Optional[Http2.Frame]:
    """
    Calls Qt's 'Frame &Http2::FrameWriter::outboundFrame()'.

    Qt's own words:
    https://doc.qt.io/qt-6/http2-framewriter.html#outboundFrame

    Returns
    -------

    Optional[Http2.Frame]
      The cute object standing for Qt's own object, which Qt keeps owning.
      None when Qt gave back no object.
    """
    #  Frame &Http2::FrameWriter::outboundFrame()
    address = self.uglySide.call(
        'ritual_ZN5Http211FrameWriter13outboundFrameEv',
    )
    return Http2.Frame._cuteAt(address)

  @overload(Http2.FrameType, Http2.FrameFlags, int)
  def start(
      self,
      type: Http2.FrameType,
      flags: Http2.FrameFlags,
      streamID: int,
  ) -> None:
    """
    Calls Qt's 'void Http2::FrameWriter::start(FrameType type, FrameFlags
    flags, quint32 streamID)'.

    Qt's own words: https://doc.qt.io/qt-6/http2-framewriter.html#start

    Parameters
    ----------

    type : Http2.FrameType
      Passed on as its number.

    flags : Http2.FrameFlags
      Passed on as its number.

    streamID : int
      Passed on as it is.
    """
    #  void Http2::FrameWriter::start(FrameType type, FrameFlags flags,
    #      quint32 streamID)
    self.uglySide.call(
        'ritual_ZN5Http211FrameWriter5startENS_9FrameTypeE6QFlagsINS_9Frame'
        'FlagEEj',
        type.value, flags.value, streamID,
    )

  @overload(Http2.FrameFlag)
  def addFlag(self, flag: Http2.FrameFlag) -> None:
    """
    Calls Qt's 'void Http2::FrameWriter::addFlag(FrameFlag flag)'.

    Qt's own words: https://doc.qt.io/qt-6/http2-framewriter.html#addFlag

    Parameters
    ----------

    flag : Http2.FrameFlag
      Passed on as its number.
    """
    #  void Http2::FrameWriter::addFlag(FrameFlag flag)
    self.uglySide.call(
        'ritual_ZN5Http211FrameWriter7addFlagENS_9FrameFlagE', flag.value,
    )

  @overload(int)
  def append(self, val: int) -> None:
    """
    Calls Qt's 'void Http2::FrameWriter::append(uchar val)'.

    Qt's own words: https://doc.qt.io/qt-6/http2-framewriter.html#append

    Parameters
    ----------

    val : int
      Passed on as it is.
    """
    #  void Http2::FrameWriter::append(uchar val)
    self.uglySide.call('ritual_ZN5Http211FrameWriter6appendEh', val)

  @overload(Http2.Settings)
  def append(self, identifier: Http2.Settings) -> None:
    """
    Calls Qt's 'void Http2::FrameWriter::append(Settings identifier)'.

    Qt's own words: https://doc.qt.io/qt-6/http2-framewriter.html#append

    Parameters
    ----------

    identifier : Http2.Settings
      Passed on as its number.
    """
    #  void Http2::FrameWriter::append(Settings identifier)
    self.uglySide.call(
        'ritual_ZN5Http211FrameWriter6appendENS_8SettingsE',
        identifier.value,
    )

  @overload(QByteArrayView)
  def append(self, payload: QByteArrayView) -> None:
    """
    Calls Qt's 'void Http2::FrameWriter::append(QByteArrayView payload)'.

    Qt's own words: https://doc.qt.io/qt-6/http2-framewriter.html#append

    Parameters
    ----------

    payload : QByteArrayView
      Passed on as a value: Qt reads the C++ QByteArrayView, which stays
      Python's own.
    """
    #  void Http2::FrameWriter::append(QByteArrayView payload)
    self.uglySide.call(
        'ritual_ZN5Http211FrameWriter6appendE14QByteArrayView',
        self._valueOf(payload),
    )

  @overload(object, object)
  def append(self, begin: object, end: object) -> None:
    """
    Calls Qt's 'void Http2::FrameWriter::append(const uchar *begin, const
    uchar *end)'.

    Qt's own words: https://doc.qt.io/qt-6/http2-framewriter.html#append

    Parameters
    ----------

    begin : object
      Memory Qt reads: any object with the buffer protocol, as bytes, a
      bytearray, a memoryview or an array.array. Qt is handed where it begins
      and reads as much as it needs, as in C++. A list or tuple of numbers is
      made into numbers as C has them for the call. An int is taken as an
      address and passed on as it is, and None as no address.

    end : object
      Memory Qt reads: any object with the buffer protocol, as bytes, a
      bytearray, a memoryview or an array.array. Qt is handed where it begins
      and reads as much as it needs, as in C++. A list or tuple of numbers is
      made into numbers as C has them for the call. An int is taken as an
      address and passed on as it is, and None as no address.
    """
    #  void Http2::FrameWriter::append(const uchar *begin, const uchar *end)
    begin = self._memoryOf(begin, ctypes.c_ubyte, False)
    end = self._memoryOf(end, ctypes.c_ubyte, False)
    self.uglySide.call(
        'ritual_ZN5Http211FrameWriter6appendEPKhS2_', begin[0], end[0],
    )

  @overload(QIODevice, int)
  def writeHEADERS(self, socket: QIODevice, sizeLimit: int) -> bool:
    """
    Calls Qt's 'bool Http2::FrameWriter::writeHEADERS(QIODevice &socket,
    quint32 sizeLimit)'.

    Qt's own words:
    https://doc.qt.io/qt-6/http2-framewriter.html#writeHEADERS

    Parameters
    ----------

    socket : QIODevice
      Passed on as the address of its C++ object, which Qt reads and may
      change: the change is seen in the object.

    sizeLimit : int
      Passed on as it is.
    """
    #  bool Http2::FrameWriter::writeHEADERS(QIODevice &socket, quint32
    #      sizeLimit)
    return self.uglySide.call(
        'ritual_ZN5Http211FrameWriter12writeHEADERSER9QIODevicej',
        self._addressOf(socket), sizeLimit,
    )

  @overload(QIODevice, int, object, int)
  def writeDATA(
      self,
      socket: QIODevice,
      sizeLimit: int,
      src: object,
      size: int,
  ) -> bool:
    """
    Calls Qt's 'bool Http2::FrameWriter::writeDATA(QIODevice &socket, quint32
    sizeLimit, const uchar *src, quint32 size)'.

    Qt's own words: https://doc.qt.io/qt-6/http2-framewriter.html#writeDATA

    Parameters
    ----------

    socket : QIODevice
      Passed on as the address of its C++ object, which Qt reads and may
      change: the change is seen in the object.

    sizeLimit : int
      Passed on as it is.

    src : object
      Memory Qt reads: any object with the buffer protocol, as bytes, a
      bytearray, a memoryview or an array.array. Qt is handed where it begins
      and reads as much as it needs, as in C++. A list or tuple of numbers is
      made into numbers as C has them for the call. An int is taken as an
      address and passed on as it is, and None as no address.

    size : int
      Passed on as it is.
    """
    #  bool Http2::FrameWriter::writeDATA(QIODevice &socket, quint32
    #      sizeLimit, const uchar *src, quint32 size)
    src = self._memoryOf(src, ctypes.c_ubyte, False)
    return self.uglySide.call(
        'ritual_ZN5Http211FrameWriter9writeDATAER9QIODevicejPKhj',
        self._addressOf(socket), sizeLimit, src[0], size,
    )

  def updatePayloadSize(self) -> None:
    """
    Calls Qt's 'void Http2::FrameWriter::updatePayloadSize()'.

    Qt's own words:
    https://doc.qt.io/qt-6/http2-framewriter.html#updatePayloadSize
    """
    #  void Http2::FrameWriter::updatePayloadSize()
    self.uglySide.call('ritual_ZN5Http211FrameWriter17updatePayloadSizeEv')

  @staticmethod
  def setOutboundFrame(*__, **_) -> Never:
    """
    Qt's 'void Http2::FrameWriter::setOutboundFrame(Frame &&newFrame)': takes
    a type Python has no way to hand over yet.
    """
    raise NotImplementedError(
        "'Http2.FrameWriter.setOutboundFrame' has no cute function yet. "
        "Qt's 'void Http2::FrameWriter::setOutboundFrame(Frame "
        "&&newFrame)': takes a type Python has no way to hand over yet.")
