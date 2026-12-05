"""
QmlIR::InlineComponent binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtQml/6.12.0/QtQml/private/qqmlirbuilder_p.h, Qt 6.12.0. Changes made here
#  are lost.
#
#  Qt means QmlIR::InlineComponent to be private: it declares the class in a
#  header it calls private. cutienator does not care. Qt hands objects of the
#  class out all the same, and a class we are handed is a class we have.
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


class InlineComponent(QV4.CompiledData.InlineComponent):
  """
  The cute side of Qt's QmlIR::InlineComponent: a plain Python object
  standing in front of one C++ QmlIR::InlineComponent.

  It is built on the cute 'QV4::CompiledData::InlineComponent', as Qt's
  QmlIR::InlineComponent is built on Qt's QV4::CompiledData::InlineComponent,
  and has everything that class has.

  C++ hands a QmlIR::InlineComponent around as a copy, so every C++
  QmlIR::InlineComponent behind a cute one is Python's own: it is removed, by
  the ritual named in '__delete_ritual__', when the cute object goes.

  What exists
  -----------

  No function of Qt's QmlIR::InlineComponent yet. It can be made from Python,
  in 2 ways; see '__init__'. The data members of Qt's QmlIR::InlineComponent
  that Python can read are attributes, 1 in all: 'next'; see the section
  'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QmlIR::InlineComponent::~InlineComponent()': the destructor: Python
    removes its C++ QmlIR::InlineComponent by it, and has no other use for
    it.

  What to expect
  --------------

  - The C++ QmlIR::InlineComponent is created at the first use, not by
    'QmlIR::InlineComponent(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a QmlIR::InlineComponent back gives a copy the ritual
    made for Python, in a new cute QmlIR::InlineComponent.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QmlIR::InlineComponent'

  #  Qt's '~QmlIR::InlineComponent()'. Naming it makes this a value class:
  #  Python owns every C++ QmlIR::InlineComponent behind a cute one, and
  #  removes it by this ritual.
  __delete_ritual__ = 'ritual_ZN5QmlIR15InlineComponentD1Ev'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QmlIR::InlineComponent, each read and written
  #  by rituals of its own. A member that is a value of a class is read in
  #  place: what reading it gives stands for the member itself, so a change
  #  made through it changes this object, as in C++. One that cannot be
  #  changed has no function writing it, and writing it is refused.
  next = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @next.GET
  def _getNext(self) -> Optional[InlineComponent]:
    """
    Reads Qt's data member 'QmlIR::InlineComponent *
    QmlIR::InlineComponent::next'.
    """
    #  reads the data member InlineComponent * QmlIR::InlineComponent::next
    address = self.uglySide.call('ritual_get_5QmlIR15InlineComponent4next')
    return InlineComponent._cuteAt(address)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @next.SET
  def _setNext(self, value: InlineComponent) -> None:
    """
    Writes Qt's data member 'QmlIR::InlineComponent *
    QmlIR::InlineComponent::next'. Anything but what the member holds is
    refused with 'TypeException'.
    """
    if not isinstance(value, (InlineComponent, NoneType)):
      raise TypeException('next', value, InlineComponent, NoneType)
    #  writes the data member InlineComponent * QmlIR::InlineComponent::next
    self.uglySide.call(
        'ritual_set_5QmlIR15InlineComponent4next', self._addressOf(value),
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __copy__(self) -> InlineComponent:
    """
    Gives a new QmlIR::InlineComponent made by Qt's copy constructor: a C++
    QmlIR::InlineComponent of its own, which Python owns, holding what this
    one holds.
    """
    return InlineComponent(self)

  def __deepcopy__(self, memo: dict) -> InlineComponent:
    """As '__copy__': C++ copies a QmlIR::InlineComponent whole."""
    return InlineComponent(self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload()
  def __init__(self) -> None:
    """
    Notes what was given, for Qt's
    'QmlIR::InlineComponent::InlineComponent()', which is called at the first
    use.

    Qt's own words:
    https://doc.qt.io/qt-6/qmlir-inlinecomponent.html#InlineComponent
    """
    #  QmlIR::InlineComponent::InlineComponent()
    self._noteCreation(InlineComponent, lambda: Rituals.callFrom(
        'QtQml', 'ritual_ZN5QmlIR15InlineComponentC1Ev',
    ))

  @overload(THIS)
  def __init__(self, other: InlineComponent) -> None:
    """
    Notes what was given, for Qt's
    'QmlIR::InlineComponent::InlineComponent(const QmlIR::InlineComponent
    &other)', which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qmlir-inlinecomponent.html#InlineComponent

    Parameters
    ----------

    other : InlineComponent
      Passed on as a value: Qt reads the C++ QmlIR::InlineComponent, which
      stays Python's own.
    """
    #  QmlIR::InlineComponent::InlineComponent(const QmlIR::InlineComponent
    #      &other)
    self._noteCreation(InlineComponent, lambda: Rituals.callFrom(
        'QtQml', 'ritual_ZN5QmlIR15InlineComponentC1ERKS0_',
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
