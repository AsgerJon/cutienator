"""
QSGBatchRenderer::ShaderManagerShader binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of
#  QtQuick/6.12.0/QtQuick/private/qsgbatchrenderer_p.h, Qt 6.12.0. Changes
#  made here are lost.
#
#  Qt means QSGBatchRenderer::ShaderManagerShader to be private: it declares
#  the class in a header it calls private. cutienator does not care. Qt hands
#  objects of the class out all the same, and a class we are handed is a
#  class we have.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.dispatch import overload
from worktoy.desc import Field
from worktoy.waitaminute import TypeException

from ..cute import CuteMixin, MetaCute
from ..occult import Rituals

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Optional

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class ShaderManagerShader(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's QSGBatchRenderer::ShaderManagerShader: a plain Python
  object standing in front of one C++ QSGBatchRenderer::ShaderManagerShader.

  C++ hands a QSGBatchRenderer::ShaderManagerShader around as a copy, so
  every C++ QSGBatchRenderer::ShaderManagerShader behind a cute one is
  Python's own: it is removed, by the ritual named in '__delete_ritual__',
  when the cute object goes.

  What exists
  -----------

  No function of Qt's QSGBatchRenderer::ShaderManagerShader yet. It can be
  made from Python, in 2 ways; see '__init__'. The data members of Qt's
  QSGBatchRenderer::ShaderManagerShader that Python can read are attributes,
  3 in all: 'materialShader', 'inputLayout', 'lastOpacity'; see the section
  'NAMESPACE'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QSGBatchRenderer::ShaderManagerShader::~ShaderManagerShader()': the
    destructor: Python removes its C++ QSGBatchRenderer::ShaderManagerShader
    by it, and has no other use for it.

  What to expect
  --------------

  - The C++ QSGBatchRenderer::ShaderManagerShader is created at the first
    use, not by 'QSGBatchRenderer::ShaderManagerShader(...)'.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a QSGBatchRenderer::ShaderManagerShader back gives a
    copy the ritual made for Python, in a new cute
    QSGBatchRenderer::ShaderManagerShader.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QSGBatchRenderer::ShaderManagerShader'

  #  Qt's '~QSGBatchRenderer::ShaderManagerShader()'. Naming it makes this a
  #  value class: Python owns every C++ QSGBatchRenderer::ShaderManagerShader
  #  behind a cute one, and removes it by this ritual.
  __delete_ritual__ = 'ritual_ZN16QSGBatchRenderer19ShaderManagerShaderD1Ev'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data members of Qt's QSGBatchRenderer::ShaderManagerShader, each
  #  read and written by rituals of its own. A member that is a value of a
  #  class is read in place: what reading it gives stands for the member
  #  itself, so a change made through it changes this object, as in C++. One
  #  that cannot be changed has no function writing it, and writing it is
  #  refused.
  materialShader = Field()
  inputLayout = Field()
  lastOpacity = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @materialShader.GET
  def _getMaterialShader(self) -> Optional[QSGMaterialShader]:
    """
    Reads Qt's data member 'QSGMaterialShader *
    QSGBatchRenderer::ShaderManagerShader::materialShader'.
    """
    #  reads the data member QSGMaterialShader *
    #      QSGBatchRenderer::ShaderManagerShader::materialShader
    address = self.uglySide.call(
        'ritual_get_16QSGBatchRenderer19ShaderManagerShader14materialShader',
    )
    from . import QSGMaterialShader
    return QSGMaterialShader._cuteAt(address)

  @inputLayout.GET
  def _getInputLayout(self) -> QRhiVertexInputLayout:
    """
    Reads Qt's data member 'QRhiVertexInputLayout
    QSGBatchRenderer::ShaderManagerShader::inputLayout' in place: what it
    gives stands for the member itself, and a change made through it changes
    this QSGBatchRenderer::ShaderManagerShader. It keeps this object alive
    while it is held.
    """
    #  reads the data member QRhiVertexInputLayout
    #      QSGBatchRenderer::ShaderManagerShader::inputLayout
    address = self.uglySide.call(
        'ritual_get_16QSGBatchRenderer19ShaderManagerShader11inputLayout',
    )
    from ..QtGui import QRhiVertexInputLayout
    return QRhiVertexInputLayout._cuteInside(address, self)

  @lastOpacity.GET
  def _getLastOpacity(self) -> float:
    """
    Reads Qt's data member 'float
    QSGBatchRenderer::ShaderManagerShader::lastOpacity'.
    """
    #  reads the data member float
    #      QSGBatchRenderer::ShaderManagerShader::lastOpacity
    return self.uglySide.call(
        'ritual_get_16QSGBatchRenderer19ShaderManagerShader11lastOpacity',
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @materialShader.SET
  def _setMaterialShader(self, value: QSGMaterialShader) -> None:
    """
    Writes Qt's data member 'QSGMaterialShader *
    QSGBatchRenderer::ShaderManagerShader::materialShader'. Anything but what
    the member holds is refused with 'TypeException'.
    """
    from . import QSGMaterialShader
    if not isinstance(value, (QSGMaterialShader, NoneType)):
      raise TypeException(
          'materialShader', value, QSGMaterialShader, NoneType)
    #  writes the data member QSGMaterialShader *
    #      QSGBatchRenderer::ShaderManagerShader::materialShader
    self.uglySide.call(
        'ritual_set_16QSGBatchRenderer19ShaderManagerShader14materialShader',
        self._addressOf(value),
    )

  @inputLayout.SET
  def _setInputLayout(self, value: QRhiVertexInputLayout) -> None:
    """
    Writes Qt's data member 'QRhiVertexInputLayout
    QSGBatchRenderer::ShaderManagerShader::inputLayout'. Anything but what
    the member holds is refused with 'TypeException'.
    """
    from ..QtGui import QRhiVertexInputLayout
    if not isinstance(value, QRhiVertexInputLayout):
      raise TypeException('inputLayout', value, QRhiVertexInputLayout)
    #  writes the data member QRhiVertexInputLayout
    #      QSGBatchRenderer::ShaderManagerShader::inputLayout
    self.uglySide.call(
        'ritual_set_16QSGBatchRenderer19ShaderManagerShader11inputLayout',
        self._valueOf(value),
    )

  @lastOpacity.SET
  def _setLastOpacity(self, value: float) -> None:
    """
    Writes Qt's data member 'float
    QSGBatchRenderer::ShaderManagerShader::lastOpacity'. Anything but what
    the member holds is refused with 'TypeException'.
    """
    if not isinstance(value, (int, float)):
      raise TypeException('lastOpacity', value, int, float)
    #  writes the data member float
    #      QSGBatchRenderer::ShaderManagerShader::lastOpacity
    self.uglySide.call(
        'ritual_set_16QSGBatchRenderer19ShaderManagerShader11lastOpacity',
        value,
    )

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __copy__(self) -> ShaderManagerShader:
    """
    Gives a new QSGBatchRenderer::ShaderManagerShader made by Qt's copy
    constructor: a C++ QSGBatchRenderer::ShaderManagerShader of its own,
    which Python owns, holding what this one holds.
    """
    return ShaderManagerShader(self)

  def __deepcopy__(self, memo: dict) -> ShaderManagerShader:
    """As '__copy__': C++ copies a QSGBatchRenderer::ShaderManagerShader whole."""
    return ShaderManagerShader(self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload()
  def __init__(self) -> None:
    """
    Notes what was given, for Qt's
    'QSGBatchRenderer::ShaderManagerShader::ShaderManagerShader()', which is
    called at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qsgbatchrenderer-shadermanagershader.html
    """
    #  QSGBatchRenderer::ShaderManagerShader::ShaderManagerShader()
    self._noteCreation(ShaderManagerShader, lambda: Rituals.callFrom(
        'QtQuick', 'ritual_ZN16QSGBatchRenderer19ShaderManagerShaderC1Ev',
    ))

  @overload(THIS)
  def __init__(self, other: ShaderManagerShader) -> None:
    """
    Notes what was given, for Qt's
    'QSGBatchRenderer::ShaderManagerShader::ShaderManagerShader(const
    QSGBatchRenderer::ShaderManagerShader &other)', which is called at the
    first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qsgbatchrenderer-shadermanagershader.html

    Parameters
    ----------

    other : ShaderManagerShader
      Passed on as a value: Qt reads the C++
      QSGBatchRenderer::ShaderManagerShader, which stays Python's own.
    """
    #  QSGBatchRenderer::ShaderManagerShader::ShaderManagerShader(const
    #      QSGBatchRenderer::ShaderManagerShader &other)
    self._noteCreation(ShaderManagerShader, lambda: Rituals.callFrom(
        'QtQuick',
        'ritual_ZN16QSGBatchRenderer19ShaderManagerShaderC1ERKS0_',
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
