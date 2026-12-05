"""
Qt3DLogic::Logic::HandlerFunctor binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  Qt3DLogic/6.12.0/Qt3DLogic/private/handler_p.h, Qt 6.12.0. Changes made
#  here are lost.
#
#  Qt means Qt3DLogic::Logic::HandlerFunctor to be private: it declares the
#  class in a header it calls private. cutienator does not care. Qt hands
#  objects of the class out all the same, and a class we are handed is a
#  class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.waitaminute import TypeException

from ..cute import WAIT
from ..occult import Rituals
from ..Qt3DCore import Qt3DCore
from . import Qt3DLogic

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Optional

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class HandlerFunctor(Qt3DCore.QBackendNodeMapper):
  """
  The cute side of Qt's Qt3DLogic::Logic::HandlerFunctor: a plain Python
  object standing in front of one C++ Qt3DLogic::Logic::HandlerFunctor.

  It is built on the cute 'Qt3DCore::QBackendNodeMapper', as Qt's
  Qt3DLogic::Logic::HandlerFunctor is built on Qt's
  Qt3DCore::QBackendNodeMapper, and has everything that class has.

  C++ hands a Qt3DLogic::Logic::HandlerFunctor around as a copy, so every C++
  Qt3DLogic::Logic::HandlerFunctor behind a cute one is Python's own: it is
  removed, by the ritual named in '__delete_ritual__', when the cute object
  goes.

  What exists
  -----------

  Every function of Qt's Qt3DLogic::Logic::HandlerFunctor that has a ritual
  and that Python can call so far, 3 names in all: 'create', 'get',
  'destroy'. It can be made from Python, in 2 ways; see '__init__'. The data
  members of Qt's Qt3DLogic::Logic::HandlerFunctor that Python can read are
  attributes, 1 in all: 'm_manager'; see the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'Qt3DLogic::Logic::HandlerFunctor::~HandlerFunctor()': the
    destructor: Python removes its C++ Qt3DLogic::Logic::HandlerFunctor by
    it, and has no other use for it.

  What to expect
  --------------

  - The C++ Qt3DLogic::Logic::HandlerFunctor is created at the first use, not
    by 'Qt3DLogic::Logic::HandlerFunctor(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a Qt3DLogic::Logic::HandlerFunctor back gives a copy
    the ritual made for Python, in a new cute
    Qt3DLogic::Logic::HandlerFunctor.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'Qt3DLogic::Logic::HandlerFunctor'

  #  Qt's '~Qt3DLogic::Logic::HandlerFunctor()'. Naming it makes this a value
  #  class: Python owns every C++ Qt3DLogic::Logic::HandlerFunctor behind a
  #  cute one, and removes it by this ritual.
  __delete_ritual__ = 'ritual_ZN9Qt3DLogic5Logic14HandlerFunctorD1Ev'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's Qt3DLogic::Logic::HandlerFunctor, each read and
  #  written by rituals of its own. A member that is a value of a class is
  #  read in place: what reading it gives stands for the member itself, so a
  #  change made through it changes this object, as in C++. One that cannot
  #  be changed has no function writing it, and writing it is refused.
  m_manager = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_manager.GET
  def _getM_manager(self) -> Optional[Qt3DLogic.Logic.Manager]:
    """
    Reads Qt's data member 'Qt3DLogic::Logic::Manager *
    Qt3DLogic::Logic::HandlerFunctor::m_manager'.
    """
    #  reads the data member Manager *
    #      Qt3DLogic::Logic::HandlerFunctor::m_manager
    address = self.uglySide.call(
        'ritual_get_9Qt3DLogic5Logic14HandlerFunctor9m_manager',
    )
    return Qt3DLogic.Logic.Manager._cuteAt(address)

  @overload(WAIT['Qt3DCore.QNodeId'])
  def create(self, id: Qt3DCore.QNodeId) -> Optional[Qt3DCore.QBackendNode]:
    """
    Calls Qt's 'Qt3DCore::QBackendNode
    *Qt3DLogic::Logic::HandlerFunctor::create(Qt3DCore::QNodeId id) const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3dlogic-logic-handlerfunctor.html#create

    Parameters
    ----------

    id : Qt3DCore.QNodeId
      Passed on as a value: Qt reads the C++ Qt3DCore::QNodeId, which stays
      Python's own.

    Returns
    -------

    Optional[Qt3DCore.QBackendNode]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  Qt3DCore::QBackendNode
    #      *Qt3DLogic::Logic::HandlerFunctor::create(Qt3DCore::QNodeId id)
    #      const
    ritual = (
        'ritual_ZNK9Qt3DLogic5Logic14HandlerFunctor6createEN8Qt3DCore7QNode'
        'IdE')
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZNK9Qt3DLogic5Logic14HandlerFunctor6createEN8Qt3DCore'
          '7QNodeIdE')
    address = self.uglySide.call(ritual, self._valueOf(id))
    return Qt3DCore.QBackendNode._cuteAt(address)

  @overload(WAIT['Qt3DCore.QNodeId'])
  def get(self, id: Qt3DCore.QNodeId) -> Optional[Qt3DCore.QBackendNode]:
    """
    Calls Qt's 'Qt3DCore::QBackendNode
    *Qt3DLogic::Logic::HandlerFunctor::get(Qt3DCore::QNodeId id) const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3dlogic-logic-handlerfunctor.html#get

    Parameters
    ----------

    id : Qt3DCore.QNodeId
      Passed on as a value: Qt reads the C++ Qt3DCore::QNodeId, which stays
      Python's own.

    Returns
    -------

    Optional[Qt3DCore.QBackendNode]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  Qt3DCore::QBackendNode
    #      *Qt3DLogic::Logic::HandlerFunctor::get(Qt3DCore::QNodeId id) const
    ritual = (
        'ritual_ZNK9Qt3DLogic5Logic14HandlerFunctor3getEN8Qt3DCore7QNodeIdE')
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZNK9Qt3DLogic5Logic14HandlerFunctor3getEN8Qt3DCore7QN'
          'odeIdE')
    address = self.uglySide.call(ritual, self._valueOf(id))
    return Qt3DCore.QBackendNode._cuteAt(address)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_manager.SET
  def _setM_manager(self, value: Qt3DLogic.Logic.Manager) -> None:
    """
    Writes Qt's data member 'Qt3DLogic::Logic::Manager *
    Qt3DLogic::Logic::HandlerFunctor::m_manager'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (Qt3DLogic.Logic.Manager, NoneType)):
      raise TypeException(
          'm_manager', value, Qt3DLogic.Logic.Manager, NoneType)
    #  writes the data member Manager *
    #      Qt3DLogic::Logic::HandlerFunctor::m_manager
    self.uglySide.call(
        'ritual_set_9Qt3DLogic5Logic14HandlerFunctor9m_manager',
        self._addressOf(value),
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __copy__(self) -> HandlerFunctor:
    """
    Gives a new Qt3DLogic::Logic::HandlerFunctor made by Qt's copy
    constructor: a C++ Qt3DLogic::Logic::HandlerFunctor of its own, which
    Python owns, holding what this one holds.
    """
    return HandlerFunctor(self)

  def __deepcopy__(self, memo: dict) -> HandlerFunctor:
    """As '__copy__': C++ copies a Qt3DLogic::Logic::HandlerFunctor whole."""
    return HandlerFunctor(self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload(WAIT['Qt3DLogic.Logic.Manager'])
  @overload(NoneType)
  def __init__(self, handler: Optional[Qt3DLogic.Logic.Manager]) -> None:
    """
    Notes what was given, for Qt's
    'Qt3DLogic::Logic::HandlerFunctor::HandlerFunctor(Manager *handler)',
    which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3dlogic-logic-handlerfunctor.html#HandlerFunctor

    Parameters
    ----------

    handler : Optional[Qt3DLogic.Logic.Manager]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  Qt3DLogic::Logic::HandlerFunctor::HandlerFunctor(Manager *handler)
    self._noteCreation(HandlerFunctor, lambda: Rituals.callFrom(
        'Qt3DLogic',
        'ritual_ZN9Qt3DLogic5Logic14HandlerFunctorC1EPNS0_7ManagerE',
        self._addressOf(handler),
    ))

  @overload(THIS)
  def __init__(self, other: HandlerFunctor) -> None:
    """
    Notes what was given, for Qt's
    'Qt3DLogic::Logic::HandlerFunctor::HandlerFunctor(const
    Qt3DLogic::Logic::HandlerFunctor &other)', which is called at the first
    use.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3dlogic-logic-handlerfunctor.html#HandlerFunctor

    Parameters
    ----------

    other : HandlerFunctor
      Passed on as a value: Qt reads the C++
      Qt3DLogic::Logic::HandlerFunctor, which stays Python's own.
    """
    #  Qt3DLogic::Logic::HandlerFunctor::HandlerFunctor(const
    #      Qt3DLogic::Logic::HandlerFunctor &other)
    self._noteCreation(HandlerFunctor, lambda: Rituals.callFrom(
        'Qt3DLogic', 'ritual_ZN9Qt3DLogic5Logic14HandlerFunctorC1ERKS1_',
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

  @overload(WAIT['Qt3DCore.QNodeId'])
  def destroy(self, id: Qt3DCore.QNodeId) -> None:
    """
    Calls Qt's 'void
    Qt3DLogic::Logic::HandlerFunctor::destroy(Qt3DCore::QNodeId id) const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3dlogic-logic-handlerfunctor.html#destroy

    Parameters
    ----------

    id : Qt3DCore.QNodeId
      Passed on as a value: Qt reads the C++ Qt3DCore::QNodeId, which stays
      Python's own.
    """
    #  void Qt3DLogic::Logic::HandlerFunctor::destroy(Qt3DCore::QNodeId id)
    #      const
    ritual = (
        'ritual_ZNK9Qt3DLogic5Logic14HandlerFunctor7destroyEN8Qt3DCore7QNod'
        'eIdE')
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZNK9Qt3DLogic5Logic14HandlerFunctor7destroyEN8Qt3DCor'
          'e7QNodeIdE')
    self.uglySide.call(ritual, self._valueOf(id))
