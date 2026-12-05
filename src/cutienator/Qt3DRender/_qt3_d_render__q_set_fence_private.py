"""
Qt3DRender::QSetFencePrivate binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  Qt3DRender/6.12.0/Qt3DRender/private/qsetfence_p.h, Qt 6.12.0. Changes
#  made here are lost.
#
#  Qt means Qt3DRender::QSetFencePrivate to be private: it declares the class
#  in a header it calls private. cutienator does not care. Qt hands objects
#  of the class out all the same, and a class we are handed is a class we
#  have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.waitaminute import TypeException

from ..cute import WAIT
from ..occult import Rituals
from . import Qt3DRender

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Optional

  from ..QtCore import QVariant
else:
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  QVariant = WAIT['QVariant']


class QSetFencePrivate(Qt3DRender.QFrameGraphNodePrivate):
  """
  The cute side of Qt's Qt3DRender::QSetFencePrivate: a plain Python object
  standing in front of one C++ Qt3DRender::QSetFencePrivate.

  It is built on the cute 'Qt3DRender::QFrameGraphNodePrivate', as Qt's
  Qt3DRender::QSetFencePrivate is built on Qt's
  Qt3DRender::QFrameGraphNodePrivate, and has everything that class has.

  What exists
  -----------

  Every function of Qt's Qt3DRender::QSetFencePrivate that has a ritual and
  that Python can call so far, 3 names in all: 'setHandleType', 'setHandle',
  'q_func'. It can be made from Python, in 1 way; see '__init__'. The data
  members of Qt's Qt3DRender::QSetFencePrivate that Python can read are
  attributes, 2 in all: 'm_handleType', 'm_handle'; see the section
  'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'const QSetFence *Qt3DRender::QSetFencePrivate::q_func() const':
    takes in Python what 'QSetFence *Qt3DRender::QSetFencePrivate::q_func()'
    takes.

  What to expect
  --------------

  - The C++ Qt3DRender::QSetFencePrivate is created at the first use, not by
    'Qt3DRender::QSetFencePrivate(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++ Qt3DRender::QSetFencePrivate.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'Qt3DRender::QSetFencePrivate'

  #  A C++ Qt3DRender::QSetFencePrivate Python makes is of a Cute++ class, in
  #  which Python can take functions over. This ritual hands one over; see
  #  'CuteMixin._takeOver'.
  __take_ritual__ = 'ritual_take_Qt3DRender_QSetFencePrivate'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's Qt3DRender::QSetFencePrivate, each read and
  #  written by rituals of its own. A member that is a value of a class is
  #  read in place: what reading it gives stands for the member itself, so a
  #  change made through it changes this object, as in C++. One that cannot
  #  be changed has no function writing it, and writing it is refused.
  m_handleType = Field()
  m_handle = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_handleType.GET
  def _getM_handleType(self) -> Qt3DRender.QSetFence.HandleType:
    """
    Reads Qt's data member 'Qt3DRender::QSetFence::HandleType
    Qt3DRender::QSetFencePrivate::m_handleType'.
    """
    #  reads the data member QSetFence::HandleType
    #      Qt3DRender::QSetFencePrivate::m_handleType
    return Qt3DRender.QSetFence.HandleType(self.uglySide.call(
        'ritual_get_10Qt3DRender16QSetFencePrivate12m_handleType',
    ))

  @m_handle.GET
  def _getM_handle(self) -> QVariant:
    """
    Reads Qt's data member 'QVariant Qt3DRender::QSetFencePrivate::m_handle'
    in place: what it gives stands for the member itself, and a change made
    through it changes this Qt3DRender::QSetFencePrivate. It keeps this
    object alive while it is held.
    """
    #  reads the data member QVariant Qt3DRender::QSetFencePrivate::m_handle
    address = self.uglySide.call(
        'ritual_get_10Qt3DRender16QSetFencePrivate8m_handle',
    )
    from ..QtCore import QVariant
    return QVariant._cuteInside(address, self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_handleType.SET
  def _setM_handleType(self, value: Qt3DRender.QSetFence.HandleType) -> None:
    """
    Writes Qt's data member 'Qt3DRender::QSetFence::HandleType
    Qt3DRender::QSetFencePrivate::m_handleType'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    if not isinstance(value, Qt3DRender.QSetFence.HandleType):
      raise TypeException(
          'm_handleType', value, Qt3DRender.QSetFence.HandleType)
    #  writes the data member QSetFence::HandleType
    #      Qt3DRender::QSetFencePrivate::m_handleType
    self.uglySide.call(
        'ritual_set_10Qt3DRender16QSetFencePrivate12m_handleType',
        value.value,
    )

  @m_handle.SET
  def _setM_handle(self, value: QVariant) -> None:
    """
    Writes Qt's data member 'QVariant
    Qt3DRender::QSetFencePrivate::m_handle'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    from ..QtCore import QVariant
    if not isinstance(value, QVariant):
      raise TypeException('m_handle', value, QVariant)
    #  writes the data member QVariant Qt3DRender::QSetFencePrivate::m_handle
    self.uglySide.call(
        'ritual_set_10Qt3DRender16QSetFencePrivate8m_handle',
        self._valueOf(value),
    )

  @overload(Qt3DRender.QSetFence.HandleType)
  def setHandleType(self, type: Qt3DRender.QSetFence.HandleType) -> None:
    """
    Calls Qt's 'void
    Qt3DRender::QSetFencePrivate::setHandleType(QSetFence::HandleType type)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3drender-qsetfenceprivate.html#setHandleType

    Parameters
    ----------

    type : Qt3DRender.QSetFence.HandleType
      Passed on as its number.
    """
    #  void Qt3DRender::QSetFencePrivate::setHandleType(QSetFence::HandleType
    #      type)
    self.uglySide.call(
        'ritual_ZN10Qt3DRender16QSetFencePrivate13setHandleTypeENS_9QSetFen'
        'ce10HandleTypeE',
        type.value,
    )

  @overload(QVariant)
  def setHandle(self, handle: QVariant) -> None:
    """
    Calls Qt's 'void Qt3DRender::QSetFencePrivate::setHandle(QVariant
    handle)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3drender-qsetfenceprivate.html#setHandle

    Parameters
    ----------

    handle : QVariant
      Passed on as a value: Qt reads the C++ QVariant, which stays Python's
      own.
    """
    #  void Qt3DRender::QSetFencePrivate::setHandle(QVariant handle)
    self.uglySide.call(
        'ritual_ZN10Qt3DRender16QSetFencePrivate9setHandleE8QVariant',
        self._valueOf(handle),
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
    'Qt3DRender::QSetFencePrivate::QSetFencePrivate()', which is called at
    the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3drender-qsetfenceprivate.html#QSetFencePrivate
    """
    #  Qt3DRender::QSetFencePrivate::QSetFencePrivate()
    self._noteCreation(QSetFencePrivate, lambda: Rituals.callFrom(
        'Qt3DRender', 'ritual_ZN10Qt3DRender16QSetFencePrivateC1Ev',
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

  def q_func(self) -> Optional[Qt3DRender.QSetFence]:
    """
    Calls Qt's 'QSetFence *Qt3DRender::QSetFencePrivate::q_func()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3drender-qsetfenceprivate.html#q_func

    Returns
    -------

    Optional[Qt3DRender.QSetFence]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QSetFence *Qt3DRender::QSetFencePrivate::q_func()
    address = self.uglySide.call(
        'ritual_ZN10Qt3DRender16QSetFencePrivate6q_funcEv',
    )
    return Qt3DRender.QSetFence._cuteAt(address)
