"""
QQuickScrollBarPrivate binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtQuickTemplates2/6.12.0/QtQuickTemplates2/private/qquickscrollbar_p_p.h,
#  Qt 6.12.0. Changes made here are lost.
#
#  Qt means QQuickScrollBarPrivate to be private: it declares the class in a
#  header it calls private. cutienator does not care. Qt hands objects of the
#  class out all the same, and a class we are handed is a class we have.
from __future__ import annotations

import ctypes
from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.waitaminute import TypeException

from ..cute import CuteMixin, MetaCute, WAIT
from ..occult import Rituals
from ..QtCore import Qt
from . import QQuickControlPrivate, QQuickScrollBar

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Optional

  from ..QtCore import QPointF
  from ..QtQuick import QQuickItem
else:
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  QPointF = WAIT['QPointF']
  QQuickItem = WAIT['QQuickItem']

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class QQuickScrollBarPrivate(QQuickControlPrivate):
  """
  The cute side of Qt's QQuickScrollBarPrivate: a plain Python object
  standing in front of one C++ QQuickScrollBarPrivate.

  It is built on the cute 'QQuickControlPrivate', as Qt's
  QQuickScrollBarPrivate is built on Qt's QQuickControlPrivate, and has
  everything that class has.

  What exists
  -----------

  Every function of Qt's QQuickScrollBarPrivate that has a ritual and that
  Python can call so far, 18 names in all: 'q_func', 'get', 'visualArea',
  'logicalPosition', 'setPosition', 'snapPosition', 'positionAt',
  'setInteractive', 'updateActive', 'resizeContent',
  'itemImplicitWidthChanged', 'itemImplicitHeightChanged', 'handlePress',
  'handleMove', 'handleRelease', 'handleUngrab', 'visualAreaChange',
  'updateHover'. It can be made from Python, in 1 way; see '__init__'. The
  data members of Qt's QQuickScrollBarPrivate that Python can read are
  attributes, 15 in all: 'decreaseVisual', 'increaseVisual', 'size',
  'position', 'stepSize', 'offset', 'minimumSize', 'active', 'pressed',
  'moving', 'interactive', 'explicitInteractive', 'orientation', 'snapMode',
  'policy'; see the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'const QQuickScrollBar *QQuickScrollBarPrivate::q_func() const':
    takes in Python what 'QQuickScrollBar *QQuickScrollBarPrivate::q_func()'
    takes.

  What to expect
  --------------

  - The C++ QQuickScrollBarPrivate is created at the first use, not by
    'QQuickScrollBarPrivate(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++ QQuickScrollBarPrivate.
  """

  #  The classes Qt writes inside QQuickScrollBarPrivate, each a class in
  #  here as in C++.

  class VisualArea(CuteMixin, metaclass=MetaCute):
    """
    The cute side of Qt's QQuickScrollBarPrivate::VisualArea: a plain Python
    object standing in front of one C++ QQuickScrollBarPrivate::VisualArea.

    C++ hands a QQuickScrollBarPrivate::VisualArea around as a copy, so every
    C++ QQuickScrollBarPrivate::VisualArea behind a cute one is Python's own:
    it is removed, by the ritual named in '__delete_ritual__', when the cute
    object goes.

    What exists
    -----------

    No function of Qt's QQuickScrollBarPrivate::VisualArea yet. It can be
    made from Python, in 2 ways; see '__init__'. The data members of Qt's
    QQuickScrollBarPrivate::VisualArea that Python can read are attributes, 2
    in all: 'position', 'size'; see the section 'NAMESPACE'.

    What has a ritual and is left out, and why
    ------------------------------------------

    - Qt's 'QQuickScrollBarPrivate::VisualArea::~VisualArea()': the
      destructor: Python removes its C++ QQuickScrollBarPrivate::VisualArea
      by it, and has no other use for it.

    What to expect
    --------------

    - The C++ QQuickScrollBarPrivate::VisualArea is created at the first use,
      not by 'QQuickScrollBarPrivate::VisualArea(...)'.
    - A wrong argument is refused in Python, with 'DispatchException', and
      never reaches C++.
    - None is taken wherever Qt takes an object by its address, or text as C
      has it, and is passed on as nothing. Whether Qt can do with nothing
      there is as in C++.
    - A function giving a QQuickScrollBarPrivate::VisualArea back gives a
      copy the ritual made for Python, in a new cute
      QQuickScrollBarPrivate::VisualArea.
    """

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    #  Class Variables
    #  The class of Qt this class stands for.
    __qt_class__ = 'QQuickScrollBarPrivate::VisualArea'

    #  Qt's '~QQuickScrollBarPrivate::VisualArea()'. Naming it makes this a
    #  value class: Python owns every C++ QQuickScrollBarPrivate::VisualArea
    #  behind a cute one, and removes it by this ritual.
    __delete_ritual__ = 'ritual_ZN22QQuickScrollBarPrivate10VisualAreaD1Ev'

    #  Fallback Variables

    #  Private Variables

    #  Public Variables
    #  The data members of Qt's QQuickScrollBarPrivate::VisualArea, each read
    #  and written by rituals of its own. A member that is a value of a class
    #  is read in place: what reading it gives stands for the member itself,
    #  so a change made through it changes this object, as in C++. One that
    #  cannot be changed has no function writing it, and writing it is
    #  refused.
    position = Field()
    size = Field()

    #  Virtual Variables

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @position.GET
    def _getPosition(self) -> float:
      """
      Reads Qt's data member 'qreal
      QQuickScrollBarPrivate::VisualArea::position'.
      """
      #  reads the data member qreal
      #      QQuickScrollBarPrivate::VisualArea::position
      return self.uglySide.call(
          'ritual_get_22QQuickScrollBarPrivate10VisualArea8position',
      )

    @size.GET
    def _getSize(self) -> float:
      """
      Reads Qt's data member 'qreal
      QQuickScrollBarPrivate::VisualArea::size'.
      """
      #  reads the data member qreal QQuickScrollBarPrivate::VisualArea::size
      return self.uglySide.call(
          'ritual_get_22QQuickScrollBarPrivate10VisualArea4size',
      )

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @position.SET
    def _setPosition(self, value: float) -> None:
      """
      Writes Qt's data member 'qreal
      QQuickScrollBarPrivate::VisualArea::position'. Anything but what the
      member holds is refused with 'TypeException'.
      """
      if not isinstance(value, (int, float)):
        raise TypeException('position', value, int, float)
      #  writes the data member qreal
      #      QQuickScrollBarPrivate::VisualArea::position
      self.uglySide.call(
          'ritual_set_22QQuickScrollBarPrivate10VisualArea8position', value,
      )

    @size.SET
    def _setSize(self, value: float) -> None:
      """
      Writes Qt's data member 'qreal
      QQuickScrollBarPrivate::VisualArea::size'. Anything but what the member
      holds is refused with 'TypeException'.
      """
      if not isinstance(value, (int, float)):
        raise TypeException('size', value, int, float)
      #  writes the data member qreal
      #      QQuickScrollBarPrivate::VisualArea::size
      self.uglySide.call(
          'ritual_set_22QQuickScrollBarPrivate10VisualArea4size', value,
      )

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    def __copy__(self) -> VisualArea:
      """
      Gives a new QQuickScrollBarPrivate::VisualArea made by Qt's copy
      constructor: a C++ QQuickScrollBarPrivate::VisualArea of its own, which
      Python owns, holding what this one holds.
      """
      return QQuickScrollBarPrivate.VisualArea(self)

    def __deepcopy__(self, memo: dict) -> VisualArea:
      """As '__copy__': C++ copies a QQuickScrollBarPrivate::VisualArea whole."""
      return QQuickScrollBarPrivate.VisualArea(self)

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    @overload(float, float)
    def __init__(self, pos: float, sz: float) -> None:
      """
      Notes what was given, for Qt's
      'QQuickScrollBarPrivate::VisualArea::VisualArea(qreal pos, qreal sz)',
      which is called at the first use.

      Qt's own words:
      https://doc.qt.io/qt-6/qquickscrollbarprivate-visualarea.html

      Parameters
      ----------

      pos : float
        Passed on as it is.

      sz : float
        Passed on as it is.
      """
      #  QQuickScrollBarPrivate::VisualArea::VisualArea(qreal pos, qreal sz)
      self._noteCreation(
          QQuickScrollBarPrivate.VisualArea, lambda: Rituals.callFrom(
              'QtQuickTemplates2',
              'ritual_ZN22QQuickScrollBarPrivate10VisualAreaC1Edd',
              pos, sz,
          ))

    @overload(THIS)
    def __init__(self, other: QQuickScrollBarPrivate.VisualArea) -> None:
      """
      Notes what was given, for Qt's
      'QQuickScrollBarPrivate::VisualArea::VisualArea(const
      QQuickScrollBarPrivate::VisualArea &other)', which is called at the
      first use.

      Qt's own words:
      https://doc.qt.io/qt-6/qquickscrollbarprivate-visualarea.html

      Parameters
      ----------

      other : QQuickScrollBarPrivate.VisualArea
        Passed on as a value: Qt reads the C++
        QQuickScrollBarPrivate::VisualArea, which stays Python's own.
      """
      #  QQuickScrollBarPrivate::VisualArea::VisualArea(const
      #      QQuickScrollBarPrivate::VisualArea &other)
      self._noteCreation(
          QQuickScrollBarPrivate.VisualArea, lambda: Rituals.callFrom(
              'QtQuickTemplates2',
              'ritual_ZN22QQuickScrollBarPrivate10VisualAreaC1ERKS0_',
              self._valueOf(other),
          ))

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  DOMAIN SPECIFIC  # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  OPTIONAL METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  REQUIRED METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  PARENT METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  PUBLIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @staticmethod
  @overload(QQuickScrollBar)
  @overload(NoneType)
  def get(
      bar: Optional[QQuickScrollBar],
  ) -> Optional[QQuickScrollBarPrivate]:
    """
    Calls Qt's 'QQuickScrollBarPrivate
    *QQuickScrollBarPrivate::get(QQuickScrollBar *bar)'.

    Qt's own words: https://doc.qt.io/qt-6/qquickscrollbarprivate.html#get

    Parameters
    ----------

    bar : Optional[QQuickScrollBar]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    Returns
    -------

    Optional[QQuickScrollBarPrivate]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QQuickScrollBarPrivate *QQuickScrollBarPrivate::get(QQuickScrollBar
    #      *bar)
    address = Rituals.callFrom(
        'QtQuickTemplates2',
        'ritual_ZN22QQuickScrollBarPrivate3getEP15QQuickScrollBar',
        CuteMixin._addressOf(bar),
    )
    return QQuickScrollBarPrivate._cuteAt(address)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QQuickScrollBarPrivate'

  #  A C++ QQuickScrollBarPrivate Python makes is of a Cute++ class, in which
  #  Python can take functions over. This ritual hands one over; see
  #  'CuteMixin._takeOver'.
  __take_ritual__ = 'ritual_take_QQuickScrollBarPrivate'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QQuickScrollBarPrivate, each read and written
  #  by rituals of its own. A member that is a value of a class is read in
  #  place: what reading it gives stands for the member itself, so a change
  #  made through it changes this object, as in C++. One that cannot be
  #  changed has no function writing it, and writing it is refused.
  decreaseVisual = Field()
  increaseVisual = Field()
  size = Field()
  position = Field()
  stepSize = Field()
  offset = Field()
  minimumSize = Field()
  active = Field()
  pressed = Field()
  moving = Field()
  interactive = Field()
  explicitInteractive = Field()
  orientation = Field()
  snapMode = Field()
  policy = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @decreaseVisual.GET
  def _getDecreaseVisual(self) -> Optional[QQuickIndicatorButton]:
    """
    Reads Qt's data member 'QQuickIndicatorButton *
    QQuickScrollBarPrivate::decreaseVisual'.
    """
    #  reads the data member QQuickIndicatorButton *
    #      QQuickScrollBarPrivate::decreaseVisual
    address = self.uglySide.call(
        'ritual_get_22QQuickScrollBarPrivate14decreaseVisual',
    )
    from . import QQuickIndicatorButton
    return QQuickIndicatorButton._cuteAt(address)

  @increaseVisual.GET
  def _getIncreaseVisual(self) -> Optional[QQuickIndicatorButton]:
    """
    Reads Qt's data member 'QQuickIndicatorButton *
    QQuickScrollBarPrivate::increaseVisual'.
    """
    #  reads the data member QQuickIndicatorButton *
    #      QQuickScrollBarPrivate::increaseVisual
    address = self.uglySide.call(
        'ritual_get_22QQuickScrollBarPrivate14increaseVisual',
    )
    from . import QQuickIndicatorButton
    return QQuickIndicatorButton._cuteAt(address)

  @size.GET
  def _getSize(self) -> float:
    """
    Reads Qt's data member 'qreal QQuickScrollBarPrivate::size'.
    """
    #  reads the data member qreal QQuickScrollBarPrivate::size
    return self.uglySide.call('ritual_get_22QQuickScrollBarPrivate4size')

  @position.GET
  def _getPosition(self) -> float:
    """
    Reads Qt's data member 'qreal QQuickScrollBarPrivate::position'.
    """
    #  reads the data member qreal QQuickScrollBarPrivate::position
    return self.uglySide.call('ritual_get_22QQuickScrollBarPrivate8position')

  @stepSize.GET
  def _getStepSize(self) -> float:
    """
    Reads Qt's data member 'qreal QQuickScrollBarPrivate::stepSize'.
    """
    #  reads the data member qreal QQuickScrollBarPrivate::stepSize
    return self.uglySide.call('ritual_get_22QQuickScrollBarPrivate8stepSize')

  @offset.GET
  def _getOffset(self) -> float:
    """
    Reads Qt's data member 'qreal QQuickScrollBarPrivate::offset'.
    """
    #  reads the data member qreal QQuickScrollBarPrivate::offset
    return self.uglySide.call('ritual_get_22QQuickScrollBarPrivate6offset')

  @minimumSize.GET
  def _getMinimumSize(self) -> float:
    """
    Reads Qt's data member 'qreal QQuickScrollBarPrivate::minimumSize'.
    """
    #  reads the data member qreal QQuickScrollBarPrivate::minimumSize
    return self.uglySide.call(
        'ritual_get_22QQuickScrollBarPrivate11minimumSize',
    )

  @active.GET
  def _getActive(self) -> bool:
    """
    Reads Qt's data member 'bool QQuickScrollBarPrivate::active'.
    """
    #  reads the data member bool QQuickScrollBarPrivate::active
    return self.uglySide.call('ritual_get_22QQuickScrollBarPrivate6active')

  @pressed.GET
  def _getPressed(self) -> bool:
    """
    Reads Qt's data member 'bool QQuickScrollBarPrivate::pressed'.
    """
    #  reads the data member bool QQuickScrollBarPrivate::pressed
    return self.uglySide.call('ritual_get_22QQuickScrollBarPrivate7pressed')

  @moving.GET
  def _getMoving(self) -> bool:
    """
    Reads Qt's data member 'bool QQuickScrollBarPrivate::moving'.
    """
    #  reads the data member bool QQuickScrollBarPrivate::moving
    return self.uglySide.call('ritual_get_22QQuickScrollBarPrivate6moving')

  @interactive.GET
  def _getInteractive(self) -> bool:
    """
    Reads Qt's data member 'bool QQuickScrollBarPrivate::interactive'.
    """
    #  reads the data member bool QQuickScrollBarPrivate::interactive
    return self.uglySide.call(
        'ritual_get_22QQuickScrollBarPrivate11interactive',
    )

  @explicitInteractive.GET
  def _getExplicitInteractive(self) -> bool:
    """
    Reads Qt's data member 'bool
    QQuickScrollBarPrivate::explicitInteractive'.
    """
    #  reads the data member bool QQuickScrollBarPrivate::explicitInteractive
    return self.uglySide.call(
        'ritual_get_22QQuickScrollBarPrivate19explicitInteractive',
    )

  @orientation.GET
  def _getOrientation(self) -> Qt.Orientation:
    """
    Reads Qt's data member 'Qt::Orientation
    QQuickScrollBarPrivate::orientation'.
    """
    #  reads the data member Qt::Orientation
    #      QQuickScrollBarPrivate::orientation
    return Qt.Orientation(self.uglySide.call(
        'ritual_get_22QQuickScrollBarPrivate11orientation',
    ))

  @snapMode.GET
  def _getSnapMode(self) -> QQuickScrollBar.SnapMode:
    """
    Reads Qt's data member 'QQuickScrollBar::SnapMode
    QQuickScrollBarPrivate::snapMode'.
    """
    #  reads the data member QQuickScrollBar::SnapMode
    #      QQuickScrollBarPrivate::snapMode
    return QQuickScrollBar.SnapMode(self.uglySide.call(
        'ritual_get_22QQuickScrollBarPrivate8snapMode',
    ))

  @policy.GET
  def _getPolicy(self) -> QQuickScrollBar.Policy:
    """
    Reads Qt's data member 'QQuickScrollBar::Policy
    QQuickScrollBarPrivate::policy'.
    """
    #  reads the data member QQuickScrollBar::Policy
    #      QQuickScrollBarPrivate::policy
    return QQuickScrollBar.Policy(self.uglySide.call(
        'ritual_get_22QQuickScrollBarPrivate6policy',
    ))

  def visualArea(self) -> VisualArea:
    """
    Calls Qt's 'VisualArea QQuickScrollBarPrivate::visualArea() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickscrollbarprivate.html#visualArea

    Returns
    -------

    VisualArea
      A new cute QQuickScrollBarPrivate::VisualArea around the copy Qt gave
      back. Python owns it.
    """
    #  VisualArea QQuickScrollBarPrivate::visualArea() const
    address = self.uglySide.call(
        'ritual_ZNK22QQuickScrollBarPrivate10visualAreaEv',
    )
    return QQuickScrollBarPrivate.VisualArea._cuteOwning(address)

  @overload(float)
  def logicalPosition(self, position: float) -> float:
    """
    Calls Qt's 'qreal QQuickScrollBarPrivate::logicalPosition(qreal position)
    const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickscrollbarprivate.html#logicalPosition

    Parameters
    ----------

    position : float
      Passed on as it is.
    """
    #  qreal QQuickScrollBarPrivate::logicalPosition(qreal position) const
    return self.uglySide.call(
        'ritual_ZNK22QQuickScrollBarPrivate15logicalPositionEd', position,
    )

  @overload(float)
  def snapPosition(self, position: float) -> float:
    """
    Calls Qt's 'qreal QQuickScrollBarPrivate::snapPosition(qreal position)
    const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickscrollbarprivate.html#snapPosition

    Parameters
    ----------

    position : float
      Passed on as it is.
    """
    #  qreal QQuickScrollBarPrivate::snapPosition(qreal position) const
    return self.uglySide.call(
        'ritual_ZNK22QQuickScrollBarPrivate12snapPositionEd', position,
    )

  @overload(QPointF)
  def positionAt(self, point: QPointF) -> float:
    """
    Calls Qt's 'qreal QQuickScrollBarPrivate::positionAt(const QPointF
    &point) const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickscrollbarprivate.html#positionAt

    Parameters
    ----------

    point : QPointF
      Passed on as a value: Qt reads the C++ QPointF, which stays Python's
      own.
    """
    #  qreal QQuickScrollBarPrivate::positionAt(const QPointF &point) const
    return self.uglySide.call(
        'ritual_ZNK22QQuickScrollBarPrivate10positionAtERK7QPointF',
        self._valueOf(point, 'QPointF'),
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @decreaseVisual.SET
  def _setDecreaseVisual(self, value: QQuickIndicatorButton) -> None:
    """
    Writes Qt's data member 'QQuickIndicatorButton *
    QQuickScrollBarPrivate::decreaseVisual'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    from . import QQuickIndicatorButton
    if not isinstance(value, (QQuickIndicatorButton, NoneType)):
      raise TypeException(
          'decreaseVisual', value, QQuickIndicatorButton, NoneType)
    #  writes the data member QQuickIndicatorButton *
    #      QQuickScrollBarPrivate::decreaseVisual
    self.uglySide.call(
        'ritual_set_22QQuickScrollBarPrivate14decreaseVisual',
        self._addressOf(value),
    )

  @increaseVisual.SET
  def _setIncreaseVisual(self, value: QQuickIndicatorButton) -> None:
    """
    Writes Qt's data member 'QQuickIndicatorButton *
    QQuickScrollBarPrivate::increaseVisual'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    from . import QQuickIndicatorButton
    if not isinstance(value, (QQuickIndicatorButton, NoneType)):
      raise TypeException(
          'increaseVisual', value, QQuickIndicatorButton, NoneType)
    #  writes the data member QQuickIndicatorButton *
    #      QQuickScrollBarPrivate::increaseVisual
    self.uglySide.call(
        'ritual_set_22QQuickScrollBarPrivate14increaseVisual',
        self._addressOf(value),
    )

  @size.SET
  def _setSize(self, value: float) -> None:
    """
    Writes Qt's data member 'qreal QQuickScrollBarPrivate::size'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (int, float)):
      raise TypeException('size', value, int, float)
    #  writes the data member qreal QQuickScrollBarPrivate::size
    self.uglySide.call('ritual_set_22QQuickScrollBarPrivate4size', value)

  @position.SET
  def _setPosition(self, value: float) -> None:
    """
    Writes Qt's data member 'qreal QQuickScrollBarPrivate::position'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (int, float)):
      raise TypeException('position', value, int, float)
    #  writes the data member qreal QQuickScrollBarPrivate::position
    self.uglySide.call('ritual_set_22QQuickScrollBarPrivate8position', value)

  @stepSize.SET
  def _setStepSize(self, value: float) -> None:
    """
    Writes Qt's data member 'qreal QQuickScrollBarPrivate::stepSize'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (int, float)):
      raise TypeException('stepSize', value, int, float)
    #  writes the data member qreal QQuickScrollBarPrivate::stepSize
    self.uglySide.call('ritual_set_22QQuickScrollBarPrivate8stepSize', value)

  @offset.SET
  def _setOffset(self, value: float) -> None:
    """
    Writes Qt's data member 'qreal QQuickScrollBarPrivate::offset'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (int, float)):
      raise TypeException('offset', value, int, float)
    #  writes the data member qreal QQuickScrollBarPrivate::offset
    self.uglySide.call('ritual_set_22QQuickScrollBarPrivate6offset', value)

  @minimumSize.SET
  def _setMinimumSize(self, value: float) -> None:
    """
    Writes Qt's data member 'qreal QQuickScrollBarPrivate::minimumSize'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (int, float)):
      raise TypeException('minimumSize', value, int, float)
    #  writes the data member qreal QQuickScrollBarPrivate::minimumSize
    self.uglySide.call(
        'ritual_set_22QQuickScrollBarPrivate11minimumSize', value,
    )

  @active.SET
  def _setActive(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool QQuickScrollBarPrivate::active'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('active', value, bool)
    #  writes the data member bool QQuickScrollBarPrivate::active
    self.uglySide.call('ritual_set_22QQuickScrollBarPrivate6active', value)

  @pressed.SET
  def _setPressed(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool QQuickScrollBarPrivate::pressed'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('pressed', value, bool)
    #  writes the data member bool QQuickScrollBarPrivate::pressed
    self.uglySide.call('ritual_set_22QQuickScrollBarPrivate7pressed', value)

  @moving.SET
  def _setMoving(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool QQuickScrollBarPrivate::moving'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('moving', value, bool)
    #  writes the data member bool QQuickScrollBarPrivate::moving
    self.uglySide.call('ritual_set_22QQuickScrollBarPrivate6moving', value)

  @interactive.SET
  def _setInteractive(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool QQuickScrollBarPrivate::interactive'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('interactive', value, bool)
    #  writes the data member bool QQuickScrollBarPrivate::interactive
    self.uglySide.call(
        'ritual_set_22QQuickScrollBarPrivate11interactive', value,
    )

  @explicitInteractive.SET
  def _setExplicitInteractive(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool
    QQuickScrollBarPrivate::explicitInteractive'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('explicitInteractive', value, bool)
    #  writes the data member bool
    #      QQuickScrollBarPrivate::explicitInteractive
    self.uglySide.call(
        'ritual_set_22QQuickScrollBarPrivate19explicitInteractive', value,
    )

  @orientation.SET
  def _setOrientation(self, value: Qt.Orientation) -> None:
    """
    Writes Qt's data member 'Qt::Orientation
    QQuickScrollBarPrivate::orientation'. Anything but what the member holds
    is refused with 'TypeException'.
    """
    if not isinstance(value, Qt.Orientation):
      raise TypeException('orientation', value, Qt.Orientation)
    #  writes the data member Qt::Orientation
    #      QQuickScrollBarPrivate::orientation
    self.uglySide.call(
        'ritual_set_22QQuickScrollBarPrivate11orientation', value.value,
    )

  @snapMode.SET
  def _setSnapMode(self, value: QQuickScrollBar.SnapMode) -> None:
    """
    Writes Qt's data member 'QQuickScrollBar::SnapMode
    QQuickScrollBarPrivate::snapMode'. Anything but what the member holds is
    refused with 'TypeException'.
    """
    if not isinstance(value, QQuickScrollBar.SnapMode):
      raise TypeException('snapMode', value, QQuickScrollBar.SnapMode)
    #  writes the data member QQuickScrollBar::SnapMode
    #      QQuickScrollBarPrivate::snapMode
    self.uglySide.call(
        'ritual_set_22QQuickScrollBarPrivate8snapMode', value.value,
    )

  @policy.SET
  def _setPolicy(self, value: QQuickScrollBar.Policy) -> None:
    """
    Writes Qt's data member 'QQuickScrollBar::Policy
    QQuickScrollBarPrivate::policy'. Anything but what the member holds is
    refused with 'TypeException'.
    """
    if not isinstance(value, QQuickScrollBar.Policy):
      raise TypeException('policy', value, QQuickScrollBar.Policy)
    #  writes the data member QQuickScrollBar::Policy
    #      QQuickScrollBarPrivate::policy
    self.uglySide.call(
        'ritual_set_22QQuickScrollBarPrivate6policy', value.value,
    )

  @overload(float)
  @overload(float, bool)
  def setPosition(
      self,
      position: float,
      notifyVisualChange: bool = True,
  ) -> None:
    """
    Calls Qt's 'void QQuickScrollBarPrivate::setPosition(qreal position, bool
    notifyVisualChange)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickscrollbarprivate.html#setPosition

    Parameters
    ----------

    position : float
      Passed on as it is.

    notifyVisualChange : bool
      Passed on as it is. May be left out, as in Qt: it is then True.
    """
    #  void QQuickScrollBarPrivate::setPosition(qreal position, bool
    #      notifyVisualChange)
    self.uglySide.call(
        'ritual_ZN22QQuickScrollBarPrivate11setPositionEdb',
        position, notifyVisualChange,
    )

  @overload(bool)
  def setInteractive(self, interactive: bool) -> None:
    """
    Calls Qt's 'void QQuickScrollBarPrivate::setInteractive(bool
    interactive)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickscrollbarprivate.html#setInteractive

    Parameters
    ----------

    interactive : bool
      Passed on as it is.
    """
    #  void QQuickScrollBarPrivate::setInteractive(bool interactive)
    self.uglySide.call(
        'ritual_ZN22QQuickScrollBarPrivate14setInteractiveEb', interactive,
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
    'QQuickScrollBarPrivate::QQuickScrollBarPrivate()', which is called at
    the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickscrollbarprivate.html#QQuickScrollBarPrivate
    """
    #  QQuickScrollBarPrivate::QQuickScrollBarPrivate()
    self._noteCreation(QQuickScrollBarPrivate, lambda: Rituals.callFrom(
        'QtQuickTemplates2', 'ritual_ZN22QQuickScrollBarPrivateC1Ev',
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

  def q_func(self) -> Optional[QQuickScrollBar]:
    """
    Calls Qt's 'QQuickScrollBar *QQuickScrollBarPrivate::q_func()'.

    Qt's own words: https://doc.qt.io/qt-6/qquickscrollbarprivate.html#q_func

    Returns
    -------

    Optional[QQuickScrollBar]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QQuickScrollBar *QQuickScrollBarPrivate::q_func()
    address = self.uglySide.call(
        'ritual_ZN22QQuickScrollBarPrivate6q_funcEv',
    )
    return QQuickScrollBar._cuteAt(address)

  def updateActive(self) -> None:
    """
    Calls Qt's 'void QQuickScrollBarPrivate::updateActive()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickscrollbarprivate.html#updateActive
    """
    #  void QQuickScrollBarPrivate::updateActive()
    self.uglySide.call('ritual_ZN22QQuickScrollBarPrivate12updateActiveEv')

  def resizeContent(self) -> None:
    """
    Calls Qt's 'void QQuickScrollBarPrivate::resizeContent()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickscrollbarprivate.html#resizeContent
    """
    #  void QQuickScrollBarPrivate::resizeContent()
    ritual = 'ritual_ZN22QQuickScrollBarPrivate13resizeContentEv'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZN22QQuickScrollBarPrivate13resizeContentEv'
    self.uglySide.call(ritual)

  @overload(QQuickItem)
  @overload(NoneType)
  def itemImplicitWidthChanged(self, item: Optional[QQuickItem]) -> None:
    """
    Calls Qt's 'void
    QQuickScrollBarPrivate::itemImplicitWidthChanged(QQuickItem *item)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickscrollbarprivate.html

    Parameters
    ----------

    item : Optional[QQuickItem]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QQuickScrollBarPrivate::itemImplicitWidthChanged(QQuickItem
    #      *item)
    ritual = (
        'ritual_ZN22QQuickScrollBarPrivate24itemImplicitWidthChangedEP10QQu'
        'ickItem')
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZN22QQuickScrollBarPrivate24itemImplicitWidthChangedE'
          'P10QQuickItem')
    self.uglySide.call(ritual, self._addressOf(item))

  @overload(QQuickItem)
  @overload(NoneType)
  def itemImplicitHeightChanged(self, item: Optional[QQuickItem]) -> None:
    """
    Calls Qt's 'void
    QQuickScrollBarPrivate::itemImplicitHeightChanged(QQuickItem *item)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickscrollbarprivate.html

    Parameters
    ----------

    item : Optional[QQuickItem]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void QQuickScrollBarPrivate::itemImplicitHeightChanged(QQuickItem
    #      *item)
    ritual = (
        'ritual_ZN22QQuickScrollBarPrivate25itemImplicitHeightChangedEP10QQ'
        'uickItem')
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZN22QQuickScrollBarPrivate25itemImplicitHeightChanged'
          'EP10QQuickItem')
    self.uglySide.call(ritual, self._addressOf(item))

  @overload(QPointF, int)
  def handlePress(self, point: QPointF, timestamp: int) -> bool:
    """
    Calls Qt's 'bool QQuickScrollBarPrivate::handlePress(const QPointF
    &point, ulong timestamp)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickscrollbarprivate.html#handlePress

    Parameters
    ----------

    point : QPointF
      Passed on as a value: Qt reads the C++ QPointF, which stays Python's
      own.

    timestamp : int
      Passed on as it is.
    """
    #  bool QQuickScrollBarPrivate::handlePress(const QPointF &point, ulong
    #      timestamp)
    ritual = 'ritual_ZN22QQuickScrollBarPrivate11handlePressERK7QPointFm'
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZN22QQuickScrollBarPrivate11handlePressERK7QPointFm')
    return self.uglySide.call(
        ritual, self._valueOf(point, 'QPointF'), timestamp,
    )

  @overload(QPointF, int)
  def handleMove(self, point: QPointF, timestamp: int) -> bool:
    """
    Calls Qt's 'bool QQuickScrollBarPrivate::handleMove(const QPointF &point,
    ulong timestamp)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickscrollbarprivate.html#handleMove

    Parameters
    ----------

    point : QPointF
      Passed on as a value: Qt reads the C++ QPointF, which stays Python's
      own.

    timestamp : int
      Passed on as it is.
    """
    #  bool QQuickScrollBarPrivate::handleMove(const QPointF &point, ulong
    #      timestamp)
    ritual = 'ritual_ZN22QQuickScrollBarPrivate10handleMoveERK7QPointFm'
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZN22QQuickScrollBarPrivate10handleMoveERK7QPointFm')
    return self.uglySide.call(
        ritual, self._valueOf(point, 'QPointF'), timestamp,
    )

  @overload(QPointF, int)
  def handleRelease(self, point: QPointF, timestamp: int) -> bool:
    """
    Calls Qt's 'bool QQuickScrollBarPrivate::handleRelease(const QPointF
    &point, ulong timestamp)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickscrollbarprivate.html#handleRelease

    Parameters
    ----------

    point : QPointF
      Passed on as a value: Qt reads the C++ QPointF, which stays Python's
      own.

    timestamp : int
      Passed on as it is.
    """
    #  bool QQuickScrollBarPrivate::handleRelease(const QPointF &point, ulong
    #      timestamp)
    ritual = 'ritual_ZN22QQuickScrollBarPrivate13handleReleaseERK7QPointFm'
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZN22QQuickScrollBarPrivate13handleReleaseERK7QPointFm')
    return self.uglySide.call(
        ritual, self._valueOf(point, 'QPointF'), timestamp,
    )

  def handleUngrab(self) -> None:
    """
    Calls Qt's 'void QQuickScrollBarPrivate::handleUngrab()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickscrollbarprivate.html#handleUngrab
    """
    #  void QQuickScrollBarPrivate::handleUngrab()
    ritual = 'ritual_ZN22QQuickScrollBarPrivate12handleUngrabEv'
    if self.uglySide.isOurs():
      ritual = 'ritual_own_ZN22QQuickScrollBarPrivate12handleUngrabEv'
    self.uglySide.call(ritual)

  @overload(VisualArea, VisualArea)
  def visualAreaChange(
      self,
      newVisualArea: VisualArea,
      oldVisualArea: VisualArea,
  ) -> None:
    """
    Calls Qt's 'void QQuickScrollBarPrivate::visualAreaChange(const
    VisualArea &newVisualArea, const VisualArea &oldVisualArea)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickscrollbarprivate.html#visualAreaChange

    Parameters
    ----------

    newVisualArea : VisualArea
      Passed on as a value: Qt reads the C++
      QQuickScrollBarPrivate::VisualArea, which stays Python's own.

    oldVisualArea : VisualArea
      Passed on as a value: Qt reads the C++
      QQuickScrollBarPrivate::VisualArea, which stays Python's own.
    """
    #  void QQuickScrollBarPrivate::visualAreaChange(const VisualArea
    #      &newVisualArea, const VisualArea &oldVisualArea)
    self.uglySide.call(
        'ritual_ZN22QQuickScrollBarPrivate16visualAreaChangeERKNS_10VisualA'
        'reaES2_',
        self._valueOf(newVisualArea), self._valueOf(oldVisualArea),
    )

  @overload(QPointF)
  @overload(QPointF, bool)
  @overload(QPointF, NoneType)
  def updateHover(
      self,
      pos: QPointF,
      newHoverState: Optional[bool] = None,
  ) -> None:
    """
    Calls Qt's 'void QQuickScrollBarPrivate::updateHover(const QPointF &pos,
    std::optional<bool> newHoverState)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickscrollbarprivate.html#updateHover

    Parameters
    ----------

    pos : QPointF
      Passed on as a value: Qt reads the C++ QPointF, which stays Python's
      own.

    newHoverState : Optional[bool]
      Passed on as it is. None is passed on as no value. May be left out, as
      in Qt: it is then None.
    """
    #  void QQuickScrollBarPrivate::updateHover(const QPointF &pos,
    #      std::optional<bool> newHoverState)
    newHoverState = self._memoryOf(
        None if newHoverState is None else [newHoverState], ctypes.c_bool)
    self.uglySide.call(
        'ritual_ZN22QQuickScrollBarPrivate11updateHoverERK7QPointFSt8option'
        'alIbE',
        self._valueOf(pos, 'QPointF'), newHoverState[0],
    )
