"""
Qt3DInput::Input::MouseDeviceFunctor binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  Qt3DInput/6.12.0/Qt3DInput/private/mousedevice_p.h, Qt 6.12.0. Changes
#  made here are lost.
#
#  Qt means Qt3DInput::Input::MouseDeviceFunctor to be private: it declares
#  the class in a header it calls private. cutienator does not care. Qt hands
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
from . import Qt3DInput

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Optional

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class MouseDeviceFunctor(Qt3DCore.QBackendNodeMapper):
  """
  The cute side of Qt's Qt3DInput::Input::MouseDeviceFunctor: a plain Python
  object standing in front of one C++ Qt3DInput::Input::MouseDeviceFunctor.

  It is built on the cute 'Qt3DCore::QBackendNodeMapper', as Qt's
  Qt3DInput::Input::MouseDeviceFunctor is built on Qt's
  Qt3DCore::QBackendNodeMapper, and has everything that class has.

  C++ hands a Qt3DInput::Input::MouseDeviceFunctor around as a copy, so every
  C++ Qt3DInput::Input::MouseDeviceFunctor behind a cute one is Python's own:
  it is removed, by the ritual named in '__delete_ritual__', when the cute
  object goes.

  What exists
  -----------

  Every function of Qt's Qt3DInput::Input::MouseDeviceFunctor that has a
  ritual and that Python can call so far, 3 names in all: 'create', 'get',
  'destroy'. It can be made from Python, in 2 ways; see '__init__'. The data
  members of Qt's Qt3DInput::Input::MouseDeviceFunctor that Python can read
  are attributes, 2 in all: 'm_inputAspect', 'm_handler'; see the section
  'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'Qt3DInput::Input::MouseDeviceFunctor::~MouseDeviceFunctor()': the
    destructor: Python removes its C++ Qt3DInput::Input::MouseDeviceFunctor
    by it, and has no other use for it.

  What to expect
  --------------

  - The C++ Qt3DInput::Input::MouseDeviceFunctor is created at the first use,
    not by 'Qt3DInput::Input::MouseDeviceFunctor(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a Qt3DInput::Input::MouseDeviceFunctor back gives a
    copy the ritual made for Python, in a new cute
    Qt3DInput::Input::MouseDeviceFunctor.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'Qt3DInput::Input::MouseDeviceFunctor'

  #  Qt's '~Qt3DInput::Input::MouseDeviceFunctor()'. Naming it makes this a
  #  value class: Python owns every C++ Qt3DInput::Input::MouseDeviceFunctor
  #  behind a cute one, and removes it by this ritual.
  __delete_ritual__ = 'ritual_ZN9Qt3DInput5Input18MouseDeviceFunctorD1Ev'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's Qt3DInput::Input::MouseDeviceFunctor, each read
  #  and written by rituals of its own. A member that is a value of a class
  #  is read in place: what reading it gives stands for the member itself, so
  #  a change made through it changes this object, as in C++. One that cannot
  #  be changed has no function writing it, and writing it is refused.
  m_inputAspect = Field()
  m_handler = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_inputAspect.GET
  def _getM_inputAspect(self) -> Optional[Qt3DInput.QInputAspect]:
    """
    Reads Qt's data member 'Qt3DInput::QInputAspect *
    Qt3DInput::Input::MouseDeviceFunctor::m_inputAspect'.
    """
    #  reads the data member QInputAspect *
    #      Qt3DInput::Input::MouseDeviceFunctor::m_inputAspect
    address = self.uglySide.call(
        'ritual_get_9Qt3DInput5Input18MouseDeviceFunctor13m_inputAspect',
    )
    return Qt3DInput.QInputAspect._cuteAt(address)

  @m_handler.GET
  def _getM_handler(self) -> Optional[Qt3DInput.Input.InputHandler]:
    """
    Reads Qt's data member 'Qt3DInput::Input::InputHandler *
    Qt3DInput::Input::MouseDeviceFunctor::m_handler'.
    """
    #  reads the data member InputHandler *
    #      Qt3DInput::Input::MouseDeviceFunctor::m_handler
    address = self.uglySide.call(
        'ritual_get_9Qt3DInput5Input18MouseDeviceFunctor9m_handler',
    )
    return Qt3DInput.Input.InputHandler._cuteAt(address)

  @overload(WAIT['Qt3DCore.QNodeId'])
  def create(self, id: Qt3DCore.QNodeId) -> Optional[Qt3DCore.QBackendNode]:
    """
    Calls Qt's 'Qt3DCore::QBackendNode
    *Qt3DInput::Input::MouseDeviceFunctor::create(Qt3DCore::QNodeId id)
    const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3dinput-input-mousedevicefunctor.html#create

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
    #      *Qt3DInput::Input::MouseDeviceFunctor::create(Qt3DCore::QNodeId
    #      id) const
    ritual = (
        'ritual_ZNK9Qt3DInput5Input18MouseDeviceFunctor6createEN8Qt3DCore7Q'
        'NodeIdE')
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZNK9Qt3DInput5Input18MouseDeviceFunctor6createEN8Qt3D'
          'Core7QNodeIdE')
    address = self.uglySide.call(ritual, self._valueOf(id))
    return Qt3DCore.QBackendNode._cuteAt(address)

  @overload(WAIT['Qt3DCore.QNodeId'])
  def get(self, id: Qt3DCore.QNodeId) -> Optional[Qt3DCore.QBackendNode]:
    """
    Calls Qt's 'Qt3DCore::QBackendNode
    *Qt3DInput::Input::MouseDeviceFunctor::get(Qt3DCore::QNodeId id) const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3dinput-input-mousedevicefunctor.html#get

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
    #      *Qt3DInput::Input::MouseDeviceFunctor::get(Qt3DCore::QNodeId id)
    #      const
    ritual = (
        'ritual_ZNK9Qt3DInput5Input18MouseDeviceFunctor3getEN8Qt3DCore7QNod'
        'eIdE')
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZNK9Qt3DInput5Input18MouseDeviceFunctor3getEN8Qt3DCor'
          'e7QNodeIdE')
    address = self.uglySide.call(ritual, self._valueOf(id))
    return Qt3DCore.QBackendNode._cuteAt(address)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_inputAspect.SET
  def _setM_inputAspect(self, value: Qt3DInput.QInputAspect) -> None:
    """
    Writes Qt's data member 'Qt3DInput::QInputAspect *
    Qt3DInput::Input::MouseDeviceFunctor::m_inputAspect'. Anything but what
    the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (Qt3DInput.QInputAspect, NoneType)):
      raise TypeException(
          'm_inputAspect', value, Qt3DInput.QInputAspect, NoneType)
    #  writes the data member QInputAspect *
    #      Qt3DInput::Input::MouseDeviceFunctor::m_inputAspect
    self.uglySide.call(
        'ritual_set_9Qt3DInput5Input18MouseDeviceFunctor13m_inputAspect',
        self._addressOf(value),
    )

  @m_handler.SET
  def _setM_handler(self, value: Qt3DInput.Input.InputHandler) -> None:
    """
    Writes Qt's data member 'Qt3DInput::Input::InputHandler *
    Qt3DInput::Input::MouseDeviceFunctor::m_handler'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (Qt3DInput.Input.InputHandler, NoneType)):
      raise TypeException(
          'm_handler', value, Qt3DInput.Input.InputHandler, NoneType)
    #  writes the data member InputHandler *
    #      Qt3DInput::Input::MouseDeviceFunctor::m_handler
    self.uglySide.call(
        'ritual_set_9Qt3DInput5Input18MouseDeviceFunctor9m_handler',
        self._addressOf(value),
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __copy__(self) -> MouseDeviceFunctor:
    """
    Gives a new Qt3DInput::Input::MouseDeviceFunctor made by Qt's copy
    constructor: a C++ Qt3DInput::Input::MouseDeviceFunctor of its own, which
    Python owns, holding what this one holds.
    """
    return MouseDeviceFunctor(self)

  def __deepcopy__(self, memo: dict) -> MouseDeviceFunctor:
    """As '__copy__': C++ copies a Qt3DInput::Input::MouseDeviceFunctor whole."""
    return MouseDeviceFunctor(self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload(
      WAIT['Qt3DInput.QInputAspect'], WAIT['Qt3DInput.Input.InputHandler'],
  )
  @overload(WAIT['Qt3DInput.QInputAspect'], NoneType)
  @overload(NoneType, WAIT['Qt3DInput.Input.InputHandler'])
  @overload(NoneType, NoneType)
  def __init__(
      self,
      inputAspect: Optional[Qt3DInput.QInputAspect],
      handler: Optional[Qt3DInput.Input.InputHandler],
  ) -> None:
    """
    Notes what was given, for Qt's
    'Qt3DInput::Input::MouseDeviceFunctor::MouseDeviceFunctor(Qt3DInput::
    QInputAspect *inputAspect, InputHandler *handler)', which is called at
    the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3dinput-input-mousedevicefunctor.html

    Parameters
    ----------

    inputAspect : Optional[Qt3DInput.QInputAspect]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    handler : Optional[Qt3DInput.Input.InputHandler]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  Qt3DInput::Input::MouseDeviceFunctor::MouseDeviceFunctor(
    #      Qt3DInput::QInputAspect *inputAspect, InputHandler *handler)
    self._noteCreation(MouseDeviceFunctor, lambda: Rituals.callFrom(
        'Qt3DInput',
        'ritual_ZN9Qt3DInput5Input18MouseDeviceFunctorC1EPNS_12QInputAspect'
        'EPNS0_12InputHandlerE',
        self._addressOf(inputAspect), self._addressOf(handler),
    ))

  @overload(THIS)
  def __init__(self, other: MouseDeviceFunctor) -> None:
    """
    Notes what was given, for Qt's
    'Qt3DInput::Input::MouseDeviceFunctor::MouseDeviceFunctor(const
    Qt3DInput::Input::MouseDeviceFunctor &other)', which is called at the
    first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3dinput-input-mousedevicefunctor.html

    Parameters
    ----------

    other : MouseDeviceFunctor
      Passed on as a value: Qt reads the C++
      Qt3DInput::Input::MouseDeviceFunctor, which stays Python's own.
    """
    #  Qt3DInput::Input::MouseDeviceFunctor::MouseDeviceFunctor(const
    #      Qt3DInput::Input::MouseDeviceFunctor &other)
    self._noteCreation(MouseDeviceFunctor, lambda: Rituals.callFrom(
        'Qt3DInput', 'ritual_ZN9Qt3DInput5Input18MouseDeviceFunctorC1ERKS1_',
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
    Qt3DInput::Input::MouseDeviceFunctor::destroy(Qt3DCore::QNodeId id)
    const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3dinput-input-mousedevicefunctor.html#destroy

    Parameters
    ----------

    id : Qt3DCore.QNodeId
      Passed on as a value: Qt reads the C++ Qt3DCore::QNodeId, which stays
      Python's own.
    """
    #  void Qt3DInput::Input::MouseDeviceFunctor::destroy(Qt3DCore::QNodeId
    #      id) const
    ritual = (
        'ritual_ZNK9Qt3DInput5Input18MouseDeviceFunctor7destroyEN8Qt3DCore7'
        'QNodeIdE')
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZNK9Qt3DInput5Input18MouseDeviceFunctor7destroyEN8Qt3'
          'DCore7QNodeIdE')
    self.uglySide.call(ritual, self._valueOf(id))
