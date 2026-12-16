"""
Qt's function 'qt_set_sequence_auto_mnemonic', which belongs to no class.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by hand on 2026-12-16, whole, and kept by hand; see
#  bin/dev_tooling/by_hand.txt.
from __future__ import annotations

from worktoy.dispatch import overload
from worktoy.mcls import BaseObject

from ..cute import MetaCute
from ..occult import Rituals


class _Function(BaseObject, metaclass=MetaCute):
  """What stands behind the function of this file: each form of it takes the
  arguments it names."""

  @staticmethod
  @overload(bool)
  def qt_set_sequence_auto_mnemonic(b: bool) -> None:
    """
    Calls Qt's 'void qt_set_sequence_auto_mnemonic(bool b)': whether '&File'
    in the text of a button, a menu or a label makes Alt+F a key for it.

    It does everywhere but on macOS. It goes for the texts set from now on.

    Qt's own words:
    https://doc.qt.io/qt-6/qkeysequence.html#qt_set_sequence_auto_mnemonic

    Parameters
    ----------

    b : bool
      Passed on as it is.
    """
    #  void qt_set_sequence_auto_mnemonic(bool b)
    Rituals.callFrom('QtGui', 'ritual_cute_qt_set_sequence_auto_mnemonic', b)


qt_set_sequence_auto_mnemonic = _Function.qt_set_sequence_auto_mnemonic
