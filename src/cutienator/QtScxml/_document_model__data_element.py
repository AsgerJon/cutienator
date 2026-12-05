"""
DocumentModel::DataElement binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtScxml/6.12.0/QtScxml/private/qscxmlcompiler_p.h, Qt 6.12.0. Changes made
#  here are lost.
#
#  Qt means DocumentModel::DataElement to be private: it declares the class
#  in a header it calls private. cutienator does not care. Qt hands objects
#  of the class out all the same, and a class we are handed is a class we
#  have.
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


class DataElement(DocumentModel.Node):
  """
  The cute side of Qt's DocumentModel::DataElement: a plain Python object
  standing in front of one C++ DocumentModel::DataElement.

  It is built on the cute 'DocumentModel::Node', as Qt's
  DocumentModel::DataElement is built on Qt's DocumentModel::Node, and has
  everything that class has.

  What exists
  -----------

  Every function of Qt's DocumentModel::DataElement that has a ritual and
  that Python can call so far, 1 name in all: 'accept'. It can be made from
  Python, in 1 way; see '__init__'. The data members of Qt's
  DocumentModel::DataElement that Python can read are attributes, 4 in all:
  'id', 'src', 'expr', 'content'; see the section 'NAMESPACE'.

  What to expect
  --------------

  - The C++ DocumentModel::DataElement is created at the first use, not by
    'DocumentModel::DataElement(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++ DocumentModel::DataElement.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'DocumentModel::DataElement'

  #  What C++ makes a DocumentModel::DataElement of, unasked, where a
  #  DocumentModel::DataElement is taken: the one argument of each
  #  constructor Qt does not declare 'explicit'. A call given one of these
  #  where a DocumentModel::DataElement is taken makes one of it; see
  #  'CuteSpace'.
  __implicit_from__ = ('DocumentModel.XmlLocation',)

  #  A C++ DocumentModel::DataElement Python makes is of a Cute++ class, in
  #  which Python can take functions over. This ritual hands one over; see
  #  'CuteMixin._takeOver'.
  __take_ritual__ = 'ritual_take_DocumentModel_DataElement'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's DocumentModel::DataElement, each read and
  #  written by rituals of its own. A member that is a value of a class is
  #  read in place: what reading it gives stands for the member itself, so a
  #  change made through it changes this object, as in C++. One that cannot
  #  be changed has no function writing it, and writing it is refused.
  id = Field()
  src = Field()
  expr = Field()
  content = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @id.GET
  def _getId(self) -> str:
    """
    Reads Qt's data member 'QString DocumentModel::DataElement::id'.
    """
    #  reads the data member QString DocumentModel::DataElement::id
    return self.uglySide.call('ritual_get_13DocumentModel11DataElement2id')

  @src.GET
  def _getSrc(self) -> str:
    """
    Reads Qt's data member 'QString DocumentModel::DataElement::src'.
    """
    #  reads the data member QString DocumentModel::DataElement::src
    return self.uglySide.call('ritual_get_13DocumentModel11DataElement3src')

  @expr.GET
  def _getExpr(self) -> str:
    """
    Reads Qt's data member 'QString DocumentModel::DataElement::expr'.
    """
    #  reads the data member QString DocumentModel::DataElement::expr
    return self.uglySide.call('ritual_get_13DocumentModel11DataElement4expr')

  @content.GET
  def _getContent(self) -> str:
    """
    Reads Qt's data member 'QString DocumentModel::DataElement::content'.
    """
    #  reads the data member QString DocumentModel::DataElement::content
    return self.uglySide.call(
        'ritual_get_13DocumentModel11DataElement7content',
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @id.SET
  def _setId(self, value: str) -> None:
    """
    Writes Qt's data member 'QString DocumentModel::DataElement::id'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, str):
      raise TypeException('id', value, str)
    #  writes the data member QString DocumentModel::DataElement::id
    self.uglySide.call('ritual_set_13DocumentModel11DataElement2id', value)

  @src.SET
  def _setSrc(self, value: str) -> None:
    """
    Writes Qt's data member 'QString DocumentModel::DataElement::src'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, str):
      raise TypeException('src', value, str)
    #  writes the data member QString DocumentModel::DataElement::src
    self.uglySide.call('ritual_set_13DocumentModel11DataElement3src', value)

  @expr.SET
  def _setExpr(self, value: str) -> None:
    """
    Writes Qt's data member 'QString DocumentModel::DataElement::expr'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, str):
      raise TypeException('expr', value, str)
    #  writes the data member QString DocumentModel::DataElement::expr
    self.uglySide.call('ritual_set_13DocumentModel11DataElement4expr', value)

  @content.SET
  def _setContent(self, value: str) -> None:
    """
    Writes Qt's data member 'QString DocumentModel::DataElement::content'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, str):
      raise TypeException('content', value, str)
    #  writes the data member QString DocumentModel::DataElement::content
    self.uglySide.call(
        'ritual_set_13DocumentModel11DataElement7content', value,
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
    'DocumentModel::DataElement::DataElement(const XmlLocation
    &xmlLocation)', which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/documentmodel-dataelement.html#DataElement

    Parameters
    ----------

    xmlLocation : DocumentModel.XmlLocation
      Passed on as a value: Qt reads the C++ DocumentModel::XmlLocation,
      which stays Python's own.
    """
    #  DocumentModel::DataElement::DataElement(const XmlLocation
    #      &xmlLocation)
    self._noteCreation(DataElement, lambda: Rituals.callFrom(
        'QtScxml',
        'ritual_ZN13DocumentModel11DataElementC1ERKNS_11XmlLocationE',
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
    Calls Qt's 'void DocumentModel::DataElement::accept(NodeVisitor
    *visitor)'.

    Qt's own words:
    https://doc.qt.io/qt-6/documentmodel-dataelement.html#accept

    Parameters
    ----------

    visitor : Optional[DocumentModel.NodeVisitor]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void DocumentModel::DataElement::accept(NodeVisitor *visitor)
    ritual = (
        'ritual_ZN13DocumentModel11DataElement6acceptEPNS_11NodeVisitorE')
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZN13DocumentModel11DataElement6acceptEPNS_11NodeVisit'
          'orE')
    self.uglySide.call(ritual, self._addressOf(visitor))


#  Qt's 'QList<DocumentModel::DataElement *>': the list of
#  DocumentModel::DataElement, which 'QList[DataElement]' gives. It is made
#  here, so that there is one as soon as there can be a
#  DocumentModel::DataElement.
QList.createSpecialization(
    DataElement, 'address',
    make='ritual_list_make_DocumentModel__DataElement_ptr',
    add='ritual_list_add_DocumentModel__DataElement_ptr',
    size='ritual_list_size_DocumentModel__DataElement_ptr',
    at='ritual_list_at_DocumentModel__DataElement_ptr',
    drop='ritual_list_drop_DocumentModel__DataElement_ptr',
)
