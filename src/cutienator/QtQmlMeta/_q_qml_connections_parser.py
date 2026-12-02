"""
QQmlConnectionsParser binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtQmlMeta/6.12.0/QtQmlMeta/private/qqmlconnections_p.h, Qt 6.12.0. Changes
#  made here are lost.
#
#  Qt means QQmlConnectionsParser to be private: it declares the class in a
#  header it calls private. cutienator does not care. Qt hands objects of the
#  class out all the same, and a class we are handed is a class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from ..QtQml import QQmlCustomParser

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Never


class QQmlConnectionsParser(QQmlCustomParser):
  """
  The cute side of Qt's QQmlConnectionsParser: a plain Python object standing
  in front of one C++ QQmlConnectionsParser.

  It is built on the cute 'QQmlCustomParser', as Qt's QQmlConnectionsParser
  is built on Qt's QQmlCustomParser, and has everything that class has.

  C++ hands a QQmlConnectionsParser around as a copy, so every C++
  QQmlConnectionsParser behind a cute one is Python's own: it is removed, by
  the ritual named in '__delete_ritual__', when the cute object goes.

  What exists
  -----------

  No function of Qt's QQmlConnectionsParser yet. None can be made from
  Python: one comes out of a function of another class that gives one back.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'void QQmlConnectionsParser::verifyBindings(const
    QQmlRefPointer<QV4::CompiledData::CompilationUnit> &compilationUnit,
    const QList<const QV4::CompiledData::Binding *> &props)': names
    'QQmlRefPointer<QV4::CompiledData::CompilationUnit>', which has no cute
    class yet.
  - Qt's 'void QQmlConnectionsParser::applyBindings(QObject *object, const
    QQmlRefPointer<QV4::ExecutableCompilationUnit> &compilationUnit, const
    QList<const QV4::CompiledData::Binding *> &bindings)': names
    'QQmlRefPointer<QV4::ExecutableCompilationUnit>', which has no cute class
    yet.
  - Qt's 'QQmlConnectionsParser::~QQmlConnectionsParser()': the destructor:
    Python removes its C++ QQmlConnectionsParser by it, and has no other use
    for it.

  What has no ritual
  ------------------

  2 of the 5 functions Qt declares: 2 leans on 'QQmlConnectionsParser.

  What to expect
  --------------

  - The C++ QQmlConnectionsParser is created at the first use, not by
    'QQmlConnectionsParser(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a QQmlConnectionsParser back gives a copy the ritual
    made for Python, in a new cute QQmlConnectionsParser.
  - Each name of Qt's QQmlConnectionsParser that has no cute function yet,
    '__init__', holds a function that raises 'NotImplementedError', and its
    docstring says why.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QQmlConnectionsParser'

  #  A C++ QQmlConnectionsParser Python makes is of a C++ class of ours, in
  #  which Python can take functions over. This ritual hands one over; see
  #  'CuteMixin._takeOver'.
  __take_ritual__ = 'ritual_take_QQmlConnectionsParser'

  #  Qt's '~QQmlConnectionsParser()'. Naming it makes this a value class:
  #  Python owns every C++ QQmlConnectionsParser behind a cute one, and
  #  removes it by this ritual.
  __delete_ritual__ = 'ritual_ZN21QQmlConnectionsParserD1Ev'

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

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @staticmethod
  def __init__(*__, **_) -> Never:
    """
    - Qt's 'QQmlConnectionsParser::QQmlConnectionsParser()': leans on
      'QQmlConnectionsParser::applyBindings(QObject*,
      QQmlRefPointer<QV4::ExecutableCompilationUnit> const&,
      QList<QV4::CompiledData::Binding const*> const&)', which Qt's source
      does not mark for use from outside Qt and has no code for that could be
      taken.
    - Qt's 'QQmlConnectionsParser::QQmlConnectionsParser(const
      QQmlConnectionsParser &other)': leans on
      'QQmlConnectionsParser::applyBindings(QObject*,
      QQmlRefPointer<QV4::ExecutableCompilationUnit> const&,
      QList<QV4::CompiledData::Binding const*> const&)', which Qt's source
      does not mark for use from outside Qt and has no code for that could be
      taken.
    """
    raise NotImplementedError(
        "'QQmlConnectionsParser.__init__' has no cute function yet. Qt's "
        "'QQmlConnectionsParser::QQmlConnectionsParser()': leans on "
        "'QQmlConnectionsParser::applyBindings(QObject*, "
        "QQmlRefPointer<QV4::ExecutableCompilationUnit> const&, "
        "QList<QV4::CompiledData::Binding const*> const&)', which Qt's "
        "source does not mark for use from outside Qt and has no code for "
        "that could be taken. Qt's "
        "'QQmlConnectionsParser::QQmlConnectionsParser(const "
        "QQmlConnectionsParser &other)': leans on "
        "'QQmlConnectionsParser::applyBindings(QObject*, "
        "QQmlRefPointer<QV4::ExecutableCompilationUnit> const&, "
        "QList<QV4::CompiledData::Binding const*> const&)', which Qt's "
        "source does not mark for use from outside Qt and has no code for "
        "that could be taken.")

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
