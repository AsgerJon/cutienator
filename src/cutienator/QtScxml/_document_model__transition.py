"""
DocumentModel::Transition binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtScxml/6.12.0/QtScxml/private/qscxmlcompiler_p.h, Qt 6.12.0. Changes made
#  here are lost.
#
#  Qt means DocumentModel::Transition to be private: it declares the class in
#  a header it calls private. cutienator does not care. Qt hands objects of
#  the class out all the same, and a class we are handed is a class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.keenum import Kee
from worktoy.waitaminute import TypeException

from ..cute import CuteNum, WAIT
from ..occult import Rituals
from ..QtCore import QList, QStringList
from . import DocumentModel

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Optional

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class Transition(DocumentModel.StateOrTransition):
  """
  The cute side of Qt's DocumentModel::Transition: a plain Python object
  standing in front of one C++ DocumentModel::Transition.

  It is built on the cute 'DocumentModel::StateOrTransition', as Qt's
  DocumentModel::Transition is built on Qt's
  DocumentModel::StateOrTransition, and has everything that class has.

  What exists
  -----------

  Every function of Qt's DocumentModel::Transition that has a ritual and that
  Python can call so far, 2 names in all: 'asTransition', 'accept'. It can be
  made from Python, in 1 way; see '__init__'. The data members of Qt's
  DocumentModel::Transition that Python can read are attributes, 5 in all:
  'events', 'targets', 'instructionsOnTransition', 'type', 'targetStates';
  see the section 'NAMESPACE'.

  What to expect
  --------------

  - The C++ DocumentModel::Transition is created at the first use, not by
    'DocumentModel::Transition(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++ DocumentModel::Transition.
  """

  #  The enums Qt writes inside DocumentModel::Transition, each a class in
  #  here as in C++, and the names Qt has for the combinations of its flags
  #  enums.

  class Type(CuteNum):
    """
    The enum 'DocumentModel::Transition::Type' of Qt, with the 3 names Qt
    gives in it.
    """

    Internal = Kee[int](0)
    External = Kee[int](1)
    Synthetic = Kee[int](2)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'DocumentModel::Transition'

  #  What C++ makes a DocumentModel::Transition of, unasked, where a
  #  DocumentModel::Transition is taken: the one argument of each constructor
  #  Qt does not declare 'explicit'. A call given one of these where a
  #  DocumentModel::Transition is taken makes one of it; see 'CuteSpace'.
  __implicit_from__ = ('DocumentModel.XmlLocation',)

  #  A C++ DocumentModel::Transition Python makes is of a C++ class of ours,
  #  in which Python can take functions over. This ritual hands one over; see
  #  'CuteMixin._takeOver'.
  __take_ritual__ = 'ritual_take_DocumentModel_Transition'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's DocumentModel::Transition, each read and
  #  written by rituals of its own. A member that is a value of a class is
  #  read in place: what reading it gives stands for the member itself, so a
  #  change made through it changes this object, as in C++. One that cannot
  #  be changed has no function writing it, and writing it is refused.
  events = Field()
  targets = Field()
  instructionsOnTransition = Field()
  type = Field()
  targetStates = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @events.GET
  def _getEvents(self) -> QStringList:
    """
    Reads Qt's data member 'QStringList DocumentModel::Transition::events' in
    place: what it gives stands for the member itself, and a change made
    through it changes this DocumentModel::Transition. It keeps this object
    alive while it is held.
    """
    #  reads the data member QStringList DocumentModel::Transition::events
    address = self.uglySide.call(
        'ritual_get_13DocumentModel10Transition6events',
    )
    return QStringList._cuteInside(address, self)

  @targets.GET
  def _getTargets(self) -> QStringList:
    """
    Reads Qt's data member 'QStringList DocumentModel::Transition::targets'
    in place: what it gives stands for the member itself, and a change made
    through it changes this DocumentModel::Transition. It keeps this object
    alive while it is held.
    """
    #  reads the data member QStringList DocumentModel::Transition::targets
    address = self.uglySide.call(
        'ritual_get_13DocumentModel10Transition7targets',
    )
    return QStringList._cuteInside(address, self)

  @instructionsOnTransition.GET
  def _getInstructionsOnTransition(self) -> QList[DocumentModel.Instruction]:
    """
    Reads Qt's data member 'DocumentModel::InstructionSequence
    DocumentModel::Transition::instructionsOnTransition' in place: what it
    gives stands for the member itself, and a change made through it changes
    this DocumentModel::Transition. It keeps this object alive while it is
    held.
    """
    #  reads the data member InstructionSequence
    #      DocumentModel::Transition::instructionsOnTransition
    address = self.uglySide.call(
        'ritual_get_13DocumentModel10Transition24instructionsOnTransition',
    )
    return QList[DocumentModel.Instruction]._cuteInside(address, self)

  @type.GET
  def _getType(self) -> Type:
    """
    Reads Qt's data member 'DocumentModel::Transition::Type
    DocumentModel::Transition::type'.
    """
    #  reads the data member Type DocumentModel::Transition::type
    return Transition.Type(self.uglySide.call(
        'ritual_get_13DocumentModel10Transition4type',
    ))

  @targetStates.GET
  def _getTargetStates(self) -> QList[DocumentModel.AbstractState]:
    """
    Reads Qt's data member 'QList<DocumentModel::AbstractState *>
    DocumentModel::Transition::targetStates' in place: what it gives stands
    for the member itself, and a change made through it changes this
    DocumentModel::Transition. It keeps this object alive while it is held.
    """
    #  reads the data member QList<AbstractState *>
    #      DocumentModel::Transition::targetStates
    address = self.uglySide.call(
        'ritual_get_13DocumentModel10Transition12targetStates',
    )
    return QList[DocumentModel.AbstractState]._cuteInside(address, self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @events.SET
  def _setEvents(self, value: QStringList) -> None:
    """
    Writes Qt's data member 'QStringList DocumentModel::Transition::events'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if isinstance(value, (list, tuple)):
      value = QStringList(value)
    if not isinstance(value, QStringList):
      raise TypeException('events', value, QStringList)
    #  writes the data member QStringList DocumentModel::Transition::events
    self.uglySide.call(
        'ritual_set_13DocumentModel10Transition6events',
        self._valueOf(value),
    )

  @targets.SET
  def _setTargets(self, value: QStringList) -> None:
    """
    Writes Qt's data member 'QStringList DocumentModel::Transition::targets'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if isinstance(value, (list, tuple)):
      value = QStringList(value)
    if not isinstance(value, QStringList):
      raise TypeException('targets', value, QStringList)
    #  writes the data member QStringList DocumentModel::Transition::targets
    self.uglySide.call(
        'ritual_set_13DocumentModel10Transition7targets',
        self._valueOf(value),
    )

  @instructionsOnTransition.SET
  def _setInstructionsOnTransition(
      self,
      value: QList[DocumentModel.Instruction],
  ) -> None:
    """
    Writes Qt's data member 'DocumentModel::InstructionSequence
    DocumentModel::Transition::instructionsOnTransition'. Anything but what
    the member holds is refused with 'TypeException'.
    """
    if isinstance(value, (list, tuple)):
      value = QList[DocumentModel.Instruction](value)
    if not isinstance(value, QList[DocumentModel.Instruction]):
      raise TypeException(
          'instructionsOnTransition', value, QList[DocumentModel.Instruction])
    #  writes the data member InstructionSequence
    #      DocumentModel::Transition::instructionsOnTransition
    self.uglySide.call(
        'ritual_set_13DocumentModel10Transition24instructionsOnTransition',
        self._valueOf(value),
    )

  @type.SET
  def _setType(self, value: Type) -> None:
    """
    Writes Qt's data member 'DocumentModel::Transition::Type
    DocumentModel::Transition::type'. Anything but what the member holds is
    refused with 'TypeException'.
    """
    if not isinstance(value, Transition.Type):
      raise TypeException('type', value, Transition.Type)
    #  writes the data member Type DocumentModel::Transition::type
    self.uglySide.call(
        'ritual_set_13DocumentModel10Transition4type', value.value,
    )

  @targetStates.SET
  def _setTargetStates(
      self,
      value: QList[DocumentModel.AbstractState],
  ) -> None:
    """
    Writes Qt's data member 'QList<DocumentModel::AbstractState *>
    DocumentModel::Transition::targetStates'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    if isinstance(value, (list, tuple)):
      value = QList[DocumentModel.AbstractState](value)
    if not isinstance(value, QList[DocumentModel.AbstractState]):
      raise TypeException(
          'targetStates', value, QList[DocumentModel.AbstractState])
    #  writes the data member QList<AbstractState *>
    #      DocumentModel::Transition::targetStates
    self.uglySide.call(
        'ritual_set_13DocumentModel10Transition12targetStates',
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

  @overload(WAIT['DocumentModel.XmlLocation'])
  def __init__(self, xmlLocation: DocumentModel.XmlLocation) -> None:
    """
    Notes what was given, for Qt's
    'DocumentModel::Transition::Transition(const XmlLocation &xmlLocation)',
    which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/documentmodel-transition.html#Transition

    Parameters
    ----------

    xmlLocation : DocumentModel.XmlLocation
      Passed on as a value: Qt reads the C++ DocumentModel::XmlLocation,
      which stays Python's own.
    """
    #  DocumentModel::Transition::Transition(const XmlLocation &xmlLocation)
    self._noteCreation(Transition, lambda: Rituals.call(
        'ritual_ZN13DocumentModel10TransitionC1ERKNS_11XmlLocationE',
        self._valueOf(xmlLocation),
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

  def asTransition(self) -> Optional[Transition]:
    """
    Calls Qt's 'Transition *DocumentModel::Transition::asTransition()'.

    Qt's own words:
    https://doc.qt.io/qt-6/documentmodel-transition.html#asTransition

    Returns
    -------

    Optional[Transition]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  Transition *DocumentModel::Transition::asTransition()
    ritual = 'ritual_ZN13DocumentModel10Transition12asTransitionEv'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZN13DocumentModel10Transition12asTransitionEv'
    address = self.uglySide.call(ritual)
    return Transition._cuteAt(address)

  @overload(WAIT['DocumentModel.NodeVisitor'])
  @overload(NoneType)
  def accept(self, visitor: Optional[DocumentModel.NodeVisitor]) -> None:
    """
    Calls Qt's 'void DocumentModel::Transition::accept(NodeVisitor
    *visitor)'.

    Qt's own words:
    https://doc.qt.io/qt-6/documentmodel-transition.html#accept

    Parameters
    ----------

    visitor : Optional[DocumentModel.NodeVisitor]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void DocumentModel::Transition::accept(NodeVisitor *visitor)
    ritual = 'ritual_ZN13DocumentModel10Transition6acceptEPNS_11NodeVisitorE'
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZN13DocumentModel10Transition6acceptEPNS_11NodeVisito'
          'rE')
    self.uglySide.call(ritual, self._addressOf(visitor))


#  Qt's 'QList<DocumentModel::Transition *>': the list of
#  DocumentModel::Transition, which 'QList[Transition]' gives. It is made
#  here, so that there is one as soon as there can be a
#  DocumentModel::Transition.
QList.createKind(
    Transition, 'address',
    make='ritual_list_make_DocumentModel__Transition_ptr',
    add='ritual_list_add_DocumentModel__Transition_ptr',
    size='ritual_list_size_DocumentModel__Transition_ptr',
    at='ritual_list_at_DocumentModel__Transition_ptr',
    drop='ritual_list_drop_DocumentModel__Transition_ptr',
)
