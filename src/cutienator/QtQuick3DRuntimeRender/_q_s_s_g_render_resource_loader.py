"""
QSSGRenderResourceLoader binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtQuick3DRuntimeRender/6.12.0/QtQuick3DRuntimeRender/private/qssgrenderresourceloader_p.h,
#  Qt 6.12.0. Changes made here are lost.
#
#  Qt means QSSGRenderResourceLoader to be private: it declares the class in
#  a header it calls private. cutienator does not care. Qt hands objects of
#  the class out all the same, and a class we are handed is a class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.waitaminute import TypeException

from ..occult import Rituals
from ..QtCore import QList
from . import QSSGRenderGraphObject


class QSSGRenderResourceLoader(QSSGRenderGraphObject):
  """
  The cute side of Qt's QSSGRenderResourceLoader: a plain Python object
  standing in front of one C++ QSSGRenderResourceLoader.

  It is built on the cute 'QSSGRenderGraphObject', as Qt's
  QSSGRenderResourceLoader is built on Qt's QSSGRenderGraphObject, and has
  everything that class has.

  What exists
  -----------

  No function of Qt's QSSGRenderResourceLoader yet. It can be made from
  Python, in 1 way; see '__init__'. The data members of Qt's
  QSSGRenderResourceLoader that Python can read are attributes, 3 in all:
  'geometries', 'textures', 'meshes'; see the section 'NAMESPACE'.

  What to expect
  --------------

  - The C++ QSSGRenderResourceLoader is created at the first use, not by
    'QSSGRenderResourceLoader(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - Python never removes the C++ QSSGRenderResourceLoader.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QSSGRenderResourceLoader'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QSSGRenderResourceLoader, each read and written
  #  by rituals of its own. A member that is a value of a class is read in
  #  place: what reading it gives stands for the member itself, so a change
  #  made through it changes this object, as in C++. One that cannot be
  #  changed has no function writing it, and writing it is refused.
  geometries = Field()
  textures = Field()
  meshes = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @geometries.GET
  def _getGeometries(self) -> QList[QSSGRenderGraphObject]:
    """
    Reads Qt's data member 'QVector<QSSGRenderGraphObject *>
    QSSGRenderResourceLoader::geometries' in place: what it gives stands for
    the member itself, and a change made through it changes this
    QSSGRenderResourceLoader. It keeps this object alive while it is held.
    """
    #  reads the data member QVector<QSSGRenderGraphObject *>
    #      QSSGRenderResourceLoader::geometries
    address = self.uglySide.call(
        'ritual_get_24QSSGRenderResourceLoader10geometries',
    )
    return QList[QSSGRenderGraphObject]._cuteInside(address, self)

  @textures.GET
  def _getTextures(self) -> QList[QSSGRenderGraphObject]:
    """
    Reads Qt's data member 'QVector<QSSGRenderGraphObject *>
    QSSGRenderResourceLoader::textures' in place: what it gives stands for
    the member itself, and a change made through it changes this
    QSSGRenderResourceLoader. It keeps this object alive while it is held.
    """
    #  reads the data member QVector<QSSGRenderGraphObject *>
    #      QSSGRenderResourceLoader::textures
    address = self.uglySide.call(
        'ritual_get_24QSSGRenderResourceLoader8textures',
    )
    return QList[QSSGRenderGraphObject]._cuteInside(address, self)

  @meshes.GET
  def _getMeshes(self) -> QList[QSSGRenderPath]:
    """
    Reads Qt's data member 'QVector<QSSGRenderPath>
    QSSGRenderResourceLoader::meshes' in place: what it gives stands for the
    member itself, and a change made through it changes this
    QSSGRenderResourceLoader. It keeps this object alive while it is held.
    """
    #  reads the data member QVector<QSSGRenderPath>
    #      QSSGRenderResourceLoader::meshes
    address = self.uglySide.call(
        'ritual_get_24QSSGRenderResourceLoader6meshes',
    )
    from . import QSSGRenderPath
    return QList[QSSGRenderPath]._cuteInside(address, self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @geometries.SET
  def _setGeometries(self, value: QList[QSSGRenderGraphObject]) -> None:
    """
    Writes Qt's data member 'QVector<QSSGRenderGraphObject *>
    QSSGRenderResourceLoader::geometries'. Anything but what the member holds
    is refused with 'TypeException'.
    """
    if isinstance(value, (list, tuple)):
      value = QList[QSSGRenderGraphObject](value)
    if not isinstance(value, QList[QSSGRenderGraphObject]):
      raise TypeException('geometries', value, QList[QSSGRenderGraphObject])
    #  writes the data member QVector<QSSGRenderGraphObject *>
    #      QSSGRenderResourceLoader::geometries
    self.uglySide.call(
        'ritual_set_24QSSGRenderResourceLoader10geometries',
        self._valueOf(value),
    )

  @textures.SET
  def _setTextures(self, value: QList[QSSGRenderGraphObject]) -> None:
    """
    Writes Qt's data member 'QVector<QSSGRenderGraphObject *>
    QSSGRenderResourceLoader::textures'. Anything but what the member holds
    is refused with 'TypeException'.
    """
    if isinstance(value, (list, tuple)):
      value = QList[QSSGRenderGraphObject](value)
    if not isinstance(value, QList[QSSGRenderGraphObject]):
      raise TypeException('textures', value, QList[QSSGRenderGraphObject])
    #  writes the data member QVector<QSSGRenderGraphObject *>
    #      QSSGRenderResourceLoader::textures
    self.uglySide.call(
        'ritual_set_24QSSGRenderResourceLoader8textures',
        self._valueOf(value),
    )

  @meshes.SET
  def _setMeshes(self, value: QList[QSSGRenderPath]) -> None:
    """
    Writes Qt's data member 'QVector<QSSGRenderPath>
    QSSGRenderResourceLoader::meshes'. Anything but what the member holds is
    refused with 'TypeException'.
    """
    from . import QSSGRenderPath
    if isinstance(value, (list, tuple)):
      value = QList[QSSGRenderPath](value)
    if not isinstance(value, QList[QSSGRenderPath]):
      raise TypeException('meshes', value, QList[QSSGRenderPath])
    #  writes the data member QVector<QSSGRenderPath>
    #      QSSGRenderResourceLoader::meshes
    self.uglySide.call(
        'ritual_set_24QSSGRenderResourceLoader6meshes', self._valueOf(value),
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
    'QSSGRenderResourceLoader::QSSGRenderResourceLoader()', which is called
    at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qssgrenderresourceloader.html
    """
    #  QSSGRenderResourceLoader::QSSGRenderResourceLoader()
    self._noteCreation(QSSGRenderResourceLoader, lambda: Rituals.callFrom(
        'QtQuick3DRuntimeRender', 'ritual_ZN24QSSGRenderResourceLoaderC1Ev',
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
