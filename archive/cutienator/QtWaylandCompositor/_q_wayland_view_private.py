"""
QWaylandViewPrivate binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtWaylandCompositor/6.12.0/QtWaylandCompositor/private/qwaylandview_p.h,
#  Qt 6.12.0. Changes made here are lost.
#
#  Qt means QWaylandViewPrivate to be private: it declares the class in a
#  header it calls private. cutienator does not care. Qt hands objects of the
#  class out all the same, and a class we are handed is a class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.waitaminute import TypeException

from ..cute import CuteMixin, WAIT
from ..occult import Rituals
from ..QtCore import QObjectPrivate

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Never, Optional

  from . import QWaylandView
else:
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  QWaylandView = WAIT['QWaylandView']

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class QWaylandViewPrivate(QObjectPrivate):
  """
  The cute side of Qt's QWaylandViewPrivate: a plain Python object standing
  in front of one C++ QWaylandViewPrivate.

  It is built on the cute 'QObjectPrivate', as Qt's QWaylandViewPrivate is
  built on Qt's QObjectPrivate, and has everything that class has.

  What exists
  -----------

  Every function of Qt's QWaylandViewPrivate that has a ritual and that
  Python can call so far, 3 names in all: 'q_func', 'get',
  'clearFrontBuffer'. It can be made from Python, in 1 way; see '__init__'.
  The data members of Qt's QWaylandViewPrivate that Python can read are
  attributes, 14 in all: 'renderObject', 'surface', 'output', 'requestedPos',
  'currentBuffer', 'currentDamage', 'nextBuffer', 'nextDamage',
  'nextBufferCommitted', 'bufferLocked', 'broadcastRequestedPositionChanged',
  'forceAdvanceSucceed', 'allowDiscardFrontBuffer',
  'independentFrameCallback'; see the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'const QWaylandView *QWaylandViewPrivate::q_func() const': takes in
    Python what 'QWaylandView *QWaylandViewPrivate::q_func()' takes.

  What has no ritual
  ------------------

  2 of the 7 functions Qt declares: 1 Qt's library has no name for it, and
  its code in Qt's source does not compile apart from its file; 1 leans on
  'QWaylandViewPrivate.

  What to expect
  --------------

  - The C++ QWaylandViewPrivate is created at the first use, not by
    'QWaylandViewPrivate(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++ QWaylandViewPrivate.
  - Each name of Qt's QWaylandViewPrivate that has no cute function yet,
    'markSurfaceAsDestroyed', 'setSurface', holds a function that raises
    'NotImplementedError', and its docstring says why.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @staticmethod
  @overload(QWaylandView)
  @overload(NoneType)
  def get(view: Optional[QWaylandView]) -> Optional[QWaylandViewPrivate]:
    """
    Calls Qt's 'QWaylandViewPrivate *QWaylandViewPrivate::get(QWaylandView
    *view)'.

    Qt's own words: https://doc.qt.io/qt-6/qwaylandviewprivate.html#get

    Parameters
    ----------

    view : Optional[QWaylandView]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    Returns
    -------

    Optional[QWaylandViewPrivate]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QWaylandViewPrivate *QWaylandViewPrivate::get(QWaylandView *view)
    address = Rituals.callFrom(
        'QtWaylandCompositor',
        'ritual_ZN19QWaylandViewPrivate3getEP12QWaylandView',
        CuteMixin._addressOf(view),
    )
    return QWaylandViewPrivate._cuteAt(address)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QWaylandViewPrivate'

  #  A C++ QWaylandViewPrivate Python makes is of a Cute++ class, in which
  #  Python can take functions over. This ritual hands one over; see
  #  'CuteMixin._takeOver'.
  __take_ritual__ = 'ritual_take_QWaylandViewPrivate'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QWaylandViewPrivate, each read and written by
  #  rituals of its own. A member that is a value of a class is read in
  #  place: what reading it gives stands for the member itself, so a change
  #  made through it changes this object, as in C++. One that cannot be
  #  changed has no function writing it, and writing it is refused.
  renderObject = Field()
  surface = Field()
  output = Field()
  requestedPos = Field()
  currentBuffer = Field()
  currentDamage = Field()
  nextBuffer = Field()
  nextDamage = Field()
  nextBufferCommitted = Field()
  bufferLocked = Field()
  broadcastRequestedPositionChanged = Field()
  forceAdvanceSucceed = Field()
  allowDiscardFrontBuffer = Field()
  independentFrameCallback = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @renderObject.GET
  def _getRenderObject(self) -> Optional[QObject]:
    """
    Reads Qt's data member 'QObject * QWaylandViewPrivate::renderObject'.
    """
    #  reads the data member QObject * QWaylandViewPrivate::renderObject
    address = self.uglySide.call(
        'ritual_get_19QWaylandViewPrivate12renderObject',
    )
    from ..QtCore import QObject
    return QObject._cuteAt(address)

  @surface.GET
  def _getSurface(self) -> Optional[QWaylandSurface]:
    """
    Reads Qt's data member 'QWaylandSurface * QWaylandViewPrivate::surface'.
    """
    #  reads the data member QWaylandSurface * QWaylandViewPrivate::surface
    address = self.uglySide.call('ritual_get_19QWaylandViewPrivate7surface')
    from . import QWaylandSurface
    return QWaylandSurface._cuteAt(address)

  @output.GET
  def _getOutput(self) -> Optional[QWaylandOutput]:
    """
    Reads Qt's data member 'QWaylandOutput * QWaylandViewPrivate::output'.
    """
    #  reads the data member QWaylandOutput * QWaylandViewPrivate::output
    address = self.uglySide.call('ritual_get_19QWaylandViewPrivate6output')
    from . import QWaylandOutput
    return QWaylandOutput._cuteAt(address)

  @requestedPos.GET
  def _getRequestedPos(self) -> QPointF:
    """
    Reads Qt's data member 'QPointF QWaylandViewPrivate::requestedPos' in
    place: what it gives stands for the member itself, and a change made
    through it changes this QWaylandViewPrivate. It keeps this object alive
    while it is held.
    """
    #  reads the data member QPointF QWaylandViewPrivate::requestedPos
    address = self.uglySide.call(
        'ritual_get_19QWaylandViewPrivate12requestedPos',
    )
    from ..QtCore import QPointF
    return QPointF._cuteInside(address, self)

  @currentBuffer.GET
  def _getCurrentBuffer(self) -> QWaylandBufferRef:
    """
    Reads Qt's data member 'QWaylandBufferRef
    QWaylandViewPrivate::currentBuffer' in place: what it gives stands for
    the member itself, and a change made through it changes this
    QWaylandViewPrivate. It keeps this object alive while it is held.
    """
    #  reads the data member QWaylandBufferRef
    #      QWaylandViewPrivate::currentBuffer
    address = self.uglySide.call(
        'ritual_get_19QWaylandViewPrivate13currentBuffer',
    )
    from . import QWaylandBufferRef
    return QWaylandBufferRef._cuteInside(address, self)

  @currentDamage.GET
  def _getCurrentDamage(self) -> QRegion:
    """
    Reads Qt's data member 'QRegion QWaylandViewPrivate::currentDamage' in
    place: what it gives stands for the member itself, and a change made
    through it changes this QWaylandViewPrivate. It keeps this object alive
    while it is held.
    """
    #  reads the data member QRegion QWaylandViewPrivate::currentDamage
    address = self.uglySide.call(
        'ritual_get_19QWaylandViewPrivate13currentDamage',
    )
    from ..QtGui import QRegion
    return QRegion._cuteInside(address, self)

  @nextBuffer.GET
  def _getNextBuffer(self) -> QWaylandBufferRef:
    """
    Reads Qt's data member 'QWaylandBufferRef
    QWaylandViewPrivate::nextBuffer' in place: what it gives stands for the
    member itself, and a change made through it changes this
    QWaylandViewPrivate. It keeps this object alive while it is held.
    """
    #  reads the data member QWaylandBufferRef
    #      QWaylandViewPrivate::nextBuffer
    address = self.uglySide.call(
        'ritual_get_19QWaylandViewPrivate10nextBuffer',
    )
    from . import QWaylandBufferRef
    return QWaylandBufferRef._cuteInside(address, self)

  @nextDamage.GET
  def _getNextDamage(self) -> QRegion:
    """
    Reads Qt's data member 'QRegion QWaylandViewPrivate::nextDamage' in
    place: what it gives stands for the member itself, and a change made
    through it changes this QWaylandViewPrivate. It keeps this object alive
    while it is held.
    """
    #  reads the data member QRegion QWaylandViewPrivate::nextDamage
    address = self.uglySide.call(
        'ritual_get_19QWaylandViewPrivate10nextDamage',
    )
    from ..QtGui import QRegion
    return QRegion._cuteInside(address, self)

  @nextBufferCommitted.GET
  def _getNextBufferCommitted(self) -> bool:
    """
    Reads Qt's data member 'bool QWaylandViewPrivate::nextBufferCommitted'.
    """
    #  reads the data member bool QWaylandViewPrivate::nextBufferCommitted
    return self.uglySide.call(
        'ritual_get_19QWaylandViewPrivate19nextBufferCommitted',
    )

  @bufferLocked.GET
  def _getBufferLocked(self) -> bool:
    """
    Reads Qt's data member 'bool QWaylandViewPrivate::bufferLocked'.
    """
    #  reads the data member bool QWaylandViewPrivate::bufferLocked
    return self.uglySide.call(
        'ritual_get_19QWaylandViewPrivate12bufferLocked',
    )

  @broadcastRequestedPositionChanged.GET
  def _getBroadcastRequestedPositionChanged(self) -> bool:
    """
    Reads Qt's data member 'bool
    QWaylandViewPrivate::broadcastRequestedPositionChanged'.
    """
    #  reads the data member bool
    #      QWaylandViewPrivate::broadcastRequestedPositionChanged
    return self.uglySide.call(
        'ritual_get_19QWaylandViewPrivate33broadcastRequestedPositionChange'
        'd',
    )

  @forceAdvanceSucceed.GET
  def _getForceAdvanceSucceed(self) -> bool:
    """
    Reads Qt's data member 'bool QWaylandViewPrivate::forceAdvanceSucceed'.
    """
    #  reads the data member bool QWaylandViewPrivate::forceAdvanceSucceed
    return self.uglySide.call(
        'ritual_get_19QWaylandViewPrivate19forceAdvanceSucceed',
    )

  @allowDiscardFrontBuffer.GET
  def _getAllowDiscardFrontBuffer(self) -> bool:
    """
    Reads Qt's data member 'bool
    QWaylandViewPrivate::allowDiscardFrontBuffer'.
    """
    #  reads the data member bool
    #      QWaylandViewPrivate::allowDiscardFrontBuffer
    return self.uglySide.call(
        'ritual_get_19QWaylandViewPrivate23allowDiscardFrontBuffer',
    )

  @independentFrameCallback.GET
  def _getIndependentFrameCallback(self) -> bool:
    """
    Reads Qt's data member 'bool
    QWaylandViewPrivate::independentFrameCallback'.
    """
    #  reads the data member bool
    #      QWaylandViewPrivate::independentFrameCallback
    return self.uglySide.call(
        'ritual_get_19QWaylandViewPrivate24independentFrameCallback',
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @renderObject.SET
  def _setRenderObject(self, value: QObject) -> None:
    """
    Writes Qt's data member 'QObject * QWaylandViewPrivate::renderObject'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    from ..QtCore import QObject
    if not isinstance(value, (QObject, NoneType)):
      raise TypeException('renderObject', value, QObject, NoneType)
    #  writes the data member QObject * QWaylandViewPrivate::renderObject
    self.uglySide.call(
        'ritual_set_19QWaylandViewPrivate12renderObject',
        self._addressOf(value, 'QObject'),
    )

  @surface.SET
  def _setSurface(self, value: QWaylandSurface) -> None:
    """
    Writes Qt's data member 'QWaylandSurface * QWaylandViewPrivate::surface'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    from . import QWaylandSurface
    if not isinstance(value, (QWaylandSurface, NoneType)):
      raise TypeException('surface', value, QWaylandSurface, NoneType)
    #  writes the data member QWaylandSurface * QWaylandViewPrivate::surface
    self.uglySide.call(
        'ritual_set_19QWaylandViewPrivate7surface', self._addressOf(value),
    )

  @output.SET
  def _setOutput(self, value: QWaylandOutput) -> None:
    """
    Writes Qt's data member 'QWaylandOutput * QWaylandViewPrivate::output'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    from . import QWaylandOutput
    if not isinstance(value, (QWaylandOutput, NoneType)):
      raise TypeException('output', value, QWaylandOutput, NoneType)
    #  writes the data member QWaylandOutput * QWaylandViewPrivate::output
    self.uglySide.call(
        'ritual_set_19QWaylandViewPrivate6output', self._addressOf(value),
    )

  @requestedPos.SET
  def _setRequestedPos(self, value: QPointF) -> None:
    """
    Writes Qt's data member 'QPointF QWaylandViewPrivate::requestedPos'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    from ..QtCore import QPointF
    if not isinstance(value, QPointF):
      raise TypeException('requestedPos', value, QPointF)
    #  writes the data member QPointF QWaylandViewPrivate::requestedPos
    self.uglySide.call(
        'ritual_set_19QWaylandViewPrivate12requestedPos',
        self._valueOf(value, 'QPointF'),
    )

  @currentBuffer.SET
  def _setCurrentBuffer(self, value: QWaylandBufferRef) -> None:
    """
    Writes Qt's data member 'QWaylandBufferRef
    QWaylandViewPrivate::currentBuffer'. Anything but what the member holds
    is refused with 'TypeException'.
    """
    from . import QWaylandBufferRef
    if not isinstance(value, QWaylandBufferRef):
      raise TypeException('currentBuffer', value, QWaylandBufferRef)
    #  writes the data member QWaylandBufferRef
    #      QWaylandViewPrivate::currentBuffer
    self.uglySide.call(
        'ritual_set_19QWaylandViewPrivate13currentBuffer',
        self._valueOf(value),
    )

  @currentDamage.SET
  def _setCurrentDamage(self, value: QRegion) -> None:
    """
    Writes Qt's data member 'QRegion QWaylandViewPrivate::currentDamage'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    from ..QtGui import QRegion
    if not isinstance(value, QRegion):
      raise TypeException('currentDamage', value, QRegion)
    #  writes the data member QRegion QWaylandViewPrivate::currentDamage
    self.uglySide.call(
        'ritual_set_19QWaylandViewPrivate13currentDamage',
        self._valueOf(value),
    )

  @nextBuffer.SET
  def _setNextBuffer(self, value: QWaylandBufferRef) -> None:
    """
    Writes Qt's data member 'QWaylandBufferRef
    QWaylandViewPrivate::nextBuffer'. Anything but what the member holds is
    refused with 'TypeException'.
    """
    from . import QWaylandBufferRef
    if not isinstance(value, QWaylandBufferRef):
      raise TypeException('nextBuffer', value, QWaylandBufferRef)
    #  writes the data member QWaylandBufferRef
    #      QWaylandViewPrivate::nextBuffer
    self.uglySide.call(
        'ritual_set_19QWaylandViewPrivate10nextBuffer', self._valueOf(value),
    )

  @nextDamage.SET
  def _setNextDamage(self, value: QRegion) -> None:
    """
    Writes Qt's data member 'QRegion QWaylandViewPrivate::nextDamage'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    from ..QtGui import QRegion
    if not isinstance(value, QRegion):
      raise TypeException('nextDamage', value, QRegion)
    #  writes the data member QRegion QWaylandViewPrivate::nextDamage
    self.uglySide.call(
        'ritual_set_19QWaylandViewPrivate10nextDamage', self._valueOf(value),
    )

  @nextBufferCommitted.SET
  def _setNextBufferCommitted(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool QWaylandViewPrivate::nextBufferCommitted'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('nextBufferCommitted', value, bool)
    #  writes the data member bool QWaylandViewPrivate::nextBufferCommitted
    self.uglySide.call(
        'ritual_set_19QWaylandViewPrivate19nextBufferCommitted', value,
    )

  @bufferLocked.SET
  def _setBufferLocked(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool QWaylandViewPrivate::bufferLocked'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('bufferLocked', value, bool)
    #  writes the data member bool QWaylandViewPrivate::bufferLocked
    self.uglySide.call(
        'ritual_set_19QWaylandViewPrivate12bufferLocked', value,
    )

  @broadcastRequestedPositionChanged.SET
  def _setBroadcastRequestedPositionChanged(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool
    QWaylandViewPrivate::broadcastRequestedPositionChanged'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('broadcastRequestedPositionChanged', value, bool)
    #  writes the data member bool
    #      QWaylandViewPrivate::broadcastRequestedPositionChanged
    self.uglySide.call(
        'ritual_set_19QWaylandViewPrivate33broadcastRequestedPositionChange'
        'd',
        value,
    )

  @forceAdvanceSucceed.SET
  def _setForceAdvanceSucceed(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool QWaylandViewPrivate::forceAdvanceSucceed'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('forceAdvanceSucceed', value, bool)
    #  writes the data member bool QWaylandViewPrivate::forceAdvanceSucceed
    self.uglySide.call(
        'ritual_set_19QWaylandViewPrivate19forceAdvanceSucceed', value,
    )

  @allowDiscardFrontBuffer.SET
  def _setAllowDiscardFrontBuffer(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool
    QWaylandViewPrivate::allowDiscardFrontBuffer'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('allowDiscardFrontBuffer', value, bool)
    #  writes the data member bool
    #      QWaylandViewPrivate::allowDiscardFrontBuffer
    self.uglySide.call(
        'ritual_set_19QWaylandViewPrivate23allowDiscardFrontBuffer', value,
    )

  @independentFrameCallback.SET
  def _setIndependentFrameCallback(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool
    QWaylandViewPrivate::independentFrameCallback'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('independentFrameCallback', value, bool)
    #  writes the data member bool
    #      QWaylandViewPrivate::independentFrameCallback
    self.uglySide.call(
        'ritual_set_19QWaylandViewPrivate24independentFrameCallback', value,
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
    'QWaylandViewPrivate::QWaylandViewPrivate()', which is called at the
    first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qwaylandviewprivate.html#QWaylandViewPrivate
    """
    #  QWaylandViewPrivate::QWaylandViewPrivate()
    self._noteCreation(QWaylandViewPrivate, lambda: Rituals.callFrom(
        'QtWaylandCompositor', 'ritual_ZN19QWaylandViewPrivateC1Ev',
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

  def q_func(self) -> Optional[QWaylandView]:
    """
    Calls Qt's 'QWaylandView *QWaylandViewPrivate::q_func()'.

    Qt's own words: https://doc.qt.io/qt-6/qwaylandviewprivate.html#q_func

    Returns
    -------

    Optional[QWaylandView]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QWaylandView *QWaylandViewPrivate::q_func()
    address = self.uglySide.call('ritual_ZN19QWaylandViewPrivate6q_funcEv')
    from . import QWaylandView
    return QWaylandView._cuteAt(address)

  def clearFrontBuffer(self) -> None:
    """
    Calls Qt's 'void QWaylandViewPrivate::clearFrontBuffer()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qwaylandviewprivate.html#clearFrontBuffer
    """
    #  void QWaylandViewPrivate::clearFrontBuffer()
    self.uglySide.call('ritual_ZN19QWaylandViewPrivate16clearFrontBufferEv')

  @staticmethod
  def markSurfaceAsDestroyed(*__, **_) -> Never:
    """
    Qt's 'void QWaylandViewPrivate::markSurfaceAsDestroyed(QWaylandSurface
    *surface)': leans on 'QWaylandViewPrivate::setSurface(QWaylandSurface*)',
    which Qt's source does not mark for use from outside Qt and has no code
    for that could be taken.
    """
    raise NotImplementedError(
        "'QWaylandViewPrivate.markSurfaceAsDestroyed' has no cute function "
        "yet. Qt's 'void "
        "QWaylandViewPrivate::markSurfaceAsDestroyed(QWaylandSurface "
        "*surface)': leans on "
        "'QWaylandViewPrivate::setSurface(QWaylandSurface*)', which Qt's "
        "source does not mark for use from outside Qt and has no code for "
        "that could be taken.")

  @staticmethod
  def setSurface(*__, **_) -> Never:
    """
    Qt's 'void QWaylandViewPrivate::setSurface(QWaylandSurface *newSurface)':
    Qt's library has no name for it, and its code in Qt's source does not
    compile apart from its file: incomplete type 'QWaylandSurfacePrivate'
    named in nested name specifier.
    """
    raise NotImplementedError(
        "'QWaylandViewPrivate.setSurface' has no cute function yet. Qt's "
        "'void QWaylandViewPrivate::setSurface(QWaylandSurface "
        "*newSurface)': Qt's library has no name for it, and its code in "
        "Qt's source does not compile apart from its file: incomplete type "
        "'QWaylandSurfacePrivate' named in nested name specifier.")
