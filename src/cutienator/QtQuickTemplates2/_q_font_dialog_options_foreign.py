"""
QFontDialogOptionsForeign binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtQuickTemplates2/6.12.0/QtQuickTemplates2/private/qquickdialog_p.h, Qt
#  6.12.0. Changes made here are lost.
#
#  Qt means QFontDialogOptionsForeign to be private: it declares the class in
#  a header it calls private. cutienator does not care. Qt hands objects of
#  the class out all the same, and a class we are handed is a class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.dispatch import overload

from ..cute import CuteMixin, MetaCute
from ..occult import Rituals


class QFontDialogOptionsForeign(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's QFontDialogOptionsForeign: a plain Python object
  standing in front of one C++ QFontDialogOptionsForeign.

  C++ hands a QFontDialogOptionsForeign around as a copy, so every C++
  QFontDialogOptionsForeign behind a cute one is Python's own: it is removed,
  by the ritual named in '__delete_ritual__', when the cute object goes.

  What exists
  -----------

  No function of Qt's QFontDialogOptionsForeign yet. It can be made from
  Python, in 2 ways; see '__init__'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'void QFontDialogOptionsForeign::qt_qmlMarker_anonymous()': one of
    Qt's own inner workings.
  - Qt's 'void QFontDialogOptionsForeign::qt_qmlMarker_foreign()': one of
    Qt's own inner workings.
  - Qt's 'QFontDialogOptionsForeign::~QFontDialogOptionsForeign()': the
    destructor: Python removes its C++ QFontDialogOptionsForeign by it, and
    has no other use for it.

  What has no ritual
  ------------------

  3 of the 8 functions Qt declares: 3 not a gap.

  What to expect
  --------------

  - The C++ QFontDialogOptionsForeign is created at the first use, not by
    'QFontDialogOptionsForeign(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a QFontDialogOptionsForeign back gives a copy the
    ritual made for Python, in a new cute QFontDialogOptionsForeign.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QFontDialogOptionsForeign'

  #  Qt's '~QFontDialogOptionsForeign()'. Naming it makes this a value class:
  #  Python owns every C++ QFontDialogOptionsForeign behind a cute one, and
  #  removes it by this ritual.
  __delete_ritual__ = 'ritual_ZN25QFontDialogOptionsForeignD1Ev'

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

  def __copy__(self) -> QFontDialogOptionsForeign:
    """
    Gives a new QFontDialogOptionsForeign made by Qt's copy constructor: a
    C++ QFontDialogOptionsForeign of its own, which Python owns, holding what
    this one holds.
    """
    return QFontDialogOptionsForeign(self)

  def __deepcopy__(self, memo: dict) -> QFontDialogOptionsForeign:
    """As '__copy__': C++ copies a QFontDialogOptionsForeign whole."""
    return QFontDialogOptionsForeign(self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload()
  def __init__(self) -> None:
    """
    Notes what was given, for Qt's
    'QFontDialogOptionsForeign::QFontDialogOptionsForeign()', which is called
    at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qfontdialogoptionsforeign.html
    """
    #  QFontDialogOptionsForeign::QFontDialogOptionsForeign()
    self._noteCreation(QFontDialogOptionsForeign, lambda: Rituals.call(
        'ritual_ZN25QFontDialogOptionsForeignC1Ev',
    ))

  @overload(THIS)
  def __init__(self, other: QFontDialogOptionsForeign) -> None:
    """
    Notes what was given, for Qt's
    'QFontDialogOptionsForeign::QFontDialogOptionsForeign(const
    QFontDialogOptionsForeign &other)', which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qfontdialogoptionsforeign.html

    Parameters
    ----------

    other : QFontDialogOptionsForeign
      Passed on as a value: Qt reads the C++ QFontDialogOptionsForeign, which
      stays Python's own.
    """
    #  QFontDialogOptionsForeign::QFontDialogOptionsForeign(const
    #      QFontDialogOptionsForeign &other)
    self._noteCreation(QFontDialogOptionsForeign, lambda: Rituals.call(
        'ritual_ZN25QFontDialogOptionsForeignC1ERKS_', self._valueOf(other),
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
