"""
QSSGFrustum binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtQuick3DUtils/6.12.0/QtQuick3DUtils/private/qssgfrustum_p.h, Qt 6.12.0.
#  Changes made here are lost.
#
#  Qt means QSSGFrustum to be private: it declares the class in a header it
#  calls private. cutienator does not care. Qt hands objects of the class out
#  all the same, and a class we are handed is a class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.dispatch import overload

from ..cute import CuteMixin, MetaCute, WAIT
from ..occult import Rituals

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from . import QSSGBounds3
else:
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  QSSGBounds3 = WAIT['QSSGBounds3']


class QSSGFrustum(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's QSSGFrustum: a plain Python object standing in front
  of one C++ QSSGFrustum.

  C++ hands a QSSGFrustum around as a copy, so every C++ QSSGFrustum behind a
  cute one is Python's own: it is removed, by the ritual named in
  '__delete_ritual__', when the cute object goes.

  What exists
  -----------

  Every function of Qt's QSSGFrustum that has a ritual and that Python can
  call so far, 1 name in all: 'contains'. It can be made from Python, in 2
  ways; see '__init__'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QSSGFrustum::~QSSGFrustum()': the destructor: Python removes its
    C++ QSSGFrustum by it, and has no other use for it.

  What to expect
  --------------

  - The C++ QSSGFrustum is created at the first use, not by
    'QSSGFrustum(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a QSSGFrustum back gives a copy the ritual made for
    Python, in a new cute QSSGFrustum.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QSSGFrustum'

  #  Qt's '~QSSGFrustum()'. Naming it makes this a value class: Python owns
  #  every C++ QSSGFrustum behind a cute one, and removes it by this ritual.
  __delete_ritual__ = 'ritual_ZN11QSSGFrustumD1Ev'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload(QSSGBounds3)
  def contains(self, box: QSSGBounds3) -> bool:
    """
    Calls Qt's 'bool QSSGFrustum::contains(const QSSGBounds3 &box) const'.

    Qt's own words: https://doc.qt.io/qt-6/qssgfrustum.html#contains

    Parameters
    ----------

    box : QSSGBounds3
      Passed on as a value: Qt reads the C++ QSSGBounds3, which stays
      Python's own.
    """
    #  bool QSSGFrustum::contains(const QSSGBounds3 &box) const
    return self.uglySide.call(
        'ritual_ZNK11QSSGFrustum8containsERK11QSSGBounds3',
        self._valueOf(box),
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __copy__(self) -> QSSGFrustum:
    """
    Gives a new QSSGFrustum made by Qt's copy constructor: a C++ QSSGFrustum
    of its own, which Python owns, holding what this one holds.
    """
    return QSSGFrustum(self)

  def __deepcopy__(self, memo: dict) -> QSSGFrustum:
    """As '__copy__': C++ copies a QSSGFrustum whole."""
    return QSSGFrustum(self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload()
  def __init__(self) -> None:
    """
    Notes what was given, for Qt's 'QSSGFrustum::QSSGFrustum()', which is
    called at the first use.

    Qt's own words: https://doc.qt.io/qt-6/qssgfrustum.html#QSSGFrustum
    """
    #  QSSGFrustum::QSSGFrustum()
    self._noteCreation(QSSGFrustum, lambda: Rituals.callFrom(
        'QtQuick3DUtils', 'ritual_ZN11QSSGFrustumC1Ev',
    ))

  @overload(THIS)
  def __init__(self, other: QSSGFrustum) -> None:
    """
    Notes what was given, for Qt's 'QSSGFrustum::QSSGFrustum(const
    QSSGFrustum &other)', which is called at the first use.

    Qt's own words: https://doc.qt.io/qt-6/qssgfrustum.html#QSSGFrustum

    Parameters
    ----------

    other : QSSGFrustum
      Passed on as a value: Qt reads the C++ QSSGFrustum, which stays
      Python's own.
    """
    #  QSSGFrustum::QSSGFrustum(const QSSGFrustum &other)
    self._noteCreation(QSSGFrustum, lambda: Rituals.callFrom(
        'QtQuick3DUtils', 'ritual_ZN11QSSGFrustumC1ERKS_',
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
