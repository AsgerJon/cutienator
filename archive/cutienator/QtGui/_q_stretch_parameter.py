"""
QStretchParameter binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtGui/6.12.0/QtGui/private/qgridlayoutengine_p.h, Qt 6.12.0. Changes made
#  here are lost.
#
#  Qt means QStretchParameter to be private: it declares the class in a
#  header it calls private. cutienator does not care. Qt hands objects of the
#  class out all the same, and a class we are handed is a class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.dispatch import overload

from ..cute import CuteMixin, MetaCute
from ..occult import Rituals
from ..QtCore import QList


class QStretchParameter(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's QStretchParameter: a plain Python object standing in
  front of one C++ QStretchParameter.

  C++ hands a QStretchParameter around as a copy, so every C++
  QStretchParameter behind a cute one is Python's own: it is removed, by the
  ritual named in '__delete_ritual__', when the cute object goes.

  What exists
  -----------

  No function of Qt's QStretchParameter yet. It can be made from Python, in 2
  ways; see '__init__'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QStretchParameter::~QStretchParameter()': the destructor: Python
    removes its C++ QStretchParameter by it, and has no other use for it.

  What to expect
  --------------

  - The C++ QStretchParameter is created at the first use, not by
    'QStretchParameter(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a QStretchParameter back gives a copy the ritual made
    for Python, in a new cute QStretchParameter.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QStretchParameter'

  #  Qt's '~QStretchParameter()'. Naming it makes this a value class: Python
  #  owns every C++ QStretchParameter behind a cute one, and removes it by
  #  this ritual.
  __delete_ritual__ = 'ritual_ZN17QStretchParameterD1Ev'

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

  def __copy__(self) -> QStretchParameter:
    """
    Gives a new QStretchParameter made by Qt's copy constructor: a C++
    QStretchParameter of its own, which Python owns, holding what this one
    holds.
    """
    return QStretchParameter(self)

  def __deepcopy__(self, memo: dict) -> QStretchParameter:
    """As '__copy__': C++ copies a QStretchParameter whole."""
    return QStretchParameter(self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload()
  def __init__(self) -> None:
    """
    Notes what was given, for Qt's 'QStretchParameter::QStretchParameter()',
    which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qstretchparameter.html#QStretchParameter
    """
    #  QStretchParameter::QStretchParameter()
    self._noteCreation(QStretchParameter, lambda: Rituals.callFrom(
        'QtGui', 'ritual_ZN17QStretchParameterC1Ev',
    ))

  @overload(THIS)
  def __init__(self, other: QStretchParameter) -> None:
    """
    Notes what was given, for Qt's
    'QStretchParameter::QStretchParameter(const QStretchParameter &other)',
    which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qstretchparameter.html#QStretchParameter

    Parameters
    ----------

    other : QStretchParameter
      Passed on as a value: Qt reads the C++ QStretchParameter, which stays
      Python's own.
    """
    #  QStretchParameter::QStretchParameter(const QStretchParameter &other)
    self._noteCreation(QStretchParameter, lambda: Rituals.callFrom(
        'QtGui', 'ritual_ZN17QStretchParameterC1ERKS_', self._valueOf(other),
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


#  Qt's 'QList<QStretchParameter>': the list of QStretchParameter, which
#  'QList[QStretchParameter]' gives. It is made here, so that there is one as
#  soon as there can be a QStretchParameter.
QList.createSpecialization(
    QStretchParameter, 'value',
    make='ritual_list_make_QStretchParameter',
    add='ritual_list_add_QStretchParameter',
    size='ritual_list_size_QStretchParameter',
    at='ritual_list_at_QStretchParameter',
    drop='ritual_list_drop_QStretchParameter',
)
