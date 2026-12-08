"""
Qt3DInput::Input::AssignKeyboardFocusJob binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  Qt3DInput/6.12.0/Qt3DInput/private/assignkeyboardfocusjob_p.h, Qt 6.12.0.
#  Changes made here are lost.
#
#  Qt means Qt3DInput::Input::AssignKeyboardFocusJob to be private: it
#  declares the class in a header it calls private. cutienator does not care.
#  Qt hands objects of the class out all the same, and a class we are handed
#  is a class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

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


class AssignKeyboardFocusJob(Qt3DCore.QAspectJob):
  """
  The cute side of Qt's Qt3DInput::Input::AssignKeyboardFocusJob: a plain
  Python object standing in front of one C++
  Qt3DInput::Input::AssignKeyboardFocusJob.

  It is built on the cute 'Qt3DCore::QAspectJob', as Qt's
  Qt3DInput::Input::AssignKeyboardFocusJob is built on Qt's
  Qt3DCore::QAspectJob, and has everything that class has.

  What exists
  -----------

  Every function of Qt's Qt3DInput::Input::AssignKeyboardFocusJob that has a
  ritual and that Python can call so far, 2 names in all: 'setInputHandler',
  'run'. It can be made from Python, in 1 way; see '__init__'. The data
  members of Qt's Qt3DInput::Input::AssignKeyboardFocusJob that Python can
  read are attributes, 2 in all: 'm_inputHandler', 'm_keyboardDevice'; see
  the section 'NAMESPACE'.

  What has no ritual
  ------------------

  2 of the 5 functions Qt declares: 2 the compiler refuses its ritual as it
  would be written here.

  What to expect
  --------------

  - The C++ Qt3DInput::Input::AssignKeyboardFocusJob is created at the first
    use, not by 'Qt3DInput::Input::AssignKeyboardFocusJob(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++ Qt3DInput::Input::AssignKeyboardFocusJob.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'Qt3DInput::Input::AssignKeyboardFocusJob'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's Qt3DInput::Input::AssignKeyboardFocusJob, each
  #  read and written by rituals of its own. A member that is a value of a
  #  class is read in place: what reading it gives stands for the member
  #  itself, so a change made through it changes this object, as in C++. One
  #  that cannot be changed has no function writing it, and writing it is
  #  refused.
  m_inputHandler = Field()
  m_keyboardDevice = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_inputHandler.GET
  def _getM_inputHandler(self) -> Optional[Qt3DInput.Input.InputHandler]:
    """
    Reads Qt's data member 'Qt3DInput::Input::InputHandler *
    Qt3DInput::Input::AssignKeyboardFocusJob::m_inputHandler'.
    """
    #  reads the data member InputHandler *
    #      Qt3DInput::Input::AssignKeyboardFocusJob::m_inputHandler
    address = self.uglySide.call(
        'ritual_get_9Qt3DInput5Input22AssignKeyboardFocusJob14m_inputHandle'
        'r',
    )
    return Qt3DInput.Input.InputHandler._cuteAt(address)

  @m_keyboardDevice.GET
  def _getM_keyboardDevice(self) -> Qt3DCore.QNodeId:
    """
    Reads Qt's data member 'Qt3DCore::QNodeId
    Qt3DInput::Input::AssignKeyboardFocusJob::m_keyboardDevice'.
    """
    #  reads the data member const Qt3DCore::QNodeId
    #      Qt3DInput::Input::AssignKeyboardFocusJob::m_keyboardDevice
    address = self.uglySide.call(
        'ritual_get_9Qt3DInput5Input22AssignKeyboardFocusJob16m_keyboardDev'
        'ice',
    )
    return Qt3DCore.QNodeId._cuteOwning(address)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_inputHandler.SET
  def _setM_inputHandler(self, value: Qt3DInput.Input.InputHandler) -> None:
    """
    Writes Qt's data member 'Qt3DInput::Input::InputHandler *
    Qt3DInput::Input::AssignKeyboardFocusJob::m_inputHandler'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (Qt3DInput.Input.InputHandler, NoneType)):
      raise TypeException(
          'm_inputHandler', value, Qt3DInput.Input.InputHandler, NoneType)
    #  writes the data member InputHandler *
    #      Qt3DInput::Input::AssignKeyboardFocusJob::m_inputHandler
    self.uglySide.call(
        'ritual_set_9Qt3DInput5Input22AssignKeyboardFocusJob14m_inputHandle'
        'r',
        self._addressOf(value),
    )

  @overload(WAIT['Qt3DInput.Input.InputHandler'])
  @overload(NoneType)
  def setInputHandler(
      self,
      handler: Optional[Qt3DInput.Input.InputHandler],
  ) -> None:
    """
    Calls Qt's 'void
    Qt3DInput::Input::AssignKeyboardFocusJob::setInputHandler(InputHandler
    *handler)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3dinput-input-assignkeyboardfocusjob.html

    Parameters
    ----------

    handler : Optional[Qt3DInput.Input.InputHandler]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void Qt3DInput::Input::AssignKeyboardFocusJob::setInputHandler(
    #      InputHandler *handler)
    self.uglySide.call(
        'ritual_ZN9Qt3DInput5Input22AssignKeyboardFocusJob15setInputHandler'
        'EPNS0_12InputHandlerE',
        self._addressOf(handler),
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

  @overload(WAIT['Qt3DCore.QNodeId'])
  def __init__(self, keyboardDevice: Qt3DCore.QNodeId) -> None:
    """
    Notes what was given, for Qt's
    'Qt3DInput::Input::AssignKeyboardFocusJob::AssignKeyboardFocusJob(
    Qt3DCore::QNodeId keyboardDevice)', which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3dinput-input-assignkeyboardfocusjob.html

    Parameters
    ----------

    keyboardDevice : Qt3DCore.QNodeId
      Passed on as a value: Qt reads the C++ Qt3DCore::QNodeId, which stays
      Python's own.
    """
    #  Qt3DInput::Input::AssignKeyboardFocusJob::AssignKeyboardFocusJob(
    #      Qt3DCore::QNodeId keyboardDevice)
    self._noteCreation(AssignKeyboardFocusJob, lambda: Rituals.callFrom(
        'Qt3DInput',
        'ritual_ZN9Qt3DInput5Input22AssignKeyboardFocusJobC1EN8Qt3DCore7QNo'
        'deIdE',
        self._valueOf(keyboardDevice),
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

  def run(self) -> None:
    """
    Calls Qt's 'void Qt3DInput::Input::AssignKeyboardFocusJob::run()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3dinput-input-assignkeyboardfocusjob.html#run
    """
    #  void Qt3DInput::Input::AssignKeyboardFocusJob::run()
    ritual = 'ritual_ZN9Qt3DInput5Input22AssignKeyboardFocusJob3runEv'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZN9Qt3DInput5Input22AssignKeyboardFocusJob3runEv'
    self.uglySide.call(ritual)
