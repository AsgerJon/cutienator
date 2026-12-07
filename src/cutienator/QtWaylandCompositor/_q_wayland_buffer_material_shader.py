"""
QWaylandBufferMaterialShader binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtWaylandCompositor/6.12.0/QtWaylandCompositor/private/qwaylandquickitem_p.h,
#  Qt 6.12.0. Changes made here are lost.
#
#  Qt means QWaylandBufferMaterialShader to be private: it declares the class
#  in a header it calls private. cutienator does not care. Qt hands objects
#  of the class out all the same, and a class we are handed is a class we
#  have.
from __future__ import annotations

import ctypes
from typing import TYPE_CHECKING

from worktoy.dispatch import overload

from ..cute import CuteMixin, MetaCute, WAIT
from ..QtQuick import QSGMaterialShader

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Never, Optional

  from ..QtQuick import QSGMaterial
else:
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  QSGMaterial = WAIT['QSGMaterial']

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class QWaylandBufferMaterialShader(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's QWaylandBufferMaterialShader: a plain Python object
  standing in front of one C++ QWaylandBufferMaterialShader.

  What exists
  -----------

  Every function of Qt's QWaylandBufferMaterialShader that has a ritual and
  that Python can call so far, 3 names in all: 'updateUniformData',
  'updateSampledImage', 'setupExternalOESShader'. None can be made from
  Python: one comes out of a function of another class that gives one back.

  What has no ritual
  ------------------

  1 of the 4 functions Qt declares: 1 Qt's library has no name for it, and
  its code in Qt's source does not compile apart from its file.

  What to expect
  --------------

  - The C++ QWaylandBufferMaterialShader is created at the first use, not by
    'QWaylandBufferMaterialShader(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++ QWaylandBufferMaterialShader.
  - Each name of Qt's QWaylandBufferMaterialShader that has no cute function
    yet, '__init__', holds a function that raises 'NotImplementedError', and
    its docstring says why.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QWaylandBufferMaterialShader'

  #  A C++ QWaylandBufferMaterialShader Python makes is of a Cute++ class, in
  #  which Python can take functions over. This ritual hands one over; see
  #  'CuteMixin._takeOver'.
  __take_ritual__ = 'ritual_take_QWaylandBufferMaterialShader'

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

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @staticmethod
  def __init__(*__, **_) -> Never:
    """
    Qt's 'QWaylandBufferMaterialShader::QWaylandBufferMaterialShader(
    QWaylandBufferRef::BufferFormatEgl format)': Qt's library has no name for
    it, and its code in Qt's source does not compile apart from its file: use
    of undeclared identifier 'bufferTypes'.
    """
    raise NotImplementedError(
        "'QWaylandBufferMaterialShader.__init__' has no cute function yet. "
        "Qt's "
        "'QWaylandBufferMaterialShader::QWaylandBufferMaterialShader(QWaylan"
        "dBufferRef::BufferFormatEgl format)': Qt's library has no name for "
        "it, and its code in Qt's source does not compile apart from its "
        "file: use of undeclared identifier 'bufferTypes'.")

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
    QWaylandBufferMaterialShader::updateUniformData(RenderState &state,
    QSGMaterial *newMaterial, QSGMaterial *oldMaterial)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qwaylandbuffermaterialshader.html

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
    #  bool QWaylandBufferMaterialShader::updateUniformData(RenderState
    #      &state, QSGMaterial *newMaterial, QSGMaterial *oldMaterial)
    ritual = (
        'ritual_ZN28QWaylandBufferMaterialShader17updateUniformDataERN17QSG'
        'MaterialShader11RenderStateEP11QSGMaterialS4_')
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZN28QWaylandBufferMaterialShader17updateUniformDataER'
          'N17QSGMaterialShader11RenderStateEP11QSGMaterialS4_')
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
    QWaylandBufferMaterialShader::updateSampledImage(RenderState &state, int
    binding, QSGTexture **texture, QSGMaterial *newMaterial, QSGMaterial
    *oldMaterial)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qwaylandbuffermaterialshader.html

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
    #  void QWaylandBufferMaterialShader::updateSampledImage(RenderState
    #      &state, int binding, QSGTexture **texture, QSGMaterial
    #      *newMaterial, QSGMaterial *oldMaterial)
    texture = self._memoryOf(texture, ctypes.c_void_p, True)
    ritual = (
        'ritual_ZN28QWaylandBufferMaterialShader18updateSampledImageERN17QS'
        'GMaterialShader11RenderStateEiPP10QSGTextureP11QSGMaterialS7_')
    if self.uglySide.isOurs():
      ritual = (
          'ritual_own_ZN28QWaylandBufferMaterialShader18updateSampledImageE'
          'RN17QSGMaterialShader11RenderStateEiPP10QSGTextureP11QSGMaterial'
          'S7_')
    self.uglySide.call(
        ritual,
        self._addressOf(state), binding, texture[0],
        self._addressOf(newMaterial), self._addressOf(oldMaterial),
    )

  @overload(str)
  def setupExternalOESShader(self, shaderFilename: str) -> None:
    """
    Calls Qt's 'void
    QWaylandBufferMaterialShader::setupExternalOESShader(const QString
    &shaderFilename)'.

    Qt's own words:
    https://doc.qt.io/qt-6/qwaylandbuffermaterialshader.html

    Parameters
    ----------

    shaderFilename : str
      Passed on as it is: a QString is made of it for the call.
    """
    #  void QWaylandBufferMaterialShader::setupExternalOESShader(const
    #      QString &shaderFilename)
    self.uglySide.call(
        'ritual_ZN28QWaylandBufferMaterialShader22setupExternalOESShaderERK'
        '7QString',
        shaderFilename,
    )
