"""
QAbstractVideoBuffer binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtMultimedia/qabstractvideobuffer.h, Qt 6.12.0. Changes made here are
#  lost.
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
    QAbstractVideoBuffer::MapData that Python can read are attributes, 1 in
    all: 'planeCount'; see the section 'NAMESPACE'.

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
