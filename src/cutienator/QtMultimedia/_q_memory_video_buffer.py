"""
QMemoryVideoBuffer binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtMultimedia/6.12.0/QtMultimedia/private/qmemoryvideobuffer_p.h, Qt
#  6.12.0. Changes made here are lost.
#
#  Qt means QMemoryVideoBuffer to be private: it declares the class in a
#  header it calls private. cutienator does not care. Qt hands objects of the
#  class out all the same, and a class we are handed is a class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.waitaminute import TypeException

from ..cute import WAIT
from ..occult import Rituals
from . import QAbstractVideoBuffer, QVideoFrame

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from ..QtCore import QByteArray
  from . import QVideoFrameFormat
else:
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  QByteArray = WAIT['QByteArray']


class QMemoryVideoBuffer(QAbstractVideoBuffer):
  """
  The cute side of Qt's QMemoryVideoBuffer: a plain Python object standing in
  front of one C++ QMemoryVideoBuffer.

  It is built on the cute 'QAbstractVideoBuffer', as Qt's QMemoryVideoBuffer
  is built on Qt's QAbstractVideoBuffer, and has everything that class has.

  C++ hands a QMemoryVideoBuffer around as a copy, so every C++
  QMemoryVideoBuffer behind a cute one is Python's own: it is removed, by the
  ritual named in '__delete_ritual__', when the cute object goes.

  What exists
  -----------

  Every function of Qt's QMemoryVideoBuffer that has a ritual and that Python
  can call so far, 2 names in all: 'map', 'format'. It can be made from
  Python, in 2 ways; see '__init__'. The data members of Qt's
  QMemoryVideoBuffer that Python can read are attributes, 2 in all:
  'm_bytesPerLine', 'm_data'; see the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QMemoryVideoBuffer::~QMemoryVideoBuffer()': the destructor: Python
    removes its C++ QMemoryVideoBuffer by it, and has no other use for it.

  What to expect
  --------------

  - The C++ QMemoryVideoBuffer is created at the first use, not by
    'QMemoryVideoBuffer(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a QMemoryVideoBuffer back gives a copy the ritual made
    for Python, in a new cute QMemoryVideoBuffer.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QMemoryVideoBuffer'

  #  A C++ QMemoryVideoBuffer Python makes is of a Cute++ class, in which
  #  Python can take functions over. This ritual hands one over; see
  #  'CuteMixin._takeOver'.
  __take_ritual__ = 'ritual_take_QMemoryVideoBuffer'

  #  Qt's '~QMemoryVideoBuffer()'. Naming it makes this a value class: Python
  #  owns every C++ QMemoryVideoBuffer behind a cute one, and removes it by
  #  this ritual.
  __delete_ritual__ = 'ritual_ZN18QMemoryVideoBufferD1Ev'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QMemoryVideoBuffer, each read and written by
  #  rituals of its own. A member that is a value of a class is read in
  #  place: what reading it gives stands for the member itself, so a change
  #  made through it changes this object, as in C++. One that cannot be
  #  changed has no function writing it, and writing it is refused.
  m_bytesPerLine = Field()
  m_data = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_bytesPerLine.GET
  def _getM_bytesPerLine(self) -> int:
    """
    Reads Qt's data member 'int QMemoryVideoBuffer::m_bytesPerLine'.
    """
    #  reads the data member int QMemoryVideoBuffer::m_bytesPerLine
    return self.uglySide.call(
        'ritual_get_18QMemoryVideoBuffer14m_bytesPerLine',
    )

  @m_data.GET
  def _getM_data(self) -> QByteArray:
    """
    Reads Qt's data member 'QByteArray QMemoryVideoBuffer::m_data' in place:
    what it gives stands for the member itself, and a change made through it
    changes this QMemoryVideoBuffer. It keeps this object alive while it is
    held.
    """
    #  reads the data member QByteArray QMemoryVideoBuffer::m_data
    address = self.uglySide.call('ritual_get_18QMemoryVideoBuffer6m_data')
    from ..QtCore import QByteArray
    return QByteArray._cuteInside(address, self)

  def format(self) -> QVideoFrameFormat:
    """
    Calls Qt's 'QVideoFrameFormat QMemoryVideoBuffer::format() const'.

    Qt's own words: https://doc.qt.io/qt-6/qmemoryvideobuffer.html#format

    Returns
    -------

    QVideoFrameFormat
      A new cute QVideoFrameFormat around the copy Qt gave back. Python owns
      it.
    """
    #  QVideoFrameFormat QMemoryVideoBuffer::format() const
    ritual = 'ritual_ZNK18QMemoryVideoBuffer6formatEv'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZNK18QMemoryVideoBuffer6formatEv'
    address = self.uglySide.call(ritual)
    from . import QVideoFrameFormat
    return QVideoFrameFormat._cuteOwning(address)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_bytesPerLine.SET
  def _setM_bytesPerLine(self, value: int) -> None:
    """
    Writes Qt's data member 'int QMemoryVideoBuffer::m_bytesPerLine'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('m_bytesPerLine', value, int)
    #  writes the data member int QMemoryVideoBuffer::m_bytesPerLine
    self.uglySide.call(
        'ritual_set_18QMemoryVideoBuffer14m_bytesPerLine', value,
    )

  @m_data.SET
  def _setM_data(self, value: QByteArray) -> None:
    """
    Writes Qt's data member 'QByteArray QMemoryVideoBuffer::m_data'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    from ..QtCore import QByteArray
    if not isinstance(value, QByteArray):
      raise TypeException('m_data', value, QByteArray)
    #  writes the data member QByteArray QMemoryVideoBuffer::m_data
    self.uglySide.call(
        'ritual_set_18QMemoryVideoBuffer6m_data', self._valueOf(value),
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __copy__(self) -> QMemoryVideoBuffer:
    """
    Gives a new QMemoryVideoBuffer made by Qt's copy constructor: a C++
    QMemoryVideoBuffer of its own, which Python owns, holding what this one
    holds.
    """
    return QMemoryVideoBuffer(self)

  def __deepcopy__(self, memo: dict) -> QMemoryVideoBuffer:
    """As '__copy__': C++ copies a QMemoryVideoBuffer whole."""
    return QMemoryVideoBuffer(self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload(QByteArray, int)
  def __init__(self, data: QByteArray, bytesPerLine: int) -> None:
    """
    Notes what was given, for Qt's
    'QMemoryVideoBuffer::QMemoryVideoBuffer(QByteArray data, int
    bytesPerLine)', which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qmemoryvideobuffer.html#QMemoryVideoBuffer

    Parameters
    ----------

    data : QByteArray
      Passed on as a value: Qt reads the C++ QByteArray, which stays Python's
      own.

    bytesPerLine : int
      Passed on as it is.
    """
    #  QMemoryVideoBuffer::QMemoryVideoBuffer(QByteArray data, int
    #      bytesPerLine)
    self._noteCreation(QMemoryVideoBuffer, lambda: Rituals.callFrom(
        'QtMultimedia', 'ritual_ZN18QMemoryVideoBufferC1E10QByteArrayi',
        self._valueOf(data), bytesPerLine,
    ))

  @overload(THIS)
  def __init__(self, other: QMemoryVideoBuffer) -> None:
    """
    Notes what was given, for Qt's
    'QMemoryVideoBuffer::QMemoryVideoBuffer(const QMemoryVideoBuffer
    &other)', which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qmemoryvideobuffer.html#QMemoryVideoBuffer

    Parameters
    ----------

    other : QMemoryVideoBuffer
      Passed on as a value: Qt reads the C++ QMemoryVideoBuffer, which stays
      Python's own.
    """
    #  QMemoryVideoBuffer::QMemoryVideoBuffer(const QMemoryVideoBuffer
    #      &other)
    self._noteCreation(QMemoryVideoBuffer, lambda: Rituals.callFrom(
        'QtMultimedia', 'ritual_ZN18QMemoryVideoBufferC1ERKS_',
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

  @overload(QVideoFrame.MapMode)
  def map(self, mode: QVideoFrame.MapMode) -> QAbstractVideoBuffer.MapData:
    """
    Calls Qt's 'MapData QMemoryVideoBuffer::map(QVideoFrame::MapMode mode)'.

    Qt's own words: https://doc.qt.io/qt-6/qmemoryvideobuffer.html#map

    Parameters
    ----------

    mode : QVideoFrame.MapMode
      Passed on as its number.

    Returns
    -------

    QAbstractVideoBuffer.MapData
      A new cute QAbstractVideoBuffer::MapData around the copy Qt gave back.
      Python owns it.
    """
    #  MapData QMemoryVideoBuffer::map(QVideoFrame::MapMode mode)
    ritual = 'ritual_ZN18QMemoryVideoBuffer3mapEN11QVideoFrame7MapModeE'
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZN18QMemoryVideoBuffer3mapEN11QVideoFrame7MapModeE')
    address = self.uglySide.call(ritual, mode.value)
    return QAbstractVideoBuffer.MapData._cuteOwning(address)
