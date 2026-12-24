"""
QBackingStore binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtGui/qbackingstore.h, Qt 6.12.0. Changes made here are lost, save
#  'handle', '__init__', '_cuteAt', '_watchWindow', '_getUglySide',
#  '__platform_side__' and '__window_watch__', written by hand on 2026-12-15,
#  and 'endPaint', 'paintDevice', written by hand on 2026-12-24, and kept by
#  hand; see bin/dev_tooling/by_hand.txt.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.dispatch import overload

from ..cute import CuteMixin, MetaCute, WAIT
from ..occult import Rituals, Ugly

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Any, Optional

  from ..QtCore import QPoint, QSize
  from . import QPaintDevice, QPlatformBackingStore, QRegion, QWindow
else:
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  QPoint = WAIT['QPoint']
  QRegion = WAIT['QRegion']
  QSize = WAIT['QSize']
  QWindow = WAIT['QWindow']

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class QBackingStore(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's QBackingStore: a plain Python object standing in
  front of one C++ QBackingStore.

  Nothing of Qt takes a QBackingStore over once a program made it, so the C++
  QBackingStore behind a cute one a program made is Python's own: it is
  removed, by the ritual named in '__delete_ritual__', when the cute object
  goes, and its destructor runs then, as it does in C++ at the end of a
  block. One handed to Qt by its address is Python's no more, and is never
  removed by Python.

  What exists
  -----------

  Every function of Qt's QBackingStore that has a ritual and that Python can
  call so far, 12 names in all: 'window', 'handle', 'paintDevice', 'flush',
  'resize', 'size', 'scroll', 'beginPaint', 'endPaint', 'setStaticContents',
  'staticContents', 'hasStaticContents'. It can be made from Python, in 1
  way; see '__init__'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QBackingStore::~QBackingStore()': the destructor: Python removes
    its C++ QBackingStore by it, and has no other use for it.

  What has no ritual
  ------------------

  None of the 14 functions Qt declares.

  What to expect
  --------------

  - The C++ QBackingStore is created by 'QBackingStore(...)' at once, as C++
    creates it: Qt reads what it is handed as it is then.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python removes the C++ QBackingStore a program made when its cute object
    goes, unless Qt was handed its address. One Qt made and handed out is
    Qt's, and stays.
  - Qt reads the window in nearly every function without looking, so a
    QBackingStore is of no use once its window is gone, and the one of a
    widget, 'QWidget.backingStore()', is removed with it. Every call on the
    cute object, and every use of it as an argument, then raises
    'RuntimeError', and nothing reaches C++. Written by hand.
  - 'handle' gives what the platform of Qt has behind the picture, as the
    picture itself, 'handle().toImage()'. Written by hand.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QBackingStore'

  #  Qt's '~QBackingStore()'. C++ cannot copy the class, and nothing of Qt
  #  takes one over, so Python owns the C++ QBackingStore behind a cute one a
  #  program made, and removes it by this ritual when the cute object goes.
  __delete_ritual__ = 'ritual_ZN13QBackingStoreD1Ev'

  #  Fallback Variables

  #  Private Variables
  #  What was made last for what Qt's platform has behind this picture, held
  #  weakly; see 'QPlatformBackingStore._cuteAt'.
  __platform_side__ = None  # type: Optional[object]
  #  The Ugly Qt tells by that the window is gone; see '_watchWindow'.
  __window_watch__ = None  # type: Optional[Ugly]

  #  Public Variables

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def window(self) -> Optional[QWindow]:
    """
    Calls Qt's 'QWindow *QBackingStore::window() const'.

    Qt's own words: https://doc.qt.io/qt-6/qbackingstore.html#window

    Returns
    -------

    Optional[QWindow]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QWindow *QBackingStore::window() const
    address = self.uglySide.call('ritual_ZNK13QBackingStore6windowEv')
    from . import QWindow
    return QWindow._cuteAt(address)

  def handle(self) -> QPlatformBackingStore:
    """
    Calls Qt's 'QPlatformBackingStore *QBackingStore::handle() const': what
    the platform of Qt has behind this picture, made now where there is
    none yet. Written by hand on 2026-12-15: QPlatformBackingStore is an
    eldritch class, which Qt hands out here.

    Qt's own words: https://doc.qt.io/qt-6/qbackingstore.html#handle

    Returns
    -------

    QPlatformBackingStore
      The cute object standing for what Qt gave back, which holds this one,
      as the two go together.
    """
    #  QPlatformBackingStore *QBackingStore::handle() const
    address = self.uglySide.call('ritual_cute_backing_store_handle')
    from . import QPlatformBackingStore
    return QPlatformBackingStore._cuteAt(address)

  def size(self) -> QSize:
    """
    Calls Qt's 'QSize QBackingStore::size() const'.

    Qt's own words: https://doc.qt.io/qt-6/qbackingstore.html#size

    Returns
    -------

    QSize
      A new cute QSize around the copy Qt gave back. Python owns it.
    """
    #  QSize QBackingStore::size() const
    address = self.uglySide.call('ritual_ZNK13QBackingStore4sizeEv')
    from ..QtCore import QSize
    return QSize._cuteOwning(address)

  def staticContents(self) -> QRegion:
    """
    Calls Qt's 'QRegion QBackingStore::staticContents() const'.

    Qt's own words: https://doc.qt.io/qt-6/qbackingstore.html#staticContents

    Returns
    -------

    QRegion
      A new cute QRegion around the copy Qt gave back. Python owns it.
    """
    #  QRegion QBackingStore::staticContents() const
    address = self.uglySide.call(
        'ritual_ZNK13QBackingStore14staticContentsEv',
    )
    from . import QRegion
    return QRegion._cuteOwning(address)

  def hasStaticContents(self) -> bool:
    """
    Calls Qt's 'bool QBackingStore::hasStaticContents() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qbackingstore.html#hasStaticContents
    """
    #  bool QBackingStore::hasStaticContents() const
    return self.uglySide.call(
        'ritual_ZNK13QBackingStore17hasStaticContentsEv',
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload(QRegion)
  def setStaticContents(self, region: QRegion) -> None:
    """
    Calls Qt's 'void QBackingStore::setStaticContents(const QRegion
    &region)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qbackingstore.html#setStaticContents

    Parameters
    ----------

    region : QRegion
      Passed on as a value: Qt reads the C++ QRegion, which stays Python's
      own.
    """
    #  void QBackingStore::setStaticContents(const QRegion &region)
    self.uglySide.call(
        'ritual_ZN13QBackingStore17setStaticContentsERK7QRegion',
        self._valueOf(region),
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

  @overload(QWindow)
  def __init__(self, window: QWindow) -> None:
    """
    Calls Qt's 'QBackingStore::QBackingStore(QWindow *window)' at once, as
    C++ does: Qt reads what it is handed as it is now. Written by hand on
    2026-12-15: None is refused, and the window is watched.

    Qt's own words: https://doc.qt.io/qt-6/qbackingstore.html#QBackingStore

    Parameters
    ----------

    window : QWindow
      Passed on as the address of its C++ object. None is refused: Qt reads
      the window without looking. The QBackingStore does not keep the window
      alive, as in C++, and refuses every call once it is gone.
    """
    #  QBackingStore::QBackingStore(QWindow *window)
    self._noteCreation(QBackingStore, lambda: Rituals.callFrom(
        'QtGui', 'ritual_ZN13QBackingStoreC1EP7QWindow',
        self._lentAddressOf(window),
    ))
    self._getUglySide()
    self._watchWindow()

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  DOMAIN SPECIFIC  # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @classmethod
  def _cuteAt(cls, address: Optional[int]) -> Optional[QBackingStore]:
    """
    Gives the cute object standing for the C++ object at an address that a
    ritual gave back, as 'CuteMixin._cuteAt', and watches its window. Written
    by hand on 2026-12-15. Qt says nothing when it removes the QBackingStore
    of a widget, and may have that of another widget at the same address soon
    after: a cute object whose window is gone does not stand for that one.

    Parameters
    ----------

    address : Optional[int]
      What the ritual gave back: an address, or None.

    Returns
    -------

    Optional[QBackingStore]
      The cute object, or None.
    """
    cuteSide = super()._cuteAt(address)
    if cuteSide is None:
      return None
    watch, ugly = cuteSide.__window_watch__, cuteSide.__ugly_side__
    if watch is not None and watch.isGone() and not ugly.isOwned():
      cuteSide, watch = cls._cuteAnew(address), None
    if watch is None:
      cuteSide._watchWindow()
    return cuteSide

  def _watchWindow(self) -> None:
    """
    Has Qt watch the window, by an Ugly of its own that 'Ugly.at' does not
    find: the cute QWindow may go before its C++ object does, and this one
    does not keep it. Written by hand on 2026-12-15.
    """
    #  QWindow *QBackingStore::window() const
    address = self.__ugly_side__.call('ritual_ZNK13QBackingStore6windowEv')
    if address is None:
      return
    watch = Ugly()
    watch.setInnerAddress(address)
    watch.watch()
    self.__window_watch__ = watch

  def _getUglySide(self, **kwargs) -> Any:
    """
    Gives the Ugly, as 'CuteMixin._getUglySide', which every call and every
    use as an argument asks for, once Qt has said that the window is still
    there. Written by hand on 2026-12-15: nearly every function reads the
    window, and the QBackingStore of a widget goes with it, so a call after
    that ended the program.

    Raises
    ------

    RuntimeError
      The window is gone.
    """
    watch = self.__window_watch__
    if watch is not None and watch.isGone():
      info = """The window of this QBackingStore is gone, and Qt reads it in
      nearly every function: a QBackingStore is made anew for another
      window."""
      raise RuntimeError(' '.join(info.split()))
    return super()._getUglySide(**kwargs)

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
    Calls Qt's 'QPaintDevice *QBackingStore::paintDevice()'.

    Qt's own words: https://doc.qt.io/qt-6/qbackingstore.html#paintDevice

    Returns
    -------

    Optional[QPaintDevice]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QPaintDevice *QBackingStore::paintDevice()
    address = self.uglySide.call('ritual_ZN13QBackingStore11paintDeviceEv')
    from . import QPaintDevice
    given = QPaintDevice._cuteAt(address)
    #  It lies inside of this one, which it holds. By hand on 2026-12-24 (the
    #  ledger's P283).
    if given is not None and not given.__watched_by_qt__:
      given.__held_inside__ = self
    return given

  @overload(QRegion)
  @overload(QRegion, QWindow)
  @overload(QRegion, NoneType)
  @overload(QRegion, QWindow, QPoint)
  @overload(QRegion, NoneType, QPoint)
  def flush(
      self,
      region: QRegion,
      window: Optional[QWindow] = None,
      offset: Optional[QPoint] = None,
  ) -> None:
    """
    Calls Qt's 'void QBackingStore::flush(const QRegion &region, QWindow
    *window, const QPoint &offset)'.

    Qt's own words: https://doc.qt.io/qt-6/qbackingstore.html#flush

    Parameters
    ----------

    region : QRegion
      Passed on as a value: Qt reads the C++ QRegion, which stays Python's
      own.

    window : Optional[QWindow]
      Passed on as the address of its C++ object. None is passed on as no
      object. May be left out, as in Qt: it is then None.

    offset : Optional[QPoint]
      Passed on as a value: Qt reads the C++ QPoint, which stays Python's
      own. May be left out, as in Qt: a new 'QPoint()' is then passed on.
    """
    #  void QBackingStore::flush(const QRegion &region, QWindow *window,
    #      const QPoint &offset)
    if offset is None:
      from ..QtCore import QPoint
      offset = QPoint()
    self.uglySide.call(
        'ritual_ZN13QBackingStore5flushERK7QRegionP7QWindowRK6QPoint',
        self._valueOf(region), self._addressOf(window),
        self._valueOf(offset),
    )

  @overload(QSize)
  def resize(self, size: QSize) -> None:
    """
    Calls Qt's 'void QBackingStore::resize(const QSize &size)'.

    Qt's own words: https://doc.qt.io/qt-6/qbackingstore.html#resize

    Parameters
    ----------

    size : QSize
      Passed on as a value: Qt reads the C++ QSize, which stays Python's own.
    """
    #  void QBackingStore::resize(const QSize &size)
    self.uglySide.call(
        'ritual_ZN13QBackingStore6resizeERK5QSize', self._valueOf(size),
    )

  @overload(QRegion, int, int)
  def scroll(self, area: QRegion, dx: int, dy: int) -> bool:
    """
    Calls Qt's 'bool QBackingStore::scroll(const QRegion &area, int dx, int
    dy)'.

    Qt's own words: https://doc.qt.io/qt-6/qbackingstore.html#scroll

    Parameters
    ----------

    area : QRegion
      Passed on as a value: Qt reads the C++ QRegion, which stays Python's
      own.

    dx : int
      Passed on as it is.

    dy : int
      Passed on as it is.
    """
    #  bool QBackingStore::scroll(const QRegion &area, int dx, int dy)
    return self.uglySide.call(
        'ritual_ZN13QBackingStore6scrollERK7QRegionii',
        self._valueOf(area), dx, dy,
    )

  @overload(QRegion)
  def beginPaint(self, region: QRegion) -> None:
    """
    Calls Qt's 'void QBackingStore::beginPaint(const QRegion &a0)'.

    Qt's own words: https://doc.qt.io/qt-6/qbackingstore.html#beginPaint

    Parameters
    ----------

    region : QRegion
      Passed on as a value: Qt reads the C++ QRegion, which stays Python's
      own.
    """
    #  void QBackingStore::beginPaint(const QRegion &a0)
    self.uglySide.call(
        'ritual_ZN13QBackingStore10beginPaintERK7QRegion',
        self._valueOf(region),
    )

  def endPaint(self) -> None:
    """
    Calls Qt's 'void QBackingStore::endPaint()'.

    Qt's own words: https://doc.qt.io/qt-6/qbackingstore.html#endPaint

    Raises
    ------

    RuntimeError
      There is nothing painted on, as before the first 'beginPaint': Qt
      looks at it without asking, which ended the program.
    """
    if not self.uglySide.call('ritual_ZN13QBackingStore11paintDeviceEv'):
      infoSpec = """This QBackingStore has nothing to paint on yet. Call
      'beginPaint' first."""
      raise RuntimeError(' '.join(infoSpec.split()))
    #  void QBackingStore::endPaint()
    self.uglySide.call('ritual_ZN13QBackingStore8endPaintEv')
