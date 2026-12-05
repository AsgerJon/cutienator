"""
QQuickFileNameFilterQuickDialogs2Foreign binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtQuickDialogs2/6.12.0/QtQuickDialogs2/private/qtquickdialogs2foreign_p.h,
#  Qt 6.12.0. Changes made here are lost.
#
#  Qt means QQuickFileNameFilterQuickDialogs2Foreign to be private: it
#  declares the class in a header it calls private. cutienator does not care.
#  Qt hands objects of the class out all the same, and a class we are handed
#  is a class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.dispatch import overload
from worktoy.keenum import Kee

from ..cute import CuteMixin, CuteNum, MetaCute
from ..occult import Rituals


class QQuickFileNameFilterQuickDialogs2Foreign(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's QQuickFileNameFilterQuickDialogs2Foreign: a plain
  Python object standing in front of one C++
  QQuickFileNameFilterQuickDialogs2Foreign.

  C++ hands a QQuickFileNameFilterQuickDialogs2Foreign around as a copy, so
  every C++ QQuickFileNameFilterQuickDialogs2Foreign behind a cute one is
  Python's own: it is removed, by the ritual named in '__delete_ritual__',
  when the cute object goes.

  What exists
  -----------

  No function of Qt's QQuickFileNameFilterQuickDialogs2Foreign yet. It can be
  made from Python, in 2 ways; see '__init__'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'void
    QQuickFileNameFilterQuickDialogs2Foreign::qt_qmlMarker_anonymous()': one
    of Qt's own inner workings.
  - Qt's 'void
    QQuickFileNameFilterQuickDialogs2Foreign::qt_qmlMarker_foreign()': one of
    Qt's own inner workings.
  - Qt's 'QQuickFileNameFilterQuickDialogs2Foreign::
    ~QQuickFileNameFilterQuickDialogs2Foreign()': the destructor: Python
    removes its C++ QQuickFileNameFilterQuickDialogs2Foreign by it, and has
    no other use for it.

  What has no ritual
  ------------------

  3 of the 8 functions Qt declares: 3 not a gap.

  What to expect
  --------------

  - The C++ QQuickFileNameFilterQuickDialogs2Foreign is created at the first
    use, not by 'QQuickFileNameFilterQuickDialogs2Foreign(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a QQuickFileNameFilterQuickDialogs2Foreign back gives a
    copy the ritual made for Python, in a new cute
    QQuickFileNameFilterQuickDialogs2Foreign.
  """

  #  The enums Qt writes inside QQuickFileNameFilterQuickDialogs2Foreign,
  #  each a class in here as in C++, and the names Qt has for the
  #  combinations of its flags enums.

  class QmlIsAnonymous(CuteNum, scoped=True):
    """
    The enum 'QQuickFileNameFilterQuickDialogs2Foreign::QmlIsAnonymous' of
    Qt, with the 1 names Qt gives in it. C++ keeps these names inside the
    enum, so the class that holds the enum does not have them.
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
  __qt_class__ = 'QQuickFileNameFilterQuickDialogs2Foreign'

  #  Qt's '~QQuickFileNameFilterQuickDialogs2Foreign()'. Naming it makes this
  #  a value class: Python owns every C++
  #  QQuickFileNameFilterQuickDialogs2Foreign behind a cute one, and removes
  #  it by this ritual.
  __delete_ritual__ = (
      'ritual_ZN40QQuickFileNameFilterQuickDialogs2ForeignD1Ev')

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

  def __copy__(self) -> QQuickFileNameFilterQuickDialogs2Foreign:
    """
    Gives a new QQuickFileNameFilterQuickDialogs2Foreign made by Qt's copy
    constructor: a C++ QQuickFileNameFilterQuickDialogs2Foreign of its own,
    which Python owns, holding what this one holds.
    """
    return QQuickFileNameFilterQuickDialogs2Foreign(self)

  def __deepcopy__(self, memo: dict) -> QQuickFileNameFilterQuickDialogs2Foreign:
    """As '__copy__': C++ copies a QQuickFileNameFilterQuickDialogs2Foreign whole."""
    return QQuickFileNameFilterQuickDialogs2Foreign(self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload()
  def __init__(self) -> None:
    """
    Notes what was given, for Qt's
    'QQuickFileNameFilterQuickDialogs2Foreign::
    QQuickFileNameFilterQuickDialogs2Foreign()', which is called at the first
    use.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickfilenamefilterquickdialogs2foreign.html
    """
    #  QQuickFileNameFilterQuickDialogs2Foreign::
    #      QQuickFileNameFilterQuickDialogs2Foreign()
    self._noteCreation(
        QQuickFileNameFilterQuickDialogs2Foreign, lambda: Rituals.callFrom(
            'QtQuickDialogs2',
            'ritual_ZN40QQuickFileNameFilterQuickDialogs2ForeignC1Ev',
        ))

  @overload(THIS)
  def __init__(
      self,
      other: QQuickFileNameFilterQuickDialogs2Foreign,
  ) -> None:
    """
    Notes what was given, for Qt's
    'QQuickFileNameFilterQuickDialogs2Foreign::
    QQuickFileNameFilterQuickDialogs2Foreign(const
    QQuickFileNameFilterQuickDialogs2Foreign &other)', which is called at the
    first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickfilenamefilterquickdialogs2foreign.html

    Parameters
    ----------

    other : QQuickFileNameFilterQuickDialogs2Foreign
      Passed on as a value: Qt reads the C++
      QQuickFileNameFilterQuickDialogs2Foreign, which stays Python's own.
    """
    #  QQuickFileNameFilterQuickDialogs2Foreign::
    #      QQuickFileNameFilterQuickDialogs2Foreign(const
    #      QQuickFileNameFilterQuickDialogs2Foreign &other)
    self._noteCreation(
        QQuickFileNameFilterQuickDialogs2Foreign, lambda: Rituals.callFrom(
            'QtQuickDialogs2',
            'ritual_ZN40QQuickFileNameFilterQuickDialogs2ForeignC1ERKS_',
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
