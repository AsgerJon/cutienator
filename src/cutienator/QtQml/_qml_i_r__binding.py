"""
QmlIR::Binding binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtQml/6.12.0/QtQml/private/qqmlirbuilder_p.h, Qt 6.12.0. Changes made here
#  are lost.
#
#  Qt means QmlIR::Binding to be private: it declares the class in a header
#  it calls private. cutienator does not care. Qt hands objects of the class
#  out all the same, and a class we are handed is a class we have.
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


class Binding(QV4.CompiledData.Binding):
  """
  The cute side of Qt's QmlIR::Binding: a plain Python object standing in
  front of one C++ QmlIR::Binding.

  It is built on the cute 'QV4::CompiledData::Binding', as Qt's
  QmlIR::Binding is built on Qt's QV4::CompiledData::Binding, and has
  everything that class has.

  C++ hands a QmlIR::Binding around as a copy, so every C++ QmlIR::Binding
  behind a cute one is Python's own: it is removed, by the ritual named in
  '__delete_ritual__', when the cute object goes.

  What exists
  -----------

  No function of Qt's QmlIR::Binding yet. It can be made from Python, in 2
  ways; see '__init__'. The data members of Qt's QmlIR::Binding that Python
  can read are attributes, 2 in all: 'offset', 'next'; see the section
  'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QmlIR::Binding::~Binding()': the destructor: Python removes its C++
    QmlIR::Binding by it, and has no other use for it.

  What to expect
  --------------

  - The C++ QmlIR::Binding is created at the first use, not by
    'QmlIR::Binding(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a QmlIR::Binding back gives a copy the ritual made for
    Python, in a new cute QmlIR::Binding.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QmlIR::Binding'

  #  Qt's '~QmlIR::Binding()'. Naming it makes this a value class: Python
  #  owns every C++ QmlIR::Binding behind a cute one, and removes it by this
  #  ritual.
  __delete_ritual__ = 'ritual_ZN5QmlIR7BindingD1Ev'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QmlIR::Binding, each read and written by
  #  rituals of its own. A member that is a value of a class is read in
  #  place: what reading it gives stands for the member itself, so a change
  #  made through it changes this object, as in C++. One that cannot be
  #  changed has no function writing it, and writing it is refused.
  offset = Field()
  next = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @offset.GET
  def _getOffset(self) -> int:
    """
    Reads Qt's data member 'quint32 QmlIR::Binding::offset'.
    """
    #  reads the data member quint32 QmlIR::Binding::offset
    return self.uglySide.call('ritual_get_5QmlIR7Binding6offset')

  @next.GET
  def _getNext(self) -> Optional[Binding]:
    """
    Reads Qt's data member 'QmlIR::Binding * QmlIR::Binding::next'.
    """
    #  reads the data member Binding * QmlIR::Binding::next
    address = self.uglySide.call('ritual_get_5QmlIR7Binding4next')
    return Binding._cuteAt(address)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @offset.SET
  def _setOffset(self, value: int) -> None:
    """
    Writes Qt's data member 'quint32 QmlIR::Binding::offset'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('offset', value, int)
    #  writes the data member quint32 QmlIR::Binding::offset
    self.uglySide.call('ritual_set_5QmlIR7Binding6offset', value)

  @next.SET
  def _setNext(self, value: Binding) -> None:
    """
    Writes Qt's data member 'QmlIR::Binding * QmlIR::Binding::next'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (Binding, NoneType)):
      raise TypeException('next', value, Binding, NoneType)
    #  writes the data member Binding * QmlIR::Binding::next
    self.uglySide.call(
        'ritual_set_5QmlIR7Binding4next', self._addressOf(value),
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __copy__(self) -> Binding:
    """
    Gives a new QmlIR::Binding made by Qt's copy constructor: a C++
    QmlIR::Binding of its own, which Python owns, holding what this one
    holds.
    """
    return Binding(self)

  def __deepcopy__(self, memo: dict) -> Binding:
    """As '__copy__': C++ copies a QmlIR::Binding whole."""
    return Binding(self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload()
  def __init__(self) -> None:
    """
    Notes what was given, for Qt's 'QmlIR::Binding::Binding()', which is
    called at the first use.

    Qt's own words: https://doc.qt.io/qt-6/qmlir-binding.html#Binding
    """
    #  QmlIR::Binding::Binding()
    self._noteCreation(Binding, lambda: Rituals.callFrom(
        'QtQml', 'ritual_ZN5QmlIR7BindingC1Ev',
    ))

  @overload(THIS)
  def __init__(self, other: Binding) -> None:
    """
    Notes what was given, for Qt's 'QmlIR::Binding::Binding(const
    QmlIR::Binding &other)', which is called at the first use.

    Qt's own words: https://doc.qt.io/qt-6/qmlir-binding.html#Binding

    Parameters
    ----------

    other : Binding
      Passed on as a value: Qt reads the C++ QmlIR::Binding, which stays
      Python's own.
    """
    #  QmlIR::Binding::Binding(const QmlIR::Binding &other)
    self._noteCreation(Binding, lambda: Rituals.callFrom(
        'QtQml', 'ritual_ZN5QmlIR7BindingC1ERKS0_', self._valueOf(other),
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
