"""
DocumentModel::Invoke binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtScxml/6.12.0/QtScxml/private/qscxmlcompiler_p.h, Qt 6.12.0. Changes made
#  here are lost.
#
#  Qt means DocumentModel::Invoke to be private: it declares the class in a
#  header it calls private. cutienator does not care. Qt hands objects of the
#  class out all the same, and a class we are handed is a class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.waitaminute import TypeException

from ..cute import WAIT
from ..occult import Rituals
from ..QtCore import QList, QStringList
from . import DocumentModel

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Optional

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class Invoke(DocumentModel.Instruction):
  """
  The cute side of Qt's DocumentModel::Invoke: a plain Python object standing
  in front of one C++ DocumentModel::Invoke.

  It is built on the cute 'DocumentModel::Instruction', as Qt's
  DocumentModel::Invoke is built on Qt's DocumentModel::Instruction, and has
  everything that class has.

  What exists
  -----------

  Every function of Qt's DocumentModel::Invoke that has a ritual and that
  Python can call so far, 2 names in all: 'asInvoke', 'accept'. It can be
  made from Python, in 1 way; see '__init__'. The data members of Qt's
  DocumentModel::Invoke that Python can read are attributes, 10 in all:
  'type', 'typeexpr', 'src', 'srcexpr', 'id', 'idLocation', 'namelist',
  'autoforward', 'params', 'finalize'; see the section 'NAMESPACE'.

  What to expect
  --------------

  - The C++ DocumentModel::Invoke is created at the first use, not by
    'DocumentModel::Invoke(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++ DocumentModel::Invoke.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'DocumentModel::Invoke'

  #  What C++ makes a DocumentModel::Invoke of, unasked, where a
  #  DocumentModel::Invoke is taken: the one argument of each constructor Qt
  #  does not declare 'explicit'. A call given one of these where a
  #  DocumentModel::Invoke is taken makes one of it; see 'CuteSpace'.
  __implicit_from__ = ('DocumentModel.XmlLocation',)

  #  A C++ DocumentModel::Invoke Python makes is of a C++ class of ours, in
  #  which Python can take functions over. This ritual hands one over; see
  #  'CuteMixin._takeOver'.
  __take_ritual__ = 'ritual_take_DocumentModel_Invoke'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's DocumentModel::Invoke, each read and written by
  #  rituals of its own. A member that is a value of a class is read in
  #  place: what reading it gives stands for the member itself, so a change
  #  made through it changes this object, as in C++. One that cannot be
  #  changed has no function writing it, and writing it is refused.
  type = Field()
  typeexpr = Field()
  src = Field()
  srcexpr = Field()
  id = Field()
  idLocation = Field()
  namelist = Field()
  autoforward = Field()
  params = Field()
  finalize = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @type.GET
  def _getType(self) -> str:
    """
    Reads Qt's data member 'QString DocumentModel::Invoke::type'.
    """
    #  reads the data member QString DocumentModel::Invoke::type
    return self.uglySide.call('ritual_get_13DocumentModel6Invoke4type')

  @typeexpr.GET
  def _getTypeexpr(self) -> str:
    """
    Reads Qt's data member 'QString DocumentModel::Invoke::typeexpr'.
    """
    #  reads the data member QString DocumentModel::Invoke::typeexpr
    return self.uglySide.call('ritual_get_13DocumentModel6Invoke8typeexpr')

  @src.GET
  def _getSrc(self) -> str:
    """
    Reads Qt's data member 'QString DocumentModel::Invoke::src'.
    """
    #  reads the data member QString DocumentModel::Invoke::src
    return self.uglySide.call('ritual_get_13DocumentModel6Invoke3src')

  @srcexpr.GET
  def _getSrcexpr(self) -> str:
    """
    Reads Qt's data member 'QString DocumentModel::Invoke::srcexpr'.
    """
    #  reads the data member QString DocumentModel::Invoke::srcexpr
    return self.uglySide.call('ritual_get_13DocumentModel6Invoke7srcexpr')

  @id.GET
  def _getId(self) -> str:
    """
    Reads Qt's data member 'QString DocumentModel::Invoke::id'.
    """
    #  reads the data member QString DocumentModel::Invoke::id
    return self.uglySide.call('ritual_get_13DocumentModel6Invoke2id')

  @idLocation.GET
  def _getIdLocation(self) -> str:
    """
    Reads Qt's data member 'QString DocumentModel::Invoke::idLocation'.
    """
    #  reads the data member QString DocumentModel::Invoke::idLocation
    return self.uglySide.call(
        'ritual_get_13DocumentModel6Invoke10idLocation',
    )

  @namelist.GET
  def _getNamelist(self) -> QStringList:
    """
    Reads Qt's data member 'QStringList DocumentModel::Invoke::namelist' in
    place: what it gives stands for the member itself, and a change made
    through it changes this DocumentModel::Invoke. It keeps this object alive
    while it is held.
    """
    #  reads the data member QStringList DocumentModel::Invoke::namelist
    address = self.uglySide.call(
        'ritual_get_13DocumentModel6Invoke8namelist',
    )
    return QStringList._cuteInside(address, self)

  @autoforward.GET
  def _getAutoforward(self) -> bool:
    """
    Reads Qt's data member 'bool DocumentModel::Invoke::autoforward'.
    """
    #  reads the data member bool DocumentModel::Invoke::autoforward
    return self.uglySide.call(
        'ritual_get_13DocumentModel6Invoke11autoforward',
    )

  @params.GET
  def _getParams(self) -> QList[DocumentModel.Param]:
    """
    Reads Qt's data member 'QList<DocumentModel::Param *>
    DocumentModel::Invoke::params' in place: what it gives stands for the
    member itself, and a change made through it changes this
    DocumentModel::Invoke. It keeps this object alive while it is held.
    """
    #  reads the data member QList<Param *> DocumentModel::Invoke::params
    address = self.uglySide.call('ritual_get_13DocumentModel6Invoke6params')
    return QList[DocumentModel.Param]._cuteInside(address, self)

  @finalize.GET
  def _getFinalize(self) -> QList[DocumentModel.Instruction]:
    """
    Reads Qt's data member 'DocumentModel::InstructionSequence
    DocumentModel::Invoke::finalize' in place: what it gives stands for the
    member itself, and a change made through it changes this
    DocumentModel::Invoke. It keeps this object alive while it is held.
    """
    #  reads the data member InstructionSequence
    #      DocumentModel::Invoke::finalize
    address = self.uglySide.call(
        'ritual_get_13DocumentModel6Invoke8finalize',
    )
    return QList[DocumentModel.Instruction]._cuteInside(address, self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @type.SET
  def _setType(self, value: str) -> None:
    """
    Writes Qt's data member 'QString DocumentModel::Invoke::type'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, str):
      raise TypeException('type', value, str)
    #  writes the data member QString DocumentModel::Invoke::type
    self.uglySide.call('ritual_set_13DocumentModel6Invoke4type', value)

  @typeexpr.SET
  def _setTypeexpr(self, value: str) -> None:
    """
    Writes Qt's data member 'QString DocumentModel::Invoke::typeexpr'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, str):
      raise TypeException('typeexpr', value, str)
    #  writes the data member QString DocumentModel::Invoke::typeexpr
    self.uglySide.call('ritual_set_13DocumentModel6Invoke8typeexpr', value)

  @src.SET
  def _setSrc(self, value: str) -> None:
    """
    Writes Qt's data member 'QString DocumentModel::Invoke::src'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, str):
      raise TypeException('src', value, str)
    #  writes the data member QString DocumentModel::Invoke::src
    self.uglySide.call('ritual_set_13DocumentModel6Invoke3src', value)

  @srcexpr.SET
  def _setSrcexpr(self, value: str) -> None:
    """
    Writes Qt's data member 'QString DocumentModel::Invoke::srcexpr'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, str):
      raise TypeException('srcexpr', value, str)
    #  writes the data member QString DocumentModel::Invoke::srcexpr
    self.uglySide.call('ritual_set_13DocumentModel6Invoke7srcexpr', value)

  @id.SET
  def _setId(self, value: str) -> None:
    """
    Writes Qt's data member 'QString DocumentModel::Invoke::id'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, str):
      raise TypeException('id', value, str)
    #  writes the data member QString DocumentModel::Invoke::id
    self.uglySide.call('ritual_set_13DocumentModel6Invoke2id', value)

  @idLocation.SET
  def _setIdLocation(self, value: str) -> None:
    """
    Writes Qt's data member 'QString DocumentModel::Invoke::idLocation'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, str):
      raise TypeException('idLocation', value, str)
    #  writes the data member QString DocumentModel::Invoke::idLocation
    self.uglySide.call(
        'ritual_set_13DocumentModel6Invoke10idLocation', value,
    )

  @namelist.SET
  def _setNamelist(self, value: QStringList) -> None:
    """
    Writes Qt's data member 'QStringList DocumentModel::Invoke::namelist'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if isinstance(value, (list, tuple)):
      value = QStringList(value)
    if not isinstance(value, QStringList):
      raise TypeException('namelist', value, QStringList)
    #  writes the data member QStringList DocumentModel::Invoke::namelist
    self.uglySide.call(
        'ritual_set_13DocumentModel6Invoke8namelist', self._valueOf(value),
    )

  @autoforward.SET
  def _setAutoforward(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool DocumentModel::Invoke::autoforward'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('autoforward', value, bool)
    #  writes the data member bool DocumentModel::Invoke::autoforward
    self.uglySide.call(
        'ritual_set_13DocumentModel6Invoke11autoforward', value,
    )

  @params.SET
  def _setParams(self, value: QList[DocumentModel.Param]) -> None:
    """
    Writes Qt's data member 'QList<DocumentModel::Param *>
    DocumentModel::Invoke::params'. Anything but what the member holds is
    refused with 'TypeException'.
    """
    if isinstance(value, (list, tuple)):
      value = QList[DocumentModel.Param](value)
    if not isinstance(value, QList[DocumentModel.Param]):
      raise TypeException('params', value, QList[DocumentModel.Param])
    #  writes the data member QList<Param *> DocumentModel::Invoke::params
    self.uglySide.call(
        'ritual_set_13DocumentModel6Invoke6params', self._valueOf(value),
    )

  @finalize.SET
  def _setFinalize(self, value: QList[DocumentModel.Instruction]) -> None:
    """
    Writes Qt's data member 'DocumentModel::InstructionSequence
    DocumentModel::Invoke::finalize'. Anything but what the member holds is
    refused with 'TypeException'.
    """
    if isinstance(value, (list, tuple)):
      value = QList[DocumentModel.Instruction](value)
    if not isinstance(value, QList[DocumentModel.Instruction]):
      raise TypeException(
          'finalize', value, QList[DocumentModel.Instruction])
    #  writes the data member InstructionSequence
    #      DocumentModel::Invoke::finalize
    self.uglySide.call(
        'ritual_set_13DocumentModel6Invoke8finalize', self._valueOf(value),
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
    Notes what was given, for Qt's 'DocumentModel::Invoke::Invoke(const
    XmlLocation &xmlLocation)', which is called at the first use.

    Qt's own words: https://doc.qt.io/qt-6/documentmodel-invoke.html#Invoke

    Parameters
    ----------

    xmlLocation : DocumentModel.XmlLocation
      Passed on as a value: Qt reads the C++ DocumentModel::XmlLocation,
      which stays Python's own.
    """
    #  DocumentModel::Invoke::Invoke(const XmlLocation &xmlLocation)
    self._noteCreation(Invoke, lambda: Rituals.call(
        'ritual_ZN13DocumentModel6InvokeC1ERKNS_11XmlLocationE',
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

  def asInvoke(self) -> Optional[Invoke]:
    """
    Calls Qt's 'Invoke *DocumentModel::Invoke::asInvoke()'.

    Qt's own words: https://doc.qt.io/qt-6/documentmodel-invoke.html#asInvoke

    Returns
    -------

    Optional[Invoke]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  Invoke *DocumentModel::Invoke::asInvoke()
    ritual = 'ritual_ZN13DocumentModel6Invoke8asInvokeEv'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZN13DocumentModel6Invoke8asInvokeEv'
    address = self.uglySide.call(ritual)
    return Invoke._cuteAt(address)

  @overload(WAIT['DocumentModel.NodeVisitor'])
  @overload(NoneType)
  def accept(self, visitor: Optional[DocumentModel.NodeVisitor]) -> None:
    """
    Calls Qt's 'void DocumentModel::Invoke::accept(NodeVisitor *visitor)'.

    Qt's own words: https://doc.qt.io/qt-6/documentmodel-invoke.html#accept

    Parameters
    ----------

    visitor : Optional[DocumentModel.NodeVisitor]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void DocumentModel::Invoke::accept(NodeVisitor *visitor)
    ritual = 'ritual_ZN13DocumentModel6Invoke6acceptEPNS_11NodeVisitorE'
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZN13DocumentModel6Invoke6acceptEPNS_11NodeVisitorE')
    self.uglySide.call(ritual, self._addressOf(visitor))


#  Qt's 'QList<DocumentModel::Invoke *>': the list of DocumentModel::Invoke,
#  which 'QList[Invoke]' gives. It is made here, so that there is one as soon
#  as there can be a DocumentModel::Invoke.
QList.createKind(
    Invoke, 'address',
    make='ritual_list_make_DocumentModel__Invoke_ptr',
    add='ritual_list_add_DocumentModel__Invoke_ptr',
    size='ritual_list_size_DocumentModel__Invoke_ptr',
    at='ritual_list_at_DocumentModel__Invoke_ptr',
    drop='ritual_list_drop_DocumentModel__Invoke_ptr',
)
