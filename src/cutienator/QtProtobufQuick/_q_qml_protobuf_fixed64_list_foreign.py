"""
QQmlProtobufFixed64ListForeign binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtProtobufQuick/6.12.0/QtProtobufQuick/private/qqmlprotobuftypes_p.h, Qt
#  6.12.0. Changes made here are lost.
#
#  Qt means QQmlProtobufFixed64ListForeign to be private: it declares the
#  class in a header it calls private. cutienator does not care. Qt hands
#  objects of the class out all the same, and a class we are handed is a
#  class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.dispatch import overload
from worktoy.keenum import Kee

from ..cute import CuteMixin, CuteNum, MetaCute
from ..occult import Rituals


class QQmlProtobufFixed64ListForeign(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's QQmlProtobufFixed64ListForeign: a plain Python object
  standing in front of one C++ QQmlProtobufFixed64ListForeign.

  C++ hands a QQmlProtobufFixed64ListForeign around as a copy, so every C++
  QQmlProtobufFixed64ListForeign behind a cute one is Python's own: it is
  removed, by the ritual named in '__delete_ritual__', when the cute object
  goes.

  What exists
  -----------

  No function of Qt's QQmlProtobufFixed64ListForeign yet. It can be made from
  Python, in 2 ways; see '__init__'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'void QQmlProtobufFixed64ListForeign::qt_qmlMarker_anonymous()': one
    of Qt's own inner workings.
  - Qt's 'void QQmlProtobufFixed64ListForeign::qt_qmlMarker_foreign()': one
    of Qt's own inner workings.
  - Qt's 'void QQmlProtobufFixed64ListForeign::qt_qmlMarker_sequence()': one
    of Qt's own inner workings.
  - Qt's 'QQmlProtobufFixed64ListForeign::~QQmlProtobufFixed64ListForeign()':
    the destructor: Python removes its C++ QQmlProtobufFixed64ListForeign by
    it, and has no other use for it.

  What has no ritual
  ------------------

  3 of the 9 functions Qt declares: 3 not a gap.

  What to expect
  --------------

  - The C++ QQmlProtobufFixed64ListForeign is created at the first use, not
    by 'QQmlProtobufFixed64ListForeign(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a QQmlProtobufFixed64ListForeign back gives a copy the
    ritual made for Python, in a new cute QQmlProtobufFixed64ListForeign.
  """

  #  The enums Qt writes inside QQmlProtobufFixed64ListForeign, each a class
  #  in here as in C++, and the names Qt has for the combinations of its
  #  flags enums.

  class QmlIsAnonymous(CuteNum, scoped=True):
    """
    The enum 'QQmlProtobufFixed64ListForeign::QmlIsAnonymous' of Qt, with the
    1 names Qt gives in it. C++ keeps these names inside the enum, so the
    class that holds the enum does not have them.
    """

    yes = Kee[int](1)

  class QmlIsSequence(CuteNum, scoped=True):
    """
    The enum 'QQmlProtobufFixed64ListForeign::QmlIsSequence' of Qt, with the
    1 names Qt gives in it. C++ keeps these names inside the enum, so the
    class that holds the enum does not have them.
    """

    yes = Kee[int](1)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QQmlProtobufFixed64ListForeign'

  #  Qt's '~QQmlProtobufFixed64ListForeign()'. Naming it makes this a value
  #  class: Python owns every C++ QQmlProtobufFixed64ListForeign behind a
  #  cute one, and removes it by this ritual.
  __delete_ritual__ = 'ritual_ZN30QQmlProtobufFixed64ListForeignD1Ev'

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

  def __copy__(self) -> QQmlProtobufFixed64ListForeign:
    """
    Gives a new QQmlProtobufFixed64ListForeign made by Qt's copy constructor:
    a C++ QQmlProtobufFixed64ListForeign of its own, which Python owns,
    holding what this one holds.
    """
    return QQmlProtobufFixed64ListForeign(self)

  def __deepcopy__(self, memo: dict) -> QQmlProtobufFixed64ListForeign:
    """As '__copy__': C++ copies a QQmlProtobufFixed64ListForeign whole."""
    return QQmlProtobufFixed64ListForeign(self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload()
  def __init__(self) -> None:
    """
    Notes what was given, for Qt's
    'QQmlProtobufFixed64ListForeign::QQmlProtobufFixed64ListForeign()', which
    is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmlprotobuffixed64listforeign.html
    """
    #  QQmlProtobufFixed64ListForeign::QQmlProtobufFixed64ListForeign()
    self._noteCreation(
        QQmlProtobufFixed64ListForeign, lambda: Rituals.callFrom(
            'QtProtobufQuick',
            'ritual_ZN30QQmlProtobufFixed64ListForeignC1Ev',
        ))

  @overload(THIS)
  def __init__(self, other: QQmlProtobufFixed64ListForeign) -> None:
    """
    Notes what was given, for Qt's
    'QQmlProtobufFixed64ListForeign::QQmlProtobufFixed64ListForeign(const
    QQmlProtobufFixed64ListForeign &other)', which is called at the first
    use.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmlprotobuffixed64listforeign.html

    Parameters
    ----------

    other : QQmlProtobufFixed64ListForeign
      Passed on as a value: Qt reads the C++ QQmlProtobufFixed64ListForeign,
      which stays Python's own.
    """
    #  QQmlProtobufFixed64ListForeign::QQmlProtobufFixed64ListForeign(const
    #      QQmlProtobufFixed64ListForeign &other)
    self._noteCreation(
        QQmlProtobufFixed64ListForeign, lambda: Rituals.callFrom(
            'QtProtobufQuick',
            'ritual_ZN30QQmlProtobufFixed64ListForeignC1ERKS_',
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
