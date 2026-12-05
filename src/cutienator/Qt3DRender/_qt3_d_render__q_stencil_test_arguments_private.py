"""
Qt3DRender::QStencilTestArgumentsPrivate binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  Qt3DRender/6.12.0/Qt3DRender/private/qstenciltestarguments_p.h, Qt 6.12.0.
#  Changes made here are lost.
#
#  Qt means Qt3DRender::QStencilTestArgumentsPrivate to be private: it
#  declares the class in a header it calls private. cutienator does not care.
#  Qt hands objects of the class out all the same, and a class we are handed
#  is a class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.waitaminute import TypeException

from ..cute import WAIT
from ..occult import Rituals
from ..QtCore import QObjectPrivate
from . import Qt3DRender

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Optional


class QStencilTestArgumentsPrivate(QObjectPrivate):
  """
  The cute side of Qt's Qt3DRender::QStencilTestArgumentsPrivate: a plain
  Python object standing in front of one C++
  Qt3DRender::QStencilTestArgumentsPrivate.

  It is built on the cute 'QObjectPrivate', as Qt's
  Qt3DRender::QStencilTestArgumentsPrivate is built on Qt's QObjectPrivate,
  and has everything that class has.

  What exists
  -----------

  Every function of Qt's Qt3DRender::QStencilTestArgumentsPrivate that has a
  ritual and that Python can call so far, 1 name in all: 'q_func'. It can be
  made from Python, in 1 way; see '__init__'. The data members of Qt's
  Qt3DRender::QStencilTestArgumentsPrivate that Python can read are
  attributes, 4 in all: 'm_face', 'm_comparisonMask', 'm_referenceValue',
  'm_stencilFunction'; see the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'const QStencilTestArguments
    *Qt3DRender::QStencilTestArgumentsPrivate::q_func() const': takes in
    Python what 'QStencilTestArguments
    *Qt3DRender::QStencilTestArgumentsPrivate::q_func()' takes.

  What to expect
  --------------

  - The C++ Qt3DRender::QStencilTestArgumentsPrivate is created at the first
    use, not by 'Qt3DRender::QStencilTestArgumentsPrivate(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++ Qt3DRender::QStencilTestArgumentsPrivate.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'Qt3DRender::QStencilTestArgumentsPrivate'

  #  What C++ makes a Qt3DRender::QStencilTestArgumentsPrivate of, unasked,
  #  where a Qt3DRender::QStencilTestArgumentsPrivate is taken: the one
  #  argument of each constructor Qt does not declare 'explicit'. A call
  #  given one of these where a Qt3DRender::QStencilTestArgumentsPrivate is
  #  taken makes one of it; see 'CuteSpace'.
  __implicit_from__ = ('Qt3DRender.QStencilTestArguments.StencilFaceMode',)

  #  A C++ Qt3DRender::QStencilTestArgumentsPrivate Python makes is of a
  #  Cute++ class, in which Python can take functions over. This ritual hands
  #  one over; see 'CuteMixin._takeOver'.
  __take_ritual__ = 'ritual_take_Qt3DRender_QStencilTestArgumentsPrivate'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's Qt3DRender::QStencilTestArgumentsPrivate, each
  #  read and written by rituals of its own. A member that is a value of a
  #  class is read in place: what reading it gives stands for the member
  #  itself, so a change made through it changes this object, as in C++. One
  #  that cannot be changed has no function writing it, and writing it is
  #  refused.
  m_face = Field()
  m_comparisonMask = Field()
  m_referenceValue = Field()
  m_stencilFunction = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_face.GET
  def _getM_face(self) -> Qt3DRender.QStencilTestArguments.StencilFaceMode:
    """
    Reads Qt's data member
    'Qt3DRender::QStencilTestArguments::StencilFaceMode
    Qt3DRender::QStencilTestArgumentsPrivate::m_face'.
    """
    #  reads the data member QStencilTestArguments::StencilFaceMode
    #      Qt3DRender::QStencilTestArgumentsPrivate::m_face
    return Qt3DRender.QStencilTestArguments.StencilFaceMode(
        self.uglySide.call(
            'ritual_get_10Qt3DRender28QStencilTestArgumentsPrivate6m_face',
        ))

  @m_comparisonMask.GET
  def _getM_comparisonMask(self) -> int:
    """
    Reads Qt's data member 'uint
    Qt3DRender::QStencilTestArgumentsPrivate::m_comparisonMask'.
    """
    #  reads the data member uint
    #      Qt3DRender::QStencilTestArgumentsPrivate::m_comparisonMask
    return self.uglySide.call(
        'ritual_get_10Qt3DRender28QStencilTestArgumentsPrivate16m_compariso'
        'nMask',
    )

  @m_referenceValue.GET
  def _getM_referenceValue(self) -> int:
    """
    Reads Qt's data member 'int
    Qt3DRender::QStencilTestArgumentsPrivate::m_referenceValue'.
    """
    #  reads the data member int
    #      Qt3DRender::QStencilTestArgumentsPrivate::m_referenceValue
    return self.uglySide.call(
        'ritual_get_10Qt3DRender28QStencilTestArgumentsPrivate16m_reference'
        'Value',
    )

  @m_stencilFunction.GET
  def _getM_stencilFunction(
      self,
  ) -> Qt3DRender.QStencilTestArguments.StencilFunction:
    """
    Reads Qt's data member
    'Qt3DRender::QStencilTestArguments::StencilFunction
    Qt3DRender::QStencilTestArgumentsPrivate::m_stencilFunction'.
    """
    #  reads the data member QStencilTestArguments::StencilFunction
    #      Qt3DRender::QStencilTestArgumentsPrivate::m_stencilFunction
    return Qt3DRender.QStencilTestArguments.StencilFunction(
        self.uglySide.call(
            'ritual_get_10Qt3DRender28QStencilTestArgumentsPrivate17m_stenc'
            'ilFunction',
        ))

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_face.SET
  def _setM_face(
      self,
      value: Qt3DRender.QStencilTestArguments.StencilFaceMode,
  ) -> None:
    """
    Writes Qt's data member
    'Qt3DRender::QStencilTestArguments::StencilFaceMode
    Qt3DRender::QStencilTestArgumentsPrivate::m_face'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, Qt3DRender.QStencilTestArguments.StencilFaceMode):
      raise TypeException(
          'm_face', value, Qt3DRender.QStencilTestArguments.StencilFaceMode)
    #  writes the data member QStencilTestArguments::StencilFaceMode
    #      Qt3DRender::QStencilTestArgumentsPrivate::m_face
    self.uglySide.call(
        'ritual_set_10Qt3DRender28QStencilTestArgumentsPrivate6m_face',
        value.value,
    )

  @m_comparisonMask.SET
  def _setM_comparisonMask(self, value: int) -> None:
    """
    Writes Qt's data member 'uint
    Qt3DRender::QStencilTestArgumentsPrivate::m_comparisonMask'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('m_comparisonMask', value, int)
    #  writes the data member uint
    #      Qt3DRender::QStencilTestArgumentsPrivate::m_comparisonMask
    self.uglySide.call(
        'ritual_set_10Qt3DRender28QStencilTestArgumentsPrivate16m_compariso'
        'nMask',
        value,
    )

  @m_referenceValue.SET
  def _setM_referenceValue(self, value: int) -> None:
    """
    Writes Qt's data member 'int
    Qt3DRender::QStencilTestArgumentsPrivate::m_referenceValue'. Anything but
    what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('m_referenceValue', value, int)
    #  writes the data member int
    #      Qt3DRender::QStencilTestArgumentsPrivate::m_referenceValue
    self.uglySide.call(
        'ritual_set_10Qt3DRender28QStencilTestArgumentsPrivate16m_reference'
        'Value',
        value,
    )

  @m_stencilFunction.SET
  def _setM_stencilFunction(
      self,
      value: Qt3DRender.QStencilTestArguments.StencilFunction,
  ) -> None:
    """
    Writes Qt's data member
    'Qt3DRender::QStencilTestArguments::StencilFunction
    Qt3DRender::QStencilTestArgumentsPrivate::m_stencilFunction'. Anything
    but what the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, Qt3DRender.QStencilTestArguments.StencilFunction):
      raise TypeException(
          'm_stencilFunction', value, Qt3DRender.QStencilTestArguments.StencilFunction)
    #  writes the data member QStencilTestArguments::StencilFunction
    #      Qt3DRender::QStencilTestArgumentsPrivate::m_stencilFunction
    self.uglySide.call(
        'ritual_set_10Qt3DRender28QStencilTestArgumentsPrivate17m_stencilFu'
        'nction',
        value.value,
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

  @overload(Qt3DRender.QStencilTestArguments.StencilFaceMode)
  def __init__(
      self,
      face: Qt3DRender.QStencilTestArguments.StencilFaceMode,
  ) -> None:
    """
    Notes what was given, for Qt's
    'Qt3DRender::QStencilTestArgumentsPrivate::QStencilTestArgumentsPrivate(
    QStencilTestArguments::StencilFaceMode face)', which is called at the
    first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3drender-qstenciltestargumentsprivate.html

    Parameters
    ----------

    face : Qt3DRender.QStencilTestArguments.StencilFaceMode
      Passed on as its number.
    """
    #  Qt3DRender::QStencilTestArgumentsPrivate::
    #      QStencilTestArgumentsPrivate(QStencilTestArguments::
    #      StencilFaceMode face)
    self._noteCreation(
        QStencilTestArgumentsPrivate, lambda: Rituals.callFrom(
            'Qt3DRender',
            'ritual_ZN10Qt3DRender28QStencilTestArgumentsPrivateC1ENS_21QSt'
            'encilTestArguments15StencilFaceModeE',
            face.value,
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

  def q_func(self) -> Optional[Qt3DRender.QStencilTestArguments]:
    """
    Calls Qt's 'QStencilTestArguments
    *Qt3DRender::QStencilTestArgumentsPrivate::q_func()'.

    Qt's own words:
    https://doc.qt.io/qt-6/qt3drender-qstenciltestargumentsprivate.html

    Returns
    -------

    Optional[Qt3DRender.QStencilTestArguments]
      The cute object standing for what Qt gave back. None when Qt gave back
      no object.
    """
    #  QStencilTestArguments
    #      *Qt3DRender::QStencilTestArgumentsPrivate::q_func()
    address = self.uglySide.call(
        'ritual_ZN10Qt3DRender28QStencilTestArgumentsPrivate6q_funcEv',
    )
    return Qt3DRender.QStencilTestArguments._cuteAt(address)
