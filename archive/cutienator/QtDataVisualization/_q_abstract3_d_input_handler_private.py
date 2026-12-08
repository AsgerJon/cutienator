"""
QAbstract3DInputHandlerPrivate binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtDataVisualization/6.12.0/QtDataVisualization/private/qabstract3dinputhandler_p.h,
#  Qt 6.12.0. Changes made here are lost.
#
#  Qt means QAbstract3DInputHandlerPrivate to be private: it declares the
#  class in a header it calls private. cutienator does not care. Qt hands
#  objects of the class out all the same, and a class we are handed is a
#  class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.keenum import Kee
from worktoy.waitaminute import TypeException

from ..cute import CuteMixin, CuteNum, MetaCute
from ..occult import Rituals
from . import QAbstract3DInputHandler

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Optional

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class QAbstract3DInputHandlerPrivate(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's QAbstract3DInputHandlerPrivate: a plain Python object
  standing in front of one C++ QAbstract3DInputHandlerPrivate.

  C++ hands a QAbstract3DInputHandlerPrivate around as a copy, so every C++
  QAbstract3DInputHandlerPrivate behind a cute one is Python's own: it is
  removed, by the ritual named in '__delete_ritual__', when the cute object
  goes.

  What exists
  -----------

  No function of Qt's QAbstract3DInputHandlerPrivate yet. It can be made from
  Python, in 2 ways; see '__init__'. The data members of Qt's
  QAbstract3DInputHandlerPrivate that Python can read are attributes, 7 in
  all: 'q_ptr', 'm_prevDistance', 'm_previousInputPos', 'm_inputView',
  'm_inputPosition', 'm_scene', 'm_isDefaultHandler'; see the section
  'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QAbstract3DInputHandlerPrivate::~QAbstract3DInputHandlerPrivate()':
    the destructor: Python removes its C++ QAbstract3DInputHandlerPrivate by
    it, and has no other use for it.

  What to expect
  --------------

  - The C++ QAbstract3DInputHandlerPrivate is created at the first use, not
    by 'QAbstract3DInputHandlerPrivate(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a QAbstract3DInputHandlerPrivate back gives a copy the
    ritual made for Python, in a new cute QAbstract3DInputHandlerPrivate.
  """

  #  The enums Qt writes inside QAbstract3DInputHandlerPrivate, each a class
  #  in here as in C++, and the names Qt has for the combinations of its
  #  flags enums.

  class InputState(CuteNum):
    """
    The enum 'QAbstract3DInputHandlerPrivate::InputState' of Qt, with the 4
    names Qt gives in it.
    """

    InputStateNone = Kee[int](0)
    InputStateSelecting = Kee[int](1)
    InputStateRotating = Kee[int](2)
    InputStatePinching = Kee[int](3)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QAbstract3DInputHandlerPrivate'

  #  What C++ makes a QAbstract3DInputHandlerPrivate of, unasked, where a
  #  QAbstract3DInputHandlerPrivate is taken: the one argument of each
  #  constructor Qt does not declare 'explicit'. A call given one of these
  #  where a QAbstract3DInputHandlerPrivate is taken makes one of it; see
  #  'CuteSpace'.
  __implicit_from__ = ('QAbstract3DInputHandler',)

  #  Qt's '~QAbstract3DInputHandlerPrivate()'. Naming it makes this a value
  #  class: Python owns every C++ QAbstract3DInputHandlerPrivate behind a
  #  cute one, and removes it by this ritual.
  __delete_ritual__ = 'ritual_ZN30QAbstract3DInputHandlerPrivateD1Ev'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QAbstract3DInputHandlerPrivate, each read and
  #  written by rituals of its own. A member that is a value of a class is
  #  read in place: what reading it gives stands for the member itself, so a
  #  change made through it changes this object, as in C++. One that cannot
  #  be changed has no function writing it, and writing it is refused.
  q_ptr = Field()
  m_prevDistance = Field()
  m_previousInputPos = Field()
  m_inputView = Field()
  m_inputPosition = Field()
  m_scene = Field()
  m_isDefaultHandler = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @q_ptr.GET
  def _getQ_ptr(self) -> Optional[QAbstract3DInputHandler]:
    """
    Reads Qt's data member 'QAbstract3DInputHandler *
    QAbstract3DInputHandlerPrivate::q_ptr'.
    """
    #  reads the data member QAbstract3DInputHandler *
    #      QAbstract3DInputHandlerPrivate::q_ptr
    address = self.uglySide.call(
        'ritual_get_30QAbstract3DInputHandlerPrivate5q_ptr',
    )
    return QAbstract3DInputHandler._cuteAt(address)

  @m_prevDistance.GET
  def _getM_prevDistance(self) -> int:
    """
    Reads Qt's data member 'int
    QAbstract3DInputHandlerPrivate::m_prevDistance'.
    """
    #  reads the data member int
    #      QAbstract3DInputHandlerPrivate::m_prevDistance
    return self.uglySide.call(
        'ritual_get_30QAbstract3DInputHandlerPrivate14m_prevDistance',
    )

  @m_previousInputPos.GET
  def _getM_previousInputPos(self) -> QPoint:
    """
    Reads Qt's data member 'QPoint
    QAbstract3DInputHandlerPrivate::m_previousInputPos' in place: what it
    gives stands for the member itself, and a change made through it changes
    this QAbstract3DInputHandlerPrivate. It keeps this object alive while it
    is held.
    """
    #  reads the data member QPoint
    #      QAbstract3DInputHandlerPrivate::m_previousInputPos
    address = self.uglySide.call(
        'ritual_get_30QAbstract3DInputHandlerPrivate18m_previousInputPos',
    )
    from ..QtCore import QPoint
    return QPoint._cuteInside(address, self)

  @m_inputView.GET
  def _getM_inputView(self) -> QAbstract3DInputHandler.InputView:
    """
    Reads Qt's data member 'QAbstract3DInputHandler::InputView
    QAbstract3DInputHandlerPrivate::m_inputView'.
    """
    #  reads the data member QAbstract3DInputHandler::InputView
    #      QAbstract3DInputHandlerPrivate::m_inputView
    return QAbstract3DInputHandler.InputView(self.uglySide.call(
        'ritual_get_30QAbstract3DInputHandlerPrivate11m_inputView',
    ))

  @m_inputPosition.GET
  def _getM_inputPosition(self) -> QPoint:
    """
    Reads Qt's data member 'QPoint
    QAbstract3DInputHandlerPrivate::m_inputPosition' in place: what it gives
    stands for the member itself, and a change made through it changes this
    QAbstract3DInputHandlerPrivate. It keeps this object alive while it is
    held.
    """
    #  reads the data member QPoint
    #      QAbstract3DInputHandlerPrivate::m_inputPosition
    address = self.uglySide.call(
        'ritual_get_30QAbstract3DInputHandlerPrivate15m_inputPosition',
    )
    from ..QtCore import QPoint
    return QPoint._cuteInside(address, self)

  @m_scene.GET
  def _getM_scene(self) -> Optional[Q3DScene]:
    """
    Reads Qt's data member 'Q3DScene *
    QAbstract3DInputHandlerPrivate::m_scene'.
    """
    #  reads the data member Q3DScene *
    #      QAbstract3DInputHandlerPrivate::m_scene
    address = self.uglySide.call(
        'ritual_get_30QAbstract3DInputHandlerPrivate7m_scene',
    )
    from . import Q3DScene
    return Q3DScene._cuteAt(address)

  @m_isDefaultHandler.GET
  def _getM_isDefaultHandler(self) -> bool:
    """
    Reads Qt's data member 'bool
    QAbstract3DInputHandlerPrivate::m_isDefaultHandler'.
    """
    #  reads the data member bool
    #      QAbstract3DInputHandlerPrivate::m_isDefaultHandler
    return self.uglySide.call(
        'ritual_get_30QAbstract3DInputHandlerPrivate18m_isDefaultHandler',
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @q_ptr.SET
  def _setQ_ptr(self, value: QAbstract3DInputHandler) -> None:
    """
    Writes Qt's data member 'QAbstract3DInputHandler *
    QAbstract3DInputHandlerPrivate::q_ptr'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    if not isinstance(value, (QAbstract3DInputHandler, NoneType)):
      raise TypeException('q_ptr', value, QAbstract3DInputHandler, NoneType)
    #  writes the data member QAbstract3DInputHandler *
    #      QAbstract3DInputHandlerPrivate::q_ptr
    self.uglySide.call(
        'ritual_set_30QAbstract3DInputHandlerPrivate5q_ptr',
        self._addressOf(value),
    )

  @m_prevDistance.SET
  def _setM_prevDistance(self, value: int) -> None:
    """
    Writes Qt's data member 'int
    QAbstract3DInputHandlerPrivate::m_prevDistance'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('m_prevDistance', value, int)
    #  writes the data member int
    #      QAbstract3DInputHandlerPrivate::m_prevDistance
    self.uglySide.call(
        'ritual_set_30QAbstract3DInputHandlerPrivate14m_prevDistance', value,
    )

  @m_previousInputPos.SET
  def _setM_previousInputPos(self, value: QPoint) -> None:
    """
    Writes Qt's data member 'QPoint
    QAbstract3DInputHandlerPrivate::m_previousInputPos'. Anything but what
    the member holds is refused with 'TypeException'.
    """
    from ..QtCore import QPoint
    if not isinstance(value, QPoint):
      raise TypeException('m_previousInputPos', value, QPoint)
    #  writes the data member QPoint
    #      QAbstract3DInputHandlerPrivate::m_previousInputPos
    self.uglySide.call(
        'ritual_set_30QAbstract3DInputHandlerPrivate18m_previousInputPos',
        self._valueOf(value),
    )

  @m_inputView.SET
  def _setM_inputView(
      self,
      value: QAbstract3DInputHandler.InputView,
  ) -> None:
    """
    Writes Qt's data member 'QAbstract3DInputHandler::InputView
    QAbstract3DInputHandlerPrivate::m_inputView'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, QAbstract3DInputHandler.InputView):
      raise TypeException(
          'm_inputView', value, QAbstract3DInputHandler.InputView)
    #  writes the data member QAbstract3DInputHandler::InputView
    #      QAbstract3DInputHandlerPrivate::m_inputView
    self.uglySide.call(
        'ritual_set_30QAbstract3DInputHandlerPrivate11m_inputView',
        value.value,
    )

  @m_inputPosition.SET
  def _setM_inputPosition(self, value: QPoint) -> None:
    """
    Writes Qt's data member 'QPoint
    QAbstract3DInputHandlerPrivate::m_inputPosition'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    from ..QtCore import QPoint
    if not isinstance(value, QPoint):
      raise TypeException('m_inputPosition', value, QPoint)
    #  writes the data member QPoint
    #      QAbstract3DInputHandlerPrivate::m_inputPosition
    self.uglySide.call(
        'ritual_set_30QAbstract3DInputHandlerPrivate15m_inputPosition',
        self._valueOf(value),
    )

  @m_scene.SET
  def _setM_scene(self, value: Q3DScene) -> None:
    """
    Writes Qt's data member 'Q3DScene *
    QAbstract3DInputHandlerPrivate::m_scene'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    from . import Q3DScene
    if not isinstance(value, (Q3DScene, NoneType)):
      raise TypeException('m_scene', value, Q3DScene, NoneType)
    #  writes the data member Q3DScene *
    #      QAbstract3DInputHandlerPrivate::m_scene
    self.uglySide.call(
        'ritual_set_30QAbstract3DInputHandlerPrivate7m_scene',
        self._addressOf(value),
    )

  @m_isDefaultHandler.SET
  def _setM_isDefaultHandler(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool
    QAbstract3DInputHandlerPrivate::m_isDefaultHandler'. Anything but what
    the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('m_isDefaultHandler', value, bool)
    #  writes the data member bool
    #      QAbstract3DInputHandlerPrivate::m_isDefaultHandler
    self.uglySide.call(
        'ritual_set_30QAbstract3DInputHandlerPrivate18m_isDefaultHandler',
        value,
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __copy__(self) -> QAbstract3DInputHandlerPrivate:
    """
    Gives a new QAbstract3DInputHandlerPrivate made by Qt's copy constructor:
    a C++ QAbstract3DInputHandlerPrivate of its own, which Python owns,
    holding what this one holds.
    """
    return QAbstract3DInputHandlerPrivate(self)

  def __deepcopy__(self, memo: dict) -> QAbstract3DInputHandlerPrivate:
    """As '__copy__': C++ copies a QAbstract3DInputHandlerPrivate whole."""
    return QAbstract3DInputHandlerPrivate(self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload(QAbstract3DInputHandler)
  @overload(NoneType)
  def __init__(self, q: Optional[QAbstract3DInputHandler]) -> None:
    """
    Notes what was given, for Qt's
    'QAbstract3DInputHandlerPrivate::QAbstract3DInputHandlerPrivate(
    QAbstract3DInputHandler *q)', which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qabstract3dinputhandlerprivate.html

    Parameters
    ----------

    q : Optional[QAbstract3DInputHandler]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  QAbstract3DInputHandlerPrivate::QAbstract3DInputHandlerPrivate(
    #      QAbstract3DInputHandler *q)
    self._noteCreation(
        QAbstract3DInputHandlerPrivate, lambda: Rituals.callFrom(
            'QtDataVisualization',
            'ritual_ZN30QAbstract3DInputHandlerPrivateC1EP23QAbstract3DInpu'
            'tHandler',
            self._addressOf(q),
        ))

  @overload(THIS)
  def __init__(self, other: QAbstract3DInputHandlerPrivate) -> None:
    """
    Notes what was given, for Qt's
    'QAbstract3DInputHandlerPrivate::QAbstract3DInputHandlerPrivate(const
    QAbstract3DInputHandlerPrivate &other)', which is called at the first
    use.

    Qt's own words:
    https://doc.qt.io/qt-6/qabstract3dinputhandlerprivate.html

    Parameters
    ----------

    other : QAbstract3DInputHandlerPrivate
      Passed on as a value: Qt reads the C++ QAbstract3DInputHandlerPrivate,
      which stays Python's own.
    """
    #  QAbstract3DInputHandlerPrivate::QAbstract3DInputHandlerPrivate(const
    #      QAbstract3DInputHandlerPrivate &other)
    self._noteCreation(
        QAbstract3DInputHandlerPrivate, lambda: Rituals.callFrom(
            'QtDataVisualization',
            'ritual_ZN30QAbstract3DInputHandlerPrivateC1ERKS_',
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
