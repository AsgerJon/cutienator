"""
QQuickRenderControl binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtQuick/qquickrendercontrol.h, Qt 6.12.0. Changes made here are lost, save
#  'rhi', 'commandBuffer', written by hand on 2026-12-14, and '__init__',
#  written by hand on 2026-12-22, and 'prepareThread', written by hand on
#  2026-12-24, and kept by hand; see bin/dev_tooling/by_hand.txt.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.dispatch import overload

from ..cute import CuteMixin, WAIT
from ..occult import Rituals
from ..QtCore import QObject

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Optional

  from ..QtCore import QMetaObject, QPoint, QThread
  from ..QtGui import QWindow
  from ..QtGui import QRhi, QRhiCommandBuffer
  from . import QQuickWindow
else:
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  QPoint = WAIT['QPoint']
  QQuickWindow = WAIT['QQuickWindow']
  QThread = WAIT['QThread']

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class QQuickRenderControl(QObject):
  """
  The cute side of Qt's QQuickRenderControl: a plain Python object standing
  in front of one C++ QQuickRenderControl.

  It is built on the cute 'QObject', as Qt's QQuickRenderControl is built on
  Qt's QObject, and has everything that class has.

  What exists
  -----------

  Every function of Qt's QQuickRenderControl that has a ritual and that
  Python can call so far, 17 names in all: 'metaObject', 'tr',
  'prepareThread', 'setSamples', 'samples', 'initialize', 'invalidate',
  'beginFrame', 'endFrame', 'polishItems', 'sync', 'render',
  'renderWindowFor', 'renderWindow', 'window', 'renderRequested',
  'sceneChanged'. It can be made from Python, in 1 way; see '__init__'.

  Written by hand on 2026-12-14, beside those: 'rhi' and 'commandBuffer',
  which give the QRhi the render control draws with and the
  QRhiCommandBuffer of the frame it is drawing, eldritch classes of Qt's
  rendering layer.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'void *QQuickRenderControl::qt_metacast(const char *a0)': one of
    Qt's own inner workings.
  - Qt's 'int QQuickRenderControl::qt_metacall(QMetaObject::Call a0, int a1,
    void **a2)': one of Qt's own inner workings.
  - Qt's 'QQuickRenderControl::~QQuickRenderControl()': the destructor:
    Python never removes a C++ QQuickRenderControl.

  What has no ritual
  ------------------

  5 of the 28 functions Qt declares: 5 not a gap.

  What to expect
  --------------

  - The C++ QQuickRenderControl is created by 'QQuickRenderControl(...)' at
    once, as Qt watches it from then on.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken where Qt takes an object by its address, or text as C has
    it, and is passed on as nothing. Whether Qt can do with nothing there is
    as in C++; where it is known to end the program, as for an event, None is
    refused.
  - Python never removes the C++ QQuickRenderControl.
  - Qt tells when it has removed the C++ QQuickRenderControl. Every call on
    the cute object, and every use of it as an argument, then raises
    'RuntimeError', and nothing reaches C++.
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
    Calls Qt's 'QString QQuickRenderControl::tr(const char *s, const char *c,
    int n)'.

    Qt's own words: https://doc.qt.io/qt-6/qquickrendercontrol.html#tr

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
    #  QString QQuickRenderControl::tr(const char *s, const char *c, int n)
    return Rituals.callFrom(
        'QtQuick', 'ritual_ZN19QQuickRenderControl2trEPKcS1_i',
        CuteMixin._bytesOf(s), CuteMixin._bytesOf(c), n,
    )

  @staticmethod
  @overload(QQuickWindow)
  @overload(NoneType)
  @overload(QQuickWindow, QPoint)
  @overload(QQuickWindow, NoneType)
  @overload(NoneType, QPoint)
  @overload(NoneType, NoneType)
  def renderWindowFor(
      win: Optional[QQuickWindow],
      offset: Optional[QPoint] = None,
  ) -> Optional[QWindow]:
    """
    Calls Qt's 'QWindow *QQuickRenderControl::renderWindowFor(QQuickWindow
    *win, QPoint *offset)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickrendercontrol.html#renderWindowFor

    Parameters
    ----------

    win : Optional[QQuickWindow]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    offset : Optional[QPoint]
      Passed on as the address of its C++ object. None is passed on as no
      object. May be left out, as in Qt: it is then None.

    Returns
    -------

    Optional[QWindow]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QWindow *QQuickRenderControl::renderWindowFor(QQuickWindow *win,
    #      QPoint *offset)
    address = Rituals.callFrom(
        'QtQuick',
        'ritual_ZN19QQuickRenderControl15renderWindowForEP12QQuickWindowP6Q'
        'Point',
        CuteMixin._addressOf(win), CuteMixin._addressOf(offset),
    )
    from ..QtGui import QWindow
    return QWindow._cuteAt(address)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QQuickRenderControl'
  #  The signals Qt declares in QQuickRenderControl, by name; 'MetaCute'
  #  makes each a 'Signal'.
  __qt_signals__ = ('renderRequested', 'sceneChanged')

  #  A C++ QQuickRenderControl Python makes is of a Cute++ class, in which
  #  Python can take functions over. This ritual hands one over; see
  #  'CuteMixin._takeOver'.
  __take_ritual__ = 'ritual_take_QQuickRenderControl'

  #  The functions Qt calls itself that QQuickRenderControl is the first to
  #  declare. A class of a program built on it can write one anew, and Qt
  #  then calls that. For each name: the key C++ knows the function by, what
  #  it gives, and what it takes.
  __virtual_functions__ = {
      'renderWindow': (
          ('_ZN19QQuickRenderControl12renderWindowEP6QPoint',
           ('address', 'address', 'QtGui:QWindow'),
           (
               ('address', 'address', 'QtCore:QPoint'),
           )),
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
    Calls Qt's 'const QMetaObject *QQuickRenderControl::metaObject() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickrendercontrol.html#metaObject

    Returns
    -------

    Optional[QMetaObject]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  const QMetaObject *QQuickRenderControl::metaObject() const
    address = self.uglySide.call(
        'ritual_ZNK19QQuickRenderControl10metaObjectEv',
    )
    from ..QtCore import QMetaObject
    return QMetaObject._cuteAt(address)

  def samples(self) -> int:
    """
    Calls Qt's 'int QQuickRenderControl::samples() const'.

    Qt's own words: https://doc.qt.io/qt-6/qquickrendercontrol.html#samples
    """
    #  int QQuickRenderControl::samples() const
    return self.uglySide.call('ritual_ZNK19QQuickRenderControl7samplesEv')

  def rhi(self) -> Optional[QRhi]:
    """
    Calls Qt's 'QRhi *QQuickRenderControl::rhi() const'. Written by hand on
    2026-12-14: QRhi is an eldritch class, which Qt hands out here.

    Qt's own words: https://doc.qt.io/qt-6/qquickrendercontrol.html#rhi

    Returns
    -------

    Optional[QRhi]
      The cute QRhi standing for the rendering layer the render control
      draws with, or None where it has none: before 'initialize' has ended
      well, and always where it draws by software. Qt owns it.
    """
    #  QRhi *QQuickRenderControl::rhi() const
    address = self.uglySide.call('ritual_cute_quick_render_control_rhi')
    from ..QtGui import QRhi
    return QRhi._cuteAt(address)

  def commandBuffer(self) -> Optional[QRhiCommandBuffer]:
    """
    Calls Qt's 'QRhiCommandBuffer *QQuickRenderControl::commandBuffer()
    const'. Written by hand on 2026-12-14: QRhiCommandBuffer is an eldritch
    class, which Qt hands out here.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickrendercontrol.html#commandBuffer

    Returns
    -------

    Optional[QRhiCommandBuffer]
      The cute QRhiCommandBuffer standing for the command buffer of the
      frame, or None before the first frame. Qt owns it, and has it ready
      from 'beginFrame' to 'endFrame' alone: what this gives after
      'endFrame' is not to be drawn into.
    """
    #  QRhiCommandBuffer *QQuickRenderControl::commandBuffer() const
    address = self.uglySide.call(
        'ritual_cute_quick_render_control_command_buffer')
    from ..QtGui import QRhiCommandBuffer
    return QRhiCommandBuffer._cuteAt(address)

  def window(self) -> Optional[QQuickWindow]:
    """
    Calls Qt's 'QQuickWindow *QQuickRenderControl::window() const'.

    Qt's own words: https://doc.qt.io/qt-6/qquickrendercontrol.html#window

    Returns
    -------

    Optional[QQuickWindow]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QQuickWindow *QQuickRenderControl::window() const
    address = self.uglySide.call('ritual_ZNK19QQuickRenderControl6windowEv')
    from . import QQuickWindow
    return QQuickWindow._cuteAt(address)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload(int)
  def setSamples(self, sampleCount: int) -> None:
    """
    Calls Qt's 'void QQuickRenderControl::setSamples(int sampleCount)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickrendercontrol.html#setSamples

    Parameters
    ----------

    sampleCount : int
      Passed on as it is.
    """
    #  void QQuickRenderControl::setSamples(int sampleCount)
    self.uglySide.call(
        'ritual_ZN19QQuickRenderControl10setSamplesEi', sampleCount,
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
  @overload(QObject)
  @overload(NoneType)
  def __init__(self, parent: Optional[QObject] = None) -> None:
    """
    Calls Qt's 'QQuickRenderControl::QQuickRenderControl(QObject *parent)' at
    once: Qt watches the object from then on.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickrendercontrol.html#QQuickRenderControl

    Parameters
    ----------

    parent : Optional[QObject]
      Passed on as the address of its C++ object. None is passed on as no
      object. May be left out, as in Qt: it is then None.

    Raises
    ------

    RuntimeError
      There is no QGuiApplication, which Qt asks without a look.
    """
    from ..QtGui import QGuiApplication
    QGuiApplication._refuseMissing(
        'QQuickRenderControl::QQuickRenderControl')
    #  QQuickRenderControl::QQuickRenderControl(QObject *parent)
    self._noteCreation(QQuickRenderControl, lambda: Rituals.callFrom(
        'QtQuick', 'ritual_ZN19QQuickRenderControlC1EP7QObject',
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

  @overload(QThread)
  def prepareThread(self, targetThread: QThread) -> None:
    """
    Calls Qt's 'void QQuickRenderControl::prepareThread(QThread
    *targetThread)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickrendercontrol.html#prepareThread

    Parameters
    ----------

    targetThread : QThread
      Passed on as the address of its C++ object.

    Raises
    ------

    RuntimeError
      There is no QQuickWindow made with this one: Qt moves what it draws
      with too, and read an address where there was none.
    """
    if QQuickRenderControl.window(self) is None:
      infoSpec = """This %s has no window, and Qt moves that of its window
      too: make a QQuickWindow with it first."""
      info = infoSpec % type(self).__name__
      raise RuntimeError(' '.join(info.split()))
    #  void QQuickRenderControl::prepareThread(QThread *targetThread)
    self.uglySide.call(
        'ritual_ZN19QQuickRenderControl13prepareThreadEP7QThread',
        self._addressOf(targetThread),
    )

  def initialize(self) -> bool:
    """
    Calls Qt's 'bool QQuickRenderControl::initialize()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickrendercontrol.html#initialize
    """
    #  bool QQuickRenderControl::initialize()
    return self.uglySide.call('ritual_ZN19QQuickRenderControl10initializeEv')

  def invalidate(self) -> None:
    """
    Calls Qt's 'void QQuickRenderControl::invalidate()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickrendercontrol.html#invalidate
    """
    #  void QQuickRenderControl::invalidate()
    self.uglySide.call('ritual_ZN19QQuickRenderControl10invalidateEv')

  def beginFrame(self) -> None:
    """
    Calls Qt's 'void QQuickRenderControl::beginFrame()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickrendercontrol.html#beginFrame
    """
    #  void QQuickRenderControl::beginFrame()
    self.uglySide.call('ritual_ZN19QQuickRenderControl10beginFrameEv')

  def endFrame(self) -> None:
    """
    Calls Qt's 'void QQuickRenderControl::endFrame()'.

    Qt's own words: https://doc.qt.io/qt-6/qquickrendercontrol.html#endFrame
    """
    #  void QQuickRenderControl::endFrame()
    self.uglySide.call('ritual_ZN19QQuickRenderControl8endFrameEv')

  def polishItems(self) -> None:
    """
    Calls Qt's 'void QQuickRenderControl::polishItems()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickrendercontrol.html#polishItems
    """
    #  void QQuickRenderControl::polishItems()
    self.uglySide.call('ritual_ZN19QQuickRenderControl11polishItemsEv')

  def sync(self) -> bool:
    """
    Calls Qt's 'bool QQuickRenderControl::sync()'.

    Qt's own words: https://doc.qt.io/qt-6/qquickrendercontrol.html#sync
    """
    #  bool QQuickRenderControl::sync()
    return self.uglySide.call('ritual_ZN19QQuickRenderControl4syncEv')

  def render(self) -> None:
    """
    Calls Qt's 'void QQuickRenderControl::render()'.

    Qt's own words: https://doc.qt.io/qt-6/qquickrendercontrol.html#render
    """
    #  void QQuickRenderControl::render()
    self.uglySide.call('ritual_ZN19QQuickRenderControl6renderEv')

  @overload(QPoint)
  @overload(NoneType)
  def renderWindow(self, offset: Optional[QPoint]) -> Optional[QWindow]:
    """
    Calls Qt's 'QWindow *QQuickRenderControl::renderWindow(QPoint *offset)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickrendercontrol.html#renderWindow

    Parameters
    ----------

    offset : Optional[QPoint]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    Returns
    -------

    Optional[QWindow]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QWindow *QQuickRenderControl::renderWindow(QPoint *offset)
    ritual = 'ritual_ZN19QQuickRenderControl12renderWindowEP6QPoint'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZN19QQuickRenderControl12renderWindowEP6QPoint'
    address = self.uglySide.call(ritual, self._addressOf(offset))
    from ..QtGui import QWindow
    return QWindow._cuteAt(address)

  def renderRequested(self) -> None:
    """
    Calls Qt's 'void QQuickRenderControl::renderRequested()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickrendercontrol.html#renderRequested
    """
    #  void QQuickRenderControl::renderRequested()
    self.uglySide.call('ritual_ZN19QQuickRenderControl15renderRequestedEv')

  def sceneChanged(self) -> None:
    """
    Calls Qt's 'void QQuickRenderControl::sceneChanged()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickrendercontrol.html#sceneChanged
    """
    #  void QQuickRenderControl::sceneChanged()
    self.uglySide.call('ritual_ZN19QQuickRenderControl12sceneChangedEv')
