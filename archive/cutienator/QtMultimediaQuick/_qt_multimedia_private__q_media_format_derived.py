"""
QtMultimediaPrivate::QMediaFormatDerived binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtMultimediaQuick/6.12.0/QtMultimediaQuick/private/qtmultimediaquicktypes_p.h,
#  Qt 6.12.0. Changes made here are lost.
#
#  Qt means QtMultimediaPrivate::QMediaFormatDerived to be private: it
#  declares the class in a header it calls private. cutienator does not care.
#  Qt hands objects of the class out all the same, and a class we are handed
#  is a class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.dispatch import overload

from ..occult import Rituals
from ..QtMultimedia import QMediaFormat


class QMediaFormatDerived(QMediaFormat):
  """
  The cute side of Qt's QtMultimediaPrivate::QMediaFormatDerived: a plain
  Python object standing in front of one C++
  QtMultimediaPrivate::QMediaFormatDerived.

  It is built on the cute 'QMediaFormat', as Qt's
  QtMultimediaPrivate::QMediaFormatDerived is built on Qt's QMediaFormat, and
  has everything that class has.

  C++ hands a QtMultimediaPrivate::QMediaFormatDerived around as a copy, so
  every C++ QtMultimediaPrivate::QMediaFormatDerived behind a cute one is
  Python's own: it is removed, by the ritual named in '__delete_ritual__',
  when the cute object goes.

  What exists
  -----------

  No function of Qt's QtMultimediaPrivate::QMediaFormatDerived yet. It can be
  made from Python, in 2 ways; see '__init__'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QtMultimediaPrivate::QMediaFormatDerived::~QMediaFormatDerived()':
    the destructor: Python removes its C++
    QtMultimediaPrivate::QMediaFormatDerived by it, and has no other use for
    it.

  What has no ritual
  ------------------

  3 of the 6 functions Qt declares: 3 not a gap.

  What to expect
  --------------

  - The C++ QtMultimediaPrivate::QMediaFormatDerived is created at the first
    use, not by 'QtMultimediaPrivate::QMediaFormatDerived(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a QtMultimediaPrivate::QMediaFormatDerived back gives a
    copy the ritual made for Python, in a new cute
    QtMultimediaPrivate::QMediaFormatDerived.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QtMultimediaPrivate::QMediaFormatDerived'

  #  Qt's '~QtMultimediaPrivate::QMediaFormatDerived()'. Naming it makes this
  #  a value class: Python owns every C++
  #  QtMultimediaPrivate::QMediaFormatDerived behind a cute one, and removes
  #  it by this ritual.
  __delete_ritual__ = (
      'ritual_ZN19QtMultimediaPrivate19QMediaFormatDerivedD1Ev')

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

  def __copy__(self) -> QMediaFormatDerived:
    """
    Gives a new QtMultimediaPrivate::QMediaFormatDerived made by Qt's copy
    constructor: a C++ QtMultimediaPrivate::QMediaFormatDerived of its own,
    which Python owns, holding what this one holds.
    """
    return QMediaFormatDerived(self)

  def __deepcopy__(self, memo: dict) -> QMediaFormatDerived:
    """As '__copy__': C++ copies a QtMultimediaPrivate::QMediaFormatDerived whole."""
    return QMediaFormatDerived(self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload()
  def __init__(self) -> None:
    """
    Notes what was given, for Qt's
    'QtMultimediaPrivate::QMediaFormatDerived::QMediaFormatDerived()', which
    is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qtmultimediaprivate-qmediaformatderived.html
    """
    #  QtMultimediaPrivate::QMediaFormatDerived::QMediaFormatDerived()
    self._noteCreation(QMediaFormatDerived, lambda: Rituals.callFrom(
        'QtMultimediaQuick',
        'ritual_ZN19QtMultimediaPrivate19QMediaFormatDerivedC1Ev',
    ))

  @overload(THIS)
  def __init__(self, other: QMediaFormatDerived) -> None:
    """
    Notes what was given, for Qt's
    'QtMultimediaPrivate::QMediaFormatDerived::QMediaFormatDerived(const
    QtMultimediaPrivate::QMediaFormatDerived &other)', which is called at the
    first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qtmultimediaprivate-qmediaformatderived.html

    Parameters
    ----------

    other : QMediaFormatDerived
      Passed on as a value: Qt reads the C++
      QtMultimediaPrivate::QMediaFormatDerived, which stays Python's own.
    """
    #  QtMultimediaPrivate::QMediaFormatDerived::QMediaFormatDerived(const
    #      QtMultimediaPrivate::QMediaFormatDerived &other)
    self._noteCreation(QMediaFormatDerived, lambda: Rituals.callFrom(
        'QtMultimediaQuick',
        'ritual_ZN19QtMultimediaPrivate19QMediaFormatDerivedC1ERKS0_',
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
