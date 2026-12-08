"""
QV4::CompiledData::CodeOffsetToLineAndStatement binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtQml/6.12.0/QtQml/private/qv4compileddata_p.h, Qt 6.12.0. Changes made
#  here are lost.
#
#  Qt means QV4::CompiledData::CodeOffsetToLineAndStatement to be private: it
#  declares the class in a header it calls private. cutienator does not care.
#  Qt hands objects of the class out all the same, and a class we are handed
#  is a class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.dispatch import overload

from ..cute import CuteMixin, MetaCute
from ..occult import Rituals
from ..QtCore import QList


class CodeOffsetToLineAndStatement(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's QV4::CompiledData::CodeOffsetToLineAndStatement: a
  plain Python object standing in front of one C++
  QV4::CompiledData::CodeOffsetToLineAndStatement.

  C++ hands a QV4::CompiledData::CodeOffsetToLineAndStatement around as a
  copy, so every C++ QV4::CompiledData::CodeOffsetToLineAndStatement behind a
  cute one is Python's own: it is removed, by the ritual named in
  '__delete_ritual__', when the cute object goes.

  What exists
  -----------

  No function of Qt's QV4::CompiledData::CodeOffsetToLineAndStatement yet. It
  can be made from Python, in 2 ways; see '__init__'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QV4::CompiledData::CodeOffsetToLineAndStatement::
    ~CodeOffsetToLineAndStatement()': the destructor: Python removes its C++
    QV4::CompiledData::CodeOffsetToLineAndStatement by it, and has no other
    use for it.

  What to expect
  --------------

  - The C++ QV4::CompiledData::CodeOffsetToLineAndStatement is created at the
    first use, not by 'QV4::CompiledData::CodeOffsetToLineAndStatement(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a QV4::CompiledData::CodeOffsetToLineAndStatement back
    gives a copy the ritual made for Python, in a new cute
    QV4::CompiledData::CodeOffsetToLineAndStatement.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QV4::CompiledData::CodeOffsetToLineAndStatement'

  #  Qt's '~QV4::CompiledData::CodeOffsetToLineAndStatement()'. Naming it
  #  makes this a value class: Python owns every C++
  #  QV4::CompiledData::CodeOffsetToLineAndStatement behind a cute one, and
  #  removes it by this ritual.
  __delete_ritual__ = (
      'ritual_ZN3QV412CompiledData28CodeOffsetToLineAndStatementD1Ev')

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

  def __copy__(self) -> CodeOffsetToLineAndStatement:
    """
    Gives a new QV4::CompiledData::CodeOffsetToLineAndStatement made by Qt's
    copy constructor: a C++ QV4::CompiledData::CodeOffsetToLineAndStatement
    of its own, which Python owns, holding what this one holds.
    """
    return CodeOffsetToLineAndStatement(self)

  def __deepcopy__(self, memo: dict) -> CodeOffsetToLineAndStatement:
    """As '__copy__': C++ copies a QV4::CompiledData::CodeOffsetToLineAndStatement whole."""
    return CodeOffsetToLineAndStatement(self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload()
  def __init__(self) -> None:
    """
    Notes what was given, for Qt's
    'QV4::CompiledData::CodeOffsetToLineAndStatement::
    CodeOffsetToLineAndStatement()', which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qv4-compileddata-codeoffsettolineandstatement.html
    """
    #  QV4::CompiledData::CodeOffsetToLineAndStatement::
    #      CodeOffsetToLineAndStatement()
    self._noteCreation(
        CodeOffsetToLineAndStatement, lambda: Rituals.callFrom(
            'QtQml',
            'ritual_ZN3QV412CompiledData28CodeOffsetToLineAndStatementC1Ev',
        ))

  @overload(THIS)
  def __init__(self, other: CodeOffsetToLineAndStatement) -> None:
    """
    Notes what was given, for Qt's
    'QV4::CompiledData::CodeOffsetToLineAndStatement::
    CodeOffsetToLineAndStatement(const
    QV4::CompiledData::CodeOffsetToLineAndStatement &other)', which is called
    at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qv4-compileddata-codeoffsettolineandstatement.html

    Parameters
    ----------

    other : CodeOffsetToLineAndStatement
      Passed on as a value: Qt reads the C++
      QV4::CompiledData::CodeOffsetToLineAndStatement, which stays Python's
      own.
    """
    #  QV4::CompiledData::CodeOffsetToLineAndStatement::
    #      CodeOffsetToLineAndStatement(const
    #      QV4::CompiledData::CodeOffsetToLineAndStatement &other)
    self._noteCreation(
        CodeOffsetToLineAndStatement, lambda: Rituals.callFrom(
            'QtQml',
            'ritual_ZN3QV412CompiledData28CodeOffsetToLineAndStatementC1ERK'
            'S1_',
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


#  Qt's 'QList<QV4::CompiledData::CodeOffsetToLineAndStatement>': the list of
#  QV4::CompiledData::CodeOffsetToLineAndStatement, which
#  'QList[CodeOffsetToLineAndStatement]' gives. It is made here, so that
#  there is one as soon as there can be a
#  QV4::CompiledData::CodeOffsetToLineAndStatement.
QList.createSpecialization(
    CodeOffsetToLineAndStatement, 'value',
    make='ritual_list_make_QV4__CompiledData__CodeOffsetToLineAndStatement',
    add='ritual_list_add_QV4__CompiledData__CodeOffsetToLineAndStatement',
    size='ritual_list_size_QV4__CompiledData__CodeOffsetToLineAndStatement',
    at='ritual_list_at_QV4__CompiledData__CodeOffsetToLineAndStatement',
    drop='ritual_list_drop_QV4__CompiledData__CodeOffsetToLineAndStatement',
)
