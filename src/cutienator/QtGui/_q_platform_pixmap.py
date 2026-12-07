"""
QPlatformPixmap binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtGui/6.12.0/QtGui/qpa/qplatformpixmap.h, Qt 6.12.0. Changes made here are
#  lost.
from __future__ import annotations

import ctypes
from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.dispatch import abstract, overload
from worktoy.desc import Field
from worktoy.keenum import Kee
from worktoy.waitaminute import TypeException

from ..cute import CuteNum, WAIT
from ..occult import Rituals
from ..QtCore import Qt, QSharedData
from . import QPaintDevice

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Optional

  from ..QtCore import QRect
  from . import QBitmap, QColor, QImage, QImageReader, QPaintEngine, QPixmap
  from . import QTransform
else:
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  QBitmap = WAIT['QBitmap']
  QColor = WAIT['QColor']
  QImage = WAIT['QImage']
  QImageReader = WAIT['QImageReader']
  QRect = WAIT['QRect']
  QTransform = WAIT['QTransform']

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class QPlatformPixmap(QSharedData):
  """
  The cute side of Qt's QPlatformPixmap: a plain Python object standing in
  front of one C++ QPlatformPixmap.

  It is built on the cute 'QSharedData', as Qt's QPlatformPixmap is built on
  Qt's QSharedData, and has everything that class has.

  What exists
  -----------

  Every function of Qt's QPlatformPixmap that has a ritual and that Python
  can call so far, 33 names in all: 'createCompatiblePlatformPixmap',
  'resize', 'fromImage', 'fromImageInPlace', 'fromImageReader', 'fromFile',
  'fromData', 'copy', 'scroll', 'metric', 'fill', 'mask', 'setMask',
  'hasAlphaChannel', 'transformed', 'toImage', 'paintEngine', 'serialNumber',
  'pixelType', 'classId', 'devicePixelRatio', 'setDevicePixelRatio',
  'buffer', 'width', 'height', 'colorCount', 'depth', 'isNull', 'cacheKey',
  'create', 'setSerialNumber', 'setDetachNumber', 'callDestructionHooks'. It
  can be made from Python, in 1 way; see '__init__'. The data members of Qt's
  QPlatformPixmap that Python can read are attributes, 9 in all: 'w', 'h',
  'd', 'is_null', 'detach_no', 'type', 'id', 'ser_no', 'is_cached'; see the
  section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QPlatformPixmap::~QPlatformPixmap()': the destructor: Python never
    removes a C++ QPlatformPixmap.

  What to expect
  --------------

  - The C++ QPlatformPixmap is created at the first use, not by
    'QPlatformPixmap(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++ QPlatformPixmap.
  - A class of a program built on QPlatformPixmap writes a function of
    '__virtual_functions__' in the shape of the cute function of its name.
    Where Qt hands text as C has it, it is handed a 'str'; where Qt hands
    memory, an address as a whole number, bytes as 'bytes', or memory to fill
    as a memoryview for the call alone; a number Qt takes back through its
    address it gives back after its result. See 'CuteMixin._turnHanded'.
  """

  #  The enums Qt writes inside QPlatformPixmap, each a class in here as in
  #  C++, and the names Qt has for the combinations of its flags enums.

  class ClassId(CuteNum):
    """
    The enum 'QPlatformPixmap::ClassId' of Qt, with the 5 names Qt gives in
    it.
    """

    RasterClass = Kee[int](0)
    DirectFBClass = Kee[int](1)
    BlitterClass = Kee[int](2)
    Direct2DClass = Kee[int](3)
    CustomClass = Kee[int](1024)

  class PixelType(CuteNum):
    """
    The enum 'QPlatformPixmap::PixelType' of Qt, with the 2 names Qt gives in
    it.
    """

    PixmapType = Kee[int](0)
    BitmapType = Kee[int](1)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @staticmethod
  @overload(int, int, PixelType)
  def create(w: int, h: int, type: PixelType) -> Optional[QPlatformPixmap]:
    """
    Calls Qt's 'QPlatformPixmap *QPlatformPixmap::create(int w, int h,
    PixelType type)'.

    Qt's own words: https://doc.qt.io/qt-6/qplatformpixmap.html#create

    Parameters
    ----------

    w : int
      Passed on as it is.

    h : int
      Passed on as it is.

    type : PixelType
      Passed on as its number.

    Returns
    -------

    Optional[QPlatformPixmap]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QPlatformPixmap *QPlatformPixmap::create(int w, int h, PixelType type)
    address = Rituals.callFrom(
        'QtGui', 'ritual_ZN15QPlatformPixmap6createEiiNS_9PixelTypeE',
        w, h, type.value,
    )
    return QPlatformPixmap._cuteAt(address)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QPlatformPixmap'

  #  A C++ QPlatformPixmap Python makes is of a Cute++ class, in which Python
  #  can take functions over. This ritual hands one over; see
  #  'CuteMixin._takeOver'.
  __take_ritual__ = 'ritual_take_QPlatformPixmap'

  #  The functions Qt calls itself that QPlatformPixmap is the first to
  #  declare. A class of a program built on it can write one anew, and Qt
  #  then calls that. For each name: the key C++ knows the function by, what
  #  it gives, and what it takes.
  __virtual_functions__ = {
      'createCompatiblePlatformPixmap': (
          ('_ZNK15QPlatformPixmap30createCompatiblePlatformPixmapEv',
           ('address', 'address', 'QtGui:QPlatformPixmap'),
           ()),
      ),
      'resize': (
          ('_ZN15QPlatformPixmap6resizeEii',
           ('nothing', 'nothing', ''),
           (
               ('int', 'number', ''),
               ('int', 'number', ''),
           )),
      ),
      'fromImage': (
          ('_ZN15QPlatformPixmap9fromImageERK6QImage6QFlagsIN2Qt19ImageConv'
           'ersionFlagEE',
           ('nothing', 'nothing', ''),
           (
               ('address', 'value', 'QtGui:QImage'),
               ('int', 'flags', 'QtCore:Qt.ImageConversionFlag'),
           )),
      ),
      'fromImageInPlace': (
          ('_ZN15QPlatformPixmap16fromImageInPlaceER6QImage6QFlagsIN2Qt19Im'
           'ageConversionFlagEE',
           ('nothing', 'nothing', ''),
           (
               ('address', 'address', 'QtGui:QImage'),
               ('int', 'flags', 'QtCore:Qt.ImageConversionFlag'),
           )),
      ),
      'fromImageReader': (
          ('_ZN15QPlatformPixmap15fromImageReaderEP12QImageReader6QFlagsIN2'
           'Qt19ImageConversionFlagEE',
           ('nothing', 'nothing', ''),
           (
               ('address', 'address', 'QtGui:QImageReader'),
               ('int', 'flags', 'QtCore:Qt.ImageConversionFlag'),
           )),
      ),
      'fromFile': (
          ('_ZN15QPlatformPixmap8fromFileERK7QStringPKc6QFlagsIN2Qt19ImageC'
           'onversionFlagEE',
           ('bool', 'number', ''),
           (
               ('address', 'text', ''),
               ('address', 'chars', ''),
               ('int', 'flags', 'QtCore:Qt.ImageConversionFlag'),
           )),
      ),
      'fromData': (
          ('_ZN15QPlatformPixmap8fromDataEPKhjPKc6QFlagsIN2Qt19ImageConvers'
           'ionFlagEE',
           ('bool', 'number', ''),
           (
               ('address', 'bytes', '1'),
               ('unsigned int', 'number', ''),
               ('address', 'chars', ''),
               ('int', 'flags', 'QtCore:Qt.ImageConversionFlag'),
           )),
      ),
      'copy': (
          ('_ZN15QPlatformPixmap4copyEPKS_RK5QRect',
           ('nothing', 'nothing', ''),
           (
               ('address', 'address', 'QtGui:QPlatformPixmap'),
               ('address', 'value', 'QtCore:QRect'),
           )),
      ),
      'scroll': (
          ('_ZN15QPlatformPixmap6scrollEiiRK5QRect',
           ('bool', 'number', ''),
           (
               ('int', 'number', ''),
               ('int', 'number', ''),
               ('address', 'value', 'QtCore:QRect'),
           )),
      ),
      'metric': (
          ('_ZNK15QPlatformPixmap6metricEN12QPaintDevice17PaintDeviceMetric'
           'E',
           ('int', 'number', ''),
           (
               ('int', 'enum', 'QtGui:QPaintDevice.PaintDeviceMetric'),
           )),
      ),
      'fill': (
          ('_ZN15QPlatformPixmap4fillERK6QColor',
           ('nothing', 'nothing', ''),
           (
               ('address', 'value', 'QtGui:QColor'),
           )),
      ),
      'mask': (
          ('_ZNK15QPlatformPixmap4maskEv',
           ('address', 'value', 'QtGui:QBitmap'),
           ()),
      ),
      'setMask': (
          ('_ZN15QPlatformPixmap7setMaskERK7QBitmap',
           ('nothing', 'nothing', ''),
           (
               ('address', 'value', 'QtGui:QBitmap'),
           )),
      ),
      'hasAlphaChannel': (
          ('_ZNK15QPlatformPixmap15hasAlphaChannelEv',
           ('bool', 'number', ''),
           ()),
      ),
      'transformed': (
          ('_ZNK15QPlatformPixmap11transformedERK10QTransformN2Qt18Transfor'
           'mationModeE',
           ('address', 'value', 'QtGui:QPixmap'),
           (
               ('address', 'value', 'QtGui:QTransform'),
               ('int', 'enum', 'QtCore:Qt.TransformationMode'),
           )),
      ),
      'toImage': (
          ('_ZNK15QPlatformPixmap7toImageEv',
           ('address', 'value', 'QtGui:QImage'),
           ()),
          ('_ZNK15QPlatformPixmap7toImageERK5QRect',
           ('address', 'value', 'QtGui:QImage'),
           (
               ('address', 'value', 'QtCore:QRect'),
           )),
      ),
      'paintEngine': (
          ('_ZNK15QPlatformPixmap11paintEngineEv',
           ('address', 'address', 'QtGui:QPaintEngine'),
           ()),
      ),
      'devicePixelRatio': (
          ('_ZNK15QPlatformPixmap16devicePixelRatioEv',
           ('double', 'number', ''),
           ()),
      ),
      'setDevicePixelRatio': (
          ('_ZN15QPlatformPixmap19setDevicePixelRatioEd',
           ('nothing', 'nothing', ''),
           (
               ('double', 'number', ''),
           )),
      ),
      'buffer': (
          ('_ZN15QPlatformPixmap6bufferEv',
           ('address', 'address', 'QtGui:QImage'),
           ()),
      ),
  }

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QPlatformPixmap, each read and written by
  #  rituals of its own. A member that is a value of a class is read in
  #  place: what reading it gives stands for the member itself, so a change
  #  made through it changes this object, as in C++. One that cannot be
  #  changed has no function writing it, and writing it is refused.
  w = Field()
  h = Field()
  d = Field()
  is_null = Field()
  detach_no = Field()
  type = Field()
  id = Field()
  ser_no = Field()
  is_cached = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @w.GET
  def _getW(self) -> int:
    """
    Reads Qt's data member 'int QPlatformPixmap::w'.
    """
    #  reads the data member int QPlatformPixmap::w
    return self.uglySide.call('ritual_get_15QPlatformPixmap1w')

  @h.GET
  def _getH(self) -> int:
    """
    Reads Qt's data member 'int QPlatformPixmap::h'.
    """
    #  reads the data member int QPlatformPixmap::h
    return self.uglySide.call('ritual_get_15QPlatformPixmap1h')

  @d.GET
  def _getD(self) -> int:
    """
    Reads Qt's data member 'int QPlatformPixmap::d'.
    """
    #  reads the data member int QPlatformPixmap::d
    return self.uglySide.call('ritual_get_15QPlatformPixmap1d')

  @is_null.GET
  def _getIs_null(self) -> bool:
    """
    Reads Qt's data member 'bool QPlatformPixmap::is_null'.
    """
    #  reads the data member bool QPlatformPixmap::is_null
    return self.uglySide.call('ritual_get_15QPlatformPixmap7is_null')

  @detach_no.GET
  def _getDetach_no(self) -> int:
    """
    Reads Qt's data member 'int QPlatformPixmap::detach_no'.
    """
    #  reads the data member int QPlatformPixmap::detach_no
    return self.uglySide.call('ritual_get_15QPlatformPixmap9detach_no')

  @type.GET
  def _getType(self) -> PixelType:
    """
    Reads Qt's data member 'QPlatformPixmap::PixelType
    QPlatformPixmap::type'.
    """
    #  reads the data member PixelType QPlatformPixmap::type
    return QPlatformPixmap.PixelType(self.uglySide.call(
        'ritual_get_15QPlatformPixmap4type',
    ))

  @id.GET
  def _getId(self) -> int:
    """
    Reads Qt's data member 'int QPlatformPixmap::id'.
    """
    #  reads the data member int QPlatformPixmap::id
    return self.uglySide.call('ritual_get_15QPlatformPixmap2id')

  @ser_no.GET
  def _getSer_no(self) -> int:
    """
    Reads Qt's data member 'int QPlatformPixmap::ser_no'.
    """
    #  reads the data member int QPlatformPixmap::ser_no
    return self.uglySide.call('ritual_get_15QPlatformPixmap6ser_no')

  @is_cached.GET
  def _getIs_cached(self) -> int:
    """
    Reads Qt's data member 'uint QPlatformPixmap::is_cached'.
    """
    #  reads the data member uint QPlatformPixmap::is_cached
    return self.uglySide.call('ritual_get_15QPlatformPixmap9is_cached')

  def createCompatiblePlatformPixmap(self) -> Optional[QPlatformPixmap]:
    """
    Calls Qt's 'QPlatformPixmap
    *QPlatformPixmap::createCompatiblePlatformPixmap() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qplatformpixmap.html

    Returns
    -------

    Optional[QPlatformPixmap]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QPlatformPixmap *QPlatformPixmap::createCompatiblePlatformPixmap()
    #      const
    ritual = 'ritual_ZNK15QPlatformPixmap30createCompatiblePlatformPixmapEv'
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZNK15QPlatformPixmap30createCompatiblePlatformPixmapE'
          'v')
    address = self.uglySide.call(ritual)
    return QPlatformPixmap._cuteAt(address)

  @overload(QPaintDevice.PaintDeviceMetric)
  @abstract
  def metric(self, metric: QPaintDevice.PaintDeviceMetric) -> int:
    """
    Qt's 'int QPlatformPixmap::metric(QPaintDevice::PaintDeviceMetric metric)
    const', an abstract method: a class built on QPlatformPixmap writes it,
    and Qt calls what it wrote. worktoy's '@abstract' makes no object of a
    class that leaves it unwritten.

    Qt's own words: https://doc.qt.io/qt-6/qplatformpixmap.html#metric

    Parameters
    ----------

    metric : QPaintDevice.PaintDeviceMetric
      Passed on as its number.
    """

  def mask(self) -> QBitmap:
    """
    Calls Qt's 'QBitmap QPlatformPixmap::mask() const'.

    Qt's own words: https://doc.qt.io/qt-6/qplatformpixmap.html#mask

    Returns
    -------

    QBitmap
      A new cute QBitmap around the copy Qt gave back. Python owns it.
    """
    #  QBitmap QPlatformPixmap::mask() const
    ritual = 'ritual_ZNK15QPlatformPixmap4maskEv'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZNK15QPlatformPixmap4maskEv'
    address = self.uglySide.call(ritual)
    from . import QBitmap
    return QBitmap._cuteOwning(address)

  @abstract
  def hasAlphaChannel(self) -> bool:
    """
    Qt's 'bool QPlatformPixmap::hasAlphaChannel() const', an abstract method:
    a class built on QPlatformPixmap writes it, and Qt calls what it wrote.
    worktoy's '@abstract' makes no object of a class that leaves it
    unwritten.

    Qt's own words:
    https://doc.qt.io/qt-6/qplatformpixmap.html#hasAlphaChannel
    """

  @overload(QTransform, Qt.TransformationMode)
  def transformed(
      self,
      matrix: QTransform,
      mode: Qt.TransformationMode,
  ) -> QPixmap:
    """
    Calls Qt's 'QPixmap QPlatformPixmap::transformed(const QTransform
    &matrix, Qt::TransformationMode mode) const'.

    Qt's own words: https://doc.qt.io/qt-6/qplatformpixmap.html#transformed

    Parameters
    ----------

    matrix : QTransform
      Passed on as a value: Qt reads the C++ QTransform, which stays Python's
      own.

    mode : Qt.TransformationMode
      Passed on as its number.

    Returns
    -------

    QPixmap
      A new cute QPixmap around the copy Qt gave back. Python owns it.
    """
    #  QPixmap QPlatformPixmap::transformed(const QTransform &matrix,
    #      Qt::TransformationMode mode) const
    ritual = (
        'ritual_ZNK15QPlatformPixmap11transformedERK10QTransformN2Qt18Trans'
        'formationModeE')
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZNK15QPlatformPixmap11transformedERK10QTransformN2Qt1'
          '8TransformationModeE')
    address = self.uglySide.call(ritual, self._valueOf(matrix), mode.value)
    from . import QPixmap
    return QPixmap._cuteOwning(address)

  @overload()
  @abstract
  def toImage(self) -> QImage:
    """
    Qt's 'QImage QPlatformPixmap::toImage() const', an abstract method: a
    class built on QPlatformPixmap writes it, and Qt calls what it wrote.
    worktoy's '@abstract' makes no object of a class that leaves it
    unwritten.

    Qt's own words: https://doc.qt.io/qt-6/qplatformpixmap.html#toImage

    Returns
    -------

    QImage
      A new cute QImage around the copy Qt gave back. Python owns it.
    """

  @overload(QRect)
  def toImage(self, rect: QRect) -> QImage:
    """
    Calls Qt's 'QImage QPlatformPixmap::toImage(const QRect &rect) const'.

    Qt's own words: https://doc.qt.io/qt-6/qplatformpixmap.html#toImage

    Parameters
    ----------

    rect : QRect
      Passed on as a value: Qt reads the C++ QRect, which stays Python's own.

    Returns
    -------

    QImage
      A new cute QImage around the copy Qt gave back. Python owns it.
    """
    #  QImage QPlatformPixmap::toImage(const QRect &rect) const
    ritual = 'ritual_ZNK15QPlatformPixmap7toImageERK5QRect'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZNK15QPlatformPixmap7toImageERK5QRect'
    address = self.uglySide.call(ritual, self._valueOf(rect))
    from . import QImage
    return QImage._cuteOwning(address)

  @abstract
  def paintEngine(self) -> Optional[QPaintEngine]:
    """
    Qt's 'QPaintEngine *QPlatformPixmap::paintEngine() const', an abstract
    method: a class built on QPlatformPixmap writes it, and Qt calls what it
    wrote. worktoy's '@abstract' makes no object of a class that leaves it
    unwritten.

    Qt's own words: https://doc.qt.io/qt-6/qplatformpixmap.html#paintEngine

    Returns
    -------

    Optional[QPaintEngine]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """

  def serialNumber(self) -> int:
    """
    Calls Qt's 'int QPlatformPixmap::serialNumber() const'.

    Qt's own words: https://doc.qt.io/qt-6/qplatformpixmap.html#serialNumber
    """
    #  int QPlatformPixmap::serialNumber() const
    return self.uglySide.call('ritual_ZNK15QPlatformPixmap12serialNumberEv')

  def pixelType(self) -> PixelType:
    """
    Calls Qt's 'PixelType QPlatformPixmap::pixelType() const'.

    Qt's own words: https://doc.qt.io/qt-6/qplatformpixmap.html#pixelType

    Returns
    -------

    PixelType
      The member standing for the number Qt gave back. For a number Qt gives
      no name it is the member without a name that 'PixelType(number)' gives.
    """
    #  PixelType QPlatformPixmap::pixelType() const
    return QPlatformPixmap.PixelType(self.uglySide.call(
        'ritual_ZNK15QPlatformPixmap9pixelTypeEv',
    ))

  def classId(self) -> ClassId:
    """
    Calls Qt's 'ClassId QPlatformPixmap::classId() const'.

    Qt's own words: https://doc.qt.io/qt-6/qplatformpixmap.html#classId

    Returns
    -------

    ClassId
      The member standing for the number Qt gave back. For a number Qt gives
      no name it is the member without a name that 'ClassId(number)' gives.
    """
    #  ClassId QPlatformPixmap::classId() const
    return QPlatformPixmap.ClassId(self.uglySide.call(
        'ritual_ZNK15QPlatformPixmap7classIdEv',
    ))

  @abstract
  def devicePixelRatio(self) -> float:
    """
    Qt's 'qreal QPlatformPixmap::devicePixelRatio() const', an abstract
    method: a class built on QPlatformPixmap writes it, and Qt calls what it
    wrote. worktoy's '@abstract' makes no object of a class that leaves it
    unwritten.

    Qt's own words:
    https://doc.qt.io/qt-6/qplatformpixmap.html#devicePixelRatio
    """

  def width(self) -> int:
    """
    Calls Qt's 'int QPlatformPixmap::width() const'.

    Qt's own words: https://doc.qt.io/qt-6/qplatformpixmap.html#width
    """
    #  int QPlatformPixmap::width() const
    return self.uglySide.call('ritual_ZNK15QPlatformPixmap5widthEv')

  def height(self) -> int:
    """
    Calls Qt's 'int QPlatformPixmap::height() const'.

    Qt's own words: https://doc.qt.io/qt-6/qplatformpixmap.html#height
    """
    #  int QPlatformPixmap::height() const
    return self.uglySide.call('ritual_ZNK15QPlatformPixmap6heightEv')

  def colorCount(self) -> int:
    """
    Calls Qt's 'int QPlatformPixmap::colorCount() const'.

    Qt's own words: https://doc.qt.io/qt-6/qplatformpixmap.html#colorCount
    """
    #  int QPlatformPixmap::colorCount() const
    return self.uglySide.call('ritual_ZNK15QPlatformPixmap10colorCountEv')

  def depth(self) -> int:
    """
    Calls Qt's 'int QPlatformPixmap::depth() const'.

    Qt's own words: https://doc.qt.io/qt-6/qplatformpixmap.html#depth
    """
    #  int QPlatformPixmap::depth() const
    return self.uglySide.call('ritual_ZNK15QPlatformPixmap5depthEv')

  def isNull(self) -> bool:
    """
    Calls Qt's 'bool QPlatformPixmap::isNull() const'.

    Qt's own words: https://doc.qt.io/qt-6/qplatformpixmap.html#isNull
    """
    #  bool QPlatformPixmap::isNull() const
    return self.uglySide.call('ritual_ZNK15QPlatformPixmap6isNullEv')

  def cacheKey(self) -> int:
    """
    Calls Qt's 'qint64 QPlatformPixmap::cacheKey() const'.

    Qt's own words: https://doc.qt.io/qt-6/qplatformpixmap.html#cacheKey
    """
    #  qint64 QPlatformPixmap::cacheKey() const
    return self.uglySide.call('ritual_ZNK15QPlatformPixmap8cacheKeyEv')

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @w.SET
  def _setW(self, value: int) -> None:
    """
    Writes Qt's data member 'int QPlatformPixmap::w'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('w', value, int)
    #  writes the data member int QPlatformPixmap::w
    self.uglySide.call('ritual_set_15QPlatformPixmap1w', value)

  @h.SET
  def _setH(self, value: int) -> None:
    """
    Writes Qt's data member 'int QPlatformPixmap::h'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('h', value, int)
    #  writes the data member int QPlatformPixmap::h
    self.uglySide.call('ritual_set_15QPlatformPixmap1h', value)

  @d.SET
  def _setD(self, value: int) -> None:
    """
    Writes Qt's data member 'int QPlatformPixmap::d'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('d', value, int)
    #  writes the data member int QPlatformPixmap::d
    self.uglySide.call('ritual_set_15QPlatformPixmap1d', value)

  @is_null.SET
  def _setIs_null(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool QPlatformPixmap::is_null'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('is_null', value, bool)
    #  writes the data member bool QPlatformPixmap::is_null
    self.uglySide.call('ritual_set_15QPlatformPixmap7is_null', value)

  @detach_no.SET
  def _setDetach_no(self, value: int) -> None:
    """
    Writes Qt's data member 'int QPlatformPixmap::detach_no'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('detach_no', value, int)
    #  writes the data member int QPlatformPixmap::detach_no
    self.uglySide.call('ritual_set_15QPlatformPixmap9detach_no', value)

  @type.SET
  def _setType(self, value: PixelType) -> None:
    """
    Writes Qt's data member 'QPlatformPixmap::PixelType
    QPlatformPixmap::type'. Anything but what the member holds is refused
    with 'TypeException'.
    """
    if not isinstance(value, QPlatformPixmap.PixelType):
      raise TypeException('type', value, QPlatformPixmap.PixelType)
    #  writes the data member PixelType QPlatformPixmap::type
    self.uglySide.call('ritual_set_15QPlatformPixmap4type', value.value)

  @id.SET
  def _setId(self, value: int) -> None:
    """
    Writes Qt's data member 'int QPlatformPixmap::id'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('id', value, int)
    #  writes the data member int QPlatformPixmap::id
    self.uglySide.call('ritual_set_15QPlatformPixmap2id', value)

  @ser_no.SET
  def _setSer_no(self, value: int) -> None:
    """
    Writes Qt's data member 'int QPlatformPixmap::ser_no'. Anything but what
    the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('ser_no', value, int)
    #  writes the data member int QPlatformPixmap::ser_no
    self.uglySide.call('ritual_set_15QPlatformPixmap6ser_no', value)

  @is_cached.SET
  def _setIs_cached(self, value: int) -> None:
    """
    Writes Qt's data member 'uint QPlatformPixmap::is_cached'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('is_cached', value, int)
    #  writes the data member uint QPlatformPixmap::is_cached
    self.uglySide.call('ritual_set_15QPlatformPixmap9is_cached', value)

  @overload(QBitmap)
  def setMask(self, mask: QBitmap) -> None:
    """
    Calls Qt's 'void QPlatformPixmap::setMask(const QBitmap &mask)'.

    Qt's own words: https://doc.qt.io/qt-6/qplatformpixmap.html#setMask

    Parameters
    ----------

    mask : QBitmap
      Passed on as a value: Qt reads the C++ QBitmap, which stays Python's
      own.
    """
    #  void QPlatformPixmap::setMask(const QBitmap &mask)
    ritual = 'ritual_ZN15QPlatformPixmap7setMaskERK7QBitmap'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZN15QPlatformPixmap7setMaskERK7QBitmap'
    self.uglySide.call(ritual, self._valueOf(mask))

  @overload(float)
  @abstract
  def setDevicePixelRatio(self, scaleFactor: float) -> None:
    """
    Qt's 'void QPlatformPixmap::setDevicePixelRatio(qreal scaleFactor)', an
    abstract method: a class built on QPlatformPixmap writes it, and Qt calls
    what it wrote. worktoy's '@abstract' makes no object of a class that
    leaves it unwritten.

    Qt's own words:
    https://doc.qt.io/qt-6/qplatformpixmap.html#setDevicePixelRatio

    Parameters
    ----------

    scaleFactor : float
      Passed on as it is.
    """

  @overload(int)
  def setSerialNumber(self, serNo: int) -> None:
    """
    Calls Qt's 'void QPlatformPixmap::setSerialNumber(int serNo)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qplatformpixmap.html#setSerialNumber

    Parameters
    ----------

    serNo : int
      Passed on as it is.
    """
    #  void QPlatformPixmap::setSerialNumber(int serNo)
    self.uglySide.call(
        'ritual_ZN15QPlatformPixmap15setSerialNumberEi', serNo,
    )

  @overload(int)
  def setDetachNumber(self, detNo: int) -> None:
    """
    Calls Qt's 'void QPlatformPixmap::setDetachNumber(int detNo)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qplatformpixmap.html#setDetachNumber

    Parameters
    ----------

    detNo : int
      Passed on as it is.
    """
    #  void QPlatformPixmap::setDetachNumber(int detNo)
    self.uglySide.call(
        'ritual_ZN15QPlatformPixmap15setDetachNumberEi', detNo,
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

  @overload(PixelType, int)
  def __init__(self, pixelType: PixelType, classId: int) -> None:
    """
    Notes what was given, for Qt's
    'QPlatformPixmap::QPlatformPixmap(PixelType pixelType, int classId)',
    which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qplatformpixmap.html#QPlatformPixmap

    Parameters
    ----------

    pixelType : PixelType
      Passed on as its number.

    classId : int
      Passed on as it is.
    """
    #  QPlatformPixmap::QPlatformPixmap(PixelType pixelType, int classId)
    self._noteCreation(QPlatformPixmap, lambda: Rituals.callFrom(
        'QtGui', 'ritual_ZN15QPlatformPixmapC1ENS_9PixelTypeEi',
        pixelType.value, classId,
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

  @overload(int, int)
  @abstract
  def resize(self, width: int, height: int) -> None:
    """
    Qt's 'void QPlatformPixmap::resize(int width, int height)', an abstract
    method: a class built on QPlatformPixmap writes it, and Qt calls what it
    wrote. worktoy's '@abstract' makes no object of a class that leaves it
    unwritten.

    Qt's own words: https://doc.qt.io/qt-6/qplatformpixmap.html#resize

    Parameters
    ----------

    width : int
      Passed on as it is.

    height : int
      Passed on as it is.
    """

  @overload(QImage, Qt.ImageConversionFlags)
  @abstract
  def fromImage(self, image: QImage, flags: Qt.ImageConversionFlags) -> None:
    """
    Qt's 'void QPlatformPixmap::fromImage(const QImage &image,
    Qt::ImageConversionFlags flags)', an abstract method: a class built on
    QPlatformPixmap writes it, and Qt calls what it wrote. worktoy's
    '@abstract' makes no object of a class that leaves it unwritten.

    Qt's own words: https://doc.qt.io/qt-6/qplatformpixmap.html#fromImage

    Parameters
    ----------

    image : QImage
      Passed on as a value: Qt reads the C++ QImage, which stays Python's
      own.

    flags : Qt.ImageConversionFlags
      Passed on as its number.
    """

  @overload(QImage, Qt.ImageConversionFlags)
  def fromImageInPlace(
      self,
      image: QImage,
      flags: Qt.ImageConversionFlags,
  ) -> None:
    """
    Calls Qt's 'void QPlatformPixmap::fromImageInPlace(QImage &image,
    Qt::ImageConversionFlags flags)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qplatformpixmap.html#fromImageInPlace

    Parameters
    ----------

    image : QImage
      Passed on as the address of its C++ object, which Qt reads and may
      change: the change is seen in the object.

    flags : Qt.ImageConversionFlags
      Passed on as its number.
    """
    #  void QPlatformPixmap::fromImageInPlace(QImage &image,
    #      Qt::ImageConversionFlags flags)
    ritual = (
        'ritual_ZN15QPlatformPixmap16fromImageInPlaceER6QImage6QFlagsIN2Qt1'
        '9ImageConversionFlagEE')
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZN15QPlatformPixmap16fromImageInPlaceER6QImage6QFlags'
          'IN2Qt19ImageConversionFlagEE')
    self.uglySide.call(ritual, self._addressOf(image), flags.value)

  @overload(QImageReader, Qt.ImageConversionFlags)
  @overload(NoneType, Qt.ImageConversionFlags)
  def fromImageReader(
      self,
      imageReader: Optional[QImageReader],
      flags: Qt.ImageConversionFlags,
  ) -> None:
    """
    Calls Qt's 'void QPlatformPixmap::fromImageReader(QImageReader
    *imageReader, Qt::ImageConversionFlags flags)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qplatformpixmap.html#fromImageReader

    Parameters
    ----------

    imageReader : Optional[QImageReader]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    flags : Qt.ImageConversionFlags
      Passed on as its number.
    """
    #  void QPlatformPixmap::fromImageReader(QImageReader *imageReader,
    #      Qt::ImageConversionFlags flags)
    ritual = (
        'ritual_ZN15QPlatformPixmap15fromImageReaderEP12QImageReader6QFlags'
        'IN2Qt19ImageConversionFlagEE')
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZN15QPlatformPixmap15fromImageReaderEP12QImageReader6'
          'QFlagsIN2Qt19ImageConversionFlagEE')
    self.uglySide.call(ritual, self._addressOf(imageReader), flags.value)

  @overload(str, str, Qt.ImageConversionFlags)
  @overload(str, NoneType, Qt.ImageConversionFlags)
  def fromFile(
      self,
      filename: str,
      format: Optional[str],
      flags: Qt.ImageConversionFlags,
  ) -> bool:
    """
    Calls Qt's 'bool QPlatformPixmap::fromFile(const QString &filename, const
    char *format, Qt::ImageConversionFlags flags)'.

    Qt's own words: https://doc.qt.io/qt-6/qplatformpixmap.html#fromFile

    Parameters
    ----------

    filename : str
      Passed on as it is: a QString is made of it for the call.

    format : Optional[str]
      Passed on as the bytes of the text. None is passed on as no text.

    flags : Qt.ImageConversionFlags
      Passed on as its number.
    """
    #  bool QPlatformPixmap::fromFile(const QString &filename, const char
    #      *format, Qt::ImageConversionFlags flags)
    ritual = (
        'ritual_ZN15QPlatformPixmap8fromFileERK7QStringPKc6QFlagsIN2Qt19Ima'
        'geConversionFlagEE')
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZN15QPlatformPixmap8fromFileERK7QStringPKc6QFlagsIN2Q'
          't19ImageConversionFlagEE')
    return self.uglySide.call(
        ritual, filename, self._bytesOf(format), flags.value,
    )

  @overload(object, int, str, Qt.ImageConversionFlags)
  @overload(object, int, NoneType, Qt.ImageConversionFlags)
  def fromData(
      self,
      buffer: object,
      len: int,
      format: Optional[str],
      flags: Qt.ImageConversionFlags,
  ) -> bool:
    """
    Calls Qt's 'bool QPlatformPixmap::fromData(const uchar *buffer, uint len,
    const char *format, Qt::ImageConversionFlags flags)'.

    Qt's own words: https://doc.qt.io/qt-6/qplatformpixmap.html#fromData

    Parameters
    ----------

    buffer : object
      Memory Qt reads: any object with the buffer protocol, as bytes, a
      bytearray, a memoryview or an array.array. Qt is handed where it begins
      and reads as much as it needs, as in C++. A list or tuple of numbers is
      made into numbers as C has them for the call. An int is taken as an
      address and passed on as it is, and None as no address.

    len : int
      Passed on as it is.

    format : Optional[str]
      Passed on as the bytes of the text. None is passed on as no text.

    flags : Qt.ImageConversionFlags
      Passed on as its number.
    """
    #  bool QPlatformPixmap::fromData(const uchar *buffer, uint len, const
    #      char *format, Qt::ImageConversionFlags flags)
    buffer = self._memoryOf(buffer, ctypes.c_ubyte, False)
    ritual = (
        'ritual_ZN15QPlatformPixmap8fromDataEPKhjPKc6QFlagsIN2Qt19ImageConv'
        'ersionFlagEE')
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZN15QPlatformPixmap8fromDataEPKhjPKc6QFlagsIN2Qt19Ima'
          'geConversionFlagEE')
    return self.uglySide.call(
        ritual, buffer[0], len, self._bytesOf(format), flags.value,
    )

  @overload(THIS, QRect)
  @overload(NoneType, QRect)
  def copy(self, data: Optional[QPlatformPixmap], rect: QRect) -> None:
    """
    Calls Qt's 'void QPlatformPixmap::copy(const QPlatformPixmap *data, const
    QRect &rect)'.

    Qt's own words: https://doc.qt.io/qt-6/qplatformpixmap.html#copy

    Parameters
    ----------

    data : Optional[QPlatformPixmap]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    rect : QRect
      Passed on as a value: Qt reads the C++ QRect, which stays Python's own.
    """
    #  void QPlatformPixmap::copy(const QPlatformPixmap *data, const QRect
    #      &rect)
    ritual = 'ritual_ZN15QPlatformPixmap4copyEPKS_RK5QRect'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZN15QPlatformPixmap4copyEPKS_RK5QRect'
    self.uglySide.call(ritual, self._addressOf(data), self._valueOf(rect))

  @overload(int, int, QRect)
  def scroll(self, dx: int, dy: int, rect: QRect) -> bool:
    """
    Calls Qt's 'bool QPlatformPixmap::scroll(int dx, int dy, const QRect
    &rect)'.

    Qt's own words: https://doc.qt.io/qt-6/qplatformpixmap.html#scroll

    Parameters
    ----------

    dx : int
      Passed on as it is.

    dy : int
      Passed on as it is.

    rect : QRect
      Passed on as a value: Qt reads the C++ QRect, which stays Python's own.
    """
    #  bool QPlatformPixmap::scroll(int dx, int dy, const QRect &rect)
    ritual = 'ritual_ZN15QPlatformPixmap6scrollEiiRK5QRect'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZN15QPlatformPixmap6scrollEiiRK5QRect'
    return self.uglySide.call(ritual, dx, dy, self._valueOf(rect))

  @overload(QColor)
  @abstract
  def fill(self, color: QColor) -> None:
    """
    Qt's 'void QPlatformPixmap::fill(const QColor &color)', an abstract
    method: a class built on QPlatformPixmap writes it, and Qt calls what it
    wrote. worktoy's '@abstract' makes no object of a class that leaves it
    unwritten.

    Qt's own words: https://doc.qt.io/qt-6/qplatformpixmap.html#fill

    Parameters
    ----------

    color : QColor
      Passed on as a value: Qt reads the C++ QColor, which stays Python's
      own.
    """

  def buffer(self) -> Optional[QImage]:
    """
    Calls Qt's 'QImage *QPlatformPixmap::buffer()'.

    Qt's own words: https://doc.qt.io/qt-6/qplatformpixmap.html#buffer

    Returns
    -------

    Optional[QImage]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QImage *QPlatformPixmap::buffer()
    ritual = 'ritual_ZN15QPlatformPixmap6bufferEv'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZN15QPlatformPixmap6bufferEv'
    address = self.uglySide.call(ritual)
    from . import QImage
    return QImage._cuteAt(address)

  def callDestructionHooks(self) -> None:
    """
    Calls Qt's 'void QPlatformPixmap::callDestructionHooks()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qplatformpixmap.html#callDestructionHooks
    """
    #  void QPlatformPixmap::callDestructionHooks()
    self.uglySide.call('ritual_ZN15QPlatformPixmap20callDestructionHooksEv')
