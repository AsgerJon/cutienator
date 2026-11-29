"""
QSSGSubsetRenderable binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtQuick3DRuntimeRender/6.12.0/QtQuick3DRuntimeRender/private/qssgrenderableobjects_p.h,
#  Qt 6.12.0. Changes made here are lost.
#
#  Qt means QSSGSubsetRenderable to be private: it declares the class in a
#  header it calls private. cutienator does not care. Qt hands objects of the
#  class out all the same, and a class we are handed is a class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from ..cute import CuteMixin, MetaCute
from . import QSSGRenderableObject

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Never, Optional

  from . import QSSGRenderGraphObject


class QSSGSubsetRenderable(QSSGRenderableObject):
  """
  The cute side of Qt's QSSGSubsetRenderable: a plain Python object standing
  in front of one C++ QSSGSubsetRenderable.

  It is built on the cute 'QSSGRenderableObject', as Qt's
  QSSGSubsetRenderable is built on Qt's QSSGRenderableObject, and has
  everything that class has.

  What exists
  -----------

  Every function of Qt's QSSGSubsetRenderable that has a ritual and that
  Python can call so far, 1 name in all: 'getMaterial'. None can be made from
  Python: one comes out of a function of another class that gives one back.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QSSGSubsetRenderable::QSSGSubsetRenderable(Type type,
    QSSGRenderableObjectFlags inFlags, const QVector3D &inWorldCenterPt,
    QSSGRenderer *rendr, const QSSGRenderSubset &inSubset, const
    QSSGModelContext &inModelContext, float inOpacity, quint32
    inSubsetLevelOfDetail, const QSSGRenderGraphObject &mat,
    QSSGRenderableImage *inFirstImage, QSSGShaderDefaultMaterialKey
    inShaderKey, const QSSGShaderLightListView &inLights, bool
    anyLightHasShadows)': takes a type Python has no way to hand over yet.

  What has no ritual
  ------------------

  4 of the 6 functions Qt declares: 4 forbidden.

  What to expect
  --------------

  - The C++ QSSGSubsetRenderable is created at the first use, not by
    'QSSGSubsetRenderable(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++ QSSGSubsetRenderable.
  - Each name of Qt's QSSGSubsetRenderable that has no cute function yet,
    '__init__', holds a function that raises 'NotImplementedError', and its
    docstring says why.
  """

  #  The classes Qt writes inside QSSGSubsetRenderable, each a class in here
  #  as in C++.

  class RhiPassData(CuteMixin, metaclass=MetaCute):
    """
    The cute side of Qt's QSSGSubsetRenderable::RhiPassData: a plain Python
    object standing in front of one C++ QSSGSubsetRenderable::RhiPassData.

    C++ hands a QSSGSubsetRenderable::RhiPassData around as a copy, so every
    C++ QSSGSubsetRenderable::RhiPassData behind a cute one is Python's own:
    it is removed, by the ritual named in '__delete_ritual__', when the cute
    object goes.

    What exists
    -----------

    No function of Qt's QSSGSubsetRenderable::RhiPassData yet. None can be
    made from Python: one comes out of a function of another class that gives
    one back.

    What has a ritual and is left out, and why
    ------------------------------------------

    - Qt's 'QSSGSubsetRenderable::RhiPassData::~RhiPassData()': the
      destructor: Python removes its C++ QSSGSubsetRenderable::RhiPassData by
      it, and has no other use for it.

    What to expect
    --------------

    - The C++ QSSGSubsetRenderable::RhiPassData is created at the first use,
      not by 'QSSGSubsetRenderable::RhiPassData(...)'.
    - A wrong argument is refused in Python, with 'DispatchException', and
      never reaches C++.
    - None is taken wherever Qt takes an object by its address, or text as C
      has it, and is passed on as nothing. Whether Qt can do with nothing
      there is as in C++.
    - A function giving a QSSGSubsetRenderable::RhiPassData back gives a copy
      the ritual made for Python, in a new cute
      QSSGSubsetRenderable::RhiPassData.
    """

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    #  Class Variables
    #  The class of Qt this class stands for.
    __qt_class__ = 'QSSGSubsetRenderable::RhiPassData'

    #  Qt's '~QSSGSubsetRenderable::RhiPassData()'. Naming it makes this a
    #  value class: Python owns every C++ QSSGSubsetRenderable::RhiPassData
    #  behind a cute one, and removes it by this ritual.
    __delete_ritual__ = 'ritual_ZN20QSSGSubsetRenderable11RhiPassDataD1Ev'

    #  Fallback Variables

    #  Private Variables

    #  Public Variables

    #  Virtual Variables

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  DOMAIN SPECIFIC  # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  OPTIONAL METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  REQUIRED METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  PARENT METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
    #  PUBLIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # #
    # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QSSGSubsetRenderable'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def getMaterial(self) -> Optional[QSSGRenderGraphObject]:
    """
    Calls Qt's 'const QSSGRenderGraphObject
    &QSSGSubsetRenderable::getMaterial() const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qssgsubsetrenderable.html#getMaterial

    Returns
    -------

    Optional[QSSGRenderGraphObject]
      The cute object standing for Qt's own object, which Qt keeps owning.
      None when Qt gave back no object.
    """
    #  const QSSGRenderGraphObject &QSSGSubsetRenderable::getMaterial() const
    address = self.uglySide.call(
        'ritual_ZNK20QSSGSubsetRenderable11getMaterialEv',
    )
    from . import QSSGRenderGraphObject
    return QSSGRenderGraphObject._cuteAt(address)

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
    Qt's 'QSSGSubsetRenderable::QSSGSubsetRenderable(Type type,
    QSSGRenderableObjectFlags inFlags, const QVector3D &inWorldCenterPt,
    QSSGRenderer *rendr, const QSSGRenderSubset &inSubset, const
    QSSGModelContext &inModelContext, float inOpacity, quint32
    inSubsetLevelOfDetail, const QSSGRenderGraphObject &mat,
    QSSGRenderableImage *inFirstImage, QSSGShaderDefaultMaterialKey
    inShaderKey, const QSSGShaderLightListView &inLights, bool
    anyLightHasShadows)': takes a type Python has no way to hand over yet.
    """
    raise NotImplementedError(
        "'QSSGSubsetRenderable.__init__' has no cute function yet. Qt's "
        "'QSSGSubsetRenderable::QSSGSubsetRenderable(Type type, "
        "QSSGRenderableObjectFlags inFlags, const QVector3D "
        "&inWorldCenterPt, QSSGRenderer *rendr, const QSSGRenderSubset "
        "&inSubset, const QSSGModelContext &inModelContext, float "
        "inOpacity, quint32 inSubsetLevelOfDetail, const "
        "QSSGRenderGraphObject &mat, QSSGRenderableImage *inFirstImage, "
        "QSSGShaderDefaultMaterialKey inShaderKey, const "
        "QSSGShaderLightListView &inLights, bool anyLightHasShadows)': "
        "takes a type Python has no way to hand over yet.")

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
