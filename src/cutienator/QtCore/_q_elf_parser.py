"""
QElfParser binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtCore/6.12.0/QtCore/private/qelfparser_p.h, Qt 6.12.0. Changes made here
#  are lost.
#
#  Qt means QElfParser to be private: it declares the class in a header it
#  calls private. cutienator does not care. Qt hands objects of the class out
#  all the same, and a class we are handed is a class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.dispatch import overload

from ..cute import CuteMixin, MetaCute
from ..occult import Rituals

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Never


class QElfParser(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's QElfParser: a plain Python object standing in front
  of one C++ QElfParser.

  C++ hands a QElfParser around as a copy, so every C++ QElfParser behind a
  cute one is Python's own: it is removed, by the ritual named in
  '__delete_ritual__', when the cute object goes.

  What exists
  -----------

  No function of Qt's QElfParser yet. It can be made from Python, in 2 ways;
  see '__init__'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QElfParser::~QElfParser()': the destructor: Python removes its C++
    QElfParser by it, and has no other use for it.

  What has no ritual
  ------------------

  1 of the 4 functions Qt declares: 1 Qt's library has no name for it, and
  its code in Qt's source does not compile apart from its file.

  What to expect
  --------------

  - The C++ QElfParser is created at the first use, not by 'QElfParser(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a QElfParser back gives a copy the ritual made for
    Python, in a new cute QElfParser.
  - Each name of Qt's QElfParser that has no cute function yet, 'parse',
    holds a function that raises 'NotImplementedError', and its docstring
    says why.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QElfParser'

  #  Qt's '~QElfParser()'. Naming it makes this a value class: Python owns
  #  every C++ QElfParser behind a cute one, and removes it by this ritual.
  __delete_ritual__ = 'ritual_ZN10QElfParserD1Ev'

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

  def __copy__(self) -> QElfParser:
    """
    Gives a new QElfParser made by Qt's copy constructor: a C++ QElfParser of
    its own, which Python owns, holding what this one holds.
    """
    return QElfParser(self)

  def __deepcopy__(self, memo: dict) -> QElfParser:
    """As '__copy__': C++ copies a QElfParser whole."""
    return QElfParser(self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload()
  def __init__(self) -> None:
    """
    Notes what was given, for Qt's 'QElfParser::QElfParser()', which is
    called at the first use.

    Qt's own words: https://doc.qt.io/qt-6/qelfparser.html#QElfParser
    """
    #  QElfParser::QElfParser()
    self._noteCreation(QElfParser, lambda: Rituals.call(
        'ritual_ZN10QElfParserC1Ev',
    ))

  @overload(THIS)
  def __init__(self, other: QElfParser) -> None:
    """
    Notes what was given, for Qt's 'QElfParser::QElfParser(const QElfParser
    &other)', which is called at the first use.

    Qt's own words: https://doc.qt.io/qt-6/qelfparser.html#QElfParser

    Parameters
    ----------

    other : QElfParser
      Passed on as a value: Qt reads the C++ QElfParser, which stays Python's
      own.
    """
    #  QElfParser::QElfParser(const QElfParser &other)
    self._noteCreation(QElfParser, lambda: Rituals.call(
        'ritual_ZN10QElfParserC1ERKS_', self._valueOf(other),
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
  def parse(*__, **_) -> Never:
    """
    Qt's 'QLibraryScanResult QElfParser::parse(QByteArrayView data, QString
    *errMsg)': Qt's library has no name for it, and its code in Qt's source
    does not compile apart from its file: use of undeclared identifier
    'qEDebug'; did you mean 'qmlDebug'?.
    """
    raise NotImplementedError(
        "'QElfParser.parse' has no cute function yet. Qt's "
        "'QLibraryScanResult QElfParser::parse(QByteArrayView data, QString "
        "*errMsg)': Qt's library has no name for it, and its code in Qt's "
        "source does not compile apart from its file: use of undeclared "
        "identifier 'qEDebug'; did you mean 'qmlDebug'?.")
