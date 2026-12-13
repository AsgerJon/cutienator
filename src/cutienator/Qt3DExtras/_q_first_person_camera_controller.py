"""
Qt3DExtras::QFirstPersonCameraController binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  Qt3DExtras/qfirstpersoncameracontroller.h, Qt 6.12.0. Changes made here
#  are lost, save 'moveCamera', written by hand on 2026-12-12 and kept by
#  hand; see bin/dev_tooling/by_hand.txt.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.dispatch import overload

from ..cute import CuteMixin
from ..occult import Rituals
from .. import Qt3DCore
from .. import Qt3DExtras

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Optional

  from ..QtCore import QMetaObject

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class QFirstPersonCameraController(Qt3DExtras.QAbstractCameraController):
  """
  The cute side of Qt's Qt3DExtras::QFirstPersonCameraController: a plain
  Python object standing in front of one C++
  Qt3DExtras::QFirstPersonCameraController.

  It is built on the cute 'Qt3DExtras::QAbstractCameraController', as Qt's
  Qt3DExtras::QFirstPersonCameraController is built on Qt's
  Qt3DExtras::QAbstractCameraController, and has everything that class has.

  What exists
  -----------

  Every function of Qt's Qt3DExtras::QFirstPersonCameraController that has a
  ritual and that Python can call so far, 2 names in all: 'metaObject', 'tr'.
  It can be made from Python, in 1 way; see '__init__'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'void *Qt3DExtras::QFirstPersonCameraController::qt_metacast(const
    char *a0)': one of Qt's own inner workings.
  - Qt's 'int
    Qt3DExtras::QFirstPersonCameraController::qt_metacall(QMetaObject::Call
    a0, int a1, void **a2)': one of Qt's own inner workings.
  - Qt's
    'Qt3DExtras::QFirstPersonCameraController::~QFirstPersonCameraController(
    )': the destructor: Python never removes a C++
    Qt3DExtras::QFirstPersonCameraController.

  What has no ritual
  ------------------

  3 of the 9 functions Qt declares: 3 not a gap.

  What to expect
  --------------

  - The C++ Qt3DExtras::QFirstPersonCameraController is created at the first
    use, not by 'Qt3DExtras::QFirstPersonCameraController(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++ Qt3DExtras::QFirstPersonCameraController.
  - Qt tells when it has removed the C++
    Qt3DExtras::QFirstPersonCameraController. Every call on the cute object,
    and every use of it as an argument, then raises 'RuntimeError', and
    nothing reaches C++.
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
    Calls Qt's 'QString Qt3DExtras::QFirstPersonCameraController::tr(const
    char *s, const char *c, int n)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3dextras-qfirstpersoncameracontroller.html#tr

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
    #  QString Qt3DExtras::QFirstPersonCameraController::tr(const char *s,
    #      const char *c, int n)
    return Rituals.callFrom(
        'Qt3DExtras',
        'ritual_ZN10Qt3DExtras28QFirstPersonCameraController2trEPKcS2_i',
        CuteMixin._bytesOf(s), CuteMixin._bytesOf(c), n,
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'Qt3DExtras::QFirstPersonCameraController'

  #  A C++ Qt3DExtras::QFirstPersonCameraController Python makes is of a
  #  Cute++ class, in which Python can take functions over. This ritual hands
  #  one over; see 'CuteMixin._takeOver'.
  __take_ritual__ = 'ritual_take_Qt3DExtras_QFirstPersonCameraController'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def metaObject(self) -> Optional[QMetaObject]:
    """
    Calls Qt's 'const QMetaObject
    *Qt3DExtras::QFirstPersonCameraController::metaObject() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3dextras-qfirstpersoncameracontroller.html

    Returns
    -------

    Optional[QMetaObject]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  const QMetaObject
    #      *Qt3DExtras::QFirstPersonCameraController::metaObject() const
    address = self.uglySide.call(
        'ritual_ZNK10Qt3DExtras28QFirstPersonCameraController10metaObjectEv',
    )
    from ..QtCore import QMetaObject
    return QMetaObject._cuteAt(address)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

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
  @overload(Qt3DCore.QNode)
  @overload(NoneType)
  def __init__(self, parent: Optional[Qt3DCore.QNode] = None) -> None:
    """
    Notes what was given, for Qt's
    'Qt3DExtras::QFirstPersonCameraController::QFirstPersonCameraController(
    Qt3DCore::QNode *parent)', which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3dextras-qfirstpersoncameracontroller.html

    Parameters
    ----------

    parent : Optional[Qt3DCore.QNode]
      Passed on as the address of its C++ object. None is passed on as no
      object. May be left out, as in Qt: it is then None.
    """
    #  Qt3DExtras::QFirstPersonCameraController::
    #      QFirstPersonCameraController(Qt3DCore::QNode *parent)
    self._noteCreation(
        QFirstPersonCameraController, lambda: Rituals.callFrom(
            'Qt3DExtras',
            'ritual_ZN10Qt3DExtras28QFirstPersonCameraControllerC1EPN8Qt3DC'
            'ore5QNodeE',
            self._addressOf(parent),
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

  @overload(Qt3DExtras.QAbstractCameraController.InputState, float)
  def moveCamera(
      self,
      state: Qt3DExtras.QAbstractCameraController.InputState,
      dt: float,
  ) -> None:
    """
    Qt's 'void Qt3DExtras::QFirstPersonCameraController::moveCamera(const
    QAbstractCameraController::InputState &state, float dt)', the abstract
    method of QAbstractCameraController filled in. Not a gap: Qt declares
    this override private (qfirstpersoncameracontroller.h:22), and Qt calls
    its own for each frame, on every C++ QFirstPersonCameraController, the
    one Python makes included. It stands here so that worktoy makes objects
    of the class. Written by hand on 2026-12-12.

    Qt lets a class built on QFirstPersonCameraController write it anew. Here
    one that does is refused with 'TypeError' as its object is made
    ('CuteMixin._takeOver'): the Cute++ class of QFirstPersonCameraController
    takes no Python function for it, as it could not run Qt's own, which is
    private, for an object whose class leaves it unwritten.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3dextras-qabstractcameracontroller.html

    Parameters
    ----------

    state : QAbstractCameraController.InputState
      The state of the mouse and the keys for the frame.

    dt : float
      The seconds since the last frame.

    Raises
    ------

    NotImplementedError
      Always: a call from Python cannot reach Qt's private function.
    """
    infoSpec = """Qt declares 'void
    Qt3DExtras::QFirstPersonCameraController::moveCamera(const
    QAbstractCameraController::InputState &state, float dt)' private: Qt
    calls its own for each frame, and no call from Python reaches it."""
    raise NotImplementedError(' '.join(infoSpec.split()))
