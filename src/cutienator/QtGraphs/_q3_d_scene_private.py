"""
Q3DScenePrivate binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtGraphs/6.12.0/QtGraphs/private/q3dscene_p.h, Qt 6.12.0. Changes made
#  here are lost.
#
#  Qt means Q3DScenePrivate to be private: it declares the class in a header
#  it calls private. cutienator does not care. Qt hands objects of the class
#  out all the same, and a class we are handed is a class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.waitaminute import TypeException

from ..cute import WAIT
from ..occult import Rituals
from ..QtCore import QObjectPrivate

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Optional

  from ..QtCore import QRect, QSize
  from . import Q3DScene
else:
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  QRect = WAIT['QRect']
  QSize = WAIT['QSize']


class Q3DScenePrivate(QObjectPrivate):
  """
  The cute side of Qt's Q3DScenePrivate: a plain Python object standing in
  front of one C++ Q3DScenePrivate.

  It is built on the cute 'QObjectPrivate', as Qt's Q3DScenePrivate is built
  on Qt's QObjectPrivate, and has everything that class has.

  What exists
  -----------

  Every function of Qt's Q3DScenePrivate that has a ritual and that Python
  can call so far, 9 names in all: 'q_func', 'sync', 'setViewport',
  'setViewportSize', 'setWindowSize', 'windowSize', 'updateDefaultViewports',
  'markDirty', 'isInArea'. It can be made from Python, in 1 way; see
  '__init__'. The data members of Qt's Q3DScenePrivate that Python can read
  are attributes, 14 in all: 'm_changeTracker', 'm_viewport',
  'm_primarySubViewport', 'm_secondarySubViewport',
  'm_isSecondarySubviewOnTop', 'm_devicePixelRatio',
  'm_isUnderSideCameraEnabled', 'm_isSlicingActive',
  'm_selectionQueryPosition', 'm_graphPositionQueryPosition', 'm_windowSize',
  'm_sceneDirty', 'm_defaultSmallViewport', 'm_defaultLargeViewport'; see the
  section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'const Q3DScene *Q3DScenePrivate::q_func() const': takes in Python
    what 'Q3DScene *Q3DScenePrivate::q_func()' takes.
  - Qt's 'Q3DScenePrivate::~Q3DScenePrivate()': the destructor: Python never
    removes a C++ Q3DScenePrivate.

  What to expect
  --------------

  - The C++ Q3DScenePrivate is created at the first use, not by
    'Q3DScenePrivate(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++ Q3DScenePrivate.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'Q3DScenePrivate'
  #  The part of Qt it is of, as another part has a class of its name too.
  __qt_part__ = 'QtGraphs'

  #  A C++ Q3DScenePrivate Python makes is of a Cute++ class, in which Python
  #  can take functions over. This ritual hands one over; see
  #  'CuteMixin._takeOver'.
  __take_ritual__ = 'ritual_take_Q3DScenePrivate'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's Q3DScenePrivate, each read and written by
  #  rituals of its own. A member that is a value of a class is read in
  #  place: what reading it gives stands for the member itself, so a change
  #  made through it changes this object, as in C++. One that cannot be
  #  changed has no function writing it, and writing it is refused.
  m_changeTracker = Field()
  m_viewport = Field()
  m_primarySubViewport = Field()
  m_secondarySubViewport = Field()
  m_isSecondarySubviewOnTop = Field()
  m_devicePixelRatio = Field()
  m_isUnderSideCameraEnabled = Field()
  m_isSlicingActive = Field()
  m_selectionQueryPosition = Field()
  m_graphPositionQueryPosition = Field()
  m_windowSize = Field()
  m_sceneDirty = Field()
  m_defaultSmallViewport = Field()
  m_defaultLargeViewport = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_changeTracker.GET
  def _getM_changeTracker(self) -> Q3DSceneChangeBitField:
    """
    Reads Qt's data member 'Q3DSceneChangeBitField
    Q3DScenePrivate::m_changeTracker' in place: what it gives stands for the
    member itself, and a change made through it changes this Q3DScenePrivate.
    It keeps this object alive while it is held.
    """
    #  reads the data member Q3DSceneChangeBitField
    #      Q3DScenePrivate::m_changeTracker
    address = self.uglySide.call(
        'ritual_get_15Q3DScenePrivate15m_changeTracker',
    )
    from . import Q3DSceneChangeBitField
    return Q3DSceneChangeBitField._cuteInside(address, self)

  @m_viewport.GET
  def _getM_viewport(self) -> QRect:
    """
    Reads Qt's data member 'QRect Q3DScenePrivate::m_viewport' in place: what
    it gives stands for the member itself, and a change made through it
    changes this Q3DScenePrivate. It keeps this object alive while it is
    held.
    """
    #  reads the data member QRect Q3DScenePrivate::m_viewport
    address = self.uglySide.call('ritual_get_15Q3DScenePrivate10m_viewport')
    from ..QtCore import QRect
    return QRect._cuteInside(address, self)

  @m_primarySubViewport.GET
  def _getM_primarySubViewport(self) -> QRect:
    """
    Reads Qt's data member 'QRect Q3DScenePrivate::m_primarySubViewport' in
    place: what it gives stands for the member itself, and a change made
    through it changes this Q3DScenePrivate. It keeps this object alive while
    it is held.
    """
    #  reads the data member QRect Q3DScenePrivate::m_primarySubViewport
    address = self.uglySide.call(
        'ritual_get_15Q3DScenePrivate20m_primarySubViewport',
    )
    from ..QtCore import QRect
    return QRect._cuteInside(address, self)

  @m_secondarySubViewport.GET
  def _getM_secondarySubViewport(self) -> QRect:
    """
    Reads Qt's data member 'QRect Q3DScenePrivate::m_secondarySubViewport' in
    place: what it gives stands for the member itself, and a change made
    through it changes this Q3DScenePrivate. It keeps this object alive while
    it is held.
    """
    #  reads the data member QRect Q3DScenePrivate::m_secondarySubViewport
    address = self.uglySide.call(
        'ritual_get_15Q3DScenePrivate22m_secondarySubViewport',
    )
    from ..QtCore import QRect
    return QRect._cuteInside(address, self)

  @m_isSecondarySubviewOnTop.GET
  def _getM_isSecondarySubviewOnTop(self) -> bool:
    """
    Reads Qt's data member 'bool Q3DScenePrivate::m_isSecondarySubviewOnTop'.
    """
    #  reads the data member bool Q3DScenePrivate::m_isSecondarySubviewOnTop
    return self.uglySide.call(
        'ritual_get_15Q3DScenePrivate25m_isSecondarySubviewOnTop',
    )

  @m_devicePixelRatio.GET
  def _getM_devicePixelRatio(self) -> float:
    """
    Reads Qt's data member 'qreal Q3DScenePrivate::m_devicePixelRatio'.
    """
    #  reads the data member qreal Q3DScenePrivate::m_devicePixelRatio
    return self.uglySide.call(
        'ritual_get_15Q3DScenePrivate18m_devicePixelRatio',
    )

  @m_isUnderSideCameraEnabled.GET
  def _getM_isUnderSideCameraEnabled(self) -> bool:
    """
    Reads Qt's data member 'bool
    Q3DScenePrivate::m_isUnderSideCameraEnabled'.
    """
    #  reads the data member bool Q3DScenePrivate::m_isUnderSideCameraEnabled
    return self.uglySide.call(
        'ritual_get_15Q3DScenePrivate26m_isUnderSideCameraEnabled',
    )

  @m_isSlicingActive.GET
  def _getM_isSlicingActive(self) -> bool:
    """
    Reads Qt's data member 'bool Q3DScenePrivate::m_isSlicingActive'.
    """
    #  reads the data member bool Q3DScenePrivate::m_isSlicingActive
    return self.uglySide.call(
        'ritual_get_15Q3DScenePrivate17m_isSlicingActive',
    )

  @m_selectionQueryPosition.GET
  def _getM_selectionQueryPosition(self) -> QPoint:
    """
    Reads Qt's data member 'QPoint Q3DScenePrivate::m_selectionQueryPosition'
    in place: what it gives stands for the member itself, and a change made
    through it changes this Q3DScenePrivate. It keeps this object alive while
    it is held.
    """
    #  reads the data member QPoint Q3DScenePrivate::m_selectionQueryPosition
    address = self.uglySide.call(
        'ritual_get_15Q3DScenePrivate24m_selectionQueryPosition',
    )
    from ..QtCore import QPoint
    return QPoint._cuteInside(address, self)

  @m_graphPositionQueryPosition.GET
  def _getM_graphPositionQueryPosition(self) -> QPoint:
    """
    Reads Qt's data member 'QPoint
    Q3DScenePrivate::m_graphPositionQueryPosition' in place: what it gives
    stands for the member itself, and a change made through it changes this
    Q3DScenePrivate. It keeps this object alive while it is held.
    """
    #  reads the data member QPoint
    #      Q3DScenePrivate::m_graphPositionQueryPosition
    address = self.uglySide.call(
        'ritual_get_15Q3DScenePrivate28m_graphPositionQueryPosition',
    )
    from ..QtCore import QPoint
    return QPoint._cuteInside(address, self)

  @m_windowSize.GET
  def _getM_windowSize(self) -> QSize:
    """
    Reads Qt's data member 'QSize Q3DScenePrivate::m_windowSize' in place:
    what it gives stands for the member itself, and a change made through it
    changes this Q3DScenePrivate. It keeps this object alive while it is
    held.
    """
    #  reads the data member QSize Q3DScenePrivate::m_windowSize
    address = self.uglySide.call(
        'ritual_get_15Q3DScenePrivate12m_windowSize',
    )
    from ..QtCore import QSize
    return QSize._cuteInside(address, self)

  @m_sceneDirty.GET
  def _getM_sceneDirty(self) -> bool:
    """
    Reads Qt's data member 'bool Q3DScenePrivate::m_sceneDirty'.
    """
    #  reads the data member bool Q3DScenePrivate::m_sceneDirty
    return self.uglySide.call('ritual_get_15Q3DScenePrivate12m_sceneDirty')

  @m_defaultSmallViewport.GET
  def _getM_defaultSmallViewport(self) -> QRect:
    """
    Reads Qt's data member 'QRect Q3DScenePrivate::m_defaultSmallViewport' in
    place: what it gives stands for the member itself, and a change made
    through it changes this Q3DScenePrivate. It keeps this object alive while
    it is held.
    """
    #  reads the data member QRect Q3DScenePrivate::m_defaultSmallViewport
    address = self.uglySide.call(
        'ritual_get_15Q3DScenePrivate22m_defaultSmallViewport',
    )
    from ..QtCore import QRect
    return QRect._cuteInside(address, self)

  @m_defaultLargeViewport.GET
  def _getM_defaultLargeViewport(self) -> QRect:
    """
    Reads Qt's data member 'QRect Q3DScenePrivate::m_defaultLargeViewport' in
    place: what it gives stands for the member itself, and a change made
    through it changes this Q3DScenePrivate. It keeps this object alive while
    it is held.
    """
    #  reads the data member QRect Q3DScenePrivate::m_defaultLargeViewport
    address = self.uglySide.call(
        'ritual_get_15Q3DScenePrivate22m_defaultLargeViewport',
    )
    from ..QtCore import QRect
    return QRect._cuteInside(address, self)

  def windowSize(self) -> QSize:
    """
    Calls Qt's 'QSize Q3DScenePrivate::windowSize() const'.

    Qt's own words: https://doc.qt.io/qt-6/q3dsceneprivate.html#windowSize

    Returns
    -------

    QSize
      A new cute QSize around the copy Qt gave back. Python owns it.
    """
    #  QSize Q3DScenePrivate::windowSize() const
    address = self.uglySide.call('ritual_ZNK15Q3DScenePrivate10windowSizeEv')
    from ..QtCore import QSize
    return QSize._cuteOwning(address)

  @overload(QRect, int, int)
  def isInArea(self, area: QRect, x: int, y: int) -> bool:
    """
    Calls Qt's 'bool Q3DScenePrivate::isInArea(const QRect area, int x, int
    y) const'.

    Qt's own words: https://doc.qt.io/qt-6/q3dsceneprivate.html#isInArea

    Parameters
    ----------

    area : QRect
      Passed on as a value: Qt reads the C++ QRect, which stays Python's own.

    x : int
      Passed on as it is.

    y : int
      Passed on as it is.
    """
    #  bool Q3DScenePrivate::isInArea(const QRect area, int x, int y) const
    return self.uglySide.call(
        'ritual_ZNK15Q3DScenePrivate8isInAreaE5QRectii',
        self._valueOf(area), x, y,
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_changeTracker.SET
  def _setM_changeTracker(self, value: Q3DSceneChangeBitField) -> None:
    """
    Writes Qt's data member 'Q3DSceneChangeBitField
    Q3DScenePrivate::m_changeTracker'. Anything but what the member holds is
    refused with 'TypeException'.
    """
    from . import Q3DSceneChangeBitField
    if not isinstance(value, Q3DSceneChangeBitField):
      raise TypeException('m_changeTracker', value, Q3DSceneChangeBitField)
    #  writes the data member Q3DSceneChangeBitField
    #      Q3DScenePrivate::m_changeTracker
    self.uglySide.call(
        'ritual_set_15Q3DScenePrivate15m_changeTracker',
        self._valueOf(value),
    )

  @m_viewport.SET
  def _setM_viewport(self, value: QRect) -> None:
    """
    Writes Qt's data member 'QRect Q3DScenePrivate::m_viewport'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    from ..QtCore import QRect
    if not isinstance(value, QRect):
      raise TypeException('m_viewport', value, QRect)
    #  writes the data member QRect Q3DScenePrivate::m_viewport
    self.uglySide.call(
        'ritual_set_15Q3DScenePrivate10m_viewport', self._valueOf(value),
    )

  @m_primarySubViewport.SET
  def _setM_primarySubViewport(self, value: QRect) -> None:
    """
    Writes Qt's data member 'QRect Q3DScenePrivate::m_primarySubViewport'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    from ..QtCore import QRect
    if not isinstance(value, QRect):
      raise TypeException('m_primarySubViewport', value, QRect)
    #  writes the data member QRect Q3DScenePrivate::m_primarySubViewport
    self.uglySide.call(
        'ritual_set_15Q3DScenePrivate20m_primarySubViewport',
        self._valueOf(value),
    )

  @m_secondarySubViewport.SET
  def _setM_secondarySubViewport(self, value: QRect) -> None:
    """
    Writes Qt's data member 'QRect Q3DScenePrivate::m_secondarySubViewport'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    from ..QtCore import QRect
    if not isinstance(value, QRect):
      raise TypeException('m_secondarySubViewport', value, QRect)
    #  writes the data member QRect Q3DScenePrivate::m_secondarySubViewport
    self.uglySide.call(
        'ritual_set_15Q3DScenePrivate22m_secondarySubViewport',
        self._valueOf(value),
    )

  @m_isSecondarySubviewOnTop.SET
  def _setM_isSecondarySubviewOnTop(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool
    Q3DScenePrivate::m_isSecondarySubviewOnTop'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('m_isSecondarySubviewOnTop', value, bool)
    #  writes the data member bool Q3DScenePrivate::m_isSecondarySubviewOnTop
    self.uglySide.call(
        'ritual_set_15Q3DScenePrivate25m_isSecondarySubviewOnTop', value,
    )

  @m_devicePixelRatio.SET
  def _setM_devicePixelRatio(self, value: float) -> None:
    """
    Writes Qt's data member 'qreal Q3DScenePrivate::m_devicePixelRatio'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (int, float)):
      raise TypeException('m_devicePixelRatio', value, int, float)
    #  writes the data member qreal Q3DScenePrivate::m_devicePixelRatio
    self.uglySide.call(
        'ritual_set_15Q3DScenePrivate18m_devicePixelRatio', value,
    )

  @m_isUnderSideCameraEnabled.SET
  def _setM_isUnderSideCameraEnabled(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool
    Q3DScenePrivate::m_isUnderSideCameraEnabled'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('m_isUnderSideCameraEnabled', value, bool)
    #  writes the data member bool
    #      Q3DScenePrivate::m_isUnderSideCameraEnabled
    self.uglySide.call(
        'ritual_set_15Q3DScenePrivate26m_isUnderSideCameraEnabled', value,
    )

  @m_isSlicingActive.SET
  def _setM_isSlicingActive(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool Q3DScenePrivate::m_isSlicingActive'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('m_isSlicingActive', value, bool)
    #  writes the data member bool Q3DScenePrivate::m_isSlicingActive
    self.uglySide.call(
        'ritual_set_15Q3DScenePrivate17m_isSlicingActive', value,
    )

  @m_selectionQueryPosition.SET
  def _setM_selectionQueryPosition(self, value: QPoint) -> None:
    """
    Writes Qt's data member 'QPoint
    Q3DScenePrivate::m_selectionQueryPosition'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    from ..QtCore import QPoint
    if not isinstance(value, QPoint):
      raise TypeException('m_selectionQueryPosition', value, QPoint)
    #  writes the data member QPoint
    #      Q3DScenePrivate::m_selectionQueryPosition
    self.uglySide.call(
        'ritual_set_15Q3DScenePrivate24m_selectionQueryPosition',
        self._valueOf(value),
    )

  @m_graphPositionQueryPosition.SET
  def _setM_graphPositionQueryPosition(self, value: QPoint) -> None:
    """
    Writes Qt's data member 'QPoint
    Q3DScenePrivate::m_graphPositionQueryPosition'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    from ..QtCore import QPoint
    if not isinstance(value, QPoint):
      raise TypeException('m_graphPositionQueryPosition', value, QPoint)
    #  writes the data member QPoint
    #      Q3DScenePrivate::m_graphPositionQueryPosition
    self.uglySide.call(
        'ritual_set_15Q3DScenePrivate28m_graphPositionQueryPosition',
        self._valueOf(value),
    )

  @m_windowSize.SET
  def _setM_windowSize(self, value: QSize) -> None:
    """
    Writes Qt's data member 'QSize Q3DScenePrivate::m_windowSize'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    from ..QtCore import QSize
    if not isinstance(value, QSize):
      raise TypeException('m_windowSize', value, QSize)
    #  writes the data member QSize Q3DScenePrivate::m_windowSize
    self.uglySide.call(
        'ritual_set_15Q3DScenePrivate12m_windowSize', self._valueOf(value),
    )

  @m_sceneDirty.SET
  def _setM_sceneDirty(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool Q3DScenePrivate::m_sceneDirty'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('m_sceneDirty', value, bool)
    #  writes the data member bool Q3DScenePrivate::m_sceneDirty
    self.uglySide.call('ritual_set_15Q3DScenePrivate12m_sceneDirty', value)

  @m_defaultSmallViewport.SET
  def _setM_defaultSmallViewport(self, value: QRect) -> None:
    """
    Writes Qt's data member 'QRect Q3DScenePrivate::m_defaultSmallViewport'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    from ..QtCore import QRect
    if not isinstance(value, QRect):
      raise TypeException('m_defaultSmallViewport', value, QRect)
    #  writes the data member QRect Q3DScenePrivate::m_defaultSmallViewport
    self.uglySide.call(
        'ritual_set_15Q3DScenePrivate22m_defaultSmallViewport',
        self._valueOf(value),
    )

  @m_defaultLargeViewport.SET
  def _setM_defaultLargeViewport(self, value: QRect) -> None:
    """
    Writes Qt's data member 'QRect Q3DScenePrivate::m_defaultLargeViewport'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    from ..QtCore import QRect
    if not isinstance(value, QRect):
      raise TypeException('m_defaultLargeViewport', value, QRect)
    #  writes the data member QRect Q3DScenePrivate::m_defaultLargeViewport
    self.uglySide.call(
        'ritual_set_15Q3DScenePrivate22m_defaultLargeViewport',
        self._valueOf(value),
    )

  @overload(QRect)
  def setViewport(self, viewport: QRect) -> None:
    """
    Calls Qt's 'void Q3DScenePrivate::setViewport(const QRect viewport)'.

    Qt's own words: https://doc.qt.io/qt-6/q3dsceneprivate.html#setViewport

    Parameters
    ----------

    viewport : QRect
      Passed on as a value: Qt reads the C++ QRect, which stays Python's own.
    """
    #  void Q3DScenePrivate::setViewport(const QRect viewport)
    self.uglySide.call(
        'ritual_ZN15Q3DScenePrivate11setViewportE5QRect',
        self._valueOf(viewport),
    )

  @overload(int, int)
  def setViewportSize(self, width: int, height: int) -> None:
    """
    Calls Qt's 'void Q3DScenePrivate::setViewportSize(int width, int
    height)'.

    Qt's own words:
    https://doc.qt.io/qt-6/q3dsceneprivate.html#setViewportSize

    Parameters
    ----------

    width : int
      Passed on as it is.

    height : int
      Passed on as it is.
    """
    #  void Q3DScenePrivate::setViewportSize(int width, int height)
    self.uglySide.call(
        'ritual_ZN15Q3DScenePrivate15setViewportSizeEii', width, height,
    )

  @overload(QSize)
  def setWindowSize(self, size: QSize) -> None:
    """
    Calls Qt's 'void Q3DScenePrivate::setWindowSize(QSize size)'.

    Qt's own words: https://doc.qt.io/qt-6/q3dsceneprivate.html#setWindowSize

    Parameters
    ----------

    size : QSize
      Passed on as a value: Qt reads the C++ QSize, which stays Python's own.
    """
    #  void Q3DScenePrivate::setWindowSize(QSize size)
    self.uglySide.call(
        'ritual_ZN15Q3DScenePrivate13setWindowSizeE5QSize',
        self._valueOf(size),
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
    Notes what was given, for Qt's 'Q3DScenePrivate::Q3DScenePrivate()',
    which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/q3dsceneprivate.html#Q3DScenePrivate
    """
    #  Q3DScenePrivate::Q3DScenePrivate()
    self._noteCreation(Q3DScenePrivate, lambda: Rituals.callFrom(
        'QtGraphs', 'ritual_ZN15Q3DScenePrivateC1Ev',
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

  def q_func(self) -> Optional[Q3DScene]:
    """
    Calls Qt's 'Q3DScene *Q3DScenePrivate::q_func()'.

    Qt's own words: https://doc.qt.io/qt-6/q3dsceneprivate.html#q_func

    Returns
    -------

    Optional[Q3DScene]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  Q3DScene *Q3DScenePrivate::q_func()
    address = self.uglySide.call('ritual_ZN15Q3DScenePrivate6q_funcEv')
    from . import Q3DScene
    return Q3DScene._cuteAt(address)

  @overload(THIS)
  def sync(self, other: Q3DScenePrivate) -> None:
    """
    Calls Qt's 'void Q3DScenePrivate::sync(Q3DScenePrivate &other)'.

    Qt's own words: https://doc.qt.io/qt-6/q3dsceneprivate.html#sync

    Parameters
    ----------

    other : Q3DScenePrivate
      Passed on as the address of its C++ object, which Qt reads and may
      change: the change is seen in the object.
    """
    #  void Q3DScenePrivate::sync(Q3DScenePrivate &other)
    self.uglySide.call(
        'ritual_ZN15Q3DScenePrivate4syncERS_', self._addressOf(other),
    )

  def updateDefaultViewports(self) -> None:
    """
    Calls Qt's 'void Q3DScenePrivate::updateDefaultViewports()'.

    Qt's own words:
    https://doc.qt.io/qt-6/q3dsceneprivate.html#updateDefaultViewports
    """
    #  void Q3DScenePrivate::updateDefaultViewports()
    self.uglySide.call(
        'ritual_ZN15Q3DScenePrivate22updateDefaultViewportsEv',
    )

  def markDirty(self) -> None:
    """
    Calls Qt's 'void Q3DScenePrivate::markDirty()'.

    Qt's own words: https://doc.qt.io/qt-6/q3dsceneprivate.html#markDirty
    """
    #  void Q3DScenePrivate::markDirty()
    self.uglySide.call('ritual_ZN15Q3DScenePrivate9markDirtyEv')
