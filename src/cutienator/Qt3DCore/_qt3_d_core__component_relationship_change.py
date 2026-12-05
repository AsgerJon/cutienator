"""
Qt3DCore::ComponentRelationshipChange binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  Qt3DCore/6.12.0/Qt3DCore/private/qchangearbiter_p.h, Qt 6.12.0. Changes
#  made here are lost.
#
#  Qt means Qt3DCore::ComponentRelationshipChange to be private: it declares
#  the class in a header it calls private. cutienator does not care. Qt hands
#  objects of the class out all the same, and a class we are handed is a
#  class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.keenum import Kee
from worktoy.waitaminute import TypeException

from ..cute import CuteMixin, CuteNum, MetaCute, WAIT
from ..occult import Rituals
from ..QtCore import QList

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Optional

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class ComponentRelationshipChange(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's Qt3DCore::ComponentRelationshipChange: a plain Python
  object standing in front of one C++ Qt3DCore::ComponentRelationshipChange.

  C++ hands a Qt3DCore::ComponentRelationshipChange around as a copy, so
  every C++ Qt3DCore::ComponentRelationshipChange behind a cute one is
  Python's own: it is removed, by the ritual named in '__delete_ritual__',
  when the cute object goes.

  What exists
  -----------

  No function of Qt's Qt3DCore::ComponentRelationshipChange yet. It can be
  made from Python, in 2 ways; see '__init__'. The data members of Qt's
  Qt3DCore::ComponentRelationshipChange that Python can read are attributes,
  3 in all: 'node', 'subNode', 'change'; see the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's
    'Qt3DCore::ComponentRelationshipChange::~ComponentRelationshipChange()':
    the destructor: Python removes its C++
    Qt3DCore::ComponentRelationshipChange by it, and has no other use for it.

  What to expect
  --------------

  - The C++ Qt3DCore::ComponentRelationshipChange is created at the first
    use, not by 'Qt3DCore::ComponentRelationshipChange(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a Qt3DCore::ComponentRelationshipChange back gives a
    copy the ritual made for Python, in a new cute
    Qt3DCore::ComponentRelationshipChange.
  """

  #  The enums Qt writes inside Qt3DCore::ComponentRelationshipChange, each a
  #  class in here as in C++, and the names Qt has for the combinations of
  #  its flags enums.

  class RelationShip(CuteNum):
    """
    The enum 'Qt3DCore::ComponentRelationshipChange::RelationShip' of Qt,
    with the 2 names Qt gives in it.
    """

    Added = Kee[int](0)
    Removed = Kee[int](1)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'Qt3DCore::ComponentRelationshipChange'

  #  Qt's '~Qt3DCore::ComponentRelationshipChange()'. Naming it makes this a
  #  value class: Python owns every C++ Qt3DCore::ComponentRelationshipChange
  #  behind a cute one, and removes it by this ritual.
  __delete_ritual__ = 'ritual_ZN8Qt3DCore27ComponentRelationshipChangeD1Ev'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's Qt3DCore::ComponentRelationshipChange, each
  #  read and written by rituals of its own. A member that is a value of a
  #  class is read in place: what reading it gives stands for the member
  #  itself, so a change made through it changes this object, as in C++. One
  #  that cannot be changed has no function writing it, and writing it is
  #  refused.
  node = Field()
  subNode = Field()
  change = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @node.GET
  def _getNode(self) -> Optional[Qt3DCore.QNode]:
    """
    Reads Qt's data member 'Qt3DCore::QNode *
    Qt3DCore::ComponentRelationshipChange::node'.
    """
    #  reads the data member QNode *
    #      Qt3DCore::ComponentRelationshipChange::node
    address = self.uglySide.call(
        'ritual_get_8Qt3DCore27ComponentRelationshipChange4node',
    )
    return Qt3DCore.QNode._cuteAt(address)

  @subNode.GET
  def _getSubNode(self) -> Optional[Qt3DCore.QNode]:
    """
    Reads Qt's data member 'Qt3DCore::QNode *
    Qt3DCore::ComponentRelationshipChange::subNode'.
    """
    #  reads the data member QNode *
    #      Qt3DCore::ComponentRelationshipChange::subNode
    address = self.uglySide.call(
        'ritual_get_8Qt3DCore27ComponentRelationshipChange7subNode',
    )
    return Qt3DCore.QNode._cuteAt(address)

  @change.GET
  def _getChange(self) -> RelationShip:
    """
    Reads Qt's data member
    'Qt3DCore::ComponentRelationshipChange::RelationShip
    Qt3DCore::ComponentRelationshipChange::change'.
    """
    #  reads the data member RelationShip
    #      Qt3DCore::ComponentRelationshipChange::change
    return ComponentRelationshipChange.RelationShip(self.uglySide.call(
        'ritual_get_8Qt3DCore27ComponentRelationshipChange6change',
    ))

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @node.SET
  def _setNode(self, value: Qt3DCore.QNode) -> None:
    """
    Writes Qt's data member 'Qt3DCore::QNode *
    Qt3DCore::ComponentRelationshipChange::node'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (Qt3DCore.QNode, NoneType)):
      raise TypeException('node', value, Qt3DCore.QNode, NoneType)
    #  writes the data member QNode *
    #      Qt3DCore::ComponentRelationshipChange::node
    self.uglySide.call(
        'ritual_set_8Qt3DCore27ComponentRelationshipChange4node',
        self._addressOf(value),
    )

  @subNode.SET
  def _setSubNode(self, value: Qt3DCore.QNode) -> None:
    """
    Writes Qt's data member 'Qt3DCore::QNode *
    Qt3DCore::ComponentRelationshipChange::subNode'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (Qt3DCore.QNode, NoneType)):
      raise TypeException('subNode', value, Qt3DCore.QNode, NoneType)
    #  writes the data member QNode *
    #      Qt3DCore::ComponentRelationshipChange::subNode
    self.uglySide.call(
        'ritual_set_8Qt3DCore27ComponentRelationshipChange7subNode',
        self._addressOf(value),
    )

  @change.SET
  def _setChange(self, value: RelationShip) -> None:
    """
    Writes Qt's data member
    'Qt3DCore::ComponentRelationshipChange::RelationShip
    Qt3DCore::ComponentRelationshipChange::change'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, ComponentRelationshipChange.RelationShip):
      raise TypeException(
          'change', value, ComponentRelationshipChange.RelationShip)
    #  writes the data member RelationShip
    #      Qt3DCore::ComponentRelationshipChange::change
    self.uglySide.call(
        'ritual_set_8Qt3DCore27ComponentRelationshipChange6change',
        value.value,
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __copy__(self) -> ComponentRelationshipChange:
    """
    Gives a new Qt3DCore::ComponentRelationshipChange made by Qt's copy
    constructor: a C++ Qt3DCore::ComponentRelationshipChange of its own,
    which Python owns, holding what this one holds.
    """
    return ComponentRelationshipChange(self)

  def __deepcopy__(self, memo: dict) -> ComponentRelationshipChange:
    """As '__copy__': C++ copies a Qt3DCore::ComponentRelationshipChange whole."""
    return ComponentRelationshipChange(self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload()
  def __init__(self) -> None:
    """
    Notes what was given, for Qt's
    'Qt3DCore::ComponentRelationshipChange::ComponentRelationshipChange()',
    which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3dcore-componentrelationshipchange.html
    """
    #  Qt3DCore::ComponentRelationshipChange::ComponentRelationshipChange()
    self._noteCreation(ComponentRelationshipChange, lambda: Rituals.callFrom(
        'Qt3DCore', 'ritual_ZN8Qt3DCore27ComponentRelationshipChangeC1Ev',
    ))

  @overload(THIS)
  def __init__(self, other: ComponentRelationshipChange) -> None:
    """
    Notes what was given, for Qt's
    'Qt3DCore::ComponentRelationshipChange::ComponentRelationshipChange(const
    Qt3DCore::ComponentRelationshipChange &other)', which is called at the
    first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3dcore-componentrelationshipchange.html

    Parameters
    ----------

    other : ComponentRelationshipChange
      Passed on as a value: Qt reads the C++
      Qt3DCore::ComponentRelationshipChange, which stays Python's own.
    """
    #  Qt3DCore::ComponentRelationshipChange::
    #      ComponentRelationshipChange(const
    #      Qt3DCore::ComponentRelationshipChange &other)
    self._noteCreation(ComponentRelationshipChange, lambda: Rituals.callFrom(
        'Qt3DCore',
        'ritual_ZN8Qt3DCore27ComponentRelationshipChangeC1ERKS0_',
        self._valueOf(other),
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


#  Qt's 'QList<Qt3DCore::ComponentRelationshipChange>': the list of
#  Qt3DCore::ComponentRelationshipChange, which
#  'QList[ComponentRelationshipChange]' gives. It is made here, so that there
#  is one as soon as there can be a Qt3DCore::ComponentRelationshipChange.
QList.createSpecialization(
    ComponentRelationshipChange, 'value',
    make='ritual_list_make_Qt3DCore__ComponentRelationshipChange',
    add='ritual_list_add_Qt3DCore__ComponentRelationshipChange',
    size='ritual_list_size_Qt3DCore__ComponentRelationshipChange',
    at='ritual_list_at_Qt3DCore__ComponentRelationshipChange',
    drop='ritual_list_drop_Qt3DCore__ComponentRelationshipChange',
)
