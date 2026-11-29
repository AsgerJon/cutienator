"""
QSmoothedAnimationTimer binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtQuick/6.12.0/QtQuick/private/qquicksmoothedanimation_p_p.h, Qt 6.12.0.
#  Changes made here are lost.
#
#  Qt means QSmoothedAnimationTimer to be private: it declares the class in a
#  header it calls private. cutienator does not care. Qt hands objects of the
#  class out all the same, and a class we are handed is a class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.desc import Field
from worktoy.waitaminute import TypeException

from ..QtCore import QTimer

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Never, Optional

  from ..QtCore import QMetaObject

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class QSmoothedAnimationTimer(QTimer):
  """
  The cute side of Qt's QSmoothedAnimationTimer: a plain Python object
  standing in front of one C++ QSmoothedAnimationTimer.

  It is built on the cute 'QTimer', as Qt's QSmoothedAnimationTimer is built
  on Qt's QTimer, and has everything that class has.

  What exists
  -----------

  Every function of Qt's QSmoothedAnimationTimer that has a ritual and that
  Python can call so far, 2 names in all: 'metaObject', 'stopAnimation'. None
  can be made from Python: one comes out of a function of another class that
  gives one back. The data members of Qt's QSmoothedAnimationTimer that
  Python can read are attributes, 1 in all: 'm_animation'; see the section
  'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'void *QSmoothedAnimationTimer::qt_metacast(const char *a0)': one of
    Qt's own inner workings.
  - Qt's 'int QSmoothedAnimationTimer::qt_metacall(QMetaObject::Call a0, int
    a1, void **a2)': one of Qt's own inner workings.
  - Qt's 'QSmoothedAnimationTimer::~QSmoothedAnimationTimer()': the
    destructor: Python never removes a C++ QSmoothedAnimationTimer.

  What has no ritual
  ------------------

  4 of the 9 functions Qt declares: 2 not a gap; 2 leans on
  'QSmoothedAnimationTimer.

  What to expect
  --------------

  - The C++ QSmoothedAnimationTimer is created at the first use, not by
    'QSmoothedAnimationTimer(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++ QSmoothedAnimationTimer.
  - Qt tells when it has removed the C++ QSmoothedAnimationTimer. Every call
    on the cute object, and every use of it as an argument, then raises
    'RuntimeError', and nothing reaches C++.
  - Each name of Qt's QSmoothedAnimationTimer that has no cute function yet,
    '__init__', holds a function that raises 'NotImplementedError', and its
    docstring says why.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QSmoothedAnimationTimer'

  #  A C++ QSmoothedAnimationTimer Python makes is of a C++ class of ours, in
  #  which Python can take functions over. This ritual hands one over; see
  #  'CuteMixin._takeOver'.
  __take_ritual__ = 'ritual_take_QSmoothedAnimationTimer'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QSmoothedAnimationTimer, each read and written
  #  by rituals of its own. A member that is a value of a class is read in
  #  place: what reading it gives stands for the member itself, so a change
  #  made through it changes this object, as in C++. One that cannot be
  #  changed has no function writing it, and writing it is refused.
  m_animation = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_animation.GET
  def _getM_animation(self) -> Optional[QSmoothedAnimation]:
    """
    Reads Qt's data member 'QSmoothedAnimation *
    QSmoothedAnimationTimer::m_animation'.
    """
    #  reads the data member QSmoothedAnimation *
    #      QSmoothedAnimationTimer::m_animation
    address = self.uglySide.call(
        'ritual_get_23QSmoothedAnimationTimer11m_animation',
    )
    from . import QSmoothedAnimation
    return QSmoothedAnimation._cuteAt(address)

  def metaObject(self) -> Optional[QMetaObject]:
    """
    Calls Qt's 'const QMetaObject *QSmoothedAnimationTimer::metaObject()
    const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qsmoothedanimationtimer.html#metaObject

    Returns
    -------

    Optional[QMetaObject]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  const QMetaObject *QSmoothedAnimationTimer::metaObject() const
    address = self.uglySide.call(
        'ritual_ZNK23QSmoothedAnimationTimer10metaObjectEv',
    )
    from ..QtCore import QMetaObject
    return QMetaObject._cuteAt(address)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_animation.SET
  def _setM_animation(self, value: QSmoothedAnimation) -> None:
    """
    Writes Qt's data member 'QSmoothedAnimation *
    QSmoothedAnimationTimer::m_animation'. Anything but what the member holds
    is refused with 'TypeException'.
    """
    from . import QSmoothedAnimation
    if not isinstance(value, (QSmoothedAnimation, NoneType)):
      raise TypeException('m_animation', value, QSmoothedAnimation, NoneType)
    #  writes the data member QSmoothedAnimation *
    #      QSmoothedAnimationTimer::m_animation
    self.uglySide.call(
        'ritual_set_23QSmoothedAnimationTimer11m_animation',
        self._addressOf(value),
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
    Qt's 'QSmoothedAnimationTimer::QSmoothedAnimationTimer(QSmoothedAnimation
    *animation, QObject *parent)': leans on
    'QSmoothedAnimationTimer::qt_metacall(QMetaObject::Call, int, void**)',
    which Qt's source does not mark for use from outside Qt and has no code
    for that could be taken.
    """
    raise NotImplementedError(
        "'QSmoothedAnimationTimer.__init__' has no cute function yet. Qt's "
        "'QSmoothedAnimationTimer::QSmoothedAnimationTimer(QSmoothedAnimatio"
        "n *animation, QObject *parent)': leans on "
        "'QSmoothedAnimationTimer::qt_metacall(QMetaObject::Call, int, "
        "void**)', which Qt's source does not mark for use from outside Qt "
        "and has no code for that could be taken.")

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

  def stopAnimation(self) -> None:
    """
    Calls Qt's 'void QSmoothedAnimationTimer::stopAnimation()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qsmoothedanimationtimer.html#stopAnimation
    """
    #  void QSmoothedAnimationTimer::stopAnimation()
    self.uglySide.call('ritual_ZN23QSmoothedAnimationTimer13stopAnimationEv')
