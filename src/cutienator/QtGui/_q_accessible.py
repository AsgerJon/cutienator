"""
QAccessible binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtGui/qaccessible_base.h, Qt 6.12.0. Changes made here are lost, save
#  'qAccessibleTextBoundaryHelper', written by hand on 2026-12-06, and
#  'queryAccessibleInterface', written by hand on 2026-12-16, and kept by
#  hand; see bin/dev_tooling/by_hand.txt.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.keenum import Kee
from worktoy.waitaminute import TypeException

from ..cute import AbstractCute, CuteMixin, CuteFlags, CuteNum, MetaCute
from ..cute import WAIT
from ..occult import Rituals
from ..QtCore import QList

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Optional

  from ..QtCore import QObject
  from . import QAccessibleEvent, QAccessibleInterface
else:
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  QAccessibleEvent = WAIT['QAccessibleEvent']
  QAccessibleInterface = WAIT['QAccessibleInterface']
  QObject = WAIT['QObject']

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class QAccessible(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's QAccessible: a plain Python object standing in front
  of one C++ QAccessible.

  C++ hands a QAccessible around as a copy, so every C++ QAccessible behind a
  cute one is Python's own: it is removed, by the ritual named in
  '__delete_ritual__', when the cute object goes.

  What exists
  -----------

  Every function of Qt's QAccessible that has a ritual and that Python can
  call so far, 17 names in all: 'installFactory', 'removeFactory',
  'installUpdateHandler', 'installRootObjectHandler',
  'installActivationObserver', 'removeActivationObserver',
  'queryAccessibleInterface', 'uniqueId', 'accessibleInterface',
  'registerAccessibleInterface', 'deleteAccessibleInterface',
  'updateAccessibility', 'isActive', 'setActive', 'setRootObject', 'cleanup',
  'qAccessibleTextBoundaryHelper'. It can be made from Python, in 2 ways;
  see '__init__'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QAccessible::~QAccessible()': the destructor: Python removes its
    C++ QAccessible by it, and has no other use for it.

  What has no ritual
  ------------------

  3 of the 23 functions Qt declares: 3 not a gap.

  What to expect
  --------------

  - The C++ QAccessible is created at the first use, not by
    'QAccessible(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a QAccessible back gives a copy the ritual made for
    Python, in a new cute QAccessible.
  - Qt's 'qAccessibleTextBoundaryHelper', which gives a std::pair, is
    written by hand: it gives a tuple, 'start, end =
    QAccessible.qAccessibleTextBoundaryHelper(cursor, boundaryType)'.
  """

  #  The enums Qt writes inside QAccessible, each a class in here as in C++,
  #  and the names Qt has for the combinations of its flags enums.

  class AnnouncementPoliteness(CuteNum, scoped=True):
    """
    The enum 'QAccessible::AnnouncementPoliteness' of Qt, with the 2 names Qt
    gives in it. C++ keeps these names inside the enum, so the class that
    holds the enum does not have them.
    """

    Polite = Kee[int](0)
    Assertive = Kee[int](1)

  class Attribute(CuteNum, scoped=True):
    """
    The enum 'QAccessible::Attribute' of Qt, with the 4 names Qt gives in it.
    C++ keeps these names inside the enum, so the class that holds the enum
    does not have them.
    """

    Custom = Kee[int](0)
    Level = Kee[int](1)
    Locale = Kee[int](2)
    Orientation = Kee[int](3)

  class Event(CuteNum):
    """
    The enum 'QAccessible::Event' of Qt, with the 73 names Qt gives in it.
    """

    SoundPlayed = Kee[int](1)
    Alert = Kee[int](2)
    ForegroundChanged = Kee[int](3)
    MenuStart = Kee[int](4)
    MenuEnd = Kee[int](5)
    PopupMenuStart = Kee[int](6)
    PopupMenuEnd = Kee[int](7)
    ContextHelpStart = Kee[int](12)
    ContextHelpEnd = Kee[int](13)
    DragDropStart = Kee[int](14)
    DragDropEnd = Kee[int](15)
    DialogStart = Kee[int](16)
    DialogEnd = Kee[int](17)
    ScrollingStart = Kee[int](18)
    ScrollingEnd = Kee[int](19)
    ScrollingPositionChanged = Kee[int](20)
    MenuCommand = Kee[int](24)
    ActionChanged = Kee[int](257)
    ActiveDescendantChanged = Kee[int](258)
    AttributeChanged = Kee[int](259)
    DocumentContentChanged = Kee[int](260)
    DocumentLoadComplete = Kee[int](261)
    DocumentLoadStopped = Kee[int](262)
    DocumentReload = Kee[int](263)
    HyperlinkEndIndexChanged = Kee[int](264)
    HyperlinkNumberOfAnchorsChanged = Kee[int](265)
    HyperlinkSelectedLinkChanged = Kee[int](266)
    HypertextLinkActivated = Kee[int](267)
    HypertextLinkSelected = Kee[int](268)
    HyperlinkStartIndexChanged = Kee[int](269)
    HypertextChanged = Kee[int](270)
    HypertextNLinksChanged = Kee[int](271)
    ObjectAttributeChanged = Kee[int](272)
    PageChanged = Kee[int](273)
    SectionChanged = Kee[int](274)
    TableCaptionChanged = Kee[int](275)
    TableColumnDescriptionChanged = Kee[int](276)
    TableColumnHeaderChanged = Kee[int](277)
    TableModelChanged = Kee[int](278)
    TableRowDescriptionChanged = Kee[int](279)
    TableRowHeaderChanged = Kee[int](280)
    TableSummaryChanged = Kee[int](281)
    TextAttributeChanged = Kee[int](282)
    TextCaretMoved = Kee[int](283)
    TextColumnChanged = Kee[int](285)
    TextInserted = Kee[int](286)
    TextRemoved = Kee[int](287)
    TextUpdated = Kee[int](288)
    TextSelectionChanged = Kee[int](289)
    VisibleDataChanged = Kee[int](290)
    ObjectCreated = Kee[int](32768)
    ObjectDestroyed = Kee[int](32769)
    ObjectShow = Kee[int](32770)
    ObjectHide = Kee[int](32771)
    ObjectReorder = Kee[int](32772)
    Focus = Kee[int](32773)
    Selection = Kee[int](32774)
    SelectionAdd = Kee[int](32775)
    SelectionRemove = Kee[int](32776)
    SelectionWithin = Kee[int](32777)
    StateChanged = Kee[int](32778)
    LocationChanged = Kee[int](32779)
    NameChanged = Kee[int](32780)
    DescriptionChanged = Kee[int](32781)
    ValueChanged = Kee[int](32782)
    ParentChanged = Kee[int](32783)
    HelpChanged = Kee[int](32928)
    DefaultActionChanged = Kee[int](32944)
    AcceleratorChanged = Kee[int](32960)
    Announcement = Kee[int](32976)
    IdentifierChanged = Kee[int](32992)
    RoleChanged = Kee[int](32993)
    InvalidEvent = Kee[int](32961)

  class InterfaceType(CuteNum):
    """
    The enum 'QAccessible::InterfaceType' of Qt, with the 11 names Qt gives
    in it.
    """

    TextInterface = Kee[int](0)
    EditableTextInterface = Kee[int](1)
    ValueInterface = Kee[int](2)
    ActionInterface = Kee[int](3)
    ImageInterface = Kee[int](4)
    TableInterface = Kee[int](5)
    TableCellInterface = Kee[int](6)
    HyperlinkInterface = Kee[int](7)
    SelectionInterface = Kee[int](8)
    AttributesInterface = Kee[int](9)
    ViewportInterface = Kee[int](10)

  class RelationFlag(CuteFlags, number='unsigned int'):
    """
    The flags enum 'QAccessible::RelationFlag' of Qt, with the 9 names Qt
    gives in it. Qt names the type of its combinations
    'QAccessible::Relation'.
    """

    Label = 0x1
    Labelled = 0x2
    Controller = 0x4
    Controlled = 0x8
    DescriptionFor = 0x10
    Described = 0x20
    FlowsFrom = 0x40
    FlowsTo = 0x80
    AllRelations = 0xffffffff

  Relation = RelationFlag

  class Role(CuteNum):
    """
    The enum 'QAccessible::Role' of Qt, with the 79 names Qt gives in it.
    """

    NoRole = Kee[int](0)
    TitleBar = Kee[int](1)
    MenuBar = Kee[int](2)
    ScrollBar = Kee[int](3)
    Grip = Kee[int](4)
    Sound = Kee[int](5)
    Cursor = Kee[int](6)
    Caret = Kee[int](7)
    AlertMessage = Kee[int](8)
    Window = Kee[int](9)
    Client = Kee[int](10)
    PopupMenu = Kee[int](11)
    MenuItem = Kee[int](12)
    ToolTip = Kee[int](13)
    Application = Kee[int](14)
    Document = Kee[int](15)
    Pane = Kee[int](16)
    Chart = Kee[int](17)
    Dialog = Kee[int](18)
    Border = Kee[int](19)
    Grouping = Kee[int](20)
    Separator = Kee[int](21)
    ToolBar = Kee[int](22)
    StatusBar = Kee[int](23)
    Table = Kee[int](24)
    ColumnHeader = Kee[int](25)
    RowHeader = Kee[int](26)
    Column = Kee[int](27)
    Row = Kee[int](28)
    Cell = Kee[int](29)
    Link = Kee[int](30)
    HelpBalloon = Kee[int](31)
    Assistant = Kee[int](32)
    List = Kee[int](33)
    ListItem = Kee[int](34)
    Tree = Kee[int](35)
    TreeItem = Kee[int](36)
    PageTab = Kee[int](37)
    PropertyPage = Kee[int](38)
    Indicator = Kee[int](39)
    Graphic = Kee[int](40)
    StaticText = Kee[int](41)
    EditableText = Kee[int](42)
    Button = Kee[int](43)
    PushButton = Kee[int](43)
    CheckBox = Kee[int](44)
    RadioButton = Kee[int](45)
    ComboBox = Kee[int](46)
    ProgressBar = Kee[int](48)
    Dial = Kee[int](49)
    HotkeyField = Kee[int](50)
    Slider = Kee[int](51)
    SpinBox = Kee[int](52)
    Canvas = Kee[int](53)
    Animation = Kee[int](54)
    Equation = Kee[int](55)
    ButtonDropDown = Kee[int](56)
    ButtonMenu = Kee[int](57)
    ButtonDropGrid = Kee[int](58)
    Whitespace = Kee[int](59)
    PageTabList = Kee[int](60)
    Clock = Kee[int](61)
    Splitter = Kee[int](62)
    LayeredPane = Kee[int](128)
    Terminal = Kee[int](129)
    Desktop = Kee[int](130)
    Paragraph = Kee[int](131)
    WebDocument = Kee[int](132)
    Section = Kee[int](133)
    Notification = Kee[int](134)
    Switch = Kee[int](135)
    ColorChooser = Kee[int](1028)
    Footer = Kee[int](1038)
    Form = Kee[int](1040)
    Heading = Kee[int](1044)
    Note = Kee[int](1051)
    ComplementaryContent = Kee[int](1068)
    BlockQuote = Kee[int](1073)
    UserRole = Kee[int](65535)

  class Text(CuteNum):
    """
    The enum 'QAccessible::Text' of Qt, with the 8 names Qt gives in it.
    """

    Name = Kee[int](0)
    Description = Kee[int](1)
    Value = Kee[int](2)
    Help = Kee[int](3)
    Accelerator = Kee[int](4)
    DebugDescription = Kee[int](5)
    Identifier = Kee[int](6)
    UserText = Kee[int](65535)

  class TextBoundaryType(CuteNum):
    """
    The enum 'QAccessible::TextBoundaryType' of Qt, with the 6 names Qt gives
    in it.
    """

    CharBoundary = Kee[int](0)
    WordBoundary = Kee[int](1)
    SentenceBoundary = Kee[int](2)
    ParagraphBoundary = Kee[int](3)
    LineBoundary = Kee[int](4)
    NoBoundary = Kee[int](5)

  #  Qt's 'QList<QAccessible::Attribute>': the list of
  #  QAccessible::Attribute, which 'QList[Attribute]' gives. It is made here,
  #  so that there is one as soon as there can be a QAccessible::Attribute.
  QList.createSpecialization(
      Attribute, 'enum',
      make='ritual_list_make_QAccessible__Attribute',
      add='ritual_list_add_QAccessible__Attribute',
      size='ritual_list_size_QAccessible__Attribute',
      at='ritual_list_at_QAccessible__Attribute',
      drop='ritual_list_drop_QAccessible__Attribute',
  )

  #  The classes Qt writes inside QAccessible, each a class in here as in
  #  C++.

  class ActivationObserver(CuteMixin, metaclass=MetaCute):
    """
    The cute side of Qt's QAccessible::ActivationObserver: a plain Python
    object standing in front of one C++ QAccessible::ActivationObserver.

    What exists
    -----------

    Every function of Qt's QAccessible::ActivationObserver that has a ritual
    and that Python can call so far, 1 name in all:
    'accessibilityActiveChanged'. It can be made from Python, in 1 way; see
    '__init__'.

    What has a ritual and is left out, and why
    ------------------------------------------

    - Qt's 'QAccessible::ActivationObserver::~ActivationObserver()': the
      destructor: Python never removes a C++ QAccessible::ActivationObserver.

    What to expect
    --------------

    - The C++ QAccessible::ActivationObserver is created at the first use,
      not by 'QAccessible::ActivationObserver(...)'.
    - A wrong argument is refused in Python, with 'DispatchException', and
      never reaches C++.
    - None is taken wherever Qt takes an object by its address, or text as C
      has it, and is passed on as nothing. Whether Qt can do with nothing
      there is as in C++.
    - Python never removes the C++ QAccessible::ActivationObserver.
    """

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    #  Class Variables
    #  The class of Qt this class stands for.
    __qt_class__ = 'QAccessible::ActivationObserver'

    #  A C++ QAccessible::ActivationObserver Python makes is of a Cute++
    #  class, in which Python can take functions over. This ritual hands one
    #  over; see 'CuteMixin._takeOver'.
    __take_ritual__ = 'ritual_take_QAccessible_ActivationObserver'

    #  The functions Qt calls itself that QAccessible::ActivationObserver is
    #  the first to declare. A class of a program built on it can write one
    #  anew, and Qt then calls that. For each name: the key C++ knows the
    #  function by, what it gives, and what it takes.
    __virtual_functions__ = {
        'accessibilityActiveChanged': (
            ('_ZN11QAccessible18ActivationObserver26accessibilityActiveChan'
             'gedEb',
             ('nothing', 'nothing', ''),
             (
                 ('bool', 'number', ''),
             )),
        ),
    }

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

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @overload()
    def __init__(self) -> None:
      """
      Notes what was given, for Qt's
      'QAccessible::ActivationObserver::ActivationObserver()', which is
      called at the first use.

      Qt's own words:
      https://doc.qt.io/qt-6/qaccessible-activationobserver.html
      """
      #  QAccessible::ActivationObserver::ActivationObserver()
      self._noteCreation(
          QAccessible.ActivationObserver, lambda: Rituals.callFrom(
              'QtGui', 'ritual_ZN11QAccessible18ActivationObserverC1Ev',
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

    @overload(bool)
    @AbstractCute
    def accessibilityActiveChanged(self, active: bool) -> None:
      """
      Qt's 'void
      QAccessible::ActivationObserver::accessibilityActiveChanged(bool
      active)', an abstract method: a class built on
      QAccessible.ActivationObserver writes it, and Qt calls what it wrote.
      No object is made of a class that leaves it unwritten; see
      'AbstractCute'. Called on an eldritch object, one Qt made of a class of
      its own that writes the method in C++, it calls Qt.

      Qt's own words:
      https://doc.qt.io/qt-6/qaccessible-activationobserver.html

      Parameters
      ----------

      active : bool
        Passed on as it is.

      Raises
      ------

      NotImplementedError
        Called on an object of a class of a program built on
        QAccessible.ActivationObserver, as
        'super().accessibilityActiveChanged(active)': Qt has no
        'accessibilityActiveChanged' of its own to run.
      """
      #  void
      #      QAccessible::ActivationObserver::accessibilityActiveChanged(bool
      #      active)
      if self.uglySide.isOurs():
        infoSpec = """Qt's QAccessible::ActivationObserver has no
        'accessibilityActiveChanged' of its own: it is an abstract method,
        which '%s' writes itself."""
        info = infoSpec % type(self).__name__
        raise NotImplementedError(' '.join(info.split()))
      self.uglySide.call(
          'ritual_ZN11QAccessible18ActivationObserver26accessibilityActiveC'
          'hangedEb',
          active,
      )

  class State(CuteMixin, metaclass=MetaCute):
    """
    The cute side of Qt's QAccessible::State: a plain Python object standing
    in front of one C++ QAccessible::State.

    C++ hands a QAccessible::State around as a copy, so every C++
    QAccessible::State behind a cute one is Python's own: it is removed, by
    the ritual named in '__delete_ritual__', when the cute object goes.

    What exists
    -----------

    Every function of Qt's QAccessible::State that has a ritual and that
    Python can call so far, 1 name in all: '__eq__'. It can be made from
    Python, in 2 ways; see '__init__'. The data members of Qt's
    QAccessible::State that Python can read are attributes, 38 in all:
    'disabled', 'selected', 'focusable', 'focused', 'pressed', 'checkable',
    'checked', 'checkStateMixed', 'readOnly', 'hotTracked', 'defaultButton',
    'expanded', 'collapsed', 'busy', 'expandable', 'marqueed', 'animated',
    'invisible', 'offscreen', 'sizeable', 'movable', 'selfVoicing',
    'selectable', 'linked', 'traversed', 'multiSelectable', 'extSelectable',
    'passwordEdit', 'hasPopup', 'modal', 'active', 'invalid', 'editable',
    'multiLine', 'selectableText', 'supportsAutoCompletion', 'searchEdit',
    'qt_reserved'; see the section 'NAMESPACE'.

    What has a ritual and is left out, and why
    ------------------------------------------

    - Qt's 'QAccessible::State::~State()': the destructor: Python removes its
      C++ QAccessible::State by it, and has no other use for it.

    What to expect
    --------------

    - The C++ QAccessible::State is created by 'QAccessible::State(...)' at
      once where it is handed a cute object, a list, a map or memory, which
      Qt reads as it is then, as C++ does; else at the first use.
    - A wrong argument is refused in Python, with 'DispatchException', and
      never reaches C++.
    - None is taken wherever Qt takes an object by its address, or text as C
      has it, and is passed on as nothing. Whether Qt can do with nothing
      there is as in C++.
    - A function giving a QAccessible::State back gives a copy the ritual
      made for Python, in a new cute QAccessible::State.
    """

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    #  Class Variables
    #  The class of Qt this class stands for.
    __qt_class__ = 'QAccessible::State'

    #  Qt's '~QAccessible::State()'. Naming it makes this a value class:
    #  Python owns every C++ QAccessible::State behind a cute one, and
    #  removes it by this ritual.
    __delete_ritual__ = 'ritual_ZN11QAccessible5StateD1Ev'

    #  Fallback Variables

    #  Private Variables

    #  Public Variables
    #  The data members of Qt's QAccessible::State, each read and written by
    #  rituals of its own. A member that is a value of a class is read in
    #  place: what reading it gives stands for the member itself, so a change
    #  made through it changes this object, as in C++. One that cannot be
    #  changed has no function writing it, and writing it is refused.
    disabled = Field()
    selected = Field()
    focusable = Field()
    focused = Field()
    pressed = Field()
    checkable = Field()
    checked = Field()
    checkStateMixed = Field()
    readOnly = Field()
    hotTracked = Field()
    defaultButton = Field()
    expanded = Field()
    collapsed = Field()
    busy = Field()
    expandable = Field()
    marqueed = Field()
    animated = Field()
    invisible = Field()
    offscreen = Field()
    sizeable = Field()
    movable = Field()
    selfVoicing = Field()
    selectable = Field()
    linked = Field()
    traversed = Field()
    multiSelectable = Field()
    extSelectable = Field()
    passwordEdit = Field()
    hasPopup = Field()
    modal = Field()
    active = Field()
    invalid = Field()
    editable = Field()
    multiLine = Field()
    selectableText = Field()
    supportsAutoCompletion = Field()
    searchEdit = Field()
    qt_reserved = Field()

    #  Virtual Variables

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @disabled.GET
    def _getDisabled(self) -> int:
      """
      Reads Qt's data member 'quint64 QAccessible::State::disabled'.
      """
      #  reads the data member quint64 QAccessible::State::disabled
      return self.uglySide.call('ritual_get_11QAccessible5State8disabled')

    @selected.GET
    def _getSelected(self) -> int:
      """
      Reads Qt's data member 'quint64 QAccessible::State::selected'.
      """
      #  reads the data member quint64 QAccessible::State::selected
      return self.uglySide.call('ritual_get_11QAccessible5State8selected')

    @focusable.GET
    def _getFocusable(self) -> int:
      """
      Reads Qt's data member 'quint64 QAccessible::State::focusable'.
      """
      #  reads the data member quint64 QAccessible::State::focusable
      return self.uglySide.call('ritual_get_11QAccessible5State9focusable')

    @focused.GET
    def _getFocused(self) -> int:
      """
      Reads Qt's data member 'quint64 QAccessible::State::focused'.
      """
      #  reads the data member quint64 QAccessible::State::focused
      return self.uglySide.call('ritual_get_11QAccessible5State7focused')

    @pressed.GET
    def _getPressed(self) -> int:
      """
      Reads Qt's data member 'quint64 QAccessible::State::pressed'.
      """
      #  reads the data member quint64 QAccessible::State::pressed
      return self.uglySide.call('ritual_get_11QAccessible5State7pressed')

    @checkable.GET
    def _getCheckable(self) -> int:
      """
      Reads Qt's data member 'quint64 QAccessible::State::checkable'.
      """
      #  reads the data member quint64 QAccessible::State::checkable
      return self.uglySide.call('ritual_get_11QAccessible5State9checkable')

    @checked.GET
    def _getChecked(self) -> int:
      """
      Reads Qt's data member 'quint64 QAccessible::State::checked'.
      """
      #  reads the data member quint64 QAccessible::State::checked
      return self.uglySide.call('ritual_get_11QAccessible5State7checked')

    @checkStateMixed.GET
    def _getCheckStateMixed(self) -> int:
      """
      Reads Qt's data member 'quint64 QAccessible::State::checkStateMixed'.
      """
      #  reads the data member quint64 QAccessible::State::checkStateMixed
      return self.uglySide.call(
          'ritual_get_11QAccessible5State15checkStateMixed',
      )

    @readOnly.GET
    def _getReadOnly(self) -> int:
      """
      Reads Qt's data member 'quint64 QAccessible::State::readOnly'.
      """
      #  reads the data member quint64 QAccessible::State::readOnly
      return self.uglySide.call('ritual_get_11QAccessible5State8readOnly')

    @hotTracked.GET
    def _getHotTracked(self) -> int:
      """
      Reads Qt's data member 'quint64 QAccessible::State::hotTracked'.
      """
      #  reads the data member quint64 QAccessible::State::hotTracked
      return self.uglySide.call('ritual_get_11QAccessible5State10hotTracked')

    @defaultButton.GET
    def _getDefaultButton(self) -> int:
      """
      Reads Qt's data member 'quint64 QAccessible::State::defaultButton'.
      """
      #  reads the data member quint64 QAccessible::State::defaultButton
      return self.uglySide.call(
          'ritual_get_11QAccessible5State13defaultButton',
      )

    @expanded.GET
    def _getExpanded(self) -> int:
      """
      Reads Qt's data member 'quint64 QAccessible::State::expanded'.
      """
      #  reads the data member quint64 QAccessible::State::expanded
      return self.uglySide.call('ritual_get_11QAccessible5State8expanded')

    @collapsed.GET
    def _getCollapsed(self) -> int:
      """
      Reads Qt's data member 'quint64 QAccessible::State::collapsed'.
      """
      #  reads the data member quint64 QAccessible::State::collapsed
      return self.uglySide.call('ritual_get_11QAccessible5State9collapsed')

    @busy.GET
    def _getBusy(self) -> int:
      """
      Reads Qt's data member 'quint64 QAccessible::State::busy'.
      """
      #  reads the data member quint64 QAccessible::State::busy
      return self.uglySide.call('ritual_get_11QAccessible5State4busy')

    @expandable.GET
    def _getExpandable(self) -> int:
      """
      Reads Qt's data member 'quint64 QAccessible::State::expandable'.
      """
      #  reads the data member quint64 QAccessible::State::expandable
      return self.uglySide.call('ritual_get_11QAccessible5State10expandable')

    @marqueed.GET
    def _getMarqueed(self) -> int:
      """
      Reads Qt's data member 'quint64 QAccessible::State::marqueed'.
      """
      #  reads the data member quint64 QAccessible::State::marqueed
      return self.uglySide.call('ritual_get_11QAccessible5State8marqueed')

    @animated.GET
    def _getAnimated(self) -> int:
      """
      Reads Qt's data member 'quint64 QAccessible::State::animated'.
      """
      #  reads the data member quint64 QAccessible::State::animated
      return self.uglySide.call('ritual_get_11QAccessible5State8animated')

    @invisible.GET
    def _getInvisible(self) -> int:
      """
      Reads Qt's data member 'quint64 QAccessible::State::invisible'.
      """
      #  reads the data member quint64 QAccessible::State::invisible
      return self.uglySide.call('ritual_get_11QAccessible5State9invisible')

    @offscreen.GET
    def _getOffscreen(self) -> int:
      """
      Reads Qt's data member 'quint64 QAccessible::State::offscreen'.
      """
      #  reads the data member quint64 QAccessible::State::offscreen
      return self.uglySide.call('ritual_get_11QAccessible5State9offscreen')

    @sizeable.GET
    def _getSizeable(self) -> int:
      """
      Reads Qt's data member 'quint64 QAccessible::State::sizeable'.
      """
      #  reads the data member quint64 QAccessible::State::sizeable
      return self.uglySide.call('ritual_get_11QAccessible5State8sizeable')

    @movable.GET
    def _getMovable(self) -> int:
      """
      Reads Qt's data member 'quint64 QAccessible::State::movable'.
      """
      #  reads the data member quint64 QAccessible::State::movable
      return self.uglySide.call('ritual_get_11QAccessible5State7movable')

    @selfVoicing.GET
    def _getSelfVoicing(self) -> int:
      """
      Reads Qt's data member 'quint64 QAccessible::State::selfVoicing'.
      """
      #  reads the data member quint64 QAccessible::State::selfVoicing
      return self.uglySide.call(
          'ritual_get_11QAccessible5State11selfVoicing',
      )

    @selectable.GET
    def _getSelectable(self) -> int:
      """
      Reads Qt's data member 'quint64 QAccessible::State::selectable'.
      """
      #  reads the data member quint64 QAccessible::State::selectable
      return self.uglySide.call('ritual_get_11QAccessible5State10selectable')

    @linked.GET
    def _getLinked(self) -> int:
      """
      Reads Qt's data member 'quint64 QAccessible::State::linked'.
      """
      #  reads the data member quint64 QAccessible::State::linked
      return self.uglySide.call('ritual_get_11QAccessible5State6linked')

    @traversed.GET
    def _getTraversed(self) -> int:
      """
      Reads Qt's data member 'quint64 QAccessible::State::traversed'.
      """
      #  reads the data member quint64 QAccessible::State::traversed
      return self.uglySide.call('ritual_get_11QAccessible5State9traversed')

    @multiSelectable.GET
    def _getMultiSelectable(self) -> int:
      """
      Reads Qt's data member 'quint64 QAccessible::State::multiSelectable'.
      """
      #  reads the data member quint64 QAccessible::State::multiSelectable
      return self.uglySide.call(
          'ritual_get_11QAccessible5State15multiSelectable',
      )

    @extSelectable.GET
    def _getExtSelectable(self) -> int:
      """
      Reads Qt's data member 'quint64 QAccessible::State::extSelectable'.
      """
      #  reads the data member quint64 QAccessible::State::extSelectable
      return self.uglySide.call(
          'ritual_get_11QAccessible5State13extSelectable',
      )

    @passwordEdit.GET
    def _getPasswordEdit(self) -> int:
      """
      Reads Qt's data member 'quint64 QAccessible::State::passwordEdit'.
      """
      #  reads the data member quint64 QAccessible::State::passwordEdit
      return self.uglySide.call(
          'ritual_get_11QAccessible5State12passwordEdit',
      )

    @hasPopup.GET
    def _getHasPopup(self) -> int:
      """
      Reads Qt's data member 'quint64 QAccessible::State::hasPopup'.
      """
      #  reads the data member quint64 QAccessible::State::hasPopup
      return self.uglySide.call('ritual_get_11QAccessible5State8hasPopup')

    @modal.GET
    def _getModal(self) -> int:
      """
      Reads Qt's data member 'quint64 QAccessible::State::modal'.
      """
      #  reads the data member quint64 QAccessible::State::modal
      return self.uglySide.call('ritual_get_11QAccessible5State5modal')

    @active.GET
    def _getActive(self) -> int:
      """
      Reads Qt's data member 'quint64 QAccessible::State::active'.
      """
      #  reads the data member quint64 QAccessible::State::active
      return self.uglySide.call('ritual_get_11QAccessible5State6active')

    @invalid.GET
    def _getInvalid(self) -> int:
      """
      Reads Qt's data member 'quint64 QAccessible::State::invalid'.
      """
      #  reads the data member quint64 QAccessible::State::invalid
      return self.uglySide.call('ritual_get_11QAccessible5State7invalid')

    @editable.GET
    def _getEditable(self) -> int:
      """
      Reads Qt's data member 'quint64 QAccessible::State::editable'.
      """
      #  reads the data member quint64 QAccessible::State::editable
      return self.uglySide.call('ritual_get_11QAccessible5State8editable')

    @multiLine.GET
    def _getMultiLine(self) -> int:
      """
      Reads Qt's data member 'quint64 QAccessible::State::multiLine'.
      """
      #  reads the data member quint64 QAccessible::State::multiLine
      return self.uglySide.call('ritual_get_11QAccessible5State9multiLine')

    @selectableText.GET
    def _getSelectableText(self) -> int:
      """
      Reads Qt's data member 'quint64 QAccessible::State::selectableText'.
      """
      #  reads the data member quint64 QAccessible::State::selectableText
      return self.uglySide.call(
          'ritual_get_11QAccessible5State14selectableText',
      )

    @supportsAutoCompletion.GET
    def _getSupportsAutoCompletion(self) -> int:
      """
      Reads Qt's data member 'quint64
      QAccessible::State::supportsAutoCompletion'.
      """
      #  reads the data member quint64
      #      QAccessible::State::supportsAutoCompletion
      return self.uglySide.call(
          'ritual_get_11QAccessible5State22supportsAutoCompletion',
      )

    @searchEdit.GET
    def _getSearchEdit(self) -> int:
      """
      Reads Qt's data member 'quint64 QAccessible::State::searchEdit'.
      """
      #  reads the data member quint64 QAccessible::State::searchEdit
      return self.uglySide.call('ritual_get_11QAccessible5State10searchEdit')

    @qt_reserved.GET
    def _getQt_reserved(self) -> int:
      """
      Reads Qt's data member 'quint64 QAccessible::State::qt_reserved'.
      """
      #  reads the data member quint64 QAccessible::State::qt_reserved
      return self.uglySide.call(
          'ritual_get_11QAccessible5State11qt_reserved',
      )

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @disabled.SET
    def _setDisabled(self, value: int) -> None:
      """
      Writes Qt's data member 'quint64 QAccessible::State::disabled'.
      Anything but what the member holds is refused with 'TypeException'.
      """
      if not isinstance(value, int):
        raise TypeException('disabled', value, int)
      #  writes the data member quint64 QAccessible::State::disabled
      self.uglySide.call('ritual_set_11QAccessible5State8disabled', value)

    @selected.SET
    def _setSelected(self, value: int) -> None:
      """
      Writes Qt's data member 'quint64 QAccessible::State::selected'.
      Anything but what the member holds is refused with 'TypeException'.
      """
      if not isinstance(value, int):
        raise TypeException('selected', value, int)
      #  writes the data member quint64 QAccessible::State::selected
      self.uglySide.call('ritual_set_11QAccessible5State8selected', value)

    @focusable.SET
    def _setFocusable(self, value: int) -> None:
      """
      Writes Qt's data member 'quint64 QAccessible::State::focusable'.
      Anything but what the member holds is refused with 'TypeException'.
      """
      if not isinstance(value, int):
        raise TypeException('focusable', value, int)
      #  writes the data member quint64 QAccessible::State::focusable
      self.uglySide.call('ritual_set_11QAccessible5State9focusable', value)

    @focused.SET
    def _setFocused(self, value: int) -> None:
      """
      Writes Qt's data member 'quint64 QAccessible::State::focused'. Anything
      but what the member holds is refused with 'TypeException'.
      """
      if not isinstance(value, int):
        raise TypeException('focused', value, int)
      #  writes the data member quint64 QAccessible::State::focused
      self.uglySide.call('ritual_set_11QAccessible5State7focused', value)

    @pressed.SET
    def _setPressed(self, value: int) -> None:
      """
      Writes Qt's data member 'quint64 QAccessible::State::pressed'. Anything
      but what the member holds is refused with 'TypeException'.
      """
      if not isinstance(value, int):
        raise TypeException('pressed', value, int)
      #  writes the data member quint64 QAccessible::State::pressed
      self.uglySide.call('ritual_set_11QAccessible5State7pressed', value)

    @checkable.SET
    def _setCheckable(self, value: int) -> None:
      """
      Writes Qt's data member 'quint64 QAccessible::State::checkable'.
      Anything but what the member holds is refused with 'TypeException'.
      """
      if not isinstance(value, int):
        raise TypeException('checkable', value, int)
      #  writes the data member quint64 QAccessible::State::checkable
      self.uglySide.call('ritual_set_11QAccessible5State9checkable', value)

    @checked.SET
    def _setChecked(self, value: int) -> None:
      """
      Writes Qt's data member 'quint64 QAccessible::State::checked'. Anything
      but what the member holds is refused with 'TypeException'.
      """
      if not isinstance(value, int):
        raise TypeException('checked', value, int)
      #  writes the data member quint64 QAccessible::State::checked
      self.uglySide.call('ritual_set_11QAccessible5State7checked', value)

    @checkStateMixed.SET
    def _setCheckStateMixed(self, value: int) -> None:
      """
      Writes Qt's data member 'quint64 QAccessible::State::checkStateMixed'.
      Anything but what the member holds is refused with 'TypeException'.
      """
      if not isinstance(value, int):
        raise TypeException('checkStateMixed', value, int)
      #  writes the data member quint64 QAccessible::State::checkStateMixed
      self.uglySide.call(
          'ritual_set_11QAccessible5State15checkStateMixed', value,
      )

    @readOnly.SET
    def _setReadOnly(self, value: int) -> None:
      """
      Writes Qt's data member 'quint64 QAccessible::State::readOnly'.
      Anything but what the member holds is refused with 'TypeException'.
      """
      if not isinstance(value, int):
        raise TypeException('readOnly', value, int)
      #  writes the data member quint64 QAccessible::State::readOnly
      self.uglySide.call('ritual_set_11QAccessible5State8readOnly', value)

    @hotTracked.SET
    def _setHotTracked(self, value: int) -> None:
      """
      Writes Qt's data member 'quint64 QAccessible::State::hotTracked'.
      Anything but what the member holds is refused with 'TypeException'.
      """
      if not isinstance(value, int):
        raise TypeException('hotTracked', value, int)
      #  writes the data member quint64 QAccessible::State::hotTracked
      self.uglySide.call('ritual_set_11QAccessible5State10hotTracked', value)

    @defaultButton.SET
    def _setDefaultButton(self, value: int) -> None:
      """
      Writes Qt's data member 'quint64 QAccessible::State::defaultButton'.
      Anything but what the member holds is refused with 'TypeException'.
      """
      if not isinstance(value, int):
        raise TypeException('defaultButton', value, int)
      #  writes the data member quint64 QAccessible::State::defaultButton
      self.uglySide.call(
          'ritual_set_11QAccessible5State13defaultButton', value,
      )

    @expanded.SET
    def _setExpanded(self, value: int) -> None:
      """
      Writes Qt's data member 'quint64 QAccessible::State::expanded'.
      Anything but what the member holds is refused with 'TypeException'.
      """
      if not isinstance(value, int):
        raise TypeException('expanded', value, int)
      #  writes the data member quint64 QAccessible::State::expanded
      self.uglySide.call('ritual_set_11QAccessible5State8expanded', value)

    @collapsed.SET
    def _setCollapsed(self, value: int) -> None:
      """
      Writes Qt's data member 'quint64 QAccessible::State::collapsed'.
      Anything but what the member holds is refused with 'TypeException'.
      """
      if not isinstance(value, int):
        raise TypeException('collapsed', value, int)
      #  writes the data member quint64 QAccessible::State::collapsed
      self.uglySide.call('ritual_set_11QAccessible5State9collapsed', value)

    @busy.SET
    def _setBusy(self, value: int) -> None:
      """
      Writes Qt's data member 'quint64 QAccessible::State::busy'. Anything
      but what the member holds is refused with 'TypeException'.
      """
      if not isinstance(value, int):
        raise TypeException('busy', value, int)
      #  writes the data member quint64 QAccessible::State::busy
      self.uglySide.call('ritual_set_11QAccessible5State4busy', value)

    @expandable.SET
    def _setExpandable(self, value: int) -> None:
      """
      Writes Qt's data member 'quint64 QAccessible::State::expandable'.
      Anything but what the member holds is refused with 'TypeException'.
      """
      if not isinstance(value, int):
        raise TypeException('expandable', value, int)
      #  writes the data member quint64 QAccessible::State::expandable
      self.uglySide.call('ritual_set_11QAccessible5State10expandable', value)

    @marqueed.SET
    def _setMarqueed(self, value: int) -> None:
      """
      Writes Qt's data member 'quint64 QAccessible::State::marqueed'.
      Anything but what the member holds is refused with 'TypeException'.
      """
      if not isinstance(value, int):
        raise TypeException('marqueed', value, int)
      #  writes the data member quint64 QAccessible::State::marqueed
      self.uglySide.call('ritual_set_11QAccessible5State8marqueed', value)

    @animated.SET
    def _setAnimated(self, value: int) -> None:
      """
      Writes Qt's data member 'quint64 QAccessible::State::animated'.
      Anything but what the member holds is refused with 'TypeException'.
      """
      if not isinstance(value, int):
        raise TypeException('animated', value, int)
      #  writes the data member quint64 QAccessible::State::animated
      self.uglySide.call('ritual_set_11QAccessible5State8animated', value)

    @invisible.SET
    def _setInvisible(self, value: int) -> None:
      """
      Writes Qt's data member 'quint64 QAccessible::State::invisible'.
      Anything but what the member holds is refused with 'TypeException'.
      """
      if not isinstance(value, int):
        raise TypeException('invisible', value, int)
      #  writes the data member quint64 QAccessible::State::invisible
      self.uglySide.call('ritual_set_11QAccessible5State9invisible', value)

    @offscreen.SET
    def _setOffscreen(self, value: int) -> None:
      """
      Writes Qt's data member 'quint64 QAccessible::State::offscreen'.
      Anything but what the member holds is refused with 'TypeException'.
      """
      if not isinstance(value, int):
        raise TypeException('offscreen', value, int)
      #  writes the data member quint64 QAccessible::State::offscreen
      self.uglySide.call('ritual_set_11QAccessible5State9offscreen', value)

    @sizeable.SET
    def _setSizeable(self, value: int) -> None:
      """
      Writes Qt's data member 'quint64 QAccessible::State::sizeable'.
      Anything but what the member holds is refused with 'TypeException'.
      """
      if not isinstance(value, int):
        raise TypeException('sizeable', value, int)
      #  writes the data member quint64 QAccessible::State::sizeable
      self.uglySide.call('ritual_set_11QAccessible5State8sizeable', value)

    @movable.SET
    def _setMovable(self, value: int) -> None:
      """
      Writes Qt's data member 'quint64 QAccessible::State::movable'. Anything
      but what the member holds is refused with 'TypeException'.
      """
      if not isinstance(value, int):
        raise TypeException('movable', value, int)
      #  writes the data member quint64 QAccessible::State::movable
      self.uglySide.call('ritual_set_11QAccessible5State7movable', value)

    @selfVoicing.SET
    def _setSelfVoicing(self, value: int) -> None:
      """
      Writes Qt's data member 'quint64 QAccessible::State::selfVoicing'.
      Anything but what the member holds is refused with 'TypeException'.
      """
      if not isinstance(value, int):
        raise TypeException('selfVoicing', value, int)
      #  writes the data member quint64 QAccessible::State::selfVoicing
      self.uglySide.call(
          'ritual_set_11QAccessible5State11selfVoicing', value,
      )

    @selectable.SET
    def _setSelectable(self, value: int) -> None:
      """
      Writes Qt's data member 'quint64 QAccessible::State::selectable'.
      Anything but what the member holds is refused with 'TypeException'.
      """
      if not isinstance(value, int):
        raise TypeException('selectable', value, int)
      #  writes the data member quint64 QAccessible::State::selectable
      self.uglySide.call('ritual_set_11QAccessible5State10selectable', value)

    @linked.SET
    def _setLinked(self, value: int) -> None:
      """
      Writes Qt's data member 'quint64 QAccessible::State::linked'. Anything
      but what the member holds is refused with 'TypeException'.
      """
      if not isinstance(value, int):
        raise TypeException('linked', value, int)
      #  writes the data member quint64 QAccessible::State::linked
      self.uglySide.call('ritual_set_11QAccessible5State6linked', value)

    @traversed.SET
    def _setTraversed(self, value: int) -> None:
      """
      Writes Qt's data member 'quint64 QAccessible::State::traversed'.
      Anything but what the member holds is refused with 'TypeException'.
      """
      if not isinstance(value, int):
        raise TypeException('traversed', value, int)
      #  writes the data member quint64 QAccessible::State::traversed
      self.uglySide.call('ritual_set_11QAccessible5State9traversed', value)

    @multiSelectable.SET
    def _setMultiSelectable(self, value: int) -> None:
      """
      Writes Qt's data member 'quint64 QAccessible::State::multiSelectable'.
      Anything but what the member holds is refused with 'TypeException'.
      """
      if not isinstance(value, int):
        raise TypeException('multiSelectable', value, int)
      #  writes the data member quint64 QAccessible::State::multiSelectable
      self.uglySide.call(
          'ritual_set_11QAccessible5State15multiSelectable', value,
      )

    @extSelectable.SET
    def _setExtSelectable(self, value: int) -> None:
      """
      Writes Qt's data member 'quint64 QAccessible::State::extSelectable'.
      Anything but what the member holds is refused with 'TypeException'.
      """
      if not isinstance(value, int):
        raise TypeException('extSelectable', value, int)
      #  writes the data member quint64 QAccessible::State::extSelectable
      self.uglySide.call(
          'ritual_set_11QAccessible5State13extSelectable', value,
      )

    @passwordEdit.SET
    def _setPasswordEdit(self, value: int) -> None:
      """
      Writes Qt's data member 'quint64 QAccessible::State::passwordEdit'.
      Anything but what the member holds is refused with 'TypeException'.
      """
      if not isinstance(value, int):
        raise TypeException('passwordEdit', value, int)
      #  writes the data member quint64 QAccessible::State::passwordEdit
      self.uglySide.call(
          'ritual_set_11QAccessible5State12passwordEdit', value,
      )

    @hasPopup.SET
    def _setHasPopup(self, value: int) -> None:
      """
      Writes Qt's data member 'quint64 QAccessible::State::hasPopup'.
      Anything but what the member holds is refused with 'TypeException'.
      """
      if not isinstance(value, int):
        raise TypeException('hasPopup', value, int)
      #  writes the data member quint64 QAccessible::State::hasPopup
      self.uglySide.call('ritual_set_11QAccessible5State8hasPopup', value)

    @modal.SET
    def _setModal(self, value: int) -> None:
      """
      Writes Qt's data member 'quint64 QAccessible::State::modal'. Anything
      but what the member holds is refused with 'TypeException'.
      """
      if not isinstance(value, int):
        raise TypeException('modal', value, int)
      #  writes the data member quint64 QAccessible::State::modal
      self.uglySide.call('ritual_set_11QAccessible5State5modal', value)

    @active.SET
    def _setActive(self, value: int) -> None:
      """
      Writes Qt's data member 'quint64 QAccessible::State::active'. Anything
      but what the member holds is refused with 'TypeException'.
      """
      if not isinstance(value, int):
        raise TypeException('active', value, int)
      #  writes the data member quint64 QAccessible::State::active
      self.uglySide.call('ritual_set_11QAccessible5State6active', value)

    @invalid.SET
    def _setInvalid(self, value: int) -> None:
      """
      Writes Qt's data member 'quint64 QAccessible::State::invalid'. Anything
      but what the member holds is refused with 'TypeException'.
      """
      if not isinstance(value, int):
        raise TypeException('invalid', value, int)
      #  writes the data member quint64 QAccessible::State::invalid
      self.uglySide.call('ritual_set_11QAccessible5State7invalid', value)

    @editable.SET
    def _setEditable(self, value: int) -> None:
      """
      Writes Qt's data member 'quint64 QAccessible::State::editable'.
      Anything but what the member holds is refused with 'TypeException'.
      """
      if not isinstance(value, int):
        raise TypeException('editable', value, int)
      #  writes the data member quint64 QAccessible::State::editable
      self.uglySide.call('ritual_set_11QAccessible5State8editable', value)

    @multiLine.SET
    def _setMultiLine(self, value: int) -> None:
      """
      Writes Qt's data member 'quint64 QAccessible::State::multiLine'.
      Anything but what the member holds is refused with 'TypeException'.
      """
      if not isinstance(value, int):
        raise TypeException('multiLine', value, int)
      #  writes the data member quint64 QAccessible::State::multiLine
      self.uglySide.call('ritual_set_11QAccessible5State9multiLine', value)

    @selectableText.SET
    def _setSelectableText(self, value: int) -> None:
      """
      Writes Qt's data member 'quint64 QAccessible::State::selectableText'.
      Anything but what the member holds is refused with 'TypeException'.
      """
      if not isinstance(value, int):
        raise TypeException('selectableText', value, int)
      #  writes the data member quint64 QAccessible::State::selectableText
      self.uglySide.call(
          'ritual_set_11QAccessible5State14selectableText', value,
      )

    @supportsAutoCompletion.SET
    def _setSupportsAutoCompletion(self, value: int) -> None:
      """
      Writes Qt's data member 'quint64
      QAccessible::State::supportsAutoCompletion'. Anything but what the
      member holds is refused with 'TypeException'.
      """
      if not isinstance(value, int):
        raise TypeException('supportsAutoCompletion', value, int)
      #  writes the data member quint64
      #      QAccessible::State::supportsAutoCompletion
      self.uglySide.call(
          'ritual_set_11QAccessible5State22supportsAutoCompletion', value,
      )

    @searchEdit.SET
    def _setSearchEdit(self, value: int) -> None:
      """
      Writes Qt's data member 'quint64 QAccessible::State::searchEdit'.
      Anything but what the member holds is refused with 'TypeException'.
      """
      if not isinstance(value, int):
        raise TypeException('searchEdit', value, int)
      #  writes the data member quint64 QAccessible::State::searchEdit
      self.uglySide.call('ritual_set_11QAccessible5State10searchEdit', value)

    @qt_reserved.SET
    def _setQt_reserved(self, value: int) -> None:
      """
      Writes Qt's data member 'quint64 QAccessible::State::qt_reserved'.
      Anything but what the member holds is refused with 'TypeException'.
      """
      if not isinstance(value, int):
        raise TypeException('qt_reserved', value, int)
      #  writes the data member quint64 QAccessible::State::qt_reserved
      self.uglySide.call(
          'ritual_set_11QAccessible5State11qt_reserved', value,
      )

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    def __copy__(self) -> State:
      """
      Gives a new QAccessible::State made by Qt's copy constructor: a C++
      QAccessible::State of its own, which Python owns, holding what this one
      holds.
      """
      return QAccessible.State(self)

    def __deepcopy__(self, memo: dict) -> State:
      """As '__copy__': C++ copies a QAccessible::State whole."""
      return QAccessible.State(self)

    @overload(THIS)
    def __eq__(self, second: QAccessible.State) -> bool:
      """
      Calls Qt's 'bool operator==(const QAccessible::State &first, const
      QAccessible::State &second)'.

      Qt's own words:
      https://doc.qt.io/qt-6/qaccessible-state.html#operator==

      Parameters
      ----------

      second : QAccessible.State
        Passed on as a value: Qt reads the C++ QAccessible::State, which
        stays Python's own.
      """
      #  bool operator==(const QAccessible::State &first, const
      #      QAccessible::State &second)
      return Rituals.callFrom(
          'QtGui', 'ritual_ZeqRKN11QAccessible5StateES2_',
          CuteMixin._valueOf(self), CuteMixin._valueOf(second),
      )

    @overload.fallback
    def __eq__(self, *args: object) -> object:
      """
      Tells Python that no function of this name takes what it was
      handed, with Python's own word for it. Python then asks the
      other side of the operator.
      """
      return NotImplemented

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @overload()
    def __init__(self) -> None:
      """
      Notes what was given, for Qt's 'QAccessible::State::State()', which is
      called at the first use.

      Qt's own words: https://doc.qt.io/qt-6/qaccessible-state.html#State
      """
      #  QAccessible::State::State()
      self._noteCreation(QAccessible.State, lambda: Rituals.callFrom(
          'QtGui', 'ritual_ZN11QAccessible5StateC1Ev',
      ))

    @overload(THIS)
    def __init__(self, other: QAccessible.State) -> None:
      """
      Calls Qt's 'QAccessible::State::State(const QAccessible::State &other)'
      at once, as C++ does: Qt reads what it is handed as it is now.

      Qt's own words: https://doc.qt.io/qt-6/qaccessible-state.html#State

      Parameters
      ----------

      other : QAccessible.State
        Passed on as a value: Qt reads the C++ QAccessible::State, which
        stays Python's own.
      """
      #  QAccessible::State::State(const QAccessible::State &other)
      self._noteCreation(QAccessible.State, lambda: Rituals.callFrom(
          'QtGui', 'ritual_ZN11QAccessible5StateC1ERKS0_',
          self._valueOf(other),
      ))
      self._getUglySide()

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
  @overload(int)
  @overload(NoneType)
  def installFactory(factory: Optional[int]) -> None:
    """
    Calls Qt's 'void QAccessible::installFactory(InterfaceFactory a0)'.

    Qt's own words: https://doc.qt.io/qt-6/qaccessible.html#installFactory

    Parameters
    ----------

    factory : Optional[int]
      The address of a 'QAccessibleInterface *(*)(const QString &, QObject
      *)', which no cute class stands for, as a number: an int, passed on as
      it is. None is passed on as no address.
    """
    #  void QAccessible::installFactory(InterfaceFactory a0)
    Rituals.callFrom(
        'QtGui',
        'ritual_ZN11QAccessible14installFactoryEPFP20QAccessibleInterfaceRK'
        '7QStringP7QObjectE',
        factory,
    )

  @staticmethod
  @overload(int)
  @overload(NoneType)
  def removeFactory(factory: Optional[int]) -> None:
    """
    Calls Qt's 'void QAccessible::removeFactory(InterfaceFactory a0)'.

    Qt's own words: https://doc.qt.io/qt-6/qaccessible.html#removeFactory

    Parameters
    ----------

    factory : Optional[int]
      The address of a 'QAccessibleInterface *(*)(const QString &, QObject
      *)', which no cute class stands for, as a number: an int, passed on as
      it is. None is passed on as no address.
    """
    #  void QAccessible::removeFactory(InterfaceFactory a0)
    Rituals.callFrom(
        'QtGui',
        'ritual_ZN11QAccessible13removeFactoryEPFP20QAccessibleInterfaceRK7'
        'QStringP7QObjectE',
        factory,
    )

  @staticmethod
  @overload(int)
  @overload(NoneType)
  def installUpdateHandler(handler: Optional[int]) -> Optional[int]:
    """
    Calls Qt's 'UpdateHandler QAccessible::installUpdateHandler(UpdateHandler
    a0)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qaccessible.html#installUpdateHandler

    Parameters
    ----------

    handler : Optional[int]
      The address of a 'void (*)(QAccessibleEvent *)', which no cute class
      stands for, as a number: an int, passed on as it is. None is passed on
      as no address.

    Returns
    -------

    Optional[int]
      The address Qt gave back, a 'void (*)(QAccessibleEvent *)', as a
      number; None when Qt gave back no address.
    """
    #  UpdateHandler QAccessible::installUpdateHandler(UpdateHandler a0)
    return Rituals.callFrom(
        'QtGui',
        'ritual_ZN11QAccessible20installUpdateHandlerEPFvP16QAccessibleEven'
        'tE',
        handler,
    )

  @staticmethod
  @overload(int)
  @overload(NoneType)
  def installRootObjectHandler(handler: Optional[int]) -> Optional[int]:
    """
    Calls Qt's 'RootObjectHandler
    QAccessible::installRootObjectHandler(RootObjectHandler a0)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qaccessible.html#installRootObjectHandler

    Parameters
    ----------

    handler : Optional[int]
      The address of a 'void (*)(QObject *)', which no cute class stands for,
      as a number: an int, passed on as it is. None is passed on as no
      address.

    Returns
    -------

    Optional[int]
      The address Qt gave back, a 'void (*)(QObject *)', as a number; None
      when Qt gave back no address.
    """
    #  RootObjectHandler
    #      QAccessible::installRootObjectHandler(RootObjectHandler a0)
    return Rituals.callFrom(
        'QtGui',
        'ritual_ZN11QAccessible24installRootObjectHandlerEPFvP7QObjectE',
        handler,
    )

  @staticmethod
  @overload(ActivationObserver)
  @overload(NoneType)
  def installActivationObserver(
      observer: Optional[ActivationObserver],
  ) -> None:
    """
    Calls Qt's 'void
    QAccessible::installActivationObserver(ActivationObserver *a0)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qaccessible.html#installActivationObserver

    Parameters
    ----------

    observer : Optional[ActivationObserver]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QAccessible::installActivationObserver(ActivationObserver *a0)
    Rituals.callFrom(
        'QtGui',
        'ritual_ZN11QAccessible25installActivationObserverEPNS_18Activation'
        'ObserverE',
        CuteMixin._addressOf(observer),
    )

  @staticmethod
  @overload(ActivationObserver)
  @overload(NoneType)
  def removeActivationObserver(
      observer: Optional[ActivationObserver],
  ) -> None:
    """
    Calls Qt's 'void QAccessible::removeActivationObserver(ActivationObserver
    *a0)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qaccessible.html#removeActivationObserver

    Parameters
    ----------

    observer : Optional[ActivationObserver]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QAccessible::removeActivationObserver(ActivationObserver *a0)
    Rituals.callFrom(
        'QtGui',
        'ritual_ZN11QAccessible24removeActivationObserverEPNS_18ActivationO'
        'bserverE',
        CuteMixin._addressOf(observer),
    )

  @staticmethod
  @overload(QObject)
  @overload(NoneType)
  def queryAccessibleInterface(
      object: Optional[QObject],
  ) -> Optional[QAccessibleInterface]:
    """
    Calls Qt's 'QAccessibleInterface
    *QAccessible::queryAccessibleInterface(QObject *a0)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qaccessible.html#queryAccessibleInterface

    Parameters
    ----------

    object : Optional[QObject]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    Returns
    -------

    Optional[QAccessibleInterface]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QAccessibleInterface *QAccessible::queryAccessibleInterface(QObject
    #      *a0)
    address = Rituals.callFrom(
        'QtGui',
        'ritual_ZN11QAccessible24queryAccessibleInterfaceEP7QObject',
        CuteMixin._lentAddressOf(object),
    )
    from . import QAccessibleInterface
    return QAccessibleInterface._cuteAt(address)

  @staticmethod
  @overload(QAccessibleInterface)
  @overload(NoneType)
  def uniqueId(iface: Optional[QAccessibleInterface]) -> int:
    """
    Calls Qt's 'Id QAccessible::uniqueId(QAccessibleInterface *iface)'.

    Qt's own words: https://doc.qt.io/qt-6/qaccessible.html#uniqueId

    Parameters
    ----------

    iface : Optional[QAccessibleInterface]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  Id QAccessible::uniqueId(QAccessibleInterface *iface)
    return Rituals.callFrom(
        'QtGui', 'ritual_ZN11QAccessible8uniqueIdEP20QAccessibleInterface',
        CuteMixin._addressOf(iface),
    )

  @staticmethod
  @overload(int)
  def accessibleInterface(uniqueId: int) -> Optional[QAccessibleInterface]:
    """
    Calls Qt's 'QAccessibleInterface *QAccessible::accessibleInterface(Id
    uniqueId)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qaccessible.html#accessibleInterface

    Parameters
    ----------

    uniqueId : int
      Passed on as it is.

    Returns
    -------

    Optional[QAccessibleInterface]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QAccessibleInterface *QAccessible::accessibleInterface(Id uniqueId)
    address = Rituals.callFrom(
        'QtGui', 'ritual_ZN11QAccessible19accessibleInterfaceEj', uniqueId,
    )
    from . import QAccessibleInterface
    return QAccessibleInterface._cuteAt(address)

  @staticmethod
  @overload(QAccessibleInterface)
  @overload(NoneType)
  def registerAccessibleInterface(
      iface: Optional[QAccessibleInterface],
  ) -> int:
    """
    Calls Qt's 'Id
    QAccessible::registerAccessibleInterface(QAccessibleInterface *iface)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qaccessible.html#registerAccessibleInterface

    Parameters
    ----------

    iface : Optional[QAccessibleInterface]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  Id QAccessible::registerAccessibleInterface(QAccessibleInterface
    #      *iface)
    return Rituals.callFrom(
        'QtGui',
        'ritual_ZN11QAccessible27registerAccessibleInterfaceEP20QAccessible'
        'Interface',
        CuteMixin._addressOf(iface),
    )

  @staticmethod
  @overload(int)
  def deleteAccessibleInterface(uniqueId: int) -> None:
    """
    Calls Qt's 'void QAccessible::deleteAccessibleInterface(Id uniqueId)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qaccessible.html#deleteAccessibleInterface

    Parameters
    ----------

    uniqueId : int
      Passed on as it is.
    """
    #  void QAccessible::deleteAccessibleInterface(Id uniqueId)
    Rituals.callFrom(
        'QtGui', 'ritual_ZN11QAccessible25deleteAccessibleInterfaceEj',
        uniqueId,
    )

  @staticmethod
  @overload(QAccessibleEvent)
  @overload(NoneType)
  def updateAccessibility(event: Optional[QAccessibleEvent]) -> None:
    """
    Calls Qt's 'void QAccessible::updateAccessibility(QAccessibleEvent
    *event)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qaccessible.html#updateAccessibility

    Parameters
    ----------

    event : Optional[QAccessibleEvent]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QAccessible::updateAccessibility(QAccessibleEvent *event)
    Rituals.callFrom(
        'QtGui',
        'ritual_ZN11QAccessible19updateAccessibilityEP16QAccessibleEvent',
        CuteMixin._addressOf(event),
    )

  @staticmethod
  def isActive() -> bool:
    """
    Calls Qt's 'bool QAccessible::isActive()'.

    Qt's own words: https://doc.qt.io/qt-6/qaccessible.html#isActive
    """
    #  bool QAccessible::isActive()
    return Rituals.callFrom('QtGui', 'ritual_ZN11QAccessible8isActiveEv')

  @staticmethod
  @overload(bool)
  def setActive(active: bool) -> None:
    """
    Calls Qt's 'void QAccessible::setActive(bool active)'.

    Qt's own words: https://doc.qt.io/qt-6/qaccessible.html#setActive

    Parameters
    ----------

    active : bool
      Passed on as it is.
    """
    #  void QAccessible::setActive(bool active)
    Rituals.callFrom('QtGui', 'ritual_ZN11QAccessible9setActiveEb', active)

  @staticmethod
  @overload(QObject)
  @overload(NoneType)
  def setRootObject(object: Optional[QObject]) -> None:
    """
    Calls Qt's 'void QAccessible::setRootObject(QObject *object)'.

    Qt's own words: https://doc.qt.io/qt-6/qaccessible.html#setRootObject

    Parameters
    ----------

    object : Optional[QObject]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QAccessible::setRootObject(QObject *object)
    Rituals.callFrom(
        'QtGui', 'ritual_ZN11QAccessible13setRootObjectEP7QObject',
        CuteMixin._addressOf(object),
    )

  @staticmethod
  def cleanup() -> None:
    """
    Calls Qt's 'void QAccessible::cleanup()'.

    Qt's own words: https://doc.qt.io/qt-6/qaccessible.html#cleanup
    """
    #  void QAccessible::cleanup()
    Rituals.callFrom('QtGui', 'ritual_ZN11QAccessible7cleanupEv')

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QAccessible'

  #  Qt's '~QAccessible()'. Naming it makes this a value class: Python owns
  #  every C++ QAccessible behind a cute one, and removes it by this ritual.
  __delete_ritual__ = 'ritual_ZN11QAccessibleD1Ev'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __copy__(self) -> QAccessible:
    """
    Gives a new QAccessible made by Qt's copy constructor: a C++ QAccessible
    of its own, which Python owns, holding what this one holds.
    """
    return QAccessible(self)

  def __deepcopy__(self, memo: dict) -> QAccessible:
    """As '__copy__': C++ copies a QAccessible whole."""
    return QAccessible(self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload(THIS)
  def __init__(self, other: QAccessible) -> None:
    """
    Calls Qt's 'QAccessible::QAccessible(const QAccessible &other)' at once,
    as C++ does: Qt reads what it is handed as it is now.

    Qt's own words: https://doc.qt.io/qt-6/qaccessible.html#QAccessible

    Parameters
    ----------

    other : QAccessible
      Passed on as a value: Qt reads the C++ QAccessible, which stays
      Python's own.
    """
    #  QAccessible::QAccessible(const QAccessible &other)
    self._noteCreation(QAccessible, lambda: Rituals.callFrom(
        'QtGui', 'ritual_ZN11QAccessibleC1ERKS_', self._valueOf(other),
    ))
    self._getUglySide()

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

  @staticmethod
  @overload(WAIT['QTextCursor'], TextBoundaryType)
  def qAccessibleTextBoundaryHelper(
      cursor: QTextCursor,
      boundaryType: TextBoundaryType,
  ) -> tuple:
    """
    Calls Qt's 'std::pair<int, int>
    QAccessible::qAccessibleTextBoundaryHelper(const QTextCursor &cursor,
    TextBoundaryType boundaryType)': where the piece of text of the
    boundary type at the position of the cursor starts and ends, as a
    tuple, 'start, end = QAccessible.qAccessibleTextBoundaryHelper(cursor,
    QAccessible.WordBoundary)'. Written by hand: the ritual gives the
    std::pair Qt gave back, which Python reads and removes.

    Qt's own words: Qt documents no internal function; see
    https://doc.qt.io/qt-6/qaccessible.html

    Parameters
    ----------

    cursor : QTextCursor
      A cursor of a document, at the position looked at. Qt does not
      move it.

    boundaryType : TextBoundaryType
      Passed on as its number.

    Returns
    -------

    tuple
      The position where the piece starts and the position where it
      ends, each a whole number.

    Raises
    ------

    ValueError
      The cursor is of no document ('isNull'): Qt asks for one that is,
      and checks it only where it is built for debugging, so Python
      checks it at every call.
    """
    #  Brought in here: ClassGenerator keeps a function written by hand,
    #  and not a line at the top of the file bringing in for it.
    import ctypes
    if cursor.isNull():
      infoSpec = """Qt's 'QAccessible::qAccessibleTextBoundaryHelper'
      takes a cursor of a document, not a null cursor."""
      raise ValueError(' '.join(infoSpec.split()))
    #  std::pair<int, int> QAccessible::qAccessibleTextBoundaryHelper(const
    #      QTextCursor &cursor, TextBoundaryType boundaryType)
    address = Rituals.callFrom(
        'QtGui',
        'ritual_ZN11QAccessible29qAccessibleTextBoundaryHelperERK11QTextCur'
        'sorNS_16TextBoundaryTypeE',
        CuteMixin._valueOf(cursor), boundaryType.value,
    )
    try:
      #  A std::pair of two 'int' holds 'first' and then 'second', side by
      #  side, as two 'int' in a row, with every compiler Qt is built by.
      pair = (ctypes.c_int * 2).from_address(address)
      return pair[0], pair[1]
    finally:
      Rituals.callFrom(
          'QtGui', 'ritual_drop_QAccessible__std_pair_int_int', address)
