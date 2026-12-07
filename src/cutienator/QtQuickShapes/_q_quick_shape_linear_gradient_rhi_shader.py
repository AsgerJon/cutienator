"""
QQuickShapeLinearGradientRhiShader binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtQuickShapes/6.12.0/QtQuickShapes/private/qquickshapegenericrenderer_p.h,
#  Qt 6.12.0. Changes made here are lost.
#
#  Qt means QQuickShapeLinearGradientRhiShader to be private: it declares the
#  class in a header it calls private. cutienator does not care. Qt hands
#  objects of the class out all the same, and a class we are handed is a
#  class we have.
from __future__ import annotations

import ctypes
from typing import TYPE_CHECKING

from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.waitaminute import TypeException

from ..cute import CuteMixin, MetaCute, WAIT
from ..occult import Rituals
from ..QtQuick import QSGMaterialShader

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Optional

  from ..QtQuick import QSGMaterial
else:
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  QSGMaterial = WAIT['QSGMaterial']

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class QQuickShapeLinearGradientRhiShader(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's QQuickShapeLinearGradientRhiShader: a plain Python
  object standing in front of one C++ QQuickShapeLinearGradientRhiShader.

  What exists
  -----------

  Every function of Qt's QQuickShapeLinearGradientRhiShader that has a ritual
  and that Python can call so far, 2 names in all: 'updateUniformData',
  'updateSampledImage'. It can be made from Python, in 1 way; see '__init__'.
  The data members of Qt's QQuickShapeLinearGradientRhiShader that Python can
  read are attributes, 3 in all: 'm_fillTransform', 'm_gradA', 'm_gradB'; see
  the section 'NAMESPACE'.

  What to expect
  --------------

  - The C++ QQuickShapeLinearGradientRhiShader is created at the first use,
    not by 'QQuickShapeLinearGradientRhiShader(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++ QQuickShapeLinearGradientRhiShader.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QQuickShapeLinearGradientRhiShader'

  #  What C++ makes a QQuickShapeLinearGradientRhiShader of, unasked, where a
  #  QQuickShapeLinearGradientRhiShader is taken: the one argument of each
  #  constructor Qt does not declare 'explicit'. A call given one of these
  #  where a QQuickShapeLinearGradientRhiShader is taken makes one of it; see
  #  'CuteSpace'.
  __implicit_from__ = ('int',)

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QQuickShapeLinearGradientRhiShader, each read
  #  and written by rituals of its own. A member that is a value of a class
  #  is read in place: what reading it gives stands for the member itself, so
  #  a change made through it changes this object, as in C++. One that cannot
  #  be changed has no function writing it, and writing it is refused.
  m_fillTransform = Field()
  m_gradA = Field()
  m_gradB = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_fillTransform.GET
  def _getM_fillTransform(self) -> QSGTransform:
    """
    Reads Qt's data member 'QSGTransform
    QQuickShapeLinearGradientRhiShader::m_fillTransform' in place: what it
    gives stands for the member itself, and a change made through it changes
    this QQuickShapeLinearGradientRhiShader. It keeps this object alive while
    it is held.
    """
    #  reads the data member QSGTransform
    #      QQuickShapeLinearGradientRhiShader::m_fillTransform
    address = self.uglySide.call(
        'ritual_get_34QQuickShapeLinearGradientRhiShader15m_fillTransform',
    )
    from ..QtQuick import QSGTransform
    return QSGTransform._cuteInside(address, self)

  @m_gradA.GET
  def _getM_gradA(self) -> QVector2D:
    """
    Reads Qt's data member 'QVector2D
    QQuickShapeLinearGradientRhiShader::m_gradA' in place: what it gives
    stands for the member itself, and a change made through it changes this
    QQuickShapeLinearGradientRhiShader. It keeps this object alive while it
    is held.
    """
    #  reads the data member QVector2D
    #      QQuickShapeLinearGradientRhiShader::m_gradA
    address = self.uglySide.call(
        'ritual_get_34QQuickShapeLinearGradientRhiShader7m_gradA',
    )
    from ..QtGui import QVector2D
    return QVector2D._cuteInside(address, self)

  @m_gradB.GET
  def _getM_gradB(self) -> QVector2D:
    """
    Reads Qt's data member 'QVector2D
    QQuickShapeLinearGradientRhiShader::m_gradB' in place: what it gives
    stands for the member itself, and a change made through it changes this
    QQuickShapeLinearGradientRhiShader. It keeps this object alive while it
    is held.
    """
    #  reads the data member QVector2D
    #      QQuickShapeLinearGradientRhiShader::m_gradB
    address = self.uglySide.call(
        'ritual_get_34QQuickShapeLinearGradientRhiShader7m_gradB',
    )
    from ..QtGui import QVector2D
    return QVector2D._cuteInside(address, self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @m_fillTransform.SET
  def _setM_fillTransform(self, value: QSGTransform) -> None:
    """
    Writes Qt's data member 'QSGTransform
    QQuickShapeLinearGradientRhiShader::m_fillTransform'. Anything but what
    the member holds is refused with 'TypeException'.
    """
    from ..QtQuick import QSGTransform
    if not isinstance(value, QSGTransform):
      raise TypeException('m_fillTransform', value, QSGTransform)
    #  writes the data member QSGTransform
    #      QQuickShapeLinearGradientRhiShader::m_fillTransform
    self.uglySide.call(
        'ritual_set_34QQuickShapeLinearGradientRhiShader15m_fillTransform',
        self._valueOf(value),
    )

  @m_gradA.SET
  def _setM_gradA(self, value: QVector2D) -> None:
    """
    Writes Qt's data member 'QVector2D
    QQuickShapeLinearGradientRhiShader::m_gradA'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    from ..QtGui import QVector2D
    if not isinstance(value, QVector2D):
      raise TypeException('m_gradA', value, QVector2D)
    #  writes the data member QVector2D
    #      QQuickShapeLinearGradientRhiShader::m_gradA
    self.uglySide.call(
        'ritual_set_34QQuickShapeLinearGradientRhiShader7m_gradA',
        self._valueOf(value),
    )

  @m_gradB.SET
  def _setM_gradB(self, value: QVector2D) -> None:
    """
    Writes Qt's data member 'QVector2D
    QQuickShapeLinearGradientRhiShader::m_gradB'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    from ..QtGui import QVector2D
    if not isinstance(value, QVector2D):
      raise TypeException('m_gradB', value, QVector2D)
    #  writes the data member QVector2D
    #      QQuickShapeLinearGradientRhiShader::m_gradB
    self.uglySide.call(
        'ritual_set_34QQuickShapeLinearGradientRhiShader7m_gradB',
        self._valueOf(value),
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

  @overload(int)
  def __init__(self, viewCount: int) -> None:
    """
    Notes what was given, for Qt's
    'QQuickShapeLinearGradientRhiShader::QQuickShapeLinearGradientRhiShader(
    int viewCount)', which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickshapelineargradientrhishader.html

    Parameters
    ----------

    viewCount : int
      Passed on as it is.
    """
    #  QQuickShapeLinearGradientRhiShader::
    #      QQuickShapeLinearGradientRhiShader(int viewCount)
    self._noteCreation(
        QQuickShapeLinearGradientRhiShader, lambda: Rituals.callFrom(
            'QtQuickShapes',
            'ritual_ZN34QQuickShapeLinearGradientRhiShaderC1Ei',
            viewCount,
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

  @overload(QSGMaterialShader.RenderState, QSGMaterial, QSGMaterial)
  @overload(QSGMaterialShader.RenderState, QSGMaterial, NoneType)
  @overload(QSGMaterialShader.RenderState, NoneType, QSGMaterial)
  @overload(QSGMaterialShader.RenderState, NoneType, NoneType)
  def updateUniformData(
      self,
      state: QSGMaterialShader.RenderState,
      newMaterial: Optional[QSGMaterial],
      oldMaterial: Optional[QSGMaterial],
  ) -> bool:
    """
    Calls Qt's 'bool
    QQuickShapeLinearGradientRhiShader::updateUniformData(RenderState &state,
    QSGMaterial *newMaterial, QSGMaterial *oldMaterial)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickshapelineargradientrhishader.html

    Parameters
    ----------

    state : QSGMaterialShader.RenderState
      Passed on as the address of its C++ object, which Qt reads and may
      change: the change is seen in the object.

    newMaterial : Optional[QSGMaterial]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    oldMaterial : Optional[QSGMaterial]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  bool QQuickShapeLinearGradientRhiShader::updateUniformData(RenderState
    #      &state, QSGMaterial *newMaterial, QSGMaterial *oldMaterial)
    ritual = (
        'ritual_ZN34QQuickShapeLinearGradientRhiShader17updateUniformDataER'
        'N17QSGMaterialShader11RenderStateEP11QSGMaterialS4_')
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZN34QQuickShapeLinearGradientRhiShader17updateUniform'
          'DataERN17QSGMaterialShader11RenderStateEP11QSGMaterialS4_')
    return self.uglySide.call(
        ritual,
        self._addressOf(state), self._addressOf(newMaterial),
        self._addressOf(oldMaterial),
    )

  @overload(
      QSGMaterialShader.RenderState, int, object, QSGMaterial, QSGMaterial,
  )
  @overload(
      QSGMaterialShader.RenderState, int, object, QSGMaterial, NoneType,
  )
  @overload(
      QSGMaterialShader.RenderState, int, object, NoneType, QSGMaterial,
  )
  @overload(QSGMaterialShader.RenderState, int, object, NoneType, NoneType)
  def updateSampledImage(
      self,
      state: QSGMaterialShader.RenderState,
      binding: int,
      texture: object,
      newMaterial: Optional[QSGMaterial],
      oldMaterial: Optional[QSGMaterial],
  ) -> None:
    """
    Calls Qt's 'void
    QQuickShapeLinearGradientRhiShader::updateSampledImage(RenderState
    &state, int binding, QSGTexture **texture, QSGMaterial *newMaterial,
    QSGMaterial *oldMaterial)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qquickshapelineargradientrhishader.html

    Parameters
    ----------

    state : QSGMaterialShader.RenderState
      Passed on as the address of its C++ object, which Qt reads and may
      change: the change is seen in the object.

    binding : int
      Passed on as it is.

    texture : object
      Memory Qt writes: a writable object with the buffer protocol, as a
      bytearray, a writable memoryview or an array.array, as large as Qt
      needs: Python cannot know how much Qt writes there. Qt is handed where
      it begins. An int is taken as an address and passed on as it is, and
      None as no address.

    newMaterial : Optional[QSGMaterial]
      Passed on as the address of its C++ object. None is passed on as no
      object.

    oldMaterial : Optional[QSGMaterial]
      Passed on as the address of its C++ object. None is passed on as no
      object.
    """
    #  void
    #      QQuickShapeLinearGradientRhiShader::updateSampledImage(RenderState
    #      &state, int binding, QSGTexture **texture, QSGMaterial
    #      *newMaterial, QSGMaterial *oldMaterial)
    texture = self._memoryOf(texture, ctypes.c_void_p, True)
    ritual = (
        'ritual_ZN34QQuickShapeLinearGradientRhiShader18updateSampledImageE'
        'RN17QSGMaterialShader11RenderStateEiPP10QSGTextureP11QSGMaterialS7'
        '_')
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZN34QQuickShapeLinearGradientRhiShader18updateSampled'
          'ImageERN17QSGMaterialShader11RenderStateEiPP10QSGTextureP11QSGMa'
          'terialS7_')
    self.uglySide.call(
        ritual,
        self._addressOf(state), binding, texture[0],
        self._addressOf(newMaterial), self._addressOf(oldMaterial),
    )
