"""
QDial binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtWidgets/qdial.h, Qt 6.12.0. Changes made here are lost.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.dispatch import overload

from ..cute import CuteMixin, WAIT
from ..occult import Rituals
from . import QAbstractSlider, QWidget

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Optional

  from ..QtCore import QEvent, QMetaObject, QSize
  from ..QtGui import QMouseEvent, QPaintEvent, QResizeEvent
  from . import QStyleOptionSlider
else:
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  QEvent = WAIT['QEvent']
  QMouseEvent = WAIT['QMouseEvent']
  QPaintEvent = WAIT['QPaintEvent']
  QResizeEvent = WAIT['QResizeEvent']
  QStyleOptionSlider = WAIT['QStyleOptionSlider']

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class QDial(QAbstractSlider):
  """
  The cute side of Qt's QDial: a plain Python object standing in front of one
  C++ QDial.

  It is built on the cute 'QAbstractSlider', as Qt's QDial is built on Qt's
  QAbstractSlider, and has everything that class has.

  What exists
  -----------

  Every function of Qt's QDial that has a ritual and that Python can call so
  far, 20 names in all: 'metaObject', 'tr', 'wrapping', 'notchSize',
  'setNotchTarget', 'notchTarget', 'notchesVisible', 'sizeHint',
  'minimumSizeHint', 'setNotchesVisible', 'setWrapping', 'event',
  'resizeEvent', 'paintEvent', 'mousePressEvent', 'mouseReleaseEvent',
  'mouseMoveEvent', 'sliderChange', 'initStyleOption', 'd_func'. It can be
  made from Python, in 1 way; see '__init__'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'void *QDial::qt_metacast(const char *a0)': one of Qt's own inner
    workings.
  - Qt's 'int QDial::qt_metacall(QMetaObject::Call a0, int a1, void **a2)':
    one of Qt's own inner workings.
  - Qt's 'QDial::~QDial()': the destructor: Python never removes a C++ QDial.
  - Qt's 'const QDialPrivate *QDial::d_func() const': takes in Python what
    'QDialPrivate *QDial::d_func()' takes.

  What has no ritual
  ------------------

  4 of the 29 functions Qt declares: 2 not a gap; 2 forbidden.

  What to expect
  --------------

  - The C++ QDial is created at the first use, not by 'QDial(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++ QDial.
  - Qt tells when it has removed the C++ QDial. Every call on the cute
    object, and every use of it as an argument, then raises 'RuntimeError',
    and nothing reaches C++.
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
    Calls Qt's 'QString QDial::tr(const char *s, const char *c, int n)'.

    Qt's own words: https://doc.qt.io/qt-6/qdial.html#tr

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
    #  QString QDial::tr(const char *s, const char *c, int n)
    return Rituals.callFrom(
        'QtWidgets', 'ritual_ZN5QDial2trEPKcS1_i',
        CuteMixin._bytesOf(s), CuteMixin._bytesOf(c), n,
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QDial'

  #  A C++ QDial Python makes is of a Cute++ class, in which Python can take
  #  functions over. This ritual hands one over; see 'CuteMixin._takeOver'.
  __take_ritual__ = 'ritual_take_QDial'

  #  The functions Qt calls itself that QDial is the first to declare. A
  #  class of a program built on it can write one anew, and Qt then calls
  #  that. For each name: the key C++ knows the function by, what it gives,
  #  and what it takes.
  __virtual_functions__ = {
      'initStyleOption': (
          ('_ZNK5QDial15initStyleOptionEP18QStyleOptionSlider',
           ('nothing', 'nothing', ''),
           (
               ('address', 'address', 'QtWidgets:QStyleOptionSlider'),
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
    Calls Qt's 'const QMetaObject *QDial::metaObject() const'.

    Qt's own words: https://doc.qt.io/qt-6/qdial.html#metaObject

    Returns
    -------

    Optional[QMetaObject]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  const QMetaObject *QDial::metaObject() const
    address = self.uglySide.call('ritual_ZNK5QDial10metaObjectEv')
    from ..QtCore import QMetaObject
    return QMetaObject._cuteAt(address)

  def wrapping(self) -> bool:
    """
    Calls Qt's 'bool QDial::wrapping() const'.

    Qt's own words: https://doc.qt.io/qt-6/qdial.html#wrapping
    """
    #  bool QDial::wrapping() const
    return self.uglySide.call('ritual_ZNK5QDial8wrappingEv')

  def notchSize(self) -> int:
    """
    Calls Qt's 'int QDial::notchSize() const'.

    Qt's own words: https://doc.qt.io/qt-6/qdial.html#notchSize
    """
    #  int QDial::notchSize() const
    return self.uglySide.call('ritual_ZNK5QDial9notchSizeEv')

  def notchTarget(self) -> float:
    """
    Calls Qt's 'qreal QDial::notchTarget() const'.

    Qt's own words: https://doc.qt.io/qt-6/qdial.html#notchTarget
    """
    #  qreal QDial::notchTarget() const
    return self.uglySide.call('ritual_ZNK5QDial11notchTargetEv')

  def notchesVisible(self) -> bool:
    """
    Calls Qt's 'bool QDial::notchesVisible() const'.

    Qt's own words: https://doc.qt.io/qt-6/qdial.html#notchesVisible
    """
    #  bool QDial::notchesVisible() const
    return self.uglySide.call('ritual_ZNK5QDial14notchesVisibleEv')

  def sizeHint(self) -> QSize:
    """
    Calls Qt's 'QSize QDial::sizeHint() const'.

    Qt's own words: https://doc.qt.io/qt-6/qdial.html#sizeHint

    Returns
    -------

    QSize
      A new cute QSize around the copy Qt gave back. Python owns it.
    """
    #  QSize QDial::sizeHint() const
    ritual = 'ritual_ZNK5QDial8sizeHintEv'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZNK5QDial8sizeHintEv'
    address = self.uglySide.call(ritual)
    from ..QtCore import QSize
    return QSize._cuteOwning(address)

  def minimumSizeHint(self) -> QSize:
    """
    Calls Qt's 'QSize QDial::minimumSizeHint() const'.

    Qt's own words: https://doc.qt.io/qt-6/qdial.html#minimumSizeHint

    Returns
    -------

    QSize
      A new cute QSize around the copy Qt gave back. Python owns it.
    """
    #  QSize QDial::minimumSizeHint() const
    ritual = 'ritual_ZNK5QDial15minimumSizeHintEv'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZNK5QDial15minimumSizeHintEv'
    address = self.uglySide.call(ritual)
    from ..QtCore import QSize
    return QSize._cuteOwning(address)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload(float)
  def setNotchTarget(self, target: float) -> None:
    """
    Calls Qt's 'void QDial::setNotchTarget(double target)'.

    Qt's own words: https://doc.qt.io/qt-6/qdial.html#setNotchTarget

    Parameters
    ----------

    target : float
      Passed on as it is.
    """
    #  void QDial::setNotchTarget(double target)
    self.uglySide.call('ritual_ZN5QDial14setNotchTargetEd', target)

  @overload(bool)
  def setNotchesVisible(self, visible: bool) -> None:
    """
    Calls Qt's 'void QDial::setNotchesVisible(bool visible)'.

    Qt's own words: https://doc.qt.io/qt-6/qdial.html#setNotchesVisible

    Parameters
    ----------

    visible : bool
      Passed on as it is.
    """
    #  void QDial::setNotchesVisible(bool visible)
    self.uglySide.call('ritual_ZN5QDial17setNotchesVisibleEb', visible)

  @overload(bool)
  def setWrapping(self, on: bool) -> None:
    """
    Calls Qt's 'void QDial::setWrapping(bool on)'.

    Qt's own words: https://doc.qt.io/qt-6/qdial.html#setWrapping

    Parameters
    ----------

    on : bool
      Passed on as it is.
    """
    #  void QDial::setWrapping(bool on)
    self.uglySide.call('ritual_ZN5QDial11setWrappingEb', on)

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
    Notes what was given, for Qt's 'QDial::QDial(QWidget *parent)', which is
    called at the first use.

    Qt's own words: https://doc.qt.io/qt-6/qdial.html#QDial

    Parameters
    ----------

    parent : Optional[QWidget]
      Passed on as the address of its C++ object. None is passed on as no
      object. May be left out, as in Qt: it is then None.
    """
    #  QDial::QDial(QWidget *parent)
    self._noteCreation(QDial, lambda: Rituals.callFrom(
        'QtWidgets', 'ritual_ZN5QDialC1EP7QWidget', self._addressOf(parent),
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

  @overload(QEvent)
  @overload(NoneType)
  def event(self, e: Optional[QEvent]) -> bool:
    """
    Calls Qt's 'bool QDial::event(QEvent *e)'.

    Qt's own words: https://doc.qt.io/qt-6/qdial.html#event

    Parameters
    ----------

    e : Optional[QEvent]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  bool QDial::event(QEvent *e)
    ritual = 'ritual_ZN5QDial5eventEP6QEvent'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZN5QDial5eventEP6QEvent'
    return self.uglySide.call(ritual, self._addressOf(e))

  @overload(QResizeEvent)
  @overload(NoneType)
  def resizeEvent(self, re: Optional[QResizeEvent]) -> None:
    """
    Calls Qt's 'void QDial::resizeEvent(QResizeEvent *re)'.

    Qt's own words: https://doc.qt.io/qt-6/qdial.html#resizeEvent

    Parameters
    ----------

    re : Optional[QResizeEvent]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QDial::resizeEvent(QResizeEvent *re)
    ritual = 'ritual_ZN5QDial11resizeEventEP12QResizeEvent'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZN5QDial11resizeEventEP12QResizeEvent'
    self.uglySide.call(ritual, self._addressOf(re))

  @overload(QPaintEvent)
  @overload(NoneType)
  def paintEvent(self, pe: Optional[QPaintEvent]) -> None:
    """
    Calls Qt's 'void QDial::paintEvent(QPaintEvent *pe)'.

    Qt's own words: https://doc.qt.io/qt-6/qdial.html#paintEvent

    Parameters
    ----------

    pe : Optional[QPaintEvent]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QDial::paintEvent(QPaintEvent *pe)
    ritual = 'ritual_ZN5QDial10paintEventEP11QPaintEvent'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZN5QDial10paintEventEP11QPaintEvent'
    self.uglySide.call(ritual, self._addressOf(pe))

  @overload(QMouseEvent)
  @overload(NoneType)
  def mousePressEvent(self, me: Optional[QMouseEvent]) -> None:
    """
    Calls Qt's 'void QDial::mousePressEvent(QMouseEvent *me)'.

    Qt's own words: https://doc.qt.io/qt-6/qdial.html#mousePressEvent

    Parameters
    ----------

    me : Optional[QMouseEvent]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QDial::mousePressEvent(QMouseEvent *me)
    ritual = 'ritual_ZN5QDial15mousePressEventEP11QMouseEvent'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZN5QDial15mousePressEventEP11QMouseEvent'
    self.uglySide.call(ritual, self._addressOf(me))

  @overload(QMouseEvent)
  @overload(NoneType)
  def mouseReleaseEvent(self, me: Optional[QMouseEvent]) -> None:
    """
    Calls Qt's 'void QDial::mouseReleaseEvent(QMouseEvent *me)'.

    Qt's own words: https://doc.qt.io/qt-6/qdial.html#mouseReleaseEvent

    Parameters
    ----------

    me : Optional[QMouseEvent]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QDial::mouseReleaseEvent(QMouseEvent *me)
    ritual = 'ritual_ZN5QDial17mouseReleaseEventEP11QMouseEvent'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZN5QDial17mouseReleaseEventEP11QMouseEvent'
    self.uglySide.call(ritual, self._addressOf(me))

  @overload(QMouseEvent)
  @overload(NoneType)
  def mouseMoveEvent(self, me: Optional[QMouseEvent]) -> None:
    """
    Calls Qt's 'void QDial::mouseMoveEvent(QMouseEvent *me)'.

    Qt's own words: https://doc.qt.io/qt-6/qdial.html#mouseMoveEvent

    Parameters
    ----------

    me : Optional[QMouseEvent]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QDial::mouseMoveEvent(QMouseEvent *me)
    ritual = 'ritual_ZN5QDial14mouseMoveEventEP11QMouseEvent'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZN5QDial14mouseMoveEventEP11QMouseEvent'
    self.uglySide.call(ritual, self._addressOf(me))

  @overload(QAbstractSlider.SliderChange)
  def sliderChange(self, change: QAbstractSlider.SliderChange) -> None:
    """
    Calls Qt's 'void QDial::sliderChange(SliderChange change)'.

    Qt's own words: https://doc.qt.io/qt-6/qdial.html#sliderChange

    Parameters
    ----------

    change : QAbstractSlider.SliderChange
      Passed on as its number.
    """
    #  void QDial::sliderChange(SliderChange change)
    ritual = (
        'ritual_ZN5QDial12sliderChangeEN15QAbstractSlider12SliderChangeE')
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZN5QDial12sliderChangeEN15QAbstractSlider12SliderChan'
          'geE')
    self.uglySide.call(ritual, change.value)

  @overload(QStyleOptionSlider)
  @overload(NoneType)
  def initStyleOption(self, option: Optional[QStyleOptionSlider]) -> None:
    """
    Calls Qt's 'void QDial::initStyleOption(QStyleOptionSlider *option)
    const'.

    Qt's own words: https://doc.qt.io/qt-6/qdial.html#initStyleOption

    Parameters
    ----------

    option : Optional[QStyleOptionSlider]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QDial::initStyleOption(QStyleOptionSlider *option) const
    ritual = 'ritual_ZNK5QDial15initStyleOptionEP18QStyleOptionSlider'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZNK5QDial15initStyleOptionEP18QStyleOptionSlider'
    self.uglySide.call(ritual, self._addressOf(option))

  def d_func(self) -> Optional[int]:
    """
    Calls Qt's 'QDialPrivate *QDial::d_func()'.

    Qt's own words: https://doc.qt.io/qt-6/qdial.html#d_func

    Returns
    -------

    Optional[int]
      The address Qt gave back, a 'QDialPrivate *', as a number; None when Qt
      gave back no address.
    """
    #  QDialPrivate *QDial::d_func()
    return self.uglySide.call('ritual_ZN5QDial6d_funcEv')
