"""
QQmlJS::AST::Pattern binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtQml/6.12.0/QtQml/private/qqmljsast_p.h, Qt 6.12.0. Changes made here are
#  lost.
#
#  Qt means QQmlJS::AST::Pattern to be private: it declares the class in a
#  header it calls private. cutienator does not care. Qt hands objects of the
#  class out all the same, and a class we are handed is a class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.keenum import Kee
from worktoy.waitaminute import TypeException

from ..cute import CuteNum, WAIT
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


class Pattern(QQmlJS.AST.LeftHandSideExpression):
  """
  The cute side of Qt's QQmlJS::AST::Pattern: a plain Python object standing
  in front of one C++ QQmlJS::AST::Pattern.

  It is built on the cute 'QQmlJS::AST::LeftHandSideExpression', as Qt's
  QQmlJS::AST::Pattern is built on Qt's QQmlJS::AST::LeftHandSideExpression,
  and has everything that class has.

  What exists
  -----------

  Every function of Qt's QQmlJS::AST::Pattern that has a ritual and that
  Python can call so far, 2 names in all: 'patternCast',
  'convertLiteralToAssignmentPattern'. It can be made from Python, in 1 way;
  see '__init__'. The data members of Qt's QQmlJS::AST::Pattern that Python
  can read are attributes, 1 in all: 'parseMode'; see the section
  'NAMESPACE'.

  What to expect
  --------------

  - The C++ QQmlJS::AST::Pattern is created at the first use, not by
    'QQmlJS::AST::Pattern(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++ QQmlJS::AST::Pattern.
  """

  #  The enums Qt writes inside QQmlJS::AST::Pattern, each a class in here as
  #  in C++, and the names Qt has for the combinations of its flags enums.

  class ParseMode(CuteNum):
    """
    The enum 'QQmlJS::AST::Pattern::ParseMode' of Qt, with the 2 names Qt
    gives in it.
    """

    Literal = Kee[int](0)
    Binding = Kee[int](1)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QQmlJS::AST::Pattern'

  #  What C++ makes a QQmlJS::AST::Pattern of, unasked, where a
  #  QQmlJS::AST::Pattern is taken: the one argument of each constructor Qt
  #  does not declare 'explicit'. A call given one of these where a
  #  QQmlJS::AST::Pattern is taken makes one of it; see 'CuteSpace'.
  __implicit_from__ = ('QQmlJS.MemoryPool',)

  #  A C++ QQmlJS::AST::Pattern Python makes is of a C++ class of ours, in
  #  which Python can take functions over. This ritual hands one over; see
  #  'CuteMixin._takeOver'.
  __take_ritual__ = 'ritual_take_QQmlJS_AST_Pattern'

  #  The functions Qt calls itself that QQmlJS::AST::Pattern is the first to
  #  declare. A class of a program built on it can write one anew, and Qt
  #  then calls that. For each name: the key C++ knows the function by, what
  #  it gives, and what it takes.
  __virtual_functions__ = {
      'convertLiteralToAssignmentPattern': (
          ('_ZN6QQmlJS3AST7Pattern33convertLiteralToAssignmentPatternEPNS_1'
           '4SourceLocationEP7QString',
           ('bool', 'number', ''),
           (
               ('address', 'address', 'QtQml:QQmlJS.SourceLocation'),
               ('address', 'address', 'QtCore:QString'),
           )),
      ),
  }

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QQmlJS::AST::Pattern, each read and written by
  #  rituals of its own. A member that is a value of a class is read in
  #  place: what reading it gives stands for the member itself, so a change
  #  made through it changes this object, as in C++. One that cannot be
  #  changed has no function writing it, and writing it is refused.
  parseMode = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @parseMode.GET
  def _getParseMode(self) -> ParseMode:
    """
    Reads Qt's data member 'QQmlJS::AST::Pattern::ParseMode
    QQmlJS::AST::Pattern::parseMode'.
    """
    #  reads the data member ParseMode QQmlJS::AST::Pattern::parseMode
    return Pattern.ParseMode(self.uglySide.call(
        'ritual_get_6QQmlJS3AST7Pattern9parseMode',
    ))

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @parseMode.SET
  def _setParseMode(self, value: ParseMode) -> None:
    """
    Writes Qt's data member 'QQmlJS::AST::Pattern::ParseMode
    QQmlJS::AST::Pattern::parseMode'. Anything but what the member holds is
    refused with 'TypeException'.
    """
    if not isinstance(value, Pattern.ParseMode):
      raise TypeException('parseMode', value, Pattern.ParseMode)
    #  writes the data member ParseMode QQmlJS::AST::Pattern::parseMode
    self.uglySide.call(
        'ritual_set_6QQmlJS3AST7Pattern9parseMode', value.value,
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

  @overload(WAIT['QQmlJS.MemoryPool'])
  @overload(NoneType)
  def __init__(self, pool: Optional[QQmlJS.MemoryPool]) -> None:
    """
    Notes what was given, for Qt's 'QQmlJS::AST::Pattern::Pattern()', which
    is called at the first use.

    Qt's own words: https://doc.qt.io/qt-6/qqmljs-ast-pattern.html#Pattern

    Parameters
    ----------

    pool : Optional[QQmlJS.MemoryPool]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  QQmlJS::AST::Pattern::Pattern()
    self._noteCreation(Pattern, lambda: Rituals.call(
        'ritual_ZN6QQmlJS3AST7PatternC1Ev', self._addressOf(pool),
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

  def patternCast(self) -> Optional[Pattern]:
    """
    Calls Qt's 'Pattern *QQmlJS::AST::Pattern::patternCast()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmljs-ast-pattern.html#patternCast

    Returns
    -------

    Optional[Pattern]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  Pattern *QQmlJS::AST::Pattern::patternCast()
    ritual = 'ritual_ZN6QQmlJS3AST7Pattern11patternCastEv'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZN6QQmlJS3AST7Pattern11patternCastEv'
    address = self.uglySide.call(ritual)
    return Pattern._cuteAt(address)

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
    QQmlJS::AST::Pattern::convertLiteralToAssignmentPattern(SourceLocation
    *errorLocation, QString *errorMessage)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmljs-ast-pattern.html

    Parameters
    ----------

    errorLocation : Optional[QQmlJS.SourceLocation]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    errorMessage : Optional[QString]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  bool QQmlJS::AST::Pattern::convertLiteralToAssignmentPattern(
    #      SourceLocation *errorLocation, QString *errorMessage)
    return self.uglySide.call(
        'ritual_ZN6QQmlJS3AST7Pattern33convertLiteralToAssignmentPatternEPN'
        'S_14SourceLocationEP7QString',
        self._addressOf(errorLocation), self._addressOf(errorMessage),
    )
