"""
Qt3DRender::QAlphaTestPrivate binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  Qt3DRender/6.12.0/Qt3DRender/private/qalphatest_p.h, Qt 6.12.0. Changes
#  made here are lost.
#
#  Qt means Qt3DRender::QAlphaTestPrivate to be private: it declares the
#  class in a header it calls private. cutienator does not care. Qt hands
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


class QAlphaTestPrivate(Qt3DRender.QRenderStatePrivate):
  """
  The cute side of Qt's Qt3DRender::QAlphaTestPrivate: a plain Python object
  standing in front of one C++ Qt3DRender::QAlphaTestPrivate.

  It is built on the cute 'Qt3DRender::QRenderStatePrivate', as Qt's
  Qt3DRender::QAlphaTestPrivate is built on Qt's
  Qt3DRender::QRenderStatePrivate, and has everything that class has.

  What exists
  -----------

  Every function of Qt's Qt3DRender::QAlphaTestPrivate that has a ritual and
  that Python can call so far, 1 name in all: 'q_func'. It can be made from
  Python, in 1 way; see '__init__'. The data members of Qt's
  Qt3DRender::QAlphaTestPrivate that Python can read are attributes, 2 in
  all: 'm_alphaFunction', 'm_referenceValue'; see the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'const QAlphaTest *Qt3DRender::QAlphaTestPrivate::q_func() const':
    takes in Python what 'QAlphaTest
    *Qt3DRender::QAlphaTestPrivate::q_func()' takes.

  What to expect
  --------------

  - The C++ Qt3DRender::QAlphaTestPrivate is created at the first use, not by
    'Qt3DRender::QAlphaTestPrivate(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++ Qt3DRender::QAlphaTestPrivate.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'Qt3DRender::QAlphaTestPrivate'

  #  A C++ Qt3DRender::QAlphaTestPrivate Python makes is of a Cute++ class,
  #  in which Python can take functions over. This ritual hands one over; see
  #  'CuteMixin._takeOver'.
  __take_ritual__ = 'ritual_take_Qt3DRender_QAlphaTestPrivate'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's Qt3DRender::QAlphaTestPrivate, each read and
  #  written by rituals of its own. A member that is a value of a class is
  #  read in place: what reading it gives stands for the member itself, so a
  #  change made through it changes this object, as in C++. One that cannot
  #  be changed has no function writing it, and writing it is refused.
  m_alphaFunction = Field()
  m_referenceValue = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_alphaFunction.GET
  def _getM_alphaFunction(self) -> Qt3DRender.QAlphaTest.AlphaFunction:
    """
    Reads Qt's data member 'Qt3DRender::QAlphaTest::AlphaFunction
    Qt3DRender::QAlphaTestPrivate::m_alphaFunction'.
    """
    #  reads the data member QAlphaTest::AlphaFunction
    #      Qt3DRender::QAlphaTestPrivate::m_alphaFunction
    return Qt3DRender.QAlphaTest.AlphaFunction(self.uglySide.call(
        'ritual_get_10Qt3DRender17QAlphaTestPrivate15m_alphaFunction',
    ))

  @m_referenceValue.GET
  def _getM_referenceValue(self) -> float:
    """
    Reads Qt's data member 'float
    Qt3DRender::QAlphaTestPrivate::m_referenceValue'.
    """
    #  reads the data member float
    #      Qt3DRender::QAlphaTestPrivate::m_referenceValue
    return self.uglySide.call(
        'ritual_get_10Qt3DRender17QAlphaTestPrivate16m_referenceValue',
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_alphaFunction.SET
  def _setM_alphaFunction(
      self,
      value: Qt3DRender.QAlphaTest.AlphaFunction,
  ) -> None:
    """
    Writes Qt's data member 'Qt3DRender::QAlphaTest::AlphaFunction
    Qt3DRender::QAlphaTestPrivate::m_alphaFunction'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, Qt3DRender.QAlphaTest.AlphaFunction):
      raise TypeException(
          'm_alphaFunction', value, Qt3DRender.QAlphaTest.AlphaFunction)
    #  writes the data member QAlphaTest::AlphaFunction
    #      Qt3DRender::QAlphaTestPrivate::m_alphaFunction
    self.uglySide.call(
        'ritual_set_10Qt3DRender17QAlphaTestPrivate15m_alphaFunction',
        value.value,
    )

  @m_referenceValue.SET
  def _setM_referenceValue(self, value: float) -> None:
    """
    Writes Qt's data member 'float
    Qt3DRender::QAlphaTestPrivate::m_referenceValue'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (int, float)):
      raise TypeException('m_referenceValue', value, int, float)
    #  writes the data member float
    #      Qt3DRender::QAlphaTestPrivate::m_referenceValue
    self.uglySide.call(
        'ritual_set_10Qt3DRender17QAlphaTestPrivate16m_referenceValue',
        value,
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
    'Qt3DRender::QAlphaTestPrivate::QAlphaTestPrivate()', which is called at
    the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3drender-qalphatestprivate.html
    """
    #  Qt3DRender::QAlphaTestPrivate::QAlphaTestPrivate()
    self._noteCreation(QAlphaTestPrivate, lambda: Rituals.callFrom(
        'Qt3DRender', 'ritual_ZN10Qt3DRender17QAlphaTestPrivateC1Ev',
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

  def q_func(self) -> Optional[Qt3DRender.QAlphaTest]:
    """
    Calls Qt's 'QAlphaTest *Qt3DRender::QAlphaTestPrivate::q_func()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3drender-qalphatestprivate.html#q_func

    Returns
    -------

    Optional[Qt3DRender.QAlphaTest]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QAlphaTest *Qt3DRender::QAlphaTestPrivate::q_func()
    address = self.uglySide.call(
        'ritual_ZN10Qt3DRender17QAlphaTestPrivate6q_funcEv',
    )
    return Qt3DRender.QAlphaTest._cuteAt(address)
