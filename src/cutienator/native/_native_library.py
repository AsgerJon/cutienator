"""NativeLibrary brings in a system's library when it is used."""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
from __future__ import annotations

import importlib
from typing import TYPE_CHECKING

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Any


class NativeLibrary:
  """
  Brings in a module of a system's library, as PyObjC's 'objc' or a
  namespace of PyWinRT, where cutienator uses it, and only then. Where it
  is not installed, as on a system it is not for, or on Python older
  than 3.9, which neither supports, nothing fails until that use, which
  raises NotImplementedError naming the package to install, as every
  part of cutienator a machine lacks fails where it is used.

    objc = NativeLibrary.load('objc', 'pyobjc-core',
                              "the NSView of a widget")
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @staticmethod
  def load(module: str, package: str, purpose: str) -> Any:
    """
    Gives a module of a system's library.

    Parameters
    ----------

    module : str
      The module, as 'objc' or 'winrt.windows.ui.notifications'.

    package : str
      The package of PyPI that installs it, as 'pyobjc-core'.

    purpose : str
      What cutienator uses it for, named in the error.

    Raises
    ------

    NotImplementedError
      The module is not installed here.
    """
    try:
      return importlib.import_module(module)
    except ImportError as importError:
      infoSpec = """%s needs '%s', which is not installed here: install
      the package '%s', as 'pip install cutienator[native]' does (it
      needs Python 3.9 or newer). %s"""
      info = infoSpec % (purpose[0].upper() + purpose[1:], module, package,
                         importError)
      raise NotImplementedError(' '.join(info.split())) from importError
