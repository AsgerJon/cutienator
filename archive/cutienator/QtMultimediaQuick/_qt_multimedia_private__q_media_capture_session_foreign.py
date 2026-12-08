"""
QtMultimediaPrivate::QMediaCaptureSessionForeign binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtMultimediaQuick/6.12.0/QtMultimediaQuick/private/qtmultimediaquicktypes_p.h,
#  Qt 6.12.0. Changes made here are lost.
#
#  Qt means QtMultimediaPrivate::QMediaCaptureSessionForeign to be private:
#  it declares the class in a header it calls private. cutienator does not
#  care. Qt hands objects of the class out all the same, and a class we are
#  handed is a class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.dispatch import overload

from ..cute import CuteMixin, MetaCute
from ..occult import Rituals


class QMediaCaptureSessionForeign(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's QtMultimediaPrivate::QMediaCaptureSessionForeign: a
  plain Python object standing in front of one C++
  QtMultimediaPrivate::QMediaCaptureSessionForeign.

  C++ hands a QtMultimediaPrivate::QMediaCaptureSessionForeign around as a
  copy, so every C++ QtMultimediaPrivate::QMediaCaptureSessionForeign behind
  a cute one is Python's own: it is removed, by the ritual named in
  '__delete_ritual__', when the cute object goes.

  What exists
  -----------

  No function of Qt's QtMultimediaPrivate::QMediaCaptureSessionForeign yet.
  It can be made from Python, in 2 ways; see '__init__'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'void
    QtMultimediaPrivate::QMediaCaptureSessionForeign::qt_qmlMarker_foreign(
    )': one of Qt's own inner workings.
  - Qt's 'QtMultimediaPrivate::QMediaCaptureSessionForeign::
    ~QMediaCaptureSessionForeign()': the destructor: Python removes its C++
    QtMultimediaPrivate::QMediaCaptureSessionForeign by it, and has no other
    use for it.

  What has no ritual
  ------------------

  3 of the 7 functions Qt declares: 3 not a gap.

  What to expect
  --------------

  - The C++ QtMultimediaPrivate::QMediaCaptureSessionForeign is created at
    the first use, not by
    'QtMultimediaPrivate::QMediaCaptureSessionForeign(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a QtMultimediaPrivate::QMediaCaptureSessionForeign back
    gives a copy the ritual made for Python, in a new cute
    QtMultimediaPrivate::QMediaCaptureSessionForeign.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QtMultimediaPrivate::QMediaCaptureSessionForeign'

  #  Qt's '~QtMultimediaPrivate::QMediaCaptureSessionForeign()'. Naming it
  #  makes this a value class: Python owns every C++
  #  QtMultimediaPrivate::QMediaCaptureSessionForeign behind a cute one, and
  #  removes it by this ritual.
  __delete_ritual__ = (
      'ritual_ZN19QtMultimediaPrivate27QMediaCaptureSessionForeignD1Ev')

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

  def __copy__(self) -> QMediaCaptureSessionForeign:
    """
    Gives a new QtMultimediaPrivate::QMediaCaptureSessionForeign made by Qt's
    copy constructor: a C++ QtMultimediaPrivate::QMediaCaptureSessionForeign
    of its own, which Python owns, holding what this one holds.
    """
    return QMediaCaptureSessionForeign(self)

  def __deepcopy__(self, memo: dict) -> QMediaCaptureSessionForeign:
    """As '__copy__': C++ copies a QtMultimediaPrivate::QMediaCaptureSessionForeign whole."""
    return QMediaCaptureSessionForeign(self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload()
  def __init__(self) -> None:
    """
    Notes what was given, for Qt's
    'QtMultimediaPrivate::QMediaCaptureSessionForeign::
    QMediaCaptureSessionForeign()', which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qtmultimediaprivate-qmediacapturesessionforeign.html
    """
    #  QtMultimediaPrivate::QMediaCaptureSessionForeign::
    #      QMediaCaptureSessionForeign()
    self._noteCreation(QMediaCaptureSessionForeign, lambda: Rituals.callFrom(
        'QtMultimediaQuick',
        'ritual_ZN19QtMultimediaPrivate27QMediaCaptureSessionForeignC1Ev',
    ))

  @overload(THIS)
  def __init__(self, other: QMediaCaptureSessionForeign) -> None:
    """
    Notes what was given, for Qt's
    'QtMultimediaPrivate::QMediaCaptureSessionForeign::
    QMediaCaptureSessionForeign(const
    QtMultimediaPrivate::QMediaCaptureSessionForeign &other)', which is
    called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qtmultimediaprivate-qmediacapturesessionforeign.html

    Parameters
    ----------

    other : QMediaCaptureSessionForeign
      Passed on as a value: Qt reads the C++
      QtMultimediaPrivate::QMediaCaptureSessionForeign, which stays Python's
      own.
    """
    #  QtMultimediaPrivate::QMediaCaptureSessionForeign::
    #      QMediaCaptureSessionForeign(const
    #      QtMultimediaPrivate::QMediaCaptureSessionForeign &other)
    self._noteCreation(QMediaCaptureSessionForeign, lambda: Rituals.callFrom(
        'QtMultimediaQuick',
        'ritual_ZN19QtMultimediaPrivate27QMediaCaptureSessionForeignC1ERKS0'
        '_',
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
