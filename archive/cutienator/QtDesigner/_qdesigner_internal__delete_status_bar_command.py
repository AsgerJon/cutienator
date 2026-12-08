"""
qdesigner_internal::DeleteStatusBarCommand binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtDesigner/6.12.0/QtDesigner/private/qdesigner_command_p.h, Qt 6.12.0.
#  Changes made here are lost.
#
#  Qt means qdesigner_internal::DeleteStatusBarCommand to be private: it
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

  from ..QtWidgets import QStatusBar
  from . import QDesignerFormWindowInterface
else:
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  QDesignerFormWindowInterface = WAIT['QDesignerFormWindowInterface']
  QStatusBar = WAIT['QStatusBar']

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class DeleteStatusBarCommand(qdesigner_internal.QDesignerFormWindowCommand):
  """
  The cute side of Qt's qdesigner_internal::DeleteStatusBarCommand: a plain
  Python object standing in front of one C++
  qdesigner_internal::DeleteStatusBarCommand.

  It is built on the cute 'qdesigner_internal::QDesignerFormWindowCommand',
  as Qt's qdesigner_internal::DeleteStatusBarCommand is built on Qt's
  qdesigner_internal::QDesignerFormWindowCommand, and has everything that
  class has.

  What exists
  -----------

  Every function of Qt's qdesigner_internal::DeleteStatusBarCommand that has
  a ritual and that Python can call so far, 3 names in all: 'init', 'undo',
  'redo'. It can be made from Python, in 1 way; see '__init__'. The data
  members of Qt's qdesigner_internal::DeleteStatusBarCommand that Python can
  read are attributes, 2 in all: 'm_mainWindow', 'm_statusBar'; see the
  section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'writes the data member QPointer<QMainWindow>
    qdesigner_internal::DeleteStatusBarCommand::m_mainWindow': a data member
    of a type Python has no way to hand over yet.
  - Qt's 'writes the data member QPointer<QStatusBar>
    qdesigner_internal::DeleteStatusBarCommand::m_statusBar': a data member
    of a type Python has no way to hand over yet.

  What to expect
  --------------

  - The C++ qdesigner_internal::DeleteStatusBarCommand is created at the
    first use, not by 'qdesigner_internal::DeleteStatusBarCommand(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++ qdesigner_internal::DeleteStatusBarCommand.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'qdesigner_internal::DeleteStatusBarCommand'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's qdesigner_internal::DeleteStatusBarCommand,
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
    qdesigner_internal::DeleteStatusBarCommand::m_mainWindow'.
    """
    #  reads the data member QPointer<QMainWindow>
    #      qdesigner_internal::DeleteStatusBarCommand::m_mainWindow
    address = self.uglySide.call(
        'ritual_get_18qdesigner_internal22DeleteStatusBarCommand12m_mainWin'
        'dow',
    )
    from ..QtWidgets import QMainWindow
    return QMainWindow._cuteAt(address)

  @m_statusBar.GET
  def _getM_statusBar(self) -> Optional[QStatusBar]:
    """
    Reads Qt's data member 'QPointer<QStatusBar>
    qdesigner_internal::DeleteStatusBarCommand::m_statusBar'.
    """
    #  reads the data member QPointer<QStatusBar>
    #      qdesigner_internal::DeleteStatusBarCommand::m_statusBar
    address = self.uglySide.call(
        'ritual_get_18qdesigner_internal22DeleteStatusBarCommand11m_statusB'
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
    'qdesigner_internal::DeleteStatusBarCommand::DeleteStatusBarCommand(
    QDesignerFormWindowInterface *formWindow)', which is called at the first
    use.

    Qt's own words:
    https://doc.qt.io/qt-6/qdesigner_internal-deletestatusbarcommand.html

    Parameters
    ----------

    formWindow : Optional[QDesignerFormWindowInterface]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  qdesigner_internal::DeleteStatusBarCommand::
    #      DeleteStatusBarCommand(QDesignerFormWindowInterface *formWindow)
    self._noteCreation(DeleteStatusBarCommand, lambda: Rituals.callFrom(
        'QtDesigner',
        'ritual_ZN18qdesigner_internal22DeleteStatusBarCommandC1EP28QDesign'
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

  @overload(QStatusBar)
  @overload(NoneType)
  def init(self, statusBar: Optional[QStatusBar]) -> None:
    """
    Calls Qt's 'void
    qdesigner_internal::DeleteStatusBarCommand::init(QStatusBar *statusBar)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qdesigner_internal-deletestatusbarcommand.html

    Parameters
    ----------

    statusBar : Optional[QStatusBar]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void qdesigner_internal::DeleteStatusBarCommand::init(QStatusBar
    #      *statusBar)
    self.uglySide.call(
        'ritual_ZN18qdesigner_internal22DeleteStatusBarCommand4initEP10QSta'
        'tusBar',
        self._addressOf(statusBar),
    )

  def undo(self) -> None:
    """
    Calls Qt's 'void qdesigner_internal::DeleteStatusBarCommand::undo()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qdesigner_internal-deletestatusbarcommand.html
    """
    #  void qdesigner_internal::DeleteStatusBarCommand::undo()
    ritual = 'ritual_ZN18qdesigner_internal22DeleteStatusBarCommand4undoEv'
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZN18qdesigner_internal22DeleteStatusBarCommand4undoEv')
    self.uglySide.call(ritual)

  def redo(self) -> None:
    """
    Calls Qt's 'void qdesigner_internal::DeleteStatusBarCommand::redo()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qdesigner_internal-deletestatusbarcommand.html
    """
    #  void qdesigner_internal::DeleteStatusBarCommand::redo()
    ritual = 'ritual_ZN18qdesigner_internal22DeleteStatusBarCommand4redoEv'
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZN18qdesigner_internal22DeleteStatusBarCommand4redoEv')
    self.uglySide.call(ritual)
