"""
QPlatformBackingStore binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by hand on 2026-12-15, whole, and kept by hand; see
#  bin/dev_tooling/by_hand.txt. Qt declares QPlatformBackingStore in
#  'qpa/qplatformbackingstore.h', a folder of headers ClassGenerator writes
#  no class file for.
from __future__ import annotations

import ctypes
import weakref
from typing import TYPE_CHECKING

from worktoy.dispatch import overload
from worktoy.keenum import Kee

from ..cute import CuteFlags, CuteMixin, CuteNum, MetaCute, WAIT
from ..occult import Rituals

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Any, Optional, Tuple

  from ..QtCore import QPoint, QSize
  from . import QBackingStore, QImage, QPaintDevice
  from . import QPlatformBackingStoreRhiConfig, QPlatformGraphicsBuffer
  from . import QPlatformTextureList, QRegion, QRhi, QRhiResourceUpdateBatch
  from . import QRhiTexture, QWindow
else:
  #  The cute classes the signatures below name, each brought in by the
  #  program that uses it; see 'WAIT'.
  QPlatformBackingStoreRhiConfig = WAIT['QPlatformBackingStoreRhiConfig']
  QPlatformTextureList = WAIT['QPlatformTextureList']
  QPoint = WAIT['QPoint']
  QRegion = WAIT['QRegion']
  QRhiResourceUpdateBatch = WAIT['QRhiResourceUpdateBatch']
  QSize = WAIT['QSize']
  QWindow = WAIT['QWindow']


class QPlatformBackingStore(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's QPlatformBackingStore: what the platform of Qt (the
  part of it that talks to X11, Wayland, macOS or Windows) has behind a
  QBackingStore, the picture of a window that the processor draws:

    store = QBackingStore(window)
    store.resize(window.size())
    ...
    store.handle().toImage().save('window.png')

  An eldritch class: a program cannot make one, and Qt hands them out, by its
  public 'QBackingStore.handle()'. Python never removes the C++
  QPlatformBackingStore: it goes with its QBackingStore.

  What exists
  -----------

  Every function Qt's QPlatformBackingStore offers a program, 15 in all:
  'window', 'backingStore', 'paintDevice', 'flush', 'rhiFlush', 'toImage',
  'toTexture', 'graphicsBuffer', 'resize', 'scroll', 'beginPaint',
  'endPaint', 'createRhi', 'rhi' and 'graphicsDeviceReportedLost'. The
  enumerating class 'FlushResult' and the flags class 'TextureFlag'.

  What is left out, and why
  -------------------------

  - Qt's 'void QPlatformBackingStore::surfaceAboutToBeDestroyed()': Qt
    declares it and writes it nowhere, so there is nothing to call.

  What to expect
  --------------

  - Sizes, places and regions here are in the pixels of the screen, while
    QBackingStore counts in pixels that do not depend on the device. The
    functions both have, 'resize', 'beginPaint', 'endPaint', 'scroll',
    'flush' and 'paintDevice', are what Qt calls for those of QBackingStore,
    and a program calls the ones of QBackingStore.
  - 'toImage' is the picture itself, which QBackingStore has no function for.
  - 'createRhi' makes a QRhi that 'rhiFlush' brings the picture to the window
    by, with textures over and under it, as Qt does for a window holding a
    QOpenGLWidget. Where the platform of Qt draws by no graphics API, as
    'offscreen' and 'minimal', it makes none, 'rhi' stays None, and
    'rhiFlush' gives 'FlushResult.FlushFailed'.
  - Qt removes a QPlatformBackingStore with its QBackingStore, and says
    nothing of it. The cute object holds its QBackingStore, so one a program
    made stays; that of a widget goes with the window of the widget. Every
    call on the cute object, and every use of it as an argument, then raises
    'RuntimeError', and nothing reaches C++.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++. None is refused for every window, as Qt reads it
    without looking.
  """

  #  The enumerating class and the flags class Qt writes inside
  #  QPlatformBackingStore, each a class in here as in C++.

  class FlushResult(CuteNum):
    """
    Qt's 'QPlatformBackingStore::FlushResult', with the 3 names Qt gives in
    it: how 'rhiFlush' went.
    """

    FlushSuccess = Kee[int](0)
    FlushFailed = Kee[int](1)
    FlushFailedDueToLostDevice = Kee[int](2)

  class TextureFlag(CuteFlags, number='unsigned int'):
    """
    Qt's 'QPlatformBackingStore::TextureFlag', with the 3 names Qt gives in
    it: what is to be done with the texture 'toTexture' gives, as it is
    drawn. With 'TextureSwizzle' red and blue change places, with
    'TextureFlip' the picture stands on its head, and with
    'TexturePremultiplied' the colors were multiplied by the alpha already.
    Qt names the type of its combinations
    'QPlatformBackingStore::TextureFlags'.
    """

    TextureSwizzle = 0x1
    TextureFlip = 0x2
    TexturePremultiplied = 0x4

  TextureFlags = TextureFlag

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QPlatformBackingStore'

  #  A program may use a QPlatformBackingStore and may not make one: Qt's
  #  platform plugin alone makes them. So calling the class raises
  #  'EldritchError'; see 'MetaCute.isEldritch'.
  __eldritch_class__ = True

  #  Fallback Variables

  #  Private Variables

  #  Public Variables

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def window(self) -> QWindow:
    """
    Calls Qt's 'QWindow *QPlatformBackingStore::window() const': the window
    the QBackingStore was made for.

    Returns
    -------

    QWindow
      The cute object standing for what Qt gave back.
    """
    #  QWindow *QPlatformBackingStore::window() const
    address = self.uglySide.call('ritual_cute_platform_backing_store_window')
    from . import QWindow
    return QWindow._cuteAt(address)

  def backingStore(self) -> QBackingStore:
    """
    Calls Qt's 'QBackingStore *QPlatformBackingStore::backingStore() const':
    the QBackingStore this is behind.

    Returns
    -------

    QBackingStore
      The cute object standing for what Qt gave back, the one whose
      'handle()' gave this.
    """
    #  QBackingStore *QPlatformBackingStore::backingStore() const
    address = self.uglySide.call(
        'ritual_cute_platform_backing_store_backing_store')
    from . import QBackingStore
    return QBackingStore._cuteAt(address)

  def toImage(self) -> QImage:
    """
    Calls Qt's 'QImage QPlatformBackingStore::toImage() const': the picture
    as it stands, painted with 'QBackingStore.paintDevice()'.

    Returns
    -------

    QImage
      A new cute QImage with pixels of its own, which Python owns: what Qt
      gives may read the memory the picture is painted in, which the next
      'resize' removes, so it is copied here. Empty before the first
      'resize', and where the platform keeps no such picture, as
      'minimalegl'.
    """
    #  QImage QPlatformBackingStore::toImage() const
    address = self.uglySide.call(
        'ritual_cute_platform_backing_store_to_image')
    from . import QImage
    return QImage._cuteOwning(address)

  def graphicsBuffer(self) -> Optional[QPlatformGraphicsBuffer]:
    """
    Calls Qt's 'QPlatformGraphicsBuffer
    *QPlatformBackingStore::graphicsBuffer() const': the memory the picture
    is painted in.

    Returns
    -------

    Optional[QPlatformGraphicsBuffer]
      The cute object standing for what Qt gave back, which goes with the
      next 'resize'. None where the platform has none: X11 and macOS alone
      do.
    """
    #  QPlatformGraphicsBuffer *QPlatformBackingStore::graphicsBuffer() const
    address = self.uglySide.call(
        'ritual_cute_platform_backing_store_graphics_buffer')
    from . import QPlatformGraphicsBuffer
    return QPlatformGraphicsBuffer._cuteAt(address)

  @overload(QWindow)
  def rhi(self, window: QWindow) -> Optional[QRhi]:
    """
    Calls Qt's 'QRhi *QPlatformBackingStore::rhi(QWindow *window) const': the
    QRhi 'createRhi' made for a window of this 'surfaceType()'.

    Parameters
    ----------

    window : QWindow
      Passed on as the address of the C++ object. None is refused: Qt reads
      the window without looking.

    Returns
    -------

    Optional[QRhi]
      The cute object standing for what Qt gave back, or None before
      'createRhi' and where it made none. Qt owns the QRhi, which goes with
      the QBackingStore; the cute QRhi holds this object, so it stays while
      the program holds it.
    """
    #  QRhi *QPlatformBackingStore::rhi(QWindow *window) const
    address = self.uglySide.call(
        'ritual_cute_platform_backing_store_rhi',
        self._lentAddressOf(window))
    if address is None:
      return None
    from . import QRhi
    rhi = QRhi._cuteAt(address)
    rhi.__held_inside__ = self
    return rhi

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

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
  def _cuteAt(
      cls, address: Optional[int],
  ) -> Optional[QPlatformBackingStore]:
    """
    Gives the cute object standing for the C++ object at an address that a
    ritual gave back, as 'CuteMixin._cuteAt'. It is found by its
    QBackingStore, which notes the one made for it, and never by its address
    alone: Qt says nothing when it removes one, and may have another object
    at the same address soon after.

    Parameters
    ----------

    address : Optional[int]
      What the ritual gave back: an address, or None.

    Returns
    -------

    Optional[QPlatformBackingStore]
      The cute object, which holds its QBackingStore, or None.
    """
    if address is None:
      return None
    from . import QBackingStore
    #  QBackingStore *QPlatformBackingStore::backingStore() const
    store = QBackingStore._cuteAt(Rituals.callFrom(
        'QtGui', 'ritual_cute_platform_backing_store_backing_store',
        address))
    if store is None:
      return super()._cuteAt(address)
    noted = store.__platform_side__
    cuteSide = None if noted is None else noted()
    if cuteSide is None:
      cuteSide = cls._cuteInside(address, store)
      store.__platform_side__ = weakref.ref(cuteSide)
    return cuteSide

  def _getUglySide(self, **kwargs) -> Any:
    """
    Gives the Ugly, as 'CuteMixin._getUglySide', which every call and every
    use as an argument asks for, once the QBackingStore has said that its
    window is still there; see 'QBackingStore._getUglySide', which raises
    'RuntimeError' where it is not. Reading this one then ends the program.
    """
    store = self.__held_inside__
    if store is not None:
      store._getUglySide()
    return super()._getUglySide(**kwargs)

  def _checkTextures(
      self, window: QWindow, textures: QPlatformTextureList,
  ) -> None:
    """
    Refuses what 'rhiFlush' cannot draw: Qt reads a texture that was removed
    all the same, and one of another QRhi is none to the graphics card.

    Raises
    ------

    RuntimeError
      A texture of the list was removed by its 'deleteLater()'.

    ValueError
      A texture of the list belongs to another QRhi than the one this draws
      by.
    """
    rhi = self.rhi(window)
    if rhi is None:
      return
    for texture in textures.__kept_textures__:
      if texture is None or texture.rhi() is rhi:
        continue
      info = """'rhiFlush' draws by the QRhi that 'rhi(window)' gives, and
      the list holds a texture of another one: make the textures with that
      QRhi."""
      raise ValueError(' '.join(info.split()))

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

  def paintDevice(self) -> Optional[QPaintDevice]:
    """
    Calls Qt's 'QPaintDevice *QPlatformBackingStore::paintDevice()': what a
    QPainter paints the picture on. It is there from 'beginPaint' to
    'endPaint' alone, and another 'resize' may put another in its place: ask
    for it each time.

    Returns
    -------

    Optional[QPaintDevice]
      The cute object standing for what Qt gave back, or None.
    """
    #  QPaintDevice *QPlatformBackingStore::paintDevice()
    address = self.uglySide.call(
        'ritual_cute_platform_backing_store_paint_device')
    from . import QPaintDevice
    return QPaintDevice._cuteAt(address)

  @overload(QWindow, QRegion, QPoint)
  def flush(self, window: QWindow, region: QRegion, offset: QPoint) -> None:
    """
    Calls Qt's 'void QPlatformBackingStore::flush(QWindow *window, const
    QRegion &region, const QPoint &offset)': brings a part of the picture to
    a window. 'QBackingStore.flush' is what a program calls.

    Parameters
    ----------

    window : QWindow
      Passed on as the address of the C++ object: the window of this picture,
      or one inside it. None is refused: Qt reads the window without looking.

    region : QRegion
      Passed on as a value: Qt reads the C++ QRegion, which stays Python's
      own. In the pixels of 'window'.

    offset : QPoint
      Passed on as a value: Qt reads the C++ QPoint, which stays Python's
      own. Where 'window' lies in the picture.

    Raises
    ------

    ValueError
      The window has nothing of the platform behind it yet. Wayland and
      macOS read that without looking.
    """
    if window.handle() is None:
      info = """The window has nothing of the platform behind it yet, so a
      picture cannot be brought to it: 'window.create()' makes that, and so
      does showing the window."""
      raise ValueError(' '.join(info.split()))
    #  void QPlatformBackingStore::flush(QWindow *window, const QRegion
    #      &region, const QPoint &offset)
    self.uglySide.call(
        'ritual_cute_platform_backing_store_flush',
        self._lentAddressOf(window), self._valueOf(region),
        self._valueOf(offset),
    )

  @overload(QWindow, float, QRegion, QPoint, QPlatformTextureList, bool)
  @overload(
      QWindow, float, QRegion, QPoint, QPlatformTextureList, bool, float)
  def rhiFlush(
      self,
      window: QWindow,
      sourceDevicePixelRatio: float,
      region: QRegion,
      offset: QPoint,
      textures: QPlatformTextureList,
      translucentBackground: bool,
      sourceTransformFactor: float = 0.0,
  ) -> FlushResult:
    """
    Calls Qt's 'QPlatformBackingStore::FlushResult
    QPlatformBackingStore::rhiFlush(QWindow *window, qreal
    sourceDevicePixelRatio, const QRegion &region, const QPoint &offset,
    QPlatformTextureList *textures, bool translucentBackground, qreal
    sourceTransformFactor)': draws the picture into a window by the QRhi
    'createRhi' made, with the textures of a list under it, and over it
    where they have the flag 'QPlatformTextureList.Flag.StacksOnTop'.

    Parameters
    ----------

    window : QWindow
      Passed on as the address of the C++ object: the window of this picture,
      or one inside it. None is refused: Qt reads the window without looking.

    sourceDevicePixelRatio : float
      Passed on as it is: how many pixels of the picture one pixel of the
      window takes.

    region : QRegion
      Passed on as a value: what of the picture changed since the last time.

    offset : QPoint
      Passed on as a value: where 'window' lies in the picture.

    textures : QPlatformTextureList
      Passed on as the address of the C++ object, which Qt reads and does not
      keep. One with no texture is for the picture alone. None is refused: Qt
      reads the list without looking.

    translucentBackground : bool
      Passed on as it is: whether what is under the picture is see-through,
      and not black.

    sourceTransformFactor : float
      Passed on as it is: by what 'region' and 'offset' are to be multiplied.
      May be left out, as in Qt: it is then 0, which stands for
      'sourceDevicePixelRatio'.

    Returns
    -------

    FlushResult
      The member standing for the number Qt gave back: 'FlushFailed' where
      there is no QRhi. 'FlushSuccess' as well, and nothing drawn, for a
      window that was not shown yet.

    Raises
    ------

    RuntimeError
      A texture of the list was removed by its 'deleteLater()'.

    ValueError
      A texture of the list belongs to another QRhi; see '_checkTextures'.
    """
    self._checkTextures(window, textures)
    #  QPlatformBackingStore::FlushResult QPlatformBackingStore::rhiFlush(
    #      QWindow *window, qreal sourceDevicePixelRatio, const QRegion
    #      &region, const QPoint &offset, QPlatformTextureList *textures,
    #      bool translucentBackground, qreal sourceTransformFactor)
    return QPlatformBackingStore.FlushResult(self.uglySide.call(
        'ritual_cute_platform_backing_store_rhi_flush',
        self._lentAddressOf(window), sourceDevicePixelRatio,
        self._valueOf(region), self._valueOf(offset),
        self._lentAddressOf(textures), translucentBackground,
        sourceTransformFactor,
    ))

  @overload(QRhiResourceUpdateBatch, QRegion)
  def toTexture(
      self,
      resourceUpdates: QRhiResourceUpdateBatch,
      dirtyRegion: QRegion,
  ) -> Tuple[Optional[QRhiTexture], TextureFlags]:
    """
    Calls Qt's 'QRhiTexture *QPlatformBackingStore::toTexture(
    QRhiResourceUpdateBatch *resourceUpdates, const QRegion &dirtyRegion,
    TextureFlags *flags) const': the picture as a texture of the QRhi that
    'rhi(window())' gives, filled once the batch was run.

    Parameters
    ----------

    resourceUpdates : QRhiResourceUpdateBatch
      Passed on as the address of the C++ object: a batch of that QRhi, which
      Qt adds the upload of the pixels to. None is refused: Qt reads the
      batch without looking.

    dirtyRegion : QRegion
      Passed on as a value: what of the picture changed since the last time.
      With an empty one and the size unchanged the texture stays as it is.

    Returns
    -------

    Tuple[Optional[QRhiTexture], TextureFlags]
      The cute object standing for the texture, or None where there is no
      picture; and how it is to be drawn, which C++ writes into 'flags'. Qt
      owns the texture: ask for it anew before each use, and never remove it.

    Raises
    ------

    RuntimeError
      There is no QRhi yet, which 'createRhi' makes: Qt reads it without
      looking.

    ValueError
      The batch belongs to another QRhi.
    """
    rhi = self.rhi(self.window())
    if rhi is None:
      info = """There is no QRhi to make a texture with: 'createRhi' makes
      one, where the platform of Qt draws by a graphics API."""
      raise RuntimeError(' '.join(info.split()))
    kept = resourceUpdates.__kept_rhi__
    if kept is not None and kept is not rhi:
      info = """The batch belongs to another QRhi than the one the picture
      is drawn by: take one from 'rhi(window()).nextResourceUpdateBatch()'.
      """
      raise ValueError(' '.join(info.split()))
    #  QRhiTexture *QPlatformBackingStore::toTexture(QRhiResourceUpdateBatch
    #      *resourceUpdates, const QRegion &dirtyRegion, TextureFlags
    #      *flags) const
    told = ctypes.c_int(0)
    address = self.uglySide.call(
        'ritual_cute_platform_backing_store_to_texture',
        self._lentAddressOf(resourceUpdates), self._valueOf(dirtyRegion),
        ctypes.addressof(told),
    )
    flags = QPlatformBackingStore.TextureFlags(told.value)
    if address is None:
      return None, flags
    from . import QRhiTexture
    texture = QRhiTexture._cuteAt(address)
    texture.__kept_rhi__ = rhi
    return texture, flags

  @overload(QSize, QRegion)
  def resize(self, size: QSize, staticContents: QRegion) -> None:
    """
    Calls Qt's 'void QPlatformBackingStore::resize(const QSize &size, const
    QRegion &staticContents)'. 'QBackingStore.resize' is what a program
    calls: it notes the size as well.

    Parameters
    ----------

    size : QSize
      Passed on as a value: Qt reads the C++ QSize, which stays Python's own.
      In the pixels of the screen.

    staticContents : QRegion
      Passed on as a value: what of the picture is to stay as it is, where
      the platform does that.
    """
    #  void QPlatformBackingStore::resize(const QSize &size, const QRegion
    #      &staticContents)
    self.uglySide.call(
        'ritual_cute_platform_backing_store_resize', self._valueOf(size),
        self._valueOf(staticContents),
    )

  @overload(QRegion, int, int)
  def scroll(self, area: QRegion, dx: int, dy: int) -> bool:
    """
    Calls Qt's 'bool QPlatformBackingStore::scroll(const QRegion &area, int
    dx, int dy)': moves a part of the picture, and says whether the platform
    does that.

    Parameters
    ----------

    area : QRegion
      Passed on as a value: Qt reads the C++ QRegion, which stays Python's
      own.

    dx : int
      Passed on as it is: how many pixels to the right.

    dy : int
      Passed on as it is: how many pixels down.
    """
    #  bool QPlatformBackingStore::scroll(const QRegion &area, int dx, int
    #      dy)
    return self.uglySide.call(
        'ritual_cute_platform_backing_store_scroll', self._valueOf(area),
        dx, dy,
    )

  @overload(QRegion)
  def beginPaint(self, region: QRegion) -> None:
    """
    Calls Qt's 'void QPlatformBackingStore::beginPaint(const QRegion
    &region)': what is done before a part of the picture is painted, as
    making it see-through.

    Parameters
    ----------

    region : QRegion
      Passed on as a value: Qt reads the C++ QRegion, which stays Python's
      own.
    """
    #  void QPlatformBackingStore::beginPaint(const QRegion &region)
    self.uglySide.call(
        'ritual_cute_platform_backing_store_begin_paint',
        self._valueOf(region),
    )

  def endPaint(self) -> None:
    """
    Calls Qt's 'void QPlatformBackingStore::endPaint()': what is done once
    the picture was painted. It follows a 'beginPaint', and the QPainter on
    'paintDevice()' is ended before.
    """
    #  void QPlatformBackingStore::endPaint()
    self.uglySide.call('ritual_cute_platform_backing_store_end_paint')

  @overload(QWindow, QPlatformBackingStoreRhiConfig)
  def createRhi(
      self,
      window: QWindow,
      config: QPlatformBackingStoreRhiConfig,
  ) -> None:
    """
    Calls Qt's 'void QPlatformBackingStore::createRhi(QWindow *window,
    QPlatformBackingStoreRhiConfig config)': makes the QRhi 'rhiFlush' draws
    by, for every window of the 'surfaceType()' of this one. 'rhi(window)'
    then gives it, or None where Qt could make none, which it writes a
    warning of. Nothing happens where there is one already, and with a
    'config' that is not enabled.

    Parameters
    ----------

    window : QWindow
      Passed on as the address of the C++ object. None is refused: Qt reads
      the window without looking.

    config : QPlatformBackingStoreRhiConfig
      Passed on as a value: which graphics API to draw by.
    """
    #  void QPlatformBackingStore::createRhi(QWindow *window,
    #      QPlatformBackingStoreRhiConfig config)
    self.uglySide.call(
        'ritual_cute_platform_backing_store_create_rhi',
        self._lentAddressOf(window), self._valueOf(config),
    )

  @overload(QWindow)
  def graphicsDeviceReportedLost(self, window: QWindow) -> None:
    """
    Calls Qt's 'void QPlatformBackingStore::graphicsDeviceReportedLost(
    QWindow *window)': what Qt does when 'rhiFlush' gave
    'FlushResult.FlushFailedDueToLostDevice'. The QRhi of this window is
    removed and another made in its place, which 'rhi(window)' then gives;
    the cute QRhi the program held refuses every call from then on. What the
    program made with the old one, as a texture, is removed before, as in
    C++. Nothing happens where there is no QRhi.

    Parameters
    ----------

    window : QWindow
      Passed on as the address of the C++ object. None is refused: Qt reads
      the window without looking.
    """
    rhi = self.rhi(window)
    if rhi is not None:
      #  What is said as Qt tells of its end; see 'QRhi._endAt'.
      rhi.__end_reason__ = (
          "Qt removed it: 'graphicsDeviceReportedLost' was called")
    #  void QPlatformBackingStore::graphicsDeviceReportedLost(QWindow
    #      *window)
    self.uglySide.call(
        'ritual_cute_platform_backing_store_graphics_device_reported_lost',
        self._lentAddressOf(window),
    )
    if rhi is not None and not rhi.uglySide.isEmptied():
      rhi._endLoan(rhi.__end_reason__)
