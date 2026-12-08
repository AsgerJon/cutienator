"""
QQuickSmoothedAnimationPrivate binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtQuick/6.12.0/QtQuick/private/qquicksmoothedanimation_p_p.h, Qt 6.12.0.
#  Changes made here are lost.
#
#  Qt means QQuickSmoothedAnimationPrivate to be private: it declares the
#  class in a header it calls private. cutienator does not care. Qt hands
#  objects of the class out all the same, and a class we are handed is a
#  class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.desc import Field
from worktoy.waitaminute import TypeException

from ..QtCore import QHash
from . import QQuickPropertyAnimationPrivate

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Never, Optional

  from . import QQuickSmoothedAnimation

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class QQuickSmoothedAnimationPrivate(QQuickPropertyAnimationPrivate):
  """
  The cute side of Qt's QQuickSmoothedAnimationPrivate: a plain Python object
  standing in front of one C++ QQuickSmoothedAnimationPrivate.

  It is built on the cute 'QQuickPropertyAnimationPrivate', as Qt's
  QQuickSmoothedAnimationPrivate is built on Qt's
  QQuickPropertyAnimationPrivate, and has everything that class has.

  What exists
  -----------

  Every function of Qt's QQuickSmoothedAnimationPrivate that has a ritual and
  that Python can call so far, 2 names in all: 'q_func',
  'updateRunningAnimations'. None can be made from Python: one comes out of a
  function of another class that gives one back. The data members of Qt's
  QQuickSmoothedAnimationPrivate that Python can read are attributes, 2 in
  all: 'anim', 'activeAnimations'; see the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'const QQuickSmoothedAnimation
    *QQuickSmoothedAnimationPrivate::q_func() const': takes in Python what
    'QQuickSmoothedAnimation *QQuickSmoothedAnimationPrivate::q_func()'
    takes.
  - Qt's 'QQuickSmoothedAnimationPrivate::~QQuickSmoothedAnimationPrivate()':
    the destructor: Python never removes a C++
    QQuickSmoothedAnimationPrivate.

  What has no ritual
  ------------------

  1 of the 5 functions Qt declares: 1 leans on 'vtable for
  QSmoothedAnimationTimer', which Qt's source does not mark for use from
  outside Qt and has no code for that could be taken.

  What to expect
  --------------

  - The C++ QQuickSmoothedAnimationPrivate is created at the first use, not
    by 'QQuickSmoothedAnimationPrivate(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++ QQuickSmoothedAnimationPrivate.
  - Each name of Qt's QQuickSmoothedAnimationPrivate that has no cute
    function yet, '__init__', holds a function that raises
    'NotImplementedError', and its docstring says why.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QQuickSmoothedAnimationPrivate'

  #  A C++ QQuickSmoothedAnimationPrivate Python makes is of a Cute++ class,
  #  in which Python can take functions over. This ritual hands one over; see
  #  'CuteMixin._takeOver'.
  __take_ritual__ = 'ritual_take_QQuickSmoothedAnimationPrivate'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QQuickSmoothedAnimationPrivate, each read and
  #  written by rituals of its own. A member that is a value of a class is
  #  read in place: what reading it gives stands for the member itself, so a
  #  change made through it changes this object, as in C++. One that cannot
  #  be changed has no function writing it, and writing it is refused.
  anim = Field()
  activeAnimations = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @anim.GET
  def _getAnim(self) -> Optional[QSmoothedAnimation]:
    """
    Reads Qt's data member 'QSmoothedAnimation *
    QQuickSmoothedAnimationPrivate::anim'.
    """
    #  reads the data member QSmoothedAnimation *
    #      QQuickSmoothedAnimationPrivate::anim
    address = self.uglySide.call(
        'ritual_get_30QQuickSmoothedAnimationPrivate4anim',
    )
    from . import QSmoothedAnimation
    return QSmoothedAnimation._cuteAt(address)

  @activeAnimations.GET
  def _getActiveAnimations(self) -> QHash[QQmlProperty, QSmoothedAnimation]:
    """
    Reads Qt's data member 'QHash<QQmlProperty, QSmoothedAnimation *>
    QQuickSmoothedAnimationPrivate::activeAnimations' in place: what it gives
    stands for the member itself, and a change made through it changes this
    QQuickSmoothedAnimationPrivate. It keeps this object alive while it is
    held.
    """
    #  reads the data member QHash<QQmlProperty, QSmoothedAnimation *>
    #      QQuickSmoothedAnimationPrivate::activeAnimations
    address = self.uglySide.call(
        'ritual_get_30QQuickSmoothedAnimationPrivate16activeAnimations',
    )
    from . import QSmoothedAnimation
    return QHash[QQmlProperty, QSmoothedAnimation]._cuteInside(address, self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @anim.SET
  def _setAnim(self, value: QSmoothedAnimation) -> None:
    """
    Writes Qt's data member 'QSmoothedAnimation *
    QQuickSmoothedAnimationPrivate::anim'. Anything but what the member holds
    is refused with 'TypeException'.
    """
    from . import QSmoothedAnimation
    if not isinstance(value, (QSmoothedAnimation, NoneType)):
      raise TypeException('anim', value, QSmoothedAnimation, NoneType)
    #  writes the data member QSmoothedAnimation *
    #      QQuickSmoothedAnimationPrivate::anim
    self.uglySide.call(
        'ritual_set_30QQuickSmoothedAnimationPrivate4anim',
        self._addressOf(value),
    )

  @activeAnimations.SET
  def _setActiveAnimations(
      self,
      value: QHash[QQmlProperty, QSmoothedAnimation],
  ) -> None:
    """
    Writes Qt's data member 'QHash<QQmlProperty, QSmoothedAnimation *>
    QQuickSmoothedAnimationPrivate::activeAnimations'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    from . import QSmoothedAnimation
    if isinstance(value, (list, tuple)):
      value = QHash[QQmlProperty, QSmoothedAnimation](value)
    if not isinstance(value, QHash[QQmlProperty, QSmoothedAnimation]):
      raise TypeException(
          'activeAnimations', value, QHash[QQmlProperty, QSmoothedAnimation])
    #  writes the data member QHash<QQmlProperty, QSmoothedAnimation *>
    #      QQuickSmoothedAnimationPrivate::activeAnimations
    self.uglySide.call(
        'ritual_set_30QQuickSmoothedAnimationPrivate16activeAnimations',
        self._valueOf(value),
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

  @staticmethod
  def __init__(*__, **_) -> Never:
    """
    Qt's 'QQuickSmoothedAnimationPrivate::QQuickSmoothedAnimationPrivate()':
    leans on 'vtable for QSmoothedAnimationTimer', which Qt's source does not
    mark for use from outside Qt and has no code for that could be taken.
    """
    raise NotImplementedError(
        "'QQuickSmoothedAnimationPrivate.__init__' has no cute function "
        "yet. Qt's "
        "'QQuickSmoothedAnimationPrivate::QQuickSmoothedAnimationPrivate()':"
        " leans on 'vtable for QSmoothedAnimationTimer', which Qt's source "
        "does not mark for use from outside Qt and has no code for that "
        "could be taken.")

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

  def q_func(self) -> Optional[QQuickSmoothedAnimation]:
    """
    Calls Qt's 'QQuickSmoothedAnimation
    *QQuickSmoothedAnimationPrivate::q_func()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquicksmoothedanimationprivate.html#q_func

    Returns
    -------

    Optional[QQuickSmoothedAnimation]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QQuickSmoothedAnimation *QQuickSmoothedAnimationPrivate::q_func()
    address = self.uglySide.call(
        'ritual_ZN30QQuickSmoothedAnimationPrivate6q_funcEv',
    )
    from . import QQuickSmoothedAnimation
    return QQuickSmoothedAnimation._cuteAt(address)

  def updateRunningAnimations(self) -> None:
    """
    Calls Qt's 'void
    QQuickSmoothedAnimationPrivate::updateRunningAnimations()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquicksmoothedanimationprivate.html
    """
    #  void QQuickSmoothedAnimationPrivate::updateRunningAnimations()
    self.uglySide.call(
        'ritual_ZN30QQuickSmoothedAnimationPrivate23updateRunningAnimations'
        'Ev',
    )
