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

from ..cute import CuteMixin, MetaCute, WAIT
from ..occult import Rituals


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
  made from Python, in 2 ways; see '__init__'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QSSGRenderShaderMetadata::ShaderMetaData::~ShaderMetaData()': the
    destructor: Python removes its C++
    QSSGRenderShaderMetadata::ShaderMetaData by it, and has no other use for
    it.
  - Qt's 'reads the data member QVector<Uniform>
    QSSGRenderShaderMetadata::ShaderMetaData::uniforms': a list of
    'QSSGRenderShaderMetadata::Uniform', whose class has no rituals of that
    list, so its cute class makes no kind of list of it.
  - Qt's 'reads the data member QVector<Image>
    QSSGRenderShaderMetadata::ShaderMetaData::images': a list of
    'QSSGRenderShaderMetadata::Image', whose class has no rituals of that
    list, so its cute class makes no kind of list of it.
  - Qt's 'reads the data member QVector<InputOutput>
    QSSGRenderShaderMetadata::ShaderMetaData::inputs': a list of
    'QSSGRenderShaderMetadata::InputOutput', whose class has no rituals of
    that list, so its cute class makes no kind of list of it.
  - Qt's 'reads the data member QVector<InputOutput>
    QSSGRenderShaderMetadata::ShaderMetaData::outputs': a list of
    'QSSGRenderShaderMetadata::InputOutput', whose class has no rituals of
    that list, so its cute class makes no kind of list of it.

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
        'ritual_ZN24QSSGRenderShaderMetadata14ShaderMetaDataC1Ev'))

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
        self._valueOf(other)))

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
