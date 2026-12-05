"""
QDeclarativeGeoMapItemTransitionManager binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtLocation/6.12.0/QtLocation/private/qdeclarativegeomapitemtransitionmanager_p.h,
#  Qt 6.12.0. Changes made here are lost.
#
#  Qt means QDeclarativeGeoMapItemTransitionManager to be private: it
#  declares the class in a header it calls private. cutienator does not care.
#  Qt hands objects of the class out all the same, and a class we are handed
#  is a class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.keenum import Kee
from worktoy.waitaminute import TypeException

from ..cute import CuteNum, WAIT
from ..occult import Rituals
from ..QtCore import QList
from ..QtQuick import QQuickTransitionManager

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Optional

  from ..QtCore import QObject
else:
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  QObject = WAIT['QObject']

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class QDeclarativeGeoMapItemTransitionManager(QQuickTransitionManager):
  """
  The cute side of Qt's QDeclarativeGeoMapItemTransitionManager: a plain
  Python object standing in front of one C++
  QDeclarativeGeoMapItemTransitionManager.

  It is built on the cute 'QQuickTransitionManager', as Qt's
  QDeclarativeGeoMapItemTransitionManager is built on Qt's
  QQuickTransitionManager, and has everything that class has.

  What exists
  -----------

  Every function of Qt's QDeclarativeGeoMapItemTransitionManager that has a
  ritual and that Python can call so far, 7 names in all: 'transitionEnter',
  'transitionExit', 'prepareEnterTransition', 'prepareExitTransition',
  'finalizeEnterTransition', 'finalizeExitTransition', 'finished'. It can be
  made from Python, in 1 way; see '__init__'. The data members of Qt's
  QDeclarativeGeoMapItemTransitionManager that Python can read are
  attributes, 5 in all: 'm_mapItem', 'm_view', 'enterActions', 'exitActions',
  'm_transitionState'; see the section 'NAMESPACE'.

  What to expect
  --------------

  - The C++ QDeclarativeGeoMapItemTransitionManager is created at the first
    use, not by 'QDeclarativeGeoMapItemTransitionManager(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++ QDeclarativeGeoMapItemTransitionManager.
  """

  #  The enums Qt writes inside QDeclarativeGeoMapItemTransitionManager, each
  #  a class in here as in C++, and the names Qt has for the combinations of
  #  its flags enums.

  class TransitionState(CuteNum):
    """
    The enum 'QDeclarativeGeoMapItemTransitionManager::TransitionState' of
    Qt, with the 3 names Qt gives in it.
    """

    NoTransition = Kee[int](0)
    EnterTransition = Kee[int](1)
    ExitTransition = Kee[int](2)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QDeclarativeGeoMapItemTransitionManager'

  #  What C++ makes a QDeclarativeGeoMapItemTransitionManager of, unasked,
  #  where a QDeclarativeGeoMapItemTransitionManager is taken: the one
  #  argument of each constructor Qt does not declare 'explicit'. A call
  #  given one of these where a QDeclarativeGeoMapItemTransitionManager is
  #  taken makes one of it; see 'CuteSpace'.
  __implicit_from__ = ('QObject',)

  #  A C++ QDeclarativeGeoMapItemTransitionManager Python makes is of a
  #  Cute++ class, in which Python can take functions over. This ritual hands
  #  one over; see 'CuteMixin._takeOver'.
  __take_ritual__ = 'ritual_take_QDeclarativeGeoMapItemTransitionManager'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QDeclarativeGeoMapItemTransitionManager, each
  #  read and written by rituals of its own. A member that is a value of a
  #  class is read in place: what reading it gives stands for the member
  #  itself, so a change made through it changes this object, as in C++. One
  #  that cannot be changed has no function writing it, and writing it is
  #  refused.
  m_mapItem = Field()
  m_view = Field()
  enterActions = Field()
  exitActions = Field()
  m_transitionState = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_mapItem.GET
  def _getM_mapItem(self) -> Optional[QObject]:
    """
    Reads Qt's data member 'QObject *
    QDeclarativeGeoMapItemTransitionManager::m_mapItem'.
    """
    #  reads the data member QObject *
    #      QDeclarativeGeoMapItemTransitionManager::m_mapItem
    address = self.uglySide.call(
        'ritual_get_39QDeclarativeGeoMapItemTransitionManager9m_mapItem',
    )
    from ..QtCore import QObject
    return QObject._cuteAt(address)

  @m_view.GET
  def _getM_view(self) -> Optional[QDeclarativeGeoMapItemView]:
    """
    Reads Qt's data member 'QDeclarativeGeoMapItemView *
    QDeclarativeGeoMapItemTransitionManager::m_view'.
    """
    #  reads the data member QDeclarativeGeoMapItemView *
    #      QDeclarativeGeoMapItemTransitionManager::m_view
    address = self.uglySide.call(
        'ritual_get_39QDeclarativeGeoMapItemTransitionManager6m_view',
    )
    from . import QDeclarativeGeoMapItemView
    return QDeclarativeGeoMapItemView._cuteAt(address)

  @enterActions.GET
  def _getEnterActions(self) -> QList[QQuickStateAction]:
    """
    Reads Qt's data member 'QList<QQuickStateAction>
    QDeclarativeGeoMapItemTransitionManager::enterActions' in place: what it
    gives stands for the member itself, and a change made through it changes
    this QDeclarativeGeoMapItemTransitionManager. It keeps this object alive
    while it is held.
    """
    #  reads the data member QList<QQuickStateAction>
    #      QDeclarativeGeoMapItemTransitionManager::enterActions
    address = self.uglySide.call(
        'ritual_get_39QDeclarativeGeoMapItemTransitionManager12enterActions',
    )
    from ..QtQuick import QQuickStateAction
    return QList[QQuickStateAction]._cuteInside(address, self)

  @exitActions.GET
  def _getExitActions(self) -> QList[QQuickStateAction]:
    """
    Reads Qt's data member 'QList<QQuickStateAction>
    QDeclarativeGeoMapItemTransitionManager::exitActions' in place: what it
    gives stands for the member itself, and a change made through it changes
    this QDeclarativeGeoMapItemTransitionManager. It keeps this object alive
    while it is held.
    """
    #  reads the data member QList<QQuickStateAction>
    #      QDeclarativeGeoMapItemTransitionManager::exitActions
    address = self.uglySide.call(
        'ritual_get_39QDeclarativeGeoMapItemTransitionManager11exitActions',
    )
    from ..QtQuick import QQuickStateAction
    return QList[QQuickStateAction]._cuteInside(address, self)

  @m_transitionState.GET
  def _getM_transitionState(self) -> TransitionState:
    """
    Reads Qt's data member
    'QDeclarativeGeoMapItemTransitionManager::TransitionState
    QDeclarativeGeoMapItemTransitionManager::m_transitionState'.
    """
    #  reads the data member TransitionState
    #      QDeclarativeGeoMapItemTransitionManager::m_transitionState
    return QDeclarativeGeoMapItemTransitionManager.TransitionState(
        self.uglySide.call(
            'ritual_get_39QDeclarativeGeoMapItemTransitionManager17m_transi'
            'tionState',
        ))

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_mapItem.SET
  def _setM_mapItem(self, value: QObject) -> None:
    """
    Writes Qt's data member 'QObject *
    QDeclarativeGeoMapItemTransitionManager::m_mapItem'. Anything but what
    the member holds is refused with 'TypeException'.
    """
    from ..QtCore import QObject
    if not isinstance(value, (QObject, NoneType)):
      raise TypeException('m_mapItem', value, QObject, NoneType)
    #  writes the data member QObject *
    #      QDeclarativeGeoMapItemTransitionManager::m_mapItem
    self.uglySide.call(
        'ritual_set_39QDeclarativeGeoMapItemTransitionManager9m_mapItem',
        self._addressOf(value, 'QObject'),
    )

  @m_view.SET
  def _setM_view(self, value: QDeclarativeGeoMapItemView) -> None:
    """
    Writes Qt's data member 'QDeclarativeGeoMapItemView *
    QDeclarativeGeoMapItemTransitionManager::m_view'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    from . import QDeclarativeGeoMapItemView
    if not isinstance(value, (QDeclarativeGeoMapItemView, NoneType)):
      raise TypeException(
          'm_view', value, QDeclarativeGeoMapItemView, NoneType)
    #  writes the data member QDeclarativeGeoMapItemView *
    #      QDeclarativeGeoMapItemTransitionManager::m_view
    self.uglySide.call(
        'ritual_set_39QDeclarativeGeoMapItemTransitionManager6m_view',
        self._addressOf(value),
    )

  @enterActions.SET
  def _setEnterActions(self, value: QList[QQuickStateAction]) -> None:
    """
    Writes Qt's data member 'QList<QQuickStateAction>
    QDeclarativeGeoMapItemTransitionManager::enterActions'. Anything but what
    the member holds is refused with 'TypeException'.
    """
    from ..QtQuick import QQuickStateAction
    if isinstance(value, (list, tuple)):
      value = QList[QQuickStateAction](value)
    if not isinstance(value, QList[QQuickStateAction]):
      raise TypeException('enterActions', value, QList[QQuickStateAction])
    #  writes the data member QList<QQuickStateAction>
    #      QDeclarativeGeoMapItemTransitionManager::enterActions
    self.uglySide.call(
        'ritual_set_39QDeclarativeGeoMapItemTransitionManager12enterActions',
        self._valueOf(value),
    )

  @exitActions.SET
  def _setExitActions(self, value: QList[QQuickStateAction]) -> None:
    """
    Writes Qt's data member 'QList<QQuickStateAction>
    QDeclarativeGeoMapItemTransitionManager::exitActions'. Anything but what
    the member holds is refused with 'TypeException'.
    """
    from ..QtQuick import QQuickStateAction
    if isinstance(value, (list, tuple)):
      value = QList[QQuickStateAction](value)
    if not isinstance(value, QList[QQuickStateAction]):
      raise TypeException('exitActions', value, QList[QQuickStateAction])
    #  writes the data member QList<QQuickStateAction>
    #      QDeclarativeGeoMapItemTransitionManager::exitActions
    self.uglySide.call(
        'ritual_set_39QDeclarativeGeoMapItemTransitionManager11exitActions',
        self._valueOf(value),
    )

  @m_transitionState.SET
  def _setM_transitionState(self, value: TransitionState) -> None:
    """
    Writes Qt's data member
    'QDeclarativeGeoMapItemTransitionManager::TransitionState
    QDeclarativeGeoMapItemTransitionManager::m_transitionState'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, QDeclarativeGeoMapItemTransitionManager.TransitionState):
      raise TypeException(
          'm_transitionState', value, QDeclarativeGeoMapItemTransitionManager.TransitionState)
    #  writes the data member TransitionState
    #      QDeclarativeGeoMapItemTransitionManager::m_transitionState
    self.uglySide.call(
        'ritual_set_39QDeclarativeGeoMapItemTransitionManager17m_transition'
        'State',
        value.value,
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

  @overload(QObject)
  @overload(NoneType)
  def __init__(self, mapItem: Optional[QObject]) -> None:
    """
    Notes what was given, for Qt's 'QDeclarativeGeoMapItemTransitionManager::
    QDeclarativeGeoMapItemTransitionManager(QObject *mapItem)', which is
    called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qdeclarativegeomapitemtransitionmanager.html

    Parameters
    ----------

    mapItem : Optional[QObject]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  QDeclarativeGeoMapItemTransitionManager::
    #      QDeclarativeGeoMapItemTransitionManager(QObject *mapItem)
    self._noteCreation(
        QDeclarativeGeoMapItemTransitionManager, lambda: Rituals.callFrom(
            'QtLocation',
            'ritual_ZN39QDeclarativeGeoMapItemTransitionManagerC1EP7QObject',
            self._addressOf(mapItem, 'QObject'),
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

  def transitionEnter(self) -> None:
    """
    Calls Qt's 'void
    QDeclarativeGeoMapItemTransitionManager::transitionEnter()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qdeclarativegeomapitemtransitionmanager.html
    """
    #  void QDeclarativeGeoMapItemTransitionManager::transitionEnter()
    self.uglySide.call(
        'ritual_ZN39QDeclarativeGeoMapItemTransitionManager15transitionEnte'
        'rEv',
    )

  def transitionExit(self) -> None:
    """
    Calls Qt's 'void
    QDeclarativeGeoMapItemTransitionManager::transitionExit()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qdeclarativegeomapitemtransitionmanager.html
    """
    #  void QDeclarativeGeoMapItemTransitionManager::transitionExit()
    self.uglySide.call(
        'ritual_ZN39QDeclarativeGeoMapItemTransitionManager14transitionExit'
        'Ev',
    )

  def prepareEnterTransition(self) -> bool:
    """
    Calls Qt's 'bool
    QDeclarativeGeoMapItemTransitionManager::prepareEnterTransition()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qdeclarativegeomapitemtransitionmanager.html
    """
    #  bool QDeclarativeGeoMapItemTransitionManager::prepareEnterTransition()
    return self.uglySide.call(
        'ritual_ZN39QDeclarativeGeoMapItemTransitionManager22prepareEnterTr'
        'ansitionEv',
    )

  def prepareExitTransition(self) -> bool:
    """
    Calls Qt's 'bool
    QDeclarativeGeoMapItemTransitionManager::prepareExitTransition()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qdeclarativegeomapitemtransitionmanager.html
    """
    #  bool QDeclarativeGeoMapItemTransitionManager::prepareExitTransition()
    return self.uglySide.call(
        'ritual_ZN39QDeclarativeGeoMapItemTransitionManager21prepareExitTra'
        'nsitionEv',
    )

  def finalizeEnterTransition(self) -> None:
    """
    Calls Qt's 'void
    QDeclarativeGeoMapItemTransitionManager::finalizeEnterTransition()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qdeclarativegeomapitemtransitionmanager.html
    """
    #  void
    #      QDeclarativeGeoMapItemTransitionManager::finalizeEnterTransition()
    self.uglySide.call(
        'ritual_ZN39QDeclarativeGeoMapItemTransitionManager23finalizeEnterT'
        'ransitionEv',
    )

  def finalizeExitTransition(self) -> None:
    """
    Calls Qt's 'void
    QDeclarativeGeoMapItemTransitionManager::finalizeExitTransition()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qdeclarativegeomapitemtransitionmanager.html
    """
    #  void QDeclarativeGeoMapItemTransitionManager::finalizeExitTransition()
    self.uglySide.call(
        'ritual_ZN39QDeclarativeGeoMapItemTransitionManager22finalizeExitTr'
        'ansitionEv',
    )

  def finished(self) -> None:
    """
    Calls Qt's 'void QDeclarativeGeoMapItemTransitionManager::finished()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qdeclarativegeomapitemtransitionmanager.html
    """
    #  void QDeclarativeGeoMapItemTransitionManager::finished()
    ritual = 'ritual_ZN39QDeclarativeGeoMapItemTransitionManager8finishedEv'
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZN39QDeclarativeGeoMapItemTransitionManager8finishedE'
          'v')
    self.uglySide.call(ritual)
