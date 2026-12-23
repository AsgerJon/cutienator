"""
QBitmap binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of QtGui/qbitmap.h,
#  Qt 6.12.0. Changes made here are lost, save 'swap', written by hand on
#  2026-12-17, and 'fromData', written by hand on 2026-12-18, and 'fromData',
#  written by hand on 2026-12-23, and kept by hand; see
#  bin/dev_tooling/by_hand.txt.
from __future__ import annotations

import ctypes
from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.dispatch import overload

from ..cute import CuteMixin, WAIT
from ..occult import Rituals
from ..QtCore import Qt
from . import QImage, QPixmap

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Optional

  from ..QtCore import QSize
  from . import QTransform
else:
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  QSize = WAIT['QSize']
  QTransform = WAIT['QTransform']

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class QBitmap(QPixmap):
  """
  The cute side of Qt's QBitmap: a plain Python object standing in front of
  one C++ QBitmap.

  It is built on the cute 'QPixmap', as Qt's QBitmap is built on Qt's
  QPixmap, and has everything that class has.

  C++ hands a QBitmap around as a copy, so every C++ QBitmap behind a cute
  one is Python's own: it is removed, by the ritual named in
  '__delete_ritual__', when the cute object goes.

  What exists
  -----------

  Every function of Qt's QBitmap that has a ritual and that Python can call
  so far, 6 names in all: 'swap', 'clear', 'fromImage', 'fromData',
  'fromPixmap', 'transformed'. It can be made from Python, in 6 ways; see
  '__init__'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QBitmap::~QBitmap()': the destructor: Python removes its C++
    QBitmap by it, and has no other use for it.
  - Qt's 'QBitmap &QBitmap::operator=(const QPixmap &a0)': assignment: Python
    binds a name and has no operator for it.
  - Qt's 'QVariant QBitmap::operator QVariant() const': an operator Python
    has no name for.
  - Qt's 'QBitmap QBitmap::fromImage(QImage &&image, Qt::ImageConversionFlags
    flags)': takes a type Python has no way to hand over yet.

  What to expect
  --------------

  - The C++ QBitmap is created by 'QBitmap(...)' at once where it is handed a
    cute object, a list, a map or memory, which Qt reads as it is then, as
    C++ does; else at the first use.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken where Qt takes an object by its address, or text as C has
    it, and is passed on as nothing. Whether Qt can do with nothing there is
    as in C++; where it is known to end the program, as for an event, None is
    refused.
  - A function giving a QBitmap back gives a copy the ritual made for Python,
    in a new cute QBitmap.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @staticmethod
  @overload(QImage)
  @overload(QImage, Qt.ImageConversionFlags)
  def fromImage(
      image: QImage,
      flags: Qt.ImageConversionFlags = Qt.ImageConversionFlags.AutoColor,
  ) -> QBitmap:
    """
    Calls Qt's 'QBitmap QBitmap::fromImage(const QImage &image,
    Qt::ImageConversionFlags flags)'.

    Qt's own words: https://doc.qt.io/qt-6/qbitmap.html#fromImage

    Parameters
    ----------

    image : QImage
      Passed on as a value: Qt reads the C++ QImage, which stays Python's
      own.

    flags : Qt.ImageConversionFlags
      Passed on as its number. May be left out, as in Qt: it is then
      Qt.ImageConversionFlags.AutoColor.

    Returns
    -------

    QBitmap
      A new cute QBitmap around the copy Qt gave back. Python owns it.
    """
    #  QBitmap QBitmap::fromImage(const QImage &image,
    #      Qt::ImageConversionFlags flags)
    address = Rituals.callFrom(
        'QtGui',
        'ritual_ZN7QBitmap9fromImageERK6QImage6QFlagsIN2Qt19ImageConversion'
        'FlagEE',
        CuteMixin._valueOf(image), flags.value,
    )
    return QBitmap._cuteOwning(address)

  @staticmethod
  @overload(QSize, object)
  @overload(QSize, object, QImage.Format)
  def fromData(
      size: QSize,
      bits: object,
      monoFormat: QImage.Format = QImage.Format.Format_MonoLSB,
  ) -> QBitmap:
    """
    Calls Qt's 'QBitmap QBitmap::fromData(const QSize &size, const uchar
    *bits, QImage::Format monoFormat)'.

    Qt's own words: https://doc.qt.io/qt-6/qbitmap.html#fromData

    Parameters
    ----------

    size : QSize
      Passed on as a value: Qt reads the C++ QSize, which stays Python's own.

    bits : object
      Memory Qt reads: any object with the buffer protocol, as bytes, a
      bytearray, a memoryview or an array.array, of at least (width + 7) / 8
      bytes for each line of the bitmap: Qt reads so many there without a
      look, and a smaller one is refused. Qt is handed where it begins. A
      list or tuple of numbers is made into numbers as C has them for the
      call. An int is taken as an address and passed on as it is, as in C++.
      None is refused.

    monoFormat : QImage.Format
      Passed on as its number. May be left out, as in Qt: it is then
      QImage.Format.Format_MonoLSB.

    Returns
    -------

    QBitmap
      A new cute QBitmap around the copy Qt gave back. Python owns it.

    Raises
    ------

    ValueError
      The memory holds fewer bytes than the bitmap takes, (width + 7) / 8 for
      each line, or None is given, or the width is so far below 0 that Qt
      copies a count below 0.

    'monoFormat' is neither Format_Mono nor Format_MonoLSB.
    """
    #  QBitmap QBitmap::fromData(const QSize &size, const uchar *bits,
    #      QImage::Format monoFormat)
    formats = QImage.Format
    if monoFormat.value not in (
        formats.Format_Mono.value, formats.Format_MonoLSB.value):
      infoSpec = """A QBitmap is made of pixels of one bit, in the format
      Format_Mono or Format_MonoLSB, and %s was given: Qt would copy into an
      image that is not there."""
      raise ValueError(' '.join((infoSpec % monoFormat.name).split()))
    bits = CuteMixin._memoryOf(bits, ctypes.c_ubyte, False)
    width, height = size.width(), size.height()
    if height > 0 and width + 7 <= -8:
      infoSpec = """Qt's 'QBitmap::fromData' copies (%d + 7) / 8 bytes for
      each line, a count below 0."""
      raise ValueError(' '.join((infoSpec % width).split()))
    CuteMixin._memoryHolds(
        bits, (width + 7) // 8 * height if width > 0 else 0, 1,
        'QBitmap::fromData')
    address = Rituals.callFrom(
        'QtGui', 'ritual_ZN7QBitmap8fromDataERK5QSizePKhN6QImage6FormatE',
        CuteMixin._valueOf(size), bits[0], monoFormat.value,
    )
    return QBitmap._cuteOwning(address)

  @staticmethod
  @overload(QPixmap)
  def fromPixmap(pixmap: QPixmap) -> QBitmap:
    """
    Calls Qt's 'QBitmap QBitmap::fromPixmap(const QPixmap &pixmap)'.

    Qt's own words: https://doc.qt.io/qt-6/qbitmap.html#fromPixmap

    Parameters
    ----------

    pixmap : QPixmap
      Passed on as a value: Qt reads the C++ QPixmap, which stays Python's
      own.

    Returns
    -------

    QBitmap
      A new cute QBitmap around the copy Qt gave back. Python owns it.
    """
    #  QBitmap QBitmap::fromPixmap(const QPixmap &pixmap)
    address = Rituals.callFrom(
        'QtGui', 'ritual_ZN7QBitmap10fromPixmapERK7QPixmap',
        CuteMixin._valueOf(pixmap),
    )
    return QBitmap._cuteOwning(address)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QBitmap'

  #  A C++ QBitmap Python makes is of a Cute++ class, in which Python can
  #  take functions over. This ritual hands one over; see
  #  'CuteMixin._takeOver'.
  __take_ritual__ = 'ritual_take_QBitmap'

  #  Qt's '~QBitmap()'. Naming it makes this a value class: Python owns every
  #  C++ QBitmap behind a cute one, and removes it by this ritual.
  __delete_ritual__ = 'ritual_ZN7QBitmapD1Ev'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload(QTransform)
  def transformed(self, matrix: QTransform) -> QBitmap:
    """
    Calls Qt's 'QBitmap QBitmap::transformed(const QTransform &matrix)
    const'.

    Qt's own words: https://doc.qt.io/qt-6/qbitmap.html#transformed

    Parameters
    ----------

    matrix : QTransform
      Passed on as a value: Qt reads the C++ QTransform, which stays Python's
      own.

    Returns
    -------

    QBitmap
      A new cute QBitmap around the copy Qt gave back. Python owns it.
    """
    #  QBitmap QBitmap::transformed(const QTransform &matrix) const
    address = self.uglySide.call(
        'ritual_ZNK7QBitmap11transformedERK10QTransform',
        self._valueOf(matrix),
    )
    return QBitmap._cuteOwning(address)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __copy__(self) -> QBitmap:
    """
    Gives a new QBitmap made by Qt's copy constructor: a C++ QBitmap of its
    own, which Python owns, holding what this one holds.
    """
    return QBitmap(self)

  def __deepcopy__(self, memo: dict) -> QBitmap:
    """As '__copy__': C++ copies a QBitmap whole."""
    return QBitmap(self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload()
  def __init__(self) -> None:
    """
    Notes what was given, for Qt's 'QBitmap::QBitmap()', which is called at
    the first use.

    Qt's own words: https://doc.qt.io/qt-6/qbitmap.html#QBitmap
    """
    #  QBitmap::QBitmap()
    self._noteCreation(QBitmap, lambda: Rituals.callFrom(
        'QtGui', 'ritual_ZN7QBitmapC1Ev',
    ))

  @overload(THIS)
  def __init__(self, other: QBitmap) -> None:
    """
    Calls Qt's 'QBitmap::QBitmap(const QBitmap &other)' at once, as C++ does:
    Qt reads what it is handed as it is now.

    Qt's own words: https://doc.qt.io/qt-6/qbitmap.html#QBitmap

    Parameters
    ----------

    other : QBitmap
      Passed on as a value: Qt reads the C++ QBitmap, which stays Python's
      own.
    """
    #  QBitmap::QBitmap(const QBitmap &other)
    self._noteCreation(QBitmap, lambda: Rituals.callFrom(
        'QtGui', 'ritual_ZN7QBitmapC1ERKS_', self._valueOf(other),
    ))
    self._getUglySide()

  @overload(QPixmap)
  def __init__(self, a0: QPixmap) -> None:
    """
    Calls Qt's 'QBitmap::QBitmap(const QPixmap &a0)' at once, as C++ does: Qt
    reads what it is handed as it is now.

    Qt's own words: https://doc.qt.io/qt-6/qbitmap.html#QBitmap

    Parameters
    ----------

    a0 : QPixmap
      Passed on as a value: Qt reads the C++ QPixmap, which stays Python's
      own.
    """
    #  QBitmap::QBitmap(const QPixmap &a0)
    self._noteCreation(QBitmap, lambda: Rituals.callFrom(
        'QtGui', 'ritual_ZN7QBitmapC1ERK7QPixmap', self._valueOf(a0),
    ))
    self._getUglySide()

  @overload(int, int)
  def __init__(self, w: int, h: int) -> None:
    """
    Notes what was given, for Qt's 'QBitmap::QBitmap(int w, int h)', which is
    called at the first use.

    Qt's own words: https://doc.qt.io/qt-6/qbitmap.html#QBitmap

    Parameters
    ----------

    w : int
      Passed on as it is.

    h : int
      Passed on as it is.
    """
    #  QBitmap::QBitmap(int w, int h)
    self._noteCreation(QBitmap, lambda: Rituals.callFrom(
        'QtGui', 'ritual_ZN7QBitmapC1Eii', w, h,
    ))

  @overload(QSize)
  def __init__(self, a0: QSize) -> None:
    """
    Calls Qt's 'QBitmap::QBitmap(const QSize &a0)' at once, as C++ does: Qt
    reads what it is handed as it is now.

    Qt's own words: https://doc.qt.io/qt-6/qbitmap.html#QBitmap

    Parameters
    ----------

    a0 : QSize
      Passed on as a value: Qt reads the C++ QSize, which stays Python's own.
    """
    #  QBitmap::QBitmap(const QSize &a0)
    self._noteCreation(QBitmap, lambda: Rituals.callFrom(
        'QtGui', 'ritual_ZN7QBitmapC1ERK5QSize', self._valueOf(a0),
    ))
    self._getUglySide()

  @overload(str)
  @overload(str, str)
  @overload(str, NoneType)
  def __init__(self, fileName: str, format: Optional[str] = None) -> None:
    """
    Notes what was given, for Qt's 'QBitmap::QBitmap(const QString &fileName,
    const char *format)', which is called at the first use.

    Qt's own words: https://doc.qt.io/qt-6/qbitmap.html#QBitmap

    Parameters
    ----------

    fileName : str
      Passed on as it is: a QString is made of it for the call.

    format : Optional[str]
      Passed on as the bytes of the text. None is passed on as no text. May
      be left out, as in Qt: it is then None.
    """
    #  QBitmap::QBitmap(const QString &fileName, const char *format)
    self._noteCreation(QBitmap, lambda: Rituals.callFrom(
        'QtGui', 'ritual_ZN7QBitmapC1ERK7QStringPKc',
        fileName, self._bytesOf(format),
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

  @overload(THIS)
  def swap(self, other: QBitmap) -> None:
    """
    Calls Qt's 'void QBitmap::swap(QBitmap &other)'.

    Qt's own words: https://doc.qt.io/qt-6/qbitmap.html#swap

    Parameters
    ----------

    other : QBitmap
      Passed on as the address of its C++ object, which Qt reads and may
      change: the change is seen in the object.

    Raises
    ------

    RuntimeError
      A QPainter is at work on one of the two. C++ ends the program at the
      painter's next line once the other one is gone.
    """
    #  void QBitmap::swap(QBitmap &other)
    self._refusePainted('swap')
    other._refusePainted('swap')
    self.uglySide.call('ritual_ZN7QBitmap4swapERS_', self._valueOf(other))

  def clear(self) -> None:
    """
    Calls Qt's 'void QBitmap::clear()'.

    Qt's own words: https://doc.qt.io/qt-6/qbitmap.html#clear
    """
    #  void QBitmap::clear()
    self.uglySide.call('ritual_ZN7QBitmap5clearEv')
