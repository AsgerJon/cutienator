"""
Q3DInputHandlerPrivate binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtDataVisualization/6.12.0/QtDataVisualization/private/q3dinputhandler_p.h,
#  Qt 6.12.0. Changes made here are lost.
#
#  Qt means Q3DInputHandlerPrivate to be private: it declares the class in a
#  header it calls private. cutienator does not care. Qt hands objects of the
#  class out all the same, and a class we are handed is a class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.waitaminute import TypeException

from ..cute import WAIT
from ..QtCore import QObject
from . import QAbstract3DInputHandlerPrivate

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Never, Optional

  from ..QtCore import QMetaObject
  from . import Q3DScene
else:
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  Q3DScene = WAIT['QtDataVisualization:Q3DScene']

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class Q3DInputHandlerPrivate(QObject):
  """
  The cute side of Qt's Q3DInputHandlerPrivate: a plain Python object
  standing in front of one C++ Q3DInputHandlerPrivate.

  It is built on the cute 'QObject', as Qt's Q3DInputHandlerPrivate is built
  on Qt's QObject, and has everything that class has.

  What exists
  -----------

  Every function of Qt's Q3DInputHandlerPrivate that has a ritual and that
  Python can call so far, 3 names in all: 'metaObject', 'handleSceneChange',
  'handleQueriedGraphPositionChange'. None can be made from Python: one comes
  out of a function of another class that gives one back. The data members of
  Qt's Q3DInputHandlerPrivate that Python can read are attributes, 10 in all:
  'q_ptr', 'm_inputState', 'm_rotationEnabled', 'm_zoomEnabled',
  'm_selectionEnabled', 'm_zoomAtTargetEnabled', 'm_zoomAtTargetPending',
  'm_controller', 'm_requestedZoomLevel', 'm_driftMultiplier'; see the
  section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'void *Q3DInputHandlerPrivate::qt_metacast(const char *a0)': one of
    Qt's own inner workings.
  - Qt's 'int Q3DInputHandlerPrivate::qt_metacall(QMetaObject::Call a0, int
    a1, void **a2)': one of Qt's own inner workings.
  - Qt's 'Q3DInputHandlerPrivate::~Q3DInputHandlerPrivate()': the destructor:
    Python never removes a C++ Q3DInputHandlerPrivate.

  What has no ritual
  ------------------

  4 of the 10 functions Qt declares: 2 not a gap; 2 leans on
  'Q3DInputHandlerPrivate.

  What to expect
  --------------

  - The C++ Q3DInputHandlerPrivate is created at the first use, not by
    'Q3DInputHandlerPrivate(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++ Q3DInputHandlerPrivate.
  - Qt tells when it has removed the C++ Q3DInputHandlerPrivate. Every call
    on the cute object, and every use of it as an argument, then raises
    'RuntimeError', and nothing reaches C++.
  - Each name of Qt's Q3DInputHandlerPrivate that has no cute function yet,
    '__init__', holds a function that raises 'NotImplementedError', and its
    docstring says why.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'Q3DInputHandlerPrivate'

  #  A C++ Q3DInputHandlerPrivate Python makes is of a C++ class of ours, in
  #  which Python can take functions over. This ritual hands one over; see
  #  'CuteMixin._takeOver'.
  __take_ritual__ = 'ritual_take_Q3DInputHandlerPrivate'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's Q3DInputHandlerPrivate, each read and written
  #  by rituals of its own. A member that is a value of a class is read in
  #  place: what reading it gives stands for the member itself, so a change
  #  made through it changes this object, as in C++. One that cannot be
  #  changed has no function writing it, and writing it is refused.
  q_ptr = Field()
  m_inputState = Field()
  m_rotationEnabled = Field()
  m_zoomEnabled = Field()
  m_selectionEnabled = Field()
  m_zoomAtTargetEnabled = Field()
  m_zoomAtTargetPending = Field()
  m_controller = Field()
  m_requestedZoomLevel = Field()
  m_driftMultiplier = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @q_ptr.GET
  def _getQ_ptr(self) -> Optional[Q3DInputHandler]:
    """
    Reads Qt's data member 'Q3DInputHandler * Q3DInputHandlerPrivate::q_ptr'.
    """
    #  reads the data member Q3DInputHandler * Q3DInputHandlerPrivate::q_ptr
    address = self.uglySide.call('ritual_get_22Q3DInputHandlerPrivate5q_ptr')
    from . import Q3DInputHandler
    return Q3DInputHandler._cuteAt(address)

  @m_inputState.GET
  def _getM_inputState(self) -> QAbstract3DInputHandlerPrivate.InputState:
    """
    Reads Qt's data member 'QAbstract3DInputHandlerPrivate::InputState
    Q3DInputHandlerPrivate::m_inputState'.
    """
    #  reads the data member QAbstract3DInputHandlerPrivate::InputState
    #      Q3DInputHandlerPrivate::m_inputState
    return QAbstract3DInputHandlerPrivate.InputState(self.uglySide.call(
        'ritual_get_22Q3DInputHandlerPrivate12m_inputState',
    ))

  @m_rotationEnabled.GET
  def _getM_rotationEnabled(self) -> bool:
    """
    Reads Qt's data member 'bool Q3DInputHandlerPrivate::m_rotationEnabled'.
    """
    #  reads the data member bool Q3DInputHandlerPrivate::m_rotationEnabled
    return self.uglySide.call(
        'ritual_get_22Q3DInputHandlerPrivate17m_rotationEnabled',
    )

  @m_zoomEnabled.GET
  def _getM_zoomEnabled(self) -> bool:
    """
    Reads Qt's data member 'bool Q3DInputHandlerPrivate::m_zoomEnabled'.
    """
    #  reads the data member bool Q3DInputHandlerPrivate::m_zoomEnabled
    return self.uglySide.call(
        'ritual_get_22Q3DInputHandlerPrivate13m_zoomEnabled',
    )

  @m_selectionEnabled.GET
  def _getM_selectionEnabled(self) -> bool:
    """
    Reads Qt's data member 'bool Q3DInputHandlerPrivate::m_selectionEnabled'.
    """
    #  reads the data member bool Q3DInputHandlerPrivate::m_selectionEnabled
    return self.uglySide.call(
        'ritual_get_22Q3DInputHandlerPrivate18m_selectionEnabled',
    )

  @m_zoomAtTargetEnabled.GET
  def _getM_zoomAtTargetEnabled(self) -> bool:
    """
    Reads Qt's data member 'bool
    Q3DInputHandlerPrivate::m_zoomAtTargetEnabled'.
    """
    #  reads the data member bool
    #      Q3DInputHandlerPrivate::m_zoomAtTargetEnabled
    return self.uglySide.call(
        'ritual_get_22Q3DInputHandlerPrivate21m_zoomAtTargetEnabled',
    )

  @m_zoomAtTargetPending.GET
  def _getM_zoomAtTargetPending(self) -> bool:
    """
    Reads Qt's data member 'bool
    Q3DInputHandlerPrivate::m_zoomAtTargetPending'.
    """
    #  reads the data member bool
    #      Q3DInputHandlerPrivate::m_zoomAtTargetPending
    return self.uglySide.call(
        'ritual_get_22Q3DInputHandlerPrivate21m_zoomAtTargetPending',
    )

  @m_controller.GET
  def _getM_controller(self) -> Optional[Abstract3DController]:
    """
    Reads Qt's data member 'Abstract3DController *
    Q3DInputHandlerPrivate::m_controller'.
    """
    #  reads the data member Abstract3DController *
    #      Q3DInputHandlerPrivate::m_controller
    address = self.uglySide.call(
        'ritual_get_22Q3DInputHandlerPrivate12m_controller',
    )
    from . import Abstract3DController
    return Abstract3DController._cuteAt(address)

  @m_requestedZoomLevel.GET
  def _getM_requestedZoomLevel(self) -> float:
    """
    Reads Qt's data member 'float
    Q3DInputHandlerPrivate::m_requestedZoomLevel'.
    """
    #  reads the data member float
    #      Q3DInputHandlerPrivate::m_requestedZoomLevel
    return self.uglySide.call(
        'ritual_get_22Q3DInputHandlerPrivate20m_requestedZoomLevel',
    )

  @m_driftMultiplier.GET
  def _getM_driftMultiplier(self) -> float:
    """
    Reads Qt's data member 'float Q3DInputHandlerPrivate::m_driftMultiplier'.
    """
    #  reads the data member float Q3DInputHandlerPrivate::m_driftMultiplier
    return self.uglySide.call(
        'ritual_get_22Q3DInputHandlerPrivate17m_driftMultiplier',
    )

  def metaObject(self) -> Optional[QMetaObject]:
    """
    Calls Qt's 'const QMetaObject *Q3DInputHandlerPrivate::metaObject()
    const'.

    Qt's own words:
    https://doc.qt.io/qt-6/q3dinputhandlerprivate.html#metaObject

    Returns
    -------

    Optional[QMetaObject]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  const QMetaObject *Q3DInputHandlerPrivate::metaObject() const
    address = self.uglySide.call(
        'ritual_ZNK22Q3DInputHandlerPrivate10metaObjectEv',
    )
    from ..QtCore import QMetaObject
    return QMetaObject._cuteAt(address)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @q_ptr.SET
  def _setQ_ptr(self, value: Q3DInputHandler) -> None:
    """
    Writes Qt's data member 'Q3DInputHandler *
    Q3DInputHandlerPrivate::q_ptr'. Anything but what the member holds is
    refused with 'TypeException'.
    """
    from . import Q3DInputHandler
    if not isinstance(value, (Q3DInputHandler, NoneType)):
      raise TypeException('q_ptr', value, Q3DInputHandler, NoneType)
    #  writes the data member Q3DInputHandler * Q3DInputHandlerPrivate::q_ptr
    self.uglySide.call(
        'ritual_set_22Q3DInputHandlerPrivate5q_ptr', self._addressOf(value),
    )

  @m_inputState.SET
  def _setM_inputState(
      self,
      value: QAbstract3DInputHandlerPrivate.InputState,
  ) -> None:
    """
    Writes Qt's data member 'QAbstract3DInputHandlerPrivate::InputState
    Q3DInputHandlerPrivate::m_inputState'. Anything but what the member holds
    is refused with 'TypeException'.
    """
    if not isinstance(value, QAbstract3DInputHandlerPrivate.InputState):
      raise TypeException(
          'm_inputState', value, QAbstract3DInputHandlerPrivate.InputState)
    #  writes the data member QAbstract3DInputHandlerPrivate::InputState
    #      Q3DInputHandlerPrivate::m_inputState
    self.uglySide.call(
        'ritual_set_22Q3DInputHandlerPrivate12m_inputState', value.value,
    )

  @m_rotationEnabled.SET
  def _setM_rotationEnabled(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool Q3DInputHandlerPrivate::m_rotationEnabled'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('m_rotationEnabled', value, bool)
    #  writes the data member bool Q3DInputHandlerPrivate::m_rotationEnabled
    self.uglySide.call(
        'ritual_set_22Q3DInputHandlerPrivate17m_rotationEnabled', value,
    )

  @m_zoomEnabled.SET
  def _setM_zoomEnabled(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool Q3DInputHandlerPrivate::m_zoomEnabled'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('m_zoomEnabled', value, bool)
    #  writes the data member bool Q3DInputHandlerPrivate::m_zoomEnabled
    self.uglySide.call(
        'ritual_set_22Q3DInputHandlerPrivate13m_zoomEnabled', value,
    )

  @m_selectionEnabled.SET
  def _setM_selectionEnabled(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool
    Q3DInputHandlerPrivate::m_selectionEnabled'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('m_selectionEnabled', value, bool)
    #  writes the data member bool Q3DInputHandlerPrivate::m_selectionEnabled
    self.uglySide.call(
        'ritual_set_22Q3DInputHandlerPrivate18m_selectionEnabled', value,
    )

  @m_zoomAtTargetEnabled.SET
  def _setM_zoomAtTargetEnabled(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool
    Q3DInputHandlerPrivate::m_zoomAtTargetEnabled'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('m_zoomAtTargetEnabled', value, bool)
    #  writes the data member bool
    #      Q3DInputHandlerPrivate::m_zoomAtTargetEnabled
    self.uglySide.call(
        'ritual_set_22Q3DInputHandlerPrivate21m_zoomAtTargetEnabled', value,
    )

  @m_zoomAtTargetPending.SET
  def _setM_zoomAtTargetPending(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool
    Q3DInputHandlerPrivate::m_zoomAtTargetPending'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('m_zoomAtTargetPending', value, bool)
    #  writes the data member bool
    #      Q3DInputHandlerPrivate::m_zoomAtTargetPending
    self.uglySide.call(
        'ritual_set_22Q3DInputHandlerPrivate21m_zoomAtTargetPending', value,
    )

  @m_controller.SET
  def _setM_controller(self, value: Abstract3DController) -> None:
    """
    Writes Qt's data member 'Abstract3DController *
    Q3DInputHandlerPrivate::m_controller'. Anything but what the member holds
    is refused with 'TypeException'.
    """
    from . import Abstract3DController
    if not isinstance(value, (Abstract3DController, NoneType)):
      raise TypeException(
          'm_controller', value, Abstract3DController, NoneType)
    #  writes the data member Abstract3DController *
    #      Q3DInputHandlerPrivate::m_controller
    self.uglySide.call(
        'ritual_set_22Q3DInputHandlerPrivate12m_controller',
        self._addressOf(value),
    )

  @m_requestedZoomLevel.SET
  def _setM_requestedZoomLevel(self, value: float) -> None:
    """
    Writes Qt's data member 'float
    Q3DInputHandlerPrivate::m_requestedZoomLevel'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (int, float)):
      raise TypeException('m_requestedZoomLevel', value, int, float)
    #  writes the data member float
    #      Q3DInputHandlerPrivate::m_requestedZoomLevel
    self.uglySide.call(
        'ritual_set_22Q3DInputHandlerPrivate20m_requestedZoomLevel', value,
    )

  @m_driftMultiplier.SET
  def _setM_driftMultiplier(self, value: float) -> None:
    """
    Writes Qt's data member 'float
    Q3DInputHandlerPrivate::m_driftMultiplier'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    if not isinstance(value, (int, float)):
      raise TypeException('m_driftMultiplier', value, int, float)
    #  writes the data member float Q3DInputHandlerPrivate::m_driftMultiplier
    self.uglySide.call(
        'ritual_set_22Q3DInputHandlerPrivate17m_driftMultiplier', value,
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
    Qt's 'Q3DInputHandlerPrivate::Q3DInputHandlerPrivate(Q3DInputHandler
    *q)': leans on 'Q3DInputHandlerPrivate::qt_metacall(QMetaObject::Call,
    int, void**)', which Qt's source does not mark for use from outside Qt
    and has no code for that could be taken.
    """
    raise NotImplementedError(
        "'Q3DInputHandlerPrivate.__init__' has no cute function yet. Qt's "
        "'Q3DInputHandlerPrivate::Q3DInputHandlerPrivate(Q3DInputHandler "
        "*q)': leans on "
        "'Q3DInputHandlerPrivate::qt_metacall(QMetaObject::Call, int, "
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

  @overload(Q3DScene)
  @overload(NoneType)
  def handleSceneChange(self, scene: Optional[Q3DScene]) -> None:
    """
    Calls Qt's 'void Q3DInputHandlerPrivate::handleSceneChange(Q3DScene
    *scene)'.

    Qt's own words:
    https://doc.qt.io/qt-6/q3dinputhandlerprivate.html#handleSceneChange

    Parameters
    ----------

    scene : Optional[Q3DScene]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void Q3DInputHandlerPrivate::handleSceneChange(Q3DScene *scene)
    self.uglySide.call(
        'ritual_ZN22Q3DInputHandlerPrivate17handleSceneChangeEP8Q3DScene',
        self._addressOf(scene),
    )

  def handleQueriedGraphPositionChange(self) -> None:
    """
    Calls Qt's 'void
    Q3DInputHandlerPrivate::handleQueriedGraphPositionChange()'.

    Qt's own words:
    https://doc.qt.io/qt-6/q3dinputhandlerprivate.html
    """
    #  void Q3DInputHandlerPrivate::handleQueriedGraphPositionChange()
    self.uglySide.call(
        'ritual_ZN22Q3DInputHandlerPrivate32handleQueriedGraphPositionChang'
        'eEv',
    )
