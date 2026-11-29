"""
QSSGSceneDesc::Node binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtQuick3DAssetUtils/6.12.0/QtQuick3DAssetUtils/private/qssgscenedesc_p.h,
#  Qt 6.12.0. Changes made here are lost.
#
#  Qt means QSSGSceneDesc::Node to be private: it declares the class in a
#  header it calls private. cutienator does not care. Qt hands objects of the
#  class out all the same, and a class we are handed is a class we have.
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
from ..QtQuick3DRuntimeRender import QSSGRenderGraphObject

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Optional

  from ..QtCore import QByteArray
else:
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  QByteArray = WAIT['QByteArray']

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class Node(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's QSSGSceneDesc::Node: a plain Python object standing
  in front of one C++ QSSGSceneDesc::Node.

  C++ hands a QSSGSceneDesc::Node around as a copy, so every C++
  QSSGSceneDesc::Node behind a cute one is Python's own: it is removed, by
  the ritual named in '__delete_ritual__', when the cute object goes.

  What exists
  -----------

  Every function of Qt's QSSGSceneDesc::Node that has a ritual and that
  Python can call so far, 1 name in all: 'cleanupChildren'. It can be made
  from Python, in 3 ways; see '__init__'. The data members of Qt's
  QSSGSceneDesc::Node that Python can read are attributes, 8 in all: 'name',
  'scene', 'obj', 'children', 'properties', 'id', 'runtimeType', 'nodeType';
  see the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QSSGSceneDesc::Node::~Node()': the destructor: Python removes its
    C++ QSSGSceneDesc::Node by it, and has no other use for it.

  What to expect
  --------------

  - The C++ QSSGSceneDesc::Node is created at the first use, not by
    'QSSGSceneDesc::Node(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a QSSGSceneDesc::Node back gives a copy the ritual made
    for Python, in a new cute QSSGSceneDesc::Node.
  """

  #  The enums Qt writes inside QSSGSceneDesc::Node, each a class in here as
  #  in C++, and the names Qt has for the combinations of its flags enums.

  class Type(CuteNum, scoped=True):
    """
    The enum 'QSSGSceneDesc::Node::Type' of Qt, with the 11 names Qt gives in
    it. C++ keeps these names inside the enum, so the class that holds the
    enum does not have them.
    """

    Transform = Kee[int](0)
    Camera = Kee[int](1)
    Model = Kee[int](2)
    Texture = Kee[int](3)
    Material = Kee[int](4)
    Light = Kee[int](5)
    Mesh = Kee[int](6)
    Skin = Kee[int](7)
    Skeleton = Kee[int](8)
    Joint = Kee[int](9)
    MorphTarget = Kee[int](10)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QSSGSceneDesc::Node'

  #  Qt's '~QSSGSceneDesc::Node()'. Naming it makes this a value class:
  #  Python owns every C++ QSSGSceneDesc::Node behind a cute one, and removes
  #  it by this ritual.
  __delete_ritual__ = 'ritual_ZN13QSSGSceneDesc4NodeD1Ev'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QSSGSceneDesc::Node, each read and written by
  #  rituals of its own. A member that is a value of a class is read in
  #  place: what reading it gives stands for the member itself, so a change
  #  made through it changes this object, as in C++. One that cannot be
  #  changed has no function writing it, and writing it is refused.
  name = Field()
  scene = Field()
  obj = Field()
  children = Field()
  properties = Field()
  id = Field()
  runtimeType = Field()
  nodeType = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @name.GET
  def _getName(self) -> QByteArray:
    """
    Reads Qt's data member 'QByteArray QSSGSceneDesc::Node::name' in place:
    what it gives stands for the member itself, and a change made through it
    changes this QSSGSceneDesc::Node. It keeps this object alive while it is
    held.
    """
    #  reads the data member QByteArray QSSGSceneDesc::Node::name
    address = self.uglySide.call('ritual_get_13QSSGSceneDesc4Node4name')
    from ..QtCore import QByteArray
    return QByteArray._cuteInside(address, self)

  @scene.GET
  def _getScene(self) -> Optional[QSSGSceneDesc.Scene]:
    """
    Reads Qt's data member 'QSSGSceneDesc::Scene *
    QSSGSceneDesc::Node::scene'.
    """
    #  reads the data member Scene * QSSGSceneDesc::Node::scene
    address = self.uglySide.call('ritual_get_13QSSGSceneDesc4Node5scene')
    return QSSGSceneDesc.Scene._cuteAt(address)

  @obj.GET
  def _getObj(self) -> Optional[QObject]:
    """
    Reads Qt's data member 'QObject * QSSGSceneDesc::Node::obj'.
    """
    #  reads the data member QObject * QSSGSceneDesc::Node::obj
    address = self.uglySide.call('ritual_get_13QSSGSceneDesc4Node3obj')
    from ..QtCore import QObject
    return QObject._cuteAt(address)

  @children.GET
  def _getChildren(self) -> QList[Node]:
    """
    Reads Qt's data member 'QSSGSceneDesc::Node::ChildList
    QSSGSceneDesc::Node::children' in place: what it gives stands for the
    member itself, and a change made through it changes this
    QSSGSceneDesc::Node. It keeps this object alive while it is held.
    """
    #  reads the data member ChildList QSSGSceneDesc::Node::children
    address = self.uglySide.call('ritual_get_13QSSGSceneDesc4Node8children')
    return QList[Node]._cuteInside(address, self)

  @properties.GET
  def _getProperties(self) -> QList[QSSGSceneDesc.Property]:
    """
    Reads Qt's data member 'QSSGSceneDesc::Node::PropertyList
    QSSGSceneDesc::Node::properties' in place: what it gives stands for the
    member itself, and a change made through it changes this
    QSSGSceneDesc::Node. It keeps this object alive while it is held.
    """
    #  reads the data member PropertyList QSSGSceneDesc::Node::properties
    address = self.uglySide.call(
        'ritual_get_13QSSGSceneDesc4Node10properties',
    )
    return QList[QSSGSceneDesc.Property]._cuteInside(address, self)

  @id.GET
  def _getId(self) -> int:
    """
    Reads Qt's data member 'quint16 QSSGSceneDesc::Node::id'.
    """
    #  reads the data member quint16 QSSGSceneDesc::Node::id
    return self.uglySide.call('ritual_get_13QSSGSceneDesc4Node2id')

  @runtimeType.GET
  def _getRuntimeType(self) -> QSSGRenderGraphObject.Type:
    """
    Reads Qt's data member 'QSSGSceneDesc::Node::RuntimeType
    QSSGSceneDesc::Node::runtimeType'.
    """
    #  reads the data member RuntimeType QSSGSceneDesc::Node::runtimeType
    return QSSGRenderGraphObject.Type(self.uglySide.call(
        'ritual_get_13QSSGSceneDesc4Node11runtimeType',
    ))

  @nodeType.GET
  def _getNodeType(self) -> Type:
    """
    Reads Qt's data member 'QSSGSceneDesc::Node::Type
    QSSGSceneDesc::Node::nodeType'.
    """
    #  reads the data member Type QSSGSceneDesc::Node::nodeType
    return Node.Type(self.uglySide.call(
        'ritual_get_13QSSGSceneDesc4Node8nodeType',
    ))

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @name.SET
  def _setName(self, value: QByteArray) -> None:
    """
    Writes Qt's data member 'QByteArray QSSGSceneDesc::Node::name'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    from ..QtCore import QByteArray
    if not isinstance(value, QByteArray):
      raise TypeException('name', value, QByteArray)
    #  writes the data member QByteArray QSSGSceneDesc::Node::name
    self.uglySide.call(
        'ritual_set_13QSSGSceneDesc4Node4name', self._valueOf(value),
    )

  @scene.SET
  def _setScene(self, value: QSSGSceneDesc.Scene) -> None:
    """
    Writes Qt's data member 'QSSGSceneDesc::Scene *
    QSSGSceneDesc::Node::scene'. Anything but what the member holds is
    refused with 'TypeException'.
    """
    if not isinstance(value, (QSSGSceneDesc.Scene, NoneType)):
      raise TypeException('scene', value, QSSGSceneDesc.Scene, NoneType)
    #  writes the data member Scene * QSSGSceneDesc::Node::scene
    self.uglySide.call(
        'ritual_set_13QSSGSceneDesc4Node5scene', self._addressOf(value),
    )

  @obj.SET
  def _setObj(self, value: QObject) -> None:
    """
    Writes Qt's data member 'QObject * QSSGSceneDesc::Node::obj'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    from ..QtCore import QObject
    if not isinstance(value, (QObject, NoneType)):
      raise TypeException('obj', value, QObject, NoneType)
    #  writes the data member QObject * QSSGSceneDesc::Node::obj
    self.uglySide.call(
        'ritual_set_13QSSGSceneDesc4Node3obj',
        self._addressOf(value, 'QObject'),
    )

  @children.SET
  def _setChildren(self, value: QList[Node]) -> None:
    """
    Writes Qt's data member 'QSSGSceneDesc::Node::ChildList
    QSSGSceneDesc::Node::children'. Anything but what the member holds is
    refused with 'TypeException'.
    """
    if isinstance(value, (list, tuple)):
      value = QList[Node](value)
    if not isinstance(value, QList[Node]):
      raise TypeException('children', value, QList[Node])
    #  writes the data member ChildList QSSGSceneDesc::Node::children
    self.uglySide.call(
        'ritual_set_13QSSGSceneDesc4Node8children', self._valueOf(value),
    )

  @properties.SET
  def _setProperties(self, value: QList[QSSGSceneDesc.Property]) -> None:
    """
    Writes Qt's data member 'QSSGSceneDesc::Node::PropertyList
    QSSGSceneDesc::Node::properties'. Anything but what the member holds is
    refused with 'TypeException'.
    """
    if isinstance(value, (list, tuple)):
      value = QList[QSSGSceneDesc.Property](value)
    if not isinstance(value, QList[QSSGSceneDesc.Property]):
      raise TypeException('properties', value, QList[QSSGSceneDesc.Property])
    #  writes the data member PropertyList QSSGSceneDesc::Node::properties
    self.uglySide.call(
        'ritual_set_13QSSGSceneDesc4Node10properties', self._valueOf(value),
    )

  @id.SET
  def _setId(self, value: int) -> None:
    """
    Writes Qt's data member 'quint16 QSSGSceneDesc::Node::id'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('id', value, int)
    #  writes the data member quint16 QSSGSceneDesc::Node::id
    self.uglySide.call('ritual_set_13QSSGSceneDesc4Node2id', value)

  @runtimeType.SET
  def _setRuntimeType(self, value: QSSGRenderGraphObject.Type) -> None:
    """
    Writes Qt's data member 'QSSGSceneDesc::Node::RuntimeType
    QSSGSceneDesc::Node::runtimeType'. Anything but what the member holds is
    refused with 'TypeException'.
    """
    if not isinstance(value, QSSGRenderGraphObject.Type):
      raise TypeException('runtimeType', value, QSSGRenderGraphObject.Type)
    #  writes the data member RuntimeType QSSGSceneDesc::Node::runtimeType
    self.uglySide.call(
        'ritual_set_13QSSGSceneDesc4Node11runtimeType', value.value,
    )

  @nodeType.SET
  def _setNodeType(self, value: Type) -> None:
    """
    Writes Qt's data member 'QSSGSceneDesc::Node::Type
    QSSGSceneDesc::Node::nodeType'. Anything but what the member holds is
    refused with 'TypeException'.
    """
    if not isinstance(value, Node.Type):
      raise TypeException('nodeType', value, Node.Type)
    #  writes the data member Type QSSGSceneDesc::Node::nodeType
    self.uglySide.call(
        'ritual_set_13QSSGSceneDesc4Node8nodeType', value.value,
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __copy__(self) -> Node:
    """
    Gives a new QSSGSceneDesc::Node made by Qt's copy constructor: a C++
    QSSGSceneDesc::Node of its own, which Python owns, holding what this one
    holds.
    """
    return Node(self)

  def __deepcopy__(self, memo: dict) -> Node:
    """As '__copy__': C++ copies a QSSGSceneDesc::Node whole."""
    return Node(self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload(QByteArray, Type, QSSGRenderGraphObject.Type)
  def __init__(
      self,
      name: QByteArray,
      type: Type,
      rt: QSSGRenderGraphObject.Type,
  ) -> None:
    """
    Notes what was given, for Qt's 'QSSGSceneDesc::Node::Node(QByteArray
    name, Node::Type type, Node::RuntimeType rt)', which is called at the
    first use.

    Qt's own words: https://doc.qt.io/qt-6/qssgscenedesc-node.html#Node

    Parameters
    ----------

    name : QByteArray
      Passed on as a value: Qt reads the C++ QByteArray, which stays Python's
      own.

    type : Type
      Passed on as its number.

    rt : QSSGRenderGraphObject.Type
      Passed on as its number.
    """
    #  QSSGSceneDesc::Node::Node(QByteArray name, Node::Type type,
    #      Node::RuntimeType rt)
    self._noteCreation(Node, lambda: Rituals.call(
        'ritual_ZN13QSSGSceneDesc4NodeC1E10QByteArrayNS0_4TypeEN21QSSGRende'
        'rGraphObject4TypeE',
        self._valueOf(name), type.value, rt.value,
    ))

  @overload(Type, QSSGRenderGraphObject.Type)
  def __init__(self, type: Type, rt: QSSGRenderGraphObject.Type) -> None:
    """
    Notes what was given, for Qt's 'QSSGSceneDesc::Node::Node(Node::Type
    type, Node::RuntimeType rt)', which is called at the first use.

    Qt's own words: https://doc.qt.io/qt-6/qssgscenedesc-node.html#Node

    Parameters
    ----------

    type : Type
      Passed on as its number.

    rt : QSSGRenderGraphObject.Type
      Passed on as its number.
    """
    #  QSSGSceneDesc::Node::Node(Node::Type type, Node::RuntimeType rt)
    self._noteCreation(Node, lambda: Rituals.call(
        'ritual_ZN13QSSGSceneDesc4NodeC1ENS0_4TypeEN21QSSGRenderGraphObject'
        '4TypeE',
        type.value, rt.value,
    ))

  @overload(THIS)
  def __init__(self, other: Node) -> None:
    """
    Notes what was given, for Qt's 'QSSGSceneDesc::Node::Node(const
    QSSGSceneDesc::Node &other)', which is called at the first use.

    Qt's own words: https://doc.qt.io/qt-6/qssgscenedesc-node.html#Node

    Parameters
    ----------

    other : Node
      Passed on as a value: Qt reads the C++ QSSGSceneDesc::Node, which stays
      Python's own.
    """
    #  QSSGSceneDesc::Node::Node(const QSSGSceneDesc::Node &other)
    self._noteCreation(Node, lambda: Rituals.call(
        'ritual_ZN13QSSGSceneDesc4NodeC1ERKS0_', self._valueOf(other),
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

  def cleanupChildren(self) -> None:
    """
    Calls Qt's 'void QSSGSceneDesc::Node::cleanupChildren()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qssgscenedesc-node.html#cleanupChildren
    """
    #  void QSSGSceneDesc::Node::cleanupChildren()
    self.uglySide.call('ritual_ZN13QSSGSceneDesc4Node15cleanupChildrenEv')
