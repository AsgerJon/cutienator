"""
QV4::IdentifierHashData binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtQml/6.12.0/QtQml/private/qv4identifierhashdata_p.h, Qt 6.12.0. Changes
#  made here are lost.
#
#  Qt means QV4::IdentifierHashData to be private: it declares the class in a
#  header it calls private. cutienator does not care. Qt hands objects of the
#  class out all the same, and a class we are handed is a class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.waitaminute import TypeException

from ..cute import CuteMixin, MetaCute, WAIT
from ..occult import Rituals
from ..QtCore import QSet
from . import QV4

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Optional

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class IdentifierHashData(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's QV4::IdentifierHashData: a plain Python object
  standing in front of one C++ QV4::IdentifierHashData.

  What exists
  -----------

  Every function of Qt's QV4::IdentifierHashData that has a ritual and that
  Python can call so far, 1 name in all: 'markObjects'. It can be made from
  Python, in 2 ways; see '__init__'. The data members of Qt's
  QV4::IdentifierHashData that Python can read are attributes, 5 in all:
  'alloc', 'size', 'numBits', 'identifierTable', 'entries'; see the section
  'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QV4::IdentifierHashData::~IdentifierHashData()': the destructor:
    Python never removes a C++ QV4::IdentifierHashData.

  What to expect
  --------------

  - The C++ QV4::IdentifierHashData is created at the first use, not by
    'QV4::IdentifierHashData(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++ QV4::IdentifierHashData.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QV4::IdentifierHashData'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QV4::IdentifierHashData, each read and written
  #  by rituals of its own. A member that is a value of a class is read in
  #  place: what reading it gives stands for the member itself, so a change
  #  made through it changes this object, as in C++. One that cannot be
  #  changed has no function writing it, and writing it is refused.
  alloc = Field()
  size = Field()
  numBits = Field()
  identifierTable = Field()
  entries = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @alloc.GET
  def _getAlloc(self) -> int:
    """
    Reads Qt's data member 'int QV4::IdentifierHashData::alloc'.
    """
    #  reads the data member int QV4::IdentifierHashData::alloc
    return self.uglySide.call('ritual_get_3QV418IdentifierHashData5alloc')

  @size.GET
  def _getSize(self) -> int:
    """
    Reads Qt's data member 'int QV4::IdentifierHashData::size'.
    """
    #  reads the data member int QV4::IdentifierHashData::size
    return self.uglySide.call('ritual_get_3QV418IdentifierHashData4size')

  @numBits.GET
  def _getNumBits(self) -> int:
    """
    Reads Qt's data member 'int QV4::IdentifierHashData::numBits'.
    """
    #  reads the data member int QV4::IdentifierHashData::numBits
    return self.uglySide.call('ritual_get_3QV418IdentifierHashData7numBits')

  @identifierTable.GET
  def _getIdentifierTable(self) -> Optional[QV4.IdentifierTable]:
    """
    Reads Qt's data member 'QV4::IdentifierTable *
    QV4::IdentifierHashData::identifierTable'.
    """
    #  reads the data member IdentifierTable *
    #      QV4::IdentifierHashData::identifierTable
    address = self.uglySide.call(
        'ritual_get_3QV418IdentifierHashData15identifierTable',
    )
    return QV4.IdentifierTable._cuteAt(address)

  @entries.GET
  def _getEntries(self) -> Optional[QV4.IdentifierHashEntry]:
    """
    Reads Qt's data member 'QV4::IdentifierHashEntry *
    QV4::IdentifierHashData::entries'.
    """
    #  reads the data member IdentifierHashEntry *
    #      QV4::IdentifierHashData::entries
    address = self.uglySide.call(
        'ritual_get_3QV418IdentifierHashData7entries',
    )
    return QV4.IdentifierHashEntry._cuteAt(address)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @alloc.SET
  def _setAlloc(self, value: int) -> None:
    """
    Writes Qt's data member 'int QV4::IdentifierHashData::alloc'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('alloc', value, int)
    #  writes the data member int QV4::IdentifierHashData::alloc
    self.uglySide.call('ritual_set_3QV418IdentifierHashData5alloc', value)

  @size.SET
  def _setSize(self, value: int) -> None:
    """
    Writes Qt's data member 'int QV4::IdentifierHashData::size'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('size', value, int)
    #  writes the data member int QV4::IdentifierHashData::size
    self.uglySide.call('ritual_set_3QV418IdentifierHashData4size', value)

  @numBits.SET
  def _setNumBits(self, value: int) -> None:
    """
    Writes Qt's data member 'int QV4::IdentifierHashData::numBits'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('numBits', value, int)
    #  writes the data member int QV4::IdentifierHashData::numBits
    self.uglySide.call('ritual_set_3QV418IdentifierHashData7numBits', value)

  @identifierTable.SET
  def _setIdentifierTable(self, value: QV4.IdentifierTable) -> None:
    """
    Writes Qt's data member 'QV4::IdentifierTable *
    QV4::IdentifierHashData::identifierTable'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    if not isinstance(value, (QV4.IdentifierTable, NoneType)):
      raise TypeException(
          'identifierTable', value, QV4.IdentifierTable, NoneType)
    #  writes the data member IdentifierTable *
    #      QV4::IdentifierHashData::identifierTable
    self.uglySide.call(
        'ritual_set_3QV418IdentifierHashData15identifierTable',
        self._addressOf(value),
    )

  @entries.SET
  def _setEntries(self, value: QV4.IdentifierHashEntry) -> None:
    """
    Writes Qt's data member 'QV4::IdentifierHashEntry *
    QV4::IdentifierHashData::entries'. Anything but what the member holds is
    refused with 'TypeException'.
    """
    if not isinstance(value, (QV4.IdentifierHashEntry, NoneType)):
      raise TypeException(
          'entries', value, QV4.IdentifierHashEntry, NoneType)
    #  writes the data member IdentifierHashEntry *
    #      QV4::IdentifierHashData::entries
    self.uglySide.call(
        'ritual_set_3QV418IdentifierHashData7entries',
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

  @overload(WAIT['QV4.IdentifierTable'], int)
  @overload(NoneType, int)
  def __init__(
      self,
      table: Optional[QV4.IdentifierTable],
      numBits: int,
  ) -> None:
    """
    Notes what was given, for Qt's
    'QV4::IdentifierHashData::IdentifierHashData(IdentifierTable *table, int
    numBits)', which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qv4-identifierhashdata.html#IdentifierHashData

    Parameters
    ----------

    table : Optional[QV4.IdentifierTable]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    numBits : int
      Passed on as it is.
    """
    #  QV4::IdentifierHashData::IdentifierHashData(IdentifierTable *table,
    #      int numBits)
    self._noteCreation(IdentifierHashData, lambda: Rituals.callFrom(
        'QtQml',
        'ritual_ZN3QV418IdentifierHashDataC1EPNS_15IdentifierTableEi',
        self._addressOf(table), numBits,
    ))

  @overload(THIS)
  @overload(NoneType)
  def __init__(self, other: Optional[IdentifierHashData]) -> None:
    """
    Notes what was given, for Qt's
    'QV4::IdentifierHashData::IdentifierHashData(IdentifierHashData *other)',
    which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qv4-identifierhashdata.html#IdentifierHashData

    Parameters
    ----------

    other : Optional[IdentifierHashData]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  QV4::IdentifierHashData::IdentifierHashData(IdentifierHashData *other)
    self._noteCreation(IdentifierHashData, lambda: Rituals.callFrom(
        'QtQml', 'ritual_ZN3QV418IdentifierHashDataC1EPS0_',
        self._addressOf(other),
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

  @overload(WAIT['QV4.MarkStack'])
  @overload(NoneType)
  def markObjects(self, markStack: Optional[QV4.MarkStack]) -> None:
    """
    Calls Qt's 'void QV4::IdentifierHashData::markObjects(MarkStack
    *markStack) const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qv4-identifierhashdata.html#markObjects

    Parameters
    ----------

    markStack : Optional[QV4.MarkStack]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QV4::IdentifierHashData::markObjects(MarkStack *markStack) const
    self.uglySide.call(
        'ritual_ZNK3QV418IdentifierHashData11markObjectsEPNS_9MarkStackE',
        self._addressOf(markStack),
    )


#  Qt's 'QSet<QV4::IdentifierHashData *>': the set of
#  QV4::IdentifierHashData, which 'QSet[IdentifierHashData]' gives. It is
#  made here, so that there is one as soon as there can be a
#  QV4::IdentifierHashData.
QSet.createSpecialization(
    IdentifierHashData, 'address',
    make='ritual_qset_make_QV4__IdentifierHashData_ptr',
    add='ritual_qset_add_QV4__IdentifierHashData_ptr',
    size='ritual_qset_size_QV4__IdentifierHashData_ptr',
    at='ritual_qset_at_QV4__IdentifierHashData_ptr',
    drop='ritual_qset_drop_QV4__IdentifierHashData_ptr',
)
