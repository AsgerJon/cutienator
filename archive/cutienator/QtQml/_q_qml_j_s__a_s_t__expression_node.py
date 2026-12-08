"""
QQmlJS::AST::ExpressionNode binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtQml/6.12.0/QtQml/private/qqmljsast_p.h, Qt 6.12.0. Changes made here are
#  lost.
#
#  Qt means QQmlJS::AST::ExpressionNode to be private: it declares the class
#  in a header it calls private. cutienator does not care. Qt hands objects
#  of the class out all the same, and a class we are handed is a class we
#  have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.dispatch import overload

from ..cute import WAIT
from ..occult import Rituals
from . import QQmlJS

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Optional

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class ExpressionNode(QQmlJS.AST.Node):
  """
  The cute side of Qt's QQmlJS::AST::ExpressionNode: a plain Python object
  standing in front of one C++ QQmlJS::AST::ExpressionNode.

  It is built on the cute 'QQmlJS::AST::Node', as Qt's
  QQmlJS::AST::ExpressionNode is built on Qt's QQmlJS::AST::Node, and has
  everything that class has.

  What exists
  -----------

  Every function of Qt's QQmlJS::AST::ExpressionNode that has a ritual and
  that Python can call so far, 3 names in all: 'expressionCast',
  'containsOptionalChain', 'reparseAsFormalParameterList'. It can be made
  from Python, in 1 way; see '__init__'.

  What to expect
  --------------

  - The C++ QQmlJS::AST::ExpressionNode is created at the first use, not by
    'QQmlJS::AST::ExpressionNode(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++ QQmlJS::AST::ExpressionNode.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QQmlJS::AST::ExpressionNode'

  #  What C++ makes a QQmlJS::AST::ExpressionNode of, unasked, where a
  #  QQmlJS::AST::ExpressionNode is taken: the one argument of each
  #  constructor Qt does not declare 'explicit'. A call given one of these
  #  where a QQmlJS::AST::ExpressionNode is taken makes one of it; see
  #  'CuteSpace'.
  __implicit_from__ = ('QQmlJS.MemoryPool',)

  #  A C++ QQmlJS::AST::ExpressionNode Python makes is of a Cute++ class, in
  #  which Python can take functions over. This ritual hands one over; see
  #  'CuteMixin._takeOver'.
  __take_ritual__ = 'ritual_take_QQmlJS_AST_ExpressionNode'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def containsOptionalChain(self) -> bool:
    """
    Calls Qt's 'bool QQmlJS::AST::ExpressionNode::containsOptionalChain()
    const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmljs-ast-expressionnode.html
    """
    #  bool QQmlJS::AST::ExpressionNode::containsOptionalChain() const
    return self.uglySide.call(
        'ritual_ZNK6QQmlJS3AST14ExpressionNode21containsOptionalChainEv',
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload(WAIT['QQmlJS.MemoryPool'])
  @overload(NoneType)
  def __init__(self, pool: Optional[QQmlJS.MemoryPool]) -> None:
    """
    Notes what was given, for Qt's
    'QQmlJS::AST::ExpressionNode::ExpressionNode()', which is called at the
    first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmljs-ast-expressionnode.html#ExpressionNode

    Parameters
    ----------

    pool : Optional[QQmlJS.MemoryPool]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  QQmlJS::AST::ExpressionNode::ExpressionNode()
    self._noteCreation(ExpressionNode, lambda: Rituals.callFrom(
        'QtQml', 'ritual_ZN6QQmlJS3AST14ExpressionNodeC1Ev',
        self._addressOf(pool),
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

  def expressionCast(self) -> Optional[ExpressionNode]:
    """
    Calls Qt's 'ExpressionNode
    *QQmlJS::AST::ExpressionNode::expressionCast()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmljs-ast-expressionnode.html#expressionCast

    Returns
    -------

    Optional[ExpressionNode]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  ExpressionNode *QQmlJS::AST::ExpressionNode::expressionCast()
    ritual = 'ritual_ZN6QQmlJS3AST14ExpressionNode14expressionCastEv'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZN6QQmlJS3AST14ExpressionNode14expressionCastEv'
    address = self.uglySide.call(ritual)
    return ExpressionNode._cuteAt(address)

  @overload(WAIT['QQmlJS.MemoryPool'])
  @overload(NoneType)
  def reparseAsFormalParameterList(
      self,
      pool: Optional[QQmlJS.MemoryPool],
  ) -> Optional[QQmlJS.AST.FormalParameterList]:
    """
    Calls Qt's 'AST::FormalParameterList
    *QQmlJS::AST::ExpressionNode::reparseAsFormalParameterList(MemoryPool
    *pool)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmljs-ast-expressionnode.html

    Parameters
    ----------

    pool : Optional[QQmlJS.MemoryPool]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    Returns
    -------

    Optional[QQmlJS.AST.FormalParameterList]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  AST::FormalParameterList
    #      *QQmlJS::AST::ExpressionNode::reparseAsFormalParameterList(
    #      MemoryPool *pool)
    address = self.uglySide.call(
        'ritual_ZN6QQmlJS3AST14ExpressionNode28reparseAsFormalParameterList'
        'EPNS_10MemoryPoolE',
        self._addressOf(pool),
    )
    return QQmlJS.AST.FormalParameterList._cuteAt(address)
