"""
QQuickProfilerSceneGraphData binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtQuick/6.12.0/QtQuick/private/qquickprofiler_p.h, Qt 6.12.0. Changes made
#  here are lost.
#
#  Qt means QQuickProfilerSceneGraphData to be private: it declares the class
#  in a header it calls private. cutienator does not care. Qt hands objects
#  of the class out all the same, and a class we are handed is a class we
#  have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.dispatch import overload

from ..occult import Rituals
from ..QtQml import QQmlProfilerDefinitions

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Never


class QQuickProfilerSceneGraphData(QQmlProfilerDefinitions):
  """
  The cute side of Qt's QQuickProfilerSceneGraphData: a plain Python object
  standing in front of one C++ QQuickProfilerSceneGraphData.

  It is built on the cute 'QQmlProfilerDefinitions', as Qt's
  QQuickProfilerSceneGraphData is built on Qt's QQmlProfilerDefinitions, and
  has everything that class has.

  C++ hands a QQuickProfilerSceneGraphData around as a copy, so every C++
  QQuickProfilerSceneGraphData behind a cute one is Python's own: it is
  removed, by the ritual named in '__delete_ritual__', when the cute object
  goes.

  What exists
  -----------

  No function of Qt's QQuickProfilerSceneGraphData yet. It can be made from
  Python, in 2 ways; see '__init__'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QQuickProfilerSceneGraphData::~QQuickProfilerSceneGraphData()': the
    destructor: Python removes its C++ QQuickProfilerSceneGraphData by it,
    and has no other use for it.

  What has no ritual
  ------------------

  1 of the 4 functions Qt declares: 1 a template.

  What to expect
  --------------

  - The C++ QQuickProfilerSceneGraphData is created at the first use, not by
    'QQuickProfilerSceneGraphData(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a QQuickProfilerSceneGraphData back gives a copy the
    ritual made for Python, in a new cute QQuickProfilerSceneGraphData.
  - Each name of Qt's QQuickProfilerSceneGraphData that has no cute function
    yet, 'timings', holds a function that raises 'NotImplementedError', and
    its docstring says why.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QQuickProfilerSceneGraphData'

  #  Qt's '~QQuickProfilerSceneGraphData()'. Naming it makes this a value
  #  class: Python owns every C++ QQuickProfilerSceneGraphData behind a cute
  #  one, and removes it by this ritual.
  __delete_ritual__ = 'ritual_ZN28QQuickProfilerSceneGraphDataD1Ev'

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

  def __copy__(self) -> QQuickProfilerSceneGraphData:
    """
    Gives a new QQuickProfilerSceneGraphData made by Qt's copy constructor: a
    C++ QQuickProfilerSceneGraphData of its own, which Python owns, holding
    what this one holds.
    """
    return QQuickProfilerSceneGraphData(self)

  def __deepcopy__(self, memo: dict) -> QQuickProfilerSceneGraphData:
    """As '__copy__': C++ copies a QQuickProfilerSceneGraphData whole."""
    return QQuickProfilerSceneGraphData(self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload()
  def __init__(self) -> None:
    """
    Notes what was given, for Qt's
    'QQuickProfilerSceneGraphData::QQuickProfilerSceneGraphData()', which is
    called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickprofilerscenegraphdata.html
    """
    #  QQuickProfilerSceneGraphData::QQuickProfilerSceneGraphData()
    self._noteCreation(
        QQuickProfilerSceneGraphData, lambda: Rituals.callFrom(
            'QtQuick', 'ritual_ZN28QQuickProfilerSceneGraphDataC1Ev',
        ))

  @overload(THIS)
  def __init__(self, other: QQuickProfilerSceneGraphData) -> None:
    """
    Notes what was given, for Qt's
    'QQuickProfilerSceneGraphData::QQuickProfilerSceneGraphData(const
    QQuickProfilerSceneGraphData &other)', which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickprofilerscenegraphdata.html

    Parameters
    ----------

    other : QQuickProfilerSceneGraphData
      Passed on as a value: Qt reads the C++ QQuickProfilerSceneGraphData,
      which stays Python's own.
    """
    #  QQuickProfilerSceneGraphData::QQuickProfilerSceneGraphData(const
    #      QQuickProfilerSceneGraphData &other)
    self._noteCreation(
        QQuickProfilerSceneGraphData, lambda: Rituals.callFrom(
            'QtQuick', 'ritual_ZN28QQuickProfilerSceneGraphDataC1ERKS_',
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

  @staticmethod
  def timings(*__, **_) -> Never:
    """
    Qt's 'QQuickProfilerSceneGraphData::timings': a template: a pattern and
    no single function.
    """
    raise NotImplementedError(
        "'QQuickProfilerSceneGraphData.timings' has no cute function yet. "
        "Qt's 'QQuickProfilerSceneGraphData::timings': a template: a "
        "pattern and no single function.")
