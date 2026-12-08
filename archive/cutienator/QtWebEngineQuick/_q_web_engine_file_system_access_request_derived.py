"""
QWebEngineFileSystemAccessRequestDerived binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtWebEngineQuick/6.12.0/QtWebEngineQuick/private/qquickwebengineforeigntypes_p.h,
#  Qt 6.12.0. Changes made here are lost.
#
#  Qt means QWebEngineFileSystemAccessRequestDerived to be private: it
#  declares the class in a header it calls private. cutienator does not care.
#  Qt hands objects of the class out all the same, and a class we are handed
#  is a class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.dispatch import overload

from ..occult import Rituals
from ..QtWebEngineCore import QWebEngineFileSystemAccessRequest


class QWebEngineFileSystemAccessRequestDerived(QWebEngineFileSystemAccessRequest):
  """
  The cute side of Qt's QWebEngineFileSystemAccessRequestDerived: a plain
  Python object standing in front of one C++
  QWebEngineFileSystemAccessRequestDerived.

  It is built on the cute 'QWebEngineFileSystemAccessRequest', as Qt's
  QWebEngineFileSystemAccessRequestDerived is built on Qt's
  QWebEngineFileSystemAccessRequest, and has everything that class has.

  C++ hands a QWebEngineFileSystemAccessRequestDerived around as a copy, so
  every C++ QWebEngineFileSystemAccessRequestDerived behind a cute one is
  Python's own: it is removed, by the ritual named in '__delete_ritual__',
  when the cute object goes.

  What exists
  -----------

  No function of Qt's QWebEngineFileSystemAccessRequestDerived yet. It can be
  made from Python, in 2 ways; see '__init__'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QWebEngineFileSystemAccessRequestDerived::
    ~QWebEngineFileSystemAccessRequestDerived()': the destructor: Python
    removes its C++ QWebEngineFileSystemAccessRequestDerived by it, and has
    no other use for it.

  What has no ritual
  ------------------

  3 of the 6 functions Qt declares: 3 not a gap.

  What to expect
  --------------

  - The C++ QWebEngineFileSystemAccessRequestDerived is created at the first
    use, not by 'QWebEngineFileSystemAccessRequestDerived(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a QWebEngineFileSystemAccessRequestDerived back gives a
    copy the ritual made for Python, in a new cute
    QWebEngineFileSystemAccessRequestDerived.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QWebEngineFileSystemAccessRequestDerived'

  #  Qt's '~QWebEngineFileSystemAccessRequestDerived()'. Naming it makes this
  #  a value class: Python owns every C++
  #  QWebEngineFileSystemAccessRequestDerived behind a cute one, and removes
  #  it by this ritual.
  __delete_ritual__ = (
      'ritual_ZN40QWebEngineFileSystemAccessRequestDerivedD1Ev')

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

  def __copy__(self) -> QWebEngineFileSystemAccessRequestDerived:
    """
    Gives a new QWebEngineFileSystemAccessRequestDerived made by Qt's copy
    constructor: a C++ QWebEngineFileSystemAccessRequestDerived of its own,
    which Python owns, holding what this one holds.
    """
    return QWebEngineFileSystemAccessRequestDerived(self)

  def __deepcopy__(self, memo: dict) -> QWebEngineFileSystemAccessRequestDerived:
    """As '__copy__': C++ copies a QWebEngineFileSystemAccessRequestDerived whole."""
    return QWebEngineFileSystemAccessRequestDerived(self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload()
  def __init__(self) -> None:
    """
    Notes what was given, for Qt's
    'QWebEngineFileSystemAccessRequestDerived::
    QWebEngineFileSystemAccessRequestDerived()', which is called at the first
    use.

    Qt's own words:
    https://doc.qt.io/qt-6/qwebenginefilesystemaccessrequestderived.html
    """
    #  QWebEngineFileSystemAccessRequestDerived::
    #      QWebEngineFileSystemAccessRequestDerived()
    self._noteCreation(
        QWebEngineFileSystemAccessRequestDerived, lambda: Rituals.callFrom(
            'QtWebEngineQuick',
            'ritual_ZN40QWebEngineFileSystemAccessRequestDerivedC1Ev',
        ))

  @overload(THIS)
  def __init__(
      self,
      other: QWebEngineFileSystemAccessRequestDerived,
  ) -> None:
    """
    Notes what was given, for Qt's
    'QWebEngineFileSystemAccessRequestDerived::
    QWebEngineFileSystemAccessRequestDerived(const
    QWebEngineFileSystemAccessRequestDerived &other)', which is called at the
    first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qwebenginefilesystemaccessrequestderived.html

    Parameters
    ----------

    other : QWebEngineFileSystemAccessRequestDerived
      Passed on as a value: Qt reads the C++
      QWebEngineFileSystemAccessRequestDerived, which stays Python's own.
    """
    #  QWebEngineFileSystemAccessRequestDerived::
    #      QWebEngineFileSystemAccessRequestDerived(const
    #      QWebEngineFileSystemAccessRequestDerived &other)
    self._noteCreation(
        QWebEngineFileSystemAccessRequestDerived, lambda: Rituals.callFrom(
            'QtWebEngineQuick',
            'ritual_ZN40QWebEngineFileSystemAccessRequestDerivedC1ERKS_',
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
