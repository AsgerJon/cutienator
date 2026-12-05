"""
QOpenGLContextVersionFunctionHelper binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtGui/6.12.0/QtGui/private/qopenglcontext_p.h, Qt 6.12.0. Changes made
#  here are lost.
#
#  Qt means QOpenGLContextVersionFunctionHelper to be private: it declares
#  the class in a header it calls private. cutienator does not care. Qt hands
#  objects of the class out all the same, and a class we are handed is a
#  class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.dispatch import overload

from ..cute import CuteMixin, MetaCute
from ..occult import Rituals


class QOpenGLContextVersionFunctionHelper(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's QOpenGLContextVersionFunctionHelper: a plain Python
  object standing in front of one C++ QOpenGLContextVersionFunctionHelper.

  C++ hands a QOpenGLContextVersionFunctionHelper around as a copy, so every
  C++ QOpenGLContextVersionFunctionHelper behind a cute one is Python's own:
  it is removed, by the ritual named in '__delete_ritual__', when the cute
  object goes.

  What exists
  -----------

  No function of Qt's QOpenGLContextVersionFunctionHelper yet. It can be made
  from Python, in 2 ways; see '__init__'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QOpenGLContextVersionFunctionHelper::
    ~QOpenGLContextVersionFunctionHelper()': the destructor: Python removes
    its C++ QOpenGLContextVersionFunctionHelper by it, and has no other use
    for it.

  What to expect
  --------------

  - The C++ QOpenGLContextVersionFunctionHelper is created at the first use,
    not by 'QOpenGLContextVersionFunctionHelper(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a QOpenGLContextVersionFunctionHelper back gives a copy
    the ritual made for Python, in a new cute
    QOpenGLContextVersionFunctionHelper.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QOpenGLContextVersionFunctionHelper'

  #  Qt's '~QOpenGLContextVersionFunctionHelper()'. Naming it makes this a
  #  value class: Python owns every C++ QOpenGLContextVersionFunctionHelper
  #  behind a cute one, and removes it by this ritual.
  __delete_ritual__ = 'ritual_ZN35QOpenGLContextVersionFunctionHelperD1Ev'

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

  def __copy__(self) -> QOpenGLContextVersionFunctionHelper:
    """
    Gives a new QOpenGLContextVersionFunctionHelper made by Qt's copy
    constructor: a C++ QOpenGLContextVersionFunctionHelper of its own, which
    Python owns, holding what this one holds.
    """
    return QOpenGLContextVersionFunctionHelper(self)

  def __deepcopy__(self, memo: dict) -> QOpenGLContextVersionFunctionHelper:
    """As '__copy__': C++ copies a QOpenGLContextVersionFunctionHelper whole."""
    return QOpenGLContextVersionFunctionHelper(self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload()
  def __init__(self) -> None:
    """
    Notes what was given, for Qt's 'QOpenGLContextVersionFunctionHelper::
    QOpenGLContextVersionFunctionHelper()', which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglcontextversionfunctionhelper.html
    """
    #  QOpenGLContextVersionFunctionHelper::
    #      QOpenGLContextVersionFunctionHelper()
    self._noteCreation(
        QOpenGLContextVersionFunctionHelper, lambda: Rituals.callFrom(
            'QtGui', 'ritual_ZN35QOpenGLContextVersionFunctionHelperC1Ev',
        ))

  @overload(THIS)
  def __init__(self, other: QOpenGLContextVersionFunctionHelper) -> None:
    """
    Notes what was given, for Qt's 'QOpenGLContextVersionFunctionHelper::
    QOpenGLContextVersionFunctionHelper(const
    QOpenGLContextVersionFunctionHelper &other)', which is called at the
    first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qopenglcontextversionfunctionhelper.html

    Parameters
    ----------

    other : QOpenGLContextVersionFunctionHelper
      Passed on as a value: Qt reads the C++
      QOpenGLContextVersionFunctionHelper, which stays Python's own.
    """
    #  QOpenGLContextVersionFunctionHelper::
    #      QOpenGLContextVersionFunctionHelper(const
    #      QOpenGLContextVersionFunctionHelper &other)
    self._noteCreation(
        QOpenGLContextVersionFunctionHelper, lambda: Rituals.callFrom(
            'QtGui', 'ritual_ZN35QOpenGLContextVersionFunctionHelperC1ERKS_',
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
