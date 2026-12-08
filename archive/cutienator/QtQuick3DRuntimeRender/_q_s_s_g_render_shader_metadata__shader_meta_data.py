"""
QSSGRenderShaderMetadata::ShaderMetaData binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtQuick3DRuntimeRender/6.12.0/QtQuick3DRuntimeRender/private/qssgrendershadermetadata_p.h,
#  Qt 6.12.0. Changes made here are lost.
#
#  Qt means QSSGRenderShaderMetadata::ShaderMetaData to be private: it
#  declares the class in a header it calls private. cutienator does not care.
#  Qt hands objects of the class out all the same, and a class we are handed
#  is a class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.waitaminute import TypeException

from ..cute import CuteMixin, MetaCute, WAIT
from ..occult import Rituals
from ..QtCore import QList


class ShaderMetaData(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's QSSGRenderShaderMetadata::ShaderMetaData: a plain
  Python object standing in front of one C++
  QSSGRenderShaderMetadata::ShaderMetaData.

  C++ hands a QSSGRenderShaderMetadata::ShaderMetaData around as a copy, so
  every C++ QSSGRenderShaderMetadata::ShaderMetaData behind a cute one is
  Python's own: it is removed, by the ritual named in '__delete_ritual__',
  when the cute object goes.

  What exists
  -----------

  No function of Qt's QSSGRenderShaderMetadata::ShaderMetaData yet. It can be
  made from Python, in 2 ways; see '__init__'. The data members of Qt's
  QSSGRenderShaderMetadata::ShaderMetaData that Python can read are
  attributes, 4 in all: 'uniforms', 'images', 'inputs', 'outputs'; see the
  section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QSSGRenderShaderMetadata::ShaderMetaData::~ShaderMetaData()': the
    destructor: Python removes its C++
    QSSGRenderShaderMetadata::ShaderMetaData by it, and has no other use for
    it.

  What to expect
  --------------

  - The C++ QSSGRenderShaderMetadata::ShaderMetaData is created at the first
    use, not by 'QSSGRenderShaderMetadata::ShaderMetaData(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a QSSGRenderShaderMetadata::ShaderMetaData back gives a
    copy the ritual made for Python, in a new cute
    QSSGRenderShaderMetadata::ShaderMetaData.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QSSGRenderShaderMetadata::ShaderMetaData'

  #  Qt's '~QSSGRenderShaderMetadata::ShaderMetaData()'. Naming it makes this
  #  a value class: Python owns every C++
  #  QSSGRenderShaderMetadata::ShaderMetaData behind a cute one, and removes
  #  it by this ritual.
  __delete_ritual__ = (
      'ritual_ZN24QSSGRenderShaderMetadata14ShaderMetaDataD1Ev')

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QSSGRenderShaderMetadata::ShaderMetaData, each
  #  read and written by rituals of its own. A member that is a value of a
  #  class is read in place: what reading it gives stands for the member
  #  itself, so a change made through it changes this object, as in C++. One
  #  that cannot be changed has no function writing it, and writing it is
  #  refused.
  uniforms = Field()
  images = Field()
  inputs = Field()
  outputs = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @uniforms.GET
  def _getUniforms(self) -> QList[QSSGRenderShaderMetadata.Uniform]:
    """
    Reads Qt's data member 'QVector<QSSGRenderShaderMetadata::Uniform>
    QSSGRenderShaderMetadata::ShaderMetaData::uniforms' in place: what it
    gives stands for the member itself, and a change made through it changes
    this QSSGRenderShaderMetadata::ShaderMetaData. It keeps this object alive
    while it is held.
    """
    #  reads the data member QVector<Uniform>
    #      QSSGRenderShaderMetadata::ShaderMetaData::uniforms
    address = self.uglySide.call(
        'ritual_get_24QSSGRenderShaderMetadata14ShaderMetaData8uniforms',
    )
    return QList[QSSGRenderShaderMetadata.Uniform]._cuteInside(address, self)

  @images.GET
  def _getImages(self) -> QList[QSSGRenderShaderMetadata.Image]:
    """
    Reads Qt's data member 'QVector<QSSGRenderShaderMetadata::Image>
    QSSGRenderShaderMetadata::ShaderMetaData::images' in place: what it gives
    stands for the member itself, and a change made through it changes this
    QSSGRenderShaderMetadata::ShaderMetaData. It keeps this object alive
    while it is held.
    """
    #  reads the data member QVector<Image>
    #      QSSGRenderShaderMetadata::ShaderMetaData::images
    address = self.uglySide.call(
        'ritual_get_24QSSGRenderShaderMetadata14ShaderMetaData6images',
    )
    return QList[QSSGRenderShaderMetadata.Image]._cuteInside(address, self)

  @inputs.GET
  def _getInputs(self) -> QList[QSSGRenderShaderMetadata.InputOutput]:
    """
    Reads Qt's data member 'QVector<QSSGRenderShaderMetadata::InputOutput>
    QSSGRenderShaderMetadata::ShaderMetaData::inputs' in place: what it gives
    stands for the member itself, and a change made through it changes this
    QSSGRenderShaderMetadata::ShaderMetaData. It keeps this object alive
    while it is held.
    """
    #  reads the data member QVector<InputOutput>
    #      QSSGRenderShaderMetadata::ShaderMetaData::inputs
    address = self.uglySide.call(
        'ritual_get_24QSSGRenderShaderMetadata14ShaderMetaData6inputs',
    )
    return QList[QSSGRenderShaderMetadata.InputOutput]._cuteInside(address, self)

  @outputs.GET
  def _getOutputs(self) -> QList[QSSGRenderShaderMetadata.InputOutput]:
    """
    Reads Qt's data member 'QVector<QSSGRenderShaderMetadata::InputOutput>
    QSSGRenderShaderMetadata::ShaderMetaData::outputs' in place: what it
    gives stands for the member itself, and a change made through it changes
    this QSSGRenderShaderMetadata::ShaderMetaData. It keeps this object alive
    while it is held.
    """
    #  reads the data member QVector<InputOutput>
    #      QSSGRenderShaderMetadata::ShaderMetaData::outputs
    address = self.uglySide.call(
        'ritual_get_24QSSGRenderShaderMetadata14ShaderMetaData7outputs',
    )
    return QList[QSSGRenderShaderMetadata.InputOutput]._cuteInside(address, self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @uniforms.SET
  def _setUniforms(
      self,
      value: QList[QSSGRenderShaderMetadata.Uniform],
  ) -> None:
    """
    Writes Qt's data member 'QVector<QSSGRenderShaderMetadata::Uniform>
    QSSGRenderShaderMetadata::ShaderMetaData::uniforms'. Anything but what
    the member holds is refused with 'TypeException'.
    """
    if isinstance(value, (list, tuple)):
      value = QList[QSSGRenderShaderMetadata.Uniform](value)
    if not isinstance(value, QList[QSSGRenderShaderMetadata.Uniform]):
      raise TypeException(
          'uniforms', value, QList[QSSGRenderShaderMetadata.Uniform])
    #  writes the data member QVector<Uniform>
    #      QSSGRenderShaderMetadata::ShaderMetaData::uniforms
    self.uglySide.call(
        'ritual_set_24QSSGRenderShaderMetadata14ShaderMetaData8uniforms',
        self._valueOf(value),
    )

  @images.SET
  def _setImages(self, value: QList[QSSGRenderShaderMetadata.Image]) -> None:
    """
    Writes Qt's data member 'QVector<QSSGRenderShaderMetadata::Image>
    QSSGRenderShaderMetadata::ShaderMetaData::images'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if isinstance(value, (list, tuple)):
      value = QList[QSSGRenderShaderMetadata.Image](value)
    if not isinstance(value, QList[QSSGRenderShaderMetadata.Image]):
      raise TypeException(
          'images', value, QList[QSSGRenderShaderMetadata.Image])
    #  writes the data member QVector<Image>
    #      QSSGRenderShaderMetadata::ShaderMetaData::images
    self.uglySide.call(
        'ritual_set_24QSSGRenderShaderMetadata14ShaderMetaData6images',
        self._valueOf(value),
    )

  @inputs.SET
  def _setInputs(
      self,
      value: QList[QSSGRenderShaderMetadata.InputOutput],
  ) -> None:
    """
    Writes Qt's data member 'QVector<QSSGRenderShaderMetadata::InputOutput>
    QSSGRenderShaderMetadata::ShaderMetaData::inputs'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if isinstance(value, (list, tuple)):
      value = QList[QSSGRenderShaderMetadata.InputOutput](value)
    if not isinstance(value, QList[QSSGRenderShaderMetadata.InputOutput]):
      raise TypeException(
          'inputs', value, QList[QSSGRenderShaderMetadata.InputOutput])
    #  writes the data member QVector<InputOutput>
    #      QSSGRenderShaderMetadata::ShaderMetaData::inputs
    self.uglySide.call(
        'ritual_set_24QSSGRenderShaderMetadata14ShaderMetaData6inputs',
        self._valueOf(value),
    )

  @outputs.SET
  def _setOutputs(
      self,
      value: QList[QSSGRenderShaderMetadata.InputOutput],
  ) -> None:
    """
    Writes Qt's data member 'QVector<QSSGRenderShaderMetadata::InputOutput>
    QSSGRenderShaderMetadata::ShaderMetaData::outputs'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if isinstance(value, (list, tuple)):
      value = QList[QSSGRenderShaderMetadata.InputOutput](value)
    if not isinstance(value, QList[QSSGRenderShaderMetadata.InputOutput]):
      raise TypeException(
          'outputs', value, QList[QSSGRenderShaderMetadata.InputOutput])
    #  writes the data member QVector<InputOutput>
    #      QSSGRenderShaderMetadata::ShaderMetaData::outputs
    self.uglySide.call(
        'ritual_set_24QSSGRenderShaderMetadata14ShaderMetaData7outputs',
        self._valueOf(value),
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __copy__(self) -> ShaderMetaData:
    """
    Gives a new QSSGRenderShaderMetadata::ShaderMetaData made by Qt's copy
    constructor: a C++ QSSGRenderShaderMetadata::ShaderMetaData of its own,
    which Python owns, holding what this one holds.
    """
    return ShaderMetaData(self)

  def __deepcopy__(self, memo: dict) -> ShaderMetaData:
    """As '__copy__': C++ copies a QSSGRenderShaderMetadata::ShaderMetaData whole."""
    return ShaderMetaData(self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload()
  def __init__(self) -> None:
    """
    Notes what was given, for Qt's
    'QSSGRenderShaderMetadata::ShaderMetaData::ShaderMetaData()', which is
    called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qssgrendershadermetadata-shadermetadata.html
    """
    #  QSSGRenderShaderMetadata::ShaderMetaData::ShaderMetaData()
    self._noteCreation(ShaderMetaData, lambda: Rituals.callFrom(
        'QtQuick3DRuntimeRender',
        'ritual_ZN24QSSGRenderShaderMetadata14ShaderMetaDataC1Ev',
    ))

  @overload(THIS)
  def __init__(self, other: ShaderMetaData) -> None:
    """
    Notes what was given, for Qt's
    'QSSGRenderShaderMetadata::ShaderMetaData::ShaderMetaData(const
    QSSGRenderShaderMetadata::ShaderMetaData &other)', which is called at the
    first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qssgrendershadermetadata-shadermetadata.html

    Parameters
    ----------

    other : ShaderMetaData
      Passed on as a value: Qt reads the C++
      QSSGRenderShaderMetadata::ShaderMetaData, which stays Python's own.
    """
    #  QSSGRenderShaderMetadata::ShaderMetaData::ShaderMetaData(const
    #      QSSGRenderShaderMetadata::ShaderMetaData &other)
    self._noteCreation(ShaderMetaData, lambda: Rituals.callFrom(
        'QtQuick3DRuntimeRender',
        'ritual_ZN24QSSGRenderShaderMetadata14ShaderMetaDataC1ERKS0_',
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
