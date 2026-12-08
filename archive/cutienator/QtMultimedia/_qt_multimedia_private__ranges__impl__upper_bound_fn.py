"""
QtMultimediaPrivate::ranges::impl::upper_bound_fn binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtMultimedia/6.12.0/QtMultimedia/private/qmultimedia_ranges_p.h, Qt
#  6.12.0. Changes made here are lost.
#
#  Qt means QtMultimediaPrivate::ranges::impl::upper_bound_fn to be private:
#  it declares the class in a header it calls private. cutienator does not
#  care. Qt hands objects of the class out all the same, and a class we are
#  handed is a class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.dispatch import overload

from ..cute import CuteMixin, MetaCute
from ..occult import Rituals


class upper_bound_fn(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's QtMultimediaPrivate::ranges::impl::upper_bound_fn: a
  plain Python object standing in front of one C++
  QtMultimediaPrivate::ranges::impl::upper_bound_fn.

  C++ hands a QtMultimediaPrivate::ranges::impl::upper_bound_fn around as a
  copy, so every C++ QtMultimediaPrivate::ranges::impl::upper_bound_fn behind
  a cute one is Python's own: it is removed, by the ritual named in
  '__delete_ritual__', when the cute object goes.

  What exists
  -----------

  No function of Qt's QtMultimediaPrivate::ranges::impl::upper_bound_fn yet.
  It can be made from Python, in 2 ways; see '__init__'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's
    'QtMultimediaPrivate::ranges::impl::upper_bound_fn::~upper_bound_fn()':
    the destructor: Python removes its C++
    QtMultimediaPrivate::ranges::impl::upper_bound_fn by it, and has no other
    use for it.

  What has no ritual
  ------------------

  1 of the 4 functions Qt declares: 1 a template.

  What to expect
  --------------

  - The C++ QtMultimediaPrivate::ranges::impl::upper_bound_fn is created at
    the first use, not by
    'QtMultimediaPrivate::ranges::impl::upper_bound_fn(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a QtMultimediaPrivate::ranges::impl::upper_bound_fn
    back gives a copy the ritual made for Python, in a new cute
    QtMultimediaPrivate::ranges::impl::upper_bound_fn.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QtMultimediaPrivate::ranges::impl::upper_bound_fn'

  #  Qt's '~QtMultimediaPrivate::ranges::impl::upper_bound_fn()'. Naming it
  #  makes this a value class: Python owns every C++
  #  QtMultimediaPrivate::ranges::impl::upper_bound_fn behind a cute one, and
  #  removes it by this ritual.
  __delete_ritual__ = (
      'ritual_ZN19QtMultimediaPrivate6ranges4impl14upper_bound_fnD1Ev')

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

  def __copy__(self) -> upper_bound_fn:
    """
    Gives a new QtMultimediaPrivate::ranges::impl::upper_bound_fn made by
    Qt's copy constructor: a C++
    QtMultimediaPrivate::ranges::impl::upper_bound_fn of its own, which
    Python owns, holding what this one holds.
    """
    return upper_bound_fn(self)

  def __deepcopy__(self, memo: dict) -> upper_bound_fn:
    """As '__copy__': C++ copies a QtMultimediaPrivate::ranges::impl::upper_bound_fn whole."""
    return upper_bound_fn(self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload()
  def __init__(self) -> None:
    """
    Notes what was given, for Qt's
    'QtMultimediaPrivate::ranges::impl::upper_bound_fn::upper_bound_fn()',
    which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qtmultimediaprivate-ranges-impl-upper_bound_fn.html
    """
    #  QtMultimediaPrivate::ranges::impl::upper_bound_fn::upper_bound_fn()
    self._noteCreation(upper_bound_fn, lambda: Rituals.callFrom(
        'QtMultimedia',
        'ritual_ZN19QtMultimediaPrivate6ranges4impl14upper_bound_fnC1Ev',
    ))

  @overload(THIS)
  def __init__(self, other: upper_bound_fn) -> None:
    """
    Notes what was given, for Qt's
    'QtMultimediaPrivate::ranges::impl::upper_bound_fn::upper_bound_fn(const
    QtMultimediaPrivate::ranges::impl::upper_bound_fn &other)', which is
    called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qtmultimediaprivate-ranges-impl-upper_bound_fn.html

    Parameters
    ----------

    other : upper_bound_fn
      Passed on as a value: Qt reads the C++
      QtMultimediaPrivate::ranges::impl::upper_bound_fn, which stays Python's
      own.
    """
    #  QtMultimediaPrivate::ranges::impl::upper_bound_fn::upper_bound_fn(
    #      const QtMultimediaPrivate::ranges::impl::upper_bound_fn &other)
    self._noteCreation(upper_bound_fn, lambda: Rituals.callFrom(
        'QtMultimedia',
        'ritual_ZN19QtMultimediaPrivate6ranges4impl14upper_bound_fnC1ERKS2_',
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
