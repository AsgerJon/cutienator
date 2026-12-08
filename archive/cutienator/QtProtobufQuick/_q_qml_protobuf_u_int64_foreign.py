"""
QQmlProtobufUInt64Foreign binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtProtobufQuick/6.12.0/QtProtobufQuick/private/qqmlprotobuftypes_p.h, Qt
#  6.12.0. Changes made here are lost.
#
#  Qt means QQmlProtobufUInt64Foreign to be private: it declares the class in
#  a header it calls private. cutienator does not care. Qt hands objects of
#  the class out all the same, and a class we are handed is a class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.dispatch import overload

from ..cute import CuteMixin, MetaCute
from ..occult import Rituals


class QQmlProtobufUInt64Foreign(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's QQmlProtobufUInt64Foreign: a plain Python object
  standing in front of one C++ QQmlProtobufUInt64Foreign.

  C++ hands a QQmlProtobufUInt64Foreign around as a copy, so every C++
  QQmlProtobufUInt64Foreign behind a cute one is Python's own: it is removed,
  by the ritual named in '__delete_ritual__', when the cute object goes.

  What exists
  -----------

  No function of Qt's QQmlProtobufUInt64Foreign yet. It can be made from
  Python, in 2 ways; see '__init__'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'void QQmlProtobufUInt64Foreign::qt_qmlMarker_foreign()': one of
    Qt's own inner workings.
  - Qt's 'QQmlProtobufUInt64Foreign::~QQmlProtobufUInt64Foreign()': the
    destructor: Python removes its C++ QQmlProtobufUInt64Foreign by it, and
    has no other use for it.

  What has no ritual
  ------------------

  3 of the 7 functions Qt declares: 3 not a gap.

  What to expect
  --------------

  - The C++ QQmlProtobufUInt64Foreign is created at the first use, not by
    'QQmlProtobufUInt64Foreign(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a QQmlProtobufUInt64Foreign back gives a copy the
    ritual made for Python, in a new cute QQmlProtobufUInt64Foreign.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QQmlProtobufUInt64Foreign'

  #  Qt's '~QQmlProtobufUInt64Foreign()'. Naming it makes this a value class:
  #  Python owns every C++ QQmlProtobufUInt64Foreign behind a cute one, and
  #  removes it by this ritual.
  __delete_ritual__ = 'ritual_ZN25QQmlProtobufUInt64ForeignD1Ev'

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

  def __copy__(self) -> QQmlProtobufUInt64Foreign:
    """
    Gives a new QQmlProtobufUInt64Foreign made by Qt's copy constructor: a
    C++ QQmlProtobufUInt64Foreign of its own, which Python owns, holding what
    this one holds.
    """
    return QQmlProtobufUInt64Foreign(self)

  def __deepcopy__(self, memo: dict) -> QQmlProtobufUInt64Foreign:
    """As '__copy__': C++ copies a QQmlProtobufUInt64Foreign whole."""
    return QQmlProtobufUInt64Foreign(self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload()
  def __init__(self) -> None:
    """
    Notes what was given, for Qt's
    'QQmlProtobufUInt64Foreign::QQmlProtobufUInt64Foreign()', which is called
    at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmlprotobufuint64foreign.html
    """
    #  QQmlProtobufUInt64Foreign::QQmlProtobufUInt64Foreign()
    self._noteCreation(QQmlProtobufUInt64Foreign, lambda: Rituals.callFrom(
        'QtProtobufQuick', 'ritual_ZN25QQmlProtobufUInt64ForeignC1Ev',
    ))

  @overload(THIS)
  def __init__(self, other: QQmlProtobufUInt64Foreign) -> None:
    """
    Notes what was given, for Qt's
    'QQmlProtobufUInt64Foreign::QQmlProtobufUInt64Foreign(const
    QQmlProtobufUInt64Foreign &other)', which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmlprotobufuint64foreign.html

    Parameters
    ----------

    other : QQmlProtobufUInt64Foreign
      Passed on as a value: Qt reads the C++ QQmlProtobufUInt64Foreign, which
      stays Python's own.
    """
    #  QQmlProtobufUInt64Foreign::QQmlProtobufUInt64Foreign(const
    #      QQmlProtobufUInt64Foreign &other)
    self._noteCreation(QQmlProtobufUInt64Foreign, lambda: Rituals.callFrom(
        'QtProtobufQuick', 'ritual_ZN25QQmlProtobufUInt64ForeignC1ERKS_',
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
