"""
qdesigner_internal::DeleteConnectionsCommand binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtDesigner/6.12.0/QtDesigner/private/connectionedit_p.h, Qt 6.12.0.
#  Changes made here are lost.
#
#  Qt means qdesigner_internal::DeleteConnectionsCommand to be private: it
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
from ..QtCore import QList
from . import qdesigner_internal

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Optional

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class DeleteConnectionsCommand(qdesigner_internal.CECommand):
  """
  The cute side of Qt's qdesigner_internal::DeleteConnectionsCommand: a plain
  Python object standing in front of one C++
  qdesigner_internal::DeleteConnectionsCommand.

  It is built on the cute 'qdesigner_internal::CECommand', as Qt's
  qdesigner_internal::DeleteConnectionsCommand is built on Qt's
  qdesigner_internal::CECommand, and has everything that class has.

  What exists
  -----------

  Every function of Qt's qdesigner_internal::DeleteConnectionsCommand that
  has a ritual and that Python can call so far, 2 names in all: 'redo',
  'undo'. It can be made from Python, in 1 way; see '__init__'. The data
  members of Qt's qdesigner_internal::DeleteConnectionsCommand that Python
  can read are attributes, 1 in all: 'm_con_list'; see the section
  'NAMESPACE'.

  What to expect
  --------------

  - The C++ qdesigner_internal::DeleteConnectionsCommand is created at the
    first use, not by 'qdesigner_internal::DeleteConnectionsCommand(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++
    qdesigner_internal::DeleteConnectionsCommand.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'qdesigner_internal::DeleteConnectionsCommand'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's qdesigner_internal::DeleteConnectionsCommand,
  #  each read and written by rituals of its own. A member that is a value of
  #  a class is read in place: what reading it gives stands for the member
  #  itself, so a change made through it changes this object, as in C++. One
  #  that cannot be changed has no function writing it, and writing it is
  #  refused.
  m_con_list = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_con_list.GET
  def _getM_con_list(self) -> QList[qdesigner_internal.Connection]:
    """
    Reads Qt's data member 'qdesigner_internal::CETypes::ConnectionList
    qdesigner_internal::DeleteConnectionsCommand::m_con_list' in place: what
    it gives stands for the member itself, and a change made through it
    changes this qdesigner_internal::DeleteConnectionsCommand. It keeps this
    object alive while it is held.
    """
    #  reads the data member ConnectionList
    #      qdesigner_internal::DeleteConnectionsCommand::m_con_list
    address = self.uglySide.call(
        'ritual_get_18qdesigner_internal24DeleteConnectionsCommand10m_con_l'
        'ist',
    )
    return QList[qdesigner_internal.Connection]._cuteInside(address, self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_con_list.SET
  def _setM_con_list(
      self,
      value: QList[qdesigner_internal.Connection],
  ) -> None:
    """
    Writes Qt's data member 'qdesigner_internal::CETypes::ConnectionList
    qdesigner_internal::DeleteConnectionsCommand::m_con_list'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    if isinstance(value, (list, tuple)):
      value = QList[qdesigner_internal.Connection](value)
    if not isinstance(value, QList[qdesigner_internal.Connection]):
      raise TypeException(
          'm_con_list', value, QList[qdesigner_internal.Connection])
    #  writes the data member ConnectionList
    #      qdesigner_internal::DeleteConnectionsCommand::m_con_list
    self.uglySide.call(
        'ritual_set_18qdesigner_internal24DeleteConnectionsCommand10m_con_l'
        'ist',
        self._valueOf(value),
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

  @overload(
      WAIT['qdesigner_internal.ConnectionEdit'],
      QList[WAIT['qdesigner_internal.Connection']],
  )
  @overload(NoneType, QList[WAIT['qdesigner_internal.Connection']])
  def __init__(
      self,
      edit: Optional[qdesigner_internal.ConnectionEdit],
      con_list: QList[qdesigner_internal.Connection],
  ) -> None:
    """
    Notes what was given, for Qt's
    'qdesigner_internal::DeleteConnectionsCommand::DeleteConnectionsCommand(
    ConnectionEdit *edit, const ConnectionList &con_list)', which is called
    at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qdesigner_internal-deleteconnectionscommand.html

    Parameters
    ----------

    edit : Optional[qdesigner_internal.ConnectionEdit]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    con_list : QList[qdesigner_internal.Connection]
      Passed on as a list of Qt: Qt reads the C++ list, which stays Python's
      own. A list or tuple of Python is made into one first, and refused when
      an element does not fit.
    """
    #  qdesigner_internal::DeleteConnectionsCommand::
    #      DeleteConnectionsCommand(ConnectionEdit *edit, const
    #      ConnectionList &con_list)
    self._noteCreation(DeleteConnectionsCommand, lambda: Rituals.call(
        'ritual_ZN18qdesigner_internal24DeleteConnectionsCommandC1EPNS_14Co'
        'nnectionEditERK5QListIPNS_10ConnectionEE',
        self._addressOf(edit), self._valueOf(con_list),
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

  def redo(self) -> None:
    """
    Calls Qt's 'void qdesigner_internal::DeleteConnectionsCommand::redo()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qdesigner_internal-deleteconnectionscommand.html
    """
    #  void qdesigner_internal::DeleteConnectionsCommand::redo()
    ritual = 'ritual_ZN18qdesigner_internal24DeleteConnectionsCommand4redoEv'
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZN18qdesigner_internal24DeleteConnectionsCommand4redo'
          'Ev')
    self.uglySide.call(ritual)

  def undo(self) -> None:
    """
    Calls Qt's 'void qdesigner_internal::DeleteConnectionsCommand::undo()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qdesigner_internal-deleteconnectionscommand.html
    """
    #  void qdesigner_internal::DeleteConnectionsCommand::undo()
    ritual = 'ritual_ZN18qdesigner_internal24DeleteConnectionsCommand4undoEv'
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZN18qdesigner_internal24DeleteConnectionsCommand4undo'
          'Ev')
    self.uglySide.call(ritual)
