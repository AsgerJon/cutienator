"""
QParallelAnimationGroupPrivate binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtCore/6.12.0/QtCore/private/qparallelanimationgroup_p.h, Qt 6.12.0.
#  Changes made here are lost.
#
#  Qt means QParallelAnimationGroupPrivate to be private: it declares the
#  class in a header it calls private. cutienator does not care. Qt hands
#  objects of the class out all the same, and a class we are handed is a
#  class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.waitaminute import TypeException

from ..cute import WAIT
from ..occult import Rituals
from . import QAnimationGroupPrivate, QHash

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Optional

  from . import QAbstractAnimation, QParallelAnimationGroup
else:
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  QAbstractAnimation = WAIT['QAbstractAnimation']

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class QParallelAnimationGroupPrivate(QAnimationGroupPrivate):
  """
  The cute side of Qt's QParallelAnimationGroupPrivate: a plain Python object
  standing in front of one C++ QParallelAnimationGroupPrivate.

  It is built on the cute 'QAnimationGroupPrivate', as Qt's
  QParallelAnimationGroupPrivate is built on Qt's QAnimationGroupPrivate, and
  has everything that class has.

  What exists
  -----------

  Every function of Qt's QParallelAnimationGroupPrivate that has a ritual and
  that Python can call so far, 8 names in all: 'q_func',
  'shouldAnimationStart', 'applyGroupState',
  'isUncontrolledAnimationFinished', 'connectUncontrolledAnimations',
  'disconnectUncontrolledAnimations', 'animationRemoved',
  '_q_uncontrolledAnimationFinished'. It can be made from Python, in 1 way;
  see '__init__'. The data members of Qt's QParallelAnimationGroupPrivate
  that Python can read are attributes, 3 in all: 'uncontrolledFinishTime',
  'lastLoop', 'lastCurrentTime'; see the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'const QParallelAnimationGroup
    *QParallelAnimationGroupPrivate::q_func() const': takes in Python what
    'QParallelAnimationGroup *QParallelAnimationGroupPrivate::q_func()'
    takes.

  What to expect
  --------------

  - The C++ QParallelAnimationGroupPrivate is created at the first use, not
    by 'QParallelAnimationGroupPrivate(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++ QParallelAnimationGroupPrivate.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QParallelAnimationGroupPrivate'

  #  A C++ QParallelAnimationGroupPrivate Python makes is of a Cute++ class,
  #  in which Python can take functions over. This ritual hands one over; see
  #  'CuteMixin._takeOver'.
  __take_ritual__ = 'ritual_take_QParallelAnimationGroupPrivate'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QParallelAnimationGroupPrivate, each read and
  #  written by rituals of its own. A member that is a value of a class is
  #  read in place: what reading it gives stands for the member itself, so a
  #  change made through it changes this object, as in C++. One that cannot
  #  be changed has no function writing it, and writing it is refused.
  uncontrolledFinishTime = Field()
  lastLoop = Field()
  lastCurrentTime = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @uncontrolledFinishTime.GET
  def _getUncontrolledFinishTime(self) -> QHash[QAbstractAnimation, int]:
    """
    Reads Qt's data member 'QHash<QAbstractAnimation *, int>
    QParallelAnimationGroupPrivate::uncontrolledFinishTime' in place: what it
    gives stands for the member itself, and a change made through it changes
    this QParallelAnimationGroupPrivate. It keeps this object alive while it
    is held.
    """
    #  reads the data member QHash<QAbstractAnimation *, int>
    #      QParallelAnimationGroupPrivate::uncontrolledFinishTime
    address = self.uglySide.call(
        'ritual_get_30QParallelAnimationGroupPrivate22uncontrolledFinishTim'
        'e',
    )
    from . import QAbstractAnimation
    return QHash[QAbstractAnimation, int]._cuteInside(address, self)

  @lastLoop.GET
  def _getLastLoop(self) -> int:
    """
    Reads Qt's data member 'int QParallelAnimationGroupPrivate::lastLoop'.
    """
    #  reads the data member int QParallelAnimationGroupPrivate::lastLoop
    return self.uglySide.call(
        'ritual_get_30QParallelAnimationGroupPrivate8lastLoop',
    )

  @lastCurrentTime.GET
  def _getLastCurrentTime(self) -> int:
    """
    Reads Qt's data member 'int
    QParallelAnimationGroupPrivate::lastCurrentTime'.
    """
    #  reads the data member int
    #      QParallelAnimationGroupPrivate::lastCurrentTime
    return self.uglySide.call(
        'ritual_get_30QParallelAnimationGroupPrivate15lastCurrentTime',
    )

  @overload(QAbstractAnimation, bool)
  @overload(NoneType, bool)
  def shouldAnimationStart(
      self,
      animation: Optional[QAbstractAnimation],
      startIfAtEnd: bool,
  ) -> bool:
    """
    Calls Qt's 'bool
    QParallelAnimationGroupPrivate::shouldAnimationStart(QAbstractAnimation
    *animation, bool startIfAtEnd) const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qparallelanimationgroupprivate.html

    Parameters
    ----------

    animation : Optional[QAbstractAnimation]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    startIfAtEnd : bool
      Passed on as it is.
    """
    #  bool QParallelAnimationGroupPrivate::shouldAnimationStart(
    #      QAbstractAnimation *animation, bool startIfAtEnd) const
    return self.uglySide.call(
        'ritual_ZNK30QParallelAnimationGroupPrivate20shouldAnimationStartEP'
        '18QAbstractAnimationb',
        self._addressOf(animation), startIfAtEnd,
    )

  @overload(QAbstractAnimation)
  @overload(NoneType)
  def isUncontrolledAnimationFinished(
      self,
      anim: Optional[QAbstractAnimation],
  ) -> bool:
    """
    Calls Qt's 'bool
    QParallelAnimationGroupPrivate::isUncontrolledAnimationFinished(
    QAbstractAnimation *anim) const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qparallelanimationgroupprivate.html

    Parameters
    ----------

    anim : Optional[QAbstractAnimation]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  bool QParallelAnimationGroupPrivate::isUncontrolledAnimationFinished(
    #      QAbstractAnimation *anim) const
    return self.uglySide.call(
        'ritual_ZNK30QParallelAnimationGroupPrivate31isUncontrolledAnimatio'
        'nFinishedEP18QAbstractAnimation',
        self._addressOf(anim),
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @uncontrolledFinishTime.SET
  def _setUncontrolledFinishTime(
      self,
      value: QHash[QAbstractAnimation, int],
  ) -> None:
    """
    Writes Qt's data member 'QHash<QAbstractAnimation *, int>
    QParallelAnimationGroupPrivate::uncontrolledFinishTime'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    from . import QAbstractAnimation
    if isinstance(value, (list, tuple)):
      value = QHash[QAbstractAnimation, int](value)
    if not isinstance(value, QHash[QAbstractAnimation, int]):
      raise TypeException(
          'uncontrolledFinishTime', value, QHash[QAbstractAnimation, int])
    #  writes the data member QHash<QAbstractAnimation *, int>
    #      QParallelAnimationGroupPrivate::uncontrolledFinishTime
    self.uglySide.call(
        'ritual_set_30QParallelAnimationGroupPrivate22uncontrolledFinishTim'
        'e',
        self._valueOf(value),
    )

  @lastLoop.SET
  def _setLastLoop(self, value: int) -> None:
    """
    Writes Qt's data member 'int QParallelAnimationGroupPrivate::lastLoop'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('lastLoop', value, int)
    #  writes the data member int QParallelAnimationGroupPrivate::lastLoop
    self.uglySide.call(
        'ritual_set_30QParallelAnimationGroupPrivate8lastLoop', value,
    )

  @lastCurrentTime.SET
  def _setLastCurrentTime(self, value: int) -> None:
    """
    Writes Qt's data member 'int
    QParallelAnimationGroupPrivate::lastCurrentTime'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('lastCurrentTime', value, int)
    #  writes the data member int
    #      QParallelAnimationGroupPrivate::lastCurrentTime
    self.uglySide.call(
        'ritual_set_30QParallelAnimationGroupPrivate15lastCurrentTime',
        value,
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
    'QParallelAnimationGroupPrivate::QParallelAnimationGroupPrivate()', which
    is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qparallelanimationgroupprivate.html
    """
    #  QParallelAnimationGroupPrivate::QParallelAnimationGroupPrivate()
    self._noteCreation(
        QParallelAnimationGroupPrivate, lambda: Rituals.callFrom(
            'QtCore', 'ritual_ZN30QParallelAnimationGroupPrivateC1Ev',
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

  def q_func(self) -> Optional[QParallelAnimationGroup]:
    """
    Calls Qt's 'QParallelAnimationGroup
    *QParallelAnimationGroupPrivate::q_func()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qparallelanimationgroupprivate.html#q_func

    Returns
    -------

    Optional[QParallelAnimationGroup]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QParallelAnimationGroup *QParallelAnimationGroupPrivate::q_func()
    address = self.uglySide.call(
        'ritual_ZN30QParallelAnimationGroupPrivate6q_funcEv',
    )
    from . import QParallelAnimationGroup
    return QParallelAnimationGroup._cuteAt(address)

  @overload(QAbstractAnimation)
  @overload(NoneType)
  def applyGroupState(self, animation: Optional[QAbstractAnimation]) -> None:
    """
    Calls Qt's 'void
    QParallelAnimationGroupPrivate::applyGroupState(QAbstractAnimation
    *animation)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qparallelanimationgroupprivate.html

    Parameters
    ----------

    animation : Optional[QAbstractAnimation]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void
    #      QParallelAnimationGroupPrivate::applyGroupState(QAbstractAnimation
    #      *animation)
    self.uglySide.call(
        'ritual_ZN30QParallelAnimationGroupPrivate15applyGroupStateEP18QAbs'
        'tractAnimation',
        self._addressOf(animation),
    )

  def connectUncontrolledAnimations(self) -> None:
    """
    Calls Qt's 'void
    QParallelAnimationGroupPrivate::connectUncontrolledAnimations()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qparallelanimationgroupprivate.html
    """
    #  void QParallelAnimationGroupPrivate::connectUncontrolledAnimations()
    self.uglySide.call(
        'ritual_ZN30QParallelAnimationGroupPrivate29connectUncontrolledAnim'
        'ationsEv',
    )

  def disconnectUncontrolledAnimations(self) -> None:
    """
    Calls Qt's 'void
    QParallelAnimationGroupPrivate::disconnectUncontrolledAnimations()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qparallelanimationgroupprivate.html
    """
    #  void
    #      QParallelAnimationGroupPrivate::disconnectUncontrolledAnimations()
    self.uglySide.call(
        'ritual_ZN30QParallelAnimationGroupPrivate32disconnectUncontrolledA'
        'nimationsEv',
    )

  @overload(int, QAbstractAnimation)
  @overload(int, NoneType)
  def animationRemoved(
      self,
      index: int,
      anim: Optional[QAbstractAnimation],
  ) -> None:
    """
    Calls Qt's 'void
    QParallelAnimationGroupPrivate::animationRemoved(qsizetype index,
    QAbstractAnimation *a1)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qparallelanimationgroupprivate.html

    Parameters
    ----------

    index : int
      Passed on as it is.

    anim : Optional[QAbstractAnimation]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QParallelAnimationGroupPrivate::animationRemoved(qsizetype index,
    #      QAbstractAnimation *a1)
    ritual = (
        'ritual_ZN30QParallelAnimationGroupPrivate16animationRemovedExP18QA'
        'bstractAnimation')
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZN30QParallelAnimationGroupPrivate16animationRemovedE'
          'xP18QAbstractAnimation')
    self.uglySide.call(ritual, index, self._addressOf(anim))

  def _q_uncontrolledAnimationFinished(self) -> None:
    """
    Calls Qt's 'void
    QParallelAnimationGroupPrivate::_q_uncontrolledAnimationFinished()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qparallelanimationgroupprivate.html
    """
    #  void
    #      QParallelAnimationGroupPrivate::_q_uncontrolledAnimationFinished()
    self.uglySide.call(
        'ritual_ZN30QParallelAnimationGroupPrivate32_q_uncontrolledAnimatio'
        'nFinishedEv',
    )
