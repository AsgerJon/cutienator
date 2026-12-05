"""
QRubberBand binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtWidgets/qrubberband.h, Qt 6.12.0. Changes made here are lost.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.dispatch import overload
from worktoy.keenum import Kee

from ..cute import CuteMixin, CuteNum, WAIT
from ..occult import Rituals
from . import QWidget

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Optional

  from ..QtCore import QEvent, QMetaObject, QPoint, QRect, QSize
  from ..QtGui import QMoveEvent, QPaintEvent, QResizeEvent, QShowEvent
  from . import QStyleOptionRubberBand
else:
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  QEvent = WAIT['QEvent']
  QMoveEvent = WAIT['QMoveEvent']
  QPaintEvent = WAIT['QPaintEvent']
  QPoint = WAIT['QPoint']
  QRect = WAIT['QRect']
  QResizeEvent = WAIT['QResizeEvent']
  QShowEvent = WAIT['QShowEvent']
  QSize = WAIT['QSize']
  QStyleOptionRubberBand = WAIT['QStyleOptionRubberBand']

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class QRubberBand(QWidget):
  """
  The cute side of Qt's QRubberBand: a plain Python object standing in front
  of one C++ QRubberBand.

  It is built on the cute 'QWidget', as Qt's QRubberBand is built on Qt's
  QWidget, and has everything that class has.

  What exists
  -----------

  Every function of Qt's QRubberBand that has a ritual and that Python can
  call so far, 14 names in all: 'metaObject', 'tr', 'shape', 'setGeometry',
  'move', 'resize', 'event', 'paintEvent', 'changeEvent', 'showEvent',
  'resizeEvent', 'moveEvent', 'initStyleOption', 'd_func'. It can be made
  from Python, in 1 way; see '__init__'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'void *QRubberBand::qt_metacast(const char *a0)': one of Qt's own
    inner workings.
  - Qt's 'int QRubberBand::qt_metacall(QMetaObject::Call a0, int a1, void
    **a2)': one of Qt's own inner workings.
  - Qt's 'QRubberBand::~QRubberBand()': the destructor: Python never removes
    a C++ QRubberBand.
  - Qt's 'const QRubberBandPrivate *QRubberBand::d_func() const': takes in
    Python what 'QRubberBandPrivate *QRubberBand::d_func()' takes.

  What has no ritual
  ------------------

  2 of the 24 functions Qt declares: 2 not a gap.

  What to expect
  --------------

  - The C++ QRubberBand is created at the first use, not by
    'QRubberBand(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++ QRubberBand.
  - Qt tells when it has removed the C++ QRubberBand. Every call on the cute
    object, and every use of it as an argument, then raises 'RuntimeError',
    and nothing reaches C++.
  """

  #  The enums Qt writes inside QRubberBand, each a class in here as in C++,
  #  and the names Qt has for the combinations of its flags enums.

  class Shape(CuteNum):
    """
    The enum 'QRubberBand::Shape' of Qt, with the 2 names Qt gives in it.
    """

    Line = Kee[int](0)
    Rectangle = Kee[int](1)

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
    Calls Qt's 'QString QRubberBand::tr(const char *s, const char *c, int
    n)'.

    Qt's own words: https://doc.qt.io/qt-6/qrubberband.html#tr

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
    #  QString QRubberBand::tr(const char *s, const char *c, int n)
    return Rituals.callFrom(
        'QtWidgets', 'ritual_ZN11QRubberBand2trEPKcS1_i',
        CuteMixin._bytesOf(s), CuteMixin._bytesOf(c), n,
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QRubberBand'

  #  A C++ QRubberBand Python makes is of a Cute++ class, in which Python can
  #  take functions over. This ritual hands one over; see
  #  'CuteMixin._takeOver'.
  __take_ritual__ = 'ritual_take_QRubberBand'

  #  The functions Qt calls itself that QRubberBand is the first to declare.
  #  A class of a program built on it can write one anew, and Qt then calls
  #  that. For each name: the key C++ knows the function by, what it gives,
  #  and what it takes.
  __virtual_functions__ = {
      'initStyleOption': (
          ('_ZNK11QRubberBand15initStyleOptionEP22QStyleOptionRubberBand',
           ('nothing', 'nothing', ''),
           (
               ('address', 'address', 'QtWidgets:QStyleOptionRubberBand'),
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
    Calls Qt's 'const QMetaObject *QRubberBand::metaObject() const'.

    Qt's own words: https://doc.qt.io/qt-6/qrubberband.html#metaObject

    Returns
    -------

    Optional[QMetaObject]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  const QMetaObject *QRubberBand::metaObject() const
    address = self.uglySide.call('ritual_ZNK11QRubberBand10metaObjectEv')
    from ..QtCore import QMetaObject
    return QMetaObject._cuteAt(address)

  def shape(self) -> Shape:
    """
    Calls Qt's 'Shape QRubberBand::shape() const'.

    Qt's own words: https://doc.qt.io/qt-6/qrubberband.html#shape

    Returns
    -------

    Shape
      The member standing for the number Qt gave back. For a number Qt gives
      no name it is the member without a name that 'Shape(number)' gives.
    """
    #  Shape QRubberBand::shape() const
    return QRubberBand.Shape(self.uglySide.call(
        'ritual_ZNK11QRubberBand5shapeEv',
    ))

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload(QRect)
  def setGeometry(self, r: QRect) -> None:
    """
    Calls Qt's 'void QRubberBand::setGeometry(const QRect &r)'.

    Qt's own words: https://doc.qt.io/qt-6/qrubberband.html#setGeometry

    Parameters
    ----------

    r : QRect
      Passed on as a value: Qt reads the C++ QRect, which stays Python's own.
    """
    #  void QRubberBand::setGeometry(const QRect &r)
    self.uglySide.call(
        'ritual_ZN11QRubberBand11setGeometryERK5QRect', self._valueOf(r),
    )

  @overload(int, int, int, int)
  def setGeometry(self, x: int, y: int, w: int, h: int) -> None:
    """
    Calls Qt's 'void QRubberBand::setGeometry(int x, int y, int w, int h)'.

    Qt's own words: https://doc.qt.io/qt-6/qrubberband.html#setGeometry

    Parameters
    ----------

    x : int
      Passed on as it is.

    y : int
      Passed on as it is.

    w : int
      Passed on as it is.

    h : int
      Passed on as it is.
    """
    #  void QRubberBand::setGeometry(int x, int y, int w, int h)
    self.uglySide.call(
        'ritual_ZN11QRubberBand11setGeometryEiiii', x, y, w, h,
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

  @overload(Shape)
  @overload(Shape, QWidget)
  @overload(Shape, NoneType)
  def __init__(self, s: Shape, p: Optional[QWidget] = None) -> None:
    """
    Notes what was given, for Qt's 'QRubberBand::QRubberBand(Shape a0,
    QWidget *a1)', which is called at the first use.

    Qt's own words: https://doc.qt.io/qt-6/qrubberband.html#QRubberBand

    Parameters
    ----------

    s : Shape
      Passed on as its number.

    p : Optional[QWidget]
      Passed on as the address of its C++ object. None is passed on as no
      object. May be left out, as in Qt: it is then None.
    """
    #  QRubberBand::QRubberBand(Shape a0, QWidget *a1)
    self._noteCreation(QRubberBand, lambda: Rituals.callFrom(
        'QtWidgets', 'ritual_ZN11QRubberBandC1ENS_5ShapeEP7QWidget',
        s.value, self._addressOf(p),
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
  def move(self, x: int, y: int) -> None:
    """
    Calls Qt's 'void QRubberBand::move(int x, int y)'.

    Qt's own words: https://doc.qt.io/qt-6/qrubberband.html#move

    Parameters
    ----------

    x : int
      Passed on as it is.

    y : int
      Passed on as it is.
    """
    #  void QRubberBand::move(int x, int y)
    self.uglySide.call('ritual_ZN11QRubberBand4moveEii', x, y)

  @overload(QPoint)
  def move(self, p: QPoint) -> None:
    """
    Calls Qt's 'void QRubberBand::move(const QPoint &p)'.

    Qt's own words: https://doc.qt.io/qt-6/qrubberband.html#move

    Parameters
    ----------

    p : QPoint
      Passed on as a value: Qt reads the C++ QPoint, which stays Python's
      own.
    """
    #  void QRubberBand::move(const QPoint &p)
    self.uglySide.call(
        'ritual_ZN11QRubberBand4moveERK6QPoint', self._valueOf(p),
    )

  @overload(int, int)
  def resize(self, w: int, h: int) -> None:
    """
    Calls Qt's 'void QRubberBand::resize(int w, int h)'.

    Qt's own words: https://doc.qt.io/qt-6/qrubberband.html#resize

    Parameters
    ----------

    w : int
      Passed on as it is.

    h : int
      Passed on as it is.
    """
    #  void QRubberBand::resize(int w, int h)
    self.uglySide.call('ritual_ZN11QRubberBand6resizeEii', w, h)

  @overload(QSize)
  def resize(self, s: QSize) -> None:
    """
    Calls Qt's 'void QRubberBand::resize(const QSize &s)'.

    Qt's own words: https://doc.qt.io/qt-6/qrubberband.html#resize

    Parameters
    ----------

    s : QSize
      Passed on as a value: Qt reads the C++ QSize, which stays Python's own.
    """
    #  void QRubberBand::resize(const QSize &s)
    self.uglySide.call(
        'ritual_ZN11QRubberBand6resizeERK5QSize', self._valueOf(s),
    )

  @overload(QEvent)
  @overload(NoneType)
  def event(self, e: Optional[QEvent]) -> bool:
    """
    Calls Qt's 'bool QRubberBand::event(QEvent *e)'.

    Qt's own words: https://doc.qt.io/qt-6/qrubberband.html#event

    Parameters
    ----------

    e : Optional[QEvent]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  bool QRubberBand::event(QEvent *e)
    ritual = 'ritual_ZN11QRubberBand5eventEP6QEvent'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZN11QRubberBand5eventEP6QEvent'
    return self.uglySide.call(ritual, self._addressOf(e))

  @overload(QPaintEvent)
  @overload(NoneType)
  def paintEvent(self, a0: Optional[QPaintEvent]) -> None:
    """
    Calls Qt's 'void QRubberBand::paintEvent(QPaintEvent *a0)'.

    Qt's own words: https://doc.qt.io/qt-6/qrubberband.html#paintEvent

    Parameters
    ----------

    a0 : Optional[QPaintEvent]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QRubberBand::paintEvent(QPaintEvent *a0)
    ritual = 'ritual_ZN11QRubberBand10paintEventEP11QPaintEvent'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZN11QRubberBand10paintEventEP11QPaintEvent'
    self.uglySide.call(ritual, self._addressOf(a0))

  @overload(QEvent)
  @overload(NoneType)
  def changeEvent(self, e: Optional[QEvent]) -> None:
    """
    Calls Qt's 'void QRubberBand::changeEvent(QEvent *a0)'.

    Qt's own words: https://doc.qt.io/qt-6/qrubberband.html#changeEvent

    Parameters
    ----------

    e : Optional[QEvent]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QRubberBand::changeEvent(QEvent *a0)
    ritual = 'ritual_ZN11QRubberBand11changeEventEP6QEvent'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZN11QRubberBand11changeEventEP6QEvent'
    self.uglySide.call(ritual, self._addressOf(e))

  @overload(QShowEvent)
  @overload(NoneType)
  def showEvent(self, e: Optional[QShowEvent]) -> None:
    """
    Calls Qt's 'void QRubberBand::showEvent(QShowEvent *a0)'.

    Qt's own words: https://doc.qt.io/qt-6/qrubberband.html#showEvent

    Parameters
    ----------

    e : Optional[QShowEvent]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QRubberBand::showEvent(QShowEvent *a0)
    ritual = 'ritual_ZN11QRubberBand9showEventEP10QShowEvent'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZN11QRubberBand9showEventEP10QShowEvent'
    self.uglySide.call(ritual, self._addressOf(e))

  @overload(QResizeEvent)
  @overload(NoneType)
  def resizeEvent(self, a0: Optional[QResizeEvent]) -> None:
    """
    Calls Qt's 'void QRubberBand::resizeEvent(QResizeEvent *a0)'.

    Qt's own words: https://doc.qt.io/qt-6/qrubberband.html#resizeEvent

    Parameters
    ----------

    a0 : Optional[QResizeEvent]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QRubberBand::resizeEvent(QResizeEvent *a0)
    ritual = 'ritual_ZN11QRubberBand11resizeEventEP12QResizeEvent'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZN11QRubberBand11resizeEventEP12QResizeEvent'
    self.uglySide.call(ritual, self._addressOf(a0))

  @overload(QMoveEvent)
  @overload(NoneType)
  def moveEvent(self, a0: Optional[QMoveEvent]) -> None:
    """
    Calls Qt's 'void QRubberBand::moveEvent(QMoveEvent *a0)'.

    Qt's own words: https://doc.qt.io/qt-6/qrubberband.html#moveEvent

    Parameters
    ----------

    a0 : Optional[QMoveEvent]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QRubberBand::moveEvent(QMoveEvent *a0)
    ritual = 'ritual_ZN11QRubberBand9moveEventEP10QMoveEvent'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZN11QRubberBand9moveEventEP10QMoveEvent'
    self.uglySide.call(ritual, self._addressOf(a0))

  @overload(QStyleOptionRubberBand)
  @overload(NoneType)
  def initStyleOption(
      self,
      option: Optional[QStyleOptionRubberBand],
  ) -> None:
    """
    Calls Qt's 'void QRubberBand::initStyleOption(QStyleOptionRubberBand
    *option) const'.

    Qt's own words: https://doc.qt.io/qt-6/qrubberband.html#initStyleOption

    Parameters
    ----------

    option : Optional[QStyleOptionRubberBand]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QRubberBand::initStyleOption(QStyleOptionRubberBand *option)
    #      const
    ritual = (
        'ritual_ZNK11QRubberBand15initStyleOptionEP22QStyleOptionRubberBand')
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZNK11QRubberBand15initStyleOptionEP22QStyleOptionRubb'
          'erBand')
    self.uglySide.call(ritual, self._addressOf(option))

  def d_func(self) -> Optional[int]:
    """
    Calls Qt's 'QRubberBandPrivate *QRubberBand::d_func()'.

    Qt's own words: https://doc.qt.io/qt-6/qrubberband.html#d_func

    Returns
    -------

    Optional[int]
      The address Qt gave back, a 'QRubberBandPrivate *', as a number; None
      when Qt gave back no address.
    """
    #  QRubberBandPrivate *QRubberBand::d_func()
    return self.uglySide.call('ritual_ZN11QRubberBand6d_funcEv')
