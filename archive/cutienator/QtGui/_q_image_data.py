"""
QImageData binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtGui/6.12.0/QtGui/private/qimage_p.h, Qt 6.12.0. Changes made here are
#  lost.
#
#  Qt means QImageData to be private: it declares the class in a header it
#  calls private. cutienator does not care. Qt hands objects of the class out
#  all the same, and a class we are handed is a class we have.
from __future__ import annotations

import ctypes
from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.waitaminute import TypeException

from ..cute import CuteMixin, MetaCute, WAIT
from ..occult import Rituals
from ..QtCore import Qt, QList, QMap
from . import QImage

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Optional, Tuple

  from ..QtCore import QSize
  from . import QImageWriter
else:
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  QImageWriter = WAIT['QImageWriter']
  QSize = WAIT['QSize']

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class QImageData(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's QImageData: a plain Python object standing in front
  of one C++ QImageData.

  C++ hands a QImageData around as a copy, so every C++ QImageData behind a
  cute one is Python's own: it is removed, by the ritual named in
  '__delete_ritual__', when the cute object goes.

  What exists
  -----------

  Every function of Qt's QImageData that has a ritual and that Python can
  call so far, 6 names in all: 'create', 'get', 'checkForAlphaPixels',
  'convertInPlace', 'doImageIO', 'calculateImageParameters'. It can be made
  from Python, in 2 ways; see '__init__'. The data members of Qt's QImageData
  that Python can read are attributes, 23 in all: 'ref', 'width', 'height',
  'depth', 'nbytes', 'devicePixelRatio', 'colortable', 'format',
  'bytes_per_line', 'ser_no', 'detach_no', 'dpmx', 'dpmy', 'offset',
  'own_data', 'ro_data', 'has_alpha_clut', 'is_cached', 'cleanupFunction',
  'cleanupInfo', 'text', 'paintEngine', 'colorSpace'; see the section
  'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QImageData::~QImageData()': the destructor: Python removes its C++
    QImageData by it, and has no other use for it.
  - Qt's 'const QImageData *QImageData::get(const QImage &img)': takes in
    Python what 'QImageData *QImageData::get(QImage &img)' takes.
  - Qt's 'writes the data member QImageCleanupFunction
    QImageData::cleanupFunction': a data member of a type Python has no way
    to hand over yet.
  - Qt's 'writes the data member void * QImageData::cleanupInfo': a data
    member of a type Python has no way to hand over yet.

  What to expect
  --------------

  - The C++ QImageData is created at the first use, not by 'QImageData(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a QImageData back gives a copy the ritual made for
    Python, in a new cute QImageData.
  """

  #  The classes Qt writes inside QImageData, each a class in here as in C++.

  class ImageSizeParameters(CuteMixin, metaclass=MetaCute):
    """
    The cute side of Qt's QImageData::ImageSizeParameters: a plain Python
    object standing in front of one C++ QImageData::ImageSizeParameters.

    C++ hands a QImageData::ImageSizeParameters around as a copy, so every
    C++ QImageData::ImageSizeParameters behind a cute one is Python's own: it
    is removed, by the ritual named in '__delete_ritual__', when the cute
    object goes.

    What exists
    -----------

    Every function of Qt's QImageData::ImageSizeParameters that has a ritual
    and that Python can call so far, 1 name in all: 'isValid'. It can be made
    from Python, in 2 ways; see '__init__'. The data members of Qt's
    QImageData::ImageSizeParameters that Python can read are attributes, 2 in
    all: 'bytesPerLine', 'totalSize'; see the section 'NAMESPACE'.

    What has a ritual and is left out, and why
    ------------------------------------------

    - Qt's 'QImageData::ImageSizeParameters::~ImageSizeParameters()': the
      destructor: Python removes its C++ QImageData::ImageSizeParameters by
      it, and has no other use for it.

    What to expect
    --------------

    - The C++ QImageData::ImageSizeParameters is created at the first use,
      not by 'QImageData::ImageSizeParameters(...)'.
    - A wrong argument is refused in Python, with 'DispatchException', and
      never reaches C++.
    - None is taken wherever Qt takes an object by its address, or text as C
      has it, and is passed on as nothing. Whether Qt can do with nothing
      there is as in C++.
    - A function giving a QImageData::ImageSizeParameters back gives a copy
      the ritual made for Python, in a new cute
      QImageData::ImageSizeParameters.
    """

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    #  Class Variables
    #  The class of Qt this class stands for.
    __qt_class__ = 'QImageData::ImageSizeParameters'

    #  Qt's '~QImageData::ImageSizeParameters()'. Naming it makes this a
    #  value class: Python owns every C++ QImageData::ImageSizeParameters
    #  behind a cute one, and removes it by this ritual.
    __delete_ritual__ = 'ritual_ZN10QImageData19ImageSizeParametersD1Ev'

    #  Fallback Variables

    #  Private Variables

    #  Public Variables
    #  The data members of Qt's QImageData::ImageSizeParameters, each read
    #  and written by rituals of its own. A member that is a value of a class
    #  is read in place: what reading it gives stands for the member itself,
    #  so a change made through it changes this object, as in C++. One that
    #  cannot be changed has no function writing it, and writing it is
    #  refused.
    bytesPerLine = Field()
    totalSize = Field()

    #  Virtual Variables

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @bytesPerLine.GET
    def _getBytesPerLine(self) -> int:
      """
      Reads Qt's data member 'qsizetype
      QImageData::ImageSizeParameters::bytesPerLine'.
      """
      #  reads the data member qsizetype
      #      QImageData::ImageSizeParameters::bytesPerLine
      return self.uglySide.call(
          'ritual_get_10QImageData19ImageSizeParameters12bytesPerLine',
      )

    @totalSize.GET
    def _getTotalSize(self) -> int:
      """
      Reads Qt's data member 'qsizetype
      QImageData::ImageSizeParameters::totalSize'.
      """
      #  reads the data member qsizetype
      #      QImageData::ImageSizeParameters::totalSize
      return self.uglySide.call(
          'ritual_get_10QImageData19ImageSizeParameters9totalSize',
      )

    def isValid(self) -> bool:
      """
      Calls Qt's 'bool QImageData::ImageSizeParameters::isValid() const'.

      Qt's own words:
      https://doc.qt.io/qt-6/qimagedata-imagesizeparameters.html#isValid
      """
      #  bool QImageData::ImageSizeParameters::isValid() const
      return self.uglySide.call(
          'ritual_ZNK10QImageData19ImageSizeParameters7isValidEv',
      )

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @bytesPerLine.SET
    def _setBytesPerLine(self, value: int) -> None:
      """
      Writes Qt's data member 'qsizetype
      QImageData::ImageSizeParameters::bytesPerLine'. Anything but what the
      member holds is refused with 'TypeException'.
      """
      if not isinstance(value, int):
        raise TypeException('bytesPerLine', value, int)
      #  writes the data member qsizetype
      #      QImageData::ImageSizeParameters::bytesPerLine
      self.uglySide.call(
          'ritual_set_10QImageData19ImageSizeParameters12bytesPerLine',
          value,
      )

    @totalSize.SET
    def _setTotalSize(self, value: int) -> None:
      """
      Writes Qt's data member 'qsizetype
      QImageData::ImageSizeParameters::totalSize'. Anything but what the
      member holds is refused with 'TypeException'.
      """
      if not isinstance(value, int):
        raise TypeException('totalSize', value, int)
      #  writes the data member qsizetype
      #      QImageData::ImageSizeParameters::totalSize
      self.uglySide.call(
          'ritual_set_10QImageData19ImageSizeParameters9totalSize', value,
      )

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    def __copy__(self) -> ImageSizeParameters:
      """
      Gives a new QImageData::ImageSizeParameters made by Qt's copy
      constructor: a C++ QImageData::ImageSizeParameters of its own, which
      Python owns, holding what this one holds.
      """
      return QImageData.ImageSizeParameters(self)

    def __deepcopy__(self, memo: dict) -> ImageSizeParameters:
      """As '__copy__': C++ copies a QImageData::ImageSizeParameters whole."""
      return QImageData.ImageSizeParameters(self)

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @overload()
    def __init__(self) -> None:
      """
      Notes what was given, for Qt's
      'QImageData::ImageSizeParameters::ImageSizeParameters()', which is
      called at the first use.

      Qt's own words:
      https://doc.qt.io/qt-6/qimagedata-imagesizeparameters.html
      """
      #  QImageData::ImageSizeParameters::ImageSizeParameters()
      self._noteCreation(
          QImageData.ImageSizeParameters, lambda: Rituals.callFrom(
              'QtGui', 'ritual_ZN10QImageData19ImageSizeParametersC1Ev',
          ))

    @overload(THIS)
    def __init__(self, other: QImageData.ImageSizeParameters) -> None:
      """
      Notes what was given, for Qt's
      'QImageData::ImageSizeParameters::ImageSizeParameters(const
      QImageData::ImageSizeParameters &other)', which is called at the first
      use.

      Qt's own words:
      https://doc.qt.io/qt-6/qimagedata-imagesizeparameters.html

      Parameters
      ----------

      other : QImageData.ImageSizeParameters
        Passed on as a value: Qt reads the C++
        QImageData::ImageSizeParameters, which stays Python's own.
      """
      #  QImageData::ImageSizeParameters::ImageSizeParameters(const
      #      QImageData::ImageSizeParameters &other)
      self._noteCreation(
          QImageData.ImageSizeParameters, lambda: Rituals.callFrom(
              'QtGui', 'ritual_ZN10QImageData19ImageSizeParametersC1ERKS0_',
              self._valueOf(other),
          ))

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

  @staticmethod
  @overload(QSize, QImage.Format)
  def create(size: QSize, format: QImage.Format) -> Optional[QImageData]:
    """
    Calls Qt's 'QImageData *QImageData::create(const QSize &size,
    QImage::Format format)'.

    Qt's own words: https://doc.qt.io/qt-6/qimagedata.html#create

    Parameters
    ----------

    size : QSize
      Passed on as a value: Qt reads the C++ QSize, which stays Python's own.

    format : QImage.Format
      Passed on as its number.

    Returns
    -------

    Optional[QImageData]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QImageData *QImageData::create(const QSize &size, QImage::Format
    #      format)
    address = Rituals.callFrom(
        'QtGui', 'ritual_ZN10QImageData6createERK5QSizeN6QImage6FormatE',
        CuteMixin._valueOf(size), format.value,
    )
    return QImageData._cuteAt(address)

  @staticmethod
  @overload(int, int, int, QImage.Format, bool)
  @overload(int, int, int, QImage.Format, bool, int)
  @overload(int, int, int, QImage.Format, bool, NoneType)
  @overload(int, int, int, QImage.Format, bool, int, object)
  @overload(int, int, int, QImage.Format, bool, NoneType, object)
  def create(
      w: int,
      h: int,
      bpl: int,
      format: QImage.Format,
      readOnly: bool,
      cleanupFunction: Optional[int] = None,
      cleanupInfo: object = None,
  ) -> Tuple[Optional[QImageData], int]:
    """
    Calls Qt's 'QImageData *QImageData::create(uchar *data, int w, int h,
    qsizetype bpl, QImage::Format format, bool readOnly,
    QImageCleanupFunction cleanupFunction, void *cleanupInfo)'.

    Qt's own words: https://doc.qt.io/qt-6/qimagedata.html#create

    Parameters
    ----------

    w : int
      Passed on as it is.

    h : int
      Passed on as it is.

    bpl : int
      Passed on as it is.

    format : QImage.Format
      Passed on as its number.

    readOnly : bool
      Passed on as it is.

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

    Returns
    -------

    Tuple[Optional[QImageData], int]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object. Then what Qt left in 'data'.
    """
    #  QImageData *QImageData::create(uchar *data, int w, int h, qsizetype
    #      bpl, QImage::Format format, bool readOnly, QImageCleanupFunction
    #      cleanupFunction, void *cleanupInfo)
    cleanupInfo = CuteMixin._memoryOf(cleanupInfo, None, True)
    data = ctypes.c_ubyte()
    address = Rituals.callFrom(
        'QtGui',
        'ritual_ZN10QImageData6createEPhiixN6QImage6FormatEbPFvPvES3_',
        ctypes.addressof(data), w, h, bpl, format.value, readOnly,
        cleanupFunction, cleanupInfo[0],
    )
    given = QImageData._cuteAt(address)
    return given, data.value

  @staticmethod
  @overload(QImage)
  def get(img: QImage) -> Optional[QImageData]:
    """
    Calls Qt's 'QImageData *QImageData::get(QImage &img)'.

    Qt's own words: https://doc.qt.io/qt-6/qimagedata.html#get

    Parameters
    ----------

    img : QImage
      Passed on as the address of its C++ object, which Qt reads and may
      change: the change is seen in the object.

    Returns
    -------

    Optional[QImageData]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QImageData *QImageData::get(QImage &img)
    address = Rituals.callFrom(
        'QtGui', 'ritual_ZN10QImageData3getER6QImage',
        CuteMixin._addressOf(img),
    )
    return QImageData._cuteAt(address)

  @staticmethod
  @overload(int, int, int)
  def calculateImageParameters(
      width: int,
      height: int,
      depth: int,
  ) -> ImageSizeParameters:
    """
    Calls Qt's 'ImageSizeParameters
    QImageData::calculateImageParameters(qsizetype width, qsizetype height,
    qsizetype depth)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qimagedata.html#calculateImageParameters

    Parameters
    ----------

    width : int
      Passed on as it is.

    height : int
      Passed on as it is.

    depth : int
      Passed on as it is.

    Returns
    -------

    ImageSizeParameters
      A new cute QImageData::ImageSizeParameters around the copy Qt gave
      back. Python owns it.
    """
    #  ImageSizeParameters QImageData::calculateImageParameters(qsizetype
    #      width, qsizetype height, qsizetype depth)
    address = Rituals.callFrom(
        'QtGui', 'ritual_ZN10QImageData24calculateImageParametersExxx',
        width, height, depth,
    )
    return QImageData.ImageSizeParameters._cuteOwning(address)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QImageData'

  #  Qt's '~QImageData()'. Naming it makes this a value class: Python owns
  #  every C++ QImageData behind a cute one, and removes it by this ritual.
  __delete_ritual__ = 'ritual_ZN10QImageDataD1Ev'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QImageData, each read and written by rituals of
  #  its own. A member that is a value of a class is read in place: what
  #  reading it gives stands for the member itself, so a change made through
  #  it changes this object, as in C++. One that cannot be changed has no
  #  function writing it, and writing it is refused.
  ref = Field()
  width = Field()
  height = Field()
  depth = Field()
  nbytes = Field()
  devicePixelRatio = Field()
  colortable = Field()
  format = Field()
  bytes_per_line = Field()
  ser_no = Field()
  detach_no = Field()
  dpmx = Field()
  dpmy = Field()
  offset = Field()
  own_data = Field()
  ro_data = Field()
  has_alpha_clut = Field()
  is_cached = Field()
  cleanupFunction = Field()
  cleanupInfo = Field()
  text = Field()
  paintEngine = Field()
  colorSpace = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @ref.GET
  def _getRef(self) -> QAtomicInt:
    """
    Reads Qt's data member 'QAtomicInt QImageData::ref' in place: what it
    gives stands for the member itself, and a change made through it changes
    this QImageData. It keeps this object alive while it is held.
    """
    #  reads the data member QAtomicInt QImageData::ref
    address = self.uglySide.call('ritual_get_10QImageData3ref')
    from ..QtCore import QAtomicInt
    return QAtomicInt._cuteInside(address, self)

  @width.GET
  def _getWidth(self) -> int:
    """
    Reads Qt's data member 'int QImageData::width'.
    """
    #  reads the data member int QImageData::width
    return self.uglySide.call('ritual_get_10QImageData5width')

  @height.GET
  def _getHeight(self) -> int:
    """
    Reads Qt's data member 'int QImageData::height'.
    """
    #  reads the data member int QImageData::height
    return self.uglySide.call('ritual_get_10QImageData6height')

  @depth.GET
  def _getDepth(self) -> int:
    """
    Reads Qt's data member 'int QImageData::depth'.
    """
    #  reads the data member int QImageData::depth
    return self.uglySide.call('ritual_get_10QImageData5depth')

  @nbytes.GET
  def _getNbytes(self) -> int:
    """
    Reads Qt's data member 'qsizetype QImageData::nbytes'.
    """
    #  reads the data member qsizetype QImageData::nbytes
    return self.uglySide.call('ritual_get_10QImageData6nbytes')

  @devicePixelRatio.GET
  def _getDevicePixelRatio(self) -> float:
    """
    Reads Qt's data member 'qreal QImageData::devicePixelRatio'.
    """
    #  reads the data member qreal QImageData::devicePixelRatio
    return self.uglySide.call('ritual_get_10QImageData16devicePixelRatio')

  @colortable.GET
  def _getColortable(self) -> QList['quint32']:
    """
    Reads Qt's data member 'QList<QRgb> QImageData::colortable' in place:
    what it gives stands for the member itself, and a change made through it
    changes this QImageData. It keeps this object alive while it is held.
    """
    #  reads the data member QList<QRgb> QImageData::colortable
    address = self.uglySide.call('ritual_get_10QImageData10colortable')
    return QList['quint32']._cuteInside(address, self)

  @format.GET
  def _getFormat(self) -> QImage.Format:
    """
    Reads Qt's data member 'QImage::Format QImageData::format'.
    """
    #  reads the data member QImage::Format QImageData::format
    return QImage.Format(self.uglySide.call(
        'ritual_get_10QImageData6format',
    ))

  @bytes_per_line.GET
  def _getBytes_per_line(self) -> int:
    """
    Reads Qt's data member 'qsizetype QImageData::bytes_per_line'.
    """
    #  reads the data member qsizetype QImageData::bytes_per_line
    return self.uglySide.call('ritual_get_10QImageData14bytes_per_line')

  @ser_no.GET
  def _getSer_no(self) -> int:
    """
    Reads Qt's data member 'int QImageData::ser_no'.
    """
    #  reads the data member int QImageData::ser_no
    return self.uglySide.call('ritual_get_10QImageData6ser_no')

  @detach_no.GET
  def _getDetach_no(self) -> int:
    """
    Reads Qt's data member 'int QImageData::detach_no'.
    """
    #  reads the data member int QImageData::detach_no
    return self.uglySide.call('ritual_get_10QImageData9detach_no')

  @dpmx.GET
  def _getDpmx(self) -> float:
    """
    Reads Qt's data member 'qreal QImageData::dpmx'.
    """
    #  reads the data member qreal QImageData::dpmx
    return self.uglySide.call('ritual_get_10QImageData4dpmx')

  @dpmy.GET
  def _getDpmy(self) -> float:
    """
    Reads Qt's data member 'qreal QImageData::dpmy'.
    """
    #  reads the data member qreal QImageData::dpmy
    return self.uglySide.call('ritual_get_10QImageData4dpmy')

  @offset.GET
  def _getOffset(self) -> QPoint:
    """
    Reads Qt's data member 'QPoint QImageData::offset' in place: what it
    gives stands for the member itself, and a change made through it changes
    this QImageData. It keeps this object alive while it is held.
    """
    #  reads the data member QPoint QImageData::offset
    address = self.uglySide.call('ritual_get_10QImageData6offset')
    from ..QtCore import QPoint
    return QPoint._cuteInside(address, self)

  @own_data.GET
  def _getOwn_data(self) -> int:
    """
    Reads Qt's data member 'uint QImageData::own_data'.
    """
    #  reads the data member uint QImageData::own_data
    return self.uglySide.call('ritual_get_10QImageData8own_data')

  @ro_data.GET
  def _getRo_data(self) -> int:
    """
    Reads Qt's data member 'uint QImageData::ro_data'.
    """
    #  reads the data member uint QImageData::ro_data
    return self.uglySide.call('ritual_get_10QImageData7ro_data')

  @has_alpha_clut.GET
  def _getHas_alpha_clut(self) -> int:
    """
    Reads Qt's data member 'uint QImageData::has_alpha_clut'.
    """
    #  reads the data member uint QImageData::has_alpha_clut
    return self.uglySide.call('ritual_get_10QImageData14has_alpha_clut')

  @is_cached.GET
  def _getIs_cached(self) -> int:
    """
    Reads Qt's data member 'uint QImageData::is_cached'.
    """
    #  reads the data member uint QImageData::is_cached
    return self.uglySide.call('ritual_get_10QImageData9is_cached')

  @cleanupFunction.GET
  def _getCleanupFunction(self) -> Optional[int]:
    """
    Reads Qt's data member 'QImageCleanupFunction
    QImageData::cleanupFunction'.
    """
    #  reads the data member QImageCleanupFunction
    #      QImageData::cleanupFunction
    return self.uglySide.call('ritual_get_10QImageData15cleanupFunction')

  @cleanupInfo.GET
  def _getCleanupInfo(self) -> Optional[int]:
    """
    Reads Qt's data member 'void * QImageData::cleanupInfo'.
    """
    #  reads the data member void * QImageData::cleanupInfo
    return self.uglySide.call('ritual_get_10QImageData11cleanupInfo')

  @text.GET
  def _getText(self) -> QMap[str, str]:
    """
    Reads Qt's data member 'QMap<QString, QString> QImageData::text' in
    place: what it gives stands for the member itself, and a change made
    through it changes this QImageData. It keeps this object alive while it
    is held.
    """
    #  reads the data member QMap<QString, QString> QImageData::text
    address = self.uglySide.call('ritual_get_10QImageData4text')
    return QMap[str, str]._cuteInside(address, self)

  @paintEngine.GET
  def _getPaintEngine(self) -> Optional[QPaintEngine]:
    """
    Reads Qt's data member 'QPaintEngine * QImageData::paintEngine'.
    """
    #  reads the data member QPaintEngine * QImageData::paintEngine
    address = self.uglySide.call('ritual_get_10QImageData11paintEngine')
    from . import QPaintEngine
    return QPaintEngine._cuteAt(address)

  @colorSpace.GET
  def _getColorSpace(self) -> QColorSpace:
    """
    Reads Qt's data member 'QColorSpace QImageData::colorSpace' in place:
    what it gives stands for the member itself, and a change made through it
    changes this QImageData. It keeps this object alive while it is held.
    """
    #  reads the data member QColorSpace QImageData::colorSpace
    address = self.uglySide.call('ritual_get_10QImageData10colorSpace')
    from . import QColorSpace
    return QColorSpace._cuteInside(address, self)

  def checkForAlphaPixels(self) -> bool:
    """
    Calls Qt's 'bool QImageData::checkForAlphaPixels() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qimagedata.html#checkForAlphaPixels
    """
    #  bool QImageData::checkForAlphaPixels() const
    return self.uglySide.call(
        'ritual_ZNK10QImageData19checkForAlphaPixelsEv',
    )

  @overload(QImage, QImageWriter, int)
  @overload(QImage, NoneType, int)
  @overload(NoneType, QImageWriter, int)
  @overload(NoneType, NoneType, int)
  def doImageIO(
      self,
      image: Optional[QImage],
      io: Optional[QImageWriter],
      quality: int,
  ) -> bool:
    """
    Calls Qt's 'bool QImageData::doImageIO(const QImage *image, QImageWriter
    *io, int quality) const'.

    Qt's own words: https://doc.qt.io/qt-6/qimagedata.html#doImageIO

    Parameters
    ----------

    image : Optional[QImage]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    io : Optional[QImageWriter]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    quality : int
      Passed on as it is.
    """
    #  bool QImageData::doImageIO(const QImage *image, QImageWriter *io, int
    #      quality) const
    return self.uglySide.call(
        'ritual_ZNK10QImageData9doImageIOEPK6QImageP12QImageWriteri',
        self._addressOf(image), self._addressOf(io), quality,
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @ref.SET
  def _setRef(self, value: QAtomicInt) -> None:
    """
    Writes Qt's data member 'QAtomicInt QImageData::ref'. Anything but what
    the member holds is refused with 'TypeException'.
    """
    from ..QtCore import QAtomicInt
    if not isinstance(value, QAtomicInt):
      raise TypeException('ref', value, QAtomicInt)
    #  writes the data member QAtomicInt QImageData::ref
    self.uglySide.call('ritual_set_10QImageData3ref', self._valueOf(value))

  @width.SET
  def _setWidth(self, value: int) -> None:
    """
    Writes Qt's data member 'int QImageData::width'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('width', value, int)
    #  writes the data member int QImageData::width
    self.uglySide.call('ritual_set_10QImageData5width', value)

  @height.SET
  def _setHeight(self, value: int) -> None:
    """
    Writes Qt's data member 'int QImageData::height'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('height', value, int)
    #  writes the data member int QImageData::height
    self.uglySide.call('ritual_set_10QImageData6height', value)

  @depth.SET
  def _setDepth(self, value: int) -> None:
    """
    Writes Qt's data member 'int QImageData::depth'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('depth', value, int)
    #  writes the data member int QImageData::depth
    self.uglySide.call('ritual_set_10QImageData5depth', value)

  @nbytes.SET
  def _setNbytes(self, value: int) -> None:
    """
    Writes Qt's data member 'qsizetype QImageData::nbytes'. Anything but what
    the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('nbytes', value, int)
    #  writes the data member qsizetype QImageData::nbytes
    self.uglySide.call('ritual_set_10QImageData6nbytes', value)

  @devicePixelRatio.SET
  def _setDevicePixelRatio(self, value: float) -> None:
    """
    Writes Qt's data member 'qreal QImageData::devicePixelRatio'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (int, float)):
      raise TypeException('devicePixelRatio', value, int, float)
    #  writes the data member qreal QImageData::devicePixelRatio
    self.uglySide.call('ritual_set_10QImageData16devicePixelRatio', value)

  @colortable.SET
  def _setColortable(self, value: QList['quint32']) -> None:
    """
    Writes Qt's data member 'QList<QRgb> QImageData::colortable'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    if isinstance(value, (list, tuple)):
      value = QList['quint32'](value)
    if not isinstance(value, QList['quint32']):
      raise TypeException('colortable', value, QList['quint32'])
    #  writes the data member QList<QRgb> QImageData::colortable
    self.uglySide.call(
        'ritual_set_10QImageData10colortable', self._valueOf(value),
    )

  @format.SET
  def _setFormat(self, value: QImage.Format) -> None:
    """
    Writes Qt's data member 'QImage::Format QImageData::format'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, QImage.Format):
      raise TypeException('format', value, QImage.Format)
    #  writes the data member QImage::Format QImageData::format
    self.uglySide.call('ritual_set_10QImageData6format', value.value)

  @bytes_per_line.SET
  def _setBytes_per_line(self, value: int) -> None:
    """
    Writes Qt's data member 'qsizetype QImageData::bytes_per_line'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('bytes_per_line', value, int)
    #  writes the data member qsizetype QImageData::bytes_per_line
    self.uglySide.call('ritual_set_10QImageData14bytes_per_line', value)

  @ser_no.SET
  def _setSer_no(self, value: int) -> None:
    """
    Writes Qt's data member 'int QImageData::ser_no'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('ser_no', value, int)
    #  writes the data member int QImageData::ser_no
    self.uglySide.call('ritual_set_10QImageData6ser_no', value)

  @detach_no.SET
  def _setDetach_no(self, value: int) -> None:
    """
    Writes Qt's data member 'int QImageData::detach_no'. Anything but what
    the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('detach_no', value, int)
    #  writes the data member int QImageData::detach_no
    self.uglySide.call('ritual_set_10QImageData9detach_no', value)

  @dpmx.SET
  def _setDpmx(self, value: float) -> None:
    """
    Writes Qt's data member 'qreal QImageData::dpmx'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (int, float)):
      raise TypeException('dpmx', value, int, float)
    #  writes the data member qreal QImageData::dpmx
    self.uglySide.call('ritual_set_10QImageData4dpmx', value)

  @dpmy.SET
  def _setDpmy(self, value: float) -> None:
    """
    Writes Qt's data member 'qreal QImageData::dpmy'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (int, float)):
      raise TypeException('dpmy', value, int, float)
    #  writes the data member qreal QImageData::dpmy
    self.uglySide.call('ritual_set_10QImageData4dpmy', value)

  @offset.SET
  def _setOffset(self, value: QPoint) -> None:
    """
    Writes Qt's data member 'QPoint QImageData::offset'. Anything but what
    the member holds is refused with 'TypeException'.
    """
    from ..QtCore import QPoint
    if not isinstance(value, QPoint):
      raise TypeException('offset', value, QPoint)
    #  writes the data member QPoint QImageData::offset
    self.uglySide.call(
        'ritual_set_10QImageData6offset', self._valueOf(value),
    )

  @own_data.SET
  def _setOwn_data(self, value: int) -> None:
    """
    Writes Qt's data member 'uint QImageData::own_data'. Anything but what
    the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('own_data', value, int)
    #  writes the data member uint QImageData::own_data
    self.uglySide.call('ritual_set_10QImageData8own_data', value)

  @ro_data.SET
  def _setRo_data(self, value: int) -> None:
    """
    Writes Qt's data member 'uint QImageData::ro_data'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('ro_data', value, int)
    #  writes the data member uint QImageData::ro_data
    self.uglySide.call('ritual_set_10QImageData7ro_data', value)

  @has_alpha_clut.SET
  def _setHas_alpha_clut(self, value: int) -> None:
    """
    Writes Qt's data member 'uint QImageData::has_alpha_clut'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('has_alpha_clut', value, int)
    #  writes the data member uint QImageData::has_alpha_clut
    self.uglySide.call('ritual_set_10QImageData14has_alpha_clut', value)

  @is_cached.SET
  def _setIs_cached(self, value: int) -> None:
    """
    Writes Qt's data member 'uint QImageData::is_cached'. Anything but what
    the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('is_cached', value, int)
    #  writes the data member uint QImageData::is_cached
    self.uglySide.call('ritual_set_10QImageData9is_cached', value)

  @text.SET
  def _setText(self, value: QMap[str, str]) -> None:
    """
    Writes Qt's data member 'QMap<QString, QString> QImageData::text'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if isinstance(value, (list, tuple)):
      value = QMap[str, str](value)
    if not isinstance(value, QMap[str, str]):
      raise TypeException('text', value, QMap[str, str])
    #  writes the data member QMap<QString, QString> QImageData::text
    self.uglySide.call('ritual_set_10QImageData4text', self._valueOf(value))

  @paintEngine.SET
  def _setPaintEngine(self, value: QPaintEngine) -> None:
    """
    Writes Qt's data member 'QPaintEngine * QImageData::paintEngine'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    from . import QPaintEngine
    if not isinstance(value, (QPaintEngine, NoneType)):
      raise TypeException('paintEngine', value, QPaintEngine, NoneType)
    #  writes the data member QPaintEngine * QImageData::paintEngine
    self.uglySide.call(
        'ritual_set_10QImageData11paintEngine', self._addressOf(value),
    )

  @colorSpace.SET
  def _setColorSpace(self, value: QColorSpace) -> None:
    """
    Writes Qt's data member 'QColorSpace QImageData::colorSpace'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    from . import QColorSpace
    if not isinstance(value, QColorSpace):
      raise TypeException('colorSpace', value, QColorSpace)
    #  writes the data member QColorSpace QImageData::colorSpace
    self.uglySide.call(
        'ritual_set_10QImageData10colorSpace', self._valueOf(value),
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __copy__(self) -> QImageData:
    """
    Gives a new QImageData made by Qt's copy constructor: a C++ QImageData of
    its own, which Python owns, holding what this one holds.
    """
    return QImageData(self)

  def __deepcopy__(self, memo: dict) -> QImageData:
    """As '__copy__': C++ copies a QImageData whole."""
    return QImageData(self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload()
  def __init__(self) -> None:
    """
    Notes what was given, for Qt's 'QImageData::QImageData()', which is
    called at the first use.

    Qt's own words: https://doc.qt.io/qt-6/qimagedata.html#QImageData
    """
    #  QImageData::QImageData()
    self._noteCreation(QImageData, lambda: Rituals.callFrom(
        'QtGui', 'ritual_ZN10QImageDataC1Ev',
    ))

  @overload(THIS)
  def __init__(self, other: QImageData) -> None:
    """
    Notes what was given, for Qt's 'QImageData::QImageData(const QImageData
    &other)', which is called at the first use.

    Qt's own words: https://doc.qt.io/qt-6/qimagedata.html#QImageData

    Parameters
    ----------

    other : QImageData
      Passed on as a value: Qt reads the C++ QImageData, which stays Python's
      own.
    """
    #  QImageData::QImageData(const QImageData &other)
    self._noteCreation(QImageData, lambda: Rituals.callFrom(
        'QtGui', 'ritual_ZN10QImageDataC1ERKS_', self._valueOf(other),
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

  @overload(QImage.Format, Qt.ImageConversionFlags)
  def convertInPlace(
      self,
      newFormat: QImage.Format,
      flags: Qt.ImageConversionFlags,
  ) -> bool:
    """
    Calls Qt's 'bool QImageData::convertInPlace(QImage::Format newFormat,
    Qt::ImageConversionFlags a1)'.

    Qt's own words: https://doc.qt.io/qt-6/qimagedata.html#convertInPlace

    Parameters
    ----------

    newFormat : QImage.Format
      Passed on as its number.

    flags : Qt.ImageConversionFlags
      Passed on as its number.
    """
    #  bool QImageData::convertInPlace(QImage::Format newFormat,
    #      Qt::ImageConversionFlags a1)
    return self.uglySide.call(
        'ritual_ZN10QImageData14convertInPlaceEN6QImage6FormatE6QFlagsIN2Qt'
        '19ImageConversionFlagEE',
        newFormat.value, flags.value,
    )
