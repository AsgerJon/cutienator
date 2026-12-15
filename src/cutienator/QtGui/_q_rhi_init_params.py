"""
QRhiInitParams binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by hand on 2026-12-15, whole, and kept by hand; see
#  bin/dev_tooling/by_hand.txt. Qt declares QRhiInitParams in 'rhi/qrhi.h', a
#  folder of headers ClassGenerator writes no class file for.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.dispatch import overload

from ..cute import CuteMixin, MetaCute
from ..occult import Rituals

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Any, Tuple


class QRhiInitParams(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's QRhiInitParams: the base of what a program makes a
  QRhi with. Each graphics API has a class of its own built on it, and
  'QRhi.create' takes an object of that class: 'QRhiGles2InitParams' for
  OpenGL, 'QRhiVulkanInitParams' for Vulkan, 'QRhiD3D11InitParams' and
  'QRhiD3D12InitParams' for Direct 3D, 'QRhiMetalInitParams' for Metal, and
  'QRhiNullInitParams' for the Null backend, which draws nothing.

  A struct of C++ that holds nothing. A program can make one, and no graphics
  API takes it. C++ hands one around as a copy, so every C++ object behind a
  cute one is Python's own: it is removed, by the ritual named in
  '__delete_ritual__', when the cute object goes.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QRhiInitParams'

  #  The destructor the compiler writes for the struct. Naming it makes
  #  this a value class: Python owns every C++ object behind a cute one,
  #  and removes it by this ritual.
  __delete_ritual__ = 'ritual_cute_rhi_init_params_drop'

  #  Fallback Variables

  #  Private Variables

  #  Public Variables

  #  Virtual Variables

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  GETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def _keptForRhi(self) -> Tuple[Any, ...]:
    """
    Gives the cute objects a QRhi made with these parameters goes on using,
    which 'QRhi.create' holds until the QRhi is gone: none here. A class
    built on this one writes it anew where its parameters name such objects,
    and refuses there what Qt would crash on.
    """
    return ()

  def _checkForAdapters(self) -> None:
    """
    Looks whether 'QRhi.enumerateAdapters' can be asked with these
    parameters: nothing stands in the way here. A class built on this one
    writes it anew where Qt would crash on its parameters.
    """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  SETTERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NOTIFIERS  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  Python API   # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  def __copy__(self) -> QRhiInitParams:
    """
    Gives a new QRhiInitParams made by C++'s copy constructor: a C++ object
    of its own, which Python owns, holding what this one holds.
    """
    return QRhiInitParams(self)

  def __deepcopy__(self, memo: dict) -> QRhiInitParams:
    """As '__copy__': C++ copies a QRhiInitParams whole."""
    return QRhiInitParams(self)

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload()
  def __init__(self) -> None:
    """
    Notes what was given, for Qt's 'QRhiInitParams::QRhiInitParams()', which
    is called at the first use.
    """
    #  QRhiInitParams::QRhiInitParams()
    self._noteCreation(
        QRhiInitParams, lambda: Rituals.callFrom(
            'QtGui', 'ritual_cute_rhi_init_params_new',
        ))

  @overload(THIS)
  def __init__(self, other: QRhiInitParams) -> None:
    """
    Calls C++'s copy constructor of QRhiInitParams at once, as C++
    does.

    Parameters
    ----------

    other : QRhiInitParams
      Passed on as a value: C++ reads the object, which stays Python's own.
    """
    #  QRhiInitParams::QRhiInitParams(const QRhiInitParams &other)
    self._noteCreation(
        QRhiInitParams, lambda: Rituals.callFrom(
            'QtGui', 'ritual_cute_rhi_init_params_copy',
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
