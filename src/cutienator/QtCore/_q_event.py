"""
QEvent binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtCore/qcoreevent.h, Qt 6.12.0. Changes made here are lost.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.keenum import Kee
from worktoy.waitaminute import TypeException

from ..cute import CuteMixin, CuteNum, MetaCute
from ..occult import Rituals

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Optional


class QEvent(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's QEvent: a plain Python object standing in front of
  one C++ QEvent.

  C++ hands a QEvent around as a copy, so every C++ QEvent behind a cute one
  is Python's own: it is removed, by the ritual named in '__delete_ritual__',
  when the cute object goes.

  What exists
  -----------

  Every function of Qt's QEvent that has a ritual and that Python can call so
  far, 12 names in all: 'type', 'spontaneous', 'setAccepted', 'isAccepted',
  'accept', 'ignore', 'isInputEvent', 'isPointerEvent', 'isSinglePointEvent',
  'registerEventType', 'clone', 'setSpontaneous'. It can be made from Python,
  in 5 ways; see '__init__'. The data members of Qt's QEvent that Python can
  read are attributes, 9 in all: 't', 'm_posted', 'm_spont', 'm_accept',
  'm_unused', 'm_reserved', 'm_inputEvent', 'm_pointerEvent',
  'm_singlePointEvent'; see the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QEvent &QEvent::operator=(const QEvent &other)': assignment: Python
    binds a name and has no operator for it.
  - Qt's 'QEvent::~QEvent()': the destructor: Python removes its C++ QEvent
    by it, and has no other use for it.

  What has no ritual
  ------------------

  5 of the 24 functions Qt declares: 3 not a gap; 2 forbidden.

  What to expect
  --------------

  - The C++ QEvent is created at the first use, not by 'QEvent(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a QEvent back gives a copy the ritual made for Python,
    in a new cute QEvent.
  """

  #  The enums Qt writes inside QEvent, each a class in here as in C++, and
  #  the names Qt has for the combinations of its flags enums.

  class Type(CuteNum):
    """The enum 'QEvent::Type' of Qt, with the 179 names Qt gives in it."""

    NULL = Kee[int](0)
    Timer = Kee[int](1)
    MouseButtonPress = Kee[int](2)
    MouseButtonRelease = Kee[int](3)
    MouseButtonDblClick = Kee[int](4)
    MouseMove = Kee[int](5)
    KeyPress = Kee[int](6)
    KeyRelease = Kee[int](7)
    FocusIn = Kee[int](8)
    FocusOut = Kee[int](9)
    FocusAboutToChange = Kee[int](23)
    Enter = Kee[int](10)
    Leave = Kee[int](11)
    Paint = Kee[int](12)
    Move = Kee[int](13)
    Resize = Kee[int](14)
    Create = Kee[int](15)
    Destroy = Kee[int](16)
    Show = Kee[int](17)
    Hide = Kee[int](18)
    Close = Kee[int](19)
    Quit = Kee[int](20)
    ParentChange = Kee[int](21)
    ParentAboutToChange = Kee[int](131)
    ThreadChange = Kee[int](22)
    WindowActivate = Kee[int](24)
    WindowDeactivate = Kee[int](25)
    ShowToParent = Kee[int](26)
    HideToParent = Kee[int](27)
    Wheel = Kee[int](31)
    WindowTitleChange = Kee[int](33)
    WindowIconChange = Kee[int](34)
    ApplicationWindowIconChange = Kee[int](35)
    ApplicationFontChange = Kee[int](36)
    ApplicationLayoutDirectionChange = Kee[int](37)
    ApplicationPaletteChange = Kee[int](38)
    PaletteChange = Kee[int](39)
    Clipboard = Kee[int](40)
    Speech = Kee[int](42)
    MetaCall = Kee[int](43)
    SockAct = Kee[int](50)
    WinEventAct = Kee[int](132)
    DeferredDelete = Kee[int](52)
    DragEnter = Kee[int](60)
    DragMove = Kee[int](61)
    DragLeave = Kee[int](62)
    Drop = Kee[int](63)
    DragResponse = Kee[int](64)
    ChildAdded = Kee[int](68)
    ChildPolished = Kee[int](69)
    ChildRemoved = Kee[int](71)
    ShowWindowRequest = Kee[int](73)
    PolishRequest = Kee[int](74)
    Polish = Kee[int](75)
    LayoutRequest = Kee[int](76)
    UpdateRequest = Kee[int](77)
    UpdateLater = Kee[int](78)
    EmbeddingControl = Kee[int](79)
    ActivateControl = Kee[int](80)
    DeactivateControl = Kee[int](81)
    ContextMenu = Kee[int](82)
    InputMethod = Kee[int](83)
    TabletMove = Kee[int](87)
    LocaleChange = Kee[int](88)
    LanguageChange = Kee[int](89)
    LayoutDirectionChange = Kee[int](90)
    Style = Kee[int](91)
    TabletPress = Kee[int](92)
    TabletRelease = Kee[int](93)
    OkRequest = Kee[int](94)
    HelpRequest = Kee[int](95)
    IconDrag = Kee[int](96)
    FontChange = Kee[int](97)
    EnabledChange = Kee[int](98)
    ActivationChange = Kee[int](99)
    StyleChange = Kee[int](100)
    IconTextChange = Kee[int](101)
    ModifiedChange = Kee[int](102)
    MouseTrackingChange = Kee[int](109)
    WindowBlocked = Kee[int](103)
    WindowUnblocked = Kee[int](104)
    WindowStateChange = Kee[int](105)
    ReadOnlyChange = Kee[int](106)
    ToolTip = Kee[int](110)
    WhatsThis = Kee[int](111)
    StatusTip = Kee[int](112)
    ActionChanged = Kee[int](113)
    ActionAdded = Kee[int](114)
    ActionRemoved = Kee[int](115)
    FileOpen = Kee[int](116)
    Shortcut = Kee[int](117)
    ShortcutOverride = Kee[int](51)
    WhatsThisClicked = Kee[int](118)
    ToolBarChange = Kee[int](120)
    ApplicationActivate = Kee[int](121)
    ApplicationActivated = Kee[int](121)
    ApplicationDeactivate = Kee[int](122)
    ApplicationDeactivated = Kee[int](122)
    QueryWhatsThis = Kee[int](123)
    EnterWhatsThisMode = Kee[int](124)
    LeaveWhatsThisMode = Kee[int](125)
    ZOrderChange = Kee[int](126)
    HoverEnter = Kee[int](127)
    HoverLeave = Kee[int](128)
    HoverMove = Kee[int](129)
    AcceptDropsChange = Kee[int](152)
    ZeroTimerEvent = Kee[int](154)
    GraphicsSceneMouseMove = Kee[int](155)
    GraphicsSceneMousePress = Kee[int](156)
    GraphicsSceneMouseRelease = Kee[int](157)
    GraphicsSceneMouseDoubleClick = Kee[int](158)
    GraphicsSceneContextMenu = Kee[int](159)
    GraphicsSceneHoverEnter = Kee[int](160)
    GraphicsSceneHoverMove = Kee[int](161)
    GraphicsSceneHoverLeave = Kee[int](162)
    GraphicsSceneHelp = Kee[int](163)
    GraphicsSceneDragEnter = Kee[int](164)
    GraphicsSceneDragMove = Kee[int](165)
    GraphicsSceneDragLeave = Kee[int](166)
    GraphicsSceneDrop = Kee[int](167)
    GraphicsSceneWheel = Kee[int](168)
    GraphicsSceneLeave = Kee[int](220)
    KeyboardLayoutChange = Kee[int](169)
    DynamicPropertyChange = Kee[int](170)
    TabletEnterProximity = Kee[int](171)
    TabletLeaveProximity = Kee[int](172)
    NonClientAreaMouseMove = Kee[int](173)
    NonClientAreaMouseButtonPress = Kee[int](174)
    NonClientAreaMouseButtonRelease = Kee[int](175)
    NonClientAreaMouseButtonDblClick = Kee[int](176)
    MacSizeChange = Kee[int](177)
    ContentsRectChange = Kee[int](178)
    MacGLWindowChange = Kee[int](179)
    FutureCallOut = Kee[int](180)
    GraphicsSceneResize = Kee[int](181)
    GraphicsSceneMove = Kee[int](182)
    CursorChange = Kee[int](183)
    ToolTipChange = Kee[int](184)
    NetworkReplyUpdated = Kee[int](185)
    GrabMouse = Kee[int](186)
    UngrabMouse = Kee[int](187)
    GrabKeyboard = Kee[int](188)
    UngrabKeyboard = Kee[int](189)
    StateMachineSignal = Kee[int](192)
    StateMachineWrapped = Kee[int](193)
    TouchBegin = Kee[int](194)
    TouchUpdate = Kee[int](195)
    TouchEnd = Kee[int](196)
    NativeGesture = Kee[int](197)
    RequestSoftwareInputPanel = Kee[int](199)
    CloseSoftwareInputPanel = Kee[int](200)
    WinIdChange = Kee[int](203)
    Gesture = Kee[int](198)
    GestureOverride = Kee[int](202)
    ScrollPrepare = Kee[int](204)
    Scroll = Kee[int](205)
    Expose = Kee[int](206)
    InputMethodQuery = Kee[int](207)
    OrientationChange = Kee[int](208)
    TouchCancel = Kee[int](209)
    ThemeChange = Kee[int](210)
    SockClose = Kee[int](211)
    PlatformPanel = Kee[int](212)
    StyleAnimationUpdate = Kee[int](213)
    ApplicationStateChange = Kee[int](214)
    WindowChangeInternal = Kee[int](215)
    ScreenChangeInternal = Kee[int](216)
    PlatformSurface = Kee[int](217)
    Pointer = Kee[int](218)
    TabletTrackingChange = Kee[int](219)
    WindowAboutToChangeInternal = Kee[int](221)
    DevicePixelRatioChange = Kee[int](222)
    ChildWindowAdded = Kee[int](223)
    ChildWindowRemoved = Kee[int](224)
    ParentWindowAboutToChange = Kee[int](225)
    ParentWindowChange = Kee[int](226)
    SafeAreaMarginsChange = Kee[int](227)
    User = Kee[int](1000)
    MaxUser = Kee[int](65535)

  #  The classes Qt writes inside QEvent, each a class in here as in C++.

  class InputEventTag(CuteMixin, metaclass=MetaCute):
    """
    The cute side of Qt's QEvent::InputEventTag: a plain Python object
    standing in front of one C++ QEvent::InputEventTag.

    C++ hands a QEvent::InputEventTag around as a copy, so every C++
    QEvent::InputEventTag behind a cute one is Python's own: it is removed,
    by the ritual named in '__delete_ritual__', when the cute object goes.

    What exists
    -----------

    No function of Qt's QEvent::InputEventTag yet. It can be made from
    Python, in 2 ways; see '__init__'.

    What has a ritual and is left out, and why
    ------------------------------------------

    - Qt's 'QEvent::InputEventTag::~InputEventTag()': the destructor: Python
      removes its C++ QEvent::InputEventTag by it, and has no other use for
      it.

    What to expect
    --------------

    - The C++ QEvent::InputEventTag is created at the first use, not by
      'QEvent::InputEventTag(...)'.
    - A wrong argument is refused in Python, with 'DispatchException', and
      never reaches C++.
    - None is taken wherever Qt takes an object by its address, or text as C
      has it, and is passed on as nothing. Whether Qt can do with nothing
      there is as in C++.
    - A function giving a QEvent::InputEventTag back gives a copy the ritual
      made for Python, in a new cute QEvent::InputEventTag.
    """

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    #  Class Variables
    #  The class of Qt this class stands for.
    __qt_class__ = 'QEvent::InputEventTag'

    #  Qt's '~QEvent::InputEventTag()'. Naming it makes this a value class:
    #  Python owns every C++ QEvent::InputEventTag behind a cute one, and
    #  removes it by this ritual.
    __delete_ritual__ = 'ritual_ZN6QEvent13InputEventTagD1Ev'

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

    def __copy__(self) -> InputEventTag:
      """
      Gives a new QEvent::InputEventTag made by Qt's copy constructor: a C++
      QEvent::InputEventTag of its own, which Python owns, holding what this
      one holds.
      """
      return QEvent.InputEventTag(self)

    def __deepcopy__(self, memo: dict) -> InputEventTag:
      """As '__copy__': C++ copies a QEvent::InputEventTag whole."""
      return QEvent.InputEventTag(self)

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @overload()
    def __init__(self) -> None:
      """
      Notes what was given, for Qt's
      'QEvent::InputEventTag::InputEventTag()', which is called at the first
      use.

      Qt's own words:
      https://doc.qt.io/qt-6/qevent-inputeventtag.html#InputEventTag
      """
      #  QEvent::InputEventTag::InputEventTag()
      self._noteCreation(QEvent.InputEventTag, lambda: Rituals.callFrom(
          'QtCore', 'ritual_ZN6QEvent13InputEventTagC1Ev',
      ))

    @overload(THIS)
    def __init__(self, other: QEvent.InputEventTag) -> None:
      """
      Notes what was given, for Qt's
      'QEvent::InputEventTag::InputEventTag(const QEvent::InputEventTag
      &other)', which is called at the first use.

      Qt's own words:
      https://doc.qt.io/qt-6/qevent-inputeventtag.html#InputEventTag

      Parameters
      ----------

      other : QEvent.InputEventTag
        Passed on as a value: Qt reads the C++ QEvent::InputEventTag, which
        stays Python's own.
      """
      #  QEvent::InputEventTag::InputEventTag(const QEvent::InputEventTag
      #      &other)
      self._noteCreation(QEvent.InputEventTag, lambda: Rituals.callFrom(
          'QtCore', 'ritual_ZN6QEvent13InputEventTagC1ERKS0_',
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

  class PointerEventTag(CuteMixin, metaclass=MetaCute):
    """
    The cute side of Qt's QEvent::PointerEventTag: a plain Python object
    standing in front of one C++ QEvent::PointerEventTag.

    C++ hands a QEvent::PointerEventTag around as a copy, so every C++
    QEvent::PointerEventTag behind a cute one is Python's own: it is removed,
    by the ritual named in '__delete_ritual__', when the cute object goes.

    What exists
    -----------

    No function of Qt's QEvent::PointerEventTag yet. It can be made from
    Python, in 2 ways; see '__init__'.

    What has a ritual and is left out, and why
    ------------------------------------------

    - Qt's 'QEvent::PointerEventTag::~PointerEventTag()': the destructor:
      Python removes its C++ QEvent::PointerEventTag by it, and has no other
      use for it.

    What to expect
    --------------

    - The C++ QEvent::PointerEventTag is created at the first use, not by
      'QEvent::PointerEventTag(...)'.
    - A wrong argument is refused in Python, with 'DispatchException', and
      never reaches C++.
    - None is taken wherever Qt takes an object by its address, or text as C
      has it, and is passed on as nothing. Whether Qt can do with nothing
      there is as in C++.
    - A function giving a QEvent::PointerEventTag back gives a copy the
      ritual made for Python, in a new cute QEvent::PointerEventTag.
    """

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    #  Class Variables
    #  The class of Qt this class stands for.
    __qt_class__ = 'QEvent::PointerEventTag'

    #  Qt's '~QEvent::PointerEventTag()'. Naming it makes this a value class:
    #  Python owns every C++ QEvent::PointerEventTag behind a cute one, and
    #  removes it by this ritual.
    __delete_ritual__ = 'ritual_ZN6QEvent15PointerEventTagD1Ev'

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

    def __copy__(self) -> PointerEventTag:
      """
      Gives a new QEvent::PointerEventTag made by Qt's copy constructor: a
      C++ QEvent::PointerEventTag of its own, which Python owns, holding what
      this one holds.
      """
      return QEvent.PointerEventTag(self)

    def __deepcopy__(self, memo: dict) -> PointerEventTag:
      """As '__copy__': C++ copies a QEvent::PointerEventTag whole."""
      return QEvent.PointerEventTag(self)

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @overload()
    def __init__(self) -> None:
      """
      Notes what was given, for Qt's
      'QEvent::PointerEventTag::PointerEventTag()', which is called at the
      first use.

      Qt's own words:
      https://doc.qt.io/qt-6/qevent-pointereventtag.html#PointerEventTag
      """
      #  QEvent::PointerEventTag::PointerEventTag()
      self._noteCreation(QEvent.PointerEventTag, lambda: Rituals.callFrom(
          'QtCore', 'ritual_ZN6QEvent15PointerEventTagC1Ev',
      ))

    @overload(THIS)
    def __init__(self, other: QEvent.PointerEventTag) -> None:
      """
      Notes what was given, for Qt's
      'QEvent::PointerEventTag::PointerEventTag(const QEvent::PointerEventTag
      &other)', which is called at the first use.

      Qt's own words:
      https://doc.qt.io/qt-6/qevent-pointereventtag.html#PointerEventTag

      Parameters
      ----------

      other : QEvent.PointerEventTag
        Passed on as a value: Qt reads the C++ QEvent::PointerEventTag, which
        stays Python's own.
      """
      #  QEvent::PointerEventTag::PointerEventTag(const
      #      QEvent::PointerEventTag &other)
      self._noteCreation(QEvent.PointerEventTag, lambda: Rituals.callFrom(
          'QtCore', 'ritual_ZN6QEvent15PointerEventTagC1ERKS0_',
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

  class SinglePointEventTag(CuteMixin, metaclass=MetaCute):
    """
    The cute side of Qt's QEvent::SinglePointEventTag: a plain Python object
    standing in front of one C++ QEvent::SinglePointEventTag.

    C++ hands a QEvent::SinglePointEventTag around as a copy, so every C++
    QEvent::SinglePointEventTag behind a cute one is Python's own: it is
    removed, by the ritual named in '__delete_ritual__', when the cute object
    goes.

    What exists
    -----------

    No function of Qt's QEvent::SinglePointEventTag yet. It can be made from
    Python, in 2 ways; see '__init__'.

    What has a ritual and is left out, and why
    ------------------------------------------

    - Qt's 'QEvent::SinglePointEventTag::~SinglePointEventTag()': the
      destructor: Python removes its C++ QEvent::SinglePointEventTag by it,
      and has no other use for it.

    What to expect
    --------------

    - The C++ QEvent::SinglePointEventTag is created at the first use, not by
      'QEvent::SinglePointEventTag(...)'.
    - A wrong argument is refused in Python, with 'DispatchException', and
      never reaches C++.
    - None is taken wherever Qt takes an object by its address, or text as C
      has it, and is passed on as nothing. Whether Qt can do with nothing
      there is as in C++.
    - A function giving a QEvent::SinglePointEventTag back gives a copy the
      ritual made for Python, in a new cute QEvent::SinglePointEventTag.
    """

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    #  Class Variables
    #  The class of Qt this class stands for.
    __qt_class__ = 'QEvent::SinglePointEventTag'

    #  Qt's '~QEvent::SinglePointEventTag()'. Naming it makes this a value
    #  class: Python owns every C++ QEvent::SinglePointEventTag behind a cute
    #  one, and removes it by this ritual.
    __delete_ritual__ = 'ritual_ZN6QEvent19SinglePointEventTagD1Ev'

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

    def __copy__(self) -> SinglePointEventTag:
      """
      Gives a new QEvent::SinglePointEventTag made by Qt's copy constructor:
      a C++ QEvent::SinglePointEventTag of its own, which Python owns,
      holding what this one holds.
      """
      return QEvent.SinglePointEventTag(self)

    def __deepcopy__(self, memo: dict) -> SinglePointEventTag:
      """As '__copy__': C++ copies a QEvent::SinglePointEventTag whole."""
      return QEvent.SinglePointEventTag(self)

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @overload()
    def __init__(self) -> None:
      """
      Notes what was given, for Qt's
      'QEvent::SinglePointEventTag::SinglePointEventTag()', which is called
      at the first use.

      Qt's own words:
      https://doc.qt.io/qt-6/qevent-singlepointeventtag.html
      """
      #  QEvent::SinglePointEventTag::SinglePointEventTag()
      self._noteCreation(
          QEvent.SinglePointEventTag, lambda: Rituals.callFrom(
              'QtCore', 'ritual_ZN6QEvent19SinglePointEventTagC1Ev',
          ))

    @overload(THIS)
    def __init__(self, other: QEvent.SinglePointEventTag) -> None:
      """
      Notes what was given, for Qt's
      'QEvent::SinglePointEventTag::SinglePointEventTag(const
      QEvent::SinglePointEventTag &other)', which is called at the first use.

      Qt's own words:
      https://doc.qt.io/qt-6/qevent-singlepointeventtag.html

      Parameters
      ----------

      other : QEvent.SinglePointEventTag
        Passed on as a value: Qt reads the C++ QEvent::SinglePointEventTag,
        which stays Python's own.
      """
      #  QEvent::SinglePointEventTag::SinglePointEventTag(const
      #      QEvent::SinglePointEventTag &other)
      self._noteCreation(
          QEvent.SinglePointEventTag, lambda: Rituals.callFrom(
              'QtCore', 'ritual_ZN6QEvent19SinglePointEventTagC1ERKS0_',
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

  @staticmethod
  @overload()
  @overload(int)
  def registerEventType(hint: int = -1) -> int:
    """
    Calls Qt's 'int QEvent::registerEventType(int hint)'.

    Qt's own words: https://doc.qt.io/qt-6/qevent.html#registerEventType

    Parameters
    ----------

    hint : int
      Passed on as it is. May be left out, as in Qt: it is then -1.
    """
    #  int QEvent::registerEventType(int hint)
    return Rituals.callFrom(
        'QtCore', 'ritual_ZN6QEvent17registerEventTypeEi', hint,
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QEvent'

  #  A C++ QEvent Python makes is of a Cute++ class, in which Python can take
  #  functions over. This ritual hands one over; see 'CuteMixin._takeOver'.
  __take_ritual__ = 'ritual_take_QEvent'

  #  The functions Qt calls itself that QEvent is the first to declare. A
  #  class of a program built on it can write one anew, and Qt then calls
  #  that. For each name: the key C++ knows the function by, what it gives,
  #  and what it takes.
  __virtual_functions__ = {
      'setAccepted': (
          ('_ZN6QEvent11setAcceptedEb',
           ('nothing', 'nothing', ''),
           (
               ('bool', 'number', ''),
           )),
      ),
      'clone': (
          ('_ZNK6QEvent5cloneEv',
           ('address', 'address', 'QtCore:QEvent'),
           ()),
      ),
  }

  #  Qt's '~QEvent()'. Naming it makes this a value class: Python owns every
  #  C++ QEvent behind a cute one, and removes it by this ritual.
  __delete_ritual__ = 'ritual_ZN6QEventD1Ev'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QEvent, each read and written by rituals of its
  #  own. A member that is a value of a class is read in place: what reading
  #  it gives stands for the member itself, so a change made through it
  #  changes this object, as in C++. One that cannot be changed has no
  #  function writing it, and writing it is refused.
  t = Field()
  m_posted = Field()
  m_spont = Field()
  m_accept = Field()
  m_unused = Field()
  m_reserved = Field()
  m_inputEvent = Field()
  m_pointerEvent = Field()
  m_singlePointEvent = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @t.GET
  def _getT(self) -> int:
    """
    Reads Qt's data member 'quint16 QEvent::t'.
    """
    #  reads the data member quint16 QEvent::t
    return self.uglySide.call('ritual_get_6QEvent1t')

  @m_posted.GET
  def _getM_posted(self) -> bool:
    """
    Reads Qt's data member 'bool QEvent::m_posted'.
    """
    #  reads the data member bool QEvent::m_posted
    return self.uglySide.call('ritual_get_6QEvent8m_posted')

  @m_spont.GET
  def _getM_spont(self) -> bool:
    """
    Reads Qt's data member 'bool QEvent::m_spont'.
    """
    #  reads the data member bool QEvent::m_spont
    return self.uglySide.call('ritual_get_6QEvent7m_spont')

  @m_accept.GET
  def _getM_accept(self) -> bool:
    """
    Reads Qt's data member 'bool QEvent::m_accept'.
    """
    #  reads the data member bool QEvent::m_accept
    return self.uglySide.call('ritual_get_6QEvent8m_accept')

  @m_unused.GET
  def _getM_unused(self) -> bool:
    """
    Reads Qt's data member 'bool QEvent::m_unused'.
    """
    #  reads the data member bool QEvent::m_unused
    return self.uglySide.call('ritual_get_6QEvent8m_unused')

  @m_reserved.GET
  def _getM_reserved(self) -> int:
    """
    Reads Qt's data member 'quint16 QEvent::m_reserved'.
    """
    #  reads the data member quint16 QEvent::m_reserved
    return self.uglySide.call('ritual_get_6QEvent10m_reserved')

  @m_inputEvent.GET
  def _getM_inputEvent(self) -> int:
    """
    Reads Qt's data member 'quint16 QEvent::m_inputEvent'.
    """
    #  reads the data member quint16 QEvent::m_inputEvent
    return self.uglySide.call('ritual_get_6QEvent12m_inputEvent')

  @m_pointerEvent.GET
  def _getM_pointerEvent(self) -> int:
    """
    Reads Qt's data member 'quint16 QEvent::m_pointerEvent'.
    """
    #  reads the data member quint16 QEvent::m_pointerEvent
    return self.uglySide.call('ritual_get_6QEvent14m_pointerEvent')

  @m_singlePointEvent.GET
  def _getM_singlePointEvent(self) -> int:
    """
    Reads Qt's data member 'quint16 QEvent::m_singlePointEvent'.
    """
    #  reads the data member quint16 QEvent::m_singlePointEvent
    return self.uglySide.call('ritual_get_6QEvent18m_singlePointEvent')

  def type(self) -> Type:
    """
    Calls Qt's 'Type QEvent::type() const'.

    Qt's own words: https://doc.qt.io/qt-6/qevent.html#type

    Returns
    -------

    Type
      The member standing for the number Qt gave back. For a number Qt gives
      no name it is the member without a name that 'Type(number)' gives.
    """
    #  Type QEvent::type() const
    return QEvent.Type(self.uglySide.call('ritual_ZNK6QEvent4typeEv'))

  def spontaneous(self) -> bool:
    """
    Calls Qt's 'bool QEvent::spontaneous() const'.

    Qt's own words: https://doc.qt.io/qt-6/qevent.html#spontaneous
    """
    #  bool QEvent::spontaneous() const
    return self.uglySide.call('ritual_ZNK6QEvent11spontaneousEv')

  def isAccepted(self) -> bool:
    """
    Calls Qt's 'bool QEvent::isAccepted() const'.

    Qt's own words: https://doc.qt.io/qt-6/qevent.html#isAccepted
    """
    #  bool QEvent::isAccepted() const
    return self.uglySide.call('ritual_ZNK6QEvent10isAcceptedEv')

  def isInputEvent(self) -> bool:
    """
    Calls Qt's 'bool QEvent::isInputEvent() const'.

    Qt's own words: https://doc.qt.io/qt-6/qevent.html#isInputEvent
    """
    #  bool QEvent::isInputEvent() const
    return self.uglySide.call('ritual_ZNK6QEvent12isInputEventEv')

  def isPointerEvent(self) -> bool:
    """
    Calls Qt's 'bool QEvent::isPointerEvent() const'.

    Qt's own words: https://doc.qt.io/qt-6/qevent.html#isPointerEvent
    """
    #  bool QEvent::isPointerEvent() const
    return self.uglySide.call('ritual_ZNK6QEvent14isPointerEventEv')

  def isSinglePointEvent(self) -> bool:
    """
    Calls Qt's 'bool QEvent::isSinglePointEvent() const'.

    Qt's own words: https://doc.qt.io/qt-6/qevent.html#isSinglePointEvent
    """
    #  bool QEvent::isSinglePointEvent() const
    return self.uglySide.call('ritual_ZNK6QEvent18isSinglePointEventEv')

  def clone(self) -> Optional[QEvent]:
    """
    Calls Qt's 'QEvent *QEvent::clone() const'.

    Qt's own words: https://doc.qt.io/qt-6/qevent.html#clone

    Returns
    -------

    Optional[QEvent]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QEvent *QEvent::clone() const
    ritual = 'ritual_ZNK6QEvent5cloneEv'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZNK6QEvent5cloneEv'
    address = self.uglySide.call(ritual)
    return QEvent._cuteAt(address)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @t.SET
  def _setT(self, value: int) -> None:
    """
    Writes Qt's data member 'quint16 QEvent::t'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('t', value, int)
    #  writes the data member quint16 QEvent::t
    self.uglySide.call('ritual_set_6QEvent1t', value)

  @m_posted.SET
  def _setM_posted(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool QEvent::m_posted'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('m_posted', value, bool)
    #  writes the data member bool QEvent::m_posted
    self.uglySide.call('ritual_set_6QEvent8m_posted', value)

  @m_spont.SET
  def _setM_spont(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool QEvent::m_spont'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('m_spont', value, bool)
    #  writes the data member bool QEvent::m_spont
    self.uglySide.call('ritual_set_6QEvent7m_spont', value)

  @m_accept.SET
  def _setM_accept(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool QEvent::m_accept'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('m_accept', value, bool)
    #  writes the data member bool QEvent::m_accept
    self.uglySide.call('ritual_set_6QEvent8m_accept', value)

  @m_unused.SET
  def _setM_unused(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool QEvent::m_unused'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('m_unused', value, bool)
    #  writes the data member bool QEvent::m_unused
    self.uglySide.call('ritual_set_6QEvent8m_unused', value)

  @m_reserved.SET
  def _setM_reserved(self, value: int) -> None:
    """
    Writes Qt's data member 'quint16 QEvent::m_reserved'. Anything but what
    the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('m_reserved', value, int)
    #  writes the data member quint16 QEvent::m_reserved
    self.uglySide.call('ritual_set_6QEvent10m_reserved', value)

  @m_inputEvent.SET
  def _setM_inputEvent(self, value: int) -> None:
    """
    Writes Qt's data member 'quint16 QEvent::m_inputEvent'. Anything but what
    the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('m_inputEvent', value, int)
    #  writes the data member quint16 QEvent::m_inputEvent
    self.uglySide.call('ritual_set_6QEvent12m_inputEvent', value)

  @m_pointerEvent.SET
  def _setM_pointerEvent(self, value: int) -> None:
    """
    Writes Qt's data member 'quint16 QEvent::m_pointerEvent'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('m_pointerEvent', value, int)
    #  writes the data member quint16 QEvent::m_pointerEvent
    self.uglySide.call('ritual_set_6QEvent14m_pointerEvent', value)

  @m_singlePointEvent.SET
  def _setM_singlePointEvent(self, value: int) -> None:
    """
    Writes Qt's data member 'quint16 QEvent::m_singlePointEvent'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('m_singlePointEvent', value, int)
    #  writes the data member quint16 QEvent::m_singlePointEvent
    self.uglySide.call('ritual_set_6QEvent18m_singlePointEvent', value)

  @overload(bool)
  def setAccepted(self, accepted: bool) -> None:
    """
    Calls Qt's 'void QEvent::setAccepted(bool accepted)'.

    Qt's own words: https://doc.qt.io/qt-6/qevent.html#setAccepted

    Parameters
    ----------

    accepted : bool
      Passed on as it is.
    """
    #  void QEvent::setAccepted(bool accepted)
    ritual = 'ritual_ZN6QEvent11setAcceptedEb'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZN6QEvent11setAcceptedEb'
    self.uglySide.call(ritual, accepted)

  def setSpontaneous(self) -> None:
    """
    Calls Qt's 'void QEvent::setSpontaneous()'.

    Qt's own words: https://doc.qt.io/qt-6/qevent.html#setSpontaneous
    """
    #  void QEvent::setSpontaneous()
    self.uglySide.call('ritual_ZN6QEvent14setSpontaneousEv')

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __copy__(self) -> QEvent:
    """
    Gives a new QEvent made by Qt's copy constructor: a C++ QEvent of its
    own, which Python owns, holding what this one holds.
    """
    return QEvent(self)

  def __deepcopy__(self, memo: dict) -> QEvent:
    """As '__copy__': C++ copies a QEvent whole."""
    return QEvent(self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload(THIS)
  def __init__(self, type: QEvent) -> None:
    """
    Notes what was given, for Qt's 'QEvent::QEvent(const QEvent &a0)', which
    is called at the first use.

    Qt's own words: https://doc.qt.io/qt-6/qevent.html#QEvent

    Parameters
    ----------

    type : QEvent
      Passed on as a value: Qt reads the C++ QEvent, which stays Python's
      own.
    """
    #  QEvent::QEvent(const QEvent &a0)
    self._noteCreation(QEvent, lambda: Rituals.callFrom(
        'QtCore', 'ritual_ZN6QEventC1ERKS_', self._valueOf(type),
    ))

  @overload(Type)
  def __init__(self, type: Type) -> None:
    """
    Notes what was given, for Qt's 'QEvent::QEvent(Type type)', which is
    called at the first use.

    Qt's own words: https://doc.qt.io/qt-6/qevent.html#QEvent

    Parameters
    ----------

    type : Type
      Passed on as its number.
    """
    #  QEvent::QEvent(Type type)
    self._noteCreation(QEvent, lambda: Rituals.callFrom(
        'QtCore', 'ritual_ZN6QEventC1ENS_4TypeE', type.value,
    ))

  @overload(Type, InputEventTag)
  def __init__(self, type: Type, a1: InputEventTag) -> None:
    """
    Notes what was given, for Qt's 'QEvent::QEvent(Type type, InputEventTag
    a1)', which is called at the first use.

    Qt's own words: https://doc.qt.io/qt-6/qevent.html#QEvent

    Parameters
    ----------

    type : Type
      Passed on as its number.

    a1 : InputEventTag
      Passed on as a value: Qt reads the C++ QEvent::InputEventTag, which
      stays Python's own.
    """
    #  QEvent::QEvent(Type type, InputEventTag a1)
    self._noteCreation(QEvent, lambda: Rituals.callFrom(
        'QtCore', 'ritual_ZN6QEventC1ENS_4TypeENS_13InputEventTagE',
        type.value, self._valueOf(a1),
    ))

  @overload(Type, PointerEventTag)
  def __init__(self, type: Type, a1: PointerEventTag) -> None:
    """
    Notes what was given, for Qt's 'QEvent::QEvent(Type type, PointerEventTag
    a1)', which is called at the first use.

    Qt's own words: https://doc.qt.io/qt-6/qevent.html#QEvent

    Parameters
    ----------

    type : Type
      Passed on as its number.

    a1 : PointerEventTag
      Passed on as a value: Qt reads the C++ QEvent::PointerEventTag, which
      stays Python's own.
    """
    #  QEvent::QEvent(Type type, PointerEventTag a1)
    self._noteCreation(QEvent, lambda: Rituals.callFrom(
        'QtCore', 'ritual_ZN6QEventC1ENS_4TypeENS_15PointerEventTagE',
        type.value, self._valueOf(a1),
    ))

  @overload(Type, SinglePointEventTag)
  def __init__(self, type: Type, a1: SinglePointEventTag) -> None:
    """
    Notes what was given, for Qt's 'QEvent::QEvent(Type type,
    SinglePointEventTag a1)', which is called at the first use.

    Qt's own words: https://doc.qt.io/qt-6/qevent.html#QEvent

    Parameters
    ----------

    type : Type
      Passed on as its number.

    a1 : SinglePointEventTag
      Passed on as a value: Qt reads the C++ QEvent::SinglePointEventTag,
      which stays Python's own.
    """
    #  QEvent::QEvent(Type type, SinglePointEventTag a1)
    self._noteCreation(QEvent, lambda: Rituals.callFrom(
        'QtCore', 'ritual_ZN6QEventC1ENS_4TypeENS_19SinglePointEventTagE',
        type.value, self._valueOf(a1),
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

  def accept(self) -> None:
    """
    Calls Qt's 'void QEvent::accept()'.

    Qt's own words: https://doc.qt.io/qt-6/qevent.html#accept
    """
    #  void QEvent::accept()
    self.uglySide.call('ritual_ZN6QEvent6acceptEv')

  def ignore(self) -> None:
    """
    Calls Qt's 'void QEvent::ignore()'.

    Qt's own words: https://doc.qt.io/qt-6/qevent.html#ignore
    """
    #  void QEvent::ignore()
    self.uglySide.call('ritual_ZN6QEvent6ignoreEv')
