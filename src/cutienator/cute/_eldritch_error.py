"""
EldritchError is raised when a program makes an object of an eldritch
class: a class of Qt it may use and may not make.
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
from __future__ import annotations

from worktoy.waitaminute.meta import IllegalInstantiation


class EldritchError(IllegalInstantiation):
  """
  Raised when a program calls an eldritch class to make an object of it.

  An eldritch class is a class of Qt's public API that a program may use
  and may not make: Qt makes its objects and hands them out, as QPainter
  hands a 'QPaintEngineState' and a 'QTextItem' to a paint engine. Python
  has such classes too: 're.Match' comes out of 're.match' and cannot be
  made. See 'MetaCute.isEldritch'.

    QTextItem()              # raises EldritchError

  What to expect
  --------------

  - It is an 'IllegalInstantiation' of worktoy, and so a 'TypeError'.
  - No keyword of the call overrides the refusal (his word of
    2026-12-13). One received from Qt is safe; one a program made is
    not: Qt did not mean it to be made so, and some of its functions
    then end the program.
  - An object of the class that Qt hands to a program is no call of the
    class, and is never refused: cutienator makes its cute object by
    'cls.__new__(cls)', which calls no class. A program set on making
    one itself has that road too, and what follows is its own business.

  An eldritch signal
  ------------------

  A signal Qt alone can emit in C++, as 'QTimer.timeout', is an eldritch
  signal: a program may use it and cannot make one. Using it is
  connecting to it and emitting it, and both work (his word of
  2026-12-13: "Calling 'emit' on an Eldritch that happen to be a Signal
  is fine"); see 'Signal.emitThroughMeta'. This error has no part in it.

  Attributes
  ----------

  cls : type
    The eldritch class the program called.
  """

  def __str__(self) -> str:
    infoSpec = """'%s' is an eldritch class: Qt hands you one, and Python
    cannot make one."""
    return ' '.join((infoSpec % self.cls.__name__).split())

  __repr__ = __str__
