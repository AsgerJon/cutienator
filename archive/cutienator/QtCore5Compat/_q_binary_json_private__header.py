"""
QBinaryJsonPrivate::Header binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtCore5Compat/6.12.0/QtCore5Compat/private/qbinaryjson_p.h, Qt 6.12.0.
#  Changes made here are lost.
#
#  Qt means QBinaryJsonPrivate::Header to be private: it declares the class
#  in a header it calls private. cutienator does not care. Qt hands objects
#  of the class out all the same, and a class we are handed is a class we
#  have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.dispatch import overload

from ..cute import CuteMixin, MetaCute, WAIT
from ..occult import Rituals
from . import QBinaryJsonPrivate

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Optional


class Header(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's QBinaryJsonPrivate::Header: a plain Python object
  standing in front of one C++ QBinaryJsonPrivate::Header.

  C++ hands a QBinaryJsonPrivate::Header around as a copy, so every C++
  QBinaryJsonPrivate::Header behind a cute one is Python's own: it is
  removed, by the ritual named in '__delete_ritual__', when the cute object
  goes.

  What exists
  -----------

  Every function of Qt's QBinaryJsonPrivate::Header that has a ritual and
  that Python can call so far, 1 name in all: 'root'. It can be made from
  Python, in 2 ways; see '__init__'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'const Base *QBinaryJsonPrivate::Header::root() const': takes in
    Python what 'Base *QBinaryJsonPrivate::Header::root()' takes.
  - Qt's 'QBinaryJsonPrivate::Header::~Header()': the destructor: Python
    removes its C++ QBinaryJsonPrivate::Header by it, and has no other use
    for it.

  What to expect
  --------------

  - The C++ QBinaryJsonPrivate::Header is created at the first use, not by
    'QBinaryJsonPrivate::Header(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a QBinaryJsonPrivate::Header back gives a copy the
    ritual made for Python, in a new cute QBinaryJsonPrivate::Header.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QBinaryJsonPrivate::Header'

  #  Qt's '~QBinaryJsonPrivate::Header()'. Naming it makes this a value
  #  class: Python owns every C++ QBinaryJsonPrivate::Header behind a cute
  #  one, and removes it by this ritual.
  __delete_ritual__ = 'ritual_ZN18QBinaryJsonPrivate6HeaderD1Ev'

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

  def __copy__(self) -> Header:
    """
    Gives a new QBinaryJsonPrivate::Header made by Qt's copy constructor: a
    C++ QBinaryJsonPrivate::Header of its own, which Python owns, holding
    what this one holds.
    """
    return Header(self)

  def __deepcopy__(self, memo: dict) -> Header:
    """As '__copy__': C++ copies a QBinaryJsonPrivate::Header whole."""
    return Header(self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload()
  def __init__(self) -> None:
    """
    Notes what was given, for Qt's 'QBinaryJsonPrivate::Header::Header()',
    which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qbinaryjsonprivate-header.html#Header
    """
    #  QBinaryJsonPrivate::Header::Header()
    self._noteCreation(Header, lambda: Rituals.callFrom(
        'QtCore5Compat', 'ritual_ZN18QBinaryJsonPrivate6HeaderC1Ev',
    ))

  @overload(THIS)
  def __init__(self, other: Header) -> None:
    """
    Notes what was given, for Qt's 'QBinaryJsonPrivate::Header::Header(const
    QBinaryJsonPrivate::Header &other)', which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qbinaryjsonprivate-header.html#Header

    Parameters
    ----------

    other : Header
      Passed on as a value: Qt reads the C++ QBinaryJsonPrivate::Header,
      which stays Python's own.
    """
    #  QBinaryJsonPrivate::Header::Header(const QBinaryJsonPrivate::Header
    #      &other)
    self._noteCreation(Header, lambda: Rituals.callFrom(
        'QtCore5Compat', 'ritual_ZN18QBinaryJsonPrivate6HeaderC1ERKS0_',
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

  def root(self) -> Optional[QBinaryJsonPrivate.Base]:
    """
    Calls Qt's 'Base *QBinaryJsonPrivate::Header::root()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qbinaryjsonprivate-header.html#root

    Returns
    -------

    Optional[QBinaryJsonPrivate.Base]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  Base *QBinaryJsonPrivate::Header::root()
    address = self.uglySide.call(
        'ritual_ZN18QBinaryJsonPrivate6Header4rootEv',
    )
    return QBinaryJsonPrivate.Base._cuteAt(address)
