"""
QUndoStackPrivate binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtGui/6.12.0/QtGui/private/qundostack_p.h, Qt 6.12.0. Changes made here
#  are lost.
#
#  Qt means QUndoStackPrivate to be private: it declares the class in a
#  header it calls private. cutienator does not care. Qt hands objects of the
#  class out all the same, and a class we are handed is a class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.waitaminute import TypeException

from ..cute import CuteMixin, MetaCute, WAIT
from ..occult import Rituals
from ..QtCore import QList, QObjectPrivate

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Optional

  from . import QAction, QUndoStack
else:
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  QAction = WAIT['QAction']

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class QUndoStackPrivate(QObjectPrivate):
  """
  The cute side of Qt's QUndoStackPrivate: a plain Python object standing in
  front of one C++ QUndoStackPrivate.

  It is built on the cute 'QObjectPrivate', as Qt's QUndoStackPrivate is
  built on Qt's QObjectPrivate, and has everything that class has.

  What exists
  -----------

  Every function of Qt's QUndoStackPrivate that has a ritual and that Python
  can call so far, 4 names in all: 'q_func', 'setIndex', 'checkUndoLimit',
  'setPrefixedText'. It can be made from Python, in 1 way; see '__init__'.
  The data members of Qt's QUndoStackPrivate that Python can read are
  attributes, 8 in all: 'command_list', 'macro_stack', 'index',
  'clean_index', 'group', 'undo_limit', 'undoActionState', 'redoActionState';
  see the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'const QUndoStack *QUndoStackPrivate::q_func() const': takes in
    Python what 'QUndoStack *QUndoStackPrivate::q_func()' takes.

  What to expect
  --------------

  - The C++ QUndoStackPrivate is created at the first use, not by
    'QUndoStackPrivate(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++ QUndoStackPrivate.
  """

  #  The classes Qt writes inside QUndoStackPrivate, each a class in here as
  #  in C++.

  class ActionState(CuteMixin, metaclass=MetaCute):
    """
    The cute side of Qt's QUndoStackPrivate::ActionState: a plain Python
    object standing in front of one C++ QUndoStackPrivate::ActionState.

    C++ hands a QUndoStackPrivate::ActionState around as a copy, so every C++
    QUndoStackPrivate::ActionState behind a cute one is Python's own: it is
    removed, by the ritual named in '__delete_ritual__', when the cute object
    goes.

    What exists
    -----------

    Every function of Qt's QUndoStackPrivate::ActionState that has a ritual
    and that Python can call so far, 2 names in all: '__eq__', '__ne__'. It
    can be made from Python, in 2 ways; see '__init__'. The data members of
    Qt's QUndoStackPrivate::ActionState that Python can read are attributes,
    2 in all: 'enabled', 'text'; see the section 'NAMESPACE'.

    What has a ritual and is left out, and why
    ------------------------------------------

    - Qt's 'QUndoStackPrivate::ActionState::~ActionState()': the destructor:
      Python removes its C++ QUndoStackPrivate::ActionState by it, and has no
      other use for it.

    What to expect
    --------------

    - The C++ QUndoStackPrivate::ActionState is created at the first use, not
      by 'QUndoStackPrivate::ActionState(...)'.
    - A wrong argument is refused in Python, with 'DispatchException', and
      never reaches C++.
    - None is taken wherever Qt takes an object by its address, or text as C
      has it, and is passed on as nothing. Whether Qt can do with nothing
      there is as in C++.
    - A function giving a QUndoStackPrivate::ActionState back gives a copy
      the ritual made for Python, in a new cute
      QUndoStackPrivate::ActionState.
    """

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    #  Class Variables
    #  The class of Qt this class stands for.
    __qt_class__ = 'QUndoStackPrivate::ActionState'

    #  Qt's '~QUndoStackPrivate::ActionState()'. Naming it makes this a value
    #  class: Python owns every C++ QUndoStackPrivate::ActionState behind a
    #  cute one, and removes it by this ritual.
    __delete_ritual__ = 'ritual_ZN17QUndoStackPrivate11ActionStateD1Ev'

    #  Fallback Variables

    #  Private Variables

    #  Public Variables
    #  The data members of Qt's QUndoStackPrivate::ActionState, each read and
    #  written by rituals of its own. A member that is a value of a class is
    #  read in place: what reading it gives stands for the member itself, so
    #  a change made through it changes this object, as in C++. One that
    #  cannot be changed has no function writing it, and writing it is
    #  refused.
    enabled = Field()
    text = Field()

    #  Virtual Variables

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @enabled.GET
    def _getEnabled(self) -> bool:
      """
      Reads Qt's data member 'bool QUndoStackPrivate::ActionState::enabled'.
      """
      #  reads the data member bool QUndoStackPrivate::ActionState::enabled
      return self.uglySide.call(
          'ritual_get_17QUndoStackPrivate11ActionState7enabled',
      )

    @text.GET
    def _getText(self) -> str:
      """
      Reads Qt's data member 'QString QUndoStackPrivate::ActionState::text'.
      """
      #  reads the data member QString QUndoStackPrivate::ActionState::text
      return self.uglySide.call(
          'ritual_get_17QUndoStackPrivate11ActionState4text',
      )

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @enabled.SET
    def _setEnabled(self, value: bool) -> None:
      """
      Writes Qt's data member 'bool QUndoStackPrivate::ActionState::enabled'.
      Anything but what the member holds is refused with 'TypeException'.
      """
      if not isinstance(value, bool):
        raise TypeException('enabled', value, bool)
      #  writes the data member bool QUndoStackPrivate::ActionState::enabled
      self.uglySide.call(
          'ritual_set_17QUndoStackPrivate11ActionState7enabled', value,
      )

    @text.SET
    def _setText(self, value: str) -> None:
      """
      Writes Qt's data member 'QString QUndoStackPrivate::ActionState::text'.
      Anything but what the member holds is refused with 'TypeException'.
      """
      if not isinstance(value, str):
        raise TypeException('text', value, str)
      #  writes the data member QString QUndoStackPrivate::ActionState::text
      self.uglySide.call(
          'ritual_set_17QUndoStackPrivate11ActionState4text', value,
      )

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    def __copy__(self) -> ActionState:
      """
      Gives a new QUndoStackPrivate::ActionState made by Qt's copy
      constructor: a C++ QUndoStackPrivate::ActionState of its own, which
      Python owns, holding what this one holds.
      """
      return QUndoStackPrivate.ActionState(self)

    def __deepcopy__(self, memo: dict) -> ActionState:
      """As '__copy__': C++ copies a QUndoStackPrivate::ActionState whole."""
      return QUndoStackPrivate.ActionState(self)

    @overload(THIS)
    def __eq__(self, rhs: QUndoStackPrivate.ActionState) -> bool:
      """
      Calls Qt's 'bool operator==(const ActionState &lhs, const ActionState
      &rhs)'.

      Qt's own words:
      https://doc.qt.io/qt-6/qundostackprivate-actionstate.html#operator==

      Parameters
      ----------

      rhs : QUndoStackPrivate.ActionState
        Passed on as a value: Qt reads the C++
        QUndoStackPrivate::ActionState, which stays Python's own.
      """
      #  bool operator==(const ActionState &lhs, const ActionState &rhs)
      return Rituals.callFrom(
          'QtGui', 'ritual_ZeqRKN17QUndoStackPrivate11ActionStateES2_',
          CuteMixin._valueOf(self), CuteMixin._valueOf(rhs),
      )

    @overload.fallback
    def __eq__(self, *args: object) -> object:
      """
      Tells Python that no function of this name takes what it was
      handed, with Python's own word for it. Python then asks the
      other side of the operator.
      """
      return NotImplemented

    @overload(THIS)
    def __ne__(self, rhs: QUndoStackPrivate.ActionState) -> bool:
      """
      Calls Qt's 'bool operator!=(const ActionState &lhs, const ActionState
      &rhs)'.

      Qt's own words:
      https://doc.qt.io/qt-6/qundostackprivate-actionstate.html#operator!=

      Parameters
      ----------

      rhs : QUndoStackPrivate.ActionState
        Passed on as a value: Qt reads the C++
        QUndoStackPrivate::ActionState, which stays Python's own.
      """
      #  bool operator!=(const ActionState &lhs, const ActionState &rhs)
      return Rituals.callFrom(
          'QtGui', 'ritual_ZneRKN17QUndoStackPrivate11ActionStateES2_',
          CuteMixin._valueOf(self), CuteMixin._valueOf(rhs),
      )

    @overload.fallback
    def __ne__(self, *args: object) -> object:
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
      Notes what was given, for Qt's
      'QUndoStackPrivate::ActionState::ActionState()', which is called at the
      first use.

      Qt's own words:
      https://doc.qt.io/qt-6/qundostackprivate-actionstate.html#ActionState
      """
      #  QUndoStackPrivate::ActionState::ActionState()
      self._noteCreation(
          QUndoStackPrivate.ActionState, lambda: Rituals.callFrom(
              'QtGui', 'ritual_ZN17QUndoStackPrivate11ActionStateC1Ev',
          ))

    @overload(THIS)
    def __init__(self, other: QUndoStackPrivate.ActionState) -> None:
      """
      Notes what was given, for Qt's
      'QUndoStackPrivate::ActionState::ActionState(const
      QUndoStackPrivate::ActionState &other)', which is called at the first
      use.

      Qt's own words:
      https://doc.qt.io/qt-6/qundostackprivate-actionstate.html#ActionState

      Parameters
      ----------

      other : QUndoStackPrivate.ActionState
        Passed on as a value: Qt reads the C++
        QUndoStackPrivate::ActionState, which stays Python's own.
      """
      #  QUndoStackPrivate::ActionState::ActionState(const
      #      QUndoStackPrivate::ActionState &other)
      self._noteCreation(
          QUndoStackPrivate.ActionState, lambda: Rituals.callFrom(
              'QtGui', 'ritual_ZN17QUndoStackPrivate11ActionStateC1ERKS0_',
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
  @overload(QAction, str, str, str)
  @overload(NoneType, str, str, str)
  def setPrefixedText(
      action: Optional[QAction],
      prefix: str,
      defaultText: str,
      text: str,
  ) -> None:
    """
    Calls Qt's 'void QUndoStackPrivate::setPrefixedText(QAction *action,
    const QString &prefix, const QString &defaultText, const QString &text)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qundostackprivate.html#setPrefixedText

    Parameters
    ----------

    action : Optional[QAction]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    prefix : str
      Passed on as it is: a QString is made of it for the call.

    defaultText : str
      Passed on as it is: a QString is made of it for the call.

    text : str
      Passed on as it is: a QString is made of it for the call.
    """
    #  void QUndoStackPrivate::setPrefixedText(QAction *action, const QString
    #      &prefix, const QString &defaultText, const QString &text)
    Rituals.callFrom(
        'QtGui',
        'ritual_ZN17QUndoStackPrivate15setPrefixedTextEP7QActionRK7QStringS'
        '4_S4_',
        CuteMixin._addressOf(action), prefix, defaultText, text,
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QUndoStackPrivate'

  #  A C++ QUndoStackPrivate Python makes is of a Cute++ class, in which
  #  Python can take functions over. This ritual hands one over; see
  #  'CuteMixin._takeOver'.
  __take_ritual__ = 'ritual_take_QUndoStackPrivate'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QUndoStackPrivate, each read and written by
  #  rituals of its own. A member that is a value of a class is read in
  #  place: what reading it gives stands for the member itself, so a change
  #  made through it changes this object, as in C++. One that cannot be
  #  changed has no function writing it, and writing it is refused.
  command_list = Field()
  macro_stack = Field()
  index = Field()
  clean_index = Field()
  group = Field()
  undo_limit = Field()
  undoActionState = Field()
  redoActionState = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @command_list.GET
  def _getCommand_list(self) -> QList[QUndoCommand]:
    """
    Reads Qt's data member 'QList<QUndoCommand *>
    QUndoStackPrivate::command_list' in place: what it gives stands for the
    member itself, and a change made through it changes this
    QUndoStackPrivate. It keeps this object alive while it is held.
    """
    #  reads the data member QList<QUndoCommand *>
    #      QUndoStackPrivate::command_list
    address = self.uglySide.call(
        'ritual_get_17QUndoStackPrivate12command_list',
    )
    from . import QUndoCommand
    return QList[QUndoCommand]._cuteInside(address, self)

  @macro_stack.GET
  def _getMacro_stack(self) -> QList[QUndoCommand]:
    """
    Reads Qt's data member 'QList<QUndoCommand *>
    QUndoStackPrivate::macro_stack' in place: what it gives stands for the
    member itself, and a change made through it changes this
    QUndoStackPrivate. It keeps this object alive while it is held.
    """
    #  reads the data member QList<QUndoCommand *>
    #      QUndoStackPrivate::macro_stack
    address = self.uglySide.call(
        'ritual_get_17QUndoStackPrivate11macro_stack',
    )
    from . import QUndoCommand
    return QList[QUndoCommand]._cuteInside(address, self)

  @index.GET
  def _getIndex(self) -> int:
    """
    Reads Qt's data member 'int QUndoStackPrivate::index'.
    """
    #  reads the data member int QUndoStackPrivate::index
    return self.uglySide.call('ritual_get_17QUndoStackPrivate5index')

  @clean_index.GET
  def _getClean_index(self) -> int:
    """
    Reads Qt's data member 'int QUndoStackPrivate::clean_index'.
    """
    #  reads the data member int QUndoStackPrivate::clean_index
    return self.uglySide.call('ritual_get_17QUndoStackPrivate11clean_index')

  @group.GET
  def _getGroup(self) -> Optional[QUndoGroup]:
    """
    Reads Qt's data member 'QUndoGroup * QUndoStackPrivate::group'.
    """
    #  reads the data member QUndoGroup * QUndoStackPrivate::group
    address = self.uglySide.call('ritual_get_17QUndoStackPrivate5group')
    from . import QUndoGroup
    return QUndoGroup._cuteAt(address)

  @undo_limit.GET
  def _getUndo_limit(self) -> int:
    """
    Reads Qt's data member 'int QUndoStackPrivate::undo_limit'.
    """
    #  reads the data member int QUndoStackPrivate::undo_limit
    return self.uglySide.call('ritual_get_17QUndoStackPrivate10undo_limit')

  @undoActionState.GET
  def _getUndoActionState(self) -> ActionState:
    """
    Reads Qt's data member 'QUndoStackPrivate::ActionState
    QUndoStackPrivate::undoActionState' in place: what it gives stands for
    the member itself, and a change made through it changes this
    QUndoStackPrivate. It keeps this object alive while it is held.
    """
    #  reads the data member ActionState QUndoStackPrivate::undoActionState
    address = self.uglySide.call(
        'ritual_get_17QUndoStackPrivate15undoActionState',
    )
    return QUndoStackPrivate.ActionState._cuteInside(address, self)

  @redoActionState.GET
  def _getRedoActionState(self) -> ActionState:
    """
    Reads Qt's data member 'QUndoStackPrivate::ActionState
    QUndoStackPrivate::redoActionState' in place: what it gives stands for
    the member itself, and a change made through it changes this
    QUndoStackPrivate. It keeps this object alive while it is held.
    """
    #  reads the data member ActionState QUndoStackPrivate::redoActionState
    address = self.uglySide.call(
        'ritual_get_17QUndoStackPrivate15redoActionState',
    )
    return QUndoStackPrivate.ActionState._cuteInside(address, self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @command_list.SET
  def _setCommand_list(self, value: QList[QUndoCommand]) -> None:
    """
    Writes Qt's data member 'QList<QUndoCommand *>
    QUndoStackPrivate::command_list'. Anything but what the member holds is
    refused with 'TypeException'.
    """
    from . import QUndoCommand
    if isinstance(value, (list, tuple)):
      value = QList[QUndoCommand](value)
    if not isinstance(value, QList[QUndoCommand]):
      raise TypeException('command_list', value, QList[QUndoCommand])
    #  writes the data member QList<QUndoCommand *>
    #      QUndoStackPrivate::command_list
    self.uglySide.call(
        'ritual_set_17QUndoStackPrivate12command_list', self._valueOf(value),
    )

  @macro_stack.SET
  def _setMacro_stack(self, value: QList[QUndoCommand]) -> None:
    """
    Writes Qt's data member 'QList<QUndoCommand *>
    QUndoStackPrivate::macro_stack'. Anything but what the member holds is
    refused with 'TypeException'.
    """
    from . import QUndoCommand
    if isinstance(value, (list, tuple)):
      value = QList[QUndoCommand](value)
    if not isinstance(value, QList[QUndoCommand]):
      raise TypeException('macro_stack', value, QList[QUndoCommand])
    #  writes the data member QList<QUndoCommand *>
    #      QUndoStackPrivate::macro_stack
    self.uglySide.call(
        'ritual_set_17QUndoStackPrivate11macro_stack', self._valueOf(value),
    )

  @index.SET
  def _setIndex(self, value: int) -> None:
    """
    Writes Qt's data member 'int QUndoStackPrivate::index'. Anything but what
    the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('index', value, int)
    #  writes the data member int QUndoStackPrivate::index
    self.uglySide.call('ritual_set_17QUndoStackPrivate5index', value)

  @clean_index.SET
  def _setClean_index(self, value: int) -> None:
    """
    Writes Qt's data member 'int QUndoStackPrivate::clean_index'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('clean_index', value, int)
    #  writes the data member int QUndoStackPrivate::clean_index
    self.uglySide.call('ritual_set_17QUndoStackPrivate11clean_index', value)

  @group.SET
  def _setGroup(self, value: QUndoGroup) -> None:
    """
    Writes Qt's data member 'QUndoGroup * QUndoStackPrivate::group'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    from . import QUndoGroup
    if not isinstance(value, (QUndoGroup, NoneType)):
      raise TypeException('group', value, QUndoGroup, NoneType)
    #  writes the data member QUndoGroup * QUndoStackPrivate::group
    self.uglySide.call(
        'ritual_set_17QUndoStackPrivate5group', self._addressOf(value),
    )

  @undo_limit.SET
  def _setUndo_limit(self, value: int) -> None:
    """
    Writes Qt's data member 'int QUndoStackPrivate::undo_limit'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('undo_limit', value, int)
    #  writes the data member int QUndoStackPrivate::undo_limit
    self.uglySide.call('ritual_set_17QUndoStackPrivate10undo_limit', value)

  @undoActionState.SET
  def _setUndoActionState(self, value: ActionState) -> None:
    """
    Writes Qt's data member 'QUndoStackPrivate::ActionState
    QUndoStackPrivate::undoActionState'. Anything but what the member holds
    is refused with 'TypeException'.
    """
    if not isinstance(value, QUndoStackPrivate.ActionState):
      raise TypeException(
          'undoActionState', value, QUndoStackPrivate.ActionState)
    #  writes the data member ActionState QUndoStackPrivate::undoActionState
    self.uglySide.call(
        'ritual_set_17QUndoStackPrivate15undoActionState',
        self._valueOf(value),
    )

  @redoActionState.SET
  def _setRedoActionState(self, value: ActionState) -> None:
    """
    Writes Qt's data member 'QUndoStackPrivate::ActionState
    QUndoStackPrivate::redoActionState'. Anything but what the member holds
    is refused with 'TypeException'.
    """
    if not isinstance(value, QUndoStackPrivate.ActionState):
      raise TypeException(
          'redoActionState', value, QUndoStackPrivate.ActionState)
    #  writes the data member ActionState QUndoStackPrivate::redoActionState
    self.uglySide.call(
        'ritual_set_17QUndoStackPrivate15redoActionState',
        self._valueOf(value),
    )

  @overload(int, bool)
  def setIndex(self, idx: int, clean: bool) -> None:
    """
    Calls Qt's 'void QUndoStackPrivate::setIndex(int idx, bool clean)'.

    Qt's own words: https://doc.qt.io/qt-6/qundostackprivate.html#setIndex

    Parameters
    ----------

    idx : int
      Passed on as it is.

    clean : bool
      Passed on as it is.
    """
    #  void QUndoStackPrivate::setIndex(int idx, bool clean)
    self.uglySide.call(
        'ritual_ZN17QUndoStackPrivate8setIndexEib', idx, clean,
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
    Notes what was given, for Qt's 'QUndoStackPrivate::QUndoStackPrivate()',
    which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qundostackprivate.html#QUndoStackPrivate
    """
    #  QUndoStackPrivate::QUndoStackPrivate()
    self._noteCreation(QUndoStackPrivate, lambda: Rituals.callFrom(
        'QtGui', 'ritual_ZN17QUndoStackPrivateC1Ev',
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

  def q_func(self) -> Optional[QUndoStack]:
    """
    Calls Qt's 'QUndoStack *QUndoStackPrivate::q_func()'.

    Qt's own words: https://doc.qt.io/qt-6/qundostackprivate.html#q_func

    Returns
    -------

    Optional[QUndoStack]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QUndoStack *QUndoStackPrivate::q_func()
    address = self.uglySide.call('ritual_ZN17QUndoStackPrivate6q_funcEv')
    from . import QUndoStack
    return QUndoStack._cuteAt(address)

  def checkUndoLimit(self) -> bool:
    """
    Calls Qt's 'bool QUndoStackPrivate::checkUndoLimit()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qundostackprivate.html#checkUndoLimit
    """
    #  bool QUndoStackPrivate::checkUndoLimit()
    return self.uglySide.call(
        'ritual_ZN17QUndoStackPrivate14checkUndoLimitEv',
    )
