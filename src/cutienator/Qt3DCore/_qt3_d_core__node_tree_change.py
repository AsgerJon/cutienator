"""
Qt3DCore::NodeTreeChange binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  Qt3DCore/6.12.0/Qt3DCore/private/qabstractaspect_p.h, Qt 6.12.0. Changes
#  made here are lost.
#
#  Qt means Qt3DCore::NodeTreeChange to be private: it declares the class in
#  a header it calls private. cutienator does not care. Qt hands objects of
#  the class out all the same, and a class we are handed is a class we have.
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


class NodeTreeChange(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's Qt3DCore::NodeTreeChange: a plain Python object
  standing in front of one C++ Qt3DCore::NodeTreeChange.

  C++ hands a Qt3DCore::NodeTreeChange around as a copy, so every C++
  Qt3DCore::NodeTreeChange behind a cute one is Python's own: it is removed,
  by the ritual named in '__delete_ritual__', when the cute object goes.

  What exists
  -----------

  No function of Qt's Qt3DCore::NodeTreeChange yet. It can be made from
  Python, in 2 ways; see '__init__'. The data members of Qt's
  Qt3DCore::NodeTreeChange that Python can read are attributes, 4 in all:
  'id', 'metaObj', 'type', 'node'; see the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'Qt3DCore::NodeTreeChange::~NodeTreeChange()': the destructor:
    Python removes its C++ Qt3DCore::NodeTreeChange by it, and has no other
    use for it.

  What to expect
  --------------

  - The C++ Qt3DCore::NodeTreeChange is created at the first use, not by
    'Qt3DCore::NodeTreeChange(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a Qt3DCore::NodeTreeChange back gives a copy the ritual
    made for Python, in a new cute Qt3DCore::NodeTreeChange.
  """

  #  The enums Qt writes inside Qt3DCore::NodeTreeChange, each a class in
  #  here as in C++, and the names Qt has for the combinations of its flags
  #  enums.

  class NodeTreeChangeType(CuteNum):
    """
    The enum 'Qt3DCore::NodeTreeChange::NodeTreeChangeType' of Qt, with the 2
    names Qt gives in it.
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
  __qt_class__ = 'Qt3DCore::NodeTreeChange'

  #  Qt's '~Qt3DCore::NodeTreeChange()'. Naming it makes this a value class:
  #  Python owns every C++ Qt3DCore::NodeTreeChange behind a cute one, and
  #  removes it by this ritual.
  __delete_ritual__ = 'ritual_ZN8Qt3DCore14NodeTreeChangeD1Ev'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's Qt3DCore::NodeTreeChange, each read and written
  #  by rituals of its own. A member that is a value of a class is read in
  #  place: what reading it gives stands for the member itself, so a change
  #  made through it changes this object, as in C++. One that cannot be
  #  changed has no function writing it, and writing it is refused.
  id = Field()
  metaObj = Field()
  type = Field()
  node = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @id.GET
  def _getId(self) -> Qt3DCore.QNodeId:
    """
    Reads Qt's data member 'Qt3DCore::QNodeId Qt3DCore::NodeTreeChange::id'
    in place: what it gives stands for the member itself, and a change made
    through it changes this Qt3DCore::NodeTreeChange. It keeps this object
    alive while it is held.
    """
    #  reads the data member Qt3DCore::QNodeId Qt3DCore::NodeTreeChange::id
    address = self.uglySide.call('ritual_get_8Qt3DCore14NodeTreeChange2id')
    return Qt3DCore.QNodeId._cuteInside(address, self)

  @metaObj.GET
  def _getMetaObj(self) -> Optional[QMetaObject]:
    """
    Reads Qt's data member 'const QMetaObject *
    Qt3DCore::NodeTreeChange::metaObj'.
    """
    #  reads the data member const QMetaObject *
    #      Qt3DCore::NodeTreeChange::metaObj
    address = self.uglySide.call(
        'ritual_get_8Qt3DCore14NodeTreeChange7metaObj',
    )
    from ..QtCore import QMetaObject
    return QMetaObject._cuteAt(address)

  @type.GET
  def _getType(self) -> NodeTreeChangeType:
    """
    Reads Qt's data member 'Qt3DCore::NodeTreeChange::NodeTreeChangeType
    Qt3DCore::NodeTreeChange::type'.
    """
    #  reads the data member NodeTreeChangeType
    #      Qt3DCore::NodeTreeChange::type
    return NodeTreeChange.NodeTreeChangeType(self.uglySide.call(
        'ritual_get_8Qt3DCore14NodeTreeChange4type',
    ))

  @node.GET
  def _getNode(self) -> Optional[Qt3DCore.QNode]:
    """
    Reads Qt's data member 'Qt3DCore::QNode *
    Qt3DCore::NodeTreeChange::node'.
    """
    #  reads the data member Qt3DCore::QNode * Qt3DCore::NodeTreeChange::node
    address = self.uglySide.call('ritual_get_8Qt3DCore14NodeTreeChange4node')
    return Qt3DCore.QNode._cuteAt(address)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @id.SET
  def _setId(self, value: Qt3DCore.QNodeId) -> None:
    """
    Writes Qt's data member 'Qt3DCore::QNodeId Qt3DCore::NodeTreeChange::id'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, Qt3DCore.QNodeId):
      raise TypeException('id', value, Qt3DCore.QNodeId)
    #  writes the data member Qt3DCore::QNodeId Qt3DCore::NodeTreeChange::id
    self.uglySide.call(
        'ritual_set_8Qt3DCore14NodeTreeChange2id', self._valueOf(value),
    )

  @metaObj.SET
  def _setMetaObj(self, value: QMetaObject) -> None:
    """
    Writes Qt's data member 'const QMetaObject *
    Qt3DCore::NodeTreeChange::metaObj'. Anything but what the member holds is
    refused with 'TypeException'.
    """
    from ..QtCore import QMetaObject
    if not isinstance(value, (QMetaObject, NoneType)):
      raise TypeException('metaObj', value, QMetaObject, NoneType)
    #  writes the data member const QMetaObject *
    #      Qt3DCore::NodeTreeChange::metaObj
    self.uglySide.call(
        'ritual_set_8Qt3DCore14NodeTreeChange7metaObj',
        self._addressOf(value, 'QMetaObject'),
    )

  @type.SET
  def _setType(self, value: NodeTreeChangeType) -> None:
    """
    Writes Qt's data member 'Qt3DCore::NodeTreeChange::NodeTreeChangeType
    Qt3DCore::NodeTreeChange::type'. Anything but what the member holds is
    refused with 'TypeException'.
    """
    if not isinstance(value, NodeTreeChange.NodeTreeChangeType):
      raise TypeException('type', value, NodeTreeChange.NodeTreeChangeType)
    #  writes the data member NodeTreeChangeType
    #      Qt3DCore::NodeTreeChange::type
    self.uglySide.call(
        'ritual_set_8Qt3DCore14NodeTreeChange4type', value.value,
    )

  @node.SET
  def _setNode(self, value: Qt3DCore.QNode) -> None:
    """
    Writes Qt's data member 'Qt3DCore::QNode *
    Qt3DCore::NodeTreeChange::node'. Anything but what the member holds is
    refused with 'TypeException'.
    """
    if not isinstance(value, (Qt3DCore.QNode, NoneType)):
      raise TypeException('node', value, Qt3DCore.QNode, NoneType)
    #  writes the data member Qt3DCore::QNode *
    #      Qt3DCore::NodeTreeChange::node
    self.uglySide.call(
        'ritual_set_8Qt3DCore14NodeTreeChange4node', self._addressOf(value),
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __copy__(self) -> NodeTreeChange:
    """
    Gives a new Qt3DCore::NodeTreeChange made by Qt's copy constructor: a C++
    Qt3DCore::NodeTreeChange of its own, which Python owns, holding what this
    one holds.
    """
    return NodeTreeChange(self)

  def __deepcopy__(self, memo: dict) -> NodeTreeChange:
    """As '__copy__': C++ copies a Qt3DCore::NodeTreeChange whole."""
    return NodeTreeChange(self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload()
  def __init__(self) -> None:
    """
    Notes what was given, for Qt's
    'Qt3DCore::NodeTreeChange::NodeTreeChange()', which is called at the
    first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3dcore-nodetreechange.html#NodeTreeChange
    """
    #  Qt3DCore::NodeTreeChange::NodeTreeChange()
    self._noteCreation(NodeTreeChange, lambda: Rituals.callFrom(
        'Qt3DCore', 'ritual_ZN8Qt3DCore14NodeTreeChangeC1Ev',
    ))

  @overload(THIS)
  def __init__(self, other: NodeTreeChange) -> None:
    """
    Notes what was given, for Qt's
    'Qt3DCore::NodeTreeChange::NodeTreeChange(const Qt3DCore::NodeTreeChange
    &other)', which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3dcore-nodetreechange.html#NodeTreeChange

    Parameters
    ----------

    other : NodeTreeChange
      Passed on as a value: Qt reads the C++ Qt3DCore::NodeTreeChange, which
      stays Python's own.
    """
    #  Qt3DCore::NodeTreeChange::NodeTreeChange(const
    #      Qt3DCore::NodeTreeChange &other)
    self._noteCreation(NodeTreeChange, lambda: Rituals.callFrom(
        'Qt3DCore', 'ritual_ZN8Qt3DCore14NodeTreeChangeC1ERKS0_',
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


#  Qt's 'QList<Qt3DCore::NodeTreeChange>': the list of
#  Qt3DCore::NodeTreeChange, which 'QList[NodeTreeChange]' gives. It is made
#  here, so that there is one as soon as there can be a
#  Qt3DCore::NodeTreeChange.
QList.createSpecialization(
    NodeTreeChange, 'value',
    make='ritual_list_make_Qt3DCore__NodeTreeChange',
    add='ritual_list_add_Qt3DCore__NodeTreeChange',
    size='ritual_list_size_Qt3DCore__NodeTreeChange',
    at='ritual_list_at_Qt3DCore__NodeTreeChange',
    drop='ritual_list_drop_Qt3DCore__NodeTreeChange',
)
