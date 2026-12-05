"""
Qt3DInput::Input::KeyboardDevice binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  Qt3DInput/6.12.0/Qt3DInput/private/keyboarddevice_p.h, Qt 6.12.0. Changes
#  made here are lost.
#
#  Qt means Qt3DInput::Input::KeyboardDevice to be private: it declares the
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


class KeyboardDevice(Qt3DInput.QAbstractPhysicalDeviceBackendNode):
  """
  The cute side of Qt's Qt3DInput::Input::KeyboardDevice: a plain Python
  object standing in front of one C++ Qt3DInput::Input::KeyboardDevice.

  It is built on the cute 'Qt3DInput::QAbstractPhysicalDeviceBackendNode', as
  Qt's Qt3DInput::Input::KeyboardDevice is built on Qt's
  Qt3DInput::QAbstractPhysicalDeviceBackendNode, and has everything that
  class has.

  What exists
  -----------

  Every function of Qt's Qt3DInput::Input::KeyboardDevice that has a ritual
  and that Python can call so far, 9 names in all: 'cleanup',
  'requestFocusForInput', 'setInputHandler', 'setCurrentFocusItem',
  'axisValue', 'isButtonPressed', 'currentFocusItem',
  'lastKeyboardInputRequester', 'setButtonValue'. It can be made from Python,
  in 1 way; see '__init__'. The data members of Qt's
  Qt3DInput::Input::KeyboardDevice that Python can read are attributes, 5 in
  all: 'm_inputHandler', 'm_keyboardInputs', 'm_lastRequester',
  'm_currentFocusItem', 'm_keyStates'; see the section 'NAMESPACE'.

  What has no ritual
  ------------------

  1 of the 11 functions Qt declares: 1 the compiler refuses its ritual as it
  would be written here.

  What to expect
  --------------

  - The C++ Qt3DInput::Input::KeyboardDevice is created at the first use, not
    by 'Qt3DInput::Input::KeyboardDevice(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++ Qt3DInput::Input::KeyboardDevice.
  - Each name of Qt's Qt3DInput::Input::KeyboardDevice that has no cute
    function yet, 'updateKeyEvent', holds a function that raises
    'NotImplementedError', and its docstring says why.
  """

  #  The classes Qt writes inside Qt3DInput::Input::KeyboardDevice, each a
  #  class in here as in C++.

  class KeyStates(CuteMixin, metaclass=MetaCute):
    """
    The cute side of Qt's Qt3DInput::Input::KeyboardDevice::KeyStates: a
    plain Python object standing in front of one C++
    Qt3DInput::Input::KeyboardDevice::KeyStates.

    C++ hands a Qt3DInput::Input::KeyboardDevice::KeyStates around as a copy,
    so every C++ Qt3DInput::Input::KeyboardDevice::KeyStates behind a cute
    one is Python's own: it is removed, by the ritual named in
    '__delete_ritual__', when the cute object goes.

    What exists
    -----------

    No function of Qt's Qt3DInput::Input::KeyboardDevice::KeyStates yet. It
    can be made from Python, in 2 ways; see '__init__'.

    What has a ritual and is left out, and why
    ------------------------------------------

    - Qt's 'Qt3DInput::Input::KeyboardDevice::KeyStates::~KeyStates()': the
      destructor: Python removes its C++
      Qt3DInput::Input::KeyboardDevice::KeyStates by it, and has no other use
      for it.

    What to expect
    --------------

    - The C++ Qt3DInput::Input::KeyboardDevice::KeyStates is created at the
      first use, not by 'Qt3DInput::Input::KeyboardDevice::KeyStates(...)'.
    - A wrong argument is refused in Python, with 'DispatchException', and
      never reaches C++.
    - None is taken wherever Qt takes an object by its address, or text as C
      has it, and is passed on as nothing. Whether Qt can do with nothing
      there is as in C++.
    - A function giving a Qt3DInput::Input::KeyboardDevice::KeyStates back
      gives a copy the ritual made for Python, in a new cute
      Qt3DInput::Input::KeyboardDevice::KeyStates.
    """

    #  The classes Qt writes inside
    #  Qt3DInput::Input::KeyboardDevice::KeyStates, each a class in here as
    #  in C++.

    class Buttons(CuteMixin, metaclass=MetaCute):
      """
      The cute side of Qt's
      Qt3DInput::Input::KeyboardDevice::KeyStates::Buttons: a plain Python
      object standing in front of one C++
      Qt3DInput::Input::KeyboardDevice::KeyStates::Buttons.

      C++ hands a Qt3DInput::Input::KeyboardDevice::KeyStates::Buttons around
      as a copy, so every C++
      Qt3DInput::Input::KeyboardDevice::KeyStates::Buttons behind a cute one
      is Python's own: it is removed, by the ritual named in
      '__delete_ritual__', when the cute object goes.

      What exists
      -----------

      No function of Qt's
      Qt3DInput::Input::KeyboardDevice::KeyStates::Buttons yet. It can be
      made from Python, in 2 ways; see '__init__'. The data members of Qt's
      Qt3DInput::Input::KeyboardDevice::KeyStates::Buttons that Python can
      read are attributes, 145 in all: 'keyEscape', 'keyTab', 'keyBacktab',
      'keyBackspace', 'keyReturn', 'keyEnter', 'keyInsert', 'keyDelete',
      'keyPause', 'keyPrint', 'keySysReq', 'keyClear', 'keyHome', 'keyEnd',
      'keyLeft', 'keyUp', 'keyRight', 'keyDown', 'keyPageUp', 'keyPageDown',
      'keyShift', 'keyControl', 'keyMeta', 'keyAlt', 'keyCapsLock',
      'keyNumLock', 'keyScrollLock', 'keyF1', 'keyF2', 'keyF3', 'keyF4',
      'keyF5', 'keyF6', 'keyF7', 'keyF8', 'keyF9', 'keyF10', 'keyF11',
      'keyF12', 'keyF13', 'keyF14', 'keyF15', 'keyF16', 'keyF17', 'keyF18',
      'keyF19', 'keyF20', 'keyF21', 'keyF22', 'keyF23', 'keyF24', 'keyF25',
      'keyF26', 'keyF27', 'keyF28', 'keyF29', 'keyF30', 'keyF31', 'keyF32',
      'keyF33', 'keyF34', 'keyF35', 'keySuper_L', 'keySuper_R', 'keyMenu',
      'keyHyper_L', 'keyHyper_R', 'keyHelp', 'keyDirection_L',
      'keyDirection_R', 'keySpace', 'keyAny', 'keyExclam', 'keyQuoteDbl',
      'keyNumberSign', 'keyDollar', 'keyPercent', 'keyAmpersand',
      'keyApostrophe', 'keyParenLeft', 'keyParenRight', 'keyAsterisk',
      'keyPlus', 'keyComma', 'keyMinus', 'keyPeriod', 'keySlash', 'key0',
      'key1', 'key2', 'key3', 'key4', 'key5', 'key6', 'key7', 'key8', 'key9',
      'keyColon', 'keySemicolon', 'keyLess', 'keyEqual', 'keyGreater',
      'keyQuestion', 'keyAt', 'keyA', 'keyB', 'keyC', 'keyD', 'keyE', 'keyF',
      'keyG', 'keyH', 'keyI', 'keyJ', 'keyK', 'keyL', 'keyM', 'keyN', 'keyO',
      'keyP', 'keyQ', 'keyR', 'keyS', 'keyT', 'keyU', 'keyV', 'keyW', 'keyX',
      'keyY', 'keyZ', 'keyBracketLeft', 'keyBackslash', 'keyBracketRight',
      'keyAsciiCircum', 'keyUnderscore', 'keyQuoteLeft', 'keyBraceLeft',
      'keyBar', 'keyBraceRight', 'keyAsciiTilde', 'keyplusminus',
      'keyonesuperior', 'keymultiply', 'keydivision', 'keyydiaeresis'; see
      the section 'NAMESPACE'.

      What has a ritual and is left out, and why
      ------------------------------------------

      - Qt's
        'Qt3DInput::Input::KeyboardDevice::KeyStates::Buttons::~Buttons()':
        the destructor: Python removes its C++
        Qt3DInput::Input::KeyboardDevice::KeyStates::Buttons by it, and has
        no other use for it.

      What to expect
      --------------

      - The C++ Qt3DInput::Input::KeyboardDevice::KeyStates::Buttons is
        created at the first use, not by
        'Qt3DInput::Input::KeyboardDevice::KeyStates::Buttons(...)'.
      - A wrong argument is refused in Python, with 'DispatchException', and
        never reaches C++.
      - None is taken wherever Qt takes an object by its address, or text as
        C has it, and is passed on as nothing. Whether Qt can do with nothing
        there is as in C++.
      - A function giving a
        Qt3DInput::Input::KeyboardDevice::KeyStates::Buttons back gives a
        copy the ritual made for Python, in a new cute
        Qt3DInput::Input::KeyboardDevice::KeyStates::Buttons.
      """

      # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
      #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # #
      # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

      # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
      #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
      # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

      #  Class Variables
      #  The class of Qt this class stands for.
      __qt_class__ = 'Qt3DInput::Input::KeyboardDevice::KeyStates::Buttons'

      #  Qt's '~Qt3DInput::Input::KeyboardDevice::KeyStates::Buttons()'.
      #  Naming it makes this a value class: Python owns every C++
      #  Qt3DInput::Input::KeyboardDevice::KeyStates::Buttons behind a cute
      #  one, and removes it by this ritual.
      __delete_ritual__ = (
          'ritual_ZN9Qt3DInput5Input14KeyboardDevice9KeyStates7ButtonsD1Ev')

      #  Fallback Variables

      #  Private Variables

      #  Public Variables
      #  The data members of Qt's
      #  Qt3DInput::Input::KeyboardDevice::KeyStates::Buttons, each read and
      #  written by rituals of its own. A member that is a value of a class
      #  is read in place: what reading it gives stands for the member
      #  itself, so a change made through it changes this object, as in C++.
      #  One that cannot be changed has no function writing it, and writing
      #  it is refused.
      keyEscape = Field()
      keyTab = Field()
      keyBacktab = Field()
      keyBackspace = Field()
      keyReturn = Field()
      keyEnter = Field()
      keyInsert = Field()
      keyDelete = Field()
      keyPause = Field()
      keyPrint = Field()
      keySysReq = Field()
      keyClear = Field()
      keyHome = Field()
      keyEnd = Field()
      keyLeft = Field()
      keyUp = Field()
      keyRight = Field()
      keyDown = Field()
      keyPageUp = Field()
      keyPageDown = Field()
      keyShift = Field()
      keyControl = Field()
      keyMeta = Field()
      keyAlt = Field()
      keyCapsLock = Field()
      keyNumLock = Field()
      keyScrollLock = Field()
      keyF1 = Field()
      keyF2 = Field()
      keyF3 = Field()
      keyF4 = Field()
      keyF5 = Field()
      keyF6 = Field()
      keyF7 = Field()
      keyF8 = Field()
      keyF9 = Field()
      keyF10 = Field()
      keyF11 = Field()
      keyF12 = Field()
      keyF13 = Field()
      keyF14 = Field()
      keyF15 = Field()
      keyF16 = Field()
      keyF17 = Field()
      keyF18 = Field()
      keyF19 = Field()
      keyF20 = Field()
      keyF21 = Field()
      keyF22 = Field()
      keyF23 = Field()
      keyF24 = Field()
      keyF25 = Field()
      keyF26 = Field()
      keyF27 = Field()
      keyF28 = Field()
      keyF29 = Field()
      keyF30 = Field()
      keyF31 = Field()
      keyF32 = Field()
      keyF33 = Field()
      keyF34 = Field()
      keyF35 = Field()
      keySuper_L = Field()
      keySuper_R = Field()
      keyMenu = Field()
      keyHyper_L = Field()
      keyHyper_R = Field()
      keyHelp = Field()
      keyDirection_L = Field()
      keyDirection_R = Field()
      keySpace = Field()
      keyAny = Field()
      keyExclam = Field()
      keyQuoteDbl = Field()
      keyNumberSign = Field()
      keyDollar = Field()
      keyPercent = Field()
      keyAmpersand = Field()
      keyApostrophe = Field()
      keyParenLeft = Field()
      keyParenRight = Field()
      keyAsterisk = Field()
      keyPlus = Field()
      keyComma = Field()
      keyMinus = Field()
      keyPeriod = Field()
      keySlash = Field()
      key0 = Field()
      key1 = Field()
      key2 = Field()
      key3 = Field()
      key4 = Field()
      key5 = Field()
      key6 = Field()
      key7 = Field()
      key8 = Field()
      key9 = Field()
      keyColon = Field()
      keySemicolon = Field()
      keyLess = Field()
      keyEqual = Field()
      keyGreater = Field()
      keyQuestion = Field()
      keyAt = Field()
      keyA = Field()
      keyB = Field()
      keyC = Field()
      keyD = Field()
      keyE = Field()
      keyF = Field()
      keyG = Field()
      keyH = Field()
      keyI = Field()
      keyJ = Field()
      keyK = Field()
      keyL = Field()
      keyM = Field()
      keyN = Field()
      keyO = Field()
      keyP = Field()
      keyQ = Field()
      keyR = Field()
      keyS = Field()
      keyT = Field()
      keyU = Field()
      keyV = Field()
      keyW = Field()
      keyX = Field()
      keyY = Field()
      keyZ = Field()
      keyBracketLeft = Field()
      keyBackslash = Field()
      keyBracketRight = Field()
      keyAsciiCircum = Field()
      keyUnderscore = Field()
      keyQuoteLeft = Field()
      keyBraceLeft = Field()
      keyBar = Field()
      keyBraceRight = Field()
      keyAsciiTilde = Field()
      keyplusminus = Field()
      keyonesuperior = Field()
      keymultiply = Field()
      keydivision = Field()
      keyydiaeresis = Field()

      #  Virtual Variables

      # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
      #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
      # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

      @keyEscape.GET
      def _getKeyEscape(self) -> bool:
        """
        Reads Qt's data member 'bool
        Qt3DInput::Input::KeyboardDevice::KeyStates::Buttons::keyEscape'.
        """
        #  reads the data member bool
        #      Qt3DInput::Input::KeyboardDevice::KeyStates::Buttons::
        #      keyEscape
        return self.uglySide.call(
            'ritual_get_9Qt3DInput5Input14KeyboardDevice9KeyStates7Buttons9'
            'keyEscape',
        )

      @keyTab.GET
      def _getKeyTab(self) -> bool:
        """
        Reads Qt's data member 'bool
        Qt3DInput::Input::KeyboardDevice::KeyStates::Buttons::keyTab'.
        """
        #  reads the data member bool
        #      Qt3DInput::Input::KeyboardDevice::KeyStates::Buttons::keyTab
        return self.uglySide.call(
            'ritual_get_9Qt3DInput5Input14KeyboardDevice9KeyStates7Buttons6'
            'keyTab',
        )

      @keyBacktab.GET
      def _getKeyBacktab(self) -> bool:
        """
        Reads Qt's data member 'bool
        Qt3DInput::Input::KeyboardDevice::KeyStates::Buttons::keyBacktab'.
        """
        #  reads the data member bool
        #      Qt3DInput::Input::KeyboardDevice::KeyStates::Buttons::
        #      keyBacktab
        return self.uglySide.call(
            'ritual_get_9Qt3DInput5Input14KeyboardDevice9KeyStates7Buttons1'
            '0keyBacktab',
        )

      @keyBackspace.GET
      def _getKeyBackspace(self) -> bool:
        """
        Reads Qt's data member 'bool
        Qt3DInput::Input::KeyboardDevice::KeyStates::Buttons::keyBackspace'.
        """
        #  reads the data member bool
        #      Qt3DInput::Input::KeyboardDevice::KeyStates::Buttons::
        #      keyBackspace
        return self.uglySide.call(
            'ritual_get_9Qt3DInput5Input14KeyboardDevice9KeyStates7Buttons1'
            '2keyBackspace',
        )

      @keyReturn.GET
      def _getKeyReturn(self) -> bool:
        """
        Reads Qt's data member 'bool
        Qt3DInput::Input::KeyboardDevice::KeyStates::Buttons::keyReturn'.
        """
        #  reads the data member bool
        #      Qt3DInput::Input::KeyboardDevice::KeyStates::Buttons::
        #      keyReturn
        return self.uglySide.call(
            'ritual_get_9Qt3DInput5Input14KeyboardDevice9KeyStates7Buttons9'
            'keyReturn',
        )

      @keyEnter.GET
      def _getKeyEnter(self) -> bool:
        """
        Reads Qt's data member 'bool
        Qt3DInput::Input::KeyboardDevice::KeyStates::Buttons::keyEnter'.
        """
        #  reads the data member bool
        #      Qt3DInput::Input::KeyboardDevice::KeyStates::Buttons::keyEnter
        return self.uglySide.call(
            'ritual_get_9Qt3DInput5Input14KeyboardDevice9KeyStates7Buttons8'
            'keyEnter',
        )

      @keyInsert.GET
      def _getKeyInsert(self) -> bool:
        """
        Reads Qt's data member 'bool
        Qt3DInput::Input::KeyboardDevice::KeyStates::Buttons::keyInsert'.
        """
        #  reads the data member bool
        #      Qt3DInput::Input::KeyboardDevice::KeyStates::Buttons::
        #      keyInsert
        return self.uglySide.call(
            'ritual_get_9Qt3DInput5Input14KeyboardDevice9KeyStates7Buttons9'
            'keyInsert',
        )

      @keyDelete.GET
      def _getKeyDelete(self) -> bool:
        """
        Reads Qt's data member 'bool
        Qt3DInput::Input::KeyboardDevice::KeyStates::Buttons::keyDelete'.
        """
        #  reads the data member bool
        #      Qt3DInput::Input::KeyboardDevice::KeyStates::Buttons::
        #      keyDelete
        return self.uglySide.call(
            'ritual_get_9Qt3DInput5Input14KeyboardDevice9KeyStates7Buttons9'
            'keyDelete',
        )

      @keyPause.GET
      def _getKeyPause(self) -> bool:
        """
        Reads Qt's data member 'bool
        Qt3DInput::Input::KeyboardDevice::KeyStates::Buttons::keyPause'.
        """
        #  reads the data member bool
        #      Qt3DInput::Input::KeyboardDevice::KeyStates::Buttons::keyPause
        return self.uglySide.call(
            'ritual_get_9Qt3DInput5Input14KeyboardDevice9KeyStates7Buttons8'
            'keyPause',
        )

      @keyPrint.GET
      def _getKeyPrint(self) -> bool:
        """
        Reads Qt's data member 'bool
        Qt3DInput::Input::KeyboardDevice::KeyStates::Buttons::keyPrint'.
        """
        #  reads the data member bool
        #      Qt3DInput::Input::KeyboardDevice::KeyStates::Buttons::keyPrint
        return self.uglySide.call(
            'ritual_get_9Qt3DInput5Input14KeyboardDevice9KeyStates7Buttons8'
            'keyPrint',
        )

      @keySysReq.GET
      def _getKeySysReq(self) -> bool:
        """
        Reads Qt's data member 'bool
        Qt3DInput::Input::KeyboardDevice::KeyStates::Buttons::keySysReq'.
        """
        #  reads the data member bool
        #      Qt3DInput::Input::KeyboardDevice::KeyStates::Buttons::
        #      keySysReq
        return self.uglySide.call(
            'ritual_get_9Qt3DInput5Input14KeyboardDevice9KeyStates7Buttons9'
            'keySysReq',
        )

      @keyClear.GET
      def _getKeyClear(self) -> bool:
        """
        Reads Qt's data member 'bool
        Qt3DInput::Input::KeyboardDevice::KeyStates::Buttons::keyClear'.
        """
        #  reads the data member bool
        #      Qt3DInput::Input::KeyboardDevice::KeyStates::Buttons::keyClear
        return self.uglySide.call(
            'ritual_get_9Qt3DInput5Input14KeyboardDevice9KeyStates7Buttons8'
            'keyClear',
        )

      @keyHome.GET
      def _getKeyHome(self) -> bool:
        """
        Reads Qt's data member 'bool
        Qt3DInput::Input::KeyboardDevice::KeyStates::Buttons::keyHome'.
        """
        #  reads the data member bool
        #      Qt3DInput::Input::KeyboardDevice::KeyStates::Buttons::keyHome
        return self.uglySide.call(
            'ritual_get_9Qt3DInput5Input14KeyboardDevice9KeyStates7Buttons7'
            'keyHome',
        )

      @keyEnd.GET
      def _getKeyEnd(self) -> bool:
        """
        Reads Qt's data member 'bool
        Qt3DInput::Input::KeyboardDevice::KeyStates::Buttons::keyEnd'.
        """
        #  reads the data member bool
        #      Qt3DInput::Input::KeyboardDevice::KeyStates::Buttons::keyEnd
        return self.uglySide.call(
            'ritual_get_9Qt3DInput5Input14KeyboardDevice9KeyStates7Buttons6'
            'keyEnd',
        )

      @keyLeft.GET
      def _getKeyLeft(self) -> bool:
        """
        Reads Qt's data member 'bool
        Qt3DInput::Input::KeyboardDevice::KeyStates::Buttons::keyLeft'.
        """
        #  reads the data member bool
        #      Qt3DInput::Input::KeyboardDevice::KeyStates::Buttons::keyLeft
        return self.uglySide.call(
            'ritual_get_9Qt3DInput5Input14KeyboardDevice9KeyStates7Buttons7'
            'keyLeft',
        )

      @keyUp.GET
      def _getKeyUp(self) -> bool:
        """
        Reads Qt's data member 'bool
        Qt3DInput::Input::KeyboardDevice::KeyStates::Buttons::keyUp'.
        """
        #  reads the data member bool
        #      Qt3DInput::Input::KeyboardDevice::KeyStates::Buttons::keyUp
        return self.uglySide.call(
            'ritual_get_9Qt3DInput5Input14KeyboardDevice9KeyStates7Buttons5'
            'keyUp',
        )

      @keyRight.GET
      def _getKeyRight(self) -> bool:
        """
        Reads Qt's data member 'bool
        Qt3DInput::Input::KeyboardDevice::KeyStates::Buttons::keyRight'.
        """
        #  reads the data member bool
        #      Qt3DInput::Input::KeyboardDevice::KeyStates::Buttons::keyRight
        return self.uglySide.call(
            'ritual_get_9Qt3DInput5Input14KeyboardDevice9KeyStates7Buttons8'
            'keyRight',
        )

      @keyDown.GET
      def _getKeyDown(self) -> bool:
        """
        Reads Qt's data member 'bool
        Qt3DInput::Input::KeyboardDevice::KeyStates::Buttons::keyDown'.
        """
        #  reads the data member bool
        #      Qt3DInput::Input::KeyboardDevice::KeyStates::Buttons::keyDown
        return self.uglySide.call(
            'ritual_get_9Qt3DInput5Input14KeyboardDevice9KeyStates7Buttons7'
            'keyDown',
        )

      @keyPageUp.GET
      def _getKeyPageUp(self) -> bool:
        """
        Reads Qt's data member 'bool
        Qt3DInput::Input::KeyboardDevice::KeyStates::Buttons::keyPageUp'.
        """
        #  reads the data member bool
        #      Qt3DInput::Input::KeyboardDevice::KeyStates::Buttons::
        #      keyPageUp
        return self.uglySide.call(
            'ritual_get_9Qt3DInput5Input14KeyboardDevice9KeyStates7Buttons9'
            'keyPageUp',
        )

      @keyPageDown.GET
      def _getKeyPageDown(self) -> bool:
        """
        Reads Qt's data member 'bool
        Qt3DInput::Input::KeyboardDevice::KeyStates::Buttons::keyPageDown'.
        """
        #  reads the data member bool
        #      Qt3DInput::Input::KeyboardDevice::KeyStates::Buttons::
        #      keyPageDown
        return self.uglySide.call(
            'ritual_get_9Qt3DInput5Input14KeyboardDevice9KeyStates7Buttons1'
            '1keyPageDown',
        )

      @keyShift.GET
      def _getKeyShift(self) -> bool:
        """
        Reads Qt's data member 'bool
        Qt3DInput::Input::KeyboardDevice::KeyStates::Buttons::keyShift'.
        """
        #  reads the data member bool
        #      Qt3DInput::Input::KeyboardDevice::KeyStates::Buttons::keyShift
        return self.uglySide.call(
            'ritual_get_9Qt3DInput5Input14KeyboardDevice9KeyStates7Buttons8'
            'keyShift',
        )

      @keyControl.GET
      def _getKeyControl(self) -> bool:
        """
        Reads Qt's data member 'bool
        Qt3DInput::Input::KeyboardDevice::KeyStates::Buttons::keyControl'.
        """
        #  reads the data member bool
        #      Qt3DInput::Input::KeyboardDevice::KeyStates::Buttons::
        #      keyControl
        return self.uglySide.call(
            'ritual_get_9Qt3DInput5Input14KeyboardDevice9KeyStates7Buttons1'
            '0keyControl',
        )

      @keyMeta.GET
      def _getKeyMeta(self) -> bool:
        """
        Reads Qt's data member 'bool
        Qt3DInput::Input::KeyboardDevice::KeyStates::Buttons::keyMeta'.
        """
        #  reads the data member bool
        #      Qt3DInput::Input::KeyboardDevice::KeyStates::Buttons::keyMeta
        return self.uglySide.call(
            'ritual_get_9Qt3DInput5Input14KeyboardDevice9KeyStates7Buttons7'
            'keyMeta',
        )

      @keyAlt.GET
      def _getKeyAlt(self) -> bool:
        """
        Reads Qt's data member 'bool
        Qt3DInput::Input::KeyboardDevice::KeyStates::Buttons::keyAlt'.
        """
        #  reads the data member bool
        #      Qt3DInput::Input::KeyboardDevice::KeyStates::Buttons::keyAlt
        return self.uglySide.call(
            'ritual_get_9Qt3DInput5Input14KeyboardDevice9KeyStates7Buttons6'
            'keyAlt',
        )

      @keyCapsLock.GET
      def _getKeyCapsLock(self) -> bool:
        """
        Reads Qt's data member 'bool
        Qt3DInput::Input::KeyboardDevice::KeyStates::Buttons::keyCapsLock'.
        """
        #  reads the data member bool
        #      Qt3DInput::Input::KeyboardDevice::KeyStates::Buttons::
        #      keyCapsLock
        return self.uglySide.call(
            'ritual_get_9Qt3DInput5Input14KeyboardDevice9KeyStates7Buttons1'
            '1keyCapsLock',
        )

      @keyNumLock.GET
      def _getKeyNumLock(self) -> bool:
        """
        Reads Qt's data member 'bool
        Qt3DInput::Input::KeyboardDevice::KeyStates::Buttons::keyNumLock'.
        """
        #  reads the data member bool
        #      Qt3DInput::Input::KeyboardDevice::KeyStates::Buttons::
        #      keyNumLock
        return self.uglySide.call(
            'ritual_get_9Qt3DInput5Input14KeyboardDevice9KeyStates7Buttons1'
            '0keyNumLock',
        )

      @keyScrollLock.GET
      def _getKeyScrollLock(self) -> bool:
        """
        Reads Qt's data member 'bool
        Qt3DInput::Input::KeyboardDevice::KeyStates::Buttons::keyScrollLock'.
        """
        #  reads the data member bool
        #      Qt3DInput::Input::KeyboardDevice::KeyStates::Buttons::
        #      keyScrollLock
        return self.uglySide.call(
            'ritual_get_9Qt3DInput5Input14KeyboardDevice9KeyStates7Buttons1'
            '3keyScrollLock',
        )

      @keyF1.GET
      def _getKeyF1(self) -> bool:
        """
        Reads Qt's data member 'bool
        Qt3DInput::Input::KeyboardDevice::KeyStates::Buttons::keyF1'.
        """
        #  reads the data member bool
        #      Qt3DInput::Input::KeyboardDevice::KeyStates::Buttons::keyF1
        return self.uglySide.call(
            'ritual_get_9Qt3DInput5Input14KeyboardDevice9KeyStates7Buttons5'
            'keyF1',
        )

      @keyF2.GET
      def _getKeyF2(self) -> bool:
        """
        Reads Qt's data member 'bool
        Qt3DInput::Input::KeyboardDevice::KeyStates::Buttons::keyF2'.
        """
        #  reads the data member bool
        #      Qt3DInput::Input::KeyboardDevice::KeyStates::Buttons::keyF2
        return self.uglySide.call(
            'ritual_get_9Qt3DInput5Input14KeyboardDevice9KeyStates7Buttons5'
            'keyF2',
        )

      @keyF3.GET
      def _getKeyF3(self) -> bool:
        """
        Reads Qt's data member 'bool
        Qt3DInput::Input::KeyboardDevice::KeyStates::Buttons::keyF3'.
        """
        #  reads the data member bool
        #      Qt3DInput::Input::KeyboardDevice::KeyStates::Buttons::keyF3
        return self.uglySide.call(
            'ritual_get_9Qt3DInput5Input14KeyboardDevice9KeyStates7Buttons5'
            'keyF3',
        )

      @keyF4.GET
      def _getKeyF4(self) -> bool:
        """
        Reads Qt's data member 'bool
        Qt3DInput::Input::KeyboardDevice::KeyStates::Buttons::keyF4'.
        """
        #  reads the data member bool
        #      Qt3DInput::Input::KeyboardDevice::KeyStates::Buttons::keyF4
        return self.uglySide.call(
            'ritual_get_9Qt3DInput5Input14KeyboardDevice9KeyStates7Buttons5'
            'keyF4',
        )

      @keyF5.GET
      def _getKeyF5(self) -> bool:
        """
        Reads Qt's data member 'bool
        Qt3DInput::Input::KeyboardDevice::KeyStates::Buttons::keyF5'.
        """
        #  reads the data member bool
        #      Qt3DInput::Input::KeyboardDevice::KeyStates::Buttons::keyF5
        return self.uglySide.call(
            'ritual_get_9Qt3DInput5Input14KeyboardDevice9KeyStates7Buttons5'
            'keyF5',
        )

      @keyF6.GET
      def _getKeyF6(self) -> bool:
        """
        Reads Qt's data member 'bool
        Qt3DInput::Input::KeyboardDevice::KeyStates::Buttons::keyF6'.
        """
        #  reads the data member bool
        #      Qt3DInput::Input::KeyboardDevice::KeyStates::Buttons::keyF6
        return self.uglySide.call(
            'ritual_get_9Qt3DInput5Input14KeyboardDevice9KeyStates7Buttons5'
            'keyF6',
        )

      @keyF7.GET
      def _getKeyF7(self) -> bool:
        """
        Reads Qt's data member 'bool
        Qt3DInput::Input::KeyboardDevice::KeyStates::Buttons::keyF7'.
        """
        #  reads the data member bool
        #      Qt3DInput::Input::KeyboardDevice::KeyStates::Buttons::keyF7
        return self.uglySide.call(
            'ritual_get_9Qt3DInput5Input14KeyboardDevice9KeyStates7Buttons5'
            'keyF7',
        )

      @keyF8.GET
      def _getKeyF8(self) -> bool:
        """
        Reads Qt's data member 'bool
        Qt3DInput::Input::KeyboardDevice::KeyStates::Buttons::keyF8'.
        """
        #  reads the data member bool
        #      Qt3DInput::Input::KeyboardDevice::KeyStates::Buttons::keyF8
        return self.uglySide.call(
            'ritual_get_9Qt3DInput5Input14KeyboardDevice9KeyStates7Buttons5'
            'keyF8',
        )

      @keyF9.GET
      def _getKeyF9(self) -> bool:
        """
        Reads Qt's data member 'bool
        Qt3DInput::Input::KeyboardDevice::KeyStates::Buttons::keyF9'.
        """
        #  reads the data member bool
        #      Qt3DInput::Input::KeyboardDevice::KeyStates::Buttons::keyF9
        return self.uglySide.call(
            'ritual_get_9Qt3DInput5Input14KeyboardDevice9KeyStates7Buttons5'
            'keyF9',
        )

      @keyF10.GET
      def _getKeyF10(self) -> bool:
        """
        Reads Qt's data member 'bool
        Qt3DInput::Input::KeyboardDevice::KeyStates::Buttons::keyF10'.
        """
        #  reads the data member bool
        #      Qt3DInput::Input::KeyboardDevice::KeyStates::Buttons::keyF10
        return self.uglySide.call(
            'ritual_get_9Qt3DInput5Input14KeyboardDevice9KeyStates7Buttons6'
            'keyF10',
        )

      @keyF11.GET
      def _getKeyF11(self) -> bool:
        """
        Reads Qt's data member 'bool
        Qt3DInput::Input::KeyboardDevice::KeyStates::Buttons::keyF11'.
        """
        #  reads the data member bool
        #      Qt3DInput::Input::KeyboardDevice::KeyStates::Buttons::keyF11
        return self.uglySide.call(
            'ritual_get_9Qt3DInput5Input14KeyboardDevice9KeyStates7Buttons6'
            'keyF11',
        )

      @keyF12.GET
      def _getKeyF12(self) -> bool:
        """
        Reads Qt's data member 'bool
        Qt3DInput::Input::KeyboardDevice::KeyStates::Buttons::keyF12'.
        """
        #  reads the data member bool
        #      Qt3DInput::Input::KeyboardDevice::KeyStates::Buttons::keyF12
        return self.uglySide.call(
            'ritual_get_9Qt3DInput5Input14KeyboardDevice9KeyStates7Buttons6'
            'keyF12',
        )

      @keyF13.GET
      def _getKeyF13(self) -> bool:
        """
        Reads Qt's data member 'bool
        Qt3DInput::Input::KeyboardDevice::KeyStates::Buttons::keyF13'.
        """
        #  reads the data member bool
        #      Qt3DInput::Input::KeyboardDevice::KeyStates::Buttons::keyF13
        return self.uglySide.call(
            'ritual_get_9Qt3DInput5Input14KeyboardDevice9KeyStates7Buttons6'
            'keyF13',
        )

      @keyF14.GET
      def _getKeyF14(self) -> bool:
        """
        Reads Qt's data member 'bool
        Qt3DInput::Input::KeyboardDevice::KeyStates::Buttons::keyF14'.
        """
        #  reads the data member bool
        #      Qt3DInput::Input::KeyboardDevice::KeyStates::Buttons::keyF14
        return self.uglySide.call(
            'ritual_get_9Qt3DInput5Input14KeyboardDevice9KeyStates7Buttons6'
            'keyF14',
        )

      @keyF15.GET
      def _getKeyF15(self) -> bool:
        """
        Reads Qt's data member 'bool
        Qt3DInput::Input::KeyboardDevice::KeyStates::Buttons::keyF15'.
        """
        #  reads the data member bool
        #      Qt3DInput::Input::KeyboardDevice::KeyStates::Buttons::keyF15
        return self.uglySide.call(
            'ritual_get_9Qt3DInput5Input14KeyboardDevice9KeyStates7Buttons6'
            'keyF15',
        )

      @keyF16.GET
      def _getKeyF16(self) -> bool:
        """
        Reads Qt's data member 'bool
        Qt3DInput::Input::KeyboardDevice::KeyStates::Buttons::keyF16'.
        """
        #  reads the data member bool
        #      Qt3DInput::Input::KeyboardDevice::KeyStates::Buttons::keyF16
        return self.uglySide.call(
            'ritual_get_9Qt3DInput5Input14KeyboardDevice9KeyStates7Buttons6'
            'keyF16',
        )

      @keyF17.GET
      def _getKeyF17(self) -> bool:
        """
        Reads Qt's data member 'bool
        Qt3DInput::Input::KeyboardDevice::KeyStates::Buttons::keyF17'.
        """
        #  reads the data member bool
        #      Qt3DInput::Input::KeyboardDevice::KeyStates::Buttons::keyF17
        return self.uglySide.call(
            'ritual_get_9Qt3DInput5Input14KeyboardDevice9KeyStates7Buttons6'
            'keyF17',
        )

      @keyF18.GET
      def _getKeyF18(self) -> bool:
        """
        Reads Qt's data member 'bool
        Qt3DInput::Input::KeyboardDevice::KeyStates::Buttons::keyF18'.
        """
        #  reads the data member bool
        #      Qt3DInput::Input::KeyboardDevice::KeyStates::Buttons::keyF18
        return self.uglySide.call(
            'ritual_get_9Qt3DInput5Input14KeyboardDevice9KeyStates7Buttons6'
            'keyF18',
        )

      @keyF19.GET
      def _getKeyF19(self) -> bool:
        """
        Reads Qt's data member 'bool
        Qt3DInput::Input::KeyboardDevice::KeyStates::Buttons::keyF19'.
        """
        #  reads the data member bool
        #      Qt3DInput::Input::KeyboardDevice::KeyStates::Buttons::keyF19
        return self.uglySide.call(
            'ritual_get_9Qt3DInput5Input14KeyboardDevice9KeyStates7Buttons6'
            'keyF19',
        )

      @keyF20.GET
      def _getKeyF20(self) -> bool:
        """
        Reads Qt's data member 'bool
        Qt3DInput::Input::KeyboardDevice::KeyStates::Buttons::keyF20'.
        """
        #  reads the data member bool
        #      Qt3DInput::Input::KeyboardDevice::KeyStates::Buttons::keyF20
        return self.uglySide.call(
            'ritual_get_9Qt3DInput5Input14KeyboardDevice9KeyStates7Buttons6'
            'keyF20',
        )

      @keyF21.GET
      def _getKeyF21(self) -> bool:
        """
        Reads Qt's data member 'bool
        Qt3DInput::Input::KeyboardDevice::KeyStates::Buttons::keyF21'.
        """
        #  reads the data member bool
        #      Qt3DInput::Input::KeyboardDevice::KeyStates::Buttons::keyF21
        return self.uglySide.call(
            'ritual_get_9Qt3DInput5Input14KeyboardDevice9KeyStates7Buttons6'
            'keyF21',
        )

      @keyF22.GET
      def _getKeyF22(self) -> bool:
        """
        Reads Qt's data member 'bool
        Qt3DInput::Input::KeyboardDevice::KeyStates::Buttons::keyF22'.
        """
        #  reads the data member bool
        #      Qt3DInput::Input::KeyboardDevice::KeyStates::Buttons::keyF22
        return self.uglySide.call(
            'ritual_get_9Qt3DInput5Input14KeyboardDevice9KeyStates7Buttons6'
            'keyF22',
        )

      @keyF23.GET
      def _getKeyF23(self) -> bool:
        """
        Reads Qt's data member 'bool
        Qt3DInput::Input::KeyboardDevice::KeyStates::Buttons::keyF23'.
        """
        #  reads the data member bool
        #      Qt3DInput::Input::KeyboardDevice::KeyStates::Buttons::keyF23
        return self.uglySide.call(
            'ritual_get_9Qt3DInput5Input14KeyboardDevice9KeyStates7Buttons6'
            'keyF23',
        )

      @keyF24.GET
      def _getKeyF24(self) -> bool:
        """
        Reads Qt's data member 'bool
        Qt3DInput::Input::KeyboardDevice::KeyStates::Buttons::keyF24'.
        """
        #  reads the data member bool
        #      Qt3DInput::Input::KeyboardDevice::KeyStates::Buttons::keyF24
        return self.uglySide.call(
            'ritual_get_9Qt3DInput5Input14KeyboardDevice9KeyStates7Buttons6'
            'keyF24',
        )

      @keyF25.GET
      def _getKeyF25(self) -> bool:
        """
        Reads Qt's data member 'bool
        Qt3DInput::Input::KeyboardDevice::KeyStates::Buttons::keyF25'.
        """
        #  reads the data member bool
        #      Qt3DInput::Input::KeyboardDevice::KeyStates::Buttons::keyF25
        return self.uglySide.call(
            'ritual_get_9Qt3DInput5Input14KeyboardDevice9KeyStates7Buttons6'
            'keyF25',
        )

      @keyF26.GET
      def _getKeyF26(self) -> bool:
        """
        Reads Qt's data member 'bool
        Qt3DInput::Input::KeyboardDevice::KeyStates::Buttons::keyF26'.
        """
        #  reads the data member bool
        #      Qt3DInput::Input::KeyboardDevice::KeyStates::Buttons::keyF26
        return self.uglySide.call(
            'ritual_get_9Qt3DInput5Input14KeyboardDevice9KeyStates7Buttons6'
            'keyF26',
        )

      @keyF27.GET
      def _getKeyF27(self) -> bool:
        """
        Reads Qt's data member 'bool
        Qt3DInput::Input::KeyboardDevice::KeyStates::Buttons::keyF27'.
        """
        #  reads the data member bool
        #      Qt3DInput::Input::KeyboardDevice::KeyStates::Buttons::keyF27
        return self.uglySide.call(
            'ritual_get_9Qt3DInput5Input14KeyboardDevice9KeyStates7Buttons6'
            'keyF27',
        )

      @keyF28.GET
      def _getKeyF28(self) -> bool:
        """
        Reads Qt's data member 'bool
        Qt3DInput::Input::KeyboardDevice::KeyStates::Buttons::keyF28'.
        """
        #  reads the data member bool
        #      Qt3DInput::Input::KeyboardDevice::KeyStates::Buttons::keyF28
        return self.uglySide.call(
            'ritual_get_9Qt3DInput5Input14KeyboardDevice9KeyStates7Buttons6'
            'keyF28',
        )

      @keyF29.GET
      def _getKeyF29(self) -> bool:
        """
        Reads Qt's data member 'bool
        Qt3DInput::Input::KeyboardDevice::KeyStates::Buttons::keyF29'.
        """
        #  reads the data member bool
        #      Qt3DInput::Input::KeyboardDevice::KeyStates::Buttons::keyF29
        return self.uglySide.call(
            'ritual_get_9Qt3DInput5Input14KeyboardDevice9KeyStates7Buttons6'
            'keyF29',
        )

      @keyF30.GET
      def _getKeyF30(self) -> bool:
        """
        Reads Qt's data member 'bool
        Qt3DInput::Input::KeyboardDevice::KeyStates::Buttons::keyF30'.
        """
        #  reads the data member bool
        #      Qt3DInput::Input::KeyboardDevice::KeyStates::Buttons::keyF30
        return self.uglySide.call(
            'ritual_get_9Qt3DInput5Input14KeyboardDevice9KeyStates7Buttons6'
            'keyF30',
        )

      @keyF31.GET
      def _getKeyF31(self) -> bool:
        """
        Reads Qt's data member 'bool
        Qt3DInput::Input::KeyboardDevice::KeyStates::Buttons::keyF31'.
        """
        #  reads the data member bool
        #      Qt3DInput::Input::KeyboardDevice::KeyStates::Buttons::keyF31
        return self.uglySide.call(
            'ritual_get_9Qt3DInput5Input14KeyboardDevice9KeyStates7Buttons6'
            'keyF31',
        )

      @keyF32.GET
      def _getKeyF32(self) -> bool:
        """
        Reads Qt's data member 'bool
        Qt3DInput::Input::KeyboardDevice::KeyStates::Buttons::keyF32'.
        """
        #  reads the data member bool
        #      Qt3DInput::Input::KeyboardDevice::KeyStates::Buttons::keyF32
        return self.uglySide.call(
            'ritual_get_9Qt3DInput5Input14KeyboardDevice9KeyStates7Buttons6'
            'keyF32',
        )

      @keyF33.GET
      def _getKeyF33(self) -> bool:
        """
        Reads Qt's data member 'bool
        Qt3DInput::Input::KeyboardDevice::KeyStates::Buttons::keyF33'.
        """
        #  reads the data member bool
        #      Qt3DInput::Input::KeyboardDevice::KeyStates::Buttons::keyF33
        return self.uglySide.call(
            'ritual_get_9Qt3DInput5Input14KeyboardDevice9KeyStates7Buttons6'
            'keyF33',
        )

      @keyF34.GET
      def _getKeyF34(self) -> bool:
        """
        Reads Qt's data member 'bool
        Qt3DInput::Input::KeyboardDevice::KeyStates::Buttons::keyF34'.
        """
        #  reads the data member bool
        #      Qt3DInput::Input::KeyboardDevice::KeyStates::Buttons::keyF34
        return self.uglySide.call(
            'ritual_get_9Qt3DInput5Input14KeyboardDevice9KeyStates7Buttons6'
            'keyF34',
        )

      @keyF35.GET
      def _getKeyF35(self) -> bool:
        """
        Reads Qt's data member 'bool
        Qt3DInput::Input::KeyboardDevice::KeyStates::Buttons::keyF35'.
        """
        #  reads the data member bool
        #      Qt3DInput::Input::KeyboardDevice::KeyStates::Buttons::keyF35
        return self.uglySide.call(
            'ritual_get_9Qt3DInput5Input14KeyboardDevice9KeyStates7Buttons6'
            'keyF35',
        )

      @keySuper_L.GET
      def _getKeySuper_L(self) -> bool:
        """
        Reads Qt's data member 'bool
        Qt3DInput::Input::KeyboardDevice::KeyStates::Buttons::keySuper_L'.
        """
        #  reads the data member bool
        #      Qt3DInput::Input::KeyboardDevice::KeyStates::Buttons::
        #      keySuper_L
        return self.uglySide.call(
            'ritual_get_9Qt3DInput5Input14KeyboardDevice9KeyStates7Buttons1'
            '0keySuper_L',
        )

      @keySuper_R.GET
      def _getKeySuper_R(self) -> bool:
        """
        Reads Qt's data member 'bool
        Qt3DInput::Input::KeyboardDevice::KeyStates::Buttons::keySuper_R'.
        """
        #  reads the data member bool
        #      Qt3DInput::Input::KeyboardDevice::KeyStates::Buttons::
        #      keySuper_R
        return self.uglySide.call(
            'ritual_get_9Qt3DInput5Input14KeyboardDevice9KeyStates7Buttons1'
            '0keySuper_R',
        )

      @keyMenu.GET
      def _getKeyMenu(self) -> bool:
        """
        Reads Qt's data member 'bool
        Qt3DInput::Input::KeyboardDevice::KeyStates::Buttons::keyMenu'.
        """
        #  reads the data member bool
        #      Qt3DInput::Input::KeyboardDevice::KeyStates::Buttons::keyMenu
        return self.uglySide.call(
            'ritual_get_9Qt3DInput5Input14KeyboardDevice9KeyStates7Buttons7'
            'keyMenu',
        )

      @keyHyper_L.GET
      def _getKeyHyper_L(self) -> bool:
        """
        Reads Qt's data member 'bool
        Qt3DInput::Input::KeyboardDevice::KeyStates::Buttons::keyHyper_L'.
        """
        #  reads the data member bool
        #      Qt3DInput::Input::KeyboardDevice::KeyStates::Buttons::
        #      keyHyper_L
        return self.uglySide.call(
            'ritual_get_9Qt3DInput5Input14KeyboardDevice9KeyStates7Buttons1'
            '0keyHyper_L',
        )

      @keyHyper_R.GET
      def _getKeyHyper_R(self) -> bool:
        """
        Reads Qt's data member 'bool
        Qt3DInput::Input::KeyboardDevice::KeyStates::Buttons::keyHyper_R'.
        """
        #  reads the data member bool
        #      Qt3DInput::Input::KeyboardDevice::KeyStates::Buttons::
        #      keyHyper_R
        return self.uglySide.call(
            'ritual_get_9Qt3DInput5Input14KeyboardDevice9KeyStates7Buttons1'
            '0keyHyper_R',
        )

      @keyHelp.GET
      def _getKeyHelp(self) -> bool:
        """
        Reads Qt's data member 'bool
        Qt3DInput::Input::KeyboardDevice::KeyStates::Buttons::keyHelp'.
        """
        #  reads the data member bool
        #      Qt3DInput::Input::KeyboardDevice::KeyStates::Buttons::keyHelp
        return self.uglySide.call(
            'ritual_get_9Qt3DInput5Input14KeyboardDevice9KeyStates7Buttons7'
            'keyHelp',
        )

      @keyDirection_L.GET
      def _getKeyDirection_L(self) -> bool:
        """
        Reads Qt's data member 'bool
        Qt3DInput::Input::KeyboardDevice::KeyStates::Buttons::keyDirection_L'.
        """
        #  reads the data member bool
        #      Qt3DInput::Input::KeyboardDevice::KeyStates::Buttons::
        #      keyDirection_L
        return self.uglySide.call(
            'ritual_get_9Qt3DInput5Input14KeyboardDevice9KeyStates7Buttons1'
            '4keyDirection_L',
        )

      @keyDirection_R.GET
      def _getKeyDirection_R(self) -> bool:
        """
        Reads Qt's data member 'bool
        Qt3DInput::Input::KeyboardDevice::KeyStates::Buttons::keyDirection_R'.
        """
        #  reads the data member bool
        #      Qt3DInput::Input::KeyboardDevice::KeyStates::Buttons::
        #      keyDirection_R
        return self.uglySide.call(
            'ritual_get_9Qt3DInput5Input14KeyboardDevice9KeyStates7Buttons1'
            '4keyDirection_R',
        )

      @keySpace.GET
      def _getKeySpace(self) -> bool:
        """
        Reads Qt's data member 'bool
        Qt3DInput::Input::KeyboardDevice::KeyStates::Buttons::keySpace'.
        """
        #  reads the data member bool
        #      Qt3DInput::Input::KeyboardDevice::KeyStates::Buttons::keySpace
        return self.uglySide.call(
            'ritual_get_9Qt3DInput5Input14KeyboardDevice9KeyStates7Buttons8'
            'keySpace',
        )

      @keyAny.GET
      def _getKeyAny(self) -> bool:
        """
        Reads Qt's data member 'bool
        Qt3DInput::Input::KeyboardDevice::KeyStates::Buttons::keyAny'.
        """
        #  reads the data member bool
        #      Qt3DInput::Input::KeyboardDevice::KeyStates::Buttons::keyAny
        return self.uglySide.call(
            'ritual_get_9Qt3DInput5Input14KeyboardDevice9KeyStates7Buttons6'
            'keyAny',
        )

      @keyExclam.GET
      def _getKeyExclam(self) -> bool:
        """
        Reads Qt's data member 'bool
        Qt3DInput::Input::KeyboardDevice::KeyStates::Buttons::keyExclam'.
        """
        #  reads the data member bool
        #      Qt3DInput::Input::KeyboardDevice::KeyStates::Buttons::
        #      keyExclam
        return self.uglySide.call(
            'ritual_get_9Qt3DInput5Input14KeyboardDevice9KeyStates7Buttons9'
            'keyExclam',
        )

      @keyQuoteDbl.GET
      def _getKeyQuoteDbl(self) -> bool:
        """
        Reads Qt's data member 'bool
        Qt3DInput::Input::KeyboardDevice::KeyStates::Buttons::keyQuoteDbl'.
        """
        #  reads the data member bool
        #      Qt3DInput::Input::KeyboardDevice::KeyStates::Buttons::
        #      keyQuoteDbl
        return self.uglySide.call(
            'ritual_get_9Qt3DInput5Input14KeyboardDevice9KeyStates7Buttons1'
            '1keyQuoteDbl',
        )

      @keyNumberSign.GET
      def _getKeyNumberSign(self) -> bool:
        """
        Reads Qt's data member 'bool
        Qt3DInput::Input::KeyboardDevice::KeyStates::Buttons::keyNumberSign'.
        """
        #  reads the data member bool
        #      Qt3DInput::Input::KeyboardDevice::KeyStates::Buttons::
        #      keyNumberSign
        return self.uglySide.call(
            'ritual_get_9Qt3DInput5Input14KeyboardDevice9KeyStates7Buttons1'
            '3keyNumberSign',
        )

      @keyDollar.GET
      def _getKeyDollar(self) -> bool:
        """
        Reads Qt's data member 'bool
        Qt3DInput::Input::KeyboardDevice::KeyStates::Buttons::keyDollar'.
        """
        #  reads the data member bool
        #      Qt3DInput::Input::KeyboardDevice::KeyStates::Buttons::
        #      keyDollar
        return self.uglySide.call(
            'ritual_get_9Qt3DInput5Input14KeyboardDevice9KeyStates7Buttons9'
            'keyDollar',
        )

      @keyPercent.GET
      def _getKeyPercent(self) -> bool:
        """
        Reads Qt's data member 'bool
        Qt3DInput::Input::KeyboardDevice::KeyStates::Buttons::keyPercent'.
        """
        #  reads the data member bool
        #      Qt3DInput::Input::KeyboardDevice::KeyStates::Buttons::
        #      keyPercent
        return self.uglySide.call(
            'ritual_get_9Qt3DInput5Input14KeyboardDevice9KeyStates7Buttons1'
            '0keyPercent',
        )

      @keyAmpersand.GET
      def _getKeyAmpersand(self) -> bool:
        """
        Reads Qt's data member 'bool
        Qt3DInput::Input::KeyboardDevice::KeyStates::Buttons::keyAmpersand'.
        """
        #  reads the data member bool
        #      Qt3DInput::Input::KeyboardDevice::KeyStates::Buttons::
        #      keyAmpersand
        return self.uglySide.call(
            'ritual_get_9Qt3DInput5Input14KeyboardDevice9KeyStates7Buttons1'
            '2keyAmpersand',
        )

      @keyApostrophe.GET
      def _getKeyApostrophe(self) -> bool:
        """
        Reads Qt's data member 'bool
        Qt3DInput::Input::KeyboardDevice::KeyStates::Buttons::keyApostrophe'.
        """
        #  reads the data member bool
        #      Qt3DInput::Input::KeyboardDevice::KeyStates::Buttons::
        #      keyApostrophe
        return self.uglySide.call(
            'ritual_get_9Qt3DInput5Input14KeyboardDevice9KeyStates7Buttons1'
            '3keyApostrophe',
        )

      @keyParenLeft.GET
      def _getKeyParenLeft(self) -> bool:
        """
        Reads Qt's data member 'bool
        Qt3DInput::Input::KeyboardDevice::KeyStates::Buttons::keyParenLeft'.
        """
        #  reads the data member bool
        #      Qt3DInput::Input::KeyboardDevice::KeyStates::Buttons::
        #      keyParenLeft
        return self.uglySide.call(
            'ritual_get_9Qt3DInput5Input14KeyboardDevice9KeyStates7Buttons1'
            '2keyParenLeft',
        )

      @keyParenRight.GET
      def _getKeyParenRight(self) -> bool:
        """
        Reads Qt's data member 'bool
        Qt3DInput::Input::KeyboardDevice::KeyStates::Buttons::keyParenRight'.
        """
        #  reads the data member bool
        #      Qt3DInput::Input::KeyboardDevice::KeyStates::Buttons::
        #      keyParenRight
        return self.uglySide.call(
            'ritual_get_9Qt3DInput5Input14KeyboardDevice9KeyStates7Buttons1'
            '3keyParenRight',
        )

      @keyAsterisk.GET
      def _getKeyAsterisk(self) -> bool:
        """
        Reads Qt's data member 'bool
        Qt3DInput::Input::KeyboardDevice::KeyStates::Buttons::keyAsterisk'.
        """
        #  reads the data member bool
        #      Qt3DInput::Input::KeyboardDevice::KeyStates::Buttons::
        #      keyAsterisk
        return self.uglySide.call(
            'ritual_get_9Qt3DInput5Input14KeyboardDevice9KeyStates7Buttons1'
            '1keyAsterisk',
        )

      @keyPlus.GET
      def _getKeyPlus(self) -> bool:
        """
        Reads Qt's data member 'bool
        Qt3DInput::Input::KeyboardDevice::KeyStates::Buttons::keyPlus'.
        """
        #  reads the data member bool
        #      Qt3DInput::Input::KeyboardDevice::KeyStates::Buttons::keyPlus
        return self.uglySide.call(
            'ritual_get_9Qt3DInput5Input14KeyboardDevice9KeyStates7Buttons7'
            'keyPlus',
        )

      @keyComma.GET
      def _getKeyComma(self) -> bool:
        """
        Reads Qt's data member 'bool
        Qt3DInput::Input::KeyboardDevice::KeyStates::Buttons::keyComma'.
        """
        #  reads the data member bool
        #      Qt3DInput::Input::KeyboardDevice::KeyStates::Buttons::keyComma
        return self.uglySide.call(
            'ritual_get_9Qt3DInput5Input14KeyboardDevice9KeyStates7Buttons8'
            'keyComma',
        )

      @keyMinus.GET
      def _getKeyMinus(self) -> bool:
        """
        Reads Qt's data member 'bool
        Qt3DInput::Input::KeyboardDevice::KeyStates::Buttons::keyMinus'.
        """
        #  reads the data member bool
        #      Qt3DInput::Input::KeyboardDevice::KeyStates::Buttons::keyMinus
        return self.uglySide.call(
            'ritual_get_9Qt3DInput5Input14KeyboardDevice9KeyStates7Buttons8'
            'keyMinus',
        )

      @keyPeriod.GET
      def _getKeyPeriod(self) -> bool:
        """
        Reads Qt's data member 'bool
        Qt3DInput::Input::KeyboardDevice::KeyStates::Buttons::keyPeriod'.
        """
        #  reads the data member bool
        #      Qt3DInput::Input::KeyboardDevice::KeyStates::Buttons::
        #      keyPeriod
        return self.uglySide.call(
            'ritual_get_9Qt3DInput5Input14KeyboardDevice9KeyStates7Buttons9'
            'keyPeriod',
        )

      @keySlash.GET
      def _getKeySlash(self) -> bool:
        """
        Reads Qt's data member 'bool
        Qt3DInput::Input::KeyboardDevice::KeyStates::Buttons::keySlash'.
        """
        #  reads the data member bool
        #      Qt3DInput::Input::KeyboardDevice::KeyStates::Buttons::keySlash
        return self.uglySide.call(
            'ritual_get_9Qt3DInput5Input14KeyboardDevice9KeyStates7Buttons8'
            'keySlash',
        )

      @key0.GET
      def _getKey0(self) -> bool:
        """
        Reads Qt's data member 'bool
        Qt3DInput::Input::KeyboardDevice::KeyStates::Buttons::key0'.
        """
        #  reads the data member bool
        #      Qt3DInput::Input::KeyboardDevice::KeyStates::Buttons::key0
        return self.uglySide.call(
            'ritual_get_9Qt3DInput5Input14KeyboardDevice9KeyStates7Buttons4'
            'key0',
        )

      @key1.GET
      def _getKey1(self) -> bool:
        """
        Reads Qt's data member 'bool
        Qt3DInput::Input::KeyboardDevice::KeyStates::Buttons::key1'.
        """
        #  reads the data member bool
        #      Qt3DInput::Input::KeyboardDevice::KeyStates::Buttons::key1
        return self.uglySide.call(
            'ritual_get_9Qt3DInput5Input14KeyboardDevice9KeyStates7Buttons4'
            'key1',
        )

      @key2.GET
      def _getKey2(self) -> bool:
        """
        Reads Qt's data member 'bool
        Qt3DInput::Input::KeyboardDevice::KeyStates::Buttons::key2'.
        """
        #  reads the data member bool
        #      Qt3DInput::Input::KeyboardDevice::KeyStates::Buttons::key2
        return self.uglySide.call(
            'ritual_get_9Qt3DInput5Input14KeyboardDevice9KeyStates7Buttons4'
            'key2',
        )

      @key3.GET
      def _getKey3(self) -> bool:
        """
        Reads Qt's data member 'bool
        Qt3DInput::Input::KeyboardDevice::KeyStates::Buttons::key3'.
        """
        #  reads the data member bool
        #      Qt3DInput::Input::KeyboardDevice::KeyStates::Buttons::key3
        return self.uglySide.call(
            'ritual_get_9Qt3DInput5Input14KeyboardDevice9KeyStates7Buttons4'
            'key3',
        )

      @key4.GET
      def _getKey4(self) -> bool:
        """
        Reads Qt's data member 'bool
        Qt3DInput::Input::KeyboardDevice::KeyStates::Buttons::key4'.
        """
        #  reads the data member bool
        #      Qt3DInput::Input::KeyboardDevice::KeyStates::Buttons::key4
        return self.uglySide.call(
            'ritual_get_9Qt3DInput5Input14KeyboardDevice9KeyStates7Buttons4'
            'key4',
        )

      @key5.GET
      def _getKey5(self) -> bool:
        """
        Reads Qt's data member 'bool
        Qt3DInput::Input::KeyboardDevice::KeyStates::Buttons::key5'.
        """
        #  reads the data member bool
        #      Qt3DInput::Input::KeyboardDevice::KeyStates::Buttons::key5
        return self.uglySide.call(
            'ritual_get_9Qt3DInput5Input14KeyboardDevice9KeyStates7Buttons4'
            'key5',
        )

      @key6.GET
      def _getKey6(self) -> bool:
        """
        Reads Qt's data member 'bool
        Qt3DInput::Input::KeyboardDevice::KeyStates::Buttons::key6'.
        """
        #  reads the data member bool
        #      Qt3DInput::Input::KeyboardDevice::KeyStates::Buttons::key6
        return self.uglySide.call(
            'ritual_get_9Qt3DInput5Input14KeyboardDevice9KeyStates7Buttons4'
            'key6',
        )

      @key7.GET
      def _getKey7(self) -> bool:
        """
        Reads Qt's data member 'bool
        Qt3DInput::Input::KeyboardDevice::KeyStates::Buttons::key7'.
        """
        #  reads the data member bool
        #      Qt3DInput::Input::KeyboardDevice::KeyStates::Buttons::key7
        return self.uglySide.call(
            'ritual_get_9Qt3DInput5Input14KeyboardDevice9KeyStates7Buttons4'
            'key7',
        )

      @key8.GET
      def _getKey8(self) -> bool:
        """
        Reads Qt's data member 'bool
        Qt3DInput::Input::KeyboardDevice::KeyStates::Buttons::key8'.
        """
        #  reads the data member bool
        #      Qt3DInput::Input::KeyboardDevice::KeyStates::Buttons::key8
        return self.uglySide.call(
            'ritual_get_9Qt3DInput5Input14KeyboardDevice9KeyStates7Buttons4'
            'key8',
        )

      @key9.GET
      def _getKey9(self) -> bool:
        """
        Reads Qt's data member 'bool
        Qt3DInput::Input::KeyboardDevice::KeyStates::Buttons::key9'.
        """
        #  reads the data member bool
        #      Qt3DInput::Input::KeyboardDevice::KeyStates::Buttons::key9
        return self.uglySide.call(
            'ritual_get_9Qt3DInput5Input14KeyboardDevice9KeyStates7Buttons4'
            'key9',
        )

      @keyColon.GET
      def _getKeyColon(self) -> bool:
        """
        Reads Qt's data member 'bool
        Qt3DInput::Input::KeyboardDevice::KeyStates::Buttons::keyColon'.
        """
        #  reads the data member bool
        #      Qt3DInput::Input::KeyboardDevice::KeyStates::Buttons::keyColon
        return self.uglySide.call(
            'ritual_get_9Qt3DInput5Input14KeyboardDevice9KeyStates7Buttons8'
            'keyColon',
        )

      @keySemicolon.GET
      def _getKeySemicolon(self) -> bool:
        """
        Reads Qt's data member 'bool
        Qt3DInput::Input::KeyboardDevice::KeyStates::Buttons::keySemicolon'.
        """
        #  reads the data member bool
        #      Qt3DInput::Input::KeyboardDevice::KeyStates::Buttons::
        #      keySemicolon
        return self.uglySide.call(
            'ritual_get_9Qt3DInput5Input14KeyboardDevice9KeyStates7Buttons1'
            '2keySemicolon',
        )

      @keyLess.GET
      def _getKeyLess(self) -> bool:
        """
        Reads Qt's data member 'bool
        Qt3DInput::Input::KeyboardDevice::KeyStates::Buttons::keyLess'.
        """
        #  reads the data member bool
        #      Qt3DInput::Input::KeyboardDevice::KeyStates::Buttons::keyLess
        return self.uglySide.call(
            'ritual_get_9Qt3DInput5Input14KeyboardDevice9KeyStates7Buttons7'
            'keyLess',
        )

      @keyEqual.GET
      def _getKeyEqual(self) -> bool:
        """
        Reads Qt's data member 'bool
        Qt3DInput::Input::KeyboardDevice::KeyStates::Buttons::keyEqual'.
        """
        #  reads the data member bool
        #      Qt3DInput::Input::KeyboardDevice::KeyStates::Buttons::keyEqual
        return self.uglySide.call(
            'ritual_get_9Qt3DInput5Input14KeyboardDevice9KeyStates7Buttons8'
            'keyEqual',
        )

      @keyGreater.GET
      def _getKeyGreater(self) -> bool:
        """
        Reads Qt's data member 'bool
        Qt3DInput::Input::KeyboardDevice::KeyStates::Buttons::keyGreater'.
        """
        #  reads the data member bool
        #      Qt3DInput::Input::KeyboardDevice::KeyStates::Buttons::
        #      keyGreater
        return self.uglySide.call(
            'ritual_get_9Qt3DInput5Input14KeyboardDevice9KeyStates7Buttons1'
            '0keyGreater',
        )

      @keyQuestion.GET
      def _getKeyQuestion(self) -> bool:
        """
        Reads Qt's data member 'bool
        Qt3DInput::Input::KeyboardDevice::KeyStates::Buttons::keyQuestion'.
        """
        #  reads the data member bool
        #      Qt3DInput::Input::KeyboardDevice::KeyStates::Buttons::
        #      keyQuestion
        return self.uglySide.call(
            'ritual_get_9Qt3DInput5Input14KeyboardDevice9KeyStates7Buttons1'
            '1keyQuestion',
        )

      @keyAt.GET
      def _getKeyAt(self) -> bool:
        """
        Reads Qt's data member 'bool
        Qt3DInput::Input::KeyboardDevice::KeyStates::Buttons::keyAt'.
        """
        #  reads the data member bool
        #      Qt3DInput::Input::KeyboardDevice::KeyStates::Buttons::keyAt
        return self.uglySide.call(
            'ritual_get_9Qt3DInput5Input14KeyboardDevice9KeyStates7Buttons5'
            'keyAt',
        )

      @keyA.GET
      def _getKeyA(self) -> bool:
        """
        Reads Qt's data member 'bool
        Qt3DInput::Input::KeyboardDevice::KeyStates::Buttons::keyA'.
        """
        #  reads the data member bool
        #      Qt3DInput::Input::KeyboardDevice::KeyStates::Buttons::keyA
        return self.uglySide.call(
            'ritual_get_9Qt3DInput5Input14KeyboardDevice9KeyStates7Buttons4'
            'keyA',
        )

      @keyB.GET
      def _getKeyB(self) -> bool:
        """
        Reads Qt's data member 'bool
        Qt3DInput::Input::KeyboardDevice::KeyStates::Buttons::keyB'.
        """
        #  reads the data member bool
        #      Qt3DInput::Input::KeyboardDevice::KeyStates::Buttons::keyB
        return self.uglySide.call(
            'ritual_get_9Qt3DInput5Input14KeyboardDevice9KeyStates7Buttons4'
            'keyB',
        )

      @keyC.GET
      def _getKeyC(self) -> bool:
        """
        Reads Qt's data member 'bool
        Qt3DInput::Input::KeyboardDevice::KeyStates::Buttons::keyC'.
        """
        #  reads the data member bool
        #      Qt3DInput::Input::KeyboardDevice::KeyStates::Buttons::keyC
        return self.uglySide.call(
            'ritual_get_9Qt3DInput5Input14KeyboardDevice9KeyStates7Buttons4'
            'keyC',
        )

      @keyD.GET
      def _getKeyD(self) -> bool:
        """
        Reads Qt's data member 'bool
        Qt3DInput::Input::KeyboardDevice::KeyStates::Buttons::keyD'.
        """
        #  reads the data member bool
        #      Qt3DInput::Input::KeyboardDevice::KeyStates::Buttons::keyD
        return self.uglySide.call(
            'ritual_get_9Qt3DInput5Input14KeyboardDevice9KeyStates7Buttons4'
            'keyD',
        )

      @keyE.GET
      def _getKeyE(self) -> bool:
        """
        Reads Qt's data member 'bool
        Qt3DInput::Input::KeyboardDevice::KeyStates::Buttons::keyE'.
        """
        #  reads the data member bool
        #      Qt3DInput::Input::KeyboardDevice::KeyStates::Buttons::keyE
        return self.uglySide.call(
            'ritual_get_9Qt3DInput5Input14KeyboardDevice9KeyStates7Buttons4'
            'keyE',
        )

      @keyF.GET
      def _getKeyF(self) -> bool:
        """
        Reads Qt's data member 'bool
        Qt3DInput::Input::KeyboardDevice::KeyStates::Buttons::keyF'.
        """
        #  reads the data member bool
        #      Qt3DInput::Input::KeyboardDevice::KeyStates::Buttons::keyF
        return self.uglySide.call(
            'ritual_get_9Qt3DInput5Input14KeyboardDevice9KeyStates7Buttons4'
            'keyF',
        )

      @keyG.GET
      def _getKeyG(self) -> bool:
        """
        Reads Qt's data member 'bool
        Qt3DInput::Input::KeyboardDevice::KeyStates::Buttons::keyG'.
        """
        #  reads the data member bool
        #      Qt3DInput::Input::KeyboardDevice::KeyStates::Buttons::keyG
        return self.uglySide.call(
            'ritual_get_9Qt3DInput5Input14KeyboardDevice9KeyStates7Buttons4'
            'keyG',
        )

      @keyH.GET
      def _getKeyH(self) -> bool:
        """
        Reads Qt's data member 'bool
        Qt3DInput::Input::KeyboardDevice::KeyStates::Buttons::keyH'.
        """
        #  reads the data member bool
        #      Qt3DInput::Input::KeyboardDevice::KeyStates::Buttons::keyH
        return self.uglySide.call(
            'ritual_get_9Qt3DInput5Input14KeyboardDevice9KeyStates7Buttons4'
            'keyH',
        )

      @keyI.GET
      def _getKeyI(self) -> bool:
        """
        Reads Qt's data member 'bool
        Qt3DInput::Input::KeyboardDevice::KeyStates::Buttons::keyI'.
        """
        #  reads the data member bool
        #      Qt3DInput::Input::KeyboardDevice::KeyStates::Buttons::keyI
        return self.uglySide.call(
            'ritual_get_9Qt3DInput5Input14KeyboardDevice9KeyStates7Buttons4'
            'keyI',
        )

      @keyJ.GET
      def _getKeyJ(self) -> bool:
        """
        Reads Qt's data member 'bool
        Qt3DInput::Input::KeyboardDevice::KeyStates::Buttons::keyJ'.
        """
        #  reads the data member bool
        #      Qt3DInput::Input::KeyboardDevice::KeyStates::Buttons::keyJ
        return self.uglySide.call(
            'ritual_get_9Qt3DInput5Input14KeyboardDevice9KeyStates7Buttons4'
            'keyJ',
        )

      @keyK.GET
      def _getKeyK(self) -> bool:
        """
        Reads Qt's data member 'bool
        Qt3DInput::Input::KeyboardDevice::KeyStates::Buttons::keyK'.
        """
        #  reads the data member bool
        #      Qt3DInput::Input::KeyboardDevice::KeyStates::Buttons::keyK
        return self.uglySide.call(
            'ritual_get_9Qt3DInput5Input14KeyboardDevice9KeyStates7Buttons4'
            'keyK',
        )

      @keyL.GET
      def _getKeyL(self) -> bool:
        """
        Reads Qt's data member 'bool
        Qt3DInput::Input::KeyboardDevice::KeyStates::Buttons::keyL'.
        """
        #  reads the data member bool
        #      Qt3DInput::Input::KeyboardDevice::KeyStates::Buttons::keyL
        return self.uglySide.call(
            'ritual_get_9Qt3DInput5Input14KeyboardDevice9KeyStates7Buttons4'
            'keyL',
        )

      @keyM.GET
      def _getKeyM(self) -> bool:
        """
        Reads Qt's data member 'bool
        Qt3DInput::Input::KeyboardDevice::KeyStates::Buttons::keyM'.
        """
        #  reads the data member bool
        #      Qt3DInput::Input::KeyboardDevice::KeyStates::Buttons::keyM
        return self.uglySide.call(
            'ritual_get_9Qt3DInput5Input14KeyboardDevice9KeyStates7Buttons4'
            'keyM',
        )

      @keyN.GET
      def _getKeyN(self) -> bool:
        """
        Reads Qt's data member 'bool
        Qt3DInput::Input::KeyboardDevice::KeyStates::Buttons::keyN'.
        """
        #  reads the data member bool
        #      Qt3DInput::Input::KeyboardDevice::KeyStates::Buttons::keyN
        return self.uglySide.call(
            'ritual_get_9Qt3DInput5Input14KeyboardDevice9KeyStates7Buttons4'
            'keyN',
        )

      @keyO.GET
      def _getKeyO(self) -> bool:
        """
        Reads Qt's data member 'bool
        Qt3DInput::Input::KeyboardDevice::KeyStates::Buttons::keyO'.
        """
        #  reads the data member bool
        #      Qt3DInput::Input::KeyboardDevice::KeyStates::Buttons::keyO
        return self.uglySide.call(
            'ritual_get_9Qt3DInput5Input14KeyboardDevice9KeyStates7Buttons4'
            'keyO',
        )

      @keyP.GET
      def _getKeyP(self) -> bool:
        """
        Reads Qt's data member 'bool
        Qt3DInput::Input::KeyboardDevice::KeyStates::Buttons::keyP'.
        """
        #  reads the data member bool
        #      Qt3DInput::Input::KeyboardDevice::KeyStates::Buttons::keyP
        return self.uglySide.call(
            'ritual_get_9Qt3DInput5Input14KeyboardDevice9KeyStates7Buttons4'
            'keyP',
        )

      @keyQ.GET
      def _getKeyQ(self) -> bool:
        """
        Reads Qt's data member 'bool
        Qt3DInput::Input::KeyboardDevice::KeyStates::Buttons::keyQ'.
        """
        #  reads the data member bool
        #      Qt3DInput::Input::KeyboardDevice::KeyStates::Buttons::keyQ
        return self.uglySide.call(
            'ritual_get_9Qt3DInput5Input14KeyboardDevice9KeyStates7Buttons4'
            'keyQ',
        )

      @keyR.GET
      def _getKeyR(self) -> bool:
        """
        Reads Qt's data member 'bool
        Qt3DInput::Input::KeyboardDevice::KeyStates::Buttons::keyR'.
        """
        #  reads the data member bool
        #      Qt3DInput::Input::KeyboardDevice::KeyStates::Buttons::keyR
        return self.uglySide.call(
            'ritual_get_9Qt3DInput5Input14KeyboardDevice9KeyStates7Buttons4'
            'keyR',
        )

      @keyS.GET
      def _getKeyS(self) -> bool:
        """
        Reads Qt's data member 'bool
        Qt3DInput::Input::KeyboardDevice::KeyStates::Buttons::keyS'.
        """
        #  reads the data member bool
        #      Qt3DInput::Input::KeyboardDevice::KeyStates::Buttons::keyS
        return self.uglySide.call(
            'ritual_get_9Qt3DInput5Input14KeyboardDevice9KeyStates7Buttons4'
            'keyS',
        )

      @keyT.GET
      def _getKeyT(self) -> bool:
        """
        Reads Qt's data member 'bool
        Qt3DInput::Input::KeyboardDevice::KeyStates::Buttons::keyT'.
        """
        #  reads the data member bool
        #      Qt3DInput::Input::KeyboardDevice::KeyStates::Buttons::keyT
        return self.uglySide.call(
            'ritual_get_9Qt3DInput5Input14KeyboardDevice9KeyStates7Buttons4'
            'keyT',
        )

      @keyU.GET
      def _getKeyU(self) -> bool:
        """
        Reads Qt's data member 'bool
        Qt3DInput::Input::KeyboardDevice::KeyStates::Buttons::keyU'.
        """
        #  reads the data member bool
        #      Qt3DInput::Input::KeyboardDevice::KeyStates::Buttons::keyU
        return self.uglySide.call(
            'ritual_get_9Qt3DInput5Input14KeyboardDevice9KeyStates7Buttons4'
            'keyU',
        )

      @keyV.GET
      def _getKeyV(self) -> bool:
        """
        Reads Qt's data member 'bool
        Qt3DInput::Input::KeyboardDevice::KeyStates::Buttons::keyV'.
        """
        #  reads the data member bool
        #      Qt3DInput::Input::KeyboardDevice::KeyStates::Buttons::keyV
        return self.uglySide.call(
            'ritual_get_9Qt3DInput5Input14KeyboardDevice9KeyStates7Buttons4'
            'keyV',
        )

      @keyW.GET
      def _getKeyW(self) -> bool:
        """
        Reads Qt's data member 'bool
        Qt3DInput::Input::KeyboardDevice::KeyStates::Buttons::keyW'.
        """
        #  reads the data member bool
        #      Qt3DInput::Input::KeyboardDevice::KeyStates::Buttons::keyW
        return self.uglySide.call(
            'ritual_get_9Qt3DInput5Input14KeyboardDevice9KeyStates7Buttons4'
            'keyW',
        )

      @keyX.GET
      def _getKeyX(self) -> bool:
        """
        Reads Qt's data member 'bool
        Qt3DInput::Input::KeyboardDevice::KeyStates::Buttons::keyX'.
        """
        #  reads the data member bool
        #      Qt3DInput::Input::KeyboardDevice::KeyStates::Buttons::keyX
        return self.uglySide.call(
            'ritual_get_9Qt3DInput5Input14KeyboardDevice9KeyStates7Buttons4'
            'keyX',
        )

      @keyY.GET
      def _getKeyY(self) -> bool:
        """
        Reads Qt's data member 'bool
        Qt3DInput::Input::KeyboardDevice::KeyStates::Buttons::keyY'.
        """
        #  reads the data member bool
        #      Qt3DInput::Input::KeyboardDevice::KeyStates::Buttons::keyY
        return self.uglySide.call(
            'ritual_get_9Qt3DInput5Input14KeyboardDevice9KeyStates7Buttons4'
            'keyY',
        )

      @keyZ.GET
      def _getKeyZ(self) -> bool:
        """
        Reads Qt's data member 'bool
        Qt3DInput::Input::KeyboardDevice::KeyStates::Buttons::keyZ'.
        """
        #  reads the data member bool
        #      Qt3DInput::Input::KeyboardDevice::KeyStates::Buttons::keyZ
        return self.uglySide.call(
            'ritual_get_9Qt3DInput5Input14KeyboardDevice9KeyStates7Buttons4'
            'keyZ',
        )

      @keyBracketLeft.GET
      def _getKeyBracketLeft(self) -> bool:
        """
        Reads Qt's data member 'bool
        Qt3DInput::Input::KeyboardDevice::KeyStates::Buttons::keyBracketLeft'.
        """
        #  reads the data member bool
        #      Qt3DInput::Input::KeyboardDevice::KeyStates::Buttons::
        #      keyBracketLeft
        return self.uglySide.call(
            'ritual_get_9Qt3DInput5Input14KeyboardDevice9KeyStates7Buttons1'
            '4keyBracketLeft',
        )

      @keyBackslash.GET
      def _getKeyBackslash(self) -> bool:
        """
        Reads Qt's data member 'bool
        Qt3DInput::Input::KeyboardDevice::KeyStates::Buttons::keyBackslash'.
        """
        #  reads the data member bool
        #      Qt3DInput::Input::KeyboardDevice::KeyStates::Buttons::
        #      keyBackslash
        return self.uglySide.call(
            'ritual_get_9Qt3DInput5Input14KeyboardDevice9KeyStates7Buttons1'
            '2keyBackslash',
        )

      @keyBracketRight.GET
      def _getKeyBracketRight(self) -> bool:
        """
        Reads Qt's data member 'bool
        Qt3DInput::Input::KeyboardDevice::KeyStates::Buttons::keyBracketRight'.
        """
        #  reads the data member bool
        #      Qt3DInput::Input::KeyboardDevice::KeyStates::Buttons::
        #      keyBracketRight
        return self.uglySide.call(
            'ritual_get_9Qt3DInput5Input14KeyboardDevice9KeyStates7Buttons1'
            '5keyBracketRight',
        )

      @keyAsciiCircum.GET
      def _getKeyAsciiCircum(self) -> bool:
        """
        Reads Qt's data member 'bool
        Qt3DInput::Input::KeyboardDevice::KeyStates::Buttons::keyAsciiCircum'.
        """
        #  reads the data member bool
        #      Qt3DInput::Input::KeyboardDevice::KeyStates::Buttons::
        #      keyAsciiCircum
        return self.uglySide.call(
            'ritual_get_9Qt3DInput5Input14KeyboardDevice9KeyStates7Buttons1'
            '4keyAsciiCircum',
        )

      @keyUnderscore.GET
      def _getKeyUnderscore(self) -> bool:
        """
        Reads Qt's data member 'bool
        Qt3DInput::Input::KeyboardDevice::KeyStates::Buttons::keyUnderscore'.
        """
        #  reads the data member bool
        #      Qt3DInput::Input::KeyboardDevice::KeyStates::Buttons::
        #      keyUnderscore
        return self.uglySide.call(
            'ritual_get_9Qt3DInput5Input14KeyboardDevice9KeyStates7Buttons1'
            '3keyUnderscore',
        )

      @keyQuoteLeft.GET
      def _getKeyQuoteLeft(self) -> bool:
        """
        Reads Qt's data member 'bool
        Qt3DInput::Input::KeyboardDevice::KeyStates::Buttons::keyQuoteLeft'.
        """
        #  reads the data member bool
        #      Qt3DInput::Input::KeyboardDevice::KeyStates::Buttons::
        #      keyQuoteLeft
        return self.uglySide.call(
            'ritual_get_9Qt3DInput5Input14KeyboardDevice9KeyStates7Buttons1'
            '2keyQuoteLeft',
        )

      @keyBraceLeft.GET
      def _getKeyBraceLeft(self) -> bool:
        """
        Reads Qt's data member 'bool
        Qt3DInput::Input::KeyboardDevice::KeyStates::Buttons::keyBraceLeft'.
        """
        #  reads the data member bool
        #      Qt3DInput::Input::KeyboardDevice::KeyStates::Buttons::
        #      keyBraceLeft
        return self.uglySide.call(
            'ritual_get_9Qt3DInput5Input14KeyboardDevice9KeyStates7Buttons1'
            '2keyBraceLeft',
        )

      @keyBar.GET
      def _getKeyBar(self) -> bool:
        """
        Reads Qt's data member 'bool
        Qt3DInput::Input::KeyboardDevice::KeyStates::Buttons::keyBar'.
        """
        #  reads the data member bool
        #      Qt3DInput::Input::KeyboardDevice::KeyStates::Buttons::keyBar
        return self.uglySide.call(
            'ritual_get_9Qt3DInput5Input14KeyboardDevice9KeyStates7Buttons6'
            'keyBar',
        )

      @keyBraceRight.GET
      def _getKeyBraceRight(self) -> bool:
        """
        Reads Qt's data member 'bool
        Qt3DInput::Input::KeyboardDevice::KeyStates::Buttons::keyBraceRight'.
        """
        #  reads the data member bool
        #      Qt3DInput::Input::KeyboardDevice::KeyStates::Buttons::
        #      keyBraceRight
        return self.uglySide.call(
            'ritual_get_9Qt3DInput5Input14KeyboardDevice9KeyStates7Buttons1'
            '3keyBraceRight',
        )

      @keyAsciiTilde.GET
      def _getKeyAsciiTilde(self) -> bool:
        """
        Reads Qt's data member 'bool
        Qt3DInput::Input::KeyboardDevice::KeyStates::Buttons::keyAsciiTilde'.
        """
        #  reads the data member bool
        #      Qt3DInput::Input::KeyboardDevice::KeyStates::Buttons::
        #      keyAsciiTilde
        return self.uglySide.call(
            'ritual_get_9Qt3DInput5Input14KeyboardDevice9KeyStates7Buttons1'
            '3keyAsciiTilde',
        )

      @keyplusminus.GET
      def _getKeyplusminus(self) -> bool:
        """
        Reads Qt's data member 'bool
        Qt3DInput::Input::KeyboardDevice::KeyStates::Buttons::keyplusminus'.
        """
        #  reads the data member bool
        #      Qt3DInput::Input::KeyboardDevice::KeyStates::Buttons::
        #      keyplusminus
        return self.uglySide.call(
            'ritual_get_9Qt3DInput5Input14KeyboardDevice9KeyStates7Buttons1'
            '2keyplusminus',
        )

      @keyonesuperior.GET
      def _getKeyonesuperior(self) -> bool:
        """
        Reads Qt's data member 'bool
        Qt3DInput::Input::KeyboardDevice::KeyStates::Buttons::keyonesuperior'.
        """
        #  reads the data member bool
        #      Qt3DInput::Input::KeyboardDevice::KeyStates::Buttons::
        #      keyonesuperior
        return self.uglySide.call(
            'ritual_get_9Qt3DInput5Input14KeyboardDevice9KeyStates7Buttons1'
            '4keyonesuperior',
        )

      @keymultiply.GET
      def _getKeymultiply(self) -> bool:
        """
        Reads Qt's data member 'bool
        Qt3DInput::Input::KeyboardDevice::KeyStates::Buttons::keymultiply'.
        """
        #  reads the data member bool
        #      Qt3DInput::Input::KeyboardDevice::KeyStates::Buttons::
        #      keymultiply
        return self.uglySide.call(
            'ritual_get_9Qt3DInput5Input14KeyboardDevice9KeyStates7Buttons1'
            '1keymultiply',
        )

      @keydivision.GET
      def _getKeydivision(self) -> bool:
        """
        Reads Qt's data member 'bool
        Qt3DInput::Input::KeyboardDevice::KeyStates::Buttons::keydivision'.
        """
        #  reads the data member bool
        #      Qt3DInput::Input::KeyboardDevice::KeyStates::Buttons::
        #      keydivision
        return self.uglySide.call(
            'ritual_get_9Qt3DInput5Input14KeyboardDevice9KeyStates7Buttons1'
            '1keydivision',
        )

      @keyydiaeresis.GET
      def _getKeyydiaeresis(self) -> bool:
        """
        Reads Qt's data member 'bool
        Qt3DInput::Input::KeyboardDevice::KeyStates::Buttons::keyydiaeresis'.
        """
        #  reads the data member bool
        #      Qt3DInput::Input::KeyboardDevice::KeyStates::Buttons::
        #      keyydiaeresis
        return self.uglySide.call(
            'ritual_get_9Qt3DInput5Input14KeyboardDevice9KeyStates7Buttons1'
            '3keyydiaeresis',
        )

      # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
      #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
      # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

      @keyEscape.SET
      def _setKeyEscape(self, value: bool) -> None:
        """
        Writes Qt's data member 'bool
        Qt3DInput::Input::KeyboardDevice::KeyStates::Buttons::keyEscape'.
        Anything but what the member holds is refused with 'TypeException'.
        """
        if not isinstance(value, bool):
          raise TypeException('keyEscape', value, bool)
        #  writes the data member bool
        #      Qt3DInput::Input::KeyboardDevice::KeyStates::Buttons::
        #      keyEscape
        self.uglySide.call(
            'ritual_set_9Qt3DInput5Input14KeyboardDevice9KeyStates7Buttons9'
            'keyEscape',
            value,
        )

      @keyTab.SET
      def _setKeyTab(self, value: bool) -> None:
        """
        Writes Qt's data member 'bool
        Qt3DInput::Input::KeyboardDevice::KeyStates::Buttons::keyTab'.
        Anything but what the member holds is refused with 'TypeException'.
        """
        if not isinstance(value, bool):
          raise TypeException('keyTab', value, bool)
        #  writes the data member bool
        #      Qt3DInput::Input::KeyboardDevice::KeyStates::Buttons::keyTab
        self.uglySide.call(
            'ritual_set_9Qt3DInput5Input14KeyboardDevice9KeyStates7Buttons6'
            'keyTab',
            value,
        )

      @keyBacktab.SET
      def _setKeyBacktab(self, value: bool) -> None:
        """
        Writes Qt's data member 'bool
        Qt3DInput::Input::KeyboardDevice::KeyStates::Buttons::keyBacktab'.
        Anything but what the member holds is refused with 'TypeException'.
        """
        if not isinstance(value, bool):
          raise TypeException('keyBacktab', value, bool)
        #  writes the data member bool
        #      Qt3DInput::Input::KeyboardDevice::KeyStates::Buttons::
        #      keyBacktab
        self.uglySide.call(
            'ritual_set_9Qt3DInput5Input14KeyboardDevice9KeyStates7Buttons1'
            '0keyBacktab',
            value,
        )

      @keyBackspace.SET
      def _setKeyBackspace(self, value: bool) -> None:
        """
        Writes Qt's data member 'bool
        Qt3DInput::Input::KeyboardDevice::KeyStates::Buttons::keyBackspace'.
        Anything but what the member holds is refused with 'TypeException'.
        """
        if not isinstance(value, bool):
          raise TypeException('keyBackspace', value, bool)
        #  writes the data member bool
        #      Qt3DInput::Input::KeyboardDevice::KeyStates::Buttons::
        #      keyBackspace
        self.uglySide.call(
            'ritual_set_9Qt3DInput5Input14KeyboardDevice9KeyStates7Buttons1'
            '2keyBackspace',
            value,
        )

      @keyReturn.SET
      def _setKeyReturn(self, value: bool) -> None:
        """
        Writes Qt's data member 'bool
        Qt3DInput::Input::KeyboardDevice::KeyStates::Buttons::keyReturn'.
        Anything but what the member holds is refused with 'TypeException'.
        """
        if not isinstance(value, bool):
          raise TypeException('keyReturn', value, bool)
        #  writes the data member bool
        #      Qt3DInput::Input::KeyboardDevice::KeyStates::Buttons::
        #      keyReturn
        self.uglySide.call(
            'ritual_set_9Qt3DInput5Input14KeyboardDevice9KeyStates7Buttons9'
            'keyReturn',
            value,
        )

      @keyEnter.SET
      def _setKeyEnter(self, value: bool) -> None:
        """
        Writes Qt's data member 'bool
        Qt3DInput::Input::KeyboardDevice::KeyStates::Buttons::keyEnter'.
        Anything but what the member holds is refused with 'TypeException'.
        """
        if not isinstance(value, bool):
          raise TypeException('keyEnter', value, bool)
        #  writes the data member bool
        #      Qt3DInput::Input::KeyboardDevice::KeyStates::Buttons::keyEnter
        self.uglySide.call(
            'ritual_set_9Qt3DInput5Input14KeyboardDevice9KeyStates7Buttons8'
            'keyEnter',
            value,
        )

      @keyInsert.SET
      def _setKeyInsert(self, value: bool) -> None:
        """
        Writes Qt's data member 'bool
        Qt3DInput::Input::KeyboardDevice::KeyStates::Buttons::keyInsert'.
        Anything but what the member holds is refused with 'TypeException'.
        """
        if not isinstance(value, bool):
          raise TypeException('keyInsert', value, bool)
        #  writes the data member bool
        #      Qt3DInput::Input::KeyboardDevice::KeyStates::Buttons::
        #      keyInsert
        self.uglySide.call(
            'ritual_set_9Qt3DInput5Input14KeyboardDevice9KeyStates7Buttons9'
            'keyInsert',
            value,
        )

      @keyDelete.SET
      def _setKeyDelete(self, value: bool) -> None:
        """
        Writes Qt's data member 'bool
        Qt3DInput::Input::KeyboardDevice::KeyStates::Buttons::keyDelete'.
        Anything but what the member holds is refused with 'TypeException'.
        """
        if not isinstance(value, bool):
          raise TypeException('keyDelete', value, bool)
        #  writes the data member bool
        #      Qt3DInput::Input::KeyboardDevice::KeyStates::Buttons::
        #      keyDelete
        self.uglySide.call(
            'ritual_set_9Qt3DInput5Input14KeyboardDevice9KeyStates7Buttons9'
            'keyDelete',
            value,
        )

      @keyPause.SET
      def _setKeyPause(self, value: bool) -> None:
        """
        Writes Qt's data member 'bool
        Qt3DInput::Input::KeyboardDevice::KeyStates::Buttons::keyPause'.
        Anything but what the member holds is refused with 'TypeException'.
        """
        if not isinstance(value, bool):
          raise TypeException('keyPause', value, bool)
        #  writes the data member bool
        #      Qt3DInput::Input::KeyboardDevice::KeyStates::Buttons::keyPause
        self.uglySide.call(
            'ritual_set_9Qt3DInput5Input14KeyboardDevice9KeyStates7Buttons8'
            'keyPause',
            value,
        )

      @keyPrint.SET
      def _setKeyPrint(self, value: bool) -> None:
        """
        Writes Qt's data member 'bool
        Qt3DInput::Input::KeyboardDevice::KeyStates::Buttons::keyPrint'.
        Anything but what the member holds is refused with 'TypeException'.
        """
        if not isinstance(value, bool):
          raise TypeException('keyPrint', value, bool)
        #  writes the data member bool
        #      Qt3DInput::Input::KeyboardDevice::KeyStates::Buttons::keyPrint
        self.uglySide.call(
            'ritual_set_9Qt3DInput5Input14KeyboardDevice9KeyStates7Buttons8'
            'keyPrint',
            value,
        )

      @keySysReq.SET
      def _setKeySysReq(self, value: bool) -> None:
        """
        Writes Qt's data member 'bool
        Qt3DInput::Input::KeyboardDevice::KeyStates::Buttons::keySysReq'.
        Anything but what the member holds is refused with 'TypeException'.
        """
        if not isinstance(value, bool):
          raise TypeException('keySysReq', value, bool)
        #  writes the data member bool
        #      Qt3DInput::Input::KeyboardDevice::KeyStates::Buttons::
        #      keySysReq
        self.uglySide.call(
            'ritual_set_9Qt3DInput5Input14KeyboardDevice9KeyStates7Buttons9'
            'keySysReq',
            value,
        )

      @keyClear.SET
      def _setKeyClear(self, value: bool) -> None:
        """
        Writes Qt's data member 'bool
        Qt3DInput::Input::KeyboardDevice::KeyStates::Buttons::keyClear'.
        Anything but what the member holds is refused with 'TypeException'.
        """
        if not isinstance(value, bool):
          raise TypeException('keyClear', value, bool)
        #  writes the data member bool
        #      Qt3DInput::Input::KeyboardDevice::KeyStates::Buttons::keyClear
        self.uglySide.call(
            'ritual_set_9Qt3DInput5Input14KeyboardDevice9KeyStates7Buttons8'
            'keyClear',
            value,
        )

      @keyHome.SET
      def _setKeyHome(self, value: bool) -> None:
        """
        Writes Qt's data member 'bool
        Qt3DInput::Input::KeyboardDevice::KeyStates::Buttons::keyHome'.
        Anything but what the member holds is refused with 'TypeException'.
        """
        if not isinstance(value, bool):
          raise TypeException('keyHome', value, bool)
        #  writes the data member bool
        #      Qt3DInput::Input::KeyboardDevice::KeyStates::Buttons::keyHome
        self.uglySide.call(
            'ritual_set_9Qt3DInput5Input14KeyboardDevice9KeyStates7Buttons7'
            'keyHome',
            value,
        )

      @keyEnd.SET
      def _setKeyEnd(self, value: bool) -> None:
        """
        Writes Qt's data member 'bool
        Qt3DInput::Input::KeyboardDevice::KeyStates::Buttons::keyEnd'.
        Anything but what the member holds is refused with 'TypeException'.
        """
        if not isinstance(value, bool):
          raise TypeException('keyEnd', value, bool)
        #  writes the data member bool
        #      Qt3DInput::Input::KeyboardDevice::KeyStates::Buttons::keyEnd
        self.uglySide.call(
            'ritual_set_9Qt3DInput5Input14KeyboardDevice9KeyStates7Buttons6'
            'keyEnd',
            value,
        )

      @keyLeft.SET
      def _setKeyLeft(self, value: bool) -> None:
        """
        Writes Qt's data member 'bool
        Qt3DInput::Input::KeyboardDevice::KeyStates::Buttons::keyLeft'.
        Anything but what the member holds is refused with 'TypeException'.
        """
        if not isinstance(value, bool):
          raise TypeException('keyLeft', value, bool)
        #  writes the data member bool
        #      Qt3DInput::Input::KeyboardDevice::KeyStates::Buttons::keyLeft
        self.uglySide.call(
            'ritual_set_9Qt3DInput5Input14KeyboardDevice9KeyStates7Buttons7'
            'keyLeft',
            value,
        )

      @keyUp.SET
      def _setKeyUp(self, value: bool) -> None:
        """
        Writes Qt's data member 'bool
        Qt3DInput::Input::KeyboardDevice::KeyStates::Buttons::keyUp'.
        Anything but what the member holds is refused with 'TypeException'.
        """
        if not isinstance(value, bool):
          raise TypeException('keyUp', value, bool)
        #  writes the data member bool
        #      Qt3DInput::Input::KeyboardDevice::KeyStates::Buttons::keyUp
        self.uglySide.call(
            'ritual_set_9Qt3DInput5Input14KeyboardDevice9KeyStates7Buttons5'
            'keyUp',
            value,
        )

      @keyRight.SET
      def _setKeyRight(self, value: bool) -> None:
        """
        Writes Qt's data member 'bool
        Qt3DInput::Input::KeyboardDevice::KeyStates::Buttons::keyRight'.
        Anything but what the member holds is refused with 'TypeException'.
        """
        if not isinstance(value, bool):
          raise TypeException('keyRight', value, bool)
        #  writes the data member bool
        #      Qt3DInput::Input::KeyboardDevice::KeyStates::Buttons::keyRight
        self.uglySide.call(
            'ritual_set_9Qt3DInput5Input14KeyboardDevice9KeyStates7Buttons8'
            'keyRight',
            value,
        )

      @keyDown.SET
      def _setKeyDown(self, value: bool) -> None:
        """
        Writes Qt's data member 'bool
        Qt3DInput::Input::KeyboardDevice::KeyStates::Buttons::keyDown'.
        Anything but what the member holds is refused with 'TypeException'.
        """
        if not isinstance(value, bool):
          raise TypeException('keyDown', value, bool)
        #  writes the data member bool
        #      Qt3DInput::Input::KeyboardDevice::KeyStates::Buttons::keyDown
        self.uglySide.call(
            'ritual_set_9Qt3DInput5Input14KeyboardDevice9KeyStates7Buttons7'
            'keyDown',
            value,
        )

      @keyPageUp.SET
      def _setKeyPageUp(self, value: bool) -> None:
        """
        Writes Qt's data member 'bool
        Qt3DInput::Input::KeyboardDevice::KeyStates::Buttons::keyPageUp'.
        Anything but what the member holds is refused with 'TypeException'.
        """
        if not isinstance(value, bool):
          raise TypeException('keyPageUp', value, bool)
        #  writes the data member bool
        #      Qt3DInput::Input::KeyboardDevice::KeyStates::Buttons::
        #      keyPageUp
        self.uglySide.call(
            'ritual_set_9Qt3DInput5Input14KeyboardDevice9KeyStates7Buttons9'
            'keyPageUp',
            value,
        )

      @keyPageDown.SET
      def _setKeyPageDown(self, value: bool) -> None:
        """
        Writes Qt's data member 'bool
        Qt3DInput::Input::KeyboardDevice::KeyStates::Buttons::keyPageDown'.
        Anything but what the member holds is refused with 'TypeException'.
        """
        if not isinstance(value, bool):
          raise TypeException('keyPageDown', value, bool)
        #  writes the data member bool
        #      Qt3DInput::Input::KeyboardDevice::KeyStates::Buttons::
        #      keyPageDown
        self.uglySide.call(
            'ritual_set_9Qt3DInput5Input14KeyboardDevice9KeyStates7Buttons1'
            '1keyPageDown',
            value,
        )

      @keyShift.SET
      def _setKeyShift(self, value: bool) -> None:
        """
        Writes Qt's data member 'bool
        Qt3DInput::Input::KeyboardDevice::KeyStates::Buttons::keyShift'.
        Anything but what the member holds is refused with 'TypeException'.
        """
        if not isinstance(value, bool):
          raise TypeException('keyShift', value, bool)
        #  writes the data member bool
        #      Qt3DInput::Input::KeyboardDevice::KeyStates::Buttons::keyShift
        self.uglySide.call(
            'ritual_set_9Qt3DInput5Input14KeyboardDevice9KeyStates7Buttons8'
            'keyShift',
            value,
        )

      @keyControl.SET
      def _setKeyControl(self, value: bool) -> None:
        """
        Writes Qt's data member 'bool
        Qt3DInput::Input::KeyboardDevice::KeyStates::Buttons::keyControl'.
        Anything but what the member holds is refused with 'TypeException'.
        """
        if not isinstance(value, bool):
          raise TypeException('keyControl', value, bool)
        #  writes the data member bool
        #      Qt3DInput::Input::KeyboardDevice::KeyStates::Buttons::
        #      keyControl
        self.uglySide.call(
            'ritual_set_9Qt3DInput5Input14KeyboardDevice9KeyStates7Buttons1'
            '0keyControl',
            value,
        )

      @keyMeta.SET
      def _setKeyMeta(self, value: bool) -> None:
        """
        Writes Qt's data member 'bool
        Qt3DInput::Input::KeyboardDevice::KeyStates::Buttons::keyMeta'.
        Anything but what the member holds is refused with 'TypeException'.
        """
        if not isinstance(value, bool):
          raise TypeException('keyMeta', value, bool)
        #  writes the data member bool
        #      Qt3DInput::Input::KeyboardDevice::KeyStates::Buttons::keyMeta
        self.uglySide.call(
            'ritual_set_9Qt3DInput5Input14KeyboardDevice9KeyStates7Buttons7'
            'keyMeta',
            value,
        )

      @keyAlt.SET
      def _setKeyAlt(self, value: bool) -> None:
        """
        Writes Qt's data member 'bool
        Qt3DInput::Input::KeyboardDevice::KeyStates::Buttons::keyAlt'.
        Anything but what the member holds is refused with 'TypeException'.
        """
        if not isinstance(value, bool):
          raise TypeException('keyAlt', value, bool)
        #  writes the data member bool
        #      Qt3DInput::Input::KeyboardDevice::KeyStates::Buttons::keyAlt
        self.uglySide.call(
            'ritual_set_9Qt3DInput5Input14KeyboardDevice9KeyStates7Buttons6'
            'keyAlt',
            value,
        )

      @keyCapsLock.SET
      def _setKeyCapsLock(self, value: bool) -> None:
        """
        Writes Qt's data member 'bool
        Qt3DInput::Input::KeyboardDevice::KeyStates::Buttons::keyCapsLock'.
        Anything but what the member holds is refused with 'TypeException'.
        """
        if not isinstance(value, bool):
          raise TypeException('keyCapsLock', value, bool)
        #  writes the data member bool
        #      Qt3DInput::Input::KeyboardDevice::KeyStates::Buttons::
        #      keyCapsLock
        self.uglySide.call(
            'ritual_set_9Qt3DInput5Input14KeyboardDevice9KeyStates7Buttons1'
            '1keyCapsLock',
            value,
        )

      @keyNumLock.SET
      def _setKeyNumLock(self, value: bool) -> None:
        """
        Writes Qt's data member 'bool
        Qt3DInput::Input::KeyboardDevice::KeyStates::Buttons::keyNumLock'.
        Anything but what the member holds is refused with 'TypeException'.
        """
        if not isinstance(value, bool):
          raise TypeException('keyNumLock', value, bool)
        #  writes the data member bool
        #      Qt3DInput::Input::KeyboardDevice::KeyStates::Buttons::
        #      keyNumLock
        self.uglySide.call(
            'ritual_set_9Qt3DInput5Input14KeyboardDevice9KeyStates7Buttons1'
            '0keyNumLock',
            value,
        )

      @keyScrollLock.SET
      def _setKeyScrollLock(self, value: bool) -> None:
        """
        Writes Qt's data member 'bool
        Qt3DInput::Input::KeyboardDevice::KeyStates::Buttons::keyScrollLock'.
        Anything but what the member holds is refused with 'TypeException'.
        """
        if not isinstance(value, bool):
          raise TypeException('keyScrollLock', value, bool)
        #  writes the data member bool
        #      Qt3DInput::Input::KeyboardDevice::KeyStates::Buttons::
        #      keyScrollLock
        self.uglySide.call(
            'ritual_set_9Qt3DInput5Input14KeyboardDevice9KeyStates7Buttons1'
            '3keyScrollLock',
            value,
        )

      @keyF1.SET
      def _setKeyF1(self, value: bool) -> None:
        """
        Writes Qt's data member 'bool
        Qt3DInput::Input::KeyboardDevice::KeyStates::Buttons::keyF1'.
        Anything but what the member holds is refused with 'TypeException'.
        """
        if not isinstance(value, bool):
          raise TypeException('keyF1', value, bool)
        #  writes the data member bool
        #      Qt3DInput::Input::KeyboardDevice::KeyStates::Buttons::keyF1
        self.uglySide.call(
            'ritual_set_9Qt3DInput5Input14KeyboardDevice9KeyStates7Buttons5'
            'keyF1',
            value,
        )

      @keyF2.SET
      def _setKeyF2(self, value: bool) -> None:
        """
        Writes Qt's data member 'bool
        Qt3DInput::Input::KeyboardDevice::KeyStates::Buttons::keyF2'.
        Anything but what the member holds is refused with 'TypeException'.
        """
        if not isinstance(value, bool):
          raise TypeException('keyF2', value, bool)
        #  writes the data member bool
        #      Qt3DInput::Input::KeyboardDevice::KeyStates::Buttons::keyF2
        self.uglySide.call(
            'ritual_set_9Qt3DInput5Input14KeyboardDevice9KeyStates7Buttons5'
            'keyF2',
            value,
        )

      @keyF3.SET
      def _setKeyF3(self, value: bool) -> None:
        """
        Writes Qt's data member 'bool
        Qt3DInput::Input::KeyboardDevice::KeyStates::Buttons::keyF3'.
        Anything but what the member holds is refused with 'TypeException'.
        """
        if not isinstance(value, bool):
          raise TypeException('keyF3', value, bool)
        #  writes the data member bool
        #      Qt3DInput::Input::KeyboardDevice::KeyStates::Buttons::keyF3
        self.uglySide.call(
            'ritual_set_9Qt3DInput5Input14KeyboardDevice9KeyStates7Buttons5'
            'keyF3',
            value,
        )

      @keyF4.SET
      def _setKeyF4(self, value: bool) -> None:
        """
        Writes Qt's data member 'bool
        Qt3DInput::Input::KeyboardDevice::KeyStates::Buttons::keyF4'.
        Anything but what the member holds is refused with 'TypeException'.
        """
        if not isinstance(value, bool):
          raise TypeException('keyF4', value, bool)
        #  writes the data member bool
        #      Qt3DInput::Input::KeyboardDevice::KeyStates::Buttons::keyF4
        self.uglySide.call(
            'ritual_set_9Qt3DInput5Input14KeyboardDevice9KeyStates7Buttons5'
            'keyF4',
            value,
        )

      @keyF5.SET
      def _setKeyF5(self, value: bool) -> None:
        """
        Writes Qt's data member 'bool
        Qt3DInput::Input::KeyboardDevice::KeyStates::Buttons::keyF5'.
        Anything but what the member holds is refused with 'TypeException'.
        """
        if not isinstance(value, bool):
          raise TypeException('keyF5', value, bool)
        #  writes the data member bool
        #      Qt3DInput::Input::KeyboardDevice::KeyStates::Buttons::keyF5
        self.uglySide.call(
            'ritual_set_9Qt3DInput5Input14KeyboardDevice9KeyStates7Buttons5'
            'keyF5',
            value,
        )

      @keyF6.SET
      def _setKeyF6(self, value: bool) -> None:
        """
        Writes Qt's data member 'bool
        Qt3DInput::Input::KeyboardDevice::KeyStates::Buttons::keyF6'.
        Anything but what the member holds is refused with 'TypeException'.
        """
        if not isinstance(value, bool):
          raise TypeException('keyF6', value, bool)
        #  writes the data member bool
        #      Qt3DInput::Input::KeyboardDevice::KeyStates::Buttons::keyF6
        self.uglySide.call(
            'ritual_set_9Qt3DInput5Input14KeyboardDevice9KeyStates7Buttons5'
            'keyF6',
            value,
        )

      @keyF7.SET
      def _setKeyF7(self, value: bool) -> None:
        """
        Writes Qt's data member 'bool
        Qt3DInput::Input::KeyboardDevice::KeyStates::Buttons::keyF7'.
        Anything but what the member holds is refused with 'TypeException'.
        """
        if not isinstance(value, bool):
          raise TypeException('keyF7', value, bool)
        #  writes the data member bool
        #      Qt3DInput::Input::KeyboardDevice::KeyStates::Buttons::keyF7
        self.uglySide.call(
            'ritual_set_9Qt3DInput5Input14KeyboardDevice9KeyStates7Buttons5'
            'keyF7',
            value,
        )

      @keyF8.SET
      def _setKeyF8(self, value: bool) -> None:
        """
        Writes Qt's data member 'bool
        Qt3DInput::Input::KeyboardDevice::KeyStates::Buttons::keyF8'.
        Anything but what the member holds is refused with 'TypeException'.
        """
        if not isinstance(value, bool):
          raise TypeException('keyF8', value, bool)
        #  writes the data member bool
        #      Qt3DInput::Input::KeyboardDevice::KeyStates::Buttons::keyF8
        self.uglySide.call(
            'ritual_set_9Qt3DInput5Input14KeyboardDevice9KeyStates7Buttons5'
            'keyF8',
            value,
        )

      @keyF9.SET
      def _setKeyF9(self, value: bool) -> None:
        """
        Writes Qt's data member 'bool
        Qt3DInput::Input::KeyboardDevice::KeyStates::Buttons::keyF9'.
        Anything but what the member holds is refused with 'TypeException'.
        """
        if not isinstance(value, bool):
          raise TypeException('keyF9', value, bool)
        #  writes the data member bool
        #      Qt3DInput::Input::KeyboardDevice::KeyStates::Buttons::keyF9
        self.uglySide.call(
            'ritual_set_9Qt3DInput5Input14KeyboardDevice9KeyStates7Buttons5'
            'keyF9',
            value,
        )

      @keyF10.SET
      def _setKeyF10(self, value: bool) -> None:
        """
        Writes Qt's data member 'bool
        Qt3DInput::Input::KeyboardDevice::KeyStates::Buttons::keyF10'.
        Anything but what the member holds is refused with 'TypeException'.
        """
        if not isinstance(value, bool):
          raise TypeException('keyF10', value, bool)
        #  writes the data member bool
        #      Qt3DInput::Input::KeyboardDevice::KeyStates::Buttons::keyF10
        self.uglySide.call(
            'ritual_set_9Qt3DInput5Input14KeyboardDevice9KeyStates7Buttons6'
            'keyF10',
            value,
        )

      @keyF11.SET
      def _setKeyF11(self, value: bool) -> None:
        """
        Writes Qt's data member 'bool
        Qt3DInput::Input::KeyboardDevice::KeyStates::Buttons::keyF11'.
        Anything but what the member holds is refused with 'TypeException'.
        """
        if not isinstance(value, bool):
          raise TypeException('keyF11', value, bool)
        #  writes the data member bool
        #      Qt3DInput::Input::KeyboardDevice::KeyStates::Buttons::keyF11
        self.uglySide.call(
            'ritual_set_9Qt3DInput5Input14KeyboardDevice9KeyStates7Buttons6'
            'keyF11',
            value,
        )

      @keyF12.SET
      def _setKeyF12(self, value: bool) -> None:
        """
        Writes Qt's data member 'bool
        Qt3DInput::Input::KeyboardDevice::KeyStates::Buttons::keyF12'.
        Anything but what the member holds is refused with 'TypeException'.
        """
        if not isinstance(value, bool):
          raise TypeException('keyF12', value, bool)
        #  writes the data member bool
        #      Qt3DInput::Input::KeyboardDevice::KeyStates::Buttons::keyF12
        self.uglySide.call(
            'ritual_set_9Qt3DInput5Input14KeyboardDevice9KeyStates7Buttons6'
            'keyF12',
            value,
        )

      @keyF13.SET
      def _setKeyF13(self, value: bool) -> None:
        """
        Writes Qt's data member 'bool
        Qt3DInput::Input::KeyboardDevice::KeyStates::Buttons::keyF13'.
        Anything but what the member holds is refused with 'TypeException'.
        """
        if not isinstance(value, bool):
          raise TypeException('keyF13', value, bool)
        #  writes the data member bool
        #      Qt3DInput::Input::KeyboardDevice::KeyStates::Buttons::keyF13
        self.uglySide.call(
            'ritual_set_9Qt3DInput5Input14KeyboardDevice9KeyStates7Buttons6'
            'keyF13',
            value,
        )

      @keyF14.SET
      def _setKeyF14(self, value: bool) -> None:
        """
        Writes Qt's data member 'bool
        Qt3DInput::Input::KeyboardDevice::KeyStates::Buttons::keyF14'.
        Anything but what the member holds is refused with 'TypeException'.
        """
        if not isinstance(value, bool):
          raise TypeException('keyF14', value, bool)
        #  writes the data member bool
        #      Qt3DInput::Input::KeyboardDevice::KeyStates::Buttons::keyF14
        self.uglySide.call(
            'ritual_set_9Qt3DInput5Input14KeyboardDevice9KeyStates7Buttons6'
            'keyF14',
            value,
        )

      @keyF15.SET
      def _setKeyF15(self, value: bool) -> None:
        """
        Writes Qt's data member 'bool
        Qt3DInput::Input::KeyboardDevice::KeyStates::Buttons::keyF15'.
        Anything but what the member holds is refused with 'TypeException'.
        """
        if not isinstance(value, bool):
          raise TypeException('keyF15', value, bool)
        #  writes the data member bool
        #      Qt3DInput::Input::KeyboardDevice::KeyStates::Buttons::keyF15
        self.uglySide.call(
            'ritual_set_9Qt3DInput5Input14KeyboardDevice9KeyStates7Buttons6'
            'keyF15',
            value,
        )

      @keyF16.SET
      def _setKeyF16(self, value: bool) -> None:
        """
        Writes Qt's data member 'bool
        Qt3DInput::Input::KeyboardDevice::KeyStates::Buttons::keyF16'.
        Anything but what the member holds is refused with 'TypeException'.
        """
        if not isinstance(value, bool):
          raise TypeException('keyF16', value, bool)
        #  writes the data member bool
        #      Qt3DInput::Input::KeyboardDevice::KeyStates::Buttons::keyF16
        self.uglySide.call(
            'ritual_set_9Qt3DInput5Input14KeyboardDevice9KeyStates7Buttons6'
            'keyF16',
            value,
        )

      @keyF17.SET
      def _setKeyF17(self, value: bool) -> None:
        """
        Writes Qt's data member 'bool
        Qt3DInput::Input::KeyboardDevice::KeyStates::Buttons::keyF17'.
        Anything but what the member holds is refused with 'TypeException'.
        """
        if not isinstance(value, bool):
          raise TypeException('keyF17', value, bool)
        #  writes the data member bool
        #      Qt3DInput::Input::KeyboardDevice::KeyStates::Buttons::keyF17
        self.uglySide.call(
            'ritual_set_9Qt3DInput5Input14KeyboardDevice9KeyStates7Buttons6'
            'keyF17',
            value,
        )

      @keyF18.SET
      def _setKeyF18(self, value: bool) -> None:
        """
        Writes Qt's data member 'bool
        Qt3DInput::Input::KeyboardDevice::KeyStates::Buttons::keyF18'.
        Anything but what the member holds is refused with 'TypeException'.
        """
        if not isinstance(value, bool):
          raise TypeException('keyF18', value, bool)
        #  writes the data member bool
        #      Qt3DInput::Input::KeyboardDevice::KeyStates::Buttons::keyF18
        self.uglySide.call(
            'ritual_set_9Qt3DInput5Input14KeyboardDevice9KeyStates7Buttons6'
            'keyF18',
            value,
        )

      @keyF19.SET
      def _setKeyF19(self, value: bool) -> None:
        """
        Writes Qt's data member 'bool
        Qt3DInput::Input::KeyboardDevice::KeyStates::Buttons::keyF19'.
        Anything but what the member holds is refused with 'TypeException'.
        """
        if not isinstance(value, bool):
          raise TypeException('keyF19', value, bool)
        #  writes the data member bool
        #      Qt3DInput::Input::KeyboardDevice::KeyStates::Buttons::keyF19
        self.uglySide.call(
            'ritual_set_9Qt3DInput5Input14KeyboardDevice9KeyStates7Buttons6'
            'keyF19',
            value,
        )

      @keyF20.SET
      def _setKeyF20(self, value: bool) -> None:
        """
        Writes Qt's data member 'bool
        Qt3DInput::Input::KeyboardDevice::KeyStates::Buttons::keyF20'.
        Anything but what the member holds is refused with 'TypeException'.
        """
        if not isinstance(value, bool):
          raise TypeException('keyF20', value, bool)
        #  writes the data member bool
        #      Qt3DInput::Input::KeyboardDevice::KeyStates::Buttons::keyF20
        self.uglySide.call(
            'ritual_set_9Qt3DInput5Input14KeyboardDevice9KeyStates7Buttons6'
            'keyF20',
            value,
        )

      @keyF21.SET
      def _setKeyF21(self, value: bool) -> None:
        """
        Writes Qt's data member 'bool
        Qt3DInput::Input::KeyboardDevice::KeyStates::Buttons::keyF21'.
        Anything but what the member holds is refused with 'TypeException'.
        """
        if not isinstance(value, bool):
          raise TypeException('keyF21', value, bool)
        #  writes the data member bool
        #      Qt3DInput::Input::KeyboardDevice::KeyStates::Buttons::keyF21
        self.uglySide.call(
            'ritual_set_9Qt3DInput5Input14KeyboardDevice9KeyStates7Buttons6'
            'keyF21',
            value,
        )

      @keyF22.SET
      def _setKeyF22(self, value: bool) -> None:
        """
        Writes Qt's data member 'bool
        Qt3DInput::Input::KeyboardDevice::KeyStates::Buttons::keyF22'.
        Anything but what the member holds is refused with 'TypeException'.
        """
        if not isinstance(value, bool):
          raise TypeException('keyF22', value, bool)
        #  writes the data member bool
        #      Qt3DInput::Input::KeyboardDevice::KeyStates::Buttons::keyF22
        self.uglySide.call(
            'ritual_set_9Qt3DInput5Input14KeyboardDevice9KeyStates7Buttons6'
            'keyF22',
            value,
        )

      @keyF23.SET
      def _setKeyF23(self, value: bool) -> None:
        """
        Writes Qt's data member 'bool
        Qt3DInput::Input::KeyboardDevice::KeyStates::Buttons::keyF23'.
        Anything but what the member holds is refused with 'TypeException'.
        """
        if not isinstance(value, bool):
          raise TypeException('keyF23', value, bool)
        #  writes the data member bool
        #      Qt3DInput::Input::KeyboardDevice::KeyStates::Buttons::keyF23
        self.uglySide.call(
            'ritual_set_9Qt3DInput5Input14KeyboardDevice9KeyStates7Buttons6'
            'keyF23',
            value,
        )

      @keyF24.SET
      def _setKeyF24(self, value: bool) -> None:
        """
        Writes Qt's data member 'bool
        Qt3DInput::Input::KeyboardDevice::KeyStates::Buttons::keyF24'.
        Anything but what the member holds is refused with 'TypeException'.
        """
        if not isinstance(value, bool):
          raise TypeException('keyF24', value, bool)
        #  writes the data member bool
        #      Qt3DInput::Input::KeyboardDevice::KeyStates::Buttons::keyF24
        self.uglySide.call(
            'ritual_set_9Qt3DInput5Input14KeyboardDevice9KeyStates7Buttons6'
            'keyF24',
            value,
        )

      @keyF25.SET
      def _setKeyF25(self, value: bool) -> None:
        """
        Writes Qt's data member 'bool
        Qt3DInput::Input::KeyboardDevice::KeyStates::Buttons::keyF25'.
        Anything but what the member holds is refused with 'TypeException'.
        """
        if not isinstance(value, bool):
          raise TypeException('keyF25', value, bool)
        #  writes the data member bool
        #      Qt3DInput::Input::KeyboardDevice::KeyStates::Buttons::keyF25
        self.uglySide.call(
            'ritual_set_9Qt3DInput5Input14KeyboardDevice9KeyStates7Buttons6'
            'keyF25',
            value,
        )

      @keyF26.SET
      def _setKeyF26(self, value: bool) -> None:
        """
        Writes Qt's data member 'bool
        Qt3DInput::Input::KeyboardDevice::KeyStates::Buttons::keyF26'.
        Anything but what the member holds is refused with 'TypeException'.
        """
        if not isinstance(value, bool):
          raise TypeException('keyF26', value, bool)
        #  writes the data member bool
        #      Qt3DInput::Input::KeyboardDevice::KeyStates::Buttons::keyF26
        self.uglySide.call(
            'ritual_set_9Qt3DInput5Input14KeyboardDevice9KeyStates7Buttons6'
            'keyF26',
            value,
        )

      @keyF27.SET
      def _setKeyF27(self, value: bool) -> None:
        """
        Writes Qt's data member 'bool
        Qt3DInput::Input::KeyboardDevice::KeyStates::Buttons::keyF27'.
        Anything but what the member holds is refused with 'TypeException'.
        """
        if not isinstance(value, bool):
          raise TypeException('keyF27', value, bool)
        #  writes the data member bool
        #      Qt3DInput::Input::KeyboardDevice::KeyStates::Buttons::keyF27
        self.uglySide.call(
            'ritual_set_9Qt3DInput5Input14KeyboardDevice9KeyStates7Buttons6'
            'keyF27',
            value,
        )

      @keyF28.SET
      def _setKeyF28(self, value: bool) -> None:
        """
        Writes Qt's data member 'bool
        Qt3DInput::Input::KeyboardDevice::KeyStates::Buttons::keyF28'.
        Anything but what the member holds is refused with 'TypeException'.
        """
        if not isinstance(value, bool):
          raise TypeException('keyF28', value, bool)
        #  writes the data member bool
        #      Qt3DInput::Input::KeyboardDevice::KeyStates::Buttons::keyF28
        self.uglySide.call(
            'ritual_set_9Qt3DInput5Input14KeyboardDevice9KeyStates7Buttons6'
            'keyF28',
            value,
        )

      @keyF29.SET
      def _setKeyF29(self, value: bool) -> None:
        """
        Writes Qt's data member 'bool
        Qt3DInput::Input::KeyboardDevice::KeyStates::Buttons::keyF29'.
        Anything but what the member holds is refused with 'TypeException'.
        """
        if not isinstance(value, bool):
          raise TypeException('keyF29', value, bool)
        #  writes the data member bool
        #      Qt3DInput::Input::KeyboardDevice::KeyStates::Buttons::keyF29
        self.uglySide.call(
            'ritual_set_9Qt3DInput5Input14KeyboardDevice9KeyStates7Buttons6'
            'keyF29',
            value,
        )

      @keyF30.SET
      def _setKeyF30(self, value: bool) -> None:
        """
        Writes Qt's data member 'bool
        Qt3DInput::Input::KeyboardDevice::KeyStates::Buttons::keyF30'.
        Anything but what the member holds is refused with 'TypeException'.
        """
        if not isinstance(value, bool):
          raise TypeException('keyF30', value, bool)
        #  writes the data member bool
        #      Qt3DInput::Input::KeyboardDevice::KeyStates::Buttons::keyF30
        self.uglySide.call(
            'ritual_set_9Qt3DInput5Input14KeyboardDevice9KeyStates7Buttons6'
            'keyF30',
            value,
        )

      @keyF31.SET
      def _setKeyF31(self, value: bool) -> None:
        """
        Writes Qt's data member 'bool
        Qt3DInput::Input::KeyboardDevice::KeyStates::Buttons::keyF31'.
        Anything but what the member holds is refused with 'TypeException'.
        """
        if not isinstance(value, bool):
          raise TypeException('keyF31', value, bool)
        #  writes the data member bool
        #      Qt3DInput::Input::KeyboardDevice::KeyStates::Buttons::keyF31
        self.uglySide.call(
            'ritual_set_9Qt3DInput5Input14KeyboardDevice9KeyStates7Buttons6'
            'keyF31',
            value,
        )

      @keyF32.SET
      def _setKeyF32(self, value: bool) -> None:
        """
        Writes Qt's data member 'bool
        Qt3DInput::Input::KeyboardDevice::KeyStates::Buttons::keyF32'.
        Anything but what the member holds is refused with 'TypeException'.
        """
        if not isinstance(value, bool):
          raise TypeException('keyF32', value, bool)
        #  writes the data member bool
        #      Qt3DInput::Input::KeyboardDevice::KeyStates::Buttons::keyF32
        self.uglySide.call(
            'ritual_set_9Qt3DInput5Input14KeyboardDevice9KeyStates7Buttons6'
            'keyF32',
            value,
        )

      @keyF33.SET
      def _setKeyF33(self, value: bool) -> None:
        """
        Writes Qt's data member 'bool
        Qt3DInput::Input::KeyboardDevice::KeyStates::Buttons::keyF33'.
        Anything but what the member holds is refused with 'TypeException'.
        """
        if not isinstance(value, bool):
          raise TypeException('keyF33', value, bool)
        #  writes the data member bool
        #      Qt3DInput::Input::KeyboardDevice::KeyStates::Buttons::keyF33
        self.uglySide.call(
            'ritual_set_9Qt3DInput5Input14KeyboardDevice9KeyStates7Buttons6'
            'keyF33',
            value,
        )

      @keyF34.SET
      def _setKeyF34(self, value: bool) -> None:
        """
        Writes Qt's data member 'bool
        Qt3DInput::Input::KeyboardDevice::KeyStates::Buttons::keyF34'.
        Anything but what the member holds is refused with 'TypeException'.
        """
        if not isinstance(value, bool):
          raise TypeException('keyF34', value, bool)
        #  writes the data member bool
        #      Qt3DInput::Input::KeyboardDevice::KeyStates::Buttons::keyF34
        self.uglySide.call(
            'ritual_set_9Qt3DInput5Input14KeyboardDevice9KeyStates7Buttons6'
            'keyF34',
            value,
        )

      @keyF35.SET
      def _setKeyF35(self, value: bool) -> None:
        """
        Writes Qt's data member 'bool
        Qt3DInput::Input::KeyboardDevice::KeyStates::Buttons::keyF35'.
        Anything but what the member holds is refused with 'TypeException'.
        """
        if not isinstance(value, bool):
          raise TypeException('keyF35', value, bool)
        #  writes the data member bool
        #      Qt3DInput::Input::KeyboardDevice::KeyStates::Buttons::keyF35
        self.uglySide.call(
            'ritual_set_9Qt3DInput5Input14KeyboardDevice9KeyStates7Buttons6'
            'keyF35',
            value,
        )

      @keySuper_L.SET
      def _setKeySuper_L(self, value: bool) -> None:
        """
        Writes Qt's data member 'bool
        Qt3DInput::Input::KeyboardDevice::KeyStates::Buttons::keySuper_L'.
        Anything but what the member holds is refused with 'TypeException'.
        """
        if not isinstance(value, bool):
          raise TypeException('keySuper_L', value, bool)
        #  writes the data member bool
        #      Qt3DInput::Input::KeyboardDevice::KeyStates::Buttons::
        #      keySuper_L
        self.uglySide.call(
            'ritual_set_9Qt3DInput5Input14KeyboardDevice9KeyStates7Buttons1'
            '0keySuper_L',
            value,
        )

      @keySuper_R.SET
      def _setKeySuper_R(self, value: bool) -> None:
        """
        Writes Qt's data member 'bool
        Qt3DInput::Input::KeyboardDevice::KeyStates::Buttons::keySuper_R'.
        Anything but what the member holds is refused with 'TypeException'.
        """
        if not isinstance(value, bool):
          raise TypeException('keySuper_R', value, bool)
        #  writes the data member bool
        #      Qt3DInput::Input::KeyboardDevice::KeyStates::Buttons::
        #      keySuper_R
        self.uglySide.call(
            'ritual_set_9Qt3DInput5Input14KeyboardDevice9KeyStates7Buttons1'
            '0keySuper_R',
            value,
        )

      @keyMenu.SET
      def _setKeyMenu(self, value: bool) -> None:
        """
        Writes Qt's data member 'bool
        Qt3DInput::Input::KeyboardDevice::KeyStates::Buttons::keyMenu'.
        Anything but what the member holds is refused with 'TypeException'.
        """
        if not isinstance(value, bool):
          raise TypeException('keyMenu', value, bool)
        #  writes the data member bool
        #      Qt3DInput::Input::KeyboardDevice::KeyStates::Buttons::keyMenu
        self.uglySide.call(
            'ritual_set_9Qt3DInput5Input14KeyboardDevice9KeyStates7Buttons7'
            'keyMenu',
            value,
        )

      @keyHyper_L.SET
      def _setKeyHyper_L(self, value: bool) -> None:
        """
        Writes Qt's data member 'bool
        Qt3DInput::Input::KeyboardDevice::KeyStates::Buttons::keyHyper_L'.
        Anything but what the member holds is refused with 'TypeException'.
        """
        if not isinstance(value, bool):
          raise TypeException('keyHyper_L', value, bool)
        #  writes the data member bool
        #      Qt3DInput::Input::KeyboardDevice::KeyStates::Buttons::
        #      keyHyper_L
        self.uglySide.call(
            'ritual_set_9Qt3DInput5Input14KeyboardDevice9KeyStates7Buttons1'
            '0keyHyper_L',
            value,
        )

      @keyHyper_R.SET
      def _setKeyHyper_R(self, value: bool) -> None:
        """
        Writes Qt's data member 'bool
        Qt3DInput::Input::KeyboardDevice::KeyStates::Buttons::keyHyper_R'.
        Anything but what the member holds is refused with 'TypeException'.
        """
        if not isinstance(value, bool):
          raise TypeException('keyHyper_R', value, bool)
        #  writes the data member bool
        #      Qt3DInput::Input::KeyboardDevice::KeyStates::Buttons::
        #      keyHyper_R
        self.uglySide.call(
            'ritual_set_9Qt3DInput5Input14KeyboardDevice9KeyStates7Buttons1'
            '0keyHyper_R',
            value,
        )

      @keyHelp.SET
      def _setKeyHelp(self, value: bool) -> None:
        """
        Writes Qt's data member 'bool
        Qt3DInput::Input::KeyboardDevice::KeyStates::Buttons::keyHelp'.
        Anything but what the member holds is refused with 'TypeException'.
        """
        if not isinstance(value, bool):
          raise TypeException('keyHelp', value, bool)
        #  writes the data member bool
        #      Qt3DInput::Input::KeyboardDevice::KeyStates::Buttons::keyHelp
        self.uglySide.call(
            'ritual_set_9Qt3DInput5Input14KeyboardDevice9KeyStates7Buttons7'
            'keyHelp',
            value,
        )

      @keyDirection_L.SET
      def _setKeyDirection_L(self, value: bool) -> None:
        """
        Writes Qt's data member 'bool
        Qt3DInput::Input::KeyboardDevice::KeyStates::Buttons::keyDirection_L'.
        Anything but what the member holds is refused with 'TypeException'.
        """
        if not isinstance(value, bool):
          raise TypeException('keyDirection_L', value, bool)
        #  writes the data member bool
        #      Qt3DInput::Input::KeyboardDevice::KeyStates::Buttons::
        #      keyDirection_L
        self.uglySide.call(
            'ritual_set_9Qt3DInput5Input14KeyboardDevice9KeyStates7Buttons1'
            '4keyDirection_L',
            value,
        )

      @keyDirection_R.SET
      def _setKeyDirection_R(self, value: bool) -> None:
        """
        Writes Qt's data member 'bool
        Qt3DInput::Input::KeyboardDevice::KeyStates::Buttons::keyDirection_R'.
        Anything but what the member holds is refused with 'TypeException'.
        """
        if not isinstance(value, bool):
          raise TypeException('keyDirection_R', value, bool)
        #  writes the data member bool
        #      Qt3DInput::Input::KeyboardDevice::KeyStates::Buttons::
        #      keyDirection_R
        self.uglySide.call(
            'ritual_set_9Qt3DInput5Input14KeyboardDevice9KeyStates7Buttons1'
            '4keyDirection_R',
            value,
        )

      @keySpace.SET
      def _setKeySpace(self, value: bool) -> None:
        """
        Writes Qt's data member 'bool
        Qt3DInput::Input::KeyboardDevice::KeyStates::Buttons::keySpace'.
        Anything but what the member holds is refused with 'TypeException'.
        """
        if not isinstance(value, bool):
          raise TypeException('keySpace', value, bool)
        #  writes the data member bool
        #      Qt3DInput::Input::KeyboardDevice::KeyStates::Buttons::keySpace
        self.uglySide.call(
            'ritual_set_9Qt3DInput5Input14KeyboardDevice9KeyStates7Buttons8'
            'keySpace',
            value,
        )

      @keyAny.SET
      def _setKeyAny(self, value: bool) -> None:
        """
        Writes Qt's data member 'bool
        Qt3DInput::Input::KeyboardDevice::KeyStates::Buttons::keyAny'.
        Anything but what the member holds is refused with 'TypeException'.
        """
        if not isinstance(value, bool):
          raise TypeException('keyAny', value, bool)
        #  writes the data member bool
        #      Qt3DInput::Input::KeyboardDevice::KeyStates::Buttons::keyAny
        self.uglySide.call(
            'ritual_set_9Qt3DInput5Input14KeyboardDevice9KeyStates7Buttons6'
            'keyAny',
            value,
        )

      @keyExclam.SET
      def _setKeyExclam(self, value: bool) -> None:
        """
        Writes Qt's data member 'bool
        Qt3DInput::Input::KeyboardDevice::KeyStates::Buttons::keyExclam'.
        Anything but what the member holds is refused with 'TypeException'.
        """
        if not isinstance(value, bool):
          raise TypeException('keyExclam', value, bool)
        #  writes the data member bool
        #      Qt3DInput::Input::KeyboardDevice::KeyStates::Buttons::
        #      keyExclam
        self.uglySide.call(
            'ritual_set_9Qt3DInput5Input14KeyboardDevice9KeyStates7Buttons9'
            'keyExclam',
            value,
        )

      @keyQuoteDbl.SET
      def _setKeyQuoteDbl(self, value: bool) -> None:
        """
        Writes Qt's data member 'bool
        Qt3DInput::Input::KeyboardDevice::KeyStates::Buttons::keyQuoteDbl'.
        Anything but what the member holds is refused with 'TypeException'.
        """
        if not isinstance(value, bool):
          raise TypeException('keyQuoteDbl', value, bool)
        #  writes the data member bool
        #      Qt3DInput::Input::KeyboardDevice::KeyStates::Buttons::
        #      keyQuoteDbl
        self.uglySide.call(
            'ritual_set_9Qt3DInput5Input14KeyboardDevice9KeyStates7Buttons1'
            '1keyQuoteDbl',
            value,
        )

      @keyNumberSign.SET
      def _setKeyNumberSign(self, value: bool) -> None:
        """
        Writes Qt's data member 'bool
        Qt3DInput::Input::KeyboardDevice::KeyStates::Buttons::keyNumberSign'.
        Anything but what the member holds is refused with 'TypeException'.
        """
        if not isinstance(value, bool):
          raise TypeException('keyNumberSign', value, bool)
        #  writes the data member bool
        #      Qt3DInput::Input::KeyboardDevice::KeyStates::Buttons::
        #      keyNumberSign
        self.uglySide.call(
            'ritual_set_9Qt3DInput5Input14KeyboardDevice9KeyStates7Buttons1'
            '3keyNumberSign',
            value,
        )

      @keyDollar.SET
      def _setKeyDollar(self, value: bool) -> None:
        """
        Writes Qt's data member 'bool
        Qt3DInput::Input::KeyboardDevice::KeyStates::Buttons::keyDollar'.
        Anything but what the member holds is refused with 'TypeException'.
        """
        if not isinstance(value, bool):
          raise TypeException('keyDollar', value, bool)
        #  writes the data member bool
        #      Qt3DInput::Input::KeyboardDevice::KeyStates::Buttons::
        #      keyDollar
        self.uglySide.call(
            'ritual_set_9Qt3DInput5Input14KeyboardDevice9KeyStates7Buttons9'
            'keyDollar',
            value,
        )

      @keyPercent.SET
      def _setKeyPercent(self, value: bool) -> None:
        """
        Writes Qt's data member 'bool
        Qt3DInput::Input::KeyboardDevice::KeyStates::Buttons::keyPercent'.
        Anything but what the member holds is refused with 'TypeException'.
        """
        if not isinstance(value, bool):
          raise TypeException('keyPercent', value, bool)
        #  writes the data member bool
        #      Qt3DInput::Input::KeyboardDevice::KeyStates::Buttons::
        #      keyPercent
        self.uglySide.call(
            'ritual_set_9Qt3DInput5Input14KeyboardDevice9KeyStates7Buttons1'
            '0keyPercent',
            value,
        )

      @keyAmpersand.SET
      def _setKeyAmpersand(self, value: bool) -> None:
        """
        Writes Qt's data member 'bool
        Qt3DInput::Input::KeyboardDevice::KeyStates::Buttons::keyAmpersand'.
        Anything but what the member holds is refused with 'TypeException'.
        """
        if not isinstance(value, bool):
          raise TypeException('keyAmpersand', value, bool)
        #  writes the data member bool
        #      Qt3DInput::Input::KeyboardDevice::KeyStates::Buttons::
        #      keyAmpersand
        self.uglySide.call(
            'ritual_set_9Qt3DInput5Input14KeyboardDevice9KeyStates7Buttons1'
            '2keyAmpersand',
            value,
        )

      @keyApostrophe.SET
      def _setKeyApostrophe(self, value: bool) -> None:
        """
        Writes Qt's data member 'bool
        Qt3DInput::Input::KeyboardDevice::KeyStates::Buttons::keyApostrophe'.
        Anything but what the member holds is refused with 'TypeException'.
        """
        if not isinstance(value, bool):
          raise TypeException('keyApostrophe', value, bool)
        #  writes the data member bool
        #      Qt3DInput::Input::KeyboardDevice::KeyStates::Buttons::
        #      keyApostrophe
        self.uglySide.call(
            'ritual_set_9Qt3DInput5Input14KeyboardDevice9KeyStates7Buttons1'
            '3keyApostrophe',
            value,
        )

      @keyParenLeft.SET
      def _setKeyParenLeft(self, value: bool) -> None:
        """
        Writes Qt's data member 'bool
        Qt3DInput::Input::KeyboardDevice::KeyStates::Buttons::keyParenLeft'.
        Anything but what the member holds is refused with 'TypeException'.
        """
        if not isinstance(value, bool):
          raise TypeException('keyParenLeft', value, bool)
        #  writes the data member bool
        #      Qt3DInput::Input::KeyboardDevice::KeyStates::Buttons::
        #      keyParenLeft
        self.uglySide.call(
            'ritual_set_9Qt3DInput5Input14KeyboardDevice9KeyStates7Buttons1'
            '2keyParenLeft',
            value,
        )

      @keyParenRight.SET
      def _setKeyParenRight(self, value: bool) -> None:
        """
        Writes Qt's data member 'bool
        Qt3DInput::Input::KeyboardDevice::KeyStates::Buttons::keyParenRight'.
        Anything but what the member holds is refused with 'TypeException'.
        """
        if not isinstance(value, bool):
          raise TypeException('keyParenRight', value, bool)
        #  writes the data member bool
        #      Qt3DInput::Input::KeyboardDevice::KeyStates::Buttons::
        #      keyParenRight
        self.uglySide.call(
            'ritual_set_9Qt3DInput5Input14KeyboardDevice9KeyStates7Buttons1'
            '3keyParenRight',
            value,
        )

      @keyAsterisk.SET
      def _setKeyAsterisk(self, value: bool) -> None:
        """
        Writes Qt's data member 'bool
        Qt3DInput::Input::KeyboardDevice::KeyStates::Buttons::keyAsterisk'.
        Anything but what the member holds is refused with 'TypeException'.
        """
        if not isinstance(value, bool):
          raise TypeException('keyAsterisk', value, bool)
        #  writes the data member bool
        #      Qt3DInput::Input::KeyboardDevice::KeyStates::Buttons::
        #      keyAsterisk
        self.uglySide.call(
            'ritual_set_9Qt3DInput5Input14KeyboardDevice9KeyStates7Buttons1'
            '1keyAsterisk',
            value,
        )

      @keyPlus.SET
      def _setKeyPlus(self, value: bool) -> None:
        """
        Writes Qt's data member 'bool
        Qt3DInput::Input::KeyboardDevice::KeyStates::Buttons::keyPlus'.
        Anything but what the member holds is refused with 'TypeException'.
        """
        if not isinstance(value, bool):
          raise TypeException('keyPlus', value, bool)
        #  writes the data member bool
        #      Qt3DInput::Input::KeyboardDevice::KeyStates::Buttons::keyPlus
        self.uglySide.call(
            'ritual_set_9Qt3DInput5Input14KeyboardDevice9KeyStates7Buttons7'
            'keyPlus',
            value,
        )

      @keyComma.SET
      def _setKeyComma(self, value: bool) -> None:
        """
        Writes Qt's data member 'bool
        Qt3DInput::Input::KeyboardDevice::KeyStates::Buttons::keyComma'.
        Anything but what the member holds is refused with 'TypeException'.
        """
        if not isinstance(value, bool):
          raise TypeException('keyComma', value, bool)
        #  writes the data member bool
        #      Qt3DInput::Input::KeyboardDevice::KeyStates::Buttons::keyComma
        self.uglySide.call(
            'ritual_set_9Qt3DInput5Input14KeyboardDevice9KeyStates7Buttons8'
            'keyComma',
            value,
        )

      @keyMinus.SET
      def _setKeyMinus(self, value: bool) -> None:
        """
        Writes Qt's data member 'bool
        Qt3DInput::Input::KeyboardDevice::KeyStates::Buttons::keyMinus'.
        Anything but what the member holds is refused with 'TypeException'.
        """
        if not isinstance(value, bool):
          raise TypeException('keyMinus', value, bool)
        #  writes the data member bool
        #      Qt3DInput::Input::KeyboardDevice::KeyStates::Buttons::keyMinus
        self.uglySide.call(
            'ritual_set_9Qt3DInput5Input14KeyboardDevice9KeyStates7Buttons8'
            'keyMinus',
            value,
        )

      @keyPeriod.SET
      def _setKeyPeriod(self, value: bool) -> None:
        """
        Writes Qt's data member 'bool
        Qt3DInput::Input::KeyboardDevice::KeyStates::Buttons::keyPeriod'.
        Anything but what the member holds is refused with 'TypeException'.
        """
        if not isinstance(value, bool):
          raise TypeException('keyPeriod', value, bool)
        #  writes the data member bool
        #      Qt3DInput::Input::KeyboardDevice::KeyStates::Buttons::
        #      keyPeriod
        self.uglySide.call(
            'ritual_set_9Qt3DInput5Input14KeyboardDevice9KeyStates7Buttons9'
            'keyPeriod',
            value,
        )

      @keySlash.SET
      def _setKeySlash(self, value: bool) -> None:
        """
        Writes Qt's data member 'bool
        Qt3DInput::Input::KeyboardDevice::KeyStates::Buttons::keySlash'.
        Anything but what the member holds is refused with 'TypeException'.
        """
        if not isinstance(value, bool):
          raise TypeException('keySlash', value, bool)
        #  writes the data member bool
        #      Qt3DInput::Input::KeyboardDevice::KeyStates::Buttons::keySlash
        self.uglySide.call(
            'ritual_set_9Qt3DInput5Input14KeyboardDevice9KeyStates7Buttons8'
            'keySlash',
            value,
        )

      @key0.SET
      def _setKey0(self, value: bool) -> None:
        """
        Writes Qt's data member 'bool
        Qt3DInput::Input::KeyboardDevice::KeyStates::Buttons::key0'. Anything
        but what the member holds is refused with 'TypeException'.
        """
        if not isinstance(value, bool):
          raise TypeException('key0', value, bool)
        #  writes the data member bool
        #      Qt3DInput::Input::KeyboardDevice::KeyStates::Buttons::key0
        self.uglySide.call(
            'ritual_set_9Qt3DInput5Input14KeyboardDevice9KeyStates7Buttons4'
            'key0',
            value,
        )

      @key1.SET
      def _setKey1(self, value: bool) -> None:
        """
        Writes Qt's data member 'bool
        Qt3DInput::Input::KeyboardDevice::KeyStates::Buttons::key1'. Anything
        but what the member holds is refused with 'TypeException'.
        """
        if not isinstance(value, bool):
          raise TypeException('key1', value, bool)
        #  writes the data member bool
        #      Qt3DInput::Input::KeyboardDevice::KeyStates::Buttons::key1
        self.uglySide.call(
            'ritual_set_9Qt3DInput5Input14KeyboardDevice9KeyStates7Buttons4'
            'key1',
            value,
        )

      @key2.SET
      def _setKey2(self, value: bool) -> None:
        """
        Writes Qt's data member 'bool
        Qt3DInput::Input::KeyboardDevice::KeyStates::Buttons::key2'. Anything
        but what the member holds is refused with 'TypeException'.
        """
        if not isinstance(value, bool):
          raise TypeException('key2', value, bool)
        #  writes the data member bool
        #      Qt3DInput::Input::KeyboardDevice::KeyStates::Buttons::key2
        self.uglySide.call(
            'ritual_set_9Qt3DInput5Input14KeyboardDevice9KeyStates7Buttons4'
            'key2',
            value,
        )

      @key3.SET
      def _setKey3(self, value: bool) -> None:
        """
        Writes Qt's data member 'bool
        Qt3DInput::Input::KeyboardDevice::KeyStates::Buttons::key3'. Anything
        but what the member holds is refused with 'TypeException'.
        """
        if not isinstance(value, bool):
          raise TypeException('key3', value, bool)
        #  writes the data member bool
        #      Qt3DInput::Input::KeyboardDevice::KeyStates::Buttons::key3
        self.uglySide.call(
            'ritual_set_9Qt3DInput5Input14KeyboardDevice9KeyStates7Buttons4'
            'key3',
            value,
        )

      @key4.SET
      def _setKey4(self, value: bool) -> None:
        """
        Writes Qt's data member 'bool
        Qt3DInput::Input::KeyboardDevice::KeyStates::Buttons::key4'. Anything
        but what the member holds is refused with 'TypeException'.
        """
        if not isinstance(value, bool):
          raise TypeException('key4', value, bool)
        #  writes the data member bool
        #      Qt3DInput::Input::KeyboardDevice::KeyStates::Buttons::key4
        self.uglySide.call(
            'ritual_set_9Qt3DInput5Input14KeyboardDevice9KeyStates7Buttons4'
            'key4',
            value,
        )

      @key5.SET
      def _setKey5(self, value: bool) -> None:
        """
        Writes Qt's data member 'bool
        Qt3DInput::Input::KeyboardDevice::KeyStates::Buttons::key5'. Anything
        but what the member holds is refused with 'TypeException'.
        """
        if not isinstance(value, bool):
          raise TypeException('key5', value, bool)
        #  writes the data member bool
        #      Qt3DInput::Input::KeyboardDevice::KeyStates::Buttons::key5
        self.uglySide.call(
            'ritual_set_9Qt3DInput5Input14KeyboardDevice9KeyStates7Buttons4'
            'key5',
            value,
        )

      @key6.SET
      def _setKey6(self, value: bool) -> None:
        """
        Writes Qt's data member 'bool
        Qt3DInput::Input::KeyboardDevice::KeyStates::Buttons::key6'. Anything
        but what the member holds is refused with 'TypeException'.
        """
        if not isinstance(value, bool):
          raise TypeException('key6', value, bool)
        #  writes the data member bool
        #      Qt3DInput::Input::KeyboardDevice::KeyStates::Buttons::key6
        self.uglySide.call(
            'ritual_set_9Qt3DInput5Input14KeyboardDevice9KeyStates7Buttons4'
            'key6',
            value,
        )

      @key7.SET
      def _setKey7(self, value: bool) -> None:
        """
        Writes Qt's data member 'bool
        Qt3DInput::Input::KeyboardDevice::KeyStates::Buttons::key7'. Anything
        but what the member holds is refused with 'TypeException'.
        """
        if not isinstance(value, bool):
          raise TypeException('key7', value, bool)
        #  writes the data member bool
        #      Qt3DInput::Input::KeyboardDevice::KeyStates::Buttons::key7
        self.uglySide.call(
            'ritual_set_9Qt3DInput5Input14KeyboardDevice9KeyStates7Buttons4'
            'key7',
            value,
        )

      @key8.SET
      def _setKey8(self, value: bool) -> None:
        """
        Writes Qt's data member 'bool
        Qt3DInput::Input::KeyboardDevice::KeyStates::Buttons::key8'. Anything
        but what the member holds is refused with 'TypeException'.
        """
        if not isinstance(value, bool):
          raise TypeException('key8', value, bool)
        #  writes the data member bool
        #      Qt3DInput::Input::KeyboardDevice::KeyStates::Buttons::key8
        self.uglySide.call(
            'ritual_set_9Qt3DInput5Input14KeyboardDevice9KeyStates7Buttons4'
            'key8',
            value,
        )

      @key9.SET
      def _setKey9(self, value: bool) -> None:
        """
        Writes Qt's data member 'bool
        Qt3DInput::Input::KeyboardDevice::KeyStates::Buttons::key9'. Anything
        but what the member holds is refused with 'TypeException'.
        """
        if not isinstance(value, bool):
          raise TypeException('key9', value, bool)
        #  writes the data member bool
        #      Qt3DInput::Input::KeyboardDevice::KeyStates::Buttons::key9
        self.uglySide.call(
            'ritual_set_9Qt3DInput5Input14KeyboardDevice9KeyStates7Buttons4'
            'key9',
            value,
        )

      @keyColon.SET
      def _setKeyColon(self, value: bool) -> None:
        """
        Writes Qt's data member 'bool
        Qt3DInput::Input::KeyboardDevice::KeyStates::Buttons::keyColon'.
        Anything but what the member holds is refused with 'TypeException'.
        """
        if not isinstance(value, bool):
          raise TypeException('keyColon', value, bool)
        #  writes the data member bool
        #      Qt3DInput::Input::KeyboardDevice::KeyStates::Buttons::keyColon
        self.uglySide.call(
            'ritual_set_9Qt3DInput5Input14KeyboardDevice9KeyStates7Buttons8'
            'keyColon',
            value,
        )

      @keySemicolon.SET
      def _setKeySemicolon(self, value: bool) -> None:
        """
        Writes Qt's data member 'bool
        Qt3DInput::Input::KeyboardDevice::KeyStates::Buttons::keySemicolon'.
        Anything but what the member holds is refused with 'TypeException'.
        """
        if not isinstance(value, bool):
          raise TypeException('keySemicolon', value, bool)
        #  writes the data member bool
        #      Qt3DInput::Input::KeyboardDevice::KeyStates::Buttons::
        #      keySemicolon
        self.uglySide.call(
            'ritual_set_9Qt3DInput5Input14KeyboardDevice9KeyStates7Buttons1'
            '2keySemicolon',
            value,
        )

      @keyLess.SET
      def _setKeyLess(self, value: bool) -> None:
        """
        Writes Qt's data member 'bool
        Qt3DInput::Input::KeyboardDevice::KeyStates::Buttons::keyLess'.
        Anything but what the member holds is refused with 'TypeException'.
        """
        if not isinstance(value, bool):
          raise TypeException('keyLess', value, bool)
        #  writes the data member bool
        #      Qt3DInput::Input::KeyboardDevice::KeyStates::Buttons::keyLess
        self.uglySide.call(
            'ritual_set_9Qt3DInput5Input14KeyboardDevice9KeyStates7Buttons7'
            'keyLess',
            value,
        )

      @keyEqual.SET
      def _setKeyEqual(self, value: bool) -> None:
        """
        Writes Qt's data member 'bool
        Qt3DInput::Input::KeyboardDevice::KeyStates::Buttons::keyEqual'.
        Anything but what the member holds is refused with 'TypeException'.
        """
        if not isinstance(value, bool):
          raise TypeException('keyEqual', value, bool)
        #  writes the data member bool
        #      Qt3DInput::Input::KeyboardDevice::KeyStates::Buttons::keyEqual
        self.uglySide.call(
            'ritual_set_9Qt3DInput5Input14KeyboardDevice9KeyStates7Buttons8'
            'keyEqual',
            value,
        )

      @keyGreater.SET
      def _setKeyGreater(self, value: bool) -> None:
        """
        Writes Qt's data member 'bool
        Qt3DInput::Input::KeyboardDevice::KeyStates::Buttons::keyGreater'.
        Anything but what the member holds is refused with 'TypeException'.
        """
        if not isinstance(value, bool):
          raise TypeException('keyGreater', value, bool)
        #  writes the data member bool
        #      Qt3DInput::Input::KeyboardDevice::KeyStates::Buttons::
        #      keyGreater
        self.uglySide.call(
            'ritual_set_9Qt3DInput5Input14KeyboardDevice9KeyStates7Buttons1'
            '0keyGreater',
            value,
        )

      @keyQuestion.SET
      def _setKeyQuestion(self, value: bool) -> None:
        """
        Writes Qt's data member 'bool
        Qt3DInput::Input::KeyboardDevice::KeyStates::Buttons::keyQuestion'.
        Anything but what the member holds is refused with 'TypeException'.
        """
        if not isinstance(value, bool):
          raise TypeException('keyQuestion', value, bool)
        #  writes the data member bool
        #      Qt3DInput::Input::KeyboardDevice::KeyStates::Buttons::
        #      keyQuestion
        self.uglySide.call(
            'ritual_set_9Qt3DInput5Input14KeyboardDevice9KeyStates7Buttons1'
            '1keyQuestion',
            value,
        )

      @keyAt.SET
      def _setKeyAt(self, value: bool) -> None:
        """
        Writes Qt's data member 'bool
        Qt3DInput::Input::KeyboardDevice::KeyStates::Buttons::keyAt'.
        Anything but what the member holds is refused with 'TypeException'.
        """
        if not isinstance(value, bool):
          raise TypeException('keyAt', value, bool)
        #  writes the data member bool
        #      Qt3DInput::Input::KeyboardDevice::KeyStates::Buttons::keyAt
        self.uglySide.call(
            'ritual_set_9Qt3DInput5Input14KeyboardDevice9KeyStates7Buttons5'
            'keyAt',
            value,
        )

      @keyA.SET
      def _setKeyA(self, value: bool) -> None:
        """
        Writes Qt's data member 'bool
        Qt3DInput::Input::KeyboardDevice::KeyStates::Buttons::keyA'. Anything
        but what the member holds is refused with 'TypeException'.
        """
        if not isinstance(value, bool):
          raise TypeException('keyA', value, bool)
        #  writes the data member bool
        #      Qt3DInput::Input::KeyboardDevice::KeyStates::Buttons::keyA
        self.uglySide.call(
            'ritual_set_9Qt3DInput5Input14KeyboardDevice9KeyStates7Buttons4'
            'keyA',
            value,
        )

      @keyB.SET
      def _setKeyB(self, value: bool) -> None:
        """
        Writes Qt's data member 'bool
        Qt3DInput::Input::KeyboardDevice::KeyStates::Buttons::keyB'. Anything
        but what the member holds is refused with 'TypeException'.
        """
        if not isinstance(value, bool):
          raise TypeException('keyB', value, bool)
        #  writes the data member bool
        #      Qt3DInput::Input::KeyboardDevice::KeyStates::Buttons::keyB
        self.uglySide.call(
            'ritual_set_9Qt3DInput5Input14KeyboardDevice9KeyStates7Buttons4'
            'keyB',
            value,
        )

      @keyC.SET
      def _setKeyC(self, value: bool) -> None:
        """
        Writes Qt's data member 'bool
        Qt3DInput::Input::KeyboardDevice::KeyStates::Buttons::keyC'. Anything
        but what the member holds is refused with 'TypeException'.
        """
        if not isinstance(value, bool):
          raise TypeException('keyC', value, bool)
        #  writes the data member bool
        #      Qt3DInput::Input::KeyboardDevice::KeyStates::Buttons::keyC
        self.uglySide.call(
            'ritual_set_9Qt3DInput5Input14KeyboardDevice9KeyStates7Buttons4'
            'keyC',
            value,
        )

      @keyD.SET
      def _setKeyD(self, value: bool) -> None:
        """
        Writes Qt's data member 'bool
        Qt3DInput::Input::KeyboardDevice::KeyStates::Buttons::keyD'. Anything
        but what the member holds is refused with 'TypeException'.
        """
        if not isinstance(value, bool):
          raise TypeException('keyD', value, bool)
        #  writes the data member bool
        #      Qt3DInput::Input::KeyboardDevice::KeyStates::Buttons::keyD
        self.uglySide.call(
            'ritual_set_9Qt3DInput5Input14KeyboardDevice9KeyStates7Buttons4'
            'keyD',
            value,
        )

      @keyE.SET
      def _setKeyE(self, value: bool) -> None:
        """
        Writes Qt's data member 'bool
        Qt3DInput::Input::KeyboardDevice::KeyStates::Buttons::keyE'. Anything
        but what the member holds is refused with 'TypeException'.
        """
        if not isinstance(value, bool):
          raise TypeException('keyE', value, bool)
        #  writes the data member bool
        #      Qt3DInput::Input::KeyboardDevice::KeyStates::Buttons::keyE
        self.uglySide.call(
            'ritual_set_9Qt3DInput5Input14KeyboardDevice9KeyStates7Buttons4'
            'keyE',
            value,
        )

      @keyF.SET
      def _setKeyF(self, value: bool) -> None:
        """
        Writes Qt's data member 'bool
        Qt3DInput::Input::KeyboardDevice::KeyStates::Buttons::keyF'. Anything
        but what the member holds is refused with 'TypeException'.
        """
        if not isinstance(value, bool):
          raise TypeException('keyF', value, bool)
        #  writes the data member bool
        #      Qt3DInput::Input::KeyboardDevice::KeyStates::Buttons::keyF
        self.uglySide.call(
            'ritual_set_9Qt3DInput5Input14KeyboardDevice9KeyStates7Buttons4'
            'keyF',
            value,
        )

      @keyG.SET
      def _setKeyG(self, value: bool) -> None:
        """
        Writes Qt's data member 'bool
        Qt3DInput::Input::KeyboardDevice::KeyStates::Buttons::keyG'. Anything
        but what the member holds is refused with 'TypeException'.
        """
        if not isinstance(value, bool):
          raise TypeException('keyG', value, bool)
        #  writes the data member bool
        #      Qt3DInput::Input::KeyboardDevice::KeyStates::Buttons::keyG
        self.uglySide.call(
            'ritual_set_9Qt3DInput5Input14KeyboardDevice9KeyStates7Buttons4'
            'keyG',
            value,
        )

      @keyH.SET
      def _setKeyH(self, value: bool) -> None:
        """
        Writes Qt's data member 'bool
        Qt3DInput::Input::KeyboardDevice::KeyStates::Buttons::keyH'. Anything
        but what the member holds is refused with 'TypeException'.
        """
        if not isinstance(value, bool):
          raise TypeException('keyH', value, bool)
        #  writes the data member bool
        #      Qt3DInput::Input::KeyboardDevice::KeyStates::Buttons::keyH
        self.uglySide.call(
            'ritual_set_9Qt3DInput5Input14KeyboardDevice9KeyStates7Buttons4'
            'keyH',
            value,
        )

      @keyI.SET
      def _setKeyI(self, value: bool) -> None:
        """
        Writes Qt's data member 'bool
        Qt3DInput::Input::KeyboardDevice::KeyStates::Buttons::keyI'. Anything
        but what the member holds is refused with 'TypeException'.
        """
        if not isinstance(value, bool):
          raise TypeException('keyI', value, bool)
        #  writes the data member bool
        #      Qt3DInput::Input::KeyboardDevice::KeyStates::Buttons::keyI
        self.uglySide.call(
            'ritual_set_9Qt3DInput5Input14KeyboardDevice9KeyStates7Buttons4'
            'keyI',
            value,
        )

      @keyJ.SET
      def _setKeyJ(self, value: bool) -> None:
        """
        Writes Qt's data member 'bool
        Qt3DInput::Input::KeyboardDevice::KeyStates::Buttons::keyJ'. Anything
        but what the member holds is refused with 'TypeException'.
        """
        if not isinstance(value, bool):
          raise TypeException('keyJ', value, bool)
        #  writes the data member bool
        #      Qt3DInput::Input::KeyboardDevice::KeyStates::Buttons::keyJ
        self.uglySide.call(
            'ritual_set_9Qt3DInput5Input14KeyboardDevice9KeyStates7Buttons4'
            'keyJ',
            value,
        )

      @keyK.SET
      def _setKeyK(self, value: bool) -> None:
        """
        Writes Qt's data member 'bool
        Qt3DInput::Input::KeyboardDevice::KeyStates::Buttons::keyK'. Anything
        but what the member holds is refused with 'TypeException'.
        """
        if not isinstance(value, bool):
          raise TypeException('keyK', value, bool)
        #  writes the data member bool
        #      Qt3DInput::Input::KeyboardDevice::KeyStates::Buttons::keyK
        self.uglySide.call(
            'ritual_set_9Qt3DInput5Input14KeyboardDevice9KeyStates7Buttons4'
            'keyK',
            value,
        )

      @keyL.SET
      def _setKeyL(self, value: bool) -> None:
        """
        Writes Qt's data member 'bool
        Qt3DInput::Input::KeyboardDevice::KeyStates::Buttons::keyL'. Anything
        but what the member holds is refused with 'TypeException'.
        """
        if not isinstance(value, bool):
          raise TypeException('keyL', value, bool)
        #  writes the data member bool
        #      Qt3DInput::Input::KeyboardDevice::KeyStates::Buttons::keyL
        self.uglySide.call(
            'ritual_set_9Qt3DInput5Input14KeyboardDevice9KeyStates7Buttons4'
            'keyL',
            value,
        )

      @keyM.SET
      def _setKeyM(self, value: bool) -> None:
        """
        Writes Qt's data member 'bool
        Qt3DInput::Input::KeyboardDevice::KeyStates::Buttons::keyM'. Anything
        but what the member holds is refused with 'TypeException'.
        """
        if not isinstance(value, bool):
          raise TypeException('keyM', value, bool)
        #  writes the data member bool
        #      Qt3DInput::Input::KeyboardDevice::KeyStates::Buttons::keyM
        self.uglySide.call(
            'ritual_set_9Qt3DInput5Input14KeyboardDevice9KeyStates7Buttons4'
            'keyM',
            value,
        )

      @keyN.SET
      def _setKeyN(self, value: bool) -> None:
        """
        Writes Qt's data member 'bool
        Qt3DInput::Input::KeyboardDevice::KeyStates::Buttons::keyN'. Anything
        but what the member holds is refused with 'TypeException'.
        """
        if not isinstance(value, bool):
          raise TypeException('keyN', value, bool)
        #  writes the data member bool
        #      Qt3DInput::Input::KeyboardDevice::KeyStates::Buttons::keyN
        self.uglySide.call(
            'ritual_set_9Qt3DInput5Input14KeyboardDevice9KeyStates7Buttons4'
            'keyN',
            value,
        )

      @keyO.SET
      def _setKeyO(self, value: bool) -> None:
        """
        Writes Qt's data member 'bool
        Qt3DInput::Input::KeyboardDevice::KeyStates::Buttons::keyO'. Anything
        but what the member holds is refused with 'TypeException'.
        """
        if not isinstance(value, bool):
          raise TypeException('keyO', value, bool)
        #  writes the data member bool
        #      Qt3DInput::Input::KeyboardDevice::KeyStates::Buttons::keyO
        self.uglySide.call(
            'ritual_set_9Qt3DInput5Input14KeyboardDevice9KeyStates7Buttons4'
            'keyO',
            value,
        )

      @keyP.SET
      def _setKeyP(self, value: bool) -> None:
        """
        Writes Qt's data member 'bool
        Qt3DInput::Input::KeyboardDevice::KeyStates::Buttons::keyP'. Anything
        but what the member holds is refused with 'TypeException'.
        """
        if not isinstance(value, bool):
          raise TypeException('keyP', value, bool)
        #  writes the data member bool
        #      Qt3DInput::Input::KeyboardDevice::KeyStates::Buttons::keyP
        self.uglySide.call(
            'ritual_set_9Qt3DInput5Input14KeyboardDevice9KeyStates7Buttons4'
            'keyP',
            value,
        )

      @keyQ.SET
      def _setKeyQ(self, value: bool) -> None:
        """
        Writes Qt's data member 'bool
        Qt3DInput::Input::KeyboardDevice::KeyStates::Buttons::keyQ'. Anything
        but what the member holds is refused with 'TypeException'.
        """
        if not isinstance(value, bool):
          raise TypeException('keyQ', value, bool)
        #  writes the data member bool
        #      Qt3DInput::Input::KeyboardDevice::KeyStates::Buttons::keyQ
        self.uglySide.call(
            'ritual_set_9Qt3DInput5Input14KeyboardDevice9KeyStates7Buttons4'
            'keyQ',
            value,
        )

      @keyR.SET
      def _setKeyR(self, value: bool) -> None:
        """
        Writes Qt's data member 'bool
        Qt3DInput::Input::KeyboardDevice::KeyStates::Buttons::keyR'. Anything
        but what the member holds is refused with 'TypeException'.
        """
        if not isinstance(value, bool):
          raise TypeException('keyR', value, bool)
        #  writes the data member bool
        #      Qt3DInput::Input::KeyboardDevice::KeyStates::Buttons::keyR
        self.uglySide.call(
            'ritual_set_9Qt3DInput5Input14KeyboardDevice9KeyStates7Buttons4'
            'keyR',
            value,
        )

      @keyS.SET
      def _setKeyS(self, value: bool) -> None:
        """
        Writes Qt's data member 'bool
        Qt3DInput::Input::KeyboardDevice::KeyStates::Buttons::keyS'. Anything
        but what the member holds is refused with 'TypeException'.
        """
        if not isinstance(value, bool):
          raise TypeException('keyS', value, bool)
        #  writes the data member bool
        #      Qt3DInput::Input::KeyboardDevice::KeyStates::Buttons::keyS
        self.uglySide.call(
            'ritual_set_9Qt3DInput5Input14KeyboardDevice9KeyStates7Buttons4'
            'keyS',
            value,
        )

      @keyT.SET
      def _setKeyT(self, value: bool) -> None:
        """
        Writes Qt's data member 'bool
        Qt3DInput::Input::KeyboardDevice::KeyStates::Buttons::keyT'. Anything
        but what the member holds is refused with 'TypeException'.
        """
        if not isinstance(value, bool):
          raise TypeException('keyT', value, bool)
        #  writes the data member bool
        #      Qt3DInput::Input::KeyboardDevice::KeyStates::Buttons::keyT
        self.uglySide.call(
            'ritual_set_9Qt3DInput5Input14KeyboardDevice9KeyStates7Buttons4'
            'keyT',
            value,
        )

      @keyU.SET
      def _setKeyU(self, value: bool) -> None:
        """
        Writes Qt's data member 'bool
        Qt3DInput::Input::KeyboardDevice::KeyStates::Buttons::keyU'. Anything
        but what the member holds is refused with 'TypeException'.
        """
        if not isinstance(value, bool):
          raise TypeException('keyU', value, bool)
        #  writes the data member bool
        #      Qt3DInput::Input::KeyboardDevice::KeyStates::Buttons::keyU
        self.uglySide.call(
            'ritual_set_9Qt3DInput5Input14KeyboardDevice9KeyStates7Buttons4'
            'keyU',
            value,
        )

      @keyV.SET
      def _setKeyV(self, value: bool) -> None:
        """
        Writes Qt's data member 'bool
        Qt3DInput::Input::KeyboardDevice::KeyStates::Buttons::keyV'. Anything
        but what the member holds is refused with 'TypeException'.
        """
        if not isinstance(value, bool):
          raise TypeException('keyV', value, bool)
        #  writes the data member bool
        #      Qt3DInput::Input::KeyboardDevice::KeyStates::Buttons::keyV
        self.uglySide.call(
            'ritual_set_9Qt3DInput5Input14KeyboardDevice9KeyStates7Buttons4'
            'keyV',
            value,
        )

      @keyW.SET
      def _setKeyW(self, value: bool) -> None:
        """
        Writes Qt's data member 'bool
        Qt3DInput::Input::KeyboardDevice::KeyStates::Buttons::keyW'. Anything
        but what the member holds is refused with 'TypeException'.
        """
        if not isinstance(value, bool):
          raise TypeException('keyW', value, bool)
        #  writes the data member bool
        #      Qt3DInput::Input::KeyboardDevice::KeyStates::Buttons::keyW
        self.uglySide.call(
            'ritual_set_9Qt3DInput5Input14KeyboardDevice9KeyStates7Buttons4'
            'keyW',
            value,
        )

      @keyX.SET
      def _setKeyX(self, value: bool) -> None:
        """
        Writes Qt's data member 'bool
        Qt3DInput::Input::KeyboardDevice::KeyStates::Buttons::keyX'. Anything
        but what the member holds is refused with 'TypeException'.
        """
        if not isinstance(value, bool):
          raise TypeException('keyX', value, bool)
        #  writes the data member bool
        #      Qt3DInput::Input::KeyboardDevice::KeyStates::Buttons::keyX
        self.uglySide.call(
            'ritual_set_9Qt3DInput5Input14KeyboardDevice9KeyStates7Buttons4'
            'keyX',
            value,
        )

      @keyY.SET
      def _setKeyY(self, value: bool) -> None:
        """
        Writes Qt's data member 'bool
        Qt3DInput::Input::KeyboardDevice::KeyStates::Buttons::keyY'. Anything
        but what the member holds is refused with 'TypeException'.
        """
        if not isinstance(value, bool):
          raise TypeException('keyY', value, bool)
        #  writes the data member bool
        #      Qt3DInput::Input::KeyboardDevice::KeyStates::Buttons::keyY
        self.uglySide.call(
            'ritual_set_9Qt3DInput5Input14KeyboardDevice9KeyStates7Buttons4'
            'keyY',
            value,
        )

      @keyZ.SET
      def _setKeyZ(self, value: bool) -> None:
        """
        Writes Qt's data member 'bool
        Qt3DInput::Input::KeyboardDevice::KeyStates::Buttons::keyZ'. Anything
        but what the member holds is refused with 'TypeException'.
        """
        if not isinstance(value, bool):
          raise TypeException('keyZ', value, bool)
        #  writes the data member bool
        #      Qt3DInput::Input::KeyboardDevice::KeyStates::Buttons::keyZ
        self.uglySide.call(
            'ritual_set_9Qt3DInput5Input14KeyboardDevice9KeyStates7Buttons4'
            'keyZ',
            value,
        )

      @keyBracketLeft.SET
      def _setKeyBracketLeft(self, value: bool) -> None:
        """
        Writes Qt's data member 'bool
        Qt3DInput::Input::KeyboardDevice::KeyStates::Buttons::keyBracketLeft'.
        Anything but what the member holds is refused with 'TypeException'.
        """
        if not isinstance(value, bool):
          raise TypeException('keyBracketLeft', value, bool)
        #  writes the data member bool
        #      Qt3DInput::Input::KeyboardDevice::KeyStates::Buttons::
        #      keyBracketLeft
        self.uglySide.call(
            'ritual_set_9Qt3DInput5Input14KeyboardDevice9KeyStates7Buttons1'
            '4keyBracketLeft',
            value,
        )

      @keyBackslash.SET
      def _setKeyBackslash(self, value: bool) -> None:
        """
        Writes Qt's data member 'bool
        Qt3DInput::Input::KeyboardDevice::KeyStates::Buttons::keyBackslash'.
        Anything but what the member holds is refused with 'TypeException'.
        """
        if not isinstance(value, bool):
          raise TypeException('keyBackslash', value, bool)
        #  writes the data member bool
        #      Qt3DInput::Input::KeyboardDevice::KeyStates::Buttons::
        #      keyBackslash
        self.uglySide.call(
            'ritual_set_9Qt3DInput5Input14KeyboardDevice9KeyStates7Buttons1'
            '2keyBackslash',
            value,
        )

      @keyBracketRight.SET
      def _setKeyBracketRight(self, value: bool) -> None:
        """
        Writes Qt's data member 'bool
        Qt3DInput::Input::KeyboardDevice::KeyStates::Buttons::keyBracketRight'.
        Anything but what the member holds is refused with 'TypeException'.
        """
        if not isinstance(value, bool):
          raise TypeException('keyBracketRight', value, bool)
        #  writes the data member bool
        #      Qt3DInput::Input::KeyboardDevice::KeyStates::Buttons::
        #      keyBracketRight
        self.uglySide.call(
            'ritual_set_9Qt3DInput5Input14KeyboardDevice9KeyStates7Buttons1'
            '5keyBracketRight',
            value,
        )

      @keyAsciiCircum.SET
      def _setKeyAsciiCircum(self, value: bool) -> None:
        """
        Writes Qt's data member 'bool
        Qt3DInput::Input::KeyboardDevice::KeyStates::Buttons::keyAsciiCircum'.
        Anything but what the member holds is refused with 'TypeException'.
        """
        if not isinstance(value, bool):
          raise TypeException('keyAsciiCircum', value, bool)
        #  writes the data member bool
        #      Qt3DInput::Input::KeyboardDevice::KeyStates::Buttons::
        #      keyAsciiCircum
        self.uglySide.call(
            'ritual_set_9Qt3DInput5Input14KeyboardDevice9KeyStates7Buttons1'
            '4keyAsciiCircum',
            value,
        )

      @keyUnderscore.SET
      def _setKeyUnderscore(self, value: bool) -> None:
        """
        Writes Qt's data member 'bool
        Qt3DInput::Input::KeyboardDevice::KeyStates::Buttons::keyUnderscore'.
        Anything but what the member holds is refused with 'TypeException'.
        """
        if not isinstance(value, bool):
          raise TypeException('keyUnderscore', value, bool)
        #  writes the data member bool
        #      Qt3DInput::Input::KeyboardDevice::KeyStates::Buttons::
        #      keyUnderscore
        self.uglySide.call(
            'ritual_set_9Qt3DInput5Input14KeyboardDevice9KeyStates7Buttons1'
            '3keyUnderscore',
            value,
        )

      @keyQuoteLeft.SET
      def _setKeyQuoteLeft(self, value: bool) -> None:
        """
        Writes Qt's data member 'bool
        Qt3DInput::Input::KeyboardDevice::KeyStates::Buttons::keyQuoteLeft'.
        Anything but what the member holds is refused with 'TypeException'.
        """
        if not isinstance(value, bool):
          raise TypeException('keyQuoteLeft', value, bool)
        #  writes the data member bool
        #      Qt3DInput::Input::KeyboardDevice::KeyStates::Buttons::
        #      keyQuoteLeft
        self.uglySide.call(
            'ritual_set_9Qt3DInput5Input14KeyboardDevice9KeyStates7Buttons1'
            '2keyQuoteLeft',
            value,
        )

      @keyBraceLeft.SET
      def _setKeyBraceLeft(self, value: bool) -> None:
        """
        Writes Qt's data member 'bool
        Qt3DInput::Input::KeyboardDevice::KeyStates::Buttons::keyBraceLeft'.
        Anything but what the member holds is refused with 'TypeException'.
        """
        if not isinstance(value, bool):
          raise TypeException('keyBraceLeft', value, bool)
        #  writes the data member bool
        #      Qt3DInput::Input::KeyboardDevice::KeyStates::Buttons::
        #      keyBraceLeft
        self.uglySide.call(
            'ritual_set_9Qt3DInput5Input14KeyboardDevice9KeyStates7Buttons1'
            '2keyBraceLeft',
            value,
        )

      @keyBar.SET
      def _setKeyBar(self, value: bool) -> None:
        """
        Writes Qt's data member 'bool
        Qt3DInput::Input::KeyboardDevice::KeyStates::Buttons::keyBar'.
        Anything but what the member holds is refused with 'TypeException'.
        """
        if not isinstance(value, bool):
          raise TypeException('keyBar', value, bool)
        #  writes the data member bool
        #      Qt3DInput::Input::KeyboardDevice::KeyStates::Buttons::keyBar
        self.uglySide.call(
            'ritual_set_9Qt3DInput5Input14KeyboardDevice9KeyStates7Buttons6'
            'keyBar',
            value,
        )

      @keyBraceRight.SET
      def _setKeyBraceRight(self, value: bool) -> None:
        """
        Writes Qt's data member 'bool
        Qt3DInput::Input::KeyboardDevice::KeyStates::Buttons::keyBraceRight'.
        Anything but what the member holds is refused with 'TypeException'.
        """
        if not isinstance(value, bool):
          raise TypeException('keyBraceRight', value, bool)
        #  writes the data member bool
        #      Qt3DInput::Input::KeyboardDevice::KeyStates::Buttons::
        #      keyBraceRight
        self.uglySide.call(
            'ritual_set_9Qt3DInput5Input14KeyboardDevice9KeyStates7Buttons1'
            '3keyBraceRight',
            value,
        )

      @keyAsciiTilde.SET
      def _setKeyAsciiTilde(self, value: bool) -> None:
        """
        Writes Qt's data member 'bool
        Qt3DInput::Input::KeyboardDevice::KeyStates::Buttons::keyAsciiTilde'.
        Anything but what the member holds is refused with 'TypeException'.
        """
        if not isinstance(value, bool):
          raise TypeException('keyAsciiTilde', value, bool)
        #  writes the data member bool
        #      Qt3DInput::Input::KeyboardDevice::KeyStates::Buttons::
        #      keyAsciiTilde
        self.uglySide.call(
            'ritual_set_9Qt3DInput5Input14KeyboardDevice9KeyStates7Buttons1'
            '3keyAsciiTilde',
            value,
        )

      @keyplusminus.SET
      def _setKeyplusminus(self, value: bool) -> None:
        """
        Writes Qt's data member 'bool
        Qt3DInput::Input::KeyboardDevice::KeyStates::Buttons::keyplusminus'.
        Anything but what the member holds is refused with 'TypeException'.
        """
        if not isinstance(value, bool):
          raise TypeException('keyplusminus', value, bool)
        #  writes the data member bool
        #      Qt3DInput::Input::KeyboardDevice::KeyStates::Buttons::
        #      keyplusminus
        self.uglySide.call(
            'ritual_set_9Qt3DInput5Input14KeyboardDevice9KeyStates7Buttons1'
            '2keyplusminus',
            value,
        )

      @keyonesuperior.SET
      def _setKeyonesuperior(self, value: bool) -> None:
        """
        Writes Qt's data member 'bool
        Qt3DInput::Input::KeyboardDevice::KeyStates::Buttons::keyonesuperior'.
        Anything but what the member holds is refused with 'TypeException'.
        """
        if not isinstance(value, bool):
          raise TypeException('keyonesuperior', value, bool)
        #  writes the data member bool
        #      Qt3DInput::Input::KeyboardDevice::KeyStates::Buttons::
        #      keyonesuperior
        self.uglySide.call(
            'ritual_set_9Qt3DInput5Input14KeyboardDevice9KeyStates7Buttons1'
            '4keyonesuperior',
            value,
        )

      @keymultiply.SET
      def _setKeymultiply(self, value: bool) -> None:
        """
        Writes Qt's data member 'bool
        Qt3DInput::Input::KeyboardDevice::KeyStates::Buttons::keymultiply'.
        Anything but what the member holds is refused with 'TypeException'.
        """
        if not isinstance(value, bool):
          raise TypeException('keymultiply', value, bool)
        #  writes the data member bool
        #      Qt3DInput::Input::KeyboardDevice::KeyStates::Buttons::
        #      keymultiply
        self.uglySide.call(
            'ritual_set_9Qt3DInput5Input14KeyboardDevice9KeyStates7Buttons1'
            '1keymultiply',
            value,
        )

      @keydivision.SET
      def _setKeydivision(self, value: bool) -> None:
        """
        Writes Qt's data member 'bool
        Qt3DInput::Input::KeyboardDevice::KeyStates::Buttons::keydivision'.
        Anything but what the member holds is refused with 'TypeException'.
        """
        if not isinstance(value, bool):
          raise TypeException('keydivision', value, bool)
        #  writes the data member bool
        #      Qt3DInput::Input::KeyboardDevice::KeyStates::Buttons::
        #      keydivision
        self.uglySide.call(
            'ritual_set_9Qt3DInput5Input14KeyboardDevice9KeyStates7Buttons1'
            '1keydivision',
            value,
        )

      @keyydiaeresis.SET
      def _setKeyydiaeresis(self, value: bool) -> None:
        """
        Writes Qt's data member 'bool
        Qt3DInput::Input::KeyboardDevice::KeyStates::Buttons::keyydiaeresis'.
        Anything but what the member holds is refused with 'TypeException'.
        """
        if not isinstance(value, bool):
          raise TypeException('keyydiaeresis', value, bool)
        #  writes the data member bool
        #      Qt3DInput::Input::KeyboardDevice::KeyStates::Buttons::
        #      keyydiaeresis
        self.uglySide.call(
            'ritual_set_9Qt3DInput5Input14KeyboardDevice9KeyStates7Buttons1'
            '3keyydiaeresis',
            value,
        )

      # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
      #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
      # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

      # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
      #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
      # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

      def __copy__(self) -> Buttons:
        """
        Gives a new Qt3DInput::Input::KeyboardDevice::KeyStates::Buttons made
        by Qt's copy constructor: a C++
        Qt3DInput::Input::KeyboardDevice::KeyStates::Buttons of its own,
        which Python owns, holding what this one holds.
        """
        return KeyboardDevice.KeyStates.Buttons(self)

      def __deepcopy__(self, memo: dict) -> Buttons:
        """As '__copy__': C++ copies a Qt3DInput::Input::KeyboardDevice::KeyStates::Buttons whole."""
        return KeyboardDevice.KeyStates.Buttons(self)

      # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
      #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # #
      # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

      @overload()
      def __init__(self) -> None:
        """
        Notes what was given, for Qt's
        'Qt3DInput::Input::KeyboardDevice::KeyStates::Buttons::Buttons()',
        which is called at the first use.

        Qt's own words:
        https://doc.qt.io/qt-6/qt3dinput-input-keyboarddevice-keystates-buttons.html
        """
        #  Qt3DInput::Input::KeyboardDevice::KeyStates::Buttons::Buttons()
        self._noteCreation(
            KeyboardDevice.KeyStates.Buttons, lambda: Rituals.callFrom(
                'Qt3DInput',
                'ritual_ZN9Qt3DInput5Input14KeyboardDevice9KeyStates7Button'
                'sC1Ev',
            ))

      @overload(THIS)
      def __init__(self, other: KeyboardDevice.KeyStates.Buttons) -> None:
        """
        Notes what was given, for Qt's
        'Qt3DInput::Input::KeyboardDevice::KeyStates::Buttons::Buttons(const
        Qt3DInput::Input::KeyboardDevice::KeyStates::Buttons &other)', which
        is called at the first use.

        Qt's own words:
        https://doc.qt.io/qt-6/qt3dinput-input-keyboarddevice-keystates-buttons.html

        Parameters
        ----------

        other : KeyboardDevice.KeyStates.Buttons
          Passed on as a value: Qt reads the C++
          Qt3DInput::Input::KeyboardDevice::KeyStates::Buttons, which stays
          Python's own.
        """
        #  Qt3DInput::Input::KeyboardDevice::KeyStates::Buttons::Buttons(
        #      const Qt3DInput::Input::KeyboardDevice::KeyStates::Buttons
        #      &other)
        self._noteCreation(
            KeyboardDevice.KeyStates.Buttons, lambda: Rituals.callFrom(
                'Qt3DInput',
                'ritual_ZN9Qt3DInput5Input14KeyboardDevice9KeyStates7Button'
                'sC1ERKS3_',
                self._valueOf(other),
            ))

      # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
      #  DOMAIN SPECIFIC  # # # # # # # # # # # # # # # # # # # # # # # # # #
      # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

      # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
      #  OPTIONAL METHODS   # # # # # # # # # # # # # # # # # # # # # # # # #
      # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

      # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
      #  REQUIRED METHODS   # # # # # # # # # # # # # # # # # # # # # # # # #
      # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

      # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
      #  PARENT METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # #
      # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

      # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
      #  PUBLIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # #
      # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    #  Class Variables
    #  The class of Qt this class stands for.
    __qt_class__ = 'Qt3DInput::Input::KeyboardDevice::KeyStates'

    #  Qt's '~Qt3DInput::Input::KeyboardDevice::KeyStates()'. Naming it makes
    #  this a value class: Python owns every C++
    #  Qt3DInput::Input::KeyboardDevice::KeyStates behind a cute one, and
    #  removes it by this ritual.
    __delete_ritual__ = (
        'ritual_ZN9Qt3DInput5Input14KeyboardDevice9KeyStatesD1Ev')

    #  Fallback Variables

    #  Private Variables

    #  Public Variables

    #  Virtual Variables

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    def __copy__(self) -> KeyStates:
      """
      Gives a new Qt3DInput::Input::KeyboardDevice::KeyStates made by Qt's
      copy constructor: a C++ Qt3DInput::Input::KeyboardDevice::KeyStates of
      its own, which Python owns, holding what this one holds.
      """
      return KeyboardDevice.KeyStates(self)

    def __deepcopy__(self, memo: dict) -> KeyStates:
      """As '__copy__': C++ copies a Qt3DInput::Input::KeyboardDevice::KeyStates whole."""
      return KeyboardDevice.KeyStates(self)

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @overload()
    def __init__(self) -> None:
      """
      Notes what was given, for Qt's
      'Qt3DInput::Input::KeyboardDevice::KeyStates::KeyStates()', which is
      called at the first use.

      Qt's own words:
      https://doc.qt.io/qt-6/qt3dinput-input-keyboarddevice-keystates.html
      """
      #  Qt3DInput::Input::KeyboardDevice::KeyStates::KeyStates()
      self._noteCreation(KeyboardDevice.KeyStates, lambda: Rituals.callFrom(
          'Qt3DInput',
          'ritual_ZN9Qt3DInput5Input14KeyboardDevice9KeyStatesC1Ev',
      ))

    @overload(THIS)
    def __init__(self, other: KeyboardDevice.KeyStates) -> None:
      """
      Notes what was given, for Qt's
      'Qt3DInput::Input::KeyboardDevice::KeyStates::KeyStates(const
      Qt3DInput::Input::KeyboardDevice::KeyStates &other)', which is called
      at the first use.

      Qt's own words:
      https://doc.qt.io/qt-6/qt3dinput-input-keyboarddevice-keystates.html

      Parameters
      ----------

      other : KeyboardDevice.KeyStates
        Passed on as a value: Qt reads the C++
        Qt3DInput::Input::KeyboardDevice::KeyStates, which stays Python's
        own.
      """
      #  Qt3DInput::Input::KeyboardDevice::KeyStates::KeyStates(const
      #      Qt3DInput::Input::KeyboardDevice::KeyStates &other)
      self._noteCreation(KeyboardDevice.KeyStates, lambda: Rituals.callFrom(
          'Qt3DInput',
          'ritual_ZN9Qt3DInput5Input14KeyboardDevice9KeyStatesC1ERKS2_',
          self._valueOf(other),
      ))

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  DOMAIN SPECIFIC  # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  OPTIONAL METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  REQUIRED METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  PARENT METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  PUBLIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'Qt3DInput::Input::KeyboardDevice'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's Qt3DInput::Input::KeyboardDevice, each read and
  #  written by rituals of its own. A member that is a value of a class is
  #  read in place: what reading it gives stands for the member itself, so a
  #  change made through it changes this object, as in C++. One that cannot
  #  be changed has no function writing it, and writing it is refused.
  m_inputHandler = Field()
  m_keyboardInputs = Field()
  m_lastRequester = Field()
  m_currentFocusItem = Field()
  m_keyStates = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_inputHandler.GET
  def _getM_inputHandler(self) -> Optional[Qt3DInput.Input.InputHandler]:
    """
    Reads Qt's data member 'Qt3DInput::Input::InputHandler *
    Qt3DInput::Input::KeyboardDevice::m_inputHandler'.
    """
    #  reads the data member InputHandler *
    #      Qt3DInput::Input::KeyboardDevice::m_inputHandler
    address = self.uglySide.call(
        'ritual_get_9Qt3DInput5Input14KeyboardDevice14m_inputHandler',
    )
    return Qt3DInput.Input.InputHandler._cuteAt(address)

  @m_keyboardInputs.GET
  def _getM_keyboardInputs(self) -> QList[Qt3DCore.QNodeId]:
    """
    Reads Qt's data member 'QList<Qt3DCore::QNodeId>
    Qt3DInput::Input::KeyboardDevice::m_keyboardInputs' in place: what it
    gives stands for the member itself, and a change made through it changes
    this Qt3DInput::Input::KeyboardDevice. It keeps this object alive while
    it is held.
    """
    #  reads the data member QList<Qt3DCore::QNodeId>
    #      Qt3DInput::Input::KeyboardDevice::m_keyboardInputs
    address = self.uglySide.call(
        'ritual_get_9Qt3DInput5Input14KeyboardDevice16m_keyboardInputs',
    )
    return QList[Qt3DCore.QNodeId]._cuteInside(address, self)

  @m_lastRequester.GET
  def _getM_lastRequester(self) -> Qt3DCore.QNodeId:
    """
    Reads Qt's data member 'Qt3DCore::QNodeId
    Qt3DInput::Input::KeyboardDevice::m_lastRequester' in place: what it
    gives stands for the member itself, and a change made through it changes
    this Qt3DInput::Input::KeyboardDevice. It keeps this object alive while
    it is held.
    """
    #  reads the data member Qt3DCore::QNodeId
    #      Qt3DInput::Input::KeyboardDevice::m_lastRequester
    address = self.uglySide.call(
        'ritual_get_9Qt3DInput5Input14KeyboardDevice15m_lastRequester',
    )
    return Qt3DCore.QNodeId._cuteInside(address, self)

  @m_currentFocusItem.GET
  def _getM_currentFocusItem(self) -> Qt3DCore.QNodeId:
    """
    Reads Qt's data member 'Qt3DCore::QNodeId
    Qt3DInput::Input::KeyboardDevice::m_currentFocusItem' in place: what it
    gives stands for the member itself, and a change made through it changes
    this Qt3DInput::Input::KeyboardDevice. It keeps this object alive while
    it is held.
    """
    #  reads the data member Qt3DCore::QNodeId
    #      Qt3DInput::Input::KeyboardDevice::m_currentFocusItem
    address = self.uglySide.call(
        'ritual_get_9Qt3DInput5Input14KeyboardDevice18m_currentFocusItem',
    )
    return Qt3DCore.QNodeId._cuteInside(address, self)

  @m_keyStates.GET
  def _getM_keyStates(self) -> KeyStates:
    """
    Reads Qt's data member 'Qt3DInput::Input::KeyboardDevice::KeyStates
    Qt3DInput::Input::KeyboardDevice::m_keyStates' in place: what it gives
    stands for the member itself, and a change made through it changes this
    Qt3DInput::Input::KeyboardDevice. It keeps this object alive while it is
    held.
    """
    #  reads the data member KeyStates
    #      Qt3DInput::Input::KeyboardDevice::m_keyStates
    address = self.uglySide.call(
        'ritual_get_9Qt3DInput5Input14KeyboardDevice11m_keyStates',
    )
    return Qt3DInput.Input.KeyboardDevice.KeyStates._cuteInside(address, self)

  @overload(int)
  def axisValue(self, axisIdentifier: int) -> float:
    """
    Calls Qt's 'float Qt3DInput::Input::KeyboardDevice::axisValue(int
    axisIdentifier) const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3dinput-input-keyboarddevice.html#axisValue

    Parameters
    ----------

    axisIdentifier : int
      Passed on as it is.
    """
    #  float Qt3DInput::Input::KeyboardDevice::axisValue(int axisIdentifier)
    #      const
    ritual = 'ritual_ZNK9Qt3DInput5Input14KeyboardDevice9axisValueEi'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZNK9Qt3DInput5Input14KeyboardDevice9axisValueEi'
    return self.uglySide.call(ritual, axisIdentifier)

  @overload(int)
  def isButtonPressed(self, buttonIdentifier: int) -> bool:
    """
    Calls Qt's 'bool Qt3DInput::Input::KeyboardDevice::isButtonPressed(int
    buttonIdentifier) const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3dinput-input-keyboarddevice.html

    Parameters
    ----------

    buttonIdentifier : int
      Passed on as it is.
    """
    #  bool Qt3DInput::Input::KeyboardDevice::isButtonPressed(int
    #      buttonIdentifier) const
    ritual = 'ritual_ZNK9Qt3DInput5Input14KeyboardDevice15isButtonPressedEi'
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZNK9Qt3DInput5Input14KeyboardDevice15isButtonPressedE'
          'i')
    return self.uglySide.call(ritual, buttonIdentifier)

  def currentFocusItem(self) -> Qt3DCore.QNodeId:
    """
    Calls Qt's 'Qt3DCore::QNodeId
    Qt3DInput::Input::KeyboardDevice::currentFocusItem() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3dinput-input-keyboarddevice.html

    Returns
    -------

    Qt3DCore.QNodeId
      A new cute Qt3DCore::QNodeId around the copy Qt gave back. Python owns
      it.
    """
    #  Qt3DCore::QNodeId Qt3DInput::Input::KeyboardDevice::currentFocusItem()
    #      const
    address = self.uglySide.call(
        'ritual_ZNK9Qt3DInput5Input14KeyboardDevice16currentFocusItemEv',
    )
    return Qt3DCore.QNodeId._cuteOwning(address)

  def lastKeyboardInputRequester(self) -> Qt3DCore.QNodeId:
    """
    Calls Qt's 'Qt3DCore::QNodeId
    Qt3DInput::Input::KeyboardDevice::lastKeyboardInputRequester() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3dinput-input-keyboarddevice.html

    Returns
    -------

    Qt3DCore.QNodeId
      A new cute Qt3DCore::QNodeId around the copy Qt gave back. Python owns
      it.
    """
    #  Qt3DCore::QNodeId
    #      Qt3DInput::Input::KeyboardDevice::lastKeyboardInputRequester()
    #      const
    address = self.uglySide.call(
        'ritual_ZNK9Qt3DInput5Input14KeyboardDevice26lastKeyboardInputReque'
        'sterEv',
    )
    return Qt3DCore.QNodeId._cuteOwning(address)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_inputHandler.SET
  def _setM_inputHandler(self, value: Qt3DInput.Input.InputHandler) -> None:
    """
    Writes Qt's data member 'Qt3DInput::Input::InputHandler *
    Qt3DInput::Input::KeyboardDevice::m_inputHandler'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (Qt3DInput.Input.InputHandler, NoneType)):
      raise TypeException(
          'm_inputHandler', value, Qt3DInput.Input.InputHandler, NoneType)
    #  writes the data member InputHandler *
    #      Qt3DInput::Input::KeyboardDevice::m_inputHandler
    self.uglySide.call(
        'ritual_set_9Qt3DInput5Input14KeyboardDevice14m_inputHandler',
        self._addressOf(value),
    )

  @m_keyboardInputs.SET
  def _setM_keyboardInputs(self, value: QList[Qt3DCore.QNodeId]) -> None:
    """
    Writes Qt's data member 'QList<Qt3DCore::QNodeId>
    Qt3DInput::Input::KeyboardDevice::m_keyboardInputs'. Anything but what
    the member holds is refused with 'TypeException'.
    """
    if isinstance(value, (list, tuple)):
      value = QList[Qt3DCore.QNodeId](value)
    if not isinstance(value, QList[Qt3DCore.QNodeId]):
      raise TypeException('m_keyboardInputs', value, QList[Qt3DCore.QNodeId])
    #  writes the data member QList<Qt3DCore::QNodeId>
    #      Qt3DInput::Input::KeyboardDevice::m_keyboardInputs
    self.uglySide.call(
        'ritual_set_9Qt3DInput5Input14KeyboardDevice16m_keyboardInputs',
        self._valueOf(value),
    )

  @m_lastRequester.SET
  def _setM_lastRequester(self, value: Qt3DCore.QNodeId) -> None:
    """
    Writes Qt's data member 'Qt3DCore::QNodeId
    Qt3DInput::Input::KeyboardDevice::m_lastRequester'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, Qt3DCore.QNodeId):
      raise TypeException('m_lastRequester', value, Qt3DCore.QNodeId)
    #  writes the data member Qt3DCore::QNodeId
    #      Qt3DInput::Input::KeyboardDevice::m_lastRequester
    self.uglySide.call(
        'ritual_set_9Qt3DInput5Input14KeyboardDevice15m_lastRequester',
        self._valueOf(value),
    )

  @m_currentFocusItem.SET
  def _setM_currentFocusItem(self, value: Qt3DCore.QNodeId) -> None:
    """
    Writes Qt's data member 'Qt3DCore::QNodeId
    Qt3DInput::Input::KeyboardDevice::m_currentFocusItem'. Anything but what
    the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, Qt3DCore.QNodeId):
      raise TypeException('m_currentFocusItem', value, Qt3DCore.QNodeId)
    #  writes the data member Qt3DCore::QNodeId
    #      Qt3DInput::Input::KeyboardDevice::m_currentFocusItem
    self.uglySide.call(
        'ritual_set_9Qt3DInput5Input14KeyboardDevice18m_currentFocusItem',
        self._valueOf(value),
    )

  @m_keyStates.SET
  def _setM_keyStates(self, value: KeyStates) -> None:
    """
    Writes Qt's data member 'Qt3DInput::Input::KeyboardDevice::KeyStates
    Qt3DInput::Input::KeyboardDevice::m_keyStates'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, Qt3DInput.Input.KeyboardDevice.KeyStates):
      raise TypeException(
          'm_keyStates', value, Qt3DInput.Input.KeyboardDevice.KeyStates)
    #  writes the data member KeyStates
    #      Qt3DInput::Input::KeyboardDevice::m_keyStates
    self.uglySide.call(
        'ritual_set_9Qt3DInput5Input14KeyboardDevice11m_keyStates',
        self._valueOf(value),
    )

  @overload(WAIT['Qt3DInput.Input.InputHandler'])
  @overload(NoneType)
  def setInputHandler(
      self,
      handler: Optional[Qt3DInput.Input.InputHandler],
  ) -> None:
    """
    Calls Qt's 'void
    Qt3DInput::Input::KeyboardDevice::setInputHandler(InputHandler
    *handler)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3dinput-input-keyboarddevice.html

    Parameters
    ----------

    handler : Optional[Qt3DInput.Input.InputHandler]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void Qt3DInput::Input::KeyboardDevice::setInputHandler(InputHandler
    #      *handler)
    self.uglySide.call(
        'ritual_ZN9Qt3DInput5Input14KeyboardDevice15setInputHandlerEPNS0_12'
        'InputHandlerE',
        self._addressOf(handler),
    )

  @overload(WAIT['Qt3DCore.QNodeId'])
  def setCurrentFocusItem(self, input: Qt3DCore.QNodeId) -> None:
    """
    Calls Qt's 'void
    Qt3DInput::Input::KeyboardDevice::setCurrentFocusItem(Qt3DCore::QNodeId
    input)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3dinput-input-keyboarddevice.html

    Parameters
    ----------

    input : Qt3DCore.QNodeId
      Passed on as a value: Qt reads the C++ Qt3DCore::QNodeId, which stays
      Python's own.
    """
    #  void Qt3DInput::Input::KeyboardDevice::setCurrentFocusItem(Qt3DCore::
    #      QNodeId input)
    self.uglySide.call(
        'ritual_ZN9Qt3DInput5Input14KeyboardDevice19setCurrentFocusItemEN8Q'
        't3DCore7QNodeIdE',
        self._valueOf(input),
    )

  @overload(int, bool)
  def setButtonValue(self, key: int, value: bool) -> None:
    """
    Calls Qt's 'void Qt3DInput::Input::KeyboardDevice::setButtonValue(int
    key, bool value)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3dinput-input-keyboarddevice.html#setButtonValue

    Parameters
    ----------

    key : int
      Passed on as it is.

    value : bool
      Passed on as it is.
    """
    #  void Qt3DInput::Input::KeyboardDevice::setButtonValue(int key, bool
    #      value)
    self.uglySide.call(
        'ritual_ZN9Qt3DInput5Input14KeyboardDevice14setButtonValueEib',
        key, value,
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
    'Qt3DInput::Input::KeyboardDevice::KeyboardDevice()', which is called at
    the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3dinput-input-keyboarddevice.html#KeyboardDevice
    """
    #  Qt3DInput::Input::KeyboardDevice::KeyboardDevice()
    self._noteCreation(KeyboardDevice, lambda: Rituals.callFrom(
        'Qt3DInput', 'ritual_ZN9Qt3DInput5Input14KeyboardDeviceC1Ev',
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

  def cleanup(self) -> None:
    """
    Calls Qt's 'void Qt3DInput::Input::KeyboardDevice::cleanup()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3dinput-input-keyboarddevice.html#cleanup
    """
    #  void Qt3DInput::Input::KeyboardDevice::cleanup()
    ritual = 'ritual_ZN9Qt3DInput5Input14KeyboardDevice7cleanupEv'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZN9Qt3DInput5Input14KeyboardDevice7cleanupEv'
    self.uglySide.call(ritual)

  @overload(WAIT['Qt3DCore.QNodeId'])
  def requestFocusForInput(self, inputId: Qt3DCore.QNodeId) -> None:
    """
    Calls Qt's 'void
    Qt3DInput::Input::KeyboardDevice::requestFocusForInput(Qt3DCore::QNodeId
    inputId)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3dinput-input-keyboarddevice.html

    Parameters
    ----------

    inputId : Qt3DCore.QNodeId
      Passed on as a value: Qt reads the C++ Qt3DCore::QNodeId, which stays
      Python's own.
    """
    #  void Qt3DInput::Input::KeyboardDevice::requestFocusForInput(Qt3DCore::
    #      QNodeId inputId)
    self.uglySide.call(
        'ritual_ZN9Qt3DInput5Input14KeyboardDevice20requestFocusForInputEN8'
        'Qt3DCore7QNodeIdE',
        self._valueOf(inputId),
    )

  @staticmethod
  def updateKeyEvent(*__, **_) -> Never:
    """
    Qt's 'void Qt3DInput::Input::KeyboardDevice::updateKeyEvent(::QKeyEvent
    *event)': the compiler refuses its ritual as it would be written here:
    cannot initialize a parameter of type '::QKeyEvent *' with an lvalue of
    type '::Qt3DInput::QKeyEvent *'.
    """
    raise NotImplementedError(
        "'Qt3DInput.Input.KeyboardDevice.updateKeyEvent' has no cute "
        "function yet. Qt's 'void "
        "Qt3DInput::Input::KeyboardDevice::updateKeyEvent(::QKeyEvent "
        "*event)': the compiler refuses its ritual as it would be written "
        "here: cannot initialize a parameter of type '::QKeyEvent *' with "
        "an lvalue of type '::Qt3DInput::QKeyEvent *'.")
