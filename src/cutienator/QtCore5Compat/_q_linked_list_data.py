"""
QLinkedListData binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtCore5Compat/qlinkedlist.h, Qt 6.12.0. Changes made here are lost.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.waitaminute import TypeException

from ..cute import CuteMixin, MetaCute
from ..occult import Rituals

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Optional

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class QLinkedListData(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's QLinkedListData: a plain Python object standing in
  front of one C++ QLinkedListData.

  What exists
  -----------

  No function of Qt's QLinkedListData yet. It can be made from Python, in 1
  way; see '__init__'. The data members of Qt's QLinkedListData that Python
  can read are attributes, 4 in all: 'n', 'p', 'size', 'sharable'; see the
  section 'NAMESPACE'.

  What to expect
  --------------

  - The C++ QLinkedListData is created at the first use, not by
    'QLinkedListData(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++ QLinkedListData.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QLinkedListData'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QLinkedListData, each read and written by
  #  rituals of its own. A member that is a value of a class is read in
  #  place: what reading it gives stands for the member itself, so a change
  #  made through it changes this object, as in C++. One that cannot be
  #  changed has no function writing it, and writing it is refused.
  n = Field()
  p = Field()
  size = Field()
  sharable = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @n.GET
  def _getN(self) -> Optional[QLinkedListData]:
    """
    Reads Qt's data member 'QLinkedListData * QLinkedListData::n'.
    """
    #  reads the data member QLinkedListData * QLinkedListData::n
    address = self.uglySide.call('ritual_get_15QLinkedListData1n')
    return QLinkedListData._cuteAt(address)

  @p.GET
  def _getP(self) -> Optional[QLinkedListData]:
    """
    Reads Qt's data member 'QLinkedListData * QLinkedListData::p'.
    """
    #  reads the data member QLinkedListData * QLinkedListData::p
    address = self.uglySide.call('ritual_get_15QLinkedListData1p')
    return QLinkedListData._cuteAt(address)

  @size.GET
  def _getSize(self) -> int:
    """
    Reads Qt's data member 'int QLinkedListData::size'.
    """
    #  reads the data member int QLinkedListData::size
    return self.uglySide.call('ritual_get_15QLinkedListData4size')

  @sharable.GET
  def _getSharable(self) -> int:
    """
    Reads Qt's data member 'uint QLinkedListData::sharable'.
    """
    #  reads the data member uint QLinkedListData::sharable
    return self.uglySide.call('ritual_get_15QLinkedListData8sharable')

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @n.SET
  def _setN(self, value: QLinkedListData) -> None:
    """
    Writes Qt's data member 'QLinkedListData * QLinkedListData::n'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (QLinkedListData, NoneType)):
      raise TypeException('n', value, QLinkedListData, NoneType)
    #  writes the data member QLinkedListData * QLinkedListData::n
    self.uglySide.call(
        'ritual_set_15QLinkedListData1n', self._addressOf(value),
    )

  @p.SET
  def _setP(self, value: QLinkedListData) -> None:
    """
    Writes Qt's data member 'QLinkedListData * QLinkedListData::p'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (QLinkedListData, NoneType)):
      raise TypeException('p', value, QLinkedListData, NoneType)
    #  writes the data member QLinkedListData * QLinkedListData::p
    self.uglySide.call(
        'ritual_set_15QLinkedListData1p', self._addressOf(value),
    )

  @size.SET
  def _setSize(self, value: int) -> None:
    """
    Writes Qt's data member 'int QLinkedListData::size'. Anything but what
    the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('size', value, int)
    #  writes the data member int QLinkedListData::size
    self.uglySide.call('ritual_set_15QLinkedListData4size', value)

  @sharable.SET
  def _setSharable(self, value: int) -> None:
    """
    Writes Qt's data member 'uint QLinkedListData::sharable'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('sharable', value, int)
    #  writes the data member uint QLinkedListData::sharable
    self.uglySide.call('ritual_set_15QLinkedListData8sharable', value)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload()
  def __init__(self) -> None:
    """
    Notes what was given, for Qt's 'QLinkedListData::QLinkedListData()',
    which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qlinkedlistdata.html#QLinkedListData
    """
    #  QLinkedListData::QLinkedListData()
    self._noteCreation(QLinkedListData, lambda: Rituals.callFrom(
        'QtCore5Compat', 'ritual_ZN15QLinkedListDataC1Ev',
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
