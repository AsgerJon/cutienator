"""
QLineEditPrivate binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtWidgets/6.12.0/QtWidgets/private/qlineedit_p.h, Qt 6.12.0. Changes made
#  here are lost.
#
#  Qt means QLineEditPrivate to be private: it declares the class in a header
#  it calls private. cutienator does not care. Qt hands objects of the class
#  out all the same, and a class we are handed is a class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.keenum import Kee
from worktoy.waitaminute import TypeException

from ..cute import CuteMixin, CuteNum, MetaCute, WAIT
from ..occult import Rituals
from . import QLineEdit, QWidgetPrivate

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Never, Optional

  from ..QtGui import QAction, QIcon
  from . import QWidget
else:
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  QAction = WAIT['QAction']

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class QLineEditPrivate(QWidgetPrivate):
  """
  The cute side of Qt's QLineEditPrivate: a plain Python object standing in
  front of one C++ QLineEditPrivate.

  It is built on the cute 'QWidgetPrivate', as Qt's QLineEditPrivate is built
  on Qt's QWidgetPrivate, and has everything that class has.

  What exists
  -----------

  Every function of Qt's QLineEditPrivate that has a ritual and that Python
  can call so far, 27 names in all: 'q_func', 'initMouseYThreshold',
  'setText', 'textBeforeCursor', 'textAfterCursor',
  'updatePasswordEchoEditing', 'resetInputMethod', 'shouldEnableInputMethod',
  'shouldShowPlaceholderText', 'get', 'handleWindowActivate', 'textEdited',
  'cursorPositionChanged', 'connectCompleter', 'disconnectCompleter',
  'completionHighlighted', 'drag', 'textChanged', 'clearButtonClicked',
  'controlEditingFinished', 'removeAction', 'sideWidgetParameters',
  'clearButtonIcon', 'setClearButtonEnabled', 'positionSideWidgets',
  'hasSideWidgets', 'findSideWidget'. It can be made from Python, in 1 way;
  see '__init__'. The data members of Qt's QLineEditPrivate that Python can
  read are attributes, 17 in all: 'control', 'selectAllAction',
  'tripleClick', 'frame', 'contextMenuEnabled', 'cursorVisible',
  'dragEnabled', 'clickCausedFocus', 'edited', 'hscroll', 'vscroll',
  'alignment', 'mousePressPos', 'textMargins', 'placeholderText',
  'lastTextSize', 'mouseYThreshold'; see the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'const QLineEdit *QLineEditPrivate::q_func() const': takes in Python
    what 'QLineEdit *QLineEditPrivate::q_func()' takes.
  - Qt's 'QLineEditPrivate::~QLineEditPrivate()': the destructor: Python
    never removes a C++ QLineEditPrivate.
  - Qt's 'const SideWidgetEntryList &QLineEditPrivate::leftSideWidgetList()
    const': gives 'std::vector<QLineEditPrivate::SideWidgetEntry>', which has
    no cute class yet.
  - Qt's 'const SideWidgetEntryList &QLineEditPrivate::rightSideWidgetList()
    const': gives 'std::vector<QLineEditPrivate::SideWidgetEntry>', which has
    no cute class yet.
  - Qt's 'writes the data member QPointer<QAction>
    QLineEditPrivate::selectAllAction': a data member of a type Python has no
    way to hand over yet.

  What has no ritual
  ------------------

  12 of the 44 functions Qt declares: 9 leans on 'QLineEditPrivate; 2 leans
  on 'QLineEditIconButton; 1 leans on 'vtable for QLineEditIconButton', which
  Qt's source does not mark for use from outside Qt and has no code for that
  could be taken.

  What to expect
  --------------

  - The C++ QLineEditPrivate is created at the first use, not by
    'QLineEditPrivate(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++ QLineEditPrivate.
  - Each name of Qt's QLineEditPrivate that has no cute function yet,
    'addAction', 'adjustedContentsRect', 'adjustedControlRect', 'cursorRect',
    'effectiveTextMargins', 'inSelection', 'leftSideWidgetList',
    'rightSideWidgetList', 'selectionChanged',
    'sendMouseEventToInputContext', 'setCursorVisible', 'updateNeeded',
    'xToPos', holds a function that raises 'NotImplementedError', and its
    docstring says why.
  """

  #  The enums Qt writes inside QLineEditPrivate, each a class in here as in
  #  C++, and the names Qt has for the combinations of its flags enums.

  class SideWidgetFlag(CuteNum):
    """
    The enum 'QLineEditPrivate::SideWidgetFlag' of Qt, with the 3 names Qt
    gives in it.
    """

    SideWidgetFadeInWithText = Kee[int](1)
    SideWidgetCreatedByWidgetAction = Kee[int](2)
    SideWidgetClearButton = Kee[int](4)

  #  The classes Qt writes inside QLineEditPrivate, each a class in here as
  #  in C++.

  class SideWidgetEntry(CuteMixin, metaclass=MetaCute):
    """
    The cute side of Qt's QLineEditPrivate::SideWidgetEntry: a plain Python
    object standing in front of one C++ QLineEditPrivate::SideWidgetEntry.

    C++ hands a QLineEditPrivate::SideWidgetEntry around as a copy, so every
    C++ QLineEditPrivate::SideWidgetEntry behind a cute one is Python's own:
    it is removed, by the ritual named in '__delete_ritual__', when the cute
    object goes.

    What exists
    -----------

    No function of Qt's QLineEditPrivate::SideWidgetEntry yet. It can be made
    from Python, in 2 ways; see '__init__'. The data members of Qt's
    QLineEditPrivate::SideWidgetEntry that Python can read are attributes, 3
    in all: 'widget', 'action', 'flags'; see the section 'NAMESPACE'.

    What has a ritual and is left out, and why
    ------------------------------------------

    - Qt's 'QLineEditPrivate::SideWidgetEntry::~SideWidgetEntry()': the
      destructor: Python removes its C++ QLineEditPrivate::SideWidgetEntry by
      it, and has no other use for it.

    What to expect
    --------------

    - The C++ QLineEditPrivate::SideWidgetEntry is created at the first use,
      not by 'QLineEditPrivate::SideWidgetEntry(...)'.
    - A wrong argument is refused in Python, with 'DispatchException', and
      never reaches C++.
    - None is taken wherever Qt takes an object by its address, or text as C
      has it, and is passed on as nothing. Whether Qt can do with nothing
      there is as in C++.
    - A function giving a QLineEditPrivate::SideWidgetEntry back gives a copy
      the ritual made for Python, in a new cute
      QLineEditPrivate::SideWidgetEntry.
    """

    #  The cute classes this class names and is not built on. Each waits
    #  until it is made; see 'WAIT'. A type checker reads the imports at the
    #  top of the file instead.
    if not TYPE_CHECKING:
      QAction = WAIT['QAction']
      QWidget = WAIT['QWidget']

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    #  Class Variables
    #  The class of Qt this class stands for.
    __qt_class__ = 'QLineEditPrivate::SideWidgetEntry'

    #  Qt's '~QLineEditPrivate::SideWidgetEntry()'. Naming it makes this a
    #  value class: Python owns every C++ QLineEditPrivate::SideWidgetEntry
    #  behind a cute one, and removes it by this ritual.
    __delete_ritual__ = 'ritual_ZN16QLineEditPrivate15SideWidgetEntryD1Ev'

    #  Fallback Variables

    #  Private Variables

    #  Public Variables
    #  The data members of Qt's QLineEditPrivate::SideWidgetEntry, each read
    #  and written by rituals of its own. A member that is a value of a class
    #  is read in place: what reading it gives stands for the member itself,
    #  so a change made through it changes this object, as in C++. One that
    #  cannot be changed has no function writing it, and writing it is
    #  refused.
    widget = Field()
    action = Field()
    flags = Field()

    #  Virtual Variables

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @widget.GET
    def _getWidget(self) -> Optional[QWidget]:
      """
      Reads Qt's data member 'QWidget *
      QLineEditPrivate::SideWidgetEntry::widget'.
      """
      #  reads the data member QWidget *
      #      QLineEditPrivate::SideWidgetEntry::widget
      address = self.uglySide.call(
          'ritual_get_16QLineEditPrivate15SideWidgetEntry6widget',
      )
      from . import QWidget
      return QWidget._cuteAt(address)

    @action.GET
    def _getAction(self) -> Optional[QAction]:
      """
      Reads Qt's data member 'QAction *
      QLineEditPrivate::SideWidgetEntry::action'.
      """
      #  reads the data member QAction *
      #      QLineEditPrivate::SideWidgetEntry::action
      address = self.uglySide.call(
          'ritual_get_16QLineEditPrivate15SideWidgetEntry6action',
      )
      from ..QtGui import QAction
      return QAction._cuteAt(address)

    @flags.GET
    def _getFlags(self) -> int:
      """
      Reads Qt's data member 'int QLineEditPrivate::SideWidgetEntry::flags'.
      """
      #  reads the data member int QLineEditPrivate::SideWidgetEntry::flags
      return self.uglySide.call(
          'ritual_get_16QLineEditPrivate15SideWidgetEntry5flags',
      )

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @widget.SET
    def _setWidget(self, value: QWidget) -> None:
      """
      Writes Qt's data member 'QWidget *
      QLineEditPrivate::SideWidgetEntry::widget'. Anything but what the
      member holds is refused with 'TypeException'.
      """
      from . import QWidget
      if not isinstance(value, (QWidget, NoneType)):
        raise TypeException('widget', value, QWidget, NoneType)
      #  writes the data member QWidget *
      #      QLineEditPrivate::SideWidgetEntry::widget
      self.uglySide.call(
          'ritual_set_16QLineEditPrivate15SideWidgetEntry6widget',
          self._addressOf(value),
      )

    @action.SET
    def _setAction(self, value: QAction) -> None:
      """
      Writes Qt's data member 'QAction *
      QLineEditPrivate::SideWidgetEntry::action'. Anything but what the
      member holds is refused with 'TypeException'.
      """
      from ..QtGui import QAction
      if not isinstance(value, (QAction, NoneType)):
        raise TypeException('action', value, QAction, NoneType)
      #  writes the data member QAction *
      #      QLineEditPrivate::SideWidgetEntry::action
      self.uglySide.call(
          'ritual_set_16QLineEditPrivate15SideWidgetEntry6action',
          self._addressOf(value),
      )

    @flags.SET
    def _setFlags(self, value: int) -> None:
      """
      Writes Qt's data member 'int QLineEditPrivate::SideWidgetEntry::flags'.
      Anything but what the member holds is refused with 'TypeException'.
      """
      if not isinstance(value, int):
        raise TypeException('flags', value, int)
      #  writes the data member int QLineEditPrivate::SideWidgetEntry::flags
      self.uglySide.call(
          'ritual_set_16QLineEditPrivate15SideWidgetEntry5flags', value,
      )

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    def __copy__(self) -> SideWidgetEntry:
      """
      Gives a new QLineEditPrivate::SideWidgetEntry made by Qt's copy
      constructor: a C++ QLineEditPrivate::SideWidgetEntry of its own, which
      Python owns, holding what this one holds.
      """
      return QLineEditPrivate.SideWidgetEntry(self)

    def __deepcopy__(self, memo: dict) -> SideWidgetEntry:
      """As '__copy__': C++ copies a QLineEditPrivate::SideWidgetEntry whole."""
      return QLineEditPrivate.SideWidgetEntry(self)

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @overload()
    @overload(QWidget)
    @overload(NoneType)
    @overload(QWidget, QAction)
    @overload(QWidget, NoneType)
    @overload(NoneType, QAction)
    @overload(NoneType, NoneType)
    @overload(QWidget, QAction, int)
    @overload(QWidget, NoneType, int)
    @overload(NoneType, QAction, int)
    @overload(NoneType, NoneType, int)
    def __init__(
        self,
        w: Optional[QWidget] = None,
        a: Optional[QAction] = None,
        _flags: int = 0,
    ) -> None:
      """
      Notes what was given, for Qt's
      'QLineEditPrivate::SideWidgetEntry::SideWidgetEntry(QWidget *w, QAction
      *a, int _flags)', which is called at the first use.

      Qt's own words:
      https://doc.qt.io/qt-6/qlineeditprivate-sidewidgetentry.html

      Parameters
      ----------

      w : Optional[QWidget]
        Passed on as the address of its C++ object. None is passed on as no
        object. May be left out, as in Qt: it is then None.

      a : Optional[QAction]
        Passed on as the address of its C++ object. None is passed on as no
        object. May be left out, as in Qt: it is then None.

      _flags : int
        Passed on as it is. May be left out, as in Qt: it is then 0.
      """
      #  QLineEditPrivate::SideWidgetEntry::SideWidgetEntry(QWidget *w,
      #      QAction *a, int _flags)
      self._noteCreation(
          QLineEditPrivate.SideWidgetEntry, lambda: Rituals.callFrom(
              'QtWidgets',
              'ritual_ZN16QLineEditPrivate15SideWidgetEntryC1EP7QWidgetP7QA'
              'ctioni',
              self._addressOf(w), self._addressOf(a), _flags,
          ))

    @overload(THIS)
    def __init__(self, other: QLineEditPrivate.SideWidgetEntry) -> None:
      """
      Notes what was given, for Qt's
      'QLineEditPrivate::SideWidgetEntry::SideWidgetEntry(const
      QLineEditPrivate::SideWidgetEntry &other)', which is called at the
      first use.

      Qt's own words:
      https://doc.qt.io/qt-6/qlineeditprivate-sidewidgetentry.html

      Parameters
      ----------

      other : QLineEditPrivate.SideWidgetEntry
        Passed on as a value: Qt reads the C++
        QLineEditPrivate::SideWidgetEntry, which stays Python's own.
      """
      #  QLineEditPrivate::SideWidgetEntry::SideWidgetEntry(const
      #      QLineEditPrivate::SideWidgetEntry &other)
      self._noteCreation(
          QLineEditPrivate.SideWidgetEntry, lambda: Rituals.callFrom(
              'QtWidgets',
              'ritual_ZN16QLineEditPrivate15SideWidgetEntryC1ERKS0_',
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

  class SideWidgetLocation(CuteMixin, metaclass=MetaCute):
    """
    The cute side of Qt's QLineEditPrivate::SideWidgetLocation: a plain
    Python object standing in front of one C++
    QLineEditPrivate::SideWidgetLocation.

    C++ hands a QLineEditPrivate::SideWidgetLocation around as a copy, so
    every C++ QLineEditPrivate::SideWidgetLocation behind a cute one is
    Python's own: it is removed, by the ritual named in '__delete_ritual__',
    when the cute object goes.

    What exists
    -----------

    Every function of Qt's QLineEditPrivate::SideWidgetLocation that has a
    ritual and that Python can call so far, 1 name in all: 'isValid'. It can
    be made from Python, in 2 ways; see '__init__'. The data members of Qt's
    QLineEditPrivate::SideWidgetLocation that Python can read are attributes,
    2 in all: 'position', 'index'; see the section 'NAMESPACE'.

    What has a ritual and is left out, and why
    ------------------------------------------

    - Qt's 'QLineEditPrivate::SideWidgetLocation::~SideWidgetLocation()': the
      destructor: Python removes its C++ QLineEditPrivate::SideWidgetLocation
      by it, and has no other use for it.

    What to expect
    --------------

    - The C++ QLineEditPrivate::SideWidgetLocation is created at the first
      use, not by 'QLineEditPrivate::SideWidgetLocation(...)'.
    - A wrong argument is refused in Python, with 'DispatchException', and
      never reaches C++.
    - None is taken wherever Qt takes an object by its address, or text as C
      has it, and is passed on as nothing. Whether Qt can do with nothing
      there is as in C++.
    - A function giving a QLineEditPrivate::SideWidgetLocation back gives a
      copy the ritual made for Python, in a new cute
      QLineEditPrivate::SideWidgetLocation.
    """

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    #  Class Variables
    #  The class of Qt this class stands for.
    __qt_class__ = 'QLineEditPrivate::SideWidgetLocation'

    #  Qt's '~QLineEditPrivate::SideWidgetLocation()'. Naming it makes this a
    #  value class: Python owns every C++
    #  QLineEditPrivate::SideWidgetLocation behind a cute one, and removes it
    #  by this ritual.
    __delete_ritual__ = 'ritual_ZN16QLineEditPrivate18SideWidgetLocationD1Ev'

    #  Fallback Variables

    #  Private Variables

    #  Public Variables
    #  The data members of Qt's QLineEditPrivate::SideWidgetLocation, each
    #  read and written by rituals of its own. A member that is a value of a
    #  class is read in place: what reading it gives stands for the member
    #  itself, so a change made through it changes this object, as in C++.
    #  One that cannot be changed has no function writing it, and writing it
    #  is refused.
    position = Field()
    index = Field()

    #  Virtual Variables

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @position.GET
    def _getPosition(self) -> QLineEdit.ActionPosition:
      """
      Reads Qt's data member 'QLineEdit::ActionPosition
      QLineEditPrivate::SideWidgetLocation::position'.
      """
      #  reads the data member QLineEdit::ActionPosition
      #      QLineEditPrivate::SideWidgetLocation::position
      return QLineEdit.ActionPosition(self.uglySide.call(
          'ritual_get_16QLineEditPrivate18SideWidgetLocation8position',
      ))

    @index.GET
    def _getIndex(self) -> int:
      """
      Reads Qt's data member 'int
      QLineEditPrivate::SideWidgetLocation::index'.
      """
      #  reads the data member int
      #      QLineEditPrivate::SideWidgetLocation::index
      return self.uglySide.call(
          'ritual_get_16QLineEditPrivate18SideWidgetLocation5index',
      )

    def isValid(self) -> bool:
      """
      Calls Qt's 'bool QLineEditPrivate::SideWidgetLocation::isValid()
      const'.

      Qt's own words:
      https://doc.qt.io/qt-6/qlineeditprivate-sidewidgetlocation.html#isValid
      """
      #  bool QLineEditPrivate::SideWidgetLocation::isValid() const
      return self.uglySide.call(
          'ritual_ZNK16QLineEditPrivate18SideWidgetLocation7isValidEv',
      )

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @position.SET
    def _setPosition(self, value: QLineEdit.ActionPosition) -> None:
      """
      Writes Qt's data member 'QLineEdit::ActionPosition
      QLineEditPrivate::SideWidgetLocation::position'. Anything but what the
      member holds is refused with 'TypeException'.
      """
      if not isinstance(value, QLineEdit.ActionPosition):
        raise TypeException('position', value, QLineEdit.ActionPosition)
      #  writes the data member QLineEdit::ActionPosition
      #      QLineEditPrivate::SideWidgetLocation::position
      self.uglySide.call(
          'ritual_set_16QLineEditPrivate18SideWidgetLocation8position',
          value.value,
      )

    @index.SET
    def _setIndex(self, value: int) -> None:
      """
      Writes Qt's data member 'int
      QLineEditPrivate::SideWidgetLocation::index'. Anything but what the
      member holds is refused with 'TypeException'.
      """
      if not isinstance(value, int):
        raise TypeException('index', value, int)
      #  writes the data member int
      #      QLineEditPrivate::SideWidgetLocation::index
      self.uglySide.call(
          'ritual_set_16QLineEditPrivate18SideWidgetLocation5index', value,
      )

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    def __copy__(self) -> SideWidgetLocation:
      """
      Gives a new QLineEditPrivate::SideWidgetLocation made by Qt's copy
      constructor: a C++ QLineEditPrivate::SideWidgetLocation of its own,
      which Python owns, holding what this one holds.
      """
      return QLineEditPrivate.SideWidgetLocation(self)

    def __deepcopy__(self, memo: dict) -> SideWidgetLocation:
      """As '__copy__': C++ copies a QLineEditPrivate::SideWidgetLocation whole."""
      return QLineEditPrivate.SideWidgetLocation(self)

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @overload()
    def __init__(self) -> None:
      """
      Notes what was given, for Qt's
      'QLineEditPrivate::SideWidgetLocation::SideWidgetLocation()', which is
      called at the first use.

      Qt's own words:
      https://doc.qt.io/qt-6/qlineeditprivate-sidewidgetlocation.html
      """
      #  QLineEditPrivate::SideWidgetLocation::SideWidgetLocation()
      self._noteCreation(
          QLineEditPrivate.SideWidgetLocation, lambda: Rituals.callFrom(
              'QtWidgets',
              'ritual_ZN16QLineEditPrivate18SideWidgetLocationC1Ev',
          ))

    @overload(THIS)
    def __init__(self, other: QLineEditPrivate.SideWidgetLocation) -> None:
      """
      Notes what was given, for Qt's
      'QLineEditPrivate::SideWidgetLocation::SideWidgetLocation(const
      QLineEditPrivate::SideWidgetLocation &other)', which is called at the
      first use.

      Qt's own words:
      https://doc.qt.io/qt-6/qlineeditprivate-sidewidgetlocation.html

      Parameters
      ----------

      other : QLineEditPrivate.SideWidgetLocation
        Passed on as a value: Qt reads the C++
        QLineEditPrivate::SideWidgetLocation, which stays Python's own.
      """
      #  QLineEditPrivate::SideWidgetLocation::SideWidgetLocation(const
      #      QLineEditPrivate::SideWidgetLocation &other)
      self._noteCreation(
          QLineEditPrivate.SideWidgetLocation, lambda: Rituals.callFrom(
              'QtWidgets',
              'ritual_ZN16QLineEditPrivate18SideWidgetLocationC1ERKS0_',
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

  class SideWidgetParameters(CuteMixin, metaclass=MetaCute):
    """
    The cute side of Qt's QLineEditPrivate::SideWidgetParameters: a plain
    Python object standing in front of one C++
    QLineEditPrivate::SideWidgetParameters.

    C++ hands a QLineEditPrivate::SideWidgetParameters around as a copy, so
    every C++ QLineEditPrivate::SideWidgetParameters behind a cute one is
    Python's own: it is removed, by the ritual named in '__delete_ritual__',
    when the cute object goes.

    What exists
    -----------

    No function of Qt's QLineEditPrivate::SideWidgetParameters yet. It can be
    made from Python, in 2 ways; see '__init__'. The data members of Qt's
    QLineEditPrivate::SideWidgetParameters that Python can read are
    attributes, 4 in all: 'iconSize', 'widgetWidth', 'widgetHeight',
    'margin'; see the section 'NAMESPACE'.

    What has a ritual and is left out, and why
    ------------------------------------------

    - Qt's 'QLineEditPrivate::SideWidgetParameters::~SideWidgetParameters()':
      the destructor: Python removes its C++
      QLineEditPrivate::SideWidgetParameters by it, and has no other use for
      it.

    What to expect
    --------------

    - The C++ QLineEditPrivate::SideWidgetParameters is created at the first
      use, not by 'QLineEditPrivate::SideWidgetParameters(...)'.
    - A wrong argument is refused in Python, with 'DispatchException', and
      never reaches C++.
    - None is taken wherever Qt takes an object by its address, or text as C
      has it, and is passed on as nothing. Whether Qt can do with nothing
      there is as in C++.
    - A function giving a QLineEditPrivate::SideWidgetParameters back gives a
      copy the ritual made for Python, in a new cute
      QLineEditPrivate::SideWidgetParameters.
    """

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    #  Class Variables
    #  The class of Qt this class stands for.
    __qt_class__ = 'QLineEditPrivate::SideWidgetParameters'

    #  Qt's '~QLineEditPrivate::SideWidgetParameters()'. Naming it makes this
    #  a value class: Python owns every C++
    #  QLineEditPrivate::SideWidgetParameters behind a cute one, and removes
    #  it by this ritual.
    __delete_ritual__ = (
        'ritual_ZN16QLineEditPrivate20SideWidgetParametersD1Ev')

    #  Fallback Variables

    #  Private Variables

    #  Public Variables
    #  The data members of Qt's QLineEditPrivate::SideWidgetParameters, each
    #  read and written by rituals of its own. A member that is a value of a
    #  class is read in place: what reading it gives stands for the member
    #  itself, so a change made through it changes this object, as in C++.
    #  One that cannot be changed has no function writing it, and writing it
    #  is refused.
    iconSize = Field()
    widgetWidth = Field()
    widgetHeight = Field()
    margin = Field()

    #  Virtual Variables

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @iconSize.GET
    def _getIconSize(self) -> int:
      """
      Reads Qt's data member 'int
      QLineEditPrivate::SideWidgetParameters::iconSize'.
      """
      #  reads the data member int
      #      QLineEditPrivate::SideWidgetParameters::iconSize
      return self.uglySide.call(
          'ritual_get_16QLineEditPrivate20SideWidgetParameters8iconSize',
      )

    @widgetWidth.GET
    def _getWidgetWidth(self) -> int:
      """
      Reads Qt's data member 'int
      QLineEditPrivate::SideWidgetParameters::widgetWidth'.
      """
      #  reads the data member int
      #      QLineEditPrivate::SideWidgetParameters::widgetWidth
      return self.uglySide.call(
          'ritual_get_16QLineEditPrivate20SideWidgetParameters11widgetWidth',
      )

    @widgetHeight.GET
    def _getWidgetHeight(self) -> int:
      """
      Reads Qt's data member 'int
      QLineEditPrivate::SideWidgetParameters::widgetHeight'.
      """
      #  reads the data member int
      #      QLineEditPrivate::SideWidgetParameters::widgetHeight
      return self.uglySide.call(
          'ritual_get_16QLineEditPrivate20SideWidgetParameters12widgetHeigh'
          't',
      )

    @margin.GET
    def _getMargin(self) -> int:
      """
      Reads Qt's data member 'int
      QLineEditPrivate::SideWidgetParameters::margin'.
      """
      #  reads the data member int
      #      QLineEditPrivate::SideWidgetParameters::margin
      return self.uglySide.call(
          'ritual_get_16QLineEditPrivate20SideWidgetParameters6margin',
      )

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @iconSize.SET
    def _setIconSize(self, value: int) -> None:
      """
      Writes Qt's data member 'int
      QLineEditPrivate::SideWidgetParameters::iconSize'. Anything but what
      the member holds is refused with 'TypeException'.
      """
      if not isinstance(value, int):
        raise TypeException('iconSize', value, int)
      #  writes the data member int
      #      QLineEditPrivate::SideWidgetParameters::iconSize
      self.uglySide.call(
          'ritual_set_16QLineEditPrivate20SideWidgetParameters8iconSize',
          value,
      )

    @widgetWidth.SET
    def _setWidgetWidth(self, value: int) -> None:
      """
      Writes Qt's data member 'int
      QLineEditPrivate::SideWidgetParameters::widgetWidth'. Anything but what
      the member holds is refused with 'TypeException'.
      """
      if not isinstance(value, int):
        raise TypeException('widgetWidth', value, int)
      #  writes the data member int
      #      QLineEditPrivate::SideWidgetParameters::widgetWidth
      self.uglySide.call(
          'ritual_set_16QLineEditPrivate20SideWidgetParameters11widgetWidth',
          value,
      )

    @widgetHeight.SET
    def _setWidgetHeight(self, value: int) -> None:
      """
      Writes Qt's data member 'int
      QLineEditPrivate::SideWidgetParameters::widgetHeight'. Anything but
      what the member holds is refused with 'TypeException'.
      """
      if not isinstance(value, int):
        raise TypeException('widgetHeight', value, int)
      #  writes the data member int
      #      QLineEditPrivate::SideWidgetParameters::widgetHeight
      self.uglySide.call(
          'ritual_set_16QLineEditPrivate20SideWidgetParameters12widgetHeigh'
          't',
          value,
      )

    @margin.SET
    def _setMargin(self, value: int) -> None:
      """
      Writes Qt's data member 'int
      QLineEditPrivate::SideWidgetParameters::margin'. Anything but what the
      member holds is refused with 'TypeException'.
      """
      if not isinstance(value, int):
        raise TypeException('margin', value, int)
      #  writes the data member int
      #      QLineEditPrivate::SideWidgetParameters::margin
      self.uglySide.call(
          'ritual_set_16QLineEditPrivate20SideWidgetParameters6margin',
          value,
      )

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    def __copy__(self) -> SideWidgetParameters:
      """
      Gives a new QLineEditPrivate::SideWidgetParameters made by Qt's copy
      constructor: a C++ QLineEditPrivate::SideWidgetParameters of its own,
      which Python owns, holding what this one holds.
      """
      return QLineEditPrivate.SideWidgetParameters(self)

    def __deepcopy__(self, memo: dict) -> SideWidgetParameters:
      """As '__copy__': C++ copies a QLineEditPrivate::SideWidgetParameters whole."""
      return QLineEditPrivate.SideWidgetParameters(self)

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @overload()
    def __init__(self) -> None:
      """
      Notes what was given, for Qt's
      'QLineEditPrivate::SideWidgetParameters::SideWidgetParameters()', which
      is called at the first use.

      Qt's own words:
      https://doc.qt.io/qt-6/qlineeditprivate-sidewidgetparameters.html
      """
      #  QLineEditPrivate::SideWidgetParameters::SideWidgetParameters()
      self._noteCreation(
          QLineEditPrivate.SideWidgetParameters, lambda: Rituals.callFrom(
              'QtWidgets',
              'ritual_ZN16QLineEditPrivate20SideWidgetParametersC1Ev',
          ))

    @overload(THIS)
    def __init__(self, other: QLineEditPrivate.SideWidgetParameters) -> None:
      """
      Notes what was given, for Qt's
      'QLineEditPrivate::SideWidgetParameters::SideWidgetParameters(const
      QLineEditPrivate::SideWidgetParameters &other)', which is called at the
      first use.

      Qt's own words:
      https://doc.qt.io/qt-6/qlineeditprivate-sidewidgetparameters.html

      Parameters
      ----------

      other : QLineEditPrivate.SideWidgetParameters
        Passed on as a value: Qt reads the C++
        QLineEditPrivate::SideWidgetParameters, which stays Python's own.
      """
      #  QLineEditPrivate::SideWidgetParameters::SideWidgetParameters(const
      #      QLineEditPrivate::SideWidgetParameters &other)
      self._noteCreation(
          QLineEditPrivate.SideWidgetParameters, lambda: Rituals.callFrom(
              'QtWidgets',
              'ritual_ZN16QLineEditPrivate20SideWidgetParametersC1ERKS0_',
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
  @overload(QLineEdit)
  @overload(NoneType)
  def get(lineEdit: Optional[QLineEdit]) -> Optional[QLineEditPrivate]:
    """
    Calls Qt's 'QLineEditPrivate *QLineEditPrivate::get(QLineEdit
    *lineEdit)'.

    Qt's own words: https://doc.qt.io/qt-6/qlineeditprivate.html#get

    Parameters
    ----------

    lineEdit : Optional[QLineEdit]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    Returns
    -------

    Optional[QLineEditPrivate]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QLineEditPrivate *QLineEditPrivate::get(QLineEdit *lineEdit)
    address = Rituals.callFrom(
        'QtWidgets', 'ritual_ZN16QLineEditPrivate3getEP9QLineEdit',
        CuteMixin._addressOf(lineEdit),
    )
    return QLineEditPrivate._cuteAt(address)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QLineEditPrivate'

  #  A C++ QLineEditPrivate Python makes is of a Cute++ class, in which
  #  Python can take functions over. This ritual hands one over; see
  #  'CuteMixin._takeOver'.
  __take_ritual__ = 'ritual_take_QLineEditPrivate'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QLineEditPrivate, each read and written by
  #  rituals of its own. A member that is a value of a class is read in
  #  place: what reading it gives stands for the member itself, so a change
  #  made through it changes this object, as in C++. One that cannot be
  #  changed has no function writing it, and writing it is refused.
  control = Field()
  selectAllAction = Field()
  tripleClick = Field()
  frame = Field()
  contextMenuEnabled = Field()
  cursorVisible = Field()
  dragEnabled = Field()
  clickCausedFocus = Field()
  edited = Field()
  hscroll = Field()
  vscroll = Field()
  alignment = Field()
  mousePressPos = Field()
  textMargins = Field()
  placeholderText = Field()
  lastTextSize = Field()
  mouseYThreshold = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @control.GET
  def _getControl(self) -> Optional[QWidgetLineControl]:
    """
    Reads Qt's data member 'QWidgetLineControl * QLineEditPrivate::control'.
    """
    #  reads the data member QWidgetLineControl * QLineEditPrivate::control
    address = self.uglySide.call('ritual_get_16QLineEditPrivate7control')
    from . import QWidgetLineControl
    return QWidgetLineControl._cuteAt(address)

  @selectAllAction.GET
  def _getSelectAllAction(self) -> Optional[QAction]:
    """
    Reads Qt's data member 'QPointer<QAction>
    QLineEditPrivate::selectAllAction'.
    """
    #  reads the data member QPointer<QAction>
    #      QLineEditPrivate::selectAllAction
    address = self.uglySide.call(
        'ritual_get_16QLineEditPrivate15selectAllAction',
    )
    from ..QtGui import QAction
    return QAction._cuteAt(address)

  @tripleClick.GET
  def _getTripleClick(self) -> QPoint:
    """
    Reads Qt's data member 'QPoint QLineEditPrivate::tripleClick' in place:
    what it gives stands for the member itself, and a change made through it
    changes this QLineEditPrivate. It keeps this object alive while it is
    held.
    """
    #  reads the data member QPoint QLineEditPrivate::tripleClick
    address = self.uglySide.call(
        'ritual_get_16QLineEditPrivate11tripleClick',
    )
    from ..QtCore import QPoint
    return QPoint._cuteInside(address, self)

  @frame.GET
  def _getFrame(self) -> int:
    """
    Reads Qt's data member 'uint QLineEditPrivate::frame'.
    """
    #  reads the data member uint QLineEditPrivate::frame
    return self.uglySide.call('ritual_get_16QLineEditPrivate5frame')

  @contextMenuEnabled.GET
  def _getContextMenuEnabled(self) -> int:
    """
    Reads Qt's data member 'uint QLineEditPrivate::contextMenuEnabled'.
    """
    #  reads the data member uint QLineEditPrivate::contextMenuEnabled
    return self.uglySide.call(
        'ritual_get_16QLineEditPrivate18contextMenuEnabled',
    )

  @cursorVisible.GET
  def _getCursorVisible(self) -> int:
    """
    Reads Qt's data member 'uint QLineEditPrivate::cursorVisible'.
    """
    #  reads the data member uint QLineEditPrivate::cursorVisible
    return self.uglySide.call('ritual_get_16QLineEditPrivate13cursorVisible')

  @dragEnabled.GET
  def _getDragEnabled(self) -> int:
    """
    Reads Qt's data member 'uint QLineEditPrivate::dragEnabled'.
    """
    #  reads the data member uint QLineEditPrivate::dragEnabled
    return self.uglySide.call('ritual_get_16QLineEditPrivate11dragEnabled')

  @clickCausedFocus.GET
  def _getClickCausedFocus(self) -> int:
    """
    Reads Qt's data member 'uint QLineEditPrivate::clickCausedFocus'.
    """
    #  reads the data member uint QLineEditPrivate::clickCausedFocus
    return self.uglySide.call(
        'ritual_get_16QLineEditPrivate16clickCausedFocus',
    )

  @edited.GET
  def _getEdited(self) -> int:
    """
    Reads Qt's data member 'uint QLineEditPrivate::edited'.
    """
    #  reads the data member uint QLineEditPrivate::edited
    return self.uglySide.call('ritual_get_16QLineEditPrivate6edited')

  @hscroll.GET
  def _getHscroll(self) -> int:
    """
    Reads Qt's data member 'int QLineEditPrivate::hscroll'.
    """
    #  reads the data member int QLineEditPrivate::hscroll
    return self.uglySide.call('ritual_get_16QLineEditPrivate7hscroll')

  @vscroll.GET
  def _getVscroll(self) -> int:
    """
    Reads Qt's data member 'int QLineEditPrivate::vscroll'.
    """
    #  reads the data member int QLineEditPrivate::vscroll
    return self.uglySide.call('ritual_get_16QLineEditPrivate7vscroll')

  @alignment.GET
  def _getAlignment(self) -> int:
    """
    Reads Qt's data member 'uint QLineEditPrivate::alignment'.
    """
    #  reads the data member uint QLineEditPrivate::alignment
    return self.uglySide.call('ritual_get_16QLineEditPrivate9alignment')

  @mousePressPos.GET
  def _getMousePressPos(self) -> QPoint:
    """
    Reads Qt's data member 'QPoint QLineEditPrivate::mousePressPos' in place:
    what it gives stands for the member itself, and a change made through it
    changes this QLineEditPrivate. It keeps this object alive while it is
    held.
    """
    #  reads the data member QPoint QLineEditPrivate::mousePressPos
    address = self.uglySide.call(
        'ritual_get_16QLineEditPrivate13mousePressPos',
    )
    from ..QtCore import QPoint
    return QPoint._cuteInside(address, self)

  @textMargins.GET
  def _getTextMargins(self) -> QMargins:
    """
    Reads Qt's data member 'QMargins QLineEditPrivate::textMargins' in place:
    what it gives stands for the member itself, and a change made through it
    changes this QLineEditPrivate. It keeps this object alive while it is
    held.
    """
    #  reads the data member QMargins QLineEditPrivate::textMargins
    address = self.uglySide.call(
        'ritual_get_16QLineEditPrivate11textMargins',
    )
    from ..QtCore import QMargins
    return QMargins._cuteInside(address, self)

  @placeholderText.GET
  def _getPlaceholderText(self) -> str:
    """
    Reads Qt's data member 'QString QLineEditPrivate::placeholderText'.
    """
    #  reads the data member QString QLineEditPrivate::placeholderText
    return self.uglySide.call(
        'ritual_get_16QLineEditPrivate15placeholderText',
    )

  @lastTextSize.GET
  def _getLastTextSize(self) -> int:
    """
    Reads Qt's data member 'int QLineEditPrivate::lastTextSize'.
    """
    #  reads the data member int QLineEditPrivate::lastTextSize
    return self.uglySide.call('ritual_get_16QLineEditPrivate12lastTextSize')

  @mouseYThreshold.GET
  def _getMouseYThreshold(self) -> int:
    """
    Reads Qt's data member 'int QLineEditPrivate::mouseYThreshold'.
    """
    #  reads the data member int QLineEditPrivate::mouseYThreshold
    return self.uglySide.call(
        'ritual_get_16QLineEditPrivate15mouseYThreshold',
    )

  @overload(int)
  def textBeforeCursor(self, curPos: int) -> str:
    """
    Calls Qt's 'QString QLineEditPrivate::textBeforeCursor(int curPos)
    const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qlineeditprivate.html#textBeforeCursor

    Parameters
    ----------

    curPos : int
      Passed on as it is.

    Returns
    -------

    str
      The text Qt gave back.
    """
    #  QString QLineEditPrivate::textBeforeCursor(int curPos) const
    return self.uglySide.call(
        'ritual_ZNK16QLineEditPrivate16textBeforeCursorEi', curPos,
    )

  @overload(int)
  def textAfterCursor(self, curPos: int) -> str:
    """
    Calls Qt's 'QString QLineEditPrivate::textAfterCursor(int curPos) const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qlineeditprivate.html#textAfterCursor

    Parameters
    ----------

    curPos : int
      Passed on as it is.

    Returns
    -------

    str
      The text Qt gave back.
    """
    #  QString QLineEditPrivate::textAfterCursor(int curPos) const
    return self.uglySide.call(
        'ritual_ZNK16QLineEditPrivate15textAfterCursorEi', curPos,
    )

  def shouldEnableInputMethod(self) -> bool:
    """
    Calls Qt's 'bool QLineEditPrivate::shouldEnableInputMethod() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qlineeditprivate.html#shouldEnableInputMethod
    """
    #  bool QLineEditPrivate::shouldEnableInputMethod() const
    return self.uglySide.call(
        'ritual_ZNK16QLineEditPrivate23shouldEnableInputMethodEv',
    )

  def shouldShowPlaceholderText(self) -> bool:
    """
    Calls Qt's 'bool QLineEditPrivate::shouldShowPlaceholderText() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qlineeditprivate.html#shouldShowPlaceholderText
    """
    #  bool QLineEditPrivate::shouldShowPlaceholderText() const
    return self.uglySide.call(
        'ritual_ZNK16QLineEditPrivate25shouldShowPlaceholderTextEv',
    )

  def sideWidgetParameters(self) -> SideWidgetParameters:
    """
    Calls Qt's 'SideWidgetParameters QLineEditPrivate::sideWidgetParameters()
    const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qlineeditprivate.html#sideWidgetParameters

    Returns
    -------

    SideWidgetParameters
      A new cute QLineEditPrivate::SideWidgetParameters around the copy Qt
      gave back. Python owns it.
    """
    #  SideWidgetParameters QLineEditPrivate::sideWidgetParameters() const
    address = self.uglySide.call(
        'ritual_ZNK16QLineEditPrivate20sideWidgetParametersEv',
    )
    return QLineEditPrivate.SideWidgetParameters._cuteOwning(address)

  def clearButtonIcon(self) -> QIcon:
    """
    Calls Qt's 'QIcon QLineEditPrivate::clearButtonIcon() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qlineeditprivate.html#clearButtonIcon

    Returns
    -------

    QIcon
      A new cute QIcon around the copy Qt gave back. Python owns it.
    """
    #  QIcon QLineEditPrivate::clearButtonIcon() const
    address = self.uglySide.call(
        'ritual_ZNK16QLineEditPrivate15clearButtonIconEv',
    )
    from ..QtGui import QIcon
    return QIcon._cuteOwning(address)

  def hasSideWidgets(self) -> bool:
    """
    Calls Qt's 'bool QLineEditPrivate::hasSideWidgets() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qlineeditprivate.html#hasSideWidgets
    """
    #  bool QLineEditPrivate::hasSideWidgets() const
    return self.uglySide.call(
        'ritual_ZNK16QLineEditPrivate14hasSideWidgetsEv',
    )

  @overload(QAction)
  @overload(NoneType)
  def findSideWidget(self, a: Optional[QAction]) -> SideWidgetLocation:
    """
    Calls Qt's 'SideWidgetLocation QLineEditPrivate::findSideWidget(const
    QAction *a) const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qlineeditprivate.html#findSideWidget

    Parameters
    ----------

    a : Optional[QAction]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    Returns
    -------

    SideWidgetLocation
      A new cute QLineEditPrivate::SideWidgetLocation around the copy Qt gave
      back. Python owns it.
    """
    #  SideWidgetLocation QLineEditPrivate::findSideWidget(const QAction *a)
    #      const
    address = self.uglySide.call(
        'ritual_ZNK16QLineEditPrivate14findSideWidgetEPK7QAction',
        self._addressOf(a),
    )
    return QLineEditPrivate.SideWidgetLocation._cuteOwning(address)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @control.SET
  def _setControl(self, value: QWidgetLineControl) -> None:
    """
    Writes Qt's data member 'QWidgetLineControl * QLineEditPrivate::control'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    from . import QWidgetLineControl
    if not isinstance(value, (QWidgetLineControl, NoneType)):
      raise TypeException('control', value, QWidgetLineControl, NoneType)
    #  writes the data member QWidgetLineControl * QLineEditPrivate::control
    self.uglySide.call(
        'ritual_set_16QLineEditPrivate7control', self._addressOf(value),
    )

  @tripleClick.SET
  def _setTripleClick(self, value: QPoint) -> None:
    """
    Writes Qt's data member 'QPoint QLineEditPrivate::tripleClick'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    from ..QtCore import QPoint
    if not isinstance(value, QPoint):
      raise TypeException('tripleClick', value, QPoint)
    #  writes the data member QPoint QLineEditPrivate::tripleClick
    self.uglySide.call(
        'ritual_set_16QLineEditPrivate11tripleClick', self._valueOf(value),
    )

  @frame.SET
  def _setFrame(self, value: int) -> None:
    """
    Writes Qt's data member 'uint QLineEditPrivate::frame'. Anything but what
    the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('frame', value, int)
    #  writes the data member uint QLineEditPrivate::frame
    self.uglySide.call('ritual_set_16QLineEditPrivate5frame', value)

  @contextMenuEnabled.SET
  def _setContextMenuEnabled(self, value: int) -> None:
    """
    Writes Qt's data member 'uint QLineEditPrivate::contextMenuEnabled'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('contextMenuEnabled', value, int)
    #  writes the data member uint QLineEditPrivate::contextMenuEnabled
    self.uglySide.call(
        'ritual_set_16QLineEditPrivate18contextMenuEnabled', value,
    )

  @cursorVisible.SET
  def _setCursorVisible(self, value: int) -> None:
    """
    Writes Qt's data member 'uint QLineEditPrivate::cursorVisible'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('cursorVisible', value, int)
    #  writes the data member uint QLineEditPrivate::cursorVisible
    self.uglySide.call('ritual_set_16QLineEditPrivate13cursorVisible', value)

  @dragEnabled.SET
  def _setDragEnabled(self, value: int) -> None:
    """
    Writes Qt's data member 'uint QLineEditPrivate::dragEnabled'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('dragEnabled', value, int)
    #  writes the data member uint QLineEditPrivate::dragEnabled
    self.uglySide.call('ritual_set_16QLineEditPrivate11dragEnabled', value)

  @clickCausedFocus.SET
  def _setClickCausedFocus(self, value: int) -> None:
    """
    Writes Qt's data member 'uint QLineEditPrivate::clickCausedFocus'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('clickCausedFocus', value, int)
    #  writes the data member uint QLineEditPrivate::clickCausedFocus
    self.uglySide.call(
        'ritual_set_16QLineEditPrivate16clickCausedFocus', value,
    )

  @edited.SET
  def _setEdited(self, value: int) -> None:
    """
    Writes Qt's data member 'uint QLineEditPrivate::edited'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('edited', value, int)
    #  writes the data member uint QLineEditPrivate::edited
    self.uglySide.call('ritual_set_16QLineEditPrivate6edited', value)

  @hscroll.SET
  def _setHscroll(self, value: int) -> None:
    """
    Writes Qt's data member 'int QLineEditPrivate::hscroll'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('hscroll', value, int)
    #  writes the data member int QLineEditPrivate::hscroll
    self.uglySide.call('ritual_set_16QLineEditPrivate7hscroll', value)

  @vscroll.SET
  def _setVscroll(self, value: int) -> None:
    """
    Writes Qt's data member 'int QLineEditPrivate::vscroll'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('vscroll', value, int)
    #  writes the data member int QLineEditPrivate::vscroll
    self.uglySide.call('ritual_set_16QLineEditPrivate7vscroll', value)

  @alignment.SET
  def _setAlignment(self, value: int) -> None:
    """
    Writes Qt's data member 'uint QLineEditPrivate::alignment'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('alignment', value, int)
    #  writes the data member uint QLineEditPrivate::alignment
    self.uglySide.call('ritual_set_16QLineEditPrivate9alignment', value)

  @mousePressPos.SET
  def _setMousePressPos(self, value: QPoint) -> None:
    """
    Writes Qt's data member 'QPoint QLineEditPrivate::mousePressPos'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    from ..QtCore import QPoint
    if not isinstance(value, QPoint):
      raise TypeException('mousePressPos', value, QPoint)
    #  writes the data member QPoint QLineEditPrivate::mousePressPos
    self.uglySide.call(
        'ritual_set_16QLineEditPrivate13mousePressPos', self._valueOf(value),
    )

  @textMargins.SET
  def _setTextMargins(self, value: QMargins) -> None:
    """
    Writes Qt's data member 'QMargins QLineEditPrivate::textMargins'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    from ..QtCore import QMargins
    if not isinstance(value, QMargins):
      raise TypeException('textMargins', value, QMargins)
    #  writes the data member QMargins QLineEditPrivate::textMargins
    self.uglySide.call(
        'ritual_set_16QLineEditPrivate11textMargins',
        self._valueOf(value, 'QMargins'),
    )

  @placeholderText.SET
  def _setPlaceholderText(self, value: str) -> None:
    """
    Writes Qt's data member 'QString QLineEditPrivate::placeholderText'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, str):
      raise TypeException('placeholderText', value, str)
    #  writes the data member QString QLineEditPrivate::placeholderText
    self.uglySide.call(
        'ritual_set_16QLineEditPrivate15placeholderText', value,
    )

  @lastTextSize.SET
  def _setLastTextSize(self, value: int) -> None:
    """
    Writes Qt's data member 'int QLineEditPrivate::lastTextSize'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('lastTextSize', value, int)
    #  writes the data member int QLineEditPrivate::lastTextSize
    self.uglySide.call('ritual_set_16QLineEditPrivate12lastTextSize', value)

  @mouseYThreshold.SET
  def _setMouseYThreshold(self, value: int) -> None:
    """
    Writes Qt's data member 'int QLineEditPrivate::mouseYThreshold'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('mouseYThreshold', value, int)
    #  writes the data member int QLineEditPrivate::mouseYThreshold
    self.uglySide.call(
        'ritual_set_16QLineEditPrivate15mouseYThreshold', value,
    )

  @overload(str)
  def setText(self, text: str) -> None:
    """
    Calls Qt's 'void QLineEditPrivate::setText(const QString &text)'.

    Qt's own words: https://doc.qt.io/qt-6/qlineeditprivate.html#setText

    Parameters
    ----------

    text : str
      Passed on as it is: a QString is made of it for the call.
    """
    #  void QLineEditPrivate::setText(const QString &text)
    self.uglySide.call(
        'ritual_ZN16QLineEditPrivate7setTextERK7QString', text,
    )

  @overload(bool)
  def setClearButtonEnabled(self, enabled: bool) -> None:
    """
    Calls Qt's 'void QLineEditPrivate::setClearButtonEnabled(bool enabled)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qlineeditprivate.html#setClearButtonEnabled

    Parameters
    ----------

    enabled : bool
      Passed on as it is.
    """
    #  void QLineEditPrivate::setClearButtonEnabled(bool enabled)
    self.uglySide.call(
        'ritual_ZN16QLineEditPrivate21setClearButtonEnabledEb', enabled,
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
    Notes what was given, for Qt's 'QLineEditPrivate::QLineEditPrivate()',
    which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qlineeditprivate.html#QLineEditPrivate
    """
    #  QLineEditPrivate::QLineEditPrivate()
    self._noteCreation(QLineEditPrivate, lambda: Rituals.callFrom(
        'QtWidgets', 'ritual_ZN16QLineEditPrivateC1Ev',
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

  def q_func(self) -> Optional[QLineEdit]:
    """
    Calls Qt's 'QLineEdit *QLineEditPrivate::q_func()'.

    Qt's own words: https://doc.qt.io/qt-6/qlineeditprivate.html#q_func

    Returns
    -------

    Optional[QLineEdit]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QLineEdit *QLineEditPrivate::q_func()
    address = self.uglySide.call('ritual_ZN16QLineEditPrivate6q_funcEv')
    from . import QLineEdit
    return QLineEdit._cuteAt(address)

  def initMouseYThreshold(self) -> None:
    """
    Calls Qt's 'void QLineEditPrivate::initMouseYThreshold()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qlineeditprivate.html#initMouseYThreshold
    """
    #  void QLineEditPrivate::initMouseYThreshold()
    self.uglySide.call('ritual_ZN16QLineEditPrivate19initMouseYThresholdEv')

  @overload(bool)
  def updatePasswordEchoEditing(self, editing: bool) -> None:
    """
    Calls Qt's 'void QLineEditPrivate::updatePasswordEchoEditing(bool a0)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qlineeditprivate.html#updatePasswordEchoEditing

    Parameters
    ----------

    editing : bool
      Passed on as it is.
    """
    #  void QLineEditPrivate::updatePasswordEchoEditing(bool a0)
    self.uglySide.call(
        'ritual_ZN16QLineEditPrivate25updatePasswordEchoEditingEb', editing,
    )

  def resetInputMethod(self) -> None:
    """
    Calls Qt's 'void QLineEditPrivate::resetInputMethod()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qlineeditprivate.html#resetInputMethod
    """
    #  void QLineEditPrivate::resetInputMethod()
    self.uglySide.call('ritual_ZN16QLineEditPrivate16resetInputMethodEv')

  def handleWindowActivate(self) -> None:
    """
    Calls Qt's 'void QLineEditPrivate::handleWindowActivate()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qlineeditprivate.html#handleWindowActivate
    """
    #  void QLineEditPrivate::handleWindowActivate()
    self.uglySide.call('ritual_ZN16QLineEditPrivate20handleWindowActivateEv')

  @overload(str)
  def textEdited(self, text: str) -> None:
    """
    Calls Qt's 'void QLineEditPrivate::textEdited(const QString &a0)'.

    Qt's own words: https://doc.qt.io/qt-6/qlineeditprivate.html#textEdited

    Parameters
    ----------

    text : str
      Passed on as it is: a QString is made of it for the call.
    """
    #  void QLineEditPrivate::textEdited(const QString &a0)
    self.uglySide.call(
        'ritual_ZN16QLineEditPrivate10textEditedERK7QString', text,
    )

  @overload(int, int)
  def cursorPositionChanged(self, from_: int, to: int) -> None:
    """
    Calls Qt's 'void QLineEditPrivate::cursorPositionChanged(int a0, int
    a1)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qlineeditprivate.html#cursorPositionChanged

    Parameters
    ----------

    from_ : int
      Passed on as it is.

    to : int
      Passed on as it is.
    """
    #  void QLineEditPrivate::cursorPositionChanged(int a0, int a1)
    self.uglySide.call(
        'ritual_ZN16QLineEditPrivate21cursorPositionChangedEii', from_, to,
    )

  def connectCompleter(self) -> None:
    """
    Calls Qt's 'void QLineEditPrivate::connectCompleter()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qlineeditprivate.html#connectCompleter
    """
    #  void QLineEditPrivate::connectCompleter()
    self.uglySide.call('ritual_ZN16QLineEditPrivate16connectCompleterEv')

  def disconnectCompleter(self) -> None:
    """
    Calls Qt's 'void QLineEditPrivate::disconnectCompleter()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qlineeditprivate.html#disconnectCompleter
    """
    #  void QLineEditPrivate::disconnectCompleter()
    self.uglySide.call('ritual_ZN16QLineEditPrivate19disconnectCompleterEv')

  @overload(str)
  def completionHighlighted(self, newText: str) -> None:
    """
    Calls Qt's 'void QLineEditPrivate::completionHighlighted(const QString
    &a0)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qlineeditprivate.html#completionHighlighted

    Parameters
    ----------

    newText : str
      Passed on as it is: a QString is made of it for the call.
    """
    #  void QLineEditPrivate::completionHighlighted(const QString &a0)
    self.uglySide.call(
        'ritual_ZN16QLineEditPrivate21completionHighlightedERK7QString',
        newText,
    )

  def drag(self) -> None:
    """
    Calls Qt's 'void QLineEditPrivate::drag()'.

    Qt's own words: https://doc.qt.io/qt-6/qlineeditprivate.html#drag
    """
    #  void QLineEditPrivate::drag()
    self.uglySide.call('ritual_ZN16QLineEditPrivate4dragEv')

  @overload(str)
  def textChanged(self, text: str) -> None:
    """
    Calls Qt's 'void QLineEditPrivate::textChanged(const QString &a0)'.

    Qt's own words: https://doc.qt.io/qt-6/qlineeditprivate.html#textChanged

    Parameters
    ----------

    text : str
      Passed on as it is: a QString is made of it for the call.
    """
    #  void QLineEditPrivate::textChanged(const QString &a0)
    self.uglySide.call(
        'ritual_ZN16QLineEditPrivate11textChangedERK7QString', text,
    )

  def clearButtonClicked(self) -> None:
    """
    Calls Qt's 'void QLineEditPrivate::clearButtonClicked()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qlineeditprivate.html#clearButtonClicked
    """
    #  void QLineEditPrivate::clearButtonClicked()
    self.uglySide.call('ritual_ZN16QLineEditPrivate18clearButtonClickedEv')

  def controlEditingFinished(self) -> None:
    """
    Calls Qt's 'void QLineEditPrivate::controlEditingFinished()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qlineeditprivate.html#controlEditingFinished
    """
    #  void QLineEditPrivate::controlEditingFinished()
    self.uglySide.call(
        'ritual_ZN16QLineEditPrivate22controlEditingFinishedEv',
    )

  @overload(QAction)
  @overload(NoneType)
  def removeAction(self, action: Optional[QAction]) -> None:
    """
    Calls Qt's 'void QLineEditPrivate::removeAction(QAction *action)'.

    Qt's own words: https://doc.qt.io/qt-6/qlineeditprivate.html#removeAction

    Parameters
    ----------

    action : Optional[QAction]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QLineEditPrivate::removeAction(QAction *action)
    self.uglySide.call(
        'ritual_ZN16QLineEditPrivate12removeActionEP7QAction',
        self._addressOf(action),
    )

  def positionSideWidgets(self) -> None:
    """
    Calls Qt's 'void QLineEditPrivate::positionSideWidgets()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qlineeditprivate.html#positionSideWidgets
    """
    #  void QLineEditPrivate::positionSideWidgets()
    self.uglySide.call('ritual_ZN16QLineEditPrivate19positionSideWidgetsEv')

  @staticmethod
  def addAction(*__, **_) -> Never:
    """
    Qt's 'QWidget *QLineEditPrivate::addAction(QAction *newAction, QAction
    *before, QLineEdit::ActionPosition a2, int flags)': leans on 'vtable for
    QLineEditIconButton', which Qt's source does not mark for use from
    outside Qt and has no code for that could be taken.
    """
    raise NotImplementedError(
        "'QLineEditPrivate.addAction' has no cute function yet. Qt's "
        "'QWidget *QLineEditPrivate::addAction(QAction *newAction, QAction "
        "*before, QLineEdit::ActionPosition a2, int flags)': leans on "
        "'vtable for QLineEditIconButton', which Qt's source does not mark "
        "for use from outside Qt and has no code for that could be taken.")

  @staticmethod
  def adjustedContentsRect(*__, **_) -> Never:
    """
    Qt's 'QRect QLineEditPrivate::adjustedContentsRect() const': leans on
    'QLineEditIconButton::staticMetaObject', which Qt's source does not mark
    for use from outside Qt and has no code for that could be taken.
    """
    raise NotImplementedError(
        "'QLineEditPrivate.adjustedContentsRect' has no cute function yet. "
        "Qt's 'QRect QLineEditPrivate::adjustedContentsRect() const': leans "
        "on 'QLineEditIconButton::staticMetaObject', which Qt's source does "
        "not mark for use from outside Qt and has no code for that could be "
        "taken.")

  @staticmethod
  def adjustedControlRect(*__, **_) -> Never:
    """
    Qt's 'QRect QLineEditPrivate::adjustedControlRect(const QRect &a0)
    const': leans on 'QLineEditPrivate::horizontalMargin', which Qt's source
    does not mark for use from outside Qt and has no code for that could be
    taken.
    """
    raise NotImplementedError(
        "'QLineEditPrivate.adjustedControlRect' has no cute function yet. "
        "Qt's 'QRect QLineEditPrivate::adjustedControlRect(const QRect &a0) "
        "const': leans on 'QLineEditPrivate::horizontalMargin', which Qt's "
        "source does not mark for use from outside Qt and has no code for "
        "that could be taken.")

  @staticmethod
  def cursorRect(*__, **_) -> Never:
    """
    Qt's 'QRect QLineEditPrivate::cursorRect() const': leans on
    'QLineEditPrivate::horizontalMargin', which Qt's source does not mark for
    use from outside Qt and has no code for that could be taken.
    """
    raise NotImplementedError(
        "'QLineEditPrivate.cursorRect' has no cute function yet. Qt's "
        "'QRect QLineEditPrivate::cursorRect() const': leans on "
        "'QLineEditPrivate::horizontalMargin', which Qt's source does not "
        "mark for use from outside Qt and has no code for that could be "
        "taken.")

  @staticmethod
  def effectiveTextMargins(*__, **_) -> Never:
    """
    Qt's 'QMargins QLineEditPrivate::effectiveTextMargins() const': leans on
    'QLineEditIconButton::staticMetaObject', which Qt's source does not mark
    for use from outside Qt and has no code for that could be taken.
    """
    raise NotImplementedError(
        "'QLineEditPrivate.effectiveTextMargins' has no cute function yet. "
        "Qt's 'QMargins QLineEditPrivate::effectiveTextMargins() const': "
        "leans on 'QLineEditIconButton::staticMetaObject', which Qt's "
        "source does not mark for use from outside Qt and has no code for "
        "that could be taken.")

  @staticmethod
  def inSelection(*__, **_) -> Never:
    """
    Qt's 'bool QLineEditPrivate::inSelection(int x) const': leans on
    'QLineEditPrivate::horizontalMargin', which Qt's source does not mark for
    use from outside Qt and has no code for that could be taken.
    """
    raise NotImplementedError(
        "'QLineEditPrivate.inSelection' has no cute function yet. Qt's "
        "'bool QLineEditPrivate::inSelection(int x) const': leans on "
        "'QLineEditPrivate::horizontalMargin', which Qt's source does not "
        "mark for use from outside Qt and has no code for that could be "
        "taken.")

  @staticmethod
  def leftSideWidgetList(*__, **_) -> Never:
    """
    Qt's 'const SideWidgetEntryList &QLineEditPrivate::leftSideWidgetList()
    const': gives 'std::vector<QLineEditPrivate::SideWidgetEntry>', which has
    no cute class yet.
    """
    raise NotImplementedError(
        "'QLineEditPrivate.leftSideWidgetList' has no cute function yet. "
        "Qt's 'const SideWidgetEntryList "
        "&QLineEditPrivate::leftSideWidgetList() const': gives "
        "'std::vector<QLineEditPrivate::SideWidgetEntry>', which has no "
        "cute class yet.")

  @staticmethod
  def rightSideWidgetList(*__, **_) -> Never:
    """
    Qt's 'const SideWidgetEntryList &QLineEditPrivate::rightSideWidgetList()
    const': gives 'std::vector<QLineEditPrivate::SideWidgetEntry>', which has
    no cute class yet.
    """
    raise NotImplementedError(
        "'QLineEditPrivate.rightSideWidgetList' has no cute function yet. "
        "Qt's 'const SideWidgetEntryList "
        "&QLineEditPrivate::rightSideWidgetList() const': gives "
        "'std::vector<QLineEditPrivate::SideWidgetEntry>', which has no "
        "cute class yet.")

  @staticmethod
  def selectionChanged(*__, **_) -> Never:
    """
    Qt's 'void QLineEditPrivate::selectionChanged()': leans on
    'QLineEditPrivate::horizontalMargin', which Qt's source does not mark for
    use from outside Qt and has no code for that could be taken.
    """
    raise NotImplementedError(
        "'QLineEditPrivate.selectionChanged' has no cute function yet. Qt's "
        "'void QLineEditPrivate::selectionChanged()': leans on "
        "'QLineEditPrivate::horizontalMargin', which Qt's source does not "
        "mark for use from outside Qt and has no code for that could be "
        "taken.")

  @staticmethod
  def sendMouseEventToInputContext(*__, **_) -> Never:
    """
    Qt's 'bool QLineEditPrivate::sendMouseEventToInputContext(QMouseEvent
    *e)': leans on 'QLineEditPrivate::horizontalMargin', which Qt's source
    does not mark for use from outside Qt and has no code for that could be
    taken.
    """
    raise NotImplementedError(
        "'QLineEditPrivate.sendMouseEventToInputContext' has no cute "
        "function yet. Qt's 'bool "
        "QLineEditPrivate::sendMouseEventToInputContext(QMouseEvent *e)': "
        "leans on 'QLineEditPrivate::horizontalMargin', which Qt's source "
        "does not mark for use from outside Qt and has no code for that "
        "could be taken.")

  @staticmethod
  def setCursorVisible(*__, **_) -> Never:
    """
    Qt's 'void QLineEditPrivate::setCursorVisible(bool visible)': leans on
    'QLineEditPrivate::horizontalMargin', which Qt's source does not mark for
    use from outside Qt and has no code for that could be taken.
    """
    raise NotImplementedError(
        "'QLineEditPrivate.setCursorVisible' has no cute function yet. Qt's "
        "'void QLineEditPrivate::setCursorVisible(bool visible)': leans on "
        "'QLineEditPrivate::horizontalMargin', which Qt's source does not "
        "mark for use from outside Qt and has no code for that could be "
        "taken.")

  @staticmethod
  def updateNeeded(*__, **_) -> Never:
    """
    Qt's 'void QLineEditPrivate::updateNeeded(const QRect &a0)': leans on
    'QLineEditPrivate::horizontalMargin', which Qt's source does not mark for
    use from outside Qt and has no code for that could be taken.
    """
    raise NotImplementedError(
        "'QLineEditPrivate.updateNeeded' has no cute function yet. Qt's "
        "'void QLineEditPrivate::updateNeeded(const QRect &a0)': leans on "
        "'QLineEditPrivate::horizontalMargin', which Qt's source does not "
        "mark for use from outside Qt and has no code for that could be "
        "taken.")

  @staticmethod
  def xToPos(*__, **_) -> Never:
    """
    Qt's 'int QLineEditPrivate::xToPos(int x, QTextLine::CursorPosition a1)
    const': leans on 'QLineEditPrivate::horizontalMargin', which Qt's source
    does not mark for use from outside Qt and has no code for that could be
    taken.
    """
    raise NotImplementedError(
        "'QLineEditPrivate.xToPos' has no cute function yet. Qt's 'int "
        "QLineEditPrivate::xToPos(int x, QTextLine::CursorPosition a1) "
        "const': leans on 'QLineEditPrivate::horizontalMargin', which Qt's "
        "source does not mark for use from outside Qt and has no code for "
        "that could be taken.")
