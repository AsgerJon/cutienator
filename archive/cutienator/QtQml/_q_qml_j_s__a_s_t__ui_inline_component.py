"""
QQmlJS::AST::UiInlineComponent binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtQml/6.12.0/QtQml/private/qqmljsast_p.h, Qt 6.12.0. Changes made here are
#  lost.
#
#  Qt means QQmlJS::AST::UiInlineComponent to be private: it declares the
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


class UiInlineComponent(QQmlJS.AST.UiObjectMember):
  """
  The cute side of Qt's QQmlJS::AST::UiInlineComponent: a plain Python object
  standing in front of one C++ QQmlJS::AST::UiInlineComponent.

  It is built on the cute 'QQmlJS::AST::UiObjectMember', as Qt's
  QQmlJS::AST::UiInlineComponent is built on Qt's
  QQmlJS::AST::UiObjectMember, and has everything that class has.

  What exists
  -----------

  Every function of Qt's QQmlJS::AST::UiInlineComponent that has a ritual and
  that Python can call so far, 3 names in all: 'lastSourceLocation',
  'firstSourceLocation', 'accept0'. It can be made from Python, in 1 way; see
  '__init__'. The data members of Qt's QQmlJS::AST::UiInlineComponent that
  Python can read are attributes, 4 in all: 'name', 'component',
  'componentToken', 'identifierToken'; see the section 'NAMESPACE'.

  What to expect
  --------------

  - The C++ QQmlJS::AST::UiInlineComponent is created at the first use, not
    by 'QQmlJS::AST::UiInlineComponent(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++ QQmlJS::AST::UiInlineComponent.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QQmlJS::AST::UiInlineComponent'

  #  A C++ QQmlJS::AST::UiInlineComponent Python makes is of a Cute++ class,
  #  in which Python can take functions over. This ritual hands one over; see
  #  'CuteMixin._takeOver'.
  __take_ritual__ = 'ritual_take_QQmlJS_AST_UiInlineComponent'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QQmlJS::AST::UiInlineComponent, each read and
  #  written by rituals of its own. A member that is a value of a class is
  #  read in place: what reading it gives stands for the member itself, so a
  #  change made through it changes this object, as in C++. One that cannot
  #  be changed has no function writing it, and writing it is refused.
  name = Field()
  component = Field()
  componentToken = Field()
  identifierToken = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @name.GET
  def _getName(self) -> str:
    """
    Reads Qt's data member 'QStringView
    QQmlJS::AST::UiInlineComponent::name'.
    """
    #  reads the data member QStringView QQmlJS::AST::UiInlineComponent::name
    return self.uglySide.call(
        'ritual_get_6QQmlJS3AST17UiInlineComponent4name',
    )

  @component.GET
  def _getComponent(self) -> Optional[QQmlJS.AST.UiObjectDefinition]:
    """
    Reads Qt's data member 'QQmlJS::AST::UiObjectDefinition *
    QQmlJS::AST::UiInlineComponent::component'.
    """
    #  reads the data member UiObjectDefinition *
    #      QQmlJS::AST::UiInlineComponent::component
    address = self.uglySide.call(
        'ritual_get_6QQmlJS3AST17UiInlineComponent9component',
    )
    return QQmlJS.AST.UiObjectDefinition._cuteAt(address)

  @componentToken.GET
  def _getComponentToken(self) -> QQmlJS.SourceLocation:
    """
    Reads Qt's data member 'QQmlJS::SourceLocation
    QQmlJS::AST::UiInlineComponent::componentToken' in place: what it gives
    stands for the member itself, and a change made through it changes this
    QQmlJS::AST::UiInlineComponent. It keeps this object alive while it is
    held.
    """
    #  reads the data member SourceLocation
    #      QQmlJS::AST::UiInlineComponent::componentToken
    address = self.uglySide.call(
        'ritual_get_6QQmlJS3AST17UiInlineComponent14componentToken',
    )
    return QQmlJS.SourceLocation._cuteInside(address, self)

  @identifierToken.GET
  def _getIdentifierToken(self) -> QQmlJS.SourceLocation:
    """
    Reads Qt's data member 'QQmlJS::SourceLocation
    QQmlJS::AST::UiInlineComponent::identifierToken' in place: what it gives
    stands for the member itself, and a change made through it changes this
    QQmlJS::AST::UiInlineComponent. It keeps this object alive while it is
    held.
    """
    #  reads the data member SourceLocation
    #      QQmlJS::AST::UiInlineComponent::identifierToken
    address = self.uglySide.call(
        'ritual_get_6QQmlJS3AST17UiInlineComponent15identifierToken',
    )
    return QQmlJS.SourceLocation._cuteInside(address, self)

  def lastSourceLocation(self) -> QQmlJS.SourceLocation:
    """
    Calls Qt's 'SourceLocation
    QQmlJS::AST::UiInlineComponent::lastSourceLocation() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmljs-ast-uiinlinecomponent.html

    Returns
    -------

    QQmlJS.SourceLocation
      A new cute QQmlJS::SourceLocation around the copy Qt gave back. Python
      owns it.
    """
    #  SourceLocation QQmlJS::AST::UiInlineComponent::lastSourceLocation()
    #      const
    ritual = 'ritual_ZNK6QQmlJS3AST17UiInlineComponent18lastSourceLocationEv'
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZNK6QQmlJS3AST17UiInlineComponent18lastSourceLocation'
          'Ev')
    address = self.uglySide.call(ritual)
    return QQmlJS.SourceLocation._cuteOwning(address)

  def firstSourceLocation(self) -> QQmlJS.SourceLocation:
    """
    Calls Qt's 'SourceLocation
    QQmlJS::AST::UiInlineComponent::firstSourceLocation() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmljs-ast-uiinlinecomponent.html

    Returns
    -------

    QQmlJS.SourceLocation
      A new cute QQmlJS::SourceLocation around the copy Qt gave back. Python
      owns it.
    """
    #  SourceLocation QQmlJS::AST::UiInlineComponent::firstSourceLocation()
    #      const
    ritual = (
        'ritual_ZNK6QQmlJS3AST17UiInlineComponent19firstSourceLocationEv')
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZNK6QQmlJS3AST17UiInlineComponent19firstSourceLocatio'
          'nEv')
    address = self.uglySide.call(ritual)
    return QQmlJS.SourceLocation._cuteOwning(address)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @name.SET
  def _setName(self, value: str) -> None:
    """
    Writes Qt's data member 'QStringView
    QQmlJS::AST::UiInlineComponent::name'. Anything but what the member holds
    is refused with 'TypeException'.
    """
    if not isinstance(value, str):
      raise TypeException('name', value, str)
    #  writes the data member QStringView
    #      QQmlJS::AST::UiInlineComponent::name
    self.uglySide.call(
        'ritual_set_6QQmlJS3AST17UiInlineComponent4name', value,
    )

  @component.SET
  def _setComponent(self, value: QQmlJS.AST.UiObjectDefinition) -> None:
    """
    Writes Qt's data member 'QQmlJS::AST::UiObjectDefinition *
    QQmlJS::AST::UiInlineComponent::component'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    if not isinstance(value, (QQmlJS.AST.UiObjectDefinition, NoneType)):
      raise TypeException(
          'component', value, QQmlJS.AST.UiObjectDefinition, NoneType)
    #  writes the data member UiObjectDefinition *
    #      QQmlJS::AST::UiInlineComponent::component
    self.uglySide.call(
        'ritual_set_6QQmlJS3AST17UiInlineComponent9component',
        self._addressOf(value),
    )

  @componentToken.SET
  def _setComponentToken(self, value: QQmlJS.SourceLocation) -> None:
    """
    Writes Qt's data member 'QQmlJS::SourceLocation
    QQmlJS::AST::UiInlineComponent::componentToken'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, QQmlJS.SourceLocation):
      raise TypeException('componentToken', value, QQmlJS.SourceLocation)
    #  writes the data member SourceLocation
    #      QQmlJS::AST::UiInlineComponent::componentToken
    self.uglySide.call(
        'ritual_set_6QQmlJS3AST17UiInlineComponent14componentToken',
        self._valueOf(value),
    )

  @identifierToken.SET
  def _setIdentifierToken(self, value: QQmlJS.SourceLocation) -> None:
    """
    Writes Qt's data member 'QQmlJS::SourceLocation
    QQmlJS::AST::UiInlineComponent::identifierToken'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, QQmlJS.SourceLocation):
      raise TypeException('identifierToken', value, QQmlJS.SourceLocation)
    #  writes the data member SourceLocation
    #      QQmlJS::AST::UiInlineComponent::identifierToken
    self.uglySide.call(
        'ritual_set_6QQmlJS3AST17UiInlineComponent15identifierToken',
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

  @overload(
      WAIT['QQmlJS.MemoryPool'], str, WAIT['QQmlJS.AST.UiObjectDefinition'],
  )
  @overload(WAIT['QQmlJS.MemoryPool'], str, NoneType)
  @overload(NoneType, str, WAIT['QQmlJS.AST.UiObjectDefinition'])
  @overload(NoneType, str, NoneType)
  def __init__(
      self,
      pool: Optional[QQmlJS.MemoryPool],
      inlineComponentName: str,
      inlineComponent: Optional[QQmlJS.AST.UiObjectDefinition],
  ) -> None:
    """
    Notes what was given, for Qt's
    'QQmlJS::AST::UiInlineComponent::UiInlineComponent(QStringView
    inlineComponentName, UiObjectDefinition *inlineComponent)', which is
    called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmljs-ast-uiinlinecomponent.html

    Parameters
    ----------

    pool : Optional[QQmlJS.MemoryPool]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    inlineComponentName : str
      Passed on as it is: a QString is made of it for the call.

    inlineComponent : Optional[QQmlJS.AST.UiObjectDefinition]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  QQmlJS::AST::UiInlineComponent::UiInlineComponent(QStringView
    #      inlineComponentName, UiObjectDefinition *inlineComponent)
    self._noteCreation(UiInlineComponent, lambda: Rituals.callFrom(
        'QtQml',
        'ritual_ZN6QQmlJS3AST17UiInlineComponentC1E11QStringViewPNS0_18UiOb'
        'jectDefinitionE',
        self._addressOf(pool), inlineComponentName,
        self._addressOf(inlineComponent),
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
    Calls Qt's 'void QQmlJS::AST::UiInlineComponent::accept0(BaseVisitor
    *visitor)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmljs-ast-uiinlinecomponent.html#accept0

    Parameters
    ----------

    visitor : Optional[QQmlJS.AST.BaseVisitor]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QQmlJS::AST::UiInlineComponent::accept0(BaseVisitor *visitor)
    ritual = (
        'ritual_ZN6QQmlJS3AST17UiInlineComponent7accept0EPNS0_11BaseVisitor'
        'E')
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZN6QQmlJS3AST17UiInlineComponent7accept0EPNS0_11BaseV'
          'isitorE')
    self.uglySide.call(ritual, self._addressOf(visitor))
