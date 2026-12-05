"""
QQuickAnimationGroupPrivate binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtQuick/6.12.0/QtQuick/private/qquickanimation_p_p.h, Qt 6.12.0. Changes
#  made here are lost.
#
#  Qt means QQuickAnimationGroupPrivate to be private: it declares the class
#  in a header it calls private. cutienator does not care. Qt hands objects
#  of the class out all the same, and a class we are handed is a class we
#  have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.waitaminute import TypeException

from ..cute import CuteMixin, WAIT
from ..occult import Rituals
from ..QtCore import QList
from . import QQuickAbstractAnimationPrivate

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Optional

  from ..QtQml import QAbstractAnimationJob
  from . import QQuickAbstractAnimation, QQuickAnimationGroup
else:
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  QAbstractAnimationJob = WAIT['QAbstractAnimationJob']
  QQuickAbstractAnimation = WAIT['QQuickAbstractAnimation']

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class QQuickAnimationGroupPrivate(QQuickAbstractAnimationPrivate):
  """
  The cute side of Qt's QQuickAnimationGroupPrivate: a plain Python object
  standing in front of one C++ QQuickAnimationGroupPrivate.

  It is built on the cute 'QQuickAbstractAnimationPrivate', as Qt's
  QQuickAnimationGroupPrivate is built on Qt's
  QQuickAbstractAnimationPrivate, and has everything that class has.

  What exists
  -----------

  Every function of Qt's QQuickAnimationGroupPrivate that has a ritual and
  that Python can call so far, 9 names in all: 'q_func', 'append_animation',
  'at_animation', 'count_animation', 'clear_animation', 'replace_animation',
  'removeLast_animation', 'restartFromCurrentLoop',
  'animationCurrentLoopChanged'. It can be made from Python, in 1 way; see
  '__init__'. The data members of Qt's QQuickAnimationGroupPrivate that
  Python can read are attributes, 2 in all: 'animations', 'animationDirty';
  see the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'const QQuickAnimationGroup *QQuickAnimationGroupPrivate::q_func()
    const': takes in Python what 'QQuickAnimationGroup
    *QQuickAnimationGroupPrivate::q_func()' takes.

  What to expect
  --------------

  - The C++ QQuickAnimationGroupPrivate is created at the first use, not by
    'QQuickAnimationGroupPrivate(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++ QQuickAnimationGroupPrivate.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @staticmethod
  @overload(int, QQuickAbstractAnimation)
  @overload(int, NoneType)
  @overload(NoneType, QQuickAbstractAnimation)
  @overload(NoneType, NoneType)
  def append_animation(
      list: Optional[int],
      role: Optional[QQuickAbstractAnimation],
  ) -> None:
    """
    Calls Qt's 'void QQuickAnimationGroupPrivate::append_animation(
    QQmlListProperty<QQuickAbstractAnimation> *list, QQuickAbstractAnimation
    *role)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickanimationgroupprivate.html#append_animation

    Parameters
    ----------

    list : Optional[int]
      The address of a 'QQmlListProperty<QQuickAbstractAnimation>', which no
      cute class stands for, as a number: an int, passed on as it is. None is
      passed on as no address.

    role : Optional[QQuickAbstractAnimation]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QQuickAnimationGroupPrivate::append_animation(
    #      QQmlListProperty<QQuickAbstractAnimation> *list,
    #      QQuickAbstractAnimation *role)
    Rituals.callFrom(
        'QtQuick',
        'ritual_ZN27QQuickAnimationGroupPrivate16append_animationEP16QQmlLi'
        'stPropertyI23QQuickAbstractAnimationEPS1_',
        list, CuteMixin._addressOf(role),
    )

  @staticmethod
  @overload(int, int)
  @overload(NoneType, int)
  def at_animation(
      list: Optional[int],
      index: int,
  ) -> Optional[QQuickAbstractAnimation]:
    """
    Calls Qt's 'QQuickAbstractAnimation
    *QQuickAnimationGroupPrivate::at_animation(
    QQmlListProperty<QQuickAbstractAnimation> *list, qsizetype index)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickanimationgroupprivate.html#at_animation

    Parameters
    ----------

    list : Optional[int]
      The address of a 'QQmlListProperty<QQuickAbstractAnimation>', which no
      cute class stands for, as a number: an int, passed on as it is. None is
      passed on as no address.

    index : int
      Passed on as it is.

    Returns
    -------

    Optional[QQuickAbstractAnimation]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QQuickAbstractAnimation *QQuickAnimationGroupPrivate::at_animation(
    #      QQmlListProperty<QQuickAbstractAnimation> *list, qsizetype index)
    address = Rituals.callFrom(
        'QtQuick',
        'ritual_ZN27QQuickAnimationGroupPrivate12at_animationEP16QQmlListPr'
        'opertyI23QQuickAbstractAnimationEx',
        list, index,
    )
    from . import QQuickAbstractAnimation
    return QQuickAbstractAnimation._cuteAt(address)

  @staticmethod
  @overload(int)
  @overload(NoneType)
  def count_animation(list: Optional[int]) -> int:
    """
    Calls Qt's 'qsizetype QQuickAnimationGroupPrivate::count_animation(
    QQmlListProperty<QQuickAbstractAnimation> *list)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickanimationgroupprivate.html#count_animation

    Parameters
    ----------

    list : Optional[int]
      The address of a 'QQmlListProperty<QQuickAbstractAnimation>', which no
      cute class stands for, as a number: an int, passed on as it is. None is
      passed on as no address.
    """
    #  qsizetype QQuickAnimationGroupPrivate::count_animation(
    #      QQmlListProperty<QQuickAbstractAnimation> *list)
    return Rituals.callFrom(
        'QtQuick',
        'ritual_ZN27QQuickAnimationGroupPrivate15count_animationEP16QQmlLis'
        'tPropertyI23QQuickAbstractAnimationE',
        list,
    )

  @staticmethod
  @overload(int)
  @overload(NoneType)
  def clear_animation(list: Optional[int]) -> None:
    """
    Calls Qt's 'void QQuickAnimationGroupPrivate::clear_animation(
    QQmlListProperty<QQuickAbstractAnimation> *list)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickanimationgroupprivate.html#clear_animation

    Parameters
    ----------

    list : Optional[int]
      The address of a 'QQmlListProperty<QQuickAbstractAnimation>', which no
      cute class stands for, as a number: an int, passed on as it is. None is
      passed on as no address.
    """
    #  void QQuickAnimationGroupPrivate::clear_animation(
    #      QQmlListProperty<QQuickAbstractAnimation> *list)
    Rituals.callFrom(
        'QtQuick',
        'ritual_ZN27QQuickAnimationGroupPrivate15clear_animationEP16QQmlLis'
        'tPropertyI23QQuickAbstractAnimationE',
        list,
    )

  @staticmethod
  @overload(int, int, QQuickAbstractAnimation)
  @overload(int, int, NoneType)
  @overload(NoneType, int, QQuickAbstractAnimation)
  @overload(NoneType, int, NoneType)
  def replace_animation(
      list: Optional[int],
      index: int,
      role: Optional[QQuickAbstractAnimation],
  ) -> None:
    """
    Calls Qt's 'void QQuickAnimationGroupPrivate::replace_animation(
    QQmlListProperty<QQuickAbstractAnimation> *list, qsizetype index,
    QQuickAbstractAnimation *role)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickanimationgroupprivate.html#replace_animation

    Parameters
    ----------

    list : Optional[int]
      The address of a 'QQmlListProperty<QQuickAbstractAnimation>', which no
      cute class stands for, as a number: an int, passed on as it is. None is
      passed on as no address.

    index : int
      Passed on as it is.

    role : Optional[QQuickAbstractAnimation]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QQuickAnimationGroupPrivate::replace_animation(
    #      QQmlListProperty<QQuickAbstractAnimation> *list, qsizetype index,
    #      QQuickAbstractAnimation *role)
    Rituals.callFrom(
        'QtQuick',
        'ritual_ZN27QQuickAnimationGroupPrivate17replace_animationEP16QQmlL'
        'istPropertyI23QQuickAbstractAnimationExPS1_',
        list, index, CuteMixin._addressOf(role),
    )

  @staticmethod
  @overload(int)
  @overload(NoneType)
  def removeLast_animation(list: Optional[int]) -> None:
    """
    Calls Qt's 'void QQuickAnimationGroupPrivate::removeLast_animation(
    QQmlListProperty<QQuickAbstractAnimation> *list)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickanimationgroupprivate.html

    Parameters
    ----------

    list : Optional[int]
      The address of a 'QQmlListProperty<QQuickAbstractAnimation>', which no
      cute class stands for, as a number: an int, passed on as it is. None is
      passed on as no address.
    """
    #  void QQuickAnimationGroupPrivate::removeLast_animation(
    #      QQmlListProperty<QQuickAbstractAnimation> *list)
    Rituals.callFrom(
        'QtQuick',
        'ritual_ZN27QQuickAnimationGroupPrivate20removeLast_animationEP16QQ'
        'mlListPropertyI23QQuickAbstractAnimationE',
        list,
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QQuickAnimationGroupPrivate'

  #  A C++ QQuickAnimationGroupPrivate Python makes is of a Cute++ class, in
  #  which Python can take functions over. This ritual hands one over; see
  #  'CuteMixin._takeOver'.
  __take_ritual__ = 'ritual_take_QQuickAnimationGroupPrivate'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QQuickAnimationGroupPrivate, each read and
  #  written by rituals of its own. A member that is a value of a class is
  #  read in place: what reading it gives stands for the member itself, so a
  #  change made through it changes this object, as in C++. One that cannot
  #  be changed has no function writing it, and writing it is refused.
  animations = Field()
  animationDirty = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @animations.GET
  def _getAnimations(self) -> QList[QQuickAbstractAnimation]:
    """
    Reads Qt's data member 'QList<QQuickAbstractAnimation *>
    QQuickAnimationGroupPrivate::animations' in place: what it gives stands
    for the member itself, and a change made through it changes this
    QQuickAnimationGroupPrivate. It keeps this object alive while it is held.
    """
    #  reads the data member QList<QQuickAbstractAnimation *>
    #      QQuickAnimationGroupPrivate::animations
    address = self.uglySide.call(
        'ritual_get_27QQuickAnimationGroupPrivate10animations',
    )
    from . import QQuickAbstractAnimation
    return QList[QQuickAbstractAnimation]._cuteInside(address, self)

  @animationDirty.GET
  def _getAnimationDirty(self) -> bool:
    """
    Reads Qt's data member 'bool
    QQuickAnimationGroupPrivate::animationDirty'.
    """
    #  reads the data member bool QQuickAnimationGroupPrivate::animationDirty
    return self.uglySide.call(
        'ritual_get_27QQuickAnimationGroupPrivate14animationDirty',
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @animations.SET
  def _setAnimations(self, value: QList[QQuickAbstractAnimation]) -> None:
    """
    Writes Qt's data member 'QList<QQuickAbstractAnimation *>
    QQuickAnimationGroupPrivate::animations'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    from . import QQuickAbstractAnimation
    if isinstance(value, (list, tuple)):
      value = QList[QQuickAbstractAnimation](value)
    if not isinstance(value, QList[QQuickAbstractAnimation]):
      raise TypeException(
          'animations', value, QList[QQuickAbstractAnimation])
    #  writes the data member QList<QQuickAbstractAnimation *>
    #      QQuickAnimationGroupPrivate::animations
    self.uglySide.call(
        'ritual_set_27QQuickAnimationGroupPrivate10animations',
        self._valueOf(value),
    )

  @animationDirty.SET
  def _setAnimationDirty(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool
    QQuickAnimationGroupPrivate::animationDirty'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('animationDirty', value, bool)
    #  writes the data member bool
    #      QQuickAnimationGroupPrivate::animationDirty
    self.uglySide.call(
        'ritual_set_27QQuickAnimationGroupPrivate14animationDirty', value,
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
    'QQuickAnimationGroupPrivate::QQuickAnimationGroupPrivate()', which is
    called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickanimationgroupprivate.html
    """
    #  QQuickAnimationGroupPrivate::QQuickAnimationGroupPrivate()
    self._noteCreation(QQuickAnimationGroupPrivate, lambda: Rituals.callFrom(
        'QtQuick', 'ritual_ZN27QQuickAnimationGroupPrivateC1Ev',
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

  def q_func(self) -> Optional[QQuickAnimationGroup]:
    """
    Calls Qt's 'QQuickAnimationGroup *QQuickAnimationGroupPrivate::q_func()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickanimationgroupprivate.html#q_func

    Returns
    -------

    Optional[QQuickAnimationGroup]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QQuickAnimationGroup *QQuickAnimationGroupPrivate::q_func()
    address = self.uglySide.call(
        'ritual_ZN27QQuickAnimationGroupPrivate6q_funcEv',
    )
    from . import QQuickAnimationGroup
    return QQuickAnimationGroup._cuteAt(address)

  def restartFromCurrentLoop(self) -> None:
    """
    Calls Qt's 'void QQuickAnimationGroupPrivate::restartFromCurrentLoop()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickanimationgroupprivate.html
    """
    #  void QQuickAnimationGroupPrivate::restartFromCurrentLoop()
    self.uglySide.call(
        'ritual_ZN27QQuickAnimationGroupPrivate22restartFromCurrentLoopEv',
    )

  @overload(QAbstractAnimationJob)
  @overload(NoneType)
  def animationCurrentLoopChanged(
      self,
      job: Optional[QAbstractAnimationJob],
  ) -> None:
    """
    Calls Qt's 'void
    QQuickAnimationGroupPrivate::animationCurrentLoopChanged(
    QAbstractAnimationJob *job)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickanimationgroupprivate.html

    Parameters
    ----------

    job : Optional[QAbstractAnimationJob]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QQuickAnimationGroupPrivate::animationCurrentLoopChanged(
    #      QAbstractAnimationJob *job)
    ritual = (
        'ritual_ZN27QQuickAnimationGroupPrivate27animationCurrentLoopChange'
        'dEP21QAbstractAnimationJob')
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZN27QQuickAnimationGroupPrivate27animationCurrentLoop'
          'ChangedEP21QAbstractAnimationJob')
    self.uglySide.call(ritual, self._addressOf(job, 'QAbstractAnimationJob'))
