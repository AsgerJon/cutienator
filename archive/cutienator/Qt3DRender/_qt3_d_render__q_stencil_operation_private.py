"""
Qt3DRender::QStencilOperationPrivate binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  Qt3DRender/6.12.0/Qt3DRender/private/qstenciloperation_p.h, Qt 6.12.0.
#  Changes made here are lost.
#
#  Qt means Qt3DRender::QStencilOperationPrivate to be private: it declares
#  the class in a header it calls private. cutienator does not care. Qt hands
#  objects of the class out all the same, and a class we are handed is a
#  class we have.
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

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class QStencilOperationPrivate(Qt3DRender.QRenderStatePrivate):
  """
  The cute side of Qt's Qt3DRender::QStencilOperationPrivate: a plain Python
  object standing in front of one C++ Qt3DRender::QStencilOperationPrivate.

  It is built on the cute 'Qt3DRender::QRenderStatePrivate', as Qt's
  Qt3DRender::QStencilOperationPrivate is built on Qt's
  Qt3DRender::QRenderStatePrivate, and has everything that class has.

  What exists
  -----------

  Every function of Qt's Qt3DRender::QStencilOperationPrivate that has a
  ritual and that Python can call so far, 1 name in all: 'fillData'. It can
  be made from Python, in 1 way; see '__init__'. The data members of Qt's
  Qt3DRender::QStencilOperationPrivate that Python can read are attributes, 2
  in all: 'm_front', 'm_back'; see the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'Qt3DRender::QStencilOperationPrivate::~QStencilOperationPrivate()':
    the destructor: Python never removes a C++
    Qt3DRender::QStencilOperationPrivate.

  What to expect
  --------------

  - The C++ Qt3DRender::QStencilOperationPrivate is created at the first use,
    not by 'Qt3DRender::QStencilOperationPrivate(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++ Qt3DRender::QStencilOperationPrivate.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'Qt3DRender::QStencilOperationPrivate'

  #  A C++ Qt3DRender::QStencilOperationPrivate Python makes is of a Cute++
  #  class, in which Python can take functions over. This ritual hands one
  #  over; see 'CuteMixin._takeOver'.
  __take_ritual__ = 'ritual_take_Qt3DRender_QStencilOperationPrivate'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's Qt3DRender::QStencilOperationPrivate, each read
  #  and written by rituals of its own. A member that is a value of a class
  #  is read in place: what reading it gives stands for the member itself, so
  #  a change made through it changes this object, as in C++. One that cannot
  #  be changed has no function writing it, and writing it is refused.
  m_front = Field()
  m_back = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_front.GET
  def _getM_front(self) -> Optional[Qt3DRender.QStencilOperationArguments]:
    """
    Reads Qt's data member 'Qt3DRender::QStencilOperationArguments *
    Qt3DRender::QStencilOperationPrivate::m_front'.
    """
    #  reads the data member QStencilOperationArguments *
    #      Qt3DRender::QStencilOperationPrivate::m_front
    address = self.uglySide.call(
        'ritual_get_10Qt3DRender24QStencilOperationPrivate7m_front',
    )
    return Qt3DRender.QStencilOperationArguments._cuteAt(address)

  @m_back.GET
  def _getM_back(self) -> Optional[Qt3DRender.QStencilOperationArguments]:
    """
    Reads Qt's data member 'Qt3DRender::QStencilOperationArguments *
    Qt3DRender::QStencilOperationPrivate::m_back'.
    """
    #  reads the data member QStencilOperationArguments *
    #      Qt3DRender::QStencilOperationPrivate::m_back
    address = self.uglySide.call(
        'ritual_get_10Qt3DRender24QStencilOperationPrivate6m_back',
    )
    return Qt3DRender.QStencilOperationArguments._cuteAt(address)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_front.SET
  def _setM_front(
      self,
      value: Qt3DRender.QStencilOperationArguments,
  ) -> None:
    """
    Writes Qt's data member 'Qt3DRender::QStencilOperationArguments *
    Qt3DRender::QStencilOperationPrivate::m_front'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (Qt3DRender.QStencilOperationArguments, NoneType)):
      raise TypeException(
          'm_front', value, Qt3DRender.QStencilOperationArguments, NoneType)
    #  writes the data member QStencilOperationArguments *
    #      Qt3DRender::QStencilOperationPrivate::m_front
    self.uglySide.call(
        'ritual_set_10Qt3DRender24QStencilOperationPrivate7m_front',
        self._addressOf(value),
    )

  @m_back.SET
  def _setM_back(self, value: Qt3DRender.QStencilOperationArguments) -> None:
    """
    Writes Qt's data member 'Qt3DRender::QStencilOperationArguments *
    Qt3DRender::QStencilOperationPrivate::m_back'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (Qt3DRender.QStencilOperationArguments, NoneType)):
      raise TypeException(
          'm_back', value, Qt3DRender.QStencilOperationArguments, NoneType)
    #  writes the data member QStencilOperationArguments *
    #      Qt3DRender::QStencilOperationPrivate::m_back
    self.uglySide.call(
        'ritual_set_10Qt3DRender24QStencilOperationPrivate6m_back',
        self._addressOf(value),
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
    'Qt3DRender::QStencilOperationPrivate::QStencilOperationPrivate()', which
    is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3drender-qstenciloperationprivate.html
    """
    #  Qt3DRender::QStencilOperationPrivate::QStencilOperationPrivate()
    self._noteCreation(QStencilOperationPrivate, lambda: Rituals.callFrom(
        'Qt3DRender', 'ritual_ZN10Qt3DRender24QStencilOperationPrivateC1Ev',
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

  @overload(WAIT['Qt3DRender.QStencilOperationData'])
  def fillData(self, data: Qt3DRender.QStencilOperationData) -> None:
    """
    Calls Qt's 'void
    Qt3DRender::QStencilOperationPrivate::fillData(QStencilOperationData
    &data) const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3drender-qstenciloperationprivate.html#fillData

    Parameters
    ----------

    data : Qt3DRender.QStencilOperationData
      Passed on as the address of its C++ object, which Qt reads and may
      change: the change is seen in the object.
    """
    #  void Qt3DRender::QStencilOperationPrivate::fillData(
    #      QStencilOperationData &data) const
    self.uglySide.call(
        'ritual_ZNK10Qt3DRender24QStencilOperationPrivate8fillDataERNS_21QS'
        'tencilOperationDataE',
        self._addressOf(data),
    )
