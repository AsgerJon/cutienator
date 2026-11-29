"""
DocumentModel::Foreach binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtScxml/6.12.0/QtScxml/private/qscxmlcompiler_p.h, Qt 6.12.0. Changes made
#  here are lost.
#
#  Qt means DocumentModel::Foreach to be private: it declares the class in a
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


class Foreach(DocumentModel.Instruction):
  """
  The cute side of Qt's DocumentModel::Foreach: a plain Python object
  standing in front of one C++ DocumentModel::Foreach.

  It is built on the cute 'DocumentModel::Instruction', as Qt's
  DocumentModel::Foreach is built on Qt's DocumentModel::Instruction, and has
  everything that class has.

  What exists
  -----------

  Every function of Qt's DocumentModel::Foreach that has a ritual and that
  Python can call so far, 1 name in all: 'accept'. It can be made from
  Python, in 1 way; see '__init__'. The data members of Qt's
  DocumentModel::Foreach that Python can read are attributes, 4 in all:
  'array', 'item', 'index', 'block'; see the section 'NAMESPACE'.

  What to expect
  --------------

  - The C++ DocumentModel::Foreach is created at the first use, not by
    'DocumentModel::Foreach(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++ DocumentModel::Foreach.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'DocumentModel::Foreach'

  #  What C++ makes a DocumentModel::Foreach of, unasked, where a
  #  DocumentModel::Foreach is taken: the one argument of each constructor Qt
  #  does not declare 'explicit'. A call given one of these where a
  #  DocumentModel::Foreach is taken makes one of it; see 'CuteSpace'.
  __implicit_from__ = ('DocumentModel.XmlLocation',)

  #  A C++ DocumentModel::Foreach Python makes is of a C++ class of ours, in
  #  which Python can take functions over. This ritual hands one over; see
  #  'CuteMixin._takeOver'.
  __take_ritual__ = 'ritual_take_DocumentModel_Foreach'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's DocumentModel::Foreach, each read and written
  #  by rituals of its own. A member that is a value of a class is read in
  #  place: what reading it gives stands for the member itself, so a change
  #  made through it changes this object, as in C++. One that cannot be
  #  changed has no function writing it, and writing it is refused.
  array = Field()
  item = Field()
  index = Field()
  block = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @array.GET
  def _getArray(self) -> str:
    """
    Reads Qt's data member 'QString DocumentModel::Foreach::array'.
    """
    #  reads the data member QString DocumentModel::Foreach::array
    return self.uglySide.call('ritual_get_13DocumentModel7Foreach5array')

  @item.GET
  def _getItem(self) -> str:
    """
    Reads Qt's data member 'QString DocumentModel::Foreach::item'.
    """
    #  reads the data member QString DocumentModel::Foreach::item
    return self.uglySide.call('ritual_get_13DocumentModel7Foreach4item')

  @index.GET
  def _getIndex(self) -> str:
    """
    Reads Qt's data member 'QString DocumentModel::Foreach::index'.
    """
    #  reads the data member QString DocumentModel::Foreach::index
    return self.uglySide.call('ritual_get_13DocumentModel7Foreach5index')

  @block.GET
  def _getBlock(self) -> QList[DocumentModel.Instruction]:
    """
    Reads Qt's data member 'DocumentModel::InstructionSequence
    DocumentModel::Foreach::block' in place: what it gives stands for the
    member itself, and a change made through it changes this
    DocumentModel::Foreach. It keeps this object alive while it is held.
    """
    #  reads the data member InstructionSequence
    #      DocumentModel::Foreach::block
    address = self.uglySide.call('ritual_get_13DocumentModel7Foreach5block')
    return QList[DocumentModel.Instruction]._cuteInside(address, self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @array.SET
  def _setArray(self, value: str) -> None:
    """
    Writes Qt's data member 'QString DocumentModel::Foreach::array'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, str):
      raise TypeException('array', value, str)
    #  writes the data member QString DocumentModel::Foreach::array
    self.uglySide.call('ritual_set_13DocumentModel7Foreach5array', value)

  @item.SET
  def _setItem(self, value: str) -> None:
    """
    Writes Qt's data member 'QString DocumentModel::Foreach::item'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, str):
      raise TypeException('item', value, str)
    #  writes the data member QString DocumentModel::Foreach::item
    self.uglySide.call('ritual_set_13DocumentModel7Foreach4item', value)

  @index.SET
  def _setIndex(self, value: str) -> None:
    """
    Writes Qt's data member 'QString DocumentModel::Foreach::index'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, str):
      raise TypeException('index', value, str)
    #  writes the data member QString DocumentModel::Foreach::index
    self.uglySide.call('ritual_set_13DocumentModel7Foreach5index', value)

  @block.SET
  def _setBlock(self, value: QList[DocumentModel.Instruction]) -> None:
    """
    Writes Qt's data member 'DocumentModel::InstructionSequence
    DocumentModel::Foreach::block'. Anything but what the member holds is
    refused with 'TypeException'.
    """
    if isinstance(value, (list, tuple)):
      value = QList[DocumentModel.Instruction](value)
    if not isinstance(value, QList[DocumentModel.Instruction]):
      raise TypeException('block', value, QList[DocumentModel.Instruction])
    #  writes the data member InstructionSequence
    #      DocumentModel::Foreach::block
    self.uglySide.call(
        'ritual_set_13DocumentModel7Foreach5block', self._valueOf(value),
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
    Notes what was given, for Qt's 'DocumentModel::Foreach::Foreach(const
    XmlLocation &xmlLocation)', which is called at the first use.

    Qt's own words: https://doc.qt.io/qt-6/documentmodel-foreach.html#Foreach

    Parameters
    ----------

    xmlLocation : DocumentModel.XmlLocation
      Passed on as a value: Qt reads the C++ DocumentModel::XmlLocation,
      which stays Python's own.
    """
    #  DocumentModel::Foreach::Foreach(const XmlLocation &xmlLocation)
    self._noteCreation(Foreach, lambda: Rituals.call(
        'ritual_ZN13DocumentModel7ForeachC1ERKNS_11XmlLocationE',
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
    Calls Qt's 'void DocumentModel::Foreach::accept(NodeVisitor *visitor)'.

    Qt's own words: https://doc.qt.io/qt-6/documentmodel-foreach.html#accept

    Parameters
    ----------

    visitor : Optional[DocumentModel.NodeVisitor]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void DocumentModel::Foreach::accept(NodeVisitor *visitor)
    ritual = 'ritual_ZN13DocumentModel7Foreach6acceptEPNS_11NodeVisitorE'
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZN13DocumentModel7Foreach6acceptEPNS_11NodeVisitorE')
    self.uglySide.call(ritual, self._addressOf(visitor))
