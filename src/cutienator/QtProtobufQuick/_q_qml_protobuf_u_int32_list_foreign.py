"""
QQmlProtobufUInt32ListForeign binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtProtobufQuick/6.12.0/QtProtobufQuick/private/qqmlprotobuftypes_p.h, Qt
#  6.12.0. Changes made here are lost.
#
#  Qt means QQmlProtobufUInt32ListForeign to be private: it declares the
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


class QQmlProtobufUInt32ListForeign(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's QQmlProtobufUInt32ListForeign: a plain Python object
  standing in front of one C++ QQmlProtobufUInt32ListForeign.

  C++ hands a QQmlProtobufUInt32ListForeign around as a copy, so every C++
  QQmlProtobufUInt32ListForeign behind a cute one is Python's own: it is
  removed, by the ritual named in '__delete_ritual__', when the cute object
  goes.

  What exists
  -----------

  No function of Qt's QQmlProtobufUInt32ListForeign yet. It can be made from
  Python, in 2 ways; see '__init__'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'void QQmlProtobufUInt32ListForeign::qt_qmlMarker_anonymous()': one
    of Qt's own inner workings.
  - Qt's 'void QQmlProtobufUInt32ListForeign::qt_qmlMarker_foreign()': one of
    Qt's own inner workings.
  - Qt's 'void QQmlProtobufUInt32ListForeign::qt_qmlMarker_sequence()': one
    of Qt's own inner workings.
  - Qt's 'QQmlProtobufUInt32ListForeign::~QQmlProtobufUInt32ListForeign()':
    the destructor: Python removes its C++ QQmlProtobufUInt32ListForeign by
    it, and has no other use for it.

  What has no ritual
  ------------------

  3 of the 9 functions Qt declares: 3 not a gap.

  What to expect
  --------------

  - The C++ QQmlProtobufUInt32ListForeign is created at the first use, not by
    'QQmlProtobufUInt32ListForeign(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a QQmlProtobufUInt32ListForeign back gives a copy the
    ritual made for Python, in a new cute QQmlProtobufUInt32ListForeign.
  """

  #  The enums Qt writes inside QQmlProtobufUInt32ListForeign, each a class
  #  in here as in C++, and the names Qt has for the combinations of its
  #  flags enums.

  class QmlIsAnonymous(CuteNum, scoped=True):
    """
    The enum 'QQmlProtobufUInt32ListForeign::QmlIsAnonymous' of Qt, with the
    1 names Qt gives in it. C++ keeps these names inside the enum, so the
    class that holds the enum does not have them.
    """

    yes = Kee[int](1)

  class QmlIsSequence(CuteNum, scoped=True):
    """
    The enum 'QQmlProtobufUInt32ListForeign::QmlIsSequence' of Qt, with the 1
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
  __qt_class__ = 'QQmlProtobufUInt32ListForeign'

  #  Qt's '~QQmlProtobufUInt32ListForeign()'. Naming it makes this a value
  #  class: Python owns every C++ QQmlProtobufUInt32ListForeign behind a cute
  #  one, and removes it by this ritual.
  __delete_ritual__ = 'ritual_ZN29QQmlProtobufUInt32ListForeignD1Ev'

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

  def __copy__(self) -> QQmlProtobufUInt32ListForeign:
    """
    Gives a new QQmlProtobufUInt32ListForeign made by Qt's copy constructor:
    a C++ QQmlProtobufUInt32ListForeign of its own, which Python owns,
    holding what this one holds.
    """
    return QQmlProtobufUInt32ListForeign(self)

  def __deepcopy__(self, memo: dict) -> QQmlProtobufUInt32ListForeign:
    """As '__copy__': C++ copies a QQmlProtobufUInt32ListForeign whole."""
    return QQmlProtobufUInt32ListForeign(self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload()
  def __init__(self) -> None:
    """
    Notes what was given, for Qt's
    'QQmlProtobufUInt32ListForeign::QQmlProtobufUInt32ListForeign()', which
    is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmlprotobufuint32listforeign.html
    """
    #  QQmlProtobufUInt32ListForeign::QQmlProtobufUInt32ListForeign()
    self._noteCreation(
        QQmlProtobufUInt32ListForeign, lambda: Rituals.callFrom(
            'QtProtobufQuick',
            'ritual_ZN29QQmlProtobufUInt32ListForeignC1Ev',
        ))

  @overload(THIS)
  def __init__(self, other: QQmlProtobufUInt32ListForeign) -> None:
    """
    Notes what was given, for Qt's
    'QQmlProtobufUInt32ListForeign::QQmlProtobufUInt32ListForeign(const
    QQmlProtobufUInt32ListForeign &other)', which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qqmlprotobufuint32listforeign.html

    Parameters
    ----------

    other : QQmlProtobufUInt32ListForeign
      Passed on as a value: Qt reads the C++ QQmlProtobufUInt32ListForeign,
      which stays Python's own.
    """
    #  QQmlProtobufUInt32ListForeign::QQmlProtobufUInt32ListForeign(const
    #      QQmlProtobufUInt32ListForeign &other)
    self._noteCreation(
        QQmlProtobufUInt32ListForeign, lambda: Rituals.callFrom(
            'QtProtobufQuick',
            'ritual_ZN29QQmlProtobufUInt32ListForeignC1ERKS_',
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
