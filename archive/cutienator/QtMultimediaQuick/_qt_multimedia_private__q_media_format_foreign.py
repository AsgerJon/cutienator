"""
QtMultimediaPrivate::QMediaFormatForeign binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtMultimediaQuick/6.12.0/QtMultimediaQuick/private/qtmultimediaquicktypes_p.h,
#  Qt 6.12.0. Changes made here are lost.
#
#  Qt means QtMultimediaPrivate::QMediaFormatForeign to be private: it
#  declares the class in a header it calls private. cutienator does not care.
#  Qt hands objects of the class out all the same, and a class we are handed
#  is a class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.dispatch import overload

from ..cute import CuteMixin, MetaCute
from ..occult import Rituals


class QMediaFormatForeign(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's QtMultimediaPrivate::QMediaFormatForeign: a plain
  Python object standing in front of one C++
  QtMultimediaPrivate::QMediaFormatForeign.

  C++ hands a QtMultimediaPrivate::QMediaFormatForeign around as a copy, so
  every C++ QtMultimediaPrivate::QMediaFormatForeign behind a cute one is
  Python's own: it is removed, by the ritual named in '__delete_ritual__',
  when the cute object goes.

  What exists
  -----------

  No function of Qt's QtMultimediaPrivate::QMediaFormatForeign yet. It can be
  made from Python, in 2 ways; see '__init__'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'void
    QtMultimediaPrivate::QMediaFormatForeign::qt_qmlMarker_foreign()': one of
    Qt's own inner workings.
  - Qt's 'QtMultimediaPrivate::QMediaFormatForeign::~QMediaFormatForeign()':
    the destructor: Python removes its C++
    QtMultimediaPrivate::QMediaFormatForeign by it, and has no other use for
    it.

  What has no ritual
  ------------------

  3 of the 7 functions Qt declares: 3 not a gap.

  What to expect
  --------------

  - The C++ QtMultimediaPrivate::QMediaFormatForeign is created at the first
    use, not by 'QtMultimediaPrivate::QMediaFormatForeign(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a QtMultimediaPrivate::QMediaFormatForeign back gives a
    copy the ritual made for Python, in a new cute
    QtMultimediaPrivate::QMediaFormatForeign.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QtMultimediaPrivate::QMediaFormatForeign'

  #  Qt's '~QtMultimediaPrivate::QMediaFormatForeign()'. Naming it makes this
  #  a value class: Python owns every C++
  #  QtMultimediaPrivate::QMediaFormatForeign behind a cute one, and removes
  #  it by this ritual.
  __delete_ritual__ = (
      'ritual_ZN19QtMultimediaPrivate19QMediaFormatForeignD1Ev')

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

  def __copy__(self) -> QMediaFormatForeign:
    """
    Gives a new QtMultimediaPrivate::QMediaFormatForeign made by Qt's copy
    constructor: a C++ QtMultimediaPrivate::QMediaFormatForeign of its own,
    which Python owns, holding what this one holds.
    """
    return QMediaFormatForeign(self)

  def __deepcopy__(self, memo: dict) -> QMediaFormatForeign:
    """As '__copy__': C++ copies a QtMultimediaPrivate::QMediaFormatForeign whole."""
    return QMediaFormatForeign(self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload()
  def __init__(self) -> None:
    """
    Notes what was given, for Qt's
    'QtMultimediaPrivate::QMediaFormatForeign::QMediaFormatForeign()', which
    is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qtmultimediaprivate-qmediaformatforeign.html
    """
    #  QtMultimediaPrivate::QMediaFormatForeign::QMediaFormatForeign()
    self._noteCreation(QMediaFormatForeign, lambda: Rituals.callFrom(
        'QtMultimediaQuick',
        'ritual_ZN19QtMultimediaPrivate19QMediaFormatForeignC1Ev',
    ))

  @overload(THIS)
  def __init__(self, other: QMediaFormatForeign) -> None:
    """
    Notes what was given, for Qt's
    'QtMultimediaPrivate::QMediaFormatForeign::QMediaFormatForeign(const
    QtMultimediaPrivate::QMediaFormatForeign &other)', which is called at the
    first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qtmultimediaprivate-qmediaformatforeign.html

    Parameters
    ----------

    other : QMediaFormatForeign
      Passed on as a value: Qt reads the C++
      QtMultimediaPrivate::QMediaFormatForeign, which stays Python's own.
    """
    #  QtMultimediaPrivate::QMediaFormatForeign::QMediaFormatForeign(const
    #      QtMultimediaPrivate::QMediaFormatForeign &other)
    self._noteCreation(QMediaFormatForeign, lambda: Rituals.callFrom(
        'QtMultimediaQuick',
        'ritual_ZN19QtMultimediaPrivate19QMediaFormatForeignC1ERKS0_',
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
