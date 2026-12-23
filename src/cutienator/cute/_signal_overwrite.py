"""
SignalOverwrite is raised where a program assigns to a signal of an object.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by hand on 2026-12-23, whole, and kept by hand; see
#  bin/dev_tooling/by_hand.txt. No class of Qt.
from __future__ import annotations

from worktoy.waitaminute.desc import ReadOnlyError


class SignalOverwrite(ReadOnlyError):
  """
  Raised where a program assigns to a signal of an object: a signal stands
  for all that is connected to it, and nothing can take its place.

    class Worker(QThread):

      def __init__(self) -> None:
        super().__init__()
        self.finished = False         # raises: QThread has that signal

    button.clicked = self.onClick     # raises: 'connect' is meant

  It is worktoy's 'ReadOnlyError', and so an 'AttributeError', with words of
  its own: the name is often one the program did not know Qt has a signal of.
  """

  def __str__(self) -> str:
    """Says which signal it is, of which class, and what to do."""
    name, owner = self.desc.getFieldName(), self.desc.getFieldOwner()
    infoSpec = """'%s' is a signal of %s, and nothing can be assigned to it.
    """
    info = infoSpec % (name, owner.__name__)
    if callable(self.newVal):
      infoSpec = """A function is connected to it: '%s.connect(...)'."""
      info += infoSpec % name
    else:
      info += 'An attribute of the program needs another name.'
    return ' '.join(info.split())

  __repr__ = __str__
