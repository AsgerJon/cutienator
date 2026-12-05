"""
QQmlJS::AST::UiObjectInitializer binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtQml/6.12.0/QtQml/private/qqmljsast_p.h, Qt 6.12.0. Changes made here are
#  lost.
#
#  Qt means QQmlJS::AST::UiObjectInitializer to be private: it declares the
#  class in a header it calls private. cutienator does not care. Qt hands
#  objects of the class out all the same, and a class we are handed is a
#  class we have.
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


class UiObjectInitializer(QQmlJS.AST.Node):
  """
  The cute side of Qt's QQmlJS::AST::UiObjectInitializer: a plain Python
  object standing in front of one C++ QQmlJS::AST::UiObjectInitializer.

  It is built on the cute 'QQmlJS::AST::Node', as Qt's
  QQmlJS::AST::UiObjectInitializer is built on Qt's QQmlJS::AST::Node, and
  has everything that class has.

  What exists
  -----------

  Every function of Qt's QQmlJS::AST::UiObjectInitializer that has a ritual
  and that Python can call so far, 3 names in all: 'accept0',
  'firstSourceLocation', 'lastSourceLocation'. It can be made from Python, in
  1 way; see '__init__'. The data members of Qt's
  QQmlJS::AST::UiObjectInitializer that Python can read are attributes, 3 in
  all: 'lbraceToken', 'members', 'rbraceToken'; see the section 'NAMESPACE'.

  What to expect
  --------------

  - The C++ QQmlJS::AST::UiObjectInitializer is created at the first use, not
    by 'QQmlJS::AST::UiObjectInitializer(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++ QQmlJS::AST::UiObjectInitializer.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QQmlJS::AST::UiObjectInitializer'

  #  A C++ QQmlJS::AST::UiObjectInitializer Python makes is of a Cute++
  #  class, in which Python can take functions over. This ritual hands one
  #  over; see 'CuteMixin._takeOver'.
  __take_ritual__ = 'ritual_take_QQmlJS_AST_UiObjectInitializer'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QQmlJS::AST::UiObjectInitializer, each read and
  #  written by rituals of its own. A member that is a value of a class is
  #  read in place: what reading it gives stands for the member itself, so a
  #  change made through it changes this object, as in C++. One that cannot
  #  be changed has no function writing it, and writing it is refused.
  lbraceToken = Field()
  members = Field()
  rbraceToken = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @lbraceToken.GET
  def _getLbraceToken(self) -> QQmlJS.SourceLocation:
    """
    Reads Qt's data member 'QQmlJS::SourceLocation
    QQmlJS::AST::UiObjectInitializer::lbraceToken' in place: what it gives
    stands for the member itself, and a change made through it changes this
    QQmlJS::AST::UiObjectInitializer. It keeps this object alive while it is
    held.
    """
    #  reads the data member SourceLocation
    #      QQmlJS::AST::UiObjectInitializer::lbraceToken
    address = self.uglySide.call(
        'ritual_get_6QQmlJS3AST19UiObjectInitializer11lbraceToken',
    )
    return QQmlJS.SourceLocation._cuteInside(address, self)

  @members.GET
  def _getMembers(self) -> Optional[QQmlJS.AST.UiObjectMemberList]:
    """
    Reads Qt's data member 'QQmlJS::AST::UiObjectMemberList *
    QQmlJS::AST::UiObjectInitializer::members'.
    """
    #  reads the data member UiObjectMemberList *
    #      QQmlJS::AST::UiObjectInitializer::members
    address = self.uglySide.call(
        'ritual_get_6QQmlJS3AST19UiObjectInitializer7members',
    )
    return QQmlJS.AST.UiObjectMemberList._cuteAt(address)

  @rbraceToken.GET
  def _getRbraceToken(self) -> QQmlJS.SourceLocation:
    """
    Reads Qt's data member 'QQmlJS::SourceLocation
    QQmlJS::AST::UiObjectInitializer::rbraceToken' in place: what it gives
    stands for the member itself, and a change made through it changes this
    QQmlJS::AST::UiObjectInitializer. It keeps this object alive while it is
    held.
    """
    #  reads the data member SourceLocation
    #      QQmlJS::AST::UiObjectInitializer::rbraceToken
    address = self.uglySide.call(
        'ritual_get_6QQmlJS3AST19UiObjectInitializer11rbraceToken',
    )
    return QQmlJS.SourceLocation._cuteInside(address, self)

  def firstSourceLocation(self) -> QQmlJS.SourceLocation:
    """
    Calls Qt's 'SourceLocation
    QQmlJS::AST::UiObjectInitializer::firstSourceLocation() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmljs-ast-uiobjectinitializer.html

    Returns
    -------

    QQmlJS.SourceLocation
      A new cute QQmlJS::SourceLocation around the copy Qt gave back. Python
      owns it.
    """
    #  SourceLocation QQmlJS::AST::UiObjectInitializer::firstSourceLocation()
    #      const
    ritual = (
        'ritual_ZNK6QQmlJS3AST19UiObjectInitializer19firstSourceLocationEv')
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZNK6QQmlJS3AST19UiObjectInitializer19firstSourceLocat'
          'ionEv')
    address = self.uglySide.call(ritual)
    return QQmlJS.SourceLocation._cuteOwning(address)

  def lastSourceLocation(self) -> QQmlJS.SourceLocation:
    """
    Calls Qt's 'SourceLocation
    QQmlJS::AST::UiObjectInitializer::lastSourceLocation() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmljs-ast-uiobjectinitializer.html

    Returns
    -------

    QQmlJS.SourceLocation
      A new cute QQmlJS::SourceLocation around the copy Qt gave back. Python
      owns it.
    """
    #  SourceLocation QQmlJS::AST::UiObjectInitializer::lastSourceLocation()
    #      const
    ritual = (
        'ritual_ZNK6QQmlJS3AST19UiObjectInitializer18lastSourceLocationEv')
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZNK6QQmlJS3AST19UiObjectInitializer18lastSourceLocati'
          'onEv')
    address = self.uglySide.call(ritual)
    return QQmlJS.SourceLocation._cuteOwning(address)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @lbraceToken.SET
  def _setLbraceToken(self, value: QQmlJS.SourceLocation) -> None:
    """
    Writes Qt's data member 'QQmlJS::SourceLocation
    QQmlJS::AST::UiObjectInitializer::lbraceToken'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, QQmlJS.SourceLocation):
      raise TypeException('lbraceToken', value, QQmlJS.SourceLocation)
    #  writes the data member SourceLocation
    #      QQmlJS::AST::UiObjectInitializer::lbraceToken
    self.uglySide.call(
        'ritual_set_6QQmlJS3AST19UiObjectInitializer11lbraceToken',
        self._valueOf(value),
    )

  @members.SET
  def _setMembers(self, value: QQmlJS.AST.UiObjectMemberList) -> None:
    """
    Writes Qt's data member 'QQmlJS::AST::UiObjectMemberList *
    QQmlJS::AST::UiObjectInitializer::members'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    if not isinstance(value, (QQmlJS.AST.UiObjectMemberList, NoneType)):
      raise TypeException(
          'members', value, QQmlJS.AST.UiObjectMemberList, NoneType)
    #  writes the data member UiObjectMemberList *
    #      QQmlJS::AST::UiObjectInitializer::members
    self.uglySide.call(
        'ritual_set_6QQmlJS3AST19UiObjectInitializer7members',
        self._addressOf(value),
    )

  @rbraceToken.SET
  def _setRbraceToken(self, value: QQmlJS.SourceLocation) -> None:
    """
    Writes Qt's data member 'QQmlJS::SourceLocation
    QQmlJS::AST::UiObjectInitializer::rbraceToken'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, QQmlJS.SourceLocation):
      raise TypeException('rbraceToken', value, QQmlJS.SourceLocation)
    #  writes the data member SourceLocation
    #      QQmlJS::AST::UiObjectInitializer::rbraceToken
    self.uglySide.call(
        'ritual_set_6QQmlJS3AST19UiObjectInitializer11rbraceToken',
        self._valueOf(value),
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

  @overload(WAIT['QQmlJS.MemoryPool'], WAIT['QQmlJS.AST.UiObjectMemberList'])
  @overload(WAIT['QQmlJS.MemoryPool'], NoneType)
  @overload(NoneType, WAIT['QQmlJS.AST.UiObjectMemberList'])
  @overload(NoneType, NoneType)
  def __init__(
      self,
      pool: Optional[QQmlJS.MemoryPool],
      members: Optional[QQmlJS.AST.UiObjectMemberList],
  ) -> None:
    """
    Notes what was given, for Qt's
    'QQmlJS::AST::UiObjectInitializer::UiObjectInitializer(UiObjectMemberList
    *members)', which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmljs-ast-uiobjectinitializer.html

    Parameters
    ----------

    pool : Optional[QQmlJS.MemoryPool]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    members : Optional[QQmlJS.AST.UiObjectMemberList]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  QQmlJS::AST::UiObjectInitializer::UiObjectInitializer(
    #      UiObjectMemberList *members)
    self._noteCreation(UiObjectInitializer, lambda: Rituals.callFrom(
        'QtQml',
        'ritual_ZN6QQmlJS3AST19UiObjectInitializerC1EPNS0_18UiObjectMemberL'
        'istE',
        self._addressOf(pool), self._addressOf(members),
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
    Calls Qt's 'void QQmlJS::AST::UiObjectInitializer::accept0(BaseVisitor
    *visitor)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmljs-ast-uiobjectinitializer.html#accept0

    Parameters
    ----------

    visitor : Optional[QQmlJS.AST.BaseVisitor]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QQmlJS::AST::UiObjectInitializer::accept0(BaseVisitor *visitor)
    ritual = (
        'ritual_ZN6QQmlJS3AST19UiObjectInitializer7accept0EPNS0_11BaseVisit'
        'orE')
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZN6QQmlJS3AST19UiObjectInitializer7accept0EPNS0_11Bas'
          'eVisitorE')
    self.uglySide.call(ritual, self._addressOf(visitor))
