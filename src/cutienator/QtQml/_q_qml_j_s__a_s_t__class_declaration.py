"""
QQmlJS::AST::ClassDeclaration binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtQml/6.12.0/QtQml/private/qqmljsast_p.h, Qt 6.12.0. Changes made here are
#  lost.
#
#  Qt means QQmlJS::AST::ClassDeclaration to be private: it declares the
#  class in a header it calls private. cutienator does not care. Qt hands
#  objects of the class out all the same, and a class we are handed is a
#  class we have.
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


class ClassDeclaration(QQmlJS.AST.ClassExpression):
  """
  The cute side of Qt's QQmlJS::AST::ClassDeclaration: a plain Python object
  standing in front of one C++ QQmlJS::AST::ClassDeclaration.

  It is built on the cute 'QQmlJS::AST::ClassExpression', as Qt's
  QQmlJS::AST::ClassDeclaration is built on Qt's
  QQmlJS::AST::ClassExpression, and has everything that class has.

  What exists
  -----------

  Every function of Qt's QQmlJS::AST::ClassDeclaration that has a ritual and
  that Python can call so far, 1 name in all: 'accept0'. It can be made from
  Python, in 1 way; see '__init__'.

  What to expect
  --------------

  - The C++ QQmlJS::AST::ClassDeclaration is created at the first use, not by
    'QQmlJS::AST::ClassDeclaration(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++ QQmlJS::AST::ClassDeclaration.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QQmlJS::AST::ClassDeclaration'

  #  A C++ QQmlJS::AST::ClassDeclaration Python makes is of a Cute++ class,
  #  in which Python can take functions over. This ritual hands one over; see
  #  'CuteMixin._takeOver'.
  __take_ritual__ = 'ritual_take_QQmlJS_AST_ClassDeclaration'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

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

  @overload(
      WAIT['QQmlJS.MemoryPool'], str, QQmlJS.AST.ExpressionNode,
      WAIT['QQmlJS.AST.ClassElementList'],
  )
  @overload(
      WAIT['QQmlJS.MemoryPool'], str, QQmlJS.AST.ExpressionNode, NoneType,
  )
  @overload(
      WAIT['QQmlJS.MemoryPool'], str, NoneType,
      WAIT['QQmlJS.AST.ClassElementList'],
  )
  @overload(WAIT['QQmlJS.MemoryPool'], str, NoneType, NoneType)
  @overload(
      NoneType, str, QQmlJS.AST.ExpressionNode,
      WAIT['QQmlJS.AST.ClassElementList'],
  )
  @overload(NoneType, str, QQmlJS.AST.ExpressionNode, NoneType)
  @overload(NoneType, str, NoneType, WAIT['QQmlJS.AST.ClassElementList'])
  @overload(NoneType, str, NoneType, NoneType)
  def __init__(
      self,
      pool: Optional[QQmlJS.MemoryPool],
      n: str,
      heritage: Optional[QQmlJS.AST.ExpressionNode],
      elements: Optional[QQmlJS.AST.ClassElementList],
  ) -> None:
    """
    Notes what was given, for Qt's
    'QQmlJS::AST::ClassDeclaration::ClassDeclaration(QStringView n,
    ExpressionNode *heritage, ClassElementList *elements)', which is called
    at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmljs-ast-classdeclaration.html#ClassDeclaration

    Parameters
    ----------

    pool : Optional[QQmlJS.MemoryPool]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    n : str
      Passed on as it is: a QString is made of it for the call.

    heritage : Optional[QQmlJS.AST.ExpressionNode]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    elements : Optional[QQmlJS.AST.ClassElementList]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  QQmlJS::AST::ClassDeclaration::ClassDeclaration(QStringView n,
    #      ExpressionNode *heritage, ClassElementList *elements)
    self._noteCreation(ClassDeclaration, lambda: Rituals.callFrom(
        'QtQml',
        'ritual_ZN6QQmlJS3AST16ClassDeclarationC1E11QStringViewPNS0_14Expre'
        'ssionNodeEPNS0_16ClassElementListE',
        self._addressOf(pool), n, self._addressOf(heritage),
        self._addressOf(elements),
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

  @overload(WAIT['QQmlJS.AST.BaseVisitor'])
  @overload(NoneType)
  def accept0(self, visitor: Optional[QQmlJS.AST.BaseVisitor]) -> None:
    """
    Calls Qt's 'void QQmlJS::AST::ClassDeclaration::accept0(BaseVisitor
    *visitor)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmljs-ast-classdeclaration.html#accept0

    Parameters
    ----------

    visitor : Optional[QQmlJS.AST.BaseVisitor]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QQmlJS::AST::ClassDeclaration::accept0(BaseVisitor *visitor)
    ritual = (
        'ritual_ZN6QQmlJS3AST16ClassDeclaration7accept0EPNS0_11BaseVisitorE')
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZN6QQmlJS3AST16ClassDeclaration7accept0EPNS0_11BaseVi'
          'sitorE')
    self.uglySide.call(ritual, self._addressOf(visitor))
