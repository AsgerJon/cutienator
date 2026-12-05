"""
QCss::Scanner binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtGui/6.12.0/QtGui/private/qcssparser_p.h, Qt 6.12.0. Changes made here
#  are lost.
#
#  Qt means QCss::Scanner to be private: it declares the class in a header it
#  calls private. cutienator does not care. Qt hands objects of the class out
#  all the same, and a class we are handed is a class we have.
from __future__ import annotations

import ctypes
from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.dispatch import overload

from ..cute import CuteMixin, MetaCute
from ..occult import Rituals

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Optional, Tuple

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class Scanner(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's QCss::Scanner: a plain Python object standing in
  front of one C++ QCss::Scanner.

  C++ hands a QCss::Scanner around as a copy, so every C++ QCss::Scanner
  behind a cute one is Python's own: it is removed, by the ritual named in
  '__delete_ritual__', when the cute object goes.

  What exists
  -----------

  Every function of Qt's QCss::Scanner that has a ritual and that Python can
  call so far, 2 names in all: 'preprocess', 'scan'. It can be made from
  Python, in 2 ways; see '__init__'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QCss::Scanner::~Scanner()': the destructor: Python removes its C++
    QCss::Scanner by it, and has no other use for it.

  What to expect
  --------------

  - The C++ QCss::Scanner is created at the first use, not by
    'QCss::Scanner(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a QCss::Scanner back gives a copy the ritual made for
    Python, in a new cute QCss::Scanner.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @staticmethod
  @overload(str)
  def preprocess(input: str) -> Tuple[str, bool]:
    """
    Calls Qt's 'QString QCss::Scanner::preprocess(const QString &input, bool
    *hasEscapeSequences)'.

    Qt's own words: https://doc.qt.io/qt-6/qcss-scanner.html#preprocess

    Parameters
    ----------

    input : str
      Passed on as it is: a QString is made of it for the call.

    Returns
    -------

    Tuple[str, bool]
      The text Qt gave back. Then what Qt left in 'hasEscapeSequences'.
    """
    #  QString QCss::Scanner::preprocess(const QString &input, bool
    #      *hasEscapeSequences)
    hasEscapeSequences = ctypes.c_bool()
    given = Rituals.callFrom(
        'QtGui', 'ritual_ZN4QCss7Scanner10preprocessERK7QStringPb',
        input, ctypes.addressof(hasEscapeSequences),
    )
    return given, hasEscapeSequences.value

  @staticmethod
  @overload(str, int)
  @overload(str, NoneType)
  def scan(preprocessedInput: str, symbols: Optional[int]) -> None:
    """
    Calls Qt's 'void QCss::Scanner::scan(const QString &preprocessedInput,
    QList<Symbol> *symbols)'.

    Qt's own words: https://doc.qt.io/qt-6/qcss-scanner.html#scan

    Parameters
    ----------

    preprocessedInput : str
      Passed on as it is: a QString is made of it for the call.

    symbols : Optional[int]
      The address of a 'QList<QCss::Symbol>', which no cute class stands for,
      as a number: an int, passed on as it is. None is passed on as no
      address.
    """
    #  void QCss::Scanner::scan(const QString &preprocessedInput,
    #      QList<Symbol> *symbols)
    Rituals.callFrom(
        'QtGui',
        'ritual_ZN4QCss7Scanner4scanERK7QStringP5QListINS_6SymbolEE',
        preprocessedInput, symbols,
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QCss::Scanner'

  #  Qt's '~QCss::Scanner()'. Naming it makes this a value class: Python owns
  #  every C++ QCss::Scanner behind a cute one, and removes it by this
  #  ritual.
  __delete_ritual__ = 'ritual_ZN4QCss7ScannerD1Ev'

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

  def __copy__(self) -> Scanner:
    """
    Gives a new QCss::Scanner made by Qt's copy constructor: a C++
    QCss::Scanner of its own, which Python owns, holding what this one holds.
    """
    return Scanner(self)

  def __deepcopy__(self, memo: dict) -> Scanner:
    """As '__copy__': C++ copies a QCss::Scanner whole."""
    return Scanner(self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload()
  def __init__(self) -> None:
    """
    Notes what was given, for Qt's 'QCss::Scanner::Scanner()', which is
    called at the first use.

    Qt's own words: https://doc.qt.io/qt-6/qcss-scanner.html#Scanner
    """
    #  QCss::Scanner::Scanner()
    self._noteCreation(Scanner, lambda: Rituals.callFrom(
        'QtGui', 'ritual_ZN4QCss7ScannerC1Ev',
    ))

  @overload(THIS)
  def __init__(self, other: Scanner) -> None:
    """
    Notes what was given, for Qt's 'QCss::Scanner::Scanner(const
    QCss::Scanner &other)', which is called at the first use.

    Qt's own words: https://doc.qt.io/qt-6/qcss-scanner.html#Scanner

    Parameters
    ----------

    other : Scanner
      Passed on as a value: Qt reads the C++ QCss::Scanner, which stays
      Python's own.
    """
    #  QCss::Scanner::Scanner(const QCss::Scanner &other)
    self._noteCreation(Scanner, lambda: Rituals.callFrom(
        'QtGui', 'ritual_ZN4QCss7ScannerC1ERKS0_', self._valueOf(other),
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
