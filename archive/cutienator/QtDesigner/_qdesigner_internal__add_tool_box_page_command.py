"""
qdesigner_internal::AddToolBoxPageCommand binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtDesigner/6.12.0/QtDesigner/private/qdesigner_command_p.h, Qt 6.12.0.
#  Changes made here are lost.
#
#  Qt means qdesigner_internal::AddToolBoxPageCommand to be private: it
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

  from ..QtWidgets import QToolBox
  from . import QDesignerFormWindowInterface
else:
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  QDesignerFormWindowInterface = WAIT['QDesignerFormWindowInterface']
  QToolBox = WAIT['QToolBox']

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class AddToolBoxPageCommand(qdesigner_internal.ToolBoxCommand):
  """
  The cute side of Qt's qdesigner_internal::AddToolBoxPageCommand: a plain
  Python object standing in front of one C++
  qdesigner_internal::AddToolBoxPageCommand.

  It is built on the cute 'qdesigner_internal::ToolBoxCommand', as Qt's
  qdesigner_internal::AddToolBoxPageCommand is built on Qt's
  qdesigner_internal::ToolBoxCommand, and has everything that class has.

  What exists
  -----------

  Every function of Qt's qdesigner_internal::AddToolBoxPageCommand that has a
  ritual and that Python can call so far, 3 names in all: 'init', 'redo',
  'undo'. It can be made from Python, in 1 way; see '__init__'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's
    'qdesigner_internal::AddToolBoxPageCommand::~AddToolBoxPageCommand()':
    the destructor: Python never removes a C++
    qdesigner_internal::AddToolBoxPageCommand.

  What to expect
  --------------

  - The C++ qdesigner_internal::AddToolBoxPageCommand is created at the first
    use, not by 'qdesigner_internal::AddToolBoxPageCommand(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++ qdesigner_internal::AddToolBoxPageCommand.
  """

  #  The enums Qt writes inside qdesigner_internal::AddToolBoxPageCommand,
  #  each a class in here as in C++, and the names Qt has for the
  #  combinations of its flags enums.

  class InsertionMode(CuteNum):
    """
    The enum 'qdesigner_internal::AddToolBoxPageCommand::InsertionMode' of
    Qt, with the 2 names Qt gives in it.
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
  __qt_class__ = 'qdesigner_internal::AddToolBoxPageCommand'

  #  A C++ qdesigner_internal::AddToolBoxPageCommand Python makes is of a
  #  Cute++ class, in which Python can take functions over. This ritual hands
  #  one over; see 'CuteMixin._takeOver'.
  __take_ritual__ = 'ritual_take_qdesigner_internal_AddToolBoxPageCommand'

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
    'qdesigner_internal::AddToolBoxPageCommand::AddToolBoxPageCommand(
    QDesignerFormWindowInterface *formWindow)', which is called at the first
    use.

    Qt's own words:
    https://doc.qt.io/qt-6/qdesigner_internal-addtoolboxpagecommand.html

    Parameters
    ----------

    formWindow : Optional[QDesignerFormWindowInterface]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  qdesigner_internal::AddToolBoxPageCommand::AddToolBoxPageCommand(
    #      QDesignerFormWindowInterface *formWindow)
    self._noteCreation(AddToolBoxPageCommand, lambda: Rituals.callFrom(
        'QtDesigner',
        'ritual_ZN18qdesigner_internal21AddToolBoxPageCommandC1EP28QDesigne'
        'rFormWindowInterface',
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

  @overload(QToolBox)
  @overload(NoneType)
  def init(self, toolBox: Optional[QToolBox]) -> None:
    """
    Calls Qt's 'void qdesigner_internal::AddToolBoxPageCommand::init(QToolBox
    *toolBox)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qdesigner_internal-addtoolboxpagecommand.html#init

    Parameters
    ----------

    toolBox : Optional[QToolBox]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void qdesigner_internal::AddToolBoxPageCommand::init(QToolBox
    #      *toolBox)
    self.uglySide.call(
        'ritual_ZN18qdesigner_internal21AddToolBoxPageCommand4initEP8QToolB'
        'ox',
        self._addressOf(toolBox),
    )

  @overload(QToolBox, InsertionMode)
  @overload(NoneType, InsertionMode)
  def init(self, toolBox: Optional[QToolBox], mode: InsertionMode) -> None:
    """
    Calls Qt's 'void qdesigner_internal::AddToolBoxPageCommand::init(QToolBox
    *toolBox, InsertionMode mode)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qdesigner_internal-addtoolboxpagecommand.html#init

    Parameters
    ----------

    toolBox : Optional[QToolBox]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    mode : InsertionMode
      Passed on as its number.
    """
    #  void qdesigner_internal::AddToolBoxPageCommand::init(QToolBox
    #      *toolBox, InsertionMode mode)
    self.uglySide.call(
        'ritual_ZN18qdesigner_internal21AddToolBoxPageCommand4initEP8QToolB'
        'oxNS0_13InsertionModeE',
        self._addressOf(toolBox), mode.value,
    )

  def redo(self) -> None:
    """
    Calls Qt's 'void qdesigner_internal::AddToolBoxPageCommand::redo()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qdesigner_internal-addtoolboxpagecommand.html#redo
    """
    #  void qdesigner_internal::AddToolBoxPageCommand::redo()
    ritual = 'ritual_ZN18qdesigner_internal21AddToolBoxPageCommand4redoEv'
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZN18qdesigner_internal21AddToolBoxPageCommand4redoEv')
    self.uglySide.call(ritual)

  def undo(self) -> None:
    """
    Calls Qt's 'void qdesigner_internal::AddToolBoxPageCommand::undo()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qdesigner_internal-addtoolboxpagecommand.html#undo
    """
    #  void qdesigner_internal::AddToolBoxPageCommand::undo()
    ritual = 'ritual_ZN18qdesigner_internal21AddToolBoxPageCommand4undoEv'
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZN18qdesigner_internal21AddToolBoxPageCommand4undoEv')
    self.uglySide.call(ritual)
