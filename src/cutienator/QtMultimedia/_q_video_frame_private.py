"""
QVideoFramePrivate binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtMultimedia/6.12.0/QtMultimedia/private/qvideoframe_p.h, Qt 6.12.0.
#  Changes made here are lost.
#
#  Qt means QVideoFramePrivate to be private: it declares the class in a
#  header it calls private. cutienator does not care. Qt hands objects of the
#  class out all the same, and a class we are handed is a class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.waitaminute import TypeException

from ..cute import CuteMixin
from ..occult import Rituals
from ..QtCore import QSharedData
from . import QAbstractVideoBuffer, QVideoFrame

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Never, Optional

  from . import QHwVideoBuffer

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class QVideoFramePrivate(QSharedData):
  """
  The cute side of Qt's QVideoFramePrivate: a plain Python object standing in
  front of one C++ QVideoFramePrivate.

  It is built on the cute 'QSharedData', as Qt's QVideoFramePrivate is built
  on Qt's QSharedData, and has everything that class has.

  What exists
  -----------

  Every function of Qt's QVideoFramePrivate that has a ritual and that Python
  can call so far, 5 names in all: 'handle', 'hwBuffer', 'hasDmaBuf',
  'buffer', 'adoptThisByVideoFrame'. It can be made from Python, in 1 way;
  see '__init__'. The data members of Qt's QVideoFramePrivate that Python can
  read are attributes, 10 in all: 'startTime', 'endTime', 'mapData',
  'mapMode', 'format', 'hwVideoBuffer', 'mappedCount', 'subtitleText',
  'image', 'presentationTransformation'; see the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QVideoFramePrivate::~QVideoFramePrivate()': the destructor: Python
    never removes a C++ QVideoFramePrivate.

  What has no ritual
  ------------------

  4 of the 11 functions Qt declares: 2 a template; 2 forbidden.

  What to expect
  --------------

  - The C++ QVideoFramePrivate is created at the first use, not by
    'QVideoFramePrivate(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++ QVideoFramePrivate.
  - Each name of Qt's QVideoFramePrivate that has no cute function yet,
    'createFrame', holds a function that raises 'NotImplementedError', and
    its docstring says why.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @staticmethod
  @overload(QVideoFrame)
  def handle(frame: QVideoFrame) -> Optional[QVideoFramePrivate]:
    """
    Calls Qt's 'QVideoFramePrivate *QVideoFramePrivate::handle(QVideoFrame
    &frame)'.

    Qt's own words: https://doc.qt.io/qt-6/qvideoframeprivate.html#handle

    Parameters
    ----------

    frame : QVideoFrame
      Passed on as the address of its C++ object, which Qt reads and may
      change: the change is seen in the object.

    Returns
    -------

    Optional[QVideoFramePrivate]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QVideoFramePrivate *QVideoFramePrivate::handle(QVideoFrame &frame)
    address = Rituals.callFrom(
        'QtMultimedia',
        'ritual_ZN18QVideoFramePrivate6handleER11QVideoFrame',
        CuteMixin._addressOf(frame),
    )
    return QVideoFramePrivate._cuteAt(address)

  @staticmethod
  @overload(QVideoFrame)
  def hwBuffer(frame: QVideoFrame) -> Optional[QHwVideoBuffer]:
    """
    Calls Qt's 'QHwVideoBuffer *QVideoFramePrivate::hwBuffer(const
    QVideoFrame &frame)'.

    Qt's own words: https://doc.qt.io/qt-6/qvideoframeprivate.html#hwBuffer

    Parameters
    ----------

    frame : QVideoFrame
      Passed on as a value: Qt reads the C++ QVideoFrame, which stays
      Python's own.

    Returns
    -------

    Optional[QHwVideoBuffer]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QHwVideoBuffer *QVideoFramePrivate::hwBuffer(const QVideoFrame &frame)
    address = Rituals.callFrom(
        'QtMultimedia',
        'ritual_ZN18QVideoFramePrivate8hwBufferERK11QVideoFrame',
        CuteMixin._valueOf(frame),
    )
    from . import QHwVideoBuffer
    return QHwVideoBuffer._cuteAt(address)

  @staticmethod
  @overload(QVideoFrame)
  def hasDmaBuf(frame: QVideoFrame) -> bool:
    """
    Calls Qt's 'bool QVideoFramePrivate::hasDmaBuf(const QVideoFrame
    &frame)'.

    Qt's own words: https://doc.qt.io/qt-6/qvideoframeprivate.html#hasDmaBuf

    Parameters
    ----------

    frame : QVideoFrame
      Passed on as a value: Qt reads the C++ QVideoFrame, which stays
      Python's own.
    """
    #  bool QVideoFramePrivate::hasDmaBuf(const QVideoFrame &frame)
    return Rituals.callFrom(
        'QtMultimedia',
        'ritual_ZN18QVideoFramePrivate9hasDmaBufERK11QVideoFrame',
        CuteMixin._valueOf(frame),
    )

  @staticmethod
  @overload(QVideoFrame)
  def buffer(frame: QVideoFrame) -> Optional[QAbstractVideoBuffer]:
    """
    Calls Qt's 'QAbstractVideoBuffer *QVideoFramePrivate::buffer(const
    QVideoFrame &frame)'.

    Qt's own words: https://doc.qt.io/qt-6/qvideoframeprivate.html#buffer

    Parameters
    ----------

    frame : QVideoFrame
      Passed on as a value: Qt reads the C++ QVideoFrame, which stays
      Python's own.

    Returns
    -------

    Optional[QAbstractVideoBuffer]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QAbstractVideoBuffer *QVideoFramePrivate::buffer(const QVideoFrame
    #      &frame)
    address = Rituals.callFrom(
        'QtMultimedia',
        'ritual_ZN18QVideoFramePrivate6bufferERK11QVideoFrame',
        CuteMixin._valueOf(frame),
    )
    return QAbstractVideoBuffer._cuteAt(address)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QVideoFramePrivate'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QVideoFramePrivate, each read and written by
  #  rituals of its own. A member that is a value of a class is read in
  #  place: what reading it gives stands for the member itself, so a change
  #  made through it changes this object, as in C++. One that cannot be
  #  changed has no function writing it, and writing it is refused.
  startTime = Field()
  endTime = Field()
  mapData = Field()
  mapMode = Field()
  format = Field()
  hwVideoBuffer = Field()
  mappedCount = Field()
  subtitleText = Field()
  image = Field()
  presentationTransformation = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @startTime.GET
  def _getStartTime(self) -> int:
    """
    Reads Qt's data member 'qint64 QVideoFramePrivate::startTime'.
    """
    #  reads the data member qint64 QVideoFramePrivate::startTime
    return self.uglySide.call('ritual_get_18QVideoFramePrivate9startTime')

  @endTime.GET
  def _getEndTime(self) -> int:
    """
    Reads Qt's data member 'qint64 QVideoFramePrivate::endTime'.
    """
    #  reads the data member qint64 QVideoFramePrivate::endTime
    return self.uglySide.call('ritual_get_18QVideoFramePrivate7endTime')

  @mapData.GET
  def _getMapData(self) -> QAbstractVideoBuffer.MapData:
    """
    Reads Qt's data member 'QAbstractVideoBuffer::MapData
    QVideoFramePrivate::mapData' in place: what it gives stands for the
    member itself, and a change made through it changes this
    QVideoFramePrivate. It keeps this object alive while it is held.
    """
    #  reads the data member QAbstractVideoBuffer::MapData
    #      QVideoFramePrivate::mapData
    address = self.uglySide.call('ritual_get_18QVideoFramePrivate7mapData')
    return QAbstractVideoBuffer.MapData._cuteInside(address, self)

  @mapMode.GET
  def _getMapMode(self) -> QVideoFrame.MapMode:
    """
    Reads Qt's data member 'QVideoFrame::MapMode
    QVideoFramePrivate::mapMode'.
    """
    #  reads the data member QVideoFrame::MapMode QVideoFramePrivate::mapMode
    return QVideoFrame.MapMode(self.uglySide.call(
        'ritual_get_18QVideoFramePrivate7mapMode',
    ))

  @format.GET
  def _getFormat(self) -> QVideoFrameFormat:
    """
    Reads Qt's data member 'QVideoFrameFormat QVideoFramePrivate::format' in
    place: what it gives stands for the member itself, and a change made
    through it changes this QVideoFramePrivate. It keeps this object alive
    while it is held.
    """
    #  reads the data member QVideoFrameFormat QVideoFramePrivate::format
    address = self.uglySide.call('ritual_get_18QVideoFramePrivate6format')
    from . import QVideoFrameFormat
    return QVideoFrameFormat._cuteInside(address, self)

  @hwVideoBuffer.GET
  def _getHwVideoBuffer(self) -> Optional[QHwVideoBuffer]:
    """
    Reads Qt's data member 'QHwVideoBuffer *
    QVideoFramePrivate::hwVideoBuffer'.
    """
    #  reads the data member QHwVideoBuffer *
    #      QVideoFramePrivate::hwVideoBuffer
    address = self.uglySide.call(
        'ritual_get_18QVideoFramePrivate13hwVideoBuffer',
    )
    from . import QHwVideoBuffer
    return QHwVideoBuffer._cuteAt(address)

  @mappedCount.GET
  def _getMappedCount(self) -> int:
    """
    Reads Qt's data member 'int QVideoFramePrivate::mappedCount'.
    """
    #  reads the data member int QVideoFramePrivate::mappedCount
    return self.uglySide.call('ritual_get_18QVideoFramePrivate11mappedCount')

  @subtitleText.GET
  def _getSubtitleText(self) -> str:
    """
    Reads Qt's data member 'QString QVideoFramePrivate::subtitleText'.
    """
    #  reads the data member QString QVideoFramePrivate::subtitleText
    return self.uglySide.call(
        'ritual_get_18QVideoFramePrivate12subtitleText',
    )

  @image.GET
  def _getImage(self) -> QImage:
    """
    Reads Qt's data member 'QImage QVideoFramePrivate::image' in place: what
    it gives stands for the member itself, and a change made through it
    changes this QVideoFramePrivate. It keeps this object alive while it is
    held.
    """
    #  reads the data member QImage QVideoFramePrivate::image
    address = self.uglySide.call('ritual_get_18QVideoFramePrivate5image')
    from ..QtGui import QImage
    return QImage._cuteInside(address, self)

  @presentationTransformation.GET
  def _getPresentationTransformation(self) -> VideoTransformation:
    """
    Reads Qt's data member 'VideoTransformation
    QVideoFramePrivate::presentationTransformation' in place: what it gives
    stands for the member itself, and a change made through it changes this
    QVideoFramePrivate. It keeps this object alive while it is held.
    """
    #  reads the data member VideoTransformation
    #      QVideoFramePrivate::presentationTransformation
    address = self.uglySide.call(
        'ritual_get_18QVideoFramePrivate26presentationTransformation',
    )
    from . import VideoTransformation
    return VideoTransformation._cuteInside(address, self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @startTime.SET
  def _setStartTime(self, value: int) -> None:
    """
    Writes Qt's data member 'qint64 QVideoFramePrivate::startTime'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('startTime', value, int)
    #  writes the data member qint64 QVideoFramePrivate::startTime
    self.uglySide.call('ritual_set_18QVideoFramePrivate9startTime', value)

  @endTime.SET
  def _setEndTime(self, value: int) -> None:
    """
    Writes Qt's data member 'qint64 QVideoFramePrivate::endTime'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('endTime', value, int)
    #  writes the data member qint64 QVideoFramePrivate::endTime
    self.uglySide.call('ritual_set_18QVideoFramePrivate7endTime', value)

  @mapData.SET
  def _setMapData(self, value: QAbstractVideoBuffer.MapData) -> None:
    """
    Writes Qt's data member 'QAbstractVideoBuffer::MapData
    QVideoFramePrivate::mapData'. Anything but what the member holds is
    refused with 'TypeException'.
    """
    if not isinstance(value, QAbstractVideoBuffer.MapData):
      raise TypeException('mapData', value, QAbstractVideoBuffer.MapData)
    #  writes the data member QAbstractVideoBuffer::MapData
    #      QVideoFramePrivate::mapData
    self.uglySide.call(
        'ritual_set_18QVideoFramePrivate7mapData', self._valueOf(value),
    )

  @mapMode.SET
  def _setMapMode(self, value: QVideoFrame.MapMode) -> None:
    """
    Writes Qt's data member 'QVideoFrame::MapMode
    QVideoFramePrivate::mapMode'. Anything but what the member holds is
    refused with 'TypeException'.
    """
    if not isinstance(value, QVideoFrame.MapMode):
      raise TypeException('mapMode', value, QVideoFrame.MapMode)
    #  writes the data member QVideoFrame::MapMode
    #      QVideoFramePrivate::mapMode
    self.uglySide.call(
        'ritual_set_18QVideoFramePrivate7mapMode', value.value,
    )

  @format.SET
  def _setFormat(self, value: QVideoFrameFormat) -> None:
    """
    Writes Qt's data member 'QVideoFrameFormat QVideoFramePrivate::format'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    from . import QVideoFrameFormat
    if not isinstance(value, QVideoFrameFormat):
      raise TypeException('format', value, QVideoFrameFormat)
    #  writes the data member QVideoFrameFormat QVideoFramePrivate::format
    self.uglySide.call(
        'ritual_set_18QVideoFramePrivate6format', self._valueOf(value),
    )

  @hwVideoBuffer.SET
  def _setHwVideoBuffer(self, value: QHwVideoBuffer) -> None:
    """
    Writes Qt's data member 'QHwVideoBuffer *
    QVideoFramePrivate::hwVideoBuffer'. Anything but what the member holds is
    refused with 'TypeException'.
    """
    from . import QHwVideoBuffer
    if not isinstance(value, (QHwVideoBuffer, NoneType)):
      raise TypeException('hwVideoBuffer', value, QHwVideoBuffer, NoneType)
    #  writes the data member QHwVideoBuffer *
    #      QVideoFramePrivate::hwVideoBuffer
    self.uglySide.call(
        'ritual_set_18QVideoFramePrivate13hwVideoBuffer',
        self._addressOf(value),
    )

  @mappedCount.SET
  def _setMappedCount(self, value: int) -> None:
    """
    Writes Qt's data member 'int QVideoFramePrivate::mappedCount'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('mappedCount', value, int)
    #  writes the data member int QVideoFramePrivate::mappedCount
    self.uglySide.call('ritual_set_18QVideoFramePrivate11mappedCount', value)

  @subtitleText.SET
  def _setSubtitleText(self, value: str) -> None:
    """
    Writes Qt's data member 'QString QVideoFramePrivate::subtitleText'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, str):
      raise TypeException('subtitleText', value, str)
    #  writes the data member QString QVideoFramePrivate::subtitleText
    self.uglySide.call(
        'ritual_set_18QVideoFramePrivate12subtitleText', value,
    )

  @image.SET
  def _setImage(self, value: QImage) -> None:
    """
    Writes Qt's data member 'QImage QVideoFramePrivate::image'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    from ..QtGui import QImage
    if not isinstance(value, QImage):
      raise TypeException('image', value, QImage)
    #  writes the data member QImage QVideoFramePrivate::image
    self.uglySide.call(
        'ritual_set_18QVideoFramePrivate5image', self._valueOf(value),
    )

  @presentationTransformation.SET
  def _setPresentationTransformation(
      self,
      value: VideoTransformation,
  ) -> None:
    """
    Writes Qt's data member 'VideoTransformation
    QVideoFramePrivate::presentationTransformation'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    from . import VideoTransformation
    if not isinstance(value, VideoTransformation):
      raise TypeException(
          'presentationTransformation', value, VideoTransformation)
    #  writes the data member VideoTransformation
    #      QVideoFramePrivate::presentationTransformation
    self.uglySide.call(
        'ritual_set_18QVideoFramePrivate26presentationTransformation',
        self._valueOf(value),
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

  @overload()
  def __init__(self) -> None:
    """
    Notes what was given, for Qt's
    'QVideoFramePrivate::QVideoFramePrivate()', which is called at the first
    use.

    Qt's own words:
    https://doc.qt.io/qt-6/qvideoframeprivate.html#QVideoFramePrivate
    """
    #  QVideoFramePrivate::QVideoFramePrivate()
    self._noteCreation(QVideoFramePrivate, lambda: Rituals.callFrom(
        'QtMultimedia', 'ritual_ZN18QVideoFramePrivateC1Ev',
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

  def adoptThisByVideoFrame(self) -> QVideoFrame:
    """
    Calls Qt's 'QVideoFrame QVideoFramePrivate::adoptThisByVideoFrame()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qvideoframeprivate.html#adoptThisByVideoFrame

    Returns
    -------

    QVideoFrame
      A new cute QVideoFrame around the copy Qt gave back. Python owns it.
    """
    #  QVideoFrame QVideoFramePrivate::adoptThisByVideoFrame()
    address = self.uglySide.call(
        'ritual_ZN18QVideoFramePrivate21adoptThisByVideoFrameEv',
    )
    return QVideoFrame._cuteOwning(address)

  @staticmethod
  def createFrame(*__, **_) -> Never:
    """
    Qt's 'QVideoFramePrivate::createFrame': a template: a pattern and no
    single function.
    """
    raise NotImplementedError(
        "'QVideoFramePrivate.createFrame' has no cute function yet. Qt's "
        "'QVideoFramePrivate::createFrame': a template: a pattern and no "
        "single function.")
