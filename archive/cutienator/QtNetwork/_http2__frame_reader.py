"""
Http2::FrameReader binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtNetwork/6.12.0/QtNetwork/private/http2frames_p.h, Qt 6.12.0. Changes
#  made here are lost.
#
#  Qt means Http2::FrameReader to be private: it declares the class in a
#  header it calls private. cutienator does not care. Qt hands objects of the
#  class out all the same, and a class we are handed is a class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.waitaminute import TypeException

from ..cute import CuteMixin, MetaCute, WAIT
from ..occult import Rituals
from . import Http2

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Optional

  from ..QtCore import QIODevice
else:
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  QIODevice = WAIT['QIODevice']


class FrameReader(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's Http2::FrameReader: a plain Python object standing in
  front of one C++ Http2::FrameReader.

  C++ hands a Http2::FrameReader around as a copy, so every C++
  Http2::FrameReader behind a cute one is Python's own: it is removed, by the
  ritual named in '__delete_ritual__', when the cute object goes.

  What exists
  -----------

  Every function of Qt's Http2::FrameReader that has a ritual and that Python
  can call so far, 5 names in all: 'read', 'inboundFrame', 'readHeader',
  'readPayload', 'discardPayload'. It can be made from Python, in 2 ways; see
  '__init__'. The data members of Qt's Http2::FrameReader that Python can
  read are attributes, 2 in all: 'offset', 'frame'; see the section
  'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'Http2::FrameReader::~FrameReader()': the destructor: Python removes
    its C++ Http2::FrameReader by it, and has no other use for it.

  What to expect
  --------------

  - The C++ Http2::FrameReader is created at the first use, not by
    'Http2::FrameReader(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a Http2::FrameReader back gives a copy the ritual made
    for Python, in a new cute Http2::FrameReader.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'Http2::FrameReader'

  #  Qt's '~Http2::FrameReader()'. Naming it makes this a value class: Python
  #  owns every C++ Http2::FrameReader behind a cute one, and removes it by
  #  this ritual.
  __delete_ritual__ = 'ritual_ZN5Http211FrameReaderD1Ev'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's Http2::FrameReader, each read and written by
  #  rituals of its own. A member that is a value of a class is read in
  #  place: what reading it gives stands for the member itself, so a change
  #  made through it changes this object, as in C++. One that cannot be
  #  changed has no function writing it, and writing it is refused.
  offset = Field()
  frame = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @offset.GET
  def _getOffset(self) -> int:
    """
    Reads Qt's data member 'quint32 Http2::FrameReader::offset'.
    """
    #  reads the data member quint32 Http2::FrameReader::offset
    return self.uglySide.call('ritual_get_5Http211FrameReader6offset')

  @frame.GET
  def _getFrame(self) -> Http2.Frame:
    """
    Reads Qt's data member 'Http2::Frame Http2::FrameReader::frame' in place:
    what it gives stands for the member itself, and a change made through it
    changes this Http2::FrameReader. It keeps this object alive while it is
    held.
    """
    #  reads the data member Frame Http2::FrameReader::frame
    address = self.uglySide.call('ritual_get_5Http211FrameReader5frame')
    return Http2.Frame._cuteInside(address, self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @offset.SET
  def _setOffset(self, value: int) -> None:
    """
    Writes Qt's data member 'quint32 Http2::FrameReader::offset'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('offset', value, int)
    #  writes the data member quint32 Http2::FrameReader::offset
    self.uglySide.call('ritual_set_5Http211FrameReader6offset', value)

  @frame.SET
  def _setFrame(self, value: Http2.Frame) -> None:
    """
    Writes Qt's data member 'Http2::Frame Http2::FrameReader::frame'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, Http2.Frame):
      raise TypeException('frame', value, Http2.Frame)
    #  writes the data member Frame Http2::FrameReader::frame
    self.uglySide.call(
        'ritual_set_5Http211FrameReader5frame', self._valueOf(value),
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __copy__(self) -> FrameReader:
    """
    Gives a new Http2::FrameReader made by Qt's copy constructor: a C++
    Http2::FrameReader of its own, which Python owns, holding what this one
    holds.
    """
    return FrameReader(self)

  def __deepcopy__(self, memo: dict) -> FrameReader:
    """As '__copy__': C++ copies a Http2::FrameReader whole."""
    return FrameReader(self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload()
  def __init__(self) -> None:
    """
    Notes what was given, for Qt's 'Http2::FrameReader::FrameReader()', which
    is called at the first use.

    Qt's own words: https://doc.qt.io/qt-6/http2-framereader.html#FrameReader
    """
    #  Http2::FrameReader::FrameReader()
    self._noteCreation(FrameReader, lambda: Rituals.callFrom(
        'QtNetwork', 'ritual_ZN5Http211FrameReaderC1Ev',
    ))

  @overload(THIS)
  def __init__(self, other: FrameReader) -> None:
    """
    Notes what was given, for Qt's 'Http2::FrameReader::FrameReader(const
    Http2::FrameReader &other)', which is called at the first use.

    Qt's own words: https://doc.qt.io/qt-6/http2-framereader.html#FrameReader

    Parameters
    ----------

    other : FrameReader
      Passed on as a value: Qt reads the C++ Http2::FrameReader, which stays
      Python's own.
    """
    #  Http2::FrameReader::FrameReader(const Http2::FrameReader &other)
    self._noteCreation(FrameReader, lambda: Rituals.callFrom(
        'QtNetwork', 'ritual_ZN5Http211FrameReaderC1ERKS0_',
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

  @overload(QIODevice)
  def read(self, socket: QIODevice) -> Http2.FrameStatus:
    """
    Calls Qt's 'FrameStatus Http2::FrameReader::read(QIODevice &socket)'.

    Qt's own words: https://doc.qt.io/qt-6/http2-framereader.html#read

    Parameters
    ----------

    socket : QIODevice
      Passed on as the address of its C++ object, which Qt reads and may
      change: the change is seen in the object.

    Returns
    -------

    Http2.FrameStatus
      The member standing for the number Qt gave back. For a number Qt gives
      no name it is the member without a name that
      'Http2.FrameStatus(number)' gives.
    """
    #  FrameStatus Http2::FrameReader::read(QIODevice &socket)
    return Http2.FrameStatus(self.uglySide.call(
        'ritual_ZN5Http211FrameReader4readER9QIODevice',
        self._addressOf(socket),
    ))

  def inboundFrame(self) -> Optional[Http2.Frame]:
    """
    Calls Qt's 'Frame &Http2::FrameReader::inboundFrame()'.

    Qt's own words:
    https://doc.qt.io/qt-6/http2-framereader.html#inboundFrame

    Returns
    -------

    Optional[Http2.Frame]
      The cute object standing for Qt's own object, which Qt keeps owning.
      None when Qt gave back no object.
    """
    #  Frame &Http2::FrameReader::inboundFrame()
    address = self.uglySide.call(
        'ritual_ZN5Http211FrameReader12inboundFrameEv',
    )
    return Http2.Frame._cuteAt(address)

  @overload(QIODevice)
  def readHeader(self, socket: QIODevice) -> bool:
    """
    Calls Qt's 'bool Http2::FrameReader::readHeader(QIODevice &socket)'.

    Qt's own words: https://doc.qt.io/qt-6/http2-framereader.html#readHeader

    Parameters
    ----------

    socket : QIODevice
      Passed on as the address of its C++ object, which Qt reads and may
      change: the change is seen in the object.
    """
    #  bool Http2::FrameReader::readHeader(QIODevice &socket)
    return self.uglySide.call(
        'ritual_ZN5Http211FrameReader10readHeaderER9QIODevice',
        self._addressOf(socket),
    )

  @overload(QIODevice)
  def readPayload(self, socket: QIODevice) -> bool:
    """
    Calls Qt's 'bool Http2::FrameReader::readPayload(QIODevice &socket)'.

    Qt's own words: https://doc.qt.io/qt-6/http2-framereader.html#readPayload

    Parameters
    ----------

    socket : QIODevice
      Passed on as the address of its C++ object, which Qt reads and may
      change: the change is seen in the object.
    """
    #  bool Http2::FrameReader::readPayload(QIODevice &socket)
    return self.uglySide.call(
        'ritual_ZN5Http211FrameReader11readPayloadER9QIODevice',
        self._addressOf(socket),
    )

  @overload(QIODevice)
  def discardPayload(self, socket: QIODevice) -> bool:
    """
    Calls Qt's 'bool Http2::FrameReader::discardPayload(QIODevice &socket)'.

    Qt's own words:
    https://doc.qt.io/qt-6/http2-framereader.html#discardPayload

    Parameters
    ----------

    socket : QIODevice
      Passed on as the address of its C++ object, which Qt reads and may
      change: the change is seen in the object.
    """
    #  bool Http2::FrameReader::discardPayload(QIODevice &socket)
    return self.uglySide.call(
        'ritual_ZN5Http211FrameReader14discardPayloadER9QIODevice',
        self._addressOf(socket),
    )
