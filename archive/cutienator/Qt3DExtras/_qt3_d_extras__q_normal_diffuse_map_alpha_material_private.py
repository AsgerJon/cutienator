"""
Qt3DExtras::QNormalDiffuseMapAlphaMaterialPrivate binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  Qt3DExtras/6.12.0/Qt3DExtras/private/qnormaldiffusemapalphamaterial_p.h,
#  Qt 6.12.0. Changes made here are lost.
#
#  Qt means Qt3DExtras::QNormalDiffuseMapAlphaMaterialPrivate to be private:
#  it declares the class in a header it calls private. cutienator does not
#  care. Qt hands objects of the class out all the same, and a class we are
#  handed is a class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.waitaminute import TypeException

from ..cute import WAIT
from ..occult import Rituals
from . import Qt3DExtras

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Optional

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class QNormalDiffuseMapAlphaMaterialPrivate(Qt3DExtras.QNormalDiffuseMapMaterialPrivate):
  """
  The cute side of Qt's Qt3DExtras::QNormalDiffuseMapAlphaMaterialPrivate: a
  plain Python object standing in front of one C++
  Qt3DExtras::QNormalDiffuseMapAlphaMaterialPrivate.

  It is built on the cute 'Qt3DExtras::QNormalDiffuseMapMaterialPrivate', as
  Qt's Qt3DExtras::QNormalDiffuseMapAlphaMaterialPrivate is built on Qt's
  Qt3DExtras::QNormalDiffuseMapMaterialPrivate, and has everything that class
  has.

  What exists
  -----------

  Every function of Qt's Qt3DExtras::QNormalDiffuseMapAlphaMaterialPrivate
  that has a ritual and that Python can call so far, 2 names in all: 'init',
  'q_func'. It can be made from Python, in 1 way; see '__init__'. The data
  members of Qt's Qt3DExtras::QNormalDiffuseMapAlphaMaterialPrivate that
  Python can read are attributes, 2 in all: 'm_alphaCoverage', 'm_depthTest';
  see the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'const QNormalDiffuseMapAlphaMaterial
    *Qt3DExtras::QNormalDiffuseMapAlphaMaterialPrivate::q_func() const':
    takes in Python what 'QNormalDiffuseMapAlphaMaterial
    *Qt3DExtras::QNormalDiffuseMapAlphaMaterialPrivate::q_func()' takes.

  What to expect
  --------------

  - The C++ Qt3DExtras::QNormalDiffuseMapAlphaMaterialPrivate is created at
    the first use, not by
    'Qt3DExtras::QNormalDiffuseMapAlphaMaterialPrivate(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++
    Qt3DExtras::QNormalDiffuseMapAlphaMaterialPrivate.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'Qt3DExtras::QNormalDiffuseMapAlphaMaterialPrivate'

  #  A C++ Qt3DExtras::QNormalDiffuseMapAlphaMaterialPrivate Python makes is
  #  of a Cute++ class, in which Python can take functions over. This ritual
  #  hands one over; see 'CuteMixin._takeOver'.
  __take_ritual__ = 'ritual_take_Qt3DExtras_QNormalDiffuseMapAlphaMaterialPrivate'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's
  #  Qt3DExtras::QNormalDiffuseMapAlphaMaterialPrivate, each read and written
  #  by rituals of its own. A member that is a value of a class is read in
  #  place: what reading it gives stands for the member itself, so a change
  #  made through it changes this object, as in C++. One that cannot be
  #  changed has no function writing it, and writing it is refused.
  m_alphaCoverage = Field()
  m_depthTest = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_alphaCoverage.GET
  def _getM_alphaCoverage(self) -> Optional[Qt3DRender.QAlphaCoverage]:
    """
    Reads Qt's data member 'Qt3DRender::QAlphaCoverage *
    Qt3DExtras::QNormalDiffuseMapAlphaMaterialPrivate::m_alphaCoverage'.
    """
    #  reads the data member Qt3DRender::QAlphaCoverage *
    #      Qt3DExtras::QNormalDiffuseMapAlphaMaterialPrivate::m_alphaCoverage
    address = self.uglySide.call(
        'ritual_get_10Qt3DExtras37QNormalDiffuseMapAlphaMaterialPrivate15m_'
        'alphaCoverage',
    )
    return Qt3DRender.QAlphaCoverage._cuteAt(address)

  @m_depthTest.GET
  def _getM_depthTest(self) -> Optional[Qt3DRender.QDepthTest]:
    """
    Reads Qt's data member 'Qt3DRender::QDepthTest *
    Qt3DExtras::QNormalDiffuseMapAlphaMaterialPrivate::m_depthTest'.
    """
    #  reads the data member Qt3DRender::QDepthTest *
    #      Qt3DExtras::QNormalDiffuseMapAlphaMaterialPrivate::m_depthTest
    address = self.uglySide.call(
        'ritual_get_10Qt3DExtras37QNormalDiffuseMapAlphaMaterialPrivate11m_'
        'depthTest',
    )
    return Qt3DRender.QDepthTest._cuteAt(address)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_alphaCoverage.SET
  def _setM_alphaCoverage(self, value: Qt3DRender.QAlphaCoverage) -> None:
    """
    Writes Qt's data member 'Qt3DRender::QAlphaCoverage *
    Qt3DExtras::QNormalDiffuseMapAlphaMaterialPrivate::m_alphaCoverage'.
    Anything but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (Qt3DRender.QAlphaCoverage, NoneType)):
      raise TypeException(
          'm_alphaCoverage', value, Qt3DRender.QAlphaCoverage, NoneType)
    #  writes the data member Qt3DRender::QAlphaCoverage *
    #      Qt3DExtras::QNormalDiffuseMapAlphaMaterialPrivate::m_alphaCoverage
    self.uglySide.call(
        'ritual_set_10Qt3DExtras37QNormalDiffuseMapAlphaMaterialPrivate15m_'
        'alphaCoverage',
        self._addressOf(value),
    )

  @m_depthTest.SET
  def _setM_depthTest(self, value: Qt3DRender.QDepthTest) -> None:
    """
    Writes Qt's data member 'Qt3DRender::QDepthTest *
    Qt3DExtras::QNormalDiffuseMapAlphaMaterialPrivate::m_depthTest'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (Qt3DRender.QDepthTest, NoneType)):
      raise TypeException(
          'm_depthTest', value, Qt3DRender.QDepthTest, NoneType)
    #  writes the data member Qt3DRender::QDepthTest *
    #      Qt3DExtras::QNormalDiffuseMapAlphaMaterialPrivate::m_depthTest
    self.uglySide.call(
        'ritual_set_10Qt3DExtras37QNormalDiffuseMapAlphaMaterialPrivate11m_'
        'depthTest',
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
    'Qt3DExtras::QNormalDiffuseMapAlphaMaterialPrivate::
    QNormalDiffuseMapAlphaMaterialPrivate()', which is called at the first
    use.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3dextras-qnormaldiffusemapalphamaterialprivate.html
    """
    #  Qt3DExtras::QNormalDiffuseMapAlphaMaterialPrivate::
    #      QNormalDiffuseMapAlphaMaterialPrivate()
    self._noteCreation(
        QNormalDiffuseMapAlphaMaterialPrivate, lambda: Rituals.callFrom(
            'Qt3DExtras',
            'ritual_ZN10Qt3DExtras37QNormalDiffuseMapAlphaMaterialPrivateC1'
            'Ev',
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

  def init(self) -> None:
    """
    Calls Qt's 'void
    Qt3DExtras::QNormalDiffuseMapAlphaMaterialPrivate::init()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3dextras-qnormaldiffusemapalphamaterialprivate.html
    """
    #  void Qt3DExtras::QNormalDiffuseMapAlphaMaterialPrivate::init()
    ritual = (
        'ritual_ZN10Qt3DExtras37QNormalDiffuseMapAlphaMaterialPrivate4initE'
        'v')
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZN10Qt3DExtras37QNormalDiffuseMapAlphaMaterialPrivate'
          '4initEv')
    self.uglySide.call(ritual)

  def q_func(self) -> Optional[Qt3DExtras.QNormalDiffuseMapAlphaMaterial]:
    """
    Calls Qt's 'QNormalDiffuseMapAlphaMaterial
    *Qt3DExtras::QNormalDiffuseMapAlphaMaterialPrivate::q_func()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3dextras-qnormaldiffusemapalphamaterialprivate.html

    Returns
    -------

    Optional[Qt3DExtras.QNormalDiffuseMapAlphaMaterial]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QNormalDiffuseMapAlphaMaterial
    #      *Qt3DExtras::QNormalDiffuseMapAlphaMaterialPrivate::q_func()
    address = self.uglySide.call(
        'ritual_ZN10Qt3DExtras37QNormalDiffuseMapAlphaMaterialPrivate6q_fun'
        'cEv',
    )
    return Qt3DExtras.QNormalDiffuseMapAlphaMaterial._cuteAt(address)
