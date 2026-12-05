"""
QQuick3DXrViewPrivate binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtQuick3DXr/6.12.0/QtQuick3DXr/private/qquick3dxrview_p.h, Qt 6.12.0.
#  Changes made here are lost.
#
#  Qt means QQuick3DXrViewPrivate to be private: it declares the class in a
#  header it calls private. cutienator does not care. Qt hands objects of the
#  class out all the same, and a class we are handed is a class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.dispatch import overload

from ..cute import CuteMixin, MetaCute, WAIT
from ..occult import Rituals

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Optional

  from ..QtQuick3D import QQuick3DViewport
  from . import QQuick3DXrView
else:
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  QQuick3DXrView = WAIT['QQuick3DXrView']

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class QQuick3DXrViewPrivate(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's QQuick3DXrViewPrivate: a plain Python object standing
  in front of one C++ QQuick3DXrViewPrivate.

  C++ hands a QQuick3DXrViewPrivate around as a copy, so every C++
  QQuick3DXrViewPrivate behind a cute one is Python's own: it is removed, by
  the ritual named in '__delete_ritual__', when the cute object goes.

  What exists
  -----------

  Every function of Qt's QQuick3DXrViewPrivate that has a ritual and that
  Python can call so far, 1 name in all: 'getView3d'. It can be made from
  Python, in 1 way; see '__init__'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QQuick3DXrViewPrivate::~QQuick3DXrViewPrivate()': the destructor:
    Python removes its C++ QQuick3DXrViewPrivate by it, and has no other use
    for it.

  What has no ritual
  ------------------

  1 of the 4 functions Qt declares: 1 forbidden.

  What to expect
  --------------

  - The C++ QQuick3DXrViewPrivate is created at the first use, not by
    'QQuick3DXrViewPrivate(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a QQuick3DXrViewPrivate back gives a copy the ritual
    made for Python, in a new cute QQuick3DXrViewPrivate.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @staticmethod
  @overload(QQuick3DXrView)
  @overload(NoneType)
  def getView3d(
      view: Optional[QQuick3DXrView],
  ) -> Optional[QQuick3DViewport]:
    """
    Calls Qt's 'QQuick3DViewport
    *QQuick3DXrViewPrivate::getView3d(QQuick3DXrView *view)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquick3dxrviewprivate.html#getView3d

    Parameters
    ----------

    view : Optional[QQuick3DXrView]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    Returns
    -------

    Optional[QQuick3DViewport]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QQuick3DViewport *QQuick3DXrViewPrivate::getView3d(QQuick3DXrView
    #      *view)
    address = Rituals.callFrom(
        'QtQuick3DXr',
        'ritual_ZN21QQuick3DXrViewPrivate9getView3dEP14QQuick3DXrView',
        CuteMixin._addressOf(view),
    )
    from ..QtQuick3D import QQuick3DViewport
    return QQuick3DViewport._cuteAt(address)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QQuick3DXrViewPrivate'

  #  Qt's '~QQuick3DXrViewPrivate()'. Naming it makes this a value class:
  #  Python owns every C++ QQuick3DXrViewPrivate behind a cute one, and
  #  removes it by this ritual.
  __delete_ritual__ = 'ritual_ZN21QQuick3DXrViewPrivateD1Ev'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __copy__(self) -> QQuick3DXrViewPrivate:
    """
    Gives a new QQuick3DXrViewPrivate made by Qt's copy constructor: a C++
    QQuick3DXrViewPrivate of its own, which Python owns, holding what this
    one holds.
    """
    return QQuick3DXrViewPrivate(self)

  def __deepcopy__(self, memo: dict) -> QQuick3DXrViewPrivate:
    """As '__copy__': C++ copies a QQuick3DXrViewPrivate whole."""
    return QQuick3DXrViewPrivate(self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload(THIS)
  def __init__(self, other: QQuick3DXrViewPrivate) -> None:
    """
    Notes what was given, for Qt's
    'QQuick3DXrViewPrivate::QQuick3DXrViewPrivate(const QQuick3DXrViewPrivate
    &other)', which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qquick3dxrviewprivate.html#QQuick3DXrViewPrivate

    Parameters
    ----------

    other : QQuick3DXrViewPrivate
      Passed on as a value: Qt reads the C++ QQuick3DXrViewPrivate, which
      stays Python's own.
    """
    #  QQuick3DXrViewPrivate::QQuick3DXrViewPrivate(const
    #      QQuick3DXrViewPrivate &other)
    self._noteCreation(QQuick3DXrViewPrivate, lambda: Rituals.callFrom(
        'QtQuick3DXr', 'ritual_ZN21QQuick3DXrViewPrivateC1ERKS_',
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
