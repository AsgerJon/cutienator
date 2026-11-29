"""
QTouch3DInputHandlerPrivate binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtDataVisualization/6.12.0/QtDataVisualization/private/qtouch3dinputhandler_p.h,
#  Qt 6.12.0. Changes made here are lost.
#
#  Qt means QTouch3DInputHandlerPrivate to be private: it declares the class
#  in a header it calls private. cutienator does not care. Qt hands objects
#  of the class out all the same, and a class we are handed is a class we
#  have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.waitaminute import TypeException

from ..cute import WAIT
from . import Q3DInputHandlerPrivate, QAbstract3DInputHandlerPrivate

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Never, Optional

  from ..QtCore import QMetaObject, QPoint
else:
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  QPoint = WAIT['QPoint']

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class QTouch3DInputHandlerPrivate(Q3DInputHandlerPrivate):
  """
  The cute side of Qt's QTouch3DInputHandlerPrivate: a plain Python object
  standing in front of one C++ QTouch3DInputHandlerPrivate.

  It is built on the cute 'Q3DInputHandlerPrivate', as Qt's
  QTouch3DInputHandlerPrivate is built on Qt's Q3DInputHandlerPrivate, and
  has everything that class has.

  What exists
  -----------

  Every function of Qt's QTouch3DInputHandlerPrivate that has a ritual and
  that Python can call so far, 3 names in all: 'metaObject',
  'handlePinchZoom', 'handleTapAndHold'. None can be made from Python: one
  comes out of a function of another class that gives one back. The data
  members of Qt's QTouch3DInputHandlerPrivate that Python can read are
  attributes, 5 in all: 'q_ptr', 'm_holdTimer', 'm_inputState',
  'm_startHoldPos', 'm_touchHoldPos'; see the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'void *QTouch3DInputHandlerPrivate::qt_metacast(const char *a0)':
    one of Qt's own inner workings.
  - Qt's 'int QTouch3DInputHandlerPrivate::qt_metacall(QMetaObject::Call a0,
    int a1, void **a2)': one of Qt's own inner workings.
  - Qt's 'QTouch3DInputHandlerPrivate::~QTouch3DInputHandlerPrivate()': the
    destructor: Python never removes a C++ QTouch3DInputHandlerPrivate.

  What has no ritual
  ------------------

  6 of the 12 functions Qt declares: 2 not a gap; 2 Qt's library has no name
  for it, and its code in Qt's source does not compile apart from its file; 2
  leans on 'QTouch3DInputHandlerPrivate.

  What to expect
  --------------

  - The C++ QTouch3DInputHandlerPrivate is created at the first use, not by
    'QTouch3DInputHandlerPrivate(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++ QTouch3DInputHandlerPrivate.
  - Qt tells when it has removed the C++ QTouch3DInputHandlerPrivate. Every
    call on the cute object, and every use of it as an argument, then raises
    'RuntimeError', and nothing reaches C++.
  - Each name of Qt's QTouch3DInputHandlerPrivate that has no cute function
    yet, '__init__', 'handleRotation', 'handleSelection', holds a function
    that raises 'NotImplementedError', and its docstring says why.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QTouch3DInputHandlerPrivate'

  #  A C++ QTouch3DInputHandlerPrivate Python makes is of a C++ class of
  #  ours, in which Python can take functions over. This ritual hands one
  #  over; see 'CuteMixin._takeOver'.
  __take_ritual__ = 'ritual_take_QTouch3DInputHandlerPrivate'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QTouch3DInputHandlerPrivate, each read and
  #  written by rituals of its own. A member that is a value of a class is
  #  read in place: what reading it gives stands for the member itself, so a
  #  change made through it changes this object, as in C++. One that cannot
  #  be changed has no function writing it, and writing it is refused.
  q_ptr = Field()
  m_holdTimer = Field()
  m_inputState = Field()
  m_startHoldPos = Field()
  m_touchHoldPos = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @q_ptr.GET
  def _getQ_ptr(self) -> Optional[QTouch3DInputHandler]:
    """
    Reads Qt's data member 'QTouch3DInputHandler *
    QTouch3DInputHandlerPrivate::q_ptr'.
    """
    #  reads the data member QTouch3DInputHandler *
    #      QTouch3DInputHandlerPrivate::q_ptr
    address = self.uglySide.call(
        'ritual_get_27QTouch3DInputHandlerPrivate5q_ptr',
    )
    from . import QTouch3DInputHandler
    return QTouch3DInputHandler._cuteAt(address)

  @m_holdTimer.GET
  def _getM_holdTimer(self) -> Optional[QTimer]:
    """
    Reads Qt's data member 'QTimer *
    QTouch3DInputHandlerPrivate::m_holdTimer'.
    """
    #  reads the data member QTimer *
    #      QTouch3DInputHandlerPrivate::m_holdTimer
    address = self.uglySide.call(
        'ritual_get_27QTouch3DInputHandlerPrivate11m_holdTimer',
    )
    from ..QtCore import QTimer
    return QTimer._cuteAt(address)

  @m_inputState.GET
  def _getM_inputState(self) -> QAbstract3DInputHandlerPrivate.InputState:
    """
    Reads Qt's data member 'QAbstract3DInputHandlerPrivate::InputState
    QTouch3DInputHandlerPrivate::m_inputState'.
    """
    #  reads the data member QAbstract3DInputHandlerPrivate::InputState
    #      QTouch3DInputHandlerPrivate::m_inputState
    return QAbstract3DInputHandlerPrivate.InputState(self.uglySide.call(
        'ritual_get_27QTouch3DInputHandlerPrivate12m_inputState',
    ))

  @m_startHoldPos.GET
  def _getM_startHoldPos(self) -> QPointF:
    """
    Reads Qt's data member 'QPointF
    QTouch3DInputHandlerPrivate::m_startHoldPos' in place: what it gives
    stands for the member itself, and a change made through it changes this
    QTouch3DInputHandlerPrivate. It keeps this object alive while it is held.
    """
    #  reads the data member QPointF
    #      QTouch3DInputHandlerPrivate::m_startHoldPos
    address = self.uglySide.call(
        'ritual_get_27QTouch3DInputHandlerPrivate14m_startHoldPos',
    )
    from ..QtCore import QPointF
    return QPointF._cuteInside(address, self)

  @m_touchHoldPos.GET
  def _getM_touchHoldPos(self) -> QPointF:
    """
    Reads Qt's data member 'QPointF
    QTouch3DInputHandlerPrivate::m_touchHoldPos' in place: what it gives
    stands for the member itself, and a change made through it changes this
    QTouch3DInputHandlerPrivate. It keeps this object alive while it is held.
    """
    #  reads the data member QPointF
    #      QTouch3DInputHandlerPrivate::m_touchHoldPos
    address = self.uglySide.call(
        'ritual_get_27QTouch3DInputHandlerPrivate14m_touchHoldPos',
    )
    from ..QtCore import QPointF
    return QPointF._cuteInside(address, self)

  def metaObject(self) -> Optional[QMetaObject]:
    """
    Calls Qt's 'const QMetaObject *QTouch3DInputHandlerPrivate::metaObject()
    const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qtouch3dinputhandlerprivate.html#metaObject

    Returns
    -------

    Optional[QMetaObject]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  const QMetaObject *QTouch3DInputHandlerPrivate::metaObject() const
    address = self.uglySide.call(
        'ritual_ZNK27QTouch3DInputHandlerPrivate10metaObjectEv',
    )
    from ..QtCore import QMetaObject
    return QMetaObject._cuteAt(address)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @q_ptr.SET
  def _setQ_ptr(self, value: QTouch3DInputHandler) -> None:
    """
    Writes Qt's data member 'QTouch3DInputHandler *
    QTouch3DInputHandlerPrivate::q_ptr'. Anything but what the member holds
    is refused with 'TypeException'.
    """
    from . import QTouch3DInputHandler
    if not isinstance(value, (QTouch3DInputHandler, NoneType)):
      raise TypeException('q_ptr', value, QTouch3DInputHandler, NoneType)
    #  writes the data member QTouch3DInputHandler *
    #      QTouch3DInputHandlerPrivate::q_ptr
    self.uglySide.call(
        'ritual_set_27QTouch3DInputHandlerPrivate5q_ptr',
        self._addressOf(value),
    )

  @m_holdTimer.SET
  def _setM_holdTimer(self, value: QTimer) -> None:
    """
    Writes Qt's data member 'QTimer *
    QTouch3DInputHandlerPrivate::m_holdTimer'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    from ..QtCore import QTimer
    if not isinstance(value, (QTimer, NoneType)):
      raise TypeException('m_holdTimer', value, QTimer, NoneType)
    #  writes the data member QTimer *
    #      QTouch3DInputHandlerPrivate::m_holdTimer
    self.uglySide.call(
        'ritual_set_27QTouch3DInputHandlerPrivate11m_holdTimer',
        self._addressOf(value),
    )

  @m_inputState.SET
  def _setM_inputState(
      self,
      value: QAbstract3DInputHandlerPrivate.InputState,
  ) -> None:
    """
    Writes Qt's data member 'QAbstract3DInputHandlerPrivate::InputState
    QTouch3DInputHandlerPrivate::m_inputState'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    if not isinstance(value, QAbstract3DInputHandlerPrivate.InputState):
      raise TypeException(
          'm_inputState', value, QAbstract3DInputHandlerPrivate.InputState)
    #  writes the data member QAbstract3DInputHandlerPrivate::InputState
    #      QTouch3DInputHandlerPrivate::m_inputState
    self.uglySide.call(
        'ritual_set_27QTouch3DInputHandlerPrivate12m_inputState',
        value.value,
    )

  @m_startHoldPos.SET
  def _setM_startHoldPos(self, value: QPointF) -> None:
    """
    Writes Qt's data member 'QPointF
    QTouch3DInputHandlerPrivate::m_startHoldPos'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    from ..QtCore import QPointF
    if not isinstance(value, QPointF):
      raise TypeException('m_startHoldPos', value, QPointF)
    #  writes the data member QPointF
    #      QTouch3DInputHandlerPrivate::m_startHoldPos
    self.uglySide.call(
        'ritual_set_27QTouch3DInputHandlerPrivate14m_startHoldPos',
        self._valueOf(value, 'QPointF'),
    )

  @m_touchHoldPos.SET
  def _setM_touchHoldPos(self, value: QPointF) -> None:
    """
    Writes Qt's data member 'QPointF
    QTouch3DInputHandlerPrivate::m_touchHoldPos'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    from ..QtCore import QPointF
    if not isinstance(value, QPointF):
      raise TypeException('m_touchHoldPos', value, QPointF)
    #  writes the data member QPointF
    #      QTouch3DInputHandlerPrivate::m_touchHoldPos
    self.uglySide.call(
        'ritual_set_27QTouch3DInputHandlerPrivate14m_touchHoldPos',
        self._valueOf(value, 'QPointF'),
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

  @staticmethod
  def __init__(*__, **_) -> Never:
    """
    Qt's 'QTouch3DInputHandlerPrivate::QTouch3DInputHandlerPrivate(
    QTouch3DInputHandler *q)': leans on
    'QTouch3DInputHandlerPrivate::qt_metacall(QMetaObject::Call, int,
    void**)', which Qt's source does not mark for use from outside Qt and has
    no code for that could be taken.
    """
    raise NotImplementedError(
        "'QTouch3DInputHandlerPrivate.__init__' has no cute function yet. "
        "Qt's "
        "'QTouch3DInputHandlerPrivate::QTouch3DInputHandlerPrivate(QTouch3DI"
        "nputHandler *q)': leans on "
        "'QTouch3DInputHandlerPrivate::qt_metacall(QMetaObject::Call, int, "
        "void**)', which Qt's source does not mark for use from outside Qt "
        "and has no code for that could be taken.")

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

  @overload(float, QPoint)
  def handlePinchZoom(self, distance: float, pos: QPoint) -> None:
    """
    Calls Qt's 'void QTouch3DInputHandlerPrivate::handlePinchZoom(float
    distance, const QPoint &pos)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qtouch3dinputhandlerprivate.html#handlePinchZoom

    Parameters
    ----------

    distance : float
      Passed on as it is.

    pos : QPoint
      Passed on as a value: Qt reads the C++ QPoint, which stays Python's
      own.
    """
    #  void QTouch3DInputHandlerPrivate::handlePinchZoom(float distance,
    #      const QPoint &pos)
    self.uglySide.call(
        'ritual_ZN27QTouch3DInputHandlerPrivate15handlePinchZoomEfRK6QPoint',
        distance, self._valueOf(pos),
    )

  def handleTapAndHold(self) -> None:
    """
    Calls Qt's 'void QTouch3DInputHandlerPrivate::handleTapAndHold()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qtouch3dinputhandlerprivate.html#handleTapAndHold
    """
    #  void QTouch3DInputHandlerPrivate::handleTapAndHold()
    self.uglySide.call(
        'ritual_ZN27QTouch3DInputHandlerPrivate16handleTapAndHoldEv',
    )

  @staticmethod
  def handleRotation(*__, **_) -> Never:
    """
    Qt's 'void QTouch3DInputHandlerPrivate::handleRotation(const QPointF
    &position)': Qt's library has no name for it, and its code in Qt's source
    does not compile apart from its file: use of undeclared identifier
    't3ihRotationSpeed'.
    """
    raise NotImplementedError(
        "'QTouch3DInputHandlerPrivate.handleRotation' has no cute function "
        "yet. Qt's 'void QTouch3DInputHandlerPrivate::handleRotation(const "
        "QPointF &position)': Qt's library has no name for it, and its code "
        "in Qt's source does not compile apart from its file: use of "
        "undeclared identifier 't3ihRotationSpeed'.")

  @staticmethod
  def handleSelection(*__, **_) -> Never:
    """
    Qt's 'void QTouch3DInputHandlerPrivate::handleSelection(const QPointF
    &position)': Qt's library has no name for it, and its code in Qt's source
    does not compile apart from its file: use of undeclared identifier
    'maxSelectionJitter'.
    """
    raise NotImplementedError(
        "'QTouch3DInputHandlerPrivate.handleSelection' has no cute function "
        "yet. Qt's 'void QTouch3DInputHandlerPrivate::handleSelection(const "
        "QPointF &position)': Qt's library has no name for it, and its code "
        "in Qt's source does not compile apart from its file: use of "
        "undeclared identifier 'maxSelectionJitter'.")
