"""
QQmlProtobufUInt32Foreign binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtProtobufQuick/6.12.0/QtProtobufQuick/private/qqmlprotobuftypes_p.h, Qt
#  6.12.0. Changes made here are lost.
#
#  Qt means QQmlProtobufUInt32Foreign to be private: it declares the class in
#  a header it calls private. cutienator does not care. Qt hands objects of
#  the class out all the same, and a class we are handed is a class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.dispatch import overload

from ..cute import CuteMixin, MetaCute
from ..occult import Rituals


class QQmlProtobufUInt32Foreign(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's QQmlProtobufUInt32Foreign: a plain Python object
  standing in front of one C++ QQmlProtobufUInt32Foreign.

  C++ hands a QQmlProtobufUInt32Foreign around as a copy, so every C++
  QQmlProtobufUInt32Foreign behind a cute one is Python's own: it is removed,
  by the ritual named in '__delete_ritual__', when the cute object goes.

  What exists
  -----------

  No function of Qt's QQmlProtobufUInt32Foreign yet. It can be made from
  Python, in 2 ways; see '__init__'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'void QQmlProtobufUInt32Foreign::qt_qmlMarker_foreign()': one of
    Qt's own inner workings.
  - Qt's 'QQmlProtobufUInt32Foreign::~QQmlProtobufUInt32Foreign()': the
    destructor: Python removes its C++ QQmlProtobufUInt32Foreign by it, and
    has no other use for it.

  What has no ritual
  ------------------

  3 of the 7 functions Qt declares: 3 not a gap.

  What to expect
  --------------

  - The C++ QQmlProtobufUInt32Foreign is created at the first use, not by
    'QQmlProtobufUInt32Foreign(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a QQmlProtobufUInt32Foreign back gives a copy the
    ritual made for Python, in a new cute QQmlProtobufUInt32Foreign.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QQmlProtobufUInt32Foreign'

  #  Qt's '~QQmlProtobufUInt32Foreign()'. Naming it makes this a value class:
  #  Python owns every C++ QQmlProtobufUInt32Foreign behind a cute one, and
  #  removes it by this ritual.
  __delete_ritual__ = 'ritual_ZN25QQmlProtobufUInt32ForeignD1Ev'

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

  def __copy__(self) -> QQmlProtobufUInt32Foreign:
    """
    Gives a new QQmlProtobufUInt32Foreign made by Qt's copy constructor: a
    C++ QQmlProtobufUInt32Foreign of its own, which Python owns, holding what
    this one holds.
    """
    return QQmlProtobufUInt32Foreign(self)

  def __deepcopy__(self, memo: dict) -> QQmlProtobufUInt32Foreign:
    """As '__copy__': C++ copies a QQmlProtobufUInt32Foreign whole."""
    return QQmlProtobufUInt32Foreign(self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload()
  def __init__(self) -> None:
    """
    Notes what was given, for Qt's
    'QQmlProtobufUInt32Foreign::QQmlProtobufUInt32Foreign()', which is called
    at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmlprotobufuint32foreign.html
    """
    #  QQmlProtobufUInt32Foreign::QQmlProtobufUInt32Foreign()
    self._noteCreation(QQmlProtobufUInt32Foreign, lambda: Rituals.callFrom(
        'QtProtobufQuick', 'ritual_ZN25QQmlProtobufUInt32ForeignC1Ev',
    ))

  @overload(THIS)
  def __init__(self, other: QQmlProtobufUInt32Foreign) -> None:
    """
    Notes what was given, for Qt's
    'QQmlProtobufUInt32Foreign::QQmlProtobufUInt32Foreign(const
    QQmlProtobufUInt32Foreign &other)', which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmlprotobufuint32foreign.html

    Parameters
    ----------

    other : QQmlProtobufUInt32Foreign
      Passed on as a value: Qt reads the C++ QQmlProtobufUInt32Foreign, which
      stays Python's own.
    """
    #  QQmlProtobufUInt32Foreign::QQmlProtobufUInt32Foreign(const
    #      QQmlProtobufUInt32Foreign &other)
    self._noteCreation(QQmlProtobufUInt32Foreign, lambda: Rituals.callFrom(
        'QtProtobufQuick', 'ritual_ZN25QQmlProtobufUInt32ForeignC1ERKS_',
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
