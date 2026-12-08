"""
QWebEngineCertificateErrorDerived binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtWebEngineQuick/6.12.0/QtWebEngineQuick/private/qquickwebengineforeigntypes_p.h,
#  Qt 6.12.0. Changes made here are lost.
#
#  Qt means QWebEngineCertificateErrorDerived to be private: it declares the
#  class in a header it calls private. cutienator does not care. Qt hands
#  objects of the class out all the same, and a class we are handed is a
#  class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.dispatch import overload

from ..occult import Rituals
from ..QtWebEngineCore import QWebEngineCertificateError


class QWebEngineCertificateErrorDerived(QWebEngineCertificateError):
  """
  The cute side of Qt's QWebEngineCertificateErrorDerived: a plain Python
  object standing in front of one C++ QWebEngineCertificateErrorDerived.

  It is built on the cute 'QWebEngineCertificateError', as Qt's
  QWebEngineCertificateErrorDerived is built on Qt's
  QWebEngineCertificateError, and has everything that class has.

  C++ hands a QWebEngineCertificateErrorDerived around as a copy, so every
  C++ QWebEngineCertificateErrorDerived behind a cute one is Python's own: it
  is removed, by the ritual named in '__delete_ritual__', when the cute
  object goes.

  What exists
  -----------

  No function of Qt's QWebEngineCertificateErrorDerived yet. It can be made
  from Python, in 2 ways; see '__init__'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's
    'QWebEngineCertificateErrorDerived::~QWebEngineCertificateErrorDerived(
    )': the destructor: Python removes its C++
    QWebEngineCertificateErrorDerived by it, and has no other use for it.

  What has no ritual
  ------------------

  3 of the 6 functions Qt declares: 3 not a gap.

  What to expect
  --------------

  - The C++ QWebEngineCertificateErrorDerived is created at the first use,
    not by 'QWebEngineCertificateErrorDerived(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a QWebEngineCertificateErrorDerived back gives a copy
    the ritual made for Python, in a new cute
    QWebEngineCertificateErrorDerived.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QWebEngineCertificateErrorDerived'

  #  Qt's '~QWebEngineCertificateErrorDerived()'. Naming it makes this a
  #  value class: Python owns every C++ QWebEngineCertificateErrorDerived
  #  behind a cute one, and removes it by this ritual.
  __delete_ritual__ = 'ritual_ZN33QWebEngineCertificateErrorDerivedD1Ev'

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

  def __copy__(self) -> QWebEngineCertificateErrorDerived:
    """
    Gives a new QWebEngineCertificateErrorDerived made by Qt's copy
    constructor: a C++ QWebEngineCertificateErrorDerived of its own, which
    Python owns, holding what this one holds.
    """
    return QWebEngineCertificateErrorDerived(self)

  def __deepcopy__(self, memo: dict) -> QWebEngineCertificateErrorDerived:
    """As '__copy__': C++ copies a QWebEngineCertificateErrorDerived whole."""
    return QWebEngineCertificateErrorDerived(self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload()
  def __init__(self) -> None:
    """
    Notes what was given, for Qt's
    'QWebEngineCertificateErrorDerived::QWebEngineCertificateErrorDerived()',
    which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qwebenginecertificateerrorderived.html
    """
    #  QWebEngineCertificateErrorDerived::QWebEngineCertificateErrorDerived()
    self._noteCreation(
        QWebEngineCertificateErrorDerived, lambda: Rituals.callFrom(
            'QtWebEngineQuick',
            'ritual_ZN33QWebEngineCertificateErrorDerivedC1Ev',
        ))

  @overload(THIS)
  def __init__(self, other: QWebEngineCertificateErrorDerived) -> None:
    """
    Notes what was given, for Qt's
    'QWebEngineCertificateErrorDerived::QWebEngineCertificateErrorDerived(
    const QWebEngineCertificateErrorDerived &other)', which is called at the
    first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qwebenginecertificateerrorderived.html

    Parameters
    ----------

    other : QWebEngineCertificateErrorDerived
      Passed on as a value: Qt reads the C++
      QWebEngineCertificateErrorDerived, which stays Python's own.
    """
    #  QWebEngineCertificateErrorDerived::
    #      QWebEngineCertificateErrorDerived(const
    #      QWebEngineCertificateErrorDerived &other)
    self._noteCreation(
        QWebEngineCertificateErrorDerived, lambda: Rituals.callFrom(
            'QtWebEngineQuick',
            'ritual_ZN33QWebEngineCertificateErrorDerivedC1ERKS_',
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
