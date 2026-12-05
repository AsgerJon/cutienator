"""
q23::detail::default_constructor_tag binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtCore/6.12.0/QtCore/private/qexpected_p.h, Qt 6.12.0. Changes made here
#  are lost.
#
#  Qt means q23::detail::default_constructor_tag to be private: it declares
#  the class in a header it calls private. cutienator does not care. Qt hands
#  objects of the class out all the same, and a class we are handed is a
#  class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.dispatch import overload

from ..cute import CuteMixin, MetaCute
from ..occult import Rituals


class default_constructor_tag(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's q23::detail::default_constructor_tag: a plain Python
  object standing in front of one C++ q23::detail::default_constructor_tag.

  C++ hands a q23::detail::default_constructor_tag around as a copy, so every
  C++ q23::detail::default_constructor_tag behind a cute one is Python's own:
  it is removed, by the ritual named in '__delete_ritual__', when the cute
  object goes.

  What exists
  -----------

  No function of Qt's q23::detail::default_constructor_tag yet. It can be
  made from Python, in 2 ways; see '__init__'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'q23::detail::default_constructor_tag::~default_constructor_tag()':
    the destructor: Python removes its C++
    q23::detail::default_constructor_tag by it, and has no other use for it.

  What to expect
  --------------

  - The C++ q23::detail::default_constructor_tag is created at the first use,
    not by 'q23::detail::default_constructor_tag(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a q23::detail::default_constructor_tag back gives a
    copy the ritual made for Python, in a new cute
    q23::detail::default_constructor_tag.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'q23::detail::default_constructor_tag'

  #  Qt's '~q23::detail::default_constructor_tag()'. Naming it makes this a
  #  value class: Python owns every C++ q23::detail::default_constructor_tag
  #  behind a cute one, and removes it by this ritual.
  __delete_ritual__ = 'ritual_ZN3q236detail23default_constructor_tagD1Ev'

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

  def __copy__(self) -> default_constructor_tag:
    """
    Gives a new q23::detail::default_constructor_tag made by Qt's copy
    constructor: a C++ q23::detail::default_constructor_tag of its own, which
    Python owns, holding what this one holds.
    """
    return default_constructor_tag(self)

  def __deepcopy__(self, memo: dict) -> default_constructor_tag:
    """As '__copy__': C++ copies a q23::detail::default_constructor_tag whole."""
    return default_constructor_tag(self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload()
  def __init__(self) -> None:
    """
    Notes what was given, for Qt's
    'q23::detail::default_constructor_tag::default_constructor_tag()', which
    is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/q23-detail-default_constructor_tag.html
    """
    #  q23::detail::default_constructor_tag::default_constructor_tag()
    self._noteCreation(default_constructor_tag, lambda: Rituals.callFrom(
        'QtCore', 'ritual_ZN3q236detail23default_constructor_tagC1Ev',
    ))

  @overload(THIS)
  def __init__(self, other: default_constructor_tag) -> None:
    """
    Notes what was given, for Qt's
    'q23::detail::default_constructor_tag::default_constructor_tag(const
    q23::detail::default_constructor_tag &other)', which is called at the
    first use.

    Qt's own words:
    https://doc.qt.io/qt-6/q23-detail-default_constructor_tag.html

    Parameters
    ----------

    other : default_constructor_tag
      Passed on as a value: Qt reads the C++
      q23::detail::default_constructor_tag, which stays Python's own.
    """
    #  q23::detail::default_constructor_tag::default_constructor_tag(const
    #      q23::detail::default_constructor_tag &other)
    self._noteCreation(default_constructor_tag, lambda: Rituals.callFrom(
        'QtCore', 'ritual_ZN3q236detail23default_constructor_tagC1ERKS1_',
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
