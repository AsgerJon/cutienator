"""
Qt3DCore::QUrlHelper binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  Qt3DCore/6.12.0/Qt3DCore/private/qurlhelper_p.h, Qt 6.12.0. Changes made
#  here are lost.
#
#  Qt means Qt3DCore::QUrlHelper to be private: it declares the class in a
#  header it calls private. cutienator does not care. Qt hands objects of the
#  class out all the same, and a class we are handed is a class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.dispatch import overload

from ..cute import CuteMixin, MetaCute, WAIT
from ..occult import Rituals

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from ..QtCore import QUrl
else:
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  QUrl = WAIT['QUrl']


class QUrlHelper(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's Qt3DCore::QUrlHelper: a plain Python object standing
  in front of one C++ Qt3DCore::QUrlHelper.

  C++ hands a Qt3DCore::QUrlHelper around as a copy, so every C++
  Qt3DCore::QUrlHelper behind a cute one is Python's own: it is removed, by
  the ritual named in '__delete_ritual__', when the cute object goes.

  What exists
  -----------

  Every function of Qt's Qt3DCore::QUrlHelper that has a ritual and that
  Python can call so far, 1 name in all: 'urlToLocalFileOrQrc'. It can be
  made from Python, in 2 ways; see '__init__'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'Qt3DCore::QUrlHelper::~QUrlHelper()': the destructor: Python
    removes its C++ Qt3DCore::QUrlHelper by it, and has no other use for it.

  What to expect
  --------------

  - The C++ Qt3DCore::QUrlHelper is created at the first use, not by
    'Qt3DCore::QUrlHelper(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a Qt3DCore::QUrlHelper back gives a copy the ritual
    made for Python, in a new cute Qt3DCore::QUrlHelper.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @staticmethod
  @overload(QUrl)
  def urlToLocalFileOrQrc(url: QUrl) -> str:
    """
    Calls Qt's 'QString Qt3DCore::QUrlHelper::urlToLocalFileOrQrc(const QUrl
    &url)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3dcore-qurlhelper.html#urlToLocalFileOrQrc

    Parameters
    ----------

    url : QUrl
      Passed on as a value: Qt reads the C++ QUrl, which stays Python's own.

    Returns
    -------

    str
      The text Qt gave back.
    """
    #  QString Qt3DCore::QUrlHelper::urlToLocalFileOrQrc(const QUrl &url)
    return Rituals.callFrom(
        'Qt3DCore',
        'ritual_ZN8Qt3DCore10QUrlHelper19urlToLocalFileOrQrcERK4QUrl',
        CuteMixin._valueOf(url),
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'Qt3DCore::QUrlHelper'

  #  Qt's '~Qt3DCore::QUrlHelper()'. Naming it makes this a value class:
  #  Python owns every C++ Qt3DCore::QUrlHelper behind a cute one, and
  #  removes it by this ritual.
  __delete_ritual__ = 'ritual_ZN8Qt3DCore10QUrlHelperD1Ev'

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

  def __copy__(self) -> QUrlHelper:
    """
    Gives a new Qt3DCore::QUrlHelper made by Qt's copy constructor: a C++
    Qt3DCore::QUrlHelper of its own, which Python owns, holding what this one
    holds.
    """
    return QUrlHelper(self)

  def __deepcopy__(self, memo: dict) -> QUrlHelper:
    """As '__copy__': C++ copies a Qt3DCore::QUrlHelper whole."""
    return QUrlHelper(self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload()
  def __init__(self) -> None:
    """
    Notes what was given, for Qt's 'Qt3DCore::QUrlHelper::QUrlHelper()',
    which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3dcore-qurlhelper.html#QUrlHelper
    """
    #  Qt3DCore::QUrlHelper::QUrlHelper()
    self._noteCreation(QUrlHelper, lambda: Rituals.callFrom(
        'Qt3DCore', 'ritual_ZN8Qt3DCore10QUrlHelperC1Ev',
    ))

  @overload(THIS)
  def __init__(self, other: QUrlHelper) -> None:
    """
    Notes what was given, for Qt's 'Qt3DCore::QUrlHelper::QUrlHelper(const
    Qt3DCore::QUrlHelper &other)', which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3dcore-qurlhelper.html#QUrlHelper

    Parameters
    ----------

    other : QUrlHelper
      Passed on as a value: Qt reads the C++ Qt3DCore::QUrlHelper, which
      stays Python's own.
    """
    #  Qt3DCore::QUrlHelper::QUrlHelper(const Qt3DCore::QUrlHelper &other)
    self._noteCreation(QUrlHelper, lambda: Rituals.callFrom(
        'Qt3DCore', 'ritual_ZN8Qt3DCore10QUrlHelperC1ERKS0_',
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
