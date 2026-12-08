"""
QRasterBuffer binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtGui/6.12.0/QtGui/private/qpaintengine_raster_p.h, Qt 6.12.0. Changes
#  made here are lost.
#
#  Qt means QRasterBuffer to be private: it declares the class in a header it
#  calls private. cutienator does not care. Qt hands objects of the class out
#  all the same, and a class we are handed is a class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.waitaminute import TypeException

from ..cute import CuteMixin, MetaCute, WAIT
from ..occult import Rituals
from . import QImage, QPainter

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Never, Optional

  from . import QColor
else:
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  QColor = WAIT['QColor']

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class QRasterBuffer(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's QRasterBuffer: a plain Python object standing in
  front of one C++ QRasterBuffer.

  C++ hands a QRasterBuffer around as a copy, so every C++ QRasterBuffer
  behind a cute one is Python's own: it is removed, by the ritual named in
  '__delete_ritual__', when the cute object goes.

  What exists
  -----------

  Every function of Qt's QRasterBuffer that has a ritual and that Python can
  call so far, 7 names in all: 'init', 'prepare', 'width', 'height',
  'bytesPerLine', 'bytesPerPixel', 'colorizeBitmap'. It can be made from
  Python, in 2 ways; see '__init__'. The data members of Qt's QRasterBuffer
  that Python can read are attributes, 10 in all: 'monoDestinationWithClut',
  'destColor0', 'destColor1', 'compositionMode', 'format', 'colorSpace',
  'm_width', 'm_height', 'bytes_per_line', 'bytes_per_pixel'; see the section
  'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QRasterBuffer::~QRasterBuffer()': the destructor: Python removes
    its C++ QRasterBuffer by it, and has no other use for it.

  What has no ritual
  ------------------

  3 of the 13 functions Qt declares: 2 takes or gives a type that cannot be
  passed yet; 1 a template.

  What to expect
  --------------

  - The C++ QRasterBuffer is created at the first use, not by
    'QRasterBuffer(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a QRasterBuffer back gives a copy the ritual made for
    Python, in a new cute QRasterBuffer.
  - Each name of Qt's QRasterBuffer that has no cute function yet, 'buffer',
    'scanLine', 'stride', holds a function that raises 'NotImplementedError',
    and its docstring says why.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QRasterBuffer'

  #  Qt's '~QRasterBuffer()'. Naming it makes this a value class: Python owns
  #  every C++ QRasterBuffer behind a cute one, and removes it by this
  #  ritual.
  __delete_ritual__ = 'ritual_ZN13QRasterBufferD1Ev'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QRasterBuffer, each read and written by rituals
  #  of its own. A member that is a value of a class is read in place: what
  #  reading it gives stands for the member itself, so a change made through
  #  it changes this object, as in C++. One that cannot be changed has no
  #  function writing it, and writing it is refused.
  monoDestinationWithClut = Field()
  destColor0 = Field()
  destColor1 = Field()
  compositionMode = Field()
  format = Field()
  colorSpace = Field()
  m_width = Field()
  m_height = Field()
  bytes_per_line = Field()
  bytes_per_pixel = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @monoDestinationWithClut.GET
  def _getMonoDestinationWithClut(self) -> bool:
    """
    Reads Qt's data member 'bool QRasterBuffer::monoDestinationWithClut'.
    """
    #  reads the data member bool QRasterBuffer::monoDestinationWithClut
    return self.uglySide.call(
        'ritual_get_13QRasterBuffer23monoDestinationWithClut',
    )

  @destColor0.GET
  def _getDestColor0(self) -> int:
    """
    Reads Qt's data member 'QRgb QRasterBuffer::destColor0'.
    """
    #  reads the data member QRgb QRasterBuffer::destColor0
    return self.uglySide.call('ritual_get_13QRasterBuffer10destColor0')

  @destColor1.GET
  def _getDestColor1(self) -> int:
    """
    Reads Qt's data member 'QRgb QRasterBuffer::destColor1'.
    """
    #  reads the data member QRgb QRasterBuffer::destColor1
    return self.uglySide.call('ritual_get_13QRasterBuffer10destColor1')

  @compositionMode.GET
  def _getCompositionMode(self) -> QPainter.CompositionMode:
    """
    Reads Qt's data member 'QPainter::CompositionMode
    QRasterBuffer::compositionMode'.
    """
    #  reads the data member QPainter::CompositionMode
    #      QRasterBuffer::compositionMode
    return QPainter.CompositionMode(self.uglySide.call(
        'ritual_get_13QRasterBuffer15compositionMode',
    ))

  @format.GET
  def _getFormat(self) -> QImage.Format:
    """
    Reads Qt's data member 'QImage::Format QRasterBuffer::format'.
    """
    #  reads the data member QImage::Format QRasterBuffer::format
    return QImage.Format(self.uglySide.call(
        'ritual_get_13QRasterBuffer6format',
    ))

  @colorSpace.GET
  def _getColorSpace(self) -> QColorSpace:
    """
    Reads Qt's data member 'QColorSpace QRasterBuffer::colorSpace' in place:
    what it gives stands for the member itself, and a change made through it
    changes this QRasterBuffer. It keeps this object alive while it is held.
    """
    #  reads the data member QColorSpace QRasterBuffer::colorSpace
    address = self.uglySide.call('ritual_get_13QRasterBuffer10colorSpace')
    from . import QColorSpace
    return QColorSpace._cuteInside(address, self)

  @m_width.GET
  def _getM_width(self) -> int:
    """
    Reads Qt's data member 'int QRasterBuffer::m_width'.
    """
    #  reads the data member int QRasterBuffer::m_width
    return self.uglySide.call('ritual_get_13QRasterBuffer7m_width')

  @m_height.GET
  def _getM_height(self) -> int:
    """
    Reads Qt's data member 'int QRasterBuffer::m_height'.
    """
    #  reads the data member int QRasterBuffer::m_height
    return self.uglySide.call('ritual_get_13QRasterBuffer8m_height')

  @bytes_per_line.GET
  def _getBytes_per_line(self) -> int:
    """
    Reads Qt's data member 'qsizetype QRasterBuffer::bytes_per_line'.
    """
    #  reads the data member qsizetype QRasterBuffer::bytes_per_line
    return self.uglySide.call('ritual_get_13QRasterBuffer14bytes_per_line')

  @bytes_per_pixel.GET
  def _getBytes_per_pixel(self) -> int:
    """
    Reads Qt's data member 'int QRasterBuffer::bytes_per_pixel'.
    """
    #  reads the data member int QRasterBuffer::bytes_per_pixel
    return self.uglySide.call('ritual_get_13QRasterBuffer15bytes_per_pixel')

  def width(self) -> int:
    """
    Calls Qt's 'int QRasterBuffer::width() const'.

    Qt's own words: https://doc.qt.io/qt-6/qrasterbuffer.html#width
    """
    #  int QRasterBuffer::width() const
    return self.uglySide.call('ritual_ZNK13QRasterBuffer5widthEv')

  def height(self) -> int:
    """
    Calls Qt's 'int QRasterBuffer::height() const'.

    Qt's own words: https://doc.qt.io/qt-6/qrasterbuffer.html#height
    """
    #  int QRasterBuffer::height() const
    return self.uglySide.call('ritual_ZNK13QRasterBuffer6heightEv')

  def bytesPerLine(self) -> int:
    """
    Calls Qt's 'qsizetype QRasterBuffer::bytesPerLine() const'.

    Qt's own words: https://doc.qt.io/qt-6/qrasterbuffer.html#bytesPerLine
    """
    #  qsizetype QRasterBuffer::bytesPerLine() const
    return self.uglySide.call('ritual_ZNK13QRasterBuffer12bytesPerLineEv')

  def bytesPerPixel(self) -> int:
    """
    Calls Qt's 'int QRasterBuffer::bytesPerPixel() const'.

    Qt's own words: https://doc.qt.io/qt-6/qrasterbuffer.html#bytesPerPixel
    """
    #  int QRasterBuffer::bytesPerPixel() const
    return self.uglySide.call('ritual_ZNK13QRasterBuffer13bytesPerPixelEv')

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @monoDestinationWithClut.SET
  def _setMonoDestinationWithClut(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool QRasterBuffer::monoDestinationWithClut'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('monoDestinationWithClut', value, bool)
    #  writes the data member bool QRasterBuffer::monoDestinationWithClut
    self.uglySide.call(
        'ritual_set_13QRasterBuffer23monoDestinationWithClut', value,
    )

  @destColor0.SET
  def _setDestColor0(self, value: int) -> None:
    """
    Writes Qt's data member 'QRgb QRasterBuffer::destColor0'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('destColor0', value, int)
    #  writes the data member QRgb QRasterBuffer::destColor0
    self.uglySide.call('ritual_set_13QRasterBuffer10destColor0', value)

  @destColor1.SET
  def _setDestColor1(self, value: int) -> None:
    """
    Writes Qt's data member 'QRgb QRasterBuffer::destColor1'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('destColor1', value, int)
    #  writes the data member QRgb QRasterBuffer::destColor1
    self.uglySide.call('ritual_set_13QRasterBuffer10destColor1', value)

  @compositionMode.SET
  def _setCompositionMode(self, value: QPainter.CompositionMode) -> None:
    """
    Writes Qt's data member 'QPainter::CompositionMode
    QRasterBuffer::compositionMode'. Anything but what the member holds is
    refused with 'TypeException'.
    """
    if not isinstance(value, QPainter.CompositionMode):
      raise TypeException('compositionMode', value, QPainter.CompositionMode)
    #  writes the data member QPainter::CompositionMode
    #      QRasterBuffer::compositionMode
    self.uglySide.call(
        'ritual_set_13QRasterBuffer15compositionMode', value.value,
    )

  @format.SET
  def _setFormat(self, value: QImage.Format) -> None:
    """
    Writes Qt's data member 'QImage::Format QRasterBuffer::format'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, QImage.Format):
      raise TypeException('format', value, QImage.Format)
    #  writes the data member QImage::Format QRasterBuffer::format
    self.uglySide.call('ritual_set_13QRasterBuffer6format', value.value)

  @colorSpace.SET
  def _setColorSpace(self, value: QColorSpace) -> None:
    """
    Writes Qt's data member 'QColorSpace QRasterBuffer::colorSpace'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    from . import QColorSpace
    if not isinstance(value, QColorSpace):
      raise TypeException('colorSpace', value, QColorSpace)
    #  writes the data member QColorSpace QRasterBuffer::colorSpace
    self.uglySide.call(
        'ritual_set_13QRasterBuffer10colorSpace', self._valueOf(value),
    )

  @m_width.SET
  def _setM_width(self, value: int) -> None:
    """
    Writes Qt's data member 'int QRasterBuffer::m_width'. Anything but what
    the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('m_width', value, int)
    #  writes the data member int QRasterBuffer::m_width
    self.uglySide.call('ritual_set_13QRasterBuffer7m_width', value)

  @m_height.SET
  def _setM_height(self, value: int) -> None:
    """
    Writes Qt's data member 'int QRasterBuffer::m_height'. Anything but what
    the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('m_height', value, int)
    #  writes the data member int QRasterBuffer::m_height
    self.uglySide.call('ritual_set_13QRasterBuffer8m_height', value)

  @bytes_per_line.SET
  def _setBytes_per_line(self, value: int) -> None:
    """
    Writes Qt's data member 'qsizetype QRasterBuffer::bytes_per_line'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('bytes_per_line', value, int)
    #  writes the data member qsizetype QRasterBuffer::bytes_per_line
    self.uglySide.call('ritual_set_13QRasterBuffer14bytes_per_line', value)

  @bytes_per_pixel.SET
  def _setBytes_per_pixel(self, value: int) -> None:
    """
    Writes Qt's data member 'int QRasterBuffer::bytes_per_pixel'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('bytes_per_pixel', value, int)
    #  writes the data member int QRasterBuffer::bytes_per_pixel
    self.uglySide.call('ritual_set_13QRasterBuffer15bytes_per_pixel', value)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __copy__(self) -> QRasterBuffer:
    """
    Gives a new QRasterBuffer made by Qt's copy constructor: a C++
    QRasterBuffer of its own, which Python owns, holding what this one holds.
    """
    return QRasterBuffer(self)

  def __deepcopy__(self, memo: dict) -> QRasterBuffer:
    """As '__copy__': C++ copies a QRasterBuffer whole."""
    return QRasterBuffer(self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload()
  def __init__(self) -> None:
    """
    Notes what was given, for Qt's 'QRasterBuffer::QRasterBuffer()', which is
    called at the first use.

    Qt's own words: https://doc.qt.io/qt-6/qrasterbuffer.html#QRasterBuffer
    """
    #  QRasterBuffer::QRasterBuffer()
    self._noteCreation(QRasterBuffer, lambda: Rituals.callFrom(
        'QtGui', 'ritual_ZN13QRasterBufferC1Ev',
    ))

  @overload(THIS)
  def __init__(self, other: QRasterBuffer) -> None:
    """
    Notes what was given, for Qt's 'QRasterBuffer::QRasterBuffer(const
    QRasterBuffer &other)', which is called at the first use.

    Qt's own words: https://doc.qt.io/qt-6/qrasterbuffer.html#QRasterBuffer

    Parameters
    ----------

    other : QRasterBuffer
      Passed on as a value: Qt reads the C++ QRasterBuffer, which stays
      Python's own.
    """
    #  QRasterBuffer::QRasterBuffer(const QRasterBuffer &other)
    self._noteCreation(QRasterBuffer, lambda: Rituals.callFrom(
        'QtGui', 'ritual_ZN13QRasterBufferC1ERKS_', self._valueOf(other),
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

  def init(self) -> None:
    """
    Calls Qt's 'void QRasterBuffer::init()'.

    Qt's own words: https://doc.qt.io/qt-6/qrasterbuffer.html#init
    """
    #  void QRasterBuffer::init()
    self.uglySide.call('ritual_ZN13QRasterBuffer4initEv')

  @overload(QImage)
  @overload(NoneType)
  def prepare(self, image: Optional[QImage]) -> QImage.Format:
    """
    Calls Qt's 'QImage::Format QRasterBuffer::prepare(QImage *image)'.

    Qt's own words: https://doc.qt.io/qt-6/qrasterbuffer.html#prepare

    Parameters
    ----------

    image : Optional[QImage]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    Returns
    -------

    QImage.Format
      The member standing for the number Qt gave back. For a number Qt gives
      no name it is the member without a name that 'QImage.Format(number)'
      gives.
    """
    #  QImage::Format QRasterBuffer::prepare(QImage *image)
    return QImage.Format(self.uglySide.call(
        'ritual_ZN13QRasterBuffer7prepareEP6QImage', self._addressOf(image),
    ))

  @overload(QImage, QColor)
  def colorizeBitmap(self, image: QImage, color: QColor) -> QImage:
    """
    Calls Qt's 'QImage QRasterBuffer::colorizeBitmap(const QImage &image,
    const QColor &color)'.

    Qt's own words: https://doc.qt.io/qt-6/qrasterbuffer.html#colorizeBitmap

    Parameters
    ----------

    image : QImage
      Passed on as a value: Qt reads the C++ QImage, which stays Python's
      own.

    color : QColor
      Passed on as a value: Qt reads the C++ QColor, which stays Python's
      own.

    Returns
    -------

    QImage
      A new cute QImage around the copy Qt gave back. Python owns it.
    """
    #  QImage QRasterBuffer::colorizeBitmap(const QImage &image, const QColor
    #      &color)
    address = self.uglySide.call(
        'ritual_ZN13QRasterBuffer14colorizeBitmapERK6QImageRK6QColor',
        self._valueOf(image), self._valueOf(color),
    )
    return QImage._cuteOwning(address)

  @staticmethod
  def buffer(*__, **_) -> Never:
    """
    Qt's 'uchar *QRasterBuffer::buffer() const': takes or gives a type that
    cannot be passed yet: uchar *.
    """
    raise NotImplementedError(
        "'QRasterBuffer.buffer' has no cute function yet. Qt's 'uchar "
        "*QRasterBuffer::buffer() const': takes or gives a type that cannot "
        "be passed yet: uchar *.")

  @staticmethod
  def scanLine(*__, **_) -> Never:
    """
    Qt's 'uchar *QRasterBuffer::scanLine(int y)': takes or gives a type that
    cannot be passed yet: uchar *.
    """
    raise NotImplementedError(
        "'QRasterBuffer.scanLine' has no cute function yet. Qt's 'uchar "
        "*QRasterBuffer::scanLine(int y)': takes or gives a type that "
        "cannot be passed yet: uchar *.")

  @staticmethod
  def stride(*__, **_) -> Never:
    """
    Qt's 'QRasterBuffer::stride': a template: a pattern and no single
    function.
    """
    raise NotImplementedError(
        "'QRasterBuffer.stride' has no cute function yet. Qt's "
        "'QRasterBuffer::stride': a template: a pattern and no single "
        "function.")
