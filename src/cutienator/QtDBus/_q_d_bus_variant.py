"""
QDBusVariant binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtDBus/qdbusextratypes.h, Qt 6.12.0. Changes made here are lost, save
#  '__eq__', written by hand on 2026-12-17 and kept by hand; see
#  bin/dev_tooling/by_hand.txt.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.dispatch import overload

from ..cute import CuteMixin, MetaCute, WAIT
from ..occult import Rituals

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Any

  from ..QtCore import QVariant
else:
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  QVariant = WAIT['QVariant']


class QDBusVariant(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's QDBusVariant: a plain Python object standing in front
  of one C++ QDBusVariant.

  C++ hands a QDBusVariant around as a copy, so every C++ QDBusVariant behind
  a cute one is Python's own: it is removed, by the ritual named in
  '__delete_ritual__', when the cute object goes.

  What exists
  -----------

  Every function of Qt's QDBusVariant that has a ritual and that Python can
  call so far, 4 names in all: 'swap', 'setVariant', 'variant', '__eq__'. It
  can be made from Python, in 3 ways; see '__init__'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QDBusVariant::QDBusVariant(QVariant &&v)': takes a type Python has
    no way to hand over yet.
  - Qt's 'QDBusVariant::~QDBusVariant()': the destructor: Python removes its
    C++ QDBusVariant by it, and has no other use for it.

  What to expect
  --------------

  - The C++ QDBusVariant is created by 'QDBusVariant(...)' at once where it
    is handed a cute object, a list, a map or memory, which Qt reads as it is
    then, as C++ does; else at the first use.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a QDBusVariant back gives a copy the ritual made for
    Python, in a new cute QDBusVariant.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QDBusVariant'

  #  Qt's '~QDBusVariant()'. Naming it makes this a value class: Python owns
  #  every C++ QDBusVariant behind a cute one, and removes it by this ritual.
  __delete_ritual__ = 'ritual_ZN12QDBusVariantD1Ev'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def variant(self) -> QVariant:
    """
    Calls Qt's 'QVariant QDBusVariant::variant() const'.

    Qt's own words: https://doc.qt.io/qt-6/qdbusvariant.html#variant

    Returns
    -------

    QVariant
      A new cute QVariant around the copy Qt gave back. Python owns it.
    """
    #  QVariant QDBusVariant::variant() const
    address = self.uglySide.call('ritual_ZNK12QDBusVariant7variantEv')
    from ..QtCore import QVariant
    return QVariant._cuteOwning(address)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload(QVariant)
  def setVariant(self, variant: QVariant) -> None:
    """
    Calls Qt's 'void QDBusVariant::setVariant(const QVariant &variant)'.

    Qt's own words: https://doc.qt.io/qt-6/qdbusvariant.html#setVariant

    Parameters
    ----------

    variant : QVariant
      Passed on as a value: Qt reads the C++ QVariant, which stays Python's
      own.
    """
    #  void QDBusVariant::setVariant(const QVariant &variant)
    self.uglySide.call(
        'ritual_ZN12QDBusVariant10setVariantERK8QVariant',
        self._valueOf(variant),
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __copy__(self) -> QDBusVariant:
    """
    Gives a new QDBusVariant made by Qt's copy constructor: a C++
    QDBusVariant of its own, which Python owns, holding what this one holds.
    """
    return QDBusVariant(self)

  def __deepcopy__(self, memo: dict) -> QDBusVariant:
    """As '__copy__': C++ copies a QDBusVariant whole."""
    return QDBusVariant(self)

  def __eq__(self, other: object) -> Any:
    """
    Says whether two objects have equal values: Qt's 'bool operator==(const
    QDBusVariant &v1, const QDBusVariant &v2)'. NotImplemented for another
    class. Written by hand on 2026-12-17.
    """
    if not isinstance(other, QDBusVariant):
      return NotImplemented
    # bool operator==(const QDBusVariant &v1, const QDBusVariant &v2)
    return self.variant() == other.variant()

  __hash__ = None

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload()
  def __init__(self) -> None:
    """
    Notes what was given, for Qt's 'QDBusVariant::QDBusVariant()', which is
    called at the first use.

    Qt's own words: https://doc.qt.io/qt-6/qdbusvariant.html#QDBusVariant
    """
    #  QDBusVariant::QDBusVariant()
    self._noteCreation(QDBusVariant, lambda: Rituals.callFrom(
        'QtDBus', 'ritual_ZN12QDBusVariantC1Ev',
    ))

  @overload(QVariant)
  def __init__(self, variant: QVariant) -> None:
    """
    Calls Qt's 'QDBusVariant::QDBusVariant(const QVariant &variant)' at once,
    as C++ does: Qt reads what it is handed as it is now.

    Qt's own words: https://doc.qt.io/qt-6/qdbusvariant.html#QDBusVariant

    Parameters
    ----------

    variant : QVariant
      Passed on as a value: Qt reads the C++ QVariant, which stays Python's
      own.
    """
    #  QDBusVariant::QDBusVariant(const QVariant &variant)
    self._noteCreation(QDBusVariant, lambda: Rituals.callFrom(
        'QtDBus', 'ritual_ZN12QDBusVariantC1ERK8QVariant',
        self._valueOf(variant),
    ))
    self._getUglySide()

  @overload(THIS)
  def __init__(self, other: QDBusVariant) -> None:
    """
    Calls Qt's 'QDBusVariant::QDBusVariant(const QDBusVariant &other)' at
    once, as C++ does: Qt reads what it is handed as it is now.

    Qt's own words: https://doc.qt.io/qt-6/qdbusvariant.html#QDBusVariant

    Parameters
    ----------

    other : QDBusVariant
      Passed on as a value: Qt reads the C++ QDBusVariant, which stays
      Python's own.
    """
    #  QDBusVariant::QDBusVariant(const QDBusVariant &other)
    self._noteCreation(QDBusVariant, lambda: Rituals.callFrom(
        'QtDBus', 'ritual_ZN12QDBusVariantC1ERKS_', self._valueOf(other),
    ))
    self._getUglySide()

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

  @overload(THIS)
  def swap(self, other: QDBusVariant) -> None:
    """
    Calls Qt's 'void QDBusVariant::swap(QDBusVariant &other)'.

    Qt's own words: https://doc.qt.io/qt-6/qdbusvariant.html#swap

    Parameters
    ----------

    other : QDBusVariant
      Passed on as the address of its C++ object, which Qt reads and may
      change: the change is seen in the object.
    """
    #  void QDBusVariant::swap(QDBusVariant &other)
    self.uglySide.call(
        'ritual_ZN12QDBusVariant4swapERS_', self._addressOf(other),
    )
