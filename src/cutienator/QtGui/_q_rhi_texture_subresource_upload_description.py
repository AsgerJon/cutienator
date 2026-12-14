"""
QRhiTextureSubresourceUploadDescription binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by hand on 2026-12-15, whole, and kept by hand; see
#  bin/dev_tooling/by_hand.txt. Qt declares
#  QRhiTextureSubresourceUploadDescription in 'rhi/qrhi.h', a folder of
#  headers ClassGenerator writes no class file for.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.dispatch import overload
from worktoy.waitaminute import TypeException

from ..cute import CuteMixin, MetaCute
from ..occult import Rituals
from ..QtCore import QByteArray, QPoint, QSize
from . import QImage

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Any, Optional, Tuple


class QRhiTextureSubresourceUploadDescription(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's QRhiTextureSubresourceUploadDescription: the
  pixels for one level of one layer of a texture, a QImage or bytes,
  with where in the level they go and which part of them is taken. A
  QRhiTextureUploadEntry takes one, with the layer and the level.

  A program makes one, as in C++:
  'QRhiTextureSubresourceUploadDescription(image)'. C++ hands one around
  as a copy, so every C++ object behind a cute one is Python's own: it
  is removed, by the ritual named in '__delete_ritual__', when the cute
  object goes.

  What exists
  -----------

  'image', 'setImage', 'data', 'setData', 'dataStride', 'setDataStride',
  'destinationTopLeft', 'setDestinationTopLeft', 'sourceSize',
  'setSourceSize', 'sourceTopLeft' and 'setSourceTopLeft'. It can be
  made from Python, in 6 ways; see '__init__'. Every function Qt's
  class has is here.

  What to expect
  --------------

  - Where C++ takes an address and a number of bytes, 'const void *data,
    quint32 size', Python takes memory: any object with the buffer
    protocol, as bytes, a bytearray, a memoryview, an array.array or an
    array of numpy. The bytes handed in say how many they are; a size
    after them takes the first so many. Qt copies them at once.
  - Qt wants either a QImage or bytes in one description, never both.
  - Bytes are uploaded as they are: they have to be in the format of
    the texture, row after row, as four bytes for each pixel of
    'QRhiTexture.Format.RGBA8'.
  - Qt has no '==' for the class: two cute objects are equal when they
    are the same object.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @staticmethod
  def _memoryWithin(data: Any) -> Tuple[Any, Any, int]:
    """
    Gives where the bytes begin of what '__init__' was handed as
    memory, what holds them until its ritual has run, and how many
    there are. Memory is any object with the buffer protocol, as bytes,
    a bytearray, a memoryview, an array.array or an array of numpy.

    Raises
    ------

    TypeException
      'data' is none of those. An int is refused too: it would be read
      as an address.
    """
    try:
      if data is None or isinstance(data, (int, str, list, tuple)):
        raise TypeError('data')
      count = memoryview(data).nbytes
    except TypeError:
      raise TypeException('data', data, bytes, bytearray, memoryview)
    address, made = CuteMixin._memoryOf(data, None, False)
    return address, (data, made), count

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QRhiTextureSubresourceUploadDescription'

  #  The destructor the compiler writes for the class. Naming it makes
  #  this a value class: Python owns every C++ object behind a cute one,
  #  and removes it by this ritual.
  __delete_ritual__ = 'ritual_cute_rhi_subresource_upload_drop'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def image(self) -> QImage:
    """
    Calls Qt's 'QImage QRhiTextureSubresourceUploadDescription::image()
    const': the QImage whose pixels are uploaded; a null QImage where bytes
    are set.

    Returns
    -------

    QImage
      A new cute QImage around the copy Qt gave back. Python owns it;
      changing it changes nothing here.
    """
    #  QImage QRhiTextureSubresourceUploadDescription::image() const
    address = self.uglySide.call('ritual_cute_rhi_subresource_upload_image')
    return QImage._cuteOwning(address)

  def data(self) -> QByteArray:
    """
    Calls Qt's 'QByteArray QRhiTextureSubresourceUploadDescription::data()
    const': the bytes that are uploaded; empty where a QImage is set.

    Returns
    -------

    QByteArray
      A new cute QByteArray around the copy Qt gave back. Python owns it;
      changing it changes nothing here.
    """
    #  QByteArray QRhiTextureSubresourceUploadDescription::data() const
    address = self.uglySide.call('ritual_cute_rhi_subresource_upload_data')
    return QByteArray._cuteOwning(address)

  def dataStride(self) -> int:
    """Calls Qt's 'quint32
    QRhiTextureSubresourceUploadDescription::dataStride() const': the bytes
    from the start of one row of pixels in the bytes to the start of the
    next; 0, as at first, where the rows lie one right after the other."""
    #  quint32 QRhiTextureSubresourceUploadDescription::dataStride() const
    return self.uglySide.call(
        'ritual_cute_rhi_subresource_upload_data_stride')

  def destinationTopLeft(self) -> QPoint:
    """
    Calls Qt's 'QPoint
    QRhiTextureSubresourceUploadDescription::destinationTopLeft() const':
    where in the level the top left pixel goes; (0, 0) at first.

    Returns
    -------

    QPoint
      A new cute QPoint around the copy Qt gave back. Python owns it;
      changing it changes nothing here.
    """
    #  QPoint QRhiTextureSubresourceUploadDescription::destinationTopLeft()
    #      const
    address = self.uglySide.call(
        'ritual_cute_rhi_subresource_upload_destination_top_left')
    return QPoint._cuteOwning(address)

  def sourceSize(self) -> QSize:
    """
    Calls Qt's 'QSize QRhiTextureSubresourceUploadDescription::sourceSize()
    const': how many pixels are taken; an empty QSize, as at first, stands
    for the whole of the level.

    Returns
    -------

    QSize
      A new cute QSize around the copy Qt gave back. Python owns it; changing
      it changes nothing here.
    """
    #  QSize QRhiTextureSubresourceUploadDescription::sourceSize() const
    address = self.uglySide.call(
        'ritual_cute_rhi_subresource_upload_source_size')
    return QSize._cuteOwning(address)

  def sourceTopLeft(self) -> QPoint:
    """
    Calls Qt's 'QPoint
    QRhiTextureSubresourceUploadDescription::sourceTopLeft() const': the top
    left pixel that is taken of a QImage; (0, 0) at first.

    Returns
    -------

    QPoint
      A new cute QPoint around the copy Qt gave back. Python owns it;
      changing it changes nothing here.
    """
    #  QPoint QRhiTextureSubresourceUploadDescription::sourceTopLeft() const
    address = self.uglySide.call(
        'ritual_cute_rhi_subresource_upload_source_top_left')
    return QPoint._cuteOwning(address)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload(QImage)
  def setImage(self, image: QImage) -> None:
    """
    Calls Qt's 'void QRhiTextureSubresourceUploadDescription::setImage(const
    QImage &image)': the pixels of a QImage, read as they are, with no change
    of format.

    Parameters
    ----------

    image : QImage
      Passed on as a value: Qt reads the C++ QImage, which stays Python's
      own.
    """
    #  void QRhiTextureSubresourceUploadDescription::setImage(const QImage
    #      &image)
    self.uglySide.call(
        'ritual_cute_rhi_subresource_upload_set_image', self._valueOf(image))

  @overload(QByteArray)
  def setData(self, data: QByteArray) -> None:
    """
    Calls Qt's 'void QRhiTextureSubresourceUploadDescription::setData(const
    QByteArray &data)': bytes that are uploaded as they are.

    Parameters
    ----------

    data : QByteArray
      Passed on as a value: Qt reads the C++ QByteArray, which stays Python's
      own.
    """
    #  void QRhiTextureSubresourceUploadDescription::setData(const QByteArray
    #      &data)
    self.uglySide.call(
        'ritual_cute_rhi_subresource_upload_set_data', self._valueOf(data))

  @overload(int)
  def setDataStride(self, stride: int) -> None:
    """Calls Qt's 'void
    QRhiTextureSubresourceUploadDescription::setDataStride(quint32 stride)':
    for bytes whose rows have unused bytes at their ends. A QImage knows its
    own."""
    #  void QRhiTextureSubresourceUploadDescription::setDataStride(quint32
    #      stride)
    self.uglySide.call(
        'ritual_cute_rhi_subresource_upload_set_data_stride', stride)

  @overload(QPoint)
  def setDestinationTopLeft(self, p: QPoint) -> None:
    """
    Calls Qt's 'void
    QRhiTextureSubresourceUploadDescription::setDestinationTopLeft(const
    QPoint &p)'.

    Parameters
    ----------

    p : QPoint
      Passed on as a value: Qt reads the C++ QPoint, which stays Python's
      own.
    """
    #  void QRhiTextureSubresourceUploadDescription::
    #      setDestinationTopLeft(const QPoint &p)
    self.uglySide.call(
        'ritual_cute_rhi_subresource_upload_set_destination_top_left',
        self._valueOf(p))

  @overload(QSize)
  def setSourceSize(self, size: QSize) -> None:
    """
    Calls Qt's 'void
    QRhiTextureSubresourceUploadDescription::setSourceSize(const QSize
    &size)'.

    Parameters
    ----------

    size : QSize
      Passed on as a value: Qt reads the C++ QSize, which stays Python's own.
    """
    #  void QRhiTextureSubresourceUploadDescription::setSourceSize(const
    #      QSize &size)
    self.uglySide.call(
        'ritual_cute_rhi_subresource_upload_set_source_size',
        self._valueOf(size))

  @overload(QPoint)
  def setSourceTopLeft(self, p: QPoint) -> None:
    """
    Calls Qt's 'void
    QRhiTextureSubresourceUploadDescription::setSourceTopLeft(const QPoint
    &p)': for a QImage alone.

    Parameters
    ----------

    p : QPoint
      Passed on as a value: Qt reads the C++ QPoint, which stays Python's
      own.
    """
    #  void QRhiTextureSubresourceUploadDescription::setSourceTopLeft(const
    #      QPoint &p)
    self.uglySide.call(
        'ritual_cute_rhi_subresource_upload_set_source_top_left',
        self._valueOf(p))

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __copy__(self) -> QRhiTextureSubresourceUploadDescription:
    """
    Gives a new QRhiTextureSubresourceUploadDescription made by C++'s copy
    constructor: a C++ object of its own, which Python owns, holding what
    this one holds.
    """
    return QRhiTextureSubresourceUploadDescription(self)

  def __deepcopy__(
      self,
      memo: dict,
  ) -> QRhiTextureSubresourceUploadDescription:
    """As '__copy__': C++ copies a QRhiTextureSubresourceUploadDescription
    whole."""
    return QRhiTextureSubresourceUploadDescription(self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload()
  def __init__(self) -> None:
    """
    Notes what was given, for Qt's
    'QRhiTextureSubresourceUploadDescription::
    QRhiTextureSubresourceUploadDescription()', which is called at the
    first use: no pixels yet.
    """
    #  QRhiTextureSubresourceUploadDescription::
    #      QRhiTextureSubresourceUploadDescription()
    self._noteCreation(
        QRhiTextureSubresourceUploadDescription,
        lambda: Rituals.callFrom(
            'QtGui', 'ritual_cute_rhi_subresource_upload_new'))

  @overload(QImage)
  def __init__(self, image: QImage) -> None:
    """
    Calls Qt's 'QRhiTextureSubresourceUploadDescription::
    QRhiTextureSubresourceUploadDescription(const QImage &image)' at
    once: the pixels of a QImage, which has to be as large as the level
    it goes to unless 'setSourceSize' says otherwise.

    Parameters
    ----------

    image : QImage
      Passed on as a value: Qt reads the C++ QImage, which stays
      Python's own.
    """
    #  QRhiTextureSubresourceUploadDescription::
    #      QRhiTextureSubresourceUploadDescription(const QImage &image)
    self._noteCreation(
        QRhiTextureSubresourceUploadDescription,
        lambda: Rituals.callFrom(
            'QtGui', 'ritual_cute_rhi_subresource_upload_new_of_image',
            self._valueOf(image)))
    self._getUglySide()

  @overload(QByteArray)
  def __init__(self, data: QByteArray) -> None:
    """
    Calls Qt's 'QRhiTextureSubresourceUploadDescription::
    QRhiTextureSubresourceUploadDescription(const QByteArray &data)' at
    once: bytes that are uploaded as they are.

    Parameters
    ----------

    data : QByteArray
      Passed on as a value: Qt reads the C++ QByteArray, which stays
      Python's own.
    """
    #  QRhiTextureSubresourceUploadDescription::
    #      QRhiTextureSubresourceUploadDescription(const QByteArray &data)
    self._noteCreation(
        QRhiTextureSubresourceUploadDescription,
        lambda: Rituals.callFrom(
            'QtGui', 'ritual_cute_rhi_subresource_upload_new_of_data',
            self._valueOf(data)))
    self._getUglySide()

  @overload(THIS)
  def __init__(self, other: QRhiTextureSubresourceUploadDescription) -> None:
    """
    Calls C++'s copy constructor of QRhiTextureSubresourceUploadDescription
    at once, as C++ does: it reads what it is handed as it is now.

    Parameters
    ----------

    other : QRhiTextureSubresourceUploadDescription
      Passed on as a value: C++ reads the object, which stays Python's own.
    """
    #  QRhiTextureSubresourceUploadDescription::
    #      QRhiTextureSubresourceUploadDescription(const
    #      QRhiTextureSubresourceUploadDescription &other)
    self._noteCreation(
        QRhiTextureSubresourceUploadDescription, lambda: Rituals.callFrom(
            'QtGui', 'ritual_cute_rhi_subresource_upload_copy',
            self._valueOf(other),
        ))
    self._getUglySide()

  @overload(object)
  @overload(object, int)
  def __init__(self, data: object, size: Optional[int] = None) -> None:
    """
    Calls Qt's 'QRhiTextureSubresourceUploadDescription::
    QRhiTextureSubresourceUploadDescription(const void *data, quint32
    size)' at once: bytes that are uploaded as they are, which Qt
    copies.

    Parameters
    ----------

    data : object
      Any object with the buffer protocol, as bytes, a bytearray, a
      memoryview, an array.array or an array of numpy.

    size : Optional[int]
      How many of the bytes are taken, from the first on. May be left
      out, as it cannot in Qt: every byte handed in is taken then.

    Raises
    ------

    TypeException
      'data' has no buffer protocol. Nothing reaches C++ then.

    ValueError
      'size' is less than 0 or more than the bytes handed in: Qt does
      not look, and would read past them.
    """
    #  QRhiTextureSubresourceUploadDescription::
    #      QRhiTextureSubresourceUploadDescription(const void *data,
    #      quint32 size)
    address, held, count = self._memoryWithin(data)
    if size is None:
      size = count
    elif not 0 <= size <= count:
      infoSpec = """QRhiTextureSubresourceUploadDescription takes a size
      from 0 to the number of bytes it is handed, which is %d, and was
      handed %d."""
      raise ValueError(' '.join((infoSpec % (count, size)).split()))
    self._noteCreation(
        QRhiTextureSubresourceUploadDescription,
        lambda: Rituals.callFrom(
            'QtGui', 'ritual_cute_rhi_subresource_upload_new_of_memory',
            address, size))
    #  At once: Qt copies the bytes, which 'held' keeps until then.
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
