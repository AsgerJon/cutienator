"""
QtMultimediaPrivate::QWindowCaptureForeign binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtMultimediaQuick/6.12.0/QtMultimediaQuick/private/qtmultimediaquicktypes_p.h,
#  Qt 6.12.0. Changes made here are lost.
#
#  Qt means QtMultimediaPrivate::QWindowCaptureForeign to be private: it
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


class QWindowCaptureForeign(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's QtMultimediaPrivate::QWindowCaptureForeign: a plain
  Python object standing in front of one C++
  QtMultimediaPrivate::QWindowCaptureForeign.

  C++ hands a QtMultimediaPrivate::QWindowCaptureForeign around as a copy, so
  every C++ QtMultimediaPrivate::QWindowCaptureForeign behind a cute one is
  Python's own: it is removed, by the ritual named in '__delete_ritual__',
  when the cute object goes.

  What exists
  -----------

  No function of Qt's QtMultimediaPrivate::QWindowCaptureForeign yet. It can
  be made from Python, in 2 ways; see '__init__'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'void
    QtMultimediaPrivate::QWindowCaptureForeign::qt_qmlMarker_anonymous()':
    one of Qt's own inner workings.
  - Qt's 'void
    QtMultimediaPrivate::QWindowCaptureForeign::qt_qmlMarker_foreign()': one
    of Qt's own inner workings.
  - Qt's
    'QtMultimediaPrivate::QWindowCaptureForeign::~QWindowCaptureForeign()':
    the destructor: Python removes its C++
    QtMultimediaPrivate::QWindowCaptureForeign by it, and has no other use
    for it.

  What has no ritual
  ------------------

  3 of the 8 functions Qt declares: 3 not a gap.

  What to expect
  --------------

  - The C++ QtMultimediaPrivate::QWindowCaptureForeign is created at the
    first use, not by 'QtMultimediaPrivate::QWindowCaptureForeign(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a QtMultimediaPrivate::QWindowCaptureForeign back gives
    a copy the ritual made for Python, in a new cute
    QtMultimediaPrivate::QWindowCaptureForeign.
  """

  #  The enums Qt writes inside QtMultimediaPrivate::QWindowCaptureForeign,
  #  each a class in here as in C++, and the names Qt has for the
  #  combinations of its flags enums.

  class QmlIsAnonymous(CuteNum, scoped=True):
    """
    The enum 'QtMultimediaPrivate::QWindowCaptureForeign::QmlIsAnonymous' of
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
  __qt_class__ = 'QtMultimediaPrivate::QWindowCaptureForeign'

  #  Qt's '~QtMultimediaPrivate::QWindowCaptureForeign()'. Naming it makes
  #  this a value class: Python owns every C++
  #  QtMultimediaPrivate::QWindowCaptureForeign behind a cute one, and
  #  removes it by this ritual.
  __delete_ritual__ = (
      'ritual_ZN19QtMultimediaPrivate21QWindowCaptureForeignD1Ev')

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

  def __copy__(self) -> QWindowCaptureForeign:
    """
    Gives a new QtMultimediaPrivate::QWindowCaptureForeign made by Qt's copy
    constructor: a C++ QtMultimediaPrivate::QWindowCaptureForeign of its own,
    which Python owns, holding what this one holds.
    """
    return QWindowCaptureForeign(self)

  def __deepcopy__(self, memo: dict) -> QWindowCaptureForeign:
    """As '__copy__': C++ copies a QtMultimediaPrivate::QWindowCaptureForeign whole."""
    return QWindowCaptureForeign(self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload()
  def __init__(self) -> None:
    """
    Notes what was given, for Qt's
    'QtMultimediaPrivate::QWindowCaptureForeign::QWindowCaptureForeign()',
    which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qtmultimediaprivate-qwindowcaptureforeign.html
    """
    #  QtMultimediaPrivate::QWindowCaptureForeign::QWindowCaptureForeign()
    self._noteCreation(QWindowCaptureForeign, lambda: Rituals.callFrom(
        'QtMultimediaQuick',
        'ritual_ZN19QtMultimediaPrivate21QWindowCaptureForeignC1Ev',
    ))

  @overload(THIS)
  def __init__(self, other: QWindowCaptureForeign) -> None:
    """
    Notes what was given, for Qt's
    'QtMultimediaPrivate::QWindowCaptureForeign::QWindowCaptureForeign(const
    QtMultimediaPrivate::QWindowCaptureForeign &other)', which is called at
    the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qtmultimediaprivate-qwindowcaptureforeign.html

    Parameters
    ----------

    other : QWindowCaptureForeign
      Passed on as a value: Qt reads the C++
      QtMultimediaPrivate::QWindowCaptureForeign, which stays Python's own.
    """
    #  QtMultimediaPrivate::QWindowCaptureForeign::QWindowCaptureForeign(
    #      const QtMultimediaPrivate::QWindowCaptureForeign &other)
    self._noteCreation(QWindowCaptureForeign, lambda: Rituals.callFrom(
        'QtMultimediaQuick',
        'ritual_ZN19QtMultimediaPrivate21QWindowCaptureForeignC1ERKS0_',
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
