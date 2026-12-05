"""
DocumentModel::AbstractState binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtScxml/6.12.0/QtScxml/private/qscxmlcompiler_p.h, Qt 6.12.0. Changes made
#  here are lost.
#
#  Qt means DocumentModel::AbstractState to be private: it declares the class
#  in a header it calls private. cutienator does not care. Qt hands objects
#  of the class out all the same, and a class we are handed is a class we
#  have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.waitaminute import TypeException

from ..occult import Rituals
from ..QtCore import QList
from . import DocumentModel

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Optional


class AbstractState(DocumentModel.StateContainer):
  """
  The cute side of Qt's DocumentModel::AbstractState: a plain Python object
  standing in front of one C++ DocumentModel::AbstractState.

  It is built on the cute 'DocumentModel::StateContainer', as Qt's
  DocumentModel::AbstractState is built on Qt's
  DocumentModel::StateContainer, and has everything that class has.

  What exists
  -----------

  Every function of Qt's DocumentModel::AbstractState that has a ritual and
  that Python can call so far, 1 name in all: 'asAbstractState'. It can be
  made from Python, in 1 way; see '__init__'. The data members of Qt's
  DocumentModel::AbstractState that Python can read are attributes, 1 in all:
  'id'; see the section 'NAMESPACE'.

  What to expect
  --------------

  - The C++ DocumentModel::AbstractState is created at the first use, not by
    'DocumentModel::AbstractState(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++ DocumentModel::AbstractState.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'DocumentModel::AbstractState'

  #  A C++ DocumentModel::AbstractState Python makes is of a Cute++ class, in
  #  which Python can take functions over. This ritual hands one over; see
  #  'CuteMixin._takeOver'.
  __take_ritual__ = 'ritual_take_DocumentModel_AbstractState'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's DocumentModel::AbstractState, each read and
  #  written by rituals of its own. A member that is a value of a class is
  #  read in place: what reading it gives stands for the member itself, so a
  #  change made through it changes this object, as in C++. One that cannot
  #  be changed has no function writing it, and writing it is refused.
  id = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @id.GET
  def _getId(self) -> str:
    """
    Reads Qt's data member 'QString DocumentModel::AbstractState::id'.
    """
    #  reads the data member QString DocumentModel::AbstractState::id
    return self.uglySide.call('ritual_get_13DocumentModel13AbstractState2id')

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @id.SET
  def _setId(self, value: str) -> None:
    """
    Writes Qt's data member 'QString DocumentModel::AbstractState::id'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, str):
      raise TypeException('id', value, str)
    #  writes the data member QString DocumentModel::AbstractState::id
    self.uglySide.call('ritual_set_13DocumentModel13AbstractState2id', value)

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
    Notes what was given, for Qt's
    'DocumentModel::AbstractState::AbstractState()', which is called at the
    first use.

    Qt's own words:
    https://doc.qt.io/qt-6/documentmodel-abstractstate.html#AbstractState
    """
    #  DocumentModel::AbstractState::AbstractState()
    self._noteCreation(AbstractState, lambda: Rituals.callFrom(
        'QtScxml', 'ritual_ZN13DocumentModel13AbstractStateC1Ev',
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

  def asAbstractState(self) -> Optional[AbstractState]:
    """
    Calls Qt's 'AbstractState
    *DocumentModel::AbstractState::asAbstractState()'.

    Qt's own words:
    https://doc.qt.io/qt-6/documentmodel-abstractstate.html#asAbstractState

    Returns
    -------

    Optional[AbstractState]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  AbstractState *DocumentModel::AbstractState::asAbstractState()
    ritual = 'ritual_ZN13DocumentModel13AbstractState15asAbstractStateEv'
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZN13DocumentModel13AbstractState15asAbstractStateEv')
    address = self.uglySide.call(ritual)
    return AbstractState._cuteAt(address)


#  Qt's 'QList<DocumentModel::AbstractState *>': the list of
#  DocumentModel::AbstractState, which 'QList[AbstractState]' gives. It is
#  made here, so that there is one as soon as there can be a
#  DocumentModel::AbstractState.
QList.createSpecialization(
    AbstractState, 'address',
    make='ritual_list_make_DocumentModel__AbstractState_ptr',
    add='ritual_list_add_DocumentModel__AbstractState_ptr',
    size='ritual_list_size_DocumentModel__AbstractState_ptr',
    at='ritual_list_at_DocumentModel__AbstractState_ptr',
    drop='ritual_list_drop_DocumentModel__AbstractState_ptr',
)
