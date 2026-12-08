"""
Qt3DInput::Input::InputHandler binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  Qt3DInput/6.12.0/Qt3DInput/private/inputhandler_p.h, Qt 6.12.0. Changes
#  made here are lost.
#
#  Qt means Qt3DInput::Input::InputHandler to be private: it declares the
#  class in a header it calls private. cutienator does not care. Qt hands
#  objects of the class out all the same, and a class we are handed is a
#  class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.waitaminute import TypeException

from ..cute import CuteMixin, MetaCute, WAIT
from ..occult import Rituals
from ..QtCore import QList
from ..Qt3DCore import Qt3DCore
from . import Qt3DInput

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Never, Optional

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class InputHandler(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's Qt3DInput::Input::InputHandler: a plain Python object
  standing in front of one C++ Qt3DInput::Input::InputHandler.

  What exists
  -----------

  Every function of Qt's Qt3DInput::Input::InputHandler that has a ritual and
  that Python can call so far, 25 names in all: 'setScene',
  'keyboardDeviceManager', 'keyboardInputManager', 'mouseDeviceManager',
  'mouseInputManager', 'axisManager', 'axisAccumulatorManager',
  'actionManager', 'axisSettingManager', 'actionInputManager',
  'analogAxisInputManager', 'buttonAxisInputManager', 'inputChordManager',
  'inputSequenceManager', 'logicalDeviceManager',
  'genericDeviceBackendNodeManager', 'physicalDeviceProxyManager',
  'inputSettings', 'resetMouseAxisState', 'inputDeviceIntegrations',
  'addInputDeviceIntegration', 'setInputSettings', 'updateEventSource',
  'setEventFilterService', 'lookupActionInput'. It can be made from Python,
  in 1 way; see '__init__'. The data members of Qt's
  Qt3DInput::Input::InputHandler that Python can read are attributes, 21 in
  all: 'm_scene', 'm_keyboardDeviceManager', 'm_keyboardInputManager',
  'm_mouseDeviceManager', 'm_mouseInputManager', 'm_axisManager',
  'm_axisAccumulatorManager', 'm_actionManager', 'm_axisSettingManager',
  'm_actionInputManager', 'm_analogAxisInputManager',
  'm_buttonAxisInputManager', 'm_inputChordManager',
  'm_inputSequenceManager', 'm_logicalDeviceManager',
  'm_genericPhysicalDeviceBackendNodeManager',
  'm_physicalDeviceProxyManager', 'm_inputDeviceIntegrations', 'm_settings',
  'm_service', 'm_lastEventSource'; see the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'void
    Qt3DInput::Input::InputHandler::appendKeyboardDevice(HKeyboardDevice
    device)': takes a type Python has no way to hand over yet.
  - Qt's 'void
    Qt3DInput::Input::InputHandler::removeKeyboardDevice(HKeyboardDevice
    device)': takes a type Python has no way to hand over yet.
  - Qt's 'void Qt3DInput::Input::InputHandler::appendMouseDevice(HMouseDevice
    device)': takes a type Python has no way to hand over yet.
  - Qt's 'void Qt3DInput::Input::InputHandler::removeMouseDevice(HMouseDevice
    device)': takes a type Python has no way to hand over yet.
  - Qt's 'void Qt3DInput::Input::InputHandler::appendGenericDevice(
    HGenericDeviceBackendNode device)': takes a type Python has no way to
    hand over yet.
  - Qt's 'void Qt3DInput::Input::InputHandler::removeGenericDevice(
    HGenericDeviceBackendNode device)': takes a type Python has no way to
    hand over yet.

  What has no ritual
  ------------------

  5 of the 37 functions Qt declares: 3 Qt's library has no name for it, and
  its code in Qt's source does not compile apart from its file; 2 leans on
  'vtable for Qt3DInput.

  What to expect
  --------------

  - The C++ Qt3DInput::Input::InputHandler is created at the first use, not
    by 'Qt3DInput::Input::InputHandler(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++ Qt3DInput::Input::InputHandler.
  - Each name of Qt's Qt3DInput::Input::InputHandler that has no cute
    function yet, 'appendGenericDevice', 'appendKeyboardDevice',
    'appendMouseDevice', 'createPhysicalDevice', 'registerEventFilters',
    'removeGenericDevice', 'removeKeyboardDevice', 'removeMouseDevice',
    'unregisterEventFilters', holds a function that raises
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
  __qt_class__ = 'Qt3DInput::Input::InputHandler'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's Qt3DInput::Input::InputHandler, each read and
  #  written by rituals of its own. A member that is a value of a class is
  #  read in place: what reading it gives stands for the member itself, so a
  #  change made through it changes this object, as in C++. One that cannot
  #  be changed has no function writing it, and writing it is refused.
  m_scene = Field()
  m_keyboardDeviceManager = Field()
  m_keyboardInputManager = Field()
  m_mouseDeviceManager = Field()
  m_mouseInputManager = Field()
  m_axisManager = Field()
  m_axisAccumulatorManager = Field()
  m_actionManager = Field()
  m_axisSettingManager = Field()
  m_actionInputManager = Field()
  m_analogAxisInputManager = Field()
  m_buttonAxisInputManager = Field()
  m_inputChordManager = Field()
  m_inputSequenceManager = Field()
  m_logicalDeviceManager = Field()
  m_genericPhysicalDeviceBackendNodeManager = Field()
  m_physicalDeviceProxyManager = Field()
  m_inputDeviceIntegrations = Field()
  m_settings = Field()
  m_service = Field()
  m_lastEventSource = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_scene.GET
  def _getM_scene(self) -> Optional[Qt3DCore.QScene]:
    """
    Reads Qt's data member 'Qt3DCore::QScene *
    Qt3DInput::Input::InputHandler::m_scene'.
    """
    #  reads the data member Qt3DCore::QScene *
    #      Qt3DInput::Input::InputHandler::m_scene
    address = self.uglySide.call(
        'ritual_get_9Qt3DInput5Input12InputHandler7m_scene',
    )
    return Qt3DCore.QScene._cuteAt(address)

  @m_keyboardDeviceManager.GET
  def _getM_keyboardDeviceManager(
      self,
  ) -> Optional[Qt3DInput.Input.KeyboardDeviceManager]:
    """
    Reads Qt's data member 'Qt3DInput::Input::KeyboardDeviceManager *
    Qt3DInput::Input::InputHandler::m_keyboardDeviceManager'.
    """
    #  reads the data member KeyboardDeviceManager *
    #      Qt3DInput::Input::InputHandler::m_keyboardDeviceManager
    address = self.uglySide.call(
        'ritual_get_9Qt3DInput5Input12InputHandler23m_keyboardDeviceManager',
    )
    return Qt3DInput.Input.KeyboardDeviceManager._cuteAt(address)

  @m_keyboardInputManager.GET
  def _getM_keyboardInputManager(
      self,
  ) -> Optional[Qt3DInput.Input.KeyboardInputManager]:
    """
    Reads Qt's data member 'Qt3DInput::Input::KeyboardInputManager *
    Qt3DInput::Input::InputHandler::m_keyboardInputManager'.
    """
    #  reads the data member KeyboardInputManager *
    #      Qt3DInput::Input::InputHandler::m_keyboardInputManager
    address = self.uglySide.call(
        'ritual_get_9Qt3DInput5Input12InputHandler22m_keyboardInputManager',
    )
    return Qt3DInput.Input.KeyboardInputManager._cuteAt(address)

  @m_mouseDeviceManager.GET
  def _getM_mouseDeviceManager(
      self,
  ) -> Optional[Qt3DInput.Input.MouseDeviceManager]:
    """
    Reads Qt's data member 'Qt3DInput::Input::MouseDeviceManager *
    Qt3DInput::Input::InputHandler::m_mouseDeviceManager'.
    """
    #  reads the data member MouseDeviceManager *
    #      Qt3DInput::Input::InputHandler::m_mouseDeviceManager
    address = self.uglySide.call(
        'ritual_get_9Qt3DInput5Input12InputHandler20m_mouseDeviceManager',
    )
    return Qt3DInput.Input.MouseDeviceManager._cuteAt(address)

  @m_mouseInputManager.GET
  def _getM_mouseInputManager(
      self,
  ) -> Optional[Qt3DInput.Input.MouseInputManager]:
    """
    Reads Qt's data member 'Qt3DInput::Input::MouseInputManager *
    Qt3DInput::Input::InputHandler::m_mouseInputManager'.
    """
    #  reads the data member MouseInputManager *
    #      Qt3DInput::Input::InputHandler::m_mouseInputManager
    address = self.uglySide.call(
        'ritual_get_9Qt3DInput5Input12InputHandler19m_mouseInputManager',
    )
    return Qt3DInput.Input.MouseInputManager._cuteAt(address)

  @m_axisManager.GET
  def _getM_axisManager(self) -> Optional[Qt3DInput.Input.AxisManager]:
    """
    Reads Qt's data member 'Qt3DInput::Input::AxisManager *
    Qt3DInput::Input::InputHandler::m_axisManager'.
    """
    #  reads the data member AxisManager *
    #      Qt3DInput::Input::InputHandler::m_axisManager
    address = self.uglySide.call(
        'ritual_get_9Qt3DInput5Input12InputHandler13m_axisManager',
    )
    return Qt3DInput.Input.AxisManager._cuteAt(address)

  @m_axisAccumulatorManager.GET
  def _getM_axisAccumulatorManager(
      self,
  ) -> Optional[Qt3DInput.Input.AxisAccumulatorManager]:
    """
    Reads Qt's data member 'Qt3DInput::Input::AxisAccumulatorManager *
    Qt3DInput::Input::InputHandler::m_axisAccumulatorManager'.
    """
    #  reads the data member AxisAccumulatorManager *
    #      Qt3DInput::Input::InputHandler::m_axisAccumulatorManager
    address = self.uglySide.call(
        'ritual_get_9Qt3DInput5Input12InputHandler24m_axisAccumulatorManage'
        'r',
    )
    return Qt3DInput.Input.AxisAccumulatorManager._cuteAt(address)

  @m_actionManager.GET
  def _getM_actionManager(self) -> Optional[Qt3DInput.Input.ActionManager]:
    """
    Reads Qt's data member 'Qt3DInput::Input::ActionManager *
    Qt3DInput::Input::InputHandler::m_actionManager'.
    """
    #  reads the data member ActionManager *
    #      Qt3DInput::Input::InputHandler::m_actionManager
    address = self.uglySide.call(
        'ritual_get_9Qt3DInput5Input12InputHandler15m_actionManager',
    )
    return Qt3DInput.Input.ActionManager._cuteAt(address)

  @m_axisSettingManager.GET
  def _getM_axisSettingManager(
      self,
  ) -> Optional[Qt3DInput.Input.AxisSettingManager]:
    """
    Reads Qt's data member 'Qt3DInput::Input::AxisSettingManager *
    Qt3DInput::Input::InputHandler::m_axisSettingManager'.
    """
    #  reads the data member AxisSettingManager *
    #      Qt3DInput::Input::InputHandler::m_axisSettingManager
    address = self.uglySide.call(
        'ritual_get_9Qt3DInput5Input12InputHandler20m_axisSettingManager',
    )
    return Qt3DInput.Input.AxisSettingManager._cuteAt(address)

  @m_actionInputManager.GET
  def _getM_actionInputManager(
      self,
  ) -> Optional[Qt3DInput.Input.ActionInputManager]:
    """
    Reads Qt's data member 'Qt3DInput::Input::ActionInputManager *
    Qt3DInput::Input::InputHandler::m_actionInputManager'.
    """
    #  reads the data member ActionInputManager *
    #      Qt3DInput::Input::InputHandler::m_actionInputManager
    address = self.uglySide.call(
        'ritual_get_9Qt3DInput5Input12InputHandler20m_actionInputManager',
    )
    return Qt3DInput.Input.ActionInputManager._cuteAt(address)

  @m_analogAxisInputManager.GET
  def _getM_analogAxisInputManager(
      self,
  ) -> Optional[Qt3DInput.Input.AnalogAxisInputManager]:
    """
    Reads Qt's data member 'Qt3DInput::Input::AnalogAxisInputManager *
    Qt3DInput::Input::InputHandler::m_analogAxisInputManager'.
    """
    #  reads the data member AnalogAxisInputManager *
    #      Qt3DInput::Input::InputHandler::m_analogAxisInputManager
    address = self.uglySide.call(
        'ritual_get_9Qt3DInput5Input12InputHandler24m_analogAxisInputManage'
        'r',
    )
    return Qt3DInput.Input.AnalogAxisInputManager._cuteAt(address)

  @m_buttonAxisInputManager.GET
  def _getM_buttonAxisInputManager(
      self,
  ) -> Optional[Qt3DInput.Input.ButtonAxisInputManager]:
    """
    Reads Qt's data member 'Qt3DInput::Input::ButtonAxisInputManager *
    Qt3DInput::Input::InputHandler::m_buttonAxisInputManager'.
    """
    #  reads the data member ButtonAxisInputManager *
    #      Qt3DInput::Input::InputHandler::m_buttonAxisInputManager
    address = self.uglySide.call(
        'ritual_get_9Qt3DInput5Input12InputHandler24m_buttonAxisInputManage'
        'r',
    )
    return Qt3DInput.Input.ButtonAxisInputManager._cuteAt(address)

  @m_inputChordManager.GET
  def _getM_inputChordManager(
      self,
  ) -> Optional[Qt3DInput.Input.InputChordManager]:
    """
    Reads Qt's data member 'Qt3DInput::Input::InputChordManager *
    Qt3DInput::Input::InputHandler::m_inputChordManager'.
    """
    #  reads the data member InputChordManager *
    #      Qt3DInput::Input::InputHandler::m_inputChordManager
    address = self.uglySide.call(
        'ritual_get_9Qt3DInput5Input12InputHandler19m_inputChordManager',
    )
    return Qt3DInput.Input.InputChordManager._cuteAt(address)

  @m_inputSequenceManager.GET
  def _getM_inputSequenceManager(
      self,
  ) -> Optional[Qt3DInput.Input.InputSequenceManager]:
    """
    Reads Qt's data member 'Qt3DInput::Input::InputSequenceManager *
    Qt3DInput::Input::InputHandler::m_inputSequenceManager'.
    """
    #  reads the data member InputSequenceManager *
    #      Qt3DInput::Input::InputHandler::m_inputSequenceManager
    address = self.uglySide.call(
        'ritual_get_9Qt3DInput5Input12InputHandler22m_inputSequenceManager',
    )
    return Qt3DInput.Input.InputSequenceManager._cuteAt(address)

  @m_logicalDeviceManager.GET
  def _getM_logicalDeviceManager(
      self,
  ) -> Optional[Qt3DInput.Input.LogicalDeviceManager]:
    """
    Reads Qt's data member 'Qt3DInput::Input::LogicalDeviceManager *
    Qt3DInput::Input::InputHandler::m_logicalDeviceManager'.
    """
    #  reads the data member LogicalDeviceManager *
    #      Qt3DInput::Input::InputHandler::m_logicalDeviceManager
    address = self.uglySide.call(
        'ritual_get_9Qt3DInput5Input12InputHandler22m_logicalDeviceManager',
    )
    return Qt3DInput.Input.LogicalDeviceManager._cuteAt(address)

  @m_genericPhysicalDeviceBackendNodeManager.GET
  def _getM_genericPhysicalDeviceBackendNodeManager(
      self,
  ) -> Optional[Qt3DInput.Input.GenericDeviceBackendNodeManager]:
    """
    Reads Qt's data member 'Qt3DInput::Input::GenericDeviceBackendNodeManager
    *
    Qt3DInput::Input::InputHandler::m_genericPhysicalDeviceBackendNodeManager'.
    """
    #  reads the data member GenericDeviceBackendNodeManager *
    #      Qt3DInput::Input::InputHandler::
    #      m_genericPhysicalDeviceBackendNodeManager
    address = self.uglySide.call(
        'ritual_get_9Qt3DInput5Input12InputHandler41m_genericPhysicalDevice'
        'BackendNodeManager',
    )
    return Qt3DInput.Input.GenericDeviceBackendNodeManager._cuteAt(address)

  @m_physicalDeviceProxyManager.GET
  def _getM_physicalDeviceProxyManager(
      self,
  ) -> Optional[Qt3DInput.Input.PhysicalDeviceProxyManager]:
    """
    Reads Qt's data member 'Qt3DInput::Input::PhysicalDeviceProxyManager *
    Qt3DInput::Input::InputHandler::m_physicalDeviceProxyManager'.
    """
    #  reads the data member PhysicalDeviceProxyManager *
    #      Qt3DInput::Input::InputHandler::m_physicalDeviceProxyManager
    address = self.uglySide.call(
        'ritual_get_9Qt3DInput5Input12InputHandler28m_physicalDeviceProxyMa'
        'nager',
    )
    return Qt3DInput.Input.PhysicalDeviceProxyManager._cuteAt(address)

  @m_inputDeviceIntegrations.GET
  def _getM_inputDeviceIntegrations(
      self,
  ) -> QList[Qt3DInput.QInputDeviceIntegration]:
    """
    Reads Qt's data member 'QList<Qt3DInput::QInputDeviceIntegration *>
    Qt3DInput::Input::InputHandler::m_inputDeviceIntegrations' in place: what
    it gives stands for the member itself, and a change made through it
    changes this Qt3DInput::Input::InputHandler. It keeps this object alive
    while it is held.
    """
    #  reads the data member QList<Qt3DInput::QInputDeviceIntegration *>
    #      Qt3DInput::Input::InputHandler::m_inputDeviceIntegrations
    address = self.uglySide.call(
        'ritual_get_9Qt3DInput5Input12InputHandler25m_inputDeviceIntegratio'
        'ns',
    )
    return QList[Qt3DInput.QInputDeviceIntegration]._cuteInside(address, self)

  @m_settings.GET
  def _getM_settings(self) -> Optional[Qt3DInput.Input.InputSettings]:
    """
    Reads Qt's data member 'Qt3DInput::Input::InputSettings *
    Qt3DInput::Input::InputHandler::m_settings'.
    """
    #  reads the data member InputSettings *
    #      Qt3DInput::Input::InputHandler::m_settings
    address = self.uglySide.call(
        'ritual_get_9Qt3DInput5Input12InputHandler10m_settings',
    )
    return Qt3DInput.Input.InputSettings._cuteAt(address)

  @m_service.GET
  def _getM_service(self) -> Optional[Qt3DCore.QEventFilterService]:
    """
    Reads Qt's data member 'Qt3DCore::QEventFilterService *
    Qt3DInput::Input::InputHandler::m_service'.
    """
    #  reads the data member Qt3DCore::QEventFilterService *
    #      Qt3DInput::Input::InputHandler::m_service
    address = self.uglySide.call(
        'ritual_get_9Qt3DInput5Input12InputHandler9m_service',
    )
    return Qt3DCore.QEventFilterService._cuteAt(address)

  @m_lastEventSource.GET
  def _getM_lastEventSource(self) -> Optional[QObject]:
    """
    Reads Qt's data member 'QObject *
    Qt3DInput::Input::InputHandler::m_lastEventSource'.
    """
    #  reads the data member QObject *
    #      Qt3DInput::Input::InputHandler::m_lastEventSource
    address = self.uglySide.call(
        'ritual_get_9Qt3DInput5Input12InputHandler17m_lastEventSource',
    )
    from ..QtCore import QObject
    return QObject._cuteAt(address)

  def keyboardDeviceManager(
      self,
  ) -> Optional[Qt3DInput.Input.KeyboardDeviceManager]:
    """
    Calls Qt's 'KeyboardDeviceManager
    *Qt3DInput::Input::InputHandler::keyboardDeviceManager() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3dinput-input-inputhandler.html

    Returns
    -------

    Optional[Qt3DInput.Input.KeyboardDeviceManager]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  KeyboardDeviceManager
    #      *Qt3DInput::Input::InputHandler::keyboardDeviceManager() const
    address = self.uglySide.call(
        'ritual_ZNK9Qt3DInput5Input12InputHandler21keyboardDeviceManagerEv',
    )
    return Qt3DInput.Input.KeyboardDeviceManager._cuteAt(address)

  def keyboardInputManager(
      self,
  ) -> Optional[Qt3DInput.Input.KeyboardInputManager]:
    """
    Calls Qt's 'KeyboardInputManager
    *Qt3DInput::Input::InputHandler::keyboardInputManager() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3dinput-input-inputhandler.html

    Returns
    -------

    Optional[Qt3DInput.Input.KeyboardInputManager]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  KeyboardInputManager
    #      *Qt3DInput::Input::InputHandler::keyboardInputManager() const
    address = self.uglySide.call(
        'ritual_ZNK9Qt3DInput5Input12InputHandler20keyboardInputManagerEv',
    )
    return Qt3DInput.Input.KeyboardInputManager._cuteAt(address)

  def mouseDeviceManager(
      self,
  ) -> Optional[Qt3DInput.Input.MouseDeviceManager]:
    """
    Calls Qt's 'MouseDeviceManager
    *Qt3DInput::Input::InputHandler::mouseDeviceManager() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3dinput-input-inputhandler.html

    Returns
    -------

    Optional[Qt3DInput.Input.MouseDeviceManager]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  MouseDeviceManager
    #      *Qt3DInput::Input::InputHandler::mouseDeviceManager() const
    address = self.uglySide.call(
        'ritual_ZNK9Qt3DInput5Input12InputHandler18mouseDeviceManagerEv',
    )
    return Qt3DInput.Input.MouseDeviceManager._cuteAt(address)

  def mouseInputManager(self) -> Optional[Qt3DInput.Input.MouseInputManager]:
    """
    Calls Qt's 'MouseInputManager
    *Qt3DInput::Input::InputHandler::mouseInputManager() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3dinput-input-inputhandler.html

    Returns
    -------

    Optional[Qt3DInput.Input.MouseInputManager]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  MouseInputManager *Qt3DInput::Input::InputHandler::mouseInputManager()
    #      const
    address = self.uglySide.call(
        'ritual_ZNK9Qt3DInput5Input12InputHandler17mouseInputManagerEv',
    )
    return Qt3DInput.Input.MouseInputManager._cuteAt(address)

  def axisManager(self) -> Optional[Qt3DInput.Input.AxisManager]:
    """
    Calls Qt's 'AxisManager *Qt3DInput::Input::InputHandler::axisManager()
    const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3dinput-input-inputhandler.html#axisManager

    Returns
    -------

    Optional[Qt3DInput.Input.AxisManager]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  AxisManager *Qt3DInput::Input::InputHandler::axisManager() const
    address = self.uglySide.call(
        'ritual_ZNK9Qt3DInput5Input12InputHandler11axisManagerEv',
    )
    return Qt3DInput.Input.AxisManager._cuteAt(address)

  def axisAccumulatorManager(
      self,
  ) -> Optional[Qt3DInput.Input.AxisAccumulatorManager]:
    """
    Calls Qt's 'AxisAccumulatorManager
    *Qt3DInput::Input::InputHandler::axisAccumulatorManager() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3dinput-input-inputhandler.html

    Returns
    -------

    Optional[Qt3DInput.Input.AxisAccumulatorManager]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  AxisAccumulatorManager
    #      *Qt3DInput::Input::InputHandler::axisAccumulatorManager() const
    address = self.uglySide.call(
        'ritual_ZNK9Qt3DInput5Input12InputHandler22axisAccumulatorManagerEv',
    )
    return Qt3DInput.Input.AxisAccumulatorManager._cuteAt(address)

  def actionManager(self) -> Optional[Qt3DInput.Input.ActionManager]:
    """
    Calls Qt's 'ActionManager
    *Qt3DInput::Input::InputHandler::actionManager() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3dinput-input-inputhandler.html#actionManager

    Returns
    -------

    Optional[Qt3DInput.Input.ActionManager]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  ActionManager *Qt3DInput::Input::InputHandler::actionManager() const
    address = self.uglySide.call(
        'ritual_ZNK9Qt3DInput5Input12InputHandler13actionManagerEv',
    )
    return Qt3DInput.Input.ActionManager._cuteAt(address)

  def axisSettingManager(
      self,
  ) -> Optional[Qt3DInput.Input.AxisSettingManager]:
    """
    Calls Qt's 'AxisSettingManager
    *Qt3DInput::Input::InputHandler::axisSettingManager() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3dinput-input-inputhandler.html

    Returns
    -------

    Optional[Qt3DInput.Input.AxisSettingManager]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  AxisSettingManager
    #      *Qt3DInput::Input::InputHandler::axisSettingManager() const
    address = self.uglySide.call(
        'ritual_ZNK9Qt3DInput5Input12InputHandler18axisSettingManagerEv',
    )
    return Qt3DInput.Input.AxisSettingManager._cuteAt(address)

  def actionInputManager(
      self,
  ) -> Optional[Qt3DInput.Input.ActionInputManager]:
    """
    Calls Qt's 'ActionInputManager
    *Qt3DInput::Input::InputHandler::actionInputManager() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3dinput-input-inputhandler.html

    Returns
    -------

    Optional[Qt3DInput.Input.ActionInputManager]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  ActionInputManager
    #      *Qt3DInput::Input::InputHandler::actionInputManager() const
    address = self.uglySide.call(
        'ritual_ZNK9Qt3DInput5Input12InputHandler18actionInputManagerEv',
    )
    return Qt3DInput.Input.ActionInputManager._cuteAt(address)

  def analogAxisInputManager(
      self,
  ) -> Optional[Qt3DInput.Input.AnalogAxisInputManager]:
    """
    Calls Qt's 'AnalogAxisInputManager
    *Qt3DInput::Input::InputHandler::analogAxisInputManager() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3dinput-input-inputhandler.html

    Returns
    -------

    Optional[Qt3DInput.Input.AnalogAxisInputManager]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  AnalogAxisInputManager
    #      *Qt3DInput::Input::InputHandler::analogAxisInputManager() const
    address = self.uglySide.call(
        'ritual_ZNK9Qt3DInput5Input12InputHandler22analogAxisInputManagerEv',
    )
    return Qt3DInput.Input.AnalogAxisInputManager._cuteAt(address)

  def buttonAxisInputManager(
      self,
  ) -> Optional[Qt3DInput.Input.ButtonAxisInputManager]:
    """
    Calls Qt's 'ButtonAxisInputManager
    *Qt3DInput::Input::InputHandler::buttonAxisInputManager() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3dinput-input-inputhandler.html

    Returns
    -------

    Optional[Qt3DInput.Input.ButtonAxisInputManager]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  ButtonAxisInputManager
    #      *Qt3DInput::Input::InputHandler::buttonAxisInputManager() const
    address = self.uglySide.call(
        'ritual_ZNK9Qt3DInput5Input12InputHandler22buttonAxisInputManagerEv',
    )
    return Qt3DInput.Input.ButtonAxisInputManager._cuteAt(address)

  def inputChordManager(self) -> Optional[Qt3DInput.Input.InputChordManager]:
    """
    Calls Qt's 'InputChordManager
    *Qt3DInput::Input::InputHandler::inputChordManager() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3dinput-input-inputhandler.html

    Returns
    -------

    Optional[Qt3DInput.Input.InputChordManager]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  InputChordManager *Qt3DInput::Input::InputHandler::inputChordManager()
    #      const
    address = self.uglySide.call(
        'ritual_ZNK9Qt3DInput5Input12InputHandler17inputChordManagerEv',
    )
    return Qt3DInput.Input.InputChordManager._cuteAt(address)

  def inputSequenceManager(
      self,
  ) -> Optional[Qt3DInput.Input.InputSequenceManager]:
    """
    Calls Qt's 'InputSequenceManager
    *Qt3DInput::Input::InputHandler::inputSequenceManager() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3dinput-input-inputhandler.html

    Returns
    -------

    Optional[Qt3DInput.Input.InputSequenceManager]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  InputSequenceManager
    #      *Qt3DInput::Input::InputHandler::inputSequenceManager() const
    address = self.uglySide.call(
        'ritual_ZNK9Qt3DInput5Input12InputHandler20inputSequenceManagerEv',
    )
    return Qt3DInput.Input.InputSequenceManager._cuteAt(address)

  def logicalDeviceManager(
      self,
  ) -> Optional[Qt3DInput.Input.LogicalDeviceManager]:
    """
    Calls Qt's 'LogicalDeviceManager
    *Qt3DInput::Input::InputHandler::logicalDeviceManager() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3dinput-input-inputhandler.html

    Returns
    -------

    Optional[Qt3DInput.Input.LogicalDeviceManager]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  LogicalDeviceManager
    #      *Qt3DInput::Input::InputHandler::logicalDeviceManager() const
    address = self.uglySide.call(
        'ritual_ZNK9Qt3DInput5Input12InputHandler20logicalDeviceManagerEv',
    )
    return Qt3DInput.Input.LogicalDeviceManager._cuteAt(address)

  def genericDeviceBackendNodeManager(
      self,
  ) -> Optional[Qt3DInput.Input.GenericDeviceBackendNodeManager]:
    """
    Calls Qt's 'GenericDeviceBackendNodeManager
    *Qt3DInput::Input::InputHandler::genericDeviceBackendNodeManager()
    const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3dinput-input-inputhandler.html

    Returns
    -------

    Optional[Qt3DInput.Input.GenericDeviceBackendNodeManager]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  GenericDeviceBackendNodeManager
    #      *Qt3DInput::Input::InputHandler::genericDeviceBackendNodeManager()
    #      const
    address = self.uglySide.call(
        'ritual_ZNK9Qt3DInput5Input12InputHandler31genericDeviceBackendNode'
        'ManagerEv',
    )
    return Qt3DInput.Input.GenericDeviceBackendNodeManager._cuteAt(address)

  def physicalDeviceProxyManager(
      self,
  ) -> Optional[Qt3DInput.Input.PhysicalDeviceProxyManager]:
    """
    Calls Qt's 'PhysicalDeviceProxyManager
    *Qt3DInput::Input::InputHandler::physicalDeviceProxyManager() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3dinput-input-inputhandler.html

    Returns
    -------

    Optional[Qt3DInput.Input.PhysicalDeviceProxyManager]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  PhysicalDeviceProxyManager
    #      *Qt3DInput::Input::InputHandler::physicalDeviceProxyManager()
    #      const
    address = self.uglySide.call(
        'ritual_ZNK9Qt3DInput5Input12InputHandler26physicalDeviceProxyManag'
        'erEv',
    )
    return Qt3DInput.Input.PhysicalDeviceProxyManager._cuteAt(address)

  def inputSettings(self) -> Optional[Qt3DInput.Input.InputSettings]:
    """
    Calls Qt's 'InputSettings
    *Qt3DInput::Input::InputHandler::inputSettings() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3dinput-input-inputhandler.html#inputSettings

    Returns
    -------

    Optional[Qt3DInput.Input.InputSettings]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  InputSettings *Qt3DInput::Input::InputHandler::inputSettings() const
    address = self.uglySide.call(
        'ritual_ZNK9Qt3DInput5Input12InputHandler13inputSettingsEv',
    )
    return Qt3DInput.Input.InputSettings._cuteAt(address)

  def inputDeviceIntegrations(
      self,
  ) -> QList[Qt3DInput.QInputDeviceIntegration]:
    """
    Calls Qt's 'QList<Qt3DInput::QInputDeviceIntegration *>
    Qt3DInput::Input::InputHandler::inputDeviceIntegrations() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3dinput-input-inputhandler.html

    Returns
    -------

    QList[Qt3DInput.QInputDeviceIntegration]
      A new cute list around the copy Qt gave back. Python owns it.
    """
    #  QList<Qt3DInput::QInputDeviceIntegration *>
    #      Qt3DInput::Input::InputHandler::inputDeviceIntegrations() const
    address = self.uglySide.call(
        'ritual_ZNK9Qt3DInput5Input12InputHandler23inputDeviceIntegrationsE'
        'v',
    )
    return QList[Qt3DInput.QInputDeviceIntegration]._cuteOwning(address)

  @overload(WAIT['Qt3DCore.QNodeId'])
  def lookupActionInput(
      self,
      id: Qt3DCore.QNodeId,
  ) -> Optional[Qt3DInput.Input.AbstractActionInput]:
    """
    Calls Qt's 'AbstractActionInput
    *Qt3DInput::Input::InputHandler::lookupActionInput(Qt3DCore::QNodeId id)
    const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3dinput-input-inputhandler.html

    Parameters
    ----------

    id : Qt3DCore.QNodeId
      Passed on as a value: Qt reads the C++ Qt3DCore::QNodeId, which stays
      Python's own.

    Returns
    -------

    Optional[Qt3DInput.Input.AbstractActionInput]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  AbstractActionInput
    #      *Qt3DInput::Input::InputHandler::lookupActionInput(Qt3DCore::
    #      QNodeId id) const
    address = self.uglySide.call(
        'ritual_ZNK9Qt3DInput5Input12InputHandler17lookupActionInputEN8Qt3D'
        'Core7QNodeIdE',
        self._valueOf(id),
    )
    return Qt3DInput.Input.AbstractActionInput._cuteAt(address)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_scene.SET
  def _setM_scene(self, value: Qt3DCore.QScene) -> None:
    """
    Writes Qt's data member 'Qt3DCore::QScene *
    Qt3DInput::Input::InputHandler::m_scene'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    if not isinstance(value, (Qt3DCore.QScene, NoneType)):
      raise TypeException('m_scene', value, Qt3DCore.QScene, NoneType)
    #  writes the data member Qt3DCore::QScene *
    #      Qt3DInput::Input::InputHandler::m_scene
    self.uglySide.call(
        'ritual_set_9Qt3DInput5Input12InputHandler7m_scene',
        self._addressOf(value),
    )

  @m_keyboardDeviceManager.SET
  def _setM_keyboardDeviceManager(
      self,
      value: Qt3DInput.Input.KeyboardDeviceManager,
  ) -> None:
    """
    Writes Qt's data member 'Qt3DInput::Input::KeyboardDeviceManager *
    Qt3DInput::Input::InputHandler::m_keyboardDeviceManager'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (Qt3DInput.Input.KeyboardDeviceManager, NoneType)):
      raise TypeException(
          'm_keyboardDeviceManager', value, Qt3DInput.Input.KeyboardDeviceManager, NoneType)
    #  writes the data member KeyboardDeviceManager *
    #      Qt3DInput::Input::InputHandler::m_keyboardDeviceManager
    self.uglySide.call(
        'ritual_set_9Qt3DInput5Input12InputHandler23m_keyboardDeviceManager',
        self._addressOf(value),
    )

  @m_keyboardInputManager.SET
  def _setM_keyboardInputManager(
      self,
      value: Qt3DInput.Input.KeyboardInputManager,
  ) -> None:
    """
    Writes Qt's data member 'Qt3DInput::Input::KeyboardInputManager *
    Qt3DInput::Input::InputHandler::m_keyboardInputManager'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (Qt3DInput.Input.KeyboardInputManager, NoneType)):
      raise TypeException(
          'm_keyboardInputManager', value, Qt3DInput.Input.KeyboardInputManager, NoneType)
    #  writes the data member KeyboardInputManager *
    #      Qt3DInput::Input::InputHandler::m_keyboardInputManager
    self.uglySide.call(
        'ritual_set_9Qt3DInput5Input12InputHandler22m_keyboardInputManager',
        self._addressOf(value),
    )

  @m_mouseDeviceManager.SET
  def _setM_mouseDeviceManager(
      self,
      value: Qt3DInput.Input.MouseDeviceManager,
  ) -> None:
    """
    Writes Qt's data member 'Qt3DInput::Input::MouseDeviceManager *
    Qt3DInput::Input::InputHandler::m_mouseDeviceManager'. Anything but what
    the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (Qt3DInput.Input.MouseDeviceManager, NoneType)):
      raise TypeException(
          'm_mouseDeviceManager', value, Qt3DInput.Input.MouseDeviceManager, NoneType)
    #  writes the data member MouseDeviceManager *
    #      Qt3DInput::Input::InputHandler::m_mouseDeviceManager
    self.uglySide.call(
        'ritual_set_9Qt3DInput5Input12InputHandler20m_mouseDeviceManager',
        self._addressOf(value),
    )

  @m_mouseInputManager.SET
  def _setM_mouseInputManager(
      self,
      value: Qt3DInput.Input.MouseInputManager,
  ) -> None:
    """
    Writes Qt's data member 'Qt3DInput::Input::MouseInputManager *
    Qt3DInput::Input::InputHandler::m_mouseInputManager'. Anything but what
    the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (Qt3DInput.Input.MouseInputManager, NoneType)):
      raise TypeException(
          'm_mouseInputManager', value, Qt3DInput.Input.MouseInputManager, NoneType)
    #  writes the data member MouseInputManager *
    #      Qt3DInput::Input::InputHandler::m_mouseInputManager
    self.uglySide.call(
        'ritual_set_9Qt3DInput5Input12InputHandler19m_mouseInputManager',
        self._addressOf(value),
    )

  @m_axisManager.SET
  def _setM_axisManager(self, value: Qt3DInput.Input.AxisManager) -> None:
    """
    Writes Qt's data member 'Qt3DInput::Input::AxisManager *
    Qt3DInput::Input::InputHandler::m_axisManager'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (Qt3DInput.Input.AxisManager, NoneType)):
      raise TypeException(
          'm_axisManager', value, Qt3DInput.Input.AxisManager, NoneType)
    #  writes the data member AxisManager *
    #      Qt3DInput::Input::InputHandler::m_axisManager
    self.uglySide.call(
        'ritual_set_9Qt3DInput5Input12InputHandler13m_axisManager',
        self._addressOf(value),
    )

  @m_axisAccumulatorManager.SET
  def _setM_axisAccumulatorManager(
      self,
      value: Qt3DInput.Input.AxisAccumulatorManager,
  ) -> None:
    """
    Writes Qt's data member 'Qt3DInput::Input::AxisAccumulatorManager *
    Qt3DInput::Input::InputHandler::m_axisAccumulatorManager'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (Qt3DInput.Input.AxisAccumulatorManager, NoneType)):
      raise TypeException(
          'm_axisAccumulatorManager', value, Qt3DInput.Input.AxisAccumulatorManager, NoneType)
    #  writes the data member AxisAccumulatorManager *
    #      Qt3DInput::Input::InputHandler::m_axisAccumulatorManager
    self.uglySide.call(
        'ritual_set_9Qt3DInput5Input12InputHandler24m_axisAccumulatorManage'
        'r',
        self._addressOf(value),
    )

  @m_actionManager.SET
  def _setM_actionManager(
      self,
      value: Qt3DInput.Input.ActionManager,
  ) -> None:
    """
    Writes Qt's data member 'Qt3DInput::Input::ActionManager *
    Qt3DInput::Input::InputHandler::m_actionManager'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (Qt3DInput.Input.ActionManager, NoneType)):
      raise TypeException(
          'm_actionManager', value, Qt3DInput.Input.ActionManager, NoneType)
    #  writes the data member ActionManager *
    #      Qt3DInput::Input::InputHandler::m_actionManager
    self.uglySide.call(
        'ritual_set_9Qt3DInput5Input12InputHandler15m_actionManager',
        self._addressOf(value),
    )

  @m_axisSettingManager.SET
  def _setM_axisSettingManager(
      self,
      value: Qt3DInput.Input.AxisSettingManager,
  ) -> None:
    """
    Writes Qt's data member 'Qt3DInput::Input::AxisSettingManager *
    Qt3DInput::Input::InputHandler::m_axisSettingManager'. Anything but what
    the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (Qt3DInput.Input.AxisSettingManager, NoneType)):
      raise TypeException(
          'm_axisSettingManager', value, Qt3DInput.Input.AxisSettingManager, NoneType)
    #  writes the data member AxisSettingManager *
    #      Qt3DInput::Input::InputHandler::m_axisSettingManager
    self.uglySide.call(
        'ritual_set_9Qt3DInput5Input12InputHandler20m_axisSettingManager',
        self._addressOf(value),
    )

  @m_actionInputManager.SET
  def _setM_actionInputManager(
      self,
      value: Qt3DInput.Input.ActionInputManager,
  ) -> None:
    """
    Writes Qt's data member 'Qt3DInput::Input::ActionInputManager *
    Qt3DInput::Input::InputHandler::m_actionInputManager'. Anything but what
    the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (Qt3DInput.Input.ActionInputManager, NoneType)):
      raise TypeException(
          'm_actionInputManager', value, Qt3DInput.Input.ActionInputManager, NoneType)
    #  writes the data member ActionInputManager *
    #      Qt3DInput::Input::InputHandler::m_actionInputManager
    self.uglySide.call(
        'ritual_set_9Qt3DInput5Input12InputHandler20m_actionInputManager',
        self._addressOf(value),
    )

  @m_analogAxisInputManager.SET
  def _setM_analogAxisInputManager(
      self,
      value: Qt3DInput.Input.AnalogAxisInputManager,
  ) -> None:
    """
    Writes Qt's data member 'Qt3DInput::Input::AnalogAxisInputManager *
    Qt3DInput::Input::InputHandler::m_analogAxisInputManager'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (Qt3DInput.Input.AnalogAxisInputManager, NoneType)):
      raise TypeException(
          'm_analogAxisInputManager', value, Qt3DInput.Input.AnalogAxisInputManager, NoneType)
    #  writes the data member AnalogAxisInputManager *
    #      Qt3DInput::Input::InputHandler::m_analogAxisInputManager
    self.uglySide.call(
        'ritual_set_9Qt3DInput5Input12InputHandler24m_analogAxisInputManage'
        'r',
        self._addressOf(value),
    )

  @m_buttonAxisInputManager.SET
  def _setM_buttonAxisInputManager(
      self,
      value: Qt3DInput.Input.ButtonAxisInputManager,
  ) -> None:
    """
    Writes Qt's data member 'Qt3DInput::Input::ButtonAxisInputManager *
    Qt3DInput::Input::InputHandler::m_buttonAxisInputManager'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (Qt3DInput.Input.ButtonAxisInputManager, NoneType)):
      raise TypeException(
          'm_buttonAxisInputManager', value, Qt3DInput.Input.ButtonAxisInputManager, NoneType)
    #  writes the data member ButtonAxisInputManager *
    #      Qt3DInput::Input::InputHandler::m_buttonAxisInputManager
    self.uglySide.call(
        'ritual_set_9Qt3DInput5Input12InputHandler24m_buttonAxisInputManage'
        'r',
        self._addressOf(value),
    )

  @m_inputChordManager.SET
  def _setM_inputChordManager(
      self,
      value: Qt3DInput.Input.InputChordManager,
  ) -> None:
    """
    Writes Qt's data member 'Qt3DInput::Input::InputChordManager *
    Qt3DInput::Input::InputHandler::m_inputChordManager'. Anything but what
    the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (Qt3DInput.Input.InputChordManager, NoneType)):
      raise TypeException(
          'm_inputChordManager', value, Qt3DInput.Input.InputChordManager, NoneType)
    #  writes the data member InputChordManager *
    #      Qt3DInput::Input::InputHandler::m_inputChordManager
    self.uglySide.call(
        'ritual_set_9Qt3DInput5Input12InputHandler19m_inputChordManager',
        self._addressOf(value),
    )

  @m_inputSequenceManager.SET
  def _setM_inputSequenceManager(
      self,
      value: Qt3DInput.Input.InputSequenceManager,
  ) -> None:
    """
    Writes Qt's data member 'Qt3DInput::Input::InputSequenceManager *
    Qt3DInput::Input::InputHandler::m_inputSequenceManager'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (Qt3DInput.Input.InputSequenceManager, NoneType)):
      raise TypeException(
          'm_inputSequenceManager', value, Qt3DInput.Input.InputSequenceManager, NoneType)
    #  writes the data member InputSequenceManager *
    #      Qt3DInput::Input::InputHandler::m_inputSequenceManager
    self.uglySide.call(
        'ritual_set_9Qt3DInput5Input12InputHandler22m_inputSequenceManager',
        self._addressOf(value),
    )

  @m_logicalDeviceManager.SET
  def _setM_logicalDeviceManager(
      self,
      value: Qt3DInput.Input.LogicalDeviceManager,
  ) -> None:
    """
    Writes Qt's data member 'Qt3DInput::Input::LogicalDeviceManager *
    Qt3DInput::Input::InputHandler::m_logicalDeviceManager'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (Qt3DInput.Input.LogicalDeviceManager, NoneType)):
      raise TypeException(
          'm_logicalDeviceManager', value, Qt3DInput.Input.LogicalDeviceManager, NoneType)
    #  writes the data member LogicalDeviceManager *
    #      Qt3DInput::Input::InputHandler::m_logicalDeviceManager
    self.uglySide.call(
        'ritual_set_9Qt3DInput5Input12InputHandler22m_logicalDeviceManager',
        self._addressOf(value),
    )

  @m_genericPhysicalDeviceBackendNodeManager.SET
  def _setM_genericPhysicalDeviceBackendNodeManager(
      self,
      value: Qt3DInput.Input.GenericDeviceBackendNodeManager,
  ) -> None:
    """
    Writes Qt's data member
    'Qt3DInput::Input::GenericDeviceBackendNodeManager *
    Qt3DInput::Input::InputHandler::m_genericPhysicalDeviceBackendNodeManager'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (Qt3DInput.Input.GenericDeviceBackendNodeManager, NoneType)):
      raise TypeException(
          'm_genericPhysicalDeviceBackendNodeManager', value, Qt3DInput.Input.GenericDeviceBackendNodeManager, NoneType)
    #  writes the data member GenericDeviceBackendNodeManager *
    #      Qt3DInput::Input::InputHandler::
    #      m_genericPhysicalDeviceBackendNodeManager
    self.uglySide.call(
        'ritual_set_9Qt3DInput5Input12InputHandler41m_genericPhysicalDevice'
        'BackendNodeManager',
        self._addressOf(value),
    )

  @m_physicalDeviceProxyManager.SET
  def _setM_physicalDeviceProxyManager(
      self,
      value: Qt3DInput.Input.PhysicalDeviceProxyManager,
  ) -> None:
    """
    Writes Qt's data member 'Qt3DInput::Input::PhysicalDeviceProxyManager *
    Qt3DInput::Input::InputHandler::m_physicalDeviceProxyManager'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (Qt3DInput.Input.PhysicalDeviceProxyManager, NoneType)):
      raise TypeException(
          'm_physicalDeviceProxyManager', value, Qt3DInput.Input.PhysicalDeviceProxyManager, NoneType)
    #  writes the data member PhysicalDeviceProxyManager *
    #      Qt3DInput::Input::InputHandler::m_physicalDeviceProxyManager
    self.uglySide.call(
        'ritual_set_9Qt3DInput5Input12InputHandler28m_physicalDeviceProxyMa'
        'nager',
        self._addressOf(value),
    )

  @m_inputDeviceIntegrations.SET
  def _setM_inputDeviceIntegrations(
      self,
      value: QList[Qt3DInput.QInputDeviceIntegration],
  ) -> None:
    """
    Writes Qt's data member 'QList<Qt3DInput::QInputDeviceIntegration *>
    Qt3DInput::Input::InputHandler::m_inputDeviceIntegrations'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    if isinstance(value, (list, tuple)):
      value = QList[Qt3DInput.QInputDeviceIntegration](value)
    if not isinstance(value, QList[Qt3DInput.QInputDeviceIntegration]):
      raise TypeException(
          'm_inputDeviceIntegrations', value, QList[Qt3DInput.QInputDeviceIntegration])
    #  writes the data member QList<Qt3DInput::QInputDeviceIntegration *>
    #      Qt3DInput::Input::InputHandler::m_inputDeviceIntegrations
    self.uglySide.call(
        'ritual_set_9Qt3DInput5Input12InputHandler25m_inputDeviceIntegratio'
        'ns',
        self._valueOf(value),
    )

  @m_settings.SET
  def _setM_settings(self, value: Qt3DInput.Input.InputSettings) -> None:
    """
    Writes Qt's data member 'Qt3DInput::Input::InputSettings *
    Qt3DInput::Input::InputHandler::m_settings'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    if not isinstance(value, (Qt3DInput.Input.InputSettings, NoneType)):
      raise TypeException(
          'm_settings', value, Qt3DInput.Input.InputSettings, NoneType)
    #  writes the data member InputSettings *
    #      Qt3DInput::Input::InputHandler::m_settings
    self.uglySide.call(
        'ritual_set_9Qt3DInput5Input12InputHandler10m_settings',
        self._addressOf(value),
    )

  @m_service.SET
  def _setM_service(self, value: Qt3DCore.QEventFilterService) -> None:
    """
    Writes Qt's data member 'Qt3DCore::QEventFilterService *
    Qt3DInput::Input::InputHandler::m_service'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    if not isinstance(value, (Qt3DCore.QEventFilterService, NoneType)):
      raise TypeException(
          'm_service', value, Qt3DCore.QEventFilterService, NoneType)
    #  writes the data member Qt3DCore::QEventFilterService *
    #      Qt3DInput::Input::InputHandler::m_service
    self.uglySide.call(
        'ritual_set_9Qt3DInput5Input12InputHandler9m_service',
        self._addressOf(value),
    )

  @m_lastEventSource.SET
  def _setM_lastEventSource(self, value: QObject) -> None:
    """
    Writes Qt's data member 'QObject *
    Qt3DInput::Input::InputHandler::m_lastEventSource'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    from ..QtCore import QObject
    if not isinstance(value, (QObject, NoneType)):
      raise TypeException('m_lastEventSource', value, QObject, NoneType)
    #  writes the data member QObject *
    #      Qt3DInput::Input::InputHandler::m_lastEventSource
    self.uglySide.call(
        'ritual_set_9Qt3DInput5Input12InputHandler17m_lastEventSource',
        self._addressOf(value, 'QObject'),
    )

  @overload(WAIT['Qt3DCore.QScene'])
  @overload(NoneType)
  def setScene(self, scene: Optional[Qt3DCore.QScene]) -> None:
    """
    Calls Qt's 'void
    Qt3DInput::Input::InputHandler::setScene(Qt3DCore::QScene *scene)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3dinput-input-inputhandler.html#setScene

    Parameters
    ----------

    scene : Optional[Qt3DCore.QScene]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void Qt3DInput::Input::InputHandler::setScene(Qt3DCore::QScene *scene)
    self.uglySide.call(
        'ritual_ZN9Qt3DInput5Input12InputHandler8setSceneEPN8Qt3DCore6QScen'
        'eE',
        self._addressOf(scene),
    )

  @overload(WAIT['Qt3DInput.Input.InputSettings'])
  @overload(NoneType)
  def setInputSettings(
      self,
      settings: Optional[Qt3DInput.Input.InputSettings],
  ) -> None:
    """
    Calls Qt's 'void
    Qt3DInput::Input::InputHandler::setInputSettings(InputSettings
    *settings)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3dinput-input-inputhandler.html#setInputSettings

    Parameters
    ----------

    settings : Optional[Qt3DInput.Input.InputSettings]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void Qt3DInput::Input::InputHandler::setInputSettings(InputSettings
    #      *settings)
    self.uglySide.call(
        'ritual_ZN9Qt3DInput5Input12InputHandler16setInputSettingsEPNS0_13I'
        'nputSettingsE',
        self._addressOf(settings),
    )

  @overload(WAIT['Qt3DCore.QEventFilterService'])
  @overload(NoneType)
  def setEventFilterService(
      self,
      service: Optional[Qt3DCore.QEventFilterService],
  ) -> None:
    """
    Calls Qt's 'void
    Qt3DInput::Input::InputHandler::setEventFilterService(Qt3DCore::
    QEventFilterService *service)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3dinput-input-inputhandler.html

    Parameters
    ----------

    service : Optional[Qt3DCore.QEventFilterService]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void Qt3DInput::Input::InputHandler::setEventFilterService(Qt3DCore::
    #      QEventFilterService *service)
    self.uglySide.call(
        'ritual_ZN9Qt3DInput5Input12InputHandler21setEventFilterServiceEPN8'
        'Qt3DCore19QEventFilterServiceE',
        self._addressOf(service),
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

  @overload(THIS)
  def __init__(self, other: InputHandler) -> None:
    """
    Notes what was given, for Qt's
    'Qt3DInput::Input::InputHandler::InputHandler(const
    Qt3DInput::Input::InputHandler &other)', which is called at the first
    use.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3dinput-input-inputhandler.html#InputHandler

    Parameters
    ----------

    other : InputHandler
      Passed on as a value: Qt reads the C++ Qt3DInput::Input::InputHandler,
      which stays Python's own.
    """
    #  Qt3DInput::Input::InputHandler::InputHandler(const
    #      Qt3DInput::Input::InputHandler &other)
    self._noteCreation(InputHandler, lambda: Rituals.callFrom(
        'Qt3DInput', 'ritual_ZN9Qt3DInput5Input12InputHandlerC1ERKS1_',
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

  def resetMouseAxisState(self) -> None:
    """
    Calls Qt's 'void Qt3DInput::Input::InputHandler::resetMouseAxisState()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3dinput-input-inputhandler.html
    """
    #  void Qt3DInput::Input::InputHandler::resetMouseAxisState()
    self.uglySide.call(
        'ritual_ZN9Qt3DInput5Input12InputHandler19resetMouseAxisStateEv',
    )

  @overload(WAIT['Qt3DInput.QInputDeviceIntegration'])
  @overload(NoneType)
  def addInputDeviceIntegration(
      self,
      inputIntegration: Optional[Qt3DInput.QInputDeviceIntegration],
  ) -> None:
    """
    Calls Qt's 'void
    Qt3DInput::Input::InputHandler::addInputDeviceIntegration(
    QInputDeviceIntegration *inputIntegration)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3dinput-input-inputhandler.html

    Parameters
    ----------

    inputIntegration : Optional[Qt3DInput.QInputDeviceIntegration]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void Qt3DInput::Input::InputHandler::addInputDeviceIntegration(
    #      QInputDeviceIntegration *inputIntegration)
    self.uglySide.call(
        'ritual_ZN9Qt3DInput5Input12InputHandler25addInputDeviceIntegration'
        'EPNS_23QInputDeviceIntegrationE',
        self._addressOf(inputIntegration),
    )

  def updateEventSource(self) -> None:
    """
    Calls Qt's 'void Qt3DInput::Input::InputHandler::updateEventSource()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3dinput-input-inputhandler.html
    """
    #  void Qt3DInput::Input::InputHandler::updateEventSource()
    self.uglySide.call(
        'ritual_ZN9Qt3DInput5Input12InputHandler17updateEventSourceEv',
    )

  @staticmethod
  def appendGenericDevice(*__, **_) -> Never:
    """
    Qt's 'void Qt3DInput::Input::InputHandler::appendGenericDevice(
    HGenericDeviceBackendNode device)': takes a type Python has no way to
    hand over yet.
    """
    raise NotImplementedError(
        "'Qt3DInput.Input.InputHandler.appendGenericDevice' has no cute "
        "function yet. Qt's 'void "
        "Qt3DInput::Input::InputHandler::appendGenericDevice(HGenericDeviceB"
        "ackendNode device)': takes a type Python has no way to hand over "
        "yet.")

  @staticmethod
  def appendKeyboardDevice(*__, **_) -> Never:
    """
    Qt's 'void
    Qt3DInput::Input::InputHandler::appendKeyboardDevice(HKeyboardDevice
    device)': takes a type Python has no way to hand over yet.
    """
    raise NotImplementedError(
        "'Qt3DInput.Input.InputHandler.appendKeyboardDevice' has no cute "
        "function yet. Qt's 'void "
        "Qt3DInput::Input::InputHandler::appendKeyboardDevice(HKeyboardDevic"
        "e device)': takes a type Python has no way to hand over yet.")

  @staticmethod
  def appendMouseDevice(*__, **_) -> Never:
    """
    Qt's 'void Qt3DInput::Input::InputHandler::appendMouseDevice(HMouseDevice
    device)': takes a type Python has no way to hand over yet.
    """
    raise NotImplementedError(
        "'Qt3DInput.Input.InputHandler.appendMouseDevice' has no cute "
        "function yet. Qt's 'void "
        "Qt3DInput::Input::InputHandler::appendMouseDevice(HMouseDevice "
        "device)': takes a type Python has no way to hand over yet.")

  @staticmethod
  def createPhysicalDevice(*__, **_) -> Never:
    """
    Qt's 'QAbstractPhysicalDevice
    *Qt3DInput::Input::InputHandler::createPhysicalDevice(const QString
    &name)': Qt's library has no name for it, and its code in Qt's source
    does not compile apart from its file: unknown type name
    'QAbstractPhysicalDevice'; did you mean
    'Qt3DInput::QAbstractPhysicalDevice'?.
    """
    raise NotImplementedError(
        "'Qt3DInput.Input.InputHandler.createPhysicalDevice' has no cute "
        "function yet. Qt's 'QAbstractPhysicalDevice "
        "*Qt3DInput::Input::InputHandler::createPhysicalDevice(const "
        "QString &name)': Qt's library has no name for it, and its code in "
        "Qt's source does not compile apart from its file: unknown type "
        "name 'QAbstractPhysicalDevice'; did you mean "
        "'Qt3DInput::QAbstractPhysicalDevice'?.")

  @staticmethod
  def registerEventFilters(*__, **_) -> Never:
    """
    Qt's 'void Qt3DInput::Input::InputHandler::registerEventFilters()': Qt's
    library has no name for it, and its code in Qt's source does not compile
    apart from its file: cannot initialize a parameter of type 'QObject *'
    with an lvalue of type 'InternalEventFilter *'.
    """
    raise NotImplementedError(
        "'Qt3DInput.Input.InputHandler.registerEventFilters' has no cute "
        "function yet. Qt's 'void "
        "Qt3DInput::Input::InputHandler::registerEventFilters()': Qt's "
        "library has no name for it, and its code in Qt's source does not "
        "compile apart from its file: cannot initialize a parameter of type "
        "'QObject *' with an lvalue of type 'InternalEventFilter *'.")

  @staticmethod
  def removeGenericDevice(*__, **_) -> Never:
    """
    Qt's 'void Qt3DInput::Input::InputHandler::removeGenericDevice(
    HGenericDeviceBackendNode device)': takes a type Python has no way to
    hand over yet.
    """
    raise NotImplementedError(
        "'Qt3DInput.Input.InputHandler.removeGenericDevice' has no cute "
        "function yet. Qt's 'void "
        "Qt3DInput::Input::InputHandler::removeGenericDevice(HGenericDeviceB"
        "ackendNode device)': takes a type Python has no way to hand over "
        "yet.")

  @staticmethod
  def removeKeyboardDevice(*__, **_) -> Never:
    """
    Qt's 'void
    Qt3DInput::Input::InputHandler::removeKeyboardDevice(HKeyboardDevice
    device)': takes a type Python has no way to hand over yet.
    """
    raise NotImplementedError(
        "'Qt3DInput.Input.InputHandler.removeKeyboardDevice' has no cute "
        "function yet. Qt's 'void "
        "Qt3DInput::Input::InputHandler::removeKeyboardDevice(HKeyboardDevic"
        "e device)': takes a type Python has no way to hand over yet.")

  @staticmethod
  def removeMouseDevice(*__, **_) -> Never:
    """
    Qt's 'void Qt3DInput::Input::InputHandler::removeMouseDevice(HMouseDevice
    device)': takes a type Python has no way to hand over yet.
    """
    raise NotImplementedError(
        "'Qt3DInput.Input.InputHandler.removeMouseDevice' has no cute "
        "function yet. Qt's 'void "
        "Qt3DInput::Input::InputHandler::removeMouseDevice(HMouseDevice "
        "device)': takes a type Python has no way to hand over yet.")

  @staticmethod
  def unregisterEventFilters(*__, **_) -> Never:
    """
    Qt's 'void Qt3DInput::Input::InputHandler::unregisterEventFilters()':
    Qt's library has no name for it, and its code in Qt's source does not
    compile apart from its file: cannot initialize a parameter of type
    'QObject *' with an lvalue of type 'InternalEventFilter *'.
    """
    raise NotImplementedError(
        "'Qt3DInput.Input.InputHandler.unregisterEventFilters' has no cute "
        "function yet. Qt's 'void "
        "Qt3DInput::Input::InputHandler::unregisterEventFilters()': Qt's "
        "library has no name for it, and its code in Qt's source does not "
        "compile apart from its file: cannot initialize a parameter of type "
        "'QObject *' with an lvalue of type 'InternalEventFilter *'.")
