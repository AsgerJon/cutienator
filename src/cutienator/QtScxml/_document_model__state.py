"""
DocumentModel::State binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtScxml/6.12.0/QtScxml/private/qscxmlcompiler_p.h, Qt 6.12.0. Changes made
#  here are lost.
#
#  Qt means DocumentModel::State to be private: it declares the class in a
#  header it calls private. cutienator does not care. Qt hands objects of the
#  class out all the same, and a class we are handed is a class we have.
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


class State(DocumentModel.AbstractState, DocumentModel.StateOrTransition):
  """
  The cute side of Qt's DocumentModel::State: a plain Python object standing
  in front of one C++ DocumentModel::State.

  It is built on the cute 'DocumentModel::AbstractState', as Qt's
  DocumentModel::State is built on Qt's DocumentModel::AbstractState, and has
  everything that class has. It is built on the cute
  'DocumentModel::StateOrTransition' as well, as Qt's DocumentModel::State is
  built on Qt's DocumentModel::StateOrTransition too, and has everything that
  class has.

  What exists
  -----------

  Every function of Qt's DocumentModel::State that has a ritual and that
  Python can call so far, 3 names in all: 'add', 'asState', 'accept'. It can
  be made from Python, in 1 way; see '__init__'. The data members of Qt's
  DocumentModel::State that Python can read are attributes, 7 in all:
  'initial', 'dataElements', 'children', 'doneData', 'invokes', 'type',
  'initialTransition'; see the section 'NAMESPACE'.

  What to expect
  --------------

  - The C++ DocumentModel::State is created at the first use, not by
    'DocumentModel::State(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++ DocumentModel::State.
  """

  #  The enums Qt writes inside DocumentModel::State, each a class in here as
  #  in C++, and the names Qt has for the combinations of its flags enums.

  class Type(CuteNum):
    """
    The enum 'DocumentModel::State::Type' of Qt, with the 3 names Qt gives in
    it.
    """

    Normal = Kee[int](0)
    Parallel = Kee[int](1)
    Final = Kee[int](2)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'DocumentModel::State'

  #  Qt's DocumentModel::State is built on more than one class. The part of a
  #  C++ DocumentModel::State that belongs to a class after the first begins
  #  somewhere inside the object, and the ritual named for that class gives
  #  where; see 'CuteMixin._addressAs'.
  __cast_rituals__ = {
      'DocumentModel::StateOrTransition':
          'ritual_cast_DocumentModel_State_DocumentModel_StateOrTransition',
  }

  #  What C++ makes a DocumentModel::State of, unasked, where a
  #  DocumentModel::State is taken: the one argument of each constructor Qt
  #  does not declare 'explicit'. A call given one of these where a
  #  DocumentModel::State is taken makes one of it; see 'CuteSpace'.
  __implicit_from__ = ('DocumentModel.XmlLocation',)

  #  A C++ DocumentModel::State Python makes is of a Cute++ class, in which
  #  Python can take functions over. This ritual hands one over; see
  #  'CuteMixin._takeOver'.
  __take_ritual__ = 'ritual_take_DocumentModel_State'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's DocumentModel::State, each read and written by
  #  rituals of its own. A member that is a value of a class is read in
  #  place: what reading it gives stands for the member itself, so a change
  #  made through it changes this object, as in C++. One that cannot be
  #  changed has no function writing it, and writing it is refused.
  initial = Field()
  dataElements = Field()
  children = Field()
  doneData = Field()
  invokes = Field()
  type = Field()
  initialTransition = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @initial.GET
  def _getInitial(self) -> QStringList:
    """
    Reads Qt's data member 'QStringList DocumentModel::State::initial' in
    place: what it gives stands for the member itself, and a change made
    through it changes this DocumentModel::State. It keeps this object alive
    while it is held.
    """
    #  reads the data member QStringList DocumentModel::State::initial
    address = self.uglySide.call('ritual_get_13DocumentModel5State7initial')
    return QStringList._cuteInside(address, self)

  @dataElements.GET
  def _getDataElements(self) -> QList[DocumentModel.DataElement]:
    """
    Reads Qt's data member 'QList<DocumentModel::DataElement *>
    DocumentModel::State::dataElements' in place: what it gives stands for
    the member itself, and a change made through it changes this
    DocumentModel::State. It keeps this object alive while it is held.
    """
    #  reads the data member QList<DataElement *>
    #      DocumentModel::State::dataElements
    address = self.uglySide.call(
        'ritual_get_13DocumentModel5State12dataElements',
    )
    return QList[DocumentModel.DataElement]._cuteInside(address, self)

  @children.GET
  def _getChildren(self) -> QList[DocumentModel.StateOrTransition]:
    """
    Reads Qt's data member 'QList<DocumentModel::StateOrTransition *>
    DocumentModel::State::children' in place: what it gives stands for the
    member itself, and a change made through it changes this
    DocumentModel::State. It keeps this object alive while it is held.
    """
    #  reads the data member QList<StateOrTransition *>
    #      DocumentModel::State::children
    address = self.uglySide.call('ritual_get_13DocumentModel5State8children')
    return QList[DocumentModel.StateOrTransition]._cuteInside(address, self)

  @doneData.GET
  def _getDoneData(self) -> Optional[DocumentModel.DoneData]:
    """
    Reads Qt's data member 'DocumentModel::DoneData *
    DocumentModel::State::doneData'.
    """
    #  reads the data member DoneData * DocumentModel::State::doneData
    address = self.uglySide.call('ritual_get_13DocumentModel5State8doneData')
    return DocumentModel.DoneData._cuteAt(address)

  @invokes.GET
  def _getInvokes(self) -> QList[DocumentModel.Invoke]:
    """
    Reads Qt's data member 'QList<DocumentModel::Invoke *>
    DocumentModel::State::invokes' in place: what it gives stands for the
    member itself, and a change made through it changes this
    DocumentModel::State. It keeps this object alive while it is held.
    """
    #  reads the data member QList<Invoke *> DocumentModel::State::invokes
    address = self.uglySide.call('ritual_get_13DocumentModel5State7invokes')
    return QList[DocumentModel.Invoke]._cuteInside(address, self)

  @type.GET
  def _getType(self) -> Type:
    """
    Reads Qt's data member 'DocumentModel::State::Type
    DocumentModel::State::type'.
    """
    #  reads the data member Type DocumentModel::State::type
    return State.Type(self.uglySide.call(
        'ritual_get_13DocumentModel5State4type',
    ))

  @initialTransition.GET
  def _getInitialTransition(self) -> Optional[DocumentModel.Transition]:
    """
    Reads Qt's data member 'DocumentModel::Transition *
    DocumentModel::State::initialTransition'.
    """
    #  reads the data member Transition *
    #      DocumentModel::State::initialTransition
    address = self.uglySide.call(
        'ritual_get_13DocumentModel5State17initialTransition',
    )
    return DocumentModel.Transition._cuteAt(address)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @initial.SET
  def _setInitial(self, value: QStringList) -> None:
    """
    Writes Qt's data member 'QStringList DocumentModel::State::initial'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if isinstance(value, (list, tuple)):
      value = QStringList(value)
    if not isinstance(value, QStringList):
      raise TypeException('initial', value, QStringList)
    #  writes the data member QStringList DocumentModel::State::initial
    self.uglySide.call(
        'ritual_set_13DocumentModel5State7initial', self._valueOf(value),
    )

  @dataElements.SET
  def _setDataElements(
      self,
      value: QList[DocumentModel.DataElement],
  ) -> None:
    """
    Writes Qt's data member 'QList<DocumentModel::DataElement *>
    DocumentModel::State::dataElements'. Anything but what the member holds
    is refused with 'TypeException'.
    """
    if isinstance(value, (list, tuple)):
      value = QList[DocumentModel.DataElement](value)
    if not isinstance(value, QList[DocumentModel.DataElement]):
      raise TypeException(
          'dataElements', value, QList[DocumentModel.DataElement])
    #  writes the data member QList<DataElement *>
    #      DocumentModel::State::dataElements
    self.uglySide.call(
        'ritual_set_13DocumentModel5State12dataElements',
        self._valueOf(value),
    )

  @children.SET
  def _setChildren(
      self,
      value: QList[DocumentModel.StateOrTransition],
  ) -> None:
    """
    Writes Qt's data member 'QList<DocumentModel::StateOrTransition *>
    DocumentModel::State::children'. Anything but what the member holds is
    refused with 'TypeException'.
    """
    if isinstance(value, (list, tuple)):
      value = QList[DocumentModel.StateOrTransition](value)
    if not isinstance(value, QList[DocumentModel.StateOrTransition]):
      raise TypeException(
          'children', value, QList[DocumentModel.StateOrTransition])
    #  writes the data member QList<StateOrTransition *>
    #      DocumentModel::State::children
    self.uglySide.call(
        'ritual_set_13DocumentModel5State8children', self._valueOf(value),
    )

  @doneData.SET
  def _setDoneData(self, value: DocumentModel.DoneData) -> None:
    """
    Writes Qt's data member 'DocumentModel::DoneData *
    DocumentModel::State::doneData'. Anything but what the member holds is
    refused with 'TypeException'.
    """
    if not isinstance(value, (DocumentModel.DoneData, NoneType)):
      raise TypeException(
          'doneData', value, DocumentModel.DoneData, NoneType)
    #  writes the data member DoneData * DocumentModel::State::doneData
    self.uglySide.call(
        'ritual_set_13DocumentModel5State8doneData', self._addressOf(value),
    )

  @invokes.SET
  def _setInvokes(self, value: QList[DocumentModel.Invoke]) -> None:
    """
    Writes Qt's data member 'QList<DocumentModel::Invoke *>
    DocumentModel::State::invokes'. Anything but what the member holds is
    refused with 'TypeException'.
    """
    if isinstance(value, (list, tuple)):
      value = QList[DocumentModel.Invoke](value)
    if not isinstance(value, QList[DocumentModel.Invoke]):
      raise TypeException('invokes', value, QList[DocumentModel.Invoke])
    #  writes the data member QList<Invoke *> DocumentModel::State::invokes
    self.uglySide.call(
        'ritual_set_13DocumentModel5State7invokes', self._valueOf(value),
    )

  @type.SET
  def _setType(self, value: Type) -> None:
    """
    Writes Qt's data member 'DocumentModel::State::Type
    DocumentModel::State::type'. Anything but what the member holds is
    refused with 'TypeException'.
    """
    if not isinstance(value, State.Type):
      raise TypeException('type', value, State.Type)
    #  writes the data member Type DocumentModel::State::type
    self.uglySide.call('ritual_set_13DocumentModel5State4type', value.value)

  @initialTransition.SET
  def _setInitialTransition(self, value: DocumentModel.Transition) -> None:
    """
    Writes Qt's data member 'DocumentModel::Transition *
    DocumentModel::State::initialTransition'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    if not isinstance(value, (DocumentModel.Transition, NoneType)):
      raise TypeException(
          'initialTransition', value, DocumentModel.Transition, NoneType)
    #  writes the data member Transition *
    #      DocumentModel::State::initialTransition
    self.uglySide.call(
        'ritual_set_13DocumentModel5State17initialTransition',
        self._addressOf(value),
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
    Notes what was given, for Qt's 'DocumentModel::State::State(const
    XmlLocation &xmlLocation)', which is called at the first use.

    Qt's own words: https://doc.qt.io/qt-6/documentmodel-state.html#State

    Parameters
    ----------

    xmlLocation : DocumentModel.XmlLocation
      Passed on as a value: Qt reads the C++ DocumentModel::XmlLocation,
      which stays Python's own.
    """
    #  DocumentModel::State::State(const XmlLocation &xmlLocation)
    self._noteCreation(State, lambda: Rituals.callFrom(
        'QtScxml', 'ritual_ZN13DocumentModel5StateC1ERKNS_11XmlLocationE',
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

  @overload(DocumentModel.StateOrTransition)
  @overload(NoneType)
  def add(self, s: Optional[DocumentModel.StateOrTransition]) -> None:
    """
    Calls Qt's 'void DocumentModel::State::add(StateOrTransition *s)'.

    Qt's own words: https://doc.qt.io/qt-6/documentmodel-state.html#add

    Parameters
    ----------

    s : Optional[DocumentModel.StateOrTransition]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void DocumentModel::State::add(StateOrTransition *s)
    ritual = 'ritual_ZN13DocumentModel5State3addEPNS_17StateOrTransitionE'
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZN13DocumentModel5State3addEPNS_17StateOrTransitionE')
    self.uglySide.call(
        ritual, self._addressOf(s, 'DocumentModel::StateOrTransition'),
    )

  def asState(self) -> Optional[State]:
    """
    Calls Qt's 'State *DocumentModel::State::asState()'.

    Qt's own words: https://doc.qt.io/qt-6/documentmodel-state.html#asState

    Returns
    -------

    Optional[State]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  State *DocumentModel::State::asState()
    ritual = 'ritual_ZN13DocumentModel5State7asStateEv'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZN13DocumentModel5State7asStateEv'
    address = self.uglySide.call(ritual)
    return State._cuteAt(address)

  @overload(WAIT['DocumentModel.NodeVisitor'])
  @overload(NoneType)
  def accept(self, visitor: Optional[DocumentModel.NodeVisitor]) -> None:
    """
    Calls Qt's 'void DocumentModel::State::accept(NodeVisitor *visitor)'.

    Qt's own words: https://doc.qt.io/qt-6/documentmodel-state.html#accept

    Parameters
    ----------

    visitor : Optional[DocumentModel.NodeVisitor]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void DocumentModel::State::accept(NodeVisitor *visitor)
    ritual = 'ritual_ZN13DocumentModel5State6acceptEPNS_11NodeVisitorE'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZN13DocumentModel5State6acceptEPNS_11NodeVisitorE'
    self.uglySide.call(ritual, self._addressOf(visitor))
