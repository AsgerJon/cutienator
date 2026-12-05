"""
DocumentModel::ScxmlDocument binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtScxml/6.12.0/QtScxml/private/qscxmlcompiler_p.h, Qt 6.12.0. Changes made
#  here are lost.
#
#  Qt means DocumentModel::ScxmlDocument to be private: it declares the class
#  in a header it calls private. cutienator does not care. Qt hands objects
#  of the class out all the same, and a class we are handed is a class we
#  have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.waitaminute import TypeException

from ..cute import CuteMixin, MetaCute, WAIT
from ..occult import Rituals
from ..QtCore import QList
from . import DocumentModel

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Never, Optional

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class ScxmlDocument(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's DocumentModel::ScxmlDocument: a plain Python object
  standing in front of one C++ DocumentModel::ScxmlDocument.

  C++ hands a DocumentModel::ScxmlDocument around as a copy, so every C++
  DocumentModel::ScxmlDocument behind a cute one is Python's own: it is
  removed, by the ritual named in '__delete_ritual__', when the cute object
  goes.

  What exists
  -----------

  Every function of Qt's DocumentModel::ScxmlDocument that has a ritual and
  that Python can call so far, 4 names in all: 'newState', 'newHistoryState',
  'newTransition', 'newSequence'. It can be made from Python, in 2 ways; see
  '__init__'. The data members of Qt's DocumentModel::ScxmlDocument that
  Python can read are attributes, 7 in all: 'fileName', 'root', 'allStates',
  'allTransitions', 'allNodes', 'allSubDocuments', 'isVerified'; see the
  section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'DocumentModel::ScxmlDocument::~ScxmlDocument()': the destructor:
    Python removes its C++ DocumentModel::ScxmlDocument by it, and has no
    other use for it.

  What has no ritual
  ------------------

  1 of the 8 functions Qt declares: 1 a template.

  What to expect
  --------------

  - The C++ DocumentModel::ScxmlDocument is created at the first use, not by
    'DocumentModel::ScxmlDocument(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a DocumentModel::ScxmlDocument back gives a copy the
    ritual made for Python, in a new cute DocumentModel::ScxmlDocument.
  - Each name of Qt's DocumentModel::ScxmlDocument that has no cute function
    yet, 'newNode', holds a function that raises 'NotImplementedError', and
    its docstring says why.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'DocumentModel::ScxmlDocument'

  #  What C++ makes a DocumentModel::ScxmlDocument of, unasked, where a
  #  DocumentModel::ScxmlDocument is taken: the one argument of each
  #  constructor Qt does not declare 'explicit'. A call given one of these
  #  where a DocumentModel::ScxmlDocument is taken makes one of it; see
  #  'CuteSpace'.
  __implicit_from__ = ('str',)

  #  Qt's '~DocumentModel::ScxmlDocument()'. Naming it makes this a value
  #  class: Python owns every C++ DocumentModel::ScxmlDocument behind a cute
  #  one, and removes it by this ritual.
  __delete_ritual__ = 'ritual_ZN13DocumentModel13ScxmlDocumentD1Ev'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's DocumentModel::ScxmlDocument, each read and
  #  written by rituals of its own. A member that is a value of a class is
  #  read in place: what reading it gives stands for the member itself, so a
  #  change made through it changes this object, as in C++. One that cannot
  #  be changed has no function writing it, and writing it is refused.
  fileName = Field()
  root = Field()
  allStates = Field()
  allTransitions = Field()
  allNodes = Field()
  allSubDocuments = Field()
  isVerified = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @fileName.GET
  def _getFileName(self) -> str:
    """
    Reads Qt's data member 'QString DocumentModel::ScxmlDocument::fileName'.
    """
    #  reads the data member const QString
    #      DocumentModel::ScxmlDocument::fileName
    return self.uglySide.call(
        'ritual_get_13DocumentModel13ScxmlDocument8fileName',
    )

  @root.GET
  def _getRoot(self) -> Optional[DocumentModel.Scxml]:
    """
    Reads Qt's data member 'DocumentModel::Scxml *
    DocumentModel::ScxmlDocument::root'.
    """
    #  reads the data member Scxml * DocumentModel::ScxmlDocument::root
    address = self.uglySide.call(
        'ritual_get_13DocumentModel13ScxmlDocument4root',
    )
    return DocumentModel.Scxml._cuteAt(address)

  @allStates.GET
  def _getAllStates(self) -> QList[DocumentModel.AbstractState]:
    """
    Reads Qt's data member 'QList<DocumentModel::AbstractState *>
    DocumentModel::ScxmlDocument::allStates' in place: what it gives stands
    for the member itself, and a change made through it changes this
    DocumentModel::ScxmlDocument. It keeps this object alive while it is
    held.
    """
    #  reads the data member QList<AbstractState *>
    #      DocumentModel::ScxmlDocument::allStates
    address = self.uglySide.call(
        'ritual_get_13DocumentModel13ScxmlDocument9allStates',
    )
    return QList[DocumentModel.AbstractState]._cuteInside(address, self)

  @allTransitions.GET
  def _getAllTransitions(self) -> QList[DocumentModel.Transition]:
    """
    Reads Qt's data member 'QList<DocumentModel::Transition *>
    DocumentModel::ScxmlDocument::allTransitions' in place: what it gives
    stands for the member itself, and a change made through it changes this
    DocumentModel::ScxmlDocument. It keeps this object alive while it is
    held.
    """
    #  reads the data member QList<Transition *>
    #      DocumentModel::ScxmlDocument::allTransitions
    address = self.uglySide.call(
        'ritual_get_13DocumentModel13ScxmlDocument14allTransitions',
    )
    return QList[DocumentModel.Transition]._cuteInside(address, self)

  @allNodes.GET
  def _getAllNodes(self) -> QList[DocumentModel.Node]:
    """
    Reads Qt's data member 'QList<DocumentModel::Node *>
    DocumentModel::ScxmlDocument::allNodes' in place: what it gives stands
    for the member itself, and a change made through it changes this
    DocumentModel::ScxmlDocument. It keeps this object alive while it is
    held.
    """
    #  reads the data member QList<Node *>
    #      DocumentModel::ScxmlDocument::allNodes
    address = self.uglySide.call(
        'ritual_get_13DocumentModel13ScxmlDocument8allNodes',
    )
    return QList[DocumentModel.Node]._cuteInside(address, self)

  @allSubDocuments.GET
  def _getAllSubDocuments(self) -> QList[ScxmlDocument]:
    """
    Reads Qt's data member 'QList<DocumentModel::ScxmlDocument *>
    DocumentModel::ScxmlDocument::allSubDocuments' in place: what it gives
    stands for the member itself, and a change made through it changes this
    DocumentModel::ScxmlDocument. It keeps this object alive while it is
    held.
    """
    #  reads the data member QList<ScxmlDocument *>
    #      DocumentModel::ScxmlDocument::allSubDocuments
    address = self.uglySide.call(
        'ritual_get_13DocumentModel13ScxmlDocument15allSubDocuments',
    )
    return QList[ScxmlDocument]._cuteInside(address, self)

  @isVerified.GET
  def _getIsVerified(self) -> bool:
    """
    Reads Qt's data member 'bool DocumentModel::ScxmlDocument::isVerified'.
    """
    #  reads the data member bool DocumentModel::ScxmlDocument::isVerified
    return self.uglySide.call(
        'ritual_get_13DocumentModel13ScxmlDocument10isVerified',
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @root.SET
  def _setRoot(self, value: DocumentModel.Scxml) -> None:
    """
    Writes Qt's data member 'DocumentModel::Scxml *
    DocumentModel::ScxmlDocument::root'. Anything but what the member holds
    is refused with 'TypeException'.
    """
    if not isinstance(value, (DocumentModel.Scxml, NoneType)):
      raise TypeException('root', value, DocumentModel.Scxml, NoneType)
    #  writes the data member Scxml * DocumentModel::ScxmlDocument::root
    self.uglySide.call(
        'ritual_set_13DocumentModel13ScxmlDocument4root',
        self._addressOf(value),
    )

  @allStates.SET
  def _setAllStates(self, value: QList[DocumentModel.AbstractState]) -> None:
    """
    Writes Qt's data member 'QList<DocumentModel::AbstractState *>
    DocumentModel::ScxmlDocument::allStates'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    if isinstance(value, (list, tuple)):
      value = QList[DocumentModel.AbstractState](value)
    if not isinstance(value, QList[DocumentModel.AbstractState]):
      raise TypeException(
          'allStates', value, QList[DocumentModel.AbstractState])
    #  writes the data member QList<AbstractState *>
    #      DocumentModel::ScxmlDocument::allStates
    self.uglySide.call(
        'ritual_set_13DocumentModel13ScxmlDocument9allStates',
        self._valueOf(value),
    )

  @allTransitions.SET
  def _setAllTransitions(
      self,
      value: QList[DocumentModel.Transition],
  ) -> None:
    """
    Writes Qt's data member 'QList<DocumentModel::Transition *>
    DocumentModel::ScxmlDocument::allTransitions'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if isinstance(value, (list, tuple)):
      value = QList[DocumentModel.Transition](value)
    if not isinstance(value, QList[DocumentModel.Transition]):
      raise TypeException(
          'allTransitions', value, QList[DocumentModel.Transition])
    #  writes the data member QList<Transition *>
    #      DocumentModel::ScxmlDocument::allTransitions
    self.uglySide.call(
        'ritual_set_13DocumentModel13ScxmlDocument14allTransitions',
        self._valueOf(value),
    )

  @allNodes.SET
  def _setAllNodes(self, value: QList[DocumentModel.Node]) -> None:
    """
    Writes Qt's data member 'QList<DocumentModel::Node *>
    DocumentModel::ScxmlDocument::allNodes'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    if isinstance(value, (list, tuple)):
      value = QList[DocumentModel.Node](value)
    if not isinstance(value, QList[DocumentModel.Node]):
      raise TypeException('allNodes', value, QList[DocumentModel.Node])
    #  writes the data member QList<Node *>
    #      DocumentModel::ScxmlDocument::allNodes
    self.uglySide.call(
        'ritual_set_13DocumentModel13ScxmlDocument8allNodes',
        self._valueOf(value),
    )

  @allSubDocuments.SET
  def _setAllSubDocuments(self, value: QList[ScxmlDocument]) -> None:
    """
    Writes Qt's data member 'QList<DocumentModel::ScxmlDocument *>
    DocumentModel::ScxmlDocument::allSubDocuments'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if isinstance(value, (list, tuple)):
      value = QList[ScxmlDocument](value)
    if not isinstance(value, QList[ScxmlDocument]):
      raise TypeException('allSubDocuments', value, QList[ScxmlDocument])
    #  writes the data member QList<ScxmlDocument *>
    #      DocumentModel::ScxmlDocument::allSubDocuments
    self.uglySide.call(
        'ritual_set_13DocumentModel13ScxmlDocument15allSubDocuments',
        self._valueOf(value),
    )

  @isVerified.SET
  def _setIsVerified(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool DocumentModel::ScxmlDocument::isVerified'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('isVerified', value, bool)
    #  writes the data member bool DocumentModel::ScxmlDocument::isVerified
    self.uglySide.call(
        'ritual_set_13DocumentModel13ScxmlDocument10isVerified', value,
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __copy__(self) -> ScxmlDocument:
    """
    Gives a new DocumentModel::ScxmlDocument made by Qt's copy constructor: a
    C++ DocumentModel::ScxmlDocument of its own, which Python owns, holding
    what this one holds.
    """
    return ScxmlDocument(self)

  def __deepcopy__(self, memo: dict) -> ScxmlDocument:
    """As '__copy__': C++ copies a DocumentModel::ScxmlDocument whole."""
    return ScxmlDocument(self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload(str)
  def __init__(self, fileName: str) -> None:
    """
    Notes what was given, for Qt's
    'DocumentModel::ScxmlDocument::ScxmlDocument(const QString &fileName)',
    which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/documentmodel-scxmldocument.html#ScxmlDocument

    Parameters
    ----------

    fileName : str
      Passed on as it is: a QString is made of it for the call.
    """
    #  DocumentModel::ScxmlDocument::ScxmlDocument(const QString &fileName)
    self._noteCreation(ScxmlDocument, lambda: Rituals.callFrom(
        'QtScxml', 'ritual_ZN13DocumentModel13ScxmlDocumentC1ERK7QString',
        fileName,
    ))

  @overload(THIS)
  def __init__(self, other: ScxmlDocument) -> None:
    """
    Notes what was given, for Qt's
    'DocumentModel::ScxmlDocument::ScxmlDocument(const
    DocumentModel::ScxmlDocument &other)', which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/documentmodel-scxmldocument.html#ScxmlDocument

    Parameters
    ----------

    other : ScxmlDocument
      Passed on as a value: Qt reads the C++ DocumentModel::ScxmlDocument,
      which stays Python's own.
    """
    #  DocumentModel::ScxmlDocument::ScxmlDocument(const
    #      DocumentModel::ScxmlDocument &other)
    self._noteCreation(ScxmlDocument, lambda: Rituals.callFrom(
        'QtScxml', 'ritual_ZN13DocumentModel13ScxmlDocumentC1ERKS0_',
        self._valueOf(other),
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

  @overload(
      WAIT['DocumentModel.StateContainer'], DocumentModel.State.Type,
      WAIT['DocumentModel.XmlLocation'],
  )
  @overload(
      NoneType, DocumentModel.State.Type, WAIT['DocumentModel.XmlLocation'],
  )
  def newState(
      self,
      parent: Optional[DocumentModel.StateContainer],
      type: DocumentModel.State.Type,
      xmlLocation: DocumentModel.XmlLocation,
  ) -> Optional[DocumentModel.State]:
    """
    Calls Qt's 'State *DocumentModel::ScxmlDocument::newState(StateContainer
    *parent, State::Type type, const XmlLocation &xmlLocation)'.

    Qt's own words:
    https://doc.qt.io/qt-6/documentmodel-scxmldocument.html#newState

    Parameters
    ----------

    parent : Optional[DocumentModel.StateContainer]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    type : DocumentModel.State.Type
      Passed on as its number.

    xmlLocation : DocumentModel.XmlLocation
      Passed on as a value: Qt reads the C++ DocumentModel::XmlLocation,
      which stays Python's own.

    Returns
    -------

    Optional[DocumentModel.State]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  State *DocumentModel::ScxmlDocument::newState(StateContainer *parent,
    #      State::Type type, const XmlLocation &xmlLocation)
    address = self.uglySide.call(
        'ritual_ZN13DocumentModel13ScxmlDocument8newStateEPNS_14StateContai'
        'nerENS_5State4TypeERKNS_11XmlLocationE',
        self._addressOf(parent), type.value, self._valueOf(xmlLocation),
    )
    return DocumentModel.State._cuteAt(address)

  @overload(
      WAIT['DocumentModel.StateContainer'],
      WAIT['DocumentModel.XmlLocation'],
  )
  @overload(NoneType, WAIT['DocumentModel.XmlLocation'])
  def newHistoryState(
      self,
      parent: Optional[DocumentModel.StateContainer],
      xmlLocation: DocumentModel.XmlLocation,
  ) -> Optional[DocumentModel.HistoryState]:
    """
    Calls Qt's 'HistoryState
    *DocumentModel::ScxmlDocument::newHistoryState(StateContainer *parent,
    const XmlLocation &xmlLocation)'.

    Qt's own words:
    https://doc.qt.io/qt-6/documentmodel-scxmldocument.html#newHistoryState

    Parameters
    ----------

    parent : Optional[DocumentModel.StateContainer]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    xmlLocation : DocumentModel.XmlLocation
      Passed on as a value: Qt reads the C++ DocumentModel::XmlLocation,
      which stays Python's own.

    Returns
    -------

    Optional[DocumentModel.HistoryState]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  HistoryState
    #      *DocumentModel::ScxmlDocument::newHistoryState(StateContainer
    #      *parent, const XmlLocation &xmlLocation)
    address = self.uglySide.call(
        'ritual_ZN13DocumentModel13ScxmlDocument15newHistoryStateEPNS_14Sta'
        'teContainerERKNS_11XmlLocationE',
        self._addressOf(parent), self._valueOf(xmlLocation),
    )
    return DocumentModel.HistoryState._cuteAt(address)

  @overload(
      WAIT['DocumentModel.StateContainer'],
      WAIT['DocumentModel.XmlLocation'],
  )
  @overload(NoneType, WAIT['DocumentModel.XmlLocation'])
  def newTransition(
      self,
      parent: Optional[DocumentModel.StateContainer],
      xmlLocation: DocumentModel.XmlLocation,
  ) -> Optional[DocumentModel.Transition]:
    """
    Calls Qt's 'Transition
    *DocumentModel::ScxmlDocument::newTransition(StateContainer *parent,
    const XmlLocation &xmlLocation)'.

    Qt's own words:
    https://doc.qt.io/qt-6/documentmodel-scxmldocument.html#newTransition

    Parameters
    ----------

    parent : Optional[DocumentModel.StateContainer]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    xmlLocation : DocumentModel.XmlLocation
      Passed on as a value: Qt reads the C++ DocumentModel::XmlLocation,
      which stays Python's own.

    Returns
    -------

    Optional[DocumentModel.Transition]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  Transition *DocumentModel::ScxmlDocument::newTransition(StateContainer
    #      *parent, const XmlLocation &xmlLocation)
    address = self.uglySide.call(
        'ritual_ZN13DocumentModel13ScxmlDocument13newTransitionEPNS_14State'
        'ContainerERKNS_11XmlLocationE',
        self._addressOf(parent), self._valueOf(xmlLocation),
    )
    return DocumentModel.Transition._cuteAt(address)

  @overload(int)
  @overload(NoneType)
  def newSequence(self, container: Optional[int]) -> Optional[int]:
    """
    Calls Qt's 'InstructionSequence
    *DocumentModel::ScxmlDocument::newSequence(InstructionSequences
    *container)'.

    Qt's own words:
    https://doc.qt.io/qt-6/documentmodel-scxmldocument.html#newSequence

    Parameters
    ----------

    container : Optional[int]
      The address of a 'DocumentModel::InstructionSequences', which no cute
      class stands for, as a number: an int, passed on as it is. None is
      passed on as no address.

    Returns
    -------

    Optional[int]
      The address Qt gave back, a 'DocumentModel::InstructionSequence *', as
      a number; None when Qt gave back no address.
    """
    #  InstructionSequence
    #      *DocumentModel::ScxmlDocument::newSequence(InstructionSequences
    #      *container)
    return self.uglySide.call(
        'ritual_ZN13DocumentModel13ScxmlDocument11newSequenceEP5QListIPS1_I'
        'PNS_11InstructionEEE',
        container,
    )

  @staticmethod
  def newNode(*__, **_) -> Never:
    """
    Qt's 'DocumentModel::ScxmlDocument::newNode': a template: a pattern and
    no single function.
    """
    raise NotImplementedError(
        "'DocumentModel.ScxmlDocument.newNode' has no cute function yet. "
        "Qt's 'DocumentModel::ScxmlDocument::newNode': a template: a "
        "pattern and no single function.")


#  Qt's 'QList<DocumentModel::ScxmlDocument *>': the list of
#  DocumentModel::ScxmlDocument, which 'QList[ScxmlDocument]' gives. It is
#  made here, so that there is one as soon as there can be a
#  DocumentModel::ScxmlDocument.
QList.createSpecialization(
    ScxmlDocument, 'address',
    make='ritual_list_make_DocumentModel__ScxmlDocument_ptr',
    add='ritual_list_add_DocumentModel__ScxmlDocument_ptr',
    size='ritual_list_size_DocumentModel__ScxmlDocument_ptr',
    at='ritual_list_at_DocumentModel__ScxmlDocument_ptr',
    drop='ritual_list_drop_DocumentModel__ScxmlDocument_ptr',
)
