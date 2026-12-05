"""
QProgressStyleAnimation binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtWidgets/6.12.0/QtWidgets/private/qstyleanimation_p.h, Qt 6.12.0. Changes
#  made here are lost.
#
#  Qt means QProgressStyleAnimation to be private: it declares the class in a
#  header it calls private. cutienator does not care. Qt hands objects of the
#  class out all the same, and a class we are handed is a class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.waitaminute import TypeException

from ..cute import CuteMixin
from ..occult import Rituals
from ..QtCore import QObject
from . import QStyleAnimation

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Optional

  from ..QtCore import QMetaObject

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class QProgressStyleAnimation(QStyleAnimation):
  """
  The cute side of Qt's QProgressStyleAnimation: a plain Python object
  standing in front of one C++ QProgressStyleAnimation.

  It is built on the cute 'QStyleAnimation', as Qt's QProgressStyleAnimation
  is built on Qt's QStyleAnimation, and has everything that class has.

  What exists
  -----------

  Every function of Qt's QProgressStyleAnimation that has a ritual and that
  Python can call so far, 7 names in all: 'metaObject', 'tr',
  'animationStep', 'progressStep', 'speed', 'setSpeed', 'isUpdateNeeded'. It
  can be made from Python, in 1 way; see '__init__'. The data members of Qt's
  QProgressStyleAnimation that Python can read are attributes, 2 in all:
  '_speed', '_step'; see the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'void *QProgressStyleAnimation::qt_metacast(const char *a0)': one of
    Qt's own inner workings.
  - Qt's 'int QProgressStyleAnimation::qt_metacall(QMetaObject::Call a0, int
    a1, void **a2)': one of Qt's own inner workings.

  What has no ritual
  ------------------

  2 of the 12 functions Qt declares: 2 not a gap.

  What to expect
  --------------

  - The C++ QProgressStyleAnimation is created at the first use, not by
    'QProgressStyleAnimation(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++ QProgressStyleAnimation.
  - Qt tells when it has removed the C++ QProgressStyleAnimation. Every call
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
    Calls Qt's 'QString QProgressStyleAnimation::tr(const char *s, const char
    *c, int n)'.

    Qt's own words: https://doc.qt.io/qt-6/qprogressstyleanimation.html#tr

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
    #  QString QProgressStyleAnimation::tr(const char *s, const char *c, int
    #      n)
    return Rituals.callFrom(
        'QtWidgets', 'ritual_ZN23QProgressStyleAnimation2trEPKcS1_i',
        CuteMixin._bytesOf(s), CuteMixin._bytesOf(c), n,
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QProgressStyleAnimation'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QProgressStyleAnimation, each read and written
  #  by rituals of its own. A member that is a value of a class is read in
  #  place: what reading it gives stands for the member itself, so a change
  #  made through it changes this object, as in C++. One that cannot be
  #  changed has no function writing it, and writing it is refused.
  _speed = Field()
  _step = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @_speed.GET
  def _getSpeed(self) -> int:
    """
    Reads Qt's data member 'int QProgressStyleAnimation::_speed'.
    """
    #  reads the data member int QProgressStyleAnimation::_speed
    return self.uglySide.call('ritual_get_23QProgressStyleAnimation6_speed')

  @_step.GET
  def _getStep(self) -> int:
    """
    Reads Qt's data member 'int QProgressStyleAnimation::_step'.
    """
    #  reads the data member int QProgressStyleAnimation::_step
    return self.uglySide.call('ritual_get_23QProgressStyleAnimation5_step')

  def metaObject(self) -> Optional[QMetaObject]:
    """
    Calls Qt's 'const QMetaObject *QProgressStyleAnimation::metaObject()
    const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qprogressstyleanimation.html#metaObject

    Returns
    -------

    Optional[QMetaObject]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  const QMetaObject *QProgressStyleAnimation::metaObject() const
    address = self.uglySide.call(
        'ritual_ZNK23QProgressStyleAnimation10metaObjectEv',
    )
    from ..QtCore import QMetaObject
    return QMetaObject._cuteAt(address)

  def animationStep(self) -> int:
    """
    Calls Qt's 'int QProgressStyleAnimation::animationStep() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qprogressstyleanimation.html#animationStep
    """
    #  int QProgressStyleAnimation::animationStep() const
    return self.uglySide.call(
        'ritual_ZNK23QProgressStyleAnimation13animationStepEv',
    )

  @overload(int)
  def progressStep(self, width: int) -> int:
    """
    Calls Qt's 'int QProgressStyleAnimation::progressStep(int width) const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qprogressstyleanimation.html#progressStep

    Parameters
    ----------

    width : int
      Passed on as it is.
    """
    #  int QProgressStyleAnimation::progressStep(int width) const
    return self.uglySide.call(
        'ritual_ZNK23QProgressStyleAnimation12progressStepEi', width,
    )

  def speed(self) -> int:
    """
    Calls Qt's 'int QProgressStyleAnimation::speed() const'.

    Qt's own words: https://doc.qt.io/qt-6/qprogressstyleanimation.html#speed
    """
    #  int QProgressStyleAnimation::speed() const
    return self.uglySide.call('ritual_ZNK23QProgressStyleAnimation5speedEv')

  def isUpdateNeeded(self) -> bool:
    """
    Calls Qt's 'bool QProgressStyleAnimation::isUpdateNeeded() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qprogressstyleanimation.html#isUpdateNeeded
    """
    #  bool QProgressStyleAnimation::isUpdateNeeded() const
    ritual = 'ritual_ZNK23QProgressStyleAnimation14isUpdateNeededEv'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZNK23QProgressStyleAnimation14isUpdateNeededEv'
    return self.uglySide.call(ritual)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @_speed.SET
  def _setSpeed(self, value: int) -> None:
    """
    Writes Qt's data member 'int QProgressStyleAnimation::_speed'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('_speed', value, int)
    #  writes the data member int QProgressStyleAnimation::_speed
    self.uglySide.call('ritual_set_23QProgressStyleAnimation6_speed', value)

  @_step.SET
  def _setStep(self, value: int) -> None:
    """
    Writes Qt's data member 'int QProgressStyleAnimation::_step'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('_step', value, int)
    #  writes the data member int QProgressStyleAnimation::_step
    self.uglySide.call('ritual_set_23QProgressStyleAnimation5_step', value)

  @overload(int)
  def setSpeed(self, speed: int) -> None:
    """
    Calls Qt's 'void QProgressStyleAnimation::setSpeed(int speed)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qprogressstyleanimation.html#setSpeed

    Parameters
    ----------

    speed : int
      Passed on as it is.
    """
    #  void QProgressStyleAnimation::setSpeed(int speed)
    self.uglySide.call(
        'ritual_ZN23QProgressStyleAnimation8setSpeedEi', speed,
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

  @overload(int, QObject)
  @overload(int, NoneType)
  def __init__(self, speed: int, target: Optional[QObject]) -> None:
    """
    Notes what was given, for Qt's
    'QProgressStyleAnimation::QProgressStyleAnimation(int speed, QObject
    *target)', which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qprogressstyleanimation.html

    Parameters
    ----------

    speed : int
      Passed on as it is.

    target : Optional[QObject]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  QProgressStyleAnimation::QProgressStyleAnimation(int speed, QObject
    #      *target)
    self._noteCreation(QProgressStyleAnimation, lambda: Rituals.callFrom(
        'QtWidgets', 'ritual_ZN23QProgressStyleAnimationC1EiP7QObject',
        speed, self._addressOf(target, 'QObject'),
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
