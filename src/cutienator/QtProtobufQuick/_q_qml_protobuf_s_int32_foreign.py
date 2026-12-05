"""
QQmlProtobufSInt32Foreign binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtProtobufQuick/6.12.0/QtProtobufQuick/private/qqmlprotobuftypes_p.h, Qt
#  6.12.0. Changes made here are lost.
#
#  Qt means QQmlProtobufSInt32Foreign to be private: it declares the class in
#  a header it calls private. cutienator does not care. Qt hands objects of
#  the class out all the same, and a class we are handed is a class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.dispatch import overload

from ..cute import CuteMixin, MetaCute
from ..occult import Rituals


class QQmlProtobufSInt32Foreign(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's QQmlProtobufSInt32Foreign: a plain Python object
  standing in front of one C++ QQmlProtobufSInt32Foreign.

  C++ hands a QQmlProtobufSInt32Foreign around as a copy, so every C++
  QQmlProtobufSInt32Foreign behind a cute one is Python's own: it is removed,
  by the ritual named in '__delete_ritual__', when the cute object goes.

  What exists
  -----------

  No function of Qt's QQmlProtobufSInt32Foreign yet. It can be made from
  Python, in 2 ways; see '__init__'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'void QQmlProtobufSInt32Foreign::qt_qmlMarker_foreign()': one of
    Qt's own inner workings.
  - Qt's 'QQmlProtobufSInt32Foreign::~QQmlProtobufSInt32Foreign()': the
    destructor: Python removes its C++ QQmlProtobufSInt32Foreign by it, and
    has no other use for it.

  What has no ritual
  ------------------

  3 of the 7 functions Qt declares: 3 not a gap.

  What to expect
  --------------

  - The C++ QQmlProtobufSInt32Foreign is created at the first use, not by
    'QQmlProtobufSInt32Foreign(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a QQmlProtobufSInt32Foreign back gives a copy the
    ritual made for Python, in a new cute QQmlProtobufSInt32Foreign.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QQmlProtobufSInt32Foreign'

  #  Qt's '~QQmlProtobufSInt32Foreign()'. Naming it makes this a value class:
  #  Python owns every C++ QQmlProtobufSInt32Foreign behind a cute one, and
  #  removes it by this ritual.
  __delete_ritual__ = 'ritual_ZN25QQmlProtobufSInt32ForeignD1Ev'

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

  def __copy__(self) -> QQmlProtobufSInt32Foreign:
    """
    Gives a new QQmlProtobufSInt32Foreign made by Qt's copy constructor: a
    C++ QQmlProtobufSInt32Foreign of its own, which Python owns, holding what
    this one holds.
    """
    return QQmlProtobufSInt32Foreign(self)

  def __deepcopy__(self, memo: dict) -> QQmlProtobufSInt32Foreign:
    """As '__copy__': C++ copies a QQmlProtobufSInt32Foreign whole."""
    return QQmlProtobufSInt32Foreign(self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload()
  def __init__(self) -> None:
    """
    Notes what was given, for Qt's
    'QQmlProtobufSInt32Foreign::QQmlProtobufSInt32Foreign()', which is called
    at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmlprotobufsint32foreign.html
    """
    #  QQmlProtobufSInt32Foreign::QQmlProtobufSInt32Foreign()
    self._noteCreation(QQmlProtobufSInt32Foreign, lambda: Rituals.callFrom(
        'QtProtobufQuick', 'ritual_ZN25QQmlProtobufSInt32ForeignC1Ev',
    ))

  @overload(THIS)
  def __init__(self, other: QQmlProtobufSInt32Foreign) -> None:
    """
    Notes what was given, for Qt's
    'QQmlProtobufSInt32Foreign::QQmlProtobufSInt32Foreign(const
    QQmlProtobufSInt32Foreign &other)', which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmlprotobufsint32foreign.html

    Parameters
    ----------

    other : QQmlProtobufSInt32Foreign
      Passed on as a value: Qt reads the C++ QQmlProtobufSInt32Foreign, which
      stays Python's own.
    """
    #  QQmlProtobufSInt32Foreign::QQmlProtobufSInt32Foreign(const
    #      QQmlProtobufSInt32Foreign &other)
    self._noteCreation(QQmlProtobufSInt32Foreign, lambda: Rituals.callFrom(
        'QtProtobufQuick', 'ritual_ZN25QQmlProtobufSInt32ForeignC1ERKS_',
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
