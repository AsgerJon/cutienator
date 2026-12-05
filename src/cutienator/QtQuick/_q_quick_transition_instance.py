"""
QQuickTransitionInstance binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtQuick/6.12.0/QtQuick/private/qquicktransition_p.h, Qt 6.12.0. Changes
#  made here are lost.
#
#  Qt means QQuickTransitionInstance to be private: it declares the class in
#  a header it calls private. cutienator does not care. Qt hands objects of
#  the class out all the same, and a class we are handed is a class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.waitaminute import TypeException

from ..cute import WAIT
from ..occult import Rituals
from ..QtQml import QAbstractAnimationJob, QAnimationJobChangeListener

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Optional

  from . import QQuickTransition
else:
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  QQuickTransition = WAIT['QQuickTransition']

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class QQuickTransitionInstance(QAnimationJobChangeListener):
  """
  The cute side of Qt's QQuickTransitionInstance: a plain Python object
  standing in front of one C++ QQuickTransitionInstance.

  It is built on the cute 'QAnimationJobChangeListener', as Qt's
  QQuickTransitionInstance is built on Qt's QAnimationJobChangeListener, and
  has everything that class has.

  C++ hands a QQuickTransitionInstance around as a copy, so every C++
  QQuickTransitionInstance behind a cute one is Python's own: it is removed,
  by the ritual named in '__delete_ritual__', when the cute object goes.

  What exists
  -----------

  Every function of Qt's QQuickTransitionInstance that has a ritual and that
  Python can call so far, 6 names in all: 'start', 'stop', 'complete',
  'isRunning', 'animationStateChanged', 'removeStateChangeListener'. It can
  be made from Python, in 2 ways; see '__init__'. The data members of Qt's
  QQuickTransitionInstance that Python can read are attributes, 1 in all:
  'm_anim'; see the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QQuickTransitionInstance::~QQuickTransitionInstance()': the
    destructor: Python removes its C++ QQuickTransitionInstance by it, and
    has no other use for it.

  What to expect
  --------------

  - The C++ QQuickTransitionInstance is created at the first use, not by
    'QQuickTransitionInstance(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a QQuickTransitionInstance back gives a copy the ritual
    made for Python, in a new cute QQuickTransitionInstance.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QQuickTransitionInstance'

  #  A C++ QQuickTransitionInstance Python makes is of a Cute++ class, in
  #  which Python can take functions over. This ritual hands one over; see
  #  'CuteMixin._takeOver'.
  __take_ritual__ = 'ritual_take_QQuickTransitionInstance'

  #  Qt's '~QQuickTransitionInstance()'. Naming it makes this a value class:
  #  Python owns every C++ QQuickTransitionInstance behind a cute one, and
  #  removes it by this ritual.
  __delete_ritual__ = 'ritual_ZN24QQuickTransitionInstanceD1Ev'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QQuickTransitionInstance, each read and written
  #  by rituals of its own. A member that is a value of a class is read in
  #  place: what reading it gives stands for the member itself, so a change
  #  made through it changes this object, as in C++. One that cannot be
  #  changed has no function writing it, and writing it is refused.
  m_anim = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_anim.GET
  def _getM_anim(self) -> Optional[QAbstractAnimationJob]:
    """
    Reads Qt's data member 'QAbstractAnimationJob *
    QQuickTransitionInstance::m_anim'.
    """
    #  reads the data member QAbstractAnimationJob *
    #      QQuickTransitionInstance::m_anim
    address = self.uglySide.call(
        'ritual_get_24QQuickTransitionInstance6m_anim',
    )
    return QAbstractAnimationJob._cuteAt(address)

  def isRunning(self) -> bool:
    """
    Calls Qt's 'bool QQuickTransitionInstance::isRunning() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquicktransitioninstance.html#isRunning
    """
    #  bool QQuickTransitionInstance::isRunning() const
    return self.uglySide.call(
        'ritual_ZNK24QQuickTransitionInstance9isRunningEv',
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_anim.SET
  def _setM_anim(self, value: QAbstractAnimationJob) -> None:
    """
    Writes Qt's data member 'QAbstractAnimationJob *
    QQuickTransitionInstance::m_anim'. Anything but what the member holds is
    refused with 'TypeException'.
    """
    if not isinstance(value, (QAbstractAnimationJob, NoneType)):
      raise TypeException('m_anim', value, QAbstractAnimationJob, NoneType)
    #  writes the data member QAbstractAnimationJob *
    #      QQuickTransitionInstance::m_anim
    self.uglySide.call(
        'ritual_set_24QQuickTransitionInstance6m_anim',
        self._addressOf(value, 'QAbstractAnimationJob'),
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __copy__(self) -> QQuickTransitionInstance:
    """
    Gives a new QQuickTransitionInstance made by Qt's copy constructor: a C++
    QQuickTransitionInstance of its own, which Python owns, holding what this
    one holds.
    """
    return QQuickTransitionInstance(self)

  def __deepcopy__(self, memo: dict) -> QQuickTransitionInstance:
    """As '__copy__': C++ copies a QQuickTransitionInstance whole."""
    return QQuickTransitionInstance(self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload(QQuickTransition, QAbstractAnimationJob)
  @overload(QQuickTransition, NoneType)
  @overload(NoneType, QAbstractAnimationJob)
  @overload(NoneType, NoneType)
  def __init__(
      self,
      transition: Optional[QQuickTransition],
      anim: Optional[QAbstractAnimationJob],
  ) -> None:
    """
    Notes what was given, for Qt's
    'QQuickTransitionInstance::QQuickTransitionInstance(QQuickTransition
    *transition, QAbstractAnimationJob *anim)', which is called at the first
    use.

    Qt's own words:
    https://doc.qt.io/qt-6/qquicktransitioninstance.html

    Parameters
    ----------

    transition : Optional[QQuickTransition]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    anim : Optional[QAbstractAnimationJob]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  QQuickTransitionInstance::QQuickTransitionInstance(QQuickTransition
    #      *transition, QAbstractAnimationJob *anim)
    self._noteCreation(QQuickTransitionInstance, lambda: Rituals.callFrom(
        'QtQuick',
        'ritual_ZN24QQuickTransitionInstanceC1EP16QQuickTransitionP21QAbstr'
        'actAnimationJob',
        self._addressOf(transition), self._addressOf(anim,
        'QAbstractAnimationJob'),
    ))

  @overload(THIS)
  def __init__(self, other: QQuickTransitionInstance) -> None:
    """
    Notes what was given, for Qt's
    'QQuickTransitionInstance::QQuickTransitionInstance(const
    QQuickTransitionInstance &other)', which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qquicktransitioninstance.html

    Parameters
    ----------

    other : QQuickTransitionInstance
      Passed on as a value: Qt reads the C++ QQuickTransitionInstance, which
      stays Python's own.
    """
    #  QQuickTransitionInstance::QQuickTransitionInstance(const
    #      QQuickTransitionInstance &other)
    self._noteCreation(QQuickTransitionInstance, lambda: Rituals.callFrom(
        'QtQuick', 'ritual_ZN24QQuickTransitionInstanceC1ERKS_',
        self._valueOf(other),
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

  def start(self) -> None:
    """
    Calls Qt's 'void QQuickTransitionInstance::start()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquicktransitioninstance.html#start
    """
    #  void QQuickTransitionInstance::start()
    self.uglySide.call('ritual_ZN24QQuickTransitionInstance5startEv')

  def stop(self) -> None:
    """
    Calls Qt's 'void QQuickTransitionInstance::stop()'.

    Qt's own words: https://doc.qt.io/qt-6/qquicktransitioninstance.html#stop
    """
    #  void QQuickTransitionInstance::stop()
    self.uglySide.call('ritual_ZN24QQuickTransitionInstance4stopEv')

  def complete(self) -> None:
    """
    Calls Qt's 'void QQuickTransitionInstance::complete()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquicktransitioninstance.html#complete
    """
    #  void QQuickTransitionInstance::complete()
    self.uglySide.call('ritual_ZN24QQuickTransitionInstance8completeEv')

  @overload(
      QAbstractAnimationJob, QAbstractAnimationJob.State,
      QAbstractAnimationJob.State,
  )
  @overload(
      NoneType, QAbstractAnimationJob.State, QAbstractAnimationJob.State,
  )
  def animationStateChanged(
      self,
      a0: Optional[QAbstractAnimationJob],
      newState: QAbstractAnimationJob.State,
      State: QAbstractAnimationJob.State,
  ) -> None:
    """
    Calls Qt's 'void
    QQuickTransitionInstance::animationStateChanged(QAbstractAnimationJob
    *a0, QAbstractAnimationJob::State a1, QAbstractAnimationJob::State a2)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquicktransitioninstance.html

    Parameters
    ----------

    a0 : Optional[QAbstractAnimationJob]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    newState : QAbstractAnimationJob.State
      Passed on as its number.

    State : QAbstractAnimationJob.State
      Passed on as its number.
    """
    #  void QQuickTransitionInstance::animationStateChanged(
    #      QAbstractAnimationJob *a0, QAbstractAnimationJob::State a1,
    #      QAbstractAnimationJob::State a2)
    ritual = (
        'ritual_ZN24QQuickTransitionInstance21animationStateChangedEP21QAbs'
        'tractAnimationJobNS0_5StateES2_')
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZN24QQuickTransitionInstance21animationStateChangedEP'
          '21QAbstractAnimationJobNS0_5StateES2_')
    self.uglySide.call(
        ritual,
        self._addressOf(a0, 'QAbstractAnimationJob'), newState.value,
        State.value,
    )

  def removeStateChangeListener(self) -> None:
    """
    Calls Qt's 'void QQuickTransitionInstance::removeStateChangeListener()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquicktransitioninstance.html
    """
    #  void QQuickTransitionInstance::removeStateChangeListener()
    self.uglySide.call(
        'ritual_ZN24QQuickTransitionInstance25removeStateChangeListenerEv',
    )
