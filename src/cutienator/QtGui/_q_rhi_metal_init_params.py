"""
QRhiMetalInitParams binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by hand on 2026-12-15, whole, and kept by hand; see
#  bin/dev_tooling/by_hand.txt. Qt declares QRhiMetalInitParams in
#  'rhi/qrhi_platform.h', a folder of headers ClassGenerator writes no class
#  file for.
from __future__ import annotations

from worktoy.core.sentinels import THIS
from worktoy.dispatch import overload

from ..occult import Rituals
from . import QRhiInitParams


class QRhiMetalInitParams(QRhiInitParams):
  """
  The cute side of Qt's QRhiMetalInitParams: what a program makes a QRhi with
  that draws by Metal, on macOS:

    params = QRhiMetalInitParams()
    rhi = QRhi.create(QRhi.Implementation.Metal, params)

  It is built on the cute 'QRhiInitParams', as Qt's is on Qt's. A struct of
  C++, which C++ hands around as a copy, so the C++ object behind one a
  program makes is Python's own: it is removed, by the ritual named in
  '__delete_ritual__', when the cute object goes.

  What exists
  -----------

  The struct of C++ holds nothing. It can be made from Python, in 2 ways; see
  '__init__'.

  What to expect
  --------------

  - It holds nothing, so 'QRhi.create' takes None in its place.
  - A window the QRhi draws into has to have the surface type
    'QSurface.SurfaceType.MetalSurface'.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QRhiMetalInitParams'

  #  The destructor the compiler writes for the struct. Naming it makes
  #  this a value class: Python owns every C++ object behind a cute one a
  #  program made, and removes it by this ritual.
  __delete_ritual__ = 'ritual_cute_rhi_metal_init_params_drop'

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

  def __copy__(self) -> QRhiMetalInitParams:
    """
    Gives a new QRhiMetalInitParams made by C++'s copy constructor: a C++
    object of its own, which Python owns, holding what this one holds.
    """
    return QRhiMetalInitParams(self)

  def __deepcopy__(self, memo: dict) -> QRhiMetalInitParams:
    """As '__copy__': C++ copies a QRhiMetalInitParams whole."""
    return QRhiMetalInitParams(self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload()
  def __init__(self) -> None:
    """
    Calls C++'s default constructor of QRhiMetalInitParams at once: one that
    holds nothing.

    Raises
    ------

    NotImplementedError
      This is not macOS: Qt has Metal on Apple's systems alone.
    """
    #  QRhiMetalInitParams::QRhiMetalInitParams()
    self._noteCreation(
        QRhiMetalInitParams, lambda: Rituals.callFrom(
            'QtGui', 'ritual_cute_rhi_metal_init_params_new',
        ))
    self._getUglySide()

  @overload(THIS)
  def __init__(self, other: QRhiMetalInitParams) -> None:
    """
    Calls C++'s copy constructor of QRhiMetalInitParams at once, as C++ does.

    Parameters
    ----------

    other : QRhiMetalInitParams
      Passed on as a value: C++ reads the object, which stays Python's own.
    """
    #  QRhiMetalInitParams::QRhiMetalInitParams(const QRhiMetalInitParams
    #      &other)
    self._noteCreation(
        QRhiMetalInitParams, lambda: Rituals.callFrom(
            'QtGui', 'ritual_cute_rhi_metal_init_params_copy',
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
