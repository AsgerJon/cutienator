"""
DocumentModel::DoneData binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtScxml/6.12.0/QtScxml/private/qscxmlcompiler_p.h, Qt 6.12.0. Changes made
#  here are lost.
#
#  Qt means DocumentModel::DoneData to be private: it declares the class in a
#  header it calls private. cutienator does not care. Qt hands objects of the
#  class out all the same, and a class we are handed is a class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.waitaminute import TypeException

from ..cute import WAIT
from ..occult import Rituals
from ..QtCore import QList
from . import DocumentModel

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Optional

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class DoneData(DocumentModel.Node):
  """
  The cute side of Qt's DocumentModel::DoneData: a plain Python object
  standing in front of one C++ DocumentModel::DoneData.

  It is built on the cute 'DocumentModel::Node', as Qt's
  DocumentModel::DoneData is built on Qt's DocumentModel::Node, and has
  everything that class has.

  What exists
  -----------

  Every function of Qt's DocumentModel::DoneData that has a ritual and that
  Python can call so far, 1 name in all: 'accept'. It can be made from
  Python, in 1 way; see '__init__'. The data members of Qt's
  DocumentModel::DoneData that Python can read are attributes, 3 in all:
  'contents', 'expr', 'params'; see the section 'NAMESPACE'.

  What to expect
  --------------

  - The C++ DocumentModel::DoneData is created at the first use, not by
    'DocumentModel::DoneData(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++ DocumentModel::DoneData.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'DocumentModel::DoneData'

  #  What C++ makes a DocumentModel::DoneData of, unasked, where a
  #  DocumentModel::DoneData is taken: the one argument of each constructor
  #  Qt does not declare 'explicit'. A call given one of these where a
  #  DocumentModel::DoneData is taken makes one of it; see 'CuteSpace'.
  __implicit_from__ = ('DocumentModel.XmlLocation',)

  #  A C++ DocumentModel::DoneData Python makes is of a Cute++ class, in
  #  which Python can take functions over. This ritual hands one over; see
  #  'CuteMixin._takeOver'.
  __take_ritual__ = 'ritual_take_DocumentModel_DoneData'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's DocumentModel::DoneData, each read and written
  #  by rituals of its own. A member that is a value of a class is read in
  #  place: what reading it gives stands for the member itself, so a change
  #  made through it changes this object, as in C++. One that cannot be
  #  changed has no function writing it, and writing it is refused.
  contents = Field()
  expr = Field()
  params = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @contents.GET
  def _getContents(self) -> str:
    """
    Reads Qt's data member 'QString DocumentModel::DoneData::contents'.
    """
    #  reads the data member QString DocumentModel::DoneData::contents
    return self.uglySide.call('ritual_get_13DocumentModel8DoneData8contents')

  @expr.GET
  def _getExpr(self) -> str:
    """
    Reads Qt's data member 'QString DocumentModel::DoneData::expr'.
    """
    #  reads the data member QString DocumentModel::DoneData::expr
    return self.uglySide.call('ritual_get_13DocumentModel8DoneData4expr')

  @params.GET
  def _getParams(self) -> QList[DocumentModel.Param]:
    """
    Reads Qt's data member 'QList<DocumentModel::Param *>
    DocumentModel::DoneData::params' in place: what it gives stands for the
    member itself, and a change made through it changes this
    DocumentModel::DoneData. It keeps this object alive while it is held.
    """
    #  reads the data member QList<Param *> DocumentModel::DoneData::params
    address = self.uglySide.call(
        'ritual_get_13DocumentModel8DoneData6params',
    )
    return QList[DocumentModel.Param]._cuteInside(address, self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @contents.SET
  def _setContents(self, value: str) -> None:
    """
    Writes Qt's data member 'QString DocumentModel::DoneData::contents'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, str):
      raise TypeException('contents', value, str)
    #  writes the data member QString DocumentModel::DoneData::contents
    self.uglySide.call('ritual_set_13DocumentModel8DoneData8contents', value)

  @expr.SET
  def _setExpr(self, value: str) -> None:
    """
    Writes Qt's data member 'QString DocumentModel::DoneData::expr'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, str):
      raise TypeException('expr', value, str)
    #  writes the data member QString DocumentModel::DoneData::expr
    self.uglySide.call('ritual_set_13DocumentModel8DoneData4expr', value)

  @params.SET
  def _setParams(self, value: QList[DocumentModel.Param]) -> None:
    """
    Writes Qt's data member 'QList<DocumentModel::Param *>
    DocumentModel::DoneData::params'. Anything but what the member holds is
    refused with 'TypeException'.
    """
    if isinstance(value, (list, tuple)):
      value = QList[DocumentModel.Param](value)
    if not isinstance(value, QList[DocumentModel.Param]):
      raise TypeException('params', value, QList[DocumentModel.Param])
    #  writes the data member QList<Param *> DocumentModel::DoneData::params
    self.uglySide.call(
        'ritual_set_13DocumentModel8DoneData6params', self._valueOf(value),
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
    Notes what was given, for Qt's 'DocumentModel::DoneData::DoneData(const
    XmlLocation &xmlLocation)', which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/documentmodel-donedata.html#DoneData

    Parameters
    ----------

    xmlLocation : DocumentModel.XmlLocation
      Passed on as a value: Qt reads the C++ DocumentModel::XmlLocation,
      which stays Python's own.
    """
    #  DocumentModel::DoneData::DoneData(const XmlLocation &xmlLocation)
    self._noteCreation(DoneData, lambda: Rituals.callFrom(
        'QtScxml', 'ritual_ZN13DocumentModel8DoneDataC1ERKNS_11XmlLocationE',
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

  @overload(WAIT['DocumentModel.NodeVisitor'])
  @overload(NoneType)
  def accept(self, visitor: Optional[DocumentModel.NodeVisitor]) -> None:
    """
    Calls Qt's 'void DocumentModel::DoneData::accept(NodeVisitor *visitor)'.

    Qt's own words: https://doc.qt.io/qt-6/documentmodel-donedata.html#accept

    Parameters
    ----------

    visitor : Optional[DocumentModel.NodeVisitor]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void DocumentModel::DoneData::accept(NodeVisitor *visitor)
    ritual = 'ritual_ZN13DocumentModel8DoneData6acceptEPNS_11NodeVisitorE'
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZN13DocumentModel8DoneData6acceptEPNS_11NodeVisitorE')
    self.uglySide.call(ritual, self._addressOf(visitor))
