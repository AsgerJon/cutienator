"""
QPaintEngineExPrivate binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtGui/6.12.0/QtGui/private/qpaintengineex_p.h, Qt 6.12.0. Changes made
#  here are lost.
#
#  Qt means QPaintEngineExPrivate to be private: it declares the class in a
#  header it calls private. cutienator does not care. Qt hands objects of the
#  class out all the same, and a class we are handed is a class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.waitaminute import TypeException

from ..occult import Rituals
from . import QPaintEnginePrivate

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Optional

  from . import QPaintEngineEx

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class QPaintEngineExPrivate(QPaintEnginePrivate):
  """
  The cute side of Qt's QPaintEngineExPrivate: a plain Python object standing
  in front of one C++ QPaintEngineExPrivate.

  It is built on the cute 'QPaintEnginePrivate', as Qt's
  QPaintEngineExPrivate is built on Qt's QPaintEnginePrivate, and has
  everything that class has.

  What exists
  -----------

  Every function of Qt's QPaintEngineExPrivate that has a ritual and that
  Python can call so far, 3 names in all: 'q_func', 'replayClipOperations',
  'hasClipOperations'. It can be made from Python, in 1 way; see '__init__'.
  The data members of Qt's QPaintEngineExPrivate that Python can read are
  attributes, 4 in all: 'strokeHandler', 'activeStroker', 'strokerPen',
  'exDeviceRect'; see the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'const QPaintEngineEx *QPaintEngineExPrivate::q_func() const': takes
    in Python what 'QPaintEngineEx *QPaintEngineExPrivate::q_func()' takes.
  - Qt's 'QPaintEngineExPrivate::~QPaintEngineExPrivate()': the destructor:
    Python never removes a C++ QPaintEngineExPrivate.
  - Qt's 'writes the data member StrokeHandler *
    QPaintEngineExPrivate::strokeHandler': a data member of a type Python has
    no way to hand over yet.

  What to expect
  --------------

  - The C++ QPaintEngineExPrivate is created at the first use, not by
    'QPaintEngineExPrivate(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++ QPaintEngineExPrivate.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QPaintEngineExPrivate'

  #  A C++ QPaintEngineExPrivate Python makes is of a Cute++ class, in which
  #  Python can take functions over. This ritual hands one over; see
  #  'CuteMixin._takeOver'.
  __take_ritual__ = 'ritual_take_QPaintEngineExPrivate'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QPaintEngineExPrivate, each read and written by
  #  rituals of its own. A member that is a value of a class is read in
  #  place: what reading it gives stands for the member itself, so a change
  #  made through it changes this object, as in C++. One that cannot be
  #  changed has no function writing it, and writing it is refused.
  strokeHandler = Field()
  activeStroker = Field()
  strokerPen = Field()
  exDeviceRect = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @strokeHandler.GET
  def _getStrokeHandler(self) -> Optional[int]:
    """
    Reads Qt's data member 'StrokeHandler *
    QPaintEngineExPrivate::strokeHandler'.
    """
    #  reads the data member StrokeHandler *
    #      QPaintEngineExPrivate::strokeHandler
    return self.uglySide.call(
        'ritual_get_21QPaintEngineExPrivate13strokeHandler',
    )

  @activeStroker.GET
  def _getActiveStroker(self) -> Optional[QStrokerOps]:
    """
    Reads Qt's data member 'QStrokerOps *
    QPaintEngineExPrivate::activeStroker'.
    """
    #  reads the data member QStrokerOps *
    #      QPaintEngineExPrivate::activeStroker
    address = self.uglySide.call(
        'ritual_get_21QPaintEngineExPrivate13activeStroker',
    )
    from . import QStrokerOps
    return QStrokerOps._cuteAt(address)

  @strokerPen.GET
  def _getStrokerPen(self) -> QPen:
    """
    Reads Qt's data member 'QPen QPaintEngineExPrivate::strokerPen' in place:
    what it gives stands for the member itself, and a change made through it
    changes this QPaintEngineExPrivate. It keeps this object alive while it
    is held.
    """
    #  reads the data member QPen QPaintEngineExPrivate::strokerPen
    address = self.uglySide.call(
        'ritual_get_21QPaintEngineExPrivate10strokerPen',
    )
    from . import QPen
    return QPen._cuteInside(address, self)

  @exDeviceRect.GET
  def _getExDeviceRect(self) -> QRect:
    """
    Reads Qt's data member 'QRect QPaintEngineExPrivate::exDeviceRect' in
    place: what it gives stands for the member itself, and a change made
    through it changes this QPaintEngineExPrivate. It keeps this object alive
    while it is held.
    """
    #  reads the data member QRect QPaintEngineExPrivate::exDeviceRect
    address = self.uglySide.call(
        'ritual_get_21QPaintEngineExPrivate12exDeviceRect',
    )
    from ..QtCore import QRect
    return QRect._cuteInside(address, self)

  def hasClipOperations(self) -> bool:
    """
    Calls Qt's 'bool QPaintEngineExPrivate::hasClipOperations() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qpaintengineexprivate.html#hasClipOperations
    """
    #  bool QPaintEngineExPrivate::hasClipOperations() const
    return self.uglySide.call(
        'ritual_ZNK21QPaintEngineExPrivate17hasClipOperationsEv',
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @activeStroker.SET
  def _setActiveStroker(self, value: QStrokerOps) -> None:
    """
    Writes Qt's data member 'QStrokerOps *
    QPaintEngineExPrivate::activeStroker'. Anything but what the member holds
    is refused with 'TypeException'.
    """
    from . import QStrokerOps
    if not isinstance(value, (QStrokerOps, NoneType)):
      raise TypeException('activeStroker', value, QStrokerOps, NoneType)
    #  writes the data member QStrokerOps *
    #      QPaintEngineExPrivate::activeStroker
    self.uglySide.call(
        'ritual_set_21QPaintEngineExPrivate13activeStroker',
        self._addressOf(value),
    )

  @strokerPen.SET
  def _setStrokerPen(self, value: QPen) -> None:
    """
    Writes Qt's data member 'QPen QPaintEngineExPrivate::strokerPen'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    from . import QPen
    if not isinstance(value, QPen):
      raise TypeException('strokerPen', value, QPen)
    #  writes the data member QPen QPaintEngineExPrivate::strokerPen
    self.uglySide.call(
        'ritual_set_21QPaintEngineExPrivate10strokerPen',
        self._valueOf(value),
    )

  @exDeviceRect.SET
  def _setExDeviceRect(self, value: QRect) -> None:
    """
    Writes Qt's data member 'QRect QPaintEngineExPrivate::exDeviceRect'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    from ..QtCore import QRect
    if not isinstance(value, QRect):
      raise TypeException('exDeviceRect', value, QRect)
    #  writes the data member QRect QPaintEngineExPrivate::exDeviceRect
    self.uglySide.call(
        'ritual_set_21QPaintEngineExPrivate12exDeviceRect',
        self._valueOf(value),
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
    'QPaintEngineExPrivate::QPaintEngineExPrivate()', which is called at the
    first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qpaintengineexprivate.html#QPaintEngineExPrivate
    """
    #  QPaintEngineExPrivate::QPaintEngineExPrivate()
    self._noteCreation(QPaintEngineExPrivate, lambda: Rituals.callFrom(
        'QtGui', 'ritual_ZN21QPaintEngineExPrivateC1Ev',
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

  def q_func(self) -> Optional[QPaintEngineEx]:
    """
    Calls Qt's 'QPaintEngineEx *QPaintEngineExPrivate::q_func()'.

    Qt's own words: https://doc.qt.io/qt-6/qpaintengineexprivate.html#q_func

    Returns
    -------

    Optional[QPaintEngineEx]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QPaintEngineEx *QPaintEngineExPrivate::q_func()
    address = self.uglySide.call('ritual_ZN21QPaintEngineExPrivate6q_funcEv')
    from . import QPaintEngineEx
    return QPaintEngineEx._cuteAt(address)

  def replayClipOperations(self) -> None:
    """
    Calls Qt's 'void QPaintEngineExPrivate::replayClipOperations()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qpaintengineexprivate.html#replayClipOperations
    """
    #  void QPaintEngineExPrivate::replayClipOperations()
    self.uglySide.call(
        'ritual_ZN21QPaintEngineExPrivate20replayClipOperationsEv',
    )
