"""
QScroller binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtWidgets/qscroller.h, Qt 6.12.0. Changes made here are lost.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.keenum import Kee
from worktoy.waitaminute import TypeException

from ..cute import CuteMixin, CuteNum, WAIT
from ..occult import Rituals
from ..QtCore import Qt, QList, QObject

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Optional

  from ..QtCore import QMetaObject, QPointF, QRectF
  from . import QScrollerPrivate, QScrollerProperties
else:
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  QPointF = WAIT['QPointF']
  QRectF = WAIT['QRectF']
  QScrollerProperties = WAIT['QScrollerProperties']

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class QScroller(QObject):
  """
  The cute side of Qt's QScroller: a plain Python object standing in front of
  one C++ QScroller.

  It is built on the cute 'QObject', as Qt's QScroller is built on Qt's
  QObject, and has everything that class has.

  What exists
  -----------

  Every function of Qt's QScroller that has a ritual and that Python can call
  so far, 25 names in all: 'metaObject', 'tr', 'hasScroller', 'scroller',
  'grabGesture', 'grabbedGesture', 'ungrabGesture', 'activeScrollers',
  'target', 'state', 'handleInput', 'stop', 'velocity', 'finalPosition',
  'pixelPerMeter', 'scrollerProperties', 'setSnapPositionsX',
  'setSnapPositionsY', 'setScrollerProperties', 'scrollTo', 'ensureVisible',
  'resendPrepareEvent', 'stateChanged', 'scrollerPropertiesChanged',
  'd_func'. It can be made from Python, in 1 way; see '__init__'. The data
  members of Qt's QScroller that Python can read are attributes, 1 in all:
  'd_ptr'; see the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'void *QScroller::qt_metacast(const char *a0)': one of Qt's own
    inner workings.
  - Qt's 'int QScroller::qt_metacall(QMetaObject::Call a0, int a1, void
    **a2)': one of Qt's own inner workings.
  - Qt's 'const QScroller *QScroller::scroller(const QObject *target)': takes
    in Python what 'QScroller *QScroller::scroller(QObject *target)' takes.
  - Qt's 'QScroller::~QScroller()': the destructor: Python never removes a
    C++ QScroller.
  - Qt's 'const QScrollerPrivate *QScroller::d_func() const': takes in Python
    what 'QScrollerPrivate *QScroller::d_func()' takes.

  What has no ritual
  ------------------

  4 of the 39 functions Qt declares: 2 not a gap; 2 forbidden.

  What to expect
  --------------

  - The C++ QScroller is created at the first use, not by 'QScroller(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++ QScroller.
  - Qt tells when it has removed the C++ QScroller. Every call on the cute
    object, and every use of it as an argument, then raises 'RuntimeError',
    and nothing reaches C++.
  """

  #  The enums Qt writes inside QScroller, each a class in here as in C++,
  #  and the names Qt has for the combinations of its flags enums.

  class Input(CuteNum):
    """The enum 'QScroller::Input' of Qt, with the 3 names Qt gives in it."""

    InputPress = Kee[int](1)
    InputMove = Kee[int](2)
    InputRelease = Kee[int](3)

  class ScrollerGestureType(CuteNum):
    """
    The enum 'QScroller::ScrollerGestureType' of Qt, with the 4 names Qt
    gives in it.
    """

    TouchGesture = Kee[int](0)
    LeftMouseButtonGesture = Kee[int](1)
    RightMouseButtonGesture = Kee[int](2)
    MiddleMouseButtonGesture = Kee[int](3)

  class State(CuteNum):
    """The enum 'QScroller::State' of Qt, with the 4 names Qt gives in it."""

    Inactive = Kee[int](0)
    Pressed = Kee[int](1)
    Dragging = Kee[int](2)
    Scrolling = Kee[int](3)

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
    Calls Qt's 'QString QScroller::tr(const char *s, const char *c, int n)'.

    Qt's own words: https://doc.qt.io/qt-6/qscroller.html#tr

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
    #  QString QScroller::tr(const char *s, const char *c, int n)
    return Rituals.callFrom(
        'QtWidgets', 'ritual_ZN9QScroller2trEPKcS1_i',
        CuteMixin._bytesOf(s), CuteMixin._bytesOf(c), n,
    )

  @staticmethod
  @overload(QObject)
  @overload(NoneType)
  def hasScroller(target: Optional[QObject]) -> bool:
    """
    Calls Qt's 'bool QScroller::hasScroller(QObject *target)'.

    Qt's own words: https://doc.qt.io/qt-6/qscroller.html#hasScroller

    Parameters
    ----------

    target : Optional[QObject]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  bool QScroller::hasScroller(QObject *target)
    return Rituals.callFrom(
        'QtWidgets', 'ritual_ZN9QScroller11hasScrollerEP7QObject',
        CuteMixin._addressOf(target, 'QObject'),
    )

  @staticmethod
  @overload(QObject)
  @overload(NoneType)
  def scroller(target: Optional[QObject]) -> Optional[QScroller]:
    """
    Calls Qt's 'QScroller *QScroller::scroller(QObject *target)'.

    Qt's own words: https://doc.qt.io/qt-6/qscroller.html#scroller

    Parameters
    ----------

    target : Optional[QObject]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    Returns
    -------

    Optional[QScroller]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QScroller *QScroller::scroller(QObject *target)
    address = Rituals.callFrom(
        'QtWidgets', 'ritual_ZN9QScroller8scrollerEP7QObject',
        CuteMixin._addressOf(target, 'QObject'),
    )
    return QScroller._cuteAt(address)

  @staticmethod
  @overload(QObject)
  @overload(NoneType)
  @overload(QObject, ScrollerGestureType)
  @overload(NoneType, ScrollerGestureType)
  def grabGesture(
      target: Optional[QObject],
      gestureType: ScrollerGestureType = ScrollerGestureType.TouchGesture,
  ) -> Qt.GestureType:
    """
    Calls Qt's 'Qt::GestureType QScroller::grabGesture(QObject *target,
    ScrollerGestureType gestureType)'.

    Qt's own words: https://doc.qt.io/qt-6/qscroller.html#grabGesture

    Parameters
    ----------

    target : Optional[QObject]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    gestureType : ScrollerGestureType
      Passed on as its number. May be left out, as in Qt: it is then
      ScrollerGestureType.TouchGesture.

    Returns
    -------

    Qt.GestureType
      The member standing for the number Qt gave back. For a number Qt gives
      no name it is the member without a name that 'Qt.GestureType(number)'
      gives.
    """
    #  Qt::GestureType QScroller::grabGesture(QObject *target,
    #      ScrollerGestureType gestureType)
    return Qt.GestureType(Rituals.callFrom(
        'QtWidgets',
        'ritual_ZN9QScroller11grabGestureEP7QObjectNS_19ScrollerGestureType'
        'E',
        CuteMixin._addressOf(target, 'QObject'), gestureType.value,
    ))

  @staticmethod
  @overload(QObject)
  @overload(NoneType)
  def grabbedGesture(target: Optional[QObject]) -> Qt.GestureType:
    """
    Calls Qt's 'Qt::GestureType QScroller::grabbedGesture(QObject *target)'.

    Qt's own words: https://doc.qt.io/qt-6/qscroller.html#grabbedGesture

    Parameters
    ----------

    target : Optional[QObject]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    Returns
    -------

    Qt.GestureType
      The member standing for the number Qt gave back. For a number Qt gives
      no name it is the member without a name that 'Qt.GestureType(number)'
      gives.
    """
    #  Qt::GestureType QScroller::grabbedGesture(QObject *target)
    return Qt.GestureType(Rituals.callFrom(
        'QtWidgets', 'ritual_ZN9QScroller14grabbedGestureEP7QObject',
        CuteMixin._addressOf(target, 'QObject'),
    ))

  @staticmethod
  @overload(QObject)
  @overload(NoneType)
  def ungrabGesture(target: Optional[QObject]) -> None:
    """
    Calls Qt's 'void QScroller::ungrabGesture(QObject *target)'.

    Qt's own words: https://doc.qt.io/qt-6/qscroller.html#ungrabGesture

    Parameters
    ----------

    target : Optional[QObject]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QScroller::ungrabGesture(QObject *target)
    Rituals.callFrom(
        'QtWidgets', 'ritual_ZN9QScroller13ungrabGestureEP7QObject',
        CuteMixin._addressOf(target, 'QObject'),
    )

  @staticmethod
  def activeScrollers() -> QList[QScroller]:
    """
    Calls Qt's 'QList<QScroller *> QScroller::activeScrollers()'.

    Qt's own words: https://doc.qt.io/qt-6/qscroller.html#activeScrollers

    Returns
    -------

    QList[QScroller]
      A new cute list around the copy Qt gave back. Python owns it.
    """
    #  QList<QScroller *> QScroller::activeScrollers()
    address = Rituals.callFrom(
        'QtWidgets', 'ritual_ZN9QScroller15activeScrollersEv',
    )
    return QList[QScroller]._cuteOwning(address)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QScroller'
  #  The signals Qt declares in QScroller, by name; 'MetaCute' makes each a
  #  'Signal'.
  __qt_signals__ = ('stateChanged', 'scrollerPropertiesChanged')

  #  What C++ makes a QScroller of, unasked, where a QScroller is taken: the
  #  one argument of each constructor Qt does not declare 'explicit'. A call
  #  given one of these where a QScroller is taken makes one of it; see
  #  'CuteSpace'.
  __implicit_from__ = ('QObject',)

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QScroller, each read and written by rituals of
  #  its own. A member that is a value of a class is read in place: what
  #  reading it gives stands for the member itself, so a change made through
  #  it changes this object, as in C++. One that cannot be changed has no
  #  function writing it, and writing it is refused.
  d_ptr = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @d_ptr.GET
  def _getD_ptr(self) -> Optional[QScrollerPrivate]:
    """
    Reads Qt's data member 'QScrollerPrivate * QScroller::d_ptr'.
    """
    #  reads the data member QScrollerPrivate * QScroller::d_ptr
    address = self.uglySide.call('ritual_get_9QScroller5d_ptr')
    from . import QScrollerPrivate
    return QScrollerPrivate._cuteAt(address)

  def metaObject(self) -> Optional[QMetaObject]:
    """
    Calls Qt's 'const QMetaObject *QScroller::metaObject() const'.

    Qt's own words: https://doc.qt.io/qt-6/qscroller.html#metaObject

    Returns
    -------

    Optional[QMetaObject]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  const QMetaObject *QScroller::metaObject() const
    address = self.uglySide.call('ritual_ZNK9QScroller10metaObjectEv')
    from ..QtCore import QMetaObject
    return QMetaObject._cuteAt(address)

  def target(self) -> Optional[QObject]:
    """
    Calls Qt's 'QObject *QScroller::target() const'.

    Qt's own words: https://doc.qt.io/qt-6/qscroller.html#target

    Returns
    -------

    Optional[QObject]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QObject *QScroller::target() const
    address = self.uglySide.call('ritual_ZNK9QScroller6targetEv')
    return QObject._cuteAt(address)

  def state(self) -> State:
    """
    Calls Qt's 'State QScroller::state() const'.

    Qt's own words: https://doc.qt.io/qt-6/qscroller.html#state

    Returns
    -------

    State
      The member standing for the number Qt gave back. For a number Qt gives
      no name it is the member without a name that 'State(number)' gives.
    """
    #  State QScroller::state() const
    return QScroller.State(self.uglySide.call(
        'ritual_ZNK9QScroller5stateEv',
    ))

  def velocity(self) -> QPointF:
    """
    Calls Qt's 'QPointF QScroller::velocity() const'.

    Qt's own words: https://doc.qt.io/qt-6/qscroller.html#velocity

    Returns
    -------

    QPointF
      A new cute QPointF around the copy Qt gave back. Python owns it.
    """
    #  QPointF QScroller::velocity() const
    address = self.uglySide.call('ritual_ZNK9QScroller8velocityEv')
    from ..QtCore import QPointF
    return QPointF._cuteOwning(address)

  def finalPosition(self) -> QPointF:
    """
    Calls Qt's 'QPointF QScroller::finalPosition() const'.

    Qt's own words: https://doc.qt.io/qt-6/qscroller.html#finalPosition

    Returns
    -------

    QPointF
      A new cute QPointF around the copy Qt gave back. Python owns it.
    """
    #  QPointF QScroller::finalPosition() const
    address = self.uglySide.call('ritual_ZNK9QScroller13finalPositionEv')
    from ..QtCore import QPointF
    return QPointF._cuteOwning(address)

  def pixelPerMeter(self) -> QPointF:
    """
    Calls Qt's 'QPointF QScroller::pixelPerMeter() const'.

    Qt's own words: https://doc.qt.io/qt-6/qscroller.html#pixelPerMeter

    Returns
    -------

    QPointF
      A new cute QPointF around the copy Qt gave back. Python owns it.
    """
    #  QPointF QScroller::pixelPerMeter() const
    address = self.uglySide.call('ritual_ZNK9QScroller13pixelPerMeterEv')
    from ..QtCore import QPointF
    return QPointF._cuteOwning(address)

  def scrollerProperties(self) -> QScrollerProperties:
    """
    Calls Qt's 'QScrollerProperties QScroller::scrollerProperties() const'.

    Qt's own words: https://doc.qt.io/qt-6/qscroller.html#scrollerProperties

    Returns
    -------

    QScrollerProperties
      A new cute QScrollerProperties around the copy Qt gave back. Python
      owns it.
    """
    #  QScrollerProperties QScroller::scrollerProperties() const
    address = self.uglySide.call(
        'ritual_ZNK9QScroller18scrollerPropertiesEv',
    )
    from . import QScrollerProperties
    return QScrollerProperties._cuteOwning(address)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @d_ptr.SET
  def _setD_ptr(self, value: QScrollerPrivate) -> None:
    """
    Writes Qt's data member 'QScrollerPrivate * QScroller::d_ptr'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    from . import QScrollerPrivate
    if not isinstance(value, (QScrollerPrivate, NoneType)):
      raise TypeException('d_ptr', value, QScrollerPrivate, NoneType)
    #  writes the data member QScrollerPrivate * QScroller::d_ptr
    self.uglySide.call('ritual_set_9QScroller5d_ptr', self._addressOf(value))

  @overload(QList[float])
  def setSnapPositionsX(self, positions: QList[float]) -> None:
    """
    Calls Qt's 'void QScroller::setSnapPositionsX(const QList<qreal>
    &positions)'.

    Qt's own words: https://doc.qt.io/qt-6/qscroller.html#setSnapPositionsX

    Parameters
    ----------

    positions : QList[float]
      Passed on as a list of Qt: Qt reads the C++ list, which stays Python's
      own. A list or tuple of Python is made into one first, and refused when
      an element does not fit.
    """
    #  void QScroller::setSnapPositionsX(const QList<qreal> &positions)
    self.uglySide.call(
        'ritual_ZN9QScroller17setSnapPositionsXERK5QListIdE',
        self._valueOf(positions),
    )

  @overload(float, float)
  def setSnapPositionsX(self, first: float, interval: float) -> None:
    """
    Calls Qt's 'void QScroller::setSnapPositionsX(qreal first, qreal
    interval)'.

    Qt's own words: https://doc.qt.io/qt-6/qscroller.html#setSnapPositionsX

    Parameters
    ----------

    first : float
      Passed on as it is.

    interval : float
      Passed on as it is.
    """
    #  void QScroller::setSnapPositionsX(qreal first, qreal interval)
    self.uglySide.call(
        'ritual_ZN9QScroller17setSnapPositionsXEdd', first, interval,
    )

  @overload(QList[float])
  def setSnapPositionsY(self, positions: QList[float]) -> None:
    """
    Calls Qt's 'void QScroller::setSnapPositionsY(const QList<qreal>
    &positions)'.

    Qt's own words: https://doc.qt.io/qt-6/qscroller.html#setSnapPositionsY

    Parameters
    ----------

    positions : QList[float]
      Passed on as a list of Qt: Qt reads the C++ list, which stays Python's
      own. A list or tuple of Python is made into one first, and refused when
      an element does not fit.
    """
    #  void QScroller::setSnapPositionsY(const QList<qreal> &positions)
    self.uglySide.call(
        'ritual_ZN9QScroller17setSnapPositionsYERK5QListIdE',
        self._valueOf(positions),
    )

  @overload(float, float)
  def setSnapPositionsY(self, first: float, interval: float) -> None:
    """
    Calls Qt's 'void QScroller::setSnapPositionsY(qreal first, qreal
    interval)'.

    Qt's own words: https://doc.qt.io/qt-6/qscroller.html#setSnapPositionsY

    Parameters
    ----------

    first : float
      Passed on as it is.

    interval : float
      Passed on as it is.
    """
    #  void QScroller::setSnapPositionsY(qreal first, qreal interval)
    self.uglySide.call(
        'ritual_ZN9QScroller17setSnapPositionsYEdd', first, interval,
    )

  @overload(QScrollerProperties)
  def setScrollerProperties(self, prop: QScrollerProperties) -> None:
    """
    Calls Qt's 'void QScroller::setScrollerProperties(const
    QScrollerProperties &prop)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qscroller.html#setScrollerProperties

    Parameters
    ----------

    prop : QScrollerProperties
      Passed on as a value: Qt reads the C++ QScrollerProperties, which stays
      Python's own.
    """
    #  void QScroller::setScrollerProperties(const QScrollerProperties &prop)
    self.uglySide.call(
        'ritual_ZN9QScroller21setScrollerPropertiesERK19QScrollerProperties',
        self._valueOf(prop),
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

  @overload(QObject)
  @overload(NoneType)
  def __init__(self, target: Optional[QObject]) -> None:
    """
    Notes what was given, for Qt's 'QScroller::QScroller(QObject *target)',
    which is called at the first use.

    Qt's own words: https://doc.qt.io/qt-6/qscroller.html#QScroller

    Parameters
    ----------

    target : Optional[QObject]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  QScroller::QScroller(QObject *target)
    self._noteCreation(QScroller, lambda: Rituals.callFrom(
        'QtWidgets', 'ritual_ZN9QScrollerC1EP7QObject',
        self._addressOf(target, 'QObject'),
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

  @overload(Input, QPointF)
  @overload(Input, QPointF, int)
  def handleInput(
      self,
      input: Input,
      position: QPointF,
      timestamp: int = 0,
  ) -> bool:
    """
    Calls Qt's 'bool QScroller::handleInput(Input input, const QPointF
    &position, qint64 timestamp)'.

    Qt's own words: https://doc.qt.io/qt-6/qscroller.html#handleInput

    Parameters
    ----------

    input : Input
      Passed on as its number.

    position : QPointF
      Passed on as a value: Qt reads the C++ QPointF, which stays Python's
      own.

    timestamp : int
      Passed on as it is. May be left out, as in Qt: it is then 0.
    """
    #  bool QScroller::handleInput(Input input, const QPointF &position,
    #      qint64 timestamp)
    return self.uglySide.call(
        'ritual_ZN9QScroller11handleInputENS_5InputERK7QPointFx',
        input.value, self._valueOf(position, 'QPointF'), timestamp,
    )

  def stop(self) -> None:
    """
    Calls Qt's 'void QScroller::stop()'.

    Qt's own words: https://doc.qt.io/qt-6/qscroller.html#stop
    """
    #  void QScroller::stop()
    self.uglySide.call('ritual_ZN9QScroller4stopEv')

  @overload(QPointF)
  def scrollTo(self, pos: QPointF) -> None:
    """
    Calls Qt's 'void QScroller::scrollTo(const QPointF &pos)'.

    Qt's own words: https://doc.qt.io/qt-6/qscroller.html#scrollTo

    Parameters
    ----------

    pos : QPointF
      Passed on as a value: Qt reads the C++ QPointF, which stays Python's
      own.
    """
    #  void QScroller::scrollTo(const QPointF &pos)
    self.uglySide.call(
        'ritual_ZN9QScroller8scrollToERK7QPointF',
        self._valueOf(pos, 'QPointF'),
    )

  @overload(QPointF, int)
  def scrollTo(self, pos: QPointF, scrollTime: int) -> None:
    """
    Calls Qt's 'void QScroller::scrollTo(const QPointF &pos, int
    scrollTime)'.

    Qt's own words: https://doc.qt.io/qt-6/qscroller.html#scrollTo

    Parameters
    ----------

    pos : QPointF
      Passed on as a value: Qt reads the C++ QPointF, which stays Python's
      own.

    scrollTime : int
      Passed on as it is.
    """
    #  void QScroller::scrollTo(const QPointF &pos, int scrollTime)
    self.uglySide.call(
        'ritual_ZN9QScroller8scrollToERK7QPointFi',
        self._valueOf(pos, 'QPointF'), scrollTime,
    )

  @overload(QRectF, float, float)
  def ensureVisible(
      self,
      rect: QRectF,
      xmargin: float,
      ymargin: float,
  ) -> None:
    """
    Calls Qt's 'void QScroller::ensureVisible(const QRectF &rect, qreal
    xmargin, qreal ymargin)'.

    Qt's own words: https://doc.qt.io/qt-6/qscroller.html#ensureVisible

    Parameters
    ----------

    rect : QRectF
      Passed on as a value: Qt reads the C++ QRectF, which stays Python's
      own.

    xmargin : float
      Passed on as it is.

    ymargin : float
      Passed on as it is.
    """
    #  void QScroller::ensureVisible(const QRectF &rect, qreal xmargin, qreal
    #      ymargin)
    self.uglySide.call(
        'ritual_ZN9QScroller13ensureVisibleERK6QRectFdd',
        self._valueOf(rect), xmargin, ymargin,
    )

  @overload(QRectF, float, float, int)
  def ensureVisible(
      self,
      rect: QRectF,
      xmargin: float,
      ymargin: float,
      scrollTime: int,
  ) -> None:
    """
    Calls Qt's 'void QScroller::ensureVisible(const QRectF &rect, qreal
    xmargin, qreal ymargin, int scrollTime)'.

    Qt's own words: https://doc.qt.io/qt-6/qscroller.html#ensureVisible

    Parameters
    ----------

    rect : QRectF
      Passed on as a value: Qt reads the C++ QRectF, which stays Python's
      own.

    xmargin : float
      Passed on as it is.

    ymargin : float
      Passed on as it is.

    scrollTime : int
      Passed on as it is.
    """
    #  void QScroller::ensureVisible(const QRectF &rect, qreal xmargin, qreal
    #      ymargin, int scrollTime)
    self.uglySide.call(
        'ritual_ZN9QScroller13ensureVisibleERK6QRectFddi',
        self._valueOf(rect), xmargin, ymargin, scrollTime,
    )

  def resendPrepareEvent(self) -> None:
    """
    Calls Qt's 'void QScroller::resendPrepareEvent()'.

    Qt's own words: https://doc.qt.io/qt-6/qscroller.html#resendPrepareEvent
    """
    #  void QScroller::resendPrepareEvent()
    self.uglySide.call('ritual_ZN9QScroller18resendPrepareEventEv')

  @overload(State)
  def stateChanged(self, newstate: State) -> None:
    """
    Calls Qt's 'void QScroller::stateChanged(QScroller::State newstate)'.

    Qt's own words: https://doc.qt.io/qt-6/qscroller.html#stateChanged

    Parameters
    ----------

    newstate : State
      Passed on as its number.
    """
    #  void QScroller::stateChanged(QScroller::State newstate)
    self.uglySide.call(
        'ritual_ZN9QScroller12stateChangedENS_5StateE', newstate.value,
    )

  @overload(QScrollerProperties)
  def scrollerPropertiesChanged(self, a0: QScrollerProperties) -> None:
    """
    Calls Qt's 'void QScroller::scrollerPropertiesChanged(const
    QScrollerProperties &a0)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qscroller.html#scrollerPropertiesChanged

    Parameters
    ----------

    a0 : QScrollerProperties
      Passed on as a value: Qt reads the C++ QScrollerProperties, which stays
      Python's own.
    """
    #  void QScroller::scrollerPropertiesChanged(const QScrollerProperties
    #      &a0)
    self.uglySide.call(
        'ritual_ZN9QScroller25scrollerPropertiesChangedERK19QScrollerProper'
        'ties',
        self._valueOf(a0),
    )

  def d_func(self) -> Optional[QScrollerPrivate]:
    """
    Calls Qt's 'QScrollerPrivate *QScroller::d_func()'.

    Qt's own words: https://doc.qt.io/qt-6/qscroller.html#d_func

    Returns
    -------

    Optional[QScrollerPrivate]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QScrollerPrivate *QScroller::d_func()
    address = self.uglySide.call('ritual_ZN9QScroller6d_funcEv')
    from . import QScrollerPrivate
    return QScrollerPrivate._cuteAt(address)


#  Qt's 'QList<QScroller *>': the list of QScroller, which 'QList[QScroller]'
#  gives. It is made here, so that there is one as soon as there can be a
#  QScroller.
QList.createSpecialization(
    QScroller, 'address',
    make='ritual_list_make_QScroller_ptr',
    add='ritual_list_add_QScroller_ptr',
    size='ritual_list_size_QScroller_ptr',
    at='ritual_list_at_QScroller_ptr',
    drop='ritual_list_drop_QScroller_ptr',
)
