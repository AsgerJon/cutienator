"""
QCss::Symbol binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtGui/6.12.0/QtGui/private/qcssparser_p.h, Qt 6.12.0. Changes made here
#  are lost.
#
#  Qt means QCss::Symbol to be private: it declares the class in a header it
#  calls private. cutienator does not care. Qt hands objects of the class out
#  all the same, and a class we are handed is a class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.waitaminute import TypeException

from ..cute import CuteMixin, MetaCute
from ..occult import Rituals
from ..QtCore import QList
from . import QCss


class Symbol(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's QCss::Symbol: a plain Python object standing in front
  of one C++ QCss::Symbol.

  C++ hands a QCss::Symbol around as a copy, so every C++ QCss::Symbol behind
  a cute one is Python's own: it is removed, by the ritual named in
  '__delete_ritual__', when the cute object goes.

  What exists
  -----------

  Every function of Qt's QCss::Symbol that has a ritual and that Python can
  call so far, 1 name in all: 'lexem'. It can be made from Python, in 2 ways;
  see '__init__'. The data members of Qt's QCss::Symbol that Python can read
  are attributes, 4 in all: 'token', 'text', 'start', 'len'; see the section
  'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QCss::Symbol::~Symbol()': the destructor: Python removes its C++
    QCss::Symbol by it, and has no other use for it.

  What to expect
  --------------

  - The C++ QCss::Symbol is created at the first use, not by
    'QCss::Symbol(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a QCss::Symbol back gives a copy the ritual made for
    Python, in a new cute QCss::Symbol.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QCss::Symbol'

  #  Qt's '~QCss::Symbol()'. Naming it makes this a value class: Python owns
  #  every C++ QCss::Symbol behind a cute one, and removes it by this ritual.
  __delete_ritual__ = 'ritual_ZN4QCss6SymbolD1Ev'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QCss::Symbol, each read and written by rituals
  #  of its own. A member that is a value of a class is read in place: what
  #  reading it gives stands for the member itself, so a change made through
  #  it changes this object, as in C++. One that cannot be changed has no
  #  function writing it, and writing it is refused.
  token = Field()
  text = Field()
  start = Field()
  len = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @token.GET
  def _getToken(self) -> QCss.TokenType:
    """
    Reads Qt's data member 'QCss::TokenType QCss::Symbol::token'.
    """
    #  reads the data member TokenType QCss::Symbol::token
    return QCss.TokenType(self.uglySide.call(
        'ritual_get_4QCss6Symbol5token',
    ))

  @text.GET
  def _getText(self) -> str:
    """
    Reads Qt's data member 'QString QCss::Symbol::text'.
    """
    #  reads the data member QString QCss::Symbol::text
    return self.uglySide.call('ritual_get_4QCss6Symbol4text')

  @start.GET
  def _getStart(self) -> int:
    """
    Reads Qt's data member 'int QCss::Symbol::start'.
    """
    #  reads the data member int QCss::Symbol::start
    return self.uglySide.call('ritual_get_4QCss6Symbol5start')

  @len.GET
  def _getLen(self) -> int:
    """
    Reads Qt's data member 'int QCss::Symbol::len'.
    """
    #  reads the data member int QCss::Symbol::len
    return self.uglySide.call('ritual_get_4QCss6Symbol3len')

  def lexem(self) -> str:
    """
    Calls Qt's 'QString QCss::Symbol::lexem() const'.

    Qt's own words: https://doc.qt.io/qt-6/qcss-symbol.html#lexem

    Returns
    -------

    str
      The text Qt gave back.
    """
    #  QString QCss::Symbol::lexem() const
    return self.uglySide.call('ritual_ZNK4QCss6Symbol5lexemEv')

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @token.SET
  def _setToken(self, value: QCss.TokenType) -> None:
    """
    Writes Qt's data member 'QCss::TokenType QCss::Symbol::token'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, QCss.TokenType):
      raise TypeException('token', value, QCss.TokenType)
    #  writes the data member TokenType QCss::Symbol::token
    self.uglySide.call('ritual_set_4QCss6Symbol5token', value.value)

  @text.SET
  def _setText(self, value: str) -> None:
    """
    Writes Qt's data member 'QString QCss::Symbol::text'. Anything but what
    the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, str):
      raise TypeException('text', value, str)
    #  writes the data member QString QCss::Symbol::text
    self.uglySide.call('ritual_set_4QCss6Symbol4text', value)

  @start.SET
  def _setStart(self, value: int) -> None:
    """
    Writes Qt's data member 'int QCss::Symbol::start'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('start', value, int)
    #  writes the data member int QCss::Symbol::start
    self.uglySide.call('ritual_set_4QCss6Symbol5start', value)

  @len.SET
  def _setLen(self, value: int) -> None:
    """
    Writes Qt's data member 'int QCss::Symbol::len'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('len', value, int)
    #  writes the data member int QCss::Symbol::len
    self.uglySide.call('ritual_set_4QCss6Symbol3len', value)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __copy__(self) -> Symbol:
    """
    Gives a new QCss::Symbol made by Qt's copy constructor: a C++
    QCss::Symbol of its own, which Python owns, holding what this one holds.
    """
    return Symbol(self)

  def __deepcopy__(self, memo: dict) -> Symbol:
    """As '__copy__': C++ copies a QCss::Symbol whole."""
    return Symbol(self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload()
  def __init__(self) -> None:
    """
    Notes what was given, for Qt's 'QCss::Symbol::Symbol()', which is called
    at the first use.

    Qt's own words: https://doc.qt.io/qt-6/qcss-symbol.html#Symbol
    """
    #  QCss::Symbol::Symbol()
    self._noteCreation(Symbol, lambda: Rituals.callFrom(
        'QtGui', 'ritual_ZN4QCss6SymbolC1Ev',
    ))

  @overload(THIS)
  def __init__(self, other: Symbol) -> None:
    """
    Notes what was given, for Qt's 'QCss::Symbol::Symbol(const QCss::Symbol
    &other)', which is called at the first use.

    Qt's own words: https://doc.qt.io/qt-6/qcss-symbol.html#Symbol

    Parameters
    ----------

    other : Symbol
      Passed on as a value: Qt reads the C++ QCss::Symbol, which stays
      Python's own.
    """
    #  QCss::Symbol::Symbol(const QCss::Symbol &other)
    self._noteCreation(Symbol, lambda: Rituals.callFrom(
        'QtGui', 'ritual_ZN4QCss6SymbolC1ERKS0_', self._valueOf(other),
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


#  Qt's 'QList<QCss::Symbol>': the list of QCss::Symbol, which
#  'QList[Symbol]' gives. It is made here, so that there is one as soon as
#  there can be a QCss::Symbol.
QList.createSpecialization(
    Symbol, 'value',
    make='ritual_list_make_QCss__Symbol',
    add='ritual_list_add_QCss__Symbol',
    size='ritual_list_size_QCss__Symbol',
    at='ritual_list_at_QCss__Symbol',
    drop='ritual_list_drop_QCss__Symbol',
)
