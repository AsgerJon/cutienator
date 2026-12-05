"""
QQmlJS::AST::UiSourceElement binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtQml/6.12.0/QtQml/private/qqmljsast_p.h, Qt 6.12.0. Changes made here are
#  lost.
#
#  Qt means QQmlJS::AST::UiSourceElement to be private: it declares the class
#  in a header it calls private. cutienator does not care. Qt hands objects
#  of the class out all the same, and a class we are handed is a class we
#  have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.waitaminute import TypeException

from ..cute import WAIT
from ..occult import Rituals
from . import QQmlJS

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Optional

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class UiSourceElement(QQmlJS.AST.UiObjectMember):
  """
  The cute side of Qt's QQmlJS::AST::UiSourceElement: a plain Python object
  standing in front of one C++ QQmlJS::AST::UiSourceElement.

  It is built on the cute 'QQmlJS::AST::UiObjectMember', as Qt's
  QQmlJS::AST::UiSourceElement is built on Qt's QQmlJS::AST::UiObjectMember,
  and has everything that class has.

  What exists
  -----------

  Every function of Qt's QQmlJS::AST::UiSourceElement that has a ritual and
  that Python can call so far, 3 names in all: 'firstSourceLocation',
  'lastSourceLocation', 'accept0'. It can be made from Python, in 1 way; see
  '__init__'. The data members of Qt's QQmlJS::AST::UiSourceElement that
  Python can read are attributes, 1 in all: 'sourceElement'; see the section
  'NAMESPACE'.

  What to expect
  --------------

  - The C++ QQmlJS::AST::UiSourceElement is created at the first use, not by
    'QQmlJS::AST::UiSourceElement(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++ QQmlJS::AST::UiSourceElement.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QQmlJS::AST::UiSourceElement'

  #  A C++ QQmlJS::AST::UiSourceElement Python makes is of a Cute++ class, in
  #  which Python can take functions over. This ritual hands one over; see
  #  'CuteMixin._takeOver'.
  __take_ritual__ = 'ritual_take_QQmlJS_AST_UiSourceElement'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QQmlJS::AST::UiSourceElement, each read and
  #  written by rituals of its own. A member that is a value of a class is
  #  read in place: what reading it gives stands for the member itself, so a
  #  change made through it changes this object, as in C++. One that cannot
  #  be changed has no function writing it, and writing it is refused.
  sourceElement = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @sourceElement.GET
  def _getSourceElement(self) -> Optional[QQmlJS.AST.Node]:
    """
    Reads Qt's data member 'QQmlJS::AST::Node *
    QQmlJS::AST::UiSourceElement::sourceElement'.
    """
    #  reads the data member Node *
    #      QQmlJS::AST::UiSourceElement::sourceElement
    address = self.uglySide.call(
        'ritual_get_6QQmlJS3AST15UiSourceElement13sourceElement',
    )
    return QQmlJS.AST.Node._cuteAt(address)

  def firstSourceLocation(self) -> QQmlJS.SourceLocation:
    """
    Calls Qt's 'SourceLocation
    QQmlJS::AST::UiSourceElement::firstSourceLocation() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmljs-ast-uisourceelement.html

    Returns
    -------

    QQmlJS.SourceLocation
      A new cute QQmlJS::SourceLocation around the copy Qt gave back. Python
      owns it.
    """
    #  SourceLocation QQmlJS::AST::UiSourceElement::firstSourceLocation()
    #      const
    ritual = 'ritual_ZNK6QQmlJS3AST15UiSourceElement19firstSourceLocationEv'
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZNK6QQmlJS3AST15UiSourceElement19firstSourceLocationE'
          'v')
    address = self.uglySide.call(ritual)
    return QQmlJS.SourceLocation._cuteOwning(address)

  def lastSourceLocation(self) -> QQmlJS.SourceLocation:
    """
    Calls Qt's 'SourceLocation
    QQmlJS::AST::UiSourceElement::lastSourceLocation() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmljs-ast-uisourceelement.html#lastSourceLocation

    Returns
    -------

    QQmlJS.SourceLocation
      A new cute QQmlJS::SourceLocation around the copy Qt gave back. Python
      owns it.
    """
    #  SourceLocation QQmlJS::AST::UiSourceElement::lastSourceLocation()
    #      const
    ritual = 'ritual_ZNK6QQmlJS3AST15UiSourceElement18lastSourceLocationEv'
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZNK6QQmlJS3AST15UiSourceElement18lastSourceLocationEv')
    address = self.uglySide.call(ritual)
    return QQmlJS.SourceLocation._cuteOwning(address)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @sourceElement.SET
  def _setSourceElement(self, value: QQmlJS.AST.Node) -> None:
    """
    Writes Qt's data member 'QQmlJS::AST::Node *
    QQmlJS::AST::UiSourceElement::sourceElement'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (QQmlJS.AST.Node, NoneType)):
      raise TypeException('sourceElement', value, QQmlJS.AST.Node, NoneType)
    #  writes the data member Node *
    #      QQmlJS::AST::UiSourceElement::sourceElement
    self.uglySide.call(
        'ritual_set_6QQmlJS3AST15UiSourceElement13sourceElement',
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

  @overload(WAIT['QQmlJS.MemoryPool'], QQmlJS.AST.Node)
  @overload(WAIT['QQmlJS.MemoryPool'], NoneType)
  @overload(NoneType, QQmlJS.AST.Node)
  @overload(NoneType, NoneType)
  def __init__(
      self,
      pool: Optional[QQmlJS.MemoryPool],
      sourceElement: Optional[QQmlJS.AST.Node],
  ) -> None:
    """
    Notes what was given, for Qt's
    'QQmlJS::AST::UiSourceElement::UiSourceElement(Node *sourceElement)',
    which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmljs-ast-uisourceelement.html#UiSourceElement

    Parameters
    ----------

    pool : Optional[QQmlJS.MemoryPool]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    sourceElement : Optional[QQmlJS.AST.Node]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  QQmlJS::AST::UiSourceElement::UiSourceElement(Node *sourceElement)
    self._noteCreation(UiSourceElement, lambda: Rituals.callFrom(
        'QtQml', 'ritual_ZN6QQmlJS3AST15UiSourceElementC1EPNS0_4NodeE',
        self._addressOf(pool), self._addressOf(sourceElement),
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
    Calls Qt's 'void QQmlJS::AST::UiSourceElement::accept0(BaseVisitor
    *visitor)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmljs-ast-uisourceelement.html#accept0

    Parameters
    ----------

    visitor : Optional[QQmlJS.AST.BaseVisitor]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QQmlJS::AST::UiSourceElement::accept0(BaseVisitor *visitor)
    ritual = (
        'ritual_ZN6QQmlJS3AST15UiSourceElement7accept0EPNS0_11BaseVisitorE')
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZN6QQmlJS3AST15UiSourceElement7accept0EPNS0_11BaseVis'
          'itorE')
    self.uglySide.call(ritual, self._addressOf(visitor))
