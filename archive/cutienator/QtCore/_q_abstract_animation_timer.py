"""
QAbstractAnimationTimer binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtCore/6.12.0/QtCore/private/qabstractanimation_p.h, Qt 6.12.0. Changes
#  made here are lost.
#
#  Qt means QAbstractAnimationTimer to be private: it declares the class in a
#  header it calls private. cutienator does not care. Qt hands objects of the
#  class out all the same, and a class we are handed is a class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.dispatch import abstract, overload
from worktoy.desc import Field
from worktoy.waitaminute import TypeException

from ..cute import CuteMixin
from ..occult import Rituals
from . import QList, QObject

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Optional

  from . import QMetaObject

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class QAbstractAnimationTimer(QObject):
  """
  The cute side of Qt's QAbstractAnimationTimer: a plain Python object
  standing in front of one C++ QAbstractAnimationTimer.

  It is built on the cute 'QObject', as Qt's QAbstractAnimationTimer is built
  on Qt's QObject, and has everything that class has.

  What exists
  -----------

  Every function of Qt's QAbstractAnimationTimer that has a ritual and that
  Python can call so far, 5 names in all: 'metaObject', 'tr',
  'updateAnimationsTime', 'restartAnimationTimer', 'runningAnimationCount'.
  It can be made from Python, in 1 way; see '__init__'. The data members of
  Qt's QAbstractAnimationTimer that Python can read are attributes, 3 in all:
  'isRegistered', 'isPaused', 'pauseDuration'; see the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'void *QAbstractAnimationTimer::qt_metacast(const char *a0)': one of
    Qt's own inner workings.
  - Qt's 'int QAbstractAnimationTimer::qt_metacall(QMetaObject::Call a0, int
    a1, void **a2)': one of Qt's own inner workings.
  - Qt's 'QAbstractAnimationTimer::~QAbstractAnimationTimer()': the
    destructor: Python never removes a C++ QAbstractAnimationTimer.

  What has no ritual
  ------------------

  2 of the 11 functions Qt declares: 2 not a gap.

  What to expect
  --------------

  - The C++ QAbstractAnimationTimer is created at the first use, not by
    'QAbstractAnimationTimer(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++ QAbstractAnimationTimer.
  - Qt tells when it has removed the C++ QAbstractAnimationTimer. Every call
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
    Calls Qt's 'QString QAbstractAnimationTimer::tr(const char *s, const char
    *c, int n)'.

    Qt's own words: https://doc.qt.io/qt-6/qabstractanimationtimer.html#tr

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
    #  QString QAbstractAnimationTimer::tr(const char *s, const char *c, int
    #      n)
    return Rituals.callFrom(
        'QtCore', 'ritual_ZN23QAbstractAnimationTimer2trEPKcS1_i',
        CuteMixin._bytesOf(s), CuteMixin._bytesOf(c), n,
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QAbstractAnimationTimer'

  #  A C++ QAbstractAnimationTimer Python makes is of a Cute++ class, in
  #  which Python can take functions over. This ritual hands one over; see
  #  'CuteMixin._takeOver'.
  __take_ritual__ = 'ritual_take_QAbstractAnimationTimer'

  #  The functions Qt calls itself that QAbstractAnimationTimer is the first
  #  to declare. A class of a program built on it can write one anew, and Qt
  #  then calls that. For each name: the key C++ knows the function by, what
  #  it gives, and what it takes.
  __virtual_functions__ = {
      'updateAnimationsTime': (
          ('_ZN23QAbstractAnimationTimer20updateAnimationsTimeEx',
           ('nothing', 'nothing', ''),
           (
               ('long long', 'number', ''),
           )),
      ),
      'restartAnimationTimer': (
          ('_ZN23QAbstractAnimationTimer21restartAnimationTimerEv',
           ('nothing', 'nothing', ''),
           ()),
      ),
      'runningAnimationCount': (
          ('_ZNK23QAbstractAnimationTimer21runningAnimationCountEv',
           ('long long', 'number', ''),
           ()),
      ),
  }

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QAbstractAnimationTimer, each read and written
  #  by rituals of its own. A member that is a value of a class is read in
  #  place: what reading it gives stands for the member itself, so a change
  #  made through it changes this object, as in C++. One that cannot be
  #  changed has no function writing it, and writing it is refused.
  isRegistered = Field()
  isPaused = Field()
  pauseDuration = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @isRegistered.GET
  def _getIsRegistered(self) -> bool:
    """
    Reads Qt's data member 'bool QAbstractAnimationTimer::isRegistered'.
    """
    #  reads the data member bool QAbstractAnimationTimer::isRegistered
    return self.uglySide.call(
        'ritual_get_23QAbstractAnimationTimer12isRegistered',
    )

  @isPaused.GET
  def _getIsPaused(self) -> bool:
    """
    Reads Qt's data member 'bool QAbstractAnimationTimer::isPaused'.
    """
    #  reads the data member bool QAbstractAnimationTimer::isPaused
    return self.uglySide.call(
        'ritual_get_23QAbstractAnimationTimer8isPaused',
    )

  @pauseDuration.GET
  def _getPauseDuration(self) -> int:
    """
    Reads Qt's data member 'int QAbstractAnimationTimer::pauseDuration'.
    """
    #  reads the data member int QAbstractAnimationTimer::pauseDuration
    return self.uglySide.call(
        'ritual_get_23QAbstractAnimationTimer13pauseDuration',
    )

  def metaObject(self) -> Optional[QMetaObject]:
    """
    Calls Qt's 'const QMetaObject *QAbstractAnimationTimer::metaObject()
    const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qabstractanimationtimer.html#metaObject

    Returns
    -------

    Optional[QMetaObject]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  const QMetaObject *QAbstractAnimationTimer::metaObject() const
    address = self.uglySide.call(
        'ritual_ZNK23QAbstractAnimationTimer10metaObjectEv',
    )
    from . import QMetaObject
    return QMetaObject._cuteAt(address)

  @abstract
  def runningAnimationCount(self) -> int:
    """
    Qt's 'qsizetype QAbstractAnimationTimer::runningAnimationCount() const',
    an abstract method: a class built on QAbstractAnimationTimer writes it,
    and Qt calls what it wrote. worktoy's '@abstract' makes no object of a
    class that leaves it unwritten.

    Qt's own words:
    https://doc.qt.io/qt-6/qabstractanimationtimer.html#runningAnimationCount
    """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @isRegistered.SET
  def _setIsRegistered(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool QAbstractAnimationTimer::isRegistered'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('isRegistered', value, bool)
    #  writes the data member bool QAbstractAnimationTimer::isRegistered
    self.uglySide.call(
        'ritual_set_23QAbstractAnimationTimer12isRegistered', value,
    )

  @isPaused.SET
  def _setIsPaused(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool QAbstractAnimationTimer::isPaused'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('isPaused', value, bool)
    #  writes the data member bool QAbstractAnimationTimer::isPaused
    self.uglySide.call(
        'ritual_set_23QAbstractAnimationTimer8isPaused', value,
    )

  @pauseDuration.SET
  def _setPauseDuration(self, value: int) -> None:
    """
    Writes Qt's data member 'int QAbstractAnimationTimer::pauseDuration'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('pauseDuration', value, int)
    #  writes the data member int QAbstractAnimationTimer::pauseDuration
    self.uglySide.call(
        'ritual_set_23QAbstractAnimationTimer13pauseDuration', value,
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
  def __init__(self) -> None:
    """
    Notes what was given, for Qt's
    'QAbstractAnimationTimer::QAbstractAnimationTimer()', which is called at
    the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qabstractanimationtimer.html
    """
    #  QAbstractAnimationTimer::QAbstractAnimationTimer()
    self._noteCreation(QAbstractAnimationTimer, lambda: Rituals.callFrom(
        'QtCore', 'ritual_ZN23QAbstractAnimationTimerC1Ev',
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

  @overload(int)
  @abstract
  def updateAnimationsTime(self, delta: int) -> None:
    """
    Qt's 'void QAbstractAnimationTimer::updateAnimationsTime(qint64 delta)',
    an abstract method: a class built on QAbstractAnimationTimer writes it,
    and Qt calls what it wrote. worktoy's '@abstract' makes no object of a
    class that leaves it unwritten.

    Qt's own words:
    https://doc.qt.io/qt-6/qabstractanimationtimer.html#updateAnimationsTime

    Parameters
    ----------

    delta : int
      Passed on as it is.
    """

  @abstract
  def restartAnimationTimer(self) -> None:
    """
    Qt's 'void QAbstractAnimationTimer::restartAnimationTimer()', an abstract
    method: a class built on QAbstractAnimationTimer writes it, and Qt calls
    what it wrote. worktoy's '@abstract' makes no object of a class that
    leaves it unwritten.

    Qt's own words:
    https://doc.qt.io/qt-6/qabstractanimationtimer.html#restartAnimationTimer
    """


#  Qt's 'QList<QAbstractAnimationTimer *>': the list of
#  QAbstractAnimationTimer, which 'QList[QAbstractAnimationTimer]' gives. It
#  is made here, so that there is one as soon as there can be a
#  QAbstractAnimationTimer.
QList.createSpecialization(
    QAbstractAnimationTimer, 'address',
    make='ritual_list_make_QAbstractAnimationTimer_ptr',
    add='ritual_list_add_QAbstractAnimationTimer_ptr',
    size='ritual_list_size_QAbstractAnimationTimer_ptr',
    at='ritual_list_at_QAbstractAnimationTimer_ptr',
    drop='ritual_list_drop_QAbstractAnimationTimer_ptr',
)
