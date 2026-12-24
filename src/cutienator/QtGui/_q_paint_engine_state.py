"""
QPaintEngineState binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtGui/qpaintengine.h, Qt 6.12.0. Changes made here are lost, save
#  '__eldritch_class__', written by hand on 2026-12-13, and 'painter',
#  written by hand on 2026-12-24, and kept by hand; see
#  bin/dev_tooling/by_hand.txt.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.waitaminute import TypeException

from ..cute import CuteMixin, MetaCute
from ..occult import Rituals
from ..QtCore import Qt
from . import QPaintEngine, QPainter

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Optional

  from ..QtCore import QPointF
  from . import QBrush, QFont, QPainterPath, QPen, QRegion, QTransform


class QPaintEngineState(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's QPaintEngineState: a plain Python object standing in
  front of one C++ QPaintEngineState.

  C++ hands a QPaintEngineState around as a copy, so every C++
  QPaintEngineState behind a cute one is Python's own: it is removed, by the
  ritual named in '__delete_ritual__', when the cute object goes.

  What exists
  -----------

  Every function of Qt's QPaintEngineState that has a ritual and that Python
  can call so far, 18 names in all: 'state', 'pen', 'brush', 'brushOrigin',
  'backgroundBrush', 'backgroundMode', 'font', 'transform', 'clipOperation',
  'clipRegion', 'clipPath', 'isClipEnabled', 'renderHints',
  'compositionMode', 'opacity', 'painter', 'brushNeedsResolving',
  'penNeedsResolving'. It can be made from Python, in 2 ways; see '__init__'.
  The data members of Qt's QPaintEngineState that Python can read are
  attributes, 1 in all: 'dirtyFlags'; see the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QPaintEngineState::~QPaintEngineState()': the destructor: Python
    removes its C++ QPaintEngineState by it, and has no other use for it.

  What to expect
  --------------

  - The C++ QPaintEngineState is created at the first use, not by
    'QPaintEngineState(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a QPaintEngineState back gives a copy the ritual made
    for Python, in a new cute QPaintEngineState.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QPaintEngineState'

  #  An eldritch class (written by hand on 2026-12-13, the ledger's P4): a
  #  program may use a QPaintEngineState and may not make one. Qt's QPainter
  #  alone makes them, and hands them to a paint engine. Qt reads one a
  #  program made past its end, which ends the program in 'clipPath()',
  #  'backgroundBrush()' and 'pen()'. So calling the class raises
  #  'EldritchError'; see 'MetaCute.isEldritch'.
  __eldritch_class__ = True

  #  Qt's '~QPaintEngineState()'. Naming it makes this a value class: Python
  #  owns every C++ QPaintEngineState behind a cute one, and removes it by
  #  this ritual.
  __delete_ritual__ = 'ritual_ZN17QPaintEngineStateD1Ev'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QPaintEngineState, each read and written by
  #  rituals of its own. A member that is a value of a class is read in
  #  place: what reading it gives stands for the member itself, so a change
  #  made through it changes this object, as in C++. One that cannot be
  #  changed has no function writing it, and writing it is refused.
  dirtyFlags = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @dirtyFlags.GET
  def _getDirtyFlags(self) -> QPaintEngine.DirtyFlags:
    """
    Reads Qt's data member 'QPaintEngine::DirtyFlags
    QPaintEngineState::dirtyFlags'.
    """
    #  reads the data member QPaintEngine::DirtyFlags
    #      QPaintEngineState::dirtyFlags
    return QPaintEngine.DirtyFlags(self.uglySide.call(
        'ritual_get_17QPaintEngineState10dirtyFlags',
    ))

  def state(self) -> QPaintEngine.DirtyFlags:
    """
    Calls Qt's 'QPaintEngine::DirtyFlags QPaintEngineState::state() const'.

    Qt's own words: https://doc.qt.io/qt-6/qpaintenginestate.html#state

    Returns
    -------

    QPaintEngine.DirtyFlags
      The value standing for the combination Qt gave back.
    """
    #  QPaintEngine::DirtyFlags QPaintEngineState::state() const
    return QPaintEngine.DirtyFlags(self.uglySide.call(
        'ritual_ZNK17QPaintEngineState5stateEv',
    ))

  def pen(self) -> QPen:
    """
    Calls Qt's 'QPen QPaintEngineState::pen() const'.

    Qt's own words: https://doc.qt.io/qt-6/qpaintenginestate.html#pen

    Returns
    -------

    QPen
      A new cute QPen around the copy Qt gave back. Python owns it.
    """
    #  QPen QPaintEngineState::pen() const
    address = self.uglySide.call('ritual_ZNK17QPaintEngineState3penEv')
    from . import QPen
    return QPen._cuteOwning(address)

  def brush(self) -> QBrush:
    """
    Calls Qt's 'QBrush QPaintEngineState::brush() const'.

    Qt's own words: https://doc.qt.io/qt-6/qpaintenginestate.html#brush

    Returns
    -------

    QBrush
      A new cute QBrush around the copy Qt gave back. Python owns it.
    """
    #  QBrush QPaintEngineState::brush() const
    address = self.uglySide.call('ritual_ZNK17QPaintEngineState5brushEv')
    from . import QBrush
    return QBrush._cuteOwning(address)

  def brushOrigin(self) -> QPointF:
    """
    Calls Qt's 'QPointF QPaintEngineState::brushOrigin() const'.

    Qt's own words: https://doc.qt.io/qt-6/qpaintenginestate.html#brushOrigin

    Returns
    -------

    QPointF
      A new cute QPointF around the copy Qt gave back. Python owns it.
    """
    #  QPointF QPaintEngineState::brushOrigin() const
    address = self.uglySide.call(
        'ritual_ZNK17QPaintEngineState11brushOriginEv',
    )
    from ..QtCore import QPointF
    return QPointF._cuteOwning(address)

  def backgroundBrush(self) -> QBrush:
    """
    Calls Qt's 'QBrush QPaintEngineState::backgroundBrush() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qpaintenginestate.html#backgroundBrush

    Returns
    -------

    QBrush
      A new cute QBrush around the copy Qt gave back. Python owns it.
    """
    #  QBrush QPaintEngineState::backgroundBrush() const
    address = self.uglySide.call(
        'ritual_ZNK17QPaintEngineState15backgroundBrushEv',
    )
    from . import QBrush
    return QBrush._cuteOwning(address)

  def backgroundMode(self) -> Qt.BGMode:
    """
    Calls Qt's 'Qt::BGMode QPaintEngineState::backgroundMode() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qpaintenginestate.html#backgroundMode

    Returns
    -------

    Qt.BGMode
      The member standing for the number Qt gave back. For a number Qt gives
      no name it is the member without a name that 'Qt.BGMode(number)' gives.
    """
    #  Qt::BGMode QPaintEngineState::backgroundMode() const
    return Qt.BGMode(self.uglySide.call(
        'ritual_ZNK17QPaintEngineState14backgroundModeEv',
    ))

  def font(self) -> QFont:
    """
    Calls Qt's 'QFont QPaintEngineState::font() const'.

    Qt's own words: https://doc.qt.io/qt-6/qpaintenginestate.html#font

    Returns
    -------

    QFont
      A new cute QFont around the copy Qt gave back. Python owns it.
    """
    #  QFont QPaintEngineState::font() const
    address = self.uglySide.call('ritual_ZNK17QPaintEngineState4fontEv')
    from . import QFont
    return QFont._cuteOwning(address)

  def transform(self) -> QTransform:
    """
    Calls Qt's 'QTransform QPaintEngineState::transform() const'.

    Qt's own words: https://doc.qt.io/qt-6/qpaintenginestate.html#transform

    Returns
    -------

    QTransform
      A new cute QTransform around the copy Qt gave back. Python owns it.
    """
    #  QTransform QPaintEngineState::transform() const
    address = self.uglySide.call('ritual_ZNK17QPaintEngineState9transformEv')
    from . import QTransform
    return QTransform._cuteOwning(address)

  def clipOperation(self) -> Qt.ClipOperation:
    """
    Calls Qt's 'Qt::ClipOperation QPaintEngineState::clipOperation() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qpaintenginestate.html#clipOperation

    Returns
    -------

    Qt.ClipOperation
      The member standing for the number Qt gave back. For a number Qt gives
      no name it is the member without a name that 'Qt.ClipOperation(number)'
      gives.
    """
    #  Qt::ClipOperation QPaintEngineState::clipOperation() const
    return Qt.ClipOperation(self.uglySide.call(
        'ritual_ZNK17QPaintEngineState13clipOperationEv',
    ))

  def clipRegion(self) -> QRegion:
    """
    Calls Qt's 'QRegion QPaintEngineState::clipRegion() const'.

    Qt's own words: https://doc.qt.io/qt-6/qpaintenginestate.html#clipRegion

    Returns
    -------

    QRegion
      A new cute QRegion around the copy Qt gave back. Python owns it.
    """
    #  QRegion QPaintEngineState::clipRegion() const
    address = self.uglySide.call(
        'ritual_ZNK17QPaintEngineState10clipRegionEv',
    )
    from . import QRegion
    return QRegion._cuteOwning(address)

  def clipPath(self) -> QPainterPath:
    """
    Calls Qt's 'QPainterPath QPaintEngineState::clipPath() const'.

    Qt's own words: https://doc.qt.io/qt-6/qpaintenginestate.html#clipPath

    Returns
    -------

    QPainterPath
      A new cute QPainterPath around the copy Qt gave back. Python owns it.
    """
    #  QPainterPath QPaintEngineState::clipPath() const
    address = self.uglySide.call('ritual_ZNK17QPaintEngineState8clipPathEv')
    from . import QPainterPath
    return QPainterPath._cuteOwning(address)

  def isClipEnabled(self) -> bool:
    """
    Calls Qt's 'bool QPaintEngineState::isClipEnabled() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qpaintenginestate.html#isClipEnabled
    """
    #  bool QPaintEngineState::isClipEnabled() const
    return self.uglySide.call(
        'ritual_ZNK17QPaintEngineState13isClipEnabledEv',
    )

  def renderHints(self) -> QPainter.RenderHints:
    """
    Calls Qt's 'QPainter::RenderHints QPaintEngineState::renderHints()
    const'.

    Qt's own words: https://doc.qt.io/qt-6/qpaintenginestate.html#renderHints

    Returns
    -------

    QPainter.RenderHints
      The value standing for the combination Qt gave back.
    """
    #  QPainter::RenderHints QPaintEngineState::renderHints() const
    return QPainter.RenderHints(self.uglySide.call(
        'ritual_ZNK17QPaintEngineState11renderHintsEv',
    ))

  def compositionMode(self) -> QPainter.CompositionMode:
    """
    Calls Qt's 'QPainter::CompositionMode
    QPaintEngineState::compositionMode() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qpaintenginestate.html#compositionMode

    Returns
    -------

    QPainter.CompositionMode
      The member standing for the number Qt gave back. For a number Qt gives
      no name it is the member without a name that
      'QPainter.CompositionMode(number)' gives.
    """
    #  QPainter::CompositionMode QPaintEngineState::compositionMode() const
    return QPainter.CompositionMode(self.uglySide.call(
        'ritual_ZNK17QPaintEngineState15compositionModeEv',
    ))

  def opacity(self) -> float:
    """
    Calls Qt's 'qreal QPaintEngineState::opacity() const'.

    Qt's own words: https://doc.qt.io/qt-6/qpaintenginestate.html#opacity
    """
    #  qreal QPaintEngineState::opacity() const
    return self.uglySide.call('ritual_ZNK17QPaintEngineState7opacityEv')

  def painter(self) -> Optional[QPainter]:
    """
    Calls Qt's 'QPainter *QPaintEngineState::painter() const'.

    Qt's own words: https://doc.qt.io/qt-6/qpaintenginestate.html#painter

    Returns
    -------

    Optional[QPainter]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QPainter *QPaintEngineState::painter() const
    return self._cuteOfOwn(
        QPainter, 'ritual_ZNK17QPaintEngineState7painterEv')

  def brushNeedsResolving(self) -> bool:
    """
    Calls Qt's 'bool QPaintEngineState::brushNeedsResolving() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qpaintenginestate.html#brushNeedsResolving
    """
    #  bool QPaintEngineState::brushNeedsResolving() const
    return self.uglySide.call(
        'ritual_ZNK17QPaintEngineState19brushNeedsResolvingEv',
    )

  def penNeedsResolving(self) -> bool:
    """
    Calls Qt's 'bool QPaintEngineState::penNeedsResolving() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qpaintenginestate.html#penNeedsResolving
    """
    #  bool QPaintEngineState::penNeedsResolving() const
    return self.uglySide.call(
        'ritual_ZNK17QPaintEngineState17penNeedsResolvingEv',
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @dirtyFlags.SET
  def _setDirtyFlags(self, value: QPaintEngine.DirtyFlags) -> None:
    """
    Writes Qt's data member 'QPaintEngine::DirtyFlags
    QPaintEngineState::dirtyFlags'. Anything but what the member holds is
    refused with 'TypeException'.
    """
    if not isinstance(value, QPaintEngine.DirtyFlags):
      raise TypeException('dirtyFlags', value, QPaintEngine.DirtyFlags)
    #  writes the data member QPaintEngine::DirtyFlags
    #      QPaintEngineState::dirtyFlags
    self.uglySide.call(
        'ritual_set_17QPaintEngineState10dirtyFlags', value.value,
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __copy__(self) -> QPaintEngineState:
    """
    Gives a new QPaintEngineState made by Qt's copy constructor: a C++
    QPaintEngineState of its own, which Python owns, holding what this one
    holds.
    """
    return QPaintEngineState(self)

  def __deepcopy__(self, memo: dict) -> QPaintEngineState:
    """As '__copy__': C++ copies a QPaintEngineState whole."""
    return QPaintEngineState(self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload()
  def __init__(self) -> None:
    """
    Notes what was given, for Qt's 'QPaintEngineState::QPaintEngineState()',
    which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qpaintenginestate.html#QPaintEngineState
    """
    #  QPaintEngineState::QPaintEngineState()
    self._noteCreation(QPaintEngineState, lambda: Rituals.callFrom(
        'QtGui', 'ritual_ZN17QPaintEngineStateC1Ev',
    ))

  @overload(THIS)
  def __init__(self, other: QPaintEngineState) -> None:
    """
    Calls Qt's 'QPaintEngineState::QPaintEngineState(const QPaintEngineState
    &other)' at once, as C++ does: Qt reads what it is handed as it is now.

    Qt's own words:
    https://doc.qt.io/qt-6/qpaintenginestate.html#QPaintEngineState

    Parameters
    ----------

    other : QPaintEngineState
      Passed on as a value: Qt reads the C++ QPaintEngineState, which stays
      Python's own.
    """
    #  QPaintEngineState::QPaintEngineState(const QPaintEngineState &other)
    self._noteCreation(QPaintEngineState, lambda: Rituals.callFrom(
        'QtGui', 'ritual_ZN17QPaintEngineStateC1ERKS_', self._valueOf(other),
    ))
    self._getUglySide()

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
