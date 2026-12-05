"""
QQuickSequentialAnimation binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtQuick/6.12.0/QtQuick/private/qquickanimation_p.h, Qt 6.12.0. Changes
#  made here are lost.
#
#  Qt means QQuickSequentialAnimation to be private: it declares the class in
#  a header it calls private. cutienator does not care. Qt hands objects of
#  the class out all the same, and a class we are handed is a class we have.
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
  from . import QQuickAnimationGroupPrivate, QQuickStateAction
else:
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  QQmlProperty = WAIT['QQmlProperty']
  QQuickStateAction = WAIT['QQuickStateAction']

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class QQuickSequentialAnimation(QQuickAnimationGroup):
  """
  The cute side of Qt's QQuickSequentialAnimation: a plain Python object
  standing in front of one C++ QQuickSequentialAnimation.

  It is built on the cute 'QQuickAnimationGroup', as Qt's
  QQuickSequentialAnimation is built on Qt's QQuickAnimationGroup, and has
  everything that class has.

  What exists
  -----------

  Every function of Qt's QQuickSequentialAnimation that has a ritual and that
  Python can call so far, 5 names in all: 'metaObject', 'tr', 'd_func',
  'threadingModel', 'transition'. It can be made from Python, in 1 way; see
  '__init__'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'void *QQuickSequentialAnimation::qt_metacast(const char *a0)': one
    of Qt's own inner workings.
  - Qt's 'int QQuickSequentialAnimation::qt_metacall(QMetaObject::Call a0,
    int a1, void **a2)': one of Qt's own inner workings.
  - Qt's 'const QQuickAnimationGroupPrivate
    *QQuickSequentialAnimation::d_func() const': takes in Python what
    'QQuickAnimationGroupPrivate *QQuickSequentialAnimation::d_func()' takes.
  - Qt's 'QQuickSequentialAnimation::~QQuickSequentialAnimation()': the
    destructor: Python never removes a C++ QQuickSequentialAnimation.

  What has no ritual
  ------------------

  2 of the 12 functions Qt declares: 2 not a gap.

  What to expect
  --------------

  - The C++ QQuickSequentialAnimation is created at the first use, not by
    'QQuickSequentialAnimation(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++ QQuickSequentialAnimation.
  - Qt tells when it has removed the C++ QQuickSequentialAnimation. Every
    call on the cute object, and every use of it as an argument, then raises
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
    Calls Qt's 'QString QQuickSequentialAnimation::tr(const char *s, const
    char *c, int n)'.

    Qt's own words: https://doc.qt.io/qt-6/qquicksequentialanimation.html#tr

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
    #  QString QQuickSequentialAnimation::tr(const char *s, const char *c,
    #      int n)
    return Rituals.callFrom(
        'QtQuick', 'ritual_ZN25QQuickSequentialAnimation2trEPKcS1_i',
        CuteMixin._bytesOf(s), CuteMixin._bytesOf(c), n,
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QQuickSequentialAnimation'

  #  What C++ makes a QQuickSequentialAnimation of, unasked, where a
  #  QQuickSequentialAnimation is taken: the one argument of each constructor
  #  Qt does not declare 'explicit'. A call given one of these where a
  #  QQuickSequentialAnimation is taken makes one of it; see 'CuteSpace'.
  __implicit_from__ = ('QObject',)

  #  A C++ QQuickSequentialAnimation Python makes is of a Cute++ class, in
  #  which Python can take functions over. This ritual hands one over; see
  #  'CuteMixin._takeOver'.
  __take_ritual__ = 'ritual_take_QQuickSequentialAnimation'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def metaObject(self) -> Optional[QMetaObject]:
    """
    Calls Qt's 'const QMetaObject *QQuickSequentialAnimation::metaObject()
    const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquicksequentialanimation.html#metaObject

    Returns
    -------

    Optional[QMetaObject]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  const QMetaObject *QQuickSequentialAnimation::metaObject() const
    address = self.uglySide.call(
        'ritual_ZNK25QQuickSequentialAnimation10metaObjectEv',
    )
    from ..QtCore import QMetaObject
    return QMetaObject._cuteAt(address)

  def threadingModel(self) -> QQuickAbstractAnimation.ThreadingModel:
    """
    Calls Qt's 'ThreadingModel QQuickSequentialAnimation::threadingModel()
    const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquicksequentialanimation.html#threadingModel

    Returns
    -------

    QQuickAbstractAnimation.ThreadingModel
      The member standing for the number Qt gave back. For a number Qt gives
      no name it is the member without a name that
      'QQuickAbstractAnimation.ThreadingModel(number)' gives.
    """
    #  ThreadingModel QQuickSequentialAnimation::threadingModel() const
    ritual = 'ritual_ZNK25QQuickSequentialAnimation14threadingModelEv'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZNK25QQuickSequentialAnimation14threadingModelEv'
    return QQuickAbstractAnimation.ThreadingModel(self.uglySide.call(ritual))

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
    'QQuickSequentialAnimation::QQuickSequentialAnimation(QObject *parent)',
    which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qquicksequentialanimation.html

    Parameters
    ----------

    parent : Optional[QObject]
      Passed on as the address of its C++ object. None is passed on as no
      object. May be left out, as in Qt: it is then None.
    """
    #  QQuickSequentialAnimation::QQuickSequentialAnimation(QObject *parent)
    self._noteCreation(QQuickSequentialAnimation, lambda: Rituals.callFrom(
        'QtQuick', 'ritual_ZN25QQuickSequentialAnimationC1EP7QObject',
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

  def d_func(self) -> Optional[QQuickAnimationGroupPrivate]:
    """
    Calls Qt's 'QQuickAnimationGroupPrivate
    *QQuickSequentialAnimation::d_func()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquicksequentialanimation.html#d_func

    Returns
    -------

    Optional[QQuickAnimationGroupPrivate]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QQuickAnimationGroupPrivate *QQuickSequentialAnimation::d_func()
    address = self.uglySide.call(
        'ritual_ZN25QQuickSequentialAnimation6d_funcEv',
    )
    from . import QQuickAnimationGroupPrivate
    return QQuickAnimationGroupPrivate._cuteAt(address)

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
    *QQuickSequentialAnimation::transition(QQuickStateActions &actions,
    QQmlProperties &modified, TransitionDirection direction, QObject
    *defaultTarget)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquicksequentialanimation.html#transition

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
    #      *QQuickSequentialAnimation::transition(QQuickStateActions
    #      &actions, QQmlProperties &modified, TransitionDirection direction,
    #      QObject *defaultTarget)
    ritual = (
        'ritual_ZN25QQuickSequentialAnimation10transitionER5QListI17QQuickS'
        'tateActionERS0_I12QQmlPropertyEN23QQuickAbstractAnimation19Transit'
        'ionDirectionEP7QObject')
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZN25QQuickSequentialAnimation10transitionER5QListI17Q'
          'QuickStateActionERS0_I12QQmlPropertyEN23QQuickAbstractAnimation1'
          '9TransitionDirectionEP7QObject')
    address = self.uglySide.call(
        ritual,
        self._valueOf(actions), self._valueOf(modified), direction.value,
        self._addressOf(defaultTarget, 'QObject'),
    )
    from ..QtQml import QAbstractAnimationJob
    given = QAbstractAnimationJob._cuteAt(address)
    return given, actions, modified
