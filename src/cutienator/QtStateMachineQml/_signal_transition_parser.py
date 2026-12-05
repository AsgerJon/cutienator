"""
SignalTransitionParser binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtStateMachineQml/6.12.0/QtStateMachineQml/private/signaltransition_p.h,
#  Qt 6.12.0. Changes made here are lost.
#
#  Qt means SignalTransitionParser to be private: it declares the class in a
#  header it calls private. cutienator does not care. Qt hands objects of the
#  class out all the same, and a class we are handed is a class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.dispatch import overload

from ..occult import Rituals
from ..QtQml import QQmlCustomParser


class SignalTransitionParser(QQmlCustomParser):
  """
  The cute side of Qt's SignalTransitionParser: a plain Python object
  standing in front of one C++ SignalTransitionParser.

  It is built on the cute 'QQmlCustomParser', as Qt's SignalTransitionParser
  is built on Qt's QQmlCustomParser, and has everything that class has.

  C++ hands a SignalTransitionParser around as a copy, so every C++
  SignalTransitionParser behind a cute one is Python's own: it is removed, by
  the ritual named in '__delete_ritual__', when the cute object goes.

  What exists
  -----------

  No function of Qt's SignalTransitionParser yet. It can be made from Python,
  in 2 ways; see '__init__'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'void SignalTransitionParser::verifyBindings(const
    QQmlRefPointer<QV4::CompiledData::CompilationUnit> &compilationUnit,
    const QList<const QV4::CompiledData::Binding *> &props)': names
    'QQmlRefPointer<QV4::CompiledData::CompilationUnit>', which has no cute
    class yet.
  - Qt's 'void SignalTransitionParser::applyBindings(QObject *object, const
    QQmlRefPointer<QV4::ExecutableCompilationUnit> &compilationUnit, const
    QList<const QV4::CompiledData::Binding *> &bindings)': names
    'QQmlRefPointer<QV4::ExecutableCompilationUnit>', which has no cute class
    yet.
  - Qt's 'SignalTransitionParser::~SignalTransitionParser()': the destructor:
    Python removes its C++ SignalTransitionParser by it, and has no other use
    for it.

  What to expect
  --------------

  - The C++ SignalTransitionParser is created at the first use, not by
    'SignalTransitionParser(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a SignalTransitionParser back gives a copy the ritual
    made for Python, in a new cute SignalTransitionParser.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'SignalTransitionParser'

  #  A C++ SignalTransitionParser Python makes is of a Cute++ class, in which
  #  Python can take functions over. This ritual hands one over; see
  #  'CuteMixin._takeOver'.
  __take_ritual__ = 'ritual_take_SignalTransitionParser'

  #  Qt's '~SignalTransitionParser()'. Naming it makes this a value class:
  #  Python owns every C++ SignalTransitionParser behind a cute one, and
  #  removes it by this ritual.
  __delete_ritual__ = 'ritual_ZN22SignalTransitionParserD1Ev'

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

  def __copy__(self) -> SignalTransitionParser:
    """
    Gives a new SignalTransitionParser made by Qt's copy constructor: a C++
    SignalTransitionParser of its own, which Python owns, holding what this
    one holds.
    """
    return SignalTransitionParser(self)

  def __deepcopy__(self, memo: dict) -> SignalTransitionParser:
    """As '__copy__': C++ copies a SignalTransitionParser whole."""
    return SignalTransitionParser(self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload()
  def __init__(self) -> None:
    """
    Notes what was given, for Qt's
    'SignalTransitionParser::SignalTransitionParser()', which is called at
    the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/signaltransitionparser.html#SignalTransitionParser
    """
    #  SignalTransitionParser::SignalTransitionParser()
    self._noteCreation(SignalTransitionParser, lambda: Rituals.callFrom(
        'QtStateMachineQml', 'ritual_ZN22SignalTransitionParserC1Ev',
    ))

  @overload(THIS)
  def __init__(self, other: SignalTransitionParser) -> None:
    """
    Notes what was given, for Qt's
    'SignalTransitionParser::SignalTransitionParser(const
    SignalTransitionParser &other)', which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/signaltransitionparser.html#SignalTransitionParser

    Parameters
    ----------

    other : SignalTransitionParser
      Passed on as a value: Qt reads the C++ SignalTransitionParser, which
      stays Python's own.
    """
    #  SignalTransitionParser::SignalTransitionParser(const
    #      SignalTransitionParser &other)
    self._noteCreation(SignalTransitionParser, lambda: Rituals.callFrom(
        'QtStateMachineQml', 'ritual_ZN22SignalTransitionParserC1ERKS_',
        self._valueOf(other),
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
