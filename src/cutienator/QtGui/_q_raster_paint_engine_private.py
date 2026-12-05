"""
QRasterPaintEnginePrivate binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtGui/6.12.0/QtGui/private/qpaintengine_raster_p.h, Qt 6.12.0. Changes
#  made here are lost.
#
#  Qt means QRasterPaintEnginePrivate to be private: it declares the class in
#  a header it calls private. cutienator does not care. Qt hands objects of
#  the class out all the same, and a class we are handed is a class we have.
from __future__ import annotations

import ctypes
from typing import TYPE_CHECKING

from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.waitaminute import TypeException

from ..cute import WAIT
from ..occult import Rituals
from . import QFontEngine, QPaintEngineExPrivate, QPainter

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Never, Optional, Tuple

  from ..QtCore import QLineF, QPointF, QRect, QRectF
  from . import QClipData, QImage, QRasterPaintEngine, QSpanData, QTransform
else:
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  QImage = WAIT['QImage']
  QLineF = WAIT['QLineF']
  QPointF = WAIT['QPointF']
  QRect = WAIT['QRect']
  QRectF = WAIT['QRectF']
  QSpanData = WAIT['QSpanData']

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class QRasterPaintEnginePrivate(QPaintEngineExPrivate):
  """
  The cute side of Qt's QRasterPaintEnginePrivate: a plain Python object
  standing in front of one C++ QRasterPaintEnginePrivate.

  It is built on the cute 'QPaintEngineExPrivate', as Qt's
  QRasterPaintEnginePrivate is built on Qt's QPaintEngineExPrivate, and has
  everything that class has.

  What exists
  -----------

  Every function of Qt's QRasterPaintEnginePrivate that has a ritual and that
  Python can call so far, 16 names in all: 'q_func', 'rasterizeLine_dashed',
  'updateClipping', 'systemStateChanged', 'drawImage', 'blitImage',
  'brushMatrix', 'isUnclipped_normalized', 'isUnclipped', 'getPenFunc',
  'getBrushFunc', 'clip', 'initializeRasterizer', 'recalculateFastImages',
  'canUseFastImageBlending', 'canUseImageBlitting'. It can be made from
  Python, in 1 way; see '__init__'. The data members of Qt's
  QRasterPaintEnginePrivate that Python can read are attributes, 10 in all:
  'device', 'deviceRect', 'deviceRectUnclipped', 'image_filler',
  'image_filler_xform', 'solid_color_filler', 'glyphCacheFormat',
  'deviceDepth', 'mono_surface', 'outlinemapper_xform_dirty'; see the section
  'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'const QRasterPaintEngine *QRasterPaintEnginePrivate::q_func()
    const': takes in Python what 'QRasterPaintEngine
    *QRasterPaintEnginePrivate::q_func()' takes.

  What has no ritual
  ------------------

  3 of the 23 functions Qt declares: 1 Qt's library has no name for it, and
  its code in Qt's source does not compile apart from its file; 1 leans on
  'QRasterizer; 1 leans on 'qBlendTexture(int, QT_FT_Span_ const*, void*)',
  which Qt's source does not mark for use from outside Qt and has no code for
  that could be taken.

  What to expect
  --------------

  - The C++ QRasterPaintEnginePrivate is created at the first use, not by
    'QRasterPaintEnginePrivate(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++ QRasterPaintEnginePrivate.
  - Each name of Qt's QRasterPaintEnginePrivate that has no cute function
    yet, 'rasterize', 'updateMatrixData', holds a function that raises
    'NotImplementedError', and its docstring says why.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QRasterPaintEnginePrivate'

  #  A C++ QRasterPaintEnginePrivate Python makes is of a Cute++ class, in
  #  which Python can take functions over. This ritual hands one over; see
  #  'CuteMixin._takeOver'.
  __take_ritual__ = 'ritual_take_QRasterPaintEnginePrivate'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QRasterPaintEnginePrivate, each read and
  #  written by rituals of its own. A member that is a value of a class is
  #  read in place: what reading it gives stands for the member itself, so a
  #  change made through it changes this object, as in C++. One that cannot
  #  be changed has no function writing it, and writing it is refused.
  device = Field()
  deviceRect = Field()
  deviceRectUnclipped = Field()
  image_filler = Field()
  image_filler_xform = Field()
  solid_color_filler = Field()
  glyphCacheFormat = Field()
  deviceDepth = Field()
  mono_surface = Field()
  outlinemapper_xform_dirty = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @device.GET
  def _getDevice(self) -> Optional[QPaintDevice]:
    """
    Reads Qt's data member 'QPaintDevice *
    QRasterPaintEnginePrivate::device'.
    """
    #  reads the data member QPaintDevice * QRasterPaintEnginePrivate::device
    address = self.uglySide.call(
        'ritual_get_25QRasterPaintEnginePrivate6device',
    )
    from . import QPaintDevice
    return QPaintDevice._cuteAt(address)

  @deviceRect.GET
  def _getDeviceRect(self) -> QRect:
    """
    Reads Qt's data member 'QRect QRasterPaintEnginePrivate::deviceRect' in
    place: what it gives stands for the member itself, and a change made
    through it changes this QRasterPaintEnginePrivate. It keeps this object
    alive while it is held.
    """
    #  reads the data member QRect QRasterPaintEnginePrivate::deviceRect
    address = self.uglySide.call(
        'ritual_get_25QRasterPaintEnginePrivate10deviceRect',
    )
    from ..QtCore import QRect
    return QRect._cuteInside(address, self)

  @deviceRectUnclipped.GET
  def _getDeviceRectUnclipped(self) -> QRect:
    """
    Reads Qt's data member 'QRect
    QRasterPaintEnginePrivate::deviceRectUnclipped' in place: what it gives
    stands for the member itself, and a change made through it changes this
    QRasterPaintEnginePrivate. It keeps this object alive while it is held.
    """
    #  reads the data member QRect
    #      QRasterPaintEnginePrivate::deviceRectUnclipped
    address = self.uglySide.call(
        'ritual_get_25QRasterPaintEnginePrivate19deviceRectUnclipped',
    )
    from ..QtCore import QRect
    return QRect._cuteInside(address, self)

  @image_filler.GET
  def _getImage_filler(self) -> QSpanData:
    """
    Reads Qt's data member 'QSpanData
    QRasterPaintEnginePrivate::image_filler' in place: what it gives stands
    for the member itself, and a change made through it changes this
    QRasterPaintEnginePrivate. It keeps this object alive while it is held.
    """
    #  reads the data member QSpanData
    #      QRasterPaintEnginePrivate::image_filler
    address = self.uglySide.call(
        'ritual_get_25QRasterPaintEnginePrivate12image_filler',
    )
    from . import QSpanData
    return QSpanData._cuteInside(address, self)

  @image_filler_xform.GET
  def _getImage_filler_xform(self) -> QSpanData:
    """
    Reads Qt's data member 'QSpanData
    QRasterPaintEnginePrivate::image_filler_xform' in place: what it gives
    stands for the member itself, and a change made through it changes this
    QRasterPaintEnginePrivate. It keeps this object alive while it is held.
    """
    #  reads the data member QSpanData
    #      QRasterPaintEnginePrivate::image_filler_xform
    address = self.uglySide.call(
        'ritual_get_25QRasterPaintEnginePrivate18image_filler_xform',
    )
    from . import QSpanData
    return QSpanData._cuteInside(address, self)

  @solid_color_filler.GET
  def _getSolid_color_filler(self) -> QSpanData:
    """
    Reads Qt's data member 'QSpanData
    QRasterPaintEnginePrivate::solid_color_filler' in place: what it gives
    stands for the member itself, and a change made through it changes this
    QRasterPaintEnginePrivate. It keeps this object alive while it is held.
    """
    #  reads the data member QSpanData
    #      QRasterPaintEnginePrivate::solid_color_filler
    address = self.uglySide.call(
        'ritual_get_25QRasterPaintEnginePrivate18solid_color_filler',
    )
    from . import QSpanData
    return QSpanData._cuteInside(address, self)

  @glyphCacheFormat.GET
  def _getGlyphCacheFormat(self) -> QFontEngine.GlyphFormat:
    """
    Reads Qt's data member 'QFontEngine::GlyphFormat
    QRasterPaintEnginePrivate::glyphCacheFormat'.
    """
    #  reads the data member QFontEngine::GlyphFormat
    #      QRasterPaintEnginePrivate::glyphCacheFormat
    return QFontEngine.GlyphFormat(self.uglySide.call(
        'ritual_get_25QRasterPaintEnginePrivate16glyphCacheFormat',
    ))

  @deviceDepth.GET
  def _getDeviceDepth(self) -> int:
    """
    Reads Qt's data member 'int QRasterPaintEnginePrivate::deviceDepth'.
    """
    #  reads the data member int QRasterPaintEnginePrivate::deviceDepth
    return self.uglySide.call(
        'ritual_get_25QRasterPaintEnginePrivate11deviceDepth',
    )

  @mono_surface.GET
  def _getMono_surface(self) -> int:
    """
    Reads Qt's data member 'uint QRasterPaintEnginePrivate::mono_surface'.
    """
    #  reads the data member uint QRasterPaintEnginePrivate::mono_surface
    return self.uglySide.call(
        'ritual_get_25QRasterPaintEnginePrivate12mono_surface',
    )

  @outlinemapper_xform_dirty.GET
  def _getOutlinemapper_xform_dirty(self) -> int:
    """
    Reads Qt's data member 'uint
    QRasterPaintEnginePrivate::outlinemapper_xform_dirty'.
    """
    #  reads the data member uint
    #      QRasterPaintEnginePrivate::outlinemapper_xform_dirty
    return self.uglySide.call(
        'ritual_get_25QRasterPaintEnginePrivate25outlinemapper_xform_dirty',
    )

  def brushMatrix(self) -> QTransform:
    """
    Calls Qt's 'QTransform QRasterPaintEnginePrivate::brushMatrix() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qrasterpaintengineprivate.html#brushMatrix

    Returns
    -------

    QTransform
      A new cute QTransform around the copy Qt gave back. Python owns it.
    """
    #  QTransform QRasterPaintEnginePrivate::brushMatrix() const
    address = self.uglySide.call(
        'ritual_ZNK25QRasterPaintEnginePrivate11brushMatrixEv',
    )
    from . import QTransform
    return QTransform._cuteOwning(address)

  @overload(QRect)
  def isUnclipped_normalized(self, rect: QRect) -> bool:
    """
    Calls Qt's 'bool QRasterPaintEnginePrivate::isUnclipped_normalized(const
    QRect &rect) const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qrasterpaintengineprivate.html

    Parameters
    ----------

    rect : QRect
      Passed on as a value: Qt reads the C++ QRect, which stays Python's own.
    """
    #  bool QRasterPaintEnginePrivate::isUnclipped_normalized(const QRect
    #      &rect) const
    return self.uglySide.call(
        'ritual_ZNK25QRasterPaintEnginePrivate22isUnclipped_normalizedERK5Q'
        'Rect',
        self._valueOf(rect),
    )

  @overload(QRect, int)
  def isUnclipped(self, rect: QRect, penWidth: int) -> bool:
    """
    Calls Qt's 'bool QRasterPaintEnginePrivate::isUnclipped(const QRect
    &rect, int penWidth) const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qrasterpaintengineprivate.html#isUnclipped

    Parameters
    ----------

    rect : QRect
      Passed on as a value: Qt reads the C++ QRect, which stays Python's own.

    penWidth : int
      Passed on as it is.
    """
    #  bool QRasterPaintEnginePrivate::isUnclipped(const QRect &rect, int
    #      penWidth) const
    return self.uglySide.call(
        'ritual_ZNK25QRasterPaintEnginePrivate11isUnclippedERK5QRecti',
        self._valueOf(rect), penWidth,
    )

  @overload(QRectF, int)
  def isUnclipped(self, rect: QRectF, penWidth: int) -> bool:
    """
    Calls Qt's 'bool QRasterPaintEnginePrivate::isUnclipped(const QRectF
    &rect, int penWidth) const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qrasterpaintengineprivate.html#isUnclipped

    Parameters
    ----------

    rect : QRectF
      Passed on as a value: Qt reads the C++ QRectF, which stays Python's
      own.

    penWidth : int
      Passed on as it is.
    """
    #  bool QRasterPaintEnginePrivate::isUnclipped(const QRectF &rect, int
    #      penWidth) const
    return self.uglySide.call(
        'ritual_ZNK25QRasterPaintEnginePrivate11isUnclippedERK6QRectFi',
        self._valueOf(rect), penWidth,
    )

  @overload(QRectF, QSpanData)
  @overload(QRectF, NoneType)
  def getPenFunc(
      self,
      rect: QRectF,
      data: Optional[QSpanData],
  ) -> Optional[int]:
    """
    Calls Qt's 'ProcessSpans QRasterPaintEnginePrivate::getPenFunc(const
    QRectF &rect, const QSpanData *data) const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qrasterpaintengineprivate.html#getPenFunc

    Parameters
    ----------

    rect : QRectF
      Passed on as a value: Qt reads the C++ QRectF, which stays Python's
      own.

    data : Optional[QSpanData]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    Returns
    -------

    Optional[int]
      The address Qt gave back, a 'void (*)(int, const QT_FT_Span *, void
      *)', as a number; None when Qt gave back no address.
    """
    #  ProcessSpans QRasterPaintEnginePrivate::getPenFunc(const QRectF &rect,
    #      const QSpanData *data) const
    return self.uglySide.call(
        'ritual_ZNK25QRasterPaintEnginePrivate10getPenFuncERK6QRectFPK9QSpa'
        'nData',
        self._valueOf(rect), self._addressOf(data),
    )

  @overload(QRect, QSpanData)
  @overload(QRect, NoneType)
  def getBrushFunc(
      self,
      rect: QRect,
      data: Optional[QSpanData],
  ) -> Optional[int]:
    """
    Calls Qt's 'ProcessSpans QRasterPaintEnginePrivate::getBrushFunc(const
    QRect &rect, const QSpanData *data) const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qrasterpaintengineprivate.html#getBrushFunc

    Parameters
    ----------

    rect : QRect
      Passed on as a value: Qt reads the C++ QRect, which stays Python's own.

    data : Optional[QSpanData]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    Returns
    -------

    Optional[int]
      The address Qt gave back, a 'void (*)(int, const QT_FT_Span *, void
      *)', as a number; None when Qt gave back no address.
    """
    #  ProcessSpans QRasterPaintEnginePrivate::getBrushFunc(const QRect
    #      &rect, const QSpanData *data) const
    return self.uglySide.call(
        'ritual_ZNK25QRasterPaintEnginePrivate12getBrushFuncERK5QRectPK9QSp'
        'anData',
        self._valueOf(rect), self._addressOf(data),
    )

  @overload(QRectF, QSpanData)
  @overload(QRectF, NoneType)
  def getBrushFunc(
      self,
      rect: QRectF,
      data: Optional[QSpanData],
  ) -> Optional[int]:
    """
    Calls Qt's 'ProcessSpans QRasterPaintEnginePrivate::getBrushFunc(const
    QRectF &rect, const QSpanData *data) const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qrasterpaintengineprivate.html#getBrushFunc

    Parameters
    ----------

    rect : QRectF
      Passed on as a value: Qt reads the C++ QRectF, which stays Python's
      own.

    data : Optional[QSpanData]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    Returns
    -------

    Optional[int]
      The address Qt gave back, a 'void (*)(int, const QT_FT_Span *, void
      *)', as a number; None when Qt gave back no address.
    """
    #  ProcessSpans QRasterPaintEnginePrivate::getBrushFunc(const QRectF
    #      &rect, const QSpanData *data) const
    return self.uglySide.call(
        'ritual_ZNK25QRasterPaintEnginePrivate12getBrushFuncERK6QRectFPK9QS'
        'panData',
        self._valueOf(rect), self._addressOf(data),
    )

  def clip(self) -> Optional[QClipData]:
    """
    Calls Qt's 'const QClipData *QRasterPaintEnginePrivate::clip() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qrasterpaintengineprivate.html#clip

    Returns
    -------

    Optional[QClipData]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  const QClipData *QRasterPaintEnginePrivate::clip() const
    address = self.uglySide.call(
        'ritual_ZNK25QRasterPaintEnginePrivate4clipEv',
    )
    from . import QClipData
    return QClipData._cuteAt(address)

  @overload(QPainter.CompositionMode, QImage)
  def canUseFastImageBlending(
      self,
      mode: QPainter.CompositionMode,
      image: QImage,
  ) -> bool:
    """
    Calls Qt's 'bool
    QRasterPaintEnginePrivate::canUseFastImageBlending(QPainter::
    CompositionMode mode, const QImage &image) const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qrasterpaintengineprivate.html

    Parameters
    ----------

    mode : QPainter.CompositionMode
      Passed on as its number.

    image : QImage
      Passed on as a value: Qt reads the C++ QImage, which stays Python's
      own.
    """
    #  bool QRasterPaintEnginePrivate::canUseFastImageBlending(QPainter::
    #      CompositionMode mode, const QImage &image) const
    return self.uglySide.call(
        'ritual_ZNK25QRasterPaintEnginePrivate23canUseFastImageBlendingEN8Q'
        'Painter15CompositionModeERK6QImage',
        mode.value, self._valueOf(image),
    )

  @overload(QPainter.CompositionMode, QImage, QPointF, QRectF)
  def canUseImageBlitting(
      self,
      mode: QPainter.CompositionMode,
      image: QImage,
      pt: QPointF,
      sr: QRectF,
  ) -> bool:
    """
    Calls Qt's 'bool
    QRasterPaintEnginePrivate::canUseImageBlitting(QPainter::CompositionMode
    mode, const QImage &image, const QPointF &pt, const QRectF &sr) const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qrasterpaintengineprivate.html#canUseImageBlitting

    Parameters
    ----------

    mode : QPainter.CompositionMode
      Passed on as its number.

    image : QImage
      Passed on as a value: Qt reads the C++ QImage, which stays Python's
      own.

    pt : QPointF
      Passed on as a value: Qt reads the C++ QPointF, which stays Python's
      own.

    sr : QRectF
      Passed on as a value: Qt reads the C++ QRectF, which stays Python's
      own.
    """
    #  bool QRasterPaintEnginePrivate::canUseImageBlitting(QPainter::
    #      CompositionMode mode, const QImage &image, const QPointF &pt,
    #      const QRectF &sr) const
    return self.uglySide.call(
        'ritual_ZNK25QRasterPaintEnginePrivate19canUseImageBlittingEN8QPain'
        'ter15CompositionModeERK6QImageRK7QPointFRK6QRectF',
        mode.value, self._valueOf(image), self._valueOf(pt, 'QPointF'),
        self._valueOf(sr),
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @device.SET
  def _setDevice(self, value: QPaintDevice) -> None:
    """
    Writes Qt's data member 'QPaintDevice *
    QRasterPaintEnginePrivate::device'. Anything but what the member holds is
    refused with 'TypeException'.
    """
    from . import QPaintDevice
    if not isinstance(value, (QPaintDevice, NoneType)):
      raise TypeException('device', value, QPaintDevice, NoneType)
    #  writes the data member QPaintDevice *
    #      QRasterPaintEnginePrivate::device
    self.uglySide.call(
        'ritual_set_25QRasterPaintEnginePrivate6device',
        self._addressOf(value, 'QPaintDevice'),
    )

  @deviceRect.SET
  def _setDeviceRect(self, value: QRect) -> None:
    """
    Writes Qt's data member 'QRect QRasterPaintEnginePrivate::deviceRect'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    from ..QtCore import QRect
    if not isinstance(value, QRect):
      raise TypeException('deviceRect', value, QRect)
    #  writes the data member QRect QRasterPaintEnginePrivate::deviceRect
    self.uglySide.call(
        'ritual_set_25QRasterPaintEnginePrivate10deviceRect',
        self._valueOf(value),
    )

  @deviceRectUnclipped.SET
  def _setDeviceRectUnclipped(self, value: QRect) -> None:
    """
    Writes Qt's data member 'QRect
    QRasterPaintEnginePrivate::deviceRectUnclipped'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    from ..QtCore import QRect
    if not isinstance(value, QRect):
      raise TypeException('deviceRectUnclipped', value, QRect)
    #  writes the data member QRect
    #      QRasterPaintEnginePrivate::deviceRectUnclipped
    self.uglySide.call(
        'ritual_set_25QRasterPaintEnginePrivate19deviceRectUnclipped',
        self._valueOf(value),
    )

  @image_filler.SET
  def _setImage_filler(self, value: QSpanData) -> None:
    """
    Writes Qt's data member 'QSpanData
    QRasterPaintEnginePrivate::image_filler'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    from . import QSpanData
    if not isinstance(value, QSpanData):
      raise TypeException('image_filler', value, QSpanData)
    #  writes the data member QSpanData
    #      QRasterPaintEnginePrivate::image_filler
    self.uglySide.call(
        'ritual_set_25QRasterPaintEnginePrivate12image_filler',
        self._valueOf(value),
    )

  @image_filler_xform.SET
  def _setImage_filler_xform(self, value: QSpanData) -> None:
    """
    Writes Qt's data member 'QSpanData
    QRasterPaintEnginePrivate::image_filler_xform'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    from . import QSpanData
    if not isinstance(value, QSpanData):
      raise TypeException('image_filler_xform', value, QSpanData)
    #  writes the data member QSpanData
    #      QRasterPaintEnginePrivate::image_filler_xform
    self.uglySide.call(
        'ritual_set_25QRasterPaintEnginePrivate18image_filler_xform',
        self._valueOf(value),
    )

  @solid_color_filler.SET
  def _setSolid_color_filler(self, value: QSpanData) -> None:
    """
    Writes Qt's data member 'QSpanData
    QRasterPaintEnginePrivate::solid_color_filler'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    from . import QSpanData
    if not isinstance(value, QSpanData):
      raise TypeException('solid_color_filler', value, QSpanData)
    #  writes the data member QSpanData
    #      QRasterPaintEnginePrivate::solid_color_filler
    self.uglySide.call(
        'ritual_set_25QRasterPaintEnginePrivate18solid_color_filler',
        self._valueOf(value),
    )

  @glyphCacheFormat.SET
  def _setGlyphCacheFormat(self, value: QFontEngine.GlyphFormat) -> None:
    """
    Writes Qt's data member 'QFontEngine::GlyphFormat
    QRasterPaintEnginePrivate::glyphCacheFormat'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, QFontEngine.GlyphFormat):
      raise TypeException('glyphCacheFormat', value, QFontEngine.GlyphFormat)
    #  writes the data member QFontEngine::GlyphFormat
    #      QRasterPaintEnginePrivate::glyphCacheFormat
    self.uglySide.call(
        'ritual_set_25QRasterPaintEnginePrivate16glyphCacheFormat',
        value.value,
    )

  @deviceDepth.SET
  def _setDeviceDepth(self, value: int) -> None:
    """
    Writes Qt's data member 'int QRasterPaintEnginePrivate::deviceDepth'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('deviceDepth', value, int)
    #  writes the data member int QRasterPaintEnginePrivate::deviceDepth
    self.uglySide.call(
        'ritual_set_25QRasterPaintEnginePrivate11deviceDepth', value,
    )

  @mono_surface.SET
  def _setMono_surface(self, value: int) -> None:
    """
    Writes Qt's data member 'uint QRasterPaintEnginePrivate::mono_surface'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('mono_surface', value, int)
    #  writes the data member uint QRasterPaintEnginePrivate::mono_surface
    self.uglySide.call(
        'ritual_set_25QRasterPaintEnginePrivate12mono_surface', value,
    )

  @outlinemapper_xform_dirty.SET
  def _setOutlinemapper_xform_dirty(self, value: int) -> None:
    """
    Writes Qt's data member 'uint
    QRasterPaintEnginePrivate::outlinemapper_xform_dirty'. Anything but what
    the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('outlinemapper_xform_dirty', value, int)
    #  writes the data member uint
    #      QRasterPaintEnginePrivate::outlinemapper_xform_dirty
    self.uglySide.call(
        'ritual_set_25QRasterPaintEnginePrivate25outlinemapper_xform_dirty',
        value,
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
    'QRasterPaintEnginePrivate::QRasterPaintEnginePrivate()', which is called
    at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qrasterpaintengineprivate.html
    """
    #  QRasterPaintEnginePrivate::QRasterPaintEnginePrivate()
    self._noteCreation(QRasterPaintEnginePrivate, lambda: Rituals.callFrom(
        'QtGui', 'ritual_ZN25QRasterPaintEnginePrivateC1Ev',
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

  def q_func(self) -> Optional[QRasterPaintEngine]:
    """
    Calls Qt's 'QRasterPaintEngine *QRasterPaintEnginePrivate::q_func()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qrasterpaintengineprivate.html#q_func

    Returns
    -------

    Optional[QRasterPaintEngine]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QRasterPaintEngine *QRasterPaintEnginePrivate::q_func()
    address = self.uglySide.call(
        'ritual_ZN25QRasterPaintEnginePrivate6q_funcEv',
    )
    from . import QRasterPaintEngine
    return QRasterPaintEngine._cuteAt(address)

  @overload(QLineF, float)
  def rasterizeLine_dashed(
      self,
      line: QLineF,
      width: float,
  ) -> Tuple[int, float, bool]:
    """
    Calls Qt's 'void QRasterPaintEnginePrivate::rasterizeLine_dashed(QLineF
    line, qreal width, int *dashIndex, qreal *dashOffset, bool *inDash)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qrasterpaintengineprivate.html

    Parameters
    ----------

    line : QLineF
      Passed on as a value: Qt reads the C++ QLineF, which stays Python's
      own.

    width : float
      Passed on as it is.

    Returns
    -------

    Tuple[int, float, bool]
      What Qt left in 'dashIndex', 'dashOffset' and 'inDash', in that order.
    """
    #  void QRasterPaintEnginePrivate::rasterizeLine_dashed(QLineF line,
    #      qreal width, int *dashIndex, qreal *dashOffset, bool *inDash)
    dashIndex = ctypes.c_int()
    dashOffset = ctypes.c_double()
    inDash = ctypes.c_bool()
    self.uglySide.call(
        'ritual_ZN25QRasterPaintEnginePrivate20rasterizeLine_dashedE6QLineF'
        'dPiPdPb',
        self._valueOf(line), width, ctypes.addressof(dashIndex),
        ctypes.addressof(dashOffset), ctypes.addressof(inDash),
    )
    return dashIndex.value, dashOffset.value, inDash.value

  def updateClipping(self) -> None:
    """
    Calls Qt's 'void QRasterPaintEnginePrivate::updateClipping()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qrasterpaintengineprivate.html#updateClipping
    """
    #  void QRasterPaintEnginePrivate::updateClipping()
    self.uglySide.call(
        'ritual_ZN25QRasterPaintEnginePrivate14updateClippingEv',
    )

  def systemStateChanged(self) -> None:
    """
    Calls Qt's 'void QRasterPaintEnginePrivate::systemStateChanged()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qrasterpaintengineprivate.html#systemStateChanged
    """
    #  void QRasterPaintEnginePrivate::systemStateChanged()
    ritual = 'ritual_ZN25QRasterPaintEnginePrivate18systemStateChangedEv'
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZN25QRasterPaintEnginePrivate18systemStateChangedEv')
    self.uglySide.call(ritual)

  @overload(QPointF, QImage, int, QRect, int)
  @overload(QPointF, QImage, NoneType, QRect, int)
  @overload(QPointF, QImage, int, QRect, int, QRect)
  @overload(QPointF, QImage, NoneType, QRect, int, QRect)
  def drawImage(
      self,
      pt: QPointF,
      img: QImage,
      func: Optional[int],
      clip: QRect,
      alpha: int,
      sr: Optional[QRect] = None,
  ) -> None:
    """
    Calls Qt's 'void QRasterPaintEnginePrivate::drawImage(const QPointF &pt,
    const QImage &img, SrcOverBlendFunc func, const QRect &clip, int alpha,
    const QRect &sr)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qrasterpaintengineprivate.html#drawImage

    Parameters
    ----------

    pt : QPointF
      Passed on as a value: Qt reads the C++ QPointF, which stays Python's
      own.

    img : QImage
      Passed on as a value: Qt reads the C++ QImage, which stays Python's
      own.

    func : Optional[int]
      The address of a 'void (*)(uchar *, int, const uchar *, int, int, int,
      int)', which no cute class stands for, as a number: an int, passed on
      as it is. None is passed on as no address.

    clip : QRect
      Passed on as a value: Qt reads the C++ QRect, which stays Python's own.

    alpha : int
      Passed on as it is.

    sr : Optional[QRect]
      Passed on as a value: Qt reads the C++ QRect, which stays Python's own.
      May be left out, as in Qt: a new 'QRect()' is then passed on.
    """
    #  void QRasterPaintEnginePrivate::drawImage(const QPointF &pt, const
    #      QImage &img, SrcOverBlendFunc func, const QRect &clip, int alpha,
    #      const QRect &sr)
    if sr is None:
      from ..QtCore import QRect
      sr = QRect()
    self.uglySide.call(
        'ritual_ZN25QRasterPaintEnginePrivate9drawImageERK7QPointFRK6QImage'
        'PFvPhiPKhiiiiERK5QRectiSD_',
        self._valueOf(pt, 'QPointF'), self._valueOf(img), func,
        self._valueOf(clip), alpha, self._valueOf(sr),
    )

  @overload(QPointF, QImage, QRect)
  @overload(QPointF, QImage, QRect, QRect)
  def blitImage(
      self,
      pt: QPointF,
      img: QImage,
      clip: QRect,
      sr: Optional[QRect] = None,
  ) -> None:
    """
    Calls Qt's 'void QRasterPaintEnginePrivate::blitImage(const QPointF &pt,
    const QImage &img, const QRect &clip, const QRect &sr)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qrasterpaintengineprivate.html#blitImage

    Parameters
    ----------

    pt : QPointF
      Passed on as a value: Qt reads the C++ QPointF, which stays Python's
      own.

    img : QImage
      Passed on as a value: Qt reads the C++ QImage, which stays Python's
      own.

    clip : QRect
      Passed on as a value: Qt reads the C++ QRect, which stays Python's own.

    sr : Optional[QRect]
      Passed on as a value: Qt reads the C++ QRect, which stays Python's own.
      May be left out, as in Qt: a new 'QRect()' is then passed on.
    """
    #  void QRasterPaintEnginePrivate::blitImage(const QPointF &pt, const
    #      QImage &img, const QRect &clip, const QRect &sr)
    if sr is None:
      from ..QtCore import QRect
      sr = QRect()
    self.uglySide.call(
        'ritual_ZN25QRasterPaintEnginePrivate9blitImageERK7QPointFRK6QImage'
        'RK5QRectS8_',
        self._valueOf(pt, 'QPointF'), self._valueOf(img),
        self._valueOf(clip), self._valueOf(sr),
    )

  @overload(QSpanData)
  @overload(NoneType)
  def initializeRasterizer(self, data: Optional[QSpanData]) -> None:
    """
    Calls Qt's 'void
    QRasterPaintEnginePrivate::initializeRasterizer(QSpanData *data)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qrasterpaintengineprivate.html

    Parameters
    ----------

    data : Optional[QSpanData]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QRasterPaintEnginePrivate::initializeRasterizer(QSpanData *data)
    self.uglySide.call(
        'ritual_ZN25QRasterPaintEnginePrivate20initializeRasterizerEP9QSpan'
        'Data',
        self._addressOf(data),
    )

  def recalculateFastImages(self) -> None:
    """
    Calls Qt's 'void QRasterPaintEnginePrivate::recalculateFastImages()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qrasterpaintengineprivate.html
    """
    #  void QRasterPaintEnginePrivate::recalculateFastImages()
    self.uglySide.call(
        'ritual_ZN25QRasterPaintEnginePrivate21recalculateFastImagesEv',
    )

  @staticmethod
  def rasterize(*__, **_) -> Never:
    """
    - Qt's 'void QRasterPaintEnginePrivate::rasterize(QT_FT_Outline *outline,
      ProcessSpans callback, void *userData, QRasterBuffer *rasterBuffer)':
      Qt's library has no name for it, and its code in Qt's source does not
      compile apart from its file: use of undeclared identifier
      'q_gray_rendered_spans'.
    - Qt's 'void QRasterPaintEnginePrivate::rasterize(QT_FT_Outline *outline,
      ProcessSpans callback, QSpanData *spanData, QRasterBuffer
      *rasterBuffer)': leans on 'QRasterizer::rasterize(QT_FT_Outline_
      const*, Qt::FillRule)', which Qt's source does not mark for use from
      outside Qt and has no code for that could be taken.
    """
    raise NotImplementedError(
        "'QRasterPaintEnginePrivate.rasterize' has no cute function yet. "
        "Qt's 'void QRasterPaintEnginePrivate::rasterize(QT_FT_Outline "
        "*outline, ProcessSpans callback, void *userData, QRasterBuffer "
        "*rasterBuffer)': Qt's library has no name for it, and its code in "
        "Qt's source does not compile apart from its file: use of "
        "undeclared identifier 'q_gray_rendered_spans'. Qt's 'void "
        "QRasterPaintEnginePrivate::rasterize(QT_FT_Outline *outline, "
        "ProcessSpans callback, QSpanData *spanData, QRasterBuffer "
        "*rasterBuffer)': leans on 'QRasterizer::rasterize(QT_FT_Outline_ "
        "const*, Qt::FillRule)', which Qt's source does not mark for use "
        "from outside Qt and has no code for that could be taken.")

  @staticmethod
  def updateMatrixData(*__, **_) -> Never:
    """
    Qt's 'void QRasterPaintEnginePrivate::updateMatrixData(QSpanData
    *spanData, const QBrush &brush, const QTransform &brushMatrix)': leans on
    'qBlendTexture(int, QT_FT_Span_ const*, void*)', which Qt's source does
    not mark for use from outside Qt and has no code for that could be taken.
    """
    raise NotImplementedError(
        "'QRasterPaintEnginePrivate.updateMatrixData' has no cute function "
        "yet. Qt's 'void "
        "QRasterPaintEnginePrivate::updateMatrixData(QSpanData *spanData, "
        "const QBrush &brush, const QTransform &brushMatrix)': leans on "
        "'qBlendTexture(int, QT_FT_Span_ const*, void*)', which Qt's source "
        "does not mark for use from outside Qt and has no code for that "
        "could be taken.")
