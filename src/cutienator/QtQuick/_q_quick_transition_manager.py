"""
QQuickTransitionManager binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtQuick/6.12.0/QtQuick/private/qquicktransitionmanager_p_p.h, Qt 6.12.0.
#  Changes made here are lost.
#
#  Qt means QQuickTransitionManager to be private: it declares the class in a
#  header it calls private. cutienator does not care. Qt hands objects of the
#  class out all the same, and a class we are handed is a class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.waitaminute import TypeException

from ..cute import CuteMixin, MetaCute, WAIT
from ..occult import Rituals
from ..QtCore import QList

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Optional

  from ..QtCore import QObject
  from . import QQuickState, QQuickStateAction, QQuickTransition
else:
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  QObject = WAIT['QObject']
  QQuickState = WAIT['QQuickState']
  QQuickStateAction = WAIT['QQuickStateAction']
  QQuickTransition = WAIT['QQuickTransition']

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class QQuickTransitionManager(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's QQuickTransitionManager: a plain Python object
  standing in front of one C++ QQuickTransitionManager.

  What exists
  -----------

  Every function of Qt's QQuickTransitionManager that has a ritual and that
  Python can call so far, 6 names in all: 'isRunning', 'transition',
  'cancel', 'finished', 'complete', 'setState'. It can be made from Python,
  in 1 way; see '__init__'. The data members of Qt's QQuickTransitionManager
  that Python can read are attributes, 2 in all: 'm_selfDeletable', 'd'; see
  the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QQuickTransitionManager::~QQuickTransitionManager()': the
    destructor: Python never removes a C++ QQuickTransitionManager.
  - Qt's 'writes the data member QQuickTransitionManagerPrivate *
    QQuickTransitionManager::d': a data member of a type Python has no way to
    hand over yet.

  What has no ritual
  ------------------

  2 of the 10 functions Qt declares: 2 forbidden.

  What to expect
  --------------

  - The C++ QQuickTransitionManager is created at the first use, not by
    'QQuickTransitionManager(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++ QQuickTransitionManager.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QQuickTransitionManager'

  #  A C++ QQuickTransitionManager Python makes is of a Cute++ class, in
  #  which Python can take functions over. This ritual hands one over; see
  #  'CuteMixin._takeOver'.
  __take_ritual__ = 'ritual_take_QQuickTransitionManager'

  #  The functions Qt calls itself that QQuickTransitionManager is the first
  #  to declare. A class of a program built on it can write one anew, and Qt
  #  then calls that. For each name: the key C++ knows the function by, what
  #  it gives, and what it takes.
  __virtual_functions__ = {
      'finished': (
          ('_ZN23QQuickTransitionManager8finishedEv',
           ('nothing', 'nothing', ''),
           ()),
      ),
  }

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QQuickTransitionManager, each read and written
  #  by rituals of its own. A member that is a value of a class is read in
  #  place: what reading it gives stands for the member itself, so a change
  #  made through it changes this object, as in C++. One that cannot be
  #  changed has no function writing it, and writing it is refused.
  m_selfDeletable = Field()
  d = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_selfDeletable.GET
  def _getM_selfDeletable(self) -> SelfDeletable:
    """
    Reads Qt's data member 'SelfDeletable
    QQuickTransitionManager::m_selfDeletable' in place: what it gives stands
    for the member itself, and a change made through it changes this
    QQuickTransitionManager. It keeps this object alive while it is held.
    """
    #  reads the data member SelfDeletable
    #      QQuickTransitionManager::m_selfDeletable
    address = self.uglySide.call(
        'ritual_get_23QQuickTransitionManager15m_selfDeletable',
    )
    from ..QtQml import SelfDeletable
    return SelfDeletable._cuteInside(address, self)

  @d.GET
  def _getD(self) -> Optional[int]:
    """
    Reads Qt's data member 'QQuickTransitionManagerPrivate *
    QQuickTransitionManager::d'.
    """
    #  reads the data member QQuickTransitionManagerPrivate *
    #      QQuickTransitionManager::d
    return self.uglySide.call('ritual_get_23QQuickTransitionManager1d')

  def isRunning(self) -> bool:
    """
    Calls Qt's 'bool QQuickTransitionManager::isRunning() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquicktransitionmanager.html#isRunning
    """
    #  bool QQuickTransitionManager::isRunning() const
    return self.uglySide.call(
        'ritual_ZNK23QQuickTransitionManager9isRunningEv',
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_selfDeletable.SET
  def _setM_selfDeletable(self, value: SelfDeletable) -> None:
    """
    Writes Qt's data member 'SelfDeletable
    QQuickTransitionManager::m_selfDeletable'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    from ..QtQml import SelfDeletable
    if not isinstance(value, SelfDeletable):
      raise TypeException('m_selfDeletable', value, SelfDeletable)
    #  writes the data member SelfDeletable
    #      QQuickTransitionManager::m_selfDeletable
    self.uglySide.call(
        'ritual_set_23QQuickTransitionManager15m_selfDeletable',
        self._valueOf(value),
    )

  @overload(QQuickState)
  @overload(NoneType)
  def setState(self, s: Optional[QQuickState]) -> None:
    """
    Calls Qt's 'void QQuickTransitionManager::setState(QQuickState *a0)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquicktransitionmanager.html#setState

    Parameters
    ----------

    s : Optional[QQuickState]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QQuickTransitionManager::setState(QQuickState *a0)
    self.uglySide.call(
        'ritual_ZN23QQuickTransitionManager8setStateEP11QQuickState',
        self._addressOf(s),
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
    'QQuickTransitionManager::QQuickTransitionManager()', which is called at
    the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qquicktransitionmanager.html
    """
    #  QQuickTransitionManager::QQuickTransitionManager()
    self._noteCreation(QQuickTransitionManager, lambda: Rituals.callFrom(
        'QtQuick', 'ritual_ZN23QQuickTransitionManagerC1Ev',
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

  @overload(QList[QQuickStateAction], QQuickTransition)
  @overload(QList[QQuickStateAction], NoneType)
  @overload(QList[QQuickStateAction], QQuickTransition, QObject)
  @overload(QList[QQuickStateAction], QQuickTransition, NoneType)
  @overload(QList[QQuickStateAction], NoneType, QObject)
  @overload(QList[QQuickStateAction], NoneType, NoneType)
  def transition(
      self,
      list: QList[QQuickStateAction],
      transition: Optional[QQuickTransition],
      defaultTarget: Optional[QObject] = None,
  ) -> None:
    """
    Calls Qt's 'void QQuickTransitionManager::transition(const
    QList<QQuickStateAction> &a0, QQuickTransition *transition, QObject
    *defaultTarget)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquicktransitionmanager.html#transition

    Parameters
    ----------

    list : QList[QQuickStateAction]
      Passed on as a list of Qt: Qt reads the C++ list, which stays Python's
      own. A list or tuple of Python is made into one first, and refused when
      an element does not fit.

    transition : Optional[QQuickTransition]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    defaultTarget : Optional[QObject]
      Passed on as the address of its C++ object. None is passed on as no
      object. May be left out, as in Qt: it is then None.
    """
    #  void QQuickTransitionManager::transition(const
    #      QList<QQuickStateAction> &a0, QQuickTransition *transition,
    #      QObject *defaultTarget)
    self.uglySide.call(
        'ritual_ZN23QQuickTransitionManager10transitionERK5QListI17QQuickSt'
        'ateActionEP16QQuickTransitionP7QObject',
        self._valueOf(list), self._addressOf(transition),
        self._addressOf(defaultTarget, 'QObject'),
    )

  def cancel(self) -> None:
    """
    Calls Qt's 'void QQuickTransitionManager::cancel()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquicktransitionmanager.html#cancel
    """
    #  void QQuickTransitionManager::cancel()
    self.uglySide.call('ritual_ZN23QQuickTransitionManager6cancelEv')

  def finished(self) -> None:
    """
    Calls Qt's 'void QQuickTransitionManager::finished()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquicktransitionmanager.html#finished
    """
    #  void QQuickTransitionManager::finished()
    ritual = 'ritual_ZN23QQuickTransitionManager8finishedEv'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZN23QQuickTransitionManager8finishedEv'
    self.uglySide.call(ritual)

  def complete(self) -> None:
    """
    Calls Qt's 'void QQuickTransitionManager::complete()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquicktransitionmanager.html#complete
    """
    #  void QQuickTransitionManager::complete()
    self.uglySide.call('ritual_ZN23QQuickTransitionManager8completeEv')
