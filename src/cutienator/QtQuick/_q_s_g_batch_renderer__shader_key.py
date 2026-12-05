"""
QSGBatchRenderer::ShaderKey binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtQuick/6.12.0/QtQuick/private/qsgbatchrenderer_p.h, Qt 6.12.0. Changes
#  made here are lost.
#
#  Qt means QSGBatchRenderer::ShaderKey to be private: it declares the class
#  in a header it calls private. cutienator does not care. Qt hands objects
#  of the class out all the same, and a class we are handed is a class we
#  have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.waitaminute import TypeException

from ..cute import CuteMixin, MetaCute
from ..occult import Rituals
from . import QSGRendererInterface

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Optional

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class ShaderKey(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's QSGBatchRenderer::ShaderKey: a plain Python object
  standing in front of one C++ QSGBatchRenderer::ShaderKey.

  C++ hands a QSGBatchRenderer::ShaderKey around as a copy, so every C++
  QSGBatchRenderer::ShaderKey behind a cute one is Python's own: it is
  removed, by the ritual named in '__delete_ritual__', when the cute object
  goes.

  What exists
  -----------

  No function of Qt's QSGBatchRenderer::ShaderKey yet. It can be made from
  Python, in 2 ways; see '__init__'. The data members of Qt's
  QSGBatchRenderer::ShaderKey that Python can read are attributes, 3 in all:
  'type', 'renderMode', 'multiViewCount'; see the section 'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QSGBatchRenderer::ShaderKey::~ShaderKey()': the destructor: Python
    removes its C++ QSGBatchRenderer::ShaderKey by it, and has no other use
    for it.

  What to expect
  --------------

  - The C++ QSGBatchRenderer::ShaderKey is created at the first use, not by
    'QSGBatchRenderer::ShaderKey(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a QSGBatchRenderer::ShaderKey back gives a copy the
    ritual made for Python, in a new cute QSGBatchRenderer::ShaderKey.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QSGBatchRenderer::ShaderKey'

  #  Qt's '~QSGBatchRenderer::ShaderKey()'. Naming it makes this a value
  #  class: Python owns every C++ QSGBatchRenderer::ShaderKey behind a cute
  #  one, and removes it by this ritual.
  __delete_ritual__ = 'ritual_ZN16QSGBatchRenderer9ShaderKeyD1Ev'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QSGBatchRenderer::ShaderKey, each read and
  #  written by rituals of its own. A member that is a value of a class is
  #  read in place: what reading it gives stands for the member itself, so a
  #  change made through it changes this object, as in C++. One that cannot
  #  be changed has no function writing it, and writing it is refused.
  type = Field()
  renderMode = Field()
  multiViewCount = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @type.GET
  def _getType(self) -> Optional[QSGMaterialType]:
    """
    Reads Qt's data member 'QSGMaterialType *
    QSGBatchRenderer::ShaderKey::type'.
    """
    #  reads the data member QSGMaterialType *
    #      QSGBatchRenderer::ShaderKey::type
    address = self.uglySide.call(
        'ritual_get_16QSGBatchRenderer9ShaderKey4type',
    )
    from . import QSGMaterialType
    return QSGMaterialType._cuteAt(address)

  @renderMode.GET
  def _getRenderMode(self) -> QSGRendererInterface.RenderMode:
    """
    Reads Qt's data member 'QSGRendererInterface::RenderMode
    QSGBatchRenderer::ShaderKey::renderMode'.
    """
    #  reads the data member QSGRendererInterface::RenderMode
    #      QSGBatchRenderer::ShaderKey::renderMode
    return QSGRendererInterface.RenderMode(self.uglySide.call(
        'ritual_get_16QSGBatchRenderer9ShaderKey10renderMode',
    ))

  @multiViewCount.GET
  def _getMultiViewCount(self) -> int:
    """
    Reads Qt's data member 'int QSGBatchRenderer::ShaderKey::multiViewCount'.
    """
    #  reads the data member int QSGBatchRenderer::ShaderKey::multiViewCount
    return self.uglySide.call(
        'ritual_get_16QSGBatchRenderer9ShaderKey14multiViewCount',
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @type.SET
  def _setType(self, value: QSGMaterialType) -> None:
    """
    Writes Qt's data member 'QSGMaterialType *
    QSGBatchRenderer::ShaderKey::type'. Anything but what the member holds is
    refused with 'TypeException'.
    """
    from . import QSGMaterialType
    if not isinstance(value, (QSGMaterialType, NoneType)):
      raise TypeException('type', value, QSGMaterialType, NoneType)
    #  writes the data member QSGMaterialType *
    #      QSGBatchRenderer::ShaderKey::type
    self.uglySide.call(
        'ritual_set_16QSGBatchRenderer9ShaderKey4type',
        self._addressOf(value),
    )

  @renderMode.SET
  def _setRenderMode(self, value: QSGRendererInterface.RenderMode) -> None:
    """
    Writes Qt's data member 'QSGRendererInterface::RenderMode
    QSGBatchRenderer::ShaderKey::renderMode'. Anything but what the member
    holds is refused with 'TypeException'.
    """
    if not isinstance(value, QSGRendererInterface.RenderMode):
      raise TypeException(
          'renderMode', value, QSGRendererInterface.RenderMode)
    #  writes the data member QSGRendererInterface::RenderMode
    #      QSGBatchRenderer::ShaderKey::renderMode
    self.uglySide.call(
        'ritual_set_16QSGBatchRenderer9ShaderKey10renderMode', value.value,
    )

  @multiViewCount.SET
  def _setMultiViewCount(self, value: int) -> None:
    """
    Writes Qt's data member 'int
    QSGBatchRenderer::ShaderKey::multiViewCount'. Anything but what the
    member holds is refused with 'TypeException'.
    """
    if not isinstance(value, int):
      raise TypeException('multiViewCount', value, int)
    #  writes the data member int QSGBatchRenderer::ShaderKey::multiViewCount
    self.uglySide.call(
        'ritual_set_16QSGBatchRenderer9ShaderKey14multiViewCount', value,
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __copy__(self) -> ShaderKey:
    """
    Gives a new QSGBatchRenderer::ShaderKey made by Qt's copy constructor: a
    C++ QSGBatchRenderer::ShaderKey of its own, which Python owns, holding
    what this one holds.
    """
    return ShaderKey(self)

  def __deepcopy__(self, memo: dict) -> ShaderKey:
    """As '__copy__': C++ copies a QSGBatchRenderer::ShaderKey whole."""
    return ShaderKey(self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload()
  def __init__(self) -> None:
    """
    Notes what was given, for Qt's
    'QSGBatchRenderer::ShaderKey::ShaderKey()', which is called at the first
    use.

    Qt's own words:
    https://doc.qt.io/qt-6/qsgbatchrenderer-shaderkey.html#ShaderKey
    """
    #  QSGBatchRenderer::ShaderKey::ShaderKey()
    self._noteCreation(ShaderKey, lambda: Rituals.callFrom(
        'QtQuick', 'ritual_ZN16QSGBatchRenderer9ShaderKeyC1Ev',
    ))

  @overload(THIS)
  def __init__(self, other: ShaderKey) -> None:
    """
    Notes what was given, for Qt's
    'QSGBatchRenderer::ShaderKey::ShaderKey(const QSGBatchRenderer::ShaderKey
    &other)', which is called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qsgbatchrenderer-shaderkey.html#ShaderKey

    Parameters
    ----------

    other : ShaderKey
      Passed on as a value: Qt reads the C++ QSGBatchRenderer::ShaderKey,
      which stays Python's own.
    """
    #  QSGBatchRenderer::ShaderKey::ShaderKey(const
    #      QSGBatchRenderer::ShaderKey &other)
    self._noteCreation(ShaderKey, lambda: Rituals.callFrom(
        'QtQuick', 'ritual_ZN16QSGBatchRenderer9ShaderKeyC1ERKS0_',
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
