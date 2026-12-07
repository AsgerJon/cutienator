"""
QWaveDecoder binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtMultimedia/qwavedecoder.h, Qt 6.12.0. Changes made here are lost.
from __future__ import annotations

import ctypes
from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.waitaminute import TypeException

from ..cute import CuteMixin, MetaCute, WAIT
from ..occult import Rituals
from ..QtCore import QIODevice, QIODeviceBase, QObject

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Optional

  from ..QtCore import QMetaObject
  from . import QAudioFormat
else:
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  QAudioFormat = WAIT['QAudioFormat']

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class QWaveDecoder(QIODevice):
  """
  The cute side of Qt's QWaveDecoder: a plain Python object standing in front
  of one C++ QWaveDecoder.

  It is built on the cute 'QIODevice', as Qt's QWaveDecoder is built on Qt's
  QIODevice, and has everything that class has.

  What exists
  -----------

  Every function of Qt's QWaveDecoder that has a ritual and that Python can
  call so far, 22 names in all: 'metaObject', 'tr', 'audioFormat',
  'getDevice', 'duration', 'headerLength', 'open', 'close', 'seek', 'pos',
  'setIODevice', 'size', 'isSequential', 'bytesAvailable', 'formatKnown',
  'parsingError', 'handleData', 'readData', 'writeData', 'writeHeader',
  'writeDataLength', 'parsingFailed'. It can be made from Python, in 2 ways;
  see '__init__'. The data members of Qt's QWaveDecoder that Python can read
  are attributes, 6 in all: 'haveFormat', 'haveHeader', 'dataSize', 'device',
  'format', 'm_byteSwap'; see the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'void *QWaveDecoder::qt_metacast(const char *a0)': one of Qt's own
    inner workings.
  - Qt's 'int QWaveDecoder::qt_metacall(QMetaObject::Call a0, int a1, void
    **a2)': one of Qt's own inner workings.
  - Qt's 'QWaveDecoder::~QWaveDecoder()': the destructor: Python never
    removes a C++ QWaveDecoder.

  What has no ritual
  ------------------

  2 of the 29 functions Qt declares: 2 not a gap.

  What to expect
  --------------

  - The C++ QWaveDecoder is created at the first use, not by
    'QWaveDecoder(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++ QWaveDecoder.
  - Qt tells when it has removed the C++ QWaveDecoder. Every call on the cute
    object, and every use of it as an argument, then raises 'RuntimeError',
    and nothing reaches C++.
  """

  #  The classes Qt writes inside QWaveDecoder, each a class in here as in
  #  C++.

  class CombinedHeader(CuteMixin, metaclass=MetaCute):
    """
    The cute side of Qt's QWaveDecoder::CombinedHeader: a plain Python object
    standing in front of one C++ QWaveDecoder::CombinedHeader.

    C++ hands a QWaveDecoder::CombinedHeader around as a copy, so every C++
    QWaveDecoder::CombinedHeader behind a cute one is Python's own: it is
    removed, by the ritual named in '__delete_ritual__', when the cute object
    goes.

    What exists
    -----------

    No function of Qt's QWaveDecoder::CombinedHeader yet. It can be made from
    Python, in 2 ways; see '__init__'.

    What has a ritual and is left out, and why
    ------------------------------------------

    - Qt's 'QWaveDecoder::CombinedHeader::~CombinedHeader()': the destructor:
      Python removes its C++ QWaveDecoder::CombinedHeader by it, and has no
      other use for it.
    - Qt's 'reads the data member RIFFHeader
      QWaveDecoder::CombinedHeader::riff': names 'QWaveDecoder::RIFFHeader',
      which stands beside this class inside 'QWaveDecoder' and cannot be
      named from here.
    - Qt's 'reads the data member WAVEHeader
      QWaveDecoder::CombinedHeader::wave': names 'QWaveDecoder::WAVEHeader',
      which stands beside this class inside 'QWaveDecoder' and cannot be
      named from here.
    - Qt's 'reads the data member DATAHeader
      QWaveDecoder::CombinedHeader::data': names 'QWaveDecoder::DATAHeader',
      which stands beside this class inside 'QWaveDecoder' and cannot be
      named from here.

    What to expect
    --------------

    - The C++ QWaveDecoder::CombinedHeader is created at the first use, not
      by 'QWaveDecoder::CombinedHeader(...)'.
    - A wrong argument is refused in Python, with 'DispatchException', and
      never reaches C++.
    - None is taken wherever Qt takes an object by its address, or text as C
      has it, and is passed on as nothing. Whether Qt can do with nothing
      there is as in C++.
    - A function giving a QWaveDecoder::CombinedHeader back gives a copy the
      ritual made for Python, in a new cute QWaveDecoder::CombinedHeader.
    """

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    #  Class Variables
    #  The class of Qt this class stands for.
    __qt_class__ = 'QWaveDecoder::CombinedHeader'

    #  Qt's '~QWaveDecoder::CombinedHeader()'. Naming it makes this a value
    #  class: Python owns every C++ QWaveDecoder::CombinedHeader behind a
    #  cute one, and removes it by this ritual.
    __delete_ritual__ = 'ritual_ZN12QWaveDecoder14CombinedHeaderD1Ev'

    #  Fallback Variables

    #  Private Variables

    #  Public Variables

    #  Virtual Variables

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    def __copy__(self) -> CombinedHeader:
      """
      Gives a new QWaveDecoder::CombinedHeader made by Qt's copy constructor:
      a C++ QWaveDecoder::CombinedHeader of its own, which Python owns,
      holding what this one holds.
      """
      return QWaveDecoder.CombinedHeader(self)

    def __deepcopy__(self, memo: dict) -> CombinedHeader:
      """As '__copy__': C++ copies a QWaveDecoder::CombinedHeader whole."""
      return QWaveDecoder.CombinedHeader(self)

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @overload()
    def __init__(self) -> None:
      """
      Notes what was given, for Qt's
      'QWaveDecoder::CombinedHeader::CombinedHeader()', which is called at
      the first use.

      Qt's own words:
      https://doc.qt.io/qt-6/qwavedecoder-combinedheader.html#CombinedHeader
      """
      #  QWaveDecoder::CombinedHeader::CombinedHeader()
      self._noteCreation(
          QWaveDecoder.CombinedHeader, lambda: Rituals.callFrom(
              'QtMultimedia', 'ritual_ZN12QWaveDecoder14CombinedHeaderC1Ev',
          ))

    @overload(THIS)
    def __init__(self, other: QWaveDecoder.CombinedHeader) -> None:
      """
      Notes what was given, for Qt's
      'QWaveDecoder::CombinedHeader::CombinedHeader(const
      QWaveDecoder::CombinedHeader &other)', which is called at the first
      use.

      Qt's own words:
      https://doc.qt.io/qt-6/qwavedecoder-combinedheader.html#CombinedHeader

      Parameters
      ----------

      other : QWaveDecoder.CombinedHeader
        Passed on as a value: Qt reads the C++ QWaveDecoder::CombinedHeader,
        which stays Python's own.
      """
      #  QWaveDecoder::CombinedHeader::CombinedHeader(const
      #      QWaveDecoder::CombinedHeader &other)
      self._noteCreation(
          QWaveDecoder.CombinedHeader, lambda: Rituals.callFrom(
              'QtMultimedia',
              'ritual_ZN12QWaveDecoder14CombinedHeaderC1ERKS0_',
              self._valueOf(other),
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

  class DATAHeader(CuteMixin, metaclass=MetaCute):
    """
    The cute side of Qt's QWaveDecoder::DATAHeader: a plain Python object
    standing in front of one C++ QWaveDecoder::DATAHeader.

    C++ hands a QWaveDecoder::DATAHeader around as a copy, so every C++
    QWaveDecoder::DATAHeader behind a cute one is Python's own: it is
    removed, by the ritual named in '__delete_ritual__', when the cute object
    goes.

    What exists
    -----------

    No function of Qt's QWaveDecoder::DATAHeader yet. It can be made from
    Python, in 2 ways; see '__init__'.

    What has a ritual and is left out, and why
    ------------------------------------------

    - Qt's 'QWaveDecoder::DATAHeader::~DATAHeader()': the destructor: Python
      removes its C++ QWaveDecoder::DATAHeader by it, and has no other use
      for it.
    - Qt's 'reads the data member chunk
      QWaveDecoder::DATAHeader::descriptor': names 'QWaveDecoder::chunk',
      which stands beside this class inside 'QWaveDecoder' and cannot be
      named from here.

    What to expect
    --------------

    - The C++ QWaveDecoder::DATAHeader is created at the first use, not by
      'QWaveDecoder::DATAHeader(...)'.
    - A wrong argument is refused in Python, with 'DispatchException', and
      never reaches C++.
    - None is taken wherever Qt takes an object by its address, or text as C
      has it, and is passed on as nothing. Whether Qt can do with nothing
      there is as in C++.
    - A function giving a QWaveDecoder::DATAHeader back gives a copy the
      ritual made for Python, in a new cute QWaveDecoder::DATAHeader.
    """

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    #  Class Variables
    #  The class of Qt this class stands for.
    __qt_class__ = 'QWaveDecoder::DATAHeader'

    #  Qt's '~QWaveDecoder::DATAHeader()'. Naming it makes this a value
    #  class: Python owns every C++ QWaveDecoder::DATAHeader behind a cute
    #  one, and removes it by this ritual.
    __delete_ritual__ = 'ritual_ZN12QWaveDecoder10DATAHeaderD1Ev'

    #  Fallback Variables

    #  Private Variables

    #  Public Variables

    #  Virtual Variables

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    def __copy__(self) -> DATAHeader:
      """
      Gives a new QWaveDecoder::DATAHeader made by Qt's copy constructor: a
      C++ QWaveDecoder::DATAHeader of its own, which Python owns, holding
      what this one holds.
      """
      return QWaveDecoder.DATAHeader(self)

    def __deepcopy__(self, memo: dict) -> DATAHeader:
      """As '__copy__': C++ copies a QWaveDecoder::DATAHeader whole."""
      return QWaveDecoder.DATAHeader(self)

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @overload()
    def __init__(self) -> None:
      """
      Notes what was given, for Qt's
      'QWaveDecoder::DATAHeader::DATAHeader()', which is called at the first
      use.

      Qt's own words:
      https://doc.qt.io/qt-6/qwavedecoder-dataheader.html#DATAHeader
      """
      #  QWaveDecoder::DATAHeader::DATAHeader()
      self._noteCreation(QWaveDecoder.DATAHeader, lambda: Rituals.callFrom(
          'QtMultimedia', 'ritual_ZN12QWaveDecoder10DATAHeaderC1Ev',
      ))

    @overload(THIS)
    def __init__(self, other: QWaveDecoder.DATAHeader) -> None:
      """
      Notes what was given, for Qt's
      'QWaveDecoder::DATAHeader::DATAHeader(const QWaveDecoder::DATAHeader
      &other)', which is called at the first use.

      Qt's own words:
      https://doc.qt.io/qt-6/qwavedecoder-dataheader.html#DATAHeader

      Parameters
      ----------

      other : QWaveDecoder.DATAHeader
        Passed on as a value: Qt reads the C++ QWaveDecoder::DATAHeader,
        which stays Python's own.
      """
      #  QWaveDecoder::DATAHeader::DATAHeader(const QWaveDecoder::DATAHeader
      #      &other)
      self._noteCreation(QWaveDecoder.DATAHeader, lambda: Rituals.callFrom(
          'QtMultimedia', 'ritual_ZN12QWaveDecoder10DATAHeaderC1ERKS0_',
          self._valueOf(other),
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

  class RIFFHeader(CuteMixin, metaclass=MetaCute):
    """
    The cute side of Qt's QWaveDecoder::RIFFHeader: a plain Python object
    standing in front of one C++ QWaveDecoder::RIFFHeader.

    C++ hands a QWaveDecoder::RIFFHeader around as a copy, so every C++
    QWaveDecoder::RIFFHeader behind a cute one is Python's own: it is
    removed, by the ritual named in '__delete_ritual__', when the cute object
    goes.

    What exists
    -----------

    No function of Qt's QWaveDecoder::RIFFHeader yet. It can be made from
    Python, in 2 ways; see '__init__'.

    What has a ritual and is left out, and why
    ------------------------------------------

    - Qt's 'QWaveDecoder::RIFFHeader::~RIFFHeader()': the destructor: Python
      removes its C++ QWaveDecoder::RIFFHeader by it, and has no other use
      for it.
    - Qt's 'reads the data member chunk
      QWaveDecoder::RIFFHeader::descriptor': names 'QWaveDecoder::chunk',
      which stands beside this class inside 'QWaveDecoder' and cannot be
      named from here.

    What to expect
    --------------

    - The C++ QWaveDecoder::RIFFHeader is created at the first use, not by
      'QWaveDecoder::RIFFHeader(...)'.
    - A wrong argument is refused in Python, with 'DispatchException', and
      never reaches C++.
    - None is taken wherever Qt takes an object by its address, or text as C
      has it, and is passed on as nothing. Whether Qt can do with nothing
      there is as in C++.
    - A function giving a QWaveDecoder::RIFFHeader back gives a copy the
      ritual made for Python, in a new cute QWaveDecoder::RIFFHeader.
    """

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    #  Class Variables
    #  The class of Qt this class stands for.
    __qt_class__ = 'QWaveDecoder::RIFFHeader'

    #  Qt's '~QWaveDecoder::RIFFHeader()'. Naming it makes this a value
    #  class: Python owns every C++ QWaveDecoder::RIFFHeader behind a cute
    #  one, and removes it by this ritual.
    __delete_ritual__ = 'ritual_ZN12QWaveDecoder10RIFFHeaderD1Ev'

    #  Fallback Variables

    #  Private Variables

    #  Public Variables

    #  Virtual Variables

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    def __copy__(self) -> RIFFHeader:
      """
      Gives a new QWaveDecoder::RIFFHeader made by Qt's copy constructor: a
      C++ QWaveDecoder::RIFFHeader of its own, which Python owns, holding
      what this one holds.
      """
      return QWaveDecoder.RIFFHeader(self)

    def __deepcopy__(self, memo: dict) -> RIFFHeader:
      """As '__copy__': C++ copies a QWaveDecoder::RIFFHeader whole."""
      return QWaveDecoder.RIFFHeader(self)

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @overload()
    def __init__(self) -> None:
      """
      Notes what was given, for Qt's
      'QWaveDecoder::RIFFHeader::RIFFHeader()', which is called at the first
      use.

      Qt's own words:
      https://doc.qt.io/qt-6/qwavedecoder-riffheader.html#RIFFHeader
      """
      #  QWaveDecoder::RIFFHeader::RIFFHeader()
      self._noteCreation(QWaveDecoder.RIFFHeader, lambda: Rituals.callFrom(
          'QtMultimedia', 'ritual_ZN12QWaveDecoder10RIFFHeaderC1Ev',
      ))

    @overload(THIS)
    def __init__(self, other: QWaveDecoder.RIFFHeader) -> None:
      """
      Notes what was given, for Qt's
      'QWaveDecoder::RIFFHeader::RIFFHeader(const QWaveDecoder::RIFFHeader
      &other)', which is called at the first use.

      Qt's own words:
      https://doc.qt.io/qt-6/qwavedecoder-riffheader.html#RIFFHeader

      Parameters
      ----------

      other : QWaveDecoder.RIFFHeader
        Passed on as a value: Qt reads the C++ QWaveDecoder::RIFFHeader,
        which stays Python's own.
      """
      #  QWaveDecoder::RIFFHeader::RIFFHeader(const QWaveDecoder::RIFFHeader
      #      &other)
      self._noteCreation(QWaveDecoder.RIFFHeader, lambda: Rituals.callFrom(
          'QtMultimedia', 'ritual_ZN12QWaveDecoder10RIFFHeaderC1ERKS0_',
          self._valueOf(other),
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

  class WAVEHeader(CuteMixin, metaclass=MetaCute):
    """
    The cute side of Qt's QWaveDecoder::WAVEHeader: a plain Python object
    standing in front of one C++ QWaveDecoder::WAVEHeader.

    C++ hands a QWaveDecoder::WAVEHeader around as a copy, so every C++
    QWaveDecoder::WAVEHeader behind a cute one is Python's own: it is
    removed, by the ritual named in '__delete_ritual__', when the cute object
    goes.

    What exists
    -----------

    No function of Qt's QWaveDecoder::WAVEHeader yet. It can be made from
    Python, in 2 ways; see '__init__'. The data members of Qt's
    QWaveDecoder::WAVEHeader that Python can read are attributes, 6 in all:
    'audioFormat', 'numChannels', 'sampleRate', 'byteRate', 'blockAlign',
    'bitsPerSample'; see the section 'NAMESPACE'.

    What has a ritual and is left out, and why
    ------------------------------------------

    - Qt's 'QWaveDecoder::WAVEHeader::~WAVEHeader()': the destructor: Python
      removes its C++ QWaveDecoder::WAVEHeader by it, and has no other use
      for it.
    - Qt's 'reads the data member chunk
      QWaveDecoder::WAVEHeader::descriptor': names 'QWaveDecoder::chunk',
      which stands beside this class inside 'QWaveDecoder' and cannot be
      named from here.

    What to expect
    --------------

    - The C++ QWaveDecoder::WAVEHeader is created at the first use, not by
      'QWaveDecoder::WAVEHeader(...)'.
    - A wrong argument is refused in Python, with 'DispatchException', and
      never reaches C++.
    - None is taken wherever Qt takes an object by its address, or text as C
      has it, and is passed on as nothing. Whether Qt can do with nothing
      there is as in C++.
    - A function giving a QWaveDecoder::WAVEHeader back gives a copy the
      ritual made for Python, in a new cute QWaveDecoder::WAVEHeader.
    """

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    #  Class Variables
    #  The class of Qt this class stands for.
    __qt_class__ = 'QWaveDecoder::WAVEHeader'

    #  Qt's '~QWaveDecoder::WAVEHeader()'. Naming it makes this a value
    #  class: Python owns every C++ QWaveDecoder::WAVEHeader behind a cute
    #  one, and removes it by this ritual.
    __delete_ritual__ = 'ritual_ZN12QWaveDecoder10WAVEHeaderD1Ev'

    #  Fallback Variables

    #  Private Variables

    #  Public Variables
    #  The data members of Qt's QWaveDecoder::WAVEHeader, each read and
    #  written by rituals of its own. A member that is a value of a class is
    #  read in place: what reading it gives stands for the member itself, so
    #  a change made through it changes this object, as in C++. One that
    #  cannot be changed has no function writing it, and writing it is
    #  refused.
    audioFormat = Field()
    numChannels = Field()
    sampleRate = Field()
    byteRate = Field()
    blockAlign = Field()
    bitsPerSample = Field()

    #  Virtual Variables

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @audioFormat.GET
    def _getAudioFormat(self) -> int:
      """
      Reads Qt's data member 'quint16 QWaveDecoder::WAVEHeader::audioFormat'.
      """
      #  reads the data member quint16 QWaveDecoder::WAVEHeader::audioFormat
      return self.uglySide.call(
          'ritual_get_12QWaveDecoder10WAVEHeader11audioFormat',
      )

    @numChannels.GET
    def _getNumChannels(self) -> int:
      """
      Reads Qt's data member 'quint16 QWaveDecoder::WAVEHeader::numChannels'.
      """
      #  reads the data member quint16 QWaveDecoder::WAVEHeader::numChannels
      return self.uglySide.call(
          'ritual_get_12QWaveDecoder10WAVEHeader11numChannels',
      )

    @sampleRate.GET
    def _getSampleRate(self) -> int:
      """
      Reads Qt's data member 'quint32 QWaveDecoder::WAVEHeader::sampleRate'.
      """
      #  reads the data member quint32 QWaveDecoder::WAVEHeader::sampleRate
      return self.uglySide.call(
          'ritual_get_12QWaveDecoder10WAVEHeader10sampleRate',
      )

    @byteRate.GET
    def _getByteRate(self) -> int:
      """
      Reads Qt's data member 'quint32 QWaveDecoder::WAVEHeader::byteRate'.
      """
      #  reads the data member quint32 QWaveDecoder::WAVEHeader::byteRate
      return self.uglySide.call(
          'ritual_get_12QWaveDecoder10WAVEHeader8byteRate',
      )

    @blockAlign.GET
    def _getBlockAlign(self) -> int:
      """
      Reads Qt's data member 'quint16 QWaveDecoder::WAVEHeader::blockAlign'.
      """
      #  reads the data member quint16 QWaveDecoder::WAVEHeader::blockAlign
      return self.uglySide.call(
          'ritual_get_12QWaveDecoder10WAVEHeader10blockAlign',
      )

    @bitsPerSample.GET
    def _getBitsPerSample(self) -> int:
      """
      Reads Qt's data member 'quint16
      QWaveDecoder::WAVEHeader::bitsPerSample'.
      """
      #  reads the data member quint16
      #      QWaveDecoder::WAVEHeader::bitsPerSample
      return self.uglySide.call(
          'ritual_get_12QWaveDecoder10WAVEHeader13bitsPerSample',
      )

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @audioFormat.SET
    def _setAudioFormat(self, value: int) -> None:
      """
      Writes Qt's data member 'quint16
      QWaveDecoder::WAVEHeader::audioFormat'. Anything but what the member
      holds is refused with 'TypeException'.
      """
      if not isinstance(value, int):
        raise TypeException('audioFormat', value, int)
      #  writes the data member quint16 QWaveDecoder::WAVEHeader::audioFormat
      self.uglySide.call(
          'ritual_set_12QWaveDecoder10WAVEHeader11audioFormat', value,
      )

    @numChannels.SET
    def _setNumChannels(self, value: int) -> None:
      """
      Writes Qt's data member 'quint16
      QWaveDecoder::WAVEHeader::numChannels'. Anything but what the member
      holds is refused with 'TypeException'.
      """
      if not isinstance(value, int):
        raise TypeException('numChannels', value, int)
      #  writes the data member quint16 QWaveDecoder::WAVEHeader::numChannels
      self.uglySide.call(
          'ritual_set_12QWaveDecoder10WAVEHeader11numChannels', value,
      )

    @sampleRate.SET
    def _setSampleRate(self, value: int) -> None:
      """
      Writes Qt's data member 'quint32 QWaveDecoder::WAVEHeader::sampleRate'.
      Anything but what the member holds is refused with 'TypeException'.
      """
      if not isinstance(value, int):
        raise TypeException('sampleRate', value, int)
      #  writes the data member quint32 QWaveDecoder::WAVEHeader::sampleRate
      self.uglySide.call(
          'ritual_set_12QWaveDecoder10WAVEHeader10sampleRate', value,
      )

    @byteRate.SET
    def _setByteRate(self, value: int) -> None:
      """
      Writes Qt's data member 'quint32 QWaveDecoder::WAVEHeader::byteRate'.
      Anything but what the member holds is refused with 'TypeException'.
      """
      if not isinstance(value, int):
        raise TypeException('byteRate', value, int)
      #  writes the data member quint32 QWaveDecoder::WAVEHeader::byteRate
      self.uglySide.call(
          'ritual_set_12QWaveDecoder10WAVEHeader8byteRate', value,
      )

    @blockAlign.SET
    def _setBlockAlign(self, value: int) -> None:
      """
      Writes Qt's data member 'quint16 QWaveDecoder::WAVEHeader::blockAlign'.
      Anything but what the member holds is refused with 'TypeException'.
      """
      if not isinstance(value, int):
        raise TypeException('blockAlign', value, int)
      #  writes the data member quint16 QWaveDecoder::WAVEHeader::blockAlign
      self.uglySide.call(
          'ritual_set_12QWaveDecoder10WAVEHeader10blockAlign', value,
      )

    @bitsPerSample.SET
    def _setBitsPerSample(self, value: int) -> None:
      """
      Writes Qt's data member 'quint16
      QWaveDecoder::WAVEHeader::bitsPerSample'. Anything but what the member
      holds is refused with 'TypeException'.
      """
      if not isinstance(value, int):
        raise TypeException('bitsPerSample', value, int)
      #  writes the data member quint16
      #      QWaveDecoder::WAVEHeader::bitsPerSample
      self.uglySide.call(
          'ritual_set_12QWaveDecoder10WAVEHeader13bitsPerSample', value,
      )

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    def __copy__(self) -> WAVEHeader:
      """
      Gives a new QWaveDecoder::WAVEHeader made by Qt's copy constructor: a
      C++ QWaveDecoder::WAVEHeader of its own, which Python owns, holding
      what this one holds.
      """
      return QWaveDecoder.WAVEHeader(self)

    def __deepcopy__(self, memo: dict) -> WAVEHeader:
      """As '__copy__': C++ copies a QWaveDecoder::WAVEHeader whole."""
      return QWaveDecoder.WAVEHeader(self)

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @overload()
    def __init__(self) -> None:
      """
      Notes what was given, for Qt's
      'QWaveDecoder::WAVEHeader::WAVEHeader()', which is called at the first
      use.

      Qt's own words:
      https://doc.qt.io/qt-6/qwavedecoder-waveheader.html#WAVEHeader
      """
      #  QWaveDecoder::WAVEHeader::WAVEHeader()
      self._noteCreation(QWaveDecoder.WAVEHeader, lambda: Rituals.callFrom(
          'QtMultimedia', 'ritual_ZN12QWaveDecoder10WAVEHeaderC1Ev',
      ))

    @overload(THIS)
    def __init__(self, other: QWaveDecoder.WAVEHeader) -> None:
      """
      Notes what was given, for Qt's
      'QWaveDecoder::WAVEHeader::WAVEHeader(const QWaveDecoder::WAVEHeader
      &other)', which is called at the first use.

      Qt's own words:
      https://doc.qt.io/qt-6/qwavedecoder-waveheader.html#WAVEHeader

      Parameters
      ----------

      other : QWaveDecoder.WAVEHeader
        Passed on as a value: Qt reads the C++ QWaveDecoder::WAVEHeader,
        which stays Python's own.
      """
      #  QWaveDecoder::WAVEHeader::WAVEHeader(const QWaveDecoder::WAVEHeader
      #      &other)
      self._noteCreation(QWaveDecoder.WAVEHeader, lambda: Rituals.callFrom(
          'QtMultimedia', 'ritual_ZN12QWaveDecoder10WAVEHeaderC1ERKS0_',
          self._valueOf(other),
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

  class chunk(CuteMixin, metaclass=MetaCute):
    """
    The cute side of Qt's QWaveDecoder::chunk: a plain Python object standing
    in front of one C++ QWaveDecoder::chunk.

    C++ hands a QWaveDecoder::chunk around as a copy, so every C++
    QWaveDecoder::chunk behind a cute one is Python's own: it is removed, by
    the ritual named in '__delete_ritual__', when the cute object goes.

    What exists
    -----------

    No function of Qt's QWaveDecoder::chunk yet. It can be made from Python,
    in 2 ways; see '__init__'. The data members of Qt's QWaveDecoder::chunk
    that Python can read are attributes, 1 in all: 'size'; see the section
    'NAMESPACE'.

    What has a ritual and is left out, and why
    ------------------------------------------

    - Qt's 'QWaveDecoder::chunk::~chunk()': the destructor: Python removes
      its C++ QWaveDecoder::chunk by it, and has no other use for it.

    What to expect
    --------------

    - The C++ QWaveDecoder::chunk is created at the first use, not by
      'QWaveDecoder::chunk(...)'.
    - A wrong argument is refused in Python, with 'DispatchException', and
      never reaches C++.
    - None is taken wherever Qt takes an object by its address, or text as C
      has it, and is passed on as nothing. Whether Qt can do with nothing
      there is as in C++.
    - A function giving a QWaveDecoder::chunk back gives a copy the ritual
      made for Python, in a new cute QWaveDecoder::chunk.
    """

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    #  Class Variables
    #  The class of Qt this class stands for.
    __qt_class__ = 'QWaveDecoder::chunk'

    #  Qt's '~QWaveDecoder::chunk()'. Naming it makes this a value class:
    #  Python owns every C++ QWaveDecoder::chunk behind a cute one, and
    #  removes it by this ritual.
    __delete_ritual__ = 'ritual_ZN12QWaveDecoder5chunkD1Ev'

    #  Fallback Variables

    #  Private Variables

    #  Public Variables
    #  The data members of Qt's QWaveDecoder::chunk, each read and written by
    #  rituals of its own. A member that is a value of a class is read in
    #  place: what reading it gives stands for the member itself, so a change
    #  made through it changes this object, as in C++. One that cannot be
    #  changed has no function writing it, and writing it is refused.
    size = Field()

    #  Virtual Variables

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @size.GET
    def _getSize(self) -> int:
      """
      Reads Qt's data member 'quint32 QWaveDecoder::chunk::size'.
      """
      #  reads the data member quint32 QWaveDecoder::chunk::size
      return self.uglySide.call('ritual_get_12QWaveDecoder5chunk4size')

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @size.SET
    def _setSize(self, value: int) -> None:
      """
      Writes Qt's data member 'quint32 QWaveDecoder::chunk::size'. Anything
      but what the member holds is refused with 'TypeException'.
      """
      if not isinstance(value, int):
        raise TypeException('size', value, int)
      #  writes the data member quint32 QWaveDecoder::chunk::size
      self.uglySide.call('ritual_set_12QWaveDecoder5chunk4size', value)

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    def __copy__(self) -> chunk:
      """
      Gives a new QWaveDecoder::chunk made by Qt's copy constructor: a C++
      QWaveDecoder::chunk of its own, which Python owns, holding what this
      one holds.
      """
      return QWaveDecoder.chunk(self)

    def __deepcopy__(self, memo: dict) -> chunk:
      """As '__copy__': C++ copies a QWaveDecoder::chunk whole."""
      return QWaveDecoder.chunk(self)

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @overload()
    def __init__(self) -> None:
      """
      Notes what was given, for Qt's 'QWaveDecoder::chunk::chunk()', which is
      called at the first use.

      Qt's own words: https://doc.qt.io/qt-6/qwavedecoder-chunk.html#chunk
      """
      #  QWaveDecoder::chunk::chunk()
      self._noteCreation(QWaveDecoder.chunk, lambda: Rituals.callFrom(
          'QtMultimedia', 'ritual_ZN12QWaveDecoder5chunkC1Ev',
      ))

    @overload(THIS)
    def __init__(self, other: QWaveDecoder.chunk) -> None:
      """
      Notes what was given, for Qt's 'QWaveDecoder::chunk::chunk(const
      QWaveDecoder::chunk &other)', which is called at the first use.

      Qt's own words: https://doc.qt.io/qt-6/qwavedecoder-chunk.html#chunk

      Parameters
      ----------

      other : QWaveDecoder.chunk
        Passed on as a value: Qt reads the C++ QWaveDecoder::chunk, which
        stays Python's own.
      """
      #  QWaveDecoder::chunk::chunk(const QWaveDecoder::chunk &other)
      self._noteCreation(QWaveDecoder.chunk, lambda: Rituals.callFrom(
          'QtMultimedia', 'ritual_ZN12QWaveDecoder5chunkC1ERKS0_',
          self._valueOf(other),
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
    Calls Qt's 'QString QWaveDecoder::tr(const char *s, const char *c, int
    n)'.

    Qt's own words: https://doc.qt.io/qt-6/qwavedecoder.html#tr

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
    #  QString QWaveDecoder::tr(const char *s, const char *c, int n)
    return Rituals.callFrom(
        'QtMultimedia', 'ritual_ZN12QWaveDecoder2trEPKcS1_i',
        CuteMixin._bytesOf(s), CuteMixin._bytesOf(c), n,
    )

  @staticmethod
  def headerLength() -> int:
    """
    Calls Qt's 'qint64 QWaveDecoder::headerLength()'.

    Qt's own words: https://doc.qt.io/qt-6/qwavedecoder.html#headerLength
    """
    #  qint64 QWaveDecoder::headerLength()
    return Rituals.callFrom(
        'QtMultimedia', 'ritual_ZN12QWaveDecoder12headerLengthEv',
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QWaveDecoder'
  #  The signals Qt declares in QWaveDecoder, by name; 'MetaCute' makes each
  #  a 'Signal'.
  __qt_signals__ = ('formatKnown', 'parsingError')

  #  A C++ QWaveDecoder Python makes is of a Cute++ class, in which Python
  #  can take functions over. This ritual hands one over; see
  #  'CuteMixin._takeOver'.
  __take_ritual__ = 'ritual_take_QWaveDecoder'

  #  The functions Qt calls itself that QWaveDecoder is the first to declare.
  #  A class of a program built on it can write one anew, and Qt then calls
  #  that. For each name: the key C++ knows the function by, what it gives,
  #  and what it takes.
  __virtual_functions__ = {
      'open': (
          ('_ZN12QWaveDecoder4openE6QFlagsIN13QIODeviceBase12OpenModeFlagEE',
           ('bool', 'number', ''),
           (
               ('int', 'flags', 'QtCore:QIODeviceBase.OpenModeFlag'),
           )),
      ),
  }

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QWaveDecoder, each read and written by rituals
  #  of its own. A member that is a value of a class is read in place: what
  #  reading it gives stands for the member itself, so a change made through
  #  it changes this object, as in C++. One that cannot be changed has no
  #  function writing it, and writing it is refused.
  haveFormat = Field()
  haveHeader = Field()
  dataSize = Field()
  device = Field()
  format = Field()
  m_byteSwap = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @haveFormat.GET
  def _getHaveFormat(self) -> bool:
    """
    Reads Qt's data member 'bool QWaveDecoder::haveFormat'.
    """
    #  reads the data member bool QWaveDecoder::haveFormat
    return self.uglySide.call('ritual_get_12QWaveDecoder10haveFormat')

  @haveHeader.GET
  def _getHaveHeader(self) -> bool:
    """
    Reads Qt's data member 'bool QWaveDecoder::haveHeader'.
    """
    #  reads the data member bool QWaveDecoder::haveHeader
    return self.uglySide.call('ritual_get_12QWaveDecoder10haveHeader')

  @dataSize.GET
  def _getDataSize(self) -> int:
    """
    Reads Qt's data member 'qint64 QWaveDecoder::dataSize'.
    """
    #  reads the data member qint64 QWaveDecoder::dataSize
    return self.uglySide.call('ritual_get_12QWaveDecoder8dataSize')

  @device.GET
  def _getDevice(self) -> Optional[QIODevice]:
    """
    Reads Qt's data member 'QIODevice * QWaveDecoder::device'.
    """
    #  reads the data member QIODevice * QWaveDecoder::device
    address = self.uglySide.call('ritual_get_12QWaveDecoder6device')
    return QIODevice._cuteAt(address)

  @format.GET
  def _getFormat(self) -> QAudioFormat:
    """
    Reads Qt's data member 'QAudioFormat QWaveDecoder::format' in place: what
    it gives stands for the member itself, and a change made through it
    changes this QWaveDecoder. It keeps this object alive while it is held.
    """
    #  reads the data member QAudioFormat QWaveDecoder::format
    address = self.uglySide.call('ritual_get_12QWaveDecoder6format')
    from . import QAudioFormat
    return QAudioFormat._cuteInside(address, self)

  @m_byteSwap.GET
  def _getM_byteSwap(self) -> bool:
    """
    Reads Qt's data member 'bool QWaveDecoder::m_byteSwap'.
    """
    #  reads the data member bool QWaveDecoder::m_byteSwap
    return self.uglySide.call('ritual_get_12QWaveDecoder10m_byteSwap')

  def metaObject(self) -> Optional[QMetaObject]:
    """
    Calls Qt's 'const QMetaObject *QWaveDecoder::metaObject() const'.

    Qt's own words: https://doc.qt.io/qt-6/qwavedecoder.html#metaObject

    Returns
    -------

    Optional[QMetaObject]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  const QMetaObject *QWaveDecoder::metaObject() const
    address = self.uglySide.call('ritual_ZNK12QWaveDecoder10metaObjectEv')
    from ..QtCore import QMetaObject
    return QMetaObject._cuteAt(address)

  def audioFormat(self) -> QAudioFormat:
    """
    Calls Qt's 'QAudioFormat QWaveDecoder::audioFormat() const'.

    Qt's own words: https://doc.qt.io/qt-6/qwavedecoder.html#audioFormat

    Returns
    -------

    QAudioFormat
      A new cute QAudioFormat around the copy Qt gave back. Python owns it.
    """
    #  QAudioFormat QWaveDecoder::audioFormat() const
    address = self.uglySide.call('ritual_ZNK12QWaveDecoder11audioFormatEv')
    from . import QAudioFormat
    return QAudioFormat._cuteOwning(address)

  def duration(self) -> int:
    """
    Calls Qt's 'int QWaveDecoder::duration() const'.

    Qt's own words: https://doc.qt.io/qt-6/qwavedecoder.html#duration
    """
    #  int QWaveDecoder::duration() const
    return self.uglySide.call('ritual_ZNK12QWaveDecoder8durationEv')

  def pos(self) -> int:
    """
    Calls Qt's 'qint64 QWaveDecoder::pos() const'.

    Qt's own words: https://doc.qt.io/qt-6/qwavedecoder.html#pos
    """
    #  qint64 QWaveDecoder::pos() const
    ritual = 'ritual_ZNK12QWaveDecoder3posEv'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZNK12QWaveDecoder3posEv'
    return self.uglySide.call(ritual)

  def size(self) -> int:
    """
    Calls Qt's 'qint64 QWaveDecoder::size() const'.

    Qt's own words: https://doc.qt.io/qt-6/qwavedecoder.html#size
    """
    #  qint64 QWaveDecoder::size() const
    ritual = 'ritual_ZNK12QWaveDecoder4sizeEv'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZNK12QWaveDecoder4sizeEv'
    return self.uglySide.call(ritual)

  def isSequential(self) -> bool:
    """
    Calls Qt's 'bool QWaveDecoder::isSequential() const'.

    Qt's own words: https://doc.qt.io/qt-6/qwavedecoder.html#isSequential
    """
    #  bool QWaveDecoder::isSequential() const
    ritual = 'ritual_ZNK12QWaveDecoder12isSequentialEv'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZNK12QWaveDecoder12isSequentialEv'
    return self.uglySide.call(ritual)

  def bytesAvailable(self) -> int:
    """
    Calls Qt's 'qint64 QWaveDecoder::bytesAvailable() const'.

    Qt's own words: https://doc.qt.io/qt-6/qwavedecoder.html#bytesAvailable
    """
    #  qint64 QWaveDecoder::bytesAvailable() const
    ritual = 'ritual_ZNK12QWaveDecoder14bytesAvailableEv'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZNK12QWaveDecoder14bytesAvailableEv'
    return self.uglySide.call(ritual)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @haveFormat.SET
  def _setHaveFormat(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool QWaveDecoder::haveFormat'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('haveFormat', value, bool)
    #  writes the data member bool QWaveDecoder::haveFormat
    self.uglySide.call('ritual_set_12QWaveDecoder10haveFormat', value)

  @haveHeader.SET
  def _setHaveHeader(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool QWaveDecoder::haveHeader'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('haveHeader', value, bool)
    #  writes the data member bool QWaveDecoder::haveHeader
    self.uglySide.call('ritual_set_12QWaveDecoder10haveHeader', value)

  @dataSize.SET
  def _setDataSize(self, value: int) -> None:
    """
    Writes Qt's data member 'qint64 QWaveDecoder::dataSize'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('dataSize', value, int)
    #  writes the data member qint64 QWaveDecoder::dataSize
    self.uglySide.call('ritual_set_12QWaveDecoder8dataSize', value)

  @device.SET
  def _setDevice(self, value: QIODevice) -> None:
    """
    Writes Qt's data member 'QIODevice * QWaveDecoder::device'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (QIODevice, NoneType)):
      raise TypeException('device', value, QIODevice, NoneType)
    #  writes the data member QIODevice * QWaveDecoder::device
    self.uglySide.call(
        'ritual_set_12QWaveDecoder6device', self._addressOf(value),
    )

  @format.SET
  def _setFormat(self, value: QAudioFormat) -> None:
    """
    Writes Qt's data member 'QAudioFormat QWaveDecoder::format'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    from . import QAudioFormat
    if not isinstance(value, QAudioFormat):
      raise TypeException('format', value, QAudioFormat)
    #  writes the data member QAudioFormat QWaveDecoder::format
    self.uglySide.call(
        'ritual_set_12QWaveDecoder6format', self._valueOf(value),
    )

  @m_byteSwap.SET
  def _setM_byteSwap(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool QWaveDecoder::m_byteSwap'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('m_byteSwap', value, bool)
    #  writes the data member bool QWaveDecoder::m_byteSwap
    self.uglySide.call('ritual_set_12QWaveDecoder10m_byteSwap', value)

  @overload(QIODevice)
  @overload(NoneType)
  def setIODevice(self, device: Optional[QIODevice]) -> None:
    """
    Calls Qt's 'void QWaveDecoder::setIODevice(QIODevice *device)'.

    Qt's own words: https://doc.qt.io/qt-6/qwavedecoder.html#setIODevice

    Parameters
    ----------

    device : Optional[QIODevice]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QWaveDecoder::setIODevice(QIODevice *device)
    self.uglySide.call(
        'ritual_ZN12QWaveDecoder11setIODeviceEP9QIODevice',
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

  @overload(QIODevice)
  @overload(NoneType)
  @overload(QIODevice, QObject)
  @overload(QIODevice, NoneType)
  @overload(NoneType, QObject)
  @overload(NoneType, NoneType)
  def __init__(
      self,
      device: Optional[QIODevice],
      parent: Optional[QObject] = None,
  ) -> None:
    """
    Notes what was given, for Qt's 'QWaveDecoder::QWaveDecoder(QIODevice
    *device, QObject *parent)', which is called at the first use.

    Qt's own words: https://doc.qt.io/qt-6/qwavedecoder.html#QWaveDecoder

    Parameters
    ----------

    device : Optional[QIODevice]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    parent : Optional[QObject]
      Passed on as the address of its C++ object. None is passed on as no
      object. May be left out, as in Qt: it is then None.
    """
    #  QWaveDecoder::QWaveDecoder(QIODevice *device, QObject *parent)
    self._noteCreation(QWaveDecoder, lambda: Rituals.callFrom(
        'QtMultimedia', 'ritual_ZN12QWaveDecoderC1EP9QIODeviceP7QObject',
        self._addressOf(device), self._addressOf(parent, 'QObject'),
    ))

  @overload(QIODevice, QAudioFormat)
  @overload(NoneType, QAudioFormat)
  @overload(QIODevice, QAudioFormat, QObject)
  @overload(QIODevice, QAudioFormat, NoneType)
  @overload(NoneType, QAudioFormat, QObject)
  @overload(NoneType, QAudioFormat, NoneType)
  def __init__(
      self,
      device: Optional[QIODevice],
      format: QAudioFormat,
      parent: Optional[QObject] = None,
  ) -> None:
    """
    Notes what was given, for Qt's 'QWaveDecoder::QWaveDecoder(QIODevice
    *device, const QAudioFormat &format, QObject *parent)', which is called
    at the first use.

    Qt's own words: https://doc.qt.io/qt-6/qwavedecoder.html#QWaveDecoder

    Parameters
    ----------

    device : Optional[QIODevice]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    format : QAudioFormat
      Passed on as a value: Qt reads the C++ QAudioFormat, which stays
      Python's own.

    parent : Optional[QObject]
      Passed on as the address of its C++ object. None is passed on as no
      object. May be left out, as in Qt: it is then None.
    """
    #  QWaveDecoder::QWaveDecoder(QIODevice *device, const QAudioFormat
    #      &format, QObject *parent)
    self._noteCreation(QWaveDecoder, lambda: Rituals.callFrom(
        'QtMultimedia',
        'ritual_ZN12QWaveDecoderC1EP9QIODeviceRK12QAudioFormatP7QObject',
        self._addressOf(device), self._valueOf(format),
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

  def getDevice(self) -> Optional[QIODevice]:
    """
    Calls Qt's 'QIODevice *QWaveDecoder::getDevice()'.

    Qt's own words: https://doc.qt.io/qt-6/qwavedecoder.html#getDevice

    Returns
    -------

    Optional[QIODevice]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QIODevice *QWaveDecoder::getDevice()
    address = self.uglySide.call('ritual_ZN12QWaveDecoder9getDeviceEv')
    return QIODevice._cuteAt(address)

  @overload(QIODeviceBase.OpenMode)
  def open(self, mode: QIODeviceBase.OpenMode) -> bool:
    """
    Calls Qt's 'bool QWaveDecoder::open(QIODevice::OpenMode mode)'.

    Qt's own words: https://doc.qt.io/qt-6/qwavedecoder.html#open

    Parameters
    ----------

    mode : QIODeviceBase.OpenMode
      Passed on as its number.
    """
    #  bool QWaveDecoder::open(QIODevice::OpenMode mode)
    ritual = (
        'ritual_ZN12QWaveDecoder4openE6QFlagsIN13QIODeviceBase12OpenModeFla'
        'gEE')
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZN12QWaveDecoder4openE6QFlagsIN13QIODeviceBase12OpenM'
          'odeFlagEE')
    return self.uglySide.call(ritual, mode.value)

  def close(self) -> None:
    """
    Calls Qt's 'void QWaveDecoder::close()'.

    Qt's own words: https://doc.qt.io/qt-6/qwavedecoder.html#close
    """
    #  void QWaveDecoder::close()
    ritual = 'ritual_ZN12QWaveDecoder5closeEv'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZN12QWaveDecoder5closeEv'
    self.uglySide.call(ritual)

  @overload(int)
  def seek(self, pos: int) -> bool:
    """
    Calls Qt's 'bool QWaveDecoder::seek(qint64 pos)'.

    Qt's own words: https://doc.qt.io/qt-6/qwavedecoder.html#seek

    Parameters
    ----------

    pos : int
      Passed on as it is.
    """
    #  bool QWaveDecoder::seek(qint64 pos)
    ritual = 'ritual_ZN12QWaveDecoder4seekEx'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZN12QWaveDecoder4seekEx'
    return self.uglySide.call(ritual, pos)

  def formatKnown(self) -> None:
    """
    Calls Qt's 'void QWaveDecoder::formatKnown()'.

    Qt's own words: https://doc.qt.io/qt-6/qwavedecoder.html#formatKnown
    """
    #  void QWaveDecoder::formatKnown()
    self.uglySide.call('ritual_ZN12QWaveDecoder11formatKnownEv')

  def parsingError(self) -> None:
    """
    Calls Qt's 'void QWaveDecoder::parsingError()'.

    Qt's own words: https://doc.qt.io/qt-6/qwavedecoder.html#parsingError
    """
    #  void QWaveDecoder::parsingError()
    self.uglySide.call('ritual_ZN12QWaveDecoder12parsingErrorEv')

  def handleData(self) -> None:
    """
    Calls Qt's 'void QWaveDecoder::handleData()'.

    Qt's own words: https://doc.qt.io/qt-6/qwavedecoder.html#handleData
    """
    #  void QWaveDecoder::handleData()
    self.uglySide.call('ritual_ZN12QWaveDecoder10handleDataEv')

  @overload(object, int)
  def readData(self, data: object, maxlen: int) -> int:
    """
    Calls Qt's 'qint64 QWaveDecoder::readData(char *data, qint64 maxlen)'.

    Qt's own words: https://doc.qt.io/qt-6/qwavedecoder.html#readData

    Parameters
    ----------

    data : object
      Memory Qt writes: a writable object with the buffer protocol, as a
      bytearray, a writable memoryview or an array.array, as large as Qt
      needs: Python cannot know how much Qt writes there. Qt is handed where
      it begins. An int is taken as an address and passed on as it is, and
      None as no address.

    maxlen : int
      Passed on as it is.
    """
    #  qint64 QWaveDecoder::readData(char *data, qint64 maxlen)
    data = self._memoryOf(data, ctypes.c_char, True)
    ritual = 'ritual_ZN12QWaveDecoder8readDataEPcx'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZN12QWaveDecoder8readDataEPcx'
    return self.uglySide.call(ritual, data[0], maxlen)

  @overload(bytes)
  def writeData(self, data: bytes) -> int:
    """
    Calls Qt's 'qint64 QWaveDecoder::writeData(const char *data, qint64
    len)'.

    Qt's own words: https://doc.qt.io/qt-6/qwavedecoder.html#writeData

    Parameters
    ----------

    data : bytes
      Passed on as Qt takes them: where the bytes begin, and how many there
      are.
    """
    #  qint64 QWaveDecoder::writeData(const char *data, qint64 len)
    ritual = 'ritual_ZN12QWaveDecoder9writeDataEPKcx'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZN12QWaveDecoder9writeDataEPKcx'
    return self.uglySide.call(ritual, data, len(data))

  def writeHeader(self) -> bool:
    """
    Calls Qt's 'bool QWaveDecoder::writeHeader()'.

    Qt's own words: https://doc.qt.io/qt-6/qwavedecoder.html#writeHeader
    """
    #  bool QWaveDecoder::writeHeader()
    return self.uglySide.call('ritual_ZN12QWaveDecoder11writeHeaderEv')

  def writeDataLength(self) -> bool:
    """
    Calls Qt's 'bool QWaveDecoder::writeDataLength()'.

    Qt's own words: https://doc.qt.io/qt-6/qwavedecoder.html#writeDataLength
    """
    #  bool QWaveDecoder::writeDataLength()
    return self.uglySide.call('ritual_ZN12QWaveDecoder15writeDataLengthEv')

  def parsingFailed(self) -> None:
    """
    Calls Qt's 'void QWaveDecoder::parsingFailed()'.

    Qt's own words: https://doc.qt.io/qt-6/qwavedecoder.html#parsingFailed
    """
    #  void QWaveDecoder::parsingFailed()
    self.uglySide.call('ritual_ZN12QWaveDecoder13parsingFailedEv')
