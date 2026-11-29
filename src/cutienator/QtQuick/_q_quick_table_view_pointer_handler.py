"""
QQuickTableViewPointerHandler binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtQuick/6.12.0/QtQuick/private/qquicktableview_p_p.h, Qt 6.12.0. Changes
#  made here are lost.
#
#  Qt means QQuickTableViewPointerHandler to be private: it declares the
#  class in a header it calls private. cutienator does not care. Qt hands
#  objects of the class out all the same, and a class we are handed is a
#  class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.keenum import Kee
from worktoy.waitaminute import TypeException

from ..cute import CuteNum, WAIT
from . import QQuickSinglePointHandler

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Never, Optional

  from ..QtCore import QMetaObject
  from ..QtGui import QEventPoint, QPointerEvent
else:
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  QEventPoint = WAIT['QEventPoint']
  QPointerEvent = WAIT['QPointerEvent']

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class QQuickTableViewPointerHandler(QQuickSinglePointHandler):
  """
  The cute side of Qt's QQuickTableViewPointerHandler: a plain Python object
  standing in front of one C++ QQuickTableViewPointerHandler.

  It is built on the cute 'QQuickSinglePointHandler', as Qt's
  QQuickTableViewPointerHandler is built on Qt's QQuickSinglePointHandler,
  and has everything that class has.

  What exists
  -----------

  Every function of Qt's QQuickTableViewPointerHandler that has a ritual and
  that Python can call so far, 3 names in all: 'metaObject', 'state',
  'wantsEventPoint'. None can be made from Python: one comes out of a
  function of another class that gives one back. The data members of Qt's
  QQuickTableViewPointerHandler that Python can read are attributes, 1 in
  all: 'm_state'; see the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'void *QQuickTableViewPointerHandler::qt_metacast(const char *a0)':
    one of Qt's own inner workings.
  - Qt's 'int QQuickTableViewPointerHandler::qt_metacall(QMetaObject::Call
    a0, int a1, void **a2)': one of Qt's own inner workings.

  What has no ritual
  ------------------

  4 of the 9 functions Qt declares: 2 not a gap; 2 leans on
  'QQuickTableViewPointerHandler.

  What to expect
  --------------

  - The C++ QQuickTableViewPointerHandler is created at the first use, not by
    'QQuickTableViewPointerHandler(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++ QQuickTableViewPointerHandler.
  - Qt tells when it has removed the C++ QQuickTableViewPointerHandler. Every
    call on the cute object, and every use of it as an argument, then raises
    'RuntimeError', and nothing reaches C++.
  - Each name of Qt's QQuickTableViewPointerHandler that has no cute function
    yet, '__init__', holds a function that raises 'NotImplementedError', and
    its docstring says why.
  """

  #  The enums Qt writes inside QQuickTableViewPointerHandler, each a class
  #  in here as in C++, and the names Qt has for the combinations of its
  #  flags enums.

  class State(CuteNum):
    """
    The enum 'QQuickTableViewPointerHandler::State' of Qt, with the 5 names
    Qt gives in it.
    """

    Listening = Kee[int](0)
    Tracking = Kee[int](1)
    DraggingStarted = Kee[int](2)
    Dragging = Kee[int](3)
    DraggingFinished = Kee[int](4)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QQuickTableViewPointerHandler'

  #  A C++ QQuickTableViewPointerHandler Python makes is of a C++ class of
  #  ours, in which Python can take functions over. This ritual hands one
  #  over; see 'CuteMixin._takeOver'.
  __take_ritual__ = 'ritual_take_QQuickTableViewPointerHandler'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QQuickTableViewPointerHandler, each read and
  #  written by rituals of its own. A member that is a value of a class is
  #  read in place: what reading it gives stands for the member itself, so a
  #  change made through it changes this object, as in C++. One that cannot
  #  be changed has no function writing it, and writing it is refused.
  m_state = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_state.GET
  def _getM_state(self) -> State:
    """
    Reads Qt's data member 'QQuickTableViewPointerHandler::State
    QQuickTableViewPointerHandler::m_state'.
    """
    #  reads the data member State QQuickTableViewPointerHandler::m_state
    return QQuickTableViewPointerHandler.State(self.uglySide.call(
        'ritual_get_29QQuickTableViewPointerHandler7m_state',
    ))

  def metaObject(self) -> Optional[QMetaObject]:
    """
    Calls Qt's 'const QMetaObject
    *QQuickTableViewPointerHandler::metaObject() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquicktableviewpointerhandler.html#metaObject

    Returns
    -------

    Optional[QMetaObject]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  const QMetaObject *QQuickTableViewPointerHandler::metaObject() const
    address = self.uglySide.call(
        'ritual_ZNK29QQuickTableViewPointerHandler10metaObjectEv',
    )
    from ..QtCore import QMetaObject
    return QMetaObject._cuteAt(address)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_state.SET
  def _setM_state(self, value: State) -> None:
    """
    Writes Qt's data member 'QQuickTableViewPointerHandler::State
    QQuickTableViewPointerHandler::m_state'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    if not isinstance(value, QQuickTableViewPointerHandler.State):
      raise TypeException(
          'm_state', value, QQuickTableViewPointerHandler.State)
    #  writes the data member State QQuickTableViewPointerHandler::m_state
    self.uglySide.call(
        'ritual_set_29QQuickTableViewPointerHandler7m_state', value.value,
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
    Qt's 'QQuickTableViewPointerHandler::QQuickTableViewPointerHandler(
    QQuickTableView *view)': leans on
    'QQuickTableViewPointerHandler::qt_metacall(QMetaObject::Call, int,
    void**)', which Qt's source does not mark for use from outside Qt and has
    no code for that could be taken.
    """
    raise NotImplementedError(
        "'QQuickTableViewPointerHandler.__init__' has no cute function yet. "
        "Qt's "
        "'QQuickTableViewPointerHandler::QQuickTableViewPointerHandler(QQuic"
        "kTableView *view)': leans on "
        "'QQuickTableViewPointerHandler::qt_metacall(QMetaObject::Call, "
        "int, void**)', which Qt's source does not mark for use from "
        "outside Qt and has no code for that could be taken.")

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

  def state(self) -> State:
    """
    Calls Qt's 'State QQuickTableViewPointerHandler::state()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquicktableviewpointerhandler.html#state

    Returns
    -------

    State
      The member standing for the number Qt gave back. For a number Qt gives
      no name it is the member without a name that 'State(number)' gives.
    """
    #  State QQuickTableViewPointerHandler::state()
    return QQuickTableViewPointerHandler.State(self.uglySide.call(
        'ritual_ZN29QQuickTableViewPointerHandler5stateEv',
    ))

  @overload(QPointerEvent, QEventPoint)
  @overload(NoneType, QEventPoint)
  def wantsEventPoint(
      self,
      event: Optional[QPointerEvent],
      point: QEventPoint,
  ) -> bool:
    """
    Calls Qt's 'bool QQuickTableViewPointerHandler::wantsEventPoint(const
    QPointerEvent *event, const QEventPoint &point)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquicktableviewpointerhandler.html#wantsEventPoint

    Parameters
    ----------

    event : Optional[QPointerEvent]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    point : QEventPoint
      Passed on as a value: Qt reads the C++ QEventPoint, which stays
      Python's own.
    """
    #  bool QQuickTableViewPointerHandler::wantsEventPoint(const
    #      QPointerEvent *event, const QEventPoint &point)
    ritual = (
        'ritual_ZN29QQuickTableViewPointerHandler15wantsEventPointEPK13QPoi'
        'nterEventRK11QEventPoint')
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZN29QQuickTableViewPointerHandler15wantsEventPointEPK'
          '13QPointerEventRK11QEventPoint')
    return self.uglySide.call(
        ritual, self._addressOf(event), self._valueOf(point),
    )
