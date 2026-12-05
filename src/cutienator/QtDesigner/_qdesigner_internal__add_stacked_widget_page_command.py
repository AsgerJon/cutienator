"""
qdesigner_internal::AddStackedWidgetPageCommand binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtDesigner/6.12.0/QtDesigner/private/qdesigner_command_p.h, Qt 6.12.0.
#  Changes made here are lost.
#
#  Qt means qdesigner_internal::AddStackedWidgetPageCommand to be private: it
#  declares the class in a header it calls private. cutienator does not care.
#  Qt hands objects of the class out all the same, and a class we are handed
#  is a class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.dispatch import overload
from worktoy.keenum import Kee

from ..cute import CuteNum, WAIT
from ..occult import Rituals
from . import qdesigner_internal

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Optional

  from ..QtWidgets import QStackedWidget
  from . import QDesignerFormWindowInterface
else:
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  QDesignerFormWindowInterface = WAIT['QDesignerFormWindowInterface']
  QStackedWidget = WAIT['QStackedWidget']

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class AddStackedWidgetPageCommand(qdesigner_internal.StackedWidgetCommand):
  """
  The cute side of Qt's qdesigner_internal::AddStackedWidgetPageCommand: a
  plain Python object standing in front of one C++
  qdesigner_internal::AddStackedWidgetPageCommand.

  It is built on the cute 'qdesigner_internal::StackedWidgetCommand', as Qt's
  qdesigner_internal::AddStackedWidgetPageCommand is built on Qt's
  qdesigner_internal::StackedWidgetCommand, and has everything that class
  has.

  What exists
  -----------

  Every function of Qt's qdesigner_internal::AddStackedWidgetPageCommand that
  has a ritual and that Python can call so far, 3 names in all: 'init',
  'redo', 'undo'. It can be made from Python, in 1 way; see '__init__'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'qdesigner_internal::AddStackedWidgetPageCommand::
    ~AddStackedWidgetPageCommand()': the destructor: Python never removes a
    C++ qdesigner_internal::AddStackedWidgetPageCommand.

  What to expect
  --------------

  - The C++ qdesigner_internal::AddStackedWidgetPageCommand is created at the
    first use, not by 'qdesigner_internal::AddStackedWidgetPageCommand(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++
    qdesigner_internal::AddStackedWidgetPageCommand.
  """

  #  The enums Qt writes inside
  #  qdesigner_internal::AddStackedWidgetPageCommand, each a class in here as
  #  in C++, and the names Qt has for the combinations of its flags enums.

  class InsertionMode(CuteNum):
    """
    The enum 'qdesigner_internal::AddStackedWidgetPageCommand::InsertionMode'
    of Qt, with the 2 names Qt gives in it.
    """

    InsertBefore = Kee[int](0)
    InsertAfter = Kee[int](1)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'qdesigner_internal::AddStackedWidgetPageCommand'

  #  A C++ qdesigner_internal::AddStackedWidgetPageCommand Python makes is of
  #  a Cute++ class, in which Python can take functions over. This ritual
  #  hands one over; see 'CuteMixin._takeOver'.
  __take_ritual__ = 'ritual_take_qdesigner_internal_AddStackedWidgetPageCommand'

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
    'qdesigner_internal::AddStackedWidgetPageCommand::
    AddStackedWidgetPageCommand(QDesignerFormWindowInterface *formWindow)',
    which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qdesigner_internal-addstackedwidgetpagecommand.html

    Parameters
    ----------

    formWindow : Optional[QDesignerFormWindowInterface]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  qdesigner_internal::AddStackedWidgetPageCommand::
    #      AddStackedWidgetPageCommand(QDesignerFormWindowInterface
    #      *formWindow)
    self._noteCreation(AddStackedWidgetPageCommand, lambda: Rituals.callFrom(
        'QtDesigner',
        'ritual_ZN18qdesigner_internal27AddStackedWidgetPageCommandC1EP28QD'
        'esignerFormWindowInterface',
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

  @overload(QStackedWidget)
  @overload(NoneType)
  def init(self, stackedWidget: Optional[QStackedWidget]) -> None:
    """
    Calls Qt's 'void
    qdesigner_internal::AddStackedWidgetPageCommand::init(QStackedWidget
    *stackedWidget)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qdesigner_internal-addstackedwidgetpagecommand.html

    Parameters
    ----------

    stackedWidget : Optional[QStackedWidget]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void qdesigner_internal::AddStackedWidgetPageCommand::init(
    #      QStackedWidget *stackedWidget)
    self.uglySide.call(
        'ritual_ZN18qdesigner_internal27AddStackedWidgetPageCommand4initEP1'
        '4QStackedWidget',
        self._addressOf(stackedWidget),
    )

  @overload(QStackedWidget, InsertionMode)
  @overload(NoneType, InsertionMode)
  def init(
      self,
      stackedWidget: Optional[QStackedWidget],
      mode: InsertionMode,
  ) -> None:
    """
    Calls Qt's 'void
    qdesigner_internal::AddStackedWidgetPageCommand::init(QStackedWidget
    *stackedWidget, InsertionMode mode)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qdesigner_internal-addstackedwidgetpagecommand.html

    Parameters
    ----------

    stackedWidget : Optional[QStackedWidget]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    mode : InsertionMode
      Passed on as its number.
    """
    #  void qdesigner_internal::AddStackedWidgetPageCommand::init(
    #      QStackedWidget *stackedWidget, InsertionMode mode)
    self.uglySide.call(
        'ritual_ZN18qdesigner_internal27AddStackedWidgetPageCommand4initEP1'
        '4QStackedWidgetNS0_13InsertionModeE',
        self._addressOf(stackedWidget), mode.value,
    )

  def redo(self) -> None:
    """
    Calls Qt's 'void
    qdesigner_internal::AddStackedWidgetPageCommand::redo()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qdesigner_internal-addstackedwidgetpagecommand.html
    """
    #  void qdesigner_internal::AddStackedWidgetPageCommand::redo()
    ritual = (
        'ritual_ZN18qdesigner_internal27AddStackedWidgetPageCommand4redoEv')
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZN18qdesigner_internal27AddStackedWidgetPageCommand4r'
          'edoEv')
    self.uglySide.call(ritual)

  def undo(self) -> None:
    """
    Calls Qt's 'void
    qdesigner_internal::AddStackedWidgetPageCommand::undo()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qdesigner_internal-addstackedwidgetpagecommand.html
    """
    #  void qdesigner_internal::AddStackedWidgetPageCommand::undo()
    ritual = (
        'ritual_ZN18qdesigner_internal27AddStackedWidgetPageCommand4undoEv')
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZN18qdesigner_internal27AddStackedWidgetPageCommand4u'
          'ndoEv')
    self.uglySide.call(ritual)
