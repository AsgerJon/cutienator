"""
QmlIR::Alias binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtQml/6.12.0/QtQml/private/qqmlirbuilder_p.h, Qt 6.12.0. Changes made here
#  are lost.
#
#  Qt means QmlIR::Alias to be private: it declares the class in a header it
#  calls private. cutienator does not care. Qt hands objects of the class out
#  all the same, and a class we are handed is a class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.waitaminute import TypeException

from ..occult import Rituals
from . import QV4

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Optional

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class Alias(QV4.CompiledData.Alias):
  """
  The cute side of Qt's QmlIR::Alias: a plain Python object standing in front
  of one C++ QmlIR::Alias.

  It is built on the cute 'QV4::CompiledData::Alias', as Qt's QmlIR::Alias is
  built on Qt's QV4::CompiledData::Alias, and has everything that class has.

  C++ hands a QmlIR::Alias around as a copy, so every C++ QmlIR::Alias behind
  a cute one is Python's own: it is removed, by the ritual named in
  '__delete_ritual__', when the cute object goes.

  What exists
  -----------

  No function of Qt's QmlIR::Alias yet. It can be made from Python, in 2
  ways; see '__init__'. The data members of Qt's QmlIR::Alias that Python can
  read are attributes, 1 in all: 'next'; see the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QmlIR::Alias::~Alias()': the destructor: Python removes its C++
    QmlIR::Alias by it, and has no other use for it.

  What to expect
  --------------

  - The C++ QmlIR::Alias is created at the first use, not by
    'QmlIR::Alias(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a QmlIR::Alias back gives a copy the ritual made for
    Python, in a new cute QmlIR::Alias.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QmlIR::Alias'

  #  Qt's '~QmlIR::Alias()'. Naming it makes this a value class: Python owns
  #  every C++ QmlIR::Alias behind a cute one, and removes it by this ritual.
  __delete_ritual__ = 'ritual_ZN5QmlIR5AliasD1Ev'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QmlIR::Alias, each read and written by rituals
  #  of its own. A member that is a value of a class is read in place: what
  #  reading it gives stands for the member itself, so a change made through
  #  it changes this object, as in C++. One that cannot be changed has no
  #  function writing it, and writing it is refused.
  next = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @next.GET
  def _getNext(self) -> Optional[Alias]:
    """
    Reads Qt's data member 'QmlIR::Alias * QmlIR::Alias::next'.
    """
    #  reads the data member Alias * QmlIR::Alias::next
    address = self.uglySide.call('ritual_get_5QmlIR5Alias4next')
    return Alias._cuteAt(address)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @next.SET
  def _setNext(self, value: Alias) -> None:
    """
    Writes Qt's data member 'QmlIR::Alias * QmlIR::Alias::next'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (Alias, NoneType)):
      raise TypeException('next', value, Alias, NoneType)
    #  writes the data member Alias * QmlIR::Alias::next
    self.uglySide.call(
        'ritual_set_5QmlIR5Alias4next', self._addressOf(value),
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __copy__(self) -> Alias:
    """
    Gives a new QmlIR::Alias made by Qt's copy constructor: a C++
    QmlIR::Alias of its own, which Python owns, holding what this one holds.
    """
    return Alias(self)

  def __deepcopy__(self, memo: dict) -> Alias:
    """As '__copy__': C++ copies a QmlIR::Alias whole."""
    return Alias(self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload()
  def __init__(self) -> None:
    """
    Notes what was given, for Qt's 'QmlIR::Alias::Alias()', which is called
    at the first use.

    Qt's own words: https://doc.qt.io/qt-6/qmlir-alias.html#Alias
    """
    #  QmlIR::Alias::Alias()
    self._noteCreation(Alias, lambda: Rituals.callFrom(
        'QtQml', 'ritual_ZN5QmlIR5AliasC1Ev',
    ))

  @overload(THIS)
  def __init__(self, other: Alias) -> None:
    """
    Notes what was given, for Qt's 'QmlIR::Alias::Alias(const QmlIR::Alias
    &other)', which is called at the first use.

    Qt's own words: https://doc.qt.io/qt-6/qmlir-alias.html#Alias

    Parameters
    ----------

    other : Alias
      Passed on as a value: Qt reads the C++ QmlIR::Alias, which stays
      Python's own.
    """
    #  QmlIR::Alias::Alias(const QmlIR::Alias &other)
    self._noteCreation(Alias, lambda: Rituals.callFrom(
        'QtQml', 'ritual_ZN5QmlIR5AliasC1ERKS0_', self._valueOf(other),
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
