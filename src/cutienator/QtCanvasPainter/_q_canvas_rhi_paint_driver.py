"""
QCanvasRhiPaintDriver binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtCanvasPainter/qcanvasrhipaintdriver.h, Qt 6.12.0. Changes made here are
#  lost, save '_callGrabbed', '_dropGrabbed', '_getGrabHold', '_holdGrab',
#  'grabCanvas', written by hand on 2026-12-06 and kept by hand; see
#  bin/dev_tooling/by_hand.txt.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.dispatch import overload

from ..cute import CuteMixin, CuteFlags, MetaCute, WAIT
from ..occult import Rituals
from ..QtCore import Qt, QtPrivate

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Any, Callable, Never, Optional, Tuple

  from ..QtCore import QObject, QSize
  from ..QtGui import QColor, QMatrix4x4, QRhiCommandBuffer, QRhiRenderTarget
  from . import QCanvasOffscreenCanvas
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

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class QCanvasRhiPaintDriver(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's QCanvasRhiPaintDriver: a plain Python object standing
  in front of one C++ QCanvasRhiPaintDriver.

  What exists
  -----------

  Every function of Qt's QCanvasRhiPaintDriver that has a ritual and that
  Python can call so far, 6 names in all: 'resetForNewFrame', 'beginPaint',
  'endPaint', 'renderPaint', 'grabCanvasImpl', 'grabCanvas'. It can be made
  from Python, in 1 way; see '__init__'.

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
    """
    #  void QCanvasRhiPaintDriver::resetForNewFrame()
    self.uglySide.call(
        'ritual_ZN21QCanvasRhiPaintDriver16resetForNewFrameEv',
    )

  @overload(QRhiCommandBuffer, QRhiRenderTarget)
  @overload(QRhiCommandBuffer, NoneType)
  @overload(NoneType, QRhiRenderTarget)
  @overload(NoneType, NoneType)
  @overload(QRhiCommandBuffer, QRhiRenderTarget, QColor)
  @overload(QRhiCommandBuffer, NoneType, QColor)
  @overload(NoneType, QRhiRenderTarget, QColor)
  @overload(NoneType, NoneType, QColor)
  @overload(QRhiCommandBuffer, QRhiRenderTarget, QColor, QSize)
  @overload(QRhiCommandBuffer, NoneType, QColor, QSize)
  @overload(NoneType, QRhiRenderTarget, QColor, QSize)
  @overload(NoneType, NoneType, QColor, QSize)
  @overload(QRhiCommandBuffer, QRhiRenderTarget, QColor, QSize, float)
  @overload(QRhiCommandBuffer, NoneType, QColor, QSize, float)
  @overload(NoneType, QRhiRenderTarget, QColor, QSize, float)
  @overload(NoneType, NoneType, QColor, QSize, float)
  @overload(
      QRhiCommandBuffer, QRhiRenderTarget, QColor, QSize, float,
      BeginPaintFlags,
  )
  @overload(
      QRhiCommandBuffer, NoneType, QColor, QSize, float, BeginPaintFlags,
  )
  @overload(
      NoneType, QRhiRenderTarget, QColor, QSize, float, BeginPaintFlags,
  )
  @overload(NoneType, NoneType, QColor, QSize, float, BeginPaintFlags)
  def beginPaint(
      self,
      cb: Optional[QRhiCommandBuffer],
      rt: Optional[QRhiRenderTarget],
      fillColor: Optional[QColor] = None,
      logicalSize: Optional[QSize] = None,
      dpr: float = 1.0,
      flags: BeginPaintFlags = BeginPaintFlags(),
  ) -> None:
    """
    Calls Qt's 'void QCanvasRhiPaintDriver::beginPaint(QRhiCommandBuffer *cb,
    QRhiRenderTarget *rt, QColor fillColor, QSize logicalSize, qreal dpr,
    BeginPaintFlags flags)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qcanvasrhipaintdriver.html#beginPaint

    Parameters
    ----------

    cb : Optional[QRhiCommandBuffer]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    rt : Optional[QRhiRenderTarget]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    fillColor : Optional[QColor]
      Passed on as a value: Qt reads the C++ QColor, which stays Python's
      own. May be left out, as in Qt: a new 'QColor(Qt.GlobalColor.black)' is
      then passed on.

    logicalSize : Optional[QSize]
      Passed on as a value: Qt reads the C++ QSize, which stays Python's own.
      May be left out, as in Qt: a new 'QSize()' is then passed on.

    dpr : float
      Passed on as it is. May be left out, as in Qt: it is then 1.0.

    flags : BeginPaintFlags
      Passed on as its number. May be left out, as in Qt: it is then
      BeginPaintFlags().
    """
    #  void QCanvasRhiPaintDriver::beginPaint(QRhiCommandBuffer *cb,
    #      QRhiRenderTarget *rt, QColor fillColor, QSize logicalSize, qreal
    #      dpr, BeginPaintFlags flags)
    if fillColor is None:
      from ..QtGui import QColor
      fillColor = QColor(Qt.GlobalColor.black)
    if logicalSize is None:
      from ..QtCore import QSize
      logicalSize = QSize()
    self.uglySide.call(
        'ritual_ZN21QCanvasRhiPaintDriver10beginPaintEP17QRhiCommandBufferP'
        '16QRhiRenderTarget6QColor5QSized6QFlagsINS_14BeginPaintFlagEE',
        self._addressOf(cb), self._addressOf(rt), self._valueOf(fillColor),
        self._valueOf(logicalSize), dpr, flags.value,
    )

  @overload(QRhiCommandBuffer, QRhiRenderTarget, QMatrix4x4)
  @overload(QRhiCommandBuffer, NoneType, QMatrix4x4)
  @overload(NoneType, QRhiRenderTarget, QMatrix4x4)
  @overload(NoneType, NoneType, QMatrix4x4)
  @overload(QRhiCommandBuffer, QRhiRenderTarget, QMatrix4x4, BeginPaintFlags)
  @overload(QRhiCommandBuffer, NoneType, QMatrix4x4, BeginPaintFlags)
  @overload(NoneType, QRhiRenderTarget, QMatrix4x4, BeginPaintFlags)
  @overload(NoneType, NoneType, QMatrix4x4, BeginPaintFlags)
  def beginPaint(
      self,
      cb: Optional[QRhiCommandBuffer],
      rt: Optional[QRhiRenderTarget],
      matrix: QMatrix4x4,
      flags: BeginPaintFlags = BeginPaintFlags(),
  ) -> None:
    """
    Calls Qt's 'void QCanvasRhiPaintDriver::beginPaint(QRhiCommandBuffer *cb,
    QRhiRenderTarget *rt, const QMatrix4x4 &matrix, BeginPaintFlags flags)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qcanvasrhipaintdriver.html#beginPaint

    Parameters
    ----------

    cb : Optional[QRhiCommandBuffer]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    rt : Optional[QRhiRenderTarget]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    matrix : QMatrix4x4
      Passed on as a value: Qt reads the C++ QMatrix4x4, which stays Python's
      own.

    flags : BeginPaintFlags
      Passed on as its number. May be left out, as in Qt: it is then
      BeginPaintFlags().
    """
    #  void QCanvasRhiPaintDriver::beginPaint(QRhiCommandBuffer *cb,
    #      QRhiRenderTarget *rt, const QMatrix4x4 &matrix, BeginPaintFlags
    #      flags)
    self.uglySide.call(
        'ritual_ZN21QCanvasRhiPaintDriver10beginPaintEP17QRhiCommandBufferP'
        '16QRhiRenderTargetRK10QMatrix4x46QFlagsINS_14BeginPaintFlagEE',
        self._addressOf(cb), self._addressOf(rt), self._valueOf(matrix),
        flags.value,
    )

  @overload(QCanvasOffscreenCanvas, QRhiCommandBuffer)
  @overload(QCanvasOffscreenCanvas, NoneType)
  @overload(QCanvasOffscreenCanvas, QRhiCommandBuffer, BeginPaintFlags)
  @overload(QCanvasOffscreenCanvas, NoneType, BeginPaintFlags)
  def beginPaint(
      self,
      canvas: QCanvasOffscreenCanvas,
      cb: Optional[QRhiCommandBuffer],
      flags: BeginPaintFlags = BeginPaintFlags(),
  ) -> None:
    """
    Calls Qt's 'void QCanvasRhiPaintDriver::beginPaint(QCanvasOffscreenCanvas
    &canvas, QRhiCommandBuffer *cb, BeginPaintFlags flags)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qcanvasrhipaintdriver.html#beginPaint

    Parameters
    ----------

    canvas : QCanvasOffscreenCanvas
      Passed on as the address of its C++ object, which Qt reads and may
      change: the change is seen in the object.

    cb : Optional[QRhiCommandBuffer]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    flags : BeginPaintFlags
      Passed on as its number. May be left out, as in Qt: it is then
      BeginPaintFlags().
    """
    #  void QCanvasRhiPaintDriver::beginPaint(QCanvasOffscreenCanvas &canvas,
    #      QRhiCommandBuffer *cb, BeginPaintFlags flags)
    self.uglySide.call(
        'ritual_ZN21QCanvasRhiPaintDriver10beginPaintER22QCanvasOffscreenCa'
        'nvasP17QRhiCommandBuffer6QFlagsINS_14BeginPaintFlagEE',
        self._addressOf(canvas), self._addressOf(cb), flags.value,
    )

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
      EndPaintFlags().
    """
    #  void QCanvasRhiPaintDriver::endPaint(EndPaintFlags flags)
    self.uglySide.call(
        'ritual_ZN21QCanvasRhiPaintDriver8endPaintE6QFlagsINS_12EndPaintFla'
        'gEE',
        flags.value,
    )

  def renderPaint(self) -> None:
    """
    Calls Qt's 'void QCanvasRhiPaintDriver::renderPaint()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qcanvasrhipaintdriver.html#renderPaint
    """
    #  void QCanvasRhiPaintDriver::renderPaint()
    self.uglySide.call('ritual_ZN21QCanvasRhiPaintDriver11renderPaintEv')

  @overload(
      QCanvasOffscreenCanvas, QObject, WAIT['QtPrivate.QSlotObjectBase'],
  )
  @overload(QCanvasOffscreenCanvas, QObject, NoneType)
  @overload(
      QCanvasOffscreenCanvas, NoneType, WAIT['QtPrivate.QSlotObjectBase'],
  )
  @overload(QCanvasOffscreenCanvas, NoneType, NoneType)
  def grabCanvasImpl(
      self,
      canvas: QCanvasOffscreenCanvas,
      context: Optional[QObject],
      slotObj: Optional[QtPrivate.QSlotObjectBase],
  ) -> None:
    """
    Calls Qt's 'void QCanvasRhiPaintDriver::grabCanvasImpl(const
    QCanvasOffscreenCanvas &canvas, const QObject *context,
    QtPrivate::QSlotObjectBase *slotObj)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qcanvasrhipaintdriver.html#grabCanvasImpl

    Parameters
    ----------

    canvas : QCanvasOffscreenCanvas
      Passed on as a value: Qt reads the C++ QCanvasOffscreenCanvas, which
      stays Python's own.

    context : Optional[QObject]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    slotObj : Optional[QtPrivate.QSlotObjectBase]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QCanvasRhiPaintDriver::grabCanvasImpl(const
    #      QCanvasOffscreenCanvas &canvas, const QObject *context,
    #      QtPrivate::QSlotObjectBase *slotObj)
    self.uglySide.call(
        'ritual_ZN21QCanvasRhiPaintDriver14grabCanvasImplERK22QCanvasOffscr'
        'eenCanvasPK7QObjectPN9QtPrivate15QSlotObjectBaseE',
        self._valueOf(canvas), self._addressOf(context, 'QObject'),
        self._addressOf(slotObj, 'QtPrivate::QSlotObjectBase'),
    )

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
      destroyed. Qt's 'grabCanvas' is not called.
    """
    given = (self._valueOf(canvas), self._addressOf(context, 'QObject'))
    held = QCanvasRhiPaintDriver._holdGrab('QCanvasRhiPaintDriver', callback)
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
  def _holdGrab(taker: str, callback: Any) -> Tuple[int, int, int]:
    """
    Holds a function for 'grabCanvas', of this class and of
    QCanvasPainterWidget and QCanvasPainterItemRenderer ('taker' names
    the class in what is raised), and gives what their rituals take for
    it: the address of the function of C Qt calls with the picture, that
    of the one it calls when it lets go of the function, and the key
    both are called with. Written by hand.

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
    hold[2][key] = (callback, count)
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
      function, count = link
      function(*given[:count])
    except BaseException as exception:
      Rituals.keepException(exception)

  @staticmethod
  def _dropGrabbed(key: int) -> None:
    """Lets go of the function 'grabCanvas' holds under a key, when Qt
    lets go of its functor. Written by hand."""
    QCanvasRhiPaintDriver._getGrabHold()[2].pop(key, None)
