"""
QQmlJS::AST::UiAnnotationList binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtQml/6.12.0/QtQml/private/qqmljsast_p.h, Qt 6.12.0. Changes made here are
#  lost.
#
#  Qt means QQmlJS::AST::UiAnnotationList to be private: it declares the
#  class in a header it calls private. cutienator does not care. Qt hands
#  objects of the class out all the same, and a class we are handed is a
#  class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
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


class UiAnnotationList(QQmlJS.AST.Node):
  """
  The cute side of Qt's QQmlJS::AST::UiAnnotationList: a plain Python object
  standing in front of one C++ QQmlJS::AST::UiAnnotationList.

  It is built on the cute 'QQmlJS::AST::Node', as Qt's
  QQmlJS::AST::UiAnnotationList is built on Qt's QQmlJS::AST::Node, and has
  everything that class has.

  What exists
  -----------

  Every function of Qt's QQmlJS::AST::UiAnnotationList that has a ritual and
  that Python can call so far, 4 names in all: 'accept0',
  'firstSourceLocation', 'lastSourceLocation', 'finish'. It can be made from
  Python, in 2 ways; see '__init__'. The data members of Qt's
  QQmlJS::AST::UiAnnotationList that Python can read are attributes, 2 in
  all: 'next', 'annotation'; see the section 'NAMESPACE'.

  What to expect
  --------------

  - The C++ QQmlJS::AST::UiAnnotationList is created at the first use, not by
    'QQmlJS::AST::UiAnnotationList(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++ QQmlJS::AST::UiAnnotationList.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QQmlJS::AST::UiAnnotationList'

  #  A C++ QQmlJS::AST::UiAnnotationList Python makes is of a Cute++ class,
  #  in which Python can take functions over. This ritual hands one over; see
  #  'CuteMixin._takeOver'.
  __take_ritual__ = 'ritual_take_QQmlJS_AST_UiAnnotationList'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QQmlJS::AST::UiAnnotationList, each read and
  #  written by rituals of its own. A member that is a value of a class is
  #  read in place: what reading it gives stands for the member itself, so a
  #  change made through it changes this object, as in C++. One that cannot
  #  be changed has no function writing it, and writing it is refused.
  next = Field()
  annotation = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @next.GET
  def _getNext(self) -> Optional[UiAnnotationList]:
    """
    Reads Qt's data member 'QQmlJS::AST::UiAnnotationList *
    QQmlJS::AST::UiAnnotationList::next'.
    """
    #  reads the data member UiAnnotationList *
    #      QQmlJS::AST::UiAnnotationList::next
    address = self.uglySide.call(
        'ritual_get_6QQmlJS3AST16UiAnnotationList4next',
    )
    return UiAnnotationList._cuteAt(address)

  @annotation.GET
  def _getAnnotation(self) -> Optional[QQmlJS.AST.UiAnnotation]:
    """
    Reads Qt's data member 'QQmlJS::AST::UiAnnotation *
    QQmlJS::AST::UiAnnotationList::annotation'.
    """
    #  reads the data member UiAnnotation *
    #      QQmlJS::AST::UiAnnotationList::annotation
    address = self.uglySide.call(
        'ritual_get_6QQmlJS3AST16UiAnnotationList10annotation',
    )
    return QQmlJS.AST.UiAnnotation._cuteAt(address)

  def firstSourceLocation(self) -> QQmlJS.SourceLocation:
    """
    Calls Qt's 'SourceLocation
    QQmlJS::AST::UiAnnotationList::firstSourceLocation() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmljs-ast-uiannotationlist.html

    Returns
    -------

    QQmlJS.SourceLocation
      A new cute QQmlJS::SourceLocation around the copy Qt gave back. Python
      owns it.
    """
    #  SourceLocation QQmlJS::AST::UiAnnotationList::firstSourceLocation()
    #      const
    ritual = 'ritual_ZNK6QQmlJS3AST16UiAnnotationList19firstSourceLocationEv'
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZNK6QQmlJS3AST16UiAnnotationList19firstSourceLocation'
          'Ev')
    address = self.uglySide.call(ritual)
    return QQmlJS.SourceLocation._cuteOwning(address)

  def lastSourceLocation(self) -> QQmlJS.SourceLocation:
    """
    Calls Qt's 'SourceLocation
    QQmlJS::AST::UiAnnotationList::lastSourceLocation() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmljs-ast-uiannotationlist.html

    Returns
    -------

    QQmlJS.SourceLocation
      A new cute QQmlJS::SourceLocation around the copy Qt gave back. Python
      owns it.
    """
    #  SourceLocation QQmlJS::AST::UiAnnotationList::lastSourceLocation()
    #      const
    ritual = 'ritual_ZNK6QQmlJS3AST16UiAnnotationList18lastSourceLocationEv'
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZNK6QQmlJS3AST16UiAnnotationList18lastSourceLocationE'
          'v')
    address = self.uglySide.call(ritual)
    return QQmlJS.SourceLocation._cuteOwning(address)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @next.SET
  def _setNext(self, value: UiAnnotationList) -> None:
    """
    Writes Qt's data member 'QQmlJS::AST::UiAnnotationList *
    QQmlJS::AST::UiAnnotationList::next'. Anything but what the member holds
    is refused with 'TypeException'.
    """
    if not isinstance(value, (UiAnnotationList, NoneType)):
      raise TypeException('next', value, UiAnnotationList, NoneType)
    #  writes the data member UiAnnotationList *
    #      QQmlJS::AST::UiAnnotationList::next
    self.uglySide.call(
        'ritual_set_6QQmlJS3AST16UiAnnotationList4next',
        self._addressOf(value),
    )

  @annotation.SET
  def _setAnnotation(self, value: QQmlJS.AST.UiAnnotation) -> None:
    """
    Writes Qt's data member 'QQmlJS::AST::UiAnnotation *
    QQmlJS::AST::UiAnnotationList::annotation'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    if not isinstance(value, (QQmlJS.AST.UiAnnotation, NoneType)):
      raise TypeException(
          'annotation', value, QQmlJS.AST.UiAnnotation, NoneType)
    #  writes the data member UiAnnotation *
    #      QQmlJS::AST::UiAnnotationList::annotation
    self.uglySide.call(
        'ritual_set_6QQmlJS3AST16UiAnnotationList10annotation',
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

  @overload(WAIT['QQmlJS.MemoryPool'], WAIT['QQmlJS.AST.UiAnnotation'])
  @overload(WAIT['QQmlJS.MemoryPool'], NoneType)
  @overload(NoneType, WAIT['QQmlJS.AST.UiAnnotation'])
  @overload(NoneType, NoneType)
  def __init__(
      self,
      pool: Optional[QQmlJS.MemoryPool],
      annotation: Optional[QQmlJS.AST.UiAnnotation],
  ) -> None:
    """
    Notes what was given, for Qt's
    'QQmlJS::AST::UiAnnotationList::UiAnnotationList(UiAnnotation
    *annotation)', which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmljs-ast-uiannotationlist.html#UiAnnotationList

    Parameters
    ----------

    pool : Optional[QQmlJS.MemoryPool]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    annotation : Optional[QQmlJS.AST.UiAnnotation]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  QQmlJS::AST::UiAnnotationList::UiAnnotationList(UiAnnotation
    #      *annotation)
    self._noteCreation(UiAnnotationList, lambda: Rituals.callFrom(
        'QtQml',
        'ritual_ZN6QQmlJS3AST16UiAnnotationListC1EPNS0_12UiAnnotationE',
        self._addressOf(pool), self._addressOf(annotation),
    ))

  @overload(WAIT['QQmlJS.MemoryPool'], THIS, WAIT['QQmlJS.AST.UiAnnotation'])
  @overload(WAIT['QQmlJS.MemoryPool'], THIS, NoneType)
  @overload(
      WAIT['QQmlJS.MemoryPool'], NoneType, WAIT['QQmlJS.AST.UiAnnotation'],
  )
  @overload(WAIT['QQmlJS.MemoryPool'], NoneType, NoneType)
  @overload(NoneType, THIS, WAIT['QQmlJS.AST.UiAnnotation'])
  @overload(NoneType, THIS, NoneType)
  @overload(NoneType, NoneType, WAIT['QQmlJS.AST.UiAnnotation'])
  @overload(NoneType, NoneType, NoneType)
  def __init__(
      self,
      pool: Optional[QQmlJS.MemoryPool],
      previous: Optional[UiAnnotationList],
      annotation: Optional[QQmlJS.AST.UiAnnotation],
  ) -> None:
    """
    Notes what was given, for Qt's
    'QQmlJS::AST::UiAnnotationList::UiAnnotationList(UiAnnotationList
    *previous, UiAnnotation *annotation)', which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmljs-ast-uiannotationlist.html#UiAnnotationList

    Parameters
    ----------

    pool : Optional[QQmlJS.MemoryPool]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    previous : Optional[UiAnnotationList]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    annotation : Optional[QQmlJS.AST.UiAnnotation]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  QQmlJS::AST::UiAnnotationList::UiAnnotationList(UiAnnotationList
    #      *previous, UiAnnotation *annotation)
    self._noteCreation(UiAnnotationList, lambda: Rituals.callFrom(
        'QtQml',
        'ritual_ZN6QQmlJS3AST16UiAnnotationListC1EPS1_PNS0_12UiAnnotationE',
        self._addressOf(pool), self._addressOf(previous),
        self._addressOf(annotation),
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
    Calls Qt's 'void QQmlJS::AST::UiAnnotationList::accept0(BaseVisitor
    *visitor)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmljs-ast-uiannotationlist.html#accept0

    Parameters
    ----------

    visitor : Optional[QQmlJS.AST.BaseVisitor]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QQmlJS::AST::UiAnnotationList::accept0(BaseVisitor *visitor)
    ritual = (
        'ritual_ZN6QQmlJS3AST16UiAnnotationList7accept0EPNS0_11BaseVisitorE')
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZN6QQmlJS3AST16UiAnnotationList7accept0EPNS0_11BaseVi'
          'sitorE')
    self.uglySide.call(ritual, self._addressOf(visitor))

  def finish(self) -> Optional[UiAnnotationList]:
    """
    Calls Qt's 'UiAnnotationList *QQmlJS::AST::UiAnnotationList::finish()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmljs-ast-uiannotationlist.html#finish

    Returns
    -------

    Optional[UiAnnotationList]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  UiAnnotationList *QQmlJS::AST::UiAnnotationList::finish()
    address = self.uglySide.call(
        'ritual_ZN6QQmlJS3AST16UiAnnotationList6finishEv',
    )
    return UiAnnotationList._cuteAt(address)
