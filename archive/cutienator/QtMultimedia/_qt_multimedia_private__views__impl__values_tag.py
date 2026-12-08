"""
QtMultimediaPrivate::views::impl::values_tag binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtMultimedia/6.12.0/QtMultimedia/private/qmultimedia_ranges_p.h, Qt
#  6.12.0. Changes made here are lost.
#
#  Qt means QtMultimediaPrivate::views::impl::values_tag to be private: it
#  declares the class in a header it calls private. cutienator does not care.
#  Qt hands objects of the class out all the same, and a class we are handed
#  is a class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.dispatch import overload

from ..cute import CuteMixin, MetaCute
from ..occult import Rituals


class values_tag(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's QtMultimediaPrivate::views::impl::values_tag: a plain
  Python object standing in front of one C++
  QtMultimediaPrivate::views::impl::values_tag.

  C++ hands a QtMultimediaPrivate::views::impl::values_tag around as a copy,
  so every C++ QtMultimediaPrivate::views::impl::values_tag behind a cute one
  is Python's own: it is removed, by the ritual named in '__delete_ritual__',
  when the cute object goes.

  What exists
  -----------

  No function of Qt's QtMultimediaPrivate::views::impl::values_tag yet. It
  can be made from Python, in 2 ways; see '__init__'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QtMultimediaPrivate::views::impl::values_tag::~values_tag()': the
    destructor: Python removes its C++
    QtMultimediaPrivate::views::impl::values_tag by it, and has no other use
    for it.

  What to expect
  --------------

  - The C++ QtMultimediaPrivate::views::impl::values_tag is created at the
    first use, not by 'QtMultimediaPrivate::views::impl::values_tag(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a QtMultimediaPrivate::views::impl::values_tag back
    gives a copy the ritual made for Python, in a new cute
    QtMultimediaPrivate::views::impl::values_tag.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QtMultimediaPrivate::views::impl::values_tag'

  #  Qt's '~QtMultimediaPrivate::views::impl::values_tag()'. Naming it makes
  #  this a value class: Python owns every C++
  #  QtMultimediaPrivate::views::impl::values_tag behind a cute one, and
  #  removes it by this ritual.
  __delete_ritual__ = (
      'ritual_ZN19QtMultimediaPrivate5views4impl10values_tagD1Ev')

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

  def __copy__(self) -> values_tag:
    """
    Gives a new QtMultimediaPrivate::views::impl::values_tag made by Qt's
    copy constructor: a C++ QtMultimediaPrivate::views::impl::values_tag of
    its own, which Python owns, holding what this one holds.
    """
    return values_tag(self)

  def __deepcopy__(self, memo: dict) -> values_tag:
    """As '__copy__': C++ copies a QtMultimediaPrivate::views::impl::values_tag whole."""
    return values_tag(self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload()
  def __init__(self) -> None:
    """
    Notes what was given, for Qt's
    'QtMultimediaPrivate::views::impl::values_tag::values_tag()', which is
    called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qtmultimediaprivate-views-impl-values_tag.html
    """
    #  QtMultimediaPrivate::views::impl::values_tag::values_tag()
    self._noteCreation(values_tag, lambda: Rituals.callFrom(
        'QtMultimedia',
        'ritual_ZN19QtMultimediaPrivate5views4impl10values_tagC1Ev',
    ))

  @overload(THIS)
  def __init__(self, other: values_tag) -> None:
    """
    Notes what was given, for Qt's
    'QtMultimediaPrivate::views::impl::values_tag::values_tag(const
    QtMultimediaPrivate::views::impl::values_tag &other)', which is called at
    the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qtmultimediaprivate-views-impl-values_tag.html

    Parameters
    ----------

    other : values_tag
      Passed on as a value: Qt reads the C++
      QtMultimediaPrivate::views::impl::values_tag, which stays Python's own.
    """
    #  QtMultimediaPrivate::views::impl::values_tag::values_tag(const
    #      QtMultimediaPrivate::views::impl::values_tag &other)
    self._noteCreation(values_tag, lambda: Rituals.callFrom(
        'QtMultimedia',
        'ritual_ZN19QtMultimediaPrivate5views4impl10values_tagC1ERKS2_',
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
