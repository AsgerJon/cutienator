"""
QCanvasRhiPaintDriver binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtCanvasPainter/qcanvasrhipaintdriver.h, Qt 6.12.0. Changes made here are
#  lost, save '_callGrabbed', '_dropGrabbed', '_getGrabHold', '_holdGrab',
#  'grabCanvas', written by hand on 2026-12-06, and 'beginPaint', 'endPaint',
#  'renderPaint', 'resetForNewFrame', 'grabCanvas', '_readyFactory',
#  '_paintOn', '_openPaint', '_checkOpen', '_dropPaint', '_forgetImages',
#  '_isGrabbing', '_holdGrab', '_callGrabbed', '__doc__', written by hand on
#  2026-12-22, and kept by hand; see bin/dev_tooling/by_hand.txt.
from __future__ import annotations

import math
from typing import TYPE_CHECKING

from worktoy.dispatch import overload

from ..cute import CuteMixin, CuteFlags, MetaCute, WAIT
from ..occult import Rituals
from ..QtCore import Qt
#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from ..QtCore import QObject, QSize
  from ..QtGui import QColor, QMatrix4x4, QRhiCommandBuffer
  from ..QtGui import QRhiRenderTarget, QRhiTexture
  from . import QCanvasOffscreenCanvas, QCanvasPainterFactory
  from typing import Any, Callable, Never, Optional, Tuple
else:
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  QCanvasOffscreenCanvas = WAIT['QCanvasOffscreenCanvas']
  QColor = WAIT['QColor']
  QMatrix4x4 = WAIT['QMatrix4x4']
  QObject = WAIT['QObject']
  QRhiCommandBuffer = WAIT['QRhiCommandBuffer']
  QRhiRenderTarget = WAIT['QRhiRenderTarget']
  QSize = WAIT['QSize']


class QCanvasRhiPaintDriver(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's QCanvasRhiPaintDriver: a plain Python object standing
  in front of one C++ QCanvasRhiPaintDriver.

  What exists
  -----------

  Every function of Qt's QCanvasRhiPaintDriver that has a ritual and that
  Python can call so far, 5 names in all: 'resetForNewFrame', 'endPaint',
  'renderPaint', 'grabCanvas', 'beginPaint'. It can be made from Python, in 1
  way; see '__init__'. One made so has nothing to paint with, as in C++: the
  one to use is that of 'QCanvasPainterFactory.paintDriver'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QCanvasRhiPaintDriver::~QCanvasRhiPaintDriver()': the destructor:
    Python never removes a C++ QCanvasRhiPaintDriver.

  What has no ritual
  ------------------

  4 of the 14 functions Qt declares: 4 forbidden. Its 1 template,
  'grabCanvas', has a ritual written by hand.

  What to expect
  --------------

  - The C++ QCanvasRhiPaintDriver is created at the first use, not by
    'QCanvasRhiPaintDriver(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++ QCanvasRhiPaintDriver.
  - Qt does not look whether a driver has something to paint with, whether
    a frame is being recorded, and whether what it is handed is of its QRhi,
    and ends the program where not: each is refused in Python, with
    'RuntimeError' or 'ValueError'. Whether 'renderPaint' is called within a
    pass Qt does not tell: that is left to the program, as in C++.
  - Qt's template taking a functor, 'grabCanvas', is written by hand, on a
    ritual written by hand: any function of Python is taken, as
    'grabCanvas(canvas, context, function)', and Qt calls it with the
    picture, a QImage that is Python's own. Python holds the function as
    long as Qt holds its functor, and what it raises is raised where Python
    was. What cannot be called with the picture or with nothing is refused
    and never reaches C++; and a driver that is no driver of a
    QCanvasPainterFactory with its painter made, or whose factory is
    destroyed, has no valid renderer to grab by, which C++ ends the
    program for and Python refuses with 'RuntimeError'.
  """

  #  The enums Qt writes inside QCanvasRhiPaintDriver, each a class in here
  #  as in C++, and the names Qt has for the combinations of its flags enums.

  class BeginPaintFlag(CuteFlags, scoped=True):
    """
    The flags enum 'QCanvasRhiPaintDriver::BeginPaintFlag' of Qt, with the 1
    names Qt gives in it. Qt names the type of its combinations
    'QCanvasRhiPaintDriver::BeginPaintFlags'. C++ keeps these names inside
    the enum, so the class that holds the enum does not have them.
    """

    DepthTest = 0x1

  BeginPaintFlags = BeginPaintFlag

  class EndPaintFlag(CuteFlags, scoped=True):
    """
    The flags enum 'QCanvasRhiPaintDriver::EndPaintFlag' of Qt, with the 1
    names Qt gives in it. Qt names the type of its combinations
    'QCanvasRhiPaintDriver::EndPaintFlags'. C++ keeps these names inside the
    enum, so the class that holds the enum does not have them.
    """

    DoNotRecordRenderPass = 0x1

  EndPaintFlags = EndPaintFlag

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QCanvasRhiPaintDriver'

  #  Qt's '~QCanvasRhiPaintDriver()'. C++ cannot copy the class, and nothing
  #  of Qt takes one over, so Python owns the C++ QCanvasRhiPaintDriver
  #  behind a cute one a program made, and removes it by this ritual when the
  #  cute object goes.
  __delete_ritual__ = 'ritual_ZN21QCanvasRhiPaintDriverD1Ev'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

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

  @overload()
  def __init__(self) -> None:
    """
    Notes what was given, for Qt's
    'QCanvasRhiPaintDriver::QCanvasRhiPaintDriver()', which is called at the
    first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qcanvasrhipaintdriver.html#QCanvasRhiPaintDriver
    """
    #  QCanvasRhiPaintDriver::QCanvasRhiPaintDriver()
    self._noteCreation(QCanvasRhiPaintDriver, lambda: Rituals.callFrom(
        'QtCanvasPainter', 'ritual_ZN21QCanvasRhiPaintDriverC1Ev',
    ))

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  DOMAIN SPECIFIC  # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def _readyFactory(self, function: str) -> QCanvasPainterFactory:
    """
    Gives the factory this driver is of, whose renderer it paints with.

    Raises
    ------

    RuntimeError
      It is of none: a program made it, by 'QCanvasRhiPaintDriver()'.
    """
    factory = self.__held_inside__
    if factory is None:
      infoSpec = """%s was called on a driver with nothing to paint with.
      Only that of a QCanvasPainterFactory has it ('paintDriver'), from
      'create' on; one made by 'QCanvasRhiPaintDriver()' never has."""
      raise RuntimeError(' '.join((infoSpec % function).split()))
    return factory

  @staticmethod
  def _openPaint(factory: QCanvasPainterFactory, *handed: Any) -> None:
    """Notes what 'beginPaint' was handed, and holds it until 'endPaint'.
    Within a paint that is still open Qt warns and goes on with that one."""
    if factory.__open_paint__ is None:
      factory.__open_paint__ = handed
      factory.__waiting_paint__ = factory.__lost_paint__ = None

  @staticmethod
  def _checkOpen(
      factory: QCanvasPainterFactory,
      handed: Tuple[Any, ...],
      function: str,
  ) -> None:
    """
    Looks whether what 'beginPaint' was handed is still there, and its frame.

    Raises
    ------

    RuntimeError
      The frame has ended, or the render target was removed.
    """
    factory._checkFrame(function)
    for one in handed[:2]:
      one.uglySide.getAddress()

  def _dropPaint(self, factory: QCanvasPainterFactory) -> None:
    """Ends a paint whose render target or QRhi is gone, with nothing drawn:
    Qt takes no other one before that. Neither of the two reads what the
    paint was begun with, once there is nothing to draw."""
    #  void QCanvasRhiPaintDriver::resetForNewFrame()
    self.uglySide.call(
        'ritual_ZN21QCanvasRhiPaintDriver16resetForNewFrameEv')
    #  void QCanvasRhiPaintDriver::endPaint(EndPaintFlags flags)
    self.uglySide.call(
        'ritual_ZN21QCanvasRhiPaintDriver8endPaintE6QFlagsINS_12EndPaintFla'
        'gEE', self.EndPaintFlag.DoNotRecordRenderPass.value)
    factory.__open_paint__ = None

  def _forgetImages(
      self,
      factory: QCanvasPainterFactory,
      cb: QRhiCommandBuffer,
      texture: Optional[QRhiTexture] = None,
  ) -> None:
    """
    Has Qt let go of the images whose texture is gone, as a paint begins; see
    'QCanvasPainter._forgetGone'. Qt does so as one on a render target
    begins, and not as one on a canvas does, where a copy or a pattern of
    such an image would have it read the texture: one on a render target that
    draws nothing goes before that.

    Parameters
    ----------

    factory : QCanvasPainterFactory
      That of this driver.

    cb : QRhiCommandBuffer
      What the paint is to begin with.

    texture : Optional[QRhiTexture]
      That of the canvas, for a paint on one.
    """
    painter = factory.painter()
    if factory.__open_paint__ is not None or not painter.__gone_images__:
      return
    painter._forgetGone()
    if texture is None:
      return
    from ..QtCore import QSize
    from ..QtGui import QColor, QRhiColorAttachment
    from ..QtGui import QRhiTextureRenderTargetDescription
    target = factory.__kept_rhi__.newTextureRenderTarget(
        QRhiTextureRenderTargetDescription(QRhiColorAttachment(texture)))
    color, size = QColor(), QSize(1, 1)
    self.uglySide.call(
        'ritual_cute_canvas_rhi_paint_driver_begin_paint',
        self._valueOf(cb), self._valueOf(target), self._valueOf(color),
        self._valueOf(size), 1.0, 0)
    self.uglySide.call(
        'ritual_ZN21QCanvasRhiPaintDriver8endPaintE6QFlagsINS_12EndPaintFla'
        'gEE', self.EndPaintFlag.DoNotRecordRenderPass.value)
    target.deleteLater()

  @staticmethod
  def _isGrabbing(factory: QCanvasPainterFactory) -> bool:
    """Says whether Qt is still to hand a picture to a function given to
    'grabCanvas' of the driver of a factory."""
    links = QCanvasRhiPaintDriver._getGrabHold()[2].values()
    return any(link[2] is factory for link in [*links])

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

  def resetForNewFrame(self) -> None:
    """
    Calls Qt's 'void QCanvasRhiPaintDriver::resetForNewFrame()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qcanvasrhipaintdriver.html#resetForNewFrame

    Raises
    ------

    RuntimeError
      The driver has nothing to paint with; see '_readyFactory'.
    """
    function = 'QCanvasRhiPaintDriver.resetForNewFrame'
    factory = self._readyFactory(function)
    factory._loseWaiting("'%s' was called" % function)
    #  void QCanvasRhiPaintDriver::resetForNewFrame()
    self.uglySide.call(
        'ritual_ZN21QCanvasRhiPaintDriver16resetForNewFrameEv',
    )

  def _paintOn(
      self,
      cb: QRhiCommandBuffer,
      rt: QRhiRenderTarget,
  ) -> QCanvasPainterFactory:
    """
    Looks whether this driver can paint into a render target, for the two
    forms of 'beginPaint' taking one, and gives its factory.

    Raises
    ------

    RuntimeError
      The driver has nothing to paint with, or no frame is being recorded.

    ValueError
      Either is of another QRhi, or the render target has no
      QRhiRenderPassDescriptor or no size.
    """
    function = 'QCanvasRhiPaintDriver.beginPaint'
    factory = self._readyFactory(function)
    for one in (cb, rt):
      factory._checkRhi(one, function)
    factory._checkFrame(function)
    #  Without the descriptor Qt cannot even tell the size.
    if rt.renderPassDescriptor() is None or rt.pixelSize().isEmpty():
      infoSpec = """%s was handed a %s that is not ready: it has to have a
      QRhiRenderPassDescriptor, and its 'create()' to have answered True."""
      info = infoSpec % (function, type(rt).__name__)
      raise ValueError(' '.join(info.split()))
    return factory

  @overload(QRhiCommandBuffer, QRhiRenderTarget)
  @overload(QRhiCommandBuffer, QRhiRenderTarget, QColor)
  @overload(QRhiCommandBuffer, QRhiRenderTarget, QColor, QSize)
  @overload(QRhiCommandBuffer, QRhiRenderTarget, QColor, QSize, float)
  @overload(
      QRhiCommandBuffer, QRhiRenderTarget, QColor, QSize, float,
      BeginPaintFlags)
  def beginPaint(
      self,
      cb: QRhiCommandBuffer,
      rt: QRhiRenderTarget,
      fillColor: Optional[QColor] = None,
      logicalSize: Optional[QSize] = None,
      dpr: float = 1.0,
      flags: BeginPaintFlags = BeginPaintFlags(),
  ) -> None:
    """
    Calls Qt's 'void QCanvasRhiPaintDriver::beginPaint(QRhiCommandBuffer *cb,
    QRhiRenderTarget *rt, QColor fillColor, QSize logicalSize, qreal dpr,
    BeginPaintFlags flags)': what the painter draws until 'endPaint' goes
    into 'rt'. Written by hand on 2026-12-22.

    Qt's own words:
    https://doc.qt.io/qt-6/qcanvasrhipaintdriver.html#beginPaint

    Parameters
    ----------

    cb : QRhiCommandBuffer
      Passed on as the address of its C++ object: that of the frame being
      recorded, with no pass open. Held until 'endPaint'.

    rt : QRhiRenderTarget
      Passed on as the address of its C++ object. Qt wants one with a color
      and a depth and stencil attachment. Held until 'endPaint'.

    fillColor : Optional[QColor]
      Passed on as a value: what 'rt' is filled with first. May be left out,
      as in Qt: it is then black.

    logicalSize : Optional[QSize]
      Passed on as a value. May be left out, as in Qt: the size of 'rt' is
      taken then.

    dpr : float
      Passed on as it is: how many pixels one unit of 'logicalSize' is. May
      be left out, as in Qt: it is then 1.0.

    flags : BeginPaintFlags
      Passed on as its number. May be left out, as in Qt: it is then
      BeginPaintFlags().

    Raises
    ------

    ValueError
      'cb' or 'rt' is of another QRhi, 'rt' is not ready, or 'dpr' is no
      number above 0 while 'logicalSize' says a size.

    RuntimeError
      The driver has nothing to paint with, or no frame is being recorded.
    """
    factory = self._paintOn(cb, rt)
    from ..QtCore import QSize
    from ..QtGui import QColor
    color = QColor(Qt.GlobalColor.black) if fillColor is None else fillColor
    size = QSize() if logicalSize is None else logicalSize
    if not size.isEmpty() and not (math.isfinite(dpr) and dpr > 0):
      infoSpec = """QCanvasRhiPaintDriver.beginPaint was handed a 'dpr' of
      %s: it is a number above 0."""
      raise ValueError(' '.join((infoSpec % dpr).split()))
    self._forgetImages(factory, cb)
    #  void QCanvasRhiPaintDriver::beginPaint(QRhiCommandBuffer *cb,
    #      QRhiRenderTarget *rt, QColor fillColor, QSize logicalSize, qreal
    #      dpr, BeginPaintFlags flags)
    self.uglySide.call(
        'ritual_cute_canvas_rhi_paint_driver_begin_paint',
        self._valueOf(cb), self._valueOf(rt), self._valueOf(color),
        self._valueOf(size), dpr, flags.value)
    self._openPaint(factory, cb, rt)

  @overload(QRhiCommandBuffer, QRhiRenderTarget, QMatrix4x4)
  @overload(QRhiCommandBuffer, QRhiRenderTarget, QMatrix4x4, BeginPaintFlags)
  def beginPaint(
      self,
      cb: QRhiCommandBuffer,
      rt: QRhiRenderTarget,
      matrix: QMatrix4x4,
      flags: BeginPaintFlags = BeginPaintFlags(),
  ) -> None:
    """
    Calls Qt's 'void QCanvasRhiPaintDriver::beginPaint(QRhiCommandBuffer *cb,
    QRhiRenderTarget *rt, const QMatrix4x4 &matrix, BeginPaintFlags flags)':
    as the form before, with a matrix of the program's own that takes pixels
    to where they are drawn. 'endPaint' with 'DoNotRecordRenderPass' is to
    follow. Written by hand on 2026-12-22.

    Qt's own words:
    https://doc.qt.io/qt-6/qcanvasrhipaintdriver.html#beginPaint

    Parameters
    ----------

    cb : QRhiCommandBuffer
      As of the form before.

    rt : QRhiRenderTarget
      As of the form before.

    matrix : QMatrix4x4
      Passed on as a value: Qt reads the C++ QMatrix4x4, which stays Python's
      own.

    flags : BeginPaintFlags
      Passed on as its number. May be left out, as in Qt: it is then
      BeginPaintFlags().

    Raises
    ------

    ValueError
      'cb' or 'rt' is of another QRhi, or 'rt' is not ready.

    RuntimeError
      The driver has nothing to paint with, or no frame is being recorded.
    """
    factory = self._paintOn(cb, rt)
    self._forgetImages(factory, cb)
    #  void QCanvasRhiPaintDriver::beginPaint(QRhiCommandBuffer *cb,
    #      QRhiRenderTarget *rt, const QMatrix4x4 &matrix, BeginPaintFlags
    #      flags)
    self.uglySide.call(
        'ritual_cute_canvas_rhi_paint_driver_begin_paint_matrix',
        self._valueOf(cb), self._valueOf(rt), self._valueOf(matrix),
        flags.value)
    self._openPaint(factory, cb, rt)

  @overload(QCanvasOffscreenCanvas, QRhiCommandBuffer)
  @overload(QCanvasOffscreenCanvas, QRhiCommandBuffer, BeginPaintFlags)
  def beginPaint(
      self,
      canvas: QCanvasOffscreenCanvas,
      cb: QRhiCommandBuffer,
      flags: BeginPaintFlags = BeginPaintFlags(),
  ) -> None:
    """
    Calls Qt's 'void QCanvasRhiPaintDriver::beginPaint(QCanvasOffscreenCanvas
    &canvas, QRhiCommandBuffer *cb, BeginPaintFlags flags)': what the painter
    draws until 'endPaint' goes into the canvas. Written by hand on
    2026-12-22.

    Qt's own words:
    https://doc.qt.io/qt-6/qcanvasrhipaintdriver.html#beginPaint

    Parameters
    ----------

    canvas : QCanvasOffscreenCanvas
      Passed on as the address of its C++ object, which stays Python's own.
      Qt warns at a null canvas and paints nothing.

    cb : QRhiCommandBuffer
      Passed on as the address of its C++ object: that of the frame being
      recorded, with no pass open. Held until 'endPaint'.

    flags : BeginPaintFlags
      Passed on as its number. May be left out, as in Qt: it is then
      BeginPaintFlags().

    Raises
    ------

    ValueError
      Either is of another QRhi.

    RuntimeError
      The driver has nothing to paint with, or no frame is being recorded.
    """
    function = 'QCanvasRhiPaintDriver.beginPaint'
    factory, texture = self._readyFactory(function), canvas.texture()
    for one in (cb,) if texture is None else (cb, texture):
      factory._checkRhi(one, function)
    factory._checkFrame(function)
    if texture is not None:
      self._forgetImages(factory, cb, texture)
    #  void QCanvasRhiPaintDriver::beginPaint(QCanvasOffscreenCanvas &canvas,
    #      QRhiCommandBuffer *cb, BeginPaintFlags flags)
    self.uglySide.call(
        'ritual_cute_canvas_rhi_paint_driver_begin_paint_canvas',
        self._valueOf(canvas), self._valueOf(cb), flags.value)
    if texture is not None:
      self._openPaint(factory, cb, canvas, canvas._textureAddress())

  @overload()
  @overload(EndPaintFlags)
  def endPaint(self, flags: EndPaintFlags = EndPaintFlags()) -> None:
    """
    Calls Qt's 'void QCanvasRhiPaintDriver::endPaint(EndPaintFlags flags)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qcanvasrhipaintdriver.html#endPaint

    Parameters
    ----------

    flags : EndPaintFlags
      Passed on as its number. May be left out, as in Qt: it is then
      EndPaintFlags(), and Qt records the pass that draws. With
      'DoNotRecordRenderPass' the program begins the pass itself and calls
      'renderPaint' in it.

    Raises
    ------

    RuntimeError
      The frame 'beginPaint' was called in has ended, or its render target
      was removed: Qt goes on writing into both. With the render target the
      paint is gone, and the next one can begin; what was drawn before it in
      the same frame may come out wrong.
    """
    factory = self.__held_inside__
    handed = None if factory is None else factory.__open_paint__
    if handed is not None:
      function = 'QCanvasRhiPaintDriver.endPaint'
      factory._checkFrame(function)
      if handed[1].uglySide.isEmptied() and not (
          handed[0].uglySide.isEmptied()):
        self._dropPaint(factory)
      self._checkOpen(factory, handed, function)
    #  void QCanvasRhiPaintDriver::endPaint(EndPaintFlags flags)
    self.uglySide.call(
        'ritual_ZN21QCanvasRhiPaintDriver8endPaintE6QFlagsINS_12EndPaintFla'
        'gEE',
        flags.value,
    )
    if handed is not None:
      factory.__open_paint__ = None
      if flags.value & self.EndPaintFlag.DoNotRecordRenderPass.value:
        factory.__waiting_paint__ = handed

  def renderPaint(self) -> None:
    """
    Calls Qt's 'void QCanvasRhiPaintDriver::renderPaint()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qcanvasrhipaintdriver.html#renderPaint

    Raises
    ------

    RuntimeError
      The driver has nothing to paint with; no 'endPaint' with
      'DoNotRecordRenderPass' came before, or it was drawn already; the
      painter has drawn more since, or a texture or a canvas it reads was
      removed; the frame has ended; or the render target was removed.
    """
    function = 'QCanvasRhiPaintDriver.renderPaint'
    factory = self._readyFactory(function)
    waiting = factory.__waiting_paint__
    if waiting is None:
      infoSpec = """%s has nothing to draw: it is called once after each
      'endPaint(QCanvasRhiPaintDriver.EndPaintFlag.DoNotRecordRenderPass)',
      in a pass the program began."""
      if factory.__lost_paint__ is not None:
        infoSpec += """ What the last one left is gone: %s.""" % (
            factory.__lost_paint__)
      raise RuntimeError(' '.join((infoSpec % function).split()))
    self._checkOpen(factory, waiting, function)
    #  void QCanvasRhiPaintDriver::renderPaint()
    self.uglySide.call('ritual_ZN21QCanvasRhiPaintDriver11renderPaintEv')
    factory.__waiting_paint__ = None

  @overload(QCanvasOffscreenCanvas, QObject, object)
  @overload(QCanvasOffscreenCanvas, NoneType, object)
  def grabCanvas(
      self,
      canvas: QCanvasOffscreenCanvas,
      context: Optional[QObject],
      callback: Callable,
  ) -> None:
    """
    Asks for the picture of an offscreen canvas and hands it to a
    function, as Qt's template 'void
    QCanvasRhiPaintDriver::grabCanvas<Functor>(const
    QCanvasOffscreenCanvas &canvas, const QObject *context, Functor
    &&callback)': 'driver.grabCanvas(canvas, context, lambda image:
    image.save("result.png"))'. Written by hand, on a ritual written by
    hand, which calls Qt's template with a functor of C++ around the
    function.

    Qt calls the function once the texture is read back, before this
    returns or later, with the picture, a QImage: a copy with pixels of
    its own, which is Python's and may be kept, where the image of C++
    is good for the call alone. A function taking nothing is called with
    nothing, as Qt calls a functor of C++ that takes nothing. What the
    function raises is raised where Python was, by
    'Rituals.keepException'.

    Python holds the function as long as Qt holds its functor: until it
    is called, or until Qt lets go of it uncalled, which it does for a
    null canvas and where the context is removed first.

    As in C++, the driver has to be one a QCanvasPainterFactory gave
    ('paintDriver'), with its painter made ('create'): one made by
    'QCanvasRhiPaintDriver()' has no renderer to read the texture by,
    and after the factory's 'destroy' the renderer is no longer valid,
    until 'create' again. Qt's own calls the renderer without asking
    whether it is there and valid, and C++ ends the program there.
    Python refuses instead: the ritual reads the renderer of the driver,
    and whether it is valid, where Qt 6.12.0 keeps them.

    Qt's own words:
    https://doc.qt.io/qt-6/qcanvasrhipaintdriver.html#grabCanvas

    Parameters
    ----------

    canvas : QCanvasOffscreenCanvas
      Passed on as a value: Qt reads the C++ QCanvasOffscreenCanvas, which
      stays Python's own.

    context : Optional[QObject]
      Passed on as the address of its C++ object. Where Qt removes it
      before the picture is there, the function is not called. None is
      passed on as no object.

    callback : Callable
      Any function of Python taking the picture, or nothing.

    Raises
    ------

    TypeException
      'callback' cannot be called.

    TypeError
      'callback' cannot be called with one argument or with none, which
      the C++ compiler refuses. Neither reaches C++.

    RuntimeError
      The driver has no valid renderer: it is no driver of a
      QCanvasPainterFactory that made its painter, or the factory is
      destroyed. Qt's 'grabCanvas' is not called. Or it is called within a
      frame and outside of a paint, where Qt begins a second frame and writes
      into a command buffer it was not given; or in a paint whose frame has
      ended.

    ValueError
      The canvas is of another QRhi.
    """
    factory, texture = self.__held_inside__, canvas.texture()
    if factory is not None and texture is not None:
      function = 'QCanvasRhiPaintDriver.grabCanvas'
      factory._checkRhi(texture, function)
      if factory.__open_paint__ is not None:
        factory._checkFrame(function)
      elif factory.__kept_rhi__.isRecordingFrame():
        infoSpec = """%s was called within a frame and outside of a paint: it
        is called between 'beginPaint' and 'endPaint', or with no frame
        begun."""
        raise RuntimeError(' '.join((infoSpec % function).split()))
    given = (self._valueOf(canvas), self._addressOf(context, 'QObject'))
    #  Before the function is held: one of a destroyed factory is refused.
    self.uglySide.getAddress()
    held = QCanvasRhiPaintDriver._holdGrab(
        'QCanvasRhiPaintDriver', callback, factory)
    try:
      taken = self.uglySide.call(
          'ritual_cute_canvas_rhi_paint_driver_grab_canvas', *given, *held)
    except BaseException as error:
      #  Raised before C++, where the target file here has no such
      #  ritual or Qt has removed the object: Qt never took the
      #  function, and will not say when to let go of it.
      if isinstance(error, NotImplementedError) or (
          self.uglySide.isGone()):
        QCanvasRhiPaintDriver._dropGrabbed(held[2])
      raise
    if not taken:
      infoSpec = """Qt's 'QCanvasRhiPaintDriver::grabCanvas' reads the
      texture by the renderer of the driver, and this driver has no valid
      one. Only the driver of a QCanvasPainterFactory has one
      ('paintDriver'), from 'create' on and until 'destroy'; one made by
      'QCanvasRhiPaintDriver()' never has."""
      raise RuntimeError(' '.join(infoSpec.split()))

  @staticmethod
  def _holdGrab(
      taker: str,
      callback: Any,
      factory: Optional[QCanvasPainterFactory] = None,
  ) -> Tuple[int, int, int]:
    """
    Holds a function for 'grabCanvas', of this class and of
    QCanvasPainterWidget and QCanvasPainterItemRenderer ('taker' names
    the class in what is raised), and gives what their rituals take for
    it: the address of the function of C Qt calls with the picture, that
    of the one it calls when it lets go of the function, and the key
    both are called with. The factory of a driver is held as long, as Qt
    writes the picture into its renderer. Written by hand.

    Raises
    ------

    TypeException
      'callback' cannot be called.

    TypeError
      'callback' cannot be called with one argument or with none.
    """
    import ctypes
    import inspect
    from collections.abc import Callable
    from worktoy.waitaminute import TypeException
    if not callable(callback):
      raise TypeException('callback', callback, Callable)
    #  What the C++ compiler asks of 'Functor': it takes the image, or
    #  nothing. A function Python cannot read the parameters of is taken
    #  as one of the image.
    count = 1
    try:
      signature = inspect.signature(callback)
    except (TypeError, ValueError):
      signature = None
    if signature is not None:
      try:
        signature.bind(None)
      except TypeError as typeError:
        try:
          signature.bind()
        except TypeError:
          infoSpec = """Qt's '%s::grabCanvas' calls the function with the
          picture, a QImage, or with nothing, and %r takes neither:
          %s."""
          info = infoSpec % (taker, callback, typeError)
          raise TypeError(' '.join(info.split())) from typeError
        count = 0
    hold = QCanvasRhiPaintDriver._getGrabHold()
    key = next(hold[3])
    hold[2][key] = (callback, count, factory)
    return (
        ctypes.cast(hold[0], ctypes.c_void_p).value,
        ctypes.cast(hold[1], ctypes.c_void_p).value, key)

  @staticmethod
  def _getGrabHold() -> list:
    """Gives what 'grabCanvas' holds, made at the first call and kept as
    long as the program runs, as C++ keeps only the addresses of the
    first two: the function of C Qt calls with a picture, the one it
    calls when it lets go of a function, the functions of Python Qt may
    still call, by key, and the counter the keys come from. Written by
    hand."""
    import ctypes
    import itertools
    kept = QCanvasRhiPaintDriver._getGrabHold.__dict__
    found = kept.get('hold', None)
    if found is None:
      callType = ctypes.CFUNCTYPE(None, ctypes.c_void_p, ctypes.c_void_p)
      dropType = ctypes.CFUNCTYPE(None, ctypes.c_void_p)
      made = [
          callType(QCanvasRhiPaintDriver._callGrabbed),
          dropType(QCanvasRhiPaintDriver._dropGrabbed), dict(),
          itertools.count(1)]
      #  This function's own dictionary holds it. 'setdefault' keeps the
      #  first one made and gives that one to everyone, also where two
      #  threads come here at once: no function of C goes while Qt may
      #  hold its address.
      found = kept.setdefault('hold', made)
    return found

  @staticmethod
  def _callGrabbed(key: int, image: int) -> None:
    """Calls for Qt the function 'grabCanvas' holds under a key, with the
    picture: 'image' is where the copy lies that the ritual made for
    Python, which is Python's own from here, handed on or not. Whatever
    is raised is kept by 'Rituals.keepException'. Written by hand."""
    try:
      from ..QtGui import QImage
      given = (QImage._cuteOwning(image),)
      link = QCanvasRhiPaintDriver._getGrabHold()[2].get(key, None)
      if link is None or Rituals.hasKeptException():
        return
      function, count, _ = link
      function(*given[:count])
    except BaseException as exception:
      Rituals.keepException(exception)

  @staticmethod
  def _dropGrabbed(key: int) -> None:
    """Lets go of the function 'grabCanvas' holds under a key, when Qt
    lets go of its functor. Written by hand."""
    QCanvasRhiPaintDriver._getGrabHold()[2].pop(key, None)
