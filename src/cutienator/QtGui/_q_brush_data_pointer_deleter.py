"""
QBrushDataPointerDeleter binding of the Qt C++
"""
#  Apache-2.0 license
#  Copyright (c) 2026 Asger Jon Vistisen
#  Written by dev_tooling.ClassGenerator from the records of QtGui/qbrush.h,
#  Qt 6.12.0. Changes made here are lost, save '__call__', written by hand on
#  2026-12-26 (the ledger's P389) and kept by hand; see
#  bin/dev_tooling/by_hand.txt.
from __future__ import annotations

from typing import TYPE_CHECKING

from worktoy.core.sentinels import THIS
from worktoy.dispatch import overload

from ..cute import CuteMixin, MetaCute, WAIT
from ..occult import Rituals

if TYPE_CHECKING:  # pragma: no cover, no mutate
  from typing import Optional

  from . import QBrushData
else:
  #  The cute classes this file names and is not built on. Each is brought in
  #  by the program that uses it, and a signature naming it waits until then;
  #  see 'WAIT'.
  QBrushData = WAIT['QBrushData']

#  The class of None, for a signature that takes None in the place of an
#  object or of text.
NoneType = type(None)


class QBrushDataPointerDeleter(CuteMixin, metaclass=MetaCute):
  """
  The cute side of Qt's QBrushDataPointerDeleter: a plain Python object
  standing in front of one C++ QBrushDataPointerDeleter.

  C++ hands a QBrushDataPointerDeleter around as a copy, so every C++
  QBrushDataPointerDeleter behind a cute one is Python's own: it is removed,
  by the ritual named in '__delete_ritual__', when the cute object goes.

  What exists
  -----------

  Every function of Qt's QBrushDataPointerDeleter that has a ritual and that
  Python can call so far, 1 name in all: '__call__'. It can be made from
  Python, in 2 ways; see '__init__'.

  What has a ritual and is left out, and why
  ------------------------------------------

  - Qt's 'QBrushDataPointerDeleter::~QBrushDataPointerDeleter()': the
    destructor: Python removes its C++ QBrushDataPointerDeleter by it, and
    has no other use for it.

  What to expect
  --------------

  - The C++ QBrushDataPointerDeleter is created by
    'QBrushDataPointerDeleter(...)' at once where it is handed a cute object,
    a list, a map or memory, which Qt reads as it is then, as C++ does; else
    at the first use.
  - A wrong argument is refused in Python, with 'DispatchException', and
    never reaches C++.
  - None is taken wherever Qt takes an object by its address, or text as C
    has it, and is passed on as nothing. Whether Qt can do with nothing there
    is as in C++.
  - A function giving a QBrushDataPointerDeleter back gives a copy the ritual
    made for Python, in a new cute QBrushDataPointerDeleter.
  """

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  STATIC METHODS   # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  NAMESPACE  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  #  Class Variables
  #  The class of Qt this class stands for.
  __qt_class__ = 'QBrushDataPointerDeleter'

  #  Qt's '~QBrushDataPointerDeleter()'. Naming it makes this a value class:
  #  Python owns every C++ QBrushDataPointerDeleter behind a cute one, and
  #  removes it by this ritual.
  __delete_ritual__ = 'ritual_ZN24QBrushDataPointerDeleterD1Ev'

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

  def __copy__(self) -> QBrushDataPointerDeleter:
    """
    Gives a new QBrushDataPointerDeleter made by Qt's copy constructor: a C++
    QBrushDataPointerDeleter of its own, which Python owns, holding what this
    one holds.
    """
    return QBrushDataPointerDeleter(self)

  def __deepcopy__(self, memo: dict) -> QBrushDataPointerDeleter:
    """As '__copy__': C++ copies a QBrushDataPointerDeleter whole."""
    return QBrushDataPointerDeleter(self)

  @overload(QBrushData)
  @overload(NoneType)
  def __call__(self, d: Optional[QBrushData]) -> None:
    """
    Calls Qt's 'void QBrushDataPointerDeleter::operator()(QBrushData *d)
    const'.

    Qt's own words:
    https://doc.qt.io/qt-6/qbrushdatapointerdeleter.html#operator()

    Parameters
    ----------

    d : Optional[QBrushData]
      Passed on as the address of its C++ object. None is passed on as no
      object. Qt takes one off its count, 'ref', and removes it where that
      was the last: every use of it raises a 'RuntimeError' from there on.

    Raises
    ------

    ValueError
      It would be removed, and its 'style' is a texture or a gradient: Qt
      takes the data of those for more than a QBrushData is, and reads past
      its end.
    """
    #  void QBrushDataPointerDeleter::operator()(QBrushData *d) const
    isLast = d is not None and d.ref.loadRelaxed() == 1
    if isLast:
      #  Every one is the program's: Qt hands out none of its own.
      from ..QtCore import Qt
      kinds = Qt.BrushStyle
      if d.style in (
          kinds.TexturePattern, kinds.LinearGradientPattern,
          kinds.RadialGradientPattern, kinds.ConicalGradientPattern):
        infoSpec = """The data of a brush of the style '%s' holds more than
        a 'QBrushData' does, and Qt would read past the end of this one as
        it removes it."""
        raise ValueError(' '.join((infoSpec % d.style.name).split()))
    self.uglySide.call(
        'ritual_ZNK24QBrushDataPointerDeleterclEP10QBrushData',
        self._addressOf(d),
    )
    if isLast:
      d.uglySide.setEmptied("a 'QBrushDataPointerDeleter' removed it")

  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  #  CONSTRUCTORS   # # # # # # # # # # # # # # # # # # # # # # # # # # # # #
  # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # # #

  @overload()
  def __init__(self) -> None:
    """
    Notes what was given, for Qt's
    'QBrushDataPointerDeleter::QBrushDataPointerDeleter()', which is called
    at the first use.

    Qt's own words:
    https://doc.qt.io/qt-6/qbrushdatapointerdeleter.html
    """
    #  QBrushDataPointerDeleter::QBrushDataPointerDeleter()
    self._noteCreation(QBrushDataPointerDeleter, lambda: Rituals.callFrom(
        'QtGui', 'ritual_ZN24QBrushDataPointerDeleterC1Ev',
    ))

  @overload(THIS)
  def __init__(self, other: QBrushDataPointerDeleter) -> None:
    """
    Calls Qt's 'QBrushDataPointerDeleter::QBrushDataPointerDeleter(const
    QBrushDataPointerDeleter &other)' at once, as C++ does: Qt reads what it
    is handed as it is now.

    Qt's own words:
    https://doc.qt.io/qt-6/qbrushdatapointerdeleter.html

    Parameters
    ----------

    other : QBrushDataPointerDeleter
      Passed on as a value: Qt reads the C++ QBrushDataPointerDeleter, which
      stays Python's own.
    """
    #  QBrushDataPointerDeleter::QBrushDataPointerDeleter(const
    #      QBrushDataPointerDeleter &other)
    self._noteCreation(QBrushDataPointerDeleter, lambda: Rituals.callFrom(
        'QtGui', 'ritual_ZN24QBrushDataPointerDeleterC1ERKS_',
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
