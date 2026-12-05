"""
QQmlProtobufBoolListForeign binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtProtobufQuick/6.12.0/QtProtobufQuick/private/qqmlprotobuftypes_p.h, Qt
#  6.12.0. Changes made here are lost.
#
#  Qt means QQmlProtobufBoolListForeign to be private: it declares the class
#  in a header it calls private. cutienator does not care. Qt hands objects
#  of the class out all the same, and a class we are handed is a class we
#  have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.dispatch import overload
from worktoy.keenum import Kee

from ..cute import CuteMixin, CuteNum, MetaCute
from ..occult import Rituals


class QQmlProtobufBoolListForeign(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's QQmlProtobufBoolListForeign: a plain Python object
  standing in front of one C++ QQmlProtobufBoolListForeign.

  C++ hands a QQmlProtobufBoolListForeign around as a copy, so every C++
  QQmlProtobufBoolListForeign behind a cute one is Python's own: it is
  removed, by the ritual named in '__delete_ritual__', when the cute object
  goes.

  What exists
  -----------

  No function of Qt's QQmlProtobufBoolListForeign yet. It can be made from
  Python, in 2 ways; see '__init__'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'void QQmlProtobufBoolListForeign::qt_qmlMarker_anonymous()': one of
    Qt's own inner workings.
  - Qt's 'void QQmlProtobufBoolListForeign::qt_qmlMarker_foreign()': one of
    Qt's own inner workings.
  - Qt's 'void QQmlProtobufBoolListForeign::qt_qmlMarker_sequence()': one of
    Qt's own inner workings.
  - Qt's 'QQmlProtobufBoolListForeign::~QQmlProtobufBoolListForeign()': the
    destructor: Python removes its C++ QQmlProtobufBoolListForeign by it, and
    has no other use for it.

  What has no ritual
  ------------------

  3 of the 9 functions Qt declares: 3 not a gap.

  What to expect
  --------------

  - The C++ QQmlProtobufBoolListForeign is created at the first use, not by
    'QQmlProtobufBoolListForeign(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a QQmlProtobufBoolListForeign back gives a copy the
    ritual made for Python, in a new cute QQmlProtobufBoolListForeign.
  """

  #  The enums Qt writes inside QQmlProtobufBoolListForeign, each a class in
  #  here as in C++, and the names Qt has for the combinations of its flags
  #  enums.

  class QmlIsAnonymous(CuteNum, scoped=True):
    """
    The enum 'QQmlProtobufBoolListForeign::QmlIsAnonymous' of Qt, with the 1
    names Qt gives in it. C++ keeps these names inside the enum, so the class
    that holds the enum does not have them.
    """

    yes = Kee[int](1)

  class QmlIsSequence(CuteNum, scoped=True):
    """
    The enum 'QQmlProtobufBoolListForeign::QmlIsSequence' of Qt, with the 1
    names Qt gives in it. C++ keeps these names inside the enum, so the class
    that holds the enum does not have them.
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
  __qt_class__ = 'QQmlProtobufBoolListForeign'

  #  Qt's '~QQmlProtobufBoolListForeign()'. Naming it makes this a value
  #  class: Python owns every C++ QQmlProtobufBoolListForeign behind a cute
  #  one, and removes it by this ritual.
  __delete_ritual__ = 'ritual_ZN27QQmlProtobufBoolListForeignD1Ev'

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

  def __copy__(self) -> QQmlProtobufBoolListForeign:
    """
    Gives a new QQmlProtobufBoolListForeign made by Qt's copy constructor: a
    C++ QQmlProtobufBoolListForeign of its own, which Python owns, holding
    what this one holds.
    """
    return QQmlProtobufBoolListForeign(self)

  def __deepcopy__(self, memo: dict) -> QQmlProtobufBoolListForeign:
    """As '__copy__': C++ copies a QQmlProtobufBoolListForeign whole."""
    return QQmlProtobufBoolListForeign(self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload()
  def __init__(self) -> None:
    """
    Notes what was given, for Qt's
    'QQmlProtobufBoolListForeign::QQmlProtobufBoolListForeign()', which is
    called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmlprotobufboollistforeign.html
    """
    #  QQmlProtobufBoolListForeign::QQmlProtobufBoolListForeign()
    self._noteCreation(QQmlProtobufBoolListForeign, lambda: Rituals.callFrom(
        'QtProtobufQuick', 'ritual_ZN27QQmlProtobufBoolListForeignC1Ev',
    ))

  @overload(THIS)
  def __init__(self, other: QQmlProtobufBoolListForeign) -> None:
    """
    Notes what was given, for Qt's
    'QQmlProtobufBoolListForeign::QQmlProtobufBoolListForeign(const
    QQmlProtobufBoolListForeign &other)', which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmlprotobufboollistforeign.html

    Parameters
    ----------

    other : QQmlProtobufBoolListForeign
      Passed on as a value: Qt reads the C++ QQmlProtobufBoolListForeign,
      which stays Python's own.
    """
    #  QQmlProtobufBoolListForeign::QQmlProtobufBoolListForeign(const
    #      QQmlProtobufBoolListForeign &other)
    self._noteCreation(QQmlProtobufBoolListForeign, lambda: Rituals.callFrom(
        'QtProtobufQuick', 'ritual_ZN27QQmlProtobufBoolListForeignC1ERKS_',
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
