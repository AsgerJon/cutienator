"""
Qt3DInput::Input::PhysicalDeviceProxyNodeFunctor binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  Qt3DInput/6.12.0/Qt3DInput/private/physicaldeviceproxy_p.h, Qt 6.12.0.
#  Changes made here are lost.
#
#  Qt means Qt3DInput::Input::PhysicalDeviceProxyNodeFunctor to be private:
#  it declares the class in a header it calls private. cutienator does not
#  care. Qt hands objects of the class out all the same, and a class we are
#  handed is a class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.waitaminute import TypeException

from ..cute import WAIT
from ..occult import Rituals
from ..Qt3DCore import Qt3DCore
from . import Qt3DInput

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Optional

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class PhysicalDeviceProxyNodeFunctor(Qt3DCore.QBackendNodeMapper):
  """
  The cute side of Qt's Qt3DInput::Input::PhysicalDeviceProxyNodeFunctor: a
  plain Python object standing in front of one C++
  Qt3DInput::Input::PhysicalDeviceProxyNodeFunctor.

  It is built on the cute 'Qt3DCore::QBackendNodeMapper', as Qt's
  Qt3DInput::Input::PhysicalDeviceProxyNodeFunctor is built on Qt's
  Qt3DCore::QBackendNodeMapper, and has everything that class has.

  C++ hands a Qt3DInput::Input::PhysicalDeviceProxyNodeFunctor around as a
  copy, so every C++ Qt3DInput::Input::PhysicalDeviceProxyNodeFunctor behind
  a cute one is Python's own: it is removed, by the ritual named in
  '__delete_ritual__', when the cute object goes.

  What exists
  -----------

  Every function of Qt's Qt3DInput::Input::PhysicalDeviceProxyNodeFunctor
  that has a ritual and that Python can call so far, 3 names in all:
  'create', 'get', 'destroy'. It can be made from Python, in 2 ways; see
  '__init__'. The data members of Qt's
  Qt3DInput::Input::PhysicalDeviceProxyNodeFunctor that Python can read are
  attributes, 1 in all: 'm_manager'; see the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'Qt3DInput::Input::PhysicalDeviceProxyNodeFunctor::
    ~PhysicalDeviceProxyNodeFunctor()': the destructor: Python removes its
    C++ Qt3DInput::Input::PhysicalDeviceProxyNodeFunctor by it, and has no
    other use for it.

  What to expect
  --------------

  - The C++ Qt3DInput::Input::PhysicalDeviceProxyNodeFunctor is created at
    the first use, not by
    'Qt3DInput::Input::PhysicalDeviceProxyNodeFunctor(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a Qt3DInput::Input::PhysicalDeviceProxyNodeFunctor back
    gives a copy the ritual made for Python, in a new cute
    Qt3DInput::Input::PhysicalDeviceProxyNodeFunctor.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'Qt3DInput::Input::PhysicalDeviceProxyNodeFunctor'

  #  Qt's '~Qt3DInput::Input::PhysicalDeviceProxyNodeFunctor()'. Naming it
  #  makes this a value class: Python owns every C++
  #  Qt3DInput::Input::PhysicalDeviceProxyNodeFunctor behind a cute one, and
  #  removes it by this ritual.
  __delete_ritual__ = (
      'ritual_ZN9Qt3DInput5Input30PhysicalDeviceProxyNodeFunctorD1Ev')

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's
  #  Qt3DInput::Input::PhysicalDeviceProxyNodeFunctor, each read and written
  #  by rituals of its own. A member that is a value of a class is read in
  #  place: what reading it gives stands for the member itself, so a change
  #  made through it changes this object, as in C++. One that cannot be
  #  changed has no function writing it, and writing it is refused.
  m_manager = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_manager.GET
  def _getM_manager(
      self,
  ) -> Optional[Qt3DInput.Input.PhysicalDeviceProxyManager]:
    """
    Reads Qt's data member 'Qt3DInput::Input::PhysicalDeviceProxyManager *
    Qt3DInput::Input::PhysicalDeviceProxyNodeFunctor::m_manager'.
    """
    #  reads the data member PhysicalDeviceProxyManager *
    #      Qt3DInput::Input::PhysicalDeviceProxyNodeFunctor::m_manager
    address = self.uglySide.call(
        'ritual_get_9Qt3DInput5Input30PhysicalDeviceProxyNodeFunctor9m_mana'
        'ger',
    )
    return Qt3DInput.Input.PhysicalDeviceProxyManager._cuteAt(address)

  @overload(WAIT['Qt3DCore.QNodeId'])
  def create(self, id: Qt3DCore.QNodeId) -> Optional[Qt3DCore.QBackendNode]:
    """
    Calls Qt's 'Qt3DCore::QBackendNode
    *Qt3DInput::Input::PhysicalDeviceProxyNodeFunctor::create(Qt3DCore::
    QNodeId id) const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3dinput-input-physicaldeviceproxynodefunctor.html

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
    #      *Qt3DInput::Input::PhysicalDeviceProxyNodeFunctor::create(
    #      Qt3DCore::QNodeId id) const
    address = self.uglySide.call(
        'ritual_ZNK9Qt3DInput5Input30PhysicalDeviceProxyNodeFunctor6createE'
        'N8Qt3DCore7QNodeIdE',
        self._valueOf(id),
    )
    return Qt3DCore.QBackendNode._cuteAt(address)

  @overload(WAIT['Qt3DCore.QNodeId'])
  def get(self, id: Qt3DCore.QNodeId) -> Optional[Qt3DCore.QBackendNode]:
    """
    Calls Qt's 'Qt3DCore::QBackendNode
    *Qt3DInput::Input::PhysicalDeviceProxyNodeFunctor::get(Qt3DCore::QNodeId
    id) const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3dinput-input-physicaldeviceproxynodefunctor.html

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
    #      *Qt3DInput::Input::PhysicalDeviceProxyNodeFunctor::get(Qt3DCore::
    #      QNodeId id) const
    address = self.uglySide.call(
        'ritual_ZNK9Qt3DInput5Input30PhysicalDeviceProxyNodeFunctor3getEN8Q'
        't3DCore7QNodeIdE',
        self._valueOf(id),
    )
    return Qt3DCore.QBackendNode._cuteAt(address)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_manager.SET
  def _setM_manager(
      self,
      value: Qt3DInput.Input.PhysicalDeviceProxyManager,
  ) -> None:
    """
    Writes Qt's data member 'Qt3DInput::Input::PhysicalDeviceProxyManager *
    Qt3DInput::Input::PhysicalDeviceProxyNodeFunctor::m_manager'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (Qt3DInput.Input.PhysicalDeviceProxyManager, NoneType)):
      raise TypeException(
          'm_manager', value, Qt3DInput.Input.PhysicalDeviceProxyManager, NoneType)
    #  writes the data member PhysicalDeviceProxyManager *
    #      Qt3DInput::Input::PhysicalDeviceProxyNodeFunctor::m_manager
    self.uglySide.call(
        'ritual_set_9Qt3DInput5Input30PhysicalDeviceProxyNodeFunctor9m_mana'
        'ger',
        self._addressOf(value),
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __copy__(self) -> PhysicalDeviceProxyNodeFunctor:
    """
    Gives a new Qt3DInput::Input::PhysicalDeviceProxyNodeFunctor made by Qt's
    copy constructor: a C++ Qt3DInput::Input::PhysicalDeviceProxyNodeFunctor
    of its own, which Python owns, holding what this one holds.
    """
    return PhysicalDeviceProxyNodeFunctor(self)

  def __deepcopy__(self, memo: dict) -> PhysicalDeviceProxyNodeFunctor:
    """As '__copy__': C++ copies a Qt3DInput::Input::PhysicalDeviceProxyNodeFunctor whole."""
    return PhysicalDeviceProxyNodeFunctor(self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload(WAIT['Qt3DInput.Input.PhysicalDeviceProxyManager'])
  @overload(NoneType)
  def __init__(
      self,
      manager: Optional[Qt3DInput.Input.PhysicalDeviceProxyManager],
  ) -> None:
    """
    Notes what was given, for Qt's
    'Qt3DInput::Input::PhysicalDeviceProxyNodeFunctor::
    PhysicalDeviceProxyNodeFunctor(PhysicalDeviceProxyManager *manager)',
    which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3dinput-input-physicaldeviceproxynodefunctor.html

    Parameters
    ----------

    manager : Optional[Qt3DInput.Input.PhysicalDeviceProxyManager]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  Qt3DInput::Input::PhysicalDeviceProxyNodeFunctor::
    #      PhysicalDeviceProxyNodeFunctor(PhysicalDeviceProxyManager
    #      *manager)
    self._noteCreation(
        PhysicalDeviceProxyNodeFunctor, lambda: Rituals.callFrom(
            'Qt3DInput',
            'ritual_ZN9Qt3DInput5Input30PhysicalDeviceProxyNodeFunctorC1EPN'
            'S0_26PhysicalDeviceProxyManagerE',
            self._addressOf(manager),
        ))

  @overload(THIS)
  def __init__(self, other: PhysicalDeviceProxyNodeFunctor) -> None:
    """
    Notes what was given, for Qt's
    'Qt3DInput::Input::PhysicalDeviceProxyNodeFunctor::
    PhysicalDeviceProxyNodeFunctor(const
    Qt3DInput::Input::PhysicalDeviceProxyNodeFunctor &other)', which is
    called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3dinput-input-physicaldeviceproxynodefunctor.html

    Parameters
    ----------

    other : PhysicalDeviceProxyNodeFunctor
      Passed on as a value: Qt reads the C++
      Qt3DInput::Input::PhysicalDeviceProxyNodeFunctor, which stays Python's
      own.
    """
    #  Qt3DInput::Input::PhysicalDeviceProxyNodeFunctor::
    #      PhysicalDeviceProxyNodeFunctor(const
    #      Qt3DInput::Input::PhysicalDeviceProxyNodeFunctor &other)
    self._noteCreation(
        PhysicalDeviceProxyNodeFunctor, lambda: Rituals.callFrom(
            'Qt3DInput',
            'ritual_ZN9Qt3DInput5Input30PhysicalDeviceProxyNodeFunctorC1ERK'
            'S1_',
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
    Qt3DInput::Input::PhysicalDeviceProxyNodeFunctor::destroy(Qt3DCore::
    QNodeId id) const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3dinput-input-physicaldeviceproxynodefunctor.html

    Parameters
    ----------

    id : Qt3DCore.QNodeId
      Passed on as a value: Qt reads the C++ Qt3DCore::QNodeId, which stays
      Python's own.
    """
    #  void Qt3DInput::Input::PhysicalDeviceProxyNodeFunctor::destroy(
    #      Qt3DCore::QNodeId id) const
    self.uglySide.call(
        'ritual_ZNK9Qt3DInput5Input30PhysicalDeviceProxyNodeFunctor7destroy'
        'EN8Qt3DCore7QNodeIdE',
        self._valueOf(id),
    )
