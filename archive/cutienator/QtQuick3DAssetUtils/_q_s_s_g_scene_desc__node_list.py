"""
QSSGSceneDesc::NodeList binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtQuick3DAssetUtils/6.12.0/QtQuick3DAssetUtils/private/qssgscenedesc_p.h,
#  Qt 6.12.0. Changes made here are lost.
#
#  Qt means QSSGSceneDesc::NodeList to be private: it declares the class in a
#  header it calls private. cutienator does not care. Qt hands objects of the
#  class out all the same, and a class we are handed is a class we have.
from __future__ import annotations

import ctypes
from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.waitaminute import TypeException

from ..cute import CuteMixin, MetaCute
from ..occult import Rituals

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Optional


class NodeList(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's QSSGSceneDesc::NodeList: a plain Python object
  standing in front of one C++ QSSGSceneDesc::NodeList.

  C++ hands a QSSGSceneDesc::NodeList around as a copy, so every C++
  QSSGSceneDesc::NodeList behind a cute one is Python's own: it is removed,
  by the ritual named in '__delete_ritual__', when the cute object goes.

  What exists
  -----------

  No function of Qt's QSSGSceneDesc::NodeList yet. It can be made from
  Python, in 2 ways; see '__init__'. The data members of Qt's
  QSSGSceneDesc::NodeList that Python can read are attributes, 2 in all:
  'head', 'count'; see the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QSSGSceneDesc::NodeList::~NodeList()': the destructor: Python
    removes its C++ QSSGSceneDesc::NodeList by it, and has no other use for
    it.
  - Qt's 'writes the data member Node ** QSSGSceneDesc::NodeList::head': a
    data member of a type Python has no way to hand over yet.

  What to expect
  --------------

  - The C++ QSSGSceneDesc::NodeList is created at the first use, not by
    'QSSGSceneDesc::NodeList(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a QSSGSceneDesc::NodeList back gives a copy the ritual
    made for Python, in a new cute QSSGSceneDesc::NodeList.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QSSGSceneDesc::NodeList'

  #  Qt's '~QSSGSceneDesc::NodeList()'. Naming it makes this a value class:
  #  Python owns every C++ QSSGSceneDesc::NodeList behind a cute one, and
  #  removes it by this ritual.
  __delete_ritual__ = 'ritual_ZN13QSSGSceneDesc8NodeListD1Ev'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QSSGSceneDesc::NodeList, each read and written
  #  by rituals of its own. A member that is a value of a class is read in
  #  place: what reading it gives stands for the member itself, so a change
  #  made through it changes this object, as in C++. One that cannot be
  #  changed has no function writing it, and writing it is refused.
  head = Field()
  count = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @head.GET
  def _getHead(self) -> Optional[int]:
    """
    Reads Qt's data member 'QSSGSceneDesc::Node **
    QSSGSceneDesc::NodeList::head'.
    """
    #  reads the data member Node ** QSSGSceneDesc::NodeList::head
    return self.uglySide.call('ritual_get_13QSSGSceneDesc8NodeList4head')

  @count.GET
  def _getCount(self) -> int:
    """
    Reads Qt's data member 'qsizetype QSSGSceneDesc::NodeList::count'.
    """
    #  reads the data member qsizetype QSSGSceneDesc::NodeList::count
    return self.uglySide.call('ritual_get_13QSSGSceneDesc8NodeList5count')

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @count.SET
  def _setCount(self, value: int) -> None:
    """
    Writes Qt's data member 'qsizetype QSSGSceneDesc::NodeList::count'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('count', value, int)
    #  writes the data member qsizetype QSSGSceneDesc::NodeList::count
    self.uglySide.call('ritual_set_13QSSGSceneDesc8NodeList5count', value)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __copy__(self) -> NodeList:
    """
    Gives a new QSSGSceneDesc::NodeList made by Qt's copy constructor: a C++
    QSSGSceneDesc::NodeList of its own, which Python owns, holding what this
    one holds.
    """
    return NodeList(self)

  def __deepcopy__(self, memo: dict) -> NodeList:
    """As '__copy__': C++ copies a QSSGSceneDesc::NodeList whole."""
    return NodeList(self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload(THIS)
  def __init__(self, other: NodeList) -> None:
    """
    Notes what was given, for Qt's 'QSSGSceneDesc::NodeList::NodeList(const
    QSSGSceneDesc::NodeList &other)', which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qssgscenedesc-nodelist.html#NodeList

    Parameters
    ----------

    other : NodeList
      Passed on as a value: Qt reads the C++ QSSGSceneDesc::NodeList, which
      stays Python's own.
    """
    #  QSSGSceneDesc::NodeList::NodeList(const QSSGSceneDesc::NodeList
    #      &other)
    self._noteCreation(NodeList, lambda: Rituals.callFrom(
        'QtQuick3DAssetUtils', 'ritual_ZN13QSSGSceneDesc8NodeListC1ERKS0_',
        self._valueOf(other),
    ))

  @overload(object, int)
  def __init__(self, data: object, n: int) -> None:
    """
    Notes what was given, for Qt's 'QSSGSceneDesc::NodeList::NodeList(void
    *const *data, qsizetype n)', which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qssgscenedesc-nodelist.html#NodeList

    Parameters
    ----------

    data : object
      Memory Qt reads: any object with the buffer protocol, as bytes, a
      bytearray, a memoryview or an array.array. Qt is handed where it begins
      and reads as much as it needs, as in C++. A list or tuple of numbers is
      made into numbers as C has them for the call. An int is taken as an
      address and passed on as it is, and None as no address.

    n : int
      Passed on as it is.
    """
    #  QSSGSceneDesc::NodeList::NodeList(void *const *data, qsizetype n)
    data = self._memoryOf(data, ctypes.c_void_p, False)
    self._noteCreation(NodeList, lambda: Rituals.callFrom(
        'QtQuick3DAssetUtils', 'ritual_ZN13QSSGSceneDesc8NodeListC1EPKPvx',
        data[0], n,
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
