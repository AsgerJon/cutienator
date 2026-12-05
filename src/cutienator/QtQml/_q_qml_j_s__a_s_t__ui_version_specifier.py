"""
QQmlJS::AST::UiVersionSpecifier binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtQml/6.12.0/QtQml/private/qqmljsast_p.h, Qt 6.12.0. Changes made here are
#  lost.
#
#  Qt means QQmlJS::AST::UiVersionSpecifier to be private: it declares the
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


class UiVersionSpecifier(QQmlJS.AST.Node):
  """
  The cute side of Qt's QQmlJS::AST::UiVersionSpecifier: a plain Python
  object standing in front of one C++ QQmlJS::AST::UiVersionSpecifier.

  It is built on the cute 'QQmlJS::AST::Node', as Qt's
  QQmlJS::AST::UiVersionSpecifier is built on Qt's QQmlJS::AST::Node, and has
  everything that class has.

  What exists
  -----------

  Every function of Qt's QQmlJS::AST::UiVersionSpecifier that has a ritual
  and that Python can call so far, 3 names in all: 'accept0',
  'firstSourceLocation', 'lastSourceLocation'. It can be made from Python, in
  2 ways; see '__init__'. The data members of Qt's
  QQmlJS::AST::UiVersionSpecifier that Python can read are attributes, 3 in
  all: 'version', 'majorToken', 'minorToken'; see the section 'NAMESPACE'.

  What to expect
  --------------

  - The C++ QQmlJS::AST::UiVersionSpecifier is created at the first use, not
    by 'QQmlJS::AST::UiVersionSpecifier(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++ QQmlJS::AST::UiVersionSpecifier.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QQmlJS::AST::UiVersionSpecifier'

  #  A C++ QQmlJS::AST::UiVersionSpecifier Python makes is of a Cute++ class,
  #  in which Python can take functions over. This ritual hands one over; see
  #  'CuteMixin._takeOver'.
  __take_ritual__ = 'ritual_take_QQmlJS_AST_UiVersionSpecifier'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QQmlJS::AST::UiVersionSpecifier, each read and
  #  written by rituals of its own. A member that is a value of a class is
  #  read in place: what reading it gives stands for the member itself, so a
  #  change made through it changes this object, as in C++. One that cannot
  #  be changed has no function writing it, and writing it is refused.
  version = Field()
  majorToken = Field()
  minorToken = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @version.GET
  def _getVersion(self) -> QTypeRevision:
    """
    Reads Qt's data member 'QTypeRevision
    QQmlJS::AST::UiVersionSpecifier::version' in place: what it gives stands
    for the member itself, and a change made through it changes this
    QQmlJS::AST::UiVersionSpecifier. It keeps this object alive while it is
    held.
    """
    #  reads the data member QTypeRevision
    #      QQmlJS::AST::UiVersionSpecifier::version
    address = self.uglySide.call(
        'ritual_get_6QQmlJS3AST18UiVersionSpecifier7version',
    )
    from ..QtCore import QTypeRevision
    return QTypeRevision._cuteInside(address, self)

  @majorToken.GET
  def _getMajorToken(self) -> QQmlJS.SourceLocation:
    """
    Reads Qt's data member 'QQmlJS::SourceLocation
    QQmlJS::AST::UiVersionSpecifier::majorToken' in place: what it gives
    stands for the member itself, and a change made through it changes this
    QQmlJS::AST::UiVersionSpecifier. It keeps this object alive while it is
    held.
    """
    #  reads the data member SourceLocation
    #      QQmlJS::AST::UiVersionSpecifier::majorToken
    address = self.uglySide.call(
        'ritual_get_6QQmlJS3AST18UiVersionSpecifier10majorToken',
    )
    return QQmlJS.SourceLocation._cuteInside(address, self)

  @minorToken.GET
  def _getMinorToken(self) -> QQmlJS.SourceLocation:
    """
    Reads Qt's data member 'QQmlJS::SourceLocation
    QQmlJS::AST::UiVersionSpecifier::minorToken' in place: what it gives
    stands for the member itself, and a change made through it changes this
    QQmlJS::AST::UiVersionSpecifier. It keeps this object alive while it is
    held.
    """
    #  reads the data member SourceLocation
    #      QQmlJS::AST::UiVersionSpecifier::minorToken
    address = self.uglySide.call(
        'ritual_get_6QQmlJS3AST18UiVersionSpecifier10minorToken',
    )
    return QQmlJS.SourceLocation._cuteInside(address, self)

  def firstSourceLocation(self) -> QQmlJS.SourceLocation:
    """
    Calls Qt's 'SourceLocation
    QQmlJS::AST::UiVersionSpecifier::firstSourceLocation() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmljs-ast-uiversionspecifier.html

    Returns
    -------

    QQmlJS.SourceLocation
      A new cute QQmlJS::SourceLocation around the copy Qt gave back. Python
      owns it.
    """
    #  SourceLocation QQmlJS::AST::UiVersionSpecifier::firstSourceLocation()
    #      const
    ritual = (
        'ritual_ZNK6QQmlJS3AST18UiVersionSpecifier19firstSourceLocationEv')
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZNK6QQmlJS3AST18UiVersionSpecifier19firstSourceLocati'
          'onEv')
    address = self.uglySide.call(ritual)
    return QQmlJS.SourceLocation._cuteOwning(address)

  def lastSourceLocation(self) -> QQmlJS.SourceLocation:
    """
    Calls Qt's 'SourceLocation
    QQmlJS::AST::UiVersionSpecifier::lastSourceLocation() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmljs-ast-uiversionspecifier.html

    Returns
    -------

    QQmlJS.SourceLocation
      A new cute QQmlJS::SourceLocation around the copy Qt gave back. Python
      owns it.
    """
    #  SourceLocation QQmlJS::AST::UiVersionSpecifier::lastSourceLocation()
    #      const
    ritual = (
        'ritual_ZNK6QQmlJS3AST18UiVersionSpecifier18lastSourceLocationEv')
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZNK6QQmlJS3AST18UiVersionSpecifier18lastSourceLocatio'
          'nEv')
    address = self.uglySide.call(ritual)
    return QQmlJS.SourceLocation._cuteOwning(address)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @version.SET
  def _setVersion(self, value: QTypeRevision) -> None:
    """
    Writes Qt's data member 'QTypeRevision
    QQmlJS::AST::UiVersionSpecifier::version'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    from ..QtCore import QTypeRevision
    if not isinstance(value, QTypeRevision):
      raise TypeException('version', value, QTypeRevision)
    #  writes the data member QTypeRevision
    #      QQmlJS::AST::UiVersionSpecifier::version
    self.uglySide.call(
        'ritual_set_6QQmlJS3AST18UiVersionSpecifier7version',
        self._valueOf(value),
    )

  @majorToken.SET
  def _setMajorToken(self, value: QQmlJS.SourceLocation) -> None:
    """
    Writes Qt's data member 'QQmlJS::SourceLocation
    QQmlJS::AST::UiVersionSpecifier::majorToken'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, QQmlJS.SourceLocation):
      raise TypeException('majorToken', value, QQmlJS.SourceLocation)
    #  writes the data member SourceLocation
    #      QQmlJS::AST::UiVersionSpecifier::majorToken
    self.uglySide.call(
        'ritual_set_6QQmlJS3AST18UiVersionSpecifier10majorToken',
        self._valueOf(value),
    )

  @minorToken.SET
  def _setMinorToken(self, value: QQmlJS.SourceLocation) -> None:
    """
    Writes Qt's data member 'QQmlJS::SourceLocation
    QQmlJS::AST::UiVersionSpecifier::minorToken'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, QQmlJS.SourceLocation):
      raise TypeException('minorToken', value, QQmlJS.SourceLocation)
    #  writes the data member SourceLocation
    #      QQmlJS::AST::UiVersionSpecifier::minorToken
    self.uglySide.call(
        'ritual_set_6QQmlJS3AST18UiVersionSpecifier10minorToken',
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

  @overload(WAIT['QQmlJS.MemoryPool'], int)
  @overload(NoneType, int)
  def __init__(
      self,
      pool: Optional[QQmlJS.MemoryPool],
      majorum: int,
  ) -> None:
    """
    Notes what was given, for Qt's
    'QQmlJS::AST::UiVersionSpecifier::UiVersionSpecifier(int majorum)', which
    is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmljs-ast-uiversionspecifier.html

    Parameters
    ----------

    pool : Optional[QQmlJS.MemoryPool]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    majorum : int
      Passed on as it is.
    """
    #  QQmlJS::AST::UiVersionSpecifier::UiVersionSpecifier(int majorum)
    self._noteCreation(UiVersionSpecifier, lambda: Rituals.callFrom(
        'QtQml', 'ritual_ZN6QQmlJS3AST18UiVersionSpecifierC1Ei',
        self._addressOf(pool), majorum,
    ))

  @overload(WAIT['QQmlJS.MemoryPool'], int, int)
  @overload(NoneType, int, int)
  def __init__(
      self,
      pool: Optional[QQmlJS.MemoryPool],
      majorum: int,
      minorum: int,
  ) -> None:
    """
    Notes what was given, for Qt's
    'QQmlJS::AST::UiVersionSpecifier::UiVersionSpecifier(int majorum, int
    minorum)', which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmljs-ast-uiversionspecifier.html

    Parameters
    ----------

    pool : Optional[QQmlJS.MemoryPool]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    majorum : int
      Passed on as it is.

    minorum : int
      Passed on as it is.
    """
    #  QQmlJS::AST::UiVersionSpecifier::UiVersionSpecifier(int majorum, int
    #      minorum)
    self._noteCreation(UiVersionSpecifier, lambda: Rituals.callFrom(
        'QtQml', 'ritual_ZN6QQmlJS3AST18UiVersionSpecifierC1Eii',
        self._addressOf(pool), majorum, minorum,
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
    Calls Qt's 'void QQmlJS::AST::UiVersionSpecifier::accept0(BaseVisitor
    *visitor)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmljs-ast-uiversionspecifier.html#accept0

    Parameters
    ----------

    visitor : Optional[QQmlJS.AST.BaseVisitor]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QQmlJS::AST::UiVersionSpecifier::accept0(BaseVisitor *visitor)
    ritual = (
        'ritual_ZN6QQmlJS3AST18UiVersionSpecifier7accept0EPNS0_11BaseVisito'
        'rE')
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZN6QQmlJS3AST18UiVersionSpecifier7accept0EPNS0_11Base'
          'VisitorE')
    self.uglySide.call(ritual, self._addressOf(visitor))
