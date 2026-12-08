"""
QSSGSceneDesc::Texture binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtQuick3DAssetUtils/6.12.0/QtQuick3DAssetUtils/private/qssgscenedesc_p.h,
#  Qt 6.12.0. Changes made here are lost.
#
#  Qt means QSSGSceneDesc::Texture to be private: it declares the class in a
#  header it calls private. cutienator does not care. Qt hands objects of the
#  class out all the same, and a class we are handed is a class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.dispatch import overload

from ..cute import WAIT
from ..occult import Rituals
from . import QSSGSceneDesc
from ..QtQuick3DRuntimeRender import QSSGRenderGraphObject

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Optional

  from ..QtCore import QByteArray
else:
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  QByteArray = WAIT['QByteArray']


class Texture(QSSGSceneDesc.Node):
  """
  The cute side of Qt's QSSGSceneDesc::Texture: a plain Python object
  standing in front of one C++ QSSGSceneDesc::Texture.

  It is built on the cute 'QSSGSceneDesc::Node', as Qt's
  QSSGSceneDesc::Texture is built on Qt's QSSGSceneDesc::Node, and has
  everything that class has.

  C++ hands a QSSGSceneDesc::Texture around as a copy, so every C++
  QSSGSceneDesc::Texture behind a cute one is Python's own: it is removed, by
  the ritual named in '__delete_ritual__', when the cute object goes.

  What exists
  -----------

  No function of Qt's QSSGSceneDesc::Texture yet. It can be made from Python,
  in 2 ways; see '__init__'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QSSGSceneDesc::Texture::~Texture()': the destructor: Python removes
    its C++ QSSGSceneDesc::Texture by it, and has no other use for it.

  What to expect
  --------------

  - The C++ QSSGSceneDesc::Texture is created at the first use, not by
    'QSSGSceneDesc::Texture(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a QSSGSceneDesc::Texture back gives a copy the ritual
    made for Python, in a new cute QSSGSceneDesc::Texture.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QSSGSceneDesc::Texture'

  #  Qt's '~QSSGSceneDesc::Texture()'. Naming it makes this a value class:
  #  Python owns every C++ QSSGSceneDesc::Texture behind a cute one, and
  #  removes it by this ritual.
  __delete_ritual__ = 'ritual_ZN13QSSGSceneDesc7TextureD1Ev'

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

  def __copy__(self) -> Texture:
    """
    Gives a new QSSGSceneDesc::Texture made by Qt's copy constructor: a C++
    QSSGSceneDesc::Texture of its own, which Python owns, holding what this
    one holds.
    """
    return Texture(self)

  def __deepcopy__(self, memo: dict) -> Texture:
    """As '__copy__': C++ copies a QSSGSceneDesc::Texture whole."""
    return Texture(self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload(QSSGRenderGraphObject.Type)
  @overload(QSSGRenderGraphObject.Type, QByteArray)
  def __init__(
      self,
      rt: QSSGRenderGraphObject.Type,
      name: Optional[QByteArray] = None,
  ) -> None:
    """
    Notes what was given, for Qt's
    'QSSGSceneDesc::Texture::Texture(Node::RuntimeType rt, const QByteArray
    &name)', which is called at the first use.

    Qt's own words: https://doc.qt.io/qt-6/qssgscenedesc-texture.html#Texture

    Parameters
    ----------

    rt : QSSGRenderGraphObject.Type
      Passed on as its number.

    name : Optional[QByteArray]
      Passed on as a value: Qt reads the C++ QByteArray, which stays Python's
      own. May be left out, as in Qt: a new 'QByteArray()' is then passed on.
    """
    #  QSSGSceneDesc::Texture::Texture(Node::RuntimeType rt, const QByteArray
    #      &name)
    if name is None:
      from ..QtCore import QByteArray
      name = QByteArray()
    self._noteCreation(Texture, lambda: Rituals.callFrom(
        'QtQuick3DAssetUtils',
        'ritual_ZN13QSSGSceneDesc7TextureC1EN21QSSGRenderGraphObject4TypeER'
        'K10QByteArray',
        rt.value, self._valueOf(name),
    ))

  @overload(THIS)
  def __init__(self, other: Texture) -> None:
    """
    Notes what was given, for Qt's 'QSSGSceneDesc::Texture::Texture(const
    QSSGSceneDesc::Texture &other)', which is called at the first use.

    Qt's own words: https://doc.qt.io/qt-6/qssgscenedesc-texture.html#Texture

    Parameters
    ----------

    other : Texture
      Passed on as a value: Qt reads the C++ QSSGSceneDesc::Texture, which
      stays Python's own.
    """
    #  QSSGSceneDesc::Texture::Texture(const QSSGSceneDesc::Texture &other)
    self._noteCreation(Texture, lambda: Rituals.callFrom(
        'QtQuick3DAssetUtils', 'ritual_ZN13QSSGSceneDesc7TextureC1ERKS0_',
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
