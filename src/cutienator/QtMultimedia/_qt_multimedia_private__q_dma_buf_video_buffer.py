"""
QtMultimediaPrivate::QDmaBufVideoBuffer binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtMultimedia/6.12.0/QtMultimedia/private/qdmabufvideobuffer_p.h, Qt
#  6.12.0. Changes made here are lost.
#
#  Qt means QtMultimediaPrivate::QDmaBufVideoBuffer to be private: it
#  declares the class in a header it calls private. cutienator does not care.
#  Qt hands objects of the class out all the same, and a class we are handed
#  is a class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.waitaminute import TypeException

from ..occult import Rituals
from . import QAbstractVideoBuffer, QHwVideoBuffer, QVideoFrame
from . import QVideoFrameFormat

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from ..QtCore import QSize


class QDmaBufVideoBuffer(QHwVideoBuffer):
  """
  The cute side of Qt's QtMultimediaPrivate::QDmaBufVideoBuffer: a plain
  Python object standing in front of one C++
  QtMultimediaPrivate::QDmaBufVideoBuffer.

  It is built on the cute 'QHwVideoBuffer', as Qt's
  QtMultimediaPrivate::QDmaBufVideoBuffer is built on Qt's QHwVideoBuffer,
  and has everything that class has.

  C++ hands a QtMultimediaPrivate::QDmaBufVideoBuffer around as a copy, so
  every C++ QtMultimediaPrivate::QDmaBufVideoBuffer behind a cute one is
  Python's own: it is removed, by the ritual named in '__delete_ritual__',
  when the cute object goes.

  What exists
  -----------

  Every function of Qt's QtMultimediaPrivate::QDmaBufVideoBuffer that has a
  ritual and that Python can call so far, 5 names in all: 'isDmaBuf', 'map',
  'unmap', 'pixelFormat', 'size'. It can be made from Python, in 1 way; see
  '__init__'. The data members of Qt's
  QtMultimediaPrivate::QDmaBufVideoBuffer that Python can read are
  attributes, 4 in all: 'm_format', 'm_size', 'm_planeCount', 'm_mapMode';
  see the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QtMultimediaPrivate::QDmaBufVideoBuffer::QDmaBufVideoBuffer(
    QVideoFrameFormat::PixelFormat format, QSize size, QSpan<const
    DmaBufPlane> planes, std::shared_ptr<void> keepAlive)': takes a type
    Python has no way to hand over yet.
  - Qt's 'QtMultimediaPrivate::QDmaBufVideoBuffer::~QDmaBufVideoBuffer()':
    the destructor: Python removes its C++
    QtMultimediaPrivate::QDmaBufVideoBuffer by it, and has no other use for
    it.
  - Qt's 'QVideoFrameTexturesUPtr
    QtMultimediaPrivate::QDmaBufVideoBuffer::mapTextures(QRhi &rhi,
    QVideoFrameTexturesUPtr &oldTextures)': names 'QVideoFrameTexturesUPtr',
    which has no cute class yet.

  What to expect
  --------------

  - The C++ QtMultimediaPrivate::QDmaBufVideoBuffer is created at the first
    use, not by 'QtMultimediaPrivate::QDmaBufVideoBuffer(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a QtMultimediaPrivate::QDmaBufVideoBuffer back gives a
    copy the ritual made for Python, in a new cute
    QtMultimediaPrivate::QDmaBufVideoBuffer.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QtMultimediaPrivate::QDmaBufVideoBuffer'

  #  Qt's '~QtMultimediaPrivate::QDmaBufVideoBuffer()'. Naming it makes this
  #  a value class: Python owns every C++
  #  QtMultimediaPrivate::QDmaBufVideoBuffer behind a cute one, and removes
  #  it by this ritual.
  __delete_ritual__ = (
      'ritual_ZN19QtMultimediaPrivate18QDmaBufVideoBufferD1Ev')

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QtMultimediaPrivate::QDmaBufVideoBuffer, each
  #  read and written by rituals of its own. A member that is a value of a
  #  class is read in place: what reading it gives stands for the member
  #  itself, so a change made through it changes this object, as in C++. One
  #  that cannot be changed has no function writing it, and writing it is
  #  refused.
  m_format = Field()
  m_size = Field()
  m_planeCount = Field()
  m_mapMode = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_format.GET
  def _getM_format(self) -> QVideoFrameFormat.PixelFormat:
    """
    Reads Qt's data member 'QVideoFrameFormat::PixelFormat
    QtMultimediaPrivate::QDmaBufVideoBuffer::m_format'.
    """
    #  reads the data member const QVideoFrameFormat::PixelFormat
    #      QtMultimediaPrivate::QDmaBufVideoBuffer::m_format
    return QVideoFrameFormat.PixelFormat(self.uglySide.call(
        'ritual_get_19QtMultimediaPrivate18QDmaBufVideoBuffer8m_format',
    ))

  @m_size.GET
  def _getM_size(self) -> QSize:
    """
    Reads Qt's data member 'QSize
    QtMultimediaPrivate::QDmaBufVideoBuffer::m_size'.
    """
    #  reads the data member const QSize
    #      QtMultimediaPrivate::QDmaBufVideoBuffer::m_size
    address = self.uglySide.call(
        'ritual_get_19QtMultimediaPrivate18QDmaBufVideoBuffer6m_size',
    )
    from ..QtCore import QSize
    return QSize._cuteOwning(address)

  @m_planeCount.GET
  def _getM_planeCount(self) -> int:
    """
    Reads Qt's data member 'int
    QtMultimediaPrivate::QDmaBufVideoBuffer::m_planeCount'.
    """
    #  reads the data member const int
    #      QtMultimediaPrivate::QDmaBufVideoBuffer::m_planeCount
    return self.uglySide.call(
        'ritual_get_19QtMultimediaPrivate18QDmaBufVideoBuffer12m_planeCount',
    )

  @m_mapMode.GET
  def _getM_mapMode(self) -> QVideoFrame.MapMode:
    """
    Reads Qt's data member 'QVideoFrame::MapMode
    QtMultimediaPrivate::QDmaBufVideoBuffer::m_mapMode'.
    """
    #  reads the data member QVideoFrame::MapMode
    #      QtMultimediaPrivate::QDmaBufVideoBuffer::m_mapMode
    return QVideoFrame.MapMode(self.uglySide.call(
        'ritual_get_19QtMultimediaPrivate18QDmaBufVideoBuffer9m_mapMode',
    ))

  def isDmaBuf(self) -> bool:
    """
    Calls Qt's 'bool QtMultimediaPrivate::QDmaBufVideoBuffer::isDmaBuf()
    const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qtmultimediaprivate-qdmabufvideobuffer.html
    """
    #  bool QtMultimediaPrivate::QDmaBufVideoBuffer::isDmaBuf() const
    return self.uglySide.call(
        'ritual_ZNK19QtMultimediaPrivate18QDmaBufVideoBuffer8isDmaBufEv',
    )

  def pixelFormat(self) -> QVideoFrameFormat.PixelFormat:
    """
    Calls Qt's 'QVideoFrameFormat::PixelFormat
    QtMultimediaPrivate::QDmaBufVideoBuffer::pixelFormat() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qtmultimediaprivate-qdmabufvideobuffer.html

    Returns
    -------

    QVideoFrameFormat.PixelFormat
      The member standing for the number Qt gave back. For a number Qt gives
      no name it is the member without a name that
      'QVideoFrameFormat.PixelFormat(number)' gives.
    """
    #  QVideoFrameFormat::PixelFormat
    #      QtMultimediaPrivate::QDmaBufVideoBuffer::pixelFormat() const
    return QVideoFrameFormat.PixelFormat(self.uglySide.call(
        'ritual_ZNK19QtMultimediaPrivate18QDmaBufVideoBuffer11pixelFormatEv',
    ))

  def size(self) -> QSize:
    """
    Calls Qt's 'QSize QtMultimediaPrivate::QDmaBufVideoBuffer::size() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qtmultimediaprivate-qdmabufvideobuffer.html#size

    Returns
    -------

    QSize
      A new cute QSize around the copy Qt gave back. Python owns it.
    """
    #  QSize QtMultimediaPrivate::QDmaBufVideoBuffer::size() const
    address = self.uglySide.call(
        'ritual_ZNK19QtMultimediaPrivate18QDmaBufVideoBuffer4sizeEv',
    )
    from ..QtCore import QSize
    return QSize._cuteOwning(address)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_mapMode.SET
  def _setM_mapMode(self, value: QVideoFrame.MapMode) -> None:
    """
    Writes Qt's data member 'QVideoFrame::MapMode
    QtMultimediaPrivate::QDmaBufVideoBuffer::m_mapMode'. Anything but what
    the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, QVideoFrame.MapMode):
      raise TypeException('m_mapMode', value, QVideoFrame.MapMode)
    #  writes the data member QVideoFrame::MapMode
    #      QtMultimediaPrivate::QDmaBufVideoBuffer::m_mapMode
    self.uglySide.call(
        'ritual_set_19QtMultimediaPrivate18QDmaBufVideoBuffer9m_mapMode',
        value.value,
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __copy__(self) -> QDmaBufVideoBuffer:
    """
    Gives a new QtMultimediaPrivate::QDmaBufVideoBuffer made by Qt's copy
    constructor: a C++ QtMultimediaPrivate::QDmaBufVideoBuffer of its own,
    which Python owns, holding what this one holds.
    """
    return QDmaBufVideoBuffer(self)

  def __deepcopy__(self, memo: dict) -> QDmaBufVideoBuffer:
    """As '__copy__': C++ copies a QtMultimediaPrivate::QDmaBufVideoBuffer whole."""
    return QDmaBufVideoBuffer(self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload(THIS)
  def __init__(self, other: QDmaBufVideoBuffer) -> None:
    """
    Notes what was given, for Qt's
    'QtMultimediaPrivate::QDmaBufVideoBuffer::QDmaBufVideoBuffer(const
    QtMultimediaPrivate::QDmaBufVideoBuffer &other)', which is called at the
    first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qtmultimediaprivate-qdmabufvideobuffer.html

    Parameters
    ----------

    other : QDmaBufVideoBuffer
      Passed on as a value: Qt reads the C++
      QtMultimediaPrivate::QDmaBufVideoBuffer, which stays Python's own.
    """
    #  QtMultimediaPrivate::QDmaBufVideoBuffer::QDmaBufVideoBuffer(const
    #      QtMultimediaPrivate::QDmaBufVideoBuffer &other)
    self._noteCreation(QDmaBufVideoBuffer, lambda: Rituals.callFrom(
        'QtMultimedia',
        'ritual_ZN19QtMultimediaPrivate18QDmaBufVideoBufferC1ERKS0_',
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
    Calls Qt's 'MapData
    QtMultimediaPrivate::QDmaBufVideoBuffer::map(QVideoFrame::MapMode mode)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qtmultimediaprivate-qdmabufvideobuffer.html#map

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
    #  MapData
    #      QtMultimediaPrivate::QDmaBufVideoBuffer::map(QVideoFrame::MapMode
    #      mode)
    address = self.uglySide.call(
        'ritual_ZN19QtMultimediaPrivate18QDmaBufVideoBuffer3mapEN11QVideoFr'
        'ame7MapModeE',
        mode.value,
    )
    return QAbstractVideoBuffer.MapData._cuteOwning(address)

  def unmap(self) -> None:
    """
    Calls Qt's 'void QtMultimediaPrivate::QDmaBufVideoBuffer::unmap()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qtmultimediaprivate-qdmabufvideobuffer.html#unmap
    """
    #  void QtMultimediaPrivate::QDmaBufVideoBuffer::unmap()
    self.uglySide.call(
        'ritual_ZN19QtMultimediaPrivate18QDmaBufVideoBuffer5unmapEv',
    )
