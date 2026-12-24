"""
QCanvasPainterWidget binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written first by the dev tooling from the records of
#  QtCanvasPainter/qcanvaspainterwidget.h, Qt 6.12.0, and kept by hand,
#  whole, since 2026-12-16: it is built on QRhiWidget, of a package
#  ClassGenerator does not know this one to need. 'grabCanvas' is written by
#  hand, on 2026-12-06, and 'initialize' and 'render', on 2026-12-16, and
#  'releaseResources', on 2026-12-24. See bin/dev_tooling/by_hand.txt.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.dispatch import overload

from ..cute import CuteMixin, WAIT
from ..occult import Rituals
from ..QtWidgets import QRhiWidget

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Callable, Never, Optional

  from ..QtCore import QEvent, QMetaObject, QObject
  from ..QtGui import QColor, QRhiCommandBuffer
  from . import QCanvasOffscreenCanvas, QCanvasPainter
  from ..QtWidgets import QWidget
else:
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  QCanvasOffscreenCanvas = WAIT['QCanvasOffscreenCanvas']
  QCanvasPainter = WAIT['QCanvasPainter']
  QColor = WAIT['QColor']
  QEvent = WAIT['QEvent']
  QObject = WAIT['QObject']
  QRhiCommandBuffer = WAIT['QRhiCommandBuffer']
  QWidget = WAIT['QWidget']

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class QCanvasPainterWidget(QRhiWidget):
  """
  The cute side of Qt's QCanvasPainterWidget: a plain Python object standing
  in front of one C++ QCanvasPainterWidget.

  It is built on the cute 'QRhiWidget', as Qt's QCanvasPainterWidget is built
  on Qt's QRhiWidget, and has everything that class has.

  What exists
  -----------

  Every function of Qt's QCanvasPainterWidget that has a ritual and that
  Python can call so far, 17 names in all: 'metaObject', 'tr', 'fillColor',
  'setFillColor', 'hasSharedPainter', 'setSharedPainter',
  'initializeResources', 'prePaint', 'paint', 'graphicsResourcesInvalidated',
  'initialize', 'render', 'releaseResources', 'event',
  'beginCanvasPainting', 'endCanvasPainting', 'grabCanvas'. It can be made
  from Python, in 1 way; see '__init__'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'void *QCanvasPainterWidget::qt_metacast(const char *a0)': one of
    Qt's own inner workings.
  - Qt's 'int QCanvasPainterWidget::qt_metacall(QMetaObject::Call a0, int a1,
    void **a2)': one of Qt's own inner workings.
  - Qt's 'QCanvasPainterWidget::~QCanvasPainterWidget()': the destructor:
    Python never removes a C++ QCanvasPainterWidget.

  What has no ritual
  ------------------

  2 of the 26 functions Qt declares: 2 not a gap. Its 1 template,
  'grabCanvas', has a ritual written by hand.

  What to expect
  --------------

  - The C++ QCanvasPainterWidget is created by 'QCanvasPainterWidget(...)'
    at once, as Qt watches it from then on.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken where Qt takes an object by its address, or text as C has
    it, and is passed on as nothing. Whether Qt can do with nothing there is
    as in C++; where it is known to end the program, as for an event, None is
    refused.
  - Python never removes the C++ QCanvasPainterWidget.
  - Qt tells when it has removed the C++ QCanvasPainterWidget. Every call on
    the cute object, and every use of it as an argument, then raises
    'RuntimeError', and nothing reaches C++.
  - Qt's template taking a functor, 'grabCanvas', is written by hand, on a
    ritual written by hand: any function of Python is taken, as
    'grabCanvas(canvas, context, function)', and Qt calls it with the
    picture, a QImage that is Python's own. Python holds the function as
    long as Qt holds its functor, and what it raises is raised where Python
    was. What cannot be called with the picture or with nothing is refused
    and never reaches C++; and a widget Qt has not rendered yet has no
    painter to grab by, which C++ ends the program for and Python refuses
    with 'RuntimeError'.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @staticmethod
  @overload(str)
  @overload(NoneType)
  @overload(str, str)
  @overload(str, NoneType)
  @overload(NoneType, str)
  @overload(NoneType, NoneType)
  @overload(str, str, int)
  @overload(str, NoneType, int)
  @overload(NoneType, str, int)
  @overload(NoneType, NoneType, int)
  def tr(s: Optional[str], c: Optional[str] = None, n: int = -1) -> str:
    """
    Calls Qt's 'QString QCanvasPainterWidget::tr(const char *s, const char
    *c, int n)'.

    Qt's own words: https://doc.qt.io/qt-6/qcanvaspainterwidget.html#tr

    Parameters
    ----------

    s : Optional[str]
      Passed on as the bytes of the text. None is passed on as no text.

    c : Optional[str]
      Passed on as the bytes of the text. None is passed on as no text. May
      be left out, as in Qt: it is then None.

    n : int
      Passed on as it is. May be left out, as in Qt: it is then -1.

    Returns
    -------

    str
      The text Qt gave back.
    """
    #  QString QCanvasPainterWidget::tr(const char *s, const char *c, int n)
    return Rituals.callFrom(
        'QtCanvasPainter', 'ritual_ZN20QCanvasPainterWidget2trEPKcS1_i',
        CuteMixin._bytesOf(s), CuteMixin._bytesOf(c), n,
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QCanvasPainterWidget'

  #  A C++ QCanvasPainterWidget Python makes is of a Cute++ class, in which
  #  Python can take functions over. This ritual hands one over; see
  #  'CuteMixin._takeOver'.
  __take_ritual__ = 'ritual_take_QCanvasPainterWidget'

  #  The functions Qt calls itself that QCanvasPainterWidget is the first to
  #  declare. A class of a program built on it can write one anew, and Qt
  #  then calls that. For each name: the key C++ knows the function by, what
  #  it gives, and what it takes.
  __virtual_functions__ = {
      'initializeResources': (
          ('_ZN20QCanvasPainterWidget19initializeResourcesEP14QCanvasPainte'
           'r',
           ('nothing', 'nothing', ''),
           (
               ('address', 'address', 'QtCanvasPainter:QCanvasPainter'),
           )),
      ),
      'prePaint': (
          ('_ZN20QCanvasPainterWidget8prePaintEP14QCanvasPainter',
           ('nothing', 'nothing', ''),
           (
               ('address', 'address', 'QtCanvasPainter:QCanvasPainter'),
           )),
      ),
      'paint': (
          ('_ZN20QCanvasPainterWidget5paintEP14QCanvasPainter',
           ('nothing', 'nothing', ''),
           (
               ('address', 'address', 'QtCanvasPainter:QCanvasPainter'),
           )),
      ),
      'graphicsResourcesInvalidated': (
          ('_ZN20QCanvasPainterWidget28graphicsResourcesInvalidatedEv',
           ('nothing', 'nothing', ''),
           ()),
      ),
  }

  #  Fallback Variables

  #  Private Variables

  #  Public Variables

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def metaObject(self) -> Optional[QMetaObject]:
    """
    Calls Qt's 'const QMetaObject *QCanvasPainterWidget::metaObject() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qcanvaspainterwidget.html#metaObject

    Returns
    -------

    Optional[QMetaObject]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  const QMetaObject *QCanvasPainterWidget::metaObject() const
    address = self.uglySide.call(
        'ritual_ZNK20QCanvasPainterWidget10metaObjectEv',
    )
    from ..QtCore import QMetaObject
    return QMetaObject._cuteAt(address)

  def fillColor(self) -> QColor:
    """
    Calls Qt's 'QColor QCanvasPainterWidget::fillColor() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qcanvaspainterwidget.html#fillColor

    Returns
    -------

    QColor
      A new cute QColor around the copy Qt gave back. Python owns it.
    """
    #  QColor QCanvasPainterWidget::fillColor() const
    address = self.uglySide.call(
        'ritual_ZNK20QCanvasPainterWidget9fillColorEv',
    )
    from ..QtGui import QColor
    return QColor._cuteOwning(address)

  def hasSharedPainter(self) -> bool:
    """
    Calls Qt's 'bool QCanvasPainterWidget::hasSharedPainter() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qcanvaspainterwidget.html#hasSharedPainter
    """
    #  bool QCanvasPainterWidget::hasSharedPainter() const
    return self.uglySide.call(
        'ritual_ZNK20QCanvasPainterWidget16hasSharedPainterEv',
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload(QColor)
  def setFillColor(self, color: QColor) -> None:
    """
    Calls Qt's 'void QCanvasPainterWidget::setFillColor(QColor color)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qcanvaspainterwidget.html#setFillColor

    Parameters
    ----------

    color : QColor
      Passed on as a value: Qt reads the C++ QColor, which stays Python's
      own.
    """
    #  void QCanvasPainterWidget::setFillColor(QColor color)
    self.uglySide.call(
        'ritual_ZN20QCanvasPainterWidget12setFillColorE6QColor',
        self._valueOf(color),
    )

  @overload(bool)
  def setSharedPainter(self, enable: bool) -> None:
    """
    Calls Qt's 'void QCanvasPainterWidget::setSharedPainter(bool enable)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qcanvaspainterwidget.html#setSharedPainter

    Parameters
    ----------

    enable : bool
      Passed on as it is.

    Raises
    ------

    RuntimeError
      The widget has its painter already: Qt removed the one all widgets
      share with it then, and once more with the window. By hand on
      2026-12-24 (the ledger's P261).
    """
    if QCanvasPainterWidget.rhi(self) is not None and enable != (
        QCanvasPainterWidget.hasSharedPainter(self)):
      infoSpec = """The widget has its painter already, as it was drawn:
      'setSharedPainter' is for before it is shown first."""
      raise RuntimeError(' '.join(infoSpec.split()))
    #  void QCanvasPainterWidget::setSharedPainter(bool enable)
    self.uglySide.call(
        'ritual_ZN20QCanvasPainterWidget16setSharedPainterEb', enable,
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
  @overload(QWidget)
  @overload(NoneType)
  def __init__(self, parent: Optional[QWidget] = None) -> None:
    """
    Calls Qt's 'QCanvasPainterWidget::QCanvasPainterWidget(QWidget *parent)'
    at once: Qt watches the object from then on.

    Qt's own words:
    https://doc.qt.io/qt-6/qcanvaspainterwidget.html#QCanvasPainterWidget

    Parameters
    ----------

    parent : Optional[QWidget]
      Passed on as the address of its C++ object. None is passed on as no
      object. May be left out, as in Qt: it is then None.
    """
    #  QCanvasPainterWidget::QCanvasPainterWidget(QWidget *parent)
    self._noteCreation(QCanvasPainterWidget, lambda: Rituals.callFrom(
        'QtCanvasPainter', 'ritual_ZN20QCanvasPainterWidgetC1EP7QWidget',
        self._addressOf(parent),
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

  @overload(QCanvasPainter)
  @overload(NoneType)
  def initializeResources(self, painter: Optional[QCanvasPainter]) -> None:
    """
    Calls Qt's 'void QCanvasPainterWidget::initializeResources(QCanvasPainter
    *painter)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qcanvaspainterwidget.html#initializeResources

    Parameters
    ----------

    painter : Optional[QCanvasPainter]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QCanvasPainterWidget::initializeResources(QCanvasPainter
    #      *painter)
    ritual = (
        'ritual_ZN20QCanvasPainterWidget19initializeResourcesEP14QCanvasPai'
        'nter')
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZN20QCanvasPainterWidget19initializeResourcesEP14QCan'
          'vasPainter')
    self.uglySide.call(ritual, self._addressOf(painter))

  @overload(QCanvasPainter)
  @overload(NoneType)
  def prePaint(self, painter: Optional[QCanvasPainter]) -> None:
    """
    Calls Qt's 'void QCanvasPainterWidget::prePaint(QCanvasPainter
    *painter)'.

    Qt's own words: https://doc.qt.io/qt-6/qcanvaspainterwidget.html#prePaint

    Parameters
    ----------

    painter : Optional[QCanvasPainter]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QCanvasPainterWidget::prePaint(QCanvasPainter *painter)
    ritual = 'ritual_ZN20QCanvasPainterWidget8prePaintEP14QCanvasPainter'
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZN20QCanvasPainterWidget8prePaintEP14QCanvasPainter')
    self.uglySide.call(ritual, self._addressOf(painter))

  @overload(QCanvasPainter)
  @overload(NoneType)
  def paint(self, painter: Optional[QCanvasPainter]) -> None:
    """
    Calls Qt's 'void QCanvasPainterWidget::paint(QCanvasPainter *painter)'.

    Qt's own words: https://doc.qt.io/qt-6/qcanvaspainterwidget.html#paint

    Parameters
    ----------

    painter : Optional[QCanvasPainter]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QCanvasPainterWidget::paint(QCanvasPainter *painter)
    ritual = 'ritual_ZN20QCanvasPainterWidget5paintEP14QCanvasPainter'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZN20QCanvasPainterWidget5paintEP14QCanvasPainter'
    self.uglySide.call(ritual, self._addressOf(painter))

  def graphicsResourcesInvalidated(self) -> None:
    """
    Calls Qt's 'void QCanvasPainterWidget::graphicsResourcesInvalidated()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qcanvaspainterwidget.html
    """
    #  void QCanvasPainterWidget::graphicsResourcesInvalidated()
    ritual = (
        'ritual_ZN20QCanvasPainterWidget28graphicsResourcesInvalidatedEv')
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZN20QCanvasPainterWidget28graphicsResourcesInvalidate'
          'dEv')
    self.uglySide.call(ritual)

  @overload(WAIT['QRhiCommandBuffer'])
  def initialize(self, cb: QRhiCommandBuffer) -> None:
    """
    Calls Qt's 'void
    QCanvasPainterWidget::initialize(QRhiCommandBuffer *cb)'.
    Written by hand on 2026-12-16.

    Qt calls this before the first 'render', and again whenever the
    widget's QRhi or its texture has changed.

    Qt's own makes the painter, and calls 'initializeResources': that is the
    one a class of a program writes. One that writes this anew calls
    'super().initialize(cb)' first.

    Qt's own words:
    https://doc.qt.io/qt-6/qcanvaspainterwidget.html

    Parameters
    ----------

    cb : QRhiCommandBuffer
      The command buffer of the frame, passed on as the address of its
      C++ object. It is good for the length of the call.
    """
    #  void QCanvasPainterWidget::initialize(QRhiCommandBuffer *cb)
    ritual = 'ritual_cute_rhi_widget_initialize'
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZN20QCanvasPainterWidget10initializeEP17QRhiCommandBuf'
          'fer')
    self.uglySide.call(ritual, self._addressOf(cb))

  @overload(WAIT['QRhiCommandBuffer'])
  def render(self, cb: QRhiCommandBuffer) -> None:
    """
    Calls Qt's 'void
    QCanvasPainterWidget::render(QRhiCommandBuffer *cb)'.
    Written by hand on 2026-12-16.

    Qt calls this whenever the widget has to draw its content anew.

    Qt's own calls 'prePaint' and 'paint': 'paint' is the one a class of a
    program writes. One that writes this anew calls 'super().render(cb)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qcanvaspainterwidget.html

    Parameters
    ----------

    cb : QRhiCommandBuffer
      The command buffer of the frame, passed on as the address of its
      C++ object. It is good for the length of the call.
    """
    #  void QCanvasPainterWidget::render(QRhiCommandBuffer *cb)
    ritual = 'ritual_cute_rhi_widget_render'
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZN20QCanvasPainterWidget6renderEP17QRhiCommandBuffer')
    self.uglySide.call(ritual, self._addressOf(cb))

  def releaseResources(self) -> None:
    """
    Calls Qt's 'void QCanvasPainterWidget::releaseResources()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qcanvaspainterwidget.html#releaseResources

    Raises
    ------

    RuntimeError
      It is not Qt that has the widget let go of what it draws with, as it
      moves to another window, by calling this function, or that of the
      program which calls this one. The widget draws on without it, and the
      program ended; in C++ the function is protected. By hand on 2026-12-24
      (the ledger's P296).
    """
    if not self.uglySide.call('ritual_cute_canvas_painter_widget_lets_go'):
      infoSpec = """Qt calls 'releaseResources' of a %s itself, as it moves
      to another window: call it from the 'releaseResources' of your own
      class alone."""
      info = infoSpec % type(self).__name__
      raise RuntimeError(' '.join(info.split()))
    #  void QCanvasPainterWidget::releaseResources()
    ritual = 'ritual_ZN20QCanvasPainterWidget16releaseResourcesEv'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZN20QCanvasPainterWidget16releaseResourcesEv'
    self.uglySide.call(ritual)

  @overload(QEvent)
  def event(self, event: QEvent) -> bool:
    """
    Calls Qt's 'bool QCanvasPainterWidget::event(QEvent *event)'.

    Qt's own words: https://doc.qt.io/qt-6/qcanvaspainterwidget.html#event

    Parameters
    ----------

    event : QEvent
      Passed on as the address of its C++ object.
    """
    #  bool QCanvasPainterWidget::event(QEvent *event)
    ritual = 'ritual_ZN20QCanvasPainterWidget5eventEP6QEvent'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZN20QCanvasPainterWidget5eventEP6QEvent'
    return self.uglySide.call(ritual, self._addressOf(event))

  @overload(QCanvasOffscreenCanvas)
  def beginCanvasPainting(self, canvas: QCanvasOffscreenCanvas) -> None:
    """
    Calls Qt's 'void
    QCanvasPainterWidget::beginCanvasPainting(QCanvasOffscreenCanvas
    &canvas)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qcanvaspainterwidget.html#beginCanvasPainting

    Parameters
    ----------

    canvas : QCanvasOffscreenCanvas
      Passed on as the address of its C++ object, which Qt reads and may
      change: the change is seen in the object.
    """
    #  void QCanvasPainterWidget::beginCanvasPainting(QCanvasOffscreenCanvas
    #      &canvas)
    self.uglySide.call(
        'ritual_ZN20QCanvasPainterWidget19beginCanvasPaintingER22QCanvasOff'
        'screenCanvas',
        self._addressOf(canvas),
    )

  def endCanvasPainting(self) -> None:
    """
    Calls Qt's 'void QCanvasPainterWidget::endCanvasPainting()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qcanvaspainterwidget.html#endCanvasPainting
    """
    #  void QCanvasPainterWidget::endCanvasPainting()
    self.uglySide.call(
        'ritual_ZN20QCanvasPainterWidget17endCanvasPaintingEv',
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
    QCanvasPainterWidget::grabCanvas<Functor>(const QCanvasOffscreenCanvas
    &canvas, const QObject *context, Functor &&callback)':
    'widget.grabCanvas(canvas, context, lambda image:
    image.save("result.png"))'. Written by hand, on a ritual written by
    hand, which calls Qt's template with a functor of C++ around the
    function.

    Qt calls the function in this thread once the texture is read back,
    before this returns or later, with the picture, a QImage: a copy
    with pixels of its own, which is Python's and may be kept, where the
    image of C++ is good for the call alone. A function taking nothing
    is called with nothing, as Qt calls a functor of C++ that takes
    nothing. What the function raises is raised where Python was, by
    'Rituals.keepException'.

    Python holds the function as long as Qt holds its functor: until it
    is called, or until Qt lets go of it uncalled, which it does for a
    null canvas and where the context is removed first.

    Qt's own reads the painter of the widget without asking whether it
    is there, and the widget has none before Qt has rendered it and
    after Qt has taken its graphics resources: C++ ends the program
    there. Python refuses instead. Nothing of Qt says whether the
    painter is there, so the ritual asks for the buffer the widget
    renders into ('QRhiWidget::colorTexture()', or 'msaaColorBuffer()'
    with several samples for each pixel), which Qt makes just before it
    gives the widget its painter and takes away with it.

    Qt's own words:
    https://doc.qt.io/qt-6/qcanvaspainterwidget.html#grabCanvas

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
      The widget has no painter: Qt has not rendered it yet, or has
      taken its graphics resources. Qt's 'grabCanvas' is not called.
    """
    from . import QCanvasRhiPaintDriver
    given = (self._valueOf(canvas), self._addressOf(context, 'QObject'))
    held = QCanvasRhiPaintDriver._holdGrab('QCanvasPainterWidget', callback)
    try:
      taken = self.uglySide.call(
          'ritual_cute_canvas_painter_widget_grab_canvas', *given, *held)
    except BaseException as error:
      #  Raised before C++, where the target file here has no such
      #  ritual or Qt has removed the object: Qt never took the
      #  function, and will not say when to let go of it.
      if isinstance(error, NotImplementedError) or (
          self.uglySide.isGone()):
        QCanvasRhiPaintDriver._dropGrabbed(held[2])
      raise
    if not taken:
      infoSpec = """Qt's 'QCanvasPainterWidget::grabCanvas' reads the
      painter of the widget, and this widget has none: Qt has not rendered
      it yet, or has taken its graphics resources. The painter is there
      from 'initializeResources' on, as in 'paint'."""
      raise RuntimeError(' '.join(infoSpec.split()))
