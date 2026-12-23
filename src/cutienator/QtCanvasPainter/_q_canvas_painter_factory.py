"""
QCanvasPainterFactory binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtCanvasPainter/qcanvaspainterfactory.h, Qt 6.12.0. Changes made here are
#  lost, save 'create', 'sharedInstance', 'destroy', 'painter',
#  'paintDriver', '_giveOut', '_holdRhi', '_loseRhi', '_checkRhi',
#  '_checkFrame', '_checkNoPaint', '_loseWaiting', '_endGiven',
#  '__kept_rhi__', '__open_paint__', '__waiting_paint__', '__lost_paint__',
#  '__given_out__', '__doc__', written by hand on 2026-12-22, and kept by
#  hand; see bin/dev_tooling/by_hand.txt.
from __future__ import annotations

import weakref
from typing import TYPE_CHECKING

from worktoy.dispatch import overload

from ..cute import CuteMixin, MetaCute, WAIT
from ..occult import Rituals

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Any, Dict, Optional, Tuple

  from ..QtGui import QRhi
  from . import QCanvasPainter, QCanvasRhiPaintDriver


class QCanvasPainterFactory(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's QCanvasPainterFactory: a plain Python object standing
  in front of one C++ QCanvasPainterFactory.

  Nothing of Qt takes a QCanvasPainterFactory over once a program made it, so
  the C++ QCanvasPainterFactory behind a cute one a program made is Python's
  own: it is removed, by the ritual named in '__delete_ritual__', when the
  cute object goes, and its destructor runs then, as it does in C++ at the
  end of a block. One handed to Qt by its address is Python's no more, and is
  never removed by Python.

  What exists
  -----------

  Every function of Qt's QCanvasPainterFactory that has a ritual and that
  Python can call so far, 6 names in all: 'isValid', 'destroy', 'painter',
  'paintDriver', 'create', 'sharedInstance'. It can be made from Python, in 1
  way; see '__init__'. With a QRhi a program draws with no widget and no item
  of Qt Quick:

    factory = QCanvasPainterFactory()
    painter, driver = factory.create(rhi), factory.paintDriver()
    result, cb = rhi.beginOffscreenFrame()
    driver.resetForNewFrame()
    driver.beginPaint(cb, target)
    painter.fillRect(0., 0., 64., 64.)
    driver.endPaint()
    rhi.endOffscreenFrame()

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QCanvasPainterFactory::~QCanvasPainterFactory()': the destructor:
    Python removes its C++ QCanvasPainterFactory by it, and has no other use
    for it.

  What has no ritual
  ------------------

  4 of the 12 functions Qt declares: 4 forbidden.

  What to expect
  --------------

  - The C++ QCanvasPainterFactory is created at the first use, not by
    'QCanvasPainterFactory(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python removes the C++ QCanvasPainterFactory a program made when its cute
    object goes, unless Qt was handed its address. One Qt made and handed out
    is Qt's, and stays.
  - The painter, the paint driver, every canvas and every image of a texture
    hold the factory they are of, and it holds its QRhi: none of them goes
    before the one that uses it.
    Where the QRhi is Qt's own, as that of a window, and goes, the factory
    lets go of what it made with it in time.
  - 'destroy' ends the painter and the paint driver it gave: ask for them
    again after the next 'create'. The canvases are null canvases then.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @staticmethod
  @overload(WAIT['QRhi'])
  def sharedInstance(rhi: QRhi) -> QCanvasPainterFactory:
    """
    Calls Qt's 'static QCanvasPainterFactory
    *QCanvasPainterFactory::sharedInstance(QRhi *rhi)': the one factory
    everything drawing with a QRhi shares, made ready already. Written by
    hand on 2026-12-22.

    Qt's own words:
    https://doc.qt.io/qt-6/qcanvaspainterfactory.html#sharedInstance

    Parameters
    ----------

    rhi : QRhi
      Passed on as the address of its C++ object, which stays Python's own
      where it is.

    Returns
    -------

    QCanvasPainterFactory
      The cute object standing for the factory, which is Qt's and goes with
      the QRhi. It holds the cute QRhi.
    """
    #  static QCanvasPainterFactory *QCanvasPainterFactory::sharedInstance(
    #      QRhi *rhi)
    address = Rituals.callFrom(
        'QtCanvasPainter',
        'ritual_cute_canvas_painter_factory_shared_instance',
        CuteMixin._valueOf(rhi))
    factory = QCanvasPainterFactory._cuteAt(address)
    factory._holdRhi(rhi)
    #  What it notes of a paint under way is kept as long as the QRhi.
    rhi.__canvas_factory__ = factory
    return factory

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QCanvasPainterFactory'

  #  Qt's '~QCanvasPainterFactory()'. C++ cannot copy the class, and nothing
  #  of Qt takes one over, so Python owns the C++ QCanvasPainterFactory
  #  behind a cute one a program made, and removes it by this ritual when the
  #  cute object goes.
  __delete_ritual__ = 'ritual_ZN21QCanvasPainterFactoryD1Ev'

  #  Fallback Variables

  #  Private Variables
  #  The cute QRhi it draws with, from 'create' or 'sharedInstance' on.
  __kept_rhi__: Optional[QRhi] = None
  #  What 'beginPaint' of its driver was handed, until 'endPaint', where Qt
  #  reads it once more: the command buffer, the render target or the canvas,
  #  and for a canvas the address of its texture.
  __open_paint__: Optional[Tuple[Any, ...]] = None
  #  The same after an 'endPaint' that recorded no pass, until 'renderPaint'.
  __waiting_paint__: Optional[Tuple[Any, ...]] = None
  #  Why that is no more, where it was let go of since; see '_loseWaiting'.
  __lost_paint__: Optional[str] = None
  #  The living painter and driver it gave, each by its class.
  __given_out__: Optional[Dict[type, Any]] = None

  #  Public Variables

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def isValid(self) -> bool:
    """
    Calls Qt's 'bool QCanvasPainterFactory::isValid() const'.

    Qt's own words: https://doc.qt.io/qt-6/qcanvaspainterfactory.html#isValid
    """
    #  bool QCanvasPainterFactory::isValid() const
    return self.uglySide.call('ritual_ZNK21QCanvasPainterFactory7isValidEv')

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
    'QCanvasPainterFactory::QCanvasPainterFactory()', which is called at the
    first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qcanvaspainterfactory.html#QCanvasPainterFactory
    """
    #  QCanvasPainterFactory::QCanvasPainterFactory()
    self._noteCreation(QCanvasPainterFactory, lambda: Rituals.callFrom(
        'QtCanvasPainter', 'ritual_ZN21QCanvasPainterFactoryC1Ev',
    ))

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  DOMAIN SPECIFIC  # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def _giveOut(self, wanted: type, address: Optional[int]) -> Any:
    """Gives the painter or the driver of this factory, holding it: Qt
    removes both with the factory. None for None."""
    given = wanted._cuteAt(address)
    if given is not None:
      given.__held_inside__ = self
      if self.__given_out__ is None:
        self.__given_out__ = dict()
      self.__given_out__[wanted] = weakref.ref(given)
    return given

  def _holdRhi(self, rhi: QRhi) -> None:
    """
    Holds the QRhi this factory draws with. One Python made is removed after
    the factory. One of Qt's own, as that of a window, goes when Qt sees fit:
    the factory is told in time then.
    """
    if self.__kept_rhi__ is rhi:
      return
    self.__kept_rhi__ = rhi
    if rhi.uglySide.isOwned():
      if self.uglySide.isOwned():
        self._standOn(rhi)
      return
    seen = weakref.ref(self)

    def gone(given: QRhi) -> None:
      """Tells the factory, where it is still there and draws with it."""
      factory = seen()
      if factory is not None and factory.__kept_rhi__ is given:
        factory._loseRhi()

    #  Under a key, so that the next cute object for the same C++ factory
    #  takes the place of this one: Qt lets go of none before the QRhi goes.
    rhi.addCleanupCallback(int(self.uglySide.getAddress()), gone)

  def _loseRhi(self) -> None:
    """Lets go of what was made with a QRhi Qt is removing. The shared
    factory goes with its QRhi, by Qt."""
    if self.uglySide.isOwned():
      if self.__open_paint__ is not None:
        self.paintDriver()._dropPaint(self)
      self.destroy()
    else:
      from . import QCanvasOffscreenCanvas
      reason = 'Qt removed the QRhi it was made with'
      QCanvasOffscreenCanvas._emptyAll(
          QCanvasOffscreenCanvas._texturesOf(self), reason)
      self._endGiven(reason)
      self._endLoan(reason)
    self.__kept_rhi__ = None

  def _checkRhi(self, one: Any, function: str) -> None:
    """
    Looks whether a texture, a render target or a command buffer is of the
    QRhi of this factory: Qt mixes them without a look.

    Raises
    ------

    ValueError
      It is of another QRhi.
    """
    rhi = one.rhi()
    if rhi is None or (rhi.uglySide.getAddress()
                       != self.__kept_rhi__.uglySide.getAddress()):
      infoSpec = """%s was handed a %s of another QRhi than the one its
      QCanvasPainterFactory was created with."""
      info = infoSpec % (function, type(one).__name__)
      raise ValueError(' '.join(info.split()))

  def _checkFrame(self, function: str) -> None:
    """
    Looks whether the QRhi of this factory is recording a frame, which Qt
    writes into without a look.

    Raises
    ------

    RuntimeError
      It is not.
    """
    if not self.__kept_rhi__.isRecordingFrame():
      infoSpec = """%s needs a frame: it is called between
      'QRhi.beginOffscreenFrame()' and 'QRhi.endOffscreenFrame()', or
      'QRhi.beginFrame' and 'QRhi.endFrame'."""
      raise RuntimeError(' '.join((infoSpec % function).split()))

  def _checkNoPaint(self, function: str) -> None:
    """
    Looks whether nothing is being painted, for a function that takes away
    what 'endPaint' reads.

    Raises
    ------

    RuntimeError
      'beginPaint' was called, and not 'endPaint' yet.
    """
    if self.__open_paint__ is not None:
      infoSpec = """%s was called between 'beginPaint' and 'endPaint' of the
      paint driver, which would go on with what is gone then: call 'endPaint'
      first."""
      raise RuntimeError(' '.join((infoSpec % function).split()))

  def _loseWaiting(self, reason: str) -> None:
    """
    Lets go of what an 'endPaint' that recorded no pass left for
    'renderPaint', where Qt would read there what is gone, or draw what was
    never made ready.

    Parameters
    ----------

    reason : str
      What happened since, for the message of 'renderPaint'.
    """
    if self.__waiting_paint__ is not None:
      self.__waiting_paint__, self.__lost_paint__ = None, reason

  def _endGiven(self, reason: str) -> None:
    """Ends the painter, with its images of textures, and the driver this
    factory gave, which have nothing to draw with now, or are gone."""
    self.__open_paint__ = self.__waiting_paint__ = None
    given, self.__given_out__ = self.__given_out__, None
    for reference in (given or dict()).values():
      one = reference()
      if one is not None:
        one._endLoan(reason)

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

  def destroy(self) -> None:
    """
    Calls Qt's 'void QCanvasPainterFactory::destroy()'. The painter, the
    paint driver and the images of textures this factory gave refuse every
    call from then on, as they have nothing to draw with, and its canvases
    are null canvases. 'create' begins anew.

    Qt's own words: https://doc.qt.io/qt-6/qcanvaspainterfactory.html#destroy

    Raises
    ------

    RuntimeError
      The paint driver is between 'beginPaint' and 'endPaint'.
    """
    from . import QCanvasOffscreenCanvas, QCanvasRhiPaintDriver
    self._checkNoPaint('QCanvasPainterFactory.destroy')
    #  Qt reads back into the renderer what 'grabCanvas' asked for.
    if QCanvasRhiPaintDriver._isGrabbing(self):
      self.__kept_rhi__.finish()
    textures = QCanvasOffscreenCanvas._texturesOf(self)
    #  void QCanvasPainterFactory::destroy()
    self.uglySide.call('ritual_ZN21QCanvasPainterFactory7destroyEv')
    reason = "'QCanvasPainterFactory.destroy' was called"
    QCanvasOffscreenCanvas._emptyAll(textures, reason)
    self._endGiven(reason)

  def painter(self) -> Optional[QCanvasPainter]:
    """
    Calls Qt's 'QCanvasPainter *QCanvasPainterFactory::painter()'.

    Qt's own words: https://doc.qt.io/qt-6/qcanvaspainterfactory.html#painter

    Returns
    -------

    Optional[QCanvasPainter]
      The cute object standing for what Qt gave back, holding this factory.
      None where 'isValid()' is False, as Qt's documentation has it: Qt gives
      its painter after 'destroy' as well, which ends the program as soon as
      it draws.
    """
    if not self.isValid():
      return None
    #  QCanvasPainter *QCanvasPainterFactory::painter()
    address = self.uglySide.call(
        'ritual_ZN21QCanvasPainterFactory7painterEv',
    )
    from . import QCanvasPainter
    return self._giveOut(QCanvasPainter, address)

  def paintDriver(self) -> Optional[QCanvasRhiPaintDriver]:
    """
    Calls Qt's 'QCanvasRhiPaintDriver *QCanvasPainterFactory::paintDriver()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qcanvaspainterfactory.html#paintDriver

    Returns
    -------

    Optional[QCanvasRhiPaintDriver]
      The cute object standing for what Qt gave back, holding this factory.
      None where 'isValid()' is False, as of 'painter'.
    """
    if not self.isValid():
      return None
    #  QCanvasRhiPaintDriver *QCanvasPainterFactory::paintDriver()
    address = self.uglySide.call(
        'ritual_ZN21QCanvasPainterFactory11paintDriverEv',
    )
    from . import QCanvasRhiPaintDriver
    return self._giveOut(QCanvasRhiPaintDriver, address)

  @overload(WAIT['QRhi'])
  def create(self, rhi: QRhi) -> Optional[QCanvasPainter]:
    """
    Calls Qt's 'QCanvasPainter *QCanvasPainterFactory::create(QRhi *rhi)':
    makes ready to draw with a QRhi. Called again with the same one it does
    nothing more. Written by hand on 2026-12-22.

    Qt's own words: https://doc.qt.io/qt-6/qcanvaspainterfactory.html#create

    Parameters
    ----------

    rhi : QRhi
      Passed on as the address of its C++ object, which stays Python's own
      where it is: this factory holds it, and is removed before it.

    Returns
    -------

    Optional[QCanvasPainter]
      The cute object standing for the painter, holding this factory. None
      where Qt could not make ready to draw.

    Raises
    ------

    ValueError
      The factory draws with another QRhi already: Qt would go on with that
      one and say nothing. 'destroy' comes first. Or it is the shared one of
      another QRhi, which goes with that one.

    RuntimeError
      The paint driver is between 'beginPaint' and 'endPaint'.
    """
    self._checkNoPaint('QCanvasPainterFactory.create')
    kept = self.__kept_rhi__
    if kept is not None and (
        kept.uglySide.getAddress() != rhi.uglySide.getAddress()):
      if not self.uglySide.isOwned():
        infoSpec = """This QCanvasPainterFactory is the one everything
        drawing with another QRhi shares, and Qt removes it with that one:
        'QCanvasPainterFactory.sharedInstance' gives the one of this
        QRhi."""
        raise ValueError(' '.join(infoSpec.split()))
      if self.isValid():
        infoSpec = """This QCanvasPainterFactory draws with another QRhi
        already, and Qt would go on with that one: call 'destroy()' before
        'create' with a new one."""
        raise ValueError(' '.join(infoSpec.split()))
    #  QCanvasPainter *QCanvasPainterFactory::create(QRhi *rhi)
    address = self.uglySide.call(
        'ritual_cute_canvas_painter_factory_create', self._valueOf(rhi))
    if address is None:
      return None
    self._holdRhi(rhi)
    from . import QCanvasPainter
    return self._giveOut(QCanvasPainter, address)
