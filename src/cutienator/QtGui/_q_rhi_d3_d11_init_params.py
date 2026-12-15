"""
QRhiD3D11InitParams binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by hand on 2026-12-15, whole, and kept by hand; see
#  bin/dev_tooling/by_hand.txt. Qt declares QRhiD3D11InitParams in
#  'rhi/qrhi_platform.h', a folder of headers ClassGenerator writes no class
#  file for.
from __future__ import annotations

from worktoy.core.sentinels import THIS
from worktoy.desc import Field
from worktoy.dispatch import overload
from worktoy.waitaminute import TypeException

from ..occult import Rituals
from . import QRhiInitParams


class QRhiD3D11InitParams(QRhiInitParams):
  """
  The cute side of Qt's QRhiD3D11InitParams: what a program makes a QRhi with
  that draws by Direct 3D 11, on Windows:

    params = QRhiD3D11InitParams()
    rhi = QRhi.create(QRhi.Implementation.D3D11, params)

  It is built on the cute 'QRhiInitParams', as Qt's is on Qt's. A struct of
  C++, which C++ hands around as a copy, so the C++ object behind one a
  program makes is Python's own: it is removed, by the ritual named in
  '__delete_ritual__', when the cute object goes.

  What exists
  -----------

  The data member of Qt's struct is an attribute, named here with what it
  holds in one just made: 'enableDebugLayer' (False). It can be made from
  Python, in 2 ways; see '__init__'.

  What to expect
  --------------

  - Nothing has to be set. 'enableDebugLayer' has Direct 3D check what it is
    told and print what is wrong, where its debug layer is installed: for a
    program being written.
  - A window the QRhi draws into has to have the surface type
    'QSurface.SurfaceType.Direct3DSurface'.
  - Qt reads the parameters as the QRhi is made and never again.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QRhiD3D11InitParams'

  #  The destructor the compiler writes for the struct. Naming it makes
  #  this a value class: Python owns every C++ object behind a cute one a
  #  program made, and removes it by this ritual.
  __delete_ritual__ = 'ritual_cute_rhi_d3d11_init_params_drop'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables
  #  The data member of the struct, read and written where the C++
  #  object is.
  enableDebugLayer = Field()

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @enableDebugLayer.GET
  def _getEnableDebugLayer(self) -> bool:
    """
    Reads Qt's data member 'bool QRhiD3D11InitParams::enableDebugLayer':
    whether Direct 3D checks what it is told.
    """
    #  reads the data member bool QRhiD3D11InitParams::enableDebugLayer
    return self.uglySide.call(
        'ritual_cute_rhi_d3d11_init_params_enable_debug_layer')

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @enableDebugLayer.SET
  def _setEnableDebugLayer(self, value: bool) -> None:
    """
    Writes Qt's data member 'bool QRhiD3D11InitParams::enableDebugLayer'.
    Anything but a bool is refused with 'TypeException'.
    """
    if not isinstance(value, bool):
      raise TypeException('enableDebugLayer', value, bool)
    #  writes the data member bool QRhiD3D11InitParams::enableDebugLayer
    self.uglySide.call(
        'ritual_cute_rhi_d3d11_init_params_set_enable_debug_layer', value)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __copy__(self) -> QRhiD3D11InitParams:
    """
    Gives a new QRhiD3D11InitParams made by C++'s copy constructor: a C++
    object of its own, which Python owns, holding what this one holds.
    """
    return QRhiD3D11InitParams(self)

  def __deepcopy__(self, memo: dict) -> QRhiD3D11InitParams:
    """As '__copy__': C++ copies a QRhiD3D11InitParams whole."""
    return QRhiD3D11InitParams(self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload()
  def __init__(self) -> None:
    """
    Calls C++'s default constructor of QRhiD3D11InitParams at once: one whose
    members are as the docstring of the class says.

    Raises
    ------

    NotImplementedError
      This is not Windows: Qt has Direct 3D there alone.
    """
    #  QRhiD3D11InitParams::QRhiD3D11InitParams()
    self._noteCreation(
        QRhiD3D11InitParams, lambda: Rituals.callFrom(
            'QtGui', 'ritual_cute_rhi_d3d11_init_params_new',
        ))
    self._getUglySide()

  @overload(THIS)
  def __init__(self, other: QRhiD3D11InitParams) -> None:
    """
    Calls C++'s copy constructor of QRhiD3D11InitParams at once, as C++ does.

    Parameters
    ----------

    other : QRhiD3D11InitParams
      Passed on as a value: C++ reads the object, which stays Python's own.
    """
    #  QRhiD3D11InitParams::QRhiD3D11InitParams(const QRhiD3D11InitParams
    #      &other)
    self._noteCreation(
        QRhiD3D11InitParams, lambda: Rituals.callFrom(
            'QtGui', 'ritual_cute_rhi_d3d11_init_params_copy',
            self._valueOf(other),
        ))
    self._getUglySide()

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
