"""
QProgressBar binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtWidgets/qprogressbar.h, Qt 6.12.0. Changes made here are lost.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.dispatch import overload
from worktoy.keenum import Kee

from ..cute import CuteMixin, CuteNum, WAIT
from ..occult import Rituals
from ..QtCore import Qt
from . import QWidget

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Optional

  from ..QtCore import QEvent, QMetaObject, QSize
  from ..QtGui import QPaintEvent
  from . import QStyleOptionProgressBar
else:
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  QEvent = WAIT['QEvent']
  QPaintEvent = WAIT['QPaintEvent']
  QStyleOptionProgressBar = WAIT['QStyleOptionProgressBar']

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class QProgressBar(QWidget):
  """
  The cute side of Qt's QProgressBar: a plain Python object standing in front
  of one C++ QProgressBar.

  It is built on the cute 'QWidget', as Qt's QProgressBar is built on Qt's
  QWidget, and has everything that class has.

  What exists
  -----------

  Every function of Qt's QProgressBar that has a ritual and that Python can
  call so far, 31 names in all: 'metaObject', 'tr', 'minimum', 'maximum',
  'value', 'text', 'setTextVisible', 'isTextVisible', 'alignment',
  'setAlignment', 'sizeHint', 'minimumSizeHint', 'orientation',
  'setInvertedAppearance', 'invertedAppearance', 'setTextDirection',
  'textDirection', 'setFormat', 'resetFormat', 'format', 'reset', 'setRange',
  'setMinimum', 'setMaximum', 'setValue', 'setOrientation', 'valueChanged',
  'event', 'paintEvent', 'initStyleOption', 'd_func'. It can be made from
  Python, in 1 way; see '__init__'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'void *QProgressBar::qt_metacast(const char *a0)': one of Qt's own
    inner workings.
  - Qt's 'int QProgressBar::qt_metacall(QMetaObject::Call a0, int a1, void
    **a2)': one of Qt's own inner workings.
  - Qt's 'QProgressBar::~QProgressBar()': the destructor: Python never
    removes a C++ QProgressBar.
  - Qt's 'const QProgressBarPrivate *QProgressBar::d_func() const': takes in
    Python what 'QProgressBarPrivate *QProgressBar::d_func()' takes.

  What has no ritual
  ------------------

  4 of the 40 functions Qt declares: 2 not a gap; 2 forbidden.

  What to expect
  --------------

  - The C++ QProgressBar is created at the first use, not by
    'QProgressBar(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++ QProgressBar.
  - Qt tells when it has removed the C++ QProgressBar. Every call on the cute
    object, and every use of it as an argument, then raises 'RuntimeError',
    and nothing reaches C++.
  """

  #  The enums Qt writes inside QProgressBar, each a class in here as in C++,
  #  and the names Qt has for the combinations of its flags enums.

  class Direction(CuteNum):
    """
    The enum 'QProgressBar::Direction' of Qt, with the 2 names Qt gives in
    it.
    """

    TopToBottom = Kee[int](0)
    BottomToTop = Kee[int](1)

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
    Calls Qt's 'QString QProgressBar::tr(const char *s, const char *c, int
    n)'.

    Qt's own words: https://doc.qt.io/qt-6/qprogressbar.html#tr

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
    #  QString QProgressBar::tr(const char *s, const char *c, int n)
    return Rituals.callFrom(
        'QtWidgets', 'ritual_ZN12QProgressBar2trEPKcS1_i',
        CuteMixin._bytesOf(s), CuteMixin._bytesOf(c), n,
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QProgressBar'
  #  The signals Qt declares in QProgressBar, by name; 'MetaCute' makes each
  #  a 'Signal'.
  __qt_signals__ = ('valueChanged',)

  #  A C++ QProgressBar Python makes is of a Cute++ class, in which Python
  #  can take functions over. This ritual hands one over; see
  #  'CuteMixin._takeOver'.
  __take_ritual__ = 'ritual_take_QProgressBar'

  #  The functions Qt calls itself that QProgressBar is the first to declare.
  #  A class of a program built on it can write one anew, and Qt then calls
  #  that. For each name: the key C++ knows the function by, what it gives,
  #  and what it takes.
  __virtual_functions__ = {
      'text': (
          ('_ZNK12QProgressBar4textEv',
           ('address', 'text', ''),
           ()),
      ),
      'initStyleOption': (
          ('_ZNK12QProgressBar15initStyleOptionEP23QStyleOptionProgressBar',
           ('nothing', 'nothing', ''),
           (
               ('address', 'address', 'QtWidgets:QStyleOptionProgressBar'),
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
    Calls Qt's 'const QMetaObject *QProgressBar::metaObject() const'.

    Qt's own words: https://doc.qt.io/qt-6/qprogressbar.html#metaObject

    Returns
    -------

    Optional[QMetaObject]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  const QMetaObject *QProgressBar::metaObject() const
    address = self.uglySide.call('ritual_ZNK12QProgressBar10metaObjectEv')
    from ..QtCore import QMetaObject
    return QMetaObject._cuteAt(address)

  def minimum(self) -> int:
    """
    Calls Qt's 'int QProgressBar::minimum() const'.

    Qt's own words: https://doc.qt.io/qt-6/qprogressbar.html#minimum
    """
    #  int QProgressBar::minimum() const
    return self.uglySide.call('ritual_ZNK12QProgressBar7minimumEv')

  def maximum(self) -> int:
    """
    Calls Qt's 'int QProgressBar::maximum() const'.

    Qt's own words: https://doc.qt.io/qt-6/qprogressbar.html#maximum
    """
    #  int QProgressBar::maximum() const
    return self.uglySide.call('ritual_ZNK12QProgressBar7maximumEv')

  def value(self) -> int:
    """
    Calls Qt's 'int QProgressBar::value() const'.

    Qt's own words: https://doc.qt.io/qt-6/qprogressbar.html#value
    """
    #  int QProgressBar::value() const
    return self.uglySide.call('ritual_ZNK12QProgressBar5valueEv')

  def text(self) -> str:
    """
    Calls Qt's 'QString QProgressBar::text() const'.

    Qt's own words: https://doc.qt.io/qt-6/qprogressbar.html#text

    Returns
    -------

    str
      The text Qt gave back.
    """
    #  QString QProgressBar::text() const
    ritual = 'ritual_ZNK12QProgressBar4textEv'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZNK12QProgressBar4textEv'
    return self.uglySide.call(ritual)

  def isTextVisible(self) -> bool:
    """
    Calls Qt's 'bool QProgressBar::isTextVisible() const'.

    Qt's own words: https://doc.qt.io/qt-6/qprogressbar.html#isTextVisible
    """
    #  bool QProgressBar::isTextVisible() const
    return self.uglySide.call('ritual_ZNK12QProgressBar13isTextVisibleEv')

  def alignment(self) -> Qt.Alignment:
    """
    Calls Qt's 'Qt::Alignment QProgressBar::alignment() const'.

    Qt's own words: https://doc.qt.io/qt-6/qprogressbar.html#alignment

    Returns
    -------

    Qt.Alignment
      The value standing for the combination Qt gave back.
    """
    #  Qt::Alignment QProgressBar::alignment() const
    return Qt.Alignment(self.uglySide.call(
        'ritual_ZNK12QProgressBar9alignmentEv',
    ))

  def sizeHint(self) -> QSize:
    """
    Calls Qt's 'QSize QProgressBar::sizeHint() const'.

    Qt's own words: https://doc.qt.io/qt-6/qprogressbar.html#sizeHint

    Returns
    -------

    QSize
      A new cute QSize around the copy Qt gave back. Python owns it.
    """
    #  QSize QProgressBar::sizeHint() const
    ritual = 'ritual_ZNK12QProgressBar8sizeHintEv'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZNK12QProgressBar8sizeHintEv'
    address = self.uglySide.call(ritual)
    from ..QtCore import QSize
    return QSize._cuteOwning(address)

  def minimumSizeHint(self) -> QSize:
    """
    Calls Qt's 'QSize QProgressBar::minimumSizeHint() const'.

    Qt's own words: https://doc.qt.io/qt-6/qprogressbar.html#minimumSizeHint

    Returns
    -------

    QSize
      A new cute QSize around the copy Qt gave back. Python owns it.
    """
    #  QSize QProgressBar::minimumSizeHint() const
    ritual = 'ritual_ZNK12QProgressBar15minimumSizeHintEv'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZNK12QProgressBar15minimumSizeHintEv'
    address = self.uglySide.call(ritual)
    from ..QtCore import QSize
    return QSize._cuteOwning(address)

  def orientation(self) -> Qt.Orientation:
    """
    Calls Qt's 'Qt::Orientation QProgressBar::orientation() const'.

    Qt's own words: https://doc.qt.io/qt-6/qprogressbar.html#orientation

    Returns
    -------

    Qt.Orientation
      The member standing for the number Qt gave back. For a number Qt gives
      no name it is the member without a name that 'Qt.Orientation(number)'
      gives.
    """
    #  Qt::Orientation QProgressBar::orientation() const
    return Qt.Orientation(self.uglySide.call(
        'ritual_ZNK12QProgressBar11orientationEv',
    ))

  def invertedAppearance(self) -> bool:
    """
    Calls Qt's 'bool QProgressBar::invertedAppearance() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qprogressbar.html#invertedAppearance
    """
    #  bool QProgressBar::invertedAppearance() const
    return self.uglySide.call(
        'ritual_ZNK12QProgressBar18invertedAppearanceEv',
    )

  def textDirection(self) -> Direction:
    """
    Calls Qt's 'QProgressBar::Direction QProgressBar::textDirection() const'.

    Qt's own words: https://doc.qt.io/qt-6/qprogressbar.html#textDirection

    Returns
    -------

    Direction
      The member standing for the number Qt gave back. For a number Qt gives
      no name it is the member without a name that 'Direction(number)' gives.
    """
    #  QProgressBar::Direction QProgressBar::textDirection() const
    return QProgressBar.Direction(self.uglySide.call(
        'ritual_ZNK12QProgressBar13textDirectionEv',
    ))

  def format(self) -> str:
    """
    Calls Qt's 'QString QProgressBar::format() const'.

    Qt's own words: https://doc.qt.io/qt-6/qprogressbar.html#format

    Returns
    -------

    str
      The text Qt gave back.
    """
    #  QString QProgressBar::format() const
    return self.uglySide.call('ritual_ZNK12QProgressBar6formatEv')

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload(bool)
  def setTextVisible(self, visible: bool) -> None:
    """
    Calls Qt's 'void QProgressBar::setTextVisible(bool visible)'.

    Qt's own words: https://doc.qt.io/qt-6/qprogressbar.html#setTextVisible

    Parameters
    ----------

    visible : bool
      Passed on as it is.
    """
    #  void QProgressBar::setTextVisible(bool visible)
    self.uglySide.call('ritual_ZN12QProgressBar14setTextVisibleEb', visible)

  @overload(Qt.Alignment)
  def setAlignment(self, alignment: Qt.Alignment) -> None:
    """
    Calls Qt's 'void QProgressBar::setAlignment(Qt::Alignment alignment)'.

    Qt's own words: https://doc.qt.io/qt-6/qprogressbar.html#setAlignment

    Parameters
    ----------

    alignment : Qt.Alignment
      Passed on as its number.
    """
    #  void QProgressBar::setAlignment(Qt::Alignment alignment)
    self.uglySide.call(
        'ritual_ZN12QProgressBar12setAlignmentE6QFlagsIN2Qt13AlignmentFlagE'
        'E',
        alignment.value,
    )

  @overload(bool)
  def setInvertedAppearance(self, invert: bool) -> None:
    """
    Calls Qt's 'void QProgressBar::setInvertedAppearance(bool invert)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qprogressbar.html#setInvertedAppearance

    Parameters
    ----------

    invert : bool
      Passed on as it is.
    """
    #  void QProgressBar::setInvertedAppearance(bool invert)
    self.uglySide.call(
        'ritual_ZN12QProgressBar21setInvertedAppearanceEb', invert,
    )

  @overload(Direction)
  def setTextDirection(self, textDirection: Direction) -> None:
    """
    Calls Qt's 'void QProgressBar::setTextDirection(QProgressBar::Direction
    textDirection)'.

    Qt's own words: https://doc.qt.io/qt-6/qprogressbar.html#setTextDirection

    Parameters
    ----------

    textDirection : Direction
      Passed on as its number.
    """
    #  void QProgressBar::setTextDirection(QProgressBar::Direction
    #      textDirection)
    self.uglySide.call(
        'ritual_ZN12QProgressBar16setTextDirectionENS_9DirectionE',
        textDirection.value,
    )

  @overload(str)
  def setFormat(self, format: str) -> None:
    """
    Calls Qt's 'void QProgressBar::setFormat(const QString &format)'.

    Qt's own words: https://doc.qt.io/qt-6/qprogressbar.html#setFormat

    Parameters
    ----------

    format : str
      Passed on as it is: a QString is made of it for the call.
    """
    #  void QProgressBar::setFormat(const QString &format)
    self.uglySide.call(
        'ritual_ZN12QProgressBar9setFormatERK7QString', format,
    )

  @overload(int, int)
  def setRange(self, minimum: int, maximum: int) -> None:
    """
    Calls Qt's 'void QProgressBar::setRange(int minimum, int maximum)'.

    Qt's own words: https://doc.qt.io/qt-6/qprogressbar.html#setRange

    Parameters
    ----------

    minimum : int
      Passed on as it is.

    maximum : int
      Passed on as it is.
    """
    #  void QProgressBar::setRange(int minimum, int maximum)
    self.uglySide.call(
        'ritual_ZN12QProgressBar8setRangeEii', minimum, maximum,
    )

  @overload(int)
  def setMinimum(self, minimum: int) -> None:
    """
    Calls Qt's 'void QProgressBar::setMinimum(int minimum)'.

    Qt's own words: https://doc.qt.io/qt-6/qprogressbar.html#setMinimum

    Parameters
    ----------

    minimum : int
      Passed on as it is.
    """
    #  void QProgressBar::setMinimum(int minimum)
    self.uglySide.call('ritual_ZN12QProgressBar10setMinimumEi', minimum)

  @overload(int)
  def setMaximum(self, maximum: int) -> None:
    """
    Calls Qt's 'void QProgressBar::setMaximum(int maximum)'.

    Qt's own words: https://doc.qt.io/qt-6/qprogressbar.html#setMaximum

    Parameters
    ----------

    maximum : int
      Passed on as it is.
    """
    #  void QProgressBar::setMaximum(int maximum)
    self.uglySide.call('ritual_ZN12QProgressBar10setMaximumEi', maximum)

  @overload(int)
  def setValue(self, value: int) -> None:
    """
    Calls Qt's 'void QProgressBar::setValue(int value)'.

    Qt's own words: https://doc.qt.io/qt-6/qprogressbar.html#setValue

    Parameters
    ----------

    value : int
      Passed on as it is.
    """
    #  void QProgressBar::setValue(int value)
    self.uglySide.call('ritual_ZN12QProgressBar8setValueEi', value)

  @overload(Qt.Orientation)
  def setOrientation(self, orientation: Qt.Orientation) -> None:
    """
    Calls Qt's 'void QProgressBar::setOrientation(Qt::Orientation a0)'.

    Qt's own words: https://doc.qt.io/qt-6/qprogressbar.html#setOrientation

    Parameters
    ----------

    orientation : Qt.Orientation
      Passed on as its number.
    """
    #  void QProgressBar::setOrientation(Qt::Orientation a0)
    self.uglySide.call(
        'ritual_ZN12QProgressBar14setOrientationEN2Qt11OrientationE',
        orientation.value,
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
    Notes what was given, for Qt's 'QProgressBar::QProgressBar(QWidget
    *parent)', which is called at the first use.

    Qt's own words: https://doc.qt.io/qt-6/qprogressbar.html#QProgressBar

    Parameters
    ----------

    parent : Optional[QWidget]
      Passed on as the address of its C++ object. None is passed on as no
      object. May be left out, as in Qt: it is then None.
    """
    #  QProgressBar::QProgressBar(QWidget *parent)
    self._noteCreation(QProgressBar, lambda: Rituals.callFrom(
        'QtWidgets', 'ritual_ZN12QProgressBarC1EP7QWidget',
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

  def resetFormat(self) -> None:
    """
    Calls Qt's 'void QProgressBar::resetFormat()'.

    Qt's own words: https://doc.qt.io/qt-6/qprogressbar.html#resetFormat
    """
    #  void QProgressBar::resetFormat()
    self.uglySide.call('ritual_ZN12QProgressBar11resetFormatEv')

  def reset(self) -> None:
    """
    Calls Qt's 'void QProgressBar::reset()'.

    Qt's own words: https://doc.qt.io/qt-6/qprogressbar.html#reset
    """
    #  void QProgressBar::reset()
    self.uglySide.call('ritual_ZN12QProgressBar5resetEv')

  @overload(int)
  def valueChanged(self, value: int) -> None:
    """
    Calls Qt's 'void QProgressBar::valueChanged(int value)'.

    Qt's own words: https://doc.qt.io/qt-6/qprogressbar.html#valueChanged

    Parameters
    ----------

    value : int
      Passed on as it is.
    """
    #  void QProgressBar::valueChanged(int value)
    self.uglySide.call('ritual_ZN12QProgressBar12valueChangedEi', value)

  @overload(QEvent)
  @overload(NoneType)
  def event(self, e: Optional[QEvent]) -> bool:
    """
    Calls Qt's 'bool QProgressBar::event(QEvent *e)'.

    Qt's own words: https://doc.qt.io/qt-6/qprogressbar.html#event

    Parameters
    ----------

    e : Optional[QEvent]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  bool QProgressBar::event(QEvent *e)
    ritual = 'ritual_ZN12QProgressBar5eventEP6QEvent'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZN12QProgressBar5eventEP6QEvent'
    return self.uglySide.call(ritual, self._addressOf(e))

  @overload(QPaintEvent)
  @overload(NoneType)
  def paintEvent(self, a0: Optional[QPaintEvent]) -> None:
    """
    Calls Qt's 'void QProgressBar::paintEvent(QPaintEvent *a0)'.

    Qt's own words: https://doc.qt.io/qt-6/qprogressbar.html#paintEvent

    Parameters
    ----------

    a0 : Optional[QPaintEvent]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QProgressBar::paintEvent(QPaintEvent *a0)
    ritual = 'ritual_ZN12QProgressBar10paintEventEP11QPaintEvent'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZN12QProgressBar10paintEventEP11QPaintEvent'
    self.uglySide.call(ritual, self._addressOf(a0))

  @overload(QStyleOptionProgressBar)
  @overload(NoneType)
  def initStyleOption(
      self,
      option: Optional[QStyleOptionProgressBar],
  ) -> None:
    """
    Calls Qt's 'void QProgressBar::initStyleOption(QStyleOptionProgressBar
    *option) const'.

    Qt's own words: https://doc.qt.io/qt-6/qprogressbar.html#initStyleOption

    Parameters
    ----------

    option : Optional[QStyleOptionProgressBar]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QProgressBar::initStyleOption(QStyleOptionProgressBar *option)
    #      const
    ritual = (
        'ritual_ZNK12QProgressBar15initStyleOptionEP23QStyleOptionProgressB'
        'ar')
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZNK12QProgressBar15initStyleOptionEP23QStyleOptionPro'
          'gressBar')
    self.uglySide.call(ritual, self._addressOf(option))

  def d_func(self) -> Optional[int]:
    """
    Calls Qt's 'QProgressBarPrivate *QProgressBar::d_func()'.

    Qt's own words: https://doc.qt.io/qt-6/qprogressbar.html#d_func

    Returns
    -------

    Optional[int]
      The address Qt gave back, a 'QProgressBarPrivate *', as a number; None
      when Qt gave back no address.
    """
    #  QProgressBarPrivate *QProgressBar::d_func()
    return self.uglySide.call('ritual_ZN12QProgressBar6d_funcEv')
