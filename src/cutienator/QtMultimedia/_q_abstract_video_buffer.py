"""
QAbstractVideoBuffer binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtMultimedia/qabstractvideobuffer.h, Qt 6.12.0. Changes made here are
#  lost, save 'MapData.bytesPerLine', 'data' and 'dataSize', and
#  '_askVirtual' with what it calls, written by hand on 2026-12-26 (the
#  ledger's P345), and kept by hand; see bin/dev_tooling/by_hand.txt.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.waitaminute import TypeException

from ..cute import AbstractCute, CuteMixin, MetaCute
from ..occult import Rituals
from . import QVideoFrame

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Any, List, Optional, Tuple

  from . import QVideoFrameFormat


class QAbstractVideoBuffer(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's QAbstractVideoBuffer: a plain Python object standing
  in front of one C++ QAbstractVideoBuffer.

  What exists
  -----------

  Every function of Qt's QAbstractVideoBuffer that has a ritual and that
  Python can call so far, 3 names in all: 'map', 'unmap', 'format'. It can be
  made from Python, in 1 way; see '__init__'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QAbstractVideoBuffer::~QAbstractVideoBuffer()': the destructor:
    Python never removes a C++ QAbstractVideoBuffer.

  What to expect
  --------------

  - The C++ QAbstractVideoBuffer is created at the first use, not by
    'QAbstractVideoBuffer(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++ QAbstractVideoBuffer.
  """

  #  The classes Qt writes inside QAbstractVideoBuffer, each a class in here
  #  as in C++.

  class MapData(CuteMixin, metaclass=MetaCute):
    """
    The cute side of Qt's QAbstractVideoBuffer::MapData: a plain Python
    object standing in front of one C++ QAbstractVideoBuffer::MapData.

    C++ hands a QAbstractVideoBuffer::MapData around as a copy, so every C++
    QAbstractVideoBuffer::MapData behind a cute one is Python's own: it is
    removed, by the ritual named in '__delete_ritual__', when the cute object
    goes.

    What exists
    -----------

    No function of Qt's QAbstractVideoBuffer::MapData yet. It can be made
    from Python, in 2 ways; see '__init__'. The data members of Qt's
    QAbstractVideoBuffer::MapData that Python can read are attributes, 4 in
    all: 'planeCount', 'bytesPerLine', 'data', 'dataSize'; see the section
    'NAMESPACE'.

    What has a ritual and is left out, and why
    ------------------------------------------

    - Qt's 'QAbstractVideoBuffer::MapData::~MapData()': the destructor:
      Python removes its C++ QAbstractVideoBuffer::MapData by it, and has no
      other use for it.

    What to expect
    --------------

    - The C++ QAbstractVideoBuffer::MapData is created by
      'QAbstractVideoBuffer::MapData(...)' at once where it is handed a cute
      object, a list, a map or memory, which Qt reads as it is then, as C++
      does; else at the first use.
    - A wrong argument is refused in Python, with 'DispatchException', and
      never reaches C++.
    - None is taken wherever Qt takes an object by its address, or text as C
      has it, and is passed on as nothing. Whether Qt can do with nothing
      there is as in C++.
    - A function giving a QAbstractVideoBuffer::MapData back gives a copy the
      ritual made for Python, in a new cute QAbstractVideoBuffer::MapData.
    """

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    #  Class Variables
    #  The class of Qt this class stands for.
    __qt_class__ = 'QAbstractVideoBuffer::MapData'

    #  Qt's '~QAbstractVideoBuffer::MapData()'. Naming it makes this a value
    #  class: Python owns every C++ QAbstractVideoBuffer::MapData behind a
    #  cute one, and removes it by this ritual.
    __delete_ritual__ = 'ritual_ZN20QAbstractVideoBuffer7MapDataD1Ev'

    #  Fallback Variables

    #  Private Variables

    #  Public Variables
    #  The data members of Qt's QAbstractVideoBuffer::MapData, each read and
    #  written by rituals of its own. A member that is a value of a class is
    #  read in place: what reading it gives stands for the member itself, so
    #  a change made through it changes this object, as in C++. One that
    #  cannot be changed has no function writing it, and writing it is
    #  refused.
    planeCount = Field()
    #  The arrays of four: a list of four, one for each plane, in either
    #  direction; fewer leave the rest at 0. By hand on 2026-12-26 (the
    #  ledger's P345), as is all that follows about them.
    bytesPerLine = Field()
    data = Field()
    dataSize = Field()

    #  The memory of a program behind 'data', by the plane: how many bytes it
    #  has, and what holds it. None where an address was given, or nothing.
    __plane_memory__ = (None, None, None, None)  # type: Tuple[Any, ...]

    #  Virtual Variables

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @planeCount.GET
    def _getPlaneCount(self) -> int:
      """
      Reads Qt's data member 'int QAbstractVideoBuffer::MapData::planeCount'.
      """
      #  reads the data member int QAbstractVideoBuffer::MapData::planeCount
      return self.uglySide.call(
          'ritual_get_20QAbstractVideoBuffer7MapData10planeCount',
      )

    def _readRow(self, member: int) -> List[int]:
      """Reads one of the arrays of four, by its number in the ritual."""
      return [self.uglySide.call('ritual_cute_map_data_read', member, plane)
              for plane in range(4)]

    @bytesPerLine.GET
    def _getBytesPerLine(self) -> List[int]:
      """Reads Qt's data member 'int
      QAbstractVideoBuffer::MapData::bytesPerLine[4]': how many bytes a line
      of each plane takes."""
      return self._readRow(0)

    @dataSize.GET
    def _getDataSize(self) -> List[int]:
      """Reads Qt's data member 'int
      QAbstractVideoBuffer::MapData::dataSize[4]': how many bytes each plane
      has."""
      return self._readRow(1)

    @data.GET
    def _getData(self) -> List[Optional[int]]:
      """Reads Qt's data member 'uchar
      *QAbstractVideoBuffer::MapData::data[4]': where each plane begins, as
      an address, or None."""
      return [place or None for place in self._readRow(2)]

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @planeCount.SET
    def _setPlaneCount(self, value: int) -> None:
      """
      Writes Qt's data member 'int
      QAbstractVideoBuffer::MapData::planeCount'. Anything but what the
      member holds is refused with 'TypeException'.
      """
      if not isinstance(value, int):
        raise TypeException('planeCount', value, int)
      #  writes the data member int QAbstractVideoBuffer::MapData::planeCount
      self.uglySide.call(
          'ritual_set_20QAbstractVideoBuffer7MapData10planeCount', value,
      )

    @staticmethod
    def _rowOf(name: str, values: Any) -> List[Any]:
      """
      Gives four entries of what was handed for one of the arrays, None for
      those left out.

      Raises
      ------

      TypeException
        It is no list and no tuple.

      ValueError
        It has more than four: C++ has no room for them.
      """
      if not isinstance(values, (list, tuple)):
        raise TypeException(name, values, list, tuple)
      if len(values) > 4:
        infoSpec = """'%s' has a place for each of four planes, and %d were
        given."""
        info = infoSpec % (name, len(values))
        raise ValueError(' '.join(info.split()))
      return [*values, *([None] * (4 - len(values)))]

    def _writeNumbers(self, name: str, member: int, values: Any) -> None:
      """
      Writes one of the two arrays of numbers.

      Raises
      ------

      TypeException
        One of them is no whole number.

      ValueError
        One of them is below 0, or no 'int' of C++ holds it.
      """
      row = [0 if each is None else each
             for each in self._rowOf(name, values)]
      for each in row:
        if not isinstance(each, int) or isinstance(each, bool):
          raise TypeException(name, each, int)
        if not 0 <= each < 2 ** 31:
          infoSpec = """%d bytes are none Qt can count in '%s'."""
          raise ValueError(infoSpec % (each, name))
      for plane, each in enumerate(row):
        self.uglySide.call('ritual_cute_map_data_write', member, plane, each)

    @bytesPerLine.SET
    def _setBytesPerLine(self, values: Any) -> None:
      """Writes how many bytes a line of each plane takes; see
      '_writeNumbers'."""
      self._writeNumbers('bytesPerLine', 0, values)

    @dataSize.SET
    def _setDataSize(self, values: Any) -> None:
      """Writes how many bytes each plane has; see '_writeNumbers'."""
      self._writeNumbers('dataSize', 1, values)

    @data.SET
    def _setData(self, values: Any) -> None:
      """
      Writes where each plane begins.

      Each is memory, any object with the buffer protocol, as a bytearray, a
      memoryview or an array of numpy, which this object holds from here on;
      or an address, an int; or None. What a program gives Qt with its 'map'
      is held until 'unmap'. Memory that cannot be written, as bytes, is
      copied: Qt may write there where the frame is mapped for it.

      Raises
      ------

      TypeError
        One is no memory.

      TypeException, ValueError
        See '_rowOf'.
      """
      row, held = self._rowOf('data', values), []
      places = []
      for each in row:
        if isinstance(each, (str, list, tuple)):
          raise TypeException('data', each, bytes, bytearray, memoryview)
        place, holder = self._memoryOf(each, None, False)
        places.append(place or 0)
        isAddress = each is None or isinstance(each, int)
        held.append(None if isAddress else (
            memoryview(each).nbytes, holder, each))
      self.__plane_memory__ = (*held,)
      for plane, place in enumerate(places):
        self.uglySide.call('ritual_cute_map_data_write', 2, plane, place)

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    def __copy__(self) -> MapData:
      """
      Gives a new QAbstractVideoBuffer::MapData made by Qt's copy
      constructor: a C++ QAbstractVideoBuffer::MapData of its own, which
      Python owns, holding what this one holds.
      """
      return QAbstractVideoBuffer.MapData(self)

    def __deepcopy__(self, memo: dict) -> MapData:
      """As '__copy__': C++ copies a QAbstractVideoBuffer::MapData whole."""
      return QAbstractVideoBuffer.MapData(self)

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @overload()
    def __init__(self) -> None:
      """
      Notes what was given, for Qt's
      'QAbstractVideoBuffer::MapData::MapData()', which is called at the
      first use.

      Qt's own words:
      https://doc.qt.io/qt-6/qabstractvideobuffer-mapdata.html#MapData
      """
      #  QAbstractVideoBuffer::MapData::MapData()
      self._noteCreation(
          QAbstractVideoBuffer.MapData, lambda: Rituals.callFrom(
              'QtMultimedia', 'ritual_ZN20QAbstractVideoBuffer7MapDataC1Ev',
          ))

    @overload(THIS)
    def __init__(self, other: QAbstractVideoBuffer.MapData) -> None:
      """
      Calls Qt's 'QAbstractVideoBuffer::MapData::MapData(const
      QAbstractVideoBuffer::MapData &other)' at once, as C++ does: Qt reads
      what it is handed as it is now.

      Qt's own words:
      https://doc.qt.io/qt-6/qabstractvideobuffer-mapdata.html#MapData

      Parameters
      ----------

      other : QAbstractVideoBuffer.MapData
        Passed on as a value: Qt reads the C++ QAbstractVideoBuffer::MapData,
        which stays Python's own.
      """
      #  QAbstractVideoBuffer::MapData::MapData(const
      #      QAbstractVideoBuffer::MapData &other)
      self._noteCreation(
          QAbstractVideoBuffer.MapData, lambda: Rituals.callFrom(
              'QtMultimedia',
              'ritual_ZN20QAbstractVideoBuffer7MapDataC1ERKS0_',
              self._valueOf(other),
          ))
      self._getUglySide()
      #  The copy holds the memory of a program as well.
      self.__plane_memory__ = other.__plane_memory__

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

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QAbstractVideoBuffer'

  #  A C++ QAbstractVideoBuffer Python makes is of a Cute++ class, in which
  #  Python can take functions over. This ritual hands one over; see
  #  'CuteMixin._takeOver'.
  __take_ritual__ = 'ritual_take_QAbstractVideoBuffer'

  #  The functions Qt calls itself that QAbstractVideoBuffer is the first to
  #  declare. A class of a program built on it can write one anew, and Qt
  #  then calls that. For each name: the key C++ knows the function by, what
  #  it gives, and what it takes.
  __virtual_functions__ = {
      'map': (
          ('_ZN20QAbstractVideoBuffer3mapEN11QVideoFrame7MapModeE',
           ('address', 'value', 'QtMultimedia:QAbstractVideoBuffer.MapData'),
           (
               ('int', 'enum', 'QtMultimedia:QVideoFrame.MapMode'),
           )),
      ),
      'unmap': (
          ('_ZN20QAbstractVideoBuffer5unmapEv',
           ('nothing', 'nothing', ''),
           ()),
      ),
      'format': (
          ('_ZNK20QAbstractVideoBuffer6formatEv',
           ('address', 'value', 'QtMultimedia:QVideoFrameFormat'),
           ()),
      ),
  }

  #  Fallback Variables

  #  Private Variables
  #  The planes of each format, as 'descriptions' of Qt's
  #  qvideotexturehelper.cpp has them: how many points across and down share
  #  one entry, and how many bytes an entry has. A format that is not here
  #  has its one plane read as it is, 'dataSize' bytes of it. By hand on
  #  2026-12-26 (the ledger's P345), as is '_askVirtual' with what it calls.
  __plane_rules__ = {
      **{name: ((1, 1, 4),) for name in (
          'ARGB8888', 'ARGB8888_Premultiplied', 'XRGB8888', 'BGRA8888',
          'BGRA8888_Premultiplied', 'BGRX8888', 'ABGR8888', 'XBGR8888',
          'RGBA8888', 'RGBX8888', 'AYUV', 'AYUV_Premultiplied')},
      **{name: ((2, 1, 4),) for name in ('UYVY', 'YUYV')},
      'Y8': ((1, 1, 1),), 'Y16': ((1, 1, 2),),
      **{name: ((1, 1, 1), (2, 2, 1), (2, 2, 1)) for name in (
          'YUV420P', 'YV12', 'IMC1', 'IMC3')},
      'YUV422P': ((1, 1, 1), (2, 1, 1), (2, 1, 1)),
      'YUV420P10': ((1, 1, 2), (2, 2, 2), (2, 2, 2)),
      **{name: ((1, 1, 1), (2, 2, 2)) for name in ('NV12', 'NV21')},
      **{name: ((1, 1, 1), (1, 2, 1)) for name in ('IMC2', 'IMC4')},
      **{name: ((1, 1, 2), (2, 2, 4)) for name in ('P010', 'P016')},
  }
  #  What the 'map' of a program gave, with the memory in it, until 'unmap'.
  __mapped_data__ = None  # type: Optional[MapData]

  #  Public Variables

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @AbstractCute
  def format(self) -> QVideoFrameFormat:
    """
    Qt's 'QVideoFrameFormat QAbstractVideoBuffer::format() const', an
    abstract method: a class built on QAbstractVideoBuffer writes it, and Qt
    calls what it wrote. No object is made of a class that leaves it
    unwritten; see 'AbstractCute'. Called on an eldritch object, one Qt made
    of a class of its own that writes the method in C++, it calls Qt.

    Qt's own words: https://doc.qt.io/qt-6/qabstractvideobuffer.html#format

    Returns
    -------

    QVideoFrameFormat
      A new cute QVideoFrameFormat around the copy Qt gave back. Python owns
      it.

    Raises
    ------

    NotImplementedError
      Called on an object of a class of a program built on
      QAbstractVideoBuffer, as 'super().format()': Qt has no 'format' of its
      own to run.
    """
    #  QVideoFrameFormat QAbstractVideoBuffer::format() const
    if self.uglySide.isOurs():
      infoSpec = """Qt's QAbstractVideoBuffer has no 'format' of its own:
      it is an abstract method, which '%s' writes itself."""
      info = infoSpec % type(self).__name__
      raise NotImplementedError(' '.join(info.split()))
    address = self.uglySide.call('ritual_ZNK20QAbstractVideoBuffer6formatEv')
    from . import QVideoFrameFormat
    return QVideoFrameFormat._cuteOwning(address)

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
  def __init__(self) -> None:
    """
    Notes what was given, for Qt's
    'QAbstractVideoBuffer::QAbstractVideoBuffer()', which is called at the
    first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qabstractvideobuffer.html#QAbstractVideoBuffer
    """
    #  QAbstractVideoBuffer::QAbstractVideoBuffer()
    self._noteCreation(QAbstractVideoBuffer, lambda: Rituals.callFrom(
        'QtMultimedia', 'ritual_ZN20QAbstractVideoBufferC1Ev',
    ))

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  DOMAIN SPECIFIC  # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def _askVirtual(self, name: str, *args: Any) -> Any:
    """
    Calls the function of a name that Qt calls itself, as 'CuteMixin' does.
    What the 'map' of a program gives is looked at before Qt reads there, and
    held until Qt has called 'unmap'.

    Raises
    ------

    ValueError
      Qt would read past the memory; see '_requireRoom'.
    """
    given = super()._askVirtual(name, *args)
    if name == 'map' and isinstance(given, QAbstractVideoBuffer.MapData):
      self._requireRoom(given)
      self.__mapped_data__ = given
    elif name == 'unmap':
      self.__mapped_data__ = None
    return given

  @staticmethod
  def _planesAsQt(name: str, count: int, lines: List[int], sizes: List[int],
                  height: int) -> List[Tuple[int, int, int]]:
    """
    Gives of each plane its number in the memory, the bytes of a line and the
    bytes it has, as 'QVideoFrame::map' takes them: one piece of memory for a
    format of several planes holds them one after the other.
    """
    rules = QAbstractVideoBuffer.__plane_rules__[name]
    if count > 1 or len(rules) == 1:
      return [(plane, lines[plane], sizes[plane]) for plane in range(count)]
    line, first = lines[0], lines[0] * height
    if name in ('IMC1', 'IMC3'):
      return [(0, line, first), (0, line, first // 2), (0, line, first // 2)]
    if len(rules) == 2:
      return [(0, line, first), (0, line, sizes[0] - first)]
    high = max(height // rules[1][1], 1)
    part = max(sizes[0] - first, 0) // 2 // high
    return [(0, line, first), (0, part, part * high), (0, part, part * high)]

  def _requireRoom(self, given: MapData) -> None:
    """
    Checks that all Qt reads of a frame lies in the memory the program gave:
    C++ reads there without a look.

    Raises
    ------

    ValueError
      A plane is missing, has no memory, a line shorter than the frame is
      wide, fewer bytes than its lines take, or less memory than 'dataSize'
      says.
    """
    count = given.planeCount
    if not count:
      #  Nothing is mapped, as Qt sees it.
      return
    form = self.format()
    width, height = form.frameWidth(), form.frameHeight()
    name = form.pixelFormat().name.replace('Format_', '')
    lines, sizes, places = given.bytesPerLine, given.dataSize, given.data
    held = given.__plane_memory__
    rules = self.__plane_rules__.get(name)
    wanted = 1 if rules is None else len(rules)
    if count not in (1, wanted):
      infoSpec = """A frame of the format %s has %d planes, and 'planeCount'
      says %d."""
      raise ValueError(' '.join((infoSpec % (name, wanted, count)).split()))
    for plane in range(count):
      if not places[plane]:
        infoSpec = """Plane %d of the frame has no memory: 'data' gives none
        for it."""
        raise ValueError(' '.join((infoSpec % plane).split()))
      if held[plane] is not None and held[plane][0] < sizes[plane]:
        infoSpec = """Plane %d of the frame is to have %d bytes, as
        'dataSize' says, and the memory given for it has %d."""
        info = infoSpec % (plane, sizes[plane], held[plane][0])
        raise ValueError(' '.join(info.split()))
    if rules is None:
      return
    planes, total = self._planesAsQt(name, count, lines, sizes, height), 0
    for number, (rule, (_, line, size)) in enumerate(zip(rules, planes)):
      across = -(-width // rule[0]) * rule[2]
      need = line * -(-height // rule[1])
      total += need
      if line < across or size < need or (
          count == 1 and total > sizes[0]):
        infoSpec = """Plane %d of a frame of %d x %d of the format %s takes
        lines of at least %d bytes, %d of them, and the memory has lines of
        %d bytes and %d bytes for the plane: Qt would read past it."""
        info = infoSpec % (number, width, height, name, across,
                           -(-height // rule[1]), line, max(size, 0))
        raise ValueError(' '.join(info.split()))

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

  @overload(QVideoFrame.MapMode)
  @AbstractCute
  def map(self, mode: QVideoFrame.MapMode) -> MapData:
    """
    Qt's 'MapData QAbstractVideoBuffer::map(QVideoFrame::MapMode mode)', an
    abstract method: a class built on QAbstractVideoBuffer writes it, and Qt
    calls what it wrote. No object is made of a class that leaves it
    unwritten; see 'AbstractCute'. Called on an eldritch object, one Qt made
    of a class of its own that writes the method in C++, it calls Qt.

    Qt's own words: https://doc.qt.io/qt-6/qabstractvideobuffer.html#map

    Parameters
    ----------

    mode : QVideoFrame.MapMode
      Passed on as its number.

    Returns
    -------

    MapData
      A new cute QAbstractVideoBuffer::MapData around the copy Qt gave back.
      Python owns it.

    Raises
    ------

    NotImplementedError
      Called on an object of a class of a program built on
      QAbstractVideoBuffer, as 'super().map(mode)': Qt has no 'map' of its
      own to run.
    """
    #  MapData QAbstractVideoBuffer::map(QVideoFrame::MapMode mode)
    if self.uglySide.isOurs():
      infoSpec = """Qt's QAbstractVideoBuffer has no 'map' of its own: it
      is an abstract method, which '%s' writes itself."""
      info = infoSpec % type(self).__name__
      raise NotImplementedError(' '.join(info.split()))
    address = self.uglySide.call(
        'ritual_ZN20QAbstractVideoBuffer3mapEN11QVideoFrame7MapModeE',
        mode.value,
    )
    return QAbstractVideoBuffer.MapData._cuteOwning(address)

  def unmap(self) -> None:
    """
    Calls Qt's 'void QAbstractVideoBuffer::unmap()'.

    Qt's own words: https://doc.qt.io/qt-6/qabstractvideobuffer.html#unmap
    """
    #  void QAbstractVideoBuffer::unmap()
    ritual = 'ritual_ZN20QAbstractVideoBuffer5unmapEv'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZN20QAbstractVideoBuffer5unmapEv'
    self.uglySide.call(ritual)
