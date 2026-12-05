"""
DocumentModel::Send binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtScxml/6.12.0/QtScxml/private/qscxmlcompiler_p.h, Qt 6.12.0. Changes made
#  here are lost.
#
#  Qt means DocumentModel::Send to be private: it declares the class in a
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


class Send(DocumentModel.Instruction):
  """
  The cute side of Qt's DocumentModel::Send: a plain Python object standing
  in front of one C++ DocumentModel::Send.

  It is built on the cute 'DocumentModel::Instruction', as Qt's
  DocumentModel::Send is built on Qt's DocumentModel::Instruction, and has
  everything that class has.

  What exists
  -----------

  Every function of Qt's DocumentModel::Send that has a ritual and that
  Python can call so far, 2 names in all: 'asSend', 'accept'. It can be made
  from Python, in 1 way; see '__init__'. The data members of Qt's
  DocumentModel::Send that Python can read are attributes, 14 in all:
  'event', 'eventexpr', 'type', 'typeexpr', 'target', 'targetexpr', 'id',
  'idLocation', 'delay', 'delayexpr', 'namelist', 'params', 'content',
  'contentexpr'; see the section 'NAMESPACE'.

  What to expect
  --------------

  - The C++ DocumentModel::Send is created at the first use, not by
    'DocumentModel::Send(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++ DocumentModel::Send.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'DocumentModel::Send'

  #  What C++ makes a DocumentModel::Send of, unasked, where a
  #  DocumentModel::Send is taken: the one argument of each constructor Qt
  #  does not declare 'explicit'. A call given one of these where a
  #  DocumentModel::Send is taken makes one of it; see 'CuteSpace'.
  __implicit_from__ = ('DocumentModel.XmlLocation',)

  #  A C++ DocumentModel::Send Python makes is of a Cute++ class, in which
  #  Python can take functions over. This ritual hands one over; see
  #  'CuteMixin._takeOver'.
  __take_ritual__ = 'ritual_take_DocumentModel_Send'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's DocumentModel::Send, each read and written by
  #  rituals of its own. A member that is a value of a class is read in
  #  place: what reading it gives stands for the member itself, so a change
  #  made through it changes this object, as in C++. One that cannot be
  #  changed has no function writing it, and writing it is refused.
  event = Field()
  eventexpr = Field()
  type = Field()
  typeexpr = Field()
  target = Field()
  targetexpr = Field()
  id = Field()
  idLocation = Field()
  delay = Field()
  delayexpr = Field()
  namelist = Field()
  params = Field()
  content = Field()
  contentexpr = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @event.GET
  def _getEvent(self) -> str:
    """
    Reads Qt's data member 'QString DocumentModel::Send::event'.
    """
    #  reads the data member QString DocumentModel::Send::event
    return self.uglySide.call('ritual_get_13DocumentModel4Send5event')

  @eventexpr.GET
  def _getEventexpr(self) -> str:
    """
    Reads Qt's data member 'QString DocumentModel::Send::eventexpr'.
    """
    #  reads the data member QString DocumentModel::Send::eventexpr
    return self.uglySide.call('ritual_get_13DocumentModel4Send9eventexpr')

  @type.GET
  def _getType(self) -> str:
    """
    Reads Qt's data member 'QString DocumentModel::Send::type'.
    """
    #  reads the data member QString DocumentModel::Send::type
    return self.uglySide.call('ritual_get_13DocumentModel4Send4type')

  @typeexpr.GET
  def _getTypeexpr(self) -> str:
    """
    Reads Qt's data member 'QString DocumentModel::Send::typeexpr'.
    """
    #  reads the data member QString DocumentModel::Send::typeexpr
    return self.uglySide.call('ritual_get_13DocumentModel4Send8typeexpr')

  @target.GET
  def _getTarget(self) -> str:
    """
    Reads Qt's data member 'QString DocumentModel::Send::target'.
    """
    #  reads the data member QString DocumentModel::Send::target
    return self.uglySide.call('ritual_get_13DocumentModel4Send6target')

  @targetexpr.GET
  def _getTargetexpr(self) -> str:
    """
    Reads Qt's data member 'QString DocumentModel::Send::targetexpr'.
    """
    #  reads the data member QString DocumentModel::Send::targetexpr
    return self.uglySide.call('ritual_get_13DocumentModel4Send10targetexpr')

  @id.GET
  def _getId(self) -> str:
    """
    Reads Qt's data member 'QString DocumentModel::Send::id'.
    """
    #  reads the data member QString DocumentModel::Send::id
    return self.uglySide.call('ritual_get_13DocumentModel4Send2id')

  @idLocation.GET
  def _getIdLocation(self) -> str:
    """
    Reads Qt's data member 'QString DocumentModel::Send::idLocation'.
    """
    #  reads the data member QString DocumentModel::Send::idLocation
    return self.uglySide.call('ritual_get_13DocumentModel4Send10idLocation')

  @delay.GET
  def _getDelay(self) -> str:
    """
    Reads Qt's data member 'QString DocumentModel::Send::delay'.
    """
    #  reads the data member QString DocumentModel::Send::delay
    return self.uglySide.call('ritual_get_13DocumentModel4Send5delay')

  @delayexpr.GET
  def _getDelayexpr(self) -> str:
    """
    Reads Qt's data member 'QString DocumentModel::Send::delayexpr'.
    """
    #  reads the data member QString DocumentModel::Send::delayexpr
    return self.uglySide.call('ritual_get_13DocumentModel4Send9delayexpr')

  @namelist.GET
  def _getNamelist(self) -> QStringList:
    """
    Reads Qt's data member 'QStringList DocumentModel::Send::namelist' in
    place: what it gives stands for the member itself, and a change made
    through it changes this DocumentModel::Send. It keeps this object alive
    while it is held.
    """
    #  reads the data member QStringList DocumentModel::Send::namelist
    address = self.uglySide.call('ritual_get_13DocumentModel4Send8namelist')
    return QStringList._cuteInside(address, self)

  @params.GET
  def _getParams(self) -> QList[DocumentModel.Param]:
    """
    Reads Qt's data member 'QList<DocumentModel::Param *>
    DocumentModel::Send::params' in place: what it gives stands for the
    member itself, and a change made through it changes this
    DocumentModel::Send. It keeps this object alive while it is held.
    """
    #  reads the data member QList<Param *> DocumentModel::Send::params
    address = self.uglySide.call('ritual_get_13DocumentModel4Send6params')
    return QList[DocumentModel.Param]._cuteInside(address, self)

  @content.GET
  def _getContent(self) -> str:
    """
    Reads Qt's data member 'QString DocumentModel::Send::content'.
    """
    #  reads the data member QString DocumentModel::Send::content
    return self.uglySide.call('ritual_get_13DocumentModel4Send7content')

  @contentexpr.GET
  def _getContentexpr(self) -> str:
    """
    Reads Qt's data member 'QString DocumentModel::Send::contentexpr'.
    """
    #  reads the data member QString DocumentModel::Send::contentexpr
    return self.uglySide.call('ritual_get_13DocumentModel4Send11contentexpr')

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @event.SET
  def _setEvent(self, value: str) -> None:
    """
    Writes Qt's data member 'QString DocumentModel::Send::event'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, str):
      raise TypeException('event', value, str)
    #  writes the data member QString DocumentModel::Send::event
    self.uglySide.call('ritual_set_13DocumentModel4Send5event', value)

  @eventexpr.SET
  def _setEventexpr(self, value: str) -> None:
    """
    Writes Qt's data member 'QString DocumentModel::Send::eventexpr'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, str):
      raise TypeException('eventexpr', value, str)
    #  writes the data member QString DocumentModel::Send::eventexpr
    self.uglySide.call('ritual_set_13DocumentModel4Send9eventexpr', value)

  @type.SET
  def _setType(self, value: str) -> None:
    """
    Writes Qt's data member 'QString DocumentModel::Send::type'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, str):
      raise TypeException('type', value, str)
    #  writes the data member QString DocumentModel::Send::type
    self.uglySide.call('ritual_set_13DocumentModel4Send4type', value)

  @typeexpr.SET
  def _setTypeexpr(self, value: str) -> None:
    """
    Writes Qt's data member 'QString DocumentModel::Send::typeexpr'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, str):
      raise TypeException('typeexpr', value, str)
    #  writes the data member QString DocumentModel::Send::typeexpr
    self.uglySide.call('ritual_set_13DocumentModel4Send8typeexpr', value)

  @target.SET
  def _setTarget(self, value: str) -> None:
    """
    Writes Qt's data member 'QString DocumentModel::Send::target'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, str):
      raise TypeException('target', value, str)
    #  writes the data member QString DocumentModel::Send::target
    self.uglySide.call('ritual_set_13DocumentModel4Send6target', value)

  @targetexpr.SET
  def _setTargetexpr(self, value: str) -> None:
    """
    Writes Qt's data member 'QString DocumentModel::Send::targetexpr'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, str):
      raise TypeException('targetexpr', value, str)
    #  writes the data member QString DocumentModel::Send::targetexpr
    self.uglySide.call('ritual_set_13DocumentModel4Send10targetexpr', value)

  @id.SET
  def _setId(self, value: str) -> None:
    """
    Writes Qt's data member 'QString DocumentModel::Send::id'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, str):
      raise TypeException('id', value, str)
    #  writes the data member QString DocumentModel::Send::id
    self.uglySide.call('ritual_set_13DocumentModel4Send2id', value)

  @idLocation.SET
  def _setIdLocation(self, value: str) -> None:
    """
    Writes Qt's data member 'QString DocumentModel::Send::idLocation'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, str):
      raise TypeException('idLocation', value, str)
    #  writes the data member QString DocumentModel::Send::idLocation
    self.uglySide.call('ritual_set_13DocumentModel4Send10idLocation', value)

  @delay.SET
  def _setDelay(self, value: str) -> None:
    """
    Writes Qt's data member 'QString DocumentModel::Send::delay'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, str):
      raise TypeException('delay', value, str)
    #  writes the data member QString DocumentModel::Send::delay
    self.uglySide.call('ritual_set_13DocumentModel4Send5delay', value)

  @delayexpr.SET
  def _setDelayexpr(self, value: str) -> None:
    """
    Writes Qt's data member 'QString DocumentModel::Send::delayexpr'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, str):
      raise TypeException('delayexpr', value, str)
    #  writes the data member QString DocumentModel::Send::delayexpr
    self.uglySide.call('ritual_set_13DocumentModel4Send9delayexpr', value)

  @namelist.SET
  def _setNamelist(self, value: QStringList) -> None:
    """
    Writes Qt's data member 'QStringList DocumentModel::Send::namelist'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if isinstance(value, (list, tuple)):
      value = QStringList(value)
    if not isinstance(value, QStringList):
      raise TypeException('namelist', value, QStringList)
    #  writes the data member QStringList DocumentModel::Send::namelist
    self.uglySide.call(
        'ritual_set_13DocumentModel4Send8namelist', self._valueOf(value),
    )

  @params.SET
  def _setParams(self, value: QList[DocumentModel.Param]) -> None:
    """
    Writes Qt's data member 'QList<DocumentModel::Param *>
    DocumentModel::Send::params'. Anything but what the member holds is
    refused with 'TypeException'.
    """
    if isinstance(value, (list, tuple)):
      value = QList[DocumentModel.Param](value)
    if not isinstance(value, QList[DocumentModel.Param]):
      raise TypeException('params', value, QList[DocumentModel.Param])
    #  writes the data member QList<Param *> DocumentModel::Send::params
    self.uglySide.call(
        'ritual_set_13DocumentModel4Send6params', self._valueOf(value),
    )

  @content.SET
  def _setContent(self, value: str) -> None:
    """
    Writes Qt's data member 'QString DocumentModel::Send::content'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, str):
      raise TypeException('content', value, str)
    #  writes the data member QString DocumentModel::Send::content
    self.uglySide.call('ritual_set_13DocumentModel4Send7content', value)

  @contentexpr.SET
  def _setContentexpr(self, value: str) -> None:
    """
    Writes Qt's data member 'QString DocumentModel::Send::contentexpr'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, str):
      raise TypeException('contentexpr', value, str)
    #  writes the data member QString DocumentModel::Send::contentexpr
    self.uglySide.call('ritual_set_13DocumentModel4Send11contentexpr', value)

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
    Notes what was given, for Qt's 'DocumentModel::Send::Send(const
    XmlLocation &xmlLocation)', which is called at the first use.

    Qt's own words: https://doc.qt.io/qt-6/documentmodel-send.html#Send

    Parameters
    ----------

    xmlLocation : DocumentModel.XmlLocation
      Passed on as a value: Qt reads the C++ DocumentModel::XmlLocation,
      which stays Python's own.
    """
    #  DocumentModel::Send::Send(const XmlLocation &xmlLocation)
    self._noteCreation(Send, lambda: Rituals.callFrom(
        'QtScxml', 'ritual_ZN13DocumentModel4SendC1ERKNS_11XmlLocationE',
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

  def asSend(self) -> Optional[Send]:
    """
    Calls Qt's 'Send *DocumentModel::Send::asSend()'.

    Qt's own words: https://doc.qt.io/qt-6/documentmodel-send.html#asSend

    Returns
    -------

    Optional[Send]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  Send *DocumentModel::Send::asSend()
    ritual = 'ritual_ZN13DocumentModel4Send6asSendEv'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZN13DocumentModel4Send6asSendEv'
    address = self.uglySide.call(ritual)
    return Send._cuteAt(address)

  @overload(WAIT['DocumentModel.NodeVisitor'])
  @overload(NoneType)
  def accept(self, visitor: Optional[DocumentModel.NodeVisitor]) -> None:
    """
    Calls Qt's 'void DocumentModel::Send::accept(NodeVisitor *visitor)'.

    Qt's own words: https://doc.qt.io/qt-6/documentmodel-send.html#accept

    Parameters
    ----------

    visitor : Optional[DocumentModel.NodeVisitor]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void DocumentModel::Send::accept(NodeVisitor *visitor)
    ritual = 'ritual_ZN13DocumentModel4Send6acceptEPNS_11NodeVisitorE'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZN13DocumentModel4Send6acceptEPNS_11NodeVisitorE'
    self.uglySide.call(ritual, self._addressOf(visitor))
