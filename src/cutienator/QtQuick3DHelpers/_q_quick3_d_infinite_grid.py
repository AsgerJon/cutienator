"""
QQuick3DInfiniteGrid binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtQuick3DHelpers/6.12.0/QtQuick3DHelpers/private/infinitegrid_p.h, Qt
#  6.12.0. Changes made here are lost.
#
#  Qt means QQuick3DInfiniteGrid to be private: it declares the class in a
#  header it calls private. cutienator does not care. Qt hands objects of the
#  class out all the same, and a class we are handed is a class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.waitaminute import TypeException

from ..cute import CuteMixin
from ..occult import Rituals
from ..QtCore import QObject
from ..QtQml import QQmlParserStatus

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Optional

  from ..QtCore import QMetaObject

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class QQuick3DInfiniteGrid(QObject, QQmlParserStatus):
  """
  The cute side of Qt's QQuick3DInfiniteGrid: a plain Python object standing
  in front of one C++ QQuick3DInfiniteGrid.

  It is built on the cute 'QObject', as Qt's QQuick3DInfiniteGrid is built on
  Qt's QObject, and has everything that class has. It is built on the cute
  'QQmlParserStatus' as well, as Qt's QQuick3DInfiniteGrid is built on Qt's
  QQmlParserStatus too, and has everything that class has.

  What exists
  -----------

  Every function of Qt's QQuick3DInfiniteGrid that has a ritual and that
  Python can call so far, 14 names in all: 'metaObject', 'tr', 'visible',
  'setVisible', 'gridInterval', 'setGridInterval', 'componentComplete',
  'classBegin', 'gridAxes', 'setGridAxes', 'visibleChanged',
  'gridIntervalChanged', 'gridAxesChanged', 'updateGridFlags'. It can be made
  from Python, in 1 way; see '__init__'. The data members of Qt's
  QQuick3DInfiniteGrid that Python can read are attributes, 5 in all:
  'm_visible', 'm_gridInterval', 'm_sceneEnv', 'm_componentComplete',
  'm_gridAxes'; see the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'void *QQuick3DInfiniteGrid::qt_metacast(const char *a0)': one of
    Qt's own inner workings.
  - Qt's 'int QQuick3DInfiniteGrid::qt_metacall(QMetaObject::Call a0, int a1,
    void **a2)': one of Qt's own inner workings.
  - Qt's 'QQuick3DInfiniteGrid::~QQuick3DInfiniteGrid()': the destructor:
    Python never removes a C++ QQuick3DInfiniteGrid.

  What has no ritual
  ------------------

  2 of the 20 functions Qt declares: 2 not a gap.

  What to expect
  --------------

  - The C++ QQuick3DInfiniteGrid is created at the first use, not by
    'QQuick3DInfiniteGrid(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++ QQuick3DInfiniteGrid.
  - Qt tells when it has removed the C++ QQuick3DInfiniteGrid. Every call on
    the cute object, and every use of it as an argument, then raises
    'RuntimeError', and nothing reaches C++.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @staticmethod
  @overload(str)
  @overload(NoneType)
  @overload(str, str)
  @overload(str, NoneType)
  @overload(NoneType, str)
  @overload(NoneType, NoneType)
  @overload(str, str, int)
  @overload(str, NoneType, int)
  @overload(NoneType, str, int)
  @overload(NoneType, NoneType, int)
  def tr(s: Optional[str], c: Optional[str] = None, n: int = -1) -> str:
    """
    Calls Qt's 'QString QQuick3DInfiniteGrid::tr(const char *s, const char
    *c, int n)'.

    Qt's own words: https://doc.qt.io/qt-6/qquick3dinfinitegrid.html#tr

    Parameters
    ----------

    s : Optional[str]
      Passed on as the bytes of the text. None is passed on as no text.

    c : Optional[str]
      Passed on as the bytes of the text. None is passed on as no text. May
      be left out, as in Qt: it is then None.

    n : int
      Passed on as it is. May be left out, as in Qt: it is then -1.

    Returns
    -------

    str
      The text Qt gave back.
    """
    #  QString QQuick3DInfiniteGrid::tr(const char *s, const char *c, int n)
    return Rituals.callFrom(
        'QtQuick3DHelpers', 'ritual_ZN20QQuick3DInfiniteGrid2trEPKcS1_i',
        CuteMixin._bytesOf(s), CuteMixin._bytesOf(c), n,
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QQuick3DInfiniteGrid'
  #  The signals Qt declares in QQuick3DInfiniteGrid, by name; 'MetaCute'
  #  makes each a 'Signal'.
  __qt_signals__ = (
      'visibleChanged', 'gridIntervalChanged', 'gridAxesChanged',
  )

  #  Qt's QQuick3DInfiniteGrid is built on more than one class. The part of a
  #  C++ QQuick3DInfiniteGrid that belongs to a class after the first begins
  #  somewhere inside the object, and the ritual named for that class gives
  #  where; see 'CuteMixin._addressAs'.
  __cast_rituals__ = {
      'QQmlParserStatus':
          'ritual_cast_QQuick3DInfiniteGrid_QQmlParserStatus',
  }

  #  A C++ QQuick3DInfiniteGrid Python makes is of a Cute++ class, in which
  #  Python can take functions over. This ritual hands one over; see
  #  'CuteMixin._takeOver'.
  __take_ritual__ = 'ritual_take_QQuick3DInfiniteGrid'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QQuick3DInfiniteGrid, each read and written by
  #  rituals of its own. A member that is a value of a class is read in
  #  place: what reading it gives stands for the member itself, so a change
  #  made through it changes this object, as in C++. One that cannot be
  #  changed has no function writing it, and writing it is refused.
  m_visible = Field()
  m_gridInterval = Field()
  m_sceneEnv = Field()
  m_componentComplete = Field()
  m_gridAxes = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_visible.GET
  def _getM_visible(self) -> bool:
    """
    Reads Qt's data member 'bool QQuick3DInfiniteGrid::m_visible'.
    """
    #  reads the data member bool QQuick3DInfiniteGrid::m_visible
    return self.uglySide.call('ritual_get_20QQuick3DInfiniteGrid9m_visible')

  @m_gridInterval.GET
  def _getM_gridInterval(self) -> float:
    """
    Reads Qt's data member 'float QQuick3DInfiniteGrid::m_gridInterval'.
    """
    #  reads the data member float QQuick3DInfiniteGrid::m_gridInterval
    return self.uglySide.call(
        'ritual_get_20QQuick3DInfiniteGrid14m_gridInterval',
    )

  @m_sceneEnv.GET
  def _getM_sceneEnv(self) -> Optional[QQuick3DSceneEnvironment]:
    """
    Reads Qt's data member 'QQuick3DSceneEnvironment *
    QQuick3DInfiniteGrid::m_sceneEnv'.
    """
    #  reads the data member QQuick3DSceneEnvironment *
    #      QQuick3DInfiniteGrid::m_sceneEnv
    address = self.uglySide.call(
        'ritual_get_20QQuick3DInfiniteGrid10m_sceneEnv',
    )
    from ..QtQuick3D import QQuick3DSceneEnvironment
    return QQuick3DSceneEnvironment._cuteAt(address)

  @m_componentComplete.GET
  def _getM_componentComplete(self) -> bool:
    """
    Reads Qt's data member 'bool QQuick3DInfiniteGrid::m_componentComplete'.
    """
    #  reads the data member bool QQuick3DInfiniteGrid::m_componentComplete
    return self.uglySide.call(
        'ritual_get_20QQuick3DInfiniteGrid19m_componentComplete',
    )

  @m_gridAxes.GET
  def _getM_gridAxes(self) -> bool:
    """
    Reads Qt's data member 'bool QQuick3DInfiniteGrid::m_gridAxes'.
    """
    #  reads the data member bool QQuick3DInfiniteGrid::m_gridAxes
    return self.uglySide.call(
        'ritual_get_20QQuick3DInfiniteGrid10m_gridAxes',
    )

  def metaObject(self) -> Optional[QMetaObject]:
    """
    Calls Qt's 'const QMetaObject *QQuick3DInfiniteGrid::metaObject() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquick3dinfinitegrid.html#metaObject

    Returns
    -------

    Optional[QMetaObject]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  const QMetaObject *QQuick3DInfiniteGrid::metaObject() const
    address = self.uglySide.call(
        'ritual_ZNK20QQuick3DInfiniteGrid10metaObjectEv',
    )
    from ..QtCore import QMetaObject
    return QMetaObject._cuteAt(address)

  def visible(self) -> bool:
    """
    Calls Qt's 'bool QQuick3DInfiniteGrid::visible() const'.

    Qt's own words: https://doc.qt.io/qt-6/qquick3dinfinitegrid.html#visible
    """
    #  bool QQuick3DInfiniteGrid::visible() const
    return self.uglySide.call('ritual_ZNK20QQuick3DInfiniteGrid7visibleEv')

  def gridInterval(self) -> float:
    """
    Calls Qt's 'float QQuick3DInfiniteGrid::gridInterval() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquick3dinfinitegrid.html#gridInterval
    """
    #  float QQuick3DInfiniteGrid::gridInterval() const
    return self.uglySide.call(
        'ritual_ZNK20QQuick3DInfiniteGrid12gridIntervalEv',
    )

  def gridAxes(self) -> bool:
    """
    Calls Qt's 'bool QQuick3DInfiniteGrid::gridAxes() const'.

    Qt's own words: https://doc.qt.io/qt-6/qquick3dinfinitegrid.html#gridAxes
    """
    #  bool QQuick3DInfiniteGrid::gridAxes() const
    return self.uglySide.call('ritual_ZNK20QQuick3DInfiniteGrid8gridAxesEv')

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_visible.SET
  def _setM_visible(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool QQuick3DInfiniteGrid::m_visible'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('m_visible', value, bool)
    #  writes the data member bool QQuick3DInfiniteGrid::m_visible
    self.uglySide.call('ritual_set_20QQuick3DInfiniteGrid9m_visible', value)

  @m_gridInterval.SET
  def _setM_gridInterval(self, value: float) -> None:
    """
    Writes Qt's data member 'float QQuick3DInfiniteGrid::m_gridInterval'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (int, float)):
      raise TypeException('m_gridInterval', value, int, float)
    #  writes the data member float QQuick3DInfiniteGrid::m_gridInterval
    self.uglySide.call(
        'ritual_set_20QQuick3DInfiniteGrid14m_gridInterval', value,
    )

  @m_sceneEnv.SET
  def _setM_sceneEnv(self, value: QQuick3DSceneEnvironment) -> None:
    """
    Writes Qt's data member 'QQuick3DSceneEnvironment *
    QQuick3DInfiniteGrid::m_sceneEnv'. Anything but what the member holds is
    refused with 'TypeException'.
    """
    from ..QtQuick3D import QQuick3DSceneEnvironment
    if not isinstance(value, (QQuick3DSceneEnvironment, NoneType)):
      raise TypeException(
          'm_sceneEnv', value, QQuick3DSceneEnvironment, NoneType)
    #  writes the data member QQuick3DSceneEnvironment *
    #      QQuick3DInfiniteGrid::m_sceneEnv
    self.uglySide.call(
        'ritual_set_20QQuick3DInfiniteGrid10m_sceneEnv',
        self._addressOf(value),
    )

  @m_componentComplete.SET
  def _setM_componentComplete(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool QQuick3DInfiniteGrid::m_componentComplete'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('m_componentComplete', value, bool)
    #  writes the data member bool QQuick3DInfiniteGrid::m_componentComplete
    self.uglySide.call(
        'ritual_set_20QQuick3DInfiniteGrid19m_componentComplete', value,
    )

  @m_gridAxes.SET
  def _setM_gridAxes(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool QQuick3DInfiniteGrid::m_gridAxes'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('m_gridAxes', value, bool)
    #  writes the data member bool QQuick3DInfiniteGrid::m_gridAxes
    self.uglySide.call(
        'ritual_set_20QQuick3DInfiniteGrid10m_gridAxes', value,
    )

  @overload(bool)
  def setVisible(self, newVisible: bool) -> None:
    """
    Calls Qt's 'void QQuick3DInfiniteGrid::setVisible(bool newVisible)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquick3dinfinitegrid.html#setVisible

    Parameters
    ----------

    newVisible : bool
      Passed on as it is.
    """
    #  void QQuick3DInfiniteGrid::setVisible(bool newVisible)
    self.uglySide.call(
        'ritual_ZN20QQuick3DInfiniteGrid10setVisibleEb', newVisible,
    )

  @overload(float)
  def setGridInterval(self, newGridInterval: float) -> None:
    """
    Calls Qt's 'void QQuick3DInfiniteGrid::setGridInterval(float
    newGridInterval)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquick3dinfinitegrid.html#setGridInterval

    Parameters
    ----------

    newGridInterval : float
      Passed on as it is.
    """
    #  void QQuick3DInfiniteGrid::setGridInterval(float newGridInterval)
    self.uglySide.call(
        'ritual_ZN20QQuick3DInfiniteGrid15setGridIntervalEf',
        newGridInterval,
    )

  @overload(bool)
  def setGridAxes(self, newGridAxes: bool) -> None:
    """
    Calls Qt's 'void QQuick3DInfiniteGrid::setGridAxes(bool newGridAxes)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquick3dinfinitegrid.html#setGridAxes

    Parameters
    ----------

    newGridAxes : bool
      Passed on as it is.
    """
    #  void QQuick3DInfiniteGrid::setGridAxes(bool newGridAxes)
    self.uglySide.call(
        'ritual_ZN20QQuick3DInfiniteGrid11setGridAxesEb', newGridAxes,
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload()
  def __init__(self) -> None:
    """
    Notes what was given, for Qt's
    'QQuick3DInfiniteGrid::QQuick3DInfiniteGrid()', which is called at the
    first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qquick3dinfinitegrid.html#QQuick3DInfiniteGrid
    """
    #  QQuick3DInfiniteGrid::QQuick3DInfiniteGrid()
    self._noteCreation(QQuick3DInfiniteGrid, lambda: Rituals.callFrom(
        'QtQuick3DHelpers', 'ritual_ZN20QQuick3DInfiniteGridC1Ev',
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

  def componentComplete(self) -> None:
    """
    Calls Qt's 'void QQuick3DInfiniteGrid::componentComplete()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquick3dinfinitegrid.html#componentComplete
    """
    #  void QQuick3DInfiniteGrid::componentComplete()
    ritual = 'ritual_ZN20QQuick3DInfiniteGrid17componentCompleteEv'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZN20QQuick3DInfiniteGrid17componentCompleteEv'
    self.uglySide.call(ritual)

  def classBegin(self) -> None:
    """
    Calls Qt's 'void QQuick3DInfiniteGrid::classBegin()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquick3dinfinitegrid.html#classBegin
    """
    #  void QQuick3DInfiniteGrid::classBegin()
    ritual = 'ritual_ZN20QQuick3DInfiniteGrid10classBeginEv'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZN20QQuick3DInfiniteGrid10classBeginEv'
    self.uglySide.call(ritual)

  def visibleChanged(self) -> None:
    """
    Calls Qt's 'void QQuick3DInfiniteGrid::visibleChanged()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquick3dinfinitegrid.html#visibleChanged
    """
    #  void QQuick3DInfiniteGrid::visibleChanged()
    self.uglySide.call('ritual_ZN20QQuick3DInfiniteGrid14visibleChangedEv')

  def gridIntervalChanged(self) -> None:
    """
    Calls Qt's 'void QQuick3DInfiniteGrid::gridIntervalChanged()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquick3dinfinitegrid.html#gridIntervalChanged
    """
    #  void QQuick3DInfiniteGrid::gridIntervalChanged()
    self.uglySide.call(
        'ritual_ZN20QQuick3DInfiniteGrid19gridIntervalChangedEv',
    )

  def gridAxesChanged(self) -> None:
    """
    Calls Qt's 'void QQuick3DInfiniteGrid::gridAxesChanged()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquick3dinfinitegrid.html#gridAxesChanged
    """
    #  void QQuick3DInfiniteGrid::gridAxesChanged()
    self.uglySide.call('ritual_ZN20QQuick3DInfiniteGrid15gridAxesChangedEv')

  def updateGridFlags(self) -> None:
    """
    Calls Qt's 'void QQuick3DInfiniteGrid::updateGridFlags()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquick3dinfinitegrid.html#updateGridFlags
    """
    #  void QQuick3DInfiniteGrid::updateGridFlags()
    self.uglySide.call('ritual_ZN20QQuick3DInfiniteGrid15updateGridFlagsEv')
