"""
QQmlProtobufSFixed64ListForeign binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtProtobufQuick/6.12.0/QtProtobufQuick/private/qqmlprotobuftypes_p.h, Qt
#  6.12.0. Changes made here are lost.
#
#  Qt means QQmlProtobufSFixed64ListForeign to be private: it declares the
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


class QQmlProtobufSFixed64ListForeign(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's QQmlProtobufSFixed64ListForeign: a plain Python
  object standing in front of one C++ QQmlProtobufSFixed64ListForeign.

  C++ hands a QQmlProtobufSFixed64ListForeign around as a copy, so every C++
  QQmlProtobufSFixed64ListForeign behind a cute one is Python's own: it is
  removed, by the ritual named in '__delete_ritual__', when the cute object
  goes.

  What exists
  -----------

  No function of Qt's QQmlProtobufSFixed64ListForeign yet. It can be made
  from Python, in 2 ways; see '__init__'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'void QQmlProtobufSFixed64ListForeign::qt_qmlMarker_anonymous()':
    one of Qt's own inner workings.
  - Qt's 'void QQmlProtobufSFixed64ListForeign::qt_qmlMarker_foreign()': one
    of Qt's own inner workings.
  - Qt's 'void QQmlProtobufSFixed64ListForeign::qt_qmlMarker_sequence()': one
    of Qt's own inner workings.
  - Qt's
    'QQmlProtobufSFixed64ListForeign::~QQmlProtobufSFixed64ListForeign()':
    the destructor: Python removes its C++ QQmlProtobufSFixed64ListForeign by
    it, and has no other use for it.

  What has no ritual
  ------------------

  3 of the 9 functions Qt declares: 3 not a gap.

  What to expect
  --------------

  - The C++ QQmlProtobufSFixed64ListForeign is created at the first use, not
    by 'QQmlProtobufSFixed64ListForeign(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a QQmlProtobufSFixed64ListForeign back gives a copy the
    ritual made for Python, in a new cute QQmlProtobufSFixed64ListForeign.
  """

  #  The enums Qt writes inside QQmlProtobufSFixed64ListForeign, each a class
  #  in here as in C++, and the names Qt has for the combinations of its
  #  flags enums.

  class QmlIsAnonymous(CuteNum, scoped=True):
    """
    The enum 'QQmlProtobufSFixed64ListForeign::QmlIsAnonymous' of Qt, with
    the 1 names Qt gives in it. C++ keeps these names inside the enum, so the
    class that holds the enum does not have them.
    """

    yes = Kee[int](1)

  class QmlIsSequence(CuteNum, scoped=True):
    """
    The enum 'QQmlProtobufSFixed64ListForeign::QmlIsSequence' of Qt, with the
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
  __qt_class__ = 'QQmlProtobufSFixed64ListForeign'

  #  Qt's '~QQmlProtobufSFixed64ListForeign()'. Naming it makes this a value
  #  class: Python owns every C++ QQmlProtobufSFixed64ListForeign behind a
  #  cute one, and removes it by this ritual.
  __delete_ritual__ = 'ritual_ZN31QQmlProtobufSFixed64ListForeignD1Ev'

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

  def __copy__(self) -> QQmlProtobufSFixed64ListForeign:
    """
    Gives a new QQmlProtobufSFixed64ListForeign made by Qt's copy
    constructor: a C++ QQmlProtobufSFixed64ListForeign of its own, which
    Python owns, holding what this one holds.
    """
    return QQmlProtobufSFixed64ListForeign(self)

  def __deepcopy__(self, memo: dict) -> QQmlProtobufSFixed64ListForeign:
    """As '__copy__': C++ copies a QQmlProtobufSFixed64ListForeign whole."""
    return QQmlProtobufSFixed64ListForeign(self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload()
  def __init__(self) -> None:
    """
    Notes what was given, for Qt's
    'QQmlProtobufSFixed64ListForeign::QQmlProtobufSFixed64ListForeign()',
    which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmlprotobufsfixed64listforeign.html
    """
    #  QQmlProtobufSFixed64ListForeign::QQmlProtobufSFixed64ListForeign()
    self._noteCreation(
        QQmlProtobufSFixed64ListForeign, lambda: Rituals.callFrom(
            'QtProtobufQuick',
            'ritual_ZN31QQmlProtobufSFixed64ListForeignC1Ev',
        ))

  @overload(THIS)
  def __init__(self, other: QQmlProtobufSFixed64ListForeign) -> None:
    """
    Notes what was given, for Qt's
    'QQmlProtobufSFixed64ListForeign::QQmlProtobufSFixed64ListForeign(const
    QQmlProtobufSFixed64ListForeign &other)', which is called at the first
    use.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmlprotobufsfixed64listforeign.html

    Parameters
    ----------

    other : QQmlProtobufSFixed64ListForeign
      Passed on as a value: Qt reads the C++ QQmlProtobufSFixed64ListForeign,
      which stays Python's own.
    """
    #  QQmlProtobufSFixed64ListForeign::QQmlProtobufSFixed64ListForeign(const
    #      QQmlProtobufSFixed64ListForeign &other)
    self._noteCreation(
        QQmlProtobufSFixed64ListForeign, lambda: Rituals.callFrom(
            'QtProtobufQuick',
            'ritual_ZN31QQmlProtobufSFixed64ListForeignC1ERKS_',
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
