"""
DocumentModel::Scxml binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtScxml/6.12.0/QtScxml/private/qscxmlcompiler_p.h, Qt 6.12.0. Changes made
#  here are lost.
#
#  Qt means DocumentModel::Scxml to be private: it declares the class in a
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


class Scxml(DocumentModel.StateContainer, DocumentModel.Node):
  """
  The cute side of Qt's DocumentModel::Scxml: a plain Python object standing
  in front of one C++ DocumentModel::Scxml.

  It is built on the cute 'DocumentModel::StateContainer', as Qt's
  DocumentModel::Scxml is built on Qt's DocumentModel::StateContainer, and
  has everything that class has. It is built on the cute
  'DocumentModel::Node' as well, as Qt's DocumentModel::Scxml is built on
  Qt's DocumentModel::Node too, and has everything that class has.

  What exists
  -----------

  Every function of Qt's DocumentModel::Scxml that has a ritual and that
  Python can call so far, 3 names in all: 'add', 'asScxml', 'accept'. It can
  be made from Python, in 1 way; see '__init__'. The data members of Qt's
  DocumentModel::Scxml that Python can read are attributes, 10 in all:
  'initial', 'name', 'dataModel', 'cppDataModelClassName',
  'cppDataModelHeaderName', 'binding', 'children', 'dataElements',
  'initialSetup', 'initialTransition'; see the section 'NAMESPACE'.

  What to expect
  --------------

  - The C++ DocumentModel::Scxml is created at the first use, not by
    'DocumentModel::Scxml(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++ DocumentModel::Scxml.
  """

  #  The enums Qt writes inside DocumentModel::Scxml, each a class in here as
  #  in C++, and the names Qt has for the combinations of its flags enums.

  class BindingMethod(CuteNum):
    """
    The enum 'DocumentModel::Scxml::BindingMethod' of Qt, with the 2 names Qt
    gives in it.
    """

    EarlyBinding = Kee[int](0)
    LateBinding = Kee[int](1)

  class DataModelType(CuteNum):
    """
    The enum 'DocumentModel::Scxml::DataModelType' of Qt, with the 3 names Qt
    gives in it.
    """

    NullDataModel = Kee[int](0)
    JSDataModel = Kee[int](1)
    CppDataModel = Kee[int](2)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'DocumentModel::Scxml'

  #  Qt's DocumentModel::Scxml is built on more than one class. The part of a
  #  C++ DocumentModel::Scxml that belongs to a class after the first begins
  #  somewhere inside the object, and the ritual named for that class gives
  #  where; see 'CuteMixin._addressAs'.
  __cast_rituals__ = {
      'DocumentModel::Node':
          'ritual_cast_DocumentModel_Scxml_DocumentModel_Node',
  }

  #  What C++ makes a DocumentModel::Scxml of, unasked, where a
  #  DocumentModel::Scxml is taken: the one argument of each constructor Qt
  #  does not declare 'explicit'. A call given one of these where a
  #  DocumentModel::Scxml is taken makes one of it; see 'CuteSpace'.
  __implicit_from__ = ('DocumentModel.XmlLocation',)

  #  A C++ DocumentModel::Scxml Python makes is of a C++ class of ours, in
  #  which Python can take functions over. This ritual hands one over; see
  #  'CuteMixin._takeOver'.
  __take_ritual__ = 'ritual_take_DocumentModel_Scxml'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's DocumentModel::Scxml, each read and written by
  #  rituals of its own. A member that is a value of a class is read in
  #  place: what reading it gives stands for the member itself, so a change
  #  made through it changes this object, as in C++. One that cannot be
  #  changed has no function writing it, and writing it is refused.
  initial = Field()
  name = Field()
  dataModel = Field()
  cppDataModelClassName = Field()
  cppDataModelHeaderName = Field()
  binding = Field()
  children = Field()
  dataElements = Field()
  initialSetup = Field()
  initialTransition = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @initial.GET
  def _getInitial(self) -> QStringList:
    """
    Reads Qt's data member 'QStringList DocumentModel::Scxml::initial' in
    place: what it gives stands for the member itself, and a change made
    through it changes this DocumentModel::Scxml. It keeps this object alive
    while it is held.
    """
    #  reads the data member QStringList DocumentModel::Scxml::initial
    address = self.uglySide.call('ritual_get_13DocumentModel5Scxml7initial')
    return QStringList._cuteInside(address, self)

  @name.GET
  def _getName(self) -> str:
    """
    Reads Qt's data member 'QString DocumentModel::Scxml::name'.
    """
    #  reads the data member QString DocumentModel::Scxml::name
    return self.uglySide.call('ritual_get_13DocumentModel5Scxml4name')

  @dataModel.GET
  def _getDataModel(self) -> DataModelType:
    """
    Reads Qt's data member 'DocumentModel::Scxml::DataModelType
    DocumentModel::Scxml::dataModel'.
    """
    #  reads the data member DataModelType DocumentModel::Scxml::dataModel
    return Scxml.DataModelType(self.uglySide.call(
        'ritual_get_13DocumentModel5Scxml9dataModel',
    ))

  @cppDataModelClassName.GET
  def _getCppDataModelClassName(self) -> str:
    """
    Reads Qt's data member 'QString
    DocumentModel::Scxml::cppDataModelClassName'.
    """
    #  reads the data member QString
    #      DocumentModel::Scxml::cppDataModelClassName
    return self.uglySide.call(
        'ritual_get_13DocumentModel5Scxml21cppDataModelClassName',
    )

  @cppDataModelHeaderName.GET
  def _getCppDataModelHeaderName(self) -> str:
    """
    Reads Qt's data member 'QString
    DocumentModel::Scxml::cppDataModelHeaderName'.
    """
    #  reads the data member QString
    #      DocumentModel::Scxml::cppDataModelHeaderName
    return self.uglySide.call(
        'ritual_get_13DocumentModel5Scxml22cppDataModelHeaderName',
    )

  @binding.GET
  def _getBinding(self) -> BindingMethod:
    """
    Reads Qt's data member 'DocumentModel::Scxml::BindingMethod
    DocumentModel::Scxml::binding'.
    """
    #  reads the data member BindingMethod DocumentModel::Scxml::binding
    return Scxml.BindingMethod(self.uglySide.call(
        'ritual_get_13DocumentModel5Scxml7binding',
    ))

  @children.GET
  def _getChildren(self) -> QList[DocumentModel.StateOrTransition]:
    """
    Reads Qt's data member 'QList<DocumentModel::StateOrTransition *>
    DocumentModel::Scxml::children' in place: what it gives stands for the
    member itself, and a change made through it changes this
    DocumentModel::Scxml. It keeps this object alive while it is held.
    """
    #  reads the data member QList<StateOrTransition *>
    #      DocumentModel::Scxml::children
    address = self.uglySide.call('ritual_get_13DocumentModel5Scxml8children')
    return QList[DocumentModel.StateOrTransition]._cuteInside(address, self)

  @dataElements.GET
  def _getDataElements(self) -> QList[DocumentModel.DataElement]:
    """
    Reads Qt's data member 'QList<DocumentModel::DataElement *>
    DocumentModel::Scxml::dataElements' in place: what it gives stands for
    the member itself, and a change made through it changes this
    DocumentModel::Scxml. It keeps this object alive while it is held.
    """
    #  reads the data member QList<DataElement *>
    #      DocumentModel::Scxml::dataElements
    address = self.uglySide.call(
        'ritual_get_13DocumentModel5Scxml12dataElements',
    )
    return QList[DocumentModel.DataElement]._cuteInside(address, self)

  @initialSetup.GET
  def _getInitialSetup(self) -> QList[DocumentModel.Instruction]:
    """
    Reads Qt's data member 'DocumentModel::InstructionSequence
    DocumentModel::Scxml::initialSetup' in place: what it gives stands for
    the member itself, and a change made through it changes this
    DocumentModel::Scxml. It keeps this object alive while it is held.
    """
    #  reads the data member InstructionSequence
    #      DocumentModel::Scxml::initialSetup
    address = self.uglySide.call(
        'ritual_get_13DocumentModel5Scxml12initialSetup',
    )
    return QList[DocumentModel.Instruction]._cuteInside(address, self)

  @initialTransition.GET
  def _getInitialTransition(self) -> Optional[DocumentModel.Transition]:
    """
    Reads Qt's data member 'DocumentModel::Transition *
    DocumentModel::Scxml::initialTransition'.
    """
    #  reads the data member Transition *
    #      DocumentModel::Scxml::initialTransition
    address = self.uglySide.call(
        'ritual_get_13DocumentModel5Scxml17initialTransition',
    )
    return DocumentModel.Transition._cuteAt(address)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @initial.SET
  def _setInitial(self, value: QStringList) -> None:
    """
    Writes Qt's data member 'QStringList DocumentModel::Scxml::initial'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if isinstance(value, (list, tuple)):
      value = QStringList(value)
    if not isinstance(value, QStringList):
      raise TypeException('initial', value, QStringList)
    #  writes the data member QStringList DocumentModel::Scxml::initial
    self.uglySide.call(
        'ritual_set_13DocumentModel5Scxml7initial', self._valueOf(value),
    )

  @name.SET
  def _setName(self, value: str) -> None:
    """
    Writes Qt's data member 'QString DocumentModel::Scxml::name'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, str):
      raise TypeException('name', value, str)
    #  writes the data member QString DocumentModel::Scxml::name
    self.uglySide.call('ritual_set_13DocumentModel5Scxml4name', value)

  @dataModel.SET
  def _setDataModel(self, value: DataModelType) -> None:
    """
    Writes Qt's data member 'DocumentModel::Scxml::DataModelType
    DocumentModel::Scxml::dataModel'. Anything but what the member holds is
    refused with 'TypeException'.
    """
    if not isinstance(value, Scxml.DataModelType):
      raise TypeException('dataModel', value, Scxml.DataModelType)
    #  writes the data member DataModelType DocumentModel::Scxml::dataModel
    self.uglySide.call(
        'ritual_set_13DocumentModel5Scxml9dataModel', value.value,
    )

  @cppDataModelClassName.SET
  def _setCppDataModelClassName(self, value: str) -> None:
    """
    Writes Qt's data member 'QString
    DocumentModel::Scxml::cppDataModelClassName'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, str):
      raise TypeException('cppDataModelClassName', value, str)
    #  writes the data member QString
    #      DocumentModel::Scxml::cppDataModelClassName
    self.uglySide.call(
        'ritual_set_13DocumentModel5Scxml21cppDataModelClassName', value,
    )

  @cppDataModelHeaderName.SET
  def _setCppDataModelHeaderName(self, value: str) -> None:
    """
    Writes Qt's data member 'QString
    DocumentModel::Scxml::cppDataModelHeaderName'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, str):
      raise TypeException('cppDataModelHeaderName', value, str)
    #  writes the data member QString
    #      DocumentModel::Scxml::cppDataModelHeaderName
    self.uglySide.call(
        'ritual_set_13DocumentModel5Scxml22cppDataModelHeaderName', value,
    )

  @binding.SET
  def _setBinding(self, value: BindingMethod) -> None:
    """
    Writes Qt's data member 'DocumentModel::Scxml::BindingMethod
    DocumentModel::Scxml::binding'. Anything but what the member holds is
    refused with 'TypeException'.
    """
    if not isinstance(value, Scxml.BindingMethod):
      raise TypeException('binding', value, Scxml.BindingMethod)
    #  writes the data member BindingMethod DocumentModel::Scxml::binding
    self.uglySide.call(
        'ritual_set_13DocumentModel5Scxml7binding', value.value,
    )

  @children.SET
  def _setChildren(
      self,
      value: QList[DocumentModel.StateOrTransition],
  ) -> None:
    """
    Writes Qt's data member 'QList<DocumentModel::StateOrTransition *>
    DocumentModel::Scxml::children'. Anything but what the member holds is
    refused with 'TypeException'.
    """
    if isinstance(value, (list, tuple)):
      value = QList[DocumentModel.StateOrTransition](value)
    if not isinstance(value, QList[DocumentModel.StateOrTransition]):
      raise TypeException(
          'children', value, QList[DocumentModel.StateOrTransition])
    #  writes the data member QList<StateOrTransition *>
    #      DocumentModel::Scxml::children
    self.uglySide.call(
        'ritual_set_13DocumentModel5Scxml8children', self._valueOf(value),
    )

  @dataElements.SET
  def _setDataElements(
      self,
      value: QList[DocumentModel.DataElement],
  ) -> None:
    """
    Writes Qt's data member 'QList<DocumentModel::DataElement *>
    DocumentModel::Scxml::dataElements'. Anything but what the member holds
    is refused with 'TypeException'.
    """
    if isinstance(value, (list, tuple)):
      value = QList[DocumentModel.DataElement](value)
    if not isinstance(value, QList[DocumentModel.DataElement]):
      raise TypeException(
          'dataElements', value, QList[DocumentModel.DataElement])
    #  writes the data member QList<DataElement *>
    #      DocumentModel::Scxml::dataElements
    self.uglySide.call(
        'ritual_set_13DocumentModel5Scxml12dataElements',
        self._valueOf(value),
    )

  @initialSetup.SET
  def _setInitialSetup(
      self,
      value: QList[DocumentModel.Instruction],
  ) -> None:
    """
    Writes Qt's data member 'DocumentModel::InstructionSequence
    DocumentModel::Scxml::initialSetup'. Anything but what the member holds
    is refused with 'TypeException'.
    """
    if isinstance(value, (list, tuple)):
      value = QList[DocumentModel.Instruction](value)
    if not isinstance(value, QList[DocumentModel.Instruction]):
      raise TypeException(
          'initialSetup', value, QList[DocumentModel.Instruction])
    #  writes the data member InstructionSequence
    #      DocumentModel::Scxml::initialSetup
    self.uglySide.call(
        'ritual_set_13DocumentModel5Scxml12initialSetup',
        self._valueOf(value),
    )

  @initialTransition.SET
  def _setInitialTransition(self, value: DocumentModel.Transition) -> None:
    """
    Writes Qt's data member 'DocumentModel::Transition *
    DocumentModel::Scxml::initialTransition'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    if not isinstance(value, (DocumentModel.Transition, NoneType)):
      raise TypeException(
          'initialTransition', value, DocumentModel.Transition, NoneType)
    #  writes the data member Transition *
    #      DocumentModel::Scxml::initialTransition
    self.uglySide.call(
        'ritual_set_13DocumentModel5Scxml17initialTransition',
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
    Notes what was given, for Qt's 'DocumentModel::Scxml::Scxml(const
    XmlLocation &xmlLocation)', which is called at the first use.

    Qt's own words: https://doc.qt.io/qt-6/documentmodel-scxml.html#Scxml

    Parameters
    ----------

    xmlLocation : DocumentModel.XmlLocation
      Passed on as a value: Qt reads the C++ DocumentModel::XmlLocation,
      which stays Python's own.
    """
    #  DocumentModel::Scxml::Scxml(const XmlLocation &xmlLocation)
    self._noteCreation(Scxml, lambda: Rituals.call(
        'ritual_ZN13DocumentModel5ScxmlC1ERKNS_11XmlLocationE',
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

  @overload(WAIT['DocumentModel.StateOrTransition'])
  @overload(NoneType)
  def add(self, s: Optional[DocumentModel.StateOrTransition]) -> None:
    """
    Calls Qt's 'void DocumentModel::Scxml::add(StateOrTransition *s)'.

    Qt's own words: https://doc.qt.io/qt-6/documentmodel-scxml.html#add

    Parameters
    ----------

    s : Optional[DocumentModel.StateOrTransition]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void DocumentModel::Scxml::add(StateOrTransition *s)
    ritual = 'ritual_ZN13DocumentModel5Scxml3addEPNS_17StateOrTransitionE'
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZN13DocumentModel5Scxml3addEPNS_17StateOrTransitionE')
    self.uglySide.call(
        ritual, self._addressOf(s, 'DocumentModel::StateOrTransition'),
    )

  def asScxml(self) -> Optional[Scxml]:
    """
    Calls Qt's 'Scxml *DocumentModel::Scxml::asScxml()'.

    Qt's own words: https://doc.qt.io/qt-6/documentmodel-scxml.html#asScxml

    Returns
    -------

    Optional[Scxml]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  Scxml *DocumentModel::Scxml::asScxml()
    ritual = 'ritual_ZN13DocumentModel5Scxml7asScxmlEv'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZN13DocumentModel5Scxml7asScxmlEv'
    address = self.uglySide.call(ritual)
    return Scxml._cuteAt(address)

  @overload(WAIT['DocumentModel.NodeVisitor'])
  @overload(NoneType)
  def accept(self, visitor: Optional[DocumentModel.NodeVisitor]) -> None:
    """
    Calls Qt's 'void DocumentModel::Scxml::accept(NodeVisitor *visitor)'.

    Qt's own words: https://doc.qt.io/qt-6/documentmodel-scxml.html#accept

    Parameters
    ----------

    visitor : Optional[DocumentModel.NodeVisitor]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void DocumentModel::Scxml::accept(NodeVisitor *visitor)
    ritual = 'ritual_ZN13DocumentModel5Scxml6acceptEPNS_11NodeVisitorE'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZN13DocumentModel5Scxml6acceptEPNS_11NodeVisitorE'
    self.uglySide.call(ritual, self._addressOf(visitor))
