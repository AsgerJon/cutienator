"""
QParallelAnimationGroup binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtCore/qparallelanimationgroup.h, Qt 6.12.0. Changes made here are lost.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.dispatch import overload

from ..cute import CuteMixin, WAIT
from ..occult import Rituals
from . import QAbstractAnimation, QAnimationGroup, QObject

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Optional

  from . import QEvent, QMetaObject, QParallelAnimationGroupPrivate
else:
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  QEvent = WAIT['QEvent']
  QParallelAnimationGroupPrivate = WAIT['QParallelAnimationGroupPrivate']

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class QParallelAnimationGroup(QAnimationGroup):
  """
  The cute side of Qt's QParallelAnimationGroup: a plain Python object
  standing in front of one C++ QParallelAnimationGroup.

  It is built on the cute 'QAnimationGroup', as Qt's QParallelAnimationGroup
  is built on Qt's QAnimationGroup, and has everything that class has.

  What exists
  -----------

  Every function of Qt's QParallelAnimationGroup that has a ritual and that
  Python can call so far, 8 names in all: 'metaObject', 'tr', 'duration',
  'event', 'updateCurrentTime', 'updateState', 'updateDirection', 'd_func'.
  It can be made from Python, in 2 ways; see '__init__'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'void *QParallelAnimationGroup::qt_metacast(const char *a0)': one of
    Qt's own inner workings.
  - Qt's 'int QParallelAnimationGroup::qt_metacall(QMetaObject::Call a0, int
    a1, void **a2)': one of Qt's own inner workings.
  - Qt's 'QParallelAnimationGroup::~QParallelAnimationGroup()': the
    destructor: Python never removes a C++ QParallelAnimationGroup.
  - Qt's 'const QParallelAnimationGroupPrivate
    *QParallelAnimationGroup::d_func() const': takes in Python what
    'QParallelAnimationGroupPrivate *QParallelAnimationGroup::d_func()'
    takes.

  What has no ritual
  ------------------

  4 of the 18 functions Qt declares: 2 not a gap; 2 forbidden.

  What to expect
  --------------

  - The C++ QParallelAnimationGroup is created at the first use, not by
    'QParallelAnimationGroup(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++ QParallelAnimationGroup.
  - Qt tells when it has removed the C++ QParallelAnimationGroup. Every call
    on the cute object, and every use of it as an argument, then raises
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
    Calls Qt's 'QString QParallelAnimationGroup::tr(const char *s, const char
    *c, int n)'.

    Qt's own words: https://doc.qt.io/qt-6/qparallelanimationgroup.html#tr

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
    #  QString QParallelAnimationGroup::tr(const char *s, const char *c, int
    #      n)
    return Rituals.callFrom(
        'QtCore', 'ritual_ZN23QParallelAnimationGroup2trEPKcS1_i',
        CuteMixin._bytesOf(s), CuteMixin._bytesOf(c), n,
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QParallelAnimationGroup'

  #  What C++ makes a QParallelAnimationGroup of, unasked, where a
  #  QParallelAnimationGroup is taken: the one argument of each constructor
  #  Qt does not declare 'explicit'. A call given one of these where a
  #  QParallelAnimationGroup is taken makes one of it; see 'CuteSpace'.
  __implicit_from__ = ('QObject',)

  #  A C++ QParallelAnimationGroup Python makes is of a Cute++ class, in
  #  which Python can take functions over. This ritual hands one over; see
  #  'CuteMixin._takeOver'.
  __take_ritual__ = 'ritual_take_QParallelAnimationGroup'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def metaObject(self) -> Optional[QMetaObject]:
    """
    Calls Qt's 'const QMetaObject *QParallelAnimationGroup::metaObject()
    const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qparallelanimationgroup.html#metaObject

    Returns
    -------

    Optional[QMetaObject]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  const QMetaObject *QParallelAnimationGroup::metaObject() const
    address = self.uglySide.call(
        'ritual_ZNK23QParallelAnimationGroup10metaObjectEv',
    )
    from . import QMetaObject
    return QMetaObject._cuteAt(address)

  def duration(self) -> int:
    """
    Calls Qt's 'int QParallelAnimationGroup::duration() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qparallelanimationgroup.html#duration
    """
    #  int QParallelAnimationGroup::duration() const
    ritual = 'ritual_ZNK23QParallelAnimationGroup8durationEv'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZNK23QParallelAnimationGroup8durationEv'
    return self.uglySide.call(ritual)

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
  @overload(QObject)
  @overload(NoneType)
  def __init__(self, parent: Optional[QObject] = None) -> None:
    """
    Notes what was given, for Qt's
    'QParallelAnimationGroup::QParallelAnimationGroup(QObject *parent)',
    which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qparallelanimationgroup.html

    Parameters
    ----------

    parent : Optional[QObject]
      Passed on as the address of its C++ object. None is passed on as no
      object. May be left out, as in Qt: it is then None.
    """
    #  QParallelAnimationGroup::QParallelAnimationGroup(QObject *parent)
    self._noteCreation(QParallelAnimationGroup, lambda: Rituals.callFrom(
        'QtCore', 'ritual_ZN23QParallelAnimationGroupC1EP7QObject',
        self._addressOf(parent, 'QObject'),
    ))

  @overload(QParallelAnimationGroupPrivate, QObject)
  @overload(QParallelAnimationGroupPrivate, NoneType)
  def __init__(
      self,
      dd: QParallelAnimationGroupPrivate,
      parent: Optional[QObject],
  ) -> None:
    """
    Notes what was given, for Qt's
    'QParallelAnimationGroup::QParallelAnimationGroup(
    QParallelAnimationGroupPrivate &dd, QObject *parent)', which is called at
    the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qparallelanimationgroup.html

    Parameters
    ----------

    dd : QParallelAnimationGroupPrivate
      Passed on as the address of its C++ object, which Qt reads and may
      change: the change is seen in the object.

    parent : Optional[QObject]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  QParallelAnimationGroup::QParallelAnimationGroup(
    #      QParallelAnimationGroupPrivate &dd, QObject *parent)
    self._noteCreation(QParallelAnimationGroup, lambda: Rituals.callFrom(
        'QtCore',
        'ritual_ZN23QParallelAnimationGroupC1ER30QParallelAnimationGroupPri'
        'vateP7QObject',
        self._addressOf(dd), self._addressOf(parent, 'QObject'),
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
  def event(self, event: Optional[QEvent]) -> bool:
    """
    Calls Qt's 'bool QParallelAnimationGroup::event(QEvent *event)'.

    Qt's own words: https://doc.qt.io/qt-6/qparallelanimationgroup.html#event

    Parameters
    ----------

    event : Optional[QEvent]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  bool QParallelAnimationGroup::event(QEvent *event)
    ritual = 'ritual_ZN23QParallelAnimationGroup5eventEP6QEvent'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZN23QParallelAnimationGroup5eventEP6QEvent'
    return self.uglySide.call(ritual, self._addressOf(event))

  @overload(int)
  def updateCurrentTime(self, currentTime: int) -> None:
    """
    Calls Qt's 'void QParallelAnimationGroup::updateCurrentTime(int
    currentTime)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qparallelanimationgroup.html#updateCurrentTime

    Parameters
    ----------

    currentTime : int
      Passed on as it is.
    """
    #  void QParallelAnimationGroup::updateCurrentTime(int currentTime)
    ritual = 'ritual_ZN23QParallelAnimationGroup17updateCurrentTimeEi'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZN23QParallelAnimationGroup17updateCurrentTimeEi'
    self.uglySide.call(ritual, currentTime)

  @overload(QAbstractAnimation.State, QAbstractAnimation.State)
  def updateState(
      self,
      newState: QAbstractAnimation.State,
      oldState: QAbstractAnimation.State,
  ) -> None:
    """
    Calls Qt's 'void
    QParallelAnimationGroup::updateState(QAbstractAnimation::State newState,
    QAbstractAnimation::State oldState)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qparallelanimationgroup.html#updateState

    Parameters
    ----------

    newState : QAbstractAnimation.State
      Passed on as its number.

    oldState : QAbstractAnimation.State
      Passed on as its number.
    """
    #  void QParallelAnimationGroup::updateState(QAbstractAnimation::State
    #      newState, QAbstractAnimation::State oldState)
    ritual = (
        'ritual_ZN23QParallelAnimationGroup11updateStateEN18QAbstractAnimat'
        'ion5StateES1_')
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZN23QParallelAnimationGroup11updateStateEN18QAbstract'
          'Animation5StateES1_')
    self.uglySide.call(ritual, newState.value, oldState.value)

  @overload(QAbstractAnimation.Direction)
  def updateDirection(self, direction: QAbstractAnimation.Direction) -> None:
    """
    Calls Qt's 'void
    QParallelAnimationGroup::updateDirection(QAbstractAnimation::Direction
    direction)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qparallelanimationgroup.html#updateDirection

    Parameters
    ----------

    direction : QAbstractAnimation.Direction
      Passed on as its number.
    """
    #  void QParallelAnimationGroup::updateDirection(QAbstractAnimation::
    #      Direction direction)
    ritual = (
        'ritual_ZN23QParallelAnimationGroup15updateDirectionEN18QAbstractAn'
        'imation9DirectionE')
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZN23QParallelAnimationGroup15updateDirectionEN18QAbst'
          'ractAnimation9DirectionE')
    self.uglySide.call(ritual, direction.value)

  def d_func(self) -> Optional[QParallelAnimationGroupPrivate]:
    """
    Calls Qt's 'QParallelAnimationGroupPrivate
    *QParallelAnimationGroup::d_func()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qparallelanimationgroup.html#d_func

    Returns
    -------

    Optional[QParallelAnimationGroupPrivate]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QParallelAnimationGroupPrivate *QParallelAnimationGroup::d_func()
    address = self.uglySide.call(
        'ritual_ZN23QParallelAnimationGroup6d_funcEv',
    )
    from . import QParallelAnimationGroupPrivate
    return QParallelAnimationGroupPrivate._cuteAt(address)
