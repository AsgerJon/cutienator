"""
qdesigner_internal::CreateStatusBarCommand binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtDesigner/6.12.0/QtDesigner/private/qdesigner_command_p.h, Qt 6.12.0.
#  Changes made here are lost.
#
#  Qt means qdesigner_internal::CreateStatusBarCommand to be private: it
#  declares the class in a header it calls private. cutienator does not care.
#  Qt hands objects of the class out all the same, and a class we are handed
#  is a class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.dispatch import overload
from worktoy.desc import Field

from ..cute import WAIT
from ..occult import Rituals
from . import qdesigner_internal

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Optional

  from ..QtWidgets import QMainWindow
  from . import QDesignerFormWindowInterface
else:
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  QDesignerFormWindowInterface = WAIT['QDesignerFormWindowInterface']
  QMainWindow = WAIT['QMainWindow']

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class CreateStatusBarCommand(qdesigner_internal.QDesignerFormWindowCommand):
  """
  The cute side of Qt's qdesigner_internal::CreateStatusBarCommand: a plain
  Python object standing in front of one C++
  qdesigner_internal::CreateStatusBarCommand.

  It is built on the cute 'qdesigner_internal::QDesignerFormWindowCommand',
  as Qt's qdesigner_internal::CreateStatusBarCommand is built on Qt's
  qdesigner_internal::QDesignerFormWindowCommand, and has everything that
  class has.

  What exists
  -----------

  Every function of Qt's qdesigner_internal::CreateStatusBarCommand that has
  a ritual and that Python can call so far, 3 names in all: 'init', 'undo',
  'redo'. It can be made from Python, in 1 way; see '__init__'. The data
  members of Qt's qdesigner_internal::CreateStatusBarCommand that Python can
  read are attributes, 2 in all: 'm_mainWindow', 'm_statusBar'; see the
  section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'writes the data member QPointer<QMainWindow>
    qdesigner_internal::CreateStatusBarCommand::m_mainWindow': a data member
    of a type Python has no way to hand over yet.
  - Qt's 'writes the data member QPointer<QStatusBar>
    qdesigner_internal::CreateStatusBarCommand::m_statusBar': a data member
    of a type Python has no way to hand over yet.

  What to expect
  --------------

  - The C++ qdesigner_internal::CreateStatusBarCommand is created at the
    first use, not by 'qdesigner_internal::CreateStatusBarCommand(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++ qdesigner_internal::CreateStatusBarCommand.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'qdesigner_internal::CreateStatusBarCommand'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's qdesigner_internal::CreateStatusBarCommand,
  #  each read and written by rituals of its own. A member that is a value of
  #  a class is read in place: what reading it gives stands for the member
  #  itself, so a change made through it changes this object, as in C++. One
  #  that cannot be changed has no function writing it, and writing it is
  #  refused.
  m_mainWindow = Field()
  m_statusBar = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_mainWindow.GET
  def _getM_mainWindow(self) -> Optional[QMainWindow]:
    """
    Reads Qt's data member 'QPointer<QMainWindow>
    qdesigner_internal::CreateStatusBarCommand::m_mainWindow'.
    """
    #  reads the data member QPointer<QMainWindow>
    #      qdesigner_internal::CreateStatusBarCommand::m_mainWindow
    address = self.uglySide.call(
        'ritual_get_18qdesigner_internal22CreateStatusBarCommand12m_mainWin'
        'dow',
    )
    from ..QtWidgets import QMainWindow
    return QMainWindow._cuteAt(address)

  @m_statusBar.GET
  def _getM_statusBar(self) -> Optional[QStatusBar]:
    """
    Reads Qt's data member 'QPointer<QStatusBar>
    qdesigner_internal::CreateStatusBarCommand::m_statusBar'.
    """
    #  reads the data member QPointer<QStatusBar>
    #      qdesigner_internal::CreateStatusBarCommand::m_statusBar
    address = self.uglySide.call(
        'ritual_get_18qdesigner_internal22CreateStatusBarCommand11m_statusB'
        'ar',
    )
    from ..QtWidgets import QStatusBar
    return QStatusBar._cuteAt(address)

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
    'qdesigner_internal::CreateStatusBarCommand::CreateStatusBarCommand(
    QDesignerFormWindowInterface *formWindow)', which is called at the first
    use.

    Qt's own words:
    https://doc.qt.io/qt-6/qdesigner_internal-createstatusbarcommand.html

    Parameters
    ----------

    formWindow : Optional[QDesignerFormWindowInterface]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  qdesigner_internal::CreateStatusBarCommand::
    #      CreateStatusBarCommand(QDesignerFormWindowInterface *formWindow)
    self._noteCreation(CreateStatusBarCommand, lambda: Rituals.callFrom(
        'QtDesigner',
        'ritual_ZN18qdesigner_internal22CreateStatusBarCommandC1EP28QDesign'
        'erFormWindowInterface',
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

  @overload(QMainWindow)
  @overload(NoneType)
  def init(self, mainWindow: Optional[QMainWindow]) -> None:
    """
    Calls Qt's 'void
    qdesigner_internal::CreateStatusBarCommand::init(QMainWindow
    *mainWindow)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qdesigner_internal-createstatusbarcommand.html

    Parameters
    ----------

    mainWindow : Optional[QMainWindow]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void qdesigner_internal::CreateStatusBarCommand::init(QMainWindow
    #      *mainWindow)
    self.uglySide.call(
        'ritual_ZN18qdesigner_internal22CreateStatusBarCommand4initEP11QMai'
        'nWindow',
        self._addressOf(mainWindow),
    )

  def undo(self) -> None:
    """
    Calls Qt's 'void qdesigner_internal::CreateStatusBarCommand::undo()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qdesigner_internal-createstatusbarcommand.html
    """
    #  void qdesigner_internal::CreateStatusBarCommand::undo()
    ritual = 'ritual_ZN18qdesigner_internal22CreateStatusBarCommand4undoEv'
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZN18qdesigner_internal22CreateStatusBarCommand4undoEv')
    self.uglySide.call(ritual)

  def redo(self) -> None:
    """
    Calls Qt's 'void qdesigner_internal::CreateStatusBarCommand::redo()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qdesigner_internal-createstatusbarcommand.html
    """
    #  void qdesigner_internal::CreateStatusBarCommand::redo()
    ritual = 'ritual_ZN18qdesigner_internal22CreateStatusBarCommand4redoEv'
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZN18qdesigner_internal22CreateStatusBarCommand4redoEv')
    self.uglySide.call(ritual)
