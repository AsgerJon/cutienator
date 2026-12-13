"""
QAdoptSharedDataTag binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtCore/qshareddata.h, Qt 6.12.0. Changes made here are lost.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.dispatch import overload

from ..cute import CuteMixin, MetaCute
from ..occult import Rituals


class QAdoptSharedDataTag(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's QAdoptSharedDataTag: a plain Python object standing
  in front of one C++ QAdoptSharedDataTag.

  C++ hands a QAdoptSharedDataTag around as a copy, so every C++
  QAdoptSharedDataTag behind a cute one is Python's own: it is removed, by
  the ritual named in '__delete_ritual__', when the cute object goes.

  What exists
  -----------

  No function of Qt's QAdoptSharedDataTag yet. It can be made from Python, in
  2 ways; see '__init__'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QAdoptSharedDataTag::~QAdoptSharedDataTag()': the destructor:
    Python removes its C++ QAdoptSharedDataTag by it, and has no other use
    for it.

  What to expect
  --------------

  - The C++ QAdoptSharedDataTag is created by 'QAdoptSharedDataTag(...)' at
    once where it is handed a cute object, a list, a map or memory, which Qt
    reads as it is then, as C++ does; else at the first use.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a QAdoptSharedDataTag back gives a copy the ritual made
    for Python, in a new cute QAdoptSharedDataTag.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QAdoptSharedDataTag'

  #  Qt's '~QAdoptSharedDataTag()'. Naming it makes this a value class:
  #  Python owns every C++ QAdoptSharedDataTag behind a cute one, and removes
  #  it by this ritual.
  __delete_ritual__ = 'ritual_ZN19QAdoptSharedDataTagD1Ev'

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

  def __copy__(self) -> QAdoptSharedDataTag:
    """
    Gives a new QAdoptSharedDataTag made by Qt's copy constructor: a C++
    QAdoptSharedDataTag of its own, which Python owns, holding what this one
    holds.
    """
    return QAdoptSharedDataTag(self)

  def __deepcopy__(self, memo: dict) -> QAdoptSharedDataTag:
    """As '__copy__': C++ copies a QAdoptSharedDataTag whole."""
    return QAdoptSharedDataTag(self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload()
  def __init__(self) -> None:
    """
    Notes what was given, for Qt's
    'QAdoptSharedDataTag::QAdoptSharedDataTag()', which is called at the
    first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qadoptshareddatatag.html#QAdoptSharedDataTag
    """
    #  QAdoptSharedDataTag::QAdoptSharedDataTag()
    self._noteCreation(QAdoptSharedDataTag, lambda: Rituals.callFrom(
        'QtCore', 'ritual_ZN19QAdoptSharedDataTagC1Ev',
    ))

  @overload(THIS)
  def __init__(self, other: QAdoptSharedDataTag) -> None:
    """
    Calls Qt's 'QAdoptSharedDataTag::QAdoptSharedDataTag(const
    QAdoptSharedDataTag &other)' at once, as C++ does: Qt reads what it is
    handed as it is now.

    Qt's own words:
    https://doc.qt.io/qt-6/qadoptshareddatatag.html#QAdoptSharedDataTag

    Parameters
    ----------

    other : QAdoptSharedDataTag
      Passed on as a value: Qt reads the C++ QAdoptSharedDataTag, which stays
      Python's own.
    """
    #  QAdoptSharedDataTag::QAdoptSharedDataTag(const QAdoptSharedDataTag
    #      &other)
    self._noteCreation(QAdoptSharedDataTag, lambda: Rituals.callFrom(
        'QtCore', 'ritual_ZN19QAdoptSharedDataTagC1ERKS_',
        self._valueOf(other),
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
