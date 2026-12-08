"""
DocumentModel::Param binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtScxml/6.12.0/QtScxml/private/qscxmlcompiler_p.h, Qt 6.12.0. Changes made
#  here are lost.
#
#  Qt means DocumentModel::Param to be private: it declares the class in a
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


class Param(DocumentModel.Node):
  """
  The cute side of Qt's DocumentModel::Param: a plain Python object standing
  in front of one C++ DocumentModel::Param.

  It is built on the cute 'DocumentModel::Node', as Qt's DocumentModel::Param
  is built on Qt's DocumentModel::Node, and has everything that class has.

  What exists
  -----------

  Every function of Qt's DocumentModel::Param that has a ritual and that
  Python can call so far, 1 name in all: 'accept'. It can be made from
  Python, in 1 way; see '__init__'. The data members of Qt's
  DocumentModel::Param that Python can read are attributes, 3 in all: 'name',
  'expr', 'location'; see the section 'NAMESPACE'.

  What to expect
  --------------

  - The C++ DocumentModel::Param is created at the first use, not by
    'DocumentModel::Param(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++ DocumentModel::Param.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'DocumentModel::Param'

  #  What C++ makes a DocumentModel::Param of, unasked, where a
  #  DocumentModel::Param is taken: the one argument of each constructor Qt
  #  does not declare 'explicit'. A call given one of these where a
  #  DocumentModel::Param is taken makes one of it; see 'CuteSpace'.
  __implicit_from__ = ('DocumentModel.XmlLocation',)

  #  A C++ DocumentModel::Param Python makes is of a Cute++ class, in which
  #  Python can take functions over. This ritual hands one over; see
  #  'CuteMixin._takeOver'.
  __take_ritual__ = 'ritual_take_DocumentModel_Param'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's DocumentModel::Param, each read and written by
  #  rituals of its own. A member that is a value of a class is read in
  #  place: what reading it gives stands for the member itself, so a change
  #  made through it changes this object, as in C++. One that cannot be
  #  changed has no function writing it, and writing it is refused.
  name = Field()
  expr = Field()
  location = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @name.GET
  def _getName(self) -> str:
    """
    Reads Qt's data member 'QString DocumentModel::Param::name'.
    """
    #  reads the data member QString DocumentModel::Param::name
    return self.uglySide.call('ritual_get_13DocumentModel5Param4name')

  @expr.GET
  def _getExpr(self) -> str:
    """
    Reads Qt's data member 'QString DocumentModel::Param::expr'.
    """
    #  reads the data member QString DocumentModel::Param::expr
    return self.uglySide.call('ritual_get_13DocumentModel5Param4expr')

  @location.GET
  def _getLocation(self) -> str:
    """
    Reads Qt's data member 'QString DocumentModel::Param::location'.
    """
    #  reads the data member QString DocumentModel::Param::location
    return self.uglySide.call('ritual_get_13DocumentModel5Param8location')

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @name.SET
  def _setName(self, value: str) -> None:
    """
    Writes Qt's data member 'QString DocumentModel::Param::name'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, str):
      raise TypeException('name', value, str)
    #  writes the data member QString DocumentModel::Param::name
    self.uglySide.call('ritual_set_13DocumentModel5Param4name', value)

  @expr.SET
  def _setExpr(self, value: str) -> None:
    """
    Writes Qt's data member 'QString DocumentModel::Param::expr'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, str):
      raise TypeException('expr', value, str)
    #  writes the data member QString DocumentModel::Param::expr
    self.uglySide.call('ritual_set_13DocumentModel5Param4expr', value)

  @location.SET
  def _setLocation(self, value: str) -> None:
    """
    Writes Qt's data member 'QString DocumentModel::Param::location'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, str):
      raise TypeException('location', value, str)
    #  writes the data member QString DocumentModel::Param::location
    self.uglySide.call('ritual_set_13DocumentModel5Param8location', value)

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
    Notes what was given, for Qt's 'DocumentModel::Param::Param(const
    XmlLocation &xmlLocation)', which is called at the first use.

    Qt's own words: https://doc.qt.io/qt-6/documentmodel-param.html#Param

    Parameters
    ----------

    xmlLocation : DocumentModel.XmlLocation
      Passed on as a value: Qt reads the C++ DocumentModel::XmlLocation,
      which stays Python's own.
    """
    #  DocumentModel::Param::Param(const XmlLocation &xmlLocation)
    self._noteCreation(Param, lambda: Rituals.callFrom(
        'QtScxml', 'ritual_ZN13DocumentModel5ParamC1ERKNS_11XmlLocationE',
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
    Calls Qt's 'void DocumentModel::Param::accept(NodeVisitor *visitor)'.

    Qt's own words: https://doc.qt.io/qt-6/documentmodel-param.html#accept

    Parameters
    ----------

    visitor : Optional[DocumentModel.NodeVisitor]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void DocumentModel::Param::accept(NodeVisitor *visitor)
    ritual = 'ritual_ZN13DocumentModel5Param6acceptEPNS_11NodeVisitorE'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZN13DocumentModel5Param6acceptEPNS_11NodeVisitorE'
    self.uglySide.call(ritual, self._addressOf(visitor))


#  Qt's 'QList<DocumentModel::Param *>': the list of DocumentModel::Param,
#  which 'QList[Param]' gives. It is made here, so that there is one as soon
#  as there can be a DocumentModel::Param.
QList.createSpecialization(
    Param, 'address',
    make='ritual_list_make_DocumentModel__Param_ptr',
    add='ritual_list_add_DocumentModel__Param_ptr',
    size='ritual_list_size_DocumentModel__Param_ptr',
    at='ritual_list_at_DocumentModel__Param_ptr',
    drop='ritual_list_drop_DocumentModel__Param_ptr',
)
