"""
Qt3DAnimation::Animation::ClipBlendNodeVisitor binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  Qt3DAnimation/6.12.0/Qt3DAnimation/private/clipblendnodevisitor_p.h, Qt
#  6.12.0. Changes made here are lost.
#
#  Qt means Qt3DAnimation::Animation::ClipBlendNodeVisitor to be private: it
#  declares the class in a header it calls private. cutienator does not care.
#  Qt hands objects of the class out all the same, and a class we are handed
#  is a class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.keenum import Kee
from worktoy.waitaminute import TypeException

from ..cute import CuteMixin, CuteNum, MetaCute, WAIT
from ..occult import Rituals
from . import Qt3DAnimation

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Never, Optional

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class ClipBlendNodeVisitor(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's Qt3DAnimation::Animation::ClipBlendNodeVisitor: a
  plain Python object standing in front of one C++
  Qt3DAnimation::Animation::ClipBlendNodeVisitor.

  C++ hands a Qt3DAnimation::Animation::ClipBlendNodeVisitor around as a
  copy, so every C++ Qt3DAnimation::Animation::ClipBlendNodeVisitor behind a
  cute one is Python's own: it is removed, by the ritual named in
  '__delete_ritual__', when the cute object goes.

  What exists
  -----------

  No function of Qt's Qt3DAnimation::Animation::ClipBlendNodeVisitor yet. It
  can be made from Python, in 2 ways; see '__init__'. The data members of
  Qt's Qt3DAnimation::Animation::ClipBlendNodeVisitor that Python can read
  are attributes, 3 in all: 'm_manager', 'm_order', 'm_filter'; see the
  section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'void
    Qt3DAnimation::Animation::ClipBlendNodeVisitor::traverse(Qt3DCore::
    QNodeId rootId, const VisitFunction &visitFunction) const': names
    'Qt3DAnimation::Animation::VisitFunction', which has no cute class yet.
  - Qt's 'void
    Qt3DAnimation::Animation::ClipBlendNodeVisitor::visitPreOrderAllNodes(
    ClipBlendNode *node, const VisitFunction &visitFunction) const': names
    'Qt3DAnimation::Animation::VisitFunction', which has no cute class yet.
  - Qt's 'void
    Qt3DAnimation::Animation::ClipBlendNodeVisitor::visitPostOrderAllNodes(
    ClipBlendNode *node, const VisitFunction &visitFunction) const': names
    'Qt3DAnimation::Animation::VisitFunction', which has no cute class yet.
  - Qt's 'void Qt3DAnimation::Animation::ClipBlendNodeVisitor::
    visitPreOrderDependencyNodes(ClipBlendNode *node, const VisitFunction
    &visitFunction) const': names 'Qt3DAnimation::Animation::VisitFunction',
    which has no cute class yet.
  - Qt's 'void Qt3DAnimation::Animation::ClipBlendNodeVisitor::
    visitPostOrderDependencyNodes(ClipBlendNode *node, const VisitFunction
    &visitFunction) const': names 'Qt3DAnimation::Animation::VisitFunction',
    which has no cute class yet.
  - Qt's
    'Qt3DAnimation::Animation::ClipBlendNodeVisitor::~ClipBlendNodeVisitor(
    )': the destructor: Python removes its C++
    Qt3DAnimation::Animation::ClipBlendNodeVisitor by it, and has no other
    use for it.

  What to expect
  --------------

  - The C++ Qt3DAnimation::Animation::ClipBlendNodeVisitor is created at the
    first use, not by 'Qt3DAnimation::Animation::ClipBlendNodeVisitor(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a Qt3DAnimation::Animation::ClipBlendNodeVisitor back
    gives a copy the ritual made for Python, in a new cute
    Qt3DAnimation::Animation::ClipBlendNodeVisitor.
  - Each name of Qt's Qt3DAnimation::Animation::ClipBlendNodeVisitor that has
    no cute function yet, 'traverse', 'visitPostOrderAllNodes',
    'visitPostOrderDependencyNodes', 'visitPreOrderAllNodes',
    'visitPreOrderDependencyNodes', holds a function that raises
    'NotImplementedError', and its docstring says why.
  """

  #  The enums Qt writes inside
  #  Qt3DAnimation::Animation::ClipBlendNodeVisitor, each a class in here as
  #  in C++, and the names Qt has for the combinations of its flags enums.

  class NodeFilter(CuteNum):
    """
    The enum 'Qt3DAnimation::Animation::ClipBlendNodeVisitor::NodeFilter' of
    Qt, with the 2 names Qt gives in it.
    """

    VisitAllNodes = Kee[int](0)
    VisitOnlyDependencies = Kee[int](1)

  class TraversalOrder(CuteNum):
    """
    The enum 'Qt3DAnimation::Animation::ClipBlendNodeVisitor::TraversalOrder'
    of Qt, with the 2 names Qt gives in it.
    """

    PreOrder = Kee[int](0)
    PostOrder = Kee[int](1)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'Qt3DAnimation::Animation::ClipBlendNodeVisitor'

  #  Qt's '~Qt3DAnimation::Animation::ClipBlendNodeVisitor()'. Naming it
  #  makes this a value class: Python owns every C++
  #  Qt3DAnimation::Animation::ClipBlendNodeVisitor behind a cute one, and
  #  removes it by this ritual.
  __delete_ritual__ = (
      'ritual_ZN13Qt3DAnimation9Animation20ClipBlendNodeVisitorD1Ev')

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's Qt3DAnimation::Animation::ClipBlendNodeVisitor,
  #  each read and written by rituals of its own. A member that is a value of
  #  a class is read in place: what reading it gives stands for the member
  #  itself, so a change made through it changes this object, as in C++. One
  #  that cannot be changed has no function writing it, and writing it is
  #  refused.
  m_manager = Field()
  m_order = Field()
  m_filter = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_manager.GET
  def _getM_manager(
      self,
  ) -> Optional[Qt3DAnimation.Animation.ClipBlendNodeManager]:
    """
    Reads Qt's data member 'Qt3DAnimation::Animation::ClipBlendNodeManager *
    Qt3DAnimation::Animation::ClipBlendNodeVisitor::m_manager'.
    """
    #  reads the data member ClipBlendNodeManager *
    #      Qt3DAnimation::Animation::ClipBlendNodeVisitor::m_manager
    address = self.uglySide.call(
        'ritual_get_13Qt3DAnimation9Animation20ClipBlendNodeVisitor9m_manag'
        'er',
    )
    return Qt3DAnimation.Animation.ClipBlendNodeManager._cuteAt(address)

  @m_order.GET
  def _getM_order(self) -> TraversalOrder:
    """
    Reads Qt's data member
    'Qt3DAnimation::Animation::ClipBlendNodeVisitor::TraversalOrder
    Qt3DAnimation::Animation::ClipBlendNodeVisitor::m_order'.
    """
    #  reads the data member TraversalOrder
    #      Qt3DAnimation::Animation::ClipBlendNodeVisitor::m_order
    return ClipBlendNodeVisitor.TraversalOrder(self.uglySide.call(
        'ritual_get_13Qt3DAnimation9Animation20ClipBlendNodeVisitor7m_order',
    ))

  @m_filter.GET
  def _getM_filter(self) -> NodeFilter:
    """
    Reads Qt's data member
    'Qt3DAnimation::Animation::ClipBlendNodeVisitor::NodeFilter
    Qt3DAnimation::Animation::ClipBlendNodeVisitor::m_filter'.
    """
    #  reads the data member NodeFilter
    #      Qt3DAnimation::Animation::ClipBlendNodeVisitor::m_filter
    return ClipBlendNodeVisitor.NodeFilter(self.uglySide.call(
        'ritual_get_13Qt3DAnimation9Animation20ClipBlendNodeVisitor8m_filte'
        'r',
    ))

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_manager.SET
  def _setM_manager(
      self,
      value: Qt3DAnimation.Animation.ClipBlendNodeManager,
  ) -> None:
    """
    Writes Qt's data member 'Qt3DAnimation::Animation::ClipBlendNodeManager *
    Qt3DAnimation::Animation::ClipBlendNodeVisitor::m_manager'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (Qt3DAnimation.Animation.ClipBlendNodeManager, NoneType)):
      raise TypeException(
          'm_manager', value, Qt3DAnimation.Animation.ClipBlendNodeManager, NoneType)
    #  writes the data member ClipBlendNodeManager *
    #      Qt3DAnimation::Animation::ClipBlendNodeVisitor::m_manager
    self.uglySide.call(
        'ritual_set_13Qt3DAnimation9Animation20ClipBlendNodeVisitor9m_manag'
        'er',
        self._addressOf(value),
    )

  @m_order.SET
  def _setM_order(self, value: TraversalOrder) -> None:
    """
    Writes Qt's data member
    'Qt3DAnimation::Animation::ClipBlendNodeVisitor::TraversalOrder
    Qt3DAnimation::Animation::ClipBlendNodeVisitor::m_order'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, ClipBlendNodeVisitor.TraversalOrder):
      raise TypeException(
          'm_order', value, ClipBlendNodeVisitor.TraversalOrder)
    #  writes the data member TraversalOrder
    #      Qt3DAnimation::Animation::ClipBlendNodeVisitor::m_order
    self.uglySide.call(
        'ritual_set_13Qt3DAnimation9Animation20ClipBlendNodeVisitor7m_order',
        value.value,
    )

  @m_filter.SET
  def _setM_filter(self, value: NodeFilter) -> None:
    """
    Writes Qt's data member
    'Qt3DAnimation::Animation::ClipBlendNodeVisitor::NodeFilter
    Qt3DAnimation::Animation::ClipBlendNodeVisitor::m_filter'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, ClipBlendNodeVisitor.NodeFilter):
      raise TypeException('m_filter', value, ClipBlendNodeVisitor.NodeFilter)
    #  writes the data member NodeFilter
    #      Qt3DAnimation::Animation::ClipBlendNodeVisitor::m_filter
    self.uglySide.call(
        'ritual_set_13Qt3DAnimation9Animation20ClipBlendNodeVisitor8m_filte'
        'r',
        value.value,
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __copy__(self) -> ClipBlendNodeVisitor:
    """
    Gives a new Qt3DAnimation::Animation::ClipBlendNodeVisitor made by Qt's
    copy constructor: a C++ Qt3DAnimation::Animation::ClipBlendNodeVisitor of
    its own, which Python owns, holding what this one holds.
    """
    return ClipBlendNodeVisitor(self)

  def __deepcopy__(self, memo: dict) -> ClipBlendNodeVisitor:
    """As '__copy__': C++ copies a Qt3DAnimation::Animation::ClipBlendNodeVisitor whole."""
    return ClipBlendNodeVisitor(self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload(WAIT['Qt3DAnimation.Animation.ClipBlendNodeManager'])
  @overload(NoneType)
  @overload(
      WAIT['Qt3DAnimation.Animation.ClipBlendNodeManager'], TraversalOrder,
  )
  @overload(NoneType, TraversalOrder)
  @overload(
      WAIT['Qt3DAnimation.Animation.ClipBlendNodeManager'], TraversalOrder,
      NodeFilter,
  )
  @overload(NoneType, TraversalOrder, NodeFilter)
  def __init__(
      self,
      manager: Optional[Qt3DAnimation.Animation.ClipBlendNodeManager],
      order: TraversalOrder = TraversalOrder.PostOrder,
      filter: NodeFilter = NodeFilter.VisitAllNodes,
  ) -> None:
    """
    Notes what was given, for Qt's
    'Qt3DAnimation::Animation::ClipBlendNodeVisitor::ClipBlendNodeVisitor(
    ClipBlendNodeManager *manager, TraversalOrder order, NodeFilter filter)',
    which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3danimation-animation-clipblendnodevisitor.html

    Parameters
    ----------

    manager : Optional[Qt3DAnimation.Animation.ClipBlendNodeManager]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    order : TraversalOrder
      Passed on as its number. May be left out, as in Qt: it is then
      TraversalOrder.PostOrder.

    filter : NodeFilter
      Passed on as its number. May be left out, as in Qt: it is then
      NodeFilter.VisitAllNodes.
    """
    #  Qt3DAnimation::Animation::ClipBlendNodeVisitor::
    #      ClipBlendNodeVisitor(ClipBlendNodeManager *manager, TraversalOrder
    #      order, NodeFilter filter)
    self._noteCreation(ClipBlendNodeVisitor, lambda: Rituals.callFrom(
        'Qt3DAnimation',
        'ritual_ZN13Qt3DAnimation9Animation20ClipBlendNodeVisitorC1EPNS0_20'
        'ClipBlendNodeManagerENS1_14TraversalOrderENS1_10NodeFilterE',
        self._addressOf(manager), order.value, filter.value,
    ))

  @overload(THIS)
  def __init__(self, other: ClipBlendNodeVisitor) -> None:
    """
    Notes what was given, for Qt's
    'Qt3DAnimation::Animation::ClipBlendNodeVisitor::ClipBlendNodeVisitor(
    const Qt3DAnimation::Animation::ClipBlendNodeVisitor &other)', which is
    called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3danimation-animation-clipblendnodevisitor.html

    Parameters
    ----------

    other : ClipBlendNodeVisitor
      Passed on as a value: Qt reads the C++
      Qt3DAnimation::Animation::ClipBlendNodeVisitor, which stays Python's
      own.
    """
    #  Qt3DAnimation::Animation::ClipBlendNodeVisitor::
    #      ClipBlendNodeVisitor(const
    #      Qt3DAnimation::Animation::ClipBlendNodeVisitor &other)
    self._noteCreation(ClipBlendNodeVisitor, lambda: Rituals.callFrom(
        'Qt3DAnimation',
        'ritual_ZN13Qt3DAnimation9Animation20ClipBlendNodeVisitorC1ERKS1_',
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

  @staticmethod
  def traverse(*__, **_) -> Never:
    """
    Qt's 'void
    Qt3DAnimation::Animation::ClipBlendNodeVisitor::traverse(Qt3DCore::
    QNodeId rootId, const VisitFunction &visitFunction) const': names
    'Qt3DAnimation::Animation::VisitFunction', which has no cute class yet.
    """
    raise NotImplementedError(
        "'Qt3DAnimation.Animation.ClipBlendNodeVisitor.traverse' has no "
        "cute function yet. Qt's 'void "
        "Qt3DAnimation::Animation::ClipBlendNodeVisitor::traverse(Qt3DCore::"
        "QNodeId rootId, const VisitFunction &visitFunction) const': names "
        "'Qt3DAnimation::Animation::VisitFunction', which has no cute class "
        "yet.")

  @staticmethod
  def visitPostOrderAllNodes(*__, **_) -> Never:
    """
    Qt's 'void
    Qt3DAnimation::Animation::ClipBlendNodeVisitor::visitPostOrderAllNodes(
    ClipBlendNode *node, const VisitFunction &visitFunction) const': names
    'Qt3DAnimation::Animation::VisitFunction', which has no cute class yet.
    """
    raise NotImplementedError(
        "'Qt3DAnimation.Animation.ClipBlendNodeVisitor.visitPostOrderAllNode"
        "s' has no cute function yet. Qt's 'void "
        "Qt3DAnimation::Animation::ClipBlendNodeVisitor::visitPostOrderAllNo"
        "des(ClipBlendNode *node, const VisitFunction &visitFunction) "
        "const': names 'Qt3DAnimation::Animation::VisitFunction', which has "
        "no cute class yet.")

  @staticmethod
  def visitPostOrderDependencyNodes(*__, **_) -> Never:
    """
    Qt's 'void Qt3DAnimation::Animation::ClipBlendNodeVisitor::
    visitPostOrderDependencyNodes(ClipBlendNode *node, const VisitFunction
    &visitFunction) const': names 'Qt3DAnimation::Animation::VisitFunction',
    which has no cute class yet.
    """
    raise NotImplementedError(
        "'Qt3DAnimation.Animation.ClipBlendNodeVisitor.visitPostOrderDepende"
        "ncyNodes' has no cute function yet. Qt's 'void "
        "Qt3DAnimation::Animation::ClipBlendNodeVisitor::visitPostOrderDepen"
        "dencyNodes(ClipBlendNode *node, const VisitFunction "
        "&visitFunction) const': names "
        "'Qt3DAnimation::Animation::VisitFunction', which has no cute class "
        "yet.")

  @staticmethod
  def visitPreOrderAllNodes(*__, **_) -> Never:
    """
    Qt's 'void
    Qt3DAnimation::Animation::ClipBlendNodeVisitor::visitPreOrderAllNodes(
    ClipBlendNode *node, const VisitFunction &visitFunction) const': names
    'Qt3DAnimation::Animation::VisitFunction', which has no cute class yet.
    """
    raise NotImplementedError(
        "'Qt3DAnimation.Animation.ClipBlendNodeVisitor.visitPreOrderAllNodes"
        "' has no cute function yet. Qt's 'void "
        "Qt3DAnimation::Animation::ClipBlendNodeVisitor::visitPreOrderAllNod"
        "es(ClipBlendNode *node, const VisitFunction &visitFunction) "
        "const': names 'Qt3DAnimation::Animation::VisitFunction', which has "
        "no cute class yet.")

  @staticmethod
  def visitPreOrderDependencyNodes(*__, **_) -> Never:
    """
    Qt's 'void Qt3DAnimation::Animation::ClipBlendNodeVisitor::
    visitPreOrderDependencyNodes(ClipBlendNode *node, const VisitFunction
    &visitFunction) const': names 'Qt3DAnimation::Animation::VisitFunction',
    which has no cute class yet.
    """
    raise NotImplementedError(
        "'Qt3DAnimation.Animation.ClipBlendNodeVisitor.visitPreOrderDependen"
        "cyNodes' has no cute function yet. Qt's 'void "
        "Qt3DAnimation::Animation::ClipBlendNodeVisitor::visitPreOrderDepend"
        "encyNodes(ClipBlendNode *node, const VisitFunction &visitFunction) "
        "const': names 'Qt3DAnimation::Animation::VisitFunction', which has "
        "no cute class yet.")
