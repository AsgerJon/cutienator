"""
qdesigner_internal::MoveStackedWidgetCommand binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtDesigner/6.12.0/QtDesigner/private/qdesigner_command_p.h, Qt 6.12.0.
#  Changes made here are lost.
#
#  Qt means qdesigner_internal::MoveStackedWidgetCommand to be private: it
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
from . import qdesigner_internal

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Optional

  from ..QtWidgets import QStackedWidget, QWidget
  from . import QDesignerFormWindowInterface
else:
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  QDesignerFormWindowInterface = WAIT['QDesignerFormWindowInterface']
  QStackedWidget = WAIT['QStackedWidget']
  QWidget = WAIT['QWidget']

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class MoveStackedWidgetCommand(qdesigner_internal.StackedWidgetCommand):
  """
  The cute side of Qt's qdesigner_internal::MoveStackedWidgetCommand: a plain
  Python object standing in front of one C++
  qdesigner_internal::MoveStackedWidgetCommand.

  It is built on the cute 'qdesigner_internal::StackedWidgetCommand', as Qt's
  qdesigner_internal::MoveStackedWidgetCommand is built on Qt's
  qdesigner_internal::StackedWidgetCommand, and has everything that class
  has.

  What exists
  -----------

  Every function of Qt's qdesigner_internal::MoveStackedWidgetCommand that
  has a ritual and that Python can call so far, 3 names in all: 'init',
  'redo', 'undo'. It can be made from Python, in 1 way; see '__init__'. The
  data members of Qt's qdesigner_internal::MoveStackedWidgetCommand that
  Python can read are attributes, 2 in all: 'm_newIndex', 'm_oldIndex'; see
  the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's
    'qdesigner_internal::MoveStackedWidgetCommand::~MoveStackedWidgetCommand(
    )': the destructor: Python never removes a C++
    qdesigner_internal::MoveStackedWidgetCommand.

  What to expect
  --------------

  - The C++ qdesigner_internal::MoveStackedWidgetCommand is created at the
    first use, not by 'qdesigner_internal::MoveStackedWidgetCommand(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++
    qdesigner_internal::MoveStackedWidgetCommand.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'qdesigner_internal::MoveStackedWidgetCommand'

  #  A C++ qdesigner_internal::MoveStackedWidgetCommand Python makes is of a
  #  Cute++ class, in which Python can take functions over. This ritual hands
  #  one over; see 'CuteMixin._takeOver'.
  __take_ritual__ = 'ritual_take_qdesigner_internal_MoveStackedWidgetCommand'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's qdesigner_internal::MoveStackedWidgetCommand,
  #  each read and written by rituals of its own. A member that is a value of
  #  a class is read in place: what reading it gives stands for the member
  #  itself, so a change made through it changes this object, as in C++. One
  #  that cannot be changed has no function writing it, and writing it is
  #  refused.
  m_newIndex = Field()
  m_oldIndex = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_newIndex.GET
  def _getM_newIndex(self) -> int:
    """
    Reads Qt's data member 'int
    qdesigner_internal::MoveStackedWidgetCommand::m_newIndex'.
    """
    #  reads the data member int
    #      qdesigner_internal::MoveStackedWidgetCommand::m_newIndex
    return self.uglySide.call(
        'ritual_get_18qdesigner_internal24MoveStackedWidgetCommand10m_newIn'
        'dex',
    )

  @m_oldIndex.GET
  def _getM_oldIndex(self) -> int:
    """
    Reads Qt's data member 'int
    qdesigner_internal::MoveStackedWidgetCommand::m_oldIndex'.
    """
    #  reads the data member int
    #      qdesigner_internal::MoveStackedWidgetCommand::m_oldIndex
    return self.uglySide.call(
        'ritual_get_18qdesigner_internal24MoveStackedWidgetCommand10m_oldIn'
        'dex',
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_newIndex.SET
  def _setM_newIndex(self, value: int) -> None:
    """
    Writes Qt's data member 'int
    qdesigner_internal::MoveStackedWidgetCommand::m_newIndex'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('m_newIndex', value, int)
    #  writes the data member int
    #      qdesigner_internal::MoveStackedWidgetCommand::m_newIndex
    self.uglySide.call(
        'ritual_set_18qdesigner_internal24MoveStackedWidgetCommand10m_newIn'
        'dex',
        value,
    )

  @m_oldIndex.SET
  def _setM_oldIndex(self, value: int) -> None:
    """
    Writes Qt's data member 'int
    qdesigner_internal::MoveStackedWidgetCommand::m_oldIndex'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('m_oldIndex', value, int)
    #  writes the data member int
    #      qdesigner_internal::MoveStackedWidgetCommand::m_oldIndex
    self.uglySide.call(
        'ritual_set_18qdesigner_internal24MoveStackedWidgetCommand10m_oldIn'
        'dex',
        value,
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

  @overload(QDesignerFormWindowInterface)
  @overload(NoneType)
  def __init__(
      self,
      formWindow: Optional[QDesignerFormWindowInterface],
  ) -> None:
    """
    Notes what was given, for Qt's
    'qdesigner_internal::MoveStackedWidgetCommand::MoveStackedWidgetCommand(
    QDesignerFormWindowInterface *formWindow)', which is called at the first
    use.

    Qt's own words:
    https://doc.qt.io/qt-6/qdesigner_internal-movestackedwidgetcommand.html

    Parameters
    ----------

    formWindow : Optional[QDesignerFormWindowInterface]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  qdesigner_internal::MoveStackedWidgetCommand::
    #      MoveStackedWidgetCommand(QDesignerFormWindowInterface *formWindow)
    self._noteCreation(MoveStackedWidgetCommand, lambda: Rituals.callFrom(
        'QtDesigner',
        'ritual_ZN18qdesigner_internal24MoveStackedWidgetCommandC1EP28QDesi'
        'gnerFormWindowInterface',
        self._addressOf(formWindow),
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

  @overload(QStackedWidget, QWidget, int)
  @overload(QStackedWidget, NoneType, int)
  @overload(NoneType, QWidget, int)
  @overload(NoneType, NoneType, int)
  def init(
      self,
      stackedWidget: Optional[QStackedWidget],
      page: Optional[QWidget],
      newIndex: int,
  ) -> None:
    """
    Calls Qt's 'void
    qdesigner_internal::MoveStackedWidgetCommand::init(QStackedWidget
    *stackedWidget, QWidget *page, int newIndex)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qdesigner_internal-movestackedwidgetcommand.html

    Parameters
    ----------

    stackedWidget : Optional[QStackedWidget]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    page : Optional[QWidget]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    newIndex : int
      Passed on as it is.
    """
    #  void qdesigner_internal::MoveStackedWidgetCommand::init(QStackedWidget
    #      *stackedWidget, QWidget *page, int newIndex)
    self.uglySide.call(
        'ritual_ZN18qdesigner_internal24MoveStackedWidgetCommand4initEP14QS'
        'tackedWidgetP7QWidgeti',
        self._addressOf(stackedWidget), self._addressOf(page), newIndex,
    )

  def redo(self) -> None:
    """
    Calls Qt's 'void qdesigner_internal::MoveStackedWidgetCommand::redo()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qdesigner_internal-movestackedwidgetcommand.html
    """
    #  void qdesigner_internal::MoveStackedWidgetCommand::redo()
    ritual = 'ritual_ZN18qdesigner_internal24MoveStackedWidgetCommand4redoEv'
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZN18qdesigner_internal24MoveStackedWidgetCommand4redo'
          'Ev')
    self.uglySide.call(ritual)

  def undo(self) -> None:
    """
    Calls Qt's 'void qdesigner_internal::MoveStackedWidgetCommand::undo()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qdesigner_internal-movestackedwidgetcommand.html
    """
    #  void qdesigner_internal::MoveStackedWidgetCommand::undo()
    ritual = 'ritual_ZN18qdesigner_internal24MoveStackedWidgetCommand4undoEv'
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZN18qdesigner_internal24MoveStackedWidgetCommand4undo'
          'Ev')
    self.uglySide.call(ritual)
