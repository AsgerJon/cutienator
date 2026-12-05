"""
QtMultimediaPrivate::QAudioOutputForeign binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtMultimediaQuick/6.12.0/QtMultimediaQuick/private/qtmultimediaquicktypes_p.h,
#  Qt 6.12.0. Changes made here are lost.
#
#  Qt means QtMultimediaPrivate::QAudioOutputForeign to be private: it
#  declares the class in a header it calls private. cutienator does not care.
#  Qt hands objects of the class out all the same, and a class we are handed
#  is a class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.dispatch import overload

from ..cute import CuteMixin, MetaCute
from ..occult import Rituals


class QAudioOutputForeign(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's QtMultimediaPrivate::QAudioOutputForeign: a plain
  Python object standing in front of one C++
  QtMultimediaPrivate::QAudioOutputForeign.

  C++ hands a QtMultimediaPrivate::QAudioOutputForeign around as a copy, so
  every C++ QtMultimediaPrivate::QAudioOutputForeign behind a cute one is
  Python's own: it is removed, by the ritual named in '__delete_ritual__',
  when the cute object goes.

  What exists
  -----------

  No function of Qt's QtMultimediaPrivate::QAudioOutputForeign yet. It can be
  made from Python, in 2 ways; see '__init__'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'void
    QtMultimediaPrivate::QAudioOutputForeign::qt_qmlMarker_foreign()': one of
    Qt's own inner workings.
  - Qt's 'QtMultimediaPrivate::QAudioOutputForeign::~QAudioOutputForeign()':
    the destructor: Python removes its C++
    QtMultimediaPrivate::QAudioOutputForeign by it, and has no other use for
    it.

  What has no ritual
  ------------------

  3 of the 7 functions Qt declares: 3 not a gap.

  What to expect
  --------------

  - The C++ QtMultimediaPrivate::QAudioOutputForeign is created at the first
    use, not by 'QtMultimediaPrivate::QAudioOutputForeign(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a QtMultimediaPrivate::QAudioOutputForeign back gives a
    copy the ritual made for Python, in a new cute
    QtMultimediaPrivate::QAudioOutputForeign.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QtMultimediaPrivate::QAudioOutputForeign'

  #  Qt's '~QtMultimediaPrivate::QAudioOutputForeign()'. Naming it makes this
  #  a value class: Python owns every C++
  #  QtMultimediaPrivate::QAudioOutputForeign behind a cute one, and removes
  #  it by this ritual.
  __delete_ritual__ = (
      'ritual_ZN19QtMultimediaPrivate19QAudioOutputForeignD1Ev')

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

  def __copy__(self) -> QAudioOutputForeign:
    """
    Gives a new QtMultimediaPrivate::QAudioOutputForeign made by Qt's copy
    constructor: a C++ QtMultimediaPrivate::QAudioOutputForeign of its own,
    which Python owns, holding what this one holds.
    """
    return QAudioOutputForeign(self)

  def __deepcopy__(self, memo: dict) -> QAudioOutputForeign:
    """As '__copy__': C++ copies a QtMultimediaPrivate::QAudioOutputForeign whole."""
    return QAudioOutputForeign(self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload()
  def __init__(self) -> None:
    """
    Notes what was given, for Qt's
    'QtMultimediaPrivate::QAudioOutputForeign::QAudioOutputForeign()', which
    is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qtmultimediaprivate-qaudiooutputforeign.html
    """
    #  QtMultimediaPrivate::QAudioOutputForeign::QAudioOutputForeign()
    self._noteCreation(QAudioOutputForeign, lambda: Rituals.callFrom(
        'QtMultimediaQuick',
        'ritual_ZN19QtMultimediaPrivate19QAudioOutputForeignC1Ev',
    ))

  @overload(THIS)
  def __init__(self, other: QAudioOutputForeign) -> None:
    """
    Notes what was given, for Qt's
    'QtMultimediaPrivate::QAudioOutputForeign::QAudioOutputForeign(const
    QtMultimediaPrivate::QAudioOutputForeign &other)', which is called at the
    first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qtmultimediaprivate-qaudiooutputforeign.html

    Parameters
    ----------

    other : QAudioOutputForeign
      Passed on as a value: Qt reads the C++
      QtMultimediaPrivate::QAudioOutputForeign, which stays Python's own.
    """
    #  QtMultimediaPrivate::QAudioOutputForeign::QAudioOutputForeign(const
    #      QtMultimediaPrivate::QAudioOutputForeign &other)
    self._noteCreation(QAudioOutputForeign, lambda: Rituals.callFrom(
        'QtMultimediaQuick',
        'ritual_ZN19QtMultimediaPrivate19QAudioOutputForeignC1ERKS0_',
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
