"""
QPlatformPixmap binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by hand on 2026-12-15, whole, and kept by hand; see
#  bin/dev_tooling/by_hand.txt. Qt declares QPlatformPixmap in
#  'qpa/qplatformpixmap.h', a folder of headers ClassGenerator writes no
#  class file for.
from __future__ import annotations

import ctypes
import weakref
from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.dispatch import overload
from worktoy.keenum import Kee

from ..cute import CuteMixin, CuteNum, MetaCute, WAIT
from ..occult import Rituals
from ..QtCore import Qt
from . import QPaintDevice

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Any, Optional

  from ..QtCore import QRect
  from . import QBitmap, QColor, QImage, QImageReader, QPaintEngine, QPixmap
  from . import QTransform
else:
  #  The cute classes the signatures below name, each brought in by the
  #  program that uses it; see 'WAIT'.
  QBitmap = WAIT['QBitmap']
  QColor = WAIT['QColor']
  QImage = WAIT['QImage']
  QImageReader = WAIT['QImageReader']
  QRect = WAIT['QRect']
  QTransform = WAIT['QTransform']

#  The class of None, for a signature that takes None in the place of text.
NoneType = type(None)


class QPlatformPixmap(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's QPlatformPixmap: what the platform of Qt (the part of
  it that talks to X11, Wayland, macOS or Windows) has behind a QPixmap, the
  picture itself:

    pixmap = QPixmap('picture.png')
    side = pixmap.handle()
    side.buffer().pixelColor(0, 0)  # read where it lies, with no copy

  An eldritch class: a program cannot make one with 'QPlatformPixmap()', and
  Qt hands them out, by its public 'QPixmap.handle()', and by 'create' here,
  which asks the platform for a new one. 'QPixmap(side)' makes a QPixmap of
  one.

  What exists
  -----------

  Every function Qt's QPlatformPixmap offers a program, 30 names in all:
  'create', 'createCompatiblePlatformPixmap', 'resize', 'fromImage',
  'fromImageInPlace', 'fromImageReader', 'fromFile', 'fromData', 'copy',
  'scroll', 'metric', 'fill', 'mask', 'setMask', 'hasAlphaChannel',
  'transformed', 'toImage' in two forms, 'paintEngine', 'serialNumber',
  'pixelType', 'classId', 'devicePixelRatio', 'setDevicePixelRatio',
  'buffer', 'width', 'height', 'colorCount', 'depth', 'isNull' and
  'cacheKey', and the enumerating classes 'PixelType' and 'ClassId'.

  What is left out, and why
  -------------------------

  - Qt's constructor, 'setSerialNumber', 'setDetachNumber' and
    'callDestructionHooks': they are for a class of C++ built on this one, as
    each platform of Qt has its own.

  What to expect
  --------------

  - Qt counts who holds a QPlatformPixmap, and the cute object is one of
    them: the C++ object stays for as long as it does, also once the QPixmap
    is gone.
  - A change made here is a change of every QPixmap that shares it, and Qt
    gives none of them a picture of its own first, nor a new 'cacheKey()'
    after a 'fill' or a 'scroll'. A change made by a QPixmap, painting on it
    among them, goes the other way about: 'QPixmap.isDetached()' is False
    while the cute object is held, so the QPixmap gets a new QPlatformPixmap
    first, and this one keeps the picture as it was.
  - While a QPainter paints on 'buffer()', everything that puts another
    picture in its place raises 'RuntimeError': the painter would go on
    painting in memory that is gone, and the program ends.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++. None is refused where Qt reads what it is handed
    without looking.
  """

  #  The enumerating classes Qt writes inside QPlatformPixmap, each a class
  #  in here as in C++.

  class PixelType(CuteNum):
    """
    Qt's 'QPlatformPixmap::PixelType', with the 2 names Qt gives in it: what
    a pixel is. One of 'PixmapType' is a color, one of 'BitmapType' is set or
    not, as those of a QBitmap.
    """

    PixmapType = Kee[int](0)
    BitmapType = Kee[int](1)

  class ClassId(CuteNum):
    """
    Qt's 'QPlatformPixmap::ClassId', with the 5 names Qt gives in it: which
    class of the platform it is. 'RasterClass' keeps the picture in a QImage,
    which 'buffer' gives. The classes of a platform of its own begin at
    'CustomClass', and one with a number Qt gives no name has that number for
    a name.
    """

    RasterClass = Kee[int](0)
    DirectFBClass = Kee[int](1)
    BlitterClass = Kee[int](2)
    Direct2DClass = Kee[int](3)
    CustomClass = Kee[int](1024)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @staticmethod
  @overload(int, int, PixelType)
  def create(w: int, h: int, type: PixelType) -> QPlatformPixmap:
    """
    Calls Qt's 'QPlatformPixmap *QPlatformPixmap::create(int w, int h,
    PixelType type)': a new one of the platform the program runs on, which
    holds whatever lies in its memory until 'fill'.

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

    QPlatformPixmap
      A new cute object standing for what Qt gave back, which goes with it
      where no QPixmap was made of it.

    Raises
    ------

    RuntimeError
      There is no QGuiApplication: Qt ends the program then.
    """
    #  QPlatformPixmap *QPlatformPixmap::create(int w, int h, PixelType type)
    return QPlatformPixmap._cuteMade(
        Rituals.callFrom(
            'QtGui', 'ritual_cute_platform_pixmap_create', w, h, type.value),
        'create')

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QPlatformPixmap'

  #  A program may use a QPlatformPixmap and may not make one of its own: the
  #  class is abstract in C++, and each platform of Qt has its own built on
  #  it. So calling the class raises 'EldritchError'; see
  #  'MetaCute.isEldritch'.
  __eldritch_class__ = True

  #  The tag of the rituals for the pointer of C++ that counts, one of which
  #  each cute object holds; see 'CuteMixin._cuteShared'.
  __pointer_tag__ = 'QPlatformPixmap__esdp_QPlatformPixmap'

  #  Fallback Variables

  #  Private Variables
  #  The cute object 'paintEngine' gave last, held weakly; see
  #  '_letEngineGo'.
  __given_engine__ = None  # type: Optional[object]

  #  Public Variables

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def createCompatiblePlatformPixmap(self) -> QPlatformPixmap:
    """
    Calls Qt's 'QPlatformPixmap
    *QPlatformPixmap::createCompatiblePlatformPixmap() const': a new one of
    the same class and the same 'pixelType()', with no size yet; see
    'resize'.

    Returns
    -------

    QPlatformPixmap
      A new cute object standing for what Qt gave back, which goes with it
      where no QPixmap was made of it.

    Raises
    ------

    RuntimeError
      There is no QGuiApplication.
    """
    #  QPlatformPixmap *QPlatformPixmap::createCompatiblePlatformPixmap()
    #      const
    return self._cuteMade(
        self.uglySide.call('ritual_cute_platform_pixmap_create_compatible'),
        'createCompatiblePlatformPixmap')

  @overload(QPaintDevice.PaintDeviceMetric)
  def metric(self, metric: QPaintDevice.PaintDeviceMetric) -> int:
    """
    Calls Qt's 'int QPlatformPixmap::metric(QPaintDevice::PaintDeviceMetric
    metric) const': one measure of the picture, as
    'QPaintDevice.PaintDeviceMetric.PdmWidth'.

    Parameters
    ----------

    metric : QPaintDevice.PaintDeviceMetric
      Passed on as its number.
    """
    #  int QPlatformPixmap::metric(QPaintDevice::PaintDeviceMetric metric)
    #      const
    return self.uglySide.call(
        'ritual_cute_platform_pixmap_metric', metric.value)

  def mask(self) -> QBitmap:
    """
    Calls Qt's 'QBitmap QPlatformPixmap::mask() const': which pixels are not
    wholly see-through.

    Returns
    -------

    QBitmap
      A new cute QBitmap around the copy Qt gave back. Python owns it. Null
      where 'hasAlphaChannel()' is False.
    """
    #  QBitmap QPlatformPixmap::mask() const
    address = self.uglySide.call('ritual_cute_platform_pixmap_mask')
    from . import QBitmap
    return QBitmap._cuteOwning(address)

  def hasAlphaChannel(self) -> bool:
    """
    Calls Qt's 'bool QPlatformPixmap::hasAlphaChannel() const': whether a
    pixel can be see-through.
    """
    #  bool QPlatformPixmap::hasAlphaChannel() const
    return self.uglySide.call(
        'ritual_cute_platform_pixmap_has_alpha_channel')

  @overload(QTransform, Qt.TransformationMode)
  def transformed(
      self, matrix: QTransform, mode: Qt.TransformationMode,
  ) -> QPixmap:
    """
    Calls Qt's 'QPixmap QPlatformPixmap::transformed(const QTransform
    &matrix, Qt::TransformationMode mode) const': the picture turned, scaled
    or sheared, as 'QPixmap.transformed'.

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
    address = self.uglySide.call(
        'ritual_cute_platform_pixmap_transformed',
        self._valueOf(matrix), mode.value)
    from . import QPixmap
    return QPixmap._cuteOwning(address)

  @overload()
  def toImage(self) -> QImage:
    """
    Calls Qt's 'QImage QPlatformPixmap::toImage() const': the whole picture.

    Returns
    -------

    QImage
      A new cute QImage, which Python owns. It shares the pixels until one of
      the two is changed.
    """
    #  QImage QPlatformPixmap::toImage() const
    address = self.uglySide.call('ritual_cute_platform_pixmap_to_image')
    from . import QImage
    return QImage._cuteOwning(address)

  @overload(QRect)
  def toImage(self, rect: QRect) -> QImage:
    """
    Calls Qt's 'QImage QPlatformPixmap::toImage(const QRect &rect) const':
    the part of the picture within a rectangle.

    Parameters
    ----------

    rect : QRect
      Passed on as a value: Qt reads the C++ QRect, which stays Python's own.
      'QRect()' is the whole picture.

    Returns
    -------

    QImage
      A new cute QImage with pixels of its own, which Python owns: what Qt
      gives may read the memory of the picture, which the next 'resize'
      removes, so it is copied here.
    """
    #  QImage QPlatformPixmap::toImage(const QRect &rect) const
    address = self.uglySide.call(
        'ritual_cute_platform_pixmap_to_image_of_rect', self._valueOf(rect))
    from . import QImage
    return QImage._cuteOwning(address)

  def paintEngine(self) -> Optional[QPaintEngine]:
    """
    Calls Qt's 'QPaintEngine *QPlatformPixmap::paintEngine() const': what
    paints on the picture for a QPainter.

    Returns
    -------

    Optional[QPaintEngine]
      The cute object standing for what Qt gave back, which holds this one.
      None where there is no picture. Qt removes it as another picture takes
      the place of this one, as by 'resize'; every call on it then raises
      'RuntimeError'.
    """
    #  QPaintEngine *QPlatformPixmap::paintEngine() const
    address = self.uglySide.call('ritual_cute_platform_pixmap_paint_engine')
    from . import QPaintEngine
    engine = QPaintEngine._cuteOf(address, self)
    if engine is not None:
      self.__given_engine__ = weakref.ref(engine)
    return engine

  def serialNumber(self) -> int:
    """
    Calls Qt's 'int QPlatformPixmap::serialNumber() const': a number each
    new picture gets, a part of 'cacheKey'.
    """
    #  int QPlatformPixmap::serialNumber() const
    return self.uglySide.call('ritual_cute_platform_pixmap_serial_number')

  def pixelType(self) -> PixelType:
    """
    Calls Qt's 'PixelType QPlatformPixmap::pixelType() const': what a pixel
    is.
    """
    #  PixelType QPlatformPixmap::pixelType() const
    return QPlatformPixmap.PixelType(self.uglySide.call(
        'ritual_cute_platform_pixmap_pixel_type'))

  def classId(self) -> ClassId:
    """
    Calls Qt's 'ClassId QPlatformPixmap::classId() const': which class of the
    platform it is.
    """
    #  ClassId QPlatformPixmap::classId() const
    return QPlatformPixmap.ClassId(self.uglySide.call(
        'ritual_cute_platform_pixmap_class_id'))

  def devicePixelRatio(self) -> float:
    """
    Calls Qt's 'qreal QPlatformPixmap::devicePixelRatio() const': how many
    pixels of the picture make one pixel that does not depend on the screen.
    """
    #  qreal QPlatformPixmap::devicePixelRatio() const
    return self.uglySide.call(
        'ritual_cute_platform_pixmap_device_pixel_ratio')

  def buffer(self) -> Optional[QImage]:
    """
    Calls Qt's 'QImage *QPlatformPixmap::buffer()': the QImage the picture is
    kept in, itself and no copy of it, to read or to paint on.

    Returns
    -------

    Optional[QImage]
      The cute object standing for the QImage inside this one, which it
      holds: what changes it changes the picture. Its size and its format are
      to stay as they are, as Qt has noted both. None where the platform
      keeps the picture in no QImage.
    """
    #  QImage *QPlatformPixmap::buffer()
    address = self.uglySide.call('ritual_cute_platform_pixmap_buffer')
    if address is None:
      return None
    from . import QImage
    return QImage._cuteInside(address, self)

  def width(self) -> int:
    """
    Calls Qt's 'int QPlatformPixmap::width() const', in pixels of the
    picture.
    """
    #  int QPlatformPixmap::width() const
    return self.uglySide.call('ritual_cute_platform_pixmap_width')

  def height(self) -> int:
    """
    Calls Qt's 'int QPlatformPixmap::height() const', in pixels of the
    picture.
    """
    #  int QPlatformPixmap::height() const
    return self.uglySide.call('ritual_cute_platform_pixmap_height')

  def colorCount(self) -> int:
    """
    Calls Qt's 'int QPlatformPixmap::colorCount() const': how many colors the
    table of the picture has, 0 for one whose pixels are colors.
    """
    #  int QPlatformPixmap::colorCount() const
    return self.uglySide.call('ritual_cute_platform_pixmap_color_count')

  def depth(self) -> int:
    """
    Calls Qt's 'int QPlatformPixmap::depth() const': how many bits a pixel
    has.
    """
    #  int QPlatformPixmap::depth() const
    return self.uglySide.call('ritual_cute_platform_pixmap_depth')

  def isNull(self) -> bool:
    """
    Calls Qt's 'bool QPlatformPixmap::isNull() const': whether it has no
    pixel.
    """
    #  bool QPlatformPixmap::isNull() const
    return self.uglySide.call('ritual_cute_platform_pixmap_is_null')

  def cacheKey(self) -> int:
    """
    Calls Qt's 'qint64 QPlatformPixmap::cacheKey() const': what
    'QPixmap.cacheKey()' of a QPixmap of it gives.
    """
    #  qint64 QPlatformPixmap::cacheKey() const
    return self.uglySide.call('ritual_cute_platform_pixmap_cache_key')

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload(QBitmap)
  def setMask(self, mask: QBitmap) -> None:
    """
    Calls Qt's 'void QPlatformPixmap::setMask(const QBitmap &mask)': every
    pixel the mask does not have set is made see-through.

    Parameters
    ----------

    mask : QBitmap
      Passed on as a value: Qt reads the C++ QBitmap, which stays Python's
      own. A null one makes every pixel of the picture one that cannot be
      see-through.

    Raises
    ------

    ValueError
      The mask is of another size: Qt would read past its end.

    RuntimeError
      A QPainter paints on 'buffer()'.
    """
    #  void QPlatformPixmap::setMask(const QBitmap &mask)
    self._checkUnpainted('setMask')
    size = (mask.width(), mask.height())
    own = (self.width(), self.height())
    if not mask.isNull() and size != own:
      infoSpec = """QPlatformPixmap.setMask takes a mask of the size of the
      picture, %d by %d, or a null one, not one of %d by %d."""
      info = infoSpec % (*own, *size)
      raise ValueError(' '.join(info.split()))
    self.uglySide.call(
        'ritual_cute_platform_pixmap_set_mask', self._valueOf(mask))
    self._letEngineGo('setMask')

  @overload(float)
  def setDevicePixelRatio(self, scaleFactor: float) -> None:
    """
    Calls Qt's 'void QPlatformPixmap::setDevicePixelRatio(qreal
    scaleFactor)'.

    Parameters
    ----------

    scaleFactor : float
      Passed on as it is.
    """
    #  void QPlatformPixmap::setDevicePixelRatio(qreal scaleFactor)
    self.uglySide.call(
        'ritual_cute_platform_pixmap_set_device_pixel_ratio', scaleFactor)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  DOMAIN SPECIFIC  # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @classmethod
  def _cuteMade(
      cls, held: Optional[int], name: str,
  ) -> QPlatformPixmap:
    """
    Gives the cute object standing for a QPlatformPixmap Qt just made, of
    which a ritual gave a pointer that counts.

    Parameters
    ----------

    held : Optional[int]
      The address of the pointer, or None where the ritual made nothing.

    name : str
      The function called, for the message.

    Raises
    ------

    RuntimeError
      The ritual made nothing, as there is no QGuiApplication.
    """
    if held is None:
      infoSpec = """QPlatformPixmap.%s asks the platform of Qt for a new one,
      and there is none before a QGuiApplication is made."""
      raise RuntimeError(' '.join((infoSpec % name).split()))
    return cls._cuteShared(held, 'QtGui', cls.__pointer_tag__)

  def _checkUnpainted(self, name: str) -> None:
    """
    Refuses to put another picture in the place of one a QPainter paints on:
    Qt removes the old one with the engine the painter paints by, and does
    not look.

    Parameters
    ----------

    name : str
      The function called, for the message.

    Raises
    ------

    RuntimeError
      A QPainter paints on 'buffer()'.
    """
    if self.uglySide.call('ritual_cute_platform_pixmap_is_painted'):
      infoSpec = """QPlatformPixmap.%s was called while a QPainter paints on
      its 'buffer()': the painter would go on in memory that is gone. Call
      'end()' of the painter first."""
      raise RuntimeError(' '.join((infoSpec % name).split()))

  def _letEngineGo(self, name: str) -> None:
    """
    Tells the cute object 'paintEngine' gave last that its C++ QPaintEngine
    is gone, as Qt removes it with the picture it painted on.

    Parameters
    ----------

    name : str
      The function that put another picture there, for the message.
    """
    given = self.__given_engine__
    engine = None if given is None else given()
    if engine is not None and not engine.uglySide.isEmptied():
      infoSpec = """'QPlatformPixmap.%s' put another picture in the place of
      the one it painted on, and 'paintEngine()' gives the engine of that"""
      engine.uglySide.setEmptied(' '.join((infoSpec % name).split()))
    self.__given_engine__ = None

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
  def resize(self, width: int, height: int) -> None:
    """
    Calls Qt's 'void QPlatformPixmap::resize(int width, int height)': a new
    picture of that size takes the place of the old one, which is not kept.
    It holds whatever lies in its memory until 'fill'.

    Parameters
    ----------

    width : int
      Passed on as it is.

    height : int
      Passed on as it is.

    Raises
    ------

    RuntimeError
      A QPainter paints on 'buffer()'.
    """
    #  void QPlatformPixmap::resize(int width, int height)
    self._checkUnpainted('resize')
    self.uglySide.call('ritual_cute_platform_pixmap_resize', width, height)
    self._letEngineGo('resize')

  @overload(QImage, Qt.ImageConversionFlags)
  def fromImage(
      self, image: QImage, flags: Qt.ImageConversionFlags,
  ) -> None:
    """
    Calls Qt's 'void QPlatformPixmap::fromImage(const QImage &image,
    Qt::ImageConversionFlags flags)': the picture of a QImage takes the place
    of this one, in the size it has.

    Parameters
    ----------

    image : QImage
      Passed on as a value: Qt reads the C++ QImage, which stays Python's
      own.

    flags : Qt.ImageConversionFlags
      Passed on as its number.

    Raises
    ------

    RuntimeError
      A QPainter paints on 'buffer()'.
    """
    #  void QPlatformPixmap::fromImage(const QImage &image,
    #      Qt::ImageConversionFlags flags)
    self._checkUnpainted('fromImage')
    self.uglySide.call(
        'ritual_cute_platform_pixmap_from_image',
        self._valueOf(image), flags.value)
    self._letEngineGo('fromImage')

  @overload(QImage, Qt.ImageConversionFlags)
  def fromImageInPlace(
      self, image: QImage, flags: Qt.ImageConversionFlags,
  ) -> None:
    """
    Calls Qt's 'void QPlatformPixmap::fromImageInPlace(QImage &image,
    Qt::ImageConversionFlags flags)': as 'fromImage', with the pixels of the
    QImage taken over where that can be done, and not copied.

    Parameters
    ----------

    image : QImage
      Passed on as the address of its C++ object, which Qt may empty: it may
      be null after. It stays Python's own.

    flags : Qt.ImageConversionFlags
      Passed on as its number.

    Raises
    ------

    RuntimeError
      A QPainter paints on 'buffer()', or on the QImage handed over.
    """
    #  void QPlatformPixmap::fromImageInPlace(QImage &image,
    #      Qt::ImageConversionFlags flags)
    self._checkUnpainted('fromImageInPlace')
    if image.paintingActive():
      infoSpec = """QPlatformPixmap.fromImageInPlace was handed a QImage a
      QPainter paints on, which Qt empties: the painter would go on in memory
      that is gone. Call 'end()' of the painter first."""
      raise RuntimeError(' '.join(infoSpec.split()))
    self.uglySide.call(
        'ritual_cute_platform_pixmap_from_image_in_place',
        self._lentAddressOf(image), flags.value)
    self._letEngineGo('fromImageInPlace')

  @overload(QImageReader, Qt.ImageConversionFlags)
  def fromImageReader(
      self, imageReader: QImageReader, flags: Qt.ImageConversionFlags,
  ) -> None:
    """
    Calls Qt's 'void QPlatformPixmap::fromImageReader(QImageReader
    *imageReader, Qt::ImageConversionFlags flags)': the next picture the
    reader reads takes the place of this one. This one may stay where the
    reader reads none, as it does where 'classId()' is 'RasterClass'.

    Parameters
    ----------

    imageReader : QImageReader
      Passed on as the address of its C++ object, which stays Python's own.
      None is refused: Qt reads it without looking.

    flags : Qt.ImageConversionFlags
      Passed on as its number.

    Raises
    ------

    RuntimeError
      A QPainter paints on 'buffer()'.
    """
    #  void QPlatformPixmap::fromImageReader(QImageReader *imageReader,
    #      Qt::ImageConversionFlags flags)
    self._checkUnpainted('fromImageReader')
    self.uglySide.call(
        'ritual_cute_platform_pixmap_from_image_reader',
        self._lentAddressOf(imageReader), flags.value)
    self._letEngineGo('fromImageReader')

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
    char *format, Qt::ImageConversionFlags flags)': the picture in a file
    takes the place of this one.

    Parameters
    ----------

    filename : str
      Passed on as it is: a QString is made of it for the call.

    format : Optional[str]
      Passed on as the bytes of the text, as 'PNG'. None is passed on as no
      text: Qt finds out by itself.

    flags : Qt.ImageConversionFlags
      Passed on as its number.

    Returns
    -------

    bool
      Whether Qt read a picture. Where it did not, this one stays.

    Raises
    ------

    RuntimeError
      A QPainter paints on 'buffer()'.
    """
    #  bool QPlatformPixmap::fromFile(const QString &filename, const char
    #      *format, Qt::ImageConversionFlags flags)
    self._checkUnpainted('fromFile')
    read = self.uglySide.call(
        'ritual_cute_platform_pixmap_from_file',
        filename, self._bytesOf(format), flags.value)
    if read:
      self._letEngineGo('fromFile')
    return read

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
    const char *format, Qt::ImageConversionFlags flags)': the picture in the
    bytes of a file takes the place of this one.

    Parameters
    ----------

    buffer : object
      Memory Qt reads, for the call alone: any object with the buffer
      protocol, as bytes, a bytearray, a memoryview or an array.array, or a
      QByteArray. A list or tuple of numbers is made into numbers as C has
      them for the call. An int is taken as an address and passed on as it
      is, and None as no address, of which nothing can be read.

    len : int
      How many bytes of it Qt reads.

    format : Optional[str]
      Passed on as the bytes of the text, as 'PNG'. None is passed on as no
      text: Qt finds out by itself.

    flags : Qt.ImageConversionFlags
      Passed on as its number.

    Returns
    -------

    bool
      Whether Qt read a picture. Where it did not, this one stays.

    Raises
    ------

    ValueError
      'len' is negative, or more than the memory holds: Qt would read past
      its end.

    RuntimeError
      A QPainter paints on 'buffer()'.
    """
    #  bool QPlatformPixmap::fromData(const uchar *buffer, uint len, const
    #      char *format, Qt::ImageConversionFlags flags)
    from ..QtCore import QByteArray
    held = buffer.data() if isinstance(buffer, QByteArray) else buffer
    address, made = self._memoryOf(held, ctypes.c_ubyte, False)
    if held is None:
      most = 0
    elif isinstance(held, int):
      #  How much lies at an address of C++, Python cannot know.
      most = 2 ** 32 - 1
    elif isinstance(held, (list, tuple)):
      most = ctypes.sizeof(made)
    else:
      most = memoryview(held).nbytes
    if not 0 <= len <= most:
      infoSpec = """QPlatformPixmap.fromData takes from 0 to %d bytes of what
      it was handed, and was to take %d."""
      raise ValueError(' '.join((infoSpec % (most, len)).split()))
    self._checkUnpainted('fromData')
    read = self.uglySide.call(
        'ritual_cute_platform_pixmap_from_data',
        address, len, self._bytesOf(format), flags.value)
    if read:
      self._letEngineGo('fromData')
    return read

  @overload(THIS, QRect)
  def copy(self, data: QPlatformPixmap, rect: QRect) -> None:
    """
    Calls Qt's 'void QPlatformPixmap::copy(const QPlatformPixmap *data, const
    QRect &rect)': the part of another one within a rectangle takes the place
    of this picture.

    Parameters
    ----------

    data : QPlatformPixmap
      Passed on as the address of its C++ object, which Qt reads. None is
      refused: Qt reads it without looking.

    rect : QRect
      Passed on as a value: Qt reads the C++ QRect, which stays Python's own.
      'QRect()' is the whole picture.

    Raises
    ------

    RuntimeError
      A QPainter paints on 'buffer()' of this one.
    """
    #  void QPlatformPixmap::copy(const QPlatformPixmap *data, const QRect
    #      &rect)
    self._checkUnpainted('copy')
    self.uglySide.call(
        'ritual_cute_platform_pixmap_copy',
        self._lentAddressOf(data), self._valueOf(rect))
    self._letEngineGo('copy')

  @overload(int, int, QRect)
  def scroll(self, dx: int, dy: int, rect: QRect) -> bool:
    """
    Calls Qt's 'bool QPlatformPixmap::scroll(int dx, int dy, const QRect
    &rect)': moves the pixels of a rectangle. What they leave is not changed.

    Parameters
    ----------

    dx : int
      How far to the right, in pixels of the picture.

    dy : int
      How far down, in pixels of the picture.

    rect : QRect
      Passed on as a value: Qt reads the C++ QRect, which stays Python's own.

    Returns
    -------

    bool
      Whether the platform can do it. Where it cannot, nothing is moved. A
      picture with fewer than 8 bits to a pixel, as that of a QBitmap, is not
      moved where 'classId()' is 'RasterClass', and True comes back all the
      same.
    """
    #  bool QPlatformPixmap::scroll(int dx, int dy, const QRect &rect)
    return self.uglySide.call(
        'ritual_cute_platform_pixmap_scroll', dx, dy, self._valueOf(rect))

  @overload(QColor)
  def fill(self, color: QColor) -> None:
    """
    Calls Qt's 'void QPlatformPixmap::fill(const QColor &color)': every pixel
    gets the color.

    Parameters
    ----------

    color : QColor
      Passed on as a value: Qt reads the C++ QColor, which stays Python's
      own.

    Raises
    ------

    RuntimeError
      A QPainter paints on 'buffer()', the color is see-through and the
      picture cannot be: Qt may put another in its place then.
      'QPixmap.fill' does nothing at such a time.
    """
    #  void QPlatformPixmap::fill(const QColor &color)
    replacing = color.alpha() != 255 and not self.hasAlphaChannel()
    if replacing:
      self._checkUnpainted('fill')
    self.uglySide.call(
        'ritual_cute_platform_pixmap_fill', self._valueOf(color))
    if replacing:
      self._letEngineGo('fill')
