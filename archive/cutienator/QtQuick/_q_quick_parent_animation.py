"""
QQuickParentAnimation binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtQuick/6.12.0/QtQuick/private/qquickitemanimation_p.h, Qt 6.12.0. Changes
#  made here are lost.
#
#  Qt means QQuickParentAnimation to be private: it declares the class in a
#  header it calls private. cutienator does not care. Qt hands objects of the
#  class out all the same, and a class we are handed is a class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.dispatch import overload

from ..cute import CuteMixin, WAIT
from ..occult import Rituals
from ..QtCore import QList, QObject
from . import QQuickAbstractAnimation, QQuickAnimationGroup

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Optional, Tuple

  from ..QtCore import QMetaObject
  from ..QtQml import QAbstractAnimationJob, QQmlProperty
  from . import QQuickItem, QQuickParentAnimationPrivate, QQuickStateAction
else:
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  QQmlProperty = WAIT['QQmlProperty']
  QQuickItem = WAIT['QQuickItem']
  QQuickStateAction = WAIT['QQuickStateAction']

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class QQuickParentAnimation(QQuickAnimationGroup):
  """
  The cute side of Qt's QQuickParentAnimation: a plain Python object standing
  in front of one C++ QQuickParentAnimation.

  It is built on the cute 'QQuickAnimationGroup', as Qt's
  QQuickParentAnimation is built on Qt's QQuickAnimationGroup, and has
  everything that class has.

  What exists
  -----------

  Every function of Qt's QQuickParentAnimation that has a ritual and that
  Python can call so far, 13 names in all: 'metaObject', 'tr', 'd_func',
  'target', 'setTargetObject', 'newParent', 'setNewParent', 'via', 'setVia',
  'targetChanged', 'newParentChanged', 'viaChanged', 'transition'. It can be
  made from Python, in 1 way; see '__init__'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'void *QQuickParentAnimation::qt_metacast(const char *a0)': one of
    Qt's own inner workings.
  - Qt's 'int QQuickParentAnimation::qt_metacall(QMetaObject::Call a0, int
    a1, void **a2)': one of Qt's own inner workings.
  - Qt's 'const QQuickParentAnimationPrivate *QQuickParentAnimation::d_func()
    const': takes in Python what 'QQuickParentAnimationPrivate
    *QQuickParentAnimation::d_func()' takes.

  What has no ritual
  ------------------

  2 of the 19 functions Qt declares: 2 not a gap.

  What to expect
  --------------

  - The C++ QQuickParentAnimation is created at the first use, not by
    'QQuickParentAnimation(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++ QQuickParentAnimation.
  - Qt tells when it has removed the C++ QQuickParentAnimation. Every call on
    the cute object, and every use of it as an argument, then raises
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
    Calls Qt's 'QString QQuickParentAnimation::tr(const char *s, const char
    *c, int n)'.

    Qt's own words: https://doc.qt.io/qt-6/qquickparentanimation.html#tr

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
    #  QString QQuickParentAnimation::tr(const char *s, const char *c, int n)
    return Rituals.callFrom(
        'QtQuick', 'ritual_ZN21QQuickParentAnimation2trEPKcS1_i',
        CuteMixin._bytesOf(s), CuteMixin._bytesOf(c), n,
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QQuickParentAnimation'
  #  The signals Qt declares in QQuickParentAnimation, by name; 'MetaCute'
  #  makes each a 'Signal'.
  __qt_signals__ = ('targetChanged', 'newParentChanged', 'viaChanged')

  #  What C++ makes a QQuickParentAnimation of, unasked, where a
  #  QQuickParentAnimation is taken: the one argument of each constructor Qt
  #  does not declare 'explicit'. A call given one of these where a
  #  QQuickParentAnimation is taken makes one of it; see 'CuteSpace'.
  __implicit_from__ = ('QObject',)

  #  A C++ QQuickParentAnimation Python makes is of a Cute++ class, in which
  #  Python can take functions over. This ritual hands one over; see
  #  'CuteMixin._takeOver'.
  __take_ritual__ = 'ritual_take_QQuickParentAnimation'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def metaObject(self) -> Optional[QMetaObject]:
    """
    Calls Qt's 'const QMetaObject *QQuickParentAnimation::metaObject()
    const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickparentanimation.html#metaObject

    Returns
    -------

    Optional[QMetaObject]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  const QMetaObject *QQuickParentAnimation::metaObject() const
    address = self.uglySide.call(
        'ritual_ZNK21QQuickParentAnimation10metaObjectEv',
    )
    from ..QtCore import QMetaObject
    return QMetaObject._cuteAt(address)

  def target(self) -> Optional[QQuickItem]:
    """
    Calls Qt's 'QQuickItem *QQuickParentAnimation::target() const'.

    Qt's own words: https://doc.qt.io/qt-6/qquickparentanimation.html#target

    Returns
    -------

    Optional[QQuickItem]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QQuickItem *QQuickParentAnimation::target() const
    address = self.uglySide.call(
        'ritual_ZNK21QQuickParentAnimation6targetEv',
    )
    from . import QQuickItem
    return QQuickItem._cuteAt(address)

  def newParent(self) -> Optional[QQuickItem]:
    """
    Calls Qt's 'QQuickItem *QQuickParentAnimation::newParent() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickparentanimation.html#newParent

    Returns
    -------

    Optional[QQuickItem]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QQuickItem *QQuickParentAnimation::newParent() const
    address = self.uglySide.call(
        'ritual_ZNK21QQuickParentAnimation9newParentEv',
    )
    from . import QQuickItem
    return QQuickItem._cuteAt(address)

  def via(self) -> Optional[QQuickItem]:
    """
    Calls Qt's 'QQuickItem *QQuickParentAnimation::via() const'.

    Qt's own words: https://doc.qt.io/qt-6/qquickparentanimation.html#via

    Returns
    -------

    Optional[QQuickItem]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QQuickItem *QQuickParentAnimation::via() const
    address = self.uglySide.call('ritual_ZNK21QQuickParentAnimation3viaEv')
    from . import QQuickItem
    return QQuickItem._cuteAt(address)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload(QQuickItem)
  @overload(NoneType)
  def setTargetObject(self, target: Optional[QQuickItem]) -> None:
    """
    Calls Qt's 'void QQuickParentAnimation::setTargetObject(QQuickItem *a0)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickparentanimation.html#setTargetObject

    Parameters
    ----------

    target : Optional[QQuickItem]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QQuickParentAnimation::setTargetObject(QQuickItem *a0)
    self.uglySide.call(
        'ritual_ZN21QQuickParentAnimation15setTargetObjectEP10QQuickItem',
        self._addressOf(target),
    )

  @overload(QQuickItem)
  @overload(NoneType)
  def setNewParent(self, newParent: Optional[QQuickItem]) -> None:
    """
    Calls Qt's 'void QQuickParentAnimation::setNewParent(QQuickItem *a0)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickparentanimation.html#setNewParent

    Parameters
    ----------

    newParent : Optional[QQuickItem]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QQuickParentAnimation::setNewParent(QQuickItem *a0)
    self.uglySide.call(
        'ritual_ZN21QQuickParentAnimation12setNewParentEP10QQuickItem',
        self._addressOf(newParent),
    )

  @overload(QQuickItem)
  @overload(NoneType)
  def setVia(self, via: Optional[QQuickItem]) -> None:
    """
    Calls Qt's 'void QQuickParentAnimation::setVia(QQuickItem *a0)'.

    Qt's own words: https://doc.qt.io/qt-6/qquickparentanimation.html#setVia

    Parameters
    ----------

    via : Optional[QQuickItem]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QQuickParentAnimation::setVia(QQuickItem *a0)
    self.uglySide.call(
        'ritual_ZN21QQuickParentAnimation6setViaEP10QQuickItem',
        self._addressOf(via),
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
  @overload(QObject)
  @overload(NoneType)
  def __init__(self, parent: Optional[QObject] = None) -> None:
    """
    Notes what was given, for Qt's
    'QQuickParentAnimation::QQuickParentAnimation(QObject *parent)', which is
    called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickparentanimation.html#QQuickParentAnimation

    Parameters
    ----------

    parent : Optional[QObject]
      Passed on as the address of its C++ object. None is passed on as no
      object. May be left out, as in Qt: it is then None.
    """
    #  QQuickParentAnimation::QQuickParentAnimation(QObject *parent)
    self._noteCreation(QQuickParentAnimation, lambda: Rituals.callFrom(
        'QtQuick', 'ritual_ZN21QQuickParentAnimationC1EP7QObject',
        self._addressOf(parent, 'QObject'),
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

  def d_func(self) -> Optional[QQuickParentAnimationPrivate]:
    """
    Calls Qt's 'QQuickParentAnimationPrivate
    *QQuickParentAnimation::d_func()'.

    Qt's own words: https://doc.qt.io/qt-6/qquickparentanimation.html#d_func

    Returns
    -------

    Optional[QQuickParentAnimationPrivate]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QQuickParentAnimationPrivate *QQuickParentAnimation::d_func()
    address = self.uglySide.call('ritual_ZN21QQuickParentAnimation6d_funcEv')
    from . import QQuickParentAnimationPrivate
    return QQuickParentAnimationPrivate._cuteAt(address)

  def targetChanged(self) -> None:
    """
    Calls Qt's 'void QQuickParentAnimation::targetChanged()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickparentanimation.html#targetChanged
    """
    #  void QQuickParentAnimation::targetChanged()
    self.uglySide.call('ritual_ZN21QQuickParentAnimation13targetChangedEv')

  def newParentChanged(self) -> None:
    """
    Calls Qt's 'void QQuickParentAnimation::newParentChanged()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickparentanimation.html#newParentChanged
    """
    #  void QQuickParentAnimation::newParentChanged()
    self.uglySide.call(
        'ritual_ZN21QQuickParentAnimation16newParentChangedEv',
    )

  def viaChanged(self) -> None:
    """
    Calls Qt's 'void QQuickParentAnimation::viaChanged()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickparentanimation.html#viaChanged
    """
    #  void QQuickParentAnimation::viaChanged()
    self.uglySide.call('ritual_ZN21QQuickParentAnimation10viaChangedEv')

  @overload(
      QList[QQuickStateAction], QList[QQmlProperty],
      QQuickAbstractAnimation.TransitionDirection,
  )
  @overload(
      QList[QQuickStateAction], QList[QQmlProperty],
      QQuickAbstractAnimation.TransitionDirection, QObject,
  )
  @overload(
      QList[QQuickStateAction], QList[QQmlProperty],
      QQuickAbstractAnimation.TransitionDirection, NoneType,
  )
  def transition(
      self,
      actions: QList[QQuickStateAction],
      modified: QList[QQmlProperty],
      direction: QQuickAbstractAnimation.TransitionDirection,
      defaultTarget: Optional[QObject] = None,
  ) -> Tuple[Optional[QAbstractAnimationJob], QList[QQuickStateAction], QList[QQmlProperty]]:
    """
    Calls Qt's 'QAbstractAnimationJob
    *QQuickParentAnimation::transition(QQuickStateActions &actions,
    QQmlProperties &modified, TransitionDirection direction, QObject
    *defaultTarget)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickparentanimation.html#transition

    Parameters
    ----------

    actions : QList[QQuickStateAction]
      Passed on as the address of its C++ list, which Qt reads and may
      change: the list as Qt left it is given back after the result.

    modified : QList[QQmlProperty]
      Passed on as the address of its C++ list, which Qt reads and may
      change: the list as Qt left it is given back after the result.

    direction : QQuickAbstractAnimation.TransitionDirection
      Passed on as its number.

    defaultTarget : Optional[QObject]
      Passed on as the address of its C++ object. None is passed on as no
      object. May be left out, as in Qt: it is then None.

    Returns
    -------

    Tuple[Optional[QAbstractAnimationJob], QList[QQuickStateAction], QList[QQmlProperty]]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object. Then what Qt left in 'actions' and 'modified'.
    """
    #  QAbstractAnimationJob
    #      *QQuickParentAnimation::transition(QQuickStateActions &actions,
    #      QQmlProperties &modified, TransitionDirection direction, QObject
    #      *defaultTarget)
    ritual = (
        'ritual_ZN21QQuickParentAnimation10transitionER5QListI17QQuickState'
        'ActionERS0_I12QQmlPropertyEN23QQuickAbstractAnimation19TransitionD'
        'irectionEP7QObject')
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZN21QQuickParentAnimation10transitionER5QListI17QQuic'
          'kStateActionERS0_I12QQmlPropertyEN23QQuickAbstractAnimation19Tra'
          'nsitionDirectionEP7QObject')
    address = self.uglySide.call(
        ritual,
        self._valueOf(actions), self._valueOf(modified), direction.value,
        self._addressOf(defaultTarget, 'QObject'),
    )
    from ..QtQml import QAbstractAnimationJob
    given = QAbstractAnimationJob._cuteAt(address)
    return given, actions, modified
