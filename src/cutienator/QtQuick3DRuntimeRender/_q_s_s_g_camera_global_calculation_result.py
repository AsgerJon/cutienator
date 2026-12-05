"""
QSSGCameraGlobalCalculationResult binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtQuick3DRuntimeRender/6.12.0/QtQuick3DRuntimeRender/private/qssgrendercamera_p.h,
#  Qt 6.12.0. Changes made here are lost.
#
#  Qt means QSSGCameraGlobalCalculationResult to be private: it declares the
#  class in a header it calls private. cutienator does not care. Qt hands
#  objects of the class out all the same, and a class we are handed is a
#  class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.waitaminute import TypeException

from ..cute import CuteMixin, MetaCute
from ..occult import Rituals


class QSSGCameraGlobalCalculationResult(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's QSSGCameraGlobalCalculationResult: a plain Python
  object standing in front of one C++ QSSGCameraGlobalCalculationResult.

  C++ hands a QSSGCameraGlobalCalculationResult around as a copy, so every
  C++ QSSGCameraGlobalCalculationResult behind a cute one is Python's own: it
  is removed, by the ritual named in '__delete_ritual__', when the cute
  object goes.

  What exists
  -----------

  No function of Qt's QSSGCameraGlobalCalculationResult yet. It can be made
  from Python, in 2 ways; see '__init__'. The data members of Qt's
  QSSGCameraGlobalCalculationResult that Python can read are attributes, 2 in
  all: 'm_wasDirty', 'm_computeFrustumSucceeded'; see the section
  'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's
    'QSSGCameraGlobalCalculationResult::~QSSGCameraGlobalCalculationResult(
    )': the destructor: Python removes its C++
    QSSGCameraGlobalCalculationResult by it, and has no other use for it.

  What to expect
  --------------

  - The C++ QSSGCameraGlobalCalculationResult is created at the first use,
    not by 'QSSGCameraGlobalCalculationResult(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a QSSGCameraGlobalCalculationResult back gives a copy
    the ritual made for Python, in a new cute
    QSSGCameraGlobalCalculationResult.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QSSGCameraGlobalCalculationResult'

  #  Qt's '~QSSGCameraGlobalCalculationResult()'. Naming it makes this a
  #  value class: Python owns every C++ QSSGCameraGlobalCalculationResult
  #  behind a cute one, and removes it by this ritual.
  __delete_ritual__ = 'ritual_ZN33QSSGCameraGlobalCalculationResultD1Ev'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QSSGCameraGlobalCalculationResult, each read
  #  and written by rituals of its own. A member that is a value of a class
  #  is read in place: what reading it gives stands for the member itself, so
  #  a change made through it changes this object, as in C++. One that cannot
  #  be changed has no function writing it, and writing it is refused.
  m_wasDirty = Field()
  m_computeFrustumSucceeded = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_wasDirty.GET
  def _getM_wasDirty(self) -> bool:
    """
    Reads Qt's data member 'bool
    QSSGCameraGlobalCalculationResult::m_wasDirty'.
    """
    #  reads the data member bool
    #      QSSGCameraGlobalCalculationResult::m_wasDirty
    return self.uglySide.call(
        'ritual_get_33QSSGCameraGlobalCalculationResult10m_wasDirty',
    )

  @m_computeFrustumSucceeded.GET
  def _getM_computeFrustumSucceeded(self) -> bool:
    """
    Reads Qt's data member 'bool
    QSSGCameraGlobalCalculationResult::m_computeFrustumSucceeded'.
    """
    #  reads the data member bool
    #      QSSGCameraGlobalCalculationResult::m_computeFrustumSucceeded
    return self.uglySide.call(
        'ritual_get_33QSSGCameraGlobalCalculationResult25m_computeFrustumSu'
        'cceeded',
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_wasDirty.SET
  def _setM_wasDirty(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool
    QSSGCameraGlobalCalculationResult::m_wasDirty'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('m_wasDirty', value, bool)
    #  writes the data member bool
    #      QSSGCameraGlobalCalculationResult::m_wasDirty
    self.uglySide.call(
        'ritual_set_33QSSGCameraGlobalCalculationResult10m_wasDirty', value,
    )

  @m_computeFrustumSucceeded.SET
  def _setM_computeFrustumSucceeded(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool
    QSSGCameraGlobalCalculationResult::m_computeFrustumSucceeded'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('m_computeFrustumSucceeded', value, bool)
    #  writes the data member bool
    #      QSSGCameraGlobalCalculationResult::m_computeFrustumSucceeded
    self.uglySide.call(
        'ritual_set_33QSSGCameraGlobalCalculationResult25m_computeFrustumSu'
        'cceeded',
        value,
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __copy__(self) -> QSSGCameraGlobalCalculationResult:
    """
    Gives a new QSSGCameraGlobalCalculationResult made by Qt's copy
    constructor: a C++ QSSGCameraGlobalCalculationResult of its own, which
    Python owns, holding what this one holds.
    """
    return QSSGCameraGlobalCalculationResult(self)

  def __deepcopy__(self, memo: dict) -> QSSGCameraGlobalCalculationResult:
    """As '__copy__': C++ copies a QSSGCameraGlobalCalculationResult whole."""
    return QSSGCameraGlobalCalculationResult(self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload()
  def __init__(self) -> None:
    """
    Notes what was given, for Qt's
    'QSSGCameraGlobalCalculationResult::QSSGCameraGlobalCalculationResult()',
    which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qssgcameraglobalcalculationresult.html
    """
    #  QSSGCameraGlobalCalculationResult::QSSGCameraGlobalCalculationResult()
    self._noteCreation(
        QSSGCameraGlobalCalculationResult, lambda: Rituals.callFrom(
            'QtQuick3DRuntimeRender',
            'ritual_ZN33QSSGCameraGlobalCalculationResultC1Ev',
        ))

  @overload(THIS)
  def __init__(self, other: QSSGCameraGlobalCalculationResult) -> None:
    """
    Notes what was given, for Qt's
    'QSSGCameraGlobalCalculationResult::QSSGCameraGlobalCalculationResult(
    const QSSGCameraGlobalCalculationResult &other)', which is called at the
    first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qssgcameraglobalcalculationresult.html

    Parameters
    ----------

    other : QSSGCameraGlobalCalculationResult
      Passed on as a value: Qt reads the C++
      QSSGCameraGlobalCalculationResult, which stays Python's own.
    """
    #  QSSGCameraGlobalCalculationResult::
    #      QSSGCameraGlobalCalculationResult(const
    #      QSSGCameraGlobalCalculationResult &other)
    self._noteCreation(
        QSSGCameraGlobalCalculationResult, lambda: Rituals.callFrom(
            'QtQuick3DRuntimeRender',
            'ritual_ZN33QSSGCameraGlobalCalculationResultC1ERKS_',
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
