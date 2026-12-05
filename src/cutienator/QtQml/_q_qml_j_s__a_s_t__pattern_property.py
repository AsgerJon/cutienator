"""
QQmlJS::AST::PatternProperty binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtQml/6.12.0/QtQml/private/qqmljsast_p.h, Qt 6.12.0. Changes made here are
#  lost.
#
#  Qt means QQmlJS::AST::PatternProperty to be private: it declares the class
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

  from ..QtCore import QString
else:
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  QString = WAIT['QString']

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class PatternProperty(QQmlJS.AST.PatternElement):
  """
  The cute side of Qt's QQmlJS::AST::PatternProperty: a plain Python object
  standing in front of one C++ QQmlJS::AST::PatternProperty.

  It is built on the cute 'QQmlJS::AST::PatternElement', as Qt's
  QQmlJS::AST::PatternProperty is built on Qt's QQmlJS::AST::PatternElement,
  and has everything that class has.

  What exists
  -----------

  Every function of Qt's QQmlJS::AST::PatternProperty that has a ritual and
  that Python can call so far, 5 names in all: 'accept0',
  'firstSourceLocation', 'lastSourceLocation', 'boundNames',
  'convertLiteralToAssignmentPattern'. It can be made from Python, in 2 ways;
  see '__init__'. The data members of Qt's QQmlJS::AST::PatternProperty that
  Python can read are attributes, 2 in all: 'name', 'colonToken'; see the
  section 'NAMESPACE'.

  What has no ritual
  ------------------

  1 of the 8 functions Qt declares: 1 the compiler refuses its ritual as it
  would be written here.

  What to expect
  --------------

  - The C++ QQmlJS::AST::PatternProperty is created at the first use, not by
    'QQmlJS::AST::PatternProperty(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++ QQmlJS::AST::PatternProperty.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QQmlJS::AST::PatternProperty'

  #  A C++ QQmlJS::AST::PatternProperty Python makes is of a Cute++ class, in
  #  which Python can take functions over. This ritual hands one over; see
  #  'CuteMixin._takeOver'.
  __take_ritual__ = 'ritual_take_QQmlJS_AST_PatternProperty'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QQmlJS::AST::PatternProperty, each read and
  #  written by rituals of its own. A member that is a value of a class is
  #  read in place: what reading it gives stands for the member itself, so a
  #  change made through it changes this object, as in C++. One that cannot
  #  be changed has no function writing it, and writing it is refused.
  name = Field()
  colonToken = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @name.GET
  def _getName(self) -> Optional[QQmlJS.AST.PropertyName]:
    """
    Reads Qt's data member 'QQmlJS::AST::PropertyName *
    QQmlJS::AST::PatternProperty::name'.
    """
    #  reads the data member PropertyName *
    #      QQmlJS::AST::PatternProperty::name
    address = self.uglySide.call(
        'ritual_get_6QQmlJS3AST15PatternProperty4name',
    )
    return QQmlJS.AST.PropertyName._cuteAt(address)

  @colonToken.GET
  def _getColonToken(self) -> QQmlJS.SourceLocation:
    """
    Reads Qt's data member 'QQmlJS::SourceLocation
    QQmlJS::AST::PatternProperty::colonToken' in place: what it gives stands
    for the member itself, and a change made through it changes this
    QQmlJS::AST::PatternProperty. It keeps this object alive while it is
    held.
    """
    #  reads the data member SourceLocation
    #      QQmlJS::AST::PatternProperty::colonToken
    address = self.uglySide.call(
        'ritual_get_6QQmlJS3AST15PatternProperty10colonToken',
    )
    return QQmlJS.SourceLocation._cuteInside(address, self)

  def firstSourceLocation(self) -> QQmlJS.SourceLocation:
    """
    Calls Qt's 'SourceLocation
    QQmlJS::AST::PatternProperty::firstSourceLocation() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmljs-ast-patternproperty.html

    Returns
    -------

    QQmlJS.SourceLocation
      A new cute QQmlJS::SourceLocation around the copy Qt gave back. Python
      owns it.
    """
    #  SourceLocation QQmlJS::AST::PatternProperty::firstSourceLocation()
    #      const
    ritual = 'ritual_ZNK6QQmlJS3AST15PatternProperty19firstSourceLocationEv'
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZNK6QQmlJS3AST15PatternProperty19firstSourceLocationE'
          'v')
    address = self.uglySide.call(ritual)
    return QQmlJS.SourceLocation._cuteOwning(address)

  def lastSourceLocation(self) -> QQmlJS.SourceLocation:
    """
    Calls Qt's 'SourceLocation
    QQmlJS::AST::PatternProperty::lastSourceLocation() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmljs-ast-patternproperty.html#lastSourceLocation

    Returns
    -------

    QQmlJS.SourceLocation
      A new cute QQmlJS::SourceLocation around the copy Qt gave back. Python
      owns it.
    """
    #  SourceLocation QQmlJS::AST::PatternProperty::lastSourceLocation()
    #      const
    ritual = 'ritual_ZNK6QQmlJS3AST15PatternProperty18lastSourceLocationEv'
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZNK6QQmlJS3AST15PatternProperty18lastSourceLocationEv')
    address = self.uglySide.call(ritual)
    return QQmlJS.SourceLocation._cuteOwning(address)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @name.SET
  def _setName(self, value: QQmlJS.AST.PropertyName) -> None:
    """
    Writes Qt's data member 'QQmlJS::AST::PropertyName *
    QQmlJS::AST::PatternProperty::name'. Anything but what the member holds
    is refused with 'TypeException'.
    """
    if not isinstance(value, (QQmlJS.AST.PropertyName, NoneType)):
      raise TypeException('name', value, QQmlJS.AST.PropertyName, NoneType)
    #  writes the data member PropertyName *
    #      QQmlJS::AST::PatternProperty::name
    self.uglySide.call(
        'ritual_set_6QQmlJS3AST15PatternProperty4name',
        self._addressOf(value),
    )

  @colonToken.SET
  def _setColonToken(self, value: QQmlJS.SourceLocation) -> None:
    """
    Writes Qt's data member 'QQmlJS::SourceLocation
    QQmlJS::AST::PatternProperty::colonToken'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    if not isinstance(value, QQmlJS.SourceLocation):
      raise TypeException('colonToken', value, QQmlJS.SourceLocation)
    #  writes the data member SourceLocation
    #      QQmlJS::AST::PatternProperty::colonToken
    self.uglySide.call(
        'ritual_set_6QQmlJS3AST15PatternProperty10colonToken',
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

  @overload(WAIT['QQmlJS.MemoryPool'], WAIT['QQmlJS.AST.PropertyName'], str)
  @overload(WAIT['QQmlJS.MemoryPool'], NoneType, str)
  @overload(NoneType, WAIT['QQmlJS.AST.PropertyName'], str)
  @overload(NoneType, NoneType, str)
  @overload(
      WAIT['QQmlJS.MemoryPool'], WAIT['QQmlJS.AST.PropertyName'], str,
      WAIT['QQmlJS.AST.ExpressionNode'],
  )
  @overload(
      WAIT['QQmlJS.MemoryPool'], WAIT['QQmlJS.AST.PropertyName'], str,
      NoneType,
  )
  @overload(
      WAIT['QQmlJS.MemoryPool'], NoneType, str,
      WAIT['QQmlJS.AST.ExpressionNode'],
  )
  @overload(WAIT['QQmlJS.MemoryPool'], NoneType, str, NoneType)
  @overload(
      NoneType, WAIT['QQmlJS.AST.PropertyName'], str,
      WAIT['QQmlJS.AST.ExpressionNode'],
  )
  @overload(NoneType, WAIT['QQmlJS.AST.PropertyName'], str, NoneType)
  @overload(NoneType, NoneType, str, WAIT['QQmlJS.AST.ExpressionNode'])
  @overload(NoneType, NoneType, str, NoneType)
  def __init__(
      self,
      pool: Optional[QQmlJS.MemoryPool],
      name: Optional[QQmlJS.AST.PropertyName],
      n: str,
      i: Optional[QQmlJS.AST.ExpressionNode] = None,
  ) -> None:
    """
    Notes what was given, for Qt's
    'QQmlJS::AST::PatternProperty::PatternProperty(PropertyName *name,
    QStringView n, ExpressionNode *i)', which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmljs-ast-patternproperty.html#PatternProperty

    Parameters
    ----------

    pool : Optional[QQmlJS.MemoryPool]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    name : Optional[QQmlJS.AST.PropertyName]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    n : str
      Passed on as it is: a QString is made of it for the call.

    i : Optional[QQmlJS.AST.ExpressionNode]
      Passed on as the address of its C++ object. None is passed on as no
      object. May be left out, as in Qt: it is then None.
    """
    #  QQmlJS::AST::PatternProperty::PatternProperty(PropertyName *name,
    #      QStringView n, ExpressionNode *i)
    self._noteCreation(PatternProperty, lambda: Rituals.callFrom(
        'QtQml',
        'ritual_ZN6QQmlJS3AST15PatternPropertyC1EPNS0_12PropertyNameE11QStr'
        'ingViewPNS0_14ExpressionNodeE',
        self._addressOf(pool), self._addressOf(name), n, self._addressOf(i),
    ))

  @overload(
      WAIT['QQmlJS.MemoryPool'], WAIT['QQmlJS.AST.PropertyName'],
      WAIT['QQmlJS.AST.Pattern'],
  )
  @overload(
      WAIT['QQmlJS.MemoryPool'], WAIT['QQmlJS.AST.PropertyName'], NoneType,
  )
  @overload(WAIT['QQmlJS.MemoryPool'], NoneType, WAIT['QQmlJS.AST.Pattern'])
  @overload(WAIT['QQmlJS.MemoryPool'], NoneType, NoneType)
  @overload(
      NoneType, WAIT['QQmlJS.AST.PropertyName'], WAIT['QQmlJS.AST.Pattern'],
  )
  @overload(NoneType, WAIT['QQmlJS.AST.PropertyName'], NoneType)
  @overload(NoneType, NoneType, WAIT['QQmlJS.AST.Pattern'])
  @overload(NoneType, NoneType, NoneType)
  @overload(
      WAIT['QQmlJS.MemoryPool'], WAIT['QQmlJS.AST.PropertyName'],
      WAIT['QQmlJS.AST.Pattern'], WAIT['QQmlJS.AST.ExpressionNode'],
  )
  @overload(
      WAIT['QQmlJS.MemoryPool'], WAIT['QQmlJS.AST.PropertyName'],
      WAIT['QQmlJS.AST.Pattern'], NoneType,
  )
  @overload(
      WAIT['QQmlJS.MemoryPool'], WAIT['QQmlJS.AST.PropertyName'], NoneType,
      WAIT['QQmlJS.AST.ExpressionNode'],
  )
  @overload(
      WAIT['QQmlJS.MemoryPool'], WAIT['QQmlJS.AST.PropertyName'], NoneType,
      NoneType,
  )
  @overload(
      WAIT['QQmlJS.MemoryPool'], NoneType, WAIT['QQmlJS.AST.Pattern'],
      WAIT['QQmlJS.AST.ExpressionNode'],
  )
  @overload(
      WAIT['QQmlJS.MemoryPool'], NoneType, WAIT['QQmlJS.AST.Pattern'],
      NoneType,
  )
  @overload(
      WAIT['QQmlJS.MemoryPool'], NoneType, NoneType,
      WAIT['QQmlJS.AST.ExpressionNode'],
  )
  @overload(WAIT['QQmlJS.MemoryPool'], NoneType, NoneType, NoneType)
  @overload(
      NoneType, WAIT['QQmlJS.AST.PropertyName'], WAIT['QQmlJS.AST.Pattern'],
      WAIT['QQmlJS.AST.ExpressionNode'],
  )
  @overload(
      NoneType, WAIT['QQmlJS.AST.PropertyName'], WAIT['QQmlJS.AST.Pattern'],
      NoneType,
  )
  @overload(
      NoneType, WAIT['QQmlJS.AST.PropertyName'], NoneType,
      WAIT['QQmlJS.AST.ExpressionNode'],
  )
  @overload(NoneType, WAIT['QQmlJS.AST.PropertyName'], NoneType, NoneType)
  @overload(
      NoneType, NoneType, WAIT['QQmlJS.AST.Pattern'],
      WAIT['QQmlJS.AST.ExpressionNode'],
  )
  @overload(NoneType, NoneType, WAIT['QQmlJS.AST.Pattern'], NoneType)
  @overload(NoneType, NoneType, NoneType, WAIT['QQmlJS.AST.ExpressionNode'])
  @overload(NoneType, NoneType, NoneType, NoneType)
  def __init__(
      self,
      pool: Optional[QQmlJS.MemoryPool],
      name: Optional[QQmlJS.AST.PropertyName],
      pattern: Optional[QQmlJS.AST.Pattern],
      i: Optional[QQmlJS.AST.ExpressionNode] = None,
  ) -> None:
    """
    Notes what was given, for Qt's
    'QQmlJS::AST::PatternProperty::PatternProperty(PropertyName *name,
    Pattern *pattern, ExpressionNode *i)', which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmljs-ast-patternproperty.html#PatternProperty

    Parameters
    ----------

    pool : Optional[QQmlJS.MemoryPool]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    name : Optional[QQmlJS.AST.PropertyName]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    pattern : Optional[QQmlJS.AST.Pattern]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    i : Optional[QQmlJS.AST.ExpressionNode]
      Passed on as the address of its C++ object. None is passed on as no
      object. May be left out, as in Qt: it is then None.
    """
    #  QQmlJS::AST::PatternProperty::PatternProperty(PropertyName *name,
    #      Pattern *pattern, ExpressionNode *i)
    self._noteCreation(PatternProperty, lambda: Rituals.callFrom(
        'QtQml',
        'ritual_ZN6QQmlJS3AST15PatternPropertyC1EPNS0_12PropertyNameEPNS0_7'
        'PatternEPNS0_14ExpressionNodeE',
        self._addressOf(pool), self._addressOf(name),
        self._addressOf(pattern), self._addressOf(i),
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
    Calls Qt's 'void QQmlJS::AST::PatternProperty::accept0(BaseVisitor
    *visitor)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmljs-ast-patternproperty.html#accept0

    Parameters
    ----------

    visitor : Optional[QQmlJS.AST.BaseVisitor]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QQmlJS::AST::PatternProperty::accept0(BaseVisitor *visitor)
    ritual = (
        'ritual_ZN6QQmlJS3AST15PatternProperty7accept0EPNS0_11BaseVisitorE')
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZN6QQmlJS3AST15PatternProperty7accept0EPNS0_11BaseVis'
          'itorE')
    self.uglySide.call(ritual, self._addressOf(visitor))

  @overload(WAIT['QQmlJS.AST.BoundNames'])
  @overload(NoneType)
  def boundNames(self, names: Optional[QQmlJS.AST.BoundNames]) -> None:
    """
    Calls Qt's 'void QQmlJS::AST::PatternProperty::boundNames(BoundNames
    *names)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmljs-ast-patternproperty.html#boundNames

    Parameters
    ----------

    names : Optional[QQmlJS.AST.BoundNames]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QQmlJS::AST::PatternProperty::boundNames(BoundNames *names)
    ritual = (
        'ritual_ZN6QQmlJS3AST15PatternProperty10boundNamesEPNS0_10BoundName'
        'sE')
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZN6QQmlJS3AST15PatternProperty10boundNamesEPNS0_10Bou'
          'ndNamesE')
    self.uglySide.call(ritual, self._addressOf(names))

  @overload(WAIT['QQmlJS.SourceLocation'], QString)
  @overload(WAIT['QQmlJS.SourceLocation'], NoneType)
  @overload(NoneType, QString)
  @overload(NoneType, NoneType)
  def convertLiteralToAssignmentPattern(
      self,
      errorLocation: Optional[QQmlJS.SourceLocation],
      errorMessage: Optional[QString],
  ) -> bool:
    """
    Calls Qt's 'bool
    QQmlJS::AST::PatternProperty::convertLiteralToAssignmentPattern(
    SourceLocation *errorLocation, QString *errorMessage)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmljs-ast-patternproperty.html

    Parameters
    ----------

    errorLocation : Optional[QQmlJS.SourceLocation]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    errorMessage : Optional[QString]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  bool QQmlJS::AST::PatternProperty::convertLiteralToAssignmentPattern(
    #      SourceLocation *errorLocation, QString *errorMessage)
    ritual = (
        'ritual_ZN6QQmlJS3AST15PatternProperty33convertLiteralToAssignmentP'
        'atternEPNS_14SourceLocationEP7QString')
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZN6QQmlJS3AST15PatternProperty33convertLiteralToAssig'
          'nmentPatternEPNS_14SourceLocationEP7QString')
    return self.uglySide.call(
        ritual,
        self._addressOf(errorLocation), self._addressOf(errorMessage),
    )
