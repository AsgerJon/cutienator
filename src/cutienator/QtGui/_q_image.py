"""
QImage binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of QtGui/qimage.h,
#  Qt 6.12.0. Changes made here are lost, save 'bits', written by hand on
#  2026-11-28, 'data_ptr', '__doc__', written by hand on 2026-12-12, and
#  '__init__', '_cutePixels', '_cutePixelsEnd', '_cuteOver' and
#  'paintEngine', written by hand on 2026-12-15, and 'save', 'load', written
#  by hand on 2026-12-15, and 'load', 'loadFromData', 'swap', 'convertTo',
#  'convertToFormat_inplace', 'convertToColorSpace', 'applyColorTransform',
#  'invertPixels', '_refuseRecolored', '__moving_formats__',
#  '__inverting_formats__', written by hand on 2026-12-17, and 'color',
#  'smoothScaled', written by hand on 2026-12-18, and 'fromData',
#  '_cuteBytesFit', '_cuteXpmFits', written by hand on 2026-12-18, and
#  'bits', 'constBits', 'scanLine', 'constScanLine', '_pixelsView',
#  '_dropPixels', written by hand on 2026-12-22, and '_refuseCount',
#  'toPixelFormat', 'convertToFormat_inplace', 'convertedToColorSpace',
#  'colorTransformed', 'convertToColorSpace', 'applyColorTransform',
#  '__init__', written by hand on 2026-12-23, and '_refuseCount', written by
#  hand on 2026-12-23, and 'convertToFormat_helper', written by hand on
#  2026-12-23, and kept by hand; see bin/dev_tooling/by_hand.txt.
from __future__ import annotations

import ctypes
import os
import weakref
from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.keenum import Kee
from worktoy.waitaminute import TypeException

from ..cute import CuteMixin, CuteNum, WAIT
from ..occult import Rituals
from ..QtCore import Qt, QList, QStringList, QHash, QMap
from . import QPaintDevice

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Any, Never, Optional, Union

  from ..QtCore import QByteArray, QByteArrayView, QIODevice, QPoint, QRect
  from ..QtCore import QSize, QSizeF
  from . import QColor, QColorSpace, QColorTransform, QPaintEngine
  from . import QPixelFormat, QTransform
else:
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  QByteArray = WAIT['QByteArray']
  QByteArrayView = WAIT['QByteArrayView']
  QColor = WAIT['QColor']
  QColorSpace = WAIT['QColorSpace']
  QColorTransform = WAIT['QColorTransform']
  QIODevice = WAIT['QIODevice']
  QPixelFormat = WAIT['QPixelFormat']
  QPoint = WAIT['QPoint']
  QRect = WAIT['QRect']
  QSize = WAIT['QSize']
  QTransform = WAIT['QTransform']

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class QImage(QPaintDevice):
  """
  The cute side of Qt's QImage: a plain Python object standing in front of
  one C++ QImage.

  It is built on the cute 'QPaintDevice', as Qt's QImage is built on Qt's
  QPaintDevice, and has everything that class has.

  C++ hands a QImage around as a copy, so every C++ QImage behind a cute one
  is Python's own: it is removed, by the ritual named in '__delete_ritual__',
  when the cute object goes.

  What exists
  -----------

  Every function of Qt's QImage that has a ritual and that Python can call so
  far, 93 names in all: 'swap', 'isNull', 'devType', '__eq__', '__ne__',
  'detach', 'isDetached', 'copy', 'format', 'convertToFormat',
  'reinterpretAsFormat', 'convertedTo', 'convertTo', 'width', 'height',
  'size', 'rect', 'depth', 'colorCount', 'bitPlaneCount', 'color',
  'setColor', 'setColorCount', 'allGray', 'isGrayscale', 'bits', 'constBits',
  'sizeInBytes', 'scanLine', 'constScanLine', 'bytesPerLine', 'valid',
  'pixelIndex', 'pixel', 'setPixel', 'pixelColor', 'setPixelColor',
  'colorTable', 'setColorTable', 'devicePixelRatio', 'setDevicePixelRatio',
  'deviceIndependentSize', 'fill', 'hasAlphaChannel', 'setAlphaChannel',
  'createAlphaMask', 'createHeuristicMask', 'createMaskFromColor', 'scaled',
  'scaledToWidth', 'scaledToHeight', 'transformed', 'trueMatrix', 'mirrored',
  'mirror', 'rgbSwapped', 'flipped', 'flip', 'rgbSwap', 'invertPixels',
  'colorSpace', 'convertedToColorSpace', 'convertToColorSpace',
  'setColorSpace', 'colorTransformed', 'applyColorTransform', 'load',
  'loadFromData', 'save', 'fromData', 'cacheKey', 'paintEngine',
  'dotsPerMeterX', 'dotsPerMeterY', 'setDotsPerMeterX', 'setDotsPerMeterY',
  'offset', 'setOffset', 'textKeys', 'text', 'setText', 'pixelFormat',
  'toPixelFormat', 'toImageFormat', 'metric', 'mirrored_helper',
  'rgbSwapped_helper', 'mirrored_inplace', 'rgbSwapped_inplace',
  'convertToFormat_helper', 'convertToFormat_inplace', 'smoothScaled',
  'detachMetadata'. It can be made from Python, in 8 ways; see '__init__'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QImage::QImage(uchar *data, int width, int height, Format format,
    QImageCleanupFunction cleanupFunction, void *cleanupInfo)': takes a
    number, text or list to change, which a constructor cannot give back.
  - Qt's 'QImage::QImage(uchar *data, int width, int height, qsizetype
    bytesPerLine, Format format, QImageCleanupFunction cleanupFunction, void
    *cleanupInfo)': takes a number, text or list to change, which a
    constructor cannot give back.
  - Qt's 'QImage::QImage(QImage &&other)': takes a type Python has no way to
    hand over yet.
  - Qt's 'QImage::~QImage()': the destructor: Python removes its C++ QImage
    by it, and has no other use for it.
  - Qt's 'QImage &QImage::operator=(const QImage &a0)': assignment: Python
    binds a name and has no operator for it.
  - Qt's 'QImage &QImage::operator=(QImage &&other)': assignment: Python
    binds a name and has no operator for it.
  - Qt's 'QVariant QImage::operator QVariant() const': an operator Python has
    no name for.
  - Qt's 'DataPtr &QImage::data_ptr()', which Qt marks internal: gives
    'QImageData *', of Qt's private header 'qimage_p.h', outside Qt's public
    API, which cutienator binds alone; see 'data_ptr'.

  What has no ritual
  ------------------

  13 of the 143 functions Qt declares: 11 not a gap; 2 takes or gives a type
  that cannot be passed yet.

  What to expect
  --------------

  - The C++ QImage is created at the first use, not by 'QImage(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken where Qt takes an object by its address, or text as C has
    it, and is passed on as nothing. Whether Qt can do with nothing there is
    as in C++; where it is known to end the program, as for an event, None is
    refused.
  - A function giving a QImage back gives a copy the ritual made for Python,
    in a new cute QImage.
  - A QImage made over memory, as 'QImage(data, width, height, format)',
    reads its pixels there and copies nothing, and so does every copy of it,
    and a QPixmap or QVariant Qt made of it without converting it. Memory of
    Python is kept until the last of them is gone, so the program needs to
    keep nothing. A bytearray cannot be made longer or shorter until then.
  - Each name of Qt's QImage that has no cute function yet, 'data_ptr', holds
    a function that raises 'NotImplementedError', and its docstring says why.
  """

  #  The enums Qt writes inside QImage, each a class in here as in C++, and
  #  the names Qt has for the combinations of its flags enums.

  class Format(CuteNum):
    """The enum 'QImage::Format' of Qt, with the 38 names Qt gives in it."""

    Format_Invalid = Kee[int](0)
    Format_Mono = Kee[int](1)
    Format_MonoLSB = Kee[int](2)
    Format_Indexed8 = Kee[int](3)
    Format_RGB32 = Kee[int](4)
    Format_ARGB32 = Kee[int](5)
    Format_ARGB32_Premultiplied = Kee[int](6)
    Format_RGB16 = Kee[int](7)
    Format_ARGB8565_Premultiplied = Kee[int](8)
    Format_RGB666 = Kee[int](9)
    Format_ARGB6666_Premultiplied = Kee[int](10)
    Format_RGB555 = Kee[int](11)
    Format_ARGB8555_Premultiplied = Kee[int](12)
    Format_RGB888 = Kee[int](13)
    Format_RGB444 = Kee[int](14)
    Format_ARGB4444_Premultiplied = Kee[int](15)
    Format_RGBX8888 = Kee[int](16)
    Format_RGBA8888 = Kee[int](17)
    Format_RGBA8888_Premultiplied = Kee[int](18)
    Format_BGR30 = Kee[int](19)
    Format_A2BGR30_Premultiplied = Kee[int](20)
    Format_RGB30 = Kee[int](21)
    Format_A2RGB30_Premultiplied = Kee[int](22)
    Format_Alpha8 = Kee[int](23)
    Format_Grayscale8 = Kee[int](24)
    Format_RGBX64 = Kee[int](25)
    Format_RGBA64 = Kee[int](26)
    Format_RGBA64_Premultiplied = Kee[int](27)
    Format_Grayscale16 = Kee[int](28)
    Format_BGR888 = Kee[int](29)
    Format_RGBX16FPx4 = Kee[int](30)
    Format_RGBA16FPx4 = Kee[int](31)
    Format_RGBA16FPx4_Premultiplied = Kee[int](32)
    Format_RGBX32FPx4 = Kee[int](33)
    Format_RGBA32FPx4 = Kee[int](34)
    Format_RGBA32FPx4_Premultiplied = Kee[int](35)
    Format_CMYK8888 = Kee[int](36)
    NImageFormats = Kee[int](37)

  class InvertMode(CuteNum):
    """
    The enum 'QImage::InvertMode' of Qt, with the 2 names Qt gives in it.
    """

    InvertRgb = Kee[int](0)
    InvertRgba = Kee[int](1)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @staticmethod
  def _refuseCount(format: Format) -> None:
    """
    Refuses 'NImageFormats', which is no format but says how many there are:
    Qt reads what it knows of the format at that place, past the last one. By
    hand on 2026-12-23 (the ledger's P247).

    Raises
    ------

    ValueError
      It is that.
    """
    CuteMixin._refuseNameless(format)
    if format.value == QImage.Format.NImageFormats.value:
      infoSpec = """'NImageFormats' is no format: it says how many there
      are, and Qt would read past the last one."""
      raise ValueError(' '.join(infoSpec.split()))

  @staticmethod
  @overload(QTransform, int, int)
  def trueMatrix(matrix: QTransform, w: int, h: int) -> QTransform:
    """
    Calls Qt's 'QTransform QImage::trueMatrix(const QTransform &a0, int w,
    int h)'.

    Qt's own words: https://doc.qt.io/qt-6/qimage.html#trueMatrix

    Parameters
    ----------

    matrix : QTransform
      Passed on as a value: Qt reads the C++ QTransform, which stays Python's
      own.

    w : int
      Passed on as it is.

    h : int
      Passed on as it is.

    Returns
    -------

    QTransform
      A new cute QTransform around the copy Qt gave back. Python owns it.
    """
    #  QTransform QImage::trueMatrix(const QTransform &a0, int w, int h)
    address = Rituals.callFrom(
        'QtGui', 'ritual_ZN6QImage10trueMatrixERK10QTransformii',
        CuteMixin._valueOf(matrix), w, h,
    )
    from . import QTransform
    return QTransform._cuteOwning(address)

  @staticmethod
  @overload(QByteArrayView)
  @overload(QByteArrayView, str)
  @overload(QByteArrayView, NoneType)
  def fromData(data: QByteArrayView, format: Optional[str] = None) -> QImage:
    """
    Calls Qt's 'QImage QImage::fromData(QByteArrayView data, const char
    *format)'.

    Qt's own words: https://doc.qt.io/qt-6/qimage.html#fromData

    Parameters
    ----------

    data : QByteArrayView
      Passed on as a value: Qt reads the C++ QByteArrayView, which stays
      Python's own.

    format : Optional[str]
      Passed on as the bytes of the text. None is passed on as no text. May
      be left out, as in Qt: it is then None.

    Returns
    -------

    QImage
      A new cute QImage around the copy Qt gave back. Python owns it.
    """
    #  QImage QImage::fromData(QByteArrayView data, const char *format)
    address = Rituals.callFrom(
        'QtGui', 'ritual_ZN6QImage8fromDataE14QByteArrayViewPKc',
        CuteMixin._valueOf(data), CuteMixin._bytesOf(format),
    )
    return QImage._cuteOwning(address)

  @staticmethod
  @overload(QByteArray)
  @overload(QByteArray, str)
  @overload(QByteArray, NoneType)
  def fromData(data: QByteArray, format: Optional[str] = None) -> QImage:
    """
    Calls Qt's 'QImage QImage::fromData(const QByteArray &data, const char
    *format)'.

    Qt's own words: https://doc.qt.io/qt-6/qimage.html#fromData

    Parameters
    ----------

    data : QByteArray
      Passed on as a value: Qt reads the C++ QByteArray, which stays Python's
      own.

    format : Optional[str]
      Passed on as the bytes of the text. None is passed on as no text. May
      be left out, as in Qt: it is then None.

    Returns
    -------

    QImage
      A new cute QImage around the copy Qt gave back. Python owns it.
    """
    #  QImage QImage::fromData(const QByteArray &data, const char *format)
    address = Rituals.callFrom(
        'QtGui', 'ritual_ZN6QImage8fromDataERK10QByteArrayPKc',
        CuteMixin._valueOf(data), CuteMixin._bytesOf(format),
    )
    return QImage._cuteOwning(address)

  @staticmethod
  @overload(object, int)
  @overload(object, int, str)
  @overload(object, int, NoneType)
  def fromData(
      data: object,
      size: int,
      format: Optional[str] = None,
  ) -> QImage:
    """
    Calls Qt's 'QImage QImage::fromData(const uchar *data, int size, const
    char *format)'.

    Qt's own words: https://doc.qt.io/qt-6/qimage.html#fromData

    Parameters
    ----------

    data : object
      Memory Qt reads: any object with the buffer protocol, as bytes, a
      bytearray, a memoryview or an array.array, of at least 'size' bytes: Qt
      reads so many there without a look, and a smaller one is refused. Qt is
      handed where it begins. A list or tuple of numbers is made into numbers
      as C has them for the call. An int is taken as an address and passed on
      as it is, as in C++. None is refused.

    size : int
      Passed on as it is.

    format : Optional[str]
      Passed on as the bytes of the text. None is passed on as no text. May
      be left out, as in Qt: it is then None.

    Returns
    -------

    QImage
      A new cute QImage around the copy Qt gave back. Python owns it.

    Raises
    ------

    ValueError
      The length is below 0, or the memory holds fewer bytes than it says, or
      None is given with a length above 0.
    """
    #  QImage QImage::fromData(const uchar *data, int size, const char
    #      *format)
    data = CuteMixin._memoryOf(data, ctypes.c_ubyte, False)
    if size < 0:
      infoSpec = """A length of %d is below 0, and Qt's
      'QImage::fromData' reads past the memory then."""
      raise ValueError(' '.join((infoSpec % size).split()))
    CuteMixin._memoryHolds(data, size, 1, 'QImage::fromData')
    address = Rituals.callFrom(
        'QtGui', 'ritual_ZN6QImage8fromDataEPKhiPKc',
        data[0], size, CuteMixin._bytesOf(format),
    )
    return QImage._cuteOwning(address)

  @staticmethod
  @overload(Format)
  def toPixelFormat(format: Format) -> QPixelFormat:
    """
    Calls Qt's 'QPixelFormat QImage::toPixelFormat(QImage::Format format)'.

    Qt's own words: https://doc.qt.io/qt-6/qimage.html#toPixelFormat

    Parameters
    ----------

    format : Format
      Passed on as its number.

    Returns
    -------

    QPixelFormat
      A new cute QPixelFormat around the copy Qt gave back. Python owns it.

    Raises
    ------

    ValueError
      'format' is 'NImageFormats', which says how many there are.
    """
    #  QPixelFormat QImage::toPixelFormat(QImage::Format format)
    QImage._refuseCount(format)
    address = Rituals.callFrom(
        'QtGui', 'ritual_ZN6QImage13toPixelFormatENS_6FormatE', format.value,
    )
    from . import QPixelFormat
    return QPixelFormat._cuteOwning(address)

  @staticmethod
  @overload(QPixelFormat)
  def toImageFormat(format: QPixelFormat) -> Format:
    """
    Calls Qt's 'QImage::Format QImage::toImageFormat(QPixelFormat format)'.

    Qt's own words: https://doc.qt.io/qt-6/qimage.html#toImageFormat

    Parameters
    ----------

    format : QPixelFormat
      Passed on as a value: Qt reads the C++ QPixelFormat, which stays
      Python's own.

    Returns
    -------

    Format
      The member standing for the number Qt gave back. For a number Qt gives
      no name it is the member without a name that 'Format(number)' gives.
    """
    #  QImage::Format QImage::toImageFormat(QPixelFormat format)
    return QImage.Format(Rituals.callFrom(
        'QtGui', 'ritual_ZN6QImage13toImageFormatE12QPixelFormat',
        CuteMixin._valueOf(format),
    ))

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QImage'

  #  A C++ QImage Python makes is of a Cute++ class, in which Python can take
  #  functions over. This ritual hands one over; see 'CuteMixin._takeOver'.
  __take_ritual__ = 'ritual_take_QImage'

  #  Qt's '~QImage()'. Naming it makes this a value class: Python owns every
  #  C++ QImage behind a cute one, and removes it by this ritual.
  __delete_ritual__ = 'ritual_ZN6QImageD1Ev'

  #  The formats in which Qt inverts the pixels by way of another format, and
  #  those in which it changes the colors so: the picture then lies elsewhere
  #  in memory, where a QPainter at work on it would not follow. Tried for
  #  each of the 36 formats on 2026-12-17.
  __inverting_formats__ = (
      'Format_ARGB8565_Premultiplied', 'Format_ARGB6666_Premultiplied',
      'Format_ARGB8555_Premultiplied', 'Format_ARGB4444_Premultiplied',
      'Format_Alpha8')
  __moving_formats__ = (
      *__inverting_formats__,
      'Format_RGB16', 'Format_RGB666', 'Format_RGB555', 'Format_RGB888',
      'Format_RGB444', 'Format_BGR888', 'Format_RGBX16FPx4',
      'Format_RGBA16FPx4', 'Format_RGBA16FPx4_Premultiplied')

  #  Fallback Variables

  #  Private Variables

  #  Public Variables

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def isNull(self) -> bool:
    """
    Calls Qt's 'bool QImage::isNull() const'.

    Qt's own words: https://doc.qt.io/qt-6/qimage.html#isNull
    """
    #  bool QImage::isNull() const
    return self.uglySide.call('ritual_ZNK6QImage6isNullEv')

  def devType(self) -> int:
    """
    Calls Qt's 'int QImage::devType() const'.

    Qt's own words: https://doc.qt.io/qt-6/qimage.html#devType
    """
    #  int QImage::devType() const
    ritual = 'ritual_ZNK6QImage7devTypeEv'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZNK6QImage7devTypeEv'
    return self.uglySide.call(ritual)

  def isDetached(self) -> bool:
    """
    Calls Qt's 'bool QImage::isDetached() const'.

    Qt's own words: https://doc.qt.io/qt-6/qimage.html#isDetached
    """
    #  bool QImage::isDetached() const
    return self.uglySide.call('ritual_ZNK6QImage10isDetachedEv')

  @overload()
  @overload(QRect)
  def copy(self, rect: Optional[QRect] = None) -> QImage:
    """
    Calls Qt's 'QImage QImage::copy(const QRect &rect) const'.

    Qt's own words: https://doc.qt.io/qt-6/qimage.html#copy

    Parameters
    ----------

    rect : Optional[QRect]
      Passed on as a value: Qt reads the C++ QRect, which stays Python's own.
      May be left out, as in Qt: a new 'QRect()' is then passed on.

    Returns
    -------

    QImage
      A new cute QImage around the copy Qt gave back. Python owns it.
    """
    #  QImage QImage::copy(const QRect &rect) const
    if rect is None:
      from ..QtCore import QRect
      rect = QRect()
    address = self.uglySide.call(
        'ritual_ZNK6QImage4copyERK5QRect', self._valueOf(rect),
    )
    return QImage._cuteOwning(address)

  @overload(int, int, int, int)
  def copy(self, x: int, y: int, w: int, h: int) -> QImage:
    """
    Calls Qt's 'QImage QImage::copy(int x, int y, int w, int h) const'.

    Qt's own words: https://doc.qt.io/qt-6/qimage.html#copy

    Parameters
    ----------

    x : int
      Passed on as it is.

    y : int
      Passed on as it is.

    w : int
      Passed on as it is.

    h : int
      Passed on as it is.

    Returns
    -------

    QImage
      A new cute QImage around the copy Qt gave back. Python owns it.
    """
    #  QImage QImage::copy(int x, int y, int w, int h) const
    address = self.uglySide.call('ritual_ZNK6QImage4copyEiiii', x, y, w, h)
    return QImage._cuteOwning(address)

  def format(self) -> Format:
    """
    Calls Qt's 'Format QImage::format() const'.

    Qt's own words: https://doc.qt.io/qt-6/qimage.html#format

    Returns
    -------

    Format
      The member standing for the number Qt gave back. For a number Qt gives
      no name it is the member without a name that 'Format(number)' gives.
    """
    #  Format QImage::format() const
    return QImage.Format(self.uglySide.call('ritual_ZNK6QImage6formatEv'))

  @overload(Format)
  @overload(Format, Qt.ImageConversionFlags)
  def convertToFormat(
      self,
      f: Format,
      flags: Qt.ImageConversionFlags = Qt.ImageConversionFlags.AutoColor,
  ) -> QImage:
    """
    Calls Qt's 'QImage QImage::convertToFormat(Format f,
    Qt::ImageConversionFlags flags) const'.

    Qt's own words: https://doc.qt.io/qt-6/qimage.html#convertToFormat

    Parameters
    ----------

    f : Format
      Passed on as its number.

    flags : Qt.ImageConversionFlags
      Passed on as its number. May be left out, as in Qt: it is then
      Qt.ImageConversionFlags.AutoColor.

    Returns
    -------

    QImage
      A new cute QImage around the copy Qt gave back. Python owns it.
    """
    #  QImage QImage::convertToFormat(Format f, Qt::ImageConversionFlags
    #      flags) const
    address = self.uglySide.call(
        'ritual_ZNKR6QImage15convertToFormatENS_6FormatE6QFlagsIN2Qt19Image'
        'ConversionFlagEE',
        f.value, flags.value,
    )
    return QImage._cuteOwning(address)

  @overload(Format, QList['quint32'])
  @overload(Format, QList['quint32'], Qt.ImageConversionFlags)
  def convertToFormat(
      self,
      f: Format,
      colorTable: QList['quint32'],
      flags: Qt.ImageConversionFlags = Qt.ImageConversionFlags.AutoColor,
  ) -> QImage:
    """
    Calls Qt's 'QImage QImage::convertToFormat(Format f, const QList<QRgb>
    &colorTable, Qt::ImageConversionFlags flags) const'.

    Qt's own words: https://doc.qt.io/qt-6/qimage.html#convertToFormat

    Parameters
    ----------

    f : Format
      Passed on as its number.

    colorTable : QList['quint32']
      Passed on as a list of Qt: Qt reads the C++ list, which stays Python's
      own. A list or tuple of Python is made into one first, and refused when
      an element does not fit.

    flags : Qt.ImageConversionFlags
      Passed on as its number. May be left out, as in Qt: it is then
      Qt.ImageConversionFlags.AutoColor.

    Returns
    -------

    QImage
      A new cute QImage around the copy Qt gave back. Python owns it.
    """
    #  QImage QImage::convertToFormat(Format f, const QList<QRgb>
    #      &colorTable, Qt::ImageConversionFlags flags) const
    address = self.uglySide.call(
        'ritual_ZNK6QImage15convertToFormatENS_6FormatERK5QListIjE6QFlagsIN'
        '2Qt19ImageConversionFlagEE',
        f.value, self._valueOf(colorTable), flags.value,
    )
    return QImage._cuteOwning(address)

  @overload(Format)
  @overload(Format, Qt.ImageConversionFlags)
  def convertedTo(
      self,
      f: Format,
      flags: Qt.ImageConversionFlags = Qt.ImageConversionFlags.AutoColor,
  ) -> QImage:
    """
    Calls Qt's 'QImage QImage::convertedTo(Format f, Qt::ImageConversionFlags
    flags) const'.

    Qt's own words: https://doc.qt.io/qt-6/qimage.html#convertedTo

    Parameters
    ----------

    f : Format
      Passed on as its number.

    flags : Qt.ImageConversionFlags
      Passed on as its number. May be left out, as in Qt: it is then
      Qt.ImageConversionFlags.AutoColor.

    Returns
    -------

    QImage
      A new cute QImage around the copy Qt gave back. Python owns it.
    """
    #  QImage QImage::convertedTo(Format f, Qt::ImageConversionFlags flags)
    #      const
    address = self.uglySide.call(
        'ritual_ZNKR6QImage11convertedToENS_6FormatE6QFlagsIN2Qt19ImageConv'
        'ersionFlagEE',
        f.value, flags.value,
    )
    return QImage._cuteOwning(address)

  def width(self) -> int:
    """
    Calls Qt's 'int QImage::width() const'.

    Qt's own words: https://doc.qt.io/qt-6/qimage.html#width
    """
    #  int QImage::width() const
    return self.uglySide.call('ritual_ZNK6QImage5widthEv')

  def height(self) -> int:
    """
    Calls Qt's 'int QImage::height() const'.

    Qt's own words: https://doc.qt.io/qt-6/qimage.html#height
    """
    #  int QImage::height() const
    return self.uglySide.call('ritual_ZNK6QImage6heightEv')

  def size(self) -> QSize:
    """
    Calls Qt's 'QSize QImage::size() const'.

    Qt's own words: https://doc.qt.io/qt-6/qimage.html#size

    Returns
    -------

    QSize
      A new cute QSize around the copy Qt gave back. Python owns it.
    """
    #  QSize QImage::size() const
    address = self.uglySide.call('ritual_ZNK6QImage4sizeEv')
    from ..QtCore import QSize
    return QSize._cuteOwning(address)

  def rect(self) -> QRect:
    """
    Calls Qt's 'QRect QImage::rect() const'.

    Qt's own words: https://doc.qt.io/qt-6/qimage.html#rect

    Returns
    -------

    QRect
      A new cute QRect around the copy Qt gave back. Python owns it.
    """
    #  QRect QImage::rect() const
    address = self.uglySide.call('ritual_ZNK6QImage4rectEv')
    from ..QtCore import QRect
    return QRect._cuteOwning(address)

  def depth(self) -> int:
    """
    Calls Qt's 'int QImage::depth() const'.

    Qt's own words: https://doc.qt.io/qt-6/qimage.html#depth
    """
    #  int QImage::depth() const
    return self.uglySide.call('ritual_ZNK6QImage5depthEv')

  def colorCount(self) -> int:
    """
    Calls Qt's 'int QImage::colorCount() const'.

    Qt's own words: https://doc.qt.io/qt-6/qimage.html#colorCount
    """
    #  int QImage::colorCount() const
    return self.uglySide.call('ritual_ZNK6QImage10colorCountEv')

  def bitPlaneCount(self) -> int:
    """
    Calls Qt's 'int QImage::bitPlaneCount() const'.

    Qt's own words: https://doc.qt.io/qt-6/qimage.html#bitPlaneCount
    """
    #  int QImage::bitPlaneCount() const
    return self.uglySide.call('ritual_ZNK6QImage13bitPlaneCountEv')

  @overload(int)
  def color(self, i: int) -> int:
    """
    Calls Qt's 'QRgb QImage::color(int i) const'.

    Qt's own words: https://doc.qt.io/qt-6/qimage.html#color

    Parameters
    ----------

    i : int
      Passed on as it is.

    Raises
    ------

    IndexError
      There is no such place, where C++ reads memory that is not its own.
    """
    #  QRgb QImage::color(int i) const
    i = self._placeAt(i, QImage.colorCount(self))
    return self.uglySide.call('ritual_ZNK6QImage5colorEi', i)

  def allGray(self) -> bool:
    """
    Calls Qt's 'bool QImage::allGray() const'.

    Qt's own words: https://doc.qt.io/qt-6/qimage.html#allGray
    """
    #  bool QImage::allGray() const
    return self.uglySide.call('ritual_ZNK6QImage7allGrayEv')

  def isGrayscale(self) -> bool:
    """
    Calls Qt's 'bool QImage::isGrayscale() const'.

    Qt's own words: https://doc.qt.io/qt-6/qimage.html#isGrayscale
    """
    #  bool QImage::isGrayscale() const
    return self.uglySide.call('ritual_ZNK6QImage11isGrayscaleEv')

  def bits(self) -> memoryview:
    """
    Calls Qt's 'uchar *QImage::bits()', and gives the bytes of the pixels
    it points at as a 'memoryview', which Python can read and write.

    Qt's own words: https://doc.qt.io/qt-6/qimage.html#bits

    Written by hand on 2026-11-28, and kept by hand: 'ClassGenerator'
    writes no function that gives 'uchar *'; see
    'bin/dev_tooling/by_hand.txt'.

    It is Qt's 'bits()', not 'bits() const': as in C++ on an image that
    is not const, the image first gets pixels of its own, where it
    shares them with another QImage, so what is written into the view
    changes this image alone.

    The view is 'sizeInBytes' long: 'height' lines of 'bytesPerLine'
    bytes, each pixel as the 'format' of the image lays it out. It holds
    the pixels, which are there as long as it is, whatever becomes of the
    image (since 2026-12-22, the ledger's P221: Qt let go of them). As
    Qt's pointer, it shows the pixels the image has at the call: once Qt
    gives the image other pixels, as 'convertTo' does, or the image is
    changed while a copy shares them, the view is no longer the image's
    pixels. Take a new view after such a change.

    Returns
    -------

    memoryview
      The bytes of the pixels, of the format 'B'. Empty for a null image,
      which has no pixels and for which Qt gives no pointer.
    """
    #  uchar *QImage::bits()
    return self._pixelsView(True)

  def constBits(self) -> memoryview:
    """
    Calls Qt's 'const uchar *QImage::constBits() const', and gives the bytes
    of the pixels as 'bits' does, to read alone: the image keeps sharing them
    with others. Written by hand on 2026-12-22 (the ledger's P221): it gave
    their address, a number.

    Qt's own words: https://doc.qt.io/qt-6/qimage.html#constBits

    Returns
    -------

    memoryview
      The bytes of the pixels, of the format 'B', which cannot be written.
      Empty for a null image.
    """
    #  const uchar *QImage::constBits() const
    return self._pixelsView(False)

  def sizeInBytes(self) -> int:
    """
    Calls Qt's 'qsizetype QImage::sizeInBytes() const'.

    Qt's own words: https://doc.qt.io/qt-6/qimage.html#sizeInBytes
    """
    #  qsizetype QImage::sizeInBytes() const
    return self.uglySide.call('ritual_ZNK6QImage11sizeInBytesEv')

  @overload(int)
  def scanLine(self, i: int) -> memoryview:
    """
    Calls Qt's 'uchar *QImage::scanLine(int a0)', and gives the bytes of one
    line of pixels as a 'memoryview' to read and write; see 'bits'. Written
    by hand on 2026-12-22 (the ledger's P221): it gave their address, a
    number.

    Qt's own words: https://doc.qt.io/qt-6/qimage.html#scanLine

    Parameters
    ----------

    i : int
      Which line, 0 for the one at the top.

    Returns
    -------

    memoryview
      Its 'bytesPerLine' bytes, of the format 'B'.

    Raises
    ------

    IndexError
      The image has no such line, where C++ reads memory that is not its own.
    """
    self._placeAt(i, QImage.height(self))
    #  uchar *QImage::scanLine(int a0)
    line = QImage.bytesPerLine(self)
    return self._pixelsView(True)[i * line:(i + 1) * line]

  @overload(int)
  def constScanLine(self, i: int) -> memoryview:
    """
    Calls Qt's 'const uchar *QImage::constScanLine(int a0) const', and gives
    the bytes of one line of pixels as a 'memoryview' to read alone; see
    'constBits'. Written by hand on 2026-12-22 (the ledger's P221): it gave
    their address, a number.

    Qt's own words: https://doc.qt.io/qt-6/qimage.html#constScanLine

    Parameters
    ----------

    i : int
      Which line, 0 for the one at the top.

    Returns
    -------

    memoryview
      Its 'bytesPerLine' bytes, of the format 'B'.

    Raises
    ------

    IndexError
      The image has no such line, where C++ reads memory that is not its own.
    """
    self._placeAt(i, QImage.height(self))
    #  const uchar *QImage::constScanLine(int a0) const
    line = QImage.bytesPerLine(self)
    return self._pixelsView(False)[i * line:(i + 1) * line]

  def bytesPerLine(self) -> int:
    """
    Calls Qt's 'qsizetype QImage::bytesPerLine() const'.

    Qt's own words: https://doc.qt.io/qt-6/qimage.html#bytesPerLine
    """
    #  qsizetype QImage::bytesPerLine() const
    return self.uglySide.call('ritual_ZNK6QImage12bytesPerLineEv')

  @overload(int, int)
  def valid(self, x: int, y: int) -> bool:
    """
    Calls Qt's 'bool QImage::valid(int x, int y) const'.

    Qt's own words: https://doc.qt.io/qt-6/qimage.html#valid

    Parameters
    ----------

    x : int
      Passed on as it is.

    y : int
      Passed on as it is.
    """
    #  bool QImage::valid(int x, int y) const
    return self.uglySide.call('ritual_ZNK6QImage5validEii', x, y)

  @overload(QPoint)
  def valid(self, pt: QPoint) -> bool:
    """
    Calls Qt's 'bool QImage::valid(const QPoint &pt) const'.

    Qt's own words: https://doc.qt.io/qt-6/qimage.html#valid

    Parameters
    ----------

    pt : QPoint
      Passed on as a value: Qt reads the C++ QPoint, which stays Python's
      own.
    """
    #  bool QImage::valid(const QPoint &pt) const
    return self.uglySide.call(
        'ritual_ZNK6QImage5validERK6QPoint', self._valueOf(pt),
    )

  @overload(int, int)
  def pixelIndex(self, x: int, y: int) -> int:
    """
    Calls Qt's 'int QImage::pixelIndex(int x, int y) const'.

    Qt's own words: https://doc.qt.io/qt-6/qimage.html#pixelIndex

    Parameters
    ----------

    x : int
      Passed on as it is.

    y : int
      Passed on as it is.
    """
    #  int QImage::pixelIndex(int x, int y) const
    return self.uglySide.call('ritual_ZNK6QImage10pixelIndexEii', x, y)

  @overload(QPoint)
  def pixelIndex(self, pt: QPoint) -> int:
    """
    Calls Qt's 'int QImage::pixelIndex(const QPoint &pt) const'.

    Qt's own words: https://doc.qt.io/qt-6/qimage.html#pixelIndex

    Parameters
    ----------

    pt : QPoint
      Passed on as a value: Qt reads the C++ QPoint, which stays Python's
      own.
    """
    #  int QImage::pixelIndex(const QPoint &pt) const
    return self.uglySide.call(
        'ritual_ZNK6QImage10pixelIndexERK6QPoint', self._valueOf(pt),
    )

  @overload(int, int)
  def pixel(self, x: int, y: int) -> int:
    """
    Calls Qt's 'QRgb QImage::pixel(int x, int y) const'.

    Qt's own words: https://doc.qt.io/qt-6/qimage.html#pixel

    Parameters
    ----------

    x : int
      Passed on as it is.

    y : int
      Passed on as it is.
    """
    #  QRgb QImage::pixel(int x, int y) const
    return self.uglySide.call('ritual_ZNK6QImage5pixelEii', x, y)

  @overload(QPoint)
  def pixel(self, pt: QPoint) -> int:
    """
    Calls Qt's 'QRgb QImage::pixel(const QPoint &pt) const'.

    Qt's own words: https://doc.qt.io/qt-6/qimage.html#pixel

    Parameters
    ----------

    pt : QPoint
      Passed on as a value: Qt reads the C++ QPoint, which stays Python's
      own.
    """
    #  QRgb QImage::pixel(const QPoint &pt) const
    return self.uglySide.call(
        'ritual_ZNK6QImage5pixelERK6QPoint', self._valueOf(pt),
    )

  @overload(int, int)
  def pixelColor(self, x: int, y: int) -> QColor:
    """
    Calls Qt's 'QColor QImage::pixelColor(int x, int y) const'.

    Qt's own words: https://doc.qt.io/qt-6/qimage.html#pixelColor

    Parameters
    ----------

    x : int
      Passed on as it is.

    y : int
      Passed on as it is.

    Returns
    -------

    QColor
      A new cute QColor around the copy Qt gave back. Python owns it.
    """
    #  QColor QImage::pixelColor(int x, int y) const
    address = self.uglySide.call('ritual_ZNK6QImage10pixelColorEii', x, y)
    from . import QColor
    return QColor._cuteOwning(address)

  @overload(QPoint)
  def pixelColor(self, pt: QPoint) -> QColor:
    """
    Calls Qt's 'QColor QImage::pixelColor(const QPoint &pt) const'.

    Qt's own words: https://doc.qt.io/qt-6/qimage.html#pixelColor

    Parameters
    ----------

    pt : QPoint
      Passed on as a value: Qt reads the C++ QPoint, which stays Python's
      own.

    Returns
    -------

    QColor
      A new cute QColor around the copy Qt gave back. Python owns it.
    """
    #  QColor QImage::pixelColor(const QPoint &pt) const
    address = self.uglySide.call(
        'ritual_ZNK6QImage10pixelColorERK6QPoint', self._valueOf(pt),
    )
    from . import QColor
    return QColor._cuteOwning(address)

  def colorTable(self) -> QList['quint32']:
    """
    Calls Qt's 'QList<QRgb> QImage::colorTable() const'.

    Qt's own words: https://doc.qt.io/qt-6/qimage.html#colorTable

    Returns
    -------

    QList['quint32']
      A new cute list around the copy Qt gave back. Python owns it.
    """
    #  QList<QRgb> QImage::colorTable() const
    address = self.uglySide.call('ritual_ZNK6QImage10colorTableEv')
    return QList['quint32']._cuteOwning(address)

  def devicePixelRatio(self) -> float:
    """
    Calls Qt's 'qreal QImage::devicePixelRatio() const'.

    Qt's own words: https://doc.qt.io/qt-6/qimage.html#devicePixelRatio
    """
    #  qreal QImage::devicePixelRatio() const
    return self.uglySide.call('ritual_ZNK6QImage16devicePixelRatioEv')

  def deviceIndependentSize(self) -> QSizeF:
    """
    Calls Qt's 'QSizeF QImage::deviceIndependentSize() const'.

    Qt's own words: https://doc.qt.io/qt-6/qimage.html#deviceIndependentSize

    Returns
    -------

    QSizeF
      A new cute QSizeF around the copy Qt gave back. Python owns it.
    """
    #  QSizeF QImage::deviceIndependentSize() const
    address = self.uglySide.call(
        'ritual_ZNK6QImage21deviceIndependentSizeEv',
    )
    from ..QtCore import QSizeF
    return QSizeF._cuteOwning(address)

  def hasAlphaChannel(self) -> bool:
    """
    Calls Qt's 'bool QImage::hasAlphaChannel() const'.

    Qt's own words: https://doc.qt.io/qt-6/qimage.html#hasAlphaChannel
    """
    #  bool QImage::hasAlphaChannel() const
    return self.uglySide.call('ritual_ZNK6QImage15hasAlphaChannelEv')

  @overload()
  @overload(Qt.ImageConversionFlags)
  def createAlphaMask(
      self,
      flags: Qt.ImageConversionFlags = Qt.ImageConversionFlags.AutoColor,
  ) -> QImage:
    """
    Calls Qt's 'QImage QImage::createAlphaMask(Qt::ImageConversionFlags
    flags) const'.

    Qt's own words: https://doc.qt.io/qt-6/qimage.html#createAlphaMask

    Parameters
    ----------

    flags : Qt.ImageConversionFlags
      Passed on as its number. May be left out, as in Qt: it is then
      Qt.ImageConversionFlags.AutoColor.

    Returns
    -------

    QImage
      A new cute QImage around the copy Qt gave back. Python owns it.
    """
    #  QImage QImage::createAlphaMask(Qt::ImageConversionFlags flags) const
    address = self.uglySide.call(
        'ritual_ZNK6QImage15createAlphaMaskE6QFlagsIN2Qt19ImageConversionFl'
        'agEE',
        flags.value,
    )
    return QImage._cuteOwning(address)

  @overload()
  @overload(bool)
  def createHeuristicMask(self, clipTight: bool = True) -> QImage:
    """
    Calls Qt's 'QImage QImage::createHeuristicMask(bool clipTight) const'.

    Qt's own words: https://doc.qt.io/qt-6/qimage.html#createHeuristicMask

    Parameters
    ----------

    clipTight : bool
      Passed on as it is. May be left out, as in Qt: it is then True.

    Returns
    -------

    QImage
      A new cute QImage around the copy Qt gave back. Python owns it.
    """
    #  QImage QImage::createHeuristicMask(bool clipTight) const
    address = self.uglySide.call(
        'ritual_ZNK6QImage19createHeuristicMaskEb', clipTight,
    )
    return QImage._cuteOwning(address)

  @overload(int)
  @overload(int, Qt.MaskMode)
  def createMaskFromColor(
      self,
      color: int,
      mode: Qt.MaskMode = Qt.MaskMode.MaskInColor,
  ) -> QImage:
    """
    Calls Qt's 'QImage QImage::createMaskFromColor(QRgb color, Qt::MaskMode
    mode) const'.

    Qt's own words: https://doc.qt.io/qt-6/qimage.html#createMaskFromColor

    Parameters
    ----------

    color : int
      Passed on as it is.

    mode : Qt.MaskMode
      Passed on as its number. May be left out, as in Qt: it is then
      Qt.MaskMode.MaskInColor.

    Returns
    -------

    QImage
      A new cute QImage around the copy Qt gave back. Python owns it.
    """
    #  QImage QImage::createMaskFromColor(QRgb color, Qt::MaskMode mode)
    #      const
    address = self.uglySide.call(
        'ritual_ZNK6QImage19createMaskFromColorEjN2Qt8MaskModeE',
        color, mode.value,
    )
    return QImage._cuteOwning(address)

  @overload(int, int)
  @overload(int, int, Qt.AspectRatioMode)
  @overload(int, int, Qt.AspectRatioMode, Qt.TransformationMode)
  def scaled(
      self,
      w: int,
      h: int,
      aspectMode: Qt.AspectRatioMode = Qt.AspectRatioMode.IgnoreAspectRatio,
      mode: Qt.TransformationMode = Qt.TransformationMode.FastTransformation,
  ) -> QImage:
    """
    Calls Qt's 'QImage QImage::scaled(int w, int h, Qt::AspectRatioMode
    aspectMode, Qt::TransformationMode mode) const'.

    Qt's own words: https://doc.qt.io/qt-6/qimage.html#scaled

    Parameters
    ----------

    w : int
      Passed on as it is.

    h : int
      Passed on as it is.

    aspectMode : Qt.AspectRatioMode
      Passed on as its number. May be left out, as in Qt: it is then
      Qt.AspectRatioMode.IgnoreAspectRatio.

    mode : Qt.TransformationMode
      Passed on as its number. May be left out, as in Qt: it is then
      Qt.TransformationMode.FastTransformation.

    Returns
    -------

    QImage
      A new cute QImage around the copy Qt gave back. Python owns it.
    """
    #  QImage QImage::scaled(int w, int h, Qt::AspectRatioMode aspectMode,
    #      Qt::TransformationMode mode) const
    address = self.uglySide.call(
        'ritual_ZNK6QImage6scaledEiiN2Qt15AspectRatioModeENS0_18Transformat'
        'ionModeE',
        w, h, aspectMode.value, mode.value,
    )
    return QImage._cuteOwning(address)

  @overload(QSize)
  @overload(QSize, Qt.AspectRatioMode)
  @overload(QSize, Qt.AspectRatioMode, Qt.TransformationMode)
  def scaled(
      self,
      s: QSize,
      aspectMode: Qt.AspectRatioMode = Qt.AspectRatioMode.IgnoreAspectRatio,
      mode: Qt.TransformationMode = Qt.TransformationMode.FastTransformation,
  ) -> QImage:
    """
    Calls Qt's 'QImage QImage::scaled(const QSize &s, Qt::AspectRatioMode
    aspectMode, Qt::TransformationMode mode) const'.

    Qt's own words: https://doc.qt.io/qt-6/qimage.html#scaled

    Parameters
    ----------

    s : QSize
      Passed on as a value: Qt reads the C++ QSize, which stays Python's own.

    aspectMode : Qt.AspectRatioMode
      Passed on as its number. May be left out, as in Qt: it is then
      Qt.AspectRatioMode.IgnoreAspectRatio.

    mode : Qt.TransformationMode
      Passed on as its number. May be left out, as in Qt: it is then
      Qt.TransformationMode.FastTransformation.

    Returns
    -------

    QImage
      A new cute QImage around the copy Qt gave back. Python owns it.
    """
    #  QImage QImage::scaled(const QSize &s, Qt::AspectRatioMode aspectMode,
    #      Qt::TransformationMode mode) const
    address = self.uglySide.call(
        'ritual_ZNK6QImage6scaledERK5QSizeN2Qt15AspectRatioModeENS3_18Trans'
        'formationModeE',
        self._valueOf(s), aspectMode.value, mode.value,
    )
    return QImage._cuteOwning(address)

  @overload(int)
  @overload(int, Qt.TransformationMode)
  def scaledToWidth(
      self,
      w: int,
      mode: Qt.TransformationMode = Qt.TransformationMode.FastTransformation,
  ) -> QImage:
    """
    Calls Qt's 'QImage QImage::scaledToWidth(int w, Qt::TransformationMode
    mode) const'.

    Qt's own words: https://doc.qt.io/qt-6/qimage.html#scaledToWidth

    Parameters
    ----------

    w : int
      Passed on as it is.

    mode : Qt.TransformationMode
      Passed on as its number. May be left out, as in Qt: it is then
      Qt.TransformationMode.FastTransformation.

    Returns
    -------

    QImage
      A new cute QImage around the copy Qt gave back. Python owns it.
    """
    #  QImage QImage::scaledToWidth(int w, Qt::TransformationMode mode) const
    address = self.uglySide.call(
        'ritual_ZNK6QImage13scaledToWidthEiN2Qt18TransformationModeE',
        w, mode.value,
    )
    return QImage._cuteOwning(address)

  @overload(int)
  @overload(int, Qt.TransformationMode)
  def scaledToHeight(
      self,
      h: int,
      mode: Qt.TransformationMode = Qt.TransformationMode.FastTransformation,
  ) -> QImage:
    """
    Calls Qt's 'QImage QImage::scaledToHeight(int h, Qt::TransformationMode
    mode) const'.

    Qt's own words: https://doc.qt.io/qt-6/qimage.html#scaledToHeight

    Parameters
    ----------

    h : int
      Passed on as it is.

    mode : Qt.TransformationMode
      Passed on as its number. May be left out, as in Qt: it is then
      Qt.TransformationMode.FastTransformation.

    Returns
    -------

    QImage
      A new cute QImage around the copy Qt gave back. Python owns it.
    """
    #  QImage QImage::scaledToHeight(int h, Qt::TransformationMode mode)
    #      const
    address = self.uglySide.call(
        'ritual_ZNK6QImage14scaledToHeightEiN2Qt18TransformationModeE',
        h, mode.value,
    )
    return QImage._cuteOwning(address)

  @overload(QTransform)
  @overload(QTransform, Qt.TransformationMode)
  def transformed(
      self,
      matrix: QTransform,
      mode: Qt.TransformationMode = Qt.TransformationMode.FastTransformation,
  ) -> QImage:
    """
    Calls Qt's 'QImage QImage::transformed(const QTransform &matrix,
    Qt::TransformationMode mode) const'.

    Qt's own words: https://doc.qt.io/qt-6/qimage.html#transformed

    Parameters
    ----------

    matrix : QTransform
      Passed on as a value: Qt reads the C++ QTransform, which stays Python's
      own.

    mode : Qt.TransformationMode
      Passed on as its number. May be left out, as in Qt: it is then
      Qt.TransformationMode.FastTransformation.

    Returns
    -------

    QImage
      A new cute QImage around the copy Qt gave back. Python owns it.
    """
    #  QImage QImage::transformed(const QTransform &matrix,
    #      Qt::TransformationMode mode) const
    address = self.uglySide.call(
        'ritual_ZNK6QImage11transformedERK10QTransformN2Qt18TransformationM'
        'odeE',
        self._valueOf(matrix), mode.value,
    )
    return QImage._cuteOwning(address)

  @overload()
  @overload(bool)
  @overload(bool, bool)
  def mirrored(
      self,
      horizontally: bool = False,
      vertically: bool = True,
  ) -> QImage:
    """
    Calls Qt's 'QImage QImage::mirrored(bool horizontally, bool vertically)
    const'.

    Qt's own words: https://doc.qt.io/qt-6/qimage.html#mirrored

    Parameters
    ----------

    horizontally : bool
      Passed on as it is. May be left out, as in Qt: it is then False.

    vertically : bool
      Passed on as it is. May be left out, as in Qt: it is then True.

    Returns
    -------

    QImage
      A new cute QImage around the copy Qt gave back. Python owns it.
    """
    #  QImage QImage::mirrored(bool horizontally, bool vertically) const
    address = self.uglySide.call(
        'ritual_ZNKR6QImage8mirroredEbb', horizontally, vertically,
    )
    return QImage._cuteOwning(address)

  def rgbSwapped(self) -> QImage:
    """
    Calls Qt's 'QImage QImage::rgbSwapped() const'.

    Qt's own words: https://doc.qt.io/qt-6/qimage.html#rgbSwapped

    Returns
    -------

    QImage
      A new cute QImage around the copy Qt gave back. Python owns it.
    """
    #  QImage QImage::rgbSwapped() const
    address = self.uglySide.call('ritual_ZNKR6QImage10rgbSwappedEv')
    return QImage._cuteOwning(address)

  @overload()
  @overload(Qt.Orientations)
  def flipped(
      self,
      orient: Qt.Orientations = Qt.Orientations.Vertical,
  ) -> QImage:
    """
    Calls Qt's 'QImage QImage::flipped(Qt::Orientations orient) const'.

    Qt's own words: https://doc.qt.io/qt-6/qimage.html#flipped

    Parameters
    ----------

    orient : Qt.Orientations
      Passed on as its number. May be left out, as in Qt: it is then
      Qt.Orientations.Vertical.

    Returns
    -------

    QImage
      A new cute QImage around the copy Qt gave back. Python owns it.
    """
    #  QImage QImage::flipped(Qt::Orientations orient) const
    address = self.uglySide.call(
        'ritual_ZNKR6QImage7flippedE6QFlagsIN2Qt11OrientationEE',
        orient.value,
    )
    return QImage._cuteOwning(address)

  def colorSpace(self) -> QColorSpace:
    """
    Calls Qt's 'QColorSpace QImage::colorSpace() const'.

    Qt's own words: https://doc.qt.io/qt-6/qimage.html#colorSpace

    Returns
    -------

    QColorSpace
      A new cute QColorSpace around the copy Qt gave back. Python owns it.
    """
    #  QColorSpace QImage::colorSpace() const
    address = self.uglySide.call('ritual_ZNK6QImage10colorSpaceEv')
    from . import QColorSpace
    return QColorSpace._cuteOwning(address)

  @overload(QColorSpace)
  def convertedToColorSpace(self, colorSpace: QColorSpace) -> QImage:
    """
    Calls Qt's 'QImage QImage::convertedToColorSpace(const QColorSpace
    &colorSpace) const'.

    Qt's own words: https://doc.qt.io/qt-6/qimage.html#convertedToColorSpace

    Parameters
    ----------

    colorSpace : QColorSpace
      Passed on as a value: Qt reads the C++ QColorSpace, which stays
      Python's own.

    Returns
    -------

    QImage
      A new cute QImage around the copy Qt gave back. Python owns it.
    """
    #  QImage QImage::convertedToColorSpace(const QColorSpace &colorSpace)
    #      const
    address = self.uglySide.call(
        'ritual_ZNK6QImage21convertedToColorSpaceERK11QColorSpace',
        self._valueOf(colorSpace),
    )
    return QImage._cuteOwning(address)

  @overload(QColorSpace, Format)
  @overload(QColorSpace, Format, Qt.ImageConversionFlags)
  def convertedToColorSpace(
      self,
      colorSpace: QColorSpace,
      format: Format,
      flags: Qt.ImageConversionFlags = Qt.ImageConversionFlags.AutoColor,
  ) -> QImage:
    """
    Calls Qt's 'QImage QImage::convertedToColorSpace(const QColorSpace
    &colorSpace, QImage::Format format, Qt::ImageConversionFlags flags)
    const'.

    Qt's own words: https://doc.qt.io/qt-6/qimage.html#convertedToColorSpace

    Parameters
    ----------

    colorSpace : QColorSpace
      Passed on as a value: Qt reads the C++ QColorSpace, which stays
      Python's own.

    format : Format
      Passed on as its number.

    flags : Qt.ImageConversionFlags
      Passed on as its number. May be left out, as in Qt: it is then
      Qt.ImageConversionFlags.AutoColor.

    Returns
    -------

    QImage
      A new cute QImage around the copy Qt gave back. Python owns it.

    Raises
    ------

    ValueError
      'format' is 'NImageFormats', which says how many there are.
    """
    #  QImage QImage::convertedToColorSpace(const QColorSpace &colorSpace,
    #      QImage::Format format, Qt::ImageConversionFlags flags) const
    self._refuseCount(format)
    address = self.uglySide.call(
        'ritual_ZNKR6QImage21convertedToColorSpaceERK11QColorSpaceNS_6Forma'
        'tE6QFlagsIN2Qt19ImageConversionFlagEE',
        self._valueOf(colorSpace), format.value, flags.value,
    )
    return QImage._cuteOwning(address)

  @overload(QColorTransform)
  def colorTransformed(self, transform: QColorTransform) -> QImage:
    """
    Calls Qt's 'QImage QImage::colorTransformed(const QColorTransform
    &transform) const'.

    Qt's own words: https://doc.qt.io/qt-6/qimage.html#colorTransformed

    Parameters
    ----------

    transform : QColorTransform
      Passed on as a value: Qt reads the C++ QColorTransform, which stays
      Python's own.

    Returns
    -------

    QImage
      A new cute QImage around the copy Qt gave back. Python owns it.
    """
    #  QImage QImage::colorTransformed(const QColorTransform &transform)
    #      const
    address = self.uglySide.call(
        'ritual_ZNKR6QImage16colorTransformedERK15QColorTransform',
        self._valueOf(transform),
    )
    return QImage._cuteOwning(address)

  @overload(QColorTransform, Format)
  @overload(QColorTransform, Format, Qt.ImageConversionFlags)
  def colorTransformed(
      self,
      transform: QColorTransform,
      format: Format,
      flags: Qt.ImageConversionFlags = Qt.ImageConversionFlags.AutoColor,
  ) -> QImage:
    """
    Calls Qt's 'QImage QImage::colorTransformed(const QColorTransform
    &transform, QImage::Format format, Qt::ImageConversionFlags flags)
    const'.

    Qt's own words: https://doc.qt.io/qt-6/qimage.html#colorTransformed

    Parameters
    ----------

    transform : QColorTransform
      Passed on as a value: Qt reads the C++ QColorTransform, which stays
      Python's own.

    format : Format
      Passed on as its number.

    flags : Qt.ImageConversionFlags
      Passed on as its number. May be left out, as in Qt: it is then
      Qt.ImageConversionFlags.AutoColor.

    Returns
    -------

    QImage
      A new cute QImage around the copy Qt gave back. Python owns it.

    Raises
    ------

    ValueError
      'format' is 'NImageFormats', which says how many there are.
    """
    #  QImage QImage::colorTransformed(const QColorTransform &transform,
    #      QImage::Format format, Qt::ImageConversionFlags flags) const
    self._refuseCount(format)
    address = self.uglySide.call(
        'ritual_ZNKR6QImage16colorTransformedERK15QColorTransformNS_6Format'
        'E6QFlagsIN2Qt19ImageConversionFlagEE',
        self._valueOf(transform), format.value, flags.value,
    )
    return QImage._cuteOwning(address)

  @overload(str)
  @overload(str, str)
  @overload(str, NoneType)
  @overload(str, str, int)
  @overload(str, NoneType, int)
  def save(
      self,
      fileName: str,
      format: Optional[str] = None,
      quality: int = -1,
  ) -> bool:
    """
    Calls Qt's 'bool QImage::save(const QString &fileName, const char
    *format, int quality) const'.

    Qt's own words: https://doc.qt.io/qt-6/qimage.html#save

    Parameters
    ----------

    fileName : str
      Passed on as it is: a QString is made of it for the call.

    format : Optional[str]
      Passed on as the bytes of the text. None is passed on as no text. May
      be left out, as in Qt: it is then None.

    quality : int
      Passed on as it is. May be left out, as in Qt: it is then -1.
    """
    #  bool QImage::save(const QString &fileName, const char *format, int
    #      quality) const
    return self.uglySide.call(
        'ritual_ZNK6QImage4saveERK7QStringPKci',
        fileName, self._bytesOf(format), quality,
    )

  @overload(QIODevice)
  @overload(NoneType)
  @overload(QIODevice, str)
  @overload(QIODevice, NoneType)
  @overload(NoneType, str)
  @overload(NoneType, NoneType)
  @overload(QIODevice, str, int)
  @overload(QIODevice, NoneType, int)
  @overload(NoneType, str, int)
  @overload(NoneType, NoneType, int)
  def save(
      self,
      device: Optional[QIODevice],
      format: Optional[str] = None,
      quality: int = -1,
  ) -> bool:
    """
    Calls Qt's 'bool QImage::save(QIODevice *device, const char *format, int
    quality) const'.

    Qt's own words: https://doc.qt.io/qt-6/qimage.html#save

    Parameters
    ----------

    device : Optional[QIODevice]
      Passed on as the address of its C++ object, which Qt writes into for
      the call alone: it stays Python's own. None is passed on as no object.

    format : Optional[str]
      Passed on as the bytes of the text. None is passed on as no text. May
      be left out, as in Qt: it is then None.

    quality : int
      Passed on as it is. May be left out, as in Qt: it is then -1.
    """
    #  bool QImage::save(QIODevice *device, const char *format, int quality)
    #      const
    return self.uglySide.call(
        'ritual_ZNK6QImage4saveEP9QIODevicePKci',
        self._lentAddressOf(device), self._bytesOf(format), quality,
    )

  def cacheKey(self) -> int:
    """
    Calls Qt's 'qint64 QImage::cacheKey() const'.

    Qt's own words: https://doc.qt.io/qt-6/qimage.html#cacheKey
    """
    #  qint64 QImage::cacheKey() const
    return self.uglySide.call('ritual_ZNK6QImage8cacheKeyEv')

  def paintEngine(self) -> Optional[QPaintEngine]:
    """
    Calls Qt's 'QPaintEngine *QImage::paintEngine() const'. Written by hand
    on 2026-12-15: the engine holds the image.

    Qt's own words: https://doc.qt.io/qt-6/qimage.html#paintEngine

    Returns
    -------

    Optional[QPaintEngine]
      The cute object standing for what Qt gave back, which holds this one:
      Qt removes the engine with the picture. None when Qt gave back no
      object.
    """
    #  QPaintEngine *QImage::paintEngine() const
    ritual = 'ritual_ZNK6QImage11paintEngineEv'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZNK6QImage11paintEngineEv'
    address = self.uglySide.call(ritual)
    from . import QPaintEngine
    return QPaintEngine._cuteOf(address, self)

  def dotsPerMeterX(self) -> int:
    """
    Calls Qt's 'int QImage::dotsPerMeterX() const'.

    Qt's own words: https://doc.qt.io/qt-6/qimage.html#dotsPerMeterX
    """
    #  int QImage::dotsPerMeterX() const
    return self.uglySide.call('ritual_ZNK6QImage13dotsPerMeterXEv')

  def dotsPerMeterY(self) -> int:
    """
    Calls Qt's 'int QImage::dotsPerMeterY() const'.

    Qt's own words: https://doc.qt.io/qt-6/qimage.html#dotsPerMeterY
    """
    #  int QImage::dotsPerMeterY() const
    return self.uglySide.call('ritual_ZNK6QImage13dotsPerMeterYEv')

  def offset(self) -> QPoint:
    """
    Calls Qt's 'QPoint QImage::offset() const'.

    Qt's own words: https://doc.qt.io/qt-6/qimage.html#offset

    Returns
    -------

    QPoint
      A new cute QPoint around the copy Qt gave back. Python owns it.
    """
    #  QPoint QImage::offset() const
    address = self.uglySide.call('ritual_ZNK6QImage6offsetEv')
    from ..QtCore import QPoint
    return QPoint._cuteOwning(address)

  def textKeys(self) -> QStringList:
    """
    Calls Qt's 'QStringList QImage::textKeys() const'.

    Qt's own words: https://doc.qt.io/qt-6/qimage.html#textKeys

    Returns
    -------

    QStringList
      A new cute list around the copy Qt gave back. Python owns it.
    """
    #  QStringList QImage::textKeys() const
    address = self.uglySide.call('ritual_ZNK6QImage8textKeysEv')
    return QStringList._cuteOwning(address)

  @overload()
  @overload(str)
  def text(self, key: Optional[str] = None) -> str:
    """
    Calls Qt's 'QString QImage::text(const QString &key) const'.

    Qt's own words: https://doc.qt.io/qt-6/qimage.html#text

    Parameters
    ----------

    key : Optional[str]
      Passed on as it is: a QString is made of it for the call. May be left
      out, as in Qt: it is then None, passed on as a null QString, as Qt's
      'QString()' is, which Qt may tell from an empty one.

    Returns
    -------

    str
      The text Qt gave back.
    """
    #  QString QImage::text(const QString &key) const
    return self.uglySide.call('ritual_ZNK6QImage4textERK7QString', key)

  def pixelFormat(self) -> QPixelFormat:
    """
    Calls Qt's 'QPixelFormat QImage::pixelFormat() const'.

    Qt's own words: https://doc.qt.io/qt-6/qimage.html#pixelFormat

    Returns
    -------

    QPixelFormat
      A new cute QPixelFormat around the copy Qt gave back. Python owns it.
    """
    #  QPixelFormat QImage::pixelFormat() const
    address = self.uglySide.call('ritual_ZNK6QImage11pixelFormatEv')
    from . import QPixelFormat
    return QPixelFormat._cuteOwning(address)

  @overload(QPaintDevice.PaintDeviceMetric)
  def metric(self, metric: QPaintDevice.PaintDeviceMetric) -> int:
    """
    Calls Qt's 'int QImage::metric(PaintDeviceMetric metric) const'.

    Qt's own words: https://doc.qt.io/qt-6/qimage.html#metric

    Parameters
    ----------

    metric : QPaintDevice.PaintDeviceMetric
      Passed on as its number.
    """
    #  int QImage::metric(PaintDeviceMetric metric) const
    ritual = 'ritual_ZNK6QImage6metricEN12QPaintDevice17PaintDeviceMetricE'
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZNK6QImage6metricEN12QPaintDevice17PaintDeviceMetricE')
    return self.uglySide.call(ritual, metric.value)

  @overload(bool, bool)
  def mirrored_helper(self, horizontal: bool, vertical: bool) -> QImage:
    """
    Calls Qt's 'QImage QImage::mirrored_helper(bool horizontal, bool
    vertical) const'.

    Qt's own words: https://doc.qt.io/qt-6/qimage.html#mirrored_helper

    Parameters
    ----------

    horizontal : bool
      Passed on as it is.

    vertical : bool
      Passed on as it is.

    Returns
    -------

    QImage
      A new cute QImage around the copy Qt gave back. Python owns it.
    """
    #  QImage QImage::mirrored_helper(bool horizontal, bool vertical) const
    address = self.uglySide.call(
        'ritual_ZNK6QImage15mirrored_helperEbb', horizontal, vertical,
    )
    return QImage._cuteOwning(address)

  def rgbSwapped_helper(self) -> QImage:
    """
    Calls Qt's 'QImage QImage::rgbSwapped_helper() const'.

    Qt's own words: https://doc.qt.io/qt-6/qimage.html#rgbSwapped_helper

    Returns
    -------

    QImage
      A new cute QImage around the copy Qt gave back. Python owns it.
    """
    #  QImage QImage::rgbSwapped_helper() const
    address = self.uglySide.call('ritual_ZNK6QImage17rgbSwapped_helperEv')
    return QImage._cuteOwning(address)

  @overload(Format, Qt.ImageConversionFlags)
  def convertToFormat_helper(
      self,
      format: Format,
      flags: Qt.ImageConversionFlags,
  ) -> QImage:
    """
    Calls Qt's 'QImage QImage::convertToFormat_helper(Format format,
    Qt::ImageConversionFlags flags) const'.

    Qt's own words: https://doc.qt.io/qt-6/qimage.html#convertToFormat_helper

    Parameters
    ----------

    format : Format
      Passed on as its number.

    flags : Qt.ImageConversionFlags
      Passed on as its number.

    Returns
    -------

    QImage
      A new cute QImage around the copy Qt gave back. Python owns it.
    """
    #  QImage QImage::convertToFormat_helper(Format format,
    #      Qt::ImageConversionFlags flags) const
    CuteMixin._refuseNameless(format)
    address = self.uglySide.call(
        'ritual_ZNK6QImage22convertToFormat_helperENS_6FormatE6QFlagsIN2Qt1'
        '9ImageConversionFlagEE',
        format.value, flags.value,
    )
    return QImage._cuteOwning(address)

  @overload(int, int)
  def smoothScaled(self, w: int, h: int) -> QImage:
    """
    Calls Qt's 'QImage QImage::smoothScaled(int w, int h) const'.

    Qt's own words: https://doc.qt.io/qt-6/qimage.html#smoothScaled

    Parameters
    ----------

    w : int
      Passed on as it is.

    h : int
      Passed on as it is.

    Returns
    -------

    QImage
      A new cute QImage around the copy Qt gave back. Python owns it.

    Raises
    ------

    MemoryError
      The system has no room for what Qt asks for here: C++ would end the
      program.
    """
    #  QImage QImage::smoothScaled(int w, int h) const
    self._roomFor(max(w, 0) * max(h, 0), 4, 'QImage::smoothScaled')
    address = self.uglySide.call('ritual_ZNK6QImage12smoothScaledEii', w, h)
    return QImage._cuteOwning(address)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload(int, int)
  def setColor(self, i: int, c: int) -> None:
    """
    Calls Qt's 'void QImage::setColor(int i, QRgb c)'.

    Qt's own words: https://doc.qt.io/qt-6/qimage.html#setColor

    Parameters
    ----------

    i : int
      Passed on as it is.

    c : int
      Passed on as it is.
    """
    #  void QImage::setColor(int i, QRgb c)
    self.uglySide.call('ritual_ZN6QImage8setColorEij', i, c)

  @overload(int)
  def setColorCount(self, colorCount: int) -> None:
    """
    Calls Qt's 'void QImage::setColorCount(int a0)'.

    Qt's own words: https://doc.qt.io/qt-6/qimage.html#setColorCount

    Parameters
    ----------

    colorCount : int
      Passed on as it is.
    """
    #  void QImage::setColorCount(int a0)
    self.uglySide.call('ritual_ZN6QImage13setColorCountEi', colorCount)

  @overload(int, int, int)
  def setPixel(self, x: int, y: int, index_or_rgb: int) -> None:
    """
    Calls Qt's 'void QImage::setPixel(int x, int y, uint index_or_rgb)'.

    Qt's own words: https://doc.qt.io/qt-6/qimage.html#setPixel

    Parameters
    ----------

    x : int
      Passed on as it is.

    y : int
      Passed on as it is.

    index_or_rgb : int
      Passed on as it is.
    """
    #  void QImage::setPixel(int x, int y, uint index_or_rgb)
    self.uglySide.call('ritual_ZN6QImage8setPixelEiij', x, y, index_or_rgb)

  @overload(QPoint, int)
  def setPixel(self, pt: QPoint, index_or_rgb: int) -> None:
    """
    Calls Qt's 'void QImage::setPixel(const QPoint &pt, uint index_or_rgb)'.

    Qt's own words: https://doc.qt.io/qt-6/qimage.html#setPixel

    Parameters
    ----------

    pt : QPoint
      Passed on as a value: Qt reads the C++ QPoint, which stays Python's
      own.

    index_or_rgb : int
      Passed on as it is.
    """
    #  void QImage::setPixel(const QPoint &pt, uint index_or_rgb)
    self.uglySide.call(
        'ritual_ZN6QImage8setPixelERK6QPointj',
        self._valueOf(pt), index_or_rgb,
    )

  @overload(int, int, QColor)
  def setPixelColor(self, x: int, y: int, c: QColor) -> None:
    """
    Calls Qt's 'void QImage::setPixelColor(int x, int y, const QColor &c)'.

    Qt's own words: https://doc.qt.io/qt-6/qimage.html#setPixelColor

    Parameters
    ----------

    x : int
      Passed on as it is.

    y : int
      Passed on as it is.

    c : QColor
      Passed on as a value: Qt reads the C++ QColor, which stays Python's
      own.
    """
    #  void QImage::setPixelColor(int x, int y, const QColor &c)
    self.uglySide.call(
        'ritual_ZN6QImage13setPixelColorEiiRK6QColor',
        x, y, self._valueOf(c),
    )

  @overload(QPoint, QColor)
  def setPixelColor(self, pt: QPoint, c: QColor) -> None:
    """
    Calls Qt's 'void QImage::setPixelColor(const QPoint &pt, const QColor
    &c)'.

    Qt's own words: https://doc.qt.io/qt-6/qimage.html#setPixelColor

    Parameters
    ----------

    pt : QPoint
      Passed on as a value: Qt reads the C++ QPoint, which stays Python's
      own.

    c : QColor
      Passed on as a value: Qt reads the C++ QColor, which stays Python's
      own.
    """
    #  void QImage::setPixelColor(const QPoint &pt, const QColor &c)
    self.uglySide.call(
        'ritual_ZN6QImage13setPixelColorERK6QPointRK6QColor',
        self._valueOf(pt), self._valueOf(c),
    )

  @overload(QList['quint32'])
  def setColorTable(self, colors: QList['quint32']) -> None:
    """
    Calls Qt's 'void QImage::setColorTable(const QList<QRgb> &colors)'.

    Qt's own words: https://doc.qt.io/qt-6/qimage.html#setColorTable

    Parameters
    ----------

    colors : QList['quint32']
      Passed on as a list of Qt: Qt reads the C++ list, which stays Python's
      own. A list or tuple of Python is made into one first, and refused when
      an element does not fit.
    """
    #  void QImage::setColorTable(const QList<QRgb> &colors)
    self.uglySide.call(
        'ritual_ZN6QImage13setColorTableERK5QListIjE', self._valueOf(colors),
    )

  @overload(float)
  def setDevicePixelRatio(self, scaleFactor: float) -> None:
    """
    Calls Qt's 'void QImage::setDevicePixelRatio(qreal scaleFactor)'.

    Qt's own words: https://doc.qt.io/qt-6/qimage.html#setDevicePixelRatio

    Parameters
    ----------

    scaleFactor : float
      Passed on as it is.
    """
    #  void QImage::setDevicePixelRatio(qreal scaleFactor)
    self.uglySide.call(
        'ritual_ZN6QImage19setDevicePixelRatioEd', scaleFactor,
    )

  @overload(THIS)
  def setAlphaChannel(self, alphaChannel: QImage) -> None:
    """
    Calls Qt's 'void QImage::setAlphaChannel(const QImage &alphaChannel)'.

    Qt's own words: https://doc.qt.io/qt-6/qimage.html#setAlphaChannel

    Parameters
    ----------

    alphaChannel : QImage
      Passed on as a value: Qt reads the C++ QImage, which stays Python's
      own.
    """
    #  void QImage::setAlphaChannel(const QImage &alphaChannel)
    self.uglySide.call(
        'ritual_ZN6QImage15setAlphaChannelERKS_',
        self._valueOf(alphaChannel),
    )

  @overload(QColorSpace)
  def setColorSpace(self, colorSpace: QColorSpace) -> None:
    """
    Calls Qt's 'void QImage::setColorSpace(const QColorSpace &colorSpace)'.

    Qt's own words: https://doc.qt.io/qt-6/qimage.html#setColorSpace

    Parameters
    ----------

    colorSpace : QColorSpace
      Passed on as a value: Qt reads the C++ QColorSpace, which stays
      Python's own.
    """
    #  void QImage::setColorSpace(const QColorSpace &colorSpace)
    self.uglySide.call(
        'ritual_ZN6QImage13setColorSpaceERK11QColorSpace',
        self._valueOf(colorSpace),
    )

  @overload(int)
  def setDotsPerMeterX(self, x: int) -> None:
    """
    Calls Qt's 'void QImage::setDotsPerMeterX(int a0)'.

    Qt's own words: https://doc.qt.io/qt-6/qimage.html#setDotsPerMeterX

    Parameters
    ----------

    x : int
      Passed on as it is.
    """
    #  void QImage::setDotsPerMeterX(int a0)
    self.uglySide.call('ritual_ZN6QImage16setDotsPerMeterXEi', x)

  @overload(int)
  def setDotsPerMeterY(self, y: int) -> None:
    """
    Calls Qt's 'void QImage::setDotsPerMeterY(int a0)'.

    Qt's own words: https://doc.qt.io/qt-6/qimage.html#setDotsPerMeterY

    Parameters
    ----------

    y : int
      Passed on as it is.
    """
    #  void QImage::setDotsPerMeterY(int a0)
    self.uglySide.call('ritual_ZN6QImage16setDotsPerMeterYEi', y)

  @overload(QPoint)
  def setOffset(self, p: QPoint) -> None:
    """
    Calls Qt's 'void QImage::setOffset(const QPoint &a0)'.

    Qt's own words: https://doc.qt.io/qt-6/qimage.html#setOffset

    Parameters
    ----------

    p : QPoint
      Passed on as a value: Qt reads the C++ QPoint, which stays Python's
      own.
    """
    #  void QImage::setOffset(const QPoint &a0)
    self.uglySide.call(
        'ritual_ZN6QImage9setOffsetERK6QPoint', self._valueOf(p),
    )

  @overload(str, str)
  def setText(self, key: str, value: str) -> None:
    """
    Calls Qt's 'void QImage::setText(const QString &key, const QString
    &value)'.

    Qt's own words: https://doc.qt.io/qt-6/qimage.html#setText

    Parameters
    ----------

    key : str
      Passed on as it is: a QString is made of it for the call.

    value : str
      Passed on as it is: a QString is made of it for the call.
    """
    #  void QImage::setText(const QString &key, const QString &value)
    self.uglySide.call('ritual_ZN6QImage7setTextERK7QStringS2_', key, value)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __copy__(self) -> QImage:
    """
    Gives a new QImage made by Qt's copy constructor: a C++ QImage of its
    own, which Python owns, holding what this one holds.
    """
    return QImage(self)

  def __deepcopy__(self, memo: dict) -> QImage:
    """As '__copy__': C++ copies a QImage whole."""
    return QImage(self)

  @overload(THIS)
  def __eq__(self, i: QImage) -> bool:
    """
    Calls Qt's 'bool QImage::operator==(const QImage &a0) const'.

    Qt's own words: https://doc.qt.io/qt-6/qimage.html#operator==

    Parameters
    ----------

    i : QImage
      Passed on as a value: Qt reads the C++ QImage, which stays Python's
      own.
    """
    #  bool QImage::operator==(const QImage &a0) const
    return self.uglySide.call('ritual_ZNK6QImageeqERKS_', self._valueOf(i))

  @overload.fallback
  def __eq__(self, *args: object) -> object:
    """
    Tells Python that no function of this name takes what it was
    handed, with Python's own word for it. Python then asks the
    other side of the operator.
    """
    return NotImplemented

  @overload(THIS)
  def __ne__(self, i: QImage) -> bool:
    """
    Calls Qt's 'bool QImage::operator!=(const QImage &a0) const'.

    Qt's own words: https://doc.qt.io/qt-6/qimage.html#operator!=

    Parameters
    ----------

    i : QImage
      Passed on as a value: Qt reads the C++ QImage, which stays Python's
      own.
    """
    #  bool QImage::operator!=(const QImage &a0) const
    return self.uglySide.call('ritual_ZNK6QImageneERKS_', self._valueOf(i))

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
    Notes what was given, for Qt's 'QImage::QImage()', which is called at the
    first use.

    Qt's own words: https://doc.qt.io/qt-6/qimage.html#QImage
    """
    #  QImage::QImage()
    self._noteCreation(QImage, lambda: Rituals.callFrom(
        'QtGui', 'ritual_ZN6QImageC1Ev',
    ))

  @overload(QSize, Format)
  def __init__(self, size: QSize, format: Format) -> None:
    """
    Calls Qt's 'QImage::QImage(const QSize &size, Format format)' at once, as
    C++ does: Qt reads what it is handed as it is now.

    Qt's own words: https://doc.qt.io/qt-6/qimage.html#QImage

    Parameters
    ----------

    size : QSize
      Passed on as a value: Qt reads the C++ QSize, which stays Python's own.

    format : Format
      Passed on as its number.
    """
    #  QImage::QImage(const QSize &size, Format format)
    self._noteCreation(QImage, lambda: Rituals.callFrom(
        'QtGui', 'ritual_ZN6QImageC1ERK5QSizeNS_6FormatE',
        self._valueOf(size), format.value,
    ))
    self._getUglySide()

  @overload(int, int, Format)
  def __init__(self, width: int, height: int, format: Format) -> None:
    """
    Notes what was given, for Qt's 'QImage::QImage(int width, int height,
    Format format)', which is called at the first use.

    Qt's own words: https://doc.qt.io/qt-6/qimage.html#QImage

    Parameters
    ----------

    width : int
      Passed on as it is.

    height : int
      Passed on as it is.

    format : Format
      Passed on as its number.
    """
    #  QImage::QImage(int width, int height, Format format)
    self._noteCreation(QImage, lambda: Rituals.callFrom(
        'QtGui', 'ritual_ZN6QImageC1EiiNS_6FormatE',
        width, height, format.value,
    ))

  @overload(str)
  @overload(str, str)
  @overload(str, NoneType)
  @overload(os.PathLike)
  @overload(os.PathLike, str)
  @overload(os.PathLike, NoneType)
  def __init__(
      self,
      fileName: Union[str, os.PathLike],
      format: Optional[str] = None,
  ) -> None:
    """
    Notes what was given, for Qt's 'QImage::QImage(const QString &fileName,
    const char *format)', which is called at the first use.

    Qt's own words: https://doc.qt.io/qt-6/qimage.html#QImage

    Parameters
    ----------

    fileName : Union[str, os.PathLike]
      Passed on as its text: a QString is made of it for the call. A
      'pathlib.Path', or whatever else 'os.PathLike' stands for, is taken as
      well.

    format : Optional[str]
      Passed on as the bytes of the text. None is passed on as no text. May
      be left out, as in Qt: it is then None.
    """
    #  QImage::QImage(const QString &fileName, const char *format)
    fileName = os.fsdecode(fileName)
    self._noteCreation(QImage, lambda: Rituals.callFrom(
        'QtGui', 'ritual_ZN6QImageC1ERK7QStringPKc',
        fileName, self._bytesOf(format),
    ))

  @overload(THIS)
  def __init__(self, a0: QImage) -> None:
    """
    Calls Qt's 'QImage::QImage(const QImage &a0)' at once, as C++ does: Qt
    reads what it is handed as it is now.

    Qt's own words: https://doc.qt.io/qt-6/qimage.html#QImage

    Parameters
    ----------

    a0 : QImage
      Passed on as a value: Qt reads the C++ QImage, which stays Python's
      own.
    """
    #  QImage::QImage(const QImage &a0)
    self._noteCreation(QImage, lambda: Rituals.callFrom(
        'QtGui', 'ritual_ZN6QImageC1ERKS_', self._valueOf(a0),
    ))
    self._getUglySide()

  @overload(object, int, int, Format)
  @overload(object, int, int, Format, int)
  @overload(object, int, int, Format, NoneType)
  @overload(object, int, int, Format, int, object)
  @overload(object, int, int, Format, NoneType, object)
  def __init__(
      self,
      data: object,
      width: int,
      height: int,
      format: Format,
      cleanupFunction: Optional[int] = None,
      cleanupInfo: object = None,
  ) -> None:
    """
    Calls Qt's 'QImage::QImage(const uchar *data, int width, int height,
    Format format, QImageCleanupFunction cleanupFunction, void *cleanupInfo)'
    at once, as C++ does: Qt reads what it is handed as it is now.

    Qt's own words: https://doc.qt.io/qt-6/qimage.html#QImage

    Parameters
    ----------

    data : object
      Memory Qt reads: any object with the buffer protocol, as bytes, a
      bytearray, a memoryview or an array.array, of at least the height times
      the bytes of a line, the width times the bits of the format, rounded up
      to 4 bytes: Qt reads so many there without a look, and a smaller one is
      refused. Qt is handed where it begins. A list or tuple of numbers is
      made into numbers as C has them for the call. An int is taken as an
      address and passed on as it is, as in C++. None is taken, and makes a
      null picture.

    width : int
      Passed on as it is.

    height : int
      Passed on as it is.

    format : Format
      Passed on as its number.

    cleanupFunction : Optional[int]
      The address of a 'void (*)(void *)', which no cute class stands for, as
      a number: an int, passed on as it is. None is passed on as no address.
      May be left out, as in Qt: it is then None.

    cleanupInfo : object
      Memory Qt writes: a writable object with the buffer protocol, as a
      bytearray, a writable memoryview or an array.array, as large as Qt
      needs: Python cannot know how much Qt writes there. Qt is handed where
      it begins. An int is taken as an address and passed on as it is, and
      None as no address. May be left out, as in Qt: it is then None.

    Raises
    ------

    ValueError
      The memory holds fewer bytes than the picture takes, its lines times
      its height, which Qt reads there for as long as the picture is used.
    """
    #  QImage::QImage(const uchar *data, int width, int height, Format
    #      format, QImageCleanupFunction cleanupFunction, void *cleanupInfo)
    data = self._memoryOf(data, ctypes.c_ubyte, False)
    self._cuteBytesFit(data, width, height, 0, format)
    #  Qt hands an int back as it is and never reads there: any will do.
    cleanupInfo = (cleanupInfo, None) if isinstance(
        cleanupInfo, int) else self._memoryOf(cleanupInfo, None, True)
    self._noteCreation(QImage, lambda: self._cuteOver(
        'ritual_ZN6QImageC1EPKhiiNS_6FormatEPFvPvES3_',
        data, width, height, format.value, self._anAddress(cleanupFunction),
        cleanupInfo[0],
    ))
    self._getUglySide()

  @overload(object, int, int, int, Format)
  @overload(object, int, int, int, Format, int)
  @overload(object, int, int, int, Format, NoneType)
  @overload(object, int, int, int, Format, int, object)
  @overload(object, int, int, int, Format, NoneType, object)
  def __init__(
      self,
      data: object,
      width: int,
      height: int,
      bytesPerLine: int,
      format: Format,
      cleanupFunction: Optional[int] = None,
      cleanupInfo: object = None,
  ) -> None:
    """
    Calls Qt's 'QImage::QImage(const uchar *data, int width, int height,
    qsizetype bytesPerLine, Format format, QImageCleanupFunction
    cleanupFunction, void *cleanupInfo)' at once, as C++ does: Qt reads what
    it is handed as it is now.

    Qt's own words: https://doc.qt.io/qt-6/qimage.html#QImage

    Parameters
    ----------

    data : object
      Memory Qt reads: any object with the buffer protocol, as bytes, a
      bytearray, a memoryview or an array.array, of at least the height times
      'bytesPerLine', or, for 'bytesPerLine' of 0 or less, the height times
      the width times the bits of the format, rounded up to 4 bytes: Qt reads
      so many there without a look, and a smaller one is refused. Qt is
      handed where it begins. A list or tuple of numbers is made into numbers
      as C has them for the call. An int is taken as an address and passed on
      as it is, as in C++. None is taken, and makes a null picture.

    width : int
      Passed on as it is.

    height : int
      Passed on as it is.

    bytesPerLine : int
      Passed on as it is.

    format : Format
      Passed on as its number.

    cleanupFunction : Optional[int]
      The address of a 'void (*)(void *)', which no cute class stands for, as
      a number: an int, passed on as it is. None is passed on as no address.
      May be left out, as in Qt: it is then None.

    cleanupInfo : object
      Memory Qt writes: a writable object with the buffer protocol, as a
      bytearray, a writable memoryview or an array.array, as large as Qt
      needs: Python cannot know how much Qt writes there. Qt is handed where
      it begins. An int is taken as an address and passed on as it is, and
      None as no address. May be left out, as in Qt: it is then None.

    Raises
    ------

    ValueError
      The memory holds fewer bytes than the picture takes, its lines times
      its height, which Qt reads there for as long as the picture is used.
    """
    #  QImage::QImage(const uchar *data, int width, int height, qsizetype
    #      bytesPerLine, Format format, QImageCleanupFunction
    #      cleanupFunction, void *cleanupInfo)
    data = self._memoryOf(data, ctypes.c_ubyte, False)
    self._cuteBytesFit(data, width, height, bytesPerLine, format)
    #  Qt hands an int back as it is and never reads there: any will do.
    cleanupInfo = (cleanupInfo, None) if isinstance(
        cleanupInfo, int) else self._memoryOf(cleanupInfo, None, True)
    self._noteCreation(QImage, lambda: self._cuteOver(
        'ritual_ZN6QImageC1EPKhiixNS_6FormatEPFvPvES3_',
        data, width, height, bytesPerLine, format.value,
        self._anAddress(cleanupFunction),
        cleanupInfo[0],
    ))
    self._getUglySide()

  @overload(list)
  @overload(tuple)
  @overload(ctypes.Array)
  @overload(NoneType)
  def __init__(
      self, xpm: Union[list, tuple, ctypes.Array, None]) -> None:
    """
    Calls Qt's 'QImage::QImage(const char *const *xpm)' at once, as C++ does:
    Qt reads what it is handed as it is now.

    Qt's own words: https://doc.qt.io/qt-6/qimage.html#QImage

    Parameters
    ----------

    xpm : Union[list, tuple, ctypes.Array, None]
      The lines of a picture of XPM, each a str or bytes, passed on as the
      addresses of the texts, each ending in a zero byte; or an array of
      'ctypes.c_char_p', which is those addresses. None is passed on as no
      address. Bytes are the name of a file, as a str is: see the form that
      takes one.

    Raises
    ------

    ValueError
      The list holds fewer lines than its first line says, its colors and
      rows after it, which Qt reads, or no line at all.
    """
    #  QImage::QImage(const char *const *xpm)
    QImage._cuteXpmFits(xpm)
    xpm = self._memoryOf(xpm, ctypes.c_char_p, False)
    self._noteCreation(QImage, lambda: Rituals.callFrom(
        'QtGui', 'ritual_ZN6QImageC1EPKPKc', xpm[0],
    ))
    self._getUglySide()

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  DOMAIN SPECIFIC  # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @staticmethod
  def _cuteBytesFit(
      given: Tuple[Optional[int], Any],
      width: int,
      height: int,
      bytesPerLine: int,
      format: QImage.Format,
  ) -> None:
    """
    Looks whether memory a picture is made over holds the bytes Qt reads
    there, as Qt counts them in 'QImageData::create': each line holds
    'bytesPerLine' bytes, or, for 0 or less, the width times the bits of
    the format rounded up to 4 bytes. A picture Qt makes null itself, of
    no memory, width, height or format, or of more than its counts hold,
    reads nothing.

    Parameters
    ----------

    given : Tuple[Optional[int], Any]
      What '_memoryOf' gave for the memory.

    width : int
      The width of the picture.

    height : int
      The height of the picture.

    bytesPerLine : int
      The bytes of a line, or 0 or less for Qt's own count.

    format : QImage.Format
      The format of the picture.

    Raises
    ------

    ValueError
      The memory holds fewer bytes than the picture takes.
    """
    if min(width, height) <= 0:
      return
    depth = QImage.toPixelFormat(format).bitsPerPixel()
    if depth <= 0 or width > (2 ** 31 - 32) // depth:
      return
    line = (width * depth + 31) // 32 * 4
    if bytesPerLine > 0:
      if bytesPerLine < (width * depth + 7) // 8:
        return
      line = bytesPerLine
    if line * height >= 2 ** 63:
      return
    CuteMixin._memoryHolds(
        given, line * height, 1, 'QImage::QImage', True)

  @staticmethod
  def _cuteXpmFits(xpm: Any) -> None:
    """
    Looks whether a picture of XPM, a list of its lines, has as many lines
    as its first line says: Qt reads the colors and the rows after it
    without a look, where a file of it would end. The first line is read as
    Qt reads it, four numbers: the width, the height, the number of colors
    and the letters of a color. Where Qt finds them not right, it reads no
    more lines. None is left alone.

    Parameters
    ----------

    xpm : Any
      What the picture is made of.

    Raises
    ------

    TypeError
      An array of ctypes holds something else than addresses of texts.

    ValueError
      The list holds fewer lines than its first line says, or none.
    """
    import re
    if xpm is None:
      return
    if isinstance(xpm, ctypes.Array) and xpm._type_ is not ctypes.c_char_p:
      infoSpec = """The lines of a picture of XPM are an array of
      'ctypes.c_char_p', and not of '%s'."""
      info = infoSpec % xpm._type_.__name__
      raise TypeError(' '.join(info.split()))
    lines, need = len(xpm), 1
    first = xpm[0] if lines else ''
    if isinstance(first, bytes):
      first = first.decode('latin-1')
    found = re.match(r'\s*([-+]?\d+)' * 4, str(first))
    if found is not None:
      width, height, colors, letters = map(int, found.groups())
      if 0 < width <= 32767 and 0 < height <= 32767 and (
          0 < colors <= 64 ** 4 and 0 < letters <= 15):
        need = 1 + colors + height
    if lines >= need:
      return
    infoSpec = """A picture of XPM was handed over with %d lines, and Qt
    reads %d: its first line, and after it as many colors and rows as that
    line says, without a look."""
    raise ValueError(' '.join((infoSpec % (lines, need)).split()))


  @staticmethod
  def _cutePixels() -> tuple:
    """
    Gives what keeps the memory of Python the pictures of a program are read
    from, made once and kept by the module, as C++ holds only addresses: the
    memory, by a number of its own; the function of C that lets go of the
    memory of a number; the address of the function Qt is handed, which calls
    that one while Python runs; and the numbers to come.
    """
    import atexit
    import itertools
    state = globals().get('__kept_pixels__', None)
    if state is None:
      kept = dict()

      def drop(held: int) -> None:
        """Lets go of the memory no picture is read from any more."""
        kept.pop(held, None)

      state = (
          kept, ctypes.CFUNCTYPE(None, ctypes.c_void_p)(drop),
          Rituals.callFrom('QtGui', 'ritual_cute_image_cleanup'),
          itertools.count(1),
      )
      #  Of two threads asking at once, the second takes what the first
      #  made.
      state = globals().setdefault('__kept_pixels__', state)
      Rituals.callFrom(
          'QtGui', 'ritual_cute_image_set_drop',
          ctypes.cast(state[1], ctypes.c_void_p).value)
      atexit.register(QImage._cutePixelsEnd, kept)
    return state

  @staticmethod
  def _cutePixelsEnd(kept: dict) -> None:
    """
    Python is ending: from here on C++ calls no function of it as a picture
    goes, as one in Qt's QPixmapCache does after Python is gone. The memory
    still kept stays where it is until the program is over, as a picture may
    be drawn until then.
    """
    Rituals.callFrom('QtGui', 'ritual_cute_image_set_drop', None)
    ctypes.pythonapi.Py_IncRef(ctypes.py_object(kept))

  @staticmethod
  def _dropPixels(held: int) -> None:
    """Lets go of the pixels a view held; see '_pixelsView'."""
    Rituals.callFrom('QtGui', 'ritual_cute_image_drop_pixels', held)

  def _pixelsView(self, writing: bool) -> memoryview:
    """
    Gives the bytes of the pixels, for 'bits' and its likes. The view holds
    them: Qt's own are shared with it, and go with the last of the images and
    the views over them; memory of Python is held itself. Written by hand on
    2026-12-22 (the ledger's P221).

    Parameters
    ----------

    writing : bool
      Whether they are written into: the image gets pixels of its own first,
      where it shares them.
    """
    held = self.uglySide.call('ritual_cute_image_share_pixels', writing)
    address = self.uglySide.call('ritual_ZNK6QImage9constBitsEv')
    size = QImage.sizeInBytes(self)
    if not address or not size:
      return memoryview(bytearray())
    pixels = (ctypes.c_ubyte * size).from_address(address)
    if held is None:
      number = self.uglySide.call('ritual_cute_image_memory_number')
      pixels.held = self, QImage._cutePixels()[0].get(number, None)
    else:
      Rituals.noteFinalizer(QImage._dropPixels)
      weakref.finalize(pixels, QImage._dropPixels, held).atexit = False
    view = memoryview(pixels).cast('B')
    return view if writing else view.toreadonly()

  @staticmethod
  def _cuteOver(ritual: str, data: tuple, *args: object) -> Optional[int]:
    """
    Has a ritual make the C++ QImage over memory, for the two forms of
    '__init__' taking some. Every copy C++ makes of the QImage, and a QPixmap
    or QVariant of it, reads that very memory, and may live longer than the
    cute QImage. So memory of Python is kept by the module until Qt calls the
    cleanup function it is handed here, as the last of them is gone. A
    program naming a cleanup function of its own keeps the memory itself, as
    does one handing over an address.

    Parameters
    ----------

    ritual : str
      The ritual of the constructor.

    data : tuple
      What '_memoryOf' gave: where the memory begins, and what keeps it.

    args : object
      What the ritual takes after the memory, the cleanup function and what
      it is called with the last two.

    Returns
    -------

    Optional[int]
      The address of the C++ QImage.
    """
    address, memory = data
    if memory is None or args[-2]:
      return Rituals.callFrom('QtGui', ritual, address, *args)
    kept, _, cleanup, numbers = QImage._cutePixels()
    held = next(numbers)
    kept[held] = memory
    isNull = True
    try:
      image = Rituals.callFrom(
          'QtGui', ritual, address, *args[:-2], cleanup, held)
      isNull = Rituals.callFrom('QtGui', 'ritual_ZNK6QImage6isNullEv', image)
    finally:
      if isNull:
        #  Qt made no picture of it, as with a width of 0, and never calls
        #  the cleanup function.
        kept.pop(held, None)
    return image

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
  def swap(self, other: QImage) -> None:
    """
    Calls Qt's 'void QImage::swap(QImage &other)'.

    Qt's own words: https://doc.qt.io/qt-6/qimage.html#swap

    Parameters
    ----------

    other : QImage
      Passed on as the address of its C++ object, which Qt reads and may
      change: the change is seen in the object.

    Raises
    ------

    RuntimeError
      A QPainter is at work on one of the two. C++ ends the program at the
      painter's next line once the other one is gone.
    """
    #  void QImage::swap(QImage &other)
    self._refusePainted('swap')
    other._refusePainted('swap')
    self.uglySide.call('ritual_ZN6QImage4swapERS_', self._valueOf(other))

  def detach(self) -> None:
    """
    Calls Qt's 'void QImage::detach()'.

    Qt's own words: https://doc.qt.io/qt-6/qimage.html#detach
    """
    #  void QImage::detach()
    self.uglySide.call('ritual_ZN6QImage6detachEv')

  @overload(Format)
  def reinterpretAsFormat(self, f: Format) -> bool:
    """
    Calls Qt's 'bool QImage::reinterpretAsFormat(Format f)'.

    Qt's own words: https://doc.qt.io/qt-6/qimage.html#reinterpretAsFormat

    Parameters
    ----------

    f : Format
      Passed on as its number.
    """
    #  bool QImage::reinterpretAsFormat(Format f)
    return self.uglySide.call(
        'ritual_ZN6QImage19reinterpretAsFormatENS_6FormatE', f.value,
    )

  @overload(Format)
  @overload(Format, Qt.ImageConversionFlags)
  def convertTo(
      self,
      f: Format,
      flags: Qt.ImageConversionFlags = Qt.ImageConversionFlags.AutoColor,
  ) -> None:
    """
    Calls Qt's 'void QImage::convertTo(Format f, Qt::ImageConversionFlags
    flags)'.

    Qt's own words: https://doc.qt.io/qt-6/qimage.html#convertTo

    Parameters
    ----------

    f : Format
      Passed on as its number.

    flags : Qt.ImageConversionFlags
      Passed on as its number. May be left out, as in Qt: it is then
      Qt.ImageConversionFlags.AutoColor.

    Raises
    ------

    RuntimeError
      A QPainter is at work on this picture and the format is another one,
      in which C++ ends the program or the painter goes on in wrong colors.
    """
    #  void QImage::convertTo(Format f, Qt::ImageConversionFlags flags)
    if f is not QImage.format(self):
      self._refusePainted('convertTo')
    self.uglySide.call(
        'ritual_ZN6QImage9convertToENS_6FormatE6QFlagsIN2Qt19ImageConversio'
        'nFlagEE',
        f.value, flags.value,
    )

  @overload(int)
  def fill(self, pixel: int) -> None:
    """
    Calls Qt's 'void QImage::fill(uint pixel)'.

    Qt's own words: https://doc.qt.io/qt-6/qimage.html#fill

    Parameters
    ----------

    pixel : int
      Passed on as it is.
    """
    #  void QImage::fill(uint pixel)
    self.uglySide.call('ritual_ZN6QImage4fillEj', pixel)

  @overload(QColor)
  def fill(self, color: QColor) -> None:
    """
    Calls Qt's 'void QImage::fill(const QColor &color)'.

    Qt's own words: https://doc.qt.io/qt-6/qimage.html#fill

    Parameters
    ----------

    color : QColor
      Passed on as a value: Qt reads the C++ QColor, which stays Python's
      own.
    """
    #  void QImage::fill(const QColor &color)
    self.uglySide.call(
        'ritual_ZN6QImage4fillERK6QColor', self._valueOf(color),
    )

  @overload(Qt.GlobalColor)
  def fill(self, color: Qt.GlobalColor) -> None:
    """
    Calls Qt's 'void QImage::fill(Qt::GlobalColor color)'.

    Qt's own words: https://doc.qt.io/qt-6/qimage.html#fill

    Parameters
    ----------

    color : Qt.GlobalColor
      Passed on as its number.
    """
    #  void QImage::fill(Qt::GlobalColor color)
    self.uglySide.call(
        'ritual_ZN6QImage4fillEN2Qt11GlobalColorE', color.value,
    )

  @overload()
  @overload(bool)
  @overload(bool, bool)
  def mirror(
      self,
      horizontally: bool = False,
      vertically: bool = True,
  ) -> None:
    """
    Calls Qt's 'void QImage::mirror(bool horizontally, bool vertically)'.

    Qt's own words: https://doc.qt.io/qt-6/qimage.html#mirror

    Parameters
    ----------

    horizontally : bool
      Passed on as it is. May be left out, as in Qt: it is then False.

    vertically : bool
      Passed on as it is. May be left out, as in Qt: it is then True.
    """
    #  void QImage::mirror(bool horizontally, bool vertically)
    self.uglySide.call(
        'ritual_ZN6QImage6mirrorEbb', horizontally, vertically,
    )

  @overload()
  @overload(Qt.Orientations)
  def flip(self, orient: Qt.Orientations = Qt.Orientations.Vertical) -> None:
    """
    Calls Qt's 'void QImage::flip(Qt::Orientations orient)'.

    Qt's own words: https://doc.qt.io/qt-6/qimage.html#flip

    Parameters
    ----------

    orient : Qt.Orientations
      Passed on as its number. May be left out, as in Qt: it is then
      Qt.Orientations.Vertical.
    """
    #  void QImage::flip(Qt::Orientations orient)
    self.uglySide.call(
        'ritual_ZN6QImage4flipE6QFlagsIN2Qt11OrientationEE', orient.value,
    )

  def rgbSwap(self) -> None:
    """
    Calls Qt's 'void QImage::rgbSwap()'.

    Qt's own words: https://doc.qt.io/qt-6/qimage.html#rgbSwap
    """
    #  void QImage::rgbSwap()
    self.uglySide.call('ritual_ZN6QImage7rgbSwapEv')

  @overload()
  @overload(InvertMode)
  def invertPixels(self, mode: InvertMode = InvertMode.InvertRgb) -> None:
    """
    Calls Qt's 'void QImage::invertPixels(InvertMode a0)'.

    Qt's own words: https://doc.qt.io/qt-6/qimage.html#invertPixels

    Parameters
    ----------

    mode : InvertMode
      Passed on as its number. May be left out, as in Qt: it is then
      InvertMode.InvertRgb.

    Raises
    ------

    RuntimeError
      A QPainter is at work on this image, and Qt inverts the pixels of its
      format by way of another one; see '__inverting_formats__'. C++ ends the
      program at the painter's next line then.
    """
    #  void QImage::invertPixels(InvertMode a0)
    if QImage.format(self).name in self.__inverting_formats__:
      self._refusePainted('invertPixels')
    self.uglySide.call(
        'ritual_ZN6QImage12invertPixelsENS_10InvertModeE', mode.value,
    )

  @overload(QColorSpace)
  def convertToColorSpace(self, colorSpace: QColorSpace) -> None:
    """
    Calls Qt's 'void QImage::convertToColorSpace(const QColorSpace
    &colorSpace)'.

    Qt's own words: https://doc.qt.io/qt-6/qimage.html#convertToColorSpace

    Parameters
    ----------

    colorSpace : QColorSpace
      Passed on as a value: Qt reads the C++ QColorSpace, which stays
      Python's own.

    Raises
    ------

    RuntimeError
      A QPainter is at work on this image, and Qt changes the colors of its
      format by way of another one; see '__moving_formats__'. C++ ends the
      program at the painter's next line then.
    """
    #  void QImage::convertToColorSpace(const QColorSpace &colorSpace)
    self._refuseRecolored(
        'convertToColorSpace', self.convertedToColorSpace, colorSpace)
    self.uglySide.call(
        'ritual_ZN6QImage19convertToColorSpaceERK11QColorSpace',
        self._valueOf(colorSpace),
    )

  @overload(QColorSpace, Format)
  @overload(QColorSpace, Format, Qt.ImageConversionFlags)
  def convertToColorSpace(
      self,
      colorSpace: QColorSpace,
      format: Format,
      flags: Qt.ImageConversionFlags = Qt.ImageConversionFlags.AutoColor,
  ) -> None:
    """
    Calls Qt's 'void QImage::convertToColorSpace(const QColorSpace
    &colorSpace, QImage::Format format, Qt::ImageConversionFlags flags)'.

    Qt's own words: https://doc.qt.io/qt-6/qimage.html#convertToColorSpace

    Parameters
    ----------

    colorSpace : QColorSpace
      Passed on as a value: Qt reads the C++ QColorSpace, which stays
      Python's own.

    format : Format
      Passed on as its number.

    flags : Qt.ImageConversionFlags
      Passed on as its number. May be left out, as in Qt: it is then
      Qt.ImageConversionFlags.AutoColor.

    Raises
    ------

    RuntimeError
      A QPainter is at work on this image. C++ ends the program at the
      painter's next line then.

    ValueError
      'format' is 'NImageFormats', which says how many there are.
    """
    #  void QImage::convertToColorSpace(const QColorSpace &colorSpace,
    #      QImage::Format format, Qt::ImageConversionFlags flags)
    self._refuseCount(format)
    self._refusePainted('convertToColorSpace')
    self.uglySide.call(
        'ritual_ZN6QImage19convertToColorSpaceERK11QColorSpaceNS_6FormatE6Q'
        'FlagsIN2Qt19ImageConversionFlagEE',
        self._valueOf(colorSpace), format.value, flags.value,
    )

  @overload(QColorTransform)
  def applyColorTransform(self, transform: QColorTransform) -> None:
    """
    Calls Qt's 'void QImage::applyColorTransform(const QColorTransform
    &transform)'.

    Qt's own words: https://doc.qt.io/qt-6/qimage.html#applyColorTransform

    Parameters
    ----------

    transform : QColorTransform
      Passed on as a value: Qt reads the C++ QColorTransform, which stays
      Python's own.

    Raises
    ------

    RuntimeError
      A QPainter is at work on this image, and Qt changes the colors of its
      format by way of another one; see '__moving_formats__'. C++ ends the
      program at the painter's next line then.
    """
    #  void QImage::applyColorTransform(const QColorTransform &transform)
    self._refuseRecolored(
        'applyColorTransform', self.colorTransformed, transform)
    self.uglySide.call(
        'ritual_ZN6QImage19applyColorTransformERK15QColorTransform',
        self._valueOf(transform),
    )

  @overload(QColorTransform, Format)
  @overload(QColorTransform, Format, Qt.ImageConversionFlags)
  def applyColorTransform(
      self,
      transform: QColorTransform,
      format: Format,
      flags: Qt.ImageConversionFlags = Qt.ImageConversionFlags.AutoColor,
  ) -> None:
    """
    Calls Qt's 'void QImage::applyColorTransform(const QColorTransform
    &transform, QImage::Format format, Qt::ImageConversionFlags flags)'.

    Qt's own words: https://doc.qt.io/qt-6/qimage.html#applyColorTransform

    Parameters
    ----------

    transform : QColorTransform
      Passed on as a value: Qt reads the C++ QColorTransform, which stays
      Python's own.

    format : Format
      Passed on as its number.

    flags : Qt.ImageConversionFlags
      Passed on as its number. May be left out, as in Qt: it is then
      Qt.ImageConversionFlags.AutoColor.

    Raises
    ------

    RuntimeError
      A QPainter is at work on this image. C++ ends the program at the
      painter's next line then.

    ValueError
      'format' is 'NImageFormats', which says how many there are.
    """
    #  void QImage::applyColorTransform(const QColorTransform &transform,
    #      QImage::Format format, Qt::ImageConversionFlags flags)
    self._refuseCount(format)
    self._refusePainted('applyColorTransform')
    self.uglySide.call(
        'ritual_ZN6QImage19applyColorTransformERK15QColorTransformNS_6Forma'
        'tE6QFlagsIN2Qt19ImageConversionFlagEE',
        self._valueOf(transform), format.value, flags.value,
    )

  def _refuseRecolored(self, name: str, change: Any, how: Any) -> None:
    """
    Refuses a change of the colors where a QPainter is at work on this image
    and Qt does not make the change in the memory that is there: in one of
    '__moving_formats__', or where the colors asked for need another format,
    as a gray QColorSpace for an image with colors. Written by hand, for
    'convertToColorSpace' and 'applyColorTransform'.

    Parameters
    ----------

    name : str
      The name of the function called.

    change : Any
      The function giving a changed copy.

    how : Any
      What that one is handed.

    Raises
    ------

    RuntimeError
      It is so.
    """
    if not QImage.paintingActive(self):
      return
    changed = change(how)
    if changed.isNull():
      #  Qt changes nothing.
      return
    form = QImage.format(self)
    if form.name in self.__moving_formats__ or (
        changed.format() is not form):
      self._refusePainted(name)

  @overload(QIODevice, str)
  @overload(QIODevice, NoneType)
  @overload(NoneType, str)
  @overload(NoneType, NoneType)
  def load(self, device: Optional[QIODevice], format: Optional[str]) -> bool:
    """
    Calls Qt's 'bool QImage::load(QIODevice *device, const char *format)'.

    Qt's own words: https://doc.qt.io/qt-6/qimage.html#load

    Parameters
    ----------

    device : Optional[QIODevice]
      Passed on as the address of its C++ object, which Qt reads for the call
      alone: it stays Python's own. None is passed on as no object.

    format : Optional[str]
      Passed on as the bytes of the text. None is passed on as no text.

    Raises
    ------

    RuntimeError
      A QPainter is at work on this image. C++ ends the program at the
      painter's next line then.
    """
    #  bool QImage::load(QIODevice *device, const char *format)
    self._refusePainted('load')
    return self.uglySide.call(
        'ritual_ZN6QImage4loadEP9QIODevicePKc',
        self._lentAddressOf(device), self._bytesOf(format),
    )

  @overload(str)
  @overload(str, str)
  @overload(str, NoneType)
  def load(self, fileName: str, format: Optional[str] = None) -> bool:
    """
    Calls Qt's 'bool QImage::load(const QString &fileName, const char
    *format)'.

    Qt's own words: https://doc.qt.io/qt-6/qimage.html#load

    Parameters
    ----------

    fileName : str
      Passed on as it is: a QString is made of it for the call.

    format : Optional[str]
      Passed on as the bytes of the text. None is passed on as no text. May
      be left out, as in Qt: it is then None.

    Raises
    ------

    RuntimeError
      A QPainter is at work on this image. C++ ends the program at the
      painter's next line then.
    """
    #  bool QImage::load(const QString &fileName, const char *format)
    self._refusePainted('load')
    return self.uglySide.call(
        'ritual_ZN6QImage4loadERK7QStringPKc',
        fileName, self._bytesOf(format),
    )

  @overload(QByteArrayView)
  @overload(QByteArrayView, str)
  @overload(QByteArrayView, NoneType)
  def loadFromData(
      self,
      data: QByteArrayView,
      format: Optional[str] = None,
  ) -> bool:
    """
    Calls Qt's 'bool QImage::loadFromData(QByteArrayView data, const char
    *format)'.

    Qt's own words: https://doc.qt.io/qt-6/qimage.html#loadFromData

    Parameters
    ----------

    data : QByteArrayView
      Passed on as a value: Qt reads the C++ QByteArrayView, which stays
      Python's own.

    format : Optional[str]
      Passed on as the bytes of the text. None is passed on as no text. May
      be left out, as in Qt: it is then None.

    Raises
    ------

    RuntimeError
      A QPainter is at work on this image. C++ ends the program at the
      painter's next line then.
    """
    #  bool QImage::loadFromData(QByteArrayView data, const char *format)
    self._refusePainted('loadFromData')
    return self.uglySide.call(
        'ritual_ZN6QImage12loadFromDataE14QByteArrayViewPKc',
        self._valueOf(data), self._bytesOf(format),
    )

  @overload(QByteArray)
  @overload(QByteArray, str)
  @overload(QByteArray, NoneType)
  def loadFromData(
      self,
      data: QByteArray,
      format: Optional[str] = None,
  ) -> bool:
    """
    Calls Qt's 'bool QImage::loadFromData(const QByteArray &data, const char
    *format)'.

    Qt's own words: https://doc.qt.io/qt-6/qimage.html#loadFromData

    Parameters
    ----------

    data : QByteArray
      Passed on as a value: Qt reads the C++ QByteArray, which stays Python's
      own.

    format : Optional[str]
      Passed on as the bytes of the text. None is passed on as no text. May
      be left out, as in Qt: it is then None.

    Raises
    ------

    RuntimeError
      A QPainter is at work on this image. C++ ends the program at the
      painter's next line then.
    """
    #  bool QImage::loadFromData(const QByteArray &data, const char *format)
    self._refusePainted('loadFromData')
    return self.uglySide.call(
        'ritual_ZN6QImage12loadFromDataERK10QByteArrayPKc',
        self._valueOf(data), self._bytesOf(format),
    )

  @overload(object, int)
  @overload(object, int, str)
  @overload(object, int, NoneType)
  def loadFromData(
      self,
      buf: object,
      len: int,
      format: Optional[str] = None,
  ) -> bool:
    """
    Calls Qt's 'bool QImage::loadFromData(const uchar *buf, int len, const
    char *format)'.

    Qt's own words: https://doc.qt.io/qt-6/qimage.html#loadFromData

    Parameters
    ----------

    buf : object
      Memory Qt reads: any object with the buffer protocol, as bytes, a
      bytearray, a memoryview or an array.array, of at least 'len' bytes: Qt
      reads so many there without a look, and a smaller one is refused. Qt is
      handed where it begins. A list or tuple of numbers is made into numbers
      as C has them for the call. An int is taken as an address and passed on
      as it is, as in C++. None is refused.

    len : int
      Passed on as it is.

    format : Optional[str]
      Passed on as the bytes of the text. None is passed on as no text. May
      be left out, as in Qt: it is then None.

    Raises
    ------

    RuntimeError
      A QPainter is at work on this image. C++ ends the program at the
      painter's next line then.

    ValueError
      The length is below 0, or the memory holds fewer bytes than it says, or
      None is given with a length above 0.
    """
    #  bool QImage::loadFromData(const uchar *buf, int len, const char
    #      *format)
    self._refusePainted('loadFromData')
    buf = self._memoryOf(buf, ctypes.c_ubyte, False)
    if len < 0:
      infoSpec = """A length of %d is below 0, and Qt's
      'QImage::loadFromData' reads past the memory then."""
      raise ValueError(' '.join((infoSpec % len).split()))
    self._memoryHolds(buf, len, 1, 'QImage::loadFromData')
    return self.uglySide.call(
        'ritual_ZN6QImage12loadFromDataEPKhiPKc',
        buf[0], len, self._bytesOf(format),
    )

  @overload(bool, bool)
  def mirrored_inplace(self, horizontal: bool, vertical: bool) -> None:
    """
    Calls Qt's 'void QImage::mirrored_inplace(bool horizontal, bool
    vertical)'.

    Qt's own words: https://doc.qt.io/qt-6/qimage.html#mirrored_inplace

    Parameters
    ----------

    horizontal : bool
      Passed on as it is.

    vertical : bool
      Passed on as it is.
    """
    #  void QImage::mirrored_inplace(bool horizontal, bool vertical)
    self.uglySide.call(
        'ritual_ZN6QImage16mirrored_inplaceEbb', horizontal, vertical,
    )

  def rgbSwapped_inplace(self) -> None:
    """
    Calls Qt's 'void QImage::rgbSwapped_inplace()'.

    Qt's own words: https://doc.qt.io/qt-6/qimage.html#rgbSwapped_inplace
    """
    #  void QImage::rgbSwapped_inplace()
    self.uglySide.call('ritual_ZN6QImage18rgbSwapped_inplaceEv')

  @overload(Format, Qt.ImageConversionFlags)
  def convertToFormat_inplace(
      self,
      format: Format,
      flags: Qt.ImageConversionFlags,
  ) -> bool:
    """
    Calls Qt's 'bool QImage::convertToFormat_inplace(Format format,
    Qt::ImageConversionFlags flags)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qimage.html#convertToFormat_inplace

    Parameters
    ----------

    format : Format
      Passed on as its number.

    flags : Qt.ImageConversionFlags
      Passed on as its number.

    Raises
    ------

    RuntimeError
      A QPainter is at work on this picture and the format is another one,
      in which C++ ends the program or the painter goes on in wrong colors.

    ValueError
      'format' is 'NImageFormats', which says how many there are.
    """
    #  bool QImage::convertToFormat_inplace(Format format,
    #      Qt::ImageConversionFlags flags)
    self._refuseCount(format)
    if format is not QImage.format(self):
      self._refusePainted('convertToFormat_inplace')
    return self.uglySide.call(
        'ritual_ZN6QImage23convertToFormat_inplaceENS_6FormatE6QFlagsIN2Qt1'
        '9ImageConversionFlagEE',
        format.value, flags.value,
    )

  @overload()
  @overload(bool)
  def detachMetadata(self, invalidateCache: bool = False) -> None:
    """
    Calls Qt's 'void QImage::detachMetadata(bool invalidateCache)'.

    Qt's own words: https://doc.qt.io/qt-6/qimage.html#detachMetadata

    Parameters
    ----------

    invalidateCache : bool
      Passed on as it is. May be left out, as in Qt: it is then False.
    """
    #  void QImage::detachMetadata(bool invalidateCache)
    self.uglySide.call('ritual_ZN6QImage14detachMetadataEb', invalidateCache)

  @staticmethod
  def data_ptr(*__, **_) -> Never:
    """
    Qt's 'DataPtr &QImage::data_ptr()': Qt marks it internal; it gives the
    image's own 'QImageData *', the inside of the class. QImageData is
    declared in Qt's private header 'qimage_p.h' alone, outside Qt's public
    API, which cutienator binds alone since 2026-12-08, so no cute class
    stands for it. What C++ reads it for, Python has by Qt's public
    functions: 'isDetached()' and 'detach()' tell of and end the sharing of
    the data, 'cacheKey()' names the data, and 'bits()' and 'constBits()'
    give the pixels. So it stays a stub, as the ledger's ruling (b) on Qt's
    pointers to their own data has it. The road: the address of the data
    given as a number, which tells whether two images share their data, as
    QUrl.data_ptr gives it since 2026-12-12, read where RitualGenerator's
    ritual 'ritual_ZN6QImage8data_ptrEv' gives the pointer is; or a cute
    class of QImageData, which needs an exception for Qt's private header
    'qimage_p.h', as the one Signal/Slot has.
    """
    raise NotImplementedError(
        "'QImage.data_ptr' has no cute function. Qt's 'DataPtr "
        "&QImage::data_ptr()', which Qt marks internal: gives the image's "
        "own 'QImageData *', the inside of the class. QImageData is "
        "declared in Qt's private header 'qimage_p.h' alone, outside Qt's "
        "public API, which cutienator binds alone since 2026-12-08, so no "
        "cute class stands for it. What C++ reads it for, Python has by "
        "Qt's public functions: 'isDetached()' and 'detach()' tell of and "
        "end the sharing of the data, 'cacheKey()' names the data, and "
        "'bits()' and 'constBits()' give the pixels. So it stays a stub, as "
        "the ledger's ruling (b) on Qt's pointers to their own data has it. "
        "The road: the address of the data given as a number, which tells "
        "whether two images share their data, as QUrl.data_ptr gives it "
        "since 2026-12-12, read where RitualGenerator's ritual "
        "'ritual_ZN6QImage8data_ptrEv' gives the pointer is; or a cute "
        "class of QImageData, which needs an exception for Qt's private "
        "header 'qimage_p.h', as the one Signal/Slot has.")


#  Qt's 'QList<QImage *>': the list of QImage, which 'QList[QImage]' gives.
#  It is made here, so that there is one as soon as there can be a QImage.
QList.createSpecialization(
    QImage, 'address',
    make='ritual_list_make_QImage_ptr',
    add='ritual_list_add_QImage_ptr',
    size='ritual_list_size_QImage_ptr',
    at='ritual_list_at_QImage_ptr',
    drop='ritual_list_drop_QImage_ptr',
)
