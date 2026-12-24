"""
QVideoFrame binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtMultimedia/qvideoframe.h, Qt 6.12.0. Changes made here are lost, save
#  'bits', '_placeOf', 'map', 'unmap', '__mapped_times__', written by hand on
#  2026-12-23, and 'videoBuffer', written by hand on 2026-12-24, and kept by
#  hand; see bin/dev_tooling/by_hand.txt.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.keenum import Kee
from worktoy.waitaminute import TypeException

from ..cute import CuteMixin, CuteFlags, CuteNum, LentMemory, MetaCute
from ..cute import WAIT
from ..occult import Rituals
from ..QtCore import Qt
from . import QtVideo, QVideoFrameFormat

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Optional

  from ..QtCore import QRectF, QSize
  from ..QtGui import QImage, QPainter
  from . import QAbstractVideoBuffer
else:
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  QAbstractVideoBuffer = WAIT['QAbstractVideoBuffer']
  QImage = WAIT['QImage']
  QPainter = WAIT['QPainter']
  QRectF = WAIT['QRectF']

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class QVideoFrame(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's QVideoFrame: a plain Python object standing in front
  of one C++ QVideoFrame.

  C++ hands a QVideoFrame around as a copy, so every C++ QVideoFrame behind a
  cute one is Python's own: it is removed, by the ritual named in
  '__delete_ritual__', when the cute object goes.

  What exists
  -----------

  Every function of Qt's QVideoFrame that has a ritual and that Python can
  call so far, 37 names in all: 'swap', '__eq__', '__ne__', 'isValid',
  'pixelFormat', 'surfaceFormat', 'handleType', 'size', 'width', 'height',
  'isMapped', 'isReadable', 'isWritable', 'mapMode', 'map', 'unmap',
  'bytesPerLine', 'bits', 'mappedBytes', 'planeCount', 'startTime',
  'setStartTime', 'endTime', 'setEndTime', 'setRotationAngle',
  'rotationAngle', 'setRotation', 'rotation', 'setMirrored', 'mirrored',
  'setStreamFrameRate', 'streamFrameRate', 'toImage', 'subtitleText',
  'setSubtitleText', 'paint', 'videoBuffer'. It can be made from Python, in 6
  ways; see '__init__'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QVideoFrame::~QVideoFrame()': the destructor: Python removes its
    C++ QVideoFrame by it, and has no other use for it.
  - Qt's 'QVideoFrame::QVideoFrame(QVideoFrame &&other)': takes a type Python
    has no way to hand over yet.
  - Qt's 'QVideoFrame &QVideoFrame::operator=(QVideoFrame &&other)':
    assignment: Python binds a name and has no operator for it.
  - Qt's 'QVideoFrame &QVideoFrame::operator=(const QVideoFrame &other)':
    assignment: Python binds a name and has no operator for it.

  What has no ritual
  ------------------

  4 of the 51 functions Qt declares: 3 not a gap; 1 takes or gives a type
  that cannot be passed yet.

  What to expect
  --------------

  - The C++ QVideoFrame is created by 'QVideoFrame(...)' at once where it is
    handed a cute object, a list, a map or memory, which Qt reads as it is
    then, as C++ does; else at the first use.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken where Qt takes an object by its address, or text as C has
    it, and is passed on as nothing. Whether Qt can do with nothing there is
    as in C++; where it is known to end the program, as for an event, None is
    refused.
  - A function giving a QVideoFrame back gives a copy the ritual made for
    Python, in a new cute QVideoFrame.
  """

  #  The enums Qt writes inside QVideoFrame, each a class in here as in C++,
  #  and the names Qt has for the combinations of its flags enums.

  class HandleType(CuteNum):
    """
    The enum 'QVideoFrame::HandleType' of Qt, with the 2 names Qt gives in
    it.
    """

    NoHandle = Kee[int](0)
    RhiTextureHandle = Kee[int](1)

  class MapMode(CuteNum):
    """
    The enum 'QVideoFrame::MapMode' of Qt, with the 4 names Qt gives in it.
    """

    NotMapped = Kee[int](0)
    ReadOnly = Kee[int](1)
    WriteOnly = Kee[int](2)
    ReadWrite = Kee[int](3)

  class RotationAngle(CuteNum):
    """
    The enum 'QVideoFrame::RotationAngle' of Qt, with the 4 names Qt gives in
    it.
    """

    Rotation0 = Kee[int](0)
    Rotation90 = Kee[int](90)
    Rotation180 = Kee[int](180)
    Rotation270 = Kee[int](270)

  #  The classes Qt writes inside QVideoFrame, each a class in here as in
  #  C++.

  class PaintOptions(CuteMixin, metaclass=MetaCute):
    """
    The cute side of Qt's QVideoFrame::PaintOptions: a plain Python object
    standing in front of one C++ QVideoFrame::PaintOptions.

    C++ hands a QVideoFrame::PaintOptions around as a copy, so every C++
    QVideoFrame::PaintOptions behind a cute one is Python's own: it is
    removed, by the ritual named in '__delete_ritual__', when the cute object
    goes.

    What exists
    -----------

    No function of Qt's QVideoFrame::PaintOptions yet. It can be made from
    Python, in 2 ways; see '__init__'. The data members of Qt's
    QVideoFrame::PaintOptions that Python can read are attributes, 3 in all:
    'backgroundColor', 'aspectRatioMode', 'paintFlags'; see the section
    'NAMESPACE'.

    What has a ritual and is left out, and why
    ------------------------------------------

    - Qt's 'QVideoFrame::PaintOptions::~PaintOptions()': the destructor:
      Python removes its C++ QVideoFrame::PaintOptions by it, and has no
      other use for it.

    What to expect
    --------------

    - The C++ QVideoFrame::PaintOptions is created by
      'QVideoFrame::PaintOptions(...)' at once where it is handed a cute
      object, a list, a map or memory, which Qt reads as it is then, as C++
      does; else at the first use.
    - A wrong argument is refused in Python, with 'DispatchException', and
      never reaches C++.
    - None is taken wherever Qt takes an object by its address, or text as C
      has it, and is passed on as nothing. Whether Qt can do with nothing
      there is as in C++.
    - A function giving a QVideoFrame::PaintOptions back gives a copy the
      ritual made for Python, in a new cute QVideoFrame::PaintOptions.
    """

    #  The enums Qt writes inside QVideoFrame::PaintOptions, each a class in
    #  here as in C++, and the names Qt has for the combinations of its flags
    #  enums.

    class PaintFlag(CuteFlags):
      """
      The flags enum 'QVideoFrame::PaintOptions::PaintFlag' of Qt, with the 1
      names Qt gives in it. Qt names the type of its combinations
      'QVideoFrame::PaintOptions::PaintFlags'.
      """

      DontDrawSubtitles = 0x1

    PaintFlags = PaintFlag

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    #  Class Variables
    #  The class of Qt this class stands for.
    __qt_class__ = 'QVideoFrame::PaintOptions'

    #  Qt's '~QVideoFrame::PaintOptions()'. Naming it makes this a value
    #  class: Python owns every C++ QVideoFrame::PaintOptions behind a cute
    #  one, and removes it by this ritual.
    __delete_ritual__ = 'ritual_ZN11QVideoFrame12PaintOptionsD1Ev'

    #  Fallback Variables

    #  Private Variables

    #  Public Variables
    #  The data members of Qt's QVideoFrame::PaintOptions, each read and
    #  written by rituals of its own. A member that is a value of a class is
    #  read in place: what reading it gives stands for the member itself, so
    #  a change made through it changes this object, as in C++. One that
    #  cannot be changed has no function writing it, and writing it is
    #  refused.
    backgroundColor = Field()
    aspectRatioMode = Field()
    paintFlags = Field()

    #  Virtual Variables

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @backgroundColor.GET
    def _getBackgroundColor(self) -> QColor:
      """
      Reads Qt's data member 'QColor
      QVideoFrame::PaintOptions::backgroundColor' in place: what it gives
      stands for the member itself, and a change made through it changes this
      QVideoFrame::PaintOptions. It keeps this object alive while it is held.
      """
      #  reads the data member QColor
      #      QVideoFrame::PaintOptions::backgroundColor
      address = self.uglySide.call(
          'ritual_get_11QVideoFrame12PaintOptions15backgroundColor',
      )
      from ..QtGui import QColor
      return QColor._cuteInside(address, self)

    @aspectRatioMode.GET
    def _getAspectRatioMode(self) -> Qt.AspectRatioMode:
      """
      Reads Qt's data member 'Qt::AspectRatioMode
      QVideoFrame::PaintOptions::aspectRatioMode'.
      """
      #  reads the data member Qt::AspectRatioMode
      #      QVideoFrame::PaintOptions::aspectRatioMode
      return Qt.AspectRatioMode(self.uglySide.call(
          'ritual_get_11QVideoFrame12PaintOptions15aspectRatioMode',
      ))

    @paintFlags.GET
    def _getPaintFlags(self) -> PaintFlags:
      """
      Reads Qt's data member 'QVideoFrame::PaintOptions::PaintFlags
      QVideoFrame::PaintOptions::paintFlags'.
      """
      #  reads the data member PaintFlags
      #      QVideoFrame::PaintOptions::paintFlags
      return QVideoFrame.PaintOptions.PaintFlags(self.uglySide.call(
          'ritual_get_11QVideoFrame12PaintOptions10paintFlags',
      ))

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @backgroundColor.SET
    def _setBackgroundColor(self, value: QColor) -> None:
      """
      Writes Qt's data member 'QColor
      QVideoFrame::PaintOptions::backgroundColor'. Anything but what the
      member holds is refused with 'TypeException'.
      """
      from ..QtGui import QColor
      if not isinstance(value, QColor):
        raise TypeException('backgroundColor', value, QColor)
      #  writes the data member QColor
      #      QVideoFrame::PaintOptions::backgroundColor
      self.uglySide.call(
          'ritual_set_11QVideoFrame12PaintOptions15backgroundColor',
          self._valueOf(value),
      )

    @aspectRatioMode.SET
    def _setAspectRatioMode(self, value: Qt.AspectRatioMode) -> None:
      """
      Writes Qt's data member 'Qt::AspectRatioMode
      QVideoFrame::PaintOptions::aspectRatioMode'. Anything but what the
      member holds is refused with 'TypeException'.
      """
      if not isinstance(value, Qt.AspectRatioMode):
        raise TypeException('aspectRatioMode', value, Qt.AspectRatioMode)
      #  writes the data member Qt::AspectRatioMode
      #      QVideoFrame::PaintOptions::aspectRatioMode
      self.uglySide.call(
          'ritual_set_11QVideoFrame12PaintOptions15aspectRatioMode',
          value.value,
      )

    @paintFlags.SET
    def _setPaintFlags(self, value: PaintFlags) -> None:
      """
      Writes Qt's data member 'QVideoFrame::PaintOptions::PaintFlags
      QVideoFrame::PaintOptions::paintFlags'. Anything but what the member
      holds is refused with 'TypeException'.
      """
      if not isinstance(value, QVideoFrame.PaintOptions.PaintFlags):
        raise TypeException(
            'paintFlags', value, QVideoFrame.PaintOptions.PaintFlags)
      #  writes the data member PaintFlags
      #      QVideoFrame::PaintOptions::paintFlags
      self.uglySide.call(
          'ritual_set_11QVideoFrame12PaintOptions10paintFlags', value.value,
      )

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    def __copy__(self) -> PaintOptions:
      """
      Gives a new QVideoFrame::PaintOptions made by Qt's copy constructor: a
      C++ QVideoFrame::PaintOptions of its own, which Python owns, holding
      what this one holds.
      """
      return QVideoFrame.PaintOptions(self)

    def __deepcopy__(self, memo: dict) -> PaintOptions:
      """As '__copy__': C++ copies a QVideoFrame::PaintOptions whole."""
      return QVideoFrame.PaintOptions(self)

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @overload()
    def __init__(self) -> None:
      """
      Notes what was given, for Qt's
      'QVideoFrame::PaintOptions::PaintOptions()', which is called at the
      first use.

      Qt's own words:
      https://doc.qt.io/qt-6/qvideoframe-paintoptions.html#PaintOptions
      """
      #  QVideoFrame::PaintOptions::PaintOptions()
      self._noteCreation(QVideoFrame.PaintOptions, lambda: Rituals.callFrom(
          'QtMultimedia', 'ritual_ZN11QVideoFrame12PaintOptionsC1Ev',
      ))

    @overload(THIS)
    def __init__(self, other: QVideoFrame.PaintOptions) -> None:
      """
      Calls Qt's 'QVideoFrame::PaintOptions::PaintOptions(const
      QVideoFrame::PaintOptions &other)' at once, as C++ does: Qt reads what
      it is handed as it is now.

      Qt's own words:
      https://doc.qt.io/qt-6/qvideoframe-paintoptions.html#PaintOptions

      Parameters
      ----------

      other : QVideoFrame.PaintOptions
        Passed on as a value: Qt reads the C++ QVideoFrame::PaintOptions,
        which stays Python's own.
      """
      #  QVideoFrame::PaintOptions::PaintOptions(const
      #      QVideoFrame::PaintOptions &other)
      self._noteCreation(QVideoFrame.PaintOptions, lambda: Rituals.callFrom(
          'QtMultimedia', 'ritual_ZN11QVideoFrame12PaintOptionsC1ERKS0_',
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
  __qt_class__ = 'QVideoFrame'

  #  What C++ makes a QVideoFrame of, unasked, where a QVideoFrame is taken:
  #  the one argument of each constructor Qt does not declare 'explicit'. A
  #  call given one of these where a QVideoFrame is taken makes one of it;
  #  see 'CuteSpace'.
  __implicit_from__ = ('QVideoFrameFormat',)

  #  Qt's '~QVideoFrame()'. Naming it makes this a value class: Python owns
  #  every C++ QVideoFrame behind a cute one, and removes it by this ritual.
  __delete_ritual__ = 'ritual_ZN11QVideoFrameD1Ev'

  #  Fallback Variables

  #  Private Variables
  #  How many times each frame is mapped that is so more than once, by where
  #  its bytes begin: copies of a frame share them. By hand on 2026-12-23
  #  (the ledger's P226).
  __mapped_times__ = dict()

  #  Public Variables

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def isValid(self) -> bool:
    """
    Calls Qt's 'bool QVideoFrame::isValid() const'.

    Qt's own words: https://doc.qt.io/qt-6/qvideoframe.html#isValid
    """
    #  bool QVideoFrame::isValid() const
    return self.uglySide.call('ritual_ZNK11QVideoFrame7isValidEv')

  def pixelFormat(self) -> QVideoFrameFormat.PixelFormat:
    """
    Calls Qt's 'QVideoFrameFormat::PixelFormat QVideoFrame::pixelFormat()
    const'.

    Qt's own words: https://doc.qt.io/qt-6/qvideoframe.html#pixelFormat

    Returns
    -------

    QVideoFrameFormat.PixelFormat
      The member standing for the number Qt gave back. For a number Qt gives
      no name it is the member without a name that
      'QVideoFrameFormat.PixelFormat(number)' gives.
    """
    #  QVideoFrameFormat::PixelFormat QVideoFrame::pixelFormat() const
    return QVideoFrameFormat.PixelFormat(self.uglySide.call(
        'ritual_ZNK11QVideoFrame11pixelFormatEv',
    ))

  def surfaceFormat(self) -> QVideoFrameFormat:
    """
    Calls Qt's 'QVideoFrameFormat QVideoFrame::surfaceFormat() const'.

    Qt's own words: https://doc.qt.io/qt-6/qvideoframe.html#surfaceFormat

    Returns
    -------

    QVideoFrameFormat
      A new cute QVideoFrameFormat around the copy Qt gave back. Python owns
      it.
    """
    #  QVideoFrameFormat QVideoFrame::surfaceFormat() const
    address = self.uglySide.call('ritual_ZNK11QVideoFrame13surfaceFormatEv')
    return QVideoFrameFormat._cuteOwning(address)

  def handleType(self) -> HandleType:
    """
    Calls Qt's 'QVideoFrame::HandleType QVideoFrame::handleType() const'.

    Qt's own words: https://doc.qt.io/qt-6/qvideoframe.html#handleType

    Returns
    -------

    HandleType
      The member standing for the number Qt gave back. For a number Qt gives
      no name it is the member without a name that 'HandleType(number)'
      gives.
    """
    #  QVideoFrame::HandleType QVideoFrame::handleType() const
    return QVideoFrame.HandleType(self.uglySide.call(
        'ritual_ZNK11QVideoFrame10handleTypeEv',
    ))

  def size(self) -> QSize:
    """
    Calls Qt's 'QSize QVideoFrame::size() const'.

    Qt's own words: https://doc.qt.io/qt-6/qvideoframe.html#size

    Returns
    -------

    QSize
      A new cute QSize around the copy Qt gave back. Python owns it.
    """
    #  QSize QVideoFrame::size() const
    address = self.uglySide.call('ritual_ZNK11QVideoFrame4sizeEv')
    from ..QtCore import QSize
    return QSize._cuteOwning(address)

  def width(self) -> int:
    """
    Calls Qt's 'int QVideoFrame::width() const'.

    Qt's own words: https://doc.qt.io/qt-6/qvideoframe.html#width
    """
    #  int QVideoFrame::width() const
    return self.uglySide.call('ritual_ZNK11QVideoFrame5widthEv')

  def height(self) -> int:
    """
    Calls Qt's 'int QVideoFrame::height() const'.

    Qt's own words: https://doc.qt.io/qt-6/qvideoframe.html#height
    """
    #  int QVideoFrame::height() const
    return self.uglySide.call('ritual_ZNK11QVideoFrame6heightEv')

  def isMapped(self) -> bool:
    """
    Calls Qt's 'bool QVideoFrame::isMapped() const'.

    Qt's own words: https://doc.qt.io/qt-6/qvideoframe.html#isMapped
    """
    #  bool QVideoFrame::isMapped() const
    return self.uglySide.call('ritual_ZNK11QVideoFrame8isMappedEv')

  def isReadable(self) -> bool:
    """
    Calls Qt's 'bool QVideoFrame::isReadable() const'.

    Qt's own words: https://doc.qt.io/qt-6/qvideoframe.html#isReadable
    """
    #  bool QVideoFrame::isReadable() const
    return self.uglySide.call('ritual_ZNK11QVideoFrame10isReadableEv')

  def isWritable(self) -> bool:
    """
    Calls Qt's 'bool QVideoFrame::isWritable() const'.

    Qt's own words: https://doc.qt.io/qt-6/qvideoframe.html#isWritable
    """
    #  bool QVideoFrame::isWritable() const
    return self.uglySide.call('ritual_ZNK11QVideoFrame10isWritableEv')

  def mapMode(self) -> MapMode:
    """
    Calls Qt's 'QVideoFrame::MapMode QVideoFrame::mapMode() const'.

    Qt's own words: https://doc.qt.io/qt-6/qvideoframe.html#mapMode

    Returns
    -------

    MapMode
      The member standing for the number Qt gave back. For a number Qt gives
      no name it is the member without a name that 'MapMode(number)' gives.
    """
    #  QVideoFrame::MapMode QVideoFrame::mapMode() const
    return QVideoFrame.MapMode(self.uglySide.call(
        'ritual_ZNK11QVideoFrame7mapModeEv',
    ))

  @overload(int)
  def bytesPerLine(self, plane: int) -> int:
    """
    Calls Qt's 'int QVideoFrame::bytesPerLine(int plane) const'.

    Qt's own words: https://doc.qt.io/qt-6/qvideoframe.html#bytesPerLine

    Parameters
    ----------

    plane : int
      Passed on as it is.
    """
    #  int QVideoFrame::bytesPerLine(int plane) const
    return self.uglySide.call(
        'ritual_ZNK11QVideoFrame12bytesPerLineEi', plane,
    )

  @overload(int)
  def bits(self, plane: int) -> Optional[memoryview]:
    """
    Calls Qt's 'const uchar *QVideoFrame::bits(int plane) const', and gives
    the 'mappedBytes(plane)' bytes there, between 'map' and 'unmap', which
    releases the view; see 'LentMemory'. Written by hand on 2026-12-23 (the
    ledger's P226): it gave their address, a number.

    Qt's own words: https://doc.qt.io/qt-6/qvideoframe.html#bits

    Parameters
    ----------

    plane : int
      Passed on as it is.

    Returns
    -------

    Optional[memoryview]
      The bytes, to write too where the frame was mapped so. None where it is
      not mapped, or has no such plane.
    """
    #  const uchar *QVideoFrame::bits(int plane) const
    #  A copy holds the frame for the view: this object may be given another
    #  by 'swap'.
    return LentMemory.lend(
        QVideoFrame(self), self._placeOf(plane),
        QVideoFrame.mappedBytes(self, plane),
        QVideoFrame.isWritable(self))

  def _placeOf(self, plane: int) -> Optional[int]:
    """Gives where the bytes of a plane begin, None where there are none.
    Written by hand on 2026-12-23, for 'bits'."""
    return self.uglySide.call('ritual_ZNK11QVideoFrame4bitsEi', plane)

  @overload(int)
  def mappedBytes(self, plane: int) -> int:
    """
    Calls Qt's 'int QVideoFrame::mappedBytes(int plane) const'.

    Qt's own words: https://doc.qt.io/qt-6/qvideoframe.html#mappedBytes

    Parameters
    ----------

    plane : int
      Passed on as it is.
    """
    #  int QVideoFrame::mappedBytes(int plane) const
    return self.uglySide.call(
        'ritual_ZNK11QVideoFrame11mappedBytesEi', plane,
    )

  def planeCount(self) -> int:
    """
    Calls Qt's 'int QVideoFrame::planeCount() const'.

    Qt's own words: https://doc.qt.io/qt-6/qvideoframe.html#planeCount
    """
    #  int QVideoFrame::planeCount() const
    return self.uglySide.call('ritual_ZNK11QVideoFrame10planeCountEv')

  def startTime(self) -> int:
    """
    Calls Qt's 'qint64 QVideoFrame::startTime() const'.

    Qt's own words: https://doc.qt.io/qt-6/qvideoframe.html#startTime
    """
    #  qint64 QVideoFrame::startTime() const
    return self.uglySide.call('ritual_ZNK11QVideoFrame9startTimeEv')

  def endTime(self) -> int:
    """
    Calls Qt's 'qint64 QVideoFrame::endTime() const'.

    Qt's own words: https://doc.qt.io/qt-6/qvideoframe.html#endTime
    """
    #  qint64 QVideoFrame::endTime() const
    return self.uglySide.call('ritual_ZNK11QVideoFrame7endTimeEv')

  def rotationAngle(self) -> RotationAngle:
    """
    Calls Qt's 'RotationAngle QVideoFrame::rotationAngle() const'.

    Qt's own words: https://doc.qt.io/qt-6/qvideoframe.html#rotationAngle

    Returns
    -------

    RotationAngle
      The member standing for the number Qt gave back. For a number Qt gives
      no name it is the member without a name that 'RotationAngle(number)'
      gives.
    """
    #  RotationAngle QVideoFrame::rotationAngle() const
    return QVideoFrame.RotationAngle(self.uglySide.call(
        'ritual_ZNK11QVideoFrame13rotationAngleEv',
    ))

  def rotation(self) -> QtVideo.Rotation:
    """
    Calls Qt's 'QtVideo::Rotation QVideoFrame::rotation() const'.

    Qt's own words: https://doc.qt.io/qt-6/qvideoframe.html#rotation

    Returns
    -------

    QtVideo.Rotation
      The member standing for the number Qt gave back. For a number Qt gives
      no name it is the member without a name that 'QtVideo.Rotation(number)'
      gives.
    """
    #  QtVideo::Rotation QVideoFrame::rotation() const
    return QtVideo.Rotation(self.uglySide.call(
        'ritual_ZNK11QVideoFrame8rotationEv',
    ))

  def mirrored(self) -> bool:
    """
    Calls Qt's 'bool QVideoFrame::mirrored() const'.

    Qt's own words: https://doc.qt.io/qt-6/qvideoframe.html#mirrored
    """
    #  bool QVideoFrame::mirrored() const
    return self.uglySide.call('ritual_ZNK11QVideoFrame8mirroredEv')

  def streamFrameRate(self) -> float:
    """
    Calls Qt's 'qreal QVideoFrame::streamFrameRate() const'.

    Qt's own words: https://doc.qt.io/qt-6/qvideoframe.html#streamFrameRate
    """
    #  qreal QVideoFrame::streamFrameRate() const
    return self.uglySide.call('ritual_ZNK11QVideoFrame15streamFrameRateEv')

  def toImage(self) -> QImage:
    """
    Calls Qt's 'QImage QVideoFrame::toImage() const'.

    Qt's own words: https://doc.qt.io/qt-6/qvideoframe.html#toImage

    Returns
    -------

    QImage
      A new cute QImage around the copy Qt gave back. Python owns it.
    """
    #  QImage QVideoFrame::toImage() const
    address = self.uglySide.call('ritual_ZNK11QVideoFrame7toImageEv')
    from ..QtGui import QImage
    return QImage._cuteOwning(address)

  def subtitleText(self) -> str:
    """
    Calls Qt's 'QString QVideoFrame::subtitleText() const'.

    Qt's own words: https://doc.qt.io/qt-6/qvideoframe.html#subtitleText

    Returns
    -------

    str
      The text Qt gave back.
    """
    #  QString QVideoFrame::subtitleText() const
    return self.uglySide.call('ritual_ZNK11QVideoFrame12subtitleTextEv')

  def videoBuffer(self) -> Optional[QAbstractVideoBuffer]:
    """
    Calls Qt's 'QAbstractVideoBuffer *QVideoFrame::videoBuffer() const'.

    Qt's own words: https://doc.qt.io/qt-6/qvideoframe.html#videoBuffer

    Returns
    -------

    Optional[QAbstractVideoBuffer]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QAbstractVideoBuffer *QVideoFrame::videoBuffer() const
    address = self.uglySide.call('ritual_ZNK11QVideoFrame11videoBufferEv')
    from . import QAbstractVideoBuffer
    given = QAbstractVideoBuffer._cuteAt(address)
    #  The frame owns it, and each copy of the frame: it holds one. By hand
    #  on 2026-12-24 (the ledger's P283).
    if given is not None and given.__held_inside__ is None and (
        not given.uglySide.isOurs()):
      given.__held_inside__ = QVideoFrame(self)
    return given

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload(int)
  def setStartTime(self, time: int) -> None:
    """
    Calls Qt's 'void QVideoFrame::setStartTime(qint64 time)'.

    Qt's own words: https://doc.qt.io/qt-6/qvideoframe.html#setStartTime

    Parameters
    ----------

    time : int
      Passed on as it is.
    """
    #  void QVideoFrame::setStartTime(qint64 time)
    self.uglySide.call('ritual_ZN11QVideoFrame12setStartTimeEx', time)

  @overload(int)
  def setEndTime(self, time: int) -> None:
    """
    Calls Qt's 'void QVideoFrame::setEndTime(qint64 time)'.

    Qt's own words: https://doc.qt.io/qt-6/qvideoframe.html#setEndTime

    Parameters
    ----------

    time : int
      Passed on as it is.
    """
    #  void QVideoFrame::setEndTime(qint64 time)
    self.uglySide.call('ritual_ZN11QVideoFrame10setEndTimeEx', time)

  @overload(RotationAngle)
  def setRotationAngle(self, angle: RotationAngle) -> None:
    """
    Calls Qt's 'void QVideoFrame::setRotationAngle(RotationAngle angle)'.

    Qt's own words: https://doc.qt.io/qt-6/qvideoframe.html#setRotationAngle

    Parameters
    ----------

    angle : RotationAngle
      Passed on as its number.
    """
    #  void QVideoFrame::setRotationAngle(RotationAngle angle)
    self.uglySide.call(
        'ritual_ZN11QVideoFrame16setRotationAngleENS_13RotationAngleE',
        angle.value,
    )

  @overload(QtVideo.Rotation)
  def setRotation(self, angle: QtVideo.Rotation) -> None:
    """
    Calls Qt's 'void QVideoFrame::setRotation(QtVideo::Rotation angle)'.

    Qt's own words: https://doc.qt.io/qt-6/qvideoframe.html#setRotation

    Parameters
    ----------

    angle : QtVideo.Rotation
      Passed on as its number.
    """
    #  void QVideoFrame::setRotation(QtVideo::Rotation angle)
    self.uglySide.call(
        'ritual_ZN11QVideoFrame11setRotationEN7QtVideo8RotationE',
        angle.value,
    )

  @overload(bool)
  def setMirrored(self, mirrored: bool) -> None:
    """
    Calls Qt's 'void QVideoFrame::setMirrored(bool a0)'.

    Qt's own words: https://doc.qt.io/qt-6/qvideoframe.html#setMirrored

    Parameters
    ----------

    mirrored : bool
      Passed on as it is.
    """
    #  void QVideoFrame::setMirrored(bool a0)
    self.uglySide.call('ritual_ZN11QVideoFrame11setMirroredEb', mirrored)

  @overload(float)
  def setStreamFrameRate(self, rate: float) -> None:
    """
    Calls Qt's 'void QVideoFrame::setStreamFrameRate(qreal rate)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qvideoframe.html#setStreamFrameRate

    Parameters
    ----------

    rate : float
      Passed on as it is.
    """
    #  void QVideoFrame::setStreamFrameRate(qreal rate)
    self.uglySide.call('ritual_ZN11QVideoFrame18setStreamFrameRateEd', rate)

  @overload(str)
  def setSubtitleText(self, text: str) -> None:
    """
    Calls Qt's 'void QVideoFrame::setSubtitleText(const QString &text)'.

    Qt's own words: https://doc.qt.io/qt-6/qvideoframe.html#setSubtitleText

    Parameters
    ----------

    text : str
      Passed on as it is: a QString is made of it for the call.
    """
    #  void QVideoFrame::setSubtitleText(const QString &text)
    self.uglySide.call(
        'ritual_ZN11QVideoFrame15setSubtitleTextERK7QString', text,
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __copy__(self) -> QVideoFrame:
    """
    Gives a new QVideoFrame made by Qt's copy constructor: a C++ QVideoFrame
    of its own, which Python owns, holding what this one holds.
    """
    return QVideoFrame(self)

  def __deepcopy__(self, memo: dict) -> QVideoFrame:
    """As '__copy__': C++ copies a QVideoFrame whole."""
    return QVideoFrame(self)

  @overload(THIS)
  def __eq__(self, other: QVideoFrame) -> bool:
    """
    Calls Qt's 'bool QVideoFrame::operator==(const QVideoFrame &other)
    const'.

    Qt's own words: https://doc.qt.io/qt-6/qvideoframe.html#operator==

    Parameters
    ----------

    other : QVideoFrame
      Passed on as a value: Qt reads the C++ QVideoFrame, which stays
      Python's own.
    """
    #  bool QVideoFrame::operator==(const QVideoFrame &other) const
    return self.uglySide.call(
        'ritual_ZNK11QVideoFrameeqERKS_', self._valueOf(other),
    )

  @overload.fallback
  def __eq__(self, *args: object) -> object:
    """
    Tells Python that no function of this name takes what it was
    handed, with Python's own word for it. Python then asks the
    other side of the operator.
    """
    return NotImplemented

  @overload(THIS)
  def __ne__(self, other: QVideoFrame) -> bool:
    """
    Calls Qt's 'bool QVideoFrame::operator!=(const QVideoFrame &other)
    const'.

    Qt's own words: https://doc.qt.io/qt-6/qvideoframe.html#operator!=

    Parameters
    ----------

    other : QVideoFrame
      Passed on as a value: Qt reads the C++ QVideoFrame, which stays
      Python's own.
    """
    #  bool QVideoFrame::operator!=(const QVideoFrame &other) const
    return self.uglySide.call(
        'ritual_ZNK11QVideoFrameneERKS_', self._valueOf(other),
    )

  @overload.fallback
  def __ne__(self, *args: object) -> object:
    """
    Tells Python that no function of this name takes what it was
    handed, with Python's own word for it. Python then asks the
    other side of the operator.
    """
    return NotImplemented

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload()
  def __init__(self) -> None:
    """
    Notes what was given, for Qt's 'QVideoFrame::QVideoFrame()', which is
    called at the first use.

    Qt's own words: https://doc.qt.io/qt-6/qvideoframe.html#QVideoFrame
    """
    #  QVideoFrame::QVideoFrame()
    self._noteCreation(QVideoFrame, lambda: Rituals.callFrom(
        'QtMultimedia', 'ritual_ZN11QVideoFrameC1Ev',
    ))

  @overload(QVideoFrameFormat)
  def __init__(self, format: QVideoFrameFormat) -> None:
    """
    Calls Qt's 'QVideoFrame::QVideoFrame(const QVideoFrameFormat &format)' at
    once, as C++ does: Qt reads what it is handed as it is now.

    Qt's own words: https://doc.qt.io/qt-6/qvideoframe.html#QVideoFrame

    Parameters
    ----------

    format : QVideoFrameFormat
      Passed on as a value: Qt reads the C++ QVideoFrameFormat, which stays
      Python's own.
    """
    #  QVideoFrame::QVideoFrame(const QVideoFrameFormat &format)
    self._noteCreation(QVideoFrame, lambda: Rituals.callFrom(
        'QtMultimedia', 'ritual_ZN11QVideoFrameC1ERK17QVideoFrameFormat',
        self._valueOf(format),
    ))
    self._getUglySide()

  @overload(QImage)
  def __init__(self, image: QImage) -> None:
    """
    Calls Qt's 'QVideoFrame::QVideoFrame(const QImage &image)' at once, as
    C++ does: Qt reads what it is handed as it is now.

    Qt's own words: https://doc.qt.io/qt-6/qvideoframe.html#QVideoFrame

    Parameters
    ----------

    image : QImage
      Passed on as a value: Qt reads the C++ QImage, which stays Python's
      own.
    """
    #  QVideoFrame::QVideoFrame(const QImage &image)
    self._noteCreation(QVideoFrame, lambda: Rituals.callFrom(
        'QtMultimedia', 'ritual_ZN11QVideoFrameC1ERK6QImage',
        self._valueOf(image),
    ))
    self._getUglySide()

  @overload(QAbstractVideoBuffer)
  @overload(NoneType)
  def __init__(self, videoBuffer: Optional[QAbstractVideoBuffer]) -> None:
    """
    Calls Qt's
    'QVideoFrame::QVideoFrame(std::unique_ptr<QAbstractVideoBuffer>
    videoBuffer)' at once, as C++ does: Qt reads what it is handed as it is
    now.

    Qt's own words: https://doc.qt.io/qt-6/qvideoframe.html#QVideoFrame

    Parameters
    ----------

    videoBuffer : Optional[QAbstractVideoBuffer]
      Handed over to Qt, which owns the object from here on, as a
      std::unique_ptr<QAbstractVideoBuffer> of C++; Python must have owned it
      alone. None is passed on as no object.
    """
    #  QVideoFrame::QVideoFrame(std::unique_ptr<QAbstractVideoBuffer>
    #      videoBuffer)
    self._noteCreation(QVideoFrame, lambda: Rituals.callFrom(
        'QtMultimedia',
        'ritual_ZN11QVideoFrameC1ESt10unique_ptrI20QAbstractVideoBufferSt14'
        'default_deleteIS1_EE',
        self._addressOf(videoBuffer),
    ))
    self._getUglySide()

  @overload(THIS)
  def __init__(self, other: QVideoFrame) -> None:
    """
    Calls Qt's 'QVideoFrame::QVideoFrame(const QVideoFrame &other)' at once,
    as C++ does: Qt reads what it is handed as it is now.

    Qt's own words: https://doc.qt.io/qt-6/qvideoframe.html#QVideoFrame

    Parameters
    ----------

    other : QVideoFrame
      Passed on as a value: Qt reads the C++ QVideoFrame, which stays
      Python's own.
    """
    #  QVideoFrame::QVideoFrame(const QVideoFrame &other)
    self._noteCreation(QVideoFrame, lambda: Rituals.callFrom(
        'QtMultimedia', 'ritual_ZN11QVideoFrameC1ERKS_',
        self._valueOf(other),
    ))
    self._getUglySide()

  @overload(QAbstractVideoBuffer, QVideoFrameFormat)
  @overload(NoneType, QVideoFrameFormat)
  def __init__(
      self,
      buffer: Optional[QAbstractVideoBuffer],
      format: QVideoFrameFormat,
  ) -> None:
    """
    Calls Qt's 'QVideoFrame::QVideoFrame(QAbstractVideoBuffer *buffer, const
    QVideoFrameFormat &format)' at once, as C++ does: Qt reads what it is
    handed as it is now.

    Qt's own words: https://doc.qt.io/qt-6/qvideoframe.html#QVideoFrame

    Parameters
    ----------

    buffer : Optional[QAbstractVideoBuffer]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    format : QVideoFrameFormat
      Passed on as a value: Qt reads the C++ QVideoFrameFormat, which stays
      Python's own.
    """
    #  QVideoFrame::QVideoFrame(QAbstractVideoBuffer *buffer, const
    #      QVideoFrameFormat &format)
    self._noteCreation(QVideoFrame, lambda: Rituals.callFrom(
        'QtMultimedia',
        'ritual_ZN11QVideoFrameC1EP20QAbstractVideoBufferRK17QVideoFrameFor'
        'mat',
        self._addressOf(buffer), self._valueOf(format),
    ))
    self._getUglySide()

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

  @overload(THIS)
  def swap(self, other: QVideoFrame) -> None:
    """
    Calls Qt's 'void QVideoFrame::swap(QVideoFrame &other)'.

    Qt's own words: https://doc.qt.io/qt-6/qvideoframe.html#swap

    Parameters
    ----------

    other : QVideoFrame
      Passed on as the address of its C++ object, which Qt reads and may
      change: the change is seen in the object.
    """
    #  void QVideoFrame::swap(QVideoFrame &other)
    self.uglySide.call(
        'ritual_ZN11QVideoFrame4swapERS_', self._valueOf(other),
    )

  @overload(MapMode)
  def map(self, mode: MapMode) -> bool:
    """
    Calls Qt's 'bool QVideoFrame::map(QVideoFrame::MapMode mode)'.

    Qt's own words: https://doc.qt.io/qt-6/qvideoframe.html#map

    Parameters
    ----------

    mode : MapMode
      Passed on as its number.
    """
    #  bool QVideoFrame::map(QVideoFrame::MapMode mode)
    before = QVideoFrame.isMapped(self)
    mapped = self.uglySide.call(
        'ritual_ZN11QVideoFrame3mapENS_7MapModeE', mode.value,
    )
    if mapped:
      #  'unmap' ends what was given of the bytes only with the last one.
      times, place = QVideoFrame.__mapped_times__, self._placeOf(0)
      times[place] = times.get(place, 1) + 1 if before else 1
    return mapped

  def unmap(self) -> None:
    """
    Calls Qt's 'void QVideoFrame::unmap()'.

    Qt's own words: https://doc.qt.io/qt-6/qvideoframe.html#unmap
    """
    #  void QVideoFrame::unmap()
    place, times = self._placeOf(0), QVideoFrame.__mapped_times__
    left = times.pop(place, 1) - 1
    if left > 0 and place is not None:
      #  Mapped more than once: Qt keeps the memory until the last 'unmap'.
      times[place] = left
    else:
      LentMemory.end(*(
          self._placeOf(k) for k in range(QVideoFrame.planeCount(self))))
    self.uglySide.call('ritual_ZN11QVideoFrame5unmapEv')

  @overload(QPainter, QRectF, PaintOptions)
  def paint(
      self,
      painter: QPainter,
      rect: QRectF,
      options: PaintOptions,
  ) -> None:
    """
    Calls Qt's 'void QVideoFrame::paint(QPainter *painter, const QRectF
    &rect, const PaintOptions &options)'.

    Qt's own words: https://doc.qt.io/qt-6/qvideoframe.html#paint

    Parameters
    ----------

    painter : QPainter
      Passed on as the address of its C++ object.

    rect : QRectF
      Passed on as a value: Qt reads the C++ QRectF, which stays Python's
      own.

    options : PaintOptions
      Passed on as a value: Qt reads the C++ QVideoFrame::PaintOptions, which
      stays Python's own.
    """
    #  void QVideoFrame::paint(QPainter *painter, const QRectF &rect, const
    #      PaintOptions &options)
    self.uglySide.call(
        'ritual_ZN11QVideoFrame5paintEP8QPainterRK6QRectFRKNS_12PaintOption'
        'sE',
        self._addressOf(painter), self._valueOf(rect),
        self._valueOf(options),
    )
