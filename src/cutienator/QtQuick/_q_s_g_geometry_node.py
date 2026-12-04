"""
QSGGeometryNode binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtQuick/qsgnode.h, Qt 6.12.0. Changes made here are lost.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.waitaminute import TypeException

from ..cute import WAIT
from ..occult import Rituals
from ..QtCore import QHash
from . import QSGBasicGeometryNode

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Optional

  from . import QSGGeometryNodePrivate, QSGMaterial
else:
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  QSGGeometryNodePrivate = WAIT['QSGGeometryNodePrivate']
  QSGMaterial = WAIT['QSGMaterial']

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class QSGGeometryNode(QSGBasicGeometryNode):
  """
  The cute side of Qt's QSGGeometryNode: a plain Python object standing in
  front of one C++ QSGGeometryNode.

  It is built on the cute 'QSGBasicGeometryNode', as Qt's QSGGeometryNode is
  built on Qt's QSGBasicGeometryNode, and has everything that class has.

  What exists
  -----------

  Every function of Qt's QSGGeometryNode that has a ritual and that Python
  can call so far, 9 names in all: 'setMaterial', 'material',
  'setOpaqueMaterial', 'opaqueMaterial', 'activeMaterial', 'setRenderOrder',
  'renderOrder', 'setInheritedOpacity', 'inheritedOpacity'. It can be made
  from Python, in 2 ways; see '__init__'. The data members of Qt's
  QSGGeometryNode that Python can read are attributes, 4 in all:
  'm_render_order', 'm_material', 'm_opaque_material', 'm_opacity'; see the
  section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QSGGeometryNode::~QSGGeometryNode()': the destructor: Python never
    removes a C++ QSGGeometryNode.

  What to expect
  --------------

  - The C++ QSGGeometryNode is created at the first use, not by
    'QSGGeometryNode(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++ QSGGeometryNode.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QSGGeometryNode'

  #  What C++ makes a QSGGeometryNode of, unasked, where a QSGGeometryNode is
  #  taken: the one argument of each constructor Qt does not declare
  #  'explicit'. A call given one of these where a QSGGeometryNode is taken
  #  makes one of it; see 'CuteSpace'.
  __implicit_from__ = ('QSGGeometryNodePrivate',)

  #  A C++ QSGGeometryNode Python makes is of a Cute++ class, in which Python
  #  can take functions over. This ritual hands one over; see
  #  'CuteMixin._takeOver'.
  __take_ritual__ = 'ritual_take_QSGGeometryNode'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QSGGeometryNode, each read and written by
  #  rituals of its own. A member that is a value of a class is read in
  #  place: what reading it gives stands for the member itself, so a change
  #  made through it changes this object, as in C++. One that cannot be
  #  changed has no function writing it, and writing it is refused.
  m_render_order = Field()
  m_material = Field()
  m_opaque_material = Field()
  m_opacity = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_render_order.GET
  def _getM_render_order(self) -> int:
    """
    Reads Qt's data member 'int QSGGeometryNode::m_render_order'.
    """
    #  reads the data member int QSGGeometryNode::m_render_order
    return self._callAs(
        'QSGGeometryNode', 'ritual_get_15QSGGeometryNode14m_render_order',
    )

  @m_material.GET
  def _getM_material(self) -> Optional[QSGMaterial]:
    """
    Reads Qt's data member 'QSGMaterial * QSGGeometryNode::m_material'.
    """
    #  reads the data member QSGMaterial * QSGGeometryNode::m_material
    address = self._callAs(
        'QSGGeometryNode', 'ritual_get_15QSGGeometryNode10m_material',
    )
    from . import QSGMaterial
    return QSGMaterial._cuteAt(address)

  @m_opaque_material.GET
  def _getM_opaque_material(self) -> Optional[QSGMaterial]:
    """
    Reads Qt's data member 'QSGMaterial *
    QSGGeometryNode::m_opaque_material'.
    """
    #  reads the data member QSGMaterial * QSGGeometryNode::m_opaque_material
    address = self._callAs(
        'QSGGeometryNode', 'ritual_get_15QSGGeometryNode17m_opaque_material',
    )
    from . import QSGMaterial
    return QSGMaterial._cuteAt(address)

  @m_opacity.GET
  def _getM_opacity(self) -> float:
    """
    Reads Qt's data member 'qreal QSGGeometryNode::m_opacity'.
    """
    #  reads the data member qreal QSGGeometryNode::m_opacity
    return self._callAs(
        'QSGGeometryNode', 'ritual_get_15QSGGeometryNode9m_opacity',
    )

  def material(self) -> Optional[QSGMaterial]:
    """
    Calls Qt's 'QSGMaterial *QSGGeometryNode::material() const'.

    Qt's own words: https://doc.qt.io/qt-6/qsggeometrynode.html#material

    Returns
    -------

    Optional[QSGMaterial]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QSGMaterial *QSGGeometryNode::material() const
    address = self._callAs(
        'QSGGeometryNode', 'ritual_ZNK15QSGGeometryNode8materialEv',
    )
    from . import QSGMaterial
    return QSGMaterial._cuteAt(address)

  def opaqueMaterial(self) -> Optional[QSGMaterial]:
    """
    Calls Qt's 'QSGMaterial *QSGGeometryNode::opaqueMaterial() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qsggeometrynode.html#opaqueMaterial

    Returns
    -------

    Optional[QSGMaterial]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QSGMaterial *QSGGeometryNode::opaqueMaterial() const
    address = self._callAs(
        'QSGGeometryNode', 'ritual_ZNK15QSGGeometryNode14opaqueMaterialEv',
    )
    from . import QSGMaterial
    return QSGMaterial._cuteAt(address)

  def activeMaterial(self) -> Optional[QSGMaterial]:
    """
    Calls Qt's 'QSGMaterial *QSGGeometryNode::activeMaterial() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qsggeometrynode.html#activeMaterial

    Returns
    -------

    Optional[QSGMaterial]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QSGMaterial *QSGGeometryNode::activeMaterial() const
    address = self._callAs(
        'QSGGeometryNode', 'ritual_ZNK15QSGGeometryNode14activeMaterialEv',
    )
    from . import QSGMaterial
    return QSGMaterial._cuteAt(address)

  def renderOrder(self) -> int:
    """
    Calls Qt's 'int QSGGeometryNode::renderOrder() const'.

    Qt's own words: https://doc.qt.io/qt-6/qsggeometrynode.html#renderOrder
    """
    #  int QSGGeometryNode::renderOrder() const
    return self._callAs(
        'QSGGeometryNode', 'ritual_ZNK15QSGGeometryNode11renderOrderEv',
    )

  def inheritedOpacity(self) -> float:
    """
    Calls Qt's 'qreal QSGGeometryNode::inheritedOpacity() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qsggeometrynode.html#inheritedOpacity
    """
    #  qreal QSGGeometryNode::inheritedOpacity() const
    return self._callAs(
        'QSGGeometryNode', 'ritual_ZNK15QSGGeometryNode16inheritedOpacityEv',
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_render_order.SET
  def _setM_render_order(self, value: int) -> None:
    """
    Writes Qt's data member 'int QSGGeometryNode::m_render_order'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('m_render_order', value, int)
    #  writes the data member int QSGGeometryNode::m_render_order
    self._callAs(
        'QSGGeometryNode', 'ritual_set_15QSGGeometryNode14m_render_order',
        value,
    )

  @m_material.SET
  def _setM_material(self, value: QSGMaterial) -> None:
    """
    Writes Qt's data member 'QSGMaterial * QSGGeometryNode::m_material'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    from . import QSGMaterial
    if not isinstance(value, (QSGMaterial, NoneType)):
      raise TypeException('m_material', value, QSGMaterial, NoneType)
    #  writes the data member QSGMaterial * QSGGeometryNode::m_material
    self._callAs(
        'QSGGeometryNode', 'ritual_set_15QSGGeometryNode10m_material',
        self._addressOf(value),
    )

  @m_opaque_material.SET
  def _setM_opaque_material(self, value: QSGMaterial) -> None:
    """
    Writes Qt's data member 'QSGMaterial *
    QSGGeometryNode::m_opaque_material'. Anything but what the member holds
    is refused with 'TypeException'.
    """
    from . import QSGMaterial
    if not isinstance(value, (QSGMaterial, NoneType)):
      raise TypeException('m_opaque_material', value, QSGMaterial, NoneType)
    #  writes the data member QSGMaterial *
    #      QSGGeometryNode::m_opaque_material
    self._callAs(
        'QSGGeometryNode', 'ritual_set_15QSGGeometryNode17m_opaque_material',
        self._addressOf(value),
    )

  @m_opacity.SET
  def _setM_opacity(self, value: float) -> None:
    """
    Writes Qt's data member 'qreal QSGGeometryNode::m_opacity'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (int, float)):
      raise TypeException('m_opacity', value, int, float)
    #  writes the data member qreal QSGGeometryNode::m_opacity
    self._callAs(
        'QSGGeometryNode', 'ritual_set_15QSGGeometryNode9m_opacity', value,
    )

  @overload(QSGMaterial)
  @overload(NoneType)
  def setMaterial(self, material: Optional[QSGMaterial]) -> None:
    """
    Calls Qt's 'void QSGGeometryNode::setMaterial(QSGMaterial *material)'.

    Qt's own words: https://doc.qt.io/qt-6/qsggeometrynode.html#setMaterial

    Parameters
    ----------

    material : Optional[QSGMaterial]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QSGGeometryNode::setMaterial(QSGMaterial *material)
    self._callAs(
        'QSGGeometryNode',
        'ritual_ZN15QSGGeometryNode11setMaterialEP11QSGMaterial',
        self._addressOf(material),
    )

  @overload(QSGMaterial)
  @overload(NoneType)
  def setOpaqueMaterial(self, material: Optional[QSGMaterial]) -> None:
    """
    Calls Qt's 'void QSGGeometryNode::setOpaqueMaterial(QSGMaterial
    *material)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qsggeometrynode.html#setOpaqueMaterial

    Parameters
    ----------

    material : Optional[QSGMaterial]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QSGGeometryNode::setOpaqueMaterial(QSGMaterial *material)
    self._callAs(
        'QSGGeometryNode',
        'ritual_ZN15QSGGeometryNode17setOpaqueMaterialEP11QSGMaterial',
        self._addressOf(material),
    )

  @overload(int)
  def setRenderOrder(self, order: int) -> None:
    """
    Calls Qt's 'void QSGGeometryNode::setRenderOrder(int order)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qsggeometrynode.html#setRenderOrder

    Parameters
    ----------

    order : int
      Passed on as it is.
    """
    #  void QSGGeometryNode::setRenderOrder(int order)
    self._callAs(
        'QSGGeometryNode', 'ritual_ZN15QSGGeometryNode14setRenderOrderEi',
        order,
    )

  @overload(float)
  def setInheritedOpacity(self, opacity: float) -> None:
    """
    Calls Qt's 'void QSGGeometryNode::setInheritedOpacity(qreal opacity)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qsggeometrynode.html#setInheritedOpacity

    Parameters
    ----------

    opacity : float
      Passed on as it is.
    """
    #  void QSGGeometryNode::setInheritedOpacity(qreal opacity)
    self._callAs(
        'QSGGeometryNode',
        'ritual_ZN15QSGGeometryNode19setInheritedOpacityEd',
        opacity,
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

  @overload()
  def __init__(self) -> None:
    """
    Notes what was given, for Qt's 'QSGGeometryNode::QSGGeometryNode()',
    which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qsggeometrynode.html#QSGGeometryNode
    """
    #  QSGGeometryNode::QSGGeometryNode()
    self._noteCreation(QSGGeometryNode, lambda: Rituals.callFrom(
        'QtQuick', 'ritual_ZN15QSGGeometryNodeC1Ev'))

  @overload(QSGGeometryNodePrivate)
  def __init__(self, dd: QSGGeometryNodePrivate) -> None:
    """
    Notes what was given, for Qt's
    'QSGGeometryNode::QSGGeometryNode(QSGGeometryNodePrivate &dd)', which is
    called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qsggeometrynode.html#QSGGeometryNode

    Parameters
    ----------

    dd : QSGGeometryNodePrivate
      Passed on as the address of its C++ object, which Qt reads and may
      change: the change is seen in the object.
    """
    #  QSGGeometryNode::QSGGeometryNode(QSGGeometryNodePrivate &dd)
    self._noteCreation(QSGGeometryNode, lambda: Rituals.callFrom(
        'QtQuick', 'ritual_ZN15QSGGeometryNodeC1ER22QSGGeometryNodePrivate',
        self._addressOf(dd)))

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


#  Qt's 'QHash<int, QSGGeometryNode *>': the QHash from a number to
#  QSGGeometryNode, which 'QHash[int, QSGGeometryNode]' gives. It is
#  completed here, in the file of the class of its values.
QHash.createKind(
    int, QSGGeometryNode, 'address',
    make='ritual_map_make_QHash_int_QSGGeometryNode_ptr',
    put='ritual_map_put_QHash_int_QSGGeometryNode_ptr',
    size='ritual_map_size_QHash_int_QSGGeometryNode_ptr',
    key='ritual_map_key_QHash_int_QSGGeometryNode_ptr',
    value='ritual_map_value_QHash_int_QSGGeometryNode_ptr',
    has='ritual_map_has_QHash_int_QSGGeometryNode_ptr',
    get='ritual_map_get_QHash_int_QSGGeometryNode_ptr',
    drop='ritual_map_drop_QHash_int_QSGGeometryNode_ptr',
)
